# Devirtualized pseudocode — chain driver_14047c37c

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047c37c` |
| seed | `0x584360fe27389104` |
| insns_emulated | `4000` |
| expected_insns | `1376` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd259cc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1325 |
| raw mem_writes | 6519 |
| stmts after lifting | 2874 |
| constant-only writes before fold | 1655 |
| constant-only writes after fold  | 1655 |
| byte-stores coalesced | 150 |
| stmts killed by DCE | 981 |
| CSE duplicate RHS avoided | 56 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd259ce
```

## CSE common sub-expressions

```
    t1 = (v3393 - v3384)
    t2 = (v3391 - v4166)
    t3 = (v5507 ^ v5505)
    t4 = (v5509 * v5505)
    t5 = (v5520 >> 0x3c)
    t6 = (v5529 >> 0x20)
    t7 = (v5531 >> (zext<64>(extract<7:0>(v5522)) & 0x3f))
    t8 = (v5547 ^ v5545)
    t9 = (v5549 * v5545)
   t10 = (v5560 >> 0x3c)
   t11 = (v5569 >> 0x20)
   t12 = (v5571 >> (zext<64>(extract<7:0>(v5562)) & 0x3f))
   t13 = (v5538 ^ v5516)
   t14 = (v5585 * v5505)
   t15 = (v5578 ^ v5556)
   t16 = (v5596 * v5545)
   t17 = (v5609 ^ v5607)
   t18 = (v5611 * v5607)
   t19 = (v5622 >> 0x3c)
   t20 = (v5631 >> 0x20)
   t21 = (v5633 >> (zext<64>(extract<7:0>(v5624)) & 0x3f))
   t22 = (v5640 ^ v5618)
   t23 = (v5647 * v5607)
   t24 = (v5654 ^ v5592)
   t25 = (v5667 ^ v5665)
   t26 = (v5669 * v5665)
   t27 = (v5680 >> 0x3c)
   t28 = (v5689 >> 0x20)
   t29 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
   t30 = (v5705 ^ v5658)
   t31 = (v5698 ^ v5676)
   t32 = (v5714 * v5665)
   t33 = (v5721 ^ v5592)
   t34 = (v5732 ^ v5725)
   t35 = (v5603 ^ v5592)
   t36 = (v5759 + v5741)
   t37 = (v5734 | v5707)
   t38 = concat(0x0, ((v5781 == 1) ? 0x1 : 0x0))
   t39 = (v5787 ^ v5785)
   t40 = (v5789 * v5785)
   t41 = (v5800 >> 0x3c)
   t42 = (v5809 >> 0x20)
   t43 = (v5811 >> (zext<64>(extract<7:0>(v5802)) & 0x3f))
   t44 = (v5818 ^ v5796)
   t45 = (v6028 * v5785)
   t46 = (v6035 ^ v5592)
   t47 = concat(0x0, ((v6061 == 1) ? 0x1 : 0x0))
   t48 = zext<?>(v6141)
   t49 = (v5761 * v6142)
   t50 = (v6370 - v6329)
   t51 = (v6380 + v6329)
   t52 = (v6602 - v6594)
   t53 = (v6612 + v6604)
   t54 = (v6858 - v6674)
   t55 = (v7096 - v6868)
   t56 = (v7098 - v6887)
   t57 = (v7129 ^ v7127)
   t58 = (v7131 * v7127)
   t59 = (v7142 >> 0x3c)
   t60 = (v7151 >> 0x20)
   t61 = (v7153 >> (zext<64>(extract<7:0>(v7144)) & 0x3f))
   t62 = (v7167 + v7117)
   t63 = (v7160 ^ v7138)
   t64 = (v7177 * v7127)
   t65 = (v7190 ^ v7188)
   t66 = (v7194 * v7188)
   t67 = (v7205 >> 0x3c)
   t68 = (v7214 >> 0x20)
   t69 = (v7216 >> (zext<64>(extract<7:0>(v7207)) & 0x3f))
   t70 = (v7223 ^ v7201)
   t71 = (v7230 * v7188)
   t72 = (v7184 ^ v7237)
   t73 = (v7248 ^ v7241)
   t74 = (v5503 ^ v7257)
   t75 = (v7259 * v7257)
   t76 = (v7270 >> 0x3c)
   t77 = (v7279 >> 0x20)
   t78 = (v7281 >> (zext<64>(extract<7:0>(v7272)) & 0x3f))
   t79 = (v7288 ^ v7266)
   t80 = (v7295 * v7257)
   t81 = (v7302 ^ v7237)
   t82 = (v7315 ^ v7313)
   t83 = (v7330 * v7313)
   t84 = (v7341 >> 0x3c)
   t85 = (v7350 >> 0x20)
   t86 = (v7352 >> (zext<64>(extract<7:0>(v7343)) & 0x3f))
   t87 = (v7366 ^ v7306)
   t88 = (v7368 | v7250)
   t89 = (v7359 ^ v7337)
   t90 = (v7382 * v7313)
   t91 = (v7389 ^ v7237)
   t92 = (v7400 ^ v7393)
   t93 = (v7424 + v6868)
   t94 = (v7434 - v7426)
   t95 = (v7402 | v7375)
   t96 = concat(0x0, ((v7473 == 1) ? 0x1 : 0x0))
   t97 = (v7536 ^ v7534)
   t98 = (v7538 * v7534)
   t99 = (v7549 >> 0x3c)
  t100 = (v7558 >> 0x20)
  t101 = (v7560 >> (zext<64>(extract<7:0>(v7551)) & 0x3f))
  t102 = zext<?>(v7591)
  t103 = (v7567 ^ v7545)
  t104 = (v7599 * v7534)
  t105 = (v7606 ^ v7237)
  t106 = (v7610 - v6868)
  t107 = (v7628 - v7125)
  t108 = (v7644 - v7457)
  t109 = (v7660 + v7652)
  t110 = (v7426 + v5827)
  t111 = (v7670 + v7457)
  t112 = (v7662 * v7592)
  t113 = (v7678 + v7686)
  t114 = -(v7783)
  t115 = (v7728 - v7783)
  t116 = (v7821 + v7839)
  t117 = (v7831 - v7839)
  t118 = (v7851 * v7592)
  t119 = (v7859 + v7843)
  t120 = (v7882 - v7884)
  t121 = (0xba442 + (v7959 + v7690))
  t122 = concat(extract<63:8>(v7863), 0x1)
  t123 = (v8064 * v7880)
  t124 = (v8066 - v7884)
  t125 = (v8070 - v8060)
  t126 = (v8078 * v7592)
  t127 = (v8099 + v8060)
  t128 = (v8103 + v7884)
  t129 = (v8151 | v8051)
  t130 = (v8143 * v8162)
  t131 = (v8228 + v8226)
  t132 = (v8230 + v8222)
  t133 = (v8281 - v8297)
  t134 = (v8301 * v8169)
  t135 = (v8354 * v8186)
  t136 = (v8398 - v8389)
  t137 = (v8419 & v8410)
  t138 = (v8428 >> 0x24)
  t139 = zext<?>(v8448)
  t140 = zext<?>(v8464)
  t141 = (v8410 & v8400)
  t142 = zext<?>(v8488)
  t143 = (v8489 << 0x24)
  t144 = (v8497 | v8473)
  t145 = (v8511 - v8504)
  t146 = (v8521 + v8504)
  t147 = (v8396 & v8537)
  t148 = (v8228 >> 0x27)
  t149 = zext<?>(v8569)
  t150 = zext<?>(v8585)
  t151 = (v8400 & v8537)
  t152 = zext<?>(v8609)
  t153 = (v8610 << 0x27)
  t154 = (v8618 | v8594)
  t155 = (v8632 * v8625)
  t156 = (v8625 - v8533)
  t157 = (v8634 - v8533)
  t158 = (v8533 + v8648)
  t159 = (v8652 - v8648)
  t160 = (v8668 * v8676)
  t161 = (v8678 + v8660)
  t162 = (v8909 * v8676)
  t163 = (v8917 + v8901)
  t164 = (v8940 * v8942)
  t165 = (v8969 - v8965)
  t166 = (v8977 * v8676)
  t167 = (v8985 + v8965)
  t168 = (v9045 * v9047)
  t169 = (v9047 - v9053)
  t170 = (v9049 - v9103)
  t171 = (v9143 + v9151)
  t172 = -(v9155)
  t173 = (v9163 * v9171)
  t174 = (v9177 | v8865)
  t175 = (v9184 * v9037)
  t176 = (v9199 + v9193)
  t177 = (v9265 * v9273)
  t178 = (v9302 * v9273)
  t179 = (v9127 + v9151)
  t180 = (v9173 + v9333)
  t181 = (v9360 - v9362)
  t182 = (v9362 + v9376)
  t183 = (v9378 + v9372)
  t184 = (v9394 - v9386)
  t185 = -(v9408)
  t186 = (v9424 + v9416)
  t187 = -(v9438)
  t188 = (v9440 - v9434)
  t189 = (v9456 + v9448)
  t190 = (v9434 + v9408)
  t191 = (v9474 + v9466)
  t192 = (v9458 * v9236)
  t193 = (v9476 + v9484)
  t194 = (v9530 + v9376)
  t195 = (v9532 - v9526)
  t196 = (v9550 + v9548)
  t197 = (v9552 * v9236)
  t198 = (v9562 + v9570)
  t199 = (v9699 * v9701)
  t200 = (v9707 * v9701)
  t201 = (v9713 + v9709)
  t202 = (v9709 - v9723)
  t203 = (v9735 + v9727)
  t204 = (v9759 + v9749)
  t205 = (v9749 - v9769)
  t206 = (v9781 + v9773)
  t207 = (v9773 - v9791)
  t208 = (v9803 + v9795)
  t209 = (v9805 * v9236)
  t210 = (v9703 + v9593)
  t211 = (v9817 + v9723)
  t212 = (v9833 + v9769)
  t213 = (v9841 + v9791)
  t214 = (v9849 + v9813)
  t215 = (v9865 + v9857)
  t216 = (v9867 + v7961)
  t217 = (v10049 * v10047)
  t218 = (v10055 >> 0x20)
  t219 = (v10064 >> 0x3c)
  t220 = (v10057 >> (zext<64>(extract<7:0>(v10066)) & 0x3f))
  t221 = (v10073 ^ v10051)
  t222 = (v10082 * v10047)
  t223 = (v10089 ^ v10043)
  t224 = (v10045 << 0x30)
  t225 = (v10100 | v9939)
  t226 = (v10114 * v10093)
  t227 = -(v10116)
  t228 = (v10132 * v10093)
  t229 = (v10138 ^ v10043)
  t230 = (v10140 ^ v10134)
  t231 = (v10154 * v10093)
  t232 = (v10160 - v10156)
  t233 = extract<63:56>(v2048)
  t234 = extract<55:48>(v2048)
  t235 = extract<47:40>(v2048)
  t236 = extract<39:32>(v2048)
  t237 = extract<31:24>(v2048)
  t238 = extract<23:16>(v2048)
  t239 = extract<15:8>(v2048)
  t240 = extract<63:56>(v2050)
  t241 = extract<55:48>(v2050)
  t242 = extract<47:40>(v2050)
  t243 = extract<39:32>(v2050)
  t244 = extract<31:24>(v2050)
  t245 = extract<23:16>(v2050)
  t246 = extract<15:8>(v2050)
  t247 = extract<63:56>(v2054)
  t248 = extract<55:48>(v2054)
  t249 = extract<47:40>(v2054)
  t250 = extract<39:32>(v2054)
  t251 = extract<31:24>(v2054)
  t252 = extract<23:16>(v2054)
  t253 = extract<15:8>(v2054)
  t254 = extract<63:56>(v2058)
  t255 = extract<55:48>(v2058)
  t256 = extract<47:40>(v2058)
  t257 = extract<39:32>(v2058)
  t258 = extract<31:24>(v2058)
  t259 = extract<23:16>(v2058)
  t260 = extract<15:8>(v2058)
  t261 = extract<63:56>(v2056)
  t262 = extract<55:48>(v2056)
  t263 = extract<47:40>(v2056)
  t264 = extract<39:32>(v2056)
  t265 = extract<31:24>(v2056)
  t266 = extract<23:16>(v2056)
  t267 = extract<15:8>(v2056)
  t268 = extract<63:56>(v2051)
  t269 = extract<55:48>(v2051)
  t270 = extract<47:40>(v2051)
  t271 = extract<39:32>(v2051)
  t272 = extract<31:24>(v2051)
  t273 = extract<23:16>(v2051)
  t274 = extract<15:8>(v2051)
  t275 = extract<63:56>(v2053)
  t276 = extract<55:48>(v2053)
  t277 = extract<47:40>(v2053)
  t278 = extract<39:32>(v2053)
  t279 = extract<31:24>(v2053)
  t280 = extract<23:16>(v2053)
  t281 = extract<15:8>(v2053)
  t282 = extract<63:56>(v2055)
  t283 = extract<55:48>(v2055)
  t284 = extract<47:40>(v2055)
  t285 = extract<39:32>(v2055)
  t286 = extract<31:24>(v2055)
  t287 = extract<23:16>(v2055)
  t288 = extract<15:8>(v2055)
  t289 = extract<63:56>(v2057)
  t290 = extract<55:48>(v2057)
  t291 = extract<47:40>(v2057)
  t292 = extract<39:32>(v2057)
  t293 = extract<31:24>(v2057)
  t294 = extract<23:16>(v2057)
  t295 = extract<15:8>(v2057)
  t296 = extract<63:56>(v2403)
  t297 = extract<55:48>(v2403)
  t298 = extract<47:40>(v2403)
  t299 = extract<39:32>(v2403)
  t300 = extract<31:24>(v2403)
  t301 = extract<23:16>(v2403)
  t302 = extract<15:8>(v2403)
  t303 = extract<63:56>(v2059)
  t304 = extract<55:48>(v2059)
  t305 = extract<47:40>(v2059)
  t306 = extract<39:32>(v2059)
  t307 = extract<31:24>(v2059)
  t308 = extract<23:16>(v2059)
  t309 = extract<15:8>(v2059)
  t310 = extract<63:56>(v2049)
  t311 = extract<55:48>(v2049)
  t312 = extract<47:40>(v2049)
  t313 = extract<39:32>(v2049)
  t314 = extract<31:24>(v2049)
  t315 = extract<23:16>(v2049)
  t316 = extract<15:8>(v2049)
  t317 = extract<63:56>(v5741)
  t318 = extract<55:48>(v5741)
  t319 = extract<47:40>(v5741)
  t320 = extract<39:32>(v5741)
  t321 = extract<31:24>(v5741)
  t322 = extract<23:16>(v5741)
  t323 = extract<15:8>(v5741)
  t324 = extract<63:56>(v5840)
  t325 = extract<55:48>(v5840)
  t326 = extract<47:40>(v5840)
  t327 = extract<39:32>(v5840)
  t328 = extract<31:24>(v5840)
  t329 = extract<23:16>(v5840)
  t330 = extract<15:8>(v5840)
  t331 = extract<63:56>(v5853)
  t332 = extract<55:48>(v5853)
  t333 = extract<47:40>(v5853)
  t334 = extract<39:32>(v5853)
  t335 = extract<31:24>(v5853)
  t336 = extract<23:16>(v5853)
  t337 = extract<15:8>(v5853)
  t338 = extract<63:56>(v5879)
  t339 = extract<55:48>(v5879)
  t340 = extract<47:40>(v5879)
  t341 = extract<39:32>(v5879)
  t342 = extract<31:24>(v5879)
  t343 = extract<23:16>(v5879)
  t344 = extract<15:8>(v5879)
  t345 = extract<63:56>(v5892)
  t346 = extract<55:48>(v5892)
  t347 = extract<47:40>(v5892)
  t348 = extract<39:32>(v5892)
  t349 = extract<31:24>(v5892)
  t350 = extract<23:16>(v5892)
  t351 = extract<15:8>(v5892)
  t352 = extract<63:56>(v5905)
  t353 = extract<55:48>(v5905)
  t354 = extract<47:40>(v5905)
  t355 = extract<39:32>(v5905)
  t356 = extract<31:24>(v5905)
  t357 = extract<23:16>(v5905)
  t358 = extract<15:8>(v5905)
  t359 = extract<63:56>(v5944)
  t360 = extract<55:48>(v5944)
  t361 = extract<47:40>(v5944)
  t362 = extract<39:32>(v5944)
  t363 = extract<31:24>(v5944)
  t364 = extract<23:16>(v5944)
  t365 = extract<15:8>(v5944)
  t366 = extract<63:56>(v5957)
  t367 = extract<55:48>(v5957)
  t368 = extract<47:40>(v5957)
  t369 = extract<39:32>(v5957)
  t370 = extract<31:24>(v5957)
  t371 = extract<23:16>(v5957)
  t372 = extract<15:8>(v5957)
  t373 = extract<63:56>(v5970)
  t374 = extract<55:48>(v5970)
  t375 = extract<47:40>(v5970)
  t376 = extract<39:32>(v5970)
  t377 = extract<31:24>(v5970)
  t378 = extract<23:16>(v5970)
  t379 = extract<15:8>(v5970)
  t380 = (v6039 - v6046)
  t381 = (extract<31:0>(v6097) & extract<31:0>(v5783))
  t382 = extract<63:56>(v6142)
  t383 = extract<55:48>(v6142)
  t384 = extract<47:40>(v6142)
  t385 = extract<39:32>(v6142)
  t386 = extract<31:24>(v6141)
  t387 = extract<23:16>(v6141)
  t388 = extract<15:8>(v6141)
  t389 = extract<63:56>(v6868)
  t390 = extract<55:48>(v6868)
  t391 = extract<47:40>(v6868)
  t392 = extract<39:32>(v6868)
  t393 = extract<31:24>(v6868)
  t394 = extract<23:16>(v6868)
  t395 = extract<15:8>(v6868)
  t396 = extract<63:56>(v7192)
  t397 = extract<55:48>(v7192)
  t398 = extract<47:40>(v7192)
  t399 = extract<39:32>(v7192)
  t400 = extract<31:24>(v7192)
  t401 = extract<23:16>(v7192)
  t402 = extract<15:8>(v7192)
  t403 = (extract<31:0>(v7532) & 0x1)
  t404 = extract<63:56>(v7610)
  t405 = extract<55:48>(v7610)
  t406 = extract<47:40>(v7610)
  t407 = extract<39:32>(v7610)
  t408 = extract<31:24>(v7610)
  t409 = extract<23:16>(v7610)
  t410 = extract<15:8>(v7610)
  t411 = extract<63:56>(v7961)
  t412 = extract<55:48>(v7961)
  t413 = extract<47:40>(v7961)
  t414 = extract<39:32>(v7961)
  t415 = extract<31:24>(v7961)
  t416 = extract<23:16>(v7961)
  t417 = extract<15:8>(v7961)
  t418 = extract<63:56>(v7863)
  t419 = extract<55:48>(v7863)
  t420 = extract<47:40>(v7863)
  t421 = extract<39:32>(v7863)
  t422 = extract<31:24>(v7863)
  t423 = extract<23:16>(v7863)
  t424 = extract<15:8>(v7863)
  t425 = extract<63:56>(v7592)
  t426 = extract<55:48>(v7592)
  t427 = extract<47:40>(v7592)
  t428 = extract<39:32>(v7592)
  t429 = extract<31:24>(v7591)
  t430 = extract<23:16>(v7591)
  t431 = extract<15:8>(v7591)
  t432 = extract<63:56>(v8111)
  t433 = extract<55:48>(v8111)
  t434 = extract<47:40>(v8111)
  t435 = extract<39:32>(v8111)
  t436 = extract<31:24>(v8111)
  t437 = extract<23:16>(v8111)
  t438 = extract<15:8>(v8111)
  t439 = extract<63:56>(v8153)
  t440 = extract<55:48>(v8153)
  t441 = extract<47:40>(v8153)
  t442 = extract<39:32>(v8153)
  t443 = extract<31:24>(v8153)
  t444 = extract<23:16>(v8153)
  t445 = extract<15:8>(v8153)
  t446 = extract<63:56>(v8162)
  t447 = extract<55:48>(v8162)
  t448 = extract<47:40>(v8162)
  t449 = extract<39:32>(v8162)
  t450 = extract<31:24>(v8162)
  t451 = extract<23:16>(v8162)
  t452 = extract<15:8>(v8162)
  t453 = extract<63:56>(v8199)
  t454 = extract<55:48>(v8199)
  t455 = extract<47:40>(v8199)
  t456 = extract<39:32>(v8199)
  t457 = extract<31:24>(v8199)
  t458 = extract<23:16>(v8199)
  t459 = extract<15:8>(v8199)
  t460 = extract<63:56>(v8331)
  t461 = extract<55:48>(v8331)
  t462 = extract<47:40>(v8331)
  t463 = extract<39:32>(v8331)
  t464 = extract<31:24>(v8331)
  t465 = extract<23:16>(v8331)
  t466 = extract<15:8>(v8331)
  t467 = extract<63:56>(v8366)
  t468 = extract<55:48>(v8366)
  t469 = extract<47:40>(v8366)
  t470 = extract<39:32>(v8366)
  t471 = extract<31:24>(v8366)
  t472 = extract<23:16>(v8366)
  t473 = extract<15:8>(v8366)
  t474 = extract<31:0>(v8430)
  t475 = (extract<31:0>(v8430) + zext<?>(v8458))
  t476 = (v8421 - v8473)
  t477 = (v8464 - (v8448 + zext<?>(v8482)))
  t478 = extract<31:0>(v8553)
  t479 = (extract<31:0>(v8553) + zext<?>(v8579))
  t480 = (v8546 - v8594)
  t481 = (v8585 - (v8569 + zext<?>(v8603)))
  t482 = extract<63:56>(v8682)
  t483 = extract<55:48>(v8682)
  t484 = extract<47:40>(v8682)
  t485 = extract<39:32>(v8682)
  t486 = extract<31:24>(v8682)
  t487 = extract<23:16>(v8682)
  t488 = extract<15:8>(v8682)
  t489 = extract<63:56>(v8921)
  t490 = extract<55:48>(v8921)
  t491 = extract<47:40>(v8921)
  t492 = extract<39:32>(v8921)
  t493 = extract<31:24>(v8921)
  t494 = extract<23:16>(v8921)
  t495 = extract<15:8>(v8921)
  t496 = extract<63:56>(v8997)
  t497 = extract<55:48>(v8997)
  t498 = extract<47:40>(v8997)
  t499 = extract<39:32>(v8997)
  t500 = extract<31:24>(v8997)
  t501 = extract<23:16>(v8997)
  t502 = extract<15:8>(v8997)
  t503 = extract<63:56>(v9207)
  t504 = extract<55:48>(v9207)
  t505 = extract<47:40>(v9207)
  t506 = extract<39:32>(v9207)
  t507 = extract<31:24>(v9207)
  t508 = extract<23:16>(v9207)
  t509 = extract<15:8>(v9207)
  t510 = extract<63:56>(v9279)
  t511 = extract<55:48>(v9279)
  t512 = extract<47:40>(v9279)
  t513 = extract<39:32>(v9279)
  t514 = extract<31:24>(v9279)
  t515 = extract<23:16>(v9279)
  t516 = extract<15:8>(v9279)
  t517 = extract<63:56>(v9314)
  t518 = extract<55:48>(v9314)
  t519 = extract<47:40>(v9314)
  t520 = extract<39:32>(v9314)
  t521 = extract<31:24>(v9314)
  t522 = extract<23:16>(v9314)
  t523 = extract<15:8>(v9314)
  t524 = extract<63:56>(v9341)
  t525 = extract<55:48>(v9341)
  t526 = extract<47:40>(v9341)
  t527 = extract<39:32>(v9341)
  t528 = extract<31:24>(v9341)
  t529 = extract<23:16>(v9341)
  t530 = extract<15:8>(v9341)
  t531 = extract<63:56>(v9488)
  t532 = extract<55:48>(v9488)
  t533 = extract<47:40>(v9488)
  t534 = extract<39:32>(v9488)
  t535 = extract<31:24>(v9488)
  t536 = extract<23:16>(v9488)
  t537 = extract<15:8>(v9488)
  t538 = extract<63:56>(v9574)
  t539 = extract<55:48>(v9574)
  t540 = extract<47:40>(v9574)
  t541 = extract<39:32>(v9574)
  t542 = extract<31:24>(v9574)
  t543 = extract<23:16>(v9574)
  t544 = extract<15:8>(v9574)
  t545 = extract<63:56>(v9921)
  t546 = extract<55:48>(v9921)
  t547 = extract<47:40>(v9921)
  t548 = extract<39:32>(v9921)
  t549 = extract<31:24>(v9921)
  t550 = extract<23:16>(v9921)
  t551 = extract<15:8>(v9921)
  t552 = extract<63:56>(v9929)
  t553 = extract<55:48>(v9929)
  t554 = extract<47:40>(v9929)
  t555 = extract<39:32>(v9929)
  t556 = extract<31:24>(v9929)
  t557 = extract<23:16>(v9929)
  t558 = extract<15:8>(v9929)
  t559 = extract<63:56>(v9961)
  t560 = extract<55:48>(v9961)
  t561 = extract<47:40>(v9961)
  t562 = extract<39:32>(v9961)
  t563 = extract<31:24>(v9961)
  t564 = extract<23:16>(v9961)
  t565 = extract<15:8>(v9961)
  t566 = extract<63:56>(v9959)
  t567 = extract<55:48>(v9959)
  t568 = extract<47:40>(v9959)
  t569 = extract<39:32>(v9959)
  t570 = extract<31:24>(v9959)
  t571 = extract<23:16>(v9959)
  t572 = extract<15:8>(v9959)
  t573 = extract<7:0>(v10107)
  t574 = (0x2 * extract<7:0>(v10107))
  t575 = (0x3 * extract<7:0>(v10107))
  t576 = (0x4 * extract<7:0>(v10107))
  t577 = (0x5 * extract<7:0>(v10107))
  t578 = (0x6 * extract<7:0>(v10107))
  t579 = (0x7 * extract<7:0>(v10107))
  t580 = (0x8 * extract<7:0>(v10107))
  t581 = (0x9 * extract<7:0>(v10107))
  t582 = (0xa * extract<7:0>(v10107))
  t583 = (0xb * extract<7:0>(v10107))
  t584 = (0xc * extract<7:0>(v10107))
  t585 = (0xd * extract<7:0>(v10107))
  t586 = (0xe * extract<7:0>(v10107))
  t587 = (0xf * extract<7:0>(v10107))
  t588 = (0x10 * extract<7:0>(v10107))
  t589 = (0x11 * extract<7:0>(v10107))
  t590 = (0x12 * extract<7:0>(v10107))
  t591 = (0x13 * extract<7:0>(v10107))
  t592 = (0x14 * extract<7:0>(v10107))
  t593 = (0x15 * extract<7:0>(v10107))
  t594 = (0x16 * extract<7:0>(v10107))
  t595 = (0x17 * extract<7:0>(v10107))
  t596 = (0x18 * extract<7:0>(v10107))
  t597 = (0x19 * extract<7:0>(v10107))
  t598 = (0x1a * extract<7:0>(v10107))
  t599 = (0x1b * extract<7:0>(v10107))
  t600 = (0x1c * extract<7:0>(v10107))
  t601 = (0x1d * extract<7:0>(v10107))
  t602 = (0x1e * extract<7:0>(v10107))
  t603 = (0x1f * extract<7:0>(v10107))
  t604 = (0x20 * extract<7:0>(v10107))
  t605 = (0x21 * extract<7:0>(v10107))
  t606 = (0x22 * extract<7:0>(v10107))
  t607 = (0x23 * extract<7:0>(v10107))
  t608 = (0x24 * extract<7:0>(v10107))
  t609 = (0x25 * extract<7:0>(v10107))
  t610 = (0x26 * extract<7:0>(v10107))
  t611 = (0x27 * extract<7:0>(v10107))
  t612 = (0x28 * extract<7:0>(v10107))
  t613 = (0x29 * extract<7:0>(v10107))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140fd6a7d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140b89154: mov rbp, rsp
    rbp = v2809;

    // 0x140b8915e: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x140b89166: mov r9, qword ptr [r12 + 0x1b0]
    r9 = v2770;

    // 0x140b891c8: imul r8, rsi
    r8 = v2930;

    // 0x140b89213: imul rax, rdx
    rax = v3013;

    // 0x140b89229: mov rsi, rdx
    rsi = v3042;

    // 0x140b89250: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x140b89258: imul rdx, rsi
    rdx = v3084;

    // 0x140b89269: mov rsi, rdi
    rsi = v3092;

    // 0x140b8927a: mov rax, rsi
    rax = v3135;

    // 0x140b89280: mov rcx, rax
    rcx = v3146;

    // 0x140b89298: mov r13, rdi
    r13 = v3092;

    // 0x140b892b0: add rax, rcx
    rax = v3151;

    // 0x140b892bf: mov rdi, rax
    rdi = v3206;

    // 0x140b892c5: add rdi, rdi
    rdi = v3226;

    // 0x140b892c8: lea rcx, [rax + rsi]
    rcx = v3222;

    // 0x140b892cc: mov rbx, rcx
    rbx = v3241;

    // 0x140b892cf: sub rcx, rdi
    rcx = v3241;

    // 0x140b892d5: mov r10, rax
    r10 = v3206;

    // 0x140b892ff: mov r11, rcx
    r11 = v3245;

    // 0x140b8932d: mov rdx, r10
    rdx = v3367;

    // 0x140b89337: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x140b8933f: mov rsi, r8
    rsi = v3391;

    // 0x140b89342: sub rsi, rdx
    rsi = t1;

    // 0x140b89345: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x140b89379: mov rbx, rdi
    rbx = v3465;

    // 0x140b89383: mov rcx, rbx
    rcx = v3483;

    // 0x140b8938a: mov r11, rbx
    r11 = v3483;

    // 0x140b893a5: mov r14, rdi
    r14 = v3465;

    // 0x140b893af: mov rcx, r14
    rcx = v3534;

    // 0x140b893b6: mov r10, r14
    r10 = v3534;

    // 0x140b893d4: mov r14, rdi
    r14 = v3465;

    // 0x140b893de: mov rcx, r14
    rcx = v3592;

    // 0x140b893e5: mov r15, r14
    r15 = v3592;

    // 0x140b8942c: mov rcx, rdi
    rcx = v3682;

    // 0x140b89433: mov r14, rdi
    r14 = v3682;

    // 0x140b89462: add rax, rdx
    rax = v3384;

    // 0x140b8948e: mov rax, r13
    rax = v3174;

    // 0x140b89491: mov rsi, r13
    rsi = v3174;

    // 0x140b894ac: mov r14, rdi
    r14 = v3838;

    // 0x140b894ba: add r14, rbx
    r14 = v3851;

    // 0x140b894cb: mov rcx, r12
    rcx = v3874;

    // 0x140b894d2: add rcx, r14
    rcx = v3855;

    // 0x140b894ef: mov r15, rcx
    r15 = v3887;

    // 0x140b894f5: add r15, r15
    r15 = v3915;

    // 0x140b894f8: add rcx, r10
    rcx = v3911;

    // 0x140b894fb: mov r11, rcx
    r11 = v3930;

    // 0x140b894fe: sub rcx, r15
    rcx = v3930;

    // 0x140b89524: imul rdx, qword ptr [rbp - 0x10]
    rdx = v3792;

    // 0x140b89536: mov rdi, rsi
    rdi = v3904;

    // 0x140b8956c: mov r10, rcx
    r10 = v3940;

    // 0x140b89580: mov rax, rdi
    rax = v4149;

    // 0x140b895a4: sub r8, rax
    r8 = t2;

    // 0x140b895ae: mov r12, qword ptr [rbp - 0xb0]
    r12 = v3403;

    // 0x140b895b9: mov r10, rsi
    r10 = v4213;

    // 0x140b895df: mov r11, rsi
    r11 = v4271;

    // 0x140b895e9: mov rcx, r11
    rcx = v4289;

    // 0x140b895f0: mov r10, r11
    r10 = v4289;

    // 0x140b8960b: mov rbx, rsi
    rbx = v4271;

    // 0x140b89615: mov rcx, rbx
    rcx = v4340;

    // 0x140b8961c: mov rdi, rbx
    rdi = v4340;

    // 0x140b8963a: mov rbx, rsi
    rbx = v4271;

    // 0x140b89644: mov rcx, rbx
    rcx = v4398;

    // 0x140b8964b: mov r14, rbx
    r14 = v4398;

    // 0x140b89692: mov rcx, rsi
    rcx = v4488;

    // 0x140b89699: mov r11, rsi
    r11 = v4488;

    // 0x140b896d0: mov r15, rax
    r15 = v4166;

    // 0x140b896d3: mov rax, qword ptr [rbp - 0xc0]
    rax = v3754;

    // 0x140b896dd: add r15, rdi
    r15 = v4575;

    // 0x140b896ed: mov r13, qword ptr [rbp - 0x18]
    r13 = v3042;

    // 0x140b896f1: imul r15, r13
    r15 = v4602;

    // 0x140b8970c: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2890;

    // 0x140b89710: mov rax, rbx
    rax = v4652;

    // 0x140b8972c: imul rcx, rax
    rcx = v4666;

    // 0x140b89730: mov r8, qword ptr [rbp - 0x48]
    r8 = v2831;

    // 0x140b8974e: mov rcx, rbx
    rcx = v4652;

    // 0x140b89761: imul rsi, rax
    rsi = v4739;

    // 0x140b8977f: mov rcx, rbx
    rcx = v4652;

    // 0x140b89792: imul rsi, rax
    rsi = v4799;

    // 0x140b897ad: mov rcx, rbx
    rcx = v4652;

    // 0x140b897c0: imul rsi, rax
    rsi = v4859;

    // 0x140b897db: mov rcx, rbx
    rcx = v4652;

    // 0x140b897ee: imul rsi, rax
    rsi = v4919;

    // 0x140b89810: mov rdi, r12
    rdi = v4211;

    // 0x140b89816: mov rax, r15
    rax = v4971;

    // 0x140b89829: mov r12, qword ptr [rbp - 0x28]
    r12 = v2875;

    // 0x140b8982d: imul r14, r12
    r14 = v4991;

    // 0x140b8987d: mov r11, qword ptr [rbp - 0x10]
    r11 = v2973;

    // 0x140b89881: imul r10, r11
    r10 = v5090;

    // 0x140b898ab: imul rsi, r13
    rsi = v5139;

    // 0x140b898e3: mov r14, r12
    r14 = v4999;

    // 0x140b898e6: imul r10, r12
    r10 = v5205;

    // 0x140b89900: imul r8, r11
    r8 = v5254;

    // 0x140b89904: mov r15, r11
    r15 = v5106;

    // 0x140b8992d: imul rsi, r13
    rsi = v5303;

    // 0x140b89945: imul rcx, r12
    rcx = v5352;

    // 0x140b8995c: imul rsi, r13
    rsi = v5374;

    // 0x140b899a5: imul rsi, r13
    rsi = v5452;

    // 0x140b899b3: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2673;

    // 0x140b899ba: mov r12, qword ptr [rdx + 0x88]
    r12 = v2058;

    // 0x140b899cb: mov rsi, r12
    rsi = v5503;

    // 0x140b899ce: xor rsi, rax
    rsi = t3;

    // 0x140b899d1: imul rsi, rax
    rsi = t4;

    // 0x140b899d5: mov rcx, rsi
    rcx = v5516;

    // 0x140b899d8: shr rcx, 0x3c
    rcx = t5;

    // 0x140b899dc: mov r9, rsi
    r9 = v5516;

    // 0x140b899df: shr r9, 0x20
    r9 = t6;

    // 0x140b899e3: shr r9, cl
    r9 = t7;

    // 0x140b899f0: mov r10, r12
    r10 = v5503;

    // 0x140b899f3: xor r10, r8
    r10 = t8;

    // 0x140b899f6: imul r10, r8
    r10 = t9;

    // 0x140b899fa: mov rcx, r10
    rcx = v5556;

    // 0x140b899fd: shr rcx, 0x3c
    rcx = t10;

    // 0x140b89a01: mov rbx, r10
    rbx = v5556;

    // 0x140b89a04: shr rbx, 0x20
    rbx = t11;

    // 0x140b89a08: shr rbx, cl
    rbx = t12;

    // 0x140b89a0b: xor r9, rsi
    r9 = t13;

    // 0x140b89a0e: imul r9, rax
    r9 = t14;

    // 0x140b89a12: xor rbx, r10
    rbx = t15;

    // 0x140b89a15: imul rbx, r8
    rbx = t16;

    // 0x140b89a23: mov r8, r12
    r8 = v5503;

    // 0x140b89a26: xor r8, rsi
    r8 = t17;

    // 0x140b89a29: imul r8, rsi
    r8 = t18;

    // 0x140b89a2d: mov rcx, r8
    rcx = v5618;

    // 0x140b89a30: shr rcx, 0x3c
    rcx = t19;

    // 0x140b89a34: mov rax, r8
    rax = v5618;

    // 0x140b89a37: shr rax, 0x20
    rax = t20;

    // 0x140b89a3b: shr rax, cl
    rax = t21;

    // 0x140b89a3e: xor rax, r8
    rax = t22;

    // 0x140b89a41: imul rax, rsi
    rax = t23;

    // 0x140b89a45: xor rax, r9
    rax = t24;

    // 0x140b89a52: mov r8, r12
    r8 = v5503;

    // 0x140b89a55: xor r8, rsi
    r8 = t25;

    // 0x140b89a58: imul r8, rsi
    r8 = t26;

    // 0x140b89a5c: mov rcx, r8
    rcx = v5676;

    // 0x140b89a5f: shr rcx, 0x3c
    rcx = t27;

    // 0x140b89a63: mov r10, r8
    r10 = v5676;

    // 0x140b89a66: shr r10, 0x20
    r10 = t28;

    // 0x140b89a6a: shr r10, cl
    r10 = t29;

    // 0x140b89a77: xor rcx, rax
    rcx = t30;

    // 0x140b89a7a: xor r10, r8
    r10 = t31;

    // 0x140b89a7d: imul r10, rsi
    r10 = t32;

    // 0x140b89a81: xor r10, r9
    r10 = t33;

    // 0x140b89a8e: xor rax, r10
    rax = t34;

    // 0x140b89a91: xor rbx, r9
    rbx = t35;

    // 0x140b89aa5: add r10, rbx
    r10 = t36;

    // 0x140b89aaa: or rax, rcx
    rax = t37;

    // 0x140b89aad: sete sil
    rsi = t38;

    // 0x140b89abb: mov rbx, r12
    rbx = v5503;

    // 0x140b89abe: xor rbx, r8
    rbx = t39;

    // 0x140b89ac1: imul rbx, r8
    rbx = t40;

    // 0x140b89ac5: mov rcx, rbx
    rcx = v5796;

    // 0x140b89ac8: shr rcx, 0x3c
    rcx = t41;

    // 0x140b89acc: mov rax, rbx
    rax = v5796;

    // 0x140b89acf: shr rax, 0x20
    rax = t42;

    // 0x140b89ad3: shr rax, cl
    rax = t43;

    // 0x140b89ad6: mov rcx, rdx
    rcx = v5501;

    // 0x140b89ad9: mov r13, qword ptr [rdx]
    r13 = v2710;

    // 0x140b89ae0: mov rdx, qword ptr [rdx + 8]
    rdx = v2048;

    // 0x140b89aeb: mov rdx, qword ptr [rcx + 0x30]
    rdx = v2050;

    // 0x140b89afe: mov rdx, qword ptr [rcx + 0x50]
    rdx = v2054;

    // 0x140b89b09: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v2051;

    // 0x140b89b17: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x140b89b41: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x140b89b4f: mov r11, qword ptr [rcx + 0x158]
    r11 = v2059;

    // 0x140b89b5d: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x140b89b6b: mov rdx, qword ptr [rcx + 0x198]
    rdx = v2729;

    // 0x140b89b72: mov r11, qword ptr [rcx + 0x1a0]
    r11 = v2742;

    // 0x140b89b98: mov r11, qword ptr [rbp - 0x30]
    r11 = v3114;

    // 0x140b89b9c: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4624;

    // 0x140b89ba7: xor rax, rbx
    rax = t44;

    // 0x140b89baa: imul rax, r8
    rax = t45;

    // 0x140b89bae: xor rax, r9
    rax = t46;

    // 0x140b89bcb: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4699;

    // 0x140b89be7: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4759;

    // 0x140b89bf9: sete r8b
    r8 = t47;

    // 0x140b89c07: mov r9, rdx
    r9 = v5983;

    // 0x140b89c0a: mov rdi, rdx
    rdi = v5983;

    // 0x140b89c14: mov rcx, rdi
    rcx = v6112;

    // 0x140b89c1b: mov rdx, rdi
    rdx = v6112;

    // 0x140b89c25: and r8d, esi
    r8 = t48;

    // 0x140b89c40: mov rdi, r9
    rdi = v6101;

    // 0x140b89c4a: mov rcx, rdi
    rcx = v6182;

    // 0x140b89c51: mov rax, rdi
    rax = v6182;

    // 0x140b89c72: mov r11, rcx
    r11 = v6231;

    // 0x140b89c86: mov rsi, r9
    rsi = v6101;

    // 0x140b89c90: mov rcx, rsi
    rcx = v6262;

    // 0x140b89c97: mov rdi, rsi
    rdi = v6262;

    // 0x140b89cbf: imul r10, r8
    r10 = t49;

    // 0x140b89cc3: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2833;

    // 0x140b89cd1: mov r13, rcx
    r13 = v6333;

    // 0x140b89ce5: sub rdi, r10
    rdi = t50;

    // 0x140b89ce8: imul rdi, rdx
    rdi = v6372;

    // 0x140b89cec: mov rcx, r11
    rcx = v6238;

    // 0x140b89cff: mov r8, r9
    r8 = v6101;

    // 0x140b89d02: mov r11, r9
    r11 = v6101;

    // 0x140b89d13: mov rcx, r8
    rcx = v6419;

    // 0x140b89d1a: mov r9, r8
    r9 = v6419;

    // 0x140b89d2e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v4819;

    // 0x140b89d65: mov r9, rdx
    r9 = v6505;

    // 0x140b89d76: mov rsi, r11
    rsi = v6399;

    // 0x140b89d80: mov rcx, rsi
    rcx = v6536;

    // 0x140b89d87: mov r8, rsi
    r8 = v6536;

    // 0x140b89da2: add rdi, r10
    rdi = t51;

    // 0x140b89da5: mov rax, r8
    rax = v6576;

    // 0x140b89da8: sub rax, rdi
    rax = t52;

    // 0x140b89db5: add r10, rax
    r10 = t53;

    // 0x140b89dc2: mov rsi, rbx
    rsi = v6452;

    // 0x140b89dc5: xor rsi, rax
    rsi = v6622;

    // 0x140b89dcc: mov rcx, rsi
    rcx = v6633;

    // 0x140b89dd3: mov rdx, rsi
    rdx = v6633;

    // 0x140b89de1: add r10, rdi
    r10 = v6594;

    // 0x140b89de4: mov r11, r10
    r11 = v6666;

    // 0x140b89df8: mov rdi, rbx
    rdi = v6452;

    // 0x140b89dfb: xor rdi, rsi
    rdi = v6687;

    // 0x140b89e02: mov rcx, rdi
    rcx = v6698;

    // 0x140b89e09: mov rax, rdi
    rax = v6698;

    // 0x140b89e27: mov rdi, rbx
    rdi = v6452;

    // 0x140b89e2a: xor rdi, rsi
    rdi = v6745;

    // 0x140b89e31: mov rcx, rdi
    rcx = v6756;

    // 0x140b89e38: mov r8, rdi
    r8 = v6756;

    // 0x140b89e4f: mov r10, rcx
    r10 = v6787;

    // 0x140b89e77: mov r14, r13
    r14 = v6350;

    // 0x140b89e7d: mov rcx, r15
    rcx = v5274;

    // 0x140b89e8c: sub rdi, r11
    rdi = t54;

    // 0x140b89e8f: mov r13, r11
    r13 = v6674;

    // 0x140b89e99: imul rdi, rax
    rdi = v6860;

    // 0x140b89e9d: mov r11, rdi
    r11 = v6883;

    // 0x140b89ea0: mov rax, r10
    rax = v6794;

    // 0x140b89eb5: mov rdi, rbx
    rdi = v6452;

    // 0x140b89ebf: xor rdi, rsi
    rdi = v6907;

    // 0x140b89ec6: mov rcx, rdi
    rcx = v6929;

    // 0x140b89ecd: mov r15, rdi
    r15 = v6929;

    // 0x140b89ed4: shr r15, cl
    r15 = v6944;

    // 0x140b89efa: mov r8, rcx
    r8 = v7003;

    // 0x140b89f07: mov rdi, rbx
    rdi = v6452;

    // 0x140b89f0a: xor rdi, rsi
    rdi = v7007;

    // 0x140b89f11: mov rcx, rdi
    rcx = v7018;

    // 0x140b89f18: mov r9, rdi
    r9 = v7018;

    // 0x140b89f3d: mov rax, r9
    rax = v7078;

    // 0x140b89f40: sub rax, r13
    rax = t55;

    // 0x140b89f4a: sub rax, r11
    rax = t56;

    // 0x140b89f4d: mov rbx, r11
    rbx = v6887;

    // 0x140b89f5a: mov r15, r12
    r15 = v5503;

    // 0x140b89f5d: xor r15, rdx
    r15 = t57;

    // 0x140b89f60: imul r15, rdx
    r15 = t58;

    // 0x140b89f64: mov rcx, r15
    rcx = v7138;

    // 0x140b89f67: shr rcx, 0x3c
    rcx = t59;

    // 0x140b89f6b: mov rdi, r15
    rdi = v7138;

    // 0x140b89f6e: shr rdi, 0x20
    rdi = t60;

    // 0x140b89f72: shr rdi, cl
    rdi = t61;

    // 0x140b89f7f: add r8, rax
    r8 = t62;

    // 0x140b89f82: xor rdi, r15
    rdi = t63;

    // 0x140b89f85: imul rdi, rdx
    rdi = t64;

    // 0x140b89f93: mov r15, r12
    r15 = v5503;

    // 0x140b89f96: mov r9, r12
    r9 = v5503;

    // 0x140b89f99: xor r15, rax
    r15 = t65;

    // 0x140b89f9c: imul r15, rax
    r15 = t66;

    // 0x140b89fa0: mov rcx, r15
    rcx = v7201;

    // 0x140b89fa3: shr rcx, 0x3c
    rcx = t67;

    // 0x140b89fa7: mov rdx, r15
    rdx = v7201;

    // 0x140b89faa: shr rdx, 0x20
    rdx = t68;

    // 0x140b89fae: shr rdx, cl
    rdx = t69;

    // 0x140b89fb1: xor rdx, r15
    rdx = t70;

    // 0x140b89fb4: imul rdx, rax
    rdx = t71;

    // 0x140b89fb8: xor rdi, rdx
    rdi = t72;

    // 0x140b89fc5: xor rsi, rdi
    rsi = t73;

    // 0x140b89fd2: xor r12, r15
    r12 = t74;

    // 0x140b89fd5: imul r12, r15
    r12 = t75;

    // 0x140b89fd9: mov rcx, r12
    rcx = v7266;

    // 0x140b89fdc: shr rcx, 0x3c
    rcx = t76;

    // 0x140b89fe0: mov rdi, r12
    rdi = v7266;

    // 0x140b89fe3: shr rdi, 0x20
    rdi = t77;

    // 0x140b89fe7: shr rdi, cl
    rdi = t78;

    // 0x140b89fea: xor rdi, r12
    rdi = t79;

    // 0x140b89fed: imul rdi, r15
    rdi = t80;

    // 0x140b89ff1: xor rdi, rdx
    rdi = t81;

    // 0x140b89ffe: mov rax, r9
    rax = v7192;

    // 0x140b8a001: mov r11, r9
    r11 = v7192;

    // 0x140b8a00b: xor rax, r15
    rax = t82;

    // 0x140b8a00e: imul rax, r15
    rax = t83;

    // 0x140b8a012: mov rcx, rax
    rcx = v7337;

    // 0x140b8a015: shr rcx, 0x3c
    rcx = t84;

    // 0x140b8a019: mov r12, rax
    r12 = v7337;

    // 0x140b8a01c: shr r12, 0x20
    r12 = t85;

    // 0x140b8a020: shr r12, cl
    r12 = t86;

    // 0x140b8a02d: xor rcx, rdi
    rcx = t87;

    // 0x140b8a030: or rcx, rsi
    rcx = t88;

    // 0x140b8a033: xor r12, rax
    r12 = t89;

    // 0x140b8a036: imul r12, r15
    r12 = t90;

    // 0x140b8a03a: xor r12, rdx
    r12 = t91;

    // 0x140b8a047: xor rsi, r12
    rsi = t92;

    // 0x140b8a052: mov r14, qword ptr [rbp - 0x18]
    r14 = v3042;

    // 0x140b8a059: lea r10, [rbx + r8]
    r10 = v7125;

    // 0x140b8a05d: add r10, r13
    r10 = t93;

    // 0x140b8a06a: sub rdi, r10
    rdi = t94;

    // 0x140b8a075: imul rdi, rax
    rdi = v7436;

    // 0x140b8a07c: or rsi, rcx
    rsi = t95;

    // 0x140b8a089: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4879;

    // 0x140b8a0a2: mov rsi, qword ptr [rbp - 0x80]
    rsi = v4939;

    // 0x140b8a0bb: mov rsi, qword ptr [rbp - 0x70]
    rsi = v5167;

    // 0x140b8a0cd: mov rax, qword ptr [rbp - 0x60]
    rax = v5331;

    // 0x140b8a0d9: sete r13b
    r13 = t96;

    // 0x140b8a0e7: mov r12, r11
    r12 = v7317;

    // 0x140b8a0ea: xor r12, rsi
    r12 = t97;

    // 0x140b8a0ed: imul r12, rsi
    r12 = t98;

    // 0x140b8a0f1: mov rcx, r12
    rcx = v7545;

    // 0x140b8a0f4: shr rcx, 0x3c
    rcx = t99;

    // 0x140b8a0f8: mov rax, r12
    rax = v7545;

    // 0x140b8a0fb: shr rax, 0x20
    rax = t100;

    // 0x140b8a0ff: shr rax, cl
    rax = t101;

    // 0x140b8a10c: mov r15, qword ptr [rbp - 0x68]
    r15 = v5394;

    // 0x140b8a110: mov r11, qword ptr [rbp - 0x130]
    r11 = v5482;

    // 0x140b8a11b: and r13d, r14d
    r13 = t102;

    // 0x140b8a11e: xor rax, r12
    rax = t103;

    // 0x140b8a121: imul rax, rsi
    rax = t104;

    // 0x140b8a125: xor rax, rdx
    rax = t105;

    // 0x140b8a12c: sub rax, qword ptr [rbp - 0xc8]
    rax = t106;

    // 0x140b8a133: sub rax, rbx
    rax = t107;

    // 0x140b8a136: sub rax, r8
    rax = v7636;

    // 0x140b8a139: sub rax, rdi
    rax = t108;

    // 0x140b8a146: add rdx, rax
    rdx = t109;

    // 0x140b8a149: add r10, qword ptr [rbp - 0x48]
    r10 = t110;

    // 0x140b8a14d: add r10, rdi
    r10 = t111;

    // 0x140b8a150: imul rdx, r13
    rdx = t112;

    // 0x140b8a154: add r10, rdx
    r10 = t113;

    // 0x140b8a157: mov rax, qword ptr [rbp - 0x58]
    rax = v2833;

    // 0x140b8a163: mov rdx, r9
    rdx = v7513;

    // 0x140b8a169: mov rdi, qword ptr [rbp - 0x120]
    rdi = v5840;

    // 0x140b8a170: sub rdi, rdx
    rdi = v7726;

    // 0x140b8a173: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7049;

    // 0x140b8a177: or rbx, qword ptr [rbp - 0x40]
    rbx = v6870;

    // 0x140b8a17f: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6352;

    // 0x140b8a183: or rsi, qword ptr [rbp - 0x20]
    rsi = v7756;

    // 0x140b8a18e: imul rsi, rdi
    rsi = v7728;

    // 0x140b8a19a: mov r8, r9
    r8 = v7513;

    // 0x140b8a1a0: sub r8, rdx
    r8 = v7806;

    // 0x140b8a1a3: lea rcx, [rsi + rdx]
    rcx = v7783;

    // 0x140b8a1a7: sub r8, rsi
    r8 = t114;

    // 0x140b8a1aa: sub rdi, rsi
    rdi = t115;

    // 0x140b8a1ad: imul r8, qword ptr [rbp - 0x10]
    r8 = v7823;

    // 0x140b8a1b2: add rcx, r8
    rcx = t116;

    // 0x140b8a1b5: sub rdi, r8
    rdi = t117;

    // 0x140b8a1b8: imul rdi, r13
    rdi = t118;

    // 0x140b8a1bc: add rdi, rcx
    rdi = t119;

    // 0x140b8a1bf: mov rax, qword ptr [rbp - 0xe0]
    rax = v6985;

    // 0x140b8a1cd: mov r14, qword ptr [rbp - 0xb8]
    r14 = v5944;

    // 0x140b8a1d4: mov r11, r14
    r11 = v7880;

    // 0x140b8a1d7: mov r12, qword ptr [rbp - 0x128]
    r12 = v5853;

    // 0x140b8a1de: sub r11, r12
    r11 = t120;

    // 0x140b8a20a: mov rax, qword ptr [rbp - 0x108]
    rax = v6481;

    // 0x140b8a22b: lea r10, [rcx + r10 + 0xba442]
    r10 = t121;

    // 0x140b8a237: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v2673;

    // 0x140b8a245: mov r10, rcx
    r10 = v7974;

    // 0x140b8a248: setne dil
    rdi = t122;

    // 0x140b8a24c: or dil, dl
    rdi = t122;

    // 0x140b8a26e: mov r15, qword ptr [rbp - 0x10]
    r15 = v7444;

    // 0x140b8a272: or rdi, r15
    rdi = v8051;

    // 0x140b8a275: imul rdi, r11
    rdi = v7886;

    // 0x140b8a283: imul rdx, r14
    rdx = t123;

    // 0x140b8a287: sub rdx, r12
    rdx = t124;

    // 0x140b8a28a: sub rdx, rdi
    rdx = t125;

    // 0x140b8a28d: mov rax, r13
    rax = v7592;

    // 0x140b8a294: imul rdx, r13
    rdx = t126;

    // 0x140b8a298: add rdx, rdi
    rdx = t127;

    // 0x140b8a29b: add rdx, r12
    rdx = t128;

    // 0x140b8a2a9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v5866;

    // 0x140b8a2ad: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7479;

    // 0x140b8a2b4: sub rcx, rdi
    rcx = v8139;

    // 0x140b8a2b7: mov rdx, rax
    rdx = v8086;

    // 0x140b8a2ba: or rdx, r15
    rdx = t129;

    // 0x140b8a2bd: mov rax, r13
    rax = v8132;

    // 0x140b8a2c0: or rax, rdx
    rax = v8153;

    // 0x140b8a2c3: mov r11, rdx
    r11 = v8153;

    // 0x140b8a2ca: imul rcx, rax
    rcx = t130;

    // 0x140b8a2ce: mov rdx, rax
    rdx = v8162;

    // 0x140b8a2d5: add rcx, rdi
    rcx = v8182;

    // 0x140b8a2e6: mov rax, qword ptr [rbp - 0xb0]
    rax = v3403;

    // 0x140b8a2fb: mov rdi, qword ptr [rbp - 0x138]
    rdi = v5879;

    // 0x140b8a302: lea r8, [rdi + rbx]
    r8 = t131;

    // 0x140b8a306: add r8, r12
    r8 = t132;

    // 0x140b8a309: or rsi, qword ptr [rbp - 0x20]
    rsi = v6505;

    // 0x140b8a311: sub r12, rsi
    r12 = v8222;

    // 0x140b8a314: add rbx, r9
    rbx = v8226;

    // 0x140b8a328: sub r8, rsi
    r8 = v8232;

    // 0x140b8a32b: add rsi, r12
    rsi = v8277;

    // 0x140b8a32e: imul rbx, qword ptr [rbp - 0x18]
    rbx = v8267;

    // 0x140b8a333: sub r8, rbx
    r8 = t133;

    // 0x140b8a346: imul r8, r11
    r8 = t134;

    // 0x140b8a34a: add rbx, r8
    rbx = v8327;

    // 0x140b8a351: mov rax, qword ptr [rbp - 0xd8]
    rax = v7192;

    // 0x140b8a358: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v6452;

    // 0x140b8a35f: sub rax, rcx
    rax = v8350;

    // 0x140b8a362: imul rax, rdx
    rax = t135;

    // 0x140b8a366: add rax, rcx
    rax = v8362;

    // 0x140b8a370: mov r15, r10
    r15 = v7998;

    // 0x140b8a373: mov rbx, r9
    rbx = v7513;

    // 0x140b8a376: or rbx, rdi
    rbx = v8228;

    // 0x140b8a379: lea r8, [r9 + rdi]
    r8 = v8228;

    // 0x140b8a37d: mov rsi, r8
    rsi = v8396;

    // 0x140b8a380: sub rsi, rbx
    rsi = t136;

    // 0x140b8a383: mov rbx, r9
    rbx = v7513;

    // 0x140b8a393: mov r12, r8
    r12 = v8396;

    // 0x140b8a396: and r12, rdx
    r12 = t137;

    // 0x140b8a399: mov rax, rdi
    rax = v8228;

    // 0x140b8a39c: shr rax, 0x24
    rax = t138;

    // 0x140b8a3a0: mov r14, r9
    r14 = v7513;

    // 0x140b8a3aa: or ecx, eax
    rcx = t139;

    // 0x140b8a3af: adc r14d, eax
    r14 = t140;

    // 0x140b8a3b2: and rdx, rsi
    rdx = t141;

    // 0x140b8a3b8: sbb r14d, ecx
    r14 = t142;

    // 0x140b8a3bb: shl r14, 0x24
    r14 = t143;

    // 0x140b8a3bf: or r14, rdx
    r14 = t144;

    // 0x140b8a3c2: mov rax, qword ptr [rbp - 0x148]
    rax = v5892;

    // 0x140b8a3c9: sub rax, r14
    rax = t145;

    // 0x140b8a3cc: imul rax, qword ptr [rbp - 0x60]
    rax = v8513;

    // 0x140b8a3d1: add rax, r14
    rax = t146;

    // 0x140b8a3d4: mov r11, rax
    r11 = v8525;

    // 0x140b8a3d7: mov rax, r9
    rax = v7513;

    // 0x140b8a3e7: and r8, rdx
    r8 = t147;

    // 0x140b8a3ea: shr rdi, 0x27
    rdi = t148;

    // 0x140b8a3f5: or ecx, edi
    rcx = t149;

    // 0x140b8a3fa: adc r9d, edi
    r9 = t150;

    // 0x140b8a3fd: and rsi, rdx
    rsi = t151;

    // 0x140b8a403: sbb r9d, ecx
    r9 = t152;

    // 0x140b8a406: shl r9, 0x27
    r9 = t153;

    // 0x140b8a40a: or r9, rsi
    r9 = t154;

    // 0x140b8a417: imul rax, r9
    rax = t155;

    // 0x140b8a41b: sub r9, r11
    r9 = t156;

    // 0x140b8a41e: mov r10, qword ptr [rbp - 0x10]
    r10 = v7444;

    // 0x140b8a422: imul r9, r10
    r9 = v8638;

    // 0x140b8a426: sub rax, r11
    rax = t157;

    // 0x140b8a429: add r11, r9
    r11 = t158;

    // 0x140b8a42c: sub rax, r9
    rax = t159;

    // 0x140b8a42f: mov rdi, qword ptr [rbp - 0x38]
    rdi = v7592;

    // 0x140b8a433: imul rax, rdi
    rax = t160;

    // 0x140b8a437: add rax, r11
    rax = t161;

    // 0x140b8a441: mov r14, r15
    r14 = v8385;

    // 0x140b8a444: mov rbx, qword ptr [rbp - 0x158]
    rbx = v5998;

    // 0x140b8a45b: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v3174;

    // 0x140b8a466: mov rdx, qword ptr [rbp - 0x140]
    rdx = v6101;

    // 0x140b8a474: add rcx, rdx
    rcx = v8727;

    // 0x140b8a493: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3754;

    // 0x140b8a49d: imul r8, qword ptr [rbp - 0x30]
    r8 = v8763;

    // 0x140b8a4a9: mov r15, qword ptr [rbp - 0x20]
    r15 = v6505;

    // 0x140b8a4b1: add r8, rsi
    r8 = v8771;

    // 0x140b8a4b7: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v4583;

    // 0x140b8a4c1: mov r11, qword ptr [rbp - 0x1a8]
    r11 = v4556;

    // 0x140b8a4c8: add r11, qword ptr [rbp - 0x1b0]
    r11 = v4166;

    // 0x140b8a4e3: sub rax, rsi
    rax = v8833;

    // 0x140b8a4e6: sub r8, rsi
    r8 = v8841;

    // 0x140b8a4e9: mov r12, qword ptr [rbp - 0x18]
    r12 = v7738;

    // 0x140b8a4ed: imul rax, r12
    rax = v8849;

    // 0x140b8a4f4: mov rcx, r9
    rcx = v8809;

    // 0x140b8a4fd: imul rcx, r10
    rcx = v8881;

    // 0x140b8a501: add rdx, rcx
    rdx = v8897;

    // 0x140b8a507: imul r8, rdi
    r8 = t162;

    // 0x140b8a50b: add r8, rdx
    r8 = t163;

    // 0x140b8a51f: mov rcx, qword ptr [rbp - 0x160]
    rcx = v5905;

    // 0x140b8a526: imul rax, rcx
    rax = t164;

    // 0x140b8a52a: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7496;

    // 0x140b8a531: sub rcx, rdx
    rcx = v8942;

    // 0x140b8a534: or r13, r10
    r13 = v8646;

    // 0x140b8a537: imul r13, rcx
    r13 = v8950;

    // 0x140b8a53b: sub rax, rdx
    rax = v8944;

    // 0x140b8a53e: sub rax, r13
    rax = t165;

    // 0x140b8a541: imul rax, rdi
    rax = t166;

    // 0x140b8a545: add rax, r13
    rax = t167;

    // 0x140b8a548: add rax, rdx
    rax = v8989;

    // 0x140b8a560: mov rcx, qword ptr [rbp - 0x168]
    rcx = v5918;

    // 0x140b8a581: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5970;

    // 0x140b8a588: imul r8, rcx
    r8 = t168;

    // 0x140b8a58c: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5985;

    // 0x140b8a593: sub rcx, rdx
    rcx = t169;

    // 0x140b8a59a: add rcx, rdx
    rcx = v9053;

    // 0x140b8a5b9: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7519;

    // 0x140b8a5bd: sub r9, rsi
    r9 = v9077;

    // 0x140b8a5c0: mov r11, qword ptr [rbp - 0x30]
    r11 = v6352;

    // 0x140b8a5c4: imul r9, r11
    r9 = v9089;

    // 0x140b8a5c8: lea r14, [r9 + rsi]
    r14 = v9099;

    // 0x140b8a5cf: mov r13, r15
    r13 = v8785;

    // 0x140b8a5d6: sub r8, r14
    r8 = t170;

    // 0x140b8a5d9: add r14, rbx
    r14 = v9103;

    // 0x140b8a5dc: sub r8, rbx
    r8 = v9119;

    // 0x140b8a5df: add rbx, r9
    rbx = v9099;

    // 0x140b8a5e2: imul r8, r12
    r8 = v9135;

    // 0x140b8a5e6: add rbx, r8
    rbx = t171;

    // 0x140b8a5e9: neg rbx
    rbx = t172;

    // 0x140b8a5ec: mov rdx, qword ptr [rbp - 0x68]
    rdx = v8153;

    // 0x140b8a5f0: imul rbx, rdx
    rbx = t173;

    // 0x140b8a5f4: or rdx, qword ptr [rbp - 0xa0]
    rdx = v9171;

    // 0x140b8a5fb: or rdx, r12
    rdx = t174;

    // 0x140b8a5fe: mov r10, r12
    r10 = v8865;

    // 0x140b8a601: imul rdx, rdi
    rdx = t175;

    // 0x140b8a612: add rcx, rdx
    rcx = t176;

    // 0x140b8a615: mov r12, qword ptr [rbp - 0xa8]
    r12 = v2673;

    // 0x140b8a62e: mov rcx, qword ptr [rbp - 0x188]
    rcx = v5931;

    // 0x140b8a639: mov r15, qword ptr [rbp - 0x38]
    r15 = v7592;

    // 0x140b8a641: add rax, rcx
    rax = v9230;

    // 0x140b8a64c: mov rax, qword ptr [rbp - 0xb8]
    rax = v5944;

    // 0x140b8a653: mov rcx, qword ptr [rbp - 0x180]
    rcx = v6067;

    // 0x140b8a65a: sub rax, rcx
    rax = v9261;

    // 0x140b8a65d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8162;

    // 0x140b8a661: imul rax, rdx
    rax = t177;

    // 0x140b8a665: add rax, rcx
    rax = v9275;

    // 0x140b8a670: mov rax, qword ptr [rbp - 0x190]
    rax = v5957;

    // 0x140b8a677: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6084;

    // 0x140b8a67e: sub rax, rcx
    rax = v9298;

    // 0x140b8a681: imul rax, rdx
    rax = t178;

    // 0x140b8a685: add rax, rcx
    rax = v9310;

    // 0x140b8a690: add r14, r8
    r14 = t179;

    // 0x140b8a693: add rbx, r14
    rbx = t180;

    // 0x140b8a6a8: mov rcx, qword ptr [rbp - 0x198]
    rcx = v5741;

    // 0x140b8a6af: sub rax, rcx
    rax = t181;

    // 0x140b8a6b2: imul rax, r11
    rax = v9364;

    // 0x140b8a6b6: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5827;

    // 0x140b8a6ba: add rcx, rdi
    rcx = t182;

    // 0x140b8a6bd: add rcx, rax
    rcx = t183;

    // 0x140b8a6ca: sub rax, rcx
    rax = t184;

    // 0x140b8a6d1: add rax, rcx
    rax = v9386;

    // 0x140b8a6d4: sub rsi, rax
    rsi = t185;

    // 0x140b8a6e1: add rcx, rsi
    rcx = t186;

    // 0x140b8a6e4: imul rcx, r10
    rcx = v9426;

    // 0x140b8a6e8: mov rdx, rax
    rdx = v9408;

    // 0x140b8a6eb: neg rdx
    rdx = t187;

    // 0x140b8a6ee: sub rdx, rcx
    rdx = t188;

    // 0x140b8a6fb: add rsi, rdx
    rsi = t189;

    // 0x140b8a6fe: add rcx, rax
    rcx = t190;

    // 0x140b8a70b: add rax, rcx
    rax = t191;

    // 0x140b8a70e: imul rsi, r15
    rsi = t192;

    // 0x140b8a712: add rax, rsi
    rax = t193;

    // 0x140b8a738: imul rcx, r10
    rcx = v9518;

    // 0x140b8a73c: mov rax, qword ptr [rbp - 0x80]
    rax = v7610;

    // 0x140b8a740: add rax, rdi
    rax = t194;

    // 0x140b8a743: sub rax, rcx
    rax = t195;

    // 0x140b8a746: mov rdx, rax
    rdx = v9540;

    // 0x140b8a753: add rax, rdx
    rax = t196;

    // 0x140b8a763: imul rax, r15
    rax = t197;

    // 0x140b8a767: add rdx, rax
    rdx = t198;

    // 0x140b8a772: mov rbx, qword ptr [rbp - 0xb0]
    rbx = v3403;

    // 0x140b8a78a: imul rcx, qword ptr [rbp - 0x40]
    rcx = v9599;

    // 0x140b8a7b8: add rax, rdx
    rax = v9643;

    // 0x140b8a7e9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v6142;

    // 0x140b8a7f0: imul rax, rcx
    rax = t199;

    // 0x140b8a7fe: imul rsi, rcx
    rsi = t200;

    // 0x140b8a80c: add rdx, rsi
    rdx = t201;

    // 0x140b8a80f: imul rdx, r11
    rdx = v9715;

    // 0x140b8a813: sub rsi, rdx
    rsi = t202;

    // 0x140b8a820: add rcx, rsi
    rcx = t203;

    // 0x140b8a827: sub rsi, rcx
    rsi = v9727;

    // 0x140b8a82a: mov r9, rcx
    r9 = v9745;

    // 0x140b8a837: add rcx, rsi
    rcx = t204;

    // 0x140b8a83a: imul rcx, r10
    rcx = v9761;

    // 0x140b8a83e: sub rsi, rcx
    rsi = t205;

    // 0x140b8a84b: add rdi, rsi
    rdi = t206;

    // 0x140b8a84e: imul rdi, qword ptr [rbp - 0x10]
    rdi = v9783;

    // 0x140b8a853: sub rsi, rdi
    rsi = t207;

    // 0x140b8a860: add r8, rsi
    r8 = t208;

    // 0x140b8a863: imul r8, r15
    r8 = t209;

    // 0x140b8a867: add rax, rbx
    rax = t210;

    // 0x140b8a86a: add rax, rdx
    rax = t211;

    // 0x140b8a86d: add rax, r9
    rax = v9825;

    // 0x140b8a870: add rax, rcx
    rax = t212;

    // 0x140b8a873: add rax, rdi
    rax = t213;

    // 0x140b8a876: add rax, r8
    rax = t214;

    // 0x140b8a883: add rcx, rax
    rcx = t215;

    // 0x140b8a886: add rcx, qword ptr [rbp - 0x50]
    rcx = t216;

    // 0x140b8a891: pop rbp
    rbp = v2057;

    // 0x14047afc9: mov rsp, r12
    rsp = v9215;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7863;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8111;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8199;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8331;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8366;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8682;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8921;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8997;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v9207;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v9242;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9279;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v9314;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9341;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v9915;

    // 0x14014ff7b: mov rax, rcx
    rax = v9909;

    // 0x14014ff88: mov r10, rsi
    r10 = v10043;

    // 0x14014ff8b: imul r10, r8
    r10 = t217;

    // 0x14014ff8f: mov rbx, r10
    rbx = v10051;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t218;

    // 0x14014ff96: mov rcx, r10
    rcx = v10051;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t219;

    // 0x14014ff9d: shr rbx, cl
    rbx = t220;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v9965;

    // 0x14014ffa3: xor rbx, r10
    rbx = t221;

    // 0x14014ffa6: imul rbx, r8
    rbx = t222;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t223;

    // 0x14014ffad: shl rax, 0x30
    rax = t224;

    // 0x14014ffb1: or rax, r9
    rax = t225;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t226;

    // 0x14014ffc9: neg rcx
    rcx = t227;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t228;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t229;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t230;

    // 0x14014fff8: imul rdx, rbx
    rdx = t231;

    // 0x140150003: sub r9, rdx
    r9 = t232;

    // 0x140150006: mov rdx, rax
    rdx = v10107;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t233;
    *(uint8_t*)0x7fff001fee4e = t234;
    *(uint8_t*)0x7fff001fee4d = t235;
    *(uint8_t*)0x7fff001fee4c = t236;
    *(uint8_t*)0x7fff001fee4b = t237;
    *(uint8_t*)0x7fff001fee4a = t238;
    *(uint8_t*)0x7fff001fee49 = t239;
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
    *(uint8_t*)0x7fff001fee77 = t240;
    *(uint8_t*)0x7fff001fee76 = t241;
    *(uint8_t*)0x7fff001fee75 = t242;
    *(uint8_t*)0x7fff001fee74 = t243;
    *(uint8_t*)0x7fff001fee73 = t244;
    *(uint8_t*)0x7fff001fee72 = t245;
    *(uint8_t*)0x7fff001fee71 = t246;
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
    *(uint8_t*)0x7fff001fee97 = t247;
    *(uint8_t*)0x7fff001fee96 = t248;
    *(uint8_t*)0x7fff001fee95 = t249;
    *(uint8_t*)0x7fff001fee94 = t250;
    *(uint8_t*)0x7fff001fee93 = t251;
    *(uint8_t*)0x7fff001fee92 = t252;
    *(uint8_t*)0x7fff001fee91 = t253;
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
    *(uint8_t*)0x7fff001feecf = t254;
    *(uint8_t*)0x7fff001feece = t255;
    *(uint8_t*)0x7fff001feecd = t256;
    *(uint8_t*)0x7fff001feecc = t257;
    *(uint8_t*)0x7fff001feecb = t258;
    *(uint8_t*)0x7fff001feeca = t259;
    *(uint8_t*)0x7fff001feec9 = t260;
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
    *(uint8_t*)0x7fff001fee27 = t261;
    *(uint8_t*)0x7fff001fee26 = t262;
    *(uint8_t*)0x7fff001fee25 = t263;
    *(uint8_t*)0x7fff001fee24 = t264;
    *(uint8_t*)0x7fff001fee23 = t265;
    *(uint8_t*)0x7fff001fee22 = t266;
    *(uint8_t*)0x7fff001fee21 = t267;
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
    *(uint8_t*)0x7fff001fef2f = t268;
    *(uint8_t*)0x7fff001fef2e = t269;
    *(uint8_t*)0x7fff001fef2d = t270;
    *(uint8_t*)0x7fff001fef2c = t271;
    *(uint8_t*)0x7fff001fef2b = t272;
    *(uint8_t*)0x7fff001fef2a = t273;
    *(uint8_t*)0x7fff001fef29 = t274;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t275;
    *(uint8_t*)0x7fff001fef3e = t276;
    *(uint8_t*)0x7fff001fef3d = t277;
    *(uint8_t*)0x7fff001fef3c = t278;
    *(uint8_t*)0x7fff001fef3b = t279;
    *(uint8_t*)0x7fff001fef3a = t280;
    *(uint8_t*)0x7fff001fef39 = t281;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t282;
    *(uint8_t*)0x7fff001fef46 = t283;
    *(uint8_t*)0x7fff001fef45 = t284;
    *(uint8_t*)0x7fff001fef44 = t285;
    *(uint8_t*)0x7fff001fef43 = t286;
    *(uint8_t*)0x7fff001fef42 = t287;
    *(uint8_t*)0x7fff001fef41 = t288;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t289;
    *(uint8_t*)0x7fff001fef66 = t290;
    *(uint8_t*)0x7fff001fef65 = t291;
    *(uint8_t*)0x7fff001fef64 = t292;
    *(uint8_t*)0x7fff001fef63 = t293;
    *(uint8_t*)0x7fff001fef62 = t294;
    *(uint8_t*)0x7fff001fef61 = t295;
    *(uint64_t*)0x7fff001fef60 = v2057;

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
    *(uint8_t*)0x7fff001fef97 = t296;
    *(uint8_t*)0x7fff001fef96 = t297;
    *(uint8_t*)0x7fff001fef95 = t298;
    *(uint8_t*)0x7fff001fef94 = t299;
    *(uint8_t*)0x7fff001fef93 = t300;
    *(uint8_t*)0x7fff001fef92 = t301;
    *(uint8_t*)0x7fff001fef91 = t302;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t303;
    *(uint8_t*)0x7fff001fef9e = t304;
    *(uint8_t*)0x7fff001fef9d = t305;
    *(uint8_t*)0x7fff001fef9c = t306;
    *(uint8_t*)0x7fff001fef9b = t307;
    *(uint8_t*)0x7fff001fef9a = t308;
    *(uint8_t*)0x7fff001fef99 = t309;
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
    *(uint8_t*)0x7fff001fefb7 = t310;
    *(uint8_t*)0x7fff001fefb6 = t311;
    *(uint8_t*)0x7fff001fefb5 = t312;
    *(uint8_t*)0x7fff001fefb4 = t313;
    *(uint8_t*)0x7fff001fefb3 = t314;
    *(uint8_t*)0x7fff001fefb2 = t315;
    *(uint8_t*)0x7fff001fefb1 = t316;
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

    // 0x14047c393: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140fd6a8e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140fd6a9c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x140fd6aae: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x140fd6ac0: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x140fd6ad5: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x140b89153: push rbp
    *(uint8_t*)0x7fff001fee37 = t289;
    *(uint8_t*)0x7fff001fee36 = t290;
    *(uint8_t*)0x7fff001fee35 = t291;
    *(uint8_t*)0x7fff001fee34 = t292;
    *(uint8_t*)0x7fff001fee33 = t293;
    *(uint8_t*)0x7fff001fee32 = t294;
    *(uint8_t*)0x7fff001fee31 = t295;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140b89185: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa7b655d9acd37fd5;

    // 0x140b8919b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa7b655d9acd37fd6;

    // 0x140b891a2: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v2875;

    // 0x140b891b0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2890;

    // 0x140b891b4: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v2831;

    // 0x140b891d6: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x82ea0fc27fcdf3eb;

    // 0x140b891e9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x82ea0fc27fcdf3ec;

    // 0x140b891ef: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v2973;

    // 0x140b89223: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x15fadc13be6e3ad6;

    // 0x140b8922c: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v3042;

    // 0x140b89265: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3114;

    // 0x140b892f8: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b89305: cmp rbx, r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b8934d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x1;
    *(uint8_t*)0x7fff001fed83 = 0x40;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x3d;
    *(uint64_t*)0x7fff001fed80 = v3403;

    // 0x140b89362: cmp rcx, r11
    *(bytes<0>*)<sym> = 0xfffffffd150cbdb7;

    // 0x140b89451: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x89722612856d9cb7;

    // 0x140b89465: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0xb0;
    *(uint8_t*)0x7fff001fed76 = 0xf;
    *(uint8_t*)0x7fff001fed75 = 0x82;
    *(uint8_t*)0x7fff001fed74 = 0xe5;
    *(uint8_t*)0x7fff001fed73 = 0xf1;
    *(uint8_t*)0x7fff001fed72 = 0x25;
    *(uint8_t*)0x7fff001fed71 = 0xd3;
    *(uint64_t*)0x7fff001fed70 = v3754;

    // 0x140b89497: mov qword ptr [rbp - 0x1b8], r13
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v3174;

    // 0x140b894bd: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x140b89540: cmp rbx, r14
    *(bytes<0>*)<sym> = v3851;

    // 0x140b89547: cmp rsi, r14
    *(bytes<0>*)<sym> = v3904;

    // 0x140b89566: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b89572: cmp r11, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x140b895a7: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0xea;
    *(uint8_t*)0x7fff001fec86 = 0x7f;
    *(uint8_t*)0x7fff001fec85 = 0xb1;
    *(uint8_t*)0x7fff001fec84 = 0x87;
    *(uint8_t*)0x7fff001fec83 = 0xb0;
    *(uint8_t*)0x7fff001fec82 = 0x19;
    *(uint8_t*)0x7fff001fec81 = 0x42;
    *(uint64_t*)0x7fff001fec80 = v4166;

    // 0x140b895c9: cmp rcx, r10
    *(bytes<0>*)<sym> = 0xffffff87b01942d4;

    // 0x140b896b7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb8c173792271c35b;

    // 0x140b896c9: mov qword ptr [rbp - 0x1a8], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v4556;

    // 0x140b896e0: mov qword ptr [rbp - 0x1a0], r15
    *(uint8_t*)0x7fff001fec97 = 0x3a;
    *(uint8_t*)0x7fff001fec96 = 0x70;
    *(uint8_t*)0x7fff001fec95 = 0x2e;
    *(uint8_t*)0x7fff001fec94 = 0xa1;
    *(uint8_t*)0x7fff001fec93 = 0xbe;
    *(uint8_t*)0x7fff001fec92 = 0xf3;
    *(uint8_t*)0x7fff001fec91 = 0x6f;
    *(uint64_t*)0x7fff001fec90 = v4583;

    // 0x140b896f8: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v4624;

    // 0x140b8973a: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v4699;

    // 0x140b8976b: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v4759;

    // 0x140b8979c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4819;

    // 0x140b897ca: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4879;

    // 0x140b897f8: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v4939;

    // 0x140b898b2: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v5167;

    // 0x140b89934: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5331;

    // 0x140b89963: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v5394;

    // 0x140b89971: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0xe4;
    *(uint8_t*)0x7fff001fedde = 0x28;
    *(uint8_t*)0x7fff001feddd = 0x4d;
    *(uint8_t*)0x7fff001feddc = 0x48;
    *(uint8_t*)0x7fff001feddb = 0xbf;
    *(uint8_t*)0x7fff001fedda = 0x3e;
    *(uint8_t*)0x7fff001fedd9 = 0x49;
    *(uint64_t*)0x7fff001fedd8 = v2833;

    // 0x140b899ac: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x14;
    *(uint8_t*)0x7fff001fed01 = 0xff;
    *(uint64_t*)0x7fff001fed00 = v5482;

    // 0x140b89a94: mov qword ptr [rbp - 0x198], rbx
    *(uint8_t*)0x7fff001fec9f = t317;
    *(uint8_t*)0x7fff001fec9e = t318;
    *(uint8_t*)0x7fff001fec9d = t319;
    *(uint8_t*)0x7fff001fec9c = t320;
    *(uint8_t*)0x7fff001fec9b = t321;
    *(uint8_t*)0x7fff001fec9a = t322;
    *(uint8_t*)0x7fff001fec99 = t323;
    *(uint64_t*)0x7fff001fec98 = v5741;

    // 0x140b89adc: mov qword ptr [rbp - 0x48], r13
    *(uint8_t*)0x7fff001fedef = 0x33;
    *(uint8_t*)0x7fff001fedee = 0xdb;
    *(uint8_t*)0x7fff001feded = 0xf7;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0xbd;
    *(uint8_t*)0x7fff001fedea = 0xe1;
    *(uint8_t*)0x7fff001fede9 = 0xe7;
    *(uint64_t*)0x7fff001fede8 = v5827;

    // 0x140b89ae4: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t324;
    *(uint8_t*)0x7fff001fed16 = t325;
    *(uint8_t*)0x7fff001fed15 = t326;
    *(uint8_t*)0x7fff001fed14 = t327;
    *(uint8_t*)0x7fff001fed13 = t328;
    *(uint8_t*)0x7fff001fed12 = t329;
    *(uint8_t*)0x7fff001fed11 = t330;
    *(uint64_t*)0x7fff001fed10 = v5840;

    // 0x140b89aef: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t331;
    *(uint8_t*)0x7fff001fed0e = t332;
    *(uint8_t*)0x7fff001fed0d = t333;
    *(uint8_t*)0x7fff001fed0c = t334;
    *(uint8_t*)0x7fff001fed0b = t335;
    *(uint8_t*)0x7fff001fed0a = t336;
    *(uint8_t*)0x7fff001fed09 = t337;
    *(uint64_t*)0x7fff001fed08 = v5853;

    // 0x140b89afa: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5866;

    // 0x140b89b02: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t338;
    *(uint8_t*)0x7fff001fecfe = t339;
    *(uint8_t*)0x7fff001fecfd = t340;
    *(uint8_t*)0x7fff001fecfc = t341;
    *(uint8_t*)0x7fff001fecfb = t342;
    *(uint8_t*)0x7fff001fecfa = t343;
    *(uint8_t*)0x7fff001fecf9 = t344;
    *(uint64_t*)0x7fff001fecf8 = v5879;

    // 0x140b89b10: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t345;
    *(uint8_t*)0x7fff001fecee = t346;
    *(uint8_t*)0x7fff001feced = t347;
    *(uint8_t*)0x7fff001fecec = t348;
    *(uint8_t*)0x7fff001feceb = t349;
    *(uint8_t*)0x7fff001fecea = t350;
    *(uint8_t*)0x7fff001fece9 = t351;
    *(uint64_t*)0x7fff001fece8 = v5892;

    // 0x140b89b1e: mov qword ptr [rbp - 0x160], r11
    *(uint8_t*)0x7fff001fecd7 = t352;
    *(uint8_t*)0x7fff001fecd6 = t353;
    *(uint8_t*)0x7fff001fecd5 = t354;
    *(uint8_t*)0x7fff001fecd4 = t355;
    *(uint8_t*)0x7fff001fecd3 = t356;
    *(uint8_t*)0x7fff001fecd2 = t357;
    *(uint8_t*)0x7fff001fecd1 = t358;
    *(uint64_t*)0x7fff001fecd0 = v5905;

    // 0x140b89b2c: mov qword ptr [rbp - 0x168], r11
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v5918;

    // 0x140b89b3a: mov qword ptr [rbp - 0x188], r11
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5931;

    // 0x140b89b48: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = t359;
    *(uint8_t*)0x7fff001fed7e = t360;
    *(uint8_t*)0x7fff001fed7d = t361;
    *(uint8_t*)0x7fff001fed7c = t362;
    *(uint8_t*)0x7fff001fed7b = t363;
    *(uint8_t*)0x7fff001fed7a = t364;
    *(uint8_t*)0x7fff001fed79 = t365;
    *(uint64_t*)0x7fff001fed78 = v5944;

    // 0x140b89b56: mov qword ptr [rbp - 0x190], r11
    *(uint8_t*)0x7fff001feca7 = t366;
    *(uint8_t*)0x7fff001feca6 = t367;
    *(uint8_t*)0x7fff001feca5 = t368;
    *(uint8_t*)0x7fff001feca4 = t369;
    *(uint8_t*)0x7fff001feca3 = t370;
    *(uint8_t*)0x7fff001feca2 = t371;
    *(uint8_t*)0x7fff001feca1 = t372;
    *(uint64_t*)0x7fff001feca0 = v5957;

    // 0x140b89b64: mov qword ptr [rbp - 0x170], r11
    *(uint8_t*)0x7fff001fecc7 = t373;
    *(uint8_t*)0x7fff001fecc6 = t374;
    *(uint8_t*)0x7fff001fecc5 = t375;
    *(uint8_t*)0x7fff001fecc4 = t376;
    *(uint8_t*)0x7fff001fecc3 = t377;
    *(uint8_t*)0x7fff001fecc2 = t378;
    *(uint8_t*)0x7fff001fecc1 = t379;
    *(uint64_t*)0x7fff001fecc0 = v5970;

    // 0x140b89b79: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = 0x86;
    *(uint8_t*)0x7fff001fecbe = 0xc1;
    *(uint8_t*)0x7fff001fecbd = 0x4;
    *(uint8_t*)0x7fff001fecbc = 0xcb;
    *(uint8_t*)0x7fff001fecbb = 0x66;
    *(uint8_t*)0x7fff001fecba = 0x43;
    *(uint8_t*)0x7fff001fecb9 = 0xbe;
    *(uint64_t*)0x7fff001fecb8 = v5985;

    // 0x140b89b87: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xb9;
    *(uint8_t*)0x7fff001fecda = 0xd7;
    *(uint8_t*)0x7fff001fecd9 = 0xee;
    *(uint64_t*)0x7fff001fecd8 = v5998;

    // 0x140b89ba3: mov qword ptr [rcx + r11], rdi
    *(uint8_t*)0x7fff001ff09f = 0xea;
    *(uint8_t*)0x7fff001ff09e = 0x7f;
    *(uint8_t*)0x7fff001ff09d = 0xb1;
    *(uint8_t*)0x7fff001ff09c = 0x87;
    *(uint8_t*)0x7fff001ff09b = 0xb0;
    *(uint8_t*)0x7fff001ff09a = 0x19;
    *(uint8_t*)0x7fff001ff099 = 0x42;
    *(uint64_t*)0x7fff001ff098 = v6015;

    // 0x140b89bbe: cmp rax, rcx
    *(bytes<0>*)<sym> = t380;

    // 0x140b89bd6: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v6067;

    // 0x140b89bf2: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v6084;

    // 0x140b89c25: and r8d, esi
    *(bytes<0>*)<sym> = t381;

    // 0x140b89c28: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t382;
    *(uint8_t*)0x7fff001fed9e = t383;
    *(uint8_t*)0x7fff001fed9d = t384;
    *(uint8_t*)0x7fff001fed9c = t385;
    *(uint8_t*)0x7fff001fed9b = t386;
    *(uint8_t*)0x7fff001fed9a = t387;
    *(uint8_t*)0x7fff001fed99 = t388;
    *(uint64_t*)0x7fff001fed98 = v6142;

    // 0x140b89c75: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xdc;
    *(uint8_t*)0x7fff001fed26 = 0x4e;
    *(uint8_t*)0x7fff001fed25 = 0x82;
    *(uint8_t*)0x7fff001fed24 = 0x1c;
    *(uint8_t*)0x7fff001fed23 = 0xa2;
    *(uint8_t*)0x7fff001fed22 = 0x33;
    *(uint8_t*)0x7fff001fed21 = 0xbe;
    *(uint64_t*)0x7fff001fed20 = v6231;

    // 0x140b89cb8: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x23;
    *(uint8_t*)0x7fff001fed1e = 0xaf;
    *(uint8_t*)0x7fff001fed1d = 0xf5;
    *(uint8_t*)0x7fff001fed1c = 0x76;
    *(uint8_t*)0x7fff001fed1b = 0x83;
    *(uint8_t*)0x7fff001fed1a = 0x93;
    *(uint8_t*)0x7fff001fed19 = 0x31;
    *(uint64_t*)0x7fff001fed18 = v6311;

    // 0x140b89ccc: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0xda;

    // 0x140b89cd7: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v6352;

    // 0x140b89d05: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x7c;
    *(uint8_t*)0x7fff001fecf6 = 0x46;
    *(uint8_t*)0x7fff001fecf5 = 0xd;
    *(uint8_t*)0x7fff001fecf4 = 0xf7;
    *(uint8_t*)0x7fff001fecf3 = 0xe;
    *(uint8_t*)0x7fff001fecf2 = 0xf6;
    *(uint8_t*)0x7fff001fecf1 = 0x9a;
    *(uint64_t*)0x7fff001fecf0 = v6101;

    // 0x140b89d50: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0xf8;
    *(uint8_t*)0x7fff001fed2e = 0x54;
    *(uint8_t*)0x7fff001fed2d = 0xf2;
    *(uint8_t*)0x7fff001fed2c = 0x6d;
    *(uint8_t*)0x7fff001fed2b = 0xdf;
    *(uint8_t*)0x7fff001fed2a = 0x24;
    *(uint8_t*)0x7fff001fed29 = 0xa8;
    *(uint64_t*)0x7fff001fed28 = v6481;

    // 0x140b89d68: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v6505;

    // 0x140b89d9b: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x77;
    *(uint8_t*)0x7fff001fedae = 0xe0;
    *(uint8_t*)0x7fff001fedad = 0x4e;
    *(uint8_t*)0x7fff001fedac = 0xf4;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0xe3;
    *(uint8_t*)0x7fff001feda9 = 0xf;
    *(uint64_t*)0x7fff001feda8 = v6576;

    // 0x140b89e52: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x5f;
    *(uint8_t*)0x7fff001fed46 = 0xff;
    *(uint8_t*)0x7fff001fed45 = 0xb1;
    *(uint8_t*)0x7fff001fed44 = 0x32;
    *(uint8_t*)0x7fff001fed43 = 0xf8;
    *(uint8_t*)0x7fff001fed42 = 0xee;
    *(uint8_t*)0x7fff001fed41 = 0xd7;
    *(uint64_t*)0x7fff001fed40 = v6787;

    // 0x140b89e70: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x4d;
    *(uint8_t*)0x7fff001fed4e = 0xe0;
    *(uint8_t*)0x7fff001fed4d = 0xf7;
    *(uint8_t*)0x7fff001fed4c = 0x7e;
    *(uint8_t*)0x7fff001fed4b = 0x77;
    *(uint8_t*)0x7fff001fed4a = 0x53;
    *(uint8_t*)0x7fff001fed49 = 0xca;
    *(uint64_t*)0x7fff001fed48 = v6827;

    // 0x140b89e95: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6870;

    // 0x140b89eb8: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6452;

    // 0x140b89ef0: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x82;
    *(uint8_t*)0x7fff001fed56 = 0x4c;
    *(uint8_t*)0x7fff001fed55 = 0xaa;
    *(uint8_t*)0x7fff001fed54 = 0x8c;
    *(uint8_t*)0x7fff001fed53 = 0x67;
    *(uint8_t*)0x7fff001fed52 = 0xb6;
    *(uint8_t*)0x7fff001fed51 = 0xf5;
    *(uint64_t*)0x7fff001fed50 = v6985;

    // 0x140b89f28: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7049;

    // 0x140b89f36: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = 0x18;
    *(uint8_t*)0x7fff001fece6 = 0x3a;
    *(uint8_t*)0x7fff001fece5 = 0xf3;
    *(uint8_t*)0x7fff001fece4 = 0x6d;
    *(uint8_t*)0x7fff001fece3 = 0xa4;
    *(uint8_t*)0x7fff001fece2 = 0xa2;
    *(uint8_t*)0x7fff001fece1 = 0x64;
    *(uint64_t*)0x7fff001fece0 = v7078;

    // 0x140b89f43: mov qword ptr [rbp - 0xc8], r13
    *(uint8_t*)0x7fff001fed6f = t389;
    *(uint8_t*)0x7fff001fed6e = t390;
    *(uint8_t*)0x7fff001fed6d = t391;
    *(uint8_t*)0x7fff001fed6c = t392;
    *(uint8_t*)0x7fff001fed6b = t393;
    *(uint8_t*)0x7fff001fed6a = t394;
    *(uint8_t*)0x7fff001fed69 = t395;
    *(uint64_t*)0x7fff001fed68 = v6868;

    // 0x140b8a004: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t396;
    *(uint8_t*)0x7fff001fed5e = t397;
    *(uint8_t*)0x7fff001fed5d = t398;
    *(uint8_t*)0x7fff001fed5c = t399;
    *(uint8_t*)0x7fff001fed5b = t400;
    *(uint8_t*)0x7fff001fed5a = t401;
    *(uint8_t*)0x7fff001fed59 = t402;
    *(uint64_t*)0x7fff001fed58 = v7192;

    // 0x140b8a071: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7444;

    // 0x140b8a091: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7479;

    // 0x140b8a0aa: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v7496;

    // 0x140b8a0d5: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v7519;

    // 0x140b8a117: mov qword ptr [rcx + r15], r11
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7578;

    // 0x140b8a11b: and r13d, r14d
    *(bytes<0>*)<sym> = t403;

    // 0x140b8a128: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t404;
    *(uint8_t*)0x7fff001fedb6 = t405;
    *(uint8_t*)0x7fff001fedb5 = t406;
    *(uint8_t*)0x7fff001fedb4 = t407;
    *(uint8_t*)0x7fff001fedb3 = t408;
    *(uint8_t*)0x7fff001fedb2 = t409;
    *(uint8_t*)0x7fff001fedb1 = t410;
    *(uint64_t*)0x7fff001fedb0 = v7610;

    // 0x140b8a17b: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7738;

    // 0x140b8a18a: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7765;

    // 0x140b8a233: mov qword ptr [rbp - 0x50], r10
    *(uint8_t*)0x7fff001fede7 = t411;
    *(uint8_t*)0x7fff001fede6 = t412;
    *(uint8_t*)0x7fff001fede5 = t413;
    *(uint8_t*)0x7fff001fede4 = t414;
    *(uint8_t*)0x7fff001fede3 = t415;
    *(uint8_t*)0x7fff001fede2 = t416;
    *(uint8_t*)0x7fff001fede1 = t417;
    *(uint64_t*)0x7fff001fede0 = v7961;

    // 0x140b8a23e: mov qword ptr [rcx], r10
    *(uint8_t*)0x7fff001fee47 = t411;
    *(uint8_t*)0x7fff001fee46 = t412;
    *(uint8_t*)0x7fff001fee45 = t413;
    *(uint8_t*)0x7fff001fee44 = t414;
    *(uint8_t*)0x7fff001fee43 = t415;
    *(uint8_t*)0x7fff001fee42 = t416;
    *(uint8_t*)0x7fff001fee41 = t417;
    *(uint64_t*)0x7fff001fee40 = v7961;

    // 0x140b8a241: mov qword ptr [rcx + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t418;
    *(uint8_t*)0x7fff001fee4e = t419;
    *(uint8_t*)0x7fff001fee4d = t420;
    *(uint8_t*)0x7fff001fee4c = t421;
    *(uint8_t*)0x7fff001fee4b = t422;
    *(uint8_t*)0x7fff001fee4a = t423;
    *(uint8_t*)0x7fff001fee49 = t424;
    *(uint64_t*)0x7fff001fee48 = v7863;

    // 0x140b8a256: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8016;

    // 0x140b8a290: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t425;
    *(uint8_t*)0x7fff001fedfe = t426;
    *(uint8_t*)0x7fff001fedfd = t427;
    *(uint8_t*)0x7fff001fedfc = t428;
    *(uint8_t*)0x7fff001fedfb = t429;
    *(uint8_t*)0x7fff001fedfa = t430;
    *(uint8_t*)0x7fff001fedf9 = t431;
    *(uint64_t*)0x7fff001fedf8 = v7592;

    // 0x140b8a29e: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t432;
    *(uint8_t*)0x7fff001fee76 = t433;
    *(uint8_t*)0x7fff001fee75 = t434;
    *(uint8_t*)0x7fff001fee74 = t435;
    *(uint8_t*)0x7fff001fee73 = t436;
    *(uint8_t*)0x7fff001fee72 = t437;
    *(uint8_t*)0x7fff001fee71 = t438;
    *(uint64_t*)0x7fff001fee70 = v8111;

    // 0x140b8a2c6: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t439;
    *(uint8_t*)0x7fff001fedce = t440;
    *(uint8_t*)0x7fff001fedcd = t441;
    *(uint8_t*)0x7fff001fedcc = t442;
    *(uint8_t*)0x7fff001fedcb = t443;
    *(uint8_t*)0x7fff001fedca = t444;
    *(uint8_t*)0x7fff001fedc9 = t445;
    *(uint64_t*)0x7fff001fedc8 = v8153;

    // 0x140b8a2d1: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t446;
    *(uint8_t*)0x7fff001fedbe = t447;
    *(uint8_t*)0x7fff001fedbd = t448;
    *(uint8_t*)0x7fff001fedbc = t449;
    *(uint8_t*)0x7fff001fedbb = t450;
    *(uint8_t*)0x7fff001fedba = t451;
    *(uint8_t*)0x7fff001fedb9 = t452;
    *(uint64_t*)0x7fff001fedb8 = v8162;

    // 0x140b8a2d8: mov qword ptr [r10 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t453;
    *(uint8_t*)0x7fff001fee8e = t454;
    *(uint8_t*)0x7fff001fee8d = t455;
    *(uint8_t*)0x7fff001fee8c = t456;
    *(uint8_t*)0x7fff001fee8b = t457;
    *(uint8_t*)0x7fff001fee8a = t458;
    *(uint8_t*)0x7fff001fee89 = t459;
    *(uint64_t*)0x7fff001fee88 = v8199;

    // 0x140b8a34d: mov qword ptr [r10 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
    *(uint64_t*)0x7fff001fee90 = v8331;

    // 0x140b8a369: mov qword ptr [r10 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t467;
    *(uint8_t*)0x7fff001feece = t468;
    *(uint8_t*)0x7fff001feecd = t469;
    *(uint8_t*)0x7fff001feecc = t470;
    *(uint8_t*)0x7fff001feecb = t471;
    *(uint8_t*)0x7fff001feeca = t472;
    *(uint8_t*)0x7fff001feec9 = t473;
    *(uint64_t*)0x7fff001feec8 = v8366;

    // 0x140b8a3aa: or ecx, eax
    *(bytes<0>*)<sym> = t474;

    // 0x140b8a3ac: cmp r12, rbx
    *(bytes<0>*)<sym> = v8421;

    // 0x140b8a3af: adc r14d, eax
    *(bytes<0>*)<sym> = t475;

    // 0x140b8a3b5: cmp r12, rdx
    *(bytes<0>*)<sym> = t476;

    // 0x140b8a3b8: sbb r14d, ecx
    *(bytes<0>*)<sym> = t477;

    // 0x140b8a3f5: or ecx, edi
    *(bytes<0>*)<sym> = t478;

    // 0x140b8a3f7: cmp r8, rax
    *(bytes<0>*)<sym> = v8546;

    // 0x140b8a3fa: adc r9d, edi
    *(bytes<0>*)<sym> = t479;

    // 0x140b8a400: cmp r8, rsi
    *(bytes<0>*)<sym> = t480;

    // 0x140b8a403: sbb r9d, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x140b8a43a: mov qword ptr [r15 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t482;
    *(uint8_t*)0x7fff001fef2e = t483;
    *(uint8_t*)0x7fff001fef2d = t484;
    *(uint8_t*)0x7fff001fef2c = t485;
    *(uint8_t*)0x7fff001fef2b = t486;
    *(uint8_t*)0x7fff001fef2a = t487;
    *(uint8_t*)0x7fff001fef29 = t488;
    *(uint64_t*)0x7fff001fef28 = v8682;

    // 0x140b8a50e: mov qword ptr [r14 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t489;
    *(uint8_t*)0x7fff001fef36 = t490;
    *(uint8_t*)0x7fff001fef35 = t491;
    *(uint8_t*)0x7fff001fef34 = t492;
    *(uint8_t*)0x7fff001fef33 = t493;
    *(uint8_t*)0x7fff001fef32 = t494;
    *(uint8_t*)0x7fff001fef31 = t495;
    *(uint64_t*)0x7fff001fef30 = v8921;

    // 0x140b8a54b: mov qword ptr [r14 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t496;
    *(uint8_t*)0x7fff001fef3e = t497;
    *(uint8_t*)0x7fff001fef3d = t498;
    *(uint8_t*)0x7fff001fef3c = t499;
    *(uint8_t*)0x7fff001fef3b = t500;
    *(uint8_t*)0x7fff001fef3a = t501;
    *(uint8_t*)0x7fff001fef39 = t502;
    *(uint64_t*)0x7fff001fef38 = v8997;

    // 0x140b8a61c: mov qword ptr [r12 + 0x108], rcx
    *(uint8_t*)0x7fff001fef4f = t503;
    *(uint8_t*)0x7fff001fef4e = t504;
    *(uint8_t*)0x7fff001fef4d = t505;
    *(uint8_t*)0x7fff001fef4c = t506;
    *(uint8_t*)0x7fff001fef4b = t507;
    *(uint8_t*)0x7fff001fef4a = t508;
    *(uint8_t*)0x7fff001fef49 = t509;
    *(uint64_t*)0x7fff001fef48 = v9207;

    // 0x140b8a644: mov qword ptr [r12 + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v9242;

    // 0x140b8a668: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t510;
    *(uint8_t*)0x7fff001fef96 = t511;
    *(uint8_t*)0x7fff001fef95 = t512;
    *(uint8_t*)0x7fff001fef94 = t513;
    *(uint8_t*)0x7fff001fef93 = t514;
    *(uint8_t*)0x7fff001fef92 = t515;
    *(uint8_t*)0x7fff001fef91 = t516;
    *(uint64_t*)0x7fff001fef90 = v9279;

    // 0x140b8a688: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t517;
    *(uint8_t*)0x7fff001fef9e = t518;
    *(uint8_t*)0x7fff001fef9d = t519;
    *(uint8_t*)0x7fff001fef9c = t520;
    *(uint8_t*)0x7fff001fef9b = t521;
    *(uint8_t*)0x7fff001fef9a = t522;
    *(uint8_t*)0x7fff001fef99 = t523;
    *(uint64_t*)0x7fff001fef98 = v9314;

    // 0x140b8a696: mov qword ptr [r12 + 0x170], rbx
    *(uint8_t*)0x7fff001fefb7 = t524;
    *(uint8_t*)0x7fff001fefb6 = t525;
    *(uint8_t*)0x7fff001fefb5 = t526;
    *(uint8_t*)0x7fff001fefb4 = t527;
    *(uint8_t*)0x7fff001fefb3 = t528;
    *(uint8_t*)0x7fff001fefb2 = t529;
    *(uint8_t*)0x7fff001fefb1 = t530;
    *(uint64_t*)0x7fff001fefb0 = v9341;

    // 0x140b8a715: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t531;
    *(uint8_t*)0x7fff001fefde = t532;
    *(uint8_t*)0x7fff001fefdd = t533;
    *(uint8_t*)0x7fff001fefdc = t534;
    *(uint8_t*)0x7fff001fefdb = t535;
    *(uint8_t*)0x7fff001fefda = t536;
    *(uint8_t*)0x7fff001fefd9 = t537;
    *(uint64_t*)0x7fff001fefd8 = v9488;

    // 0x140b8a76a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t538;
    *(uint8_t*)0x7fff001fefe6 = t539;
    *(uint8_t*)0x7fff001fefe5 = t540;
    *(uint8_t*)0x7fff001fefe4 = t541;
    *(uint8_t*)0x7fff001fefe3 = t542;
    *(uint8_t*)0x7fff001fefe2 = t543;
    *(uint8_t*)0x7fff001fefe1 = t544;
    *(uint64_t*)0x7fff001fefe0 = v9574;

    // 0x140b8a7bb: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9651;

    // 0x140b8a7d7: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v9680;

    // 0x14047afcc: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xaf;
    *(uint64_t*)0x7fff001fee38 = 0x14047afd1;

    // 0x14047afd9: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xaf;
    *(uint64_t*)0x7fff001feff8 = 0x14047afdd;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t545;
    *(uint8_t*)0x7fff001feff6 = t546;
    *(uint8_t*)0x7fff001feff5 = t547;
    *(uint8_t*)0x7fff001feff4 = t548;
    *(uint8_t*)0x7fff001feff3 = t549;
    *(uint8_t*)0x7fff001feff2 = t550;
    *(uint8_t*)0x7fff001feff1 = t551;
    *(uint64_t*)0x7fff001feff0 = v9921;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t552;
    *(uint8_t*)0x7fff001fefee = t553;
    *(uint8_t*)0x7fff001fefed = t554;
    *(uint8_t*)0x7fff001fefec = t555;
    *(uint8_t*)0x7fff001fefeb = t556;
    *(uint8_t*)0x7fff001fefea = t557;
    *(uint8_t*)0x7fff001fefe9 = t558;
    *(uint64_t*)0x7fff001fefe8 = v9929;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t559;
    *(uint8_t*)0x7fff001fefe6 = t560;
    *(uint8_t*)0x7fff001fefe5 = t561;
    *(uint8_t*)0x7fff001fefe4 = t562;
    *(uint8_t*)0x7fff001fefe3 = t563;
    *(uint8_t*)0x7fff001fefe2 = t564;
    *(uint8_t*)0x7fff001fefe1 = t565;
    *(uint64_t*)0x7fff001fefe0 = v9961;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t566;
    *(uint8_t*)0x7fff001fefde = t567;
    *(uint8_t*)0x7fff001fefdd = t568;
    *(uint8_t*)0x7fff001fefdc = t569;
    *(uint8_t*)0x7fff001fefdb = t570;
    *(uint8_t*)0x7fff001fefda = t571;
    *(uint8_t*)0x7fff001fefd9 = t572;
    *(uint64_t*)0x7fff001fefd8 = v9959;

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
    *(uint8_t*)0x0 = t573;
    *(uint8_t*)0x0 = t573;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t574;
    *(uint8_t*)0x0 = t574;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t575;
    *(uint8_t*)0x0 = t575;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t576;
    *(uint8_t*)0x0 = t576;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t577;
    *(uint8_t*)0x0 = t577;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t578;
    *(uint8_t*)0x0 = t578;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t579;
    *(uint8_t*)0x0 = t579;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t580;
    *(uint8_t*)0x0 = t580;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t581;
    *(uint8_t*)0x0 = t581;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t582;
    *(uint8_t*)0x0 = t582;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t583;
    *(uint8_t*)0x0 = t583;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t584;
    *(uint8_t*)0x0 = t584;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t585;
    *(uint8_t*)0x0 = t585;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t586;
    *(uint8_t*)0x0 = t586;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t587;
    *(uint8_t*)0x0 = t587;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t588;
    *(uint8_t*)0x0 = t588;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t589;
    *(uint8_t*)0x0 = t589;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t590;
    *(uint8_t*)0x0 = t590;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t591;
    *(uint8_t*)0x0 = t591;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t592;
    *(uint8_t*)0x0 = t592;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t593;
    *(uint8_t*)0x0 = t593;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t594;
    *(uint8_t*)0x0 = t594;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t595;
    *(uint8_t*)0x0 = t595;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t596;
    *(uint8_t*)0x0 = t596;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t597;
    *(uint8_t*)0x0 = t597;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t598;
    *(uint8_t*)0x0 = t598;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t599;
    *(uint8_t*)0x0 = t599;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t600;
    *(uint8_t*)0x0 = t600;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t601;
    *(uint8_t*)0x0 = t601;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t602;
    *(uint8_t*)0x0 = t602;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t603;
    *(uint8_t*)0x0 = t603;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t604;
    *(uint8_t*)0x0 = t604;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t605;
    *(uint8_t*)0x0 = t605;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t606;
    *(uint8_t*)0x0 = t606;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t607;
    *(uint8_t*)0x0 = t607;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t608;
    *(uint8_t*)0x0 = t608;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t609;
    *(uint8_t*)0x0 = t609;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t610;
    *(uint8_t*)0x0 = t610;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t611;
    *(uint8_t*)0x0 = t611;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t612;
    *(uint8_t*)0x0 = t612;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t613;
    *(uint8_t*)0x0 = t613;
```
