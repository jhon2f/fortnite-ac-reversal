# Devirtualized pseudocode — chain driver_1403ce37c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ce37c` |
| seed | `0x5831228aee59f341` |
| insns_emulated | `4000` |
| expected_insns | `1982` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25510` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1879 |
| raw mem_writes | 5604 |
| stmts after lifting | 3725 |
| constant-only writes before fold | 2236 |
| constant-only writes after fold  | 2236 |
| byte-stores coalesced | 185 |
| stmts killed by DCE | 1624 |
| CSE duplicate RHS avoided | 48 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.85 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25512
```

## CSE common sub-expressions

```
    t1 = (v3752 * v2057)
    t2 = (v3776 * v2403)
    t3 = (v5715 - v5708)
    t4 = (v5725 + v5717)
    t5 = (v5737 + v5797)
    t6 = (v6003 - v5996)
    t7 = (v6013 + v6005)
    t8 = (v6025 + v6033)
    t9 = (v6351 >> 0x3)
   t10 = (v6360 * v6349)
   t11 = (v6349 - v6353)
   t12 = (v6362 - v6353)
   t13 = (v6387 - v6383)
   t14 = (v6366 - v6383)
   t15 = (v6383 + v6353)
   t16 = (v6411 + v6419)
   t17 = (v6403 - v6419)
   t18 = (v6353 + v6479)
   t19 = (v6498 & v6489)
   t20 = (v6353 >> 0x29)
   t21 = zext<?>(v6529)
   t22 = (v6530 << 0x29)
   t23 = (v6551 | v6500)
   t24 = (v6579 - v6558)
   t25 = (v6589 + v6558)
   t26 = (v6614 - v6612)
   t27 = (v6624 + v6612)
   t28 = (v8060 ^ v8070)
   t29 = (v8096 << 0x2f)
   t30 = (v8072 >> 0x2d)
   t31 = (v8126 | v8098)
   t32 = (v8161 * v8070)
   t33 = (v8168 + v8185)
   t34 = (v8203 + v8211)
   t35 = (v8213 + v8152)
   t36 = (v8375 * v8070)
   t37 = (v8454 & v8452)
   t38 = (0xd8 + v8450)
   t39 = (v8463 & v8452)
   t40 = (v8450 >> 0x2a)
   t41 = zext<?>(v8487)
   t42 = (v8488 << 0x2a)
   t43 = (v8465 - v8428)
   t44 = (v8503 + v8496)
   t45 = (v8521 + v8442)
   t46 = (v8918 - v8908)
   t47 = (v8947 + v8939)
   t48 = (v9015 ^ v9011)
   t49 = (v9017 * v9011)
   t50 = (v9028 >> 0x3c)
   t51 = (v9037 >> 0x20)
   t52 = (v9039 >> (zext<64>(extract<7:0>(v9030)) & 0x3f))
   t53 = (v9055 ^ v9053)
   t54 = (v9057 * v9053)
   t55 = (v9068 >> 0x3c)
   t56 = (v9077 >> 0x20)
   t57 = (v9079 >> (zext<64>(extract<7:0>(v9070)) & 0x3f))
   t58 = (v9046 ^ v9024)
   t59 = (v9093 * v9011)
   t60 = (v9086 ^ v9064)
   t61 = (v9104 * v9053)
   t62 = (v9111 ^ v9100)
   t63 = (v9122 + v9115)
   t64 = (v9134 ^ v9132)
   t65 = (v9136 * v9132)
   t66 = (v9147 >> 0x3c)
   t67 = (v9156 >> 0x20)
   t68 = (v9158 >> (zext<64>(extract<7:0>(v9149)) & 0x3f))
   t69 = (v9165 ^ v9143)
   t70 = (v9172 * v9132)
   t71 = (v9179 ^ v9100)
   t72 = (v9190 ^ v9183)
   t73 = (v9201 ^ v9199)
   t74 = (v9203 * v9199)
   t75 = (v9214 >> 0x3c)
   t76 = (v9223 >> 0x20)
   t77 = (v9225 >> (zext<64>(extract<7:0>(v9216)) & 0x3f))
   t78 = (v9232 ^ v9210)
   t79 = (v9239 * v9199)
   t80 = (v9246 ^ v9100)
   t81 = (v9257 ^ v9250)
   t82 = (v9259 | v9192)
   t83 = concat(0x0, ((v9300 == 1) ? 0x1 : 0x0))
   t84 = (v9013 ^ v9304)
   t85 = (v9306 * v9304)
   t86 = (v9317 >> 0x3c)
   t87 = (v9326 >> 0x20)
   t88 = (v9328 >> (zext<64>(extract<7:0>(v9319)) & 0x3f))
   t89 = (v9335 ^ v9313)
   t90 = (v9463 * v9304)
   t91 = (v9470 ^ v9100)
   t92 = concat(0x0, ((v9496 == 1) ? 0x1 : 0x0))
   t93 = zext<?>(v9578)
   t94 = (v9124 * v9579)
   t95 = (v9796 - v9768)
   t96 = (v9798 + 0xe2c58)
   t97 = concat(extract<63:8>(v9579), 0x0)
   t98 = (v9814 + v9768)
   t99 = (v10034 - v10026)
  t100 = (v10044 + v10036)
  t101 = (v10155 - v10058)
  t102 = (v10148 - v10058)
  t103 = (v10240 + v10190)
  t104 = (v10496 - v10488)
  t105 = (v10597 - v10058)
  t106 = (v10636 + v10628)
  t107 = (v10488 + v9342)
  t108 = (v10662 + v10654)
  t109 = -(v10734)
  t110 = (v10746 + v10734)
  t111 = (v10758 - v10750)
  t112 = (v10789 - v10750)
  t113 = (v10812 + v10804)
  t114 = (v10903 * v10905)
  t115 = (v10911 - v10894)
  t116 = (v10926 + v10934)
  t117 = (v10944 + v10894)
  t118 = (v10956 - v10948)
  t119 = (v10958 + v10934)
  t120 = (v10974 - v10948)
  t121 = (v10976 + v7549)
  t122 = (v11021 + v11019)
  t123 = (v11069 + v11061)
  t124 = (v11119 * v11117)
  t125 = (v11121 + v11125)
  t126 = -(v11576)
  t127 = (v11609 & v11598)
  t128 = (v11618 + v11576)
  t129 = (v11630 - v11622)
  t130 = (v11653 >> 0x2a)
  t131 = zext<?>(v11670)
  t132 = (v11671 << 0x2a)
  t133 = (v11611 - v11622)
  t134 = (v11694 + v11679)
  t135 = (v12305 * v8918)
  t136 = (v12336 * v9407)
  t137 = (v12361 * v9420)
  t138 = (v12432 | v12426)
  t139 = (v12447 * v12449)
  t140 = (v12451 + v8382)
  t141 = (v12443 * v12463)
  t142 = (v12469 * v12441)
  t143 = (v12471 + v12465)
  t144 = (v12505 * v12441)
  t145 = (v12441 * v12449)
  t146 = (v12507 + v12497)
  t147 = (v12523 + v12497)
  t148 = (v12511 + v12497)
  t149 = (v12626 - v12618)
  t150 = (v12628 + v12636)
  t151 = (v12858 * v12434)
  t152 = (v12860 * v12866)
  t153 = (v12868 + v12872)
  t154 = (v12888 + v12880)
  t155 = (v12910 + v12902)
  t156 = (v12872 + v12924)
  t157 = (v12952 + v12944)
  t158 = (v12862 + v8251)
  t159 = (v13014 + v13006)
  t160 = (v13016 + v10689)
  t161 = (v13198 * v13196)
  t162 = (v13204 >> 0x20)
  t163 = (v13213 >> 0x3c)
  t164 = (v13206 >> (zext<64>(extract<7:0>(v13215)) & 0x3f))
  t165 = (v13222 ^ v13200)
  t166 = (v13231 * v13196)
  t167 = (v13238 ^ v13192)
  t168 = (v13194 << 0x30)
  t169 = (v13249 | v13088)
  t170 = (v13263 * v13242)
  t171 = -(v13265)
  t172 = (v13281 * v13242)
  t173 = (v13287 ^ v13192)
  t174 = (v13289 ^ v13283)
  t175 = (v13303 * v13242)
  t176 = (v13309 - v13305)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v4160)
  t262 = extract<55:48>(v4160)
  t263 = extract<47:40>(v4160)
  t264 = extract<39:32>(v4160)
  t265 = extract<31:24>(v4160)
  t266 = extract<23:16>(v4160)
  t267 = extract<15:8>(v4160)
  t268 = extract<63:56>(v4175)
  t269 = extract<55:48>(v4175)
  t270 = extract<47:40>(v4175)
  t271 = extract<39:32>(v4175)
  t272 = extract<31:24>(v4175)
  t273 = extract<23:16>(v4175)
  t274 = extract<15:8>(v4175)
  t275 = extract<63:56>(v4665)
  t276 = extract<55:48>(v4665)
  t277 = extract<47:40>(v4665)
  t278 = extract<39:32>(v4665)
  t279 = extract<31:24>(v4665)
  t280 = extract<23:16>(v4665)
  t281 = extract<15:8>(v4665)
  t282 = extract<63:56>(v4678)
  t283 = extract<55:48>(v4678)
  t284 = extract<47:40>(v4678)
  t285 = extract<39:32>(v4678)
  t286 = extract<31:24>(v4678)
  t287 = extract<23:16>(v4678)
  t288 = extract<15:8>(v4678)
  t289 = extract<63:56>(v4704)
  t290 = extract<55:48>(v4704)
  t291 = extract<47:40>(v4704)
  t292 = extract<39:32>(v4704)
  t293 = extract<31:24>(v4704)
  t294 = extract<23:16>(v4704)
  t295 = extract<15:8>(v4704)
  t296 = extract<63:56>(v4717)
  t297 = extract<55:48>(v4717)
  t298 = extract<47:40>(v4717)
  t299 = extract<39:32>(v4717)
  t300 = extract<31:24>(v4717)
  t301 = extract<23:16>(v4717)
  t302 = extract<15:8>(v4717)
  t303 = extract<63:56>(v4730)
  t304 = extract<55:48>(v4730)
  t305 = extract<47:40>(v4730)
  t306 = extract<39:32>(v4730)
  t307 = extract<31:24>(v4730)
  t308 = extract<23:16>(v4730)
  t309 = extract<15:8>(v4730)
  t310 = extract<63:56>(v4743)
  t311 = extract<55:48>(v4743)
  t312 = extract<47:40>(v4743)
  t313 = extract<39:32>(v4743)
  t314 = extract<31:24>(v4743)
  t315 = extract<23:16>(v4743)
  t316 = extract<15:8>(v4743)
  t317 = extract<63:56>(v4756)
  t318 = extract<55:48>(v4756)
  t319 = extract<47:40>(v4756)
  t320 = extract<39:32>(v4756)
  t321 = extract<31:24>(v4756)
  t322 = extract<23:16>(v4756)
  t323 = extract<15:8>(v4756)
  t324 = extract<63:56>(v5801)
  t325 = extract<55:48>(v5801)
  t326 = extract<47:40>(v5801)
  t327 = extract<39:32>(v5801)
  t328 = extract<31:24>(v5801)
  t329 = extract<23:16>(v5801)
  t330 = extract<15:8>(v5801)
  t331 = extract<63:56>(v5942)
  t332 = extract<55:48>(v5942)
  t333 = extract<47:40>(v5942)
  t334 = extract<39:32>(v5942)
  t335 = extract<31:24>(v5942)
  t336 = extract<23:16>(v5942)
  t337 = extract<15:8>(v5942)
  t338 = extract<63:56>(v6037)
  t339 = extract<55:48>(v6037)
  t340 = extract<47:40>(v6037)
  t341 = extract<39:32>(v6037)
  t342 = extract<31:24>(v6037)
  t343 = extract<23:16>(v6037)
  t344 = extract<15:8>(v6037)
  t345 = extract<63:56>(v6445)
  t346 = extract<55:48>(v6445)
  t347 = extract<47:40>(v6445)
  t348 = extract<39:32>(v6445)
  t349 = extract<31:24>(v6445)
  t350 = extract<23:16>(v6445)
  t351 = extract<15:8>(v6445)
  t352 = extract<63:56>(v6464)
  t353 = extract<55:48>(v6464)
  t354 = extract<47:40>(v6464)
  t355 = extract<39:32>(v6464)
  t356 = extract<31:24>(v6464)
  t357 = extract<23:16>(v6464)
  t358 = extract<15:8>(v6464)
  t359 = (v6500 - v6491)
  t360 = ((extract<31:0>(v6514) + 0x7feb50) + zext<?>(v6523))
  t361 = extract<63:56>(v6538)
  t362 = extract<55:48>(v6538)
  t363 = extract<47:40>(v6538)
  t364 = extract<39:32>(v6538)
  t365 = extract<31:24>(v6538)
  t366 = extract<23:16>(v6538)
  t367 = extract<15:8>(v6538)
  t368 = extract<63:56>(v6593)
  t369 = extract<55:48>(v6593)
  t370 = extract<47:40>(v6593)
  t371 = extract<39:32>(v6593)
  t372 = extract<31:24>(v6593)
  t373 = extract<23:16>(v6593)
  t374 = extract<15:8>(v6593)
  t375 = extract<63:56>(v6628)
  t376 = extract<55:48>(v6628)
  t377 = extract<47:40>(v6628)
  t378 = extract<39:32>(v6628)
  t379 = extract<31:24>(v6628)
  t380 = extract<23:16>(v6628)
  t381 = extract<15:8>(v6628)
  t382 = extract<63:56>(v7347)
  t383 = extract<55:48>(v7347)
  t384 = extract<47:40>(v7347)
  t385 = extract<39:32>(v7347)
  t386 = extract<31:24>(v7347)
  t387 = extract<23:16>(v7347)
  t388 = extract<15:8>(v7347)
  t389 = extract<63:56>(v8070)
  t390 = extract<55:48>(v8070)
  t391 = extract<47:40>(v8070)
  t392 = extract<39:32>(v8070)
  t393 = extract<31:24>(v8070)
  t394 = extract<23:16>(v8070)
  t395 = extract<15:8>(v8070)
  t396 = extract<63:56>(v8221)
  t397 = extract<55:48>(v8221)
  t398 = extract<47:40>(v8221)
  t399 = extract<39:32>(v8221)
  t400 = extract<31:24>(v8221)
  t401 = extract<23:16>(v8221)
  t402 = extract<15:8>(v8221)
  t403 = extract<63:56>(v8382)
  t404 = extract<55:48>(v8382)
  t405 = extract<47:40>(v8382)
  t406 = extract<39:32>(v8382)
  t407 = extract<31:24>(v8382)
  t408 = extract<23:16>(v8382)
  t409 = extract<15:8>(v8382)
  t410 = extract<63:56>(v8403)
  t411 = extract<55:48>(v8403)
  t412 = extract<47:40>(v8403)
  t413 = extract<39:32>(v8403)
  t414 = extract<31:24>(v8403)
  t415 = extract<23:16>(v8403)
  t416 = extract<15:8>(v8403)
  t417 = (v8465 - v8456)
  t418 = (extract<31:0>(v8472) + zext<?>(v8481))
  t419 = extract<63:56>(v8918)
  t420 = extract<55:48>(v8918)
  t421 = extract<47:40>(v8918)
  t422 = extract<39:32>(v8918)
  t423 = extract<31:24>(v8918)
  t424 = extract<23:16>(v8918)
  t425 = extract<15:8>(v8918)
  t426 = extract<63:56>(v9355)
  t427 = extract<55:48>(v9355)
  t428 = extract<47:40>(v9355)
  t429 = extract<39:32>(v9355)
  t430 = extract<31:24>(v9355)
  t431 = extract<23:16>(v9355)
  t432 = extract<15:8>(v9355)
  t433 = extract<63:56>(v9368)
  t434 = extract<55:48>(v9368)
  t435 = extract<47:40>(v9368)
  t436 = extract<39:32>(v9368)
  t437 = extract<31:24>(v9368)
  t438 = extract<23:16>(v9368)
  t439 = extract<15:8>(v9368)
  t440 = extract<63:56>(v9394)
  t441 = extract<55:48>(v9394)
  t442 = extract<47:40>(v9394)
  t443 = extract<39:32>(v9394)
  t444 = extract<31:24>(v9394)
  t445 = extract<23:16>(v9394)
  t446 = extract<15:8>(v9394)
  t447 = extract<63:56>(v9407)
  t448 = extract<55:48>(v9407)
  t449 = extract<47:40>(v9407)
  t450 = extract<39:32>(v9407)
  t451 = extract<31:24>(v9407)
  t452 = extract<23:16>(v9407)
  t453 = extract<15:8>(v9407)
  t454 = extract<63:56>(v9420)
  t455 = extract<55:48>(v9420)
  t456 = extract<47:40>(v9420)
  t457 = extract<39:32>(v9420)
  t458 = extract<31:24>(v9420)
  t459 = extract<23:16>(v9420)
  t460 = extract<15:8>(v9420)
  t461 = extract<63:56>(v9433)
  t462 = extract<55:48>(v9433)
  t463 = extract<47:40>(v9433)
  t464 = extract<39:32>(v9433)
  t465 = extract<31:24>(v9433)
  t466 = extract<23:16>(v9433)
  t467 = extract<15:8>(v9433)
  t468 = extract<63:56>(v9450)
  t469 = extract<55:48>(v9450)
  t470 = extract<47:40>(v9450)
  t471 = extract<39:32>(v9450)
  t472 = extract<31:24>(v9450)
  t473 = extract<23:16>(v9450)
  t474 = extract<15:8>(v9450)
  t475 = (v9474 - v9481)
  t476 = (extract<31:0>(v9534) & extract<31:0>(v9302))
  t477 = extract<63:56>(v9579)
  t478 = extract<55:48>(v9579)
  t479 = extract<47:40>(v9579)
  t480 = extract<39:32>(v9579)
  t481 = extract<31:24>(v9578)
  t482 = extract<23:16>(v9578)
  t483 = extract<15:8>(v9578)
  t484 = extract<63:56>(v10689)
  t485 = extract<55:48>(v10689)
  t486 = extract<47:40>(v10689)
  t487 = extract<39:32>(v10689)
  t488 = extract<31:24>(v10689)
  t489 = extract<23:16>(v10689)
  t490 = extract<15:8>(v10689)
  t491 = extract<63:56>(v10873)
  t492 = extract<55:48>(v10873)
  t493 = extract<47:40>(v10873)
  t494 = extract<39:32>(v10873)
  t495 = extract<31:24>(v10873)
  t496 = extract<23:16>(v10873)
  t497 = extract<15:8>(v10873)
  t498 = extract<63:56>(v10907)
  t499 = extract<55:48>(v10907)
  t500 = extract<47:40>(v10907)
  t501 = extract<39:32>(v10907)
  t502 = extract<31:24>(v10907)
  t503 = extract<23:16>(v10907)
  t504 = extract<15:8>(v10907)
  t505 = extract<63:56>(v11085)
  t506 = extract<55:48>(v11085)
  t507 = extract<47:40>(v11085)
  t508 = extract<39:32>(v11085)
  t509 = extract<31:24>(v11085)
  t510 = extract<23:16>(v11085)
  t511 = extract<15:8>(v11085)
  t512 = extract<63:56>(v11243)
  t513 = extract<55:48>(v11243)
  t514 = extract<47:40>(v11243)
  t515 = extract<39:32>(v11243)
  t516 = extract<31:24>(v11243)
  t517 = extract<23:16>(v11243)
  t518 = extract<15:8>(v11243)
  t519 = (extract<31:0>(v11655) + zext<?>(v11664))
  t520 = extract<63:56>(v12127)
  t521 = extract<55:48>(v12127)
  t522 = extract<47:40>(v12127)
  t523 = extract<39:32>(v12127)
  t524 = extract<31:24>(v12127)
  t525 = extract<23:16>(v12127)
  t526 = extract<15:8>(v12127)
  t527 = extract<63:56>(v12140)
  t528 = extract<55:48>(v12140)
  t529 = extract<47:40>(v12140)
  t530 = extract<39:32>(v12140)
  t531 = extract<31:24>(v12140)
  t532 = extract<23:16>(v12140)
  t533 = extract<15:8>(v12140)
  t534 = extract<63:56>(v12153)
  t535 = extract<55:48>(v12153)
  t536 = extract<47:40>(v12153)
  t537 = extract<39:32>(v12153)
  t538 = extract<31:24>(v12153)
  t539 = extract<23:16>(v12153)
  t540 = extract<15:8>(v12153)
  t541 = extract<63:56>(v12166)
  t542 = extract<55:48>(v12166)
  t543 = extract<47:40>(v12166)
  t544 = extract<39:32>(v12166)
  t545 = extract<31:24>(v12166)
  t546 = extract<23:16>(v12166)
  t547 = extract<15:8>(v12166)
  t548 = extract<63:56>(v11752)
  t549 = extract<55:48>(v11752)
  t550 = extract<47:40>(v11752)
  t551 = extract<39:32>(v11752)
  t552 = extract<31:24>(v11752)
  t553 = extract<23:16>(v11752)
  t554 = extract<15:8>(v11752)
  t555 = extract<63:56>(v12313)
  t556 = extract<55:48>(v12313)
  t557 = extract<47:40>(v12313)
  t558 = extract<39:32>(v12313)
  t559 = extract<31:24>(v12313)
  t560 = extract<23:16>(v12313)
  t561 = extract<15:8>(v12313)
  t562 = extract<63:56>(v12344)
  t563 = extract<55:48>(v12344)
  t564 = extract<47:40>(v12344)
  t565 = extract<39:32>(v12344)
  t566 = extract<31:24>(v12344)
  t567 = extract<23:16>(v12344)
  t568 = extract<15:8>(v12344)
  t569 = extract<63:56>(v12376)
  t570 = extract<55:48>(v12376)
  t571 = extract<47:40>(v12376)
  t572 = extract<39:32>(v12376)
  t573 = extract<31:24>(v12376)
  t574 = extract<23:16>(v12376)
  t575 = extract<15:8>(v12376)
  t576 = extract<63:56>(v12599)
  t577 = extract<55:48>(v12599)
  t578 = extract<47:40>(v12599)
  t579 = extract<39:32>(v12599)
  t580 = extract<31:24>(v12599)
  t581 = extract<23:16>(v12599)
  t582 = extract<15:8>(v12599)
  t583 = extract<63:56>(v13070)
  t584 = extract<55:48>(v13070)
  t585 = extract<47:40>(v13070)
  t586 = extract<39:32>(v13070)
  t587 = extract<31:24>(v13070)
  t588 = extract<23:16>(v13070)
  t589 = extract<15:8>(v13070)
  t590 = extract<63:56>(v13078)
  t591 = extract<55:48>(v13078)
  t592 = extract<47:40>(v13078)
  t593 = extract<39:32>(v13078)
  t594 = extract<31:24>(v13078)
  t595 = extract<23:16>(v13078)
  t596 = extract<15:8>(v13078)
  t597 = extract<63:56>(v13110)
  t598 = extract<55:48>(v13110)
  t599 = extract<47:40>(v13110)
  t600 = extract<31:24>(v13110)
  t601 = extract<23:16>(v13110)
  t602 = extract<15:8>(v13110)
  t603 = extract<63:56>(v13108)
  t604 = extract<55:48>(v13108)
  t605 = extract<47:40>(v13108)
  t606 = extract<39:32>(v13108)
  t607 = extract<31:24>(v13108)
  t608 = extract<23:16>(v13108)
  t609 = extract<15:8>(v13108)
  t610 = extract<7:0>(v13256)
  t611 = (0x2 * extract<7:0>(v13256))
  t612 = (0x3 * extract<7:0>(v13256))
  t613 = (0x4 * extract<7:0>(v13256))
  t614 = (0x5 * extract<7:0>(v13256))
  t615 = (0x6 * extract<7:0>(v13256))
  t616 = (0x7 * extract<7:0>(v13256))
  t617 = (0x8 * extract<7:0>(v13256))
  t618 = (0x9 * extract<7:0>(v13256))
  t619 = (0xa * extract<7:0>(v13256))
  t620 = (0xb * extract<7:0>(v13256))
  t621 = (0xc * extract<7:0>(v13256))
  t622 = (0xd * extract<7:0>(v13256))
  t623 = (0xe * extract<7:0>(v13256))
  t624 = (0xf * extract<7:0>(v13256))
  t625 = (0x10 * extract<7:0>(v13256))
  t626 = (0x11 * extract<7:0>(v13256))
  t627 = (0x12 * extract<7:0>(v13256))
  t628 = (0x13 * extract<7:0>(v13256))
  t629 = (0x14 * extract<7:0>(v13256))
  t630 = (0x15 * extract<7:0>(v13256))
  t631 = (0x16 * extract<7:0>(v13256))
  t632 = (0x17 * extract<7:0>(v13256))
  t633 = (0x18 * extract<7:0>(v13256))
  t634 = (0x19 * extract<7:0>(v13256))
  t635 = (0x1a * extract<7:0>(v13256))
  t636 = (0x1b * extract<7:0>(v13256))
  t637 = (0x1c * extract<7:0>(v13256))
  t638 = (0x1d * extract<7:0>(v13256))
  t639 = (0x1e * extract<7:0>(v13256))
  t640 = (0x1f * extract<7:0>(v13256))
  t641 = (0x20 * extract<7:0>(v13256))
  t642 = (0x21 * extract<7:0>(v13256))
  t643 = (0x22 * extract<7:0>(v13256))
  t644 = (0x23 * extract<7:0>(v13256))
  t645 = (0x24 * extract<7:0>(v13256))
  t646 = (0x25 * extract<7:0>(v13256))
  t647 = (0x26 * extract<7:0>(v13256))
  t648 = (0x27 * extract<7:0>(v13256))
  t649 = (0x28 * extract<7:0>(v13256))
  t650 = (0x29 * extract<7:0>(v13256))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1420cded3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14197346b: mov rbp, rsp
    rbp = v2783;

    // 0x141973479: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x141973481: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x141973489: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1419734bf: mov rsi, r14
    rsi = v2818;

    // 0x1419734c2: xor rsi, r9
    rsi = v2851;

    // 0x1419734c9: mov rcx, rsi
    rcx = v2862;

    // 0x1419734d0: mov rdx, rsi
    rdx = v2862;

    // 0x1419734e7: mov rbx, r14
    rbx = v2818;

    // 0x1419734ea: xor rbx, r11
    rbx = v2898;

    // 0x1419734f1: mov rcx, rbx
    rcx = v2909;

    // 0x1419734f8: mov rsi, rbx
    rsi = v2909;

    // 0x141973533: mov r11, r14
    r11 = v2818;

    // 0x141973536: xor r11, rdx
    r11 = v2989;

    // 0x14197353d: mov rcx, r11
    rcx = v3000;

    // 0x141973544: mov rbx, r11
    rbx = v3000;

    // 0x141973573: or rcx, r9
    rcx = v2969;

    // 0x141973583: mov r11, r14
    r11 = v2818;

    // 0x141973586: xor r11, r9
    r11 = v3092;

    // 0x14197358d: mov rcx, r11
    rcx = v3103;

    // 0x141973594: mov rbx, r11
    rbx = v3103;

    // 0x1419735d8: imul rcx, r9
    rcx = v3202;

    // 0x14197360e: imul r8, r9
    r8 = v3267;

    // 0x141973622: mov rdx, r14
    rdx = v2818;

    // 0x141973625: mov r8, r14
    r8 = v2818;

    // 0x14197364f: mov r15, r10
    r15 = v2820;

    // 0x141973667: mov r11, r14
    r11 = v2818;

    // 0x14197366a: xor r11, r8
    r11 = v3395;

    // 0x141973671: mov rcx, r11
    rcx = v3406;

    // 0x141973678: mov r9, r11
    r9 = v3406;

    // 0x141973693: mov r11, r14
    r11 = v2818;

    // 0x141973696: xor r11, r8
    r11 = v3446;

    // 0x14197369d: mov rcx, r11
    rcx = v3457;

    // 0x1419736a4: mov rax, r11
    rax = v3457;

    // 0x1419736d6: mov r11, r14
    r11 = v2818;

    // 0x1419736d9: xor r11, r9
    r11 = v3523;

    // 0x1419736e0: mov rcx, r11
    rcx = v3534;

    // 0x1419736e7: mov r14, r11
    r14 = v3534;

    // 0x1419736ee: shr r14, cl
    r14 = v3549;

    // 0x141973720: mov r10, rdx
    r10 = v3331;

    // 0x141973723: xor r10, r11
    r10 = v3618;

    // 0x14197372a: mov rcx, r10
    rcx = v3629;

    // 0x141973731: mov r14, r10
    r14 = v3629;

    // 0x141973760: mov rax, rcx
    rax = v3697;

    // 0x141973774: or rcx, rax
    rcx = v3704;

    // 0x14197378f: add r12, r8
    r12 = v3750;

    // 0x1419737aa: add rcx, r8
    rcx = v3766;

    // 0x1419737ad: mov rbx, rcx
    rbx = v3768;

    // 0x1419737d8: imul rdi, qword ptr [rbp - 0x30]
    rdi = v3808;

    // 0x1419737e3: imul rcx, qword ptr [rbp - 0x50]
    rcx = v3836;

    // 0x1419737f8: mov r14, qword ptr [rbp - 0x48]
    r14 = v2673;

    // 0x1419737fc: mov rcx, qword ptr [r14 + 0xc0]
    rcx = v2390;

    // 0x141973828: mov r10, rdx
    r10 = v3331;

    // 0x14197382b: mov rdi, rdx
    rdi = v3331;

    // 0x14197382e: xor rdi, rax
    rdi = v3917;

    // 0x141973835: mov rcx, rdi
    rcx = v3930;

    // 0x14197383c: mov rdx, rdi
    rdx = v3930;

    // 0x141973850: mov r9, r10
    r9 = v3919;

    // 0x141973853: mov r15, r10
    r15 = v3919;

    // 0x141973856: xor r9, r8
    r9 = v3959;

    // 0x14197385d: mov rcx, r9
    rcx = v3972;

    // 0x141973864: mov r10, r9
    r10 = v3972;

    // 0x141973896: mov r8, r15
    r8 = v3963;

    // 0x141973899: xor r8, rdi
    r8 = v4040;

    // 0x1419738a0: mov rcx, r8
    rcx = v4051;

    // 0x1419738a7: mov r9, r8
    r9 = v4051;

    // 0x1419738d2: mov r9, r15
    r9 = v3963;

    // 0x1419738d5: mov r13, r15
    r13 = v3963;

    // 0x1419738d8: xor r9, rdi
    r9 = v4107;

    // 0x1419738df: mov rcx, r9
    rcx = v4120;

    // 0x1419738e6: mov r10, r9
    r10 = v4120;

    // 0x1419738f7: imul r12, qword ptr [r14 + 0x120]
    r12 = t1;

    // 0x141973906: imul rbx, qword ptr [r14 + 0x150]
    rbx = t2;

    // 0x14197390e: mov r15, r14
    r15 = v3873;

    // 0x14197393b: mov r9, r13
    r9 = v4111;

    // 0x141973942: xor r9, r8
    r9 = v4224;

    // 0x141973949: mov rcx, r9
    rcx = v4246;

    // 0x141973950: mov r10, r9
    r10 = v4246;

    // 0x141973982: mov r8, r13
    r8 = v4111;

    // 0x141973985: xor r8, rdx
    r8 = v4312;

    // 0x14197398c: mov rcx, r8
    rcx = v4323;

    // 0x141973993: mov r10, r8
    r10 = v4323;

    // 0x1419739b9: mov rcx, r10
    rcx = v4381;

    // 0x1419739bc: sub rcx, rax
    rcx = v4403;

    // 0x1419739cc: imul rdi, qword ptr [rbp - 0x30]
    rdi = v4415;

    // 0x1419739d1: mov r13, qword ptr [r14 + 0x198]
    r13 = v2729;

    // 0x1419739e6: mov r9, r14
    r9 = v4429;

    // 0x1419739f0: mov rcx, r9
    rcx = v4442;

    // 0x1419739f7: mov rdx, r9
    rdx = v4442;

    // 0x141973a01: add rdi, rax
    rdi = v4423;

    // 0x141973a15: mov r9, r14
    r9 = v4429;

    // 0x141973a1f: mov rcx, r9
    rcx = v4501;

    // 0x141973a26: mov rax, r9
    rax = v4501;

    // 0x141973a37: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3382;

    // 0x141973a3b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v3225;

    // 0x141973a52: imul r9, rcx
    r9 = v4565;

    // 0x141973a7b: mov rsi, r14
    rsi = v4429;

    // 0x141973a85: mov rcx, rsi
    rcx = v4623;

    // 0x141973a8c: mov r10, rsi
    r10 = v4623;

    // 0x141973a96: mov rcx, qword ptr [r15]
    rcx = v2710;

    // 0x141973a9d: mov rcx, qword ptr [r15 + 8]
    rcx = v2048;

    // 0x141973aa8: mov rcx, qword ptr [r15 + 0x30]
    rcx = v2050;

    // 0x141973abe: mov rcx, qword ptr [r15 + 0x50]
    rcx = v2054;

    // 0x141973ac9: mov rcx, qword ptr [r15 + 0xe8]
    rcx = v2051;

    // 0x141973ad7: mov rcx, qword ptr [r15 + 0x100]
    rcx = v2055;

    // 0x141973ae5: mov rcx, qword ptr [r15 + 0x158]
    rcx = v2059;

    // 0x141973af3: mov rcx, qword ptr [r15 + 0x170]
    rcx = v2049;

    // 0x141973b0b: mov r15, qword ptr [rbp - 0x28]
    r15 = v3335;

    // 0x141973b0f: mov r12, qword ptr [rbp - 0x20]
    r12 = v3295;

    // 0x141973b24: mov r8, rbx
    r8 = v4543;

    // 0x141973b4b: mov rsi, r14
    rsi = v4429;

    // 0x141973b55: mov rcx, rsi
    rcx = v4854;

    // 0x141973b5c: mov r10, rsi
    r10 = v4854;

    // 0x141973b70: mov r12, qword ptr [rbp - 0x40]
    r12 = v3898;

    // 0x141973baa: mov rcx, r14
    rcx = v4953;

    // 0x141973bb1: mov r11, r14
    r11 = v4953;

    // 0x141973bc2: mov r10, rcx
    r10 = v4991;

    // 0x141973bd7: mov rdx, r11
    rdx = v5022;

    // 0x141973bea: mov r11, r13
    r11 = v4427;

    // 0x141973bf4: mov rcx, r11
    rcx = v5069;

    // 0x141973bfb: mov rax, r11
    rax = v5069;

    // 0x141973c23: mov rsi, r13
    rsi = v4427;

    // 0x141973c2d: mov rcx, rsi
    rcx = v5130;

    // 0x141973c34: mov r11, rsi
    r11 = v5130;

    // 0x141973c69: mov r11, r13
    r11 = v4427;

    // 0x141973c73: mov rcx, r11
    rcx = v5211;

    // 0x141973c7a: mov r14, r11
    r14 = v5211;

    // 0x141973cad: mov rbx, r13
    rbx = v4427;

    // 0x141973cb7: mov rcx, rbx
    rcx = v5295;

    // 0x141973cbe: mov r14, rbx
    r14 = v5295;

    // 0x141973d00: mov rcx, r13
    rcx = v5379;

    // 0x141973d07: mov r10, r13
    r10 = v5379;

    // 0x141973d1b: mov rax, r10
    rax = v5419;

    // 0x141973d24: sub rax, r15
    rax = v5436;

    // 0x141973d3f: lea rbx, [r9 + r15]
    rbx = v4573;

    // 0x141973d47: add rcx, rdx
    rcx = v5479;

    // 0x141973d61: mov r12, qword ptr [rbp - 0x78]
    r12 = v4111;

    // 0x141973d65: xor r12, r14
    r12 = v5499;

    // 0x141973d6c: mov rcx, r12
    rcx = v5510;

    // 0x141973d73: mov r13, r12
    r13 = v5510;

    // 0x141973d8e: sub r13, r15
    r13 = v5565;

    // 0x141973d94: mov r9, qword ptr [rbp - 0x58]
    r9 = v3382;

    // 0x141973d9e: imul rax, rcx
    rax = v5491;

    // 0x141973da2: mov r8, rcx
    r8 = v5592;

    // 0x141973da9: sub r13, rdx
    r13 = v5573;

    // 0x141973dc3: add rdi, rdx
    rdi = v5645;

    // 0x141973dd6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3697;

    // 0x141973dde: add rax, rcx
    rax = v5671;

    // 0x141973de1: mov rdx, rax
    rdx = v5685;

    // 0x141973df8: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4665;

    // 0x141973dff: sub rsi, rax
    rsi = t3;

    // 0x141973e0c: add rcx, rsi
    rcx = t4;

    // 0x141973e1c: mov rsi, qword ptr [rbp - 8]
    rsi = v4545;

    // 0x141973e20: or rsi, r8
    rsi = v5745;

    // 0x141973e23: mov r15, qword ptr [rbp - 0x20]
    r15 = v4991;

    // 0x141973e27: or r15, r11
    r15 = v5363;

    // 0x141973e2a: mov rax, rsi
    rax = v5747;

    // 0x141973e2d: mov r11, qword ptr [rbp - 0x30]
    r11 = v3184;

    // 0x141973e34: mov r12, qword ptr [rbp - 0x70]
    r12 = v4352;

    // 0x141973e38: or rax, r12
    rax = v5767;

    // 0x141973e3b: or rax, r15
    rax = v5776;

    // 0x141973e3e: or rax, rbx
    rax = v5783;

    // 0x141973e41: imul rcx, rax
    rcx = v5727;

    // 0x141973e45: add rdi, rcx
    rdi = t5;

    // 0x141973e48: mov rbx, qword ptr [rbp - 0x48]
    rbx = v2673;

    // 0x141973e53: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4111;

    // 0x141973e59: mov rdi, rcx
    rdi = v5835;

    // 0x141973e63: add rdi, rcx
    rdi = v5846;

    // 0x141973e90: or rdi, r14
    rdi = v5905;

    // 0x141973e93: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4678;

    // 0x141973e9a: sub rcx, rdi
    rcx = v5928;

    // 0x141973e9d: imul rcx, rax
    rcx = v5930;

    // 0x141973ea1: add rcx, rdi
    rcx = v5938;

    // 0x141973ea8: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4691;

    // 0x141973eaf: sub rcx, rdx
    rcx = v5961;

    // 0x141973eb2: imul rcx, rax
    rcx = v5963;

    // 0x141973eb6: add rcx, rdx
    rcx = v5971;

    // 0x141973eca: mov r8, qword ptr [rbp - 0xa8]
    r8 = v4717;

    // 0x141973ed1: sub r8, rcx
    r8 = t6;

    // 0x141973ede: add rdi, r8
    rdi = t7;

    // 0x141973eee: imul rdi, rax
    rdi = v6015;

    // 0x141973ef2: add r8, rdi
    r8 = t8;

    // 0x141973efc: mov r8, rdx
    r8 = v5833;

    // 0x141973eff: mov r14, qword ptr [rbp - 0x28]
    r14 = v3335;

    // 0x141973f03: sub r8, r14
    r8 = v6056;

    // 0x141973f06: mov rcx, r12
    rcx = v5774;

    // 0x141973f09: or rcx, r11
    rcx = v5765;

    // 0x141973f1d: sub rdi, r14
    rdi = v6083;

    // 0x141973f20: sub rdi, rcx
    rdi = v6090;

    // 0x141973f34: sub r8, rcx
    r8 = v6060;

    // 0x141973f37: mov r13, qword ptr [rbp - 8]
    r13 = v4545;

    // 0x141973f3b: imul r9, r13
    r9 = v6108;

    // 0x141973f3f: add rdi, r9
    rdi = v6128;

    // 0x141973f45: mov r11, qword ptr [rbp - 0x18]
    r11 = v5592;

    // 0x141973f49: mov rcx, r11
    rcx = v6148;

    // 0x141973f4c: or rcx, qword ptr [rbp - 0x38]
    rcx = v6150;

    // 0x141973f50: or rcx, r15
    rcx = v6152;

    // 0x141973f53: imul r8, rcx
    r8 = v6140;

    // 0x141973f61: mov r12, rdx
    r12 = v5833;

    // 0x141973f64: xor r12, r14
    r12 = v6170;

    // 0x141973f6b: mov rcx, r12
    rcx = v6181;

    // 0x141973f72: mov r9, r12
    r9 = v6181;

    // 0x141973f97: xor rdx, rdi
    rdx = v6240;

    // 0x141973f9e: mov rcx, rdx
    rcx = v6249;

    // 0x141973fa5: mov r8, rdx
    r8 = v6249;

    // 0x141973fb9: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3167;

    // 0x141973fc0: or rdx, qword ptr [rbp - 0x108]
    rdx = v2976;

    // 0x141973fc7: mov rcx, qword ptr [rbp - 0x100]
    rcx = v3063;

    // 0x141973fce: or rcx, rdx
    rcx = v6298;

    // 0x141973fd1: or rcx, r15
    rcx = v5756;

    // 0x141973fd4: mov r15, rcx
    r15 = v6314;

    // 0x141973fed: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4730;

    // 0x141973ff4: mov r8, r9
    r8 = v6349;

    // 0x141973ff7: shr r8, cl
    r8 = t9;

    // 0x141974004: imul rcx, r9
    rcx = t10;

    // 0x141974008: sub r9, r8
    r9 = t11;

    // 0x14197400b: mov r14, r15
    r14 = v6321;

    // 0x14197400e: or r14, r13
    r14 = v6126;

    // 0x141974011: imul r14, r9
    r14 = v6366;

    // 0x141974015: sub rcx, r8
    rcx = t12;

    // 0x141974018: sub rcx, r14
    rcx = t13;

    // 0x14197401b: sub r9, r14
    r9 = t14;

    // 0x14197401e: add r14, r8
    r14 = t15;

    // 0x141974021: imul rcx, r11
    rcx = v6395;

    // 0x141974025: add r14, rcx
    r14 = t16;

    // 0x141974028: sub r9, rcx
    r9 = t17;

    // 0x14197402b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3697;

    // 0x141974033: add r9, r14
    r9 = v6423;

    // 0x14197403d: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4160;

    // 0x141974058: mov rdi, rcx
    rdi = v6479;

    // 0x141974068: lea r9, [r8 + rcx]
    r9 = t18;

    // 0x14197406c: and r9, r11
    r9 = t19;

    // 0x141974073: shr r8, 0x29
    r8 = t20;

    // 0x14197407a: adc r8d, ecx
    r8 = t21;

    // 0x14197407d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v4175;

    // 0x14197408b: shl r8, 0x29
    r8 = t22;

    // 0x14197408f: or r8, r9
    r8 = t23;

    // 0x141974092: or rsi, rdx
    rsi = v5747;

    // 0x141974095: or rsi, r15
    rsi = v6565;

    // 0x141974098: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4743;

    // 0x14197409f: sub rcx, r8
    rcx = t24;

    // 0x1419740a2: imul rcx, rsi
    rcx = v6581;

    // 0x1419740a6: add rcx, r8
    rcx = t25;

    // 0x1419740b0: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4704;

    // 0x1419740b7: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4756;

    // 0x1419740be: sub rdx, rcx
    rdx = t26;

    // 0x1419740c1: imul rdx, rax
    rdx = v6616;

    // 0x1419740c5: add rdx, rcx
    rdx = t27;

    // 0x1419740cf: mov r11, qword ptr [rbp - 0xf0]
    r11 = v3875;

    // 0x1419740d6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4652;

    // 0x1419740f6: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3382;

    // 0x141974101: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3225;

    // 0x141974135: mov rdi, rsi
    rdi = v6649;

    // 0x141974155: mov r10, rbx
    r10 = v6682;

    // 0x141974192: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5363;

    // 0x1419741aa: mov r15, qword ptr [rbp - 0x48]
    r15 = v2673;

    // 0x141974202: mov r12, r15
    r12 = v6922;

    // 0x141974236: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4352;

    // 0x141974256: add rcx, rdx
    rcx = v7141;

    // 0x141974259: imul rcx, qword ptr [rbp - 0x30]
    rcx = v7143;

    // 0x14197426e: imul rsi, qword ptr [rbp - 8]
    rsi = v7165;

    // 0x141974288: sub rdx, rdi
    rdx = v7177;

    // 0x14197429c: sub rdx, r8
    rdx = v7199;

    // 0x1419742ac: imul r9, qword ptr [rbp - 0x18]
    r9 = v7231;

    // 0x1419742c6: add rax, r11
    rax = v6647;

    // 0x1419742cf: add rax, rdi
    rax = v7281;

    // 0x1419742d2: add rax, r8
    rax = v7289;

    // 0x1419742d8: add rax, r10
    rax = v7305;

    // 0x1419742f6: pop rbp
    rbp = v2057;

    // 0x141a07dc1: mov rbp, rsp
    rbp = v7352;

    // 0x141a07dcb: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141a07ddb: mov r9, r12
    r9 = v7083;

    // 0x141a07e34: mov r11, r8
    r11 = v7464;

    // 0x141a07e37: imul r11, rsi
    r11 = v7472;

    // 0x141a07e69: mov rsi, rdx
    rsi = v7374;

    // 0x141a07e6c: mov r14, rdx
    r14 = v7374;

    // 0x141a07e97: mov rax, qword ptr [r9 + 0xf0]
    rax = v6210;

    // 0x141a07eb2: mov rdi, rsi
    rdi = v7598;

    // 0x141a07eb5: xor rdi, rdx
    rdi = v7600;

    // 0x141a07ebc: mov rcx, rdi
    rcx = v7611;

    // 0x141a07ec3: mov r9, rdi
    r9 = v7611;

    // 0x141a07ed0: mov r15, r9
    r15 = v7640;

    // 0x141a07edd: mov r10, rsi
    r10 = v7598;

    // 0x141a07ee0: xor r10, r9
    r10 = v7649;

    // 0x141a07ee7: mov rcx, r10
    rcx = v7660;

    // 0x141a07eee: mov rdi, r10
    rdi = v7660;

    // 0x141a07f10: mov r9, rsi
    r9 = v7598;

    // 0x141a07f17: xor r9, rdx
    r9 = v7711;

    // 0x141a07f1e: mov rcx, r9
    rcx = v7733;

    // 0x141a07f25: mov r10, r9
    r10 = v7733;

    // 0x141a07f43: mov rax, r15
    rax = v7689;

    // 0x141a07f68: mov r15, r14
    r15 = v7526;

    // 0x141a07f71: or r9, rcx
    r9 = v7764;

    // 0x141a07f81: xor rsi, r9
    rsi = v7861;

    // 0x141a07f88: mov rcx, rsi
    rcx = v7870;

    // 0x141a07f8f: mov r14, rsi
    r14 = v7870;

    // 0x141a07fba: mov rdx, rcx
    rdx = v7931;

    // 0x141a07fbd: mov rcx, rdi
    rcx = v7813;

    // 0x141a07fd3: imul r13, rdx
    r13 = v7577;

    // 0x141a07fd7: mov r10, rdx
    r10 = v7938;

    // 0x141a07fdd: mov rdi, qword ptr [rbp - 8]
    rdi = v7509;

    // 0x141a08002: sub r8, rcx
    r8 = v8007;

    // 0x141a08005: add r12, rcx
    r12 = v8023;

    // 0x141a08008: mov rax, r12
    rax = v8039;

    // 0x141a08025: mov r13, qword ptr [rbp - 0x88]
    r13 = v7083;

    // 0x141a0802c: mov r9, qword ptr [r13 + 0x158]
    r9 = v6593;

    // 0x141a08033: xor rdx, r9
    rdx = t28;

    // 0x141a0803e: mov rsi, rdx
    rsi = v8072;

    // 0x141a08041: shl rsi, cl
    rsi = t29;

    // 0x141a08050: shr rdx, cl
    rdx = t30;

    // 0x141a08053: add rax, r8
    rax = v8047;

    // 0x141a0805a: or rdx, rsi
    rdx = t31;

    // 0x141a0806a: imul rax, r9
    rax = t32;

    // 0x141a08089: add rax, rcx
    rax = t33;

    // 0x141a08096: add rax, rcx
    rax = t34;

    // 0x141a08099: add rax, rdx
    rax = t35;

    // 0x141a0809c: mov rsi, rax
    rsi = v8221;

    // 0x141a080b3: mov rdx, qword ptr [r13 + 0xc0]
    rdx = v2390;

    // 0x141a080c1: mov rax, r15
    rax = v8253;

    // 0x141a080ee: add r8, rax
    r8 = v8309;

    // 0x141a08102: mov rcx, rdx
    rcx = v8251;

    // 0x141a08125: imul rcx, r9
    rcx = t36;

    // 0x141a08134: mov r12, rdi
    r12 = v7982;

    // 0x141a08137: add rsi, rcx
    rsi = v8382;

    // 0x141a0813e: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7431;

    // 0x141a08142: imul rax, rdx
    rax = v8365;

    // 0x141a0814d: mov rcx, r8
    rcx = v8428;

    // 0x141a08153: mov rdi, r15
    rdi = v8253;

    // 0x141a08159: mov rsi, qword ptr [r13 + 0x88]
    rsi = v2058;

    // 0x141a0816a: mov r11, rsi
    r11 = v8450;

    // 0x141a0816d: and r11, r15
    r11 = t37;

    // 0x141a08170: lea r9, [rsi + 0xd8]
    r9 = t38;

    // 0x141a08177: and r9, r15
    r9 = t39;

    // 0x141a0817a: shr rsi, 0x2a
    rsi = t40;

    // 0x141a08181: adc esi, 0
    rsi = t41;

    // 0x141a08184: shl rsi, 0x2a
    rsi = t42;

    // 0x141a08188: sub r9, r8
    r9 = t43;

    // 0x141a0818b: mov r11, r8
    r11 = v8428;

    // 0x141a0818e: add r9, rsi
    r9 = t44;

    // 0x141a08191: imul r9, r10
    r9 = v8513;

    // 0x141a08195: add r9, rcx
    r9 = t45;

    // 0x141a0819c: add r9, rax
    r9 = v8424;

    // 0x141a081ac: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7528;

    // 0x141a081c0: imul r13, r10
    r13 = v8566;

    // 0x141a081c4: mov r8, r10
    r8 = v7972;

    // 0x141a081da: imul rdi, rax
    rdi = v8608;

    // 0x141a08229: imul r10, rdx
    r10 = v8661;

    // 0x141a08230: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7813;

    // 0x141a08244: imul rsi, r8
    rsi = v8688;

    // 0x141a0825f: sub rcx, rax
    rcx = v8753;

    // 0x141a08273: add r10, rax
    r10 = v8779;

    // 0x141a0827a: add r10, rsi
    r10 = v8787;

    // 0x141a082b5: imul rax, rdx
    rax = v8857;

    // 0x141a082e4: mov r15, qword ptr [rbp - 0x88]
    r15 = v7083;

    // 0x141a082eb: mov rcx, qword ptr [r15 + 0x100]
    rcx = v6445;

    // 0x141a082f9: sub rcx, rax
    rcx = t46;

    // 0x141a082fc: sub rcx, rsi
    rcx = v8931;

    // 0x141a08309: add rdi, rcx
    rdi = t47;

    // 0x141a0830c: add rax, rsi
    rax = v8908;

    // 0x141a08320: mov rbx, r14
    rbx = v8005;

    // 0x141a08327: add rcx, rdi
    rcx = v8967;

    // 0x141a0833b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v8382;

    // 0x141a08342: mov rdi, rdx
    rdi = v9013;

    // 0x141a08345: xor rdi, rax
    rdi = t48;

    // 0x141a08348: imul rdi, rax
    rdi = t49;

    // 0x141a0834c: mov rcx, rdi
    rcx = v9024;

    // 0x141a0834f: shr rcx, 0x3c
    rcx = t50;

    // 0x141a08353: mov rsi, rdi
    rsi = v9024;

    // 0x141a08356: shr rsi, 0x20
    rsi = t51;

    // 0x141a0835a: shr rsi, cl
    rsi = t52;

    // 0x141a08367: mov r11, rdx
    r11 = v9013;

    // 0x141a0836a: xor r11, r8
    r11 = t53;

    // 0x141a0836d: imul r11, r8
    r11 = t54;

    // 0x141a08371: mov rcx, r11
    rcx = v9064;

    // 0x141a08374: shr rcx, 0x3c
    rcx = t55;

    // 0x141a08378: mov r14, r11
    r14 = v9064;

    // 0x141a0837b: shr r14, 0x20
    r14 = t56;

    // 0x141a0837f: shr r14, cl
    r14 = t57;

    // 0x141a08382: xor rsi, rdi
    rsi = t58;

    // 0x141a08385: imul rsi, rax
    rsi = t59;

    // 0x141a08389: xor r14, r11
    r14 = t60;

    // 0x141a0838c: imul r14, r8
    r14 = t61;

    // 0x141a08390: xor r14, rsi
    r14 = t62;

    // 0x141a0839d: add r10, r14
    r10 = t63;

    // 0x141a083aa: mov r8, rdx
    r8 = v9013;

    // 0x141a083ad: xor r8, rax
    r8 = t64;

    // 0x141a083b0: imul r8, rax
    r8 = t65;

    // 0x141a083b4: mov rcx, r8
    rcx = v9143;

    // 0x141a083b7: shr rcx, 0x3c
    rcx = t66;

    // 0x141a083bb: mov r11, r8
    r11 = v9143;

    // 0x141a083be: shr r11, 0x20
    r11 = t67;

    // 0x141a083c2: shr r11, cl
    r11 = t68;

    // 0x141a083c5: xor r11, r8
    r11 = t69;

    // 0x141a083c8: imul r11, rax
    r11 = t70;

    // 0x141a083cc: xor r11, rsi
    r11 = t71;

    // 0x141a083d9: xor r8, r11
    r8 = t72;

    // 0x141a083e6: mov r11, rdx
    r11 = v9013;

    // 0x141a083e9: xor r11, rdi
    r11 = t73;

    // 0x141a083ec: imul r11, rdi
    r11 = t74;

    // 0x141a083f0: mov rcx, r11
    rcx = v9210;

    // 0x141a083f3: shr rcx, 0x3c
    rcx = t75;

    // 0x141a083f7: mov r14, r11
    r14 = v9210;

    // 0x141a083fa: shr r14, 0x20
    r14 = t76;

    // 0x141a083fe: shr r14, cl
    r14 = t77;

    // 0x141a08401: xor r14, r11
    r14 = t78;

    // 0x141a08404: imul r14, rdi
    r14 = t79;

    // 0x141a08408: xor r14, rsi
    r14 = t80;

    // 0x141a08415: xor rcx, r14
    rcx = t81;

    // 0x141a0842c: or rcx, r8
    rcx = t82;

    // 0x141a0842f: sete dil
    rdi = t83;

    // 0x141a0843d: xor rdx, r12
    rdx = t84;

    // 0x141a08440: imul rdx, r12
    rdx = t85;

    // 0x141a08444: mov rcx, rdx
    rcx = v9313;

    // 0x141a08447: shr rcx, 0x3c
    rcx = t86;

    // 0x141a0844b: mov rax, rdx
    rax = v9313;

    // 0x141a0844e: shr rax, 0x20
    rax = t87;

    // 0x141a08452: shr rax, cl
    rax = t88;

    // 0x141a08455: mov r8, qword ptr [r15]
    r8 = v5693;

    // 0x141a0845f: mov r8, qword ptr [r15 + 8]
    r8 = v5801;

    // 0x141a08467: mov r8, qword ptr [r15 + 0x30]
    r8 = v5942;

    // 0x141a08472: mov r8, qword ptr [r15 + 0x48]
    r8 = v5975;

    // 0x141a0847a: mov rbx, qword ptr [r15 + 0xe8]
    rbx = v6037;

    // 0x141a08488: mov rbx, qword ptr [r15 + 0x120]
    rbx = v6464;

    // 0x141a08496: mov r8, qword ptr [r15 + 0x150]
    r8 = v6538;

    // 0x141a084a1: mov r15, qword ptr [r15 + 0x170]
    r15 = v6628;

    // 0x141a084b9: mov r8, qword ptr [rbp - 0x30]
    r8 = v8133;

    // 0x141a084bd: mov rbx, qword ptr [rbp - 0x48]
    rbx = v8403;

    // 0x141a084c5: xor rax, rdx
    rax = t89;

    // 0x141a084c8: imul rax, r12
    rax = t90;

    // 0x141a084cc: xor rax, rsi
    rax = t91;

    // 0x141a084e8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v8317;

    // 0x141a08508: sete dl
    rdx = t92;

    // 0x141a0850b: mov rbx, rdx
    rbx = v9532;

    // 0x141a08518: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7585;

    // 0x141a0851f: mov rsi, r13
    rsi = v9538;

    // 0x141a08522: xor rsi, rdx
    rsi = v9536;

    // 0x141a08529: mov rcx, rsi
    rcx = v9549;

    // 0x141a08530: mov r9, rsi
    r9 = v9549;

    // 0x141a08537: shr r9, cl
    r9 = v9564;

    // 0x141a0853a: and ebx, edi
    rbx = t93;

    // 0x141a08554: mov rdi, r13
    rdi = v9538;

    // 0x141a08557: xor rdi, rsi
    rdi = v9608;

    // 0x141a0855e: mov rcx, rdi
    rcx = v9619;

    // 0x141a08565: mov rdx, rdi
    rdx = v9619;

    // 0x141a08586: mov r8, rcx
    r8 = v9668;

    // 0x141a0859a: mov rdi, r13
    rdi = v9538;

    // 0x141a0859d: xor rdi, rsi
    rdi = v9688;

    // 0x141a085a4: mov rcx, rdi
    rcx = v9699;

    // 0x141a085ab: mov r9, rdi
    r9 = v9699;

    // 0x141a085cc: mov rsi, rcx
    rsi = v9748;

    // 0x141a085d6: imul r10, rbx
    r10 = t94;

    // 0x141a085da: mov r11, qword ptr [rbp - 0x98]
    r11 = v7376;

    // 0x141a085e4: mov r15, qword ptr [rbp - 0x10]
    r15 = v7431;

    // 0x141a085f9: sub r9, r10
    r9 = t95;

    // 0x141a085fc: add r9, 0xe2c58
    r9 = t96;

    // 0x141a08603: imul r9, rcx
    r9 = v9806;

    // 0x141a08607: mov rcx, r8
    rcx = v9675;

    // 0x141a0860d: sete bl
    rbx = t97;

    // 0x141a0861a: mov rdi, r13
    rdi = v9538;

    // 0x141a0861d: xor rdi, rsi
    rdi = v9829;

    // 0x141a08624: mov rcx, rdi
    rcx = v9840;

    // 0x141a0862b: mov r14, rdi
    r14 = v9840;

    // 0x141a08635: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8618;

    // 0x141a08639: mov r8, qword ptr [rbp - 0x18]
    r8 = v9381;

    // 0x141a08648: mov rax, r15
    rax = v9776;

    // 0x141a08671: mov rsi, rcx
    rsi = v9937;

    // 0x141a08682: mov rdi, r13
    rdi = v9538;

    // 0x141a08685: xor rdi, rax
    rdi = v9957;

    // 0x141a0868c: mov rcx, rdi
    rcx = v9968;

    // 0x141a08693: mov r14, rdi
    r14 = v9968;

    // 0x141a086ab: add r9, r10
    r9 = t98;

    // 0x141a086ae: mov rcx, r14
    rcx = v10008;

    // 0x141a086b1: sub rcx, r9
    rcx = t99;

    // 0x141a086be: add r8, rcx
    r8 = t100;

    // 0x141a086c5: add r8, r9
    r8 = v10026;

    // 0x141a086cb: mov rcx, qword ptr [rbp - 8]
    rcx = v7509;

    // 0x141a086d2: mov r13, qword ptr [rbp - 0x38]
    r13 = v7972;

    // 0x141a086e7: mov rsi, qword ptr [rbp - 0x50]
    rsi = v7598;

    // 0x141a086eb: xor rsi, rdx
    rsi = v10097;

    // 0x141a086f2: mov rcx, rsi
    rcx = v10108;

    // 0x141a086f9: mov rdi, rsi
    rdi = v10108;

    // 0x141a08718: sub rsi, r8
    rsi = t101;

    // 0x141a08727: sub rdi, r8
    rdi = t102;

    // 0x141a0872a: sub rdi, rsi
    rdi = v10182;

    // 0x141a08737: mov rax, qword ptr [rbp - 0x18]
    rax = v9381;

    // 0x141a0873b: mov r14, rax
    r14 = v10200;

    // 0x141a08745: mov rcx, r14
    rcx = v10211;

    // 0x141a0874c: mov rbx, r14
    rbx = v10211;

    // 0x141a08760: add r9, rdi
    r9 = t103;

    // 0x141a08774: mov r14, rax
    r14 = v10200;

    // 0x141a0877e: mov rcx, r14
    rcx = v10272;

    // 0x141a08785: mov rdi, r14
    rdi = v10272;

    // 0x141a087a3: mov r14, rax
    r14 = v10200;

    // 0x141a087ad: mov rcx, r14
    rcx = v10330;

    // 0x141a087b4: mov r12, r14
    r12 = v10330;

    // 0x141a087ef: mov r12, rax
    r12 = v10200;

    // 0x141a087f2: mov r10, rax
    r10 = v10200;

    // 0x141a087fc: mov rcx, r10
    rcx = v10415;

    // 0x141a08803: mov r14, r10
    r14 = v10415;

    // 0x141a0882b: mov rax, qword ptr [rbp - 0x70]
    rax = v8005;

    // 0x141a08836: add rdi, r8
    rdi = v10058;

    // 0x141a08843: sub r14, rdi
    r14 = t104;

    // 0x141a08867: mov r15, r12
    r15 = v10404;

    // 0x141a08871: mov rcx, r15
    rcx = v10550;

    // 0x141a08878: mov r12, r15
    r12 = v10550;

    // 0x141a0888e: sub r12, r8
    r12 = t105;

    // 0x141a08891: sub r12, rsi
    r12 = v10604;

    // 0x141a08894: sub r12, r9
    r12 = v10612;

    // 0x141a08897: sub r12, r14
    r12 = v10620;

    // 0x141a088a4: add rax, r12
    rax = t106;

    // 0x141a088a7: add rdi, qword ptr [rbp - 0xc0]
    rdi = t107;

    // 0x141a088ae: add rdi, r14
    rdi = v10646;

    // 0x141a088bb: add rcx, rdi
    rcx = t108;

    // 0x141a088c2: mov rsi, rdx
    rsi = v10579;

    // 0x141a088c9: add rcx, rax
    rcx = v10664;

    // 0x141a088d9: mov rax, qword ptr [rbp - 0x48]
    rax = v9502;

    // 0x141a088e0: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8918;

    // 0x141a088e7: sub rax, rcx
    rax = t109;

    // 0x141a088ea: mov r9, qword ptr [rbp - 0x30]
    r9 = v9778;

    // 0x141a088ee: imul rax, r9
    rax = v10736;

    // 0x141a088f2: add rax, rcx
    rax = t110;

    // 0x141a088f5: mov r8, qword ptr [rbp - 0x20]
    r8 = v9355;

    // 0x141a088f9: sub r8, rax
    r8 = t111;

    // 0x141a088fc: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9937;

    // 0x141a08900: mov r10, qword ptr [rbp - 0x40]
    r10 = v10165;

    // 0x141a08904: or rdx, r10
    rdx = v10770;

    // 0x141a08907: mov rcx, rdx
    rcx = v10772;

    // 0x141a0890a: mov r14, rdx
    r14 = v10772;

    // 0x141a0891e: sub rdx, rax
    rdx = t112;

    // 0x141a08921: sub rdx, rcx
    rdx = v10796;

    // 0x141a0892e: add rdi, rdx
    rdi = t113;

    // 0x141a08931: add rax, rcx
    rax = v10750;

    // 0x141a08934: mov rdx, r8
    rdx = v10760;

    // 0x141a08937: sub rdx, rcx
    rdx = v10830;

    // 0x141a0893a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v10079;

    // 0x141a08942: add rax, rdi
    rax = v10822;

    // 0x141a08945: sub rdx, rdi
    rdx = v10832;

    // 0x141a08948: or rsi, r13
    rsi = v10506;

    // 0x141a0894f: add rdx, rax
    rdx = v10846;

    // 0x141a08963: mov r12, r11
    r12 = v9772;

    // 0x141a08970: mov r11, qword ptr [rbp - 0x28]
    r11 = v9420;

    // 0x141a08974: imul rdx, r11
    rdx = t114;

    // 0x141a08978: mov rax, rdx
    rax = v10907;

    // 0x141a0897b: mov r8, rdx
    r8 = v10907;

    // 0x141a08985: sub rax, rcx
    rax = t115;

    // 0x141a08992: add rax, rdx
    rax = t116;

    // 0x141a08995: imul rax, r9
    rax = v10936;

    // 0x141a08999: add rax, rcx
    rax = t117;

    // 0x141a0899c: mov r9, qword ptr [rbp - 0xd8]
    r9 = v9368;

    // 0x141a089a3: sub r9, rax
    r9 = t118;

    // 0x141a089a6: add r9, rdx
    r9 = t119;

    // 0x141a089a9: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7526;

    // 0x141a089ad: sub rdx, rax
    rdx = t120;

    // 0x141a089b0: add rdx, qword ptr [rbp - 0x80]
    rdx = t121;

    // 0x141a089b4: mov rcx, r14
    rcx = v10781;

    // 0x141a089b7: mov r13, r14
    r13 = v10781;

    // 0x141a089c2: sub rdx, rcx
    rdx = v10984;

    // 0x141a089c5: mov rdi, rdx
    rdi = v11011;

    // 0x141a089d2: add rdx, rdi
    rdx = t122;

    // 0x141a089d5: sub r9, rcx
    r9 = v10966;

    // 0x141a089d8: add rcx, rax
    rcx = v10948;

    // 0x141a089db: mov rdi, rbx
    rdi = v10840;

    // 0x141a089e2: sub r9, rdx
    r9 = v11031;

    // 0x141a089e5: add rcx, rdx
    rcx = v11039;

    // 0x141a089f2: add rax, rcx
    rax = t123;

    // 0x141a089f5: mov r15, rsi
    r15 = v10862;

    // 0x141a089fc: add rax, r9
    rax = v11071;

    // 0x141a08a03: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v9913;

    // 0x141a08a20: mov r9, r11
    r9 = v10905;

    // 0x141a08a23: imul r9, rdx
    r9 = t124;

    // 0x141a08a27: mov r11, qword ptr [rbp - 0x18]
    r11 = v9381;

    // 0x141a08a2b: add r9, r11
    r9 = t125;

    // 0x141a08a2e: mov rbx, r9
    rbx = v11127;

    // 0x141a08a44: mov rax, rsi
    rax = v10862;

    // 0x141a08a4e: or rax, r10
    rax = v10770;

    // 0x141a08a54: or rcx, rdi
    rcx = v11047;

    // 0x141a08a57: or rcx, rax
    rcx = v11182;

    // 0x141a08a5e: mov r12, qword ptr [rbp - 0x48]
    r12 = v9502;

    // 0x141a08a75: add rbx, r8
    rbx = v10913;

    // 0x141a08a8b: mov r8, r12
    r8 = v11216;

    // 0x141a08a92: mov rdi, r11
    rdi = v11125;

    // 0x141a08aca: or rsi, r10
    rsi = v11397;

    // 0x141a08b07: mov rdi, r12
    rdi = v11418;

    // 0x141a08b2f: mov r8, qword ptr [rbp - 0x28]
    r8 = v9420;

    // 0x141a08b33: sub rax, r8
    rax = t126;

    // 0x141a08b36: add rax, rcx
    rax = v11578;

    // 0x141a08b39: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9515;

    // 0x141a08b3d: mov rdx, rdi
    rdx = v11594;

    // 0x141a08b4d: mov r9, qword ptr [rbp - 0xb0]
    r9 = v9407;

    // 0x141a08b54: lea rcx, [rdi + r9]
    rcx = v11607;

    // 0x141a08b58: and rcx, rsi
    rcx = t127;

    // 0x141a08b5b: imul rax, qword ptr [rbp - 0x30]
    rax = v11586;

    // 0x141a08b60: add rax, r8
    rax = t128;

    // 0x141a08b63: mov r10, qword ptr [rbp - 0x110]
    r10 = v9394;

    // 0x141a08b6a: sub r10, rax
    r10 = t129;

    // 0x141a08b6d: mov rsi, r13
    rsi = v10994;

    // 0x141a08b78: mov r8, r9
    r8 = v11607;

    // 0x141a08b7b: shr r8, 0x2a
    r8 = t130;

    // 0x141a08b82: adc r8d, edi
    r8 = t131;

    // 0x141a08b85: shl r8, 0x2a
    r8 = t132;

    // 0x141a08b89: sub rcx, rax
    rcx = t133;

    // 0x141a08b8c: sub rcx, rsi
    rcx = v11686;

    // 0x141a08b8f: add rcx, r8
    rcx = t134;

    // 0x141a08b92: sub r10, rsi
    r10 = v11632;

    // 0x141a08b95: add rsi, rax
    rsi = v11622;

    // 0x141a08b98: mov r12, qword ptr [rbp - 0x38]
    r12 = v10079;

    // 0x141a08ba0: sub r10, rcx
    r10 = v11710;

    // 0x141a08ba3: add rsi, rcx
    rsi = v11718;

    // 0x141a08baa: add rsi, r10
    rsi = v11740;

    // 0x141a08bad: mov r13, qword ptr [rbp - 0xa8]
    r13 = v7585;

    // 0x141a08bb4: mov r15, qword ptr [rbp - 0x138]
    r15 = v8185;

    // 0x141a08bbb: sub r15, r13
    r15 = v11762;

    // 0x141a08bd0: mov r11, r13
    r11 = v11760;

    // 0x141a08bd6: mov rcx, r13
    rcx = v11760;

    // 0x141a08be7: mov r9, rdx
    r9 = v11809;

    // 0x141a08bf5: add r9, r14
    r9 = v11822;

    // 0x141a08bff: mov rdi, rax
    rdi = v11834;

    // 0x141a08c06: add rdi, r9
    rdi = v11826;

    // 0x141a08c23: mov rbx, rdi
    rbx = v11847;

    // 0x141a08c29: add rbx, rbx
    rbx = v11875;

    // 0x141a08c2c: add rdi, r10
    rdi = v11871;

    // 0x141a08c2f: mov r10, rdi
    r10 = v11890;

    // 0x141a08c32: sub rdi, rbx
    rdi = v11890;

    // 0x141a08c7f: mov rcx, r8
    rcx = v11864;

    // 0x141a08c98: mov r13, qword ptr [rbp - 0x128]
    r13 = v8799;

    // 0x141a08c9f: mov r12, qword ptr [rbp - 0x120]
    r12 = v8992;

    // 0x141a08cd5: mov r12, qword ptr [rbp - 0x88]
    r12 = v7083;

    // 0x141a08cdc: mov r9, qword ptr [rbp - 8]
    r9 = v10689;

    // 0x141a08ce4: mov r9, qword ptr [rbp - 0x20]
    r9 = v10873;

    // 0x141a08ced: mov r9, qword ptr [rbp - 0x60]
    r9 = v11085;

    // 0x141a08cf6: mov r9, qword ptr [rbp - 0x80]
    r9 = v11243;

    // 0x141a08d27: sub rax, r11
    rax = v12230;

    // 0x141a08d2a: mov r13, qword ptr [rbp - 0x108]
    r13 = v10506;

    // 0x141a08d35: add r11, rax
    r11 = v12244;

    // 0x141a08d38: add rax, r15
    rax = v11924;

    // 0x141a08d43: add rax, r11
    rax = v12248;

    // 0x141a08d58: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11198;

    // 0x141a08d6a: add rcx, rax
    rcx = v12303;

    // 0x141a08d6d: imul rcx, qword ptr [rbp - 0xa0]
    rcx = t135;

    // 0x141a08d95: add rcx, rax
    rcx = v12334;

    // 0x141a08d98: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t136;

    // 0x141a08db5: imul rax, qword ptr [rbp - 0x28]
    rax = t137;

    // 0x141a08dbe: add rax, qword ptr [rbp - 0xe8]
    rax = v10907;

    // 0x141a08dd7: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7376;

    // 0x141a08de1: mov r11, qword ptr [rbp - 0x58]
    r11 = v9515;

    // 0x141a08df5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9778;

    // 0x141a08df9: imul r11, rdx
    r11 = v12418;

    // 0x141a08dfd: mov rbx, qword ptr [rbp - 0x118]
    rbx = v9579;

    // 0x141a08e04: or rbx, rdx
    rbx = t138;

    // 0x141a08e07: mov r9, qword ptr [rbp - 0x140]
    r9 = v8070;

    // 0x141a08e0e: imul rdx, r9
    rdx = v12441;

    // 0x141a08e12: mov rsi, rdx
    rsi = v12443;

    // 0x141a08e1f: imul rsi, r8
    rsi = t139;

    // 0x141a08e23: add rsi, qword ptr [rbp - 0xb8]
    rsi = t140;

    // 0x141a08e34: imul rdx, rdi
    rdx = t141;

    // 0x141a08e42: imul rdi, r9
    rdi = t142;

    // 0x141a08e46: add rdi, rdx
    rdi = t143;

    // 0x141a08e49: mov r14, qword ptr [rbp - 0x10]
    r14 = v9937;

    // 0x141a08e51: add rsi, rdi
    rsi = v12455;

    // 0x141a08e54: sub rdx, rdi
    rdx = v12465;

    // 0x141a08e61: imul rdi, r9
    rdi = t144;

    // 0x141a08e65: imul r9, r8
    r9 = t145;

    // 0x141a08e69: add rdi, rdx
    rdi = t146;

    // 0x141a08e6c: mov r10, qword ptr [rbp - 0x148]
    r10 = v8221;

    // 0x141a08e73: add r10, rdx
    r10 = t147;

    // 0x141a08e76: add r9, rdx
    r9 = t148;

    // 0x141a08e79: mov r15, qword ptr [rbp - 0x40]
    r15 = v10165;

    // 0x141a08e81: add rsi, rdi
    rsi = v12489;

    // 0x141a08e84: sub r10, rdi
    r10 = v12525;

    // 0x141a08e87: sub r9, rdi
    r9 = v12533;

    // 0x141a08e8a: mov r8, qword ptr [rbp - 0x38]
    r8 = v10079;

    // 0x141a08e92: add rsi, r10
    rsi = v12547;

    // 0x141a08e95: sub r9, r10
    r9 = v12563;

    // 0x141a08e98: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v10862;

    // 0x141a08ea3: add r9, rsi
    r9 = v12577;

    // 0x141a08eb1: mov rdx, qword ptr [rbp - 0x130]
    rdx = v9433;

    // 0x141a08eb8: sub rdx, r11
    rdx = t149;

    // 0x141a08ec5: add rdx, rax
    rdx = t150;

    // 0x141a08ed5: mov rsi, qword ptr [rbp - 0x70]
    rsi = v10781;

    // 0x141a08ee0: sub rax, rsi
    rax = v12661;

    // 0x141a08ef4: sub rdx, rsi
    rdx = v12638;

    // 0x141a08ef7: sub rdx, rcx
    rdx = v12691;

    // 0x141a08efe: add rsi, r11
    rsi = v12618;

    // 0x141a08f01: add rsi, rcx
    rsi = v12711;

    // 0x141a08f11: add rax, rdx
    rax = v12707;

    // 0x141a08f1c: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9342;

    // 0x141a08f23: mov rdx, qword ptr [rbp - 0x78]
    rdx = v10008;

    // 0x141a08f3c: add rdx, rcx
    rdx = v12758;

    // 0x141a08f3f: mov rdi, rdx
    rdi = v12776;

    // 0x141a08f4f: add rcx, rax
    rcx = v12760;

    // 0x141a08f63: add rax, rdx
    rax = v12806;

    // 0x141a08f8d: mov r9, rbx
    r9 = v12434;

    // 0x141a08f90: imul rax, rbx
    rax = t151;

    // 0x141a08f9e: imul r9, rcx
    r9 = t152;

    // 0x141a08fac: lea rdx, [r9 + rcx]
    rdx = t153;

    // 0x141a08fb4: sub r9, rdx
    r9 = v12868;

    // 0x141a08fc1: add rsi, r9
    rsi = t154;

    // 0x141a08fc8: sub r9, rsi
    r9 = v12880;

    // 0x141a08fd5: add rdi, r9
    rdi = t155;

    // 0x141a08fdc: sub r9, rdi
    r9 = v12902;

    // 0x141a08fdf: add rcx, r9
    rcx = t156;

    // 0x141a08fe6: sub r9, rcx
    r9 = v12924;

    // 0x141a08ff3: add r8, r9
    r8 = t157;

    // 0x141a08ffb: add rax, qword ptr [rbp - 0xc8]
    rax = t158;

    // 0x141a09002: add rax, rdx
    rax = v12966;

    // 0x141a09005: add rax, rsi
    rax = v12974;

    // 0x141a09008: add rax, rdi
    rax = v12982;

    // 0x141a0900b: add rax, rcx
    rax = v12990;

    // 0x141a0900e: add rax, r8
    rax = v12998;

    // 0x141a0901b: add rcx, rax
    rcx = t159;

    // 0x141a0901e: add rcx, qword ptr [rbp - 8]
    rcx = t160;

    // 0x141a09029: pop rbp
    rbp = v7347;

    // 0x14047e3dd: mov rsp, r12
    rsp = v12125;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12140;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12153;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12166;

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
    r9 = v11752;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12276;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12313;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12344;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12376;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12599;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12737;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13064;

    // 0x14014ff7b: mov rax, rcx
    rax = v13058;

    // 0x14014ff88: mov r10, rsi
    r10 = v13192;

    // 0x14014ff8b: imul r10, r8
    r10 = t161;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13200;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t162;

    // 0x14014ff96: mov rcx, r10
    rcx = v13200;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t163;

    // 0x14014ff9d: shr rbx, cl
    rbx = t164;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13114;

    // 0x14014ffa3: xor rbx, r10
    rbx = t165;

    // 0x14014ffa6: imul rbx, r8
    rbx = t166;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t167;

    // 0x14014ffad: shl rax, 0x30
    rax = t168;

    // 0x14014ffb1: or rax, r9
    rax = t169;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t170;

    // 0x14014ffc9: neg rcx
    rcx = t171;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t172;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t173;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t174;

    // 0x14014fff8: imul rdx, rbx
    rdx = t175;

    // 0x140150003: sub r9, rdx
    r9 = t176;

    // 0x140150006: mov rdx, rax
    rdx = v13256;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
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
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x1403ce393: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1420cdee4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1420cdef2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1420cdf07: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14197346a: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141973475: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x141973522: mov qword ptr [rbp - 0x108], rcx
    *(uint64_t*)0x7fff001fed28 = v2976;

    // 0x14197356a: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v3063;

    // 0x1419735b5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419735bc: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v3167;

    // 0x1419735d0: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3184;

    // 0x1419735e9: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x8a538a48553ad1c8;

    // 0x1419735f0: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v3225;

    // 0x1419735fb: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v2816;

    // 0x141973615: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3295;

    // 0x14197362b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v3335;

    // 0x141973639: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74363553393d6db;

    // 0x14197364c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x74363553393d6dc;

    // 0x141973659: mov dword ptr [rbp - 0xc], r8d
    *(uint32_t*)0x7fff001fee24 = 0x1;

    // 0x1419736c5: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x89739d6493204b92;

    // 0x1419736fe: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3493;

    // 0x14197370f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x53d2e61ded73389d;

    // 0x14197374f: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9d2ae98445717c80;

    // 0x141973763: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3697;

    // 0x1419737ba: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3382;

    // 0x141973803: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3875;

    // 0x14197381a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3898;

    // 0x1419738ff: mov qword ptr [rbp - 0xe0], r12
    *(uint8_t*)0x7fff001fed57 = t261;
    *(uint8_t*)0x7fff001fed56 = t262;
    *(uint8_t*)0x7fff001fed55 = t263;
    *(uint8_t*)0x7fff001fed54 = t264;
    *(uint8_t*)0x7fff001fed53 = t265;
    *(uint8_t*)0x7fff001fed52 = t266;
    *(uint8_t*)0x7fff001fed51 = t267;
    *(uint64_t*)0x7fff001fed50 = v4160;

    // 0x141973911: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t268;
    *(uint8_t*)0x7fff001fed4e = t269;
    *(uint8_t*)0x7fff001fed4d = t270;
    *(uint8_t*)0x7fff001fed4c = t271;
    *(uint8_t*)0x7fff001fed4b = t272;
    *(uint8_t*)0x7fff001fed4a = t273;
    *(uint8_t*)0x7fff001fed49 = t274;
    *(uint64_t*)0x7fff001fed48 = v4175;

    // 0x14197393e: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v4111;

    // 0x141973971: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76674369074d950f;

    // 0x1419739a0: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4352;

    // 0x1419739ae: mov qword ptr [rbp - 0xd8], r10
    *(uint64_t*)0x7fff001fed58 = v4381;

    // 0x141973a41: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v4545;

    // 0x141973a65: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc19e1a5b9751ad3f;

    // 0x141973a6e: mov dword ptr [rbp - 0x64], esi
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141973a99: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4652;

    // 0x141973aa1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t275;
    *(uint8_t*)0x7fff001fedae = t276;
    *(uint8_t*)0x7fff001fedad = t277;
    *(uint8_t*)0x7fff001fedac = t278;
    *(uint8_t*)0x7fff001fedab = t279;
    *(uint8_t*)0x7fff001fedaa = t280;
    *(uint8_t*)0x7fff001feda9 = t281;
    *(uint64_t*)0x7fff001feda8 = v4665;

    // 0x141973aac: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t282;
    *(uint8_t*)0x7fff001feda6 = t283;
    *(uint8_t*)0x7fff001feda5 = t284;
    *(uint8_t*)0x7fff001feda4 = t285;
    *(uint8_t*)0x7fff001feda3 = t286;
    *(uint8_t*)0x7fff001feda2 = t287;
    *(uint8_t*)0x7fff001feda1 = t288;
    *(uint64_t*)0x7fff001feda0 = v4678;

    // 0x141973ab7: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4691;

    // 0x141973ac2: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t289;
    *(uint8_t*)0x7fff001fed66 = t290;
    *(uint8_t*)0x7fff001fed65 = t291;
    *(uint8_t*)0x7fff001fed64 = t292;
    *(uint8_t*)0x7fff001fed63 = t293;
    *(uint8_t*)0x7fff001fed62 = t294;
    *(uint8_t*)0x7fff001fed61 = t295;
    *(uint64_t*)0x7fff001fed60 = v4704;

    // 0x141973ad0: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t296;
    *(uint8_t*)0x7fff001fed8e = t297;
    *(uint8_t*)0x7fff001fed8d = t298;
    *(uint8_t*)0x7fff001fed8c = t299;
    *(uint8_t*)0x7fff001fed8b = t300;
    *(uint8_t*)0x7fff001fed8a = t301;
    *(uint8_t*)0x7fff001fed89 = t302;
    *(uint64_t*)0x7fff001fed88 = v4717;

    // 0x141973ade: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t303;
    *(uint8_t*)0x7fff001fed7e = t304;
    *(uint8_t*)0x7fff001fed7d = t305;
    *(uint8_t*)0x7fff001fed7c = t306;
    *(uint8_t*)0x7fff001fed7b = t307;
    *(uint8_t*)0x7fff001fed7a = t308;
    *(uint8_t*)0x7fff001fed79 = t309;
    *(uint64_t*)0x7fff001fed78 = v4730;

    // 0x141973aec: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t310;
    *(uint8_t*)0x7fff001fed76 = t311;
    *(uint8_t*)0x7fff001fed75 = t312;
    *(uint8_t*)0x7fff001fed74 = t313;
    *(uint8_t*)0x7fff001fed73 = t314;
    *(uint8_t*)0x7fff001fed72 = t315;
    *(uint8_t*)0x7fff001fed71 = t316;
    *(uint64_t*)0x7fff001fed70 = v4743;

    // 0x141973afa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t317;
    *(uint8_t*)0x7fff001fed6e = t318;
    *(uint8_t*)0x7fff001fed6d = t319;
    *(uint8_t*)0x7fff001fed6c = t320;
    *(uint8_t*)0x7fff001fed6b = t321;
    *(uint8_t*)0x7fff001fed6a = t322;
    *(uint8_t*)0x7fff001fed69 = t323;
    *(uint64_t*)0x7fff001fed68 = v4756;

    // 0x141973b13: mov qword ptr [rcx + r12], r15
    *(uint64_t*)0x7fff001fed18 = v4771;

    // 0x141973b36: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfed8f3c3e58aa704;

    // 0x141973b3e: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141973b74: mov qword ptr [rcx + r11], r12
    *(uint64_t*)0x7fff001fed18 = v4885;

    // 0x141973b8e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x159637bb59362e70;

    // 0x141973b96: mov dword ptr [rbp - 0x5c], edx
    *(uint32_t*)0x7fff001fedd4 = 0x0;

    // 0x141973bc5: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4991;

    // 0x141973bd3: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v5022;

    // 0x141973c58: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5b6047bb838fc085;

    // 0x141973c9d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x7357ee501c66e90f;

    // 0x141973cdc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe01f3a62deac4f80;

    // 0x141973d38: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v5363;

    // 0x141973da5: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5592;

    // 0x141973de4: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v5685;

    // 0x141973e4c: mov qword ptr [rbx], rdx
    *(uint64_t*)0x7fff001fee40 = v5693;

    // 0x141973e4f: mov qword ptr [rbx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t324;
    *(uint8_t*)0x7fff001fee4e = t325;
    *(uint8_t*)0x7fff001fee4d = t326;
    *(uint8_t*)0x7fff001fee4c = t327;
    *(uint8_t*)0x7fff001fee4b = t328;
    *(uint8_t*)0x7fff001fee4a = t329;
    *(uint8_t*)0x7fff001fee49 = t330;
    *(uint64_t*)0x7fff001fee48 = v5801;

    // 0x141973e71: cmp rcx, r8
    *(bytes<0>*)<sym> = 0xffffffffffffff81;

    // 0x141973e78: cmp r8, rdi
    *(bytes<0>*)<sym> = v5870;

    // 0x141973ea4: mov qword ptr [rbx + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t331;
    *(uint8_t*)0x7fff001fee76 = t332;
    *(uint8_t*)0x7fff001fee75 = t333;
    *(uint8_t*)0x7fff001fee74 = t334;
    *(uint8_t*)0x7fff001fee73 = t335;
    *(uint8_t*)0x7fff001fee72 = t336;
    *(uint8_t*)0x7fff001fee71 = t337;
    *(uint64_t*)0x7fff001fee70 = v5942;

    // 0x141973eb9: mov qword ptr [rbx + 0x48], rcx
    *(uint64_t*)0x7fff001fee88 = v5975;

    // 0x141973ef5: mov qword ptr [rbx + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t338;
    *(uint8_t*)0x7fff001fef2e = t339;
    *(uint8_t*)0x7fff001fef2d = t340;
    *(uint8_t*)0x7fff001fef2c = t341;
    *(uint8_t*)0x7fff001fef2b = t342;
    *(uint8_t*)0x7fff001fef2a = t343;
    *(uint8_t*)0x7fff001fef29 = t344;
    *(uint64_t*)0x7fff001fef28 = v6037;

    // 0x141973f7f: mov qword ptr [rbx + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6210;

    // 0x141974036: mov qword ptr [rbx + 0x100], r9
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
    *(uint64_t*)0x7fff001fef40 = v6445;

    // 0x141974044: mov qword ptr [rbx + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
    *(uint64_t*)0x7fff001fef60 = v6464;

    // 0x141974077: cmp r9, rdi
    *(bytes<0>*)<sym> = t359;

    // 0x14197407a: adc r8d, ecx
    *(bytes<0>*)<sym> = t360;

    // 0x141974084: mov qword ptr [rbx + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t361;
    *(uint8_t*)0x7fff001fef96 = t362;
    *(uint8_t*)0x7fff001fef95 = t363;
    *(uint8_t*)0x7fff001fef94 = t364;
    *(uint8_t*)0x7fff001fef93 = t365;
    *(uint8_t*)0x7fff001fef92 = t366;
    *(uint8_t*)0x7fff001fef91 = t367;
    *(uint64_t*)0x7fff001fef90 = v6538;

    // 0x1419740a9: mov qword ptr [rbx + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t368;
    *(uint8_t*)0x7fff001fef9e = t369;
    *(uint8_t*)0x7fff001fef9d = t370;
    *(uint8_t*)0x7fff001fef9c = t371;
    *(uint8_t*)0x7fff001fef9b = t372;
    *(uint8_t*)0x7fff001fef9a = t373;
    *(uint8_t*)0x7fff001fef99 = t374;
    *(uint64_t*)0x7fff001fef98 = v6593;

    // 0x1419740c8: mov qword ptr [rbx + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t375;
    *(uint8_t*)0x7fff001fefb6 = t376;
    *(uint8_t*)0x7fff001fefb5 = t377;
    *(uint8_t*)0x7fff001fefb4 = t378;
    *(uint8_t*)0x7fff001fefb3 = t379;
    *(uint8_t*)0x7fff001fefb2 = t380;
    *(uint8_t*)0x7fff001fefb1 = t381;
    *(uint64_t*)0x7fff001fefb0 = v6628;

    // 0x1419740de: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v6651;

    // 0x1419741ae: mov dword ptr [r15 + 0x198], r12d
    *(uint32_t*)0x7fff001fefd8 = 0x1298c8b9;

    // 0x141974205: mov dword ptr [r15 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0xb839a89f;

    // 0x141974210: mov dword ptr [r15 + 0x1a0], r10d
    *(uint32_t*)0x7fff001fefe0 = 0x11e484ad;

    // 0x141974225: mov qword ptr [r15 + 0x1a4], rcx
    *(uint64_t*)0x7fff001fefe4 = v7108;

    // 0x141a07dc0: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v7347;

    // 0x141a07dde: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v7083;

    // 0x141a07dfc: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7eb8f8770fe05e1;

    // 0x141a07e0f: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x7eb8f8770fe05e2;

    // 0x141a07e16: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v7431;

    // 0x141a07e45: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfa58a62a66dd3c75;

    // 0x141a07e58: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfa58a62a66dd3c76;

    // 0x141a07e5e: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7509;

    // 0x141a07e72: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7528;

    // 0x141a07e83: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7549;

    // 0x141a07e9e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v7585;

    // 0x141a07f13: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v7598;

    // 0x141a07f46: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7689;

    // 0x141a07f64: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v7813;

    // 0x141a07f6b: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v7526;

    // 0x141a07fad: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a07ff2: cmp rbx, rdx
    *(bytes<0>*)<sym> = 0xdf44bb04fe64a734;

    // 0x141a08056: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v8133;

    // 0x141a0806e: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = t389;
    *(uint8_t*)0x7fff001fecf6 = t390;
    *(uint8_t*)0x7fff001fecf5 = t391;
    *(uint8_t*)0x7fff001fecf4 = t392;
    *(uint8_t*)0x7fff001fecf3 = t393;
    *(uint8_t*)0x7fff001fecf2 = t394;
    *(uint8_t*)0x7fff001fecf1 = t395;
    *(uint64_t*)0x7fff001fecf0 = v8070;

    // 0x141a08082: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x9c;
    *(uint8_t*)0x7fff001fecfe = 0xf3;
    *(uint8_t*)0x7fff001fecfd = 0xc7;
    *(uint8_t*)0x7fff001fecfc = 0xa3;
    *(uint8_t*)0x7fff001fecfb = 0xd3;
    *(uint8_t*)0x7fff001fecfa = 0x35;
    *(uint8_t*)0x7fff001fecf9 = 0x31;
    *(uint64_t*)0x7fff001fecf8 = v8185;

    // 0x141a0809f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t396;
    *(uint8_t*)0x7fff001fecee = t397;
    *(uint8_t*)0x7fff001feced = t398;
    *(uint8_t*)0x7fff001fecec = t399;
    *(uint8_t*)0x7fff001feceb = t400;
    *(uint8_t*)0x7fff001fecea = t401;
    *(uint8_t*)0x7fff001fece9 = t402;
    *(uint64_t*)0x7fff001fece8 = v8221;

    // 0x141a080c7: mov qword ptr [rbp - 0xc8], rdx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x3d;
    *(uint64_t*)0x7fff001fed68 = v8251;

    // 0x141a080f1: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v8317;

    // 0x141a08129: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t403;
    *(uint8_t*)0x7fff001fed7e = t404;
    *(uint8_t*)0x7fff001fed7d = t405;
    *(uint8_t*)0x7fff001fed7c = t406;
    *(uint8_t*)0x7fff001fed7b = t407;
    *(uint8_t*)0x7fff001fed7a = t408;
    *(uint8_t*)0x7fff001fed79 = t409;
    *(uint64_t*)0x7fff001fed78 = v8382;

    // 0x141a0813a: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t410;
    *(uint8_t*)0x7fff001fedee = t411;
    *(uint8_t*)0x7fff001feded = t412;
    *(uint8_t*)0x7fff001fedec = t413;
    *(uint8_t*)0x7fff001fedeb = t414;
    *(uint8_t*)0x7fff001fedea = t415;
    *(uint8_t*)0x7fff001fede9 = t416;
    *(uint64_t*)0x7fff001fede8 = v8403;

    // 0x141a0817e: cmp r9, r11
    *(bytes<0>*)<sym> = t417;

    // 0x141a08181: adc esi, 0
    *(bytes<0>*)<sym> = t418;

    // 0x141a081c7: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v7972;

    // 0x141a081de: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8618;

    // 0x141a0827d: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x67;
    *(uint8_t*)0x7fff001fed0e = 0x34;
    *(uint8_t*)0x7fff001fed0d = 0xb4;
    *(uint8_t*)0x7fff001fed0c = 0x13;
    *(uint8_t*)0x7fff001fed0b = 0xe3;
    *(uint8_t*)0x7fff001fed0a = 0x49;
    *(uint8_t*)0x7fff001fed09 = 0x4d;
    *(uint64_t*)0x7fff001fed08 = v8799;

    // 0x141a0829e: mov qword ptr [rbp - 0x98], rbx
    *(uint8_t*)0x7fff001fed9f = 0xb8;
    *(uint8_t*)0x7fff001fed9e = 0x39;
    *(uint8_t*)0x7fff001fed9d = 0xa8;
    *(uint8_t*)0x7fff001fed9c = 0x9f;
    *(uint8_t*)0x7fff001fed9b = 0x12;
    *(uint8_t*)0x7fff001fed9a = 0x98;
    *(uint8_t*)0x7fff001fed99 = 0xc8;
    *(uint64_t*)0x7fff001fed98 = v7376;

    // 0x141a082f2: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t419;
    *(uint8_t*)0x7fff001fed96 = t420;
    *(uint8_t*)0x7fff001fed95 = t421;
    *(uint8_t*)0x7fff001fed94 = t422;
    *(uint8_t*)0x7fff001fed93 = t423;
    *(uint8_t*)0x7fff001fed92 = t424;
    *(uint8_t*)0x7fff001fed91 = t425;
    *(uint64_t*)0x7fff001fed90 = v8918;

    // 0x141a08323: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v8005;

    // 0x141a0832a: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v8992;

    // 0x141a08458: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xea;
    *(uint8_t*)0x7fff001fed76 = 0x95;
    *(uint8_t*)0x7fff001fed75 = 0x72;
    *(uint8_t*)0x7fff001fed74 = 0xb9;
    *(uint8_t*)0x7fff001fed73 = 0xfd;
    *(uint8_t*)0x7fff001fed72 = 0x29;
    *(uint8_t*)0x7fff001fed71 = 0x77;
    *(uint64_t*)0x7fff001fed70 = v9342;

    // 0x141a08463: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t426;
    *(uint8_t*)0x7fff001fee16 = t427;
    *(uint8_t*)0x7fff001fee15 = t428;
    *(uint8_t*)0x7fff001fee14 = t429;
    *(uint8_t*)0x7fff001fee13 = t430;
    *(uint8_t*)0x7fff001fee12 = t431;
    *(uint8_t*)0x7fff001fee11 = t432;
    *(uint64_t*)0x7fff001fee10 = v9355;

    // 0x141a0846b: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t433;
    *(uint8_t*)0x7fff001fed5e = t434;
    *(uint8_t*)0x7fff001fed5d = t435;
    *(uint8_t*)0x7fff001fed5c = t436;
    *(uint8_t*)0x7fff001fed5b = t437;
    *(uint8_t*)0x7fff001fed5a = t438;
    *(uint8_t*)0x7fff001fed59 = t439;
    *(uint64_t*)0x7fff001fed58 = v9368;

    // 0x141a08476: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x60;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x4;
    *(uint64_t*)0x7fff001fee18 = v9381;

    // 0x141a08481: mov qword ptr [rbp - 0x110], rbx
    *(uint8_t*)0x7fff001fed27 = t440;
    *(uint8_t*)0x7fff001fed26 = t441;
    *(uint8_t*)0x7fff001fed25 = t442;
    *(uint8_t*)0x7fff001fed24 = t443;
    *(uint8_t*)0x7fff001fed23 = t444;
    *(uint8_t*)0x7fff001fed22 = t445;
    *(uint8_t*)0x7fff001fed21 = t446;
    *(uint64_t*)0x7fff001fed20 = v9394;

    // 0x141a0848f: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = t447;
    *(uint8_t*)0x7fff001fed86 = t448;
    *(uint8_t*)0x7fff001fed85 = t449;
    *(uint8_t*)0x7fff001fed84 = t450;
    *(uint8_t*)0x7fff001fed83 = t451;
    *(uint8_t*)0x7fff001fed82 = t452;
    *(uint8_t*)0x7fff001fed81 = t453;
    *(uint64_t*)0x7fff001fed80 = v9407;

    // 0x141a0849d: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = t454;
    *(uint8_t*)0x7fff001fee0e = t455;
    *(uint8_t*)0x7fff001fee0d = t456;
    *(uint8_t*)0x7fff001fee0c = t457;
    *(uint8_t*)0x7fff001fee0b = t458;
    *(uint8_t*)0x7fff001fee0a = t459;
    *(uint8_t*)0x7fff001fee09 = t460;
    *(uint64_t*)0x7fff001fee08 = v9420;

    // 0x141a084a8: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = t461;
    *(uint8_t*)0x7fff001fed06 = t462;
    *(uint8_t*)0x7fff001fed05 = t463;
    *(uint8_t*)0x7fff001fed04 = t464;
    *(uint8_t*)0x7fff001fed03 = t465;
    *(uint8_t*)0x7fff001fed02 = t466;
    *(uint8_t*)0x7fff001fed01 = t467;
    *(uint64_t*)0x7fff001fed00 = v9433;

    // 0x141a084c1: mov qword ptr [rcx + r8], rbx
    *(uint8_t*)0x7fff001fed67 = t468;
    *(uint8_t*)0x7fff001fed66 = t469;
    *(uint8_t*)0x7fff001fed65 = t470;
    *(uint8_t*)0x7fff001fed64 = t471;
    *(uint8_t*)0x7fff001fed63 = t472;
    *(uint8_t*)0x7fff001fed62 = t473;
    *(uint8_t*)0x7fff001fed61 = t474;
    *(uint64_t*)0x7fff001fed60 = v9450;

    // 0x141a084db: cmp rax, rcx
    *(bytes<0>*)<sym> = t475;

    // 0x141a084f0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9502;

    // 0x141a084f8: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v9515;

    // 0x141a0853a: and ebx, edi
    *(bytes<0>*)<sym> = t476;

    // 0x141a0853c: mov qword ptr [rbp - 0x118], rbx
    *(uint8_t*)0x7fff001fed1f = t477;
    *(uint8_t*)0x7fff001fed1e = t478;
    *(uint8_t*)0x7fff001fed1d = t479;
    *(uint8_t*)0x7fff001fed1c = t480;
    *(uint8_t*)0x7fff001fed1b = t481;
    *(uint8_t*)0x7fff001fed1a = t482;
    *(uint8_t*)0x7fff001fed19 = t483;
    *(uint64_t*)0x7fff001fed18 = v9579;

    // 0x141a08589: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xab;
    *(uint8_t*)0x7fff001fed36 = 0x8;
    *(uint8_t*)0x7fff001fed35 = 0x14;
    *(uint8_t*)0x7fff001fed34 = 0x76;
    *(uint8_t*)0x7fff001fed33 = 0x42;
    *(uint8_t*)0x7fff001fed32 = 0xc8;
    *(uint8_t*)0x7fff001fed31 = 0x93;
    *(uint64_t*)0x7fff001fed30 = v9668;

    // 0x141a085cf: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = 0x3e;
    *(uint8_t*)0x7fff001fed3e = 0x7c;
    *(uint8_t*)0x7fff001fed3d = 0xff;
    *(uint8_t*)0x7fff001fed3c = 0xb8;
    *(uint8_t*)0x7fff001fed3b = 0x6d;
    *(uint8_t*)0x7fff001fed3a = 0xda;
    *(uint8_t*)0x7fff001fed39 = 0xba;
    *(uint64_t*)0x7fff001fed38 = v9748;

    // 0x141a085eb: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9778;

    // 0x141a0863d: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x60;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x4;
    *(uint64_t*)0x7fff001fed60 = v9871;

    // 0x141a0865d: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x2;
    *(uint8_t*)0x7fff001fed46 = 0xa;
    *(uint8_t*)0x7fff001fed45 = 0xe6;
    *(uint8_t*)0x7fff001fed44 = 0x3f;
    *(uint8_t*)0x7fff001fed43 = 0xaf;
    *(uint8_t*)0x7fff001fed42 = 0x8b;
    *(uint8_t*)0x7fff001fed41 = 0x24;
    *(uint64_t*)0x7fff001fed40 = v9913;

    // 0x141a08674: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9937;

    // 0x141a086a7: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0xad;
    *(uint8_t*)0x7fff001fedbe = 0xe6;
    *(uint8_t*)0x7fff001fedbd = 0xfe;
    *(uint8_t*)0x7fff001fedbc = 0xef;
    *(uint8_t*)0x7fff001fedbb = 0xa1;
    *(uint8_t*)0x7fff001fedba = 0x46;
    *(uint8_t*)0x7fff001fedb9 = 0xf6;
    *(uint64_t*)0x7fff001fedb8 = v10008;

    // 0x141a086d9: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10079;

    // 0x141a0871f: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10165;

    // 0x141a0884e: mov qword ptr [rbp - 0x108], r13
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10506;

    // 0x141a088c5: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v10579;

    // 0x141a088cc: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t484;
    *(uint8_t*)0x7fff001fee2e = t485;
    *(uint8_t*)0x7fff001fee2d = t486;
    *(uint8_t*)0x7fff001fee2c = t487;
    *(uint8_t*)0x7fff001fee2b = t488;
    *(uint8_t*)0x7fff001fee2a = t489;
    *(uint8_t*)0x7fff001fee29 = t490;
    *(uint64_t*)0x7fff001fee28 = v10689;

    // 0x141a08952: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t491;
    *(uint8_t*)0x7fff001fee16 = t492;
    *(uint8_t*)0x7fff001fee15 = t493;
    *(uint8_t*)0x7fff001fee14 = t494;
    *(uint8_t*)0x7fff001fee13 = t495;
    *(uint8_t*)0x7fff001fee12 = t496;
    *(uint8_t*)0x7fff001fee11 = t497;
    *(uint64_t*)0x7fff001fee10 = v10873;

    // 0x141a0897e: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t498;
    *(uint8_t*)0x7fff001fed4e = t499;
    *(uint8_t*)0x7fff001fed4d = t500;
    *(uint8_t*)0x7fff001fed4c = t501;
    *(uint8_t*)0x7fff001fed4b = t502;
    *(uint8_t*)0x7fff001fed4a = t503;
    *(uint8_t*)0x7fff001fed49 = t504;
    *(uint64_t*)0x7fff001fed48 = v10907;

    // 0x141a089ba: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10781;

    // 0x141a089ff: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t505;
    *(uint8_t*)0x7fff001fedd6 = t506;
    *(uint8_t*)0x7fff001fedd5 = t507;
    *(uint8_t*)0x7fff001fedd4 = t508;
    *(uint8_t*)0x7fff001fedd3 = t509;
    *(uint8_t*)0x7fff001fedd2 = t510;
    *(uint8_t*)0x7fff001fedd1 = t511;
    *(uint64_t*)0x7fff001fedd0 = v11085;

    // 0x141a08a47: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v10862;

    // 0x141a08a5a: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11198;

    // 0x141a08a78: mov qword ptr [rbp - 0x80], rbx
    *(uint8_t*)0x7fff001fedb7 = t512;
    *(uint8_t*)0x7fff001fedb6 = t513;
    *(uint8_t*)0x7fff001fedb5 = t514;
    *(uint8_t*)0x7fff001fedb4 = t515;
    *(uint8_t*)0x7fff001fedb3 = t516;
    *(uint8_t*)0x7fff001fedb2 = t517;
    *(uint8_t*)0x7fff001fedb1 = t518;
    *(uint64_t*)0x7fff001fedb0 = v11243;

    // 0x141a08aa6: cmp edx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08aae: cmp esi, r9d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141a08adb: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08ae4: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08af4: cmp eax, r14d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x141a08afe: test edi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x1ffd0000;

    // 0x141a08b7f: cmp rcx, rdx
    *(bytes<0>*)<sym> = v11611;

    // 0x141a08b82: adc r8d, edi
    *(bytes<0>*)<sym> = t519;

    // 0x141a08c4b: cmp rdi, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08c88: cmp r14, r9
    *(bytes<0>*)<sym> = v11822;

    // 0x141a08ca6: mov qword ptr [r14 + r13], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12042;

    // 0x141a08caa: cmp r8, r9
    *(bytes<0>*)<sym> = v11864;

    // 0x141a08cd2: cmp r10, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141a08ce0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t520;
    *(uint8_t*)0x7fff001fee46 = t521;
    *(uint8_t*)0x7fff001fee45 = t522;
    *(uint8_t*)0x7fff001fee44 = t523;
    *(uint8_t*)0x7fff001fee43 = t524;
    *(uint8_t*)0x7fff001fee42 = t525;
    *(uint8_t*)0x7fff001fee41 = t526;
    *(uint64_t*)0x7fff001fee40 = v12127;

    // 0x141a08ce8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t527;
    *(uint8_t*)0x7fff001fee4e = t528;
    *(uint8_t*)0x7fff001fee4d = t529;
    *(uint8_t*)0x7fff001fee4c = t530;
    *(uint8_t*)0x7fff001fee4b = t531;
    *(uint8_t*)0x7fff001fee4a = t532;
    *(uint8_t*)0x7fff001fee49 = t533;
    *(uint64_t*)0x7fff001fee48 = v12140;

    // 0x141a08cf1: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t534;
    *(uint8_t*)0x7fff001fee76 = t535;
    *(uint8_t*)0x7fff001fee75 = t536;
    *(uint8_t*)0x7fff001fee74 = t537;
    *(uint8_t*)0x7fff001fee73 = t538;
    *(uint8_t*)0x7fff001fee72 = t539;
    *(uint8_t*)0x7fff001fee71 = t540;
    *(uint64_t*)0x7fff001fee70 = v12153;

    // 0x141a08cfa: mov qword ptr [r12 + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = t541;
    *(uint8_t*)0x7fff001fee8e = t542;
    *(uint8_t*)0x7fff001fee8d = t543;
    *(uint8_t*)0x7fff001fee8c = t544;
    *(uint8_t*)0x7fff001fee8b = t545;
    *(uint8_t*)0x7fff001fee8a = t546;
    *(uint8_t*)0x7fff001fee89 = t547;
    *(uint64_t*)0x7fff001fee88 = v12166;

    // 0x141a08cff: mov qword ptr [r12 + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t548;
    *(uint8_t*)0x7fff001fef2e = t549;
    *(uint8_t*)0x7fff001fef2d = t550;
    *(uint8_t*)0x7fff001fef2c = t551;
    *(uint8_t*)0x7fff001fef2b = t552;
    *(uint8_t*)0x7fff001fef2a = t553;
    *(uint8_t*)0x7fff001fef29 = t554;
    *(uint64_t*)0x7fff001fef28 = v11752;

    // 0x141a08d46: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12276;

    // 0x141a08d75: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t555;
    *(uint8_t*)0x7fff001fef46 = t556;
    *(uint8_t*)0x7fff001fef45 = t557;
    *(uint8_t*)0x7fff001fef44 = t558;
    *(uint8_t*)0x7fff001fef43 = t559;
    *(uint8_t*)0x7fff001fef42 = t560;
    *(uint8_t*)0x7fff001fef41 = t561;
    *(uint64_t*)0x7fff001fef40 = v12313;

    // 0x141a08da0: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t562;
    *(uint8_t*)0x7fff001fef66 = t563;
    *(uint8_t*)0x7fff001fef65 = t564;
    *(uint8_t*)0x7fff001fef64 = t565;
    *(uint8_t*)0x7fff001fef63 = t566;
    *(uint8_t*)0x7fff001fef62 = t567;
    *(uint8_t*)0x7fff001fef61 = t568;
    *(uint64_t*)0x7fff001fef60 = v12344;

    // 0x141a08dc5: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t569;
    *(uint8_t*)0x7fff001fef96 = t570;
    *(uint8_t*)0x7fff001fef95 = t571;
    *(uint8_t*)0x7fff001fef94 = t572;
    *(uint8_t*)0x7fff001fef93 = t573;
    *(uint8_t*)0x7fff001fef92 = t574;
    *(uint8_t*)0x7fff001fef91 = t575;
    *(uint64_t*)0x7fff001fef90 = v12376;

    // 0x141a08ea6: mov qword ptr [r12 + 0x158], r9
    *(uint8_t*)0x7fff001fef9f = t576;
    *(uint8_t*)0x7fff001fef9e = t577;
    *(uint8_t*)0x7fff001fef9d = t578;
    *(uint8_t*)0x7fff001fef9c = t579;
    *(uint8_t*)0x7fff001fef9b = t580;
    *(uint8_t*)0x7fff001fef9a = t581;
    *(uint8_t*)0x7fff001fef99 = t582;
    *(uint64_t*)0x7fff001fef98 = v12599;

    // 0x141a08f14: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12737;

    // 0x141a08f66: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12818;

    // 0x141a08f7b: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12839;

    // 0x14047e3e0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xe3;
    *(uint64_t*)0x7fff001fee38 = 0x14047e3e5;

    // 0x14047e3ed: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xe3;
    *(uint64_t*)0x7fff001feff8 = 0x14047e3f1;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t583;
    *(uint8_t*)0x7fff001feff6 = t584;
    *(uint8_t*)0x7fff001feff5 = t585;
    *(uint8_t*)0x7fff001feff4 = t586;
    *(uint8_t*)0x7fff001feff3 = t587;
    *(uint8_t*)0x7fff001feff2 = t588;
    *(uint8_t*)0x7fff001feff1 = t589;
    *(uint64_t*)0x7fff001feff0 = v13070;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t590;
    *(uint8_t*)0x7fff001fefee = t591;
    *(uint8_t*)0x7fff001fefed = t592;
    *(uint8_t*)0x7fff001fefec = t593;
    *(uint8_t*)0x7fff001fefeb = t594;
    *(uint8_t*)0x7fff001fefea = t595;
    *(uint8_t*)0x7fff001fefe9 = t596;
    *(uint64_t*)0x7fff001fefe8 = v13078;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t597;
    *(uint8_t*)0x7fff001fefe6 = t598;
    *(uint8_t*)0x7fff001fefe5 = t599;
    *(uint8_t*)0x7fff001fefe3 = t600;
    *(uint8_t*)0x7fff001fefe2 = t601;
    *(uint8_t*)0x7fff001fefe1 = t602;
    *(uint64_t*)0x7fff001fefe0 = v13110;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t603;
    *(uint8_t*)0x7fff001fefde = t604;
    *(uint8_t*)0x7fff001fefdd = t605;
    *(uint8_t*)0x7fff001fefdc = t606;
    *(uint8_t*)0x7fff001fefdb = t607;
    *(uint8_t*)0x7fff001fefda = t608;
    *(uint8_t*)0x7fff001fefd9 = t609;
    *(uint64_t*)0x7fff001fefd8 = v13108;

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
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t614;
    *(uint8_t*)0x0 = t614;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t615;
    *(uint8_t*)0x0 = t615;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t616;
    *(uint8_t*)0x0 = t616;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t617;
    *(uint8_t*)0x0 = t617;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t618;
    *(uint8_t*)0x0 = t618;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t619;
    *(uint8_t*)0x0 = t619;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t620;
    *(uint8_t*)0x0 = t620;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t621;
    *(uint8_t*)0x0 = t621;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t622;
    *(uint8_t*)0x0 = t622;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t623;
    *(uint8_t*)0x0 = t623;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t624;
    *(uint8_t*)0x0 = t624;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t625;
    *(uint8_t*)0x0 = t625;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t626;
    *(uint8_t*)0x0 = t626;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t627;
    *(uint8_t*)0x0 = t627;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t628;
    *(uint8_t*)0x0 = t628;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t629;
    *(uint8_t*)0x0 = t629;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t630;
    *(uint8_t*)0x0 = t630;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t631;
    *(uint8_t*)0x0 = t631;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t632;
    *(uint8_t*)0x0 = t632;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t633;
    *(uint8_t*)0x0 = t633;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t634;
    *(uint8_t*)0x0 = t634;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t635;
    *(uint8_t*)0x0 = t635;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t636;
    *(uint8_t*)0x0 = t636;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t637;
    *(uint8_t*)0x0 = t637;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t638;
    *(uint8_t*)0x0 = t638;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t639;
    *(uint8_t*)0x0 = t639;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t640;
    *(uint8_t*)0x0 = t640;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t641;
    *(uint8_t*)0x0 = t641;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t642;
    *(uint8_t*)0x0 = t642;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t643;
    *(uint8_t*)0x0 = t643;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t644;
    *(uint8_t*)0x0 = t644;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t645;
    *(uint8_t*)0x0 = t645;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t646;
    *(uint8_t*)0x0 = t646;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t647;
    *(uint8_t*)0x0 = t647;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t648;
    *(uint8_t*)0x0 = t648;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t649;
    *(uint8_t*)0x0 = t649;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t650;
    *(uint8_t*)0x0 = t650;
```
