# Devirtualized pseudocode — chain bdll_1803f5eb3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f5eb3` |
| seed | `0x53a67674791cbe86` |
| insns_emulated | `4000` |
| expected_insns | `1679` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xf4c2ebc8ab3a5921` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3234 |
| raw mem_writes | 4023 |
| stmts after lifting | 6537 |
| constant-only writes before fold | 4370 |
| constant-only writes after fold  | 4370 |
| byte-stores coalesced | 333 |
| stmts killed by DCE | 3451 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.68 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xa919b7bece534cd5
   rdx = 0x7fff001ff080
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xf4c2ebc8ab3a5923
```

## CSE common sub-expressions

```
    t1 = (v7226 ^ v7222)
    t2 = (v7228 * v7222)
    t3 = (v7256 >> 0x2)
    t4 = (v7275 >> 0x20)
    t5 = zext<?>(v7284)
    t6 = (v7277 >> (zext<64>(extract<7:0>(v7260)) & 0x3f))
    t7 = (v7296 ^ v7294)
    t8 = (v7300 * v7294)
    t9 = (v7311 >> 0x2)
   t10 = (v7332 >> 0x20)
   t11 = zext<?>(v7341)
   t12 = (v7334 >> (zext<64>(extract<7:0>(v7315)) & 0x3f))
   t13 = (v7287 ^ v7235)
   t14 = (v7351 * v7358)
   t15 = (v7344 ^ v7307)
   t16 = (v7386 ^ v7382)
   t17 = (v7388 * v7382)
   t18 = (v7399 >> 0x2)
   t19 = (v7375 * v7294)
   t20 = (v7414 >> 0x20)
   t21 = zext<?>(v7423)
   t22 = (v7416 >> (zext<64>(extract<7:0>(v7403)) & 0x3f))
   t23 = (v7426 ^ v7395)
   t24 = (v7433 * v7382)
   t25 = (v7440 ^ v7410)
   t26 = (v7298 ^ v7451)
   t27 = (v7453 * v7451)
   t28 = (v7464 >> 0x2)
   t29 = (v7475 ^ v7444)
   t30 = (v7484 >> 0x20)
   t31 = zext<?>(v7493)
   t32 = (v7486 >> (zext<64>(extract<7:0>(v7468)) & 0x3f))
   t33 = (v7496 ^ v7460)
   t34 = (v7503 * v7451)
   t35 = (v7510 ^ v7410)
   t36 = (v7521 ^ v7514)
   t37 = (v7619 ^ v7410)
   t38 = (v7639 + v7621)
   t39 = (v7523 | v7477)
   t40 = concat(0x0, ((v7672 == 1) ? 0x1 : 0x0))
   t41 = (v7384 ^ v7676)
   t42 = (v7678 * v7676)
   t43 = (v7689 >> 0x2)
   t44 = (v7732 >> 0x20)
   t45 = zext<?>(v7741)
   t46 = (v7734 >> (zext<64>(extract<7:0>(v7693)) & 0x3f))
   t47 = (v7744 ^ v7685)
   t48 = (v7764 * v7676)
   t49 = (v7771 ^ v7410)
   t50 = concat(0x0, ((v7797 == 1) ? 0x1 : 0x0))
   t51 = zext<?>(v7935)
   t52 = (v8081 * v7936)
   t53 = (v8111 - v8083)
   t54 = (v8123 + v8121)
   t55 = (v8342 - v8334)
   t56 = (v8352 + v8344)
   t57 = (v8385 - v8366)
   t58 = (v8514 - v8366)
   t59 = (v8516 - v8408)
   t60 = (v8532 + v8524)
   t61 = concat(extract<63:8>(v8524), 0x86)
   t62 = (v8663 + v8366)
   t63 = (v8673 - v8366)
   t64 = (v8675 - v8408)
   t65 = (v8699 - v8665)
   t66 = (v8736 + v8728)
   t67 = (v8665 + v3832)
   t68 = (v8762 + v8754)
   t69 = (v8946 - v8984)
   t70 = (v8986 + v8977)
   t71 = (v9050 * v8984)
   t72 = (v9052 - v9046)
   t73 = (v9094 + v8984)
   t74 = -(v9094)
   t75 = (v9112 - v8984)
   t76 = (v9102 + v9146)
   t77 = (v9136 - v9146)
   t78 = (v9104 - v9146)
   t79 = (v9338 - v9336)
   t80 = (v9352 * v9336)
   t81 = (v9354 - v9348)
   t82 = (v9387 - v9370)
   t83 = (v9389 - v9336)
   t84 = (v9370 + v9336)
   t85 = (v9409 + v9405)
   t86 = (v9405 + v9370)
   t87 = -(v9419)
   t88 = (v9488 * v9490)
   t89 = (v9490 - v9498)
   t90 = (v9500 + v9533)
   t91 = (v9500 + v9548)
   t92 = (v9492 + v9548)
   t93 = (v9564 - v9496)
   t94 = (v9602 - v9462)
   t95 = (v9556 - v9626)
   t96 = (v9610 - v9626)
   t97 = (v9876 + v3949)
   t98 = (v9895 + v9870)
   t99 = (v10197 - v10211)
  t100 = (v10373 - v10371)
  t101 = (v10367 - v10371)
  t102 = (v10387 - v10383)
  t103 = (v10403 + v10395)
  t104 = (v10371 + v10419)
  t105 = -(v10419)
  t106 = (v10967 + v7621)
  t107 = (v10969 * v10977)
  t108 = (v10983 - v10979)
  t109 = (v10993 + v10985)
  t110 = (v11017 - v11009)
  t111 = (v11027 + v11019)
  t112 = (v11041 - v11009)
  t113 = (v11067 - v11051)
  t114 = (v11093 + v11091)
  t115 = (v11051 + v3832)
  t116 = (v11119 + v11111)
  t117 = (v11154 * v10977)
  t118 = (v11160 * v10977)
  t119 = (v11166 + v11162)
  t120 = (v11162 - v11176)
  t121 = (v11188 + v11180)
  t122 = (v11210 + v11202)
  t123 = (v11202 - v11220)
  t124 = (v11232 + v11224)
  t125 = (v11254 + v11246)
  t126 = (v11276 + v11268)
  t127 = (v11156 + v3884)
  t128 = (v11290 + v11176)
  t129 = (v11306 + v11220)
  t130 = (v11346 + v11338)
  t131 = (v11348 + v8789)
  t132 = (v11550 << 0x34)
  t133 = (v11615 | v11406)
  t134 = (v14507 & v14503)
  t135 = (v14516 & v14503)
  t136 = (v14505 >> 0x26)
  t137 = zext<?>(v14546)
  t138 = (v14547 << 0x26)
  t139 = (v14524 - v14562)
  t140 = (v14564 + v14555)
  t141 = (v14609 - v14605)
  t142 = (v14605 + v14562)
  t143 = (v18109 ^ v18105)
  t144 = (v18111 * v18105)
  t145 = (v18141 >> 0x3c)
  t146 = (v18164 >> 0x20)
  t147 = zext<?>(v18173)
  t148 = (v18166 >> (zext<64>(extract<7:0>(v18145)) & 0x3f))
  t149 = (v18206 ^ v18204)
  t150 = (v18208 * v18204)
  t151 = (v18219 >> 0x3c)
  t152 = (v18176 ^ v18118)
  t153 = (v18247 >> 0x20)
  t154 = zext<?>(v18256)
  t155 = (v18249 >> (zext<64>(extract<7:0>(v18223)) & 0x3f))
  t156 = (v18240 * v18266)
  t157 = (v18259 ^ v18215)
  t158 = (v18272 * v18204)
  t159 = (v18285 ^ v18283)
  t160 = (v18287 * v18283)
  t161 = (v18298 >> 0x3c)
  t162 = (v18268 ^ v18279)
  t163 = (v18316 >> 0x20)
  t164 = zext<?>(v18325)
  t165 = (v18318 >> (zext<64>(extract<7:0>(v18302)) & 0x3f))
  t166 = (v18335 ^ v18309)
  t167 = (v18328 ^ v18294)
  t168 = (v18344 * v18283)
  t169 = (v18351 ^ v18279)
  t170 = (v18362 ^ v18355)
  t171 = (v18364 | v18337)
  t172 = concat(extract<63:8>(v18397), ((v18402 == 1) ? 0x1 : 0x0))
  t173 = (v18408 ^ v18406)
  t174 = (v18410 * v18406)
  t175 = (v18421 >> 0x3c)
  t176 = (v18432 >> 0x20)
  t177 = zext<?>(v18441)
  t178 = (v18434 >> (zext<64>(extract<7:0>(v18425)) & 0x3f))
  t179 = (v18444 ^ v18417)
  t180 = (v18451 * v18406)
  t181 = concat(0x0, (0x1 & ((v18402 == 1) ? 0x1 : 0x0)))
  t182 = (v18458 ^ v18279)
  t183 = concat(0x0, ((v18493 == 1) ? 0x1 : 0x0))
  t184 = (v18107 ^ v18499)
  t185 = (v18501 * v18499)
  t186 = (v18512 >> 0x3c)
  t187 = (v18540 >> 0x20)
  t188 = zext<?>(v18549)
  t189 = (v18542 >> (zext<64>(extract<7:0>(v18516)) & 0x3f))
  t190 = zext<?>(v18560)
  t191 = zext<?>(v18563)
  t192 = (v18552 ^ v18508)
  t193 = (v18571 * v18499)
  t194 = (v18578 ^ v18279)
  t195 = (v18582 - v18051)
  t196 = (v18605 - v18393)
  t197 = (v18621 + v18613)
  t198 = (v18623 * v18564)
  t199 = (v18665 + v18673)
  t200 = (v18677 | v18375)
  t201 = (v18917 * v18933)
  t202 = (v18925 + v18940)
  t203 = (v19000 - v19002)
  t204 = (v19004 + v18993)
  t205 = (v19020 + v19012)
  t206 = (v19022 * v18933)
  t207 = (v19030 + v19002)
  t208 = (v19200 + v19178)
  t209 = (v19202 - v19196)
  t210 = (v19317 >> 0x27)
  t211 = (v19319 + v19178)
  t212 = (v19326 - v19196)
  t213 = (v19394 * v19410)
  t214 = (v19402 + v19412)
  t215 = (v20020 & v20022)
  t216 = (v20024 + v19678)
  t217 = (v20055 - v19932)
  t218 = (v20147 * v20155)
  t219 = (v20157 + v20139)
  t220 = (v20182 - v20184)
  t221 = (v20186 * v20155)
  t222 = (v20194 + v20184)
  t223 = (v20219 - v20217)
  t224 = (v20237 * v20217)
  t225 = (v20239 - v20233)
  t226 = (v20221 - v20233)
  t227 = (v20233 + v20217)
  t228 = (v20012 - v20279)
  t229 = (v20299 - v20233)
  t230 = (v20345 * v20155)
  t231 = (v20353 + v20337)
  t232 = (v20668 * v18933)
  t233 = (v20714 + v20676)
  t234 = (v21014 * v18564)
  t235 = (v21058 + v21022)
  t236 = (v21066 + v18690)
  t237 = (v21082 + v21074)
  t238 = (v21282 * v21280)
  t239 = (v21288 >> 0x20)
  t240 = (v21297 >> 0x3c)
  t241 = (v21290 >> (zext<64>(extract<7:0>(v21299)) & 0x3f))
  t242 = (v21306 ^ v21284)
  t243 = (v21315 * v21280)
  t244 = (v21322 ^ v21276)
  t245 = (v21313 << 0x27)
  t246 = (v21333 | v21146)
  t247 = (v21347 * v21326)
  t248 = (v21353 ^ v21276)
  t249 = (v21355 ^ v21349)
  t250 = (v21369 * v21326)
  t251 = (v21375 - v21371)
  t252 = extract<63:56>(v2059)
  t253 = extract<55:48>(v2059)
  t254 = extract<47:40>(v2059)
  t255 = extract<39:32>(v2059)
  t256 = extract<31:24>(v2059)
  t257 = extract<23:16>(v2059)
  t258 = extract<15:8>(v2059)
  t259 = extract<63:56>(v2050)
  t260 = extract<55:48>(v2050)
  t261 = extract<47:40>(v2050)
  t262 = extract<39:32>(v2050)
  t263 = extract<31:24>(v2050)
  t264 = extract<23:16>(v2050)
  t265 = extract<15:8>(v2050)
  t266 = extract<63:56>(v2056)
  t267 = extract<55:48>(v2056)
  t268 = extract<47:40>(v2056)
  t269 = extract<39:32>(v2056)
  t270 = extract<31:24>(v2056)
  t271 = extract<23:16>(v2056)
  t272 = extract<15:8>(v2056)
  t273 = extract<63:56>(v2048)
  t274 = extract<55:48>(v2048)
  t275 = extract<47:40>(v2048)
  t276 = extract<39:32>(v2048)
  t277 = extract<31:24>(v2048)
  t278 = extract<23:16>(v2048)
  t279 = extract<15:8>(v2048)
  t280 = extract<63:56>(v2049)
  t281 = extract<55:48>(v2049)
  t282 = extract<47:40>(v2049)
  t283 = extract<39:32>(v2049)
  t284 = extract<31:24>(v2049)
  t285 = extract<23:16>(v2049)
  t286 = extract<15:8>(v2049)
  t287 = extract<63:56>(v2055)
  t288 = extract<55:48>(v2055)
  t289 = extract<47:40>(v2055)
  t290 = extract<39:32>(v2055)
  t291 = extract<31:24>(v2055)
  t292 = extract<23:16>(v2055)
  t293 = extract<15:8>(v2055)
  t294 = extract<63:56>(v2054)
  t295 = extract<55:48>(v2054)
  t296 = extract<47:40>(v2054)
  t297 = extract<39:32>(v2054)
  t298 = extract<31:24>(v2054)
  t299 = extract<23:16>(v2054)
  t300 = extract<15:8>(v2054)
  t301 = extract<63:56>(v2051)
  t302 = extract<55:48>(v2051)
  t303 = extract<47:40>(v2051)
  t304 = extract<39:32>(v2051)
  t305 = extract<31:24>(v2051)
  t306 = extract<23:16>(v2051)
  t307 = extract<15:8>(v2051)
  t308 = extract<63:56>(v2247)
  t309 = extract<55:48>(v2247)
  t310 = extract<47:40>(v2247)
  t311 = extract<39:32>(v2247)
  t312 = extract<31:24>(v2247)
  t313 = extract<23:16>(v2247)
  t314 = extract<15:8>(v2247)
  t315 = extract<63:56>(v2058)
  t316 = extract<55:48>(v2058)
  t317 = extract<47:40>(v2058)
  t318 = extract<39:32>(v2058)
  t319 = extract<31:24>(v2058)
  t320 = extract<23:16>(v2058)
  t321 = extract<15:8>(v2058)
  t322 = extract<63:56>(v2053)
  t323 = extract<55:48>(v2053)
  t324 = extract<47:40>(v2053)
  t325 = extract<39:32>(v2053)
  t326 = extract<31:24>(v2053)
  t327 = extract<23:16>(v2053)
  t328 = extract<15:8>(v2053)
  t329 = extract<63:56>(v2057)
  t330 = extract<55:48>(v2057)
  t331 = extract<47:40>(v2057)
  t332 = extract<39:32>(v2057)
  t333 = extract<31:24>(v2057)
  t334 = extract<23:16>(v2057)
  t335 = extract<15:8>(v2057)
  t336 = extract<63:56>(v3845)
  t337 = extract<55:48>(v3845)
  t338 = extract<47:40>(v3845)
  t339 = extract<39:32>(v3845)
  t340 = extract<31:24>(v3845)
  t341 = extract<23:16>(v3845)
  t342 = extract<15:8>(v3845)
  t343 = extract<63:56>(v3871)
  t344 = extract<55:48>(v3871)
  t345 = extract<47:40>(v3871)
  t346 = extract<39:32>(v3871)
  t347 = extract<31:24>(v3871)
  t348 = extract<23:16>(v3871)
  t349 = extract<15:8>(v3871)
  t350 = extract<63:56>(v3923)
  t351 = extract<55:48>(v3923)
  t352 = extract<47:40>(v3923)
  t353 = extract<39:32>(v3923)
  t354 = extract<31:24>(v3923)
  t355 = extract<23:16>(v3923)
  t356 = extract<15:8>(v3923)
  t357 = extract<63:56>(v3936)
  t358 = extract<55:48>(v3936)
  t359 = extract<47:40>(v3936)
  t360 = extract<39:32>(v3936)
  t361 = extract<31:24>(v3936)
  t362 = extract<23:16>(v3936)
  t363 = extract<15:8>(v3936)
  t364 = extract<63:56>(v3949)
  t365 = extract<55:48>(v3949)
  t366 = extract<47:40>(v3949)
  t367 = extract<39:32>(v3949)
  t368 = extract<31:24>(v3949)
  t369 = extract<23:16>(v3949)
  t370 = extract<15:8>(v3949)
  t371 = extract<63:56>(v3962)
  t372 = extract<55:48>(v3962)
  t373 = extract<47:40>(v3962)
  t374 = extract<39:32>(v3962)
  t375 = extract<31:24>(v3962)
  t376 = extract<23:16>(v3962)
  t377 = extract<15:8>(v3962)
  t378 = extract<63:56>(v3975)
  t379 = extract<55:48>(v3975)
  t380 = extract<47:40>(v3975)
  t381 = extract<39:32>(v3975)
  t382 = extract<31:24>(v3975)
  t383 = extract<23:16>(v3975)
  t384 = extract<15:8>(v3975)
  t385 = extract<63:56>(v3988)
  t386 = extract<55:48>(v3988)
  t387 = extract<47:40>(v3988)
  t388 = extract<39:32>(v3988)
  t389 = extract<31:24>(v3988)
  t390 = extract<23:16>(v3988)
  t391 = extract<15:8>(v3988)
  t392 = extract<31:0>(v7260)
  t393 = extract<31:0>(v7315)
  t394 = extract<63:56>(v7360)
  t395 = extract<55:48>(v7360)
  t396 = extract<47:40>(v7360)
  t397 = extract<39:32>(v7360)
  t398 = extract<31:24>(v7360)
  t399 = extract<23:16>(v7360)
  t400 = extract<15:8>(v7360)
  t401 = extract<31:0>(v7403)
  t402 = extract<31:0>(v7468)
  t403 = extract<63:56>(v7621)
  t404 = extract<55:48>(v7621)
  t405 = extract<47:40>(v7621)
  t406 = extract<39:32>(v7621)
  t407 = extract<31:24>(v7621)
  t408 = extract<23:16>(v7621)
  t409 = extract<15:8>(v7621)
  t410 = extract<63:56>(v7641)
  t411 = extract<55:48>(v7641)
  t412 = extract<47:40>(v7641)
  t413 = extract<39:32>(v7641)
  t414 = extract<31:24>(v7641)
  t415 = extract<23:16>(v7641)
  t416 = extract<15:8>(v7641)
  t417 = extract<31:0>(v7693)
  t418 = (v7775 - v7782)
  t419 = (extract<31:0>(v7933) & extract<31:0>(v7674))
  t420 = extract<63:56>(v7936)
  t421 = extract<55:48>(v7936)
  t422 = extract<47:40>(v7936)
  t423 = extract<39:32>(v7936)
  t424 = extract<31:24>(v7935)
  t425 = extract<23:16>(v7935)
  t426 = extract<15:8>(v7935)
  t427 = extract<63:56>(v8789)
  t428 = extract<55:48>(v8789)
  t429 = extract<47:40>(v8789)
  t430 = extract<39:32>(v8789)
  t431 = extract<31:24>(v8789)
  t432 = extract<23:16>(v8789)
  t433 = extract<15:8>(v8789)
  t434 = extract<63:56>(v9439)
  t435 = extract<55:48>(v9439)
  t436 = extract<47:40>(v9439)
  t437 = extract<39:32>(v9439)
  t438 = extract<31:24>(v9439)
  t439 = extract<23:16>(v9439)
  t440 = extract<15:8>(v9439)
  t441 = extract<63:56>(v10040)
  t442 = extract<55:48>(v10040)
  t443 = extract<47:40>(v10040)
  t444 = extract<39:32>(v10040)
  t445 = extract<31:24>(v10040)
  t446 = extract<23:16>(v10040)
  t447 = extract<15:8>(v10040)
  t448 = extract<63:56>(v9229)
  t449 = extract<55:48>(v9229)
  t450 = extract<47:40>(v9229)
  t451 = extract<39:32>(v9229)
  t452 = extract<31:24>(v9229)
  t453 = extract<23:16>(v9229)
  t454 = extract<15:8>(v9229)
  t455 = extract<63:56>(v10116)
  t456 = extract<55:48>(v10116)
  t457 = extract<47:40>(v10116)
  t458 = extract<39:32>(v10116)
  t459 = extract<31:24>(v10116)
  t460 = extract<23:16>(v10116)
  t461 = extract<15:8>(v10116)
  t462 = extract<63:56>(v9899)
  t463 = extract<55:48>(v9899)
  t464 = extract<47:40>(v9899)
  t465 = extract<39:32>(v9899)
  t466 = extract<31:24>(v9899)
  t467 = extract<23:16>(v9899)
  t468 = extract<15:8>(v9899)
  t469 = extract<63:56>(v10255)
  t470 = extract<55:48>(v10255)
  t471 = extract<47:40>(v10255)
  t472 = extract<39:32>(v10255)
  t473 = extract<31:24>(v10255)
  t474 = extract<23:16>(v10255)
  t475 = extract<15:8>(v10255)
  t476 = extract<63:56>(v10447)
  t477 = extract<55:48>(v10447)
  t478 = extract<47:40>(v10447)
  t479 = extract<39:32>(v10447)
  t480 = extract<31:24>(v10447)
  t481 = extract<23:16>(v10447)
  t482 = extract<15:8>(v10447)
  t483 = extract<63:56>(v11135)
  t484 = extract<55:48>(v11135)
  t485 = extract<47:40>(v11135)
  t486 = extract<39:32>(v11135)
  t487 = extract<31:24>(v11135)
  t488 = extract<23:16>(v11135)
  t489 = extract<15:8>(v11135)
  t490 = extract<63:56>(v11412)
  t491 = extract<55:48>(v11412)
  t492 = extract<47:40>(v11412)
  t493 = extract<39:32>(v11412)
  t494 = extract<31:24>(v11412)
  t495 = extract<23:16>(v11412)
  t496 = extract<15:8>(v11412)
  t497 = extract<63:56>(v11416)
  t498 = extract<55:48>(v11416)
  t499 = extract<47:40>(v11416)
  t500 = extract<39:32>(v11416)
  t501 = extract<31:24>(v11416)
  t502 = extract<23:16>(v11416)
  t503 = extract<15:8>(v11416)
  t504 = extract<63:56>(v11432)
  t505 = extract<55:48>(v11432)
  t506 = extract<47:40>(v11432)
  t507 = extract<39:32>(v11432)
  t508 = extract<31:24>(v11432)
  t509 = extract<23:16>(v11432)
  t510 = extract<15:8>(v11432)
  t511 = extract<63:56>(v11390)
  t512 = extract<55:48>(v11390)
  t513 = extract<47:40>(v11390)
  t514 = extract<39:32>(v11390)
  t515 = extract<31:24>(v11390)
  t516 = extract<23:16>(v11390)
  t517 = extract<15:8>(v11390)
  t518 = extract<63:56>(v11424)
  t519 = extract<55:48>(v11424)
  t520 = extract<47:40>(v11424)
  t521 = extract<39:32>(v11424)
  t522 = extract<31:24>(v11424)
  t523 = extract<23:16>(v11424)
  t524 = extract<15:8>(v11424)
  t525 = extract<63:56>(v11768)
  t526 = extract<55:48>(v11768)
  t527 = extract<47:40>(v11768)
  t528 = extract<39:32>(v11768)
  t529 = extract<31:24>(v11768)
  t530 = extract<23:16>(v11768)
  t531 = extract<15:8>(v11768)
  t532 = extract<63:56>(v11724)
  t533 = extract<55:48>(v11724)
  t534 = extract<47:40>(v11724)
  t535 = extract<39:32>(v11724)
  t536 = extract<31:24>(v11724)
  t537 = extract<23:16>(v11724)
  t538 = extract<15:8>(v11724)
  t539 = extract<63:56>(v11848)
  t540 = extract<55:48>(v11848)
  t541 = extract<47:40>(v11848)
  t542 = extract<39:32>(v11848)
  t543 = extract<31:24>(v11848)
  t544 = extract<23:16>(v11848)
  t545 = extract<15:8>(v11848)
  t546 = extract<63:56>(v11765)
  t547 = extract<55:48>(v11765)
  t548 = extract<47:40>(v11765)
  t549 = extract<39:32>(v11765)
  t550 = extract<31:24>(v11765)
  t551 = extract<23:16>(v11765)
  t552 = extract<15:8>(v11765)
  t553 = extract<63:56>(v11708)
  t554 = extract<55:48>(v11708)
  t555 = extract<47:40>(v11708)
  t556 = extract<39:32>(v11708)
  t557 = extract<31:24>(v11708)
  t558 = extract<23:16>(v11708)
  t559 = extract<15:8>(v11708)
  t560 = extract<63:56>(v11710)
  t561 = extract<55:48>(v11710)
  t562 = extract<47:40>(v11710)
  t563 = extract<39:32>(v11710)
  t564 = extract<31:24>(v11710)
  t565 = extract<23:16>(v11710)
  t566 = extract<15:8>(v11710)
  t567 = extract<63:56>(v11780)
  t568 = extract<55:48>(v11780)
  t569 = extract<47:40>(v11780)
  t570 = extract<39:32>(v11780)
  t571 = extract<31:24>(v11780)
  t572 = extract<23:16>(v11780)
  t573 = extract<15:8>(v11780)
  t574 = extract<63:56>(v11777)
  t575 = extract<55:48>(v11777)
  t576 = extract<47:40>(v11777)
  t577 = extract<39:32>(v11777)
  t578 = extract<31:24>(v11777)
  t579 = extract<23:16>(v11777)
  t580 = extract<15:8>(v11777)
  t581 = extract<63:56>(v11975)
  t582 = extract<55:48>(v11975)
  t583 = extract<47:40>(v11975)
  t584 = extract<39:32>(v11975)
  t585 = extract<31:24>(v11975)
  t586 = extract<23:16>(v11975)
  t587 = extract<15:8>(v11975)
  t588 = extract<63:56>(v11972)
  t589 = extract<55:48>(v11972)
  t590 = extract<47:40>(v11972)
  t591 = extract<39:32>(v11972)
  t592 = extract<31:24>(v11972)
  t593 = extract<23:16>(v11972)
  t594 = extract<15:8>(v11972)
  t595 = extract<63:56>(v11771)
  t596 = extract<55:48>(v11771)
  t597 = extract<47:40>(v11771)
  t598 = extract<39:32>(v11771)
  t599 = extract<31:24>(v11771)
  t600 = extract<23:16>(v11771)
  t601 = extract<15:8>(v11771)
  t602 = extract<63:56>(v11436)
  t603 = extract<55:48>(v11436)
  t604 = extract<47:40>(v11436)
  t605 = extract<39:32>(v11436)
  t606 = extract<31:24>(v11436)
  t607 = extract<23:16>(v11436)
  t608 = extract<15:8>(v11436)
  t609 = extract<63:56>(v12136)
  t610 = extract<55:48>(v12136)
  t611 = extract<47:40>(v12136)
  t612 = extract<39:32>(v12136)
  t613 = extract<31:24>(v12136)
  t614 = extract<23:16>(v12136)
  t615 = extract<15:8>(v12136)
  t616 = extract<63:56>(v11446)
  t617 = extract<55:48>(v11446)
  t618 = extract<47:40>(v11446)
  t619 = extract<39:32>(v11446)
  t620 = extract<31:24>(v11446)
  t621 = extract<23:16>(v11446)
  t622 = extract<15:8>(v11446)
  t623 = extract<63:56>(v13245)
  t624 = extract<55:48>(v13245)
  t625 = extract<47:40>(v13245)
  t626 = extract<39:32>(v13245)
  t627 = extract<31:24>(v13245)
  t628 = extract<23:16>(v13245)
  t629 = extract<15:8>(v13245)
  t630 = extract<63:56>(v13258)
  t631 = extract<55:48>(v13258)
  t632 = extract<47:40>(v13258)
  t633 = extract<39:32>(v13258)
  t634 = extract<31:24>(v13258)
  t635 = extract<23:16>(v13258)
  t636 = extract<15:8>(v13258)
  t637 = extract<63:56>(v13284)
  t638 = extract<55:48>(v13284)
  t639 = extract<47:40>(v13284)
  t640 = extract<39:32>(v13284)
  t641 = extract<31:24>(v13284)
  t642 = extract<23:16>(v13284)
  t643 = extract<15:8>(v13284)
  t644 = extract<63:56>(v13297)
  t645 = extract<55:48>(v13297)
  t646 = extract<47:40>(v13297)
  t647 = extract<39:32>(v13297)
  t648 = extract<31:24>(v13297)
  t649 = extract<23:16>(v13297)
  t650 = extract<15:8>(v13297)
  t651 = extract<63:56>(v13310)
  t652 = extract<55:48>(v13310)
  t653 = extract<47:40>(v13310)
  t654 = extract<39:32>(v13310)
  t655 = extract<31:24>(v13310)
  t656 = extract<23:16>(v13310)
  t657 = extract<15:8>(v13310)
  t658 = extract<31:0>(v14531)
  t659 = extract<31:0>(v18145)
  t660 = extract<31:0>(v18223)
  t661 = extract<31:0>(v18302)
  t662 = extract<31:0>(v18425)
  t663 = (v18471 - v18478)
  t664 = extract<31:0>(v18516)
  t665 = (0x1 & ((v18402 == 1) ? 0x1 : 0x0))
  t666 = zext<?>(v18559)
  t667 = (extract<31:0>(v18497) & v18560)
  t668 = extract<63:56>(v18564)
  t669 = extract<55:48>(v18564)
  t670 = extract<47:40>(v18564)
  t671 = extract<39:32>(v18564)
  t672 = extract<31:24>(v18563)
  t673 = extract<23:16>(v18563)
  t674 = extract<15:8>(v18563)
  t675 = extract<63:56>(v18690)
  t676 = extract<55:48>(v18690)
  t677 = extract<47:40>(v18690)
  t678 = extract<39:32>(v18690)
  t679 = extract<31:24>(v18690)
  t680 = extract<23:16>(v18690)
  t681 = extract<15:8>(v18690)
  t682 = extract<63:56>(v18933)
  t683 = extract<55:48>(v18933)
  t684 = extract<47:40>(v18933)
  t685 = extract<39:32>(v18933)
  t686 = extract<31:24>(v18933)
  t687 = extract<23:16>(v18933)
  t688 = extract<15:8>(v18933)
  t689 = extract<63:56>(v18698)
  t690 = extract<55:48>(v18698)
  t691 = extract<47:40>(v18698)
  t692 = extract<39:32>(v18698)
  t693 = extract<31:24>(v18698)
  t694 = extract<23:16>(v18698)
  t695 = extract<15:8>(v18698)
  t696 = extract<63:56>(v18955)
  t697 = extract<55:48>(v18955)
  t698 = extract<47:40>(v18955)
  t699 = extract<39:32>(v18955)
  t700 = extract<31:24>(v18955)
  t701 = extract<23:16>(v18955)
  t702 = extract<15:8>(v18955)
  t703 = extract<63:56>(v19034)
  t704 = extract<55:48>(v19034)
  t705 = extract<47:40>(v19034)
  t706 = extract<39:32>(v19034)
  t707 = extract<31:24>(v19034)
  t708 = extract<23:16>(v19034)
  t709 = extract<15:8>(v19034)
  t710 = extract<63:56>(v19416)
  t711 = extract<55:48>(v19416)
  t712 = extract<47:40>(v19416)
  t713 = extract<39:32>(v19416)
  t714 = extract<31:24>(v19416)
  t715 = extract<23:16>(v19416)
  t716 = extract<15:8>(v19416)
  t717 = extract<63:56>(v20161)
  t718 = extract<55:48>(v20161)
  t719 = extract<47:40>(v20161)
  t720 = extract<39:32>(v20161)
  t721 = extract<31:24>(v20161)
  t722 = extract<23:16>(v20161)
  t723 = extract<15:8>(v20161)
  t724 = extract<63:56>(v20198)
  t725 = extract<55:48>(v20198)
  t726 = extract<47:40>(v20198)
  t727 = extract<39:32>(v20198)
  t728 = extract<31:24>(v20198)
  t729 = extract<23:16>(v20198)
  t730 = extract<15:8>(v20198)
  t731 = extract<63:56>(v20453)
  t732 = extract<55:48>(v20453)
  t733 = extract<47:40>(v20453)
  t734 = extract<39:32>(v20453)
  t735 = extract<31:24>(v20453)
  t736 = extract<23:16>(v20453)
  t737 = extract<15:8>(v20453)
  t738 = extract<63:56>(v20357)
  t739 = extract<55:48>(v20357)
  t740 = extract<47:40>(v20357)
  t741 = extract<39:32>(v20357)
  t742 = extract<31:24>(v20357)
  t743 = extract<23:16>(v20357)
  t744 = extract<15:8>(v20357)
  t745 = extract<63:56>(v20722)
  t746 = extract<55:48>(v20722)
  t747 = extract<47:40>(v20722)
  t748 = extract<39:32>(v20722)
  t749 = extract<31:24>(v20722)
  t750 = extract<23:16>(v20722)
  t751 = extract<15:8>(v20722)
  t752 = extract<63:56>(v21140)
  t753 = extract<55:48>(v21140)
  t754 = extract<47:40>(v21140)
  t755 = extract<39:32>(v21140)
  t756 = extract<31:24>(v21140)
  t757 = extract<23:16>(v21140)
  t758 = extract<15:8>(v21140)
  t759 = extract<63:56>(v21144)
  t760 = extract<55:48>(v21144)
  t761 = extract<47:40>(v21144)
  t762 = extract<39:32>(v21144)
  t763 = extract<31:24>(v21144)
  t764 = extract<23:16>(v21144)
  t765 = extract<15:8>(v21144)
  t766 = extract<63:56>(v21160)
  t767 = extract<55:48>(v21160)
  t768 = extract<47:40>(v21160)
  t769 = extract<39:32>(v21160)
  t770 = extract<31:24>(v21160)
  t771 = extract<23:16>(v21160)
  t772 = extract<15:8>(v21160)
  t773 = extract<63:56>(v21118)
  t774 = extract<55:48>(v21118)
  t775 = extract<47:40>(v21118)
  t776 = extract<39:32>(v21118)
  t777 = extract<31:24>(v21118)
  t778 = extract<23:16>(v21118)
  t779 = extract<15:8>(v21118)
  t780 = extract<63:56>(v21174)
  t781 = extract<55:48>(v21174)
  t782 = extract<47:40>(v21174)
  t783 = extract<39:32>(v21174)
  t784 = extract<31:24>(v21174)
  t785 = extract<23:16>(v21174)
  t786 = extract<15:8>(v21174)
  t787 = extract<63:56>(v21152)
  t788 = extract<55:48>(v21152)
  t789 = extract<47:40>(v21152)
  t790 = extract<39:32>(v21152)
  t791 = extract<31:24>(v21152)
  t792 = extract<23:16>(v21152)
  t793 = extract<15:8>(v21152)
  t794 = extract<7:0>(v21371)
  t795 = (0x2 * extract<7:0>(v21371))
  t796 = (0x3 * extract<7:0>(v21371))
  t797 = (0x4 * extract<7:0>(v21371))
  t798 = (0x5 * extract<7:0>(v21371))
  t799 = (0x6 * extract<7:0>(v21371))
  t800 = (0x7 * extract<7:0>(v21371))
  t801 = (0x8 * extract<7:0>(v21371))
  t802 = (0x9 * extract<7:0>(v21371))
  t803 = (0xa * extract<7:0>(v21371))
  t804 = (0xb * extract<7:0>(v21371))
  t805 = (0xc * extract<7:0>(v21371))
  t806 = (0xd * extract<7:0>(v21371))
  t807 = (0xe * extract<7:0>(v21371))
  t808 = (0xf * extract<7:0>(v21371))
  t809 = (0x10 * extract<7:0>(v21371))
  t810 = (0x11 * extract<7:0>(v21371))
  t811 = (0x12 * extract<7:0>(v21371))
  t812 = (0x13 * extract<7:0>(v21371))
  t813 = (0x14 * extract<7:0>(v21371))
  t814 = (0x15 * extract<7:0>(v21371))
  t815 = (0x16 * extract<7:0>(v21371))
  t816 = (0x17 * extract<7:0>(v21371))
  t817 = (0x18 * extract<7:0>(v21371))
  t818 = (0x19 * extract<7:0>(v21371))
  t819 = (0x1a * extract<7:0>(v21371))
  t820 = (0x1b * extract<7:0>(v21371))
  t821 = (0x1c * extract<7:0>(v21371))
  t822 = (0x1d * extract<7:0>(v21371))
  t823 = (0x1e * extract<7:0>(v21371))
  t824 = (0x1f * extract<7:0>(v21371))
  t825 = (0x20 * extract<7:0>(v21371))
  t826 = (0x21 * extract<7:0>(v21371))
  t827 = (0x22 * extract<7:0>(v21371))
  t828 = (0x23 * extract<7:0>(v21371))
  t829 = (0x24 * extract<7:0>(v21371))
  t830 = (0x25 * extract<7:0>(v21371))
  t831 = (0x26 * extract<7:0>(v21371))
  t832 = (0x27 * extract<7:0>(v21371))
  t833 = (0x28 * extract<7:0>(v21371))
  t834 = (0x29 * extract<7:0>(v21371))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1809fb894: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180b73d88: mov rbp, rsp
    rbp = v2770;

    // 0x180b73d92: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180b73dd6: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x180b73e21: mov rax, r13
    rax = v2944;

    // 0x180b73e34: imul rcx, rdx
    rcx = v2964;

    // 0x180b73e7c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x180b73e8e: mov r9, rax
    r9 = v3063;

    // 0x180b73e91: mov rdx, rax
    rdx = v3063;

    // 0x180b73e94: xor r9, rsi
    r9 = v3065;

    // 0x180b73e9e: mov r8, rdi
    r8 = v2792;

    // 0x180b73ead: mov rax, r9
    rax = v3078;

    // 0x180b73eb6: mov rdi, r9
    rdi = v3078;

    // 0x180b73ebf: shr rdi, cl
    rdi = v3125;

    // 0x180b73ecc: mov r11, rdx
    r11 = v3069;

    // 0x180b73ecf: xor r11, r10
    r11 = v3141;

    // 0x180b73ed6: mov rax, r11
    rax = v3152;

    // 0x180b73ee6: mov rsi, r11
    rsi = v3152;

    // 0x180b73f2d: mov r9, rdx
    r9 = v3069;

    // 0x180b73f30: xor r9, rsi
    r9 = v3254;

    // 0x180b73f37: mov rax, r9
    rax = v3276;

    // 0x180b73f47: mov r10, r9
    r10 = v3276;

    // 0x180b73f8e: mov r9, rdx
    r9 = v3069;

    // 0x180b73f91: xor r9, rsi
    r9 = v3382;

    // 0x180b73f98: mov rax, r9
    rax = v3393;

    // 0x180b73fa1: mov r10, r9
    r10 = v3393;

    // 0x180b73feb: mov r9, rdx
    r9 = v3494;

    // 0x180b73ffe: mov rax, r9
    rax = v3507;

    // 0x180b74006: mov r10, r9
    r10 = v3507;

    // 0x180b7401c: mov r11, rdx
    r11 = v3494;

    // 0x180b74026: mov rax, r11
    rax = v3568;

    // 0x180b74031: mov r9, r11
    r9 = v3568;

    // 0x180b74041: xor r9, r11
    r9 = v3568;

    // 0x180b7404b: mov rdi, r10
    rdi = v3608;

    // 0x180b74074: mov r9, rdx
    r9 = v3494;

    // 0x180b7407e: mov rax, r9
    rax = v3670;

    // 0x180b74089: mov r10, r9
    r10 = v3670;

    // 0x180b74095: xor r10, r9
    r10 = v3670;

    // 0x180b740d2: mov rax, rdx
    rax = v3771;

    // 0x180b740da: mov r10, rdx
    r10 = v3771;

    // 0x180b740fd: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180b74108: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180b74120: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180b7412c: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180b74150: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180b7415c: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180b7416b: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x180b7417a: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x180b74189: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180b74198: mov rax, qword ptr [r12 + 0x120]
    rax = v2058;

    // 0x180b741f2: mov rcx, qword ptr [rbp - 0x138]
    rcx = v3014;

    // 0x180b7420a: mov rax, qword ptr [rbp - 0x128]
    rax = v3481;

    // 0x180b74211: or rax, qword ptr [rbp - 0x140]
    rax = v4085;

    // 0x180b74218: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3241;

    // 0x180b74222: mov rcx, qword ptr [rbp - 0x120]
    rcx = v3369;

    // 0x180b7422c: mov r15, qword ptr [rbp - 0x38]
    r15 = v2792;

    // 0x180b74233: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3050;

    // 0x180b74242: mov r14, rdi
    r14 = v4116;

    // 0x180b7425b: or rcx, rdx
    rcx = v4105;

    // 0x180b74268: mov rax, rcx
    rax = v4181;

    // 0x180b7426b: mul rdx
    rax = v4188;

    // 0x180b7426e: mov r9, rax
    r9 = v4192;

    // 0x180b74271: mov r10, rdx
    r10 = v4193;

    // 0x180b7427e: imul rax, rcx
    rax = v4201;

    // 0x180b74282: add r10, rax
    r10 = v4203;

    // 0x180b7428f: imul rsi, rcx
    rsi = v4215;

    // 0x180b7429d: mov rax, rcx
    rax = v4181;

    // 0x180b742a0: mul rdx
    rax = v4221;

    // 0x180b742a3: add rdx, rsi
    rdx = v4217;

    // 0x180b742b3: mov rsi, rax
    rsi = v4240;

    // 0x180b742de: mov r8, rax
    r8 = v4284;

    // 0x180b74309: mov rcx, r13
    rcx = v2944;

    // 0x180b74326: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v2863;

    // 0x180b74333: mov r9, rcx
    r9 = v4367;

    // 0x180b74353: mov r8, qword ptr [rbp - 0x20]
    r8 = v2929;

    // 0x180b74357: imul rdx, r8
    rdx = v4347;

    // 0x180b74368: mov rbx, r15
    rbx = v4112;

    // 0x180b743c4: imul rcx, r8
    rcx = v4537;

    // 0x180b74403: add rax, rsi
    rax = v4606;

    // 0x180b7443a: mov r8, rdi
    r8 = v4357;

    // 0x180b744a3: add rsi, rdx
    rsi = v4792;

    // 0x180b744c8: mov r12, r15
    r12 = v4112;

    // 0x180b744de: imul rdx, qword ptr [rbp - 0x50]
    rdx = v4856;

    // 0x180b7451d: imul rsi, qword ptr [rbp - 0x60]
    rsi = v4895;

    // 0x180b74590: add rsi, r15
    rsi = v5063;

    // 0x180b74593: mov rdi, rsi
    rdi = v5065;

    // 0x180b74596: sub rsi, rdx
    rsi = v5065;

    // 0x180b745a7: mov r8, r15
    r8 = v4981;

    // 0x180b745b4: mov r13, r15
    r13 = v4981;

    // 0x180b745bb: mov rcx, r15
    rcx = v4981;

    // 0x180b745f9: mov r11, qword ptr [rbp - 0x48]
    r11 = v4827;

    // 0x180b74617: mov rsi, r15
    rsi = v4981;

    // 0x180b7462b: lea r9, [r15 + rsi]
    r9 = v5259;

    // 0x180b74643: mov r9, rsi
    r9 = v5276;

    // 0x180b74646: sub rsi, r8
    rsi = v5276;

    // 0x180b746aa: mov rcx, r12
    rcx = v4837;

    // 0x180b746ad: mov r12, r11
    r12 = v5226;

    // 0x180b746ca: mov rax, r15
    rax = v4981;

    // 0x180b746d0: mov r10, qword ptr [rbp - 0x70]
    r10 = v5043;

    // 0x180b746d8: lea rax, [r15 + rdx]
    rax = v5450;

    // 0x180b746dc: mov r8, rax
    r8 = v5465;

    // 0x180b746df: sub rax, rsi
    rax = v5465;

    // 0x180b746f3: mov r11, qword ptr [rbp - 0x68]
    r11 = v5127;

    // 0x180b74756: mov r12, r10
    r12 = v5461;

    // 0x180b74763: lea r9, [r15 + rsi]
    r9 = v5620;

    // 0x180b74767: mov r10, r9
    r10 = v5622;

    // 0x180b7476a: sub r9, rdx
    r9 = v5622;

    // 0x180b747c1: mov rbx, qword ptr [rbp - 0x48]
    rbx = v4827;

    // 0x180b747e2: mov rax, r12
    rax = v5618;

    // 0x180b747f3: lea r8, [r15 + rdi]
    r8 = v5785;

    // 0x180b747f7: mov r9, r8
    r9 = v5787;

    // 0x180b747fa: sub r8, rsi
    r8 = v5787;

    // 0x180b74811: mov r12, r11
    r12 = v5490;

    // 0x180b74848: mov r14, rbx
    r14 = v5752;

    // 0x180b74865: mov r8, r15
    r8 = v4981;

    // 0x180b7486f: add rsi, r15
    rsi = v5915;

    // 0x180b74872: mov r9, rsi
    r9 = v5928;

    // 0x180b74875: sub rsi, r8
    rsi = v5928;

    // 0x180b74878: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3050;

    // 0x180b748ae: mov rax, qword ptr [rbp - 0x40]
    rax = v5634;

    // 0x180b748e6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x180b748f0: mov r12, r14
    r12 = v5895;

    // 0x180b7490a: mov rsi, r15
    rsi = v4981;

    // 0x180b74910: mov r8, qword ptr [rbp - 0x70]
    r8 = v5043;

    // 0x180b74918: lea rsi, [r15 + rdx]
    rsi = v6117;

    // 0x180b7491c: mov rbx, rsi
    rbx = v6132;

    // 0x180b7491f: sub rsi, r8
    rsi = v6132;

    // 0x180b74937: mov rdi, qword ptr [rbp - 0x68]
    rdi = v5127;

    // 0x180b74996: mov rbx, rax
    rbx = v6290;

    // 0x180b749a3: mov rsi, r15
    rsi = v4981;

    // 0x180b749a9: mov r14, qword ptr [rbp - 0x70]
    r14 = v5043;

    // 0x180b749b1: lea rsi, [r15 + r8]
    rsi = v6300;

    // 0x180b749b5: mov r11, rsi
    r11 = v6315;

    // 0x180b749b8: sub rsi, r10
    rsi = v6315;

    // 0x180b749bb: mov r13, qword ptr [rbp - 0x10]
    r13 = v3050;

    // 0x180b749d4: mov rax, rdi
    rax = v6168;

    // 0x180b749f2: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5118;

    // 0x180b74a22: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x180b74a2c: mov rdi, r12
    rdi = v6105;

    // 0x180b74a3c: mov rbx, r8
    rbx = v6479;

    // 0x180b74a49: mov r10, r15
    r10 = v4981;

    // 0x180b74a50: mov r8, r15
    r8 = v4981;

    // 0x180b74a5a: mov r15, r14
    r15 = v6311;

    // 0x180b74a5d: add rsi, r10
    rsi = v6489;

    // 0x180b74a60: mov r10, rsi
    r10 = v6517;

    // 0x180b74a63: sub rsi, r8
    rsi = v6517;

    // 0x180b74a80: mov r14, rax
    r14 = v6353;

    // 0x180b74a9d: mov rax, qword ptr [rbp - 0x28]
    rax = v5948;

    // 0x180b74aaf: mov rbx, r11
    rbx = v6403;

    // 0x180b74ad4: mov rcx, rdi
    rcx = v6475;

    // 0x180b74ae7: mov r10, rdi
    r10 = v6687;

    // 0x180b74af4: mov rax, qword ptr [rbp - 0x58]
    rax = v4981;

    // 0x180b74af8: mov rsi, rax
    rsi = v6699;

    // 0x180b74b02: mov r12, r15
    r12 = v6515;

    // 0x180b74b05: lea rsi, [rax + rdi]
    rsi = v6697;

    // 0x180b74b09: mov r9, rsi
    r9 = v6714;

    // 0x180b74b0c: sub rsi, r8
    rsi = v6714;

    // 0x180b74b0f: mov r11, qword ptr [rbp - 0x10]
    r11 = v3050;

    // 0x180b74b48: mov r9, rbx
    r9 = v6626;

    // 0x180b74b68: mov r15, qword ptr [rbp - 0x38]
    r15 = v2792;

    // 0x180b74b6f: mov rax, rcx
    rax = v6675;

    // 0x180b74b82: imul rcx, qword ptr [rbp - 0x60]
    rcx = v6863;

    // 0x180b74bb1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v4981;

    // 0x180b74bc6: add r14, rdi
    r14 = v6923;

    // 0x180b74bc9: mov r8, r14
    r8 = v6925;

    // 0x180b74bcc: sub r14, rsi
    r14 = v6925;

    // 0x180b74bf8: mov rcx, qword ptr [rbp - 0x68]
    rcx = v5127;

    // 0x180b74c15: mov rax, qword ptr [rbp - 0x18]
    rax = v6144;

    // 0x180b74c1d: mov rdx, r10
    rdx = v6943;

    // 0x180b74c2b: sub r14, rdi
    r14 = v7015;

    // 0x180b74c3e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4827;

    // 0x180b74c63: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4666;

    // 0x180b74ca0: mov rax, qword ptr [rbp - 0x148]
    rax = v3884;

    // 0x180b74cb4: mov r12, qword ptr [rbp - 0x110]
    r12 = v3962;

    // 0x180b74cbb: mov r8, r12
    r8 = v7224;

    // 0x180b74cbe: xor r8, rcx
    r8 = t1;

    // 0x180b74cc1: imul r8, rcx
    r8 = t2;

    // 0x180b74cce: mov r9, r8
    r9 = v7235;

    // 0x180b74cd3: shr r9, cl
    r9 = t3;

    // 0x180b74cd9: mov rsi, r8
    rsi = v7235;

    // 0x180b74cdc: shr rsi, 0x20
    rsi = t4;

    // 0x180b74ce0: mov ecx, r9d
    rcx = t5;

    // 0x180b74ce3: shr rsi, cl
    rsi = t6;

    // 0x180b74cf0: mov r15, r12
    r15 = v7224;

    // 0x180b74cf3: mov r10, r12
    r10 = v7224;

    // 0x180b74cf6: xor r15, r11
    r15 = t7;

    // 0x180b74cf9: imul r15, r11
    r15 = t8;

    // 0x180b74cfd: mov r9, r15
    r9 = v7307;

    // 0x180b74d02: shr r9, cl
    r9 = t9;

    // 0x180b74d12: mov r12, r15
    r12 = v7307;

    // 0x180b74d15: shr r12, 0x20
    r12 = t10;

    // 0x180b74d19: mov ecx, r9d
    rcx = t11;

    // 0x180b74d1c: shr r12, cl
    r12 = t12;

    // 0x180b74d1f: xor rsi, r8
    rsi = t13;

    // 0x180b74d2c: imul rsi, rax
    rsi = t14;

    // 0x180b74d34: xor r12, r15
    r12 = t15;

    // 0x180b74d41: mov r15, r10
    r15 = v7298;

    // 0x180b74d44: mov rsi, r10
    rsi = v7298;

    // 0x180b74d47: xor rsi, rax
    rsi = t16;

    // 0x180b74d4a: imul rsi, rax
    rsi = t17;

    // 0x180b74d4e: mov r9, rsi
    r9 = v7395;

    // 0x180b74d53: shr r9, cl
    r9 = t18;

    // 0x180b74d56: imul r12, r11
    r12 = t19;

    // 0x180b74d5a: mov r8, rsi
    r8 = v7395;

    // 0x180b74d5d: shr r8, 0x20
    r8 = t20;

    // 0x180b74d61: mov ecx, r9d
    rcx = t21;

    // 0x180b74d64: shr r8, cl
    r8 = t22;

    // 0x180b74d67: xor r8, rsi
    r8 = t23;

    // 0x180b74d6a: imul r8, rax
    r8 = t24;

    // 0x180b74d6e: xor r8, r12
    r8 = t25;

    // 0x180b74d7b: xor r10, rax
    r10 = t26;

    // 0x180b74d7e: imul r10, rax
    r10 = t27;

    // 0x180b74d82: mov r9, r10
    r9 = v7460;

    // 0x180b74d87: shr r9, cl
    r9 = t28;

    // 0x180b74d94: xor rsi, r8
    rsi = t29;

    // 0x180b74d97: mov r8, r10
    r8 = v7460;

    // 0x180b74d9a: shr r8, 0x20
    r8 = t30;

    // 0x180b74d9e: mov ecx, r9d
    rcx = t31;

    // 0x180b74da1: shr r8, cl
    r8 = t32;

    // 0x180b74da4: xor r8, r10
    r8 = t33;

    // 0x180b74da7: imul r8, rax
    r8 = t34;

    // 0x180b74dab: xor r8, r12
    r8 = t35;

    // 0x180b74db8: xor rcx, r8
    rcx = t36;

    // 0x180b74dbb: mov rax, qword ptr [rbp - 0x10]
    rax = v3050;

    // 0x180b74dc3: add r14, qword ptr [rbp - 0x58]
    r14 = v4981;

    // 0x180b74dc7: mov r8, qword ptr [rbp - 0x28]
    r8 = v7105;

    // 0x180b74dd3: mov r8, qword ptr [rbp - 0x18]
    r8 = v7184;

    // 0x180b74ddf: mov r11, qword ptr [rbp - 0x38]
    r11 = v2792;

    // 0x180b74e03: mov rdi, qword ptr [rbp - 0x48]
    rdi = v7360;

    // 0x180b74e07: xor rdi, r12
    rdi = t37;

    // 0x180b74e18: add rax, rdi
    rax = t38;

    // 0x180b74e24: or rcx, rsi
    rcx = t39;

    // 0x180b74e27: sete al
    rax = t40;

    // 0x180b74e34: xor r15, rsi
    r15 = t41;

    // 0x180b74e37: imul r15, rsi
    r15 = t42;

    // 0x180b74e3b: mov r9, r15
    r9 = v7685;

    // 0x180b74e40: shr r9, cl
    r9 = t43;

    // 0x180b74e4a: mov rdx, qword ptr [rbp - 0x40]
    rdx = v6329;

    // 0x180b74e4e: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6438;

    // 0x180b74e59: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v6535;

    // 0x180b74e64: mov rdi, rcx
    rdi = v7700;

    // 0x180b74e67: mov rdx, r15
    rdx = v7685;

    // 0x180b74e6a: shr rdx, 0x20
    rdx = t44;

    // 0x180b74e6e: mov ecx, r9d
    rcx = t45;

    // 0x180b74e71: shr rdx, cl
    rdx = t46;

    // 0x180b74e74: mov rcx, qword ptr [rbp - 0x178]
    rcx = v6728;

    // 0x180b74e7f: xor rdx, r15
    rdx = t47;

    // 0x180b74e82: imul rdx, rsi
    rdx = t48;

    // 0x180b74e86: xor rdx, r12
    rdx = t49;

    // 0x180b74e98: sete sil
    rsi = t50;

    // 0x180b74eaa: mov r12, qword ptr [rbp - 0x118]
    r12 = v3069;

    // 0x180b74eb1: mov r8, r12
    r8 = v7814;

    // 0x180b74eb4: xor r8, rsi
    r8 = v7812;

    // 0x180b74ebb: mov r15, r11
    r15 = v7578;

    // 0x180b74ec7: mov r9, r8
    r9 = v7825;

    // 0x180b74ecf: mov rcx, qword ptr [rbp - 0x170]
    rcx = v6945;

    // 0x180b74ed6: mov rdi, qword ptr [rbp - 0x168]
    rdi = v6964;

    // 0x180b74ee1: mov rdi, r8
    rdi = v7825;

    // 0x180b74ef8: mov rbx, r12
    rbx = v7814;

    // 0x180b74efb: mov r14, r12
    r14 = v7814;

    // 0x180b74efe: xor rbx, r11
    rbx = v7892;

    // 0x180b74f05: mov r9, rbx
    r9 = v7905;

    // 0x180b74f0d: mov rcx, qword ptr [rbp - 0x28]
    rcx = v7546;

    // 0x180b74f11: mov r12, qword ptr [rbp - 0x30]
    r12 = v7150;

    // 0x180b74f20: mov r13, qword ptr [rbp - 0x40]
    r13 = v7799;

    // 0x180b74f24: and r13d, eax
    r13 = t51;

    // 0x180b74f2b: mov rax, rbx
    rax = v7905;

    // 0x180b74f38: xor rdi, r8
    rdi = v7825;

    // 0x180b74f3f: xor rax, rbx
    rax = v7905;

    // 0x180b74f4c: mov r8, r14
    r8 = v7896;

    // 0x180b74f4f: xor r8, rsi
    r8 = v7990;

    // 0x180b74f56: mov r9, r8
    r9 = v8001;

    // 0x180b74f65: mov r11, r8
    r11 = v8001;

    // 0x180b74f96: mov r8, qword ptr [rbp - 0x158]
    r8 = v7641;

    // 0x180b74f9d: imul r8, r13
    r8 = t52;

    // 0x180b74fa4: mov r12, r15
    r12 = v7829;

    // 0x180b74fa7: mov rbx, qword ptr [rbp - 0x50]
    rbx = v2893;

    // 0x180b74fbe: sub r11, r8
    r11 = t53;

    // 0x180b74fc1: mov r15, r8
    r15 = v8083;

    // 0x180b74fc4: imul r11, rsi
    r11 = v8113;

    // 0x180b74fd8: mov r8, r14
    r8 = v7896;

    // 0x180b74fdb: xor r8, rsi
    r8 = v8136;

    // 0x180b74fe2: mov r9, r8
    r9 = v8147;

    // 0x180b74fea: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7563;

    // 0x180b74ff9: mov r10, r8
    r10 = v8147;

    // 0x180b75024: mov r8, rcx
    r8 = v8233;

    // 0x180b75031: mov rsi, r14
    rsi = v7896;

    // 0x180b75034: xor rsi, rax
    rsi = v8237;

    // 0x180b7503b: mov r9, rsi
    r9 = v8248;

    // 0x180b75043: mov rcx, qword ptr [rbp - 0x160]
    rcx = v7604;

    // 0x180b75053: mov r10, rsi
    r10 = v8248;

    // 0x180b75078: add r11, r15
    r11 = t54;

    // 0x180b7507b: mov rcx, r10
    rcx = v8316;

    // 0x180b7507e: sub rcx, r11
    rcx = t55;

    // 0x180b7508b: add rax, rcx
    rax = t56;

    // 0x180b75092: add rax, r11
    rax = v8334;

    // 0x180b75098: mov r15, qword ptr [rbp - 0x60]
    r15 = v2850;

    // 0x180b750a9: sub rdi, rax
    rdi = t57;

    // 0x180b750b3: imul rdi, rcx
    rdi = v8387;

    // 0x180b750b7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3351;

    // 0x180b750d2: mov r8, r14
    r8 = v7896;

    // 0x180b750d5: xor r8, rsi
    r8 = v8423;

    // 0x180b750dc: mov rdx, r8
    rdx = v8434;

    // 0x180b750eb: mov r9, r8
    r9 = v8434;

    // 0x180b750fa: mov r10, qword ptr [rbp - 0x80]
    r10 = v3468;

    // 0x180b75116: mov rcx, r9
    rcx = v8496;

    // 0x180b75119: sub rcx, rax
    rcx = t58;

    // 0x180b7511c: sub rcx, rdi
    rcx = t59;

    // 0x180b75129: add r11, rcx
    r11 = t60;

    // 0x180b7513a: mov r14, qword ptr [rbp - 0x10]
    r14 = v3050;

    // 0x180b7514b: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v3494;

    // 0x180b75159: mov rdx, r9
    rdx = v8573;

    // 0x180b7515c: mov cl, byte ptr [rbp - 3]
    rcx = t61;

    // 0x180b7516c: mov r13, r9
    r13 = v8573;

    // 0x180b7516f: mov r14, r9
    r14 = v8573;

    // 0x180b7517b: mov r9, qword ptr [rbp - 0x78]
    r9 = v4072;

    // 0x180b75182: xor r13, r14
    r13 = v8601;

    // 0x180b7519b: mov r8, r10
    r8 = v8478;

    // 0x180b7519e: lea rcx, [rdi + r11]
    rcx = v8408;

    // 0x180b751a2: add rcx, rax
    rcx = t62;

    // 0x180b751a5: mov rdx, r13
    rdx = v8639;

    // 0x180b751a8: sub rdx, rax
    rdx = t63;

    // 0x180b751ab: sub rdx, rdi
    rdx = t64;

    // 0x180b751ae: sub rdx, r11
    rdx = v8683;

    // 0x180b751bb: sub rax, rcx
    rax = t65;

    // 0x180b751c5: mov rdi, rsi
    rdi = v8709;

    // 0x180b751cc: sub rdx, rax
    rdx = v8691;

    // 0x180b751d9: add rsi, rdx
    rsi = t66;

    // 0x180b751dc: add rcx, qword ptr [rbp - 0x150]
    rcx = t67;

    // 0x180b751e3: add rcx, rax
    rcx = v8746;

    // 0x180b751f0: add rax, rcx
    rax = t68;

    // 0x180b751f7: mov rbx, r9
    rbx = v8621;

    // 0x180b751fe: add rax, rsi
    rax = v8764;

    // 0x180b75205: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3858;

    // 0x180b7520c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4307;

    // 0x180b75217: mov rax, qword ptr [rbp - 0x180]
    rax = v4284;

    // 0x180b75228: add rdx, rsi
    rdx = v8812;

    // 0x180b7522b: add rdx, qword ptr [rbp - 0x188]
    rdx = v4388;

    // 0x180b7524a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v4981;

    // 0x180b75251: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5043;

    // 0x180b75263: lea r11, [rdx + rcx]
    r11 = v8878;

    // 0x180b75267: mov rdx, r11
    rdx = v8880;

    // 0x180b7526a: sub r11, rax
    r11 = v8880;

    // 0x180b75281: mov rax, qword ptr [rbp - 0x68]
    rax = v5127;

    // 0x180b7528d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5118;

    // 0x180b752a9: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3871;

    // 0x180b752b0: sub r11, rsi
    r11 = t69;

    // 0x180b752b3: add r11, rcx
    r11 = t70;

    // 0x180b752c0: mov r9, r12
    r9 = v8089;

    // 0x180b752da: mov rdx, rcx
    rdx = v9023;

    // 0x180b752e1: mov r12, qword ptr [rbp - 0x98]
    r12 = v8093;

    // 0x180b752e8: imul r11, r12
    r11 = v8994;

    // 0x180b752f6: imul r10, rsi
    r10 = t71;

    // 0x180b752fa: sub r10, r11
    r10 = t72;

    // 0x180b75309: mov r15, qword ptr [rbp - 0x30]
    r15 = v8287;

    // 0x180b75311: add r10, r11
    r10 = v9046;

    // 0x180b75314: lea rax, [r10 + rsi]
    rax = t73;

    // 0x180b75318: neg r10
    r10 = t74;

    // 0x180b7531b: mov rcx, r10
    rcx = v9104;

    // 0x180b7531e: sub rcx, rsi
    rcx = t75;

    // 0x180b7532f: add rdx, rcx
    rdx = v9114;

    // 0x180b75332: add rsi, rcx
    rsi = v9114;

    // 0x180b75335: mov r13, qword ptr [rbp - 0x18]
    r13 = v8395;

    // 0x180b75339: imul rdx, r13
    rdx = v9128;

    // 0x180b7533d: add rax, rdx
    rax = t76;

    // 0x180b75340: sub rsi, rdx
    rsi = t77;

    // 0x180b75343: sub r10, rdx
    r10 = t78;

    // 0x180b75346: mov rdx, r8
    rdx = v8661;

    // 0x180b75351: add rax, rsi
    rax = v9150;

    // 0x180b75354: sub r10, rsi
    r10 = v9166;

    // 0x180b75357: or rbx, rdi
    rbx = v8715;

    // 0x180b75365: add r10, rax
    r10 = v9191;

    // 0x180b75372: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3910;

    // 0x180b75381: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v3897;

    // 0x180b7539e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v4145;

    // 0x180b753a5: or rdi, r11
    rdi = v9274;

    // 0x180b753a8: imul rsi, rdi
    rsi = v9255;

    // 0x180b753ac: imul rdi, r8
    rdi = v9243;

    // 0x180b753c4: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3923;

    // 0x180b753cb: mov rdi, qword ptr [rbp - 0x1b0]
    rdi = v4367;

    // 0x180b753d2: sub rdi, rsi
    rdi = t79;

    // 0x180b753d5: imul rdi, r12
    rdi = v9340;

    // 0x180b753e3: imul rax, rsi
    rax = t80;

    // 0x180b753e7: sub rax, rdi
    rax = t81;

    // 0x180b753ee: add rax, rdi
    rax = v9348;

    // 0x180b753f1: mov rcx, rdx
    rcx = v9174;

    // 0x180b753f4: or rcx, r13
    rcx = v9144;

    // 0x180b753f7: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3845;

    // 0x180b753fe: sub rdx, rax
    rdx = t82;

    // 0x180b75401: sub rdx, rsi
    rdx = t83;

    // 0x180b75404: imul rdx, rcx
    rdx = v9397;

    // 0x180b75408: lea rcx, [rax + rsi]
    rcx = t84;

    // 0x180b7540c: add rcx, rdx
    rcx = t85;

    // 0x180b7540f: add rdx, rax
    rdx = t86;

    // 0x180b75412: neg rdx
    rdx = t87;

    // 0x180b75419: add rdx, rcx
    rdx = v9411;

    // 0x180b7542d: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2792;

    // 0x180b75458: mov rcx, qword ptr [rbp - 0x1d0]
    rcx = v3936;

    // 0x180b7545f: imul r15, rcx
    r15 = t88;

    // 0x180b75463: mov r8, qword ptr [rbp - 0xa8]
    r8 = v2863;

    // 0x180b7546e: sub rcx, r9
    rcx = t89;

    // 0x180b75480: or rbx, qword ptr [rbp - 0x30]
    rbx = v8287;

    // 0x180b7548e: lea rdx, [rcx + rsi]
    rdx = t90;

    // 0x180b7549a: sub rsi, rdx
    rsi = v9533;

    // 0x180b7549d: add rcx, rsi
    rcx = t91;

    // 0x180b754a0: add r15, rsi
    r15 = t92;

    // 0x180b754ba: sub r15, r8
    r15 = t93;

    // 0x180b754bd: sub r15, r12
    r15 = t94;

    // 0x180b754c0: add rdx, r9
    rdx = v9498;

    // 0x180b754c3: imul rdi, r13
    rdi = v9586;

    // 0x180b754ca: sub rcx, rdi
    rcx = t95;

    // 0x180b754cd: sub r15, rdi
    r15 = t96;

    // 0x180b754d3: mov r8, qword ptr [rbp - 0x80]
    r8 = v8661;

    // 0x180b754db: sub rcx, rax
    rcx = v9638;

    // 0x180b754de: sub r15, rax
    r15 = v9646;

    // 0x180b754e1: add rdx, rax
    rdx = v9654;

    // 0x180b754e9: sub r15, rcx
    r15 = v9676;

    // 0x180b754ec: add rdx, rcx
    rdx = v9684;

    // 0x180b754fc: mov rsi, qword ptr [rbp - 0x78]
    rsi = v8621;

    // 0x180b75504: add r12, r15
    r12 = v9714;

    // 0x180b75507: mov r13, qword ptr [rbp - 0x58]
    r13 = v4981;

    // 0x180b7550b: mov rax, r13
    rax = v9736;

    // 0x180b75511: mov r9, qword ptr [rbp - 0x70]
    r9 = v5043;

    // 0x180b75519: add r14, r13
    r14 = v8861;

    // 0x180b7551c: mov rcx, r14
    rcx = v9751;

    // 0x180b7551f: sub r14, rax
    r14 = v9751;

    // 0x180b7552f: mov r15, qword ptr [rbp - 0x68]
    r15 = v5127;

    // 0x180b7554c: mov rax, qword ptr [rbp - 0xa0]
    rax = v5118;

    // 0x180b75580: add rdx, qword ptr [rbp - 0x1d8]
    rdx = t97;

    // 0x180b75587: or r11, rsi
    r11 = v9274;

    // 0x180b7558a: imul r11, rdx
    r11 = v9880;

    // 0x180b7558e: add r11, rcx
    r11 = t98;

    // 0x180b755a8: mov rdx, qword ptr [rbp - 0x198]
    rdx = v5261;

    // 0x180b755af: mov rcx, rdx
    rcx = v9926;

    // 0x180b755b2: sub rdx, rax
    rdx = v9926;

    // 0x180b755bb: mov r9, rdx
    r9 = v9945;

    // 0x180b755be: mov rdi, qword ptr [rbp - 0x110]
    rdi = v3962;

    // 0x180b755c5: sub rdi, r13
    rdi = v9954;

    // 0x180b755c8: mov rax, rbx
    rax = v9526;

    // 0x180b755cb: mov r14, qword ptr [rbp - 0x18]
    r14 = v8395;

    // 0x180b755cf: or rax, r14
    rax = v9966;

    // 0x180b755d6: or rax, r8
    rax = v9968;

    // 0x180b755d9: imul rax, rdi
    rax = v9956;

    // 0x180b755fc: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2673;

    // 0x180b75603: mov r8, qword ptr [rbp - 0x28]
    r8 = v8789;

    // 0x180b7560a: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v8818;

    // 0x180b75615: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v8842;

    // 0x180b75624: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9298;

    // 0x180b7562f: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v9317;

    // 0x180b7563a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9439;

    // 0x180b75653: mov rsi, rcx
    rsi = v10038;

    // 0x180b75656: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v5118;

    // 0x180b7566f: mov rdx, rcx
    rdx = v10186;

    // 0x180b75680: mov rdx, rdi
    rdx = v9956;

    // 0x180b75686: add rax, r13
    rax = v9993;

    // 0x180b75689: sub rcx, rax
    rcx = t99;

    // 0x180b7568c: mov r9, qword ptr [rbp - 0x10]
    r9 = v8709;

    // 0x180b75694: add rax, rcx
    rax = v10211;

    // 0x180b75697: sub rdx, rcx
    rdx = v10203;

    // 0x180b7569a: mov r10, qword ptr [rbp - 0x78]
    r10 = v8621;

    // 0x180b756a2: add rdx, rax
    rdx = v10233;

    // 0x180b756ac: mov r11, rsi
    r11 = v10151;

    // 0x180b756af: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3369;

    // 0x180b756bc: mov rax, qword ptr [rbp - 0x140]
    rax = v2820;

    // 0x180b756c3: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5028;

    // 0x180b756cd: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3241;

    // 0x180b756db: mov r8, qword ptr [rbp - 0x118]
    r8 = v3069;

    // 0x180b756e2: mov rdx, qword ptr [rbp - 0x200]
    rdx = v3975;

    // 0x180b756e9: sub rdx, r8
    rdx = v10321;

    // 0x180b756ef: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v9207;

    // 0x180b756f6: or rax, rsi
    rax = v10333;

    // 0x180b756fd: add rax, r8
    rax = v10319;

    // 0x180b75719: mov rcx, qword ptr [rbp - 0x208]
    rcx = v3988;

    // 0x180b75720: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9023;

    // 0x180b75724: sub rdx, rcx
    rdx = t100;

    // 0x180b75727: imul rdx, r14
    rdx = v10375;

    // 0x180b7572b: sub rax, rcx
    rax = t101;

    // 0x180b7572e: sub rax, rdx
    rax = t102;

    // 0x180b7573b: add r14, rax
    r14 = t103;

    // 0x180b7573e: mov r12, qword ptr [rbp - 0x80]
    r12 = v8661;

    // 0x180b75746: add r14, rdx
    r14 = v10383;

    // 0x180b75749: add rcx, r14
    rcx = t104;

    // 0x180b7574c: neg r14
    r14 = t105;

    // 0x180b75753: add r14, rcx
    r14 = v10427;

    // 0x180b75756: mov rcx, qword ptr [rbp - 0x220]
    rcx = v4001;

    // 0x180b7575d: mov rsi, qword ptr [rbp - 0x1f0]
    rsi = v4263;

    // 0x180b75768: mov rax, qword ptr [rbp - 0x1e0]
    rax = v4240;

    // 0x180b75776: mov rdi, rdx
    rdi = v10466;

    // 0x180b75779: add rdi, rsi
    rdi = v10459;

    // 0x180b7577c: add rdi, qword ptr [rbp - 0x1e8]
    rdi = v4403;

    // 0x180b75794: lea r11, [rsi + r8]
    r11 = v10501;

    // 0x180b75798: imul r11, qword ptr [rbp - 0x20]
    r11 = v10509;

    // 0x180b757b9: add rax, rsi
    rax = v10501;

    // 0x180b757bc: add r13, rsi
    r13 = v10501;

    // 0x180b757bf: add rdx, rsi
    rdx = v10501;

    // 0x180b757d6: sub r13, rax
    r13 = v10559;

    // 0x180b757d9: sub rdx, rax
    rdx = v10567;

    // 0x180b757dc: add r11, rax
    r11 = v10583;

    // 0x180b757e3: sub rdx, r13
    rdx = v10595;

    // 0x180b757e6: add r11, r13
    r11 = v10611;

    // 0x180b757ed: add r11, rdx
    r11 = v10631;

    // 0x180b757f0: mov rax, qword ptr [rbp - 0x230]
    rax = v4027;

    // 0x180b757f7: mov r8, rax
    r8 = v10643;

    // 0x180b757fa: mov rsi, qword ptr [rbp - 0x1f8]
    rsi = v4426;

    // 0x180b7580e: mov r13, qword ptr [rbp - 0x238]
    r13 = v4014;

    // 0x180b75815: mov r15, r13
    r15 = v10659;

    // 0x180b7582b: mov rcx, qword ptr [rbp - 0x108]
    rcx = v2673;

    // 0x180b75839: or rbx, qword ptr [rbp - 0x60]
    rbx = v8892;

    // 0x180b75847: mov r14, rax
    r14 = v10643;

    // 0x180b7585b: add rdx, r9
    rdx = v10720;

    // 0x180b7585e: mov r14, r13
    r14 = v10659;

    // 0x180b75865: add r14, rdx
    r14 = v10724;

    // 0x180b75868: mov rdx, rbx
    rdx = v10702;

    // 0x180b7586b: imul rdx, r15
    rdx = v10681;

    // 0x180b7586f: imul rbx, r8
    rbx = v10673;

    // 0x180b75876: sbb r14, rdx
    r14 = v10738;

    // 0x180b75879: mov r13, rcx
    r13 = v10689;

    // 0x180b75899: mov r9, qword ptr [rbp - 0x80]
    r9 = v8661;

    // 0x180b758a5: sub r8, rax
    r8 = v10673;

    // 0x180b758a8: sbb r15, r14
    r15 = v10681;

    // 0x180b758b1: mov rsi, qword ptr [rbp - 0x228]
    rsi = v4163;

    // 0x180b758c0: add rax, qword ptr [rbp - 0x210]
    rax = v4455;

    // 0x180b758ce: mov r12, r13
    r12 = v10772;

    // 0x180b758d1: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10465;

    // 0x180b758e9: add rax, r8
    rax = v10867;

    // 0x180b75907: add rax, qword ptr [rbp - 0x48]
    rax = t106;

    // 0x180b7590b: mov rsi, qword ptr [rbp - 0x40]
    rsi = v7936;

    // 0x180b7590f: imul rax, rsi
    rax = t107;

    // 0x180b75913: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v8316;

    // 0x180b7591a: sub rdx, rax
    rdx = t108;

    // 0x180b75927: add rcx, rdx
    rcx = t109;

    // 0x180b7592a: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8287;

    // 0x180b75932: add rcx, rax
    rcx = v10979;

    // 0x180b75935: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v8496;

    // 0x180b7593c: sub rdx, rcx
    rdx = t110;

    // 0x180b75949: add rax, rdx
    rax = t111;

    // 0x180b75950: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8639;

    // 0x180b75957: sub rdx, rcx
    rdx = t112;

    // 0x180b7595a: add rcx, rax
    rcx = v11009;

    // 0x180b7595d: sub rdx, rax
    rdx = v11043;

    // 0x180b7596a: sub rax, rcx
    rax = t113;

    // 0x180b7596d: mov r10, qword ptr [rbp - 0x10]
    r10 = v8709;

    // 0x180b75975: sub rdx, rax
    rdx = v11059;

    // 0x180b75978: mov r8, rdx
    r8 = v11083;

    // 0x180b75985: add rdx, r8
    rdx = t114;

    // 0x180b75988: add rcx, qword ptr [rbp - 0x150]
    rcx = t115;

    // 0x180b7598f: add rcx, rax
    rcx = v11103;

    // 0x180b7599c: add rax, rcx
    rax = t116;

    // 0x180b7599f: mov r11, qword ptr [rbp - 0x78]
    r11 = v8621;

    // 0x180b759a7: add rax, rdx
    rax = v11121;

    // 0x180b759bb: imul rax, rsi
    rax = t117;

    // 0x180b759c9: imul rdx, rsi
    rdx = t118;

    // 0x180b759d7: add rcx, rdx
    rcx = t119;

    // 0x180b759da: imul rcx, qword ptr [rbp - 0x98]
    rcx = v11168;

    // 0x180b759e2: sub rdx, rcx
    rdx = t120;

    // 0x180b759ef: add rsi, rdx
    rsi = t121;

    // 0x180b759f6: sub rdx, rsi
    rdx = v11180;

    // 0x180b75a03: add rdi, rdx
    rdi = t122;

    // 0x180b75a06: imul rdi, qword ptr [rbp - 0x18]
    rdi = v11212;

    // 0x180b75a0b: sub rdx, rdi
    rdx = t123;

    // 0x180b75a18: add r8, rdx
    r8 = t124;

    // 0x180b75a1f: sub rdx, r8
    rdx = v11224;

    // 0x180b75a2c: add r9, rdx
    r9 = t125;

    // 0x180b75a33: sub rdx, r9
    rdx = v11246;

    // 0x180b75a40: add r10, rdx
    r10 = t126;

    // 0x180b75a47: add rax, qword ptr [rbp - 0x148]
    rax = t127;

    // 0x180b75a4e: add rax, rcx
    rax = t128;

    // 0x180b75a51: add rax, rsi
    rax = v11298;

    // 0x180b75a54: add rax, rdi
    rax = t129;

    // 0x180b75a57: add rax, r8
    rax = v11314;

    // 0x180b75a5a: add rax, r9
    rax = v11322;

    // 0x180b75a5d: add rax, r10
    rax = v11330;

    // 0x180b75a6a: add rcx, rax
    rcx = t130;

    // 0x180b75a6d: add rcx, qword ptr [rbp - 0x28]
    rcx = t131;

    // 0x180b75a78: pop rbp
    rbp = v2057;

    // 0x18039d7b5: mov rsp, r12
    rsp = v10887;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9229;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v10116;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v9728;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v9899;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v10255;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v10346;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v10447;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v10635;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1800117ed: mov rsi, r9
    rsi = v11418;

    // 0x1800117f0: mov rbx, r8
    rbx = v11396;

    // 0x1800117f3: mov rdi, rcx
    rdi = v11404;

    // 0x1800117f6: mov rax, qword ptr [rsp + 0x80]
    rax = v7536;

    // 0x18001181c: mov r15, rax
    r15 = v11554;

    // 0x180011823: mov r8, r15
    r8 = v11564;

    // 0x18001182a: mov rcx, r15
    rcx = v11564;

    // 0x180011848: xor r8, r15
    r8 = v11586;

    // 0x18001184f: xor r8, rax
    r8 = v11604;

    // 0x180011852: shl rbx, 0x34
    rbx = t132;

    // 0x180011856: or rbx, rdx
    rbx = t133;

    // 0x180011871: xor r11, rdx
    r11 = v11635;

    // 0x180011881: xor rcx, r10
    rcx = v11556;

    // 0x18001188f: mov r8, rsi
    r8 = v11548;

    // 0x180011898: mov rcx, rbx
    rcx = v11622;

    // 0x18001189b: mov rdx, rdi
    rdx = v11552;

    // 0x180291f30: mov rax, rcx
    rax = v11708;

    // 0x180011976: pop rbx
    rbx = v11424;

    // 0x180011977: pop rdi
    rdi = v11390;

    // 0x180011978: pop rsi
    rsi = v11432;

    // 0x180011979: pop r12
    r12 = v11426;

    // 0x18001197b: pop r14
    r14 = v11416;

    // 0x18001197d: pop r15
    r15 = v11412;

    // 0x180390143: pop rax
    rax = v11724;

    // 0x18039025e: pop rbx
    rbx = v11765;

    // 0x18039025f: pop rax
    rax = v11848;

    // 0x1803901b4: pop rax
    rax = v11975;

    // 0x1808fd0f9: mov rax, qword ptr [r12]
    rax = v12402;

    // 0x1804d5bfc: mov rbp, rsp
    rbp = v12495;

    // 0x1804d5c06: mov rsi, qword ptr [r12 + 0x38]
    rsi = v11701;

    // 0x1804d5c0b: mov r10, qword ptr [r12 + 0x198]
    r10 = v12456;

    // 0x1804d5c32: mov r8, rdx
    r8 = v12547;

    // 0x1804d5c35: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v12123;

    // 0x1804d5c47: mov rax, rcx
    rax = v12555;

    // 0x1804d5c4a: mov r9, rcx
    r9 = v12555;

    // 0x1804d5c61: imul rcx, r8
    rcx = v12588;

    // 0x1804d5c7c: mov rax, r9
    rax = v12565;

    // 0x1804d5c8f: imul rcx, r8
    rcx = v12648;

    // 0x1804d5cb8: mov r9, r10
    r9 = v12519;

    // 0x1804d5d14: mov r10, r12
    r10 = v12398;

    // 0x1804d5d2a: mov r8, r15
    r8 = v12896;

    // 0x1804d5d2d: xor r8, rsi
    r8 = v12898;

    // 0x1804d5d3d: mov rdx, r8
    rdx = v12909;

    // 0x1804d5d48: mov rax, r8
    rax = v12909;

    // 0x1804d5d5e: mov r11, r15
    r11 = v12896;

    // 0x1804d5d61: xor r11, r9
    r11 = v12966;

    // 0x1804d5d68: mov rdx, r11
    rdx = v12977;

    // 0x1804d5d77: mov r13, r11
    r13 = v12977;

    // 0x1804d5d97: mov r9, r15
    r9 = v12896;

    // 0x1804d5d9a: xor r9, r8
    r9 = v13039;

    // 0x1804d5da1: mov rdx, r9
    rdx = v13050;

    // 0x1804d5db9: mov rax, r9
    rax = v13050;

    // 0x1804d5dc5: xor rax, r9
    rax = v13050;

    // 0x1804d5dd9: mov r9, r15
    r9 = v12896;

    // 0x1804d5ddc: xor r9, r8
    r9 = v13114;

    // 0x1804d5de3: mov rdx, r9
    rdx = v13125;

    // 0x1804d5df8: mov rax, r9
    rax = v13125;

    // 0x1804d5e28: mov rax, qword ptr [r10]
    rax = v12435;

    // 0x1804d5e32: mov rax, qword ptr [r10 + 0x50]
    rax = v11959;

    // 0x1804d5e3d: mov rax, qword ptr [r10 + 0x78]
    rax = v11708;

    // 0x1804d5e48: mov rax, qword ptr [r10 + 0x80]
    rax = v11710;

    // 0x1804d5e56: mov rax, qword ptr [r10 + 0x88]
    rax = v11637;

    // 0x1804d5e64: mov rax, qword ptr [r10 + 0xb8]
    rax = v11777;

    // 0x1804d5e72: mov rax, qword ptr [r10 + 0x120]
    rax = v11771;

    // 0x1804d5e80: mov rax, qword ptr [r10 + 0x170]
    rax = v12136;

    // 0x1804d5e8e: mov rax, qword ptr [r10 + 0x190]
    rax = v11726;

    // 0x1804d5ea6: mov rax, qword ptr [rax + r14]
    rax = v3832;

    // 0x1804d5eb8: mov rax, qword ptr [rax + rdi]
    rax = v3832;

    // 0x1804d5ecc: mov rcx, qword ptr [rbp - 0x48]
    rcx = v12519;

    // 0x1804d5ee6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v12740;

    // 0x1804d5eea: imul rdx, rax
    rdx = v13424;

    // 0x1804d5f0d: mov r11, qword ptr [rbp - 0x20]
    r11 = v12549;

    // 0x1804d5f11: imul rcx, r11
    rcx = v13453;

    // 0x1804d5f93: mov rcx, rax
    rcx = v13688;

    // 0x1804d5f9e: mov rdi, rcx
    rdi = v13717;

    // 0x1804d5fb5: mov r8, rsi
    r8 = v13721;

    // 0x1804d602c: mov rax, rbx
    rax = v13908;

    // 0x1804d6176: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v13310;

    // 0x1804d617d: mov rax, rcx
    rax = v14505;

    // 0x1804d6180: and rax, rdx
    rax = t134;

    // 0x1804d6183: add r15, rcx
    r15 = v14505;

    // 0x1804d6186: and r15, rdx
    r15 = t135;

    // 0x1804d6189: shr rcx, 0x26
    rcx = t136;

    // 0x1804d6190: adc ecx, 0
    rcx = t137;

    // 0x1804d6193: shl rcx, 0x26
    rcx = t138;

    // 0x1804d619e: sub r15, rdi
    r15 = t139;

    // 0x1804d61a1: add r15, rcx
    r15 = t140;

    // 0x1804d61a4: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12517;

    // 0x1804d61af: mov rsi, rdx
    rsi = v14580;

    // 0x1804d61b6: imul r15, qword ptr [rbp - 0x10]
    r15 = v14572;

    // 0x1804d61bb: mov r14, qword ptr [rbp - 0x38]
    r14 = v13434;

    // 0x1804d61bf: sub r14, r15
    r14 = t141;

    // 0x1804d61c2: add r15, rdi
    r15 = t142;

    // 0x1804d61c5: imul r14, r11
    r14 = v14611;

    // 0x1804d61eb: mov rax, qword ptr [rbp - 0x28]
    rax = v13482;

    // 0x1804d61ef: mov rdx, qword ptr [rbp - 0x18]
    rdx = v13461;

    // 0x1804d61fa: mov r10, qword ptr [rbp - 0x58]
    r10 = v13338;

    // 0x1804d6203: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13695;

    // 0x1804d62bd: mov r8, qword ptr [rbp - 0x28]
    r8 = v13482;

    // 0x1804d62c1: mov r9, qword ptr [rbp - 0x18]
    r9 = v13461;

    // 0x1804d62d1: mov rsi, qword ptr [rbp - 0x70]
    rsi = v13710;

    // 0x1804d630f: mov r11, qword ptr [rbp - 0x48]
    r11 = v12519;

    // 0x1804d6316: mov r10, qword ptr [rbp - 0x50]
    r10 = v12689;

    // 0x1804d632a: mov r8, qword ptr [rbp - 0x10]
    r8 = v13411;

    // 0x1804d632e: imul rax, r8
    rax = v15231;

    // 0x1804d6332: mov r14, qword ptr [rbp - 0x38]
    r14 = v13434;

    // 0x1804d6336: mov rcx, r14
    rcx = v15245;

    // 0x1804d6346: mov rdi, qword ptr [rbp - 0x20]
    rdi = v12549;

    // 0x1804d634a: imul rcx, rdi
    rcx = v15249;

    // 0x1804d6394: mov rdx, r10
    rdx = v15219;

    // 0x1804d639a: imul rdx, r8
    rdx = v15369;

    // 0x1804d639e: mov rsi, r14
    rsi = v15245;

    // 0x1804d63a4: mov rcx, r15
    rcx = v15257;

    // 0x1804d63aa: imul rsi, rdi
    rsi = v15383;

    // 0x1804d63d8: mov rsi, rdx
    rsi = v15405;

    // 0x1804d63db: mov r8, rdx
    r8 = v15405;

    // 0x1804d63e2: mov rcx, rdx
    rcx = v15405;

    // 0x1804d641a: mov rdi, rsi
    rdi = v15456;

    // 0x1804d6431: mov r12, rsi
    r12 = v15456;

    // 0x1804d643b: mov rdx, r12
    rdx = v15586;

    // 0x1804d6449: mov r14, r12
    r14 = v15586;

    // 0x1804d645f: mov r13, rsi
    r13 = v15456;

    // 0x1804d6469: mov rdx, r13
    rdx = v15639;

    // 0x1804d6471: xor r14, r12
    r14 = v15586;

    // 0x1804d6478: mov r15, r13
    r15 = v15639;

    // 0x1804d6484: xor r15, r13
    r15 = v15639;

    // 0x1804d649c: mov r13, rsi
    r13 = v15456;

    // 0x1804d64a6: mov rdx, r13
    rdx = v15723;

    // 0x1804d64bb: mov r15, r13
    r15 = v15723;

    // 0x1804d64c7: xor r15, r13
    r15 = v15723;

    // 0x1804d64e2: mov rdx, rsi
    rdx = v15792;

    // 0x1804d64f7: mov r15, rsi
    r15 = v15792;

    // 0x1804d6506: xor r15, rsi
    r15 = v15792;

    // 0x1804d652a: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13695;

    // 0x1804d6533: mov rdx, qword ptr [rbp - 0x28]
    rdx = v15409;

    // 0x1804d6550: mov rcx, qword ptr [rbp - 0x18]
    rcx = v15427;

    // 0x1804d655c: add r8, rax
    r8 = v15919;

    // 0x1804d655f: mov rax, qword ptr [rbp - 0x30]
    rax = v12555;

    // 0x1804d6566: imul r8, qword ptr [rbp - 0x10]
    r8 = v15955;

    // 0x1804d6582: imul rcx, qword ptr [rbp - 0x20]
    rcx = v15987;

    // 0x1804d658b: mov r8, rsi
    r8 = v16015;

    // 0x1804d6592: mov rax, rsi
    rax = v16015;

    // 0x1804d65ca: mov rcx, rsi
    rcx = v16015;

    // 0x1804d65e0: mov rax, rcx
    rax = v16116;

    // 0x1804d65e3: mov r12, rcx
    r12 = v16116;

    // 0x1804d65ed: mov rdx, rax
    rdx = v16147;

    // 0x1804d65fd: mov r10, rax
    r10 = v16147;

    // 0x1804d6613: mov r15, r12
    r15 = v16138;

    // 0x1804d661d: mov rdx, r15
    rdx = v16200;

    // 0x1804d6626: xor r10, rax
    r10 = v16147;

    // 0x1804d662d: mov rax, r15
    rax = v16200;

    // 0x1804d6639: xor rax, r15
    rax = v16200;

    // 0x1804d664d: mov r15, r12
    r15 = v16138;

    // 0x1804d665e: mov rdx, r15
    rdx = v16284;

    // 0x1804d6674: mov rax, r15
    rax = v16284;

    // 0x1804d6680: xor rax, r15
    rax = v16284;

    // 0x1804d6694: mov r15, r12
    r15 = v16138;

    // 0x1804d669e: mov rdx, r15
    rdx = v16355;

    // 0x1804d66b4: mov rax, r15
    rax = v16355;

    // 0x1804d66e5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v13695;

    // 0x1804d6708: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12519;

    // 0x1804d670f: mov r10, qword ptr [rbp - 0x28]
    r10 = v15409;

    // 0x1804d6716: sub rax, rdi
    rax = v16507;

    // 0x1804d672a: imul rcx, qword ptr [rbp - 0x10]
    rcx = v16525;

    // 0x1804d6732: sub r11, rdi
    r11 = v16545;

    // 0x1804d6739: add r10, rdi
    r10 = v16561;

    // 0x1804d673f: imul r11, qword ptr [rbp - 0x20]
    r11 = v16553;

    // 0x1804d674c: mov r15, qword ptr [rbp - 0x58]
    r15 = v13338;

    // 0x1804d675d: mov r8, r15
    r8 = v16601;

    // 0x1804d6767: mov rdx, r8
    rdx = v16619;

    // 0x1804d6781: mov r9, qword ptr [rbp - 0x18]
    r9 = v15427;

    // 0x1804d6788: mov rax, r8
    rax = v16619;

    // 0x1804d67ae: mov r9, r15
    r9 = v16601;

    // 0x1804d67b8: mov rdx, r9
    rdx = v16710;

    // 0x1804d67c5: mov r12, r9
    r12 = v16710;

    // 0x1804d67e5: mov r8, r15
    r8 = v16601;

    // 0x1804d67ef: mov rdx, r8
    rdx = v16776;

    // 0x1804d6805: mov r11, rcx
    r11 = v16793;

    // 0x1804d680c: mov r9, r8
    r9 = v16776;

    // 0x1804d6842: mov r8, r15
    r8 = v16601;

    // 0x1804d684c: mov rdx, r8
    rdx = v16889;

    // 0x1804d6863: mov r9, r8
    r9 = v16889;

    // 0x1804d686f: xor r9, r8
    r9 = v16889;

    // 0x1804d6899: mov r10, r14
    r10 = v16906;

    // 0x1804d68a3: mov rdx, r10
    rdx = v16980;

    // 0x1804d68ac: mov rdi, r10
    rdi = v16980;

    // 0x1804d68b8: xor rdi, r10
    rdi = v16980;

    // 0x1804d68c5: mov r11, r14
    r11 = v16906;

    // 0x1804d68cf: mov rdx, r11
    rdx = v17031;

    // 0x1804d68dc: mov r9, r11
    r9 = v17031;

    // 0x1804d68e8: xor r9, r11
    r9 = v17031;

    // 0x1804d68fc: mov r8, r14
    r8 = v16906;

    // 0x1804d690a: mov rdx, r14
    rdx = v17108;

    // 0x1804d6920: mov r9, r14
    r9 = v17108;

    // 0x1804d692c: xor r9, r14
    r9 = v17108;

    // 0x1804d6940: mov r14, r8
    r14 = v17088;

    // 0x1804d694a: mov rdx, r14
    rdx = v17179;

    // 0x1804d6963: mov r9, r14
    r9 = v17179;

    // 0x1804d696f: xor r9, r14
    r9 = v17179;

    // 0x1804d6986: mov r14, qword ptr [rbp - 0x10]
    r14 = v13411;

    // 0x1804d699a: imul rax, rsi
    rax = v16684;

    // 0x1804d69ac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v16636;

    // 0x1804d69c3: mov rcx, rdx
    rcx = v17295;

    // 0x1804d69cd: mov r8, rcx
    r8 = v17333;

    // 0x1804d69d0: imul rsi, qword ptr [rbp - 0x20]
    rsi = v17315;

    // 0x1804d69e6: mov rdx, r15
    rdx = v17356;

    // 0x1804d69f6: mov rsi, r15
    rsi = v17356;

    // 0x1804d6a02: xor rsi, r15
    rsi = v17356;

    // 0x1804d6a0c: mov rcx, rsi
    rcx = v17419;

    // 0x1804d6a16: mov rsi, r14
    rsi = v17255;

    // 0x1804d6a19: mov r12, r9
    r12 = v17278;

    // 0x1804d6a26: mov rdx, qword ptr [rbp - 0x38]
    rdx = v15934;

    // 0x1804d6a57: mov r15, qword ptr [rbp - 0x68]
    r15 = v15456;

    // 0x1804d6a5b: mov r9, r15
    r9 = v17529;

    // 0x1804d6a65: mov rdx, r9
    rdx = v17540;

    // 0x1804d6a6e: mov r8, r9
    r8 = v17540;

    // 0x1804d6a7a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v16865;

    // 0x1804d6a80: xor r8, r9
    r8 = v17540;

    // 0x1804d6a8d: mov r11, r15
    r11 = v17529;

    // 0x1804d6a97: mov rdx, r11
    rdx = v17600;

    // 0x1804d6aa4: mov rax, r11
    rax = v17600;

    // 0x1804d6ac4: mov r10, r15
    r10 = v17529;

    // 0x1804d6ace: mov rdx, r10
    rdx = v17666;

    // 0x1804d6ae4: mov rbx, r10
    rbx = v17666;

    // 0x1804d6af0: xor rbx, r10
    rbx = v17666;

    // 0x1804d6b11: mov rbx, r15
    rbx = v17529;

    // 0x1804d6b1b: mov rdx, rbx
    rdx = v17746;

    // 0x1804d6b27: mov r10, rbx
    r10 = v17746;

    // 0x1804d6b4a: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v16477;

    // 0x1804d6b7c: mov rsi, rcx
    rsi = v17893;

    // 0x1804d6b89: mov r8, qword ptr [rbp - 0x70]
    r8 = v16906;

    // 0x1804d6b94: mov rdx, r8
    rdx = v17908;

    // 0x1804d6ba4: mov r10, r8
    r10 = v17908;

    // 0x1804d6bb0: xor r10, r8
    r10 = v17908;

    // 0x1804d6bba: mov rax, r10
    rax = v17970;

    // 0x1804d6bce: mov r11, r15
    r11 = v17990;

    // 0x1804d6bd1: sub r11, r14
    r11 = v17992;

    // 0x1804d6bd4: imul r11, rsi
    r11 = v17994;

    // 0x1804d6bd8: add r11, r14
    r11 = v18002;

    // 0x1804d6bf3: mov rcx, r8
    rcx = v18024;

    // 0x1804d6bfa: lea rdx, [r11 + rcx]
    rdx = v18006;

    // 0x1804d6c0c: mov rdi, rdx
    rdi = v18051;

    // 0x1804d6c19: sub r8, rcx
    r8 = v18024;

    // 0x1804d6c26: mov r10, qword ptr [rbp - 0x90]
    r10 = v13284;

    // 0x1804d6c2d: mov r14, r10
    r14 = v18107;

    // 0x1804d6c30: xor r14, rax
    r14 = t143;

    // 0x1804d6c33: imul r14, rax
    r14 = t144;

    // 0x1804d6c37: mov r13, qword ptr [rbp - 0x48]
    r13 = v12519;

    // 0x1804d6c44: mov rsi, r14
    rsi = v18118;

    // 0x1804d6c49: shr rsi, cl
    rsi = t145;

    // 0x1804d6c4c: sub r8, r15
    r8 = v18097;

    // 0x1804d6c54: mov r12, r14
    r12 = v18118;

    // 0x1804d6c57: shr r12, 0x20
    r12 = t146;

    // 0x1804d6c5b: mov ecx, esi
    rcx = t147;

    // 0x1804d6c5d: shr r12, cl
    r12 = t148;

    // 0x1804d6c6b: sub rdi, rax
    rdi = v18077;

    // 0x1804d6c78: mov rsi, r10
    rsi = v18107;

    // 0x1804d6c7b: xor rsi, rbx
    rsi = t149;

    // 0x1804d6c7e: imul rsi, rbx
    rsi = t150;

    // 0x1804d6c82: mov rax, rsi
    rax = v18215;

    // 0x1804d6c87: shr rax, cl
    rax = t151;

    // 0x1804d6c97: xor r12, r14
    r12 = t152;

    // 0x1804d6c9a: mov r14, rsi
    r14 = v18215;

    // 0x1804d6c9d: shr r14, 0x20
    r14 = t153;

    // 0x1804d6ca1: mov ecx, eax
    rcx = t154;

    // 0x1804d6ca3: shr r14, cl
    r14 = t155;

    // 0x1804d6cb0: imul r12, rax
    r12 = t156;

    // 0x1804d6cb4: xor r14, rsi
    r14 = t157;

    // 0x1804d6cb7: imul r14, rbx
    r14 = t158;

    // 0x1804d6cc5: mov rdi, r10
    rdi = v18107;

    // 0x1804d6cc8: xor rdi, rax
    rdi = t159;

    // 0x1804d6ccb: imul rdi, rax
    rdi = t160;

    // 0x1804d6ccf: mov rsi, rdi
    rsi = v18294;

    // 0x1804d6cd4: shr rsi, cl
    rsi = t161;

    // 0x1804d6cd7: xor r12, r14
    r12 = t162;

    // 0x1804d6cda: mov rbx, rdi
    rbx = v18294;

    // 0x1804d6cdd: shr rbx, 0x20
    rbx = t163;

    // 0x1804d6ce1: mov ecx, esi
    rcx = t164;

    // 0x1804d6ce3: shr rbx, cl
    rbx = t165;

    // 0x1804d6cf0: xor rcx, r12
    rcx = t166;

    // 0x1804d6cf3: xor rbx, rdi
    rbx = t167;

    // 0x1804d6cf6: imul rbx, rax
    rbx = t168;

    // 0x1804d6cfa: xor rbx, r14
    rbx = t169;

    // 0x1804d6d07: xor rax, rbx
    rax = t170;

    // 0x1804d6d0d: mov r13, qword ptr [rbp - 0x20]
    r13 = v12549;

    // 0x1804d6d18: imul r9, rsi
    r9 = v18232;

    // 0x1804d6d1c: or rax, rcx
    rax = t171;

    // 0x1804d6d1f: sete al
    rax = t172;

    // 0x1804d6d2c: mov rbx, r10
    rbx = v18107;

    // 0x1804d6d2f: xor rbx, rdi
    rbx = t173;

    // 0x1804d6d32: imul rbx, rdi
    rbx = t174;

    // 0x1804d6d36: mov rsi, rbx
    rsi = v18417;

    // 0x1804d6d3b: shr rsi, cl
    rsi = t175;

    // 0x1804d6d3e: mov r12, rbx
    r12 = v18417;

    // 0x1804d6d41: shr r12, 0x20
    r12 = t176;

    // 0x1804d6d45: mov ecx, esi
    rcx = t177;

    // 0x1804d6d47: shr r12, cl
    r12 = t178;

    // 0x1804d6d4a: xor r12, rbx
    r12 = t179;

    // 0x1804d6d4d: imul r12, rdi
    r12 = t180;

    // 0x1804d6d51: and r13b, al
    r13 = t181;

    // 0x1804d6d54: mov rbx, r13
    rbx = v18462;

    // 0x1804d6d57: xor r12, r14
    r12 = t182;

    // 0x1804d6d69: sete cl
    rcx = t183;

    // 0x1804d6d6c: mov rdi, rcx
    rdi = v18495;

    // 0x1804d6d79: xor r10, rax
    r10 = t184;

    // 0x1804d6d7c: imul r10, rax
    r10 = t185;

    // 0x1804d6d80: mov rsi, r10
    rsi = v18508;

    // 0x1804d6d85: shr rsi, cl
    rsi = t186;

    // 0x1804d6d92: mov rdx, qword ptr [rbp - 0x30]
    rdx = v17371;

    // 0x1804d6d9e: mov rdx, r10
    rdx = v18508;

    // 0x1804d6da1: shr rdx, 0x20
    rdx = t187;

    // 0x1804d6da5: mov ecx, esi
    rcx = t188;

    // 0x1804d6da7: shr rdx, cl
    rdx = t189;

    // 0x1804d6daa: movzx ecx, bl
    rcx = t190;

    // 0x1804d6dad: and edi, ecx
    rdi = t191;

    // 0x1804d6daf: xor rdx, r10
    rdx = t192;

    // 0x1804d6db2: imul rdx, rax
    rdx = t193;

    // 0x1804d6db6: xor rdx, r14
    rdx = t194;

    // 0x1804d6db9: sub rdx, qword ptr [rbp - 0xd0]
    rdx = t195;

    // 0x1804d6dc0: sub rdx, r15
    rdx = v18589;

    // 0x1804d6dc3: sub rdx, r8
    rdx = v18597;

    // 0x1804d6dc6: sub rdx, r9
    rdx = t196;

    // 0x1804d6dd3: add rax, rdx
    rax = t197;

    // 0x1804d6ddd: add r11, qword ptr [rbp - 0xd8]
    r11 = v18631;

    // 0x1804d6de4: add r11, qword ptr [rbp - 0xc8]
    r11 = v18639;

    // 0x1804d6dfb: imul rax, rdi
    rax = t198;

    // 0x1804d6dff: mov rbx, rdi
    rbx = v18564;

    // 0x1804d6e09: add rcx, rax
    rcx = t199;

    // 0x1804d6e0c: mov rdi, rcx
    rdi = v18690;

    // 0x1804d6e20: mov rcx, qword ptr [rbp - 0x78]
    rcx = v12517;

    // 0x1804d6e28: mov r12, qword ptr [rbp - 0x68]
    r12 = v17857;

    // 0x1804d6e2c: mov rsi, r12
    rsi = v18719;

    // 0x1804d6e5d: add rcx, r8
    rcx = v18729;

    // 0x1804d6e6a: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v15323;

    // 0x1804d6e83: add r8, rcx
    r8 = v18757;

    // 0x1804d6e86: mov r15, qword ptr [rbp - 0x60]
    r15 = v17923;

    // 0x1804d6e8a: mov rsi, r15
    rsi = v18775;

    // 0x1804d6e8d: imul rsi, r8
    rsi = v18767;

    // 0x1804d6e91: add r9, rcx
    r9 = v18763;

    // 0x1804d6e97: mov r10, r9
    r10 = v18791;

    // 0x1804d6e9a: mov r14, qword ptr [rbp - 0x28]
    r14 = v17443;

    // 0x1804d6ea5: sub r8, r10
    r8 = v18807;

    // 0x1804d6ea8: mov r13, qword ptr [rbp - 0x10]
    r13 = v18032;

    // 0x1804d6eb0: sub r9, r10
    r9 = v18791;

    // 0x1804d6eb3: sub r9, r8
    r9 = v18829;

    // 0x1804d6eb6: mov r11, qword ptr [rbp - 0x30]
    r11 = v18527;

    // 0x1804d6eba: add rcx, r11
    rcx = v18845;

    // 0x1804d6ec0: add rsi, rax
    rsi = v18779;

    // 0x1804d6ec3: add rsi, rdx
    rsi = v18863;

    // 0x1804d6ec6: sub rcx, r8
    rcx = v18855;

    // 0x1804d6ec9: sub rcx, r10
    rcx = v18879;

    // 0x1804d6ecc: add rsi, r10
    rsi = v18871;

    // 0x1804d6ecf: add rsi, r8
    rsi = v18895;

    // 0x1804d6ed2: mov r10, qword ptr [rbp - 0x50]
    r10 = v17465;

    // 0x1804d6eda: sub rcx, r9
    rcx = v18887;

    // 0x1804d6edd: add rsi, r9
    rsi = v18903;

    // 0x1804d6ee0: or rbx, qword ptr [rbp - 0x38]
    rbx = t200;

    // 0x1804d6ee4: imul rcx, rbx
    rcx = t201;

    // 0x1804d6eec: add rsi, rcx
    rsi = t202;

    // 0x1804d6eef: mov rax, qword ptr [rbp - 0xa0]
    rax = v12885;

    // 0x1804d6efd: mov rsi, rax
    rsi = v18963;

    // 0x1804d6f0a: mov r9, qword ptr [rbp - 0x48]
    r9 = v12519;

    // 0x1804d6f11: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12551;

    // 0x1804d6f15: mov rdx, qword ptr [rbp - 0x110]
    rdx = v13245;

    // 0x1804d6f1c: sub rcx, rdx
    rcx = t203;

    // 0x1804d6f1f: add rcx, rax
    rcx = t204;

    // 0x1804d6f2c: add rax, rcx
    rax = t205;

    // 0x1804d6f2f: imul rax, rbx
    rax = t206;

    // 0x1804d6f33: add rax, rdx
    rax = t207;

    // 0x1804d6f3a: mov rbx, qword ptr [rbp - 0x58]
    rbx = v13338;

    // 0x1804d6f3e: mov rax, rbx
    rax = v19053;

    // 0x1804d6f7f: or rdx, rax
    rdx = v19112;

    // 0x1804d6fa2: lea r8, [rsi + r11]
    r8 = v19168;

    // 0x1804d6faa: sub rsi, r8
    rsi = v19168;

    // 0x1804d6fb0: mov r11, r15
    r11 = v18775;

    // 0x1804d6fb3: imul r11, rbx
    r11 = v19186;

    // 0x1804d6fb7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v13258;

    // 0x1804d6fbe: add rdi, rsi
    rdi = t208;

    // 0x1804d6fc1: sub rdi, r11
    rdi = t209;

    // 0x1804d6fc4: mov rdx, rdi
    rdx = v19210;

    // 0x1804d6fce: sub rbx, rdx
    rbx = v19224;

    // 0x1804d6fd5: sub rdi, rdx
    rdi = v19210;

    // 0x1804d6fd8: sub rdi, rbx
    rdi = v19244;

    // 0x1804d6fe5: mov rcx, r9
    rcx = v18991;

    // 0x1804d7009: mov r9, qword ptr [rbp - 0x88]
    r9 = v13297;

    // 0x1804d7010: shr r9, cl
    r9 = t210;

    // 0x1804d7013: add r9, rsi
    r9 = t211;

    // 0x1804d7016: sub r9, r11
    r9 = t212;

    // 0x1804d701d: add r11, r8
    r11 = v19342;

    // 0x1804d7020: sub r9, rbx
    r9 = v19334;

    // 0x1804d7023: sub r9, rdx
    r9 = v19358;

    // 0x1804d7026: add r11, rdx
    r11 = v19350;

    // 0x1804d7029: add r11, rbx
    r11 = v19374;

    // 0x1804d7030: sub r9, rdi
    r9 = v19366;

    // 0x1804d7033: add r11, rdi
    r11 = v19382;

    // 0x1804d7036: mov rdi, qword ptr [rbp - 0x20]
    rdi = v18933;

    // 0x1804d703a: imul r9, rdi
    r9 = t213;

    // 0x1804d703e: add r11, r9
    r11 = t214;

    // 0x1804d7041: mov r8, qword ptr [rbp - 0xa0]
    r8 = v12885;

    // 0x1804d7059: mov rsi, qword ptr [rbp - 0x118]
    rsi = v13271;

    // 0x1804d7064: mov rdx, r12
    rdx = v18719;

    // 0x1804d7079: add rax, rcx
    rax = v19441;

    // 0x1804d70a6: add rdx, rcx
    rdx = v19473;

    // 0x1804d70a9: add r9, rcx
    r9 = v19479;

    // 0x1804d70ac: mov rcx, rdx
    rcx = v19483;

    // 0x1804d70af: imul rcx, r15
    rcx = v19499;

    // 0x1804d70bc: mov rcx, r9
    rcx = v19513;

    // 0x1804d70c3: add rax, rcx
    rax = v19505;

    // 0x1804d70c6: sub rdx, rcx
    rdx = v19521;

    // 0x1804d70c9: sub r9, rcx
    r9 = v19513;

    // 0x1804d70cc: mov rcx, rdx
    rcx = v19543;

    // 0x1804d70d3: add rax, rcx
    rax = v19535;

    // 0x1804d70d6: sub r9, rcx
    r9 = v19551;

    // 0x1804d70d9: sub rdx, rcx
    rdx = v19543;

    // 0x1804d70e0: add rax, r9
    rax = v19565;

    // 0x1804d70e3: sub rdx, r9
    rdx = v19581;

    // 0x1804d70ea: add rdx, rax
    rdx = v19593;

    // 0x1804d70fe: mov r10, qword ptr [rbp - 0x70]
    r10 = v16906;

    // 0x1804d7102: mov rax, r10
    rax = v19634;

    // 0x1804d7129: mov r12, qword ptr [rbp - 0x30]
    r12 = v18527;

    // 0x1804d712d: add r12, r11
    r12 = v19658;

    // 0x1804d7130: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17575;

    // 0x1804d7138: sub r11, rcx
    r11 = v19658;

    // 0x1804d7146: add rcx, r9
    rcx = v19694;

    // 0x1804d7149: mov r13, rcx
    r13 = v19698;

    // 0x1804d7156: mov r14, r10
    r14 = v19634;

    // 0x1804d7160: mov rdx, r14
    rdx = v19719;

    // 0x1804d716b: add rax, r13
    rax = v19638;

    // 0x1804d716e: mov r15, r14
    r15 = v19719;

    // 0x1804d7184: mov rdx, r10
    rdx = v19634;

    // 0x1804d718e: mov rsi, rdx
    rsi = v19773;

    // 0x1804d7196: sub r12, r13
    r12 = v19664;

    // 0x1804d71a1: mov r13, rdx
    r13 = v19773;

    // 0x1804d71b4: xor r13, rdx
    r13 = v19773;

    // 0x1804d71e3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v16138;

    // 0x1804d71f1: sub rdx, r9
    rdx = v19870;

    // 0x1804d71f4: sub rdx, r12
    rdx = v19878;

    // 0x1804d71f7: mov r13, qword ptr [rbp - 0x60]
    r13 = v17923;

    // 0x1804d71fb: imul rdx, r13
    rdx = v19886;

    // 0x1804d7202: sub rsi, r9
    rsi = v19900;

    // 0x1804d7205: sub rsi, r12
    rsi = v19908;

    // 0x1804d720b: mov r15, rdx
    r15 = v19896;

    // 0x1804d721b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12551;

    // 0x1804d7223: mov rsi, rdx
    rsi = v19936;

    // 0x1804d7226: mov rdi, qword ptr [rbp - 0x28]
    rdi = v17443;

    // 0x1804d7231: sub rbx, r9
    rbx = v19958;

    // 0x1804d7234: sub rbx, r12
    rbx = v19966;

    // 0x1804d723a: sub rbx, rsi
    rbx = v19982;

    // 0x1804d723d: mov rcx, rbx
    rcx = v19990;

    // 0x1804d725b: mov r8, rcx
    r8 = v20012;

    // 0x1804d725e: mov r14, qword ptr [rbp - 0x88]
    r14 = v13297;

    // 0x1804d7265: and r8, r14
    r8 = t215;

    // 0x1804d7268: add r8, r11
    r8 = t216;

    // 0x1804d726b: sub r8, r9
    r8 = v20031;

    // 0x1804d726e: add rax, r12
    rax = v19736;

    // 0x1804d7271: sub r8, r12
    r8 = v20039;

    // 0x1804d7277: sub r8, r15
    r8 = t217;

    // 0x1804d727a: add rax, rsi
    rax = v20063;

    // 0x1804d727d: sub rdx, rsi
    rdx = v19936;

    // 0x1804d7280: sub r8, rsi
    r8 = v20071;

    // 0x1804d7283: mov r11, qword ptr [rbp - 0x10]
    r11 = v18032;

    // 0x1804d728b: add rax, rbx
    rax = v20079;

    // 0x1804d728e: sub rdx, rbx
    rdx = v20087;

    // 0x1804d7291: sub r8, rbx
    r8 = v20095;

    // 0x1804d7294: mov rbx, qword ptr [rbp - 0x50]
    rbx = v17465;

    // 0x1804d729c: add rax, rdx
    rax = v20109;

    // 0x1804d729f: sub r8, rdx
    r8 = v20125;

    // 0x1804d72a2: mov r15, qword ptr [rbp - 0x20]
    r15 = v18933;

    // 0x1804d72a6: imul r8, r15
    r8 = t218;

    // 0x1804d72aa: add r8, rax
    r8 = t219;

    // 0x1804d72ad: mov r12, qword ptr [rbp - 0xa0]
    r12 = v12885;

    // 0x1804d72bc: mov rdx, r14
    rdx = v20022;

    // 0x1804d72bf: mov rax, qword ptr [rbp - 0x138]
    rax = v13353;

    // 0x1804d72c6: sub rdx, rax
    rdx = t220;

    // 0x1804d72c9: imul rdx, r15
    rdx = t221;

    // 0x1804d72cd: add rdx, rax
    rdx = t222;

    // 0x1804d72d7: mov r8, qword ptr [rbp - 0xb8]
    r8 = v13310;

    // 0x1804d72de: mov r14, r10
    r14 = v19634;

    // 0x1804d72e1: sub r14, r8
    r14 = t223;

    // 0x1804d72e4: mov rax, r13
    rax = v19894;

    // 0x1804d72e7: mov r10, r13
    r10 = v19894;

    // 0x1804d72ea: imul rax, r14
    rax = v20221;

    // 0x1804d72f8: imul rdx, r8
    rdx = t224;

    // 0x1804d72fc: sub rdx, rax
    rdx = t225;

    // 0x1804d72ff: mov rsi, rdx
    rsi = v20243;

    // 0x1804d7306: sub r14, rax
    r14 = t226;

    // 0x1804d7309: sub r14, rsi
    r14 = v20257;

    // 0x1804d7310: lea rdi, [rax + r8]
    rdi = t227;

    // 0x1804d7314: mov r11, r8
    r11 = v20217;

    // 0x1804d731b: add rdi, r8
    rdi = v20277;

    // 0x1804d731e: sub rdx, r8
    rdx = v20243;

    // 0x1804d7321: sub rcx, r11
    rcx = t228;

    // 0x1804d7324: sub rcx, rax
    rcx = t229;

    // 0x1804d7327: sub rcx, rsi
    rcx = v20307;

    // 0x1804d732a: sub rcx, r14
    rcx = v20315;

    // 0x1804d7331: mov r14, rbx
    r14 = v20133;

    // 0x1804d7334: add rdi, rdx
    rdi = v20283;

    // 0x1804d7337: sub rcx, rdx
    rcx = v20323;

    // 0x1804d733a: imul rcx, r15
    rcx = t230;

    // 0x1804d733e: add rcx, rdi
    rcx = t231;

    // 0x1804d7341: mov rax, qword ptr [rbp - 0x80]
    rax = v13695;

    // 0x1804d7348: mov rdx, qword ptr [rbp - 0x120]
    rdx = v13721;

    // 0x1804d7353: mov rdx, qword ptr [rbp - 0x130]
    rdx = v13497;

    // 0x1804d735a: mov r11, qword ptr [rbp - 0x128]
    r11 = v13717;

    // 0x1804d7364: mov r8, rdx
    r8 = v20382;

    // 0x1804d7367: mov rdi, rdx
    rdi = v20382;

    // 0x1804d7377: mov rbx, qword ptr [rbp - 0x140]
    rbx = v13323;

    // 0x1804d7382: mov r9, qword ptr [rbp - 0x98]
    r9 = v19284;

    // 0x1804d7399: mov r13, qword ptr [rbp - 0x68]
    r13 = v17857;

    // 0x1804d73aa: mov r11, qword ptr [rbp - 0x88]
    r11 = v20198;

    // 0x1804d73d8: or r8, rsi
    r8 = v20495;

    // 0x1804d73f7: mov rsi, r9
    rsi = v20410;

    // 0x1804d73fa: add r9, rdx
    r9 = v20410;

    // 0x1804d7404: mov r15, r10
    r15 = v20231;

    // 0x1804d7407: imul r8, r10
    r8 = v20546;

    // 0x1804d7415: mov r10, qword ptr [rbp - 0x28]
    r10 = v17443;

    // 0x1804d741d: sub rax, r11
    rax = v20420;

    // 0x1804d742c: sub rax, rdx
    rax = v20610;

    // 0x1804d7432: mov rbx, qword ptr [rbp - 0x10]
    rbx = v18032;

    // 0x1804d743a: sub rdi, rcx
    rdi = v20594;

    // 0x1804d7444: sub rax, rcx
    rax = v20652;

    // 0x1804d7447: sub rax, rdi
    rax = v20660;

    // 0x1804d744a: imul rax, qword ptr [rbp - 0x20]
    rax = t232;

    // 0x1804d7452: add r8, r11
    r8 = v20680;

    // 0x1804d7455: add r8, rcx
    r8 = v20688;

    // 0x1804d7458: add r8, rdi
    r8 = v20696;

    // 0x1804d7468: add rcx, rax
    rcx = t233;

    // 0x1804d7492: sub rcx, rax
    rcx = v20755;

    // 0x1804d7495: mov rsi, rcx
    rsi = v20757;

    // 0x1804d7498: imul rsi, r15
    rsi = v20765;

    // 0x1804d749c: add rax, rsi
    rax = v20767;

    // 0x1804d749f: mov r8, qword ptr [rbp - 0xf0]
    r8 = v17970;

    // 0x1804d74c0: mov rsi, rdx
    rsi = v20791;

    // 0x1804d74c7: sub rcx, rsi
    rcx = v20799;

    // 0x1804d74ca: sub rdx, rsi
    rdx = v20791;

    // 0x1804d74cd: add rax, rsi
    rax = v20807;

    // 0x1804d74d4: sub rdx, rcx
    rdx = v20829;

    // 0x1804d74db: add rax, rcx
    rax = v20837;

    // 0x1804d74eb: add rcx, rdx
    rcx = v20871;

    // 0x1804d7504: add rcx, qword ptr [rbp - 0x148]
    rcx = v13232;

    // 0x1804d7523: lea rax, [rdi + rdx]
    rax = v20918;

    // 0x1804d7527: imul rax, r15
    rax = v20920;

    // 0x1804d7540: sub rdi, r8
    rdi = v20926;

    // 0x1804d754a: sub rdi, rdx
    rdi = v20942;

    // 0x1804d7554: sub rdi, rsi
    rdi = v20962;

    // 0x1804d7564: imul r9, qword ptr [rbp - 0x38]
    r9 = v20992;

    // 0x1804d7579: imul r10, qword ptr [rbp - 0xe0]
    r10 = t234;

    // 0x1804d7584: add rax, r8
    rax = v21026;

    // 0x1804d7587: add rax, rdx
    rax = v21034;

    // 0x1804d758a: add rax, rsi
    rax = v21042;

    // 0x1804d7590: add rax, r10
    rax = t235;

    // 0x1804d7593: add rax, qword ptr [rbp - 0x90]
    rax = t236;

    // 0x1804d75a4: add rcx, rax
    rcx = t237;

    // 0x1804d75ae: pop rbp
    rbp = v11446;

    // 0x18039e7fe: mov rsp, r12
    rsp = v20169;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v11768;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v18955;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v19034;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v19416;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v19613;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v11780;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11777;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v20161;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11972;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v11774;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v20453;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11436;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v20357;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11446;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v20722;

    // 0x18012540a: mov rdi, r8
    rdi = v21124;

    // 0x18012540d: mov rsi, rcx
    rsi = v21132;

    // 0x18012541a: mov r10, r8
    r10 = v21124;

    // 0x18012541d: imul r10, rax
    r10 = t238;

    // 0x180125421: mov rbx, r10
    rbx = v21284;

    // 0x180125424: shr rbx, 0x20
    rbx = t239;

    // 0x180125428: mov rcx, r10
    rcx = v21284;

    // 0x18012542b: shr rcx, 0x3c
    rcx = t240;

    // 0x18012542f: shr rbx, cl
    rbx = t241;

    // 0x180125432: mov r8, rdx
    r8 = v21134;

    // 0x180125435: xor rbx, r10
    rbx = t242;

    // 0x180125438: imul rbx, rax
    rbx = t243;

    // 0x18012543c: xor rbx, rdi
    rbx = t244;

    // 0x18012543f: shl r8, 0x27
    r8 = t245;

    // 0x180125443: or r8, r9
    r8 = t246;

    // 0x180125450: imul rax, rbx
    rax = t247;

    // 0x18012545e: xor rcx, rdi
    rcx = t248;

    // 0x180125461: xor rcx, rax
    rcx = t249;

    // 0x18012546e: imul rax, rbx
    rax = t250;

    // 0x180125479: sub r9, rax
    r9 = t251;

    // 0x18012547c: mov rdx, rsi
    rdx = v21278;

    // 0x18012547f: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t252;
    *(uint8_t*)0x7fff001fee4e = t253;
    *(uint8_t*)0x7fff001fee4d = t254;
    *(uint8_t*)0x7fff001fee4c = t255;
    *(uint8_t*)0x7fff001fee4b = t256;
    *(uint8_t*)0x7fff001fee4a = t257;
    *(uint8_t*)0x7fff001fee49 = t258;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t259;
    *(uint8_t*)0x7fff001fee7e = t260;
    *(uint8_t*)0x7fff001fee7d = t261;
    *(uint8_t*)0x7fff001fee7c = t262;
    *(uint8_t*)0x7fff001fee7b = t263;
    *(uint8_t*)0x7fff001fee7a = t264;
    *(uint8_t*)0x7fff001fee79 = t265;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t266;
    *(uint8_t*)0x7fff001fee26 = t267;
    *(uint8_t*)0x7fff001fee25 = t268;
    *(uint8_t*)0x7fff001fee24 = t269;
    *(uint8_t*)0x7fff001fee23 = t270;
    *(uint8_t*)0x7fff001fee22 = t271;
    *(uint8_t*)0x7fff001fee21 = t272;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t273;
    *(uint8_t*)0x7fff001feebe = t274;
    *(uint8_t*)0x7fff001feebd = t275;
    *(uint8_t*)0x7fff001feebc = t276;
    *(uint8_t*)0x7fff001feebb = t277;
    *(uint8_t*)0x7fff001feeba = t278;
    *(uint8_t*)0x7fff001feeb9 = t279;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t280;
    *(uint8_t*)0x7fff001feec6 = t281;
    *(uint8_t*)0x7fff001feec5 = t282;
    *(uint8_t*)0x7fff001feec4 = t283;
    *(uint8_t*)0x7fff001feec3 = t284;
    *(uint8_t*)0x7fff001feec2 = t285;
    *(uint8_t*)0x7fff001feec1 = t286;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t287;
    *(uint8_t*)0x7fff001feee6 = t288;
    *(uint8_t*)0x7fff001feee5 = t289;
    *(uint8_t*)0x7fff001feee4 = t290;
    *(uint8_t*)0x7fff001feee3 = t291;
    *(uint8_t*)0x7fff001feee2 = t292;
    *(uint8_t*)0x7fff001feee1 = t293;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t294;
    *(uint8_t*)0x7fff001feefe = t295;
    *(uint8_t*)0x7fff001feefd = t296;
    *(uint8_t*)0x7fff001feefc = t297;
    *(uint8_t*)0x7fff001feefb = t298;
    *(uint8_t*)0x7fff001feefa = t299;
    *(uint8_t*)0x7fff001feef9 = t300;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t301;
    *(uint8_t*)0x7fff001fef0e = t302;
    *(uint8_t*)0x7fff001fef0d = t303;
    *(uint8_t*)0x7fff001fef0c = t304;
    *(uint8_t*)0x7fff001fef0b = t305;
    *(uint8_t*)0x7fff001fef0a = t306;
    *(uint8_t*)0x7fff001fef09 = t307;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t308;
    *(uint8_t*)0x7fff001fef36 = t309;
    *(uint8_t*)0x7fff001fef35 = t310;
    *(uint8_t*)0x7fff001fef34 = t311;
    *(uint8_t*)0x7fff001fef33 = t312;
    *(uint8_t*)0x7fff001fef32 = t313;
    *(uint8_t*)0x7fff001fef31 = t314;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t315;
    *(uint8_t*)0x7fff001fef66 = t316;
    *(uint8_t*)0x7fff001fef65 = t317;
    *(uint8_t*)0x7fff001fef64 = t318;
    *(uint8_t*)0x7fff001fef63 = t319;
    *(uint8_t*)0x7fff001fef62 = t320;
    *(uint8_t*)0x7fff001fef61 = t321;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t322;
    *(uint8_t*)0x7fff001fef7e = t323;
    *(uint8_t*)0x7fff001fef7d = t324;
    *(uint8_t*)0x7fff001fef7c = t325;
    *(uint8_t*)0x7fff001fef7b = t326;
    *(uint8_t*)0x7fff001fef7a = t327;
    *(uint8_t*)0x7fff001fef79 = t328;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t329;
    *(uint8_t*)0x7fff001fefbe = t330;
    *(uint8_t*)0x7fff001fefbd = t331;
    *(uint8_t*)0x7fff001fefbc = t332;
    *(uint8_t*)0x7fff001fefbb = t333;
    *(uint8_t*)0x7fff001fefba = t334;
    *(uint8_t*)0x7fff001fefb9 = t335;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803f5eca: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1809fb8a5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1809fb8b6: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180b73d87: push rbp
    *(uint8_t*)0x7fff001fee37 = t329;
    *(uint8_t*)0x7fff001fee36 = t330;
    *(uint8_t*)0x7fff001fee35 = t331;
    *(uint8_t*)0x7fff001fee34 = t332;
    *(uint8_t*)0x7fff001fee33 = t333;
    *(uint8_t*)0x7fff001fee32 = t334;
    *(uint8_t*)0x7fff001fee31 = t335;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180b73db3: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8ff44c791bcf447;

    // 0x180b73db9: mov qword ptr [rbp - 0x140], rcx
    *(uint64_t*)0x7fff001fecf0 = v2820;

    // 0x180b73dcc: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8ff44c791bcf448;

    // 0x180b73dd2: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v2850;

    // 0x180b73dde: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2863;

    // 0x180b73df1: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x730365ca55a2650c;

    // 0x180b73df7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v2893;

    // 0x180b73e05: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x730365ca55a2650b;

    // 0x180b73e13: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2929;

    // 0x180b73e4b: mov qword ptr [rbp - 0x240], rcx
    *(uint8_t*)0x7fff001febf7 = 0x39;
    *(uint8_t*)0x7fff001febf6 = 0xf6;
    *(uint8_t*)0x7fff001febf5 = 0x89;
    *(uint8_t*)0x7fff001febf4 = 0xdf;
    *(uint8_t*)0x7fff001febf3 = 0xba;
    *(uint8_t*)0x7fff001febf2 = 0x9a;
    *(uint8_t*)0x7fff001febf1 = 0x2d;
    *(uint64_t*)0x7fff001febf0 = v2994;

    // 0x180b73e5f: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3014;

    // 0x180b73e72: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe1153d705324f826;

    // 0x180b73e78: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3050;

    // 0x180b73ea1: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x180b73f0b: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v3223;

    // 0x180b73f15: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v3241;

    // 0x180b73f26: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3069;

    // 0x180b73f5d: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v3174;

    // 0x180b73f73: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v3351;

    // 0x180b73f7d: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3369;

    // 0x180b73fc5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x122e136acdb17450;

    // 0x180b73fcb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v3468;

    // 0x180b73fd2: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3481;

    // 0x180b74058: cmp r9, rax
    *(bytes<0>*)<sym> = 0xb1a930aa50f7e6c7;

    // 0x180b7406d: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x60;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x4;
    *(uint64_t*)0x7fff001fec90 = v3494;

    // 0x180b7409f: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0xe1;
    *(uint8_t*)0x7fff001fec8e = 0xcf;
    *(uint8_t*)0x7fff001fec8d = 0xdc;
    *(uint8_t*)0x7fff001fec8c = 0xfb;
    *(uint8_t*)0x7fff001fec8b = 0x9c;
    *(uint8_t*)0x7fff001fec8a = 0x2a;
    *(uint8_t*)0x7fff001fec89 = 0x2d;
    *(uint64_t*)0x7fff001fec88 = v3630;

    // 0x180b740b3: cmp r10, rax
    *(bytes<0>*)<sym> = 0xc19df00841467d92;

    // 0x180b740ba: mov dword ptr [rbp - 0xfc], r8d
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x180b740fa: cmp r10, rax
    *(bytes<0>*)<sym> = 0x35df708990edcc14;

    // 0x180b74101: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x97;
    *(uint8_t*)0x7fff001fece6 = 0xe1;
    *(uint8_t*)0x7fff001fece5 = 0x24;
    *(uint8_t*)0x7fff001fece4 = 0xdd;
    *(uint64_t*)0x7fff001fece0 = v3832;

    // 0x180b7410d: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t336;
    *(uint8_t*)0x7fff001fed3e = t337;
    *(uint8_t*)0x7fff001fed3d = t338;
    *(uint8_t*)0x7fff001fed3c = t339;
    *(uint8_t*)0x7fff001fed3b = t340;
    *(uint8_t*)0x7fff001fed3a = t341;
    *(uint8_t*)0x7fff001fed39 = t342;
    *(uint64_t*)0x7fff001fed38 = v3845;

    // 0x180b74119: mov qword ptr [rbp - 0x1b8], rax
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3858;

    // 0x180b74125: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t343;
    *(uint8_t*)0x7fff001fed5e = t344;
    *(uint8_t*)0x7fff001fed5d = t345;
    *(uint8_t*)0x7fff001fed5c = t346;
    *(uint8_t*)0x7fff001fed5b = t347;
    *(uint8_t*)0x7fff001fed5a = t348;
    *(uint8_t*)0x7fff001fed59 = t349;
    *(uint64_t*)0x7fff001fed58 = v3871;

    // 0x180b74131: mov qword ptr [rbp - 0x148], rax
    *(uint64_t*)0x7fff001fece8 = v3884;

    // 0x180b7413d: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v3897;

    // 0x180b74149: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v3910;

    // 0x180b74155: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = t350;
    *(uint8_t*)0x7fff001fec6e = t351;
    *(uint8_t*)0x7fff001fec6d = t352;
    *(uint8_t*)0x7fff001fec6c = t353;
    *(uint8_t*)0x7fff001fec6b = t354;
    *(uint8_t*)0x7fff001fec6a = t355;
    *(uint8_t*)0x7fff001fec69 = t356;
    *(uint64_t*)0x7fff001fec68 = v3923;

    // 0x180b74164: mov qword ptr [rbp - 0x1d0], rax
    *(uint8_t*)0x7fff001fec67 = t357;
    *(uint8_t*)0x7fff001fec66 = t358;
    *(uint8_t*)0x7fff001fec65 = t359;
    *(uint8_t*)0x7fff001fec64 = t360;
    *(uint8_t*)0x7fff001fec63 = t361;
    *(uint8_t*)0x7fff001fec62 = t362;
    *(uint8_t*)0x7fff001fec61 = t363;
    *(uint64_t*)0x7fff001fec60 = v3936;

    // 0x180b74173: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t364;
    *(uint8_t*)0x7fff001fec5e = t365;
    *(uint8_t*)0x7fff001fec5d = t366;
    *(uint8_t*)0x7fff001fec5c = t367;
    *(uint8_t*)0x7fff001fec5b = t368;
    *(uint8_t*)0x7fff001fec5a = t369;
    *(uint8_t*)0x7fff001fec59 = t370;
    *(uint64_t*)0x7fff001fec58 = v3949;

    // 0x180b74182: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t371;
    *(uint8_t*)0x7fff001fed26 = t372;
    *(uint8_t*)0x7fff001fed25 = t373;
    *(uint8_t*)0x7fff001fed24 = t374;
    *(uint8_t*)0x7fff001fed23 = t375;
    *(uint8_t*)0x7fff001fed22 = t376;
    *(uint8_t*)0x7fff001fed21 = t377;
    *(uint64_t*)0x7fff001fed20 = v3962;

    // 0x180b74191: mov qword ptr [rbp - 0x200], rax
    *(uint8_t*)0x7fff001fec37 = t378;
    *(uint8_t*)0x7fff001fec36 = t379;
    *(uint8_t*)0x7fff001fec35 = t380;
    *(uint8_t*)0x7fff001fec34 = t381;
    *(uint8_t*)0x7fff001fec33 = t382;
    *(uint8_t*)0x7fff001fec32 = t383;
    *(uint8_t*)0x7fff001fec31 = t384;
    *(uint64_t*)0x7fff001fec30 = v3975;

    // 0x180b741a0: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = t385;
    *(uint8_t*)0x7fff001fec2e = t386;
    *(uint8_t*)0x7fff001fec2d = t387;
    *(uint8_t*)0x7fff001fec2c = t388;
    *(uint8_t*)0x7fff001fec2b = t389;
    *(uint8_t*)0x7fff001fec2a = t390;
    *(uint8_t*)0x7fff001fec29 = t391;
    *(uint64_t*)0x7fff001fec28 = v3988;

    // 0x180b741af: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v4001;

    // 0x180b741be: mov qword ptr [rbp - 0x238], rax
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v4014;

    // 0x180b741cd: mov qword ptr [rbp - 0x230], rax
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v4027;

    // 0x180b741d4: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x180b741f9: mov qword ptr [rax + r15], rcx
    *(uint64_t*)0x7fff001feda0 = v4057;

    // 0x180b74206: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v4072;

    // 0x180b7424b: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4145;

    // 0x180b74254: mov qword ptr [rbp - 0x228], rdx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v4163;

    // 0x180b742b6: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v4240;

    // 0x180b742ca: mov qword ptr [rbp - 0x1f0], rax
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v4263;

    // 0x180b742e1: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4284;

    // 0x180b742f5: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4307;

    // 0x180b74336: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x92;
    *(uint8_t*)0x7fff001fec86 = 0xc3;
    *(uint8_t*)0x7fff001fec85 = 0x7a;
    *(uint8_t*)0x7fff001fec84 = 0x15;
    *(uint8_t*)0x7fff001fec83 = 0x92;
    *(uint8_t*)0x7fff001fec82 = 0x63;
    *(uint8_t*)0x7fff001fec81 = 0x47;
    *(uint64_t*)0x7fff001fec80 = v4367;

    // 0x180b74341: mov qword ptr [rbp - 0x188], rbx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4388;

    // 0x180b7434c: mov qword ptr [rbp - 0x1e8], r11
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v4403;

    // 0x180b7436b: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x8a;
    *(uint8_t*)0x7fff001fec3e = 0xce;
    *(uint8_t*)0x7fff001fec3d = 0x77;
    *(uint8_t*)0x7fff001fec3c = 0x63;
    *(uint8_t*)0x7fff001fec3b = 0x59;
    *(uint8_t*)0x7fff001fec3a = 0x6c;
    *(uint8_t*)0x7fff001fec39 = 0x34;
    *(uint64_t*)0x7fff001fec38 = v4426;

    // 0x180b74381: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0x51;
    *(uint8_t*)0x7fff001fec26 = 0x42;
    *(uint8_t*)0x7fff001fec25 = 0xed;
    *(uint8_t*)0x7fff001fec24 = 0xe9;
    *(uint8_t*)0x7fff001fec23 = 0x8d;
    *(uint8_t*)0x7fff001fec22 = 0xc0;
    *(uint8_t*)0x7fff001fec21 = 0x55;
    *(uint64_t*)0x7fff001fec20 = v4455;

    // 0x180b7438c: mov qword ptr [rbp - 0x218], rax
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v4474;

    // 0x180b743a1: movdqu xmmword ptr [rdx + r9], xmm0
    *(uint128_t*)0x7fff001feda0 = 0x5142ede98dc05562;

    // 0x180b743d2: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xe1153d705324f825;

    // 0x180b74440: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4666;

    // 0x180b744b0: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001feda0 = v4804;

    // 0x180b74513: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4827;

    // 0x180b74570: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v5028;

    // 0x180b74582: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5043;

    // 0x180b745ad: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5091;

    // 0x180b745c4: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5127;

    // 0x180b745ce: cmp rdi, r8
    *(bytes<0>*)<sym> = v5109;

    // 0x180b745da: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b7462f: mov qword ptr [rbp - 0x198], r9
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x2d;
    *(uint8_t*)0x7fff001fec9b = 0xb3;
    *(uint8_t*)0x7fff001fec9a = 0xe3;
    *(uint8_t*)0x7fff001fec99 = 0xc1;
    *(uint64_t*)0x7fff001fec98 = v5261;

    // 0x180b74668: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74672: cmp r9, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v5300;

    // 0x180b74684: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001feda0 = v5210;

    // 0x180b74699: mov qword ptr [rdi + r10], r9
    *(uint64_t*)0x7fff001feda0 = v5401;

    // 0x180b74705: cmp rax, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b7470d: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74771: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5634;

    // 0x180b7478b: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74797: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b747a3: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001feda0 = v5573;

    // 0x180b7481a: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74827: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74880: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5948;

    // 0x180b748a0: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b748b2: mov qword ptr [rax + r12], rdx
    *(uint64_t*)0x7fff001feda0 = v5736;

    // 0x180b748b9: cmp r9, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v5965;

    // 0x180b748bd: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v5118;

    // 0x180b74926: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v6144;

    // 0x180b7494b: cmp rsi, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74955: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74965: mov qword ptr [r10 + rax], r11
    *(uint64_t*)0x7fff001feda0 = v5879;

    // 0x180b749c3: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6329;

    // 0x180b749e5: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b749ef: cmp r11, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74a11: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v6438;

    // 0x180b74a4c: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v4981;

    // 0x180b74a6a: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v6535;

    // 0x180b74a8f: cmp rsi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74aa1: mov qword ptr [rax + r12], r9
    *(uint64_t*)0x7fff001feda0 = v6079;

    // 0x180b74aa8: cmp r10, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v6552;

    // 0x180b74b17: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v6728;

    // 0x180b74b3b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74b45: cmp r9, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74bd9: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xf0;
    *(uint64_t*)0x7fff001fecc0 = v6945;

    // 0x180b74be4: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6964;

    // 0x180b74c04: cmp r8, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v6981;

    // 0x180b74c0f: cmp r8, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b74c19: mov qword ptr [rax + r10], rdx
    *(uint64_t*)0x7fff001feda0 = v6264;

    // 0x180b74c52: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7105;

    // 0x180b74c6e: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7150;

    // 0x180b74c8f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7184;

    // 0x180b74ce0: mov ecx, r9d
    *(bytes<0>*)<sym> = t392;

    // 0x180b74d19: mov ecx, r9d
    *(bytes<0>*)<sym> = t393;

    // 0x180b74d30: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t394;
    *(uint8_t*)0x7fff001fedee = t395;
    *(uint8_t*)0x7fff001feded = t396;
    *(uint8_t*)0x7fff001fedec = t397;
    *(uint8_t*)0x7fff001fedeb = t398;
    *(uint8_t*)0x7fff001fedea = t399;
    *(uint8_t*)0x7fff001fede9 = t400;
    *(uint64_t*)0x7fff001fede8 = v7360;

    // 0x180b74d61: mov ecx, r9d
    *(bytes<0>*)<sym> = t401;

    // 0x180b74d9e: mov ecx, r9d
    *(bytes<0>*)<sym> = t402;

    // 0x180b74dcf: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7546;

    // 0x180b74ddb: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v7563;

    // 0x180b74dfc: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v7604;

    // 0x180b74e0a: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t403;
    *(uint8_t*)0x7fff001fedee = t404;
    *(uint8_t*)0x7fff001feded = t405;
    *(uint8_t*)0x7fff001fedec = t406;
    *(uint8_t*)0x7fff001fedeb = t407;
    *(uint8_t*)0x7fff001fedea = t408;
    *(uint8_t*)0x7fff001fede9 = t409;
    *(uint64_t*)0x7fff001fede8 = v7621;

    // 0x180b74e1b: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t410;
    *(uint8_t*)0x7fff001fecde = t411;
    *(uint8_t*)0x7fff001fecdd = t412;
    *(uint8_t*)0x7fff001fecdc = t413;
    *(uint8_t*)0x7fff001fecdb = t414;
    *(uint8_t*)0x7fff001fecda = t415;
    *(uint8_t*)0x7fff001fecd9 = t416;
    *(uint64_t*)0x7fff001fecd8 = v7641;

    // 0x180b74e55: mov qword ptr [rdx + rcx], rdi
    *(uint64_t*)0x7fff001feda0 = v7704;

    // 0x180b74e60: mov qword ptr [rdx + rcx], r13
    *(uint64_t*)0x7fff001feda0 = v6659;

    // 0x180b74e6e: mov ecx, r9d
    *(bytes<0>*)<sym> = t417;

    // 0x180b74e7b: mov qword ptr [rcx + rdi], rbx
    *(uint64_t*)0x7fff001feda0 = v6833;

    // 0x180b74e95: cmp rdx, rcx
    *(bytes<0>*)<sym> = t418;

    // 0x180b74e9c: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7799;

    // 0x180b74edd: mov qword ptr [rdi + rcx], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v7536;

    // 0x180b74f24: and r13d, eax
    *(bytes<0>*)<sym> = t419;

    // 0x180b74f27: mov qword ptr [rbp - 0x40], r13
    *(uint8_t*)0x7fff001fedf7 = t420;
    *(uint8_t*)0x7fff001fedf6 = t421;
    *(uint8_t*)0x7fff001fedf5 = t422;
    *(uint8_t*)0x7fff001fedf4 = t423;
    *(uint8_t*)0x7fff001fedf3 = t424;
    *(uint8_t*)0x7fff001fedf2 = t425;
    *(uint8_t*)0x7fff001fedf1 = t426;
    *(uint64_t*)0x7fff001fedf0 = v7936;

    // 0x180b74fad: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v8093;

    // 0x180b74ff5: mov dword ptr [rcx + r13], r10d
    *(uint32_t*)0x7fff001feda0 = 0x4de85616;

    // 0x180b7501e: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5a79f008ea99a102;

    // 0x180b75063: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v8287;

    // 0x180b75071: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v8316;

    // 0x180b750af: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8395;

    // 0x180b7510f: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v8496;

    // 0x180b75190: mov qword ptr [rbp - 0xc8], r13
    *(uint64_t*)0x7fff001fed68 = v8639;

    // 0x180b751c8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v8709;

    // 0x180b751fa: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v8621;

    // 0x180b75201: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t427;
    *(uint8_t*)0x7fff001fee0e = t428;
    *(uint8_t*)0x7fff001fee0d = t429;
    *(uint8_t*)0x7fff001fee0c = t430;
    *(uint8_t*)0x7fff001fee0b = t431;
    *(uint8_t*)0x7fff001fee0a = t432;
    *(uint8_t*)0x7fff001fee09 = t433;
    *(uint64_t*)0x7fff001fee08 = v8789;

    // 0x180b75221: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v8818;

    // 0x180b75232: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8842;

    // 0x180b75270: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v8892;

    // 0x180b7528a: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b7529a: cmp rdx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b752dd: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9023;

    // 0x180b75349: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v8661;

    // 0x180b7535e: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v9207;

    // 0x180b753b3: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v9298;

    // 0x180b753bd: mov qword ptr [rbp - 0xf0], rsi
    *(uint64_t*)0x7fff001fed40 = v9317;

    // 0x180b7541c: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t434;
    *(uint8_t*)0x7fff001fed3e = t435;
    *(uint8_t*)0x7fff001fed3d = t436;
    *(uint8_t*)0x7fff001fed3c = t437;
    *(uint8_t*)0x7fff001fed3b = t438;
    *(uint8_t*)0x7fff001fed3a = t439;
    *(uint8_t*)0x7fff001fed39 = t440;
    *(uint64_t*)0x7fff001fed38 = v9439;

    // 0x180b75540: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b75548: cmp rcx, qword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = v9771;

    // 0x180b755d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v9968;

    // 0x180b755e6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b755f9: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b75607: mov qword ptr [rcx], r8
    *(uint8_t*)0x7fff001fee47 = t441;
    *(uint8_t*)0x7fff001fee46 = t442;
    *(uint8_t*)0x7fff001fee45 = t443;
    *(uint8_t*)0x7fff001fee44 = t444;
    *(uint8_t*)0x7fff001fee43 = t445;
    *(uint8_t*)0x7fff001fee42 = t446;
    *(uint8_t*)0x7fff001fee41 = t447;
    *(uint64_t*)0x7fff001fee40 = v10040;

    // 0x180b75611: mov qword ptr [rcx + 0x18], rsi
    *(uint64_t*)0x7fff001fee58 = v10053;

    // 0x180b7561c: mov qword ptr [rcx + 0x20], rsi
    *(uint64_t*)0x7fff001fee60 = v10066;

    // 0x180b75620: mov qword ptr [rcx + 0x38], r10
    *(uint8_t*)0x7fff001fee7f = t448;
    *(uint8_t*)0x7fff001fee7e = t449;
    *(uint8_t*)0x7fff001fee7d = t450;
    *(uint8_t*)0x7fff001fee7c = t451;
    *(uint8_t*)0x7fff001fee7b = t452;
    *(uint8_t*)0x7fff001fee7a = t453;
    *(uint8_t*)0x7fff001fee79 = t454;
    *(uint64_t*)0x7fff001fee78 = v9229;

    // 0x180b7562b: mov qword ptr [rcx + 0x68], rsi
    *(uint64_t*)0x7fff001feea8 = v10090;

    // 0x180b75636: mov qword ptr [rcx + 0x70], rsi
    *(uint64_t*)0x7fff001feeb0 = v10103;

    // 0x180b75641: mov qword ptr [rcx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t455;
    *(uint8_t*)0x7fff001feebe = t456;
    *(uint8_t*)0x7fff001feebd = t457;
    *(uint8_t*)0x7fff001feebc = t458;
    *(uint8_t*)0x7fff001feebb = t459;
    *(uint8_t*)0x7fff001feeba = t460;
    *(uint8_t*)0x7fff001feeb9 = t461;
    *(uint64_t*)0x7fff001feeb8 = v10116;

    // 0x180b75645: mov qword ptr [rcx + 0x80], r12
    *(uint64_t*)0x7fff001feec0 = v9728;

    // 0x180b7564c: mov qword ptr [rcx + 0xa0], r11
    *(uint8_t*)0x7fff001feee7 = t462;
    *(uint8_t*)0x7fff001feee6 = t463;
    *(uint8_t*)0x7fff001feee5 = t464;
    *(uint8_t*)0x7fff001feee4 = t465;
    *(uint8_t*)0x7fff001feee3 = t466;
    *(uint8_t*)0x7fff001feee2 = t467;
    *(uint8_t*)0x7fff001feee1 = t468;
    *(uint64_t*)0x7fff001feee0 = v9899;

    // 0x180b756a5: mov qword ptr [rsi + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t469;
    *(uint8_t*)0x7fff001feefe = t470;
    *(uint8_t*)0x7fff001feefd = t471;
    *(uint8_t*)0x7fff001feefc = t472;
    *(uint8_t*)0x7fff001feefb = t473;
    *(uint8_t*)0x7fff001feefa = t474;
    *(uint8_t*)0x7fff001feef9 = t475;
    *(uint64_t*)0x7fff001feef8 = v10255;

    // 0x180b75700: mov qword ptr [r11 + 0xc8], rax
    *(uint64_t*)0x7fff001fef08 = v10346;

    // 0x180b75772: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v10465;

    // 0x180b75832: mov qword ptr [rcx + 0x120], r14
    *(uint8_t*)0x7fff001fef67 = t476;
    *(uint8_t*)0x7fff001fef66 = t477;
    *(uint8_t*)0x7fff001fef65 = t478;
    *(uint8_t*)0x7fff001fef64 = t479;
    *(uint8_t*)0x7fff001fef63 = t480;
    *(uint8_t*)0x7fff001fef62 = t481;
    *(uint8_t*)0x7fff001fef61 = t482;
    *(uint64_t*)0x7fff001fef60 = v10447;

    // 0x180b7587c: mov qword ptr [rcx + 0x148], rdi
    *(uint64_t*)0x7fff001fef88 = v10491;

    // 0x180b758d5: mov qword ptr [r13 + 0x140], rcx
    *(uint64_t*)0x7fff001fef80 = v10889;

    // 0x180b758e2: mov qword ptr [r13 + 0x170], r11
    *(uint64_t*)0x7fff001fefb0 = v10635;

    // 0x180b758ef: mov qword ptr [r13 + 0x188], r14
    *(uint64_t*)0x7fff001fefc8 = v10937;

    // 0x180b758f6: mov qword ptr [r13 + 0x180], rax
    *(uint64_t*)0x7fff001fefc0 = v10929;

    // 0x180b759aa: mov qword ptr [r13 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t483;
    *(uint8_t*)0x7fff001fefde = t484;
    *(uint8_t*)0x7fff001fefdd = t485;
    *(uint8_t*)0x7fff001fefdc = t486;
    *(uint8_t*)0x7fff001fefdb = t487;
    *(uint8_t*)0x7fff001fefda = t488;
    *(uint8_t*)0x7fff001fefd9 = t489;
    *(uint64_t*)0x7fff001fefd8 = v11135;

    // 0x1800117e0: push r15
    *(uint8_t*)0x7fff001feff7 = t490;
    *(uint8_t*)0x7fff001feff6 = t491;
    *(uint8_t*)0x7fff001feff5 = t492;
    *(uint8_t*)0x7fff001feff4 = t493;
    *(uint8_t*)0x7fff001feff3 = t494;
    *(uint8_t*)0x7fff001feff2 = t495;
    *(uint8_t*)0x7fff001feff1 = t496;
    *(uint64_t*)0x7fff001feff0 = v11412;

    // 0x1800117e2: push r14
    *(uint8_t*)0x7fff001fefef = t497;
    *(uint8_t*)0x7fff001fefee = t498;
    *(uint8_t*)0x7fff001fefed = t499;
    *(uint8_t*)0x7fff001fefec = t500;
    *(uint8_t*)0x7fff001fefeb = t501;
    *(uint8_t*)0x7fff001fefea = t502;
    *(uint8_t*)0x7fff001fefe9 = t503;
    *(uint64_t*)0x7fff001fefe8 = v11416;

    // 0x1800117e4: push r12
    *(uint64_t*)0x7fff001fefe0 = v11426;

    // 0x1800117e6: push rsi
    *(uint8_t*)0x7fff001fefdf = t504;
    *(uint8_t*)0x7fff001fefde = t505;
    *(uint8_t*)0x7fff001fefdd = t506;
    *(uint8_t*)0x7fff001fefdc = t507;
    *(uint8_t*)0x7fff001fefdb = t508;
    *(uint8_t*)0x7fff001fefda = t509;
    *(uint8_t*)0x7fff001fefd9 = t510;
    *(uint64_t*)0x7fff001fefd8 = v11432;

    // 0x1800117e7: push rdi
    *(uint8_t*)0x7fff001fefd7 = t511;
    *(uint8_t*)0x7fff001fefd6 = t512;
    *(uint8_t*)0x7fff001fefd5 = t513;
    *(uint8_t*)0x7fff001fefd4 = t514;
    *(uint8_t*)0x7fff001fefd3 = t515;
    *(uint8_t*)0x7fff001fefd2 = t516;
    *(uint8_t*)0x7fff001fefd1 = t517;
    *(uint64_t*)0x7fff001fefd0 = v11390;

    // 0x1800117e8: push rbx
    *(uint8_t*)0x7fff001fefcf = t518;
    *(uint8_t*)0x7fff001fefce = t519;
    *(uint8_t*)0x7fff001fefcd = t520;
    *(uint8_t*)0x7fff001fefcc = t521;
    *(uint8_t*)0x7fff001fefcb = t522;
    *(uint8_t*)0x7fff001fefca = t523;
    *(uint8_t*)0x7fff001fefc9 = t524;
    *(uint64_t*)0x7fff001fefc8 = v11424;

    // 0x180011874: cmp rsi, r11
    *(bytes<0>*)<sym> = 0x2e48bbe28f5e03db;

    // 0x180011879: mov qword ptr [rbx + 0x10], rsi
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x0;
    *(uint8_t*)0x7fff001ff183 = 0x0;
    *(uint8_t*)0x7fff001ff182 = 0x0;
    *(uint8_t*)0x7fff001ff181 = 0x0;
    *(uint64_t*)0x7fff001ff180 = v11548;

    // 0x180011884: mov qword ptr [rbx + 0x18], rcx
    *(uint8_t*)0x7fff001ff18f = 0xf5;
    *(uint8_t*)0x7fff001ff18e = 0xfc;
    *(uint8_t*)0x7fff001ff18d = 0xf7;
    *(uint8_t*)0x7fff001ff18c = 0x3d;
    *(uint8_t*)0x7fff001ff18b = 0xcf;
    *(uint8_t*)0x7fff001ff18a = 0x12;
    *(uint8_t*)0x7fff001ff189 = 0xff;
    *(uint64_t*)0x7fff001ff188 = v11668;

    // 0x180291f3a: cmp r8, 0xf
    *(bytes<0>*)<sym> = 0xfffffffffffffff1;

    // 0x1800118a3: mov word ptr [rbx + rsi*2], 0
    *(uint8_t*)0x7fff001ff171 = 0x0;
    *(uint8_t*)0x7fff001ff170 = 0x0;
    *(uint16_t*)0x7fff001ff170 = 0x0;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t525;
    *(uint8_t*)0x7fff001fee4e = t526;
    *(uint8_t*)0x7fff001fee4d = t527;
    *(uint8_t*)0x7fff001fee4c = t528;
    *(uint8_t*)0x7fff001fee4b = t529;
    *(uint8_t*)0x7fff001fee4a = t530;
    *(uint8_t*)0x7fff001fee49 = t531;
    *(uint64_t*)0x7fff001fee48 = v11768;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t532;
    *(uint8_t*)0x7fff001fee36 = t533;
    *(uint8_t*)0x7fff001fee35 = t534;
    *(uint8_t*)0x7fff001fee34 = t535;
    *(uint8_t*)0x7fff001fee33 = t536;
    *(uint8_t*)0x7fff001fee32 = t537;
    *(uint8_t*)0x7fff001fee31 = t538;
    *(uint64_t*)0x7fff001fee30 = v11724;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v11834;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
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
    *(uint64_t*)0x7fff001fee78 = v11701;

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
    *(uint8_t*)0x7fff001fee2f = t539;
    *(uint8_t*)0x7fff001fee2e = t540;
    *(uint8_t*)0x7fff001fee2d = t541;
    *(uint8_t*)0x7fff001fee2c = t542;
    *(uint8_t*)0x7fff001fee2b = t543;
    *(uint8_t*)0x7fff001fee2a = t544;
    *(uint8_t*)0x7fff001fee29 = t545;
    *(uint64_t*)0x7fff001fee28 = v11848;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t546;
    *(uint8_t*)0x7fff001fee26 = t547;
    *(uint8_t*)0x7fff001fee25 = t548;
    *(uint8_t*)0x7fff001fee24 = t549;
    *(uint8_t*)0x7fff001fee23 = t550;
    *(uint8_t*)0x7fff001fee22 = t551;
    *(uint8_t*)0x7fff001fee21 = t552;
    *(uint64_t*)0x7fff001fee20 = v11765;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v11959;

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
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t553;
    *(uint8_t*)0x7fff001feebe = t554;
    *(uint8_t*)0x7fff001feebd = t555;
    *(uint8_t*)0x7fff001feebc = t556;
    *(uint8_t*)0x7fff001feebb = t557;
    *(uint8_t*)0x7fff001feeba = t558;
    *(uint8_t*)0x7fff001feeb9 = t559;
    *(uint64_t*)0x7fff001feeb8 = v11708;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t560;
    *(uint8_t*)0x7fff001feec6 = t561;
    *(uint8_t*)0x7fff001feec5 = t562;
    *(uint8_t*)0x7fff001feec4 = t563;
    *(uint8_t*)0x7fff001feec3 = t564;
    *(uint8_t*)0x7fff001feec2 = t565;
    *(uint8_t*)0x7fff001feec1 = t566;
    *(uint64_t*)0x7fff001feec0 = v11710;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint64_t*)0x7fff001feec8 = v11637;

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
    *(uint8_t*)0x7fff001feee7 = t567;
    *(uint8_t*)0x7fff001feee6 = t568;
    *(uint8_t*)0x7fff001feee5 = t569;
    *(uint8_t*)0x7fff001feee4 = t570;
    *(uint8_t*)0x7fff001feee3 = t571;
    *(uint8_t*)0x7fff001feee2 = t572;
    *(uint8_t*)0x7fff001feee1 = t573;
    *(uint64_t*)0x7fff001feee0 = v11780;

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
    *(uint8_t*)0x7fff001feeff = t574;
    *(uint8_t*)0x7fff001feefe = t575;
    *(uint8_t*)0x7fff001feefd = t576;
    *(uint8_t*)0x7fff001feefc = t577;
    *(uint8_t*)0x7fff001feefb = t578;
    *(uint8_t*)0x7fff001feefa = t579;
    *(uint8_t*)0x7fff001feef9 = t580;
    *(uint64_t*)0x7fff001feef8 = v11777;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t581;
    *(uint8_t*)0x7fff001fee36 = t582;
    *(uint8_t*)0x7fff001fee35 = t583;
    *(uint8_t*)0x7fff001fee34 = t584;
    *(uint8_t*)0x7fff001fee33 = t585;
    *(uint8_t*)0x7fff001fee32 = t586;
    *(uint8_t*)0x7fff001fee31 = t587;
    *(uint64_t*)0x7fff001fee30 = v11975;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v12123;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint64_t*)0x7fff001fef08 = v11740;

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
    *(uint8_t*)0x7fff001fef37 = t588;
    *(uint8_t*)0x7fff001fef36 = t589;
    *(uint8_t*)0x7fff001fef35 = t590;
    *(uint8_t*)0x7fff001fef34 = t591;
    *(uint8_t*)0x7fff001fef33 = t592;
    *(uint8_t*)0x7fff001fef32 = t593;
    *(uint8_t*)0x7fff001fef31 = t594;
    *(uint64_t*)0x7fff001fef30 = v11972;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v11774;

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
    *(uint8_t*)0x7fff001fef67 = t595;
    *(uint8_t*)0x7fff001fef66 = t596;
    *(uint8_t*)0x7fff001fef65 = t597;
    *(uint8_t*)0x7fff001fef64 = t598;
    *(uint8_t*)0x7fff001fef63 = t599;
    *(uint8_t*)0x7fff001fef62 = t600;
    *(uint8_t*)0x7fff001fef61 = t601;
    *(uint64_t*)0x7fff001fef60 = v11771;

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
    *(uint8_t*)0x7fff001fef7f = t602;
    *(uint8_t*)0x7fff001fef7e = t603;
    *(uint8_t*)0x7fff001fef7d = t604;
    *(uint8_t*)0x7fff001fef7c = t605;
    *(uint8_t*)0x7fff001fef7b = t606;
    *(uint8_t*)0x7fff001fef7a = t607;
    *(uint8_t*)0x7fff001fef79 = t608;
    *(uint64_t*)0x7fff001fef78 = v11436;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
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
    *(uint8_t*)0x7fff001fefb7 = t609;
    *(uint8_t*)0x7fff001fefb6 = t610;
    *(uint8_t*)0x7fff001fefb5 = t611;
    *(uint8_t*)0x7fff001fefb4 = t612;
    *(uint8_t*)0x7fff001fefb3 = t613;
    *(uint8_t*)0x7fff001fefb2 = t614;
    *(uint8_t*)0x7fff001fefb1 = t615;
    *(uint64_t*)0x7fff001fefb0 = v12136;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t616;
    *(uint8_t*)0x7fff001fefbe = t617;
    *(uint8_t*)0x7fff001fefbd = t618;
    *(uint8_t*)0x7fff001fefbc = t619;
    *(uint8_t*)0x7fff001fefbb = t620;
    *(uint8_t*)0x7fff001fefba = t621;
    *(uint8_t*)0x7fff001fefb9 = t622;
    *(uint64_t*)0x7fff001fefb8 = v11446;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint64_t*)0x7fff001fefd0 = v11726;

    // 0x18039d7e1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v12402;

    // 0x1808fd10a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v12435;

    // 0x1808fd11b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v12456;

    // 0x1804d5bfb: push rbp
    *(uint8_t*)0x7fff001fee37 = t616;
    *(uint8_t*)0x7fff001fee36 = t617;
    *(uint8_t*)0x7fff001fee35 = t618;
    *(uint8_t*)0x7fff001fee34 = t619;
    *(uint8_t*)0x7fff001fee33 = t620;
    *(uint8_t*)0x7fff001fee32 = t621;
    *(uint8_t*)0x7fff001fee31 = t622;
    *(uint64_t*)0x7fff001fee30 = v11446;

    // 0x1804d5c2c: cmp r10, rax
    *(bytes<0>*)<sym> = 0x67e7918d868b99d4;

    // 0x1804d5c4d: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v12555;

    // 0x1804d5c65: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v12549;

    // 0x1804d5c93: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v12551;

    // 0x1804d5ca7: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v12689;

    // 0x1804d5cbb: mov qword ptr [rbp - 0x48], r10
    *(uint8_t*)0x7fff001fedef = 0xf0;
    *(uint8_t*)0x7fff001fedee = 0x75;
    *(uint8_t*)0x7fff001feded = 0x2e;
    *(uint8_t*)0x7fff001fedec = 0x2;
    *(uint8_t*)0x7fff001fedeb = 0xf2;
    *(uint8_t*)0x7fff001fedea = 0x46;
    *(uint8_t*)0x7fff001fede9 = 0x6f;
    *(uint64_t*)0x7fff001fede8 = v12519;

    // 0x1804d5ccf: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12740;

    // 0x1804d5cee: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1804d5cf6: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x8000;

    // 0x1804d5d08: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v12517;

    // 0x1804d5d11: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x1804d5da4: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xd6;

    // 0x1804d5e21: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v12885;

    // 0x1804d5e2b: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x13;
    *(uint8_t*)0x7fff001fed76 = 0xfd;
    *(uint8_t*)0x7fff001fed75 = 0x42;
    *(uint8_t*)0x7fff001fed74 = 0x47;
    *(uint8_t*)0x7fff001fed73 = 0x78;
    *(uint8_t*)0x7fff001fed72 = 0x3a;
    *(uint8_t*)0x7fff001fed71 = 0x21;
    *(uint64_t*)0x7fff001fed70 = v13219;

    // 0x1804d5e36: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x1;
    *(uint8_t*)0x7fff001feceb = 0x7f;
    *(uint8_t*)0x7fff001fecea = 0xff;
    *(uint8_t*)0x7fff001fece9 = 0xb6;
    *(uint64_t*)0x7fff001fece8 = v13232;

    // 0x1804d5e41: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t623;
    *(uint8_t*)0x7fff001fed26 = t624;
    *(uint8_t*)0x7fff001fed25 = t625;
    *(uint8_t*)0x7fff001fed24 = t626;
    *(uint8_t*)0x7fff001fed23 = t627;
    *(uint8_t*)0x7fff001fed22 = t628;
    *(uint8_t*)0x7fff001fed21 = t629;
    *(uint64_t*)0x7fff001fed20 = v13245;

    // 0x1804d5e4f: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t630;
    *(uint8_t*)0x7fff001fed9e = t631;
    *(uint8_t*)0x7fff001fed9d = t632;
    *(uint8_t*)0x7fff001fed9c = t633;
    *(uint8_t*)0x7fff001fed9b = t634;
    *(uint8_t*)0x7fff001fed9a = t635;
    *(uint8_t*)0x7fff001fed99 = t636;
    *(uint64_t*)0x7fff001fed98 = v13258;

    // 0x1804d5e5d: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xd1;
    *(uint8_t*)0x7fff001fed1e = 0xb7;
    *(uint8_t*)0x7fff001fed1d = 0x44;
    *(uint8_t*)0x7fff001fed1c = 0x1d;
    *(uint8_t*)0x7fff001fed1b = 0x70;
    *(uint8_t*)0x7fff001fed1a = 0xa1;
    *(uint8_t*)0x7fff001fed19 = 0xfc;
    *(uint64_t*)0x7fff001fed18 = v13271;

    // 0x1804d5e6b: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t637;
    *(uint8_t*)0x7fff001feda6 = t638;
    *(uint8_t*)0x7fff001feda5 = t639;
    *(uint8_t*)0x7fff001feda4 = t640;
    *(uint8_t*)0x7fff001feda3 = t641;
    *(uint8_t*)0x7fff001feda2 = t642;
    *(uint8_t*)0x7fff001feda1 = t643;
    *(uint64_t*)0x7fff001feda0 = v13284;

    // 0x1804d5e79: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t644;
    *(uint8_t*)0x7fff001fedae = t645;
    *(uint8_t*)0x7fff001fedad = t646;
    *(uint8_t*)0x7fff001fedac = t647;
    *(uint8_t*)0x7fff001fedab = t648;
    *(uint8_t*)0x7fff001fedaa = t649;
    *(uint8_t*)0x7fff001feda9 = t650;
    *(uint64_t*)0x7fff001feda8 = v13297;

    // 0x1804d5e87: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t651;
    *(uint8_t*)0x7fff001fed7e = t652;
    *(uint8_t*)0x7fff001fed7d = t653;
    *(uint8_t*)0x7fff001fed7c = t654;
    *(uint8_t*)0x7fff001fed7b = t655;
    *(uint8_t*)0x7fff001fed7a = t656;
    *(uint8_t*)0x7fff001fed79 = t657;
    *(uint64_t*)0x7fff001fed78 = v13310;

    // 0x1804d5e95: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x80;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v13323;

    // 0x1804d5eaa: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v13338;

    // 0x1804d5ebc: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x97;
    *(uint8_t*)0x7fff001fecfe = 0xe1;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0xdd;
    *(uint8_t*)0x7fff001fecfb = 0x13;
    *(uint8_t*)0x7fff001fecfa = 0xe6;
    *(uint8_t*)0x7fff001fecf9 = 0xcf;
    *(uint64_t*)0x7fff001fecf8 = v13353;

    // 0x1804d5ee2: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v13411;

    // 0x1804d5eff: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13434;

    // 0x1804d5f09: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13461;

    // 0x1804d5f15: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v13482;

    // 0x1804d5f32: cmp cl, 7
    *(bytes<0>*)<sym> = 0xfa;

    // 0x1804d5f3b: cmp sil, al
    *(bytes<0>*)<sym> = 0x2;

    // 0x1804d5f41: cmp sil, cl
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804d5f5e: cmp al, 0xfd
    *(bytes<0>*)<sym> = 0x4;

    // 0x1804d5f67: cmp r8b, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x1804d5f70: cmp dl, 3
    *(bytes<0>*)<sym> = 0x2;

    // 0x1804d5f88: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v13695;

    // 0x1804d5fa1: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x4;
    *(uint8_t*)0x7fff001fed09 = 0xf9;
    *(uint64_t*)0x7fff001fed08 = v13717;

    // 0x1804d5fa8: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x13;
    *(uint8_t*)0x7fff001fed02 = 0xe6;
    *(uint8_t*)0x7fff001fed01 = 0xcf;
    *(uint64_t*)0x7fff001fed00 = v13497;

    // 0x1804d5fb8: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0xc9;
    *(uint64_t*)0x7fff001fed10 = v13721;

    // 0x1804d5fdb: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x99300;

    // 0x1804d5fe2: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x4f9b3;

    // 0x1804d6036: cmp esi, r13d
    *(bytes<0>*)<sym> = 0xfff8081b;

    // 0x1804d6087: cmp esi, edi
    *(bytes<0>*)<sym> = 0x1400;

    // 0x1804d608e: cmp esi, edx
    *(bytes<0>*)<sym> = 0xfff91e4a;

    // 0x1804d60b2: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v13710;

    // 0x1804d60db: cmp esi, eax
    *(bytes<0>*)<sym> = 0x3f5db;

    // 0x1804d60e8: cmp esi, eax
    *(bytes<0>*)<sym> = 0x6;

    // 0x1804d613c: cmp ecx, edx
    *(bytes<0>*)<sym> = 0xfffed02d;

    // 0x1804d6156: cmp edx, edi
    *(bytes<0>*)<sym> = 0xa7000;

    // 0x1804d6161: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2;

    // 0x1804d618d: cmp r15, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d6190: adc ecx, 0
    *(bytes<0>*)<sym> = t658;

    // 0x1804d61d9: cmp al, dl
    *(bytes<0>*)<sym> = 0xfd;

    // 0x1804d61de: cmp dl, sil
    *(bytes<0>*)<sym> = 0x3;

    // 0x1804d623f: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d6248: cmp al, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d6276: cmp r9b, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d6280: test dl, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d628c: cmp dil, sil
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d6299: test r13b, 7
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d62e9: cmp edi, ecx
    *(bytes<0>*)<sym> = 0xa7016;

    // 0x1804d62f6: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1804d6361: cmp esi, edx
    *(bytes<0>*)<sym> = 0x1;

    // 0x1804d636f: mov qword ptr [rbp - 0xf8], r9
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x95;
    *(uint8_t*)0x7fff001fed3a = 0xca;
    *(uint8_t*)0x7fff001fed39 = 0x70;
    *(uint64_t*)0x7fff001fed38 = v15323;

    // 0x1804d6376: mov dword ptr [rcx + rax], r9d
    *(uint8_t*)0x7fff001fece3 = 0x95;
    *(uint8_t*)0x7fff001fece2 = 0xca;
    *(uint8_t*)0x7fff001fece1 = 0x70;
    *(uint32_t*)0x7fff001fece0 = 0x95ca7097;

    // 0x1804d63bf: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v15409;

    // 0x1804d63c7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v15427;

    // 0x1804d6400: cmp rcx, 1
    *(bytes<0>*)<sym> = 0x226a358f68;

    // 0x1804d6408: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x10;

    // 0x1804d6498: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v15456;

    // 0x1804d654c: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v15934;

    // 0x1804d65b0: cmp rax, 1
    *(bytes<0>*)<sym> = 0x226a358f68;

    // 0x1804d65b8: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x10;

    // 0x1804d6650: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x97;
    *(uint8_t*)0x7fff001fed2e = 0xe1;
    *(uint8_t*)0x7fff001fed2d = 0x24;
    *(uint8_t*)0x7fff001fed2c = 0xdd;
    *(uint8_t*)0x7fff001fed2b = 0x95;
    *(uint8_t*)0x7fff001fed2a = 0xca;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v16138;

    // 0x1804d66f3: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v16477;

    // 0x1804d677d: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v16636;

    // 0x1804d6808: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v16793;

    // 0x1804d6834: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v16865;

    // 0x1804d68ff: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x97;
    *(uint8_t*)0x7fff001fedc6 = 0xe1;
    *(uint8_t*)0x7fff001fedc5 = 0x24;
    *(uint8_t*)0x7fff001fedc4 = 0xdd;
    *(uint8_t*)0x7fff001fedc3 = 0x95;
    *(uint8_t*)0x7fff001fedc2 = 0xca;
    *(uint8_t*)0x7fff001fedc1 = 0x70;
    *(uint64_t*)0x7fff001fedc0 = v16906;

    // 0x1804d69f2: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v17371;

    // 0x1804d6a0f: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0xa3;
    *(uint8_t*)0x7fff001fed36 = 0xb3;
    *(uint8_t*)0x7fff001fed35 = 0x5;
    *(uint8_t*)0x7fff001fed34 = 0x7c;
    *(uint8_t*)0x7fff001fed33 = 0x5f;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0x6f;
    *(uint64_t*)0x7fff001fed30 = v17419;

    // 0x1804d6a22: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v17443;

    // 0x1804d6a2c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v17465;

    // 0x1804d6a33: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v17483;

    // 0x1804d6b54: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v17575;

    // 0x1804d6b5b: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v17828;

    // 0x1804d6b6c: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v17857;

    // 0x1804d6ba0: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v17923;

    // 0x1804d6bbd: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0xa4;
    *(uint8_t*)0x7fff001fed46 = 0x56;
    *(uint8_t*)0x7fff001fed45 = 0x43;
    *(uint8_t*)0x7fff001fed44 = 0xed;
    *(uint8_t*)0x7fff001fed43 = 0xb4;
    *(uint8_t*)0x7fff001fed42 = 0x7e;
    *(uint8_t*)0x7fff001fed41 = 0x17;
    *(uint64_t*)0x7fff001fed40 = v17970;

    // 0x1804d6bef: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v18032;

    // 0x1804d6bfe: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0xbc;
    *(uint8_t*)0x7fff001fed66 = 0x89;
    *(uint8_t*)0x7fff001fed65 = 0x51;
    *(uint8_t*)0x7fff001fed64 = 0x7;
    *(uint8_t*)0x7fff001fed63 = 0xe0;
    *(uint8_t*)0x7fff001fed62 = 0x46;
    *(uint8_t*)0x7fff001fed61 = 0xd1;
    *(uint64_t*)0x7fff001fed60 = v18051;

    // 0x1804d6c05: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v18047;

    // 0x1804d6c5b: mov ecx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1804d6c64: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v18183;

    // 0x1804d6ca1: mov ecx, eax
    *(bytes<0>*)<sym> = t660;

    // 0x1804d6ce1: mov ecx, esi
    *(bytes<0>*)<sym> = t661;

    // 0x1804d6d14: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v18375;

    // 0x1804d6d45: mov ecx, esi
    *(bytes<0>*)<sym> = t662;

    // 0x1804d6d66: cmp r12, rax
    *(bytes<0>*)<sym> = t663;

    // 0x1804d6d9a: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v18527;

    // 0x1804d6da5: mov ecx, esi
    *(bytes<0>*)<sym> = t664;

    // 0x1804d6daa: movzx ecx, bl
    *(bytes<0>*)<sym> = t665;
    *(bytes<0>*)<sym> = t666;

    // 0x1804d6dad: and edi, ecx
    *(bytes<0>*)<sym> = t667;

    // 0x1804d6e02: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t668;
    *(uint8_t*)0x7fff001fed56 = t669;
    *(uint8_t*)0x7fff001fed55 = t670;
    *(uint8_t*)0x7fff001fed54 = t671;
    *(uint8_t*)0x7fff001fed53 = t672;
    *(uint8_t*)0x7fff001fed52 = t673;
    *(uint8_t*)0x7fff001fed51 = t674;
    *(uint64_t*)0x7fff001fed50 = v18564;

    // 0x1804d6e0f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t675;
    *(uint8_t*)0x7fff001feda6 = t676;
    *(uint8_t*)0x7fff001feda5 = t677;
    *(uint8_t*)0x7fff001feda4 = t678;
    *(uint8_t*)0x7fff001feda3 = t679;
    *(uint8_t*)0x7fff001feda2 = t680;
    *(uint8_t*)0x7fff001feda1 = t681;
    *(uint64_t*)0x7fff001feda0 = v18690;

    // 0x1804d6ee8: mov qword ptr [rbp - 0x20], rbx
    *(uint8_t*)0x7fff001fee17 = t682;
    *(uint8_t*)0x7fff001fee16 = t683;
    *(uint8_t*)0x7fff001fee15 = t684;
    *(uint8_t*)0x7fff001fee14 = t685;
    *(uint8_t*)0x7fff001fee13 = t686;
    *(uint8_t*)0x7fff001fee12 = t687;
    *(uint8_t*)0x7fff001fee11 = t688;
    *(uint64_t*)0x7fff001fee10 = v18933;

    // 0x1804d6ef6: mov qword ptr [rax], rdi
    *(uint8_t*)0x7fff001fee47 = t689;
    *(uint8_t*)0x7fff001fee46 = t690;
    *(uint8_t*)0x7fff001fee45 = t691;
    *(uint8_t*)0x7fff001fee44 = t692;
    *(uint8_t*)0x7fff001fee43 = t693;
    *(uint8_t*)0x7fff001fee42 = t694;
    *(uint8_t*)0x7fff001fee41 = t695;
    *(uint64_t*)0x7fff001fee40 = v18698;

    // 0x1804d6ef9: mov qword ptr [rax + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t696;
    *(uint8_t*)0x7fff001fee7e = t697;
    *(uint8_t*)0x7fff001fee7d = t698;
    *(uint8_t*)0x7fff001fee7c = t699;
    *(uint8_t*)0x7fff001fee7b = t700;
    *(uint8_t*)0x7fff001fee7a = t701;
    *(uint8_t*)0x7fff001fee79 = t702;
    *(uint64_t*)0x7fff001fee78 = v18955;

    // 0x1804d6f36: mov qword ptr [rsi + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t703;
    *(uint8_t*)0x7fff001feebe = t704;
    *(uint8_t*)0x7fff001feebd = t705;
    *(uint8_t*)0x7fff001feebc = t706;
    *(uint8_t*)0x7fff001feebb = t707;
    *(uint8_t*)0x7fff001feeba = t708;
    *(uint8_t*)0x7fff001feeb9 = t709;
    *(uint64_t*)0x7fff001feeb8 = v19034;

    // 0x1804d6f64: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x1d13e6cf80;

    // 0x1804d6f75: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x1d13e6cfff;

    // 0x1804d6f90: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x8e;
    *(uint8_t*)0x7fff001fedbe = 0xfe;
    *(uint8_t*)0x7fff001fedbd = 0x27;
    *(uint8_t*)0x7fff001fedbc = 0xef;
    *(uint8_t*)0x7fff001fedbb = 0xd3;
    *(uint8_t*)0x7fff001fedba = 0x4b;
    *(uint8_t*)0x7fff001fedb9 = 0x39;
    *(uint64_t*)0x7fff001fedb8 = v19151;

    // 0x1804d6feb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x77;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0x39;
    *(uint8_t*)0x7fff001feddc = 0x95;
    *(uint8_t*)0x7fff001feddb = 0x5b;
    *(uint8_t*)0x7fff001fedda = 0x43;
    *(uint8_t*)0x7fff001fedd9 = 0x5b;
    *(uint64_t*)0x7fff001fedd8 = v19264;

    // 0x1804d6ffc: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x79;
    *(uint8_t*)0x7fff001fed9e = 0xbd;
    *(uint8_t*)0x7fff001fed9d = 0x24;
    *(uint8_t*)0x7fff001fed9c = 0x6f;
    *(uint8_t*)0x7fff001fed9b = 0x7c;
    *(uint8_t*)0x7fff001fed9a = 0x69;
    *(uint8_t*)0x7fff001fed99 = 0x2;
    *(uint64_t*)0x7fff001fed98 = v19284;

    // 0x1804d7048: mov qword ptr [r8 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = t710;
    *(uint8_t*)0x7fff001feec6 = t711;
    *(uint8_t*)0x7fff001feec5 = t712;
    *(uint8_t*)0x7fff001feec4 = t713;
    *(uint8_t*)0x7fff001feec3 = t714;
    *(uint8_t*)0x7fff001feec2 = t715;
    *(uint8_t*)0x7fff001feec1 = t716;
    *(uint64_t*)0x7fff001feec0 = v19416;

    // 0x1804d70ed: mov qword ptr [r8 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = 0xd1;
    *(uint8_t*)0x7fff001feece = 0xb7;
    *(uint8_t*)0x7fff001feecd = 0x44;
    *(uint8_t*)0x7fff001feecc = 0x1d;
    *(uint8_t*)0x7fff001feecb = 0x70;
    *(uint8_t*)0x7fff001feeca = 0xa1;
    *(uint8_t*)0x7fff001feec9 = 0xfc;
    *(uint64_t*)0x7fff001feec8 = v19613;

    // 0x1804d72b4: mov qword ptr [r12 + 0xc8], r8
    *(uint8_t*)0x7fff001fef0f = t717;
    *(uint8_t*)0x7fff001fef0e = t718;
    *(uint8_t*)0x7fff001fef0d = t719;
    *(uint8_t*)0x7fff001fef0c = t720;
    *(uint8_t*)0x7fff001fef0b = t721;
    *(uint8_t*)0x7fff001fef0a = t722;
    *(uint8_t*)0x7fff001fef09 = t723;
    *(uint64_t*)0x7fff001fef08 = v20161;

    // 0x1804d72d0: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t724;
    *(uint8_t*)0x7fff001fedae = t725;
    *(uint8_t*)0x7fff001fedad = t726;
    *(uint8_t*)0x7fff001fedac = t727;
    *(uint8_t*)0x7fff001fedab = t728;
    *(uint8_t*)0x7fff001fedaa = t729;
    *(uint8_t*)0x7fff001feda9 = t730;
    *(uint64_t*)0x7fff001feda8 = v20198;

    // 0x1804d73a3: cmp r11, rdi
    *(bytes<0>*)<sym> = 0xffffffffec193080;

    // 0x1804d73b1: mov qword ptr [r12 + 0x120], r11
    *(uint8_t*)0x7fff001fef67 = t731;
    *(uint8_t*)0x7fff001fef66 = t732;
    *(uint8_t*)0x7fff001fef65 = t733;
    *(uint8_t*)0x7fff001fef64 = t734;
    *(uint8_t*)0x7fff001fef63 = t735;
    *(uint8_t*)0x7fff001fef62 = t736;
    *(uint8_t*)0x7fff001fef61 = t737;
    *(uint64_t*)0x7fff001fef60 = v20453;

    // 0x1804d73b9: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x99300;

    // 0x1804d73bf: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t738;
    *(uint8_t*)0x7fff001fefb6 = t739;
    *(uint8_t*)0x7fff001fefb5 = t740;
    *(uint8_t*)0x7fff001fefb4 = t741;
    *(uint8_t*)0x7fff001fefb3 = t742;
    *(uint8_t*)0x7fff001fefb2 = t743;
    *(uint8_t*)0x7fff001fefb1 = t744;
    *(uint64_t*)0x7fff001fefb0 = v20357;

    // 0x1804d746b: mov qword ptr [r12 + 0x190], rcx
    *(uint8_t*)0x7fff001fefd7 = t745;
    *(uint8_t*)0x7fff001fefd6 = t746;
    *(uint8_t*)0x7fff001fefd5 = t747;
    *(uint8_t*)0x7fff001fefd4 = t748;
    *(uint8_t*)0x7fff001fefd3 = t749;
    *(uint8_t*)0x7fff001fefd2 = t750;
    *(uint8_t*)0x7fff001fefd1 = t751;
    *(uint64_t*)0x7fff001fefd0 = v20722;

    // 0x1804d74ee: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v20879;

    // 0x18039e801: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0xe8;
    *(uint64_t*)0x7fff001fee38 = 0x18039e806;

    // 0x18039e80e: call 0x1801253fe
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0xe8;
    *(uint64_t*)0x7fff001feff8 = 0x18039e813;

    // 0x1801253fe: push r15
    *(uint8_t*)0x7fff001feff7 = t752;
    *(uint8_t*)0x7fff001feff6 = t753;
    *(uint8_t*)0x7fff001feff5 = t754;
    *(uint8_t*)0x7fff001feff4 = t755;
    *(uint8_t*)0x7fff001feff3 = t756;
    *(uint8_t*)0x7fff001feff2 = t757;
    *(uint8_t*)0x7fff001feff1 = t758;
    *(uint64_t*)0x7fff001feff0 = v21140;

    // 0x180125400: push r14
    *(uint8_t*)0x7fff001fefef = t759;
    *(uint8_t*)0x7fff001fefee = t760;
    *(uint8_t*)0x7fff001fefed = t761;
    *(uint8_t*)0x7fff001fefec = t762;
    *(uint8_t*)0x7fff001fefeb = t763;
    *(uint8_t*)0x7fff001fefea = t764;
    *(uint8_t*)0x7fff001fefe9 = t765;
    *(uint64_t*)0x7fff001fefe8 = v21144;

    // 0x180125402: push rsi
    *(uint8_t*)0x7fff001fefe7 = t766;
    *(uint8_t*)0x7fff001fefe6 = t767;
    *(uint8_t*)0x7fff001fefe5 = t768;
    *(uint8_t*)0x7fff001fefe4 = t769;
    *(uint8_t*)0x7fff001fefe3 = t770;
    *(uint8_t*)0x7fff001fefe2 = t771;
    *(uint8_t*)0x7fff001fefe1 = t772;
    *(uint64_t*)0x7fff001fefe0 = v21160;

    // 0x180125403: push rdi
    *(uint8_t*)0x7fff001fefdf = t773;
    *(uint8_t*)0x7fff001fefde = t774;
    *(uint8_t*)0x7fff001fefdd = t775;
    *(uint8_t*)0x7fff001fefdc = t776;
    *(uint8_t*)0x7fff001fefdb = t777;
    *(uint8_t*)0x7fff001fefda = t778;
    *(uint8_t*)0x7fff001fefd9 = t779;
    *(uint64_t*)0x7fff001fefd8 = v21118;

    // 0x180125404: push rbp
    *(uint8_t*)0x7fff001fefd7 = t780;
    *(uint8_t*)0x7fff001fefd6 = t781;
    *(uint8_t*)0x7fff001fefd5 = t782;
    *(uint8_t*)0x7fff001fefd4 = t783;
    *(uint8_t*)0x7fff001fefd3 = t784;
    *(uint8_t*)0x7fff001fefd2 = t785;
    *(uint8_t*)0x7fff001fefd1 = t786;
    *(uint64_t*)0x7fff001fefd0 = v21174;

    // 0x180125405: push rbx
    *(uint8_t*)0x7fff001fefcf = t787;
    *(uint8_t*)0x7fff001fefce = t788;
    *(uint8_t*)0x7fff001fefcd = t789;
    *(uint8_t*)0x7fff001fefcc = t790;
    *(uint8_t*)0x7fff001fefcb = t791;
    *(uint8_t*)0x7fff001fefca = t792;
    *(uint8_t*)0x7fff001fefc9 = t793;
    *(uint64_t*)0x7fff001fefc8 = v21152;

    // 0x18012547f: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x12;
    *(uint8_t*)0x7fff001fef99 = 0x54;
    *(uint64_t*)0x7fff001fef98 = 0x180125482;

    // 0xf4c2ebc8ab3a5601: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0xf4c2ebc8ab3a5603: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0xf4c2ebc8ab3a5605: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0xf4c2ebc8ab3a5607: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0xf4c2ebc8ab3a5609: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0xf4c2ebc8ab3a560b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0xf4c2ebc8ab3a560d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0xf4c2ebc8ab3a560f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0xf4c2ebc8ab3a5611: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0xf4c2ebc8ab3a5613: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0xf4c2ebc8ab3a5615: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0xf4c2ebc8ab3a5617: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0xf4c2ebc8ab3a5619: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0xf4c2ebc8ab3a561b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0xf4c2ebc8ab3a561d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0xf4c2ebc8ab3a561f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0xf4c2ebc8ab3a5621: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0xf4c2ebc8ab3a5623: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0xf4c2ebc8ab3a5625: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0xf4c2ebc8ab3a5627: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0xf4c2ebc8ab3a5629: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0xf4c2ebc8ab3a562b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0xf4c2ebc8ab3a562d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0xf4c2ebc8ab3a562f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0xf4c2ebc8ab3a5631: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0xf4c2ebc8ab3a5633: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0xf4c2ebc8ab3a5635: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0xf4c2ebc8ab3a5637: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0xf4c2ebc8ab3a5639: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0xf4c2ebc8ab3a563b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0xf4c2ebc8ab3a563d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0xf4c2ebc8ab3a563f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0xf4c2ebc8ab3a5641: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0xf4c2ebc8ab3a5643: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0xf4c2ebc8ab3a5645: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xf4c2ebc8ab3a5647: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xf4c2ebc8ab3a5649: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xf4c2ebc8ab3a564b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xf4c2ebc8ab3a564d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xf4c2ebc8ab3a564f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xf4c2ebc8ab3a5651: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;
```
