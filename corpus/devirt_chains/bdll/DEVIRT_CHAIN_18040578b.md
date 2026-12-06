# Devirtualized pseudocode — chain bdll_18040578b

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x18040578b` |
| seed | `0x57d3885e02b36af7` |
| insns_emulated | `1977` |
| expected_insns | `1916` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1803f26cb` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1709 |
| raw mem_writes | 2211 |
| stmts after lifting | 3920 |
| constant-only writes before fold | 2619 |
| constant-only writes after fold  | 2619 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 1332 |
| CSE duplicate RHS avoided | 12 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff5e0
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = -(v6493)
    t2 = (v6525 + v6493)
    t3 = (v6533 - v6525)
    t4 = (v6638 ^ v3456)
    t5 = (v6698 - v6691)
    t6 = (v6753 + v6691)
    t7 = (v7256 * v7258)
    t8 = (v7258 - v7249)
    t9 = (v7260 - v7249)
   t10 = (v7249 + v7272)
   t11 = (v7276 - v7272)
   t12 = -(v7325)
   t13 = (v7339 + v7325)
   t14 = -(v7343)
   t15 = concat(extract<63:8>(v7379), 0x1)
   t16 = zext<?>(v7434)
   t17 = concat(extract<63:8>(v7379), 0x9e)
   t18 = concat(extract<63:8>(v7379), 0x0)
   t19 = -(v7732)
   t20 = (v6691 - v7732)
   t21 = (v7748 - v7744)
   t22 = (v7732 + v7768)
   t23 = -(v7768)
   t24 = zext<?>(v9123)
   t25 = zext<?>(v9304)
   t26 = zext<?>(v9335)
   t27 = zext<?>(v9366)
   t28 = zext<?>(v9427)
   t29 = zext<?>(v9458)
   t30 = zext<?>(v9579)
   t31 = zext<?>(v9670)
   t32 = (v10398 ^ v10396)
   t33 = (v10400 * v10396)
   t34 = (v10411 >> 0x3c)
   t35 = (v10420 >> 0x20)
   t36 = (v10422 >> (zext<64>(extract<7:0>(v10413)) & 0x3f))
   t37 = (v10429 ^ v10407)
   t38 = (v10458 * v10396)
   t39 = (v10471 ^ v10469)
   t40 = (v10473 * v10469)
   t41 = (v10484 >> 0x3c)
   t42 = (v10493 >> 0x20)
   t43 = (v10495 >> (zext<64>(extract<7:0>(v10486)) & 0x3f))
   t44 = (v10502 ^ v10480)
   t45 = (v10509 * v10469)
   t46 = (v10465 ^ v10516)
   t47 = (v10529 ^ v10527)
   t48 = (v10531 * v10527)
   t49 = (v10542 >> 0x3c)
   t50 = (v10551 >> 0x20)
   t51 = (v10553 >> (zext<64>(extract<7:0>(v10544)) & 0x3f))
   t52 = (v10567 ^ v10520)
   t53 = (v10560 ^ v10538)
   t54 = (v10576 * v10527)
   t55 = (v10583 ^ v10516)
   t56 = (v10594 ^ v10587)
   t57 = (v10596 | v10569)
   t58 = (v10612 ^ v10610)
   t59 = (v10625 * v10610)
   t60 = (v10636 >> 0x3c)
   t61 = (v10645 >> 0x20)
   t62 = (v10647 >> (zext<64>(extract<7:0>(v10638)) & 0x3f))
   t63 = (v10654 ^ v10632)
   t64 = (v10661 * v10610)
   t65 = (v10668 ^ v10516)
   t66 = (v10679 ^ v10672)
   t67 = (v10681 | v10603)
   t68 = concat(0x0, ((v10808 == 1) ? 0x1 : 0x0))
   t69 = (v10378 ^ v10812)
   t70 = (v10814 * v10812)
   t71 = (v10825 >> 0x3c)
   t72 = (v10834 >> 0x20)
   t73 = (v10836 >> (zext<64>(extract<7:0>(v10827)) & 0x3f))
   t74 = zext<?>(v10852)
   t75 = (v10843 ^ v10821)
   t76 = (v10871 * v10812)
   t77 = (v10878 ^ v10516)
   t78 = (v10882 - v10889)
   t79 = (v10905 + v10897)
   t80 = (v10907 * v10853)
   t81 = (v10915 + v10889)
   t82 = (v11179 - v10945)
   t83 = (v11413 - v10945)
   t84 = (v11415 - v11202)
   t85 = (v11444 + v11423)
   t86 = (v11681 + v10945)
   t87 = (v11691 - v11683)
   t88 = (v11994 - v10945)
   t89 = (v12001 - v11202)
   t90 = (v12017 - v11714)
   t91 = (v12033 + v12025)
   t92 = (v11683 + v11781)
   t93 = (v12043 + v11714)
   t94 = (v12059 + v12051)
   t95 = concat(extract<63:8>(v12051), 0x0)
   t96 = (v12221 - v12223)
   t97 = (v12254 - v12223)
   t98 = (v12261 - v12248)
   t99 = (v12277 + v12269)
  t100 = (v12324 * v12332)
  t101 = (v12332 | v12297)
  t102 = (v12345 | v12338)
  t103 = (v12279 * v12338)
  t104 = (v12338 | v12244)
  t105 = (v12244 | v12363)
  t106 = (v12393 * v10714)
  t107 = (v12376 + v12248)
  t108 = (v12314 - v12334)
  t109 = (v12501 + v12493)
  t110 = (v12493 - v12513)
  t111 = (v12293 + v12517)
  t112 = (v12546 + v12423)
  t113 = (v12556 - v12423)
  t114 = -(v12423)
  t115 = (v12548 + v12574)
  t116 = (v12558 - v12574)
  t117 = (v12594 + v12578)
  t118 = (v12645 - v12643)
  t119 = (v12380 * v12647)
  t120 = (v12636 - v12643)
  t121 = (v12659 - v12655)
  t122 = (v12647 - v12655)
  t123 = (v12643 + v12655)
  t124 = (v12687 + v12675)
  t125 = (v12679 - v12675)
  t126 = (v12705 + v12689)
  t127 = -(v12643)
  t128 = (v12738 + v12643)
  t129 = (v12852 + v12844)
  t130 = (v12866 + v12334)
  t131 = (v12874 + v12513)
  t132 = (v12890 + v12862)
  t133 = (v12906 + v12898)
  t134 = (v12908 + v12073)
  t135 = extract<63:56>(v2059)
  t136 = extract<55:48>(v2059)
  t137 = extract<47:40>(v2059)
  t138 = extract<39:32>(v2059)
  t139 = extract<31:24>(v2059)
  t140 = extract<23:16>(v2059)
  t141 = extract<15:8>(v2059)
  t142 = extract<63:56>(v2050)
  t143 = extract<55:48>(v2050)
  t144 = extract<47:40>(v2050)
  t145 = extract<39:32>(v2050)
  t146 = extract<31:24>(v2050)
  t147 = extract<23:16>(v2050)
  t148 = extract<15:8>(v2050)
  t149 = extract<63:56>(v2056)
  t150 = extract<55:48>(v2056)
  t151 = extract<47:40>(v2056)
  t152 = extract<39:32>(v2056)
  t153 = extract<31:24>(v2056)
  t154 = extract<23:16>(v2056)
  t155 = extract<15:8>(v2056)
  t156 = extract<63:56>(v2048)
  t157 = extract<55:48>(v2048)
  t158 = extract<47:40>(v2048)
  t159 = extract<39:32>(v2048)
  t160 = extract<31:24>(v2048)
  t161 = extract<23:16>(v2048)
  t162 = extract<15:8>(v2048)
  t163 = extract<63:56>(v2049)
  t164 = extract<55:48>(v2049)
  t165 = extract<47:40>(v2049)
  t166 = extract<39:32>(v2049)
  t167 = extract<31:24>(v2049)
  t168 = extract<23:16>(v2049)
  t169 = extract<15:8>(v2049)
  t170 = extract<63:56>(v2055)
  t171 = extract<55:48>(v2055)
  t172 = extract<47:40>(v2055)
  t173 = extract<39:32>(v2055)
  t174 = extract<31:24>(v2055)
  t175 = extract<23:16>(v2055)
  t176 = extract<15:8>(v2055)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2051)
  t185 = extract<55:48>(v2051)
  t186 = extract<47:40>(v2051)
  t187 = extract<39:32>(v2051)
  t188 = extract<31:24>(v2051)
  t189 = extract<23:16>(v2051)
  t190 = extract<15:8>(v2051)
  t191 = extract<63:56>(v2247)
  t192 = extract<55:48>(v2247)
  t193 = extract<47:40>(v2247)
  t194 = extract<39:32>(v2247)
  t195 = extract<31:24>(v2247)
  t196 = extract<23:16>(v2247)
  t197 = extract<15:8>(v2247)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2057)
  t213 = extract<55:48>(v2057)
  t214 = extract<47:40>(v2057)
  t215 = extract<39:32>(v2057)
  t216 = extract<31:24>(v2057)
  t217 = extract<23:16>(v2057)
  t218 = extract<15:8>(v2057)
  t219 = extract<63:56>(v3301)
  t220 = extract<55:48>(v3301)
  t221 = extract<47:40>(v3301)
  t222 = extract<39:32>(v3301)
  t223 = extract<31:24>(v3301)
  t224 = extract<23:16>(v3301)
  t225 = extract<15:8>(v3301)
  t226 = extract<63:56>(v3376)
  t227 = extract<55:48>(v3376)
  t228 = extract<47:40>(v3376)
  t229 = extract<39:32>(v3376)
  t230 = extract<31:24>(v3376)
  t231 = extract<23:16>(v3376)
  t232 = extract<15:8>(v3376)
  t233 = extract<63:56>(v3389)
  t234 = extract<55:48>(v3389)
  t235 = extract<47:40>(v3389)
  t236 = extract<39:32>(v3389)
  t237 = extract<31:24>(v3389)
  t238 = extract<23:16>(v3389)
  t239 = extract<15:8>(v3389)
  t240 = extract<63:56>(v3402)
  t241 = extract<55:48>(v3402)
  t242 = extract<47:40>(v3402)
  t243 = extract<39:32>(v3402)
  t244 = extract<31:24>(v3402)
  t245 = extract<23:16>(v3402)
  t246 = extract<15:8>(v3402)
  t247 = extract<63:56>(v3417)
  t248 = extract<55:48>(v3417)
  t249 = extract<47:40>(v3417)
  t250 = extract<39:32>(v3417)
  t251 = extract<31:24>(v3417)
  t252 = extract<23:16>(v3417)
  t253 = extract<15:8>(v3417)
  t254 = extract<63:56>(v3443)
  t255 = extract<55:48>(v3443)
  t256 = extract<47:40>(v3443)
  t257 = extract<39:32>(v3443)
  t258 = extract<31:24>(v3443)
  t259 = extract<23:16>(v3443)
  t260 = extract<15:8>(v3443)
  t261 = extract<63:56>(v3456)
  t262 = extract<55:48>(v3456)
  t263 = extract<47:40>(v3456)
  t264 = extract<39:32>(v3456)
  t265 = extract<31:24>(v3456)
  t266 = extract<23:16>(v3456)
  t267 = extract<15:8>(v3456)
  t268 = extract<63:56>(v3508)
  t269 = extract<55:48>(v3508)
  t270 = extract<47:40>(v3508)
  t271 = extract<39:32>(v3508)
  t272 = extract<31:24>(v3508)
  t273 = extract<23:16>(v3508)
  t274 = extract<15:8>(v3508)
  t275 = extract<63:56>(v6608)
  t276 = extract<55:48>(v6608)
  t277 = extract<47:40>(v6608)
  t278 = extract<39:32>(v6608)
  t279 = extract<31:24>(v6608)
  t280 = extract<23:16>(v6608)
  t281 = extract<15:8>(v6608)
  t282 = extract<63:56>(v6757)
  t283 = extract<55:48>(v6757)
  t284 = extract<47:40>(v6757)
  t285 = extract<39:32>(v6757)
  t286 = extract<31:24>(v6757)
  t287 = extract<23:16>(v6757)
  t288 = extract<15:8>(v6757)
  t289 = extract<63:56>(v7306)
  t290 = extract<55:48>(v7306)
  t291 = extract<47:40>(v7306)
  t292 = extract<39:32>(v7306)
  t293 = extract<31:24>(v7306)
  t294 = extract<23:16>(v7306)
  t295 = extract<15:8>(v7306)
  t296 = extract<31:0>(v7427)
  t297 = extract<63:56>(v8531)
  t298 = extract<55:48>(v8531)
  t299 = extract<47:40>(v8531)
  t300 = extract<39:32>(v8531)
  t301 = extract<31:24>(v8531)
  t302 = extract<23:16>(v8531)
  t303 = extract<15:8>(v8531)
  t304 = extract<63:56>(v8544)
  t305 = extract<55:48>(v8544)
  t306 = extract<47:40>(v8544)
  t307 = extract<39:32>(v8544)
  t308 = extract<31:24>(v8544)
  t309 = extract<23:16>(v8544)
  t310 = extract<15:8>(v8544)
  t311 = extract<63:56>(v8557)
  t312 = extract<55:48>(v8557)
  t313 = extract<47:40>(v8557)
  t314 = extract<39:32>(v8557)
  t315 = extract<31:24>(v8557)
  t316 = extract<23:16>(v8557)
  t317 = extract<15:8>(v8557)
  t318 = extract<63:56>(v7399)
  t319 = extract<55:48>(v7399)
  t320 = extract<47:40>(v7399)
  t321 = extract<39:32>(v7399)
  t322 = extract<31:24>(v7399)
  t323 = extract<23:16>(v7399)
  t324 = extract<15:8>(v7399)
  t325 = extract<63:56>(v7796)
  t326 = extract<55:48>(v7796)
  t327 = extract<47:40>(v7796)
  t328 = extract<39:32>(v7796)
  t329 = extract<31:24>(v7796)
  t330 = extract<23:16>(v7796)
  t331 = extract<15:8>(v7796)
  t332 = concat(v2543, v2544, v2545, v2546, v2547, v2548, v2549, v2550, v8606, v8607, v8608, v8609, v8610, v8611, v8612, v8613)
  t333 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t334 = concat(v8571, v8572, v8573, v8574, v8575, v8576, v8577, v8578, v2357, v2358, v2359, v2360, v2361, v2362, v2363, v2364)
  t335 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v8560, v8561, v8562, v8563, v8564, v8565, v8566, v8567)
  t336 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v2305, v2306, v2307, v2308, v2309, v2310, v2311, v2312)
  t337 = concat(v8547, v8548, v8549, v8550, v8551, v8552, v8553, v8554, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t338 = concat(v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t339 = concat(v8534, v8535, v8536, v8537, v8538, v8539, v8540, v8541, v8521, v8522, v8523, v8524, v8525, v8526, v8527, v8528)
  t340 = extract<63:56>(v8883)
  t341 = extract<55:48>(v8883)
  t342 = extract<47:40>(v8883)
  t343 = extract<39:32>(v8883)
  t344 = extract<31:24>(v8883)
  t345 = extract<23:16>(v8883)
  t346 = extract<15:8>(v8883)
  t347 = extract<63:56>(v10378)
  t348 = extract<55:48>(v10378)
  t349 = extract<47:40>(v10378)
  t350 = extract<39:32>(v10378)
  t351 = extract<31:24>(v10378)
  t352 = extract<23:16>(v10378)
  t353 = extract<15:8>(v10378)
  t354 = extract<63:56>(v10714)
  t355 = extract<55:48>(v10714)
  t356 = extract<47:40>(v10714)
  t357 = extract<39:32>(v10714)
  t358 = extract<31:24>(v10714)
  t359 = extract<23:16>(v10714)
  t360 = extract<15:8>(v10714)
  t361 = (extract<31:0>(v10850) & 0x1)
  t362 = extract<63:56>(v10853)
  t363 = extract<55:48>(v10853)
  t364 = extract<47:40>(v10853)
  t365 = extract<39:32>(v10853)
  t366 = extract<31:24>(v10852)
  t367 = extract<23:16>(v10852)
  t368 = extract<15:8>(v10852)
  t369 = extract<63:56>(v11202)
  t370 = extract<55:48>(v11202)
  t371 = extract<47:40>(v11202)
  t372 = extract<39:32>(v11202)
  t373 = extract<31:24>(v11202)
  t374 = extract<23:16>(v11202)
  t375 = extract<15:8>(v11202)
  t376 = extract<63:56>(v11807)
  t377 = extract<55:48>(v11807)
  t378 = extract<47:40>(v11807)
  t379 = extract<39:32>(v11807)
  t380 = extract<31:24>(v11807)
  t381 = extract<23:16>(v11807)
  t382 = extract<15:8>(v11807)
  t383 = extract<63:56>(v11820)
  t384 = extract<55:48>(v11820)
  t385 = extract<47:40>(v11820)
  t386 = extract<39:32>(v11820)
  t387 = extract<31:24>(v11820)
  t388 = extract<23:16>(v11820)
  t389 = extract<15:8>(v11820)
  t390 = extract<63:56>(v11833)
  t391 = extract<55:48>(v11833)
  t392 = extract<47:40>(v11833)
  t393 = extract<39:32>(v11833)
  t394 = extract<31:24>(v11833)
  t395 = extract<23:16>(v11833)
  t396 = extract<15:8>(v11833)
  t397 = extract<63:56>(v11846)
  t398 = extract<55:48>(v11846)
  t399 = extract<47:40>(v11846)
  t400 = extract<39:32>(v11846)
  t401 = extract<31:24>(v11846)
  t402 = extract<23:16>(v11846)
  t403 = extract<15:8>(v11846)
  t404 = extract<63:56>(v12073)
  t405 = extract<55:48>(v12073)
  t406 = extract<47:40>(v12073)
  t407 = extract<39:32>(v12073)
  t408 = extract<31:24>(v12073)
  t409 = extract<23:16>(v12073)
  t410 = extract<15:8>(v12073)
  t411 = extract<63:56>(v12081)
  t412 = extract<55:48>(v12081)
  t413 = extract<47:40>(v12081)
  t414 = extract<39:32>(v12081)
  t415 = extract<31:24>(v12081)
  t416 = extract<23:16>(v12081)
  t417 = extract<15:8>(v12081)
  t418 = extract<63:56>(v12177)
  t419 = extract<55:48>(v12177)
  t420 = extract<47:40>(v12177)
  t421 = extract<39:32>(v12177)
  t422 = extract<31:24>(v12177)
  t423 = extract<23:16>(v12177)
  t424 = extract<15:8>(v12177)
  t425 = extract<63:56>(v12225)
  t426 = extract<55:48>(v12225)
  t427 = extract<47:40>(v12225)
  t428 = extract<39:32>(v12225)
  t429 = extract<31:24>(v12225)
  t430 = extract<23:16>(v12225)
  t431 = extract<15:8>(v12225)
  t432 = extract<63:56>(v12356)
  t433 = extract<55:48>(v12356)
  t434 = extract<47:40>(v12356)
  t435 = extract<39:32>(v12356)
  t436 = extract<31:24>(v12356)
  t437 = extract<23:16>(v12356)
  t438 = extract<15:8>(v12356)
  t439 = extract<63:56>(v12404)
  t440 = extract<55:48>(v12404)
  t441 = extract<47:40>(v12404)
  t442 = extract<39:32>(v12404)
  t443 = extract<31:24>(v12404)
  t444 = extract<23:16>(v12404)
  t445 = extract<15:8>(v12404)
  t446 = extract<63:56>(v12598)
  t447 = extract<55:48>(v12598)
  t448 = extract<47:40>(v12598)
  t449 = extract<39:32>(v12598)
  t450 = extract<31:24>(v12598)
  t451 = extract<23:16>(v12598)
  t452 = extract<15:8>(v12598)
  t453 = extract<63:56>(v12709)
  t454 = extract<55:48>(v12709)
  t455 = extract<47:40>(v12709)
  t456 = extract<39:32>(v12709)
  t457 = extract<31:24>(v12709)
  t458 = extract<23:16>(v12709)
  t459 = extract<15:8>(v12709)
  t460 = extract<63:56>(v12742)
  t461 = extract<55:48>(v12742)
  t462 = extract<47:40>(v12742)
  t463 = extract<39:32>(v12742)
  t464 = extract<31:24>(v12742)
  t465 = extract<23:16>(v12742)
  t466 = extract<15:8>(v12742)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1815e4429: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180429c45: mov rbp, rsp
    rbp = v2783;

    // 0x180429c4f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180429c5a: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2729;

    // 0x180429c6a: mov rcx, rdx
    rcx = v2818;

    // 0x180429c6d: mov r8, rdx
    r8 = v2818;

    // 0x180429c7e: mov rsi, rcx
    rsi = v2857;

    // 0x180429c88: mov rdi, r8
    rdi = v2831;

    // 0x180429cba: mov rax, r8
    rax = v2831;

    // 0x180429cc4: mov rcx, r8
    rcx = v2948;

    // 0x180429ccb: mov r9, r8
    r9 = v2948;

    // 0x180429cd2: shr r9, cl
    r9 = v2963;

    // 0x180429ce9: mov rdi, rax
    rdi = v2939;

    // 0x180429cec: mov r13, rax
    r13 = v2939;

    // 0x180429cf6: mov rcx, rdi
    rcx = v3008;

    // 0x180429cfd: mov r8, rdi
    r8 = v3008;

    // 0x180429d0e: mov rax, r9
    rax = v2991;

    // 0x180429d2b: mov r8, r13
    r8 = v2999;

    // 0x180429d35: mov rcx, r8
    rcx = v3077;

    // 0x180429d3c: mov r9, r8
    r9 = v3077;

    // 0x180429d74: mov r8, r13
    r8 = v2999;

    // 0x180429d7e: mov rcx, r8
    rcx = v3171;

    // 0x180429d85: mov r9, r8
    r9 = v3171;

    // 0x180429dc5: mov rax, qword ptr [r12 + 0x1a0]
    rax = v2744;

    // 0x180429df5: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x180429e05: mov r8, r15
    r8 = v3314;

    // 0x180429e0b: add rdx, rcx
    rdx = v2977;

    // 0x180429e0e: sub r8, rcx
    r8 = v3318;

    // 0x180429e11: imul r8, rdi
    r8 = v3334;

    // 0x180429e23: mov r14, qword ptr [r12 + 0x50]
    r14 = v2234;

    // 0x180429e2f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x180429e3b: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180429e47: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180429e56: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2398;

    // 0x180429e5e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180429e7c: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x180429e8b: mov rsi, qword ptr [r12 + 0x138]
    rsi = v2053;

    // 0x180429eb5: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x180429ec4: mov rsi, qword ptr [r12 + 0x178]
    rsi = v2057;

    // 0x180429f0c: mov rdx, r15
    rdx = v3314;

    // 0x180429f12: mov r9, rdx
    r9 = v3583;

    // 0x180429f36: add r8, r10
    r8 = v3626;

    // 0x180429f43: mov rbx, rax
    rbx = v3264;

    // 0x180429f71: mov r10, rdx
    r10 = v3583;

    // 0x180429f8b: add r8, r11
    r8 = v3709;

    // 0x180429fab: mov r10, rdx
    r10 = v3583;

    // 0x180429fc5: add r8, r11
    r8 = v3762;

    // 0x180429fea: mov r10, rdx
    r10 = v3583;

    // 0x18042a004: add r8, r11
    r8 = v3826;

    // 0x18042a029: mov r10, rdx
    r10 = v3583;

    // 0x18042a043: add r8, r11
    r8 = v3890;

    // 0x18042a065: mov r10, rdx
    r10 = v3583;

    // 0x18042a07f: add r8, r11
    r8 = v3954;

    // 0x18042a0a4: mov r10, rdx
    r10 = v3583;

    // 0x18042a0be: add r8, r11
    r8 = v4018;

    // 0x18042a0e5: add r10, r11
    r10 = v4065;

    // 0x18042a10c: imul r11, rdi
    r11 = v4108;

    // 0x18042a110: mov rdx, r14
    rdx = v3363;

    // 0x18042a16a: imul rcx, rdi
    rcx = v4206;

    // 0x18042a189: mov rsi, r13
    rsi = v2999;

    // 0x18042a18c: mov r12, r13
    r12 = v2999;

    // 0x18042a196: mov rcx, r12
    rcx = v4294;

    // 0x18042a19d: mov r9, r12
    r9 = v4294;

    // 0x18042a1c5: mov r15, r13
    r15 = v2999;

    // 0x18042a1cf: mov rcx, r15
    rcx = v4355;

    // 0x18042a1d6: mov rax, r15
    rax = v4355;

    // 0x18042a1e3: mov rdx, rax
    rdx = v4384;

    // 0x18042a1f7: mov rcx, r13
    rcx = v4402;

    // 0x18042a1fe: mov r15, r13
    r15 = v4402;

    // 0x18042a220: mov r12, rsi
    r12 = v4283;

    // 0x18042a22a: mov rcx, r12
    rcx = v4464;

    // 0x18042a231: mov r13, r12
    r13 = v4464;

    // 0x18042a25f: mov rax, qword ptr [rbp - 0x20]
    rax = v3568;

    // 0x18042a263: mov r14, qword ptr [rbp - 0x10]
    r14 = v4168;

    // 0x18042a2a9: mov rax, rsi
    rax = v4283;

    // 0x18042a2ba: mov rcx, rax
    rcx = v4640;

    // 0x18042a2c1: mov r13, rax
    r13 = v4640;

    // 0x18042a2f4: mov rdx, rax
    rdx = v4711;

    // 0x18042a30f: mov rcx, rsi
    rcx = v4740;

    // 0x18042a316: mov r15, rsi
    r15 = v4740;

    // 0x18042a343: sub r9, r14
    r9 = v4789;

    // 0x18042a358: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3972;

    // 0x18042a35f: mov r12, rdx
    r12 = v4826;

    // 0x18042a362: xor r12, r15
    r12 = v4824;

    // 0x18042a369: mov rcx, r12
    rcx = v4837;

    // 0x18042a370: mov rax, r12
    rax = v4837;

    // 0x18042a37a: add r9, r14
    r9 = v4808;

    // 0x18042a38e: mov r12, rdx
    r12 = v4826;

    // 0x18042a391: mov r13, rdx
    r13 = v4826;

    // 0x18042a394: xor r12, r14
    r12 = v4885;

    // 0x18042a39b: mov rcx, r12
    rcx = v4898;

    // 0x18042a3a2: mov r15, r12
    r15 = v4898;

    // 0x18042a3bd: mov rsi, rbx
    rsi = v3644;

    // 0x18042a3c0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3299;

    // 0x18042a3d4: sub rdx, r9
    rdx = v4975;

    // 0x18042a3d7: imul rdx, rcx
    rdx = v4977;

    // 0x18042a3db: mov r14, rdx
    r14 = v4985;

    // 0x18042a3fc: mov rdi, r13
    rdi = v4889;

    // 0x18042a3ff: mov rax, r13
    rax = v4889;

    // 0x18042a402: xor rax, rdx
    rax = v5011;

    // 0x18042a409: mov rcx, rax
    rcx = v5024;

    // 0x18042a410: mov r13, rax
    r13 = v5024;

    // 0x18042a445: mov r12, rdi
    r12 = v5013;

    // 0x18042a448: xor r12, rdx
    r12 = v5093;

    // 0x18042a44f: mov rcx, r12
    rcx = v5104;

    // 0x18042a456: mov r13, r12
    r13 = v5104;

    // 0x18042a467: mov rdx, rbx
    rdx = v4955;

    // 0x18042a4a8: mov rax, qword ptr [rbp - 0x10]
    rax = v4533;

    // 0x18042a4b3: mov r8, rcx
    r8 = v5211;

    // 0x18042a4c7: xor rdi, rdx
    rdi = v5221;

    // 0x18042a4ce: mov rcx, rdi
    rcx = v5230;

    // 0x18042a4d5: mov r10, rdi
    r10 = v5230;

    // 0x18042a4e2: mov rbx, r8
    rbx = v5259;

    // 0x18042a4fa: mov rax, r10
    rax = v5290;

    // 0x18042a4fd: sub rax, r9
    rax = v5308;

    // 0x18042a50d: mov r10, r13
    r10 = v5209;

    // 0x18042a510: xor r10, rdx
    r10 = v5326;

    // 0x18042a517: mov rcx, r10
    rcx = v5337;

    // 0x18042a51e: mov r8, r10
    r8 = v5337;

    // 0x18042a546: mov rdx, r13
    rdx = v5209;

    // 0x18042a549: xor rdx, rax
    rdx = v5387;

    // 0x18042a550: mov rcx, rdx
    rcx = v5398;

    // 0x18042a557: mov r11, rdx
    r11 = v5398;

    // 0x18042a582: mov r8, r13
    r8 = v5209;

    // 0x18042a585: xor r8, rdx
    r8 = v5454;

    // 0x18042a58c: mov rcx, r8
    rcx = v5465;

    // 0x18042a593: mov r10, r8
    r10 = v5465;

    // 0x18042a5b8: mov r15, rsi
    r15 = v4953;

    // 0x18042a5c5: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3568;

    // 0x18042a5cc: lea r8, [r14 + rdi]
    r8 = v4989;

    // 0x18042a5d4: mov r10, r14
    r10 = v4989;

    // 0x18042a5db: add r8, r9
    r8 = v5549;

    // 0x18042a60a: mov rbx, r13
    rbx = v5209;

    // 0x18042a60d: xor rbx, rdx
    rbx = v5630;

    // 0x18042a614: mov rcx, rbx
    rcx = v5641;

    // 0x18042a61b: mov r12, rbx
    r12 = v5641;

    // 0x18042a641: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4243;

    // 0x18042a645: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4548;

    // 0x18042a650: mov r8, rdx
    r8 = v5718;

    // 0x18042a65d: mov rsi, r13
    rsi = v5209;

    // 0x18042a660: xor rsi, rdx
    rsi = v5722;

    // 0x18042a667: mov rcx, rsi
    rcx = v5733;

    // 0x18042a66e: mov rbx, rsi
    rbx = v5733;

    // 0x18042a68c: sub rbx, r9
    rbx = v5793;

    // 0x18042a692: sub rbx, rdi
    rbx = v5808;

    // 0x18042a695: sub rbx, r14
    rbx = v5816;

    // 0x18042a6b9: mov r9, r13
    r9 = v5209;

    // 0x18042a6d8: mov rdi, r9
    rdi = v5865;

    // 0x18042a6ea: mov r15, r12
    r15 = v5716;

    // 0x18042a72a: or r13, rdi
    r13 = v6037;

    // 0x18042a736: mov rdi, r9
    rdi = v5865;

    // 0x18042a73d: mov r9, r15
    r9 = v5946;

    // 0x18042a78f: or r13, rax
    r13 = v6181;

    // 0x18042a79f: mov rsi, r13
    rsi = v6220;

    // 0x18042a7bd: mov rcx, r13
    rcx = v6220;

    // 0x18042a7f9: mov rax, qword ptr [rbp - 0x58]
    rax = v5575;

    // 0x18042a7fd: add rax, r14
    rax = v6383;

    // 0x18042a800: add rax, r10
    rax = v6385;

    // 0x18042a803: mov rdx, rax
    rdx = v6393;

    // 0x18042a813: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4866;

    // 0x18042a817: add rdx, qword ptr [rbp - 0xd8]
    rdx = v2805;

    // 0x18042a822: add rdx, r14
    rdx = v6423;

    // 0x18042a825: add rdx, r10
    rdx = v6431;

    // 0x18042a828: mov rsi, rdx
    rsi = v6439;

    // 0x18042a842: mov r9, rcx
    r9 = v6461;

    // 0x18042a845: add rdx, rax
    rdx = v6451;

    // 0x18042a84c: mov rcx, qword ptr [rbp - 0x70]
    rcx = v3301;

    // 0x18042a850: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3908;

    // 0x18042a854: sub rdx, rcx
    rdx = t1;

    // 0x18042a857: mov rax, qword ptr [rbp - 0x18]
    rax = v4957;

    // 0x18042a85b: or rax, qword ptr [rbp - 0x40]
    rax = v6505;

    // 0x18042a863: imul rdx, rax
    rdx = v6497;

    // 0x18042a867: mov r8, qword ptr [rbp - 0xb8]
    r8 = v5716;

    // 0x18042a86e: mov rsi, r8
    rsi = v6529;

    // 0x18042a871: sub rsi, rcx
    rsi = t1;

    // 0x18042a874: lea rax, [rdx + rcx]
    rax = t2;

    // 0x18042a878: sub rsi, rdx
    rsi = t3;

    // 0x18042a87b: mov rdi, qword ptr [rbp - 0x30]
    rdi = v5764;

    // 0x18042a87f: mov rdx, rdi
    rdx = v6551;

    // 0x18042a882: or rdx, qword ptr [rbp - 0x10]
    rdx = v5604;

    // 0x18042a88a: mov rcx, r9
    rcx = v6472;

    // 0x18042a891: or rcx, rdx
    rcx = v6555;

    // 0x18042a89c: add rsi, rax
    rsi = v6541;

    // 0x18042a8ce: mov rsi, rax
    rsi = v6657;

    // 0x18042a8d1: mov rdx, r13
    rdx = v6220;

    // 0x18042a8df: xor r15, qword ptr [rbp - 0x48]
    r15 = t4;

    // 0x18042a8e3: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3376;

    // 0x18042a8ea: sub rcx, r15
    rcx = t5;

    // 0x18042a8fb: or r10, rdi
    r10 = v6719;

    // 0x18042a8fe: mov rdi, r9
    rdi = v6472;

    // 0x18042a901: or rdi, r10
    rdi = v6726;

    // 0x18042a908: imul rcx, rdi
    rcx = v6700;

    // 0x18042a90c: add rcx, r15
    rcx = t6;

    // 0x18042a985: mov r8, r13
    r8 = v6220;

    // 0x18042a9cb: mov rax, r8
    rax = v7091;

    // 0x18042aa43: mov rax, qword ptr [rbp - 0x80]
    rax = v3389;

    // 0x18042aa47: imul rsi, rax
    rsi = t7;

    // 0x18042aa4b: sub rax, rcx
    rax = t8;

    // 0x18042aa4e: imul rax, r10
    rax = v7264;

    // 0x18042aa52: sub rsi, rcx
    rsi = t9;

    // 0x18042aa55: add rcx, rax
    rcx = t10;

    // 0x18042aa58: sub rsi, rax
    rsi = t11;

    // 0x18042aa5b: mov r14, qword ptr [rbp - 0x28]
    r14 = v6472;

    // 0x18042aa63: add rsi, rcx
    rsi = v7284;

    // 0x18042aa6a: mov rax, qword ptr [rbp - 0x140]
    rax = v3402;

    // 0x18042aa71: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v5865;

    // 0x18042aa78: sub rcx, rax
    rcx = t12;

    // 0x18042aa7b: mov r10, qword ptr [rbp - 0x18]
    r10 = v6507;

    // 0x18042aa7f: imul rcx, r10
    rcx = v7329;

    // 0x18042aa83: add rcx, rax
    rcx = t13;

    // 0x18042aa86: mov rax, r13
    rax = v6220;

    // 0x18042aa89: sub rax, rcx
    rax = t14;

    // 0x18042aa9f: sub r12, rcx
    r12 = t14;

    // 0x18042aaa2: add rcx, rax
    rcx = v7343;

    // 0x18042aaa5: sub r12, rax
    r12 = v7371;

    // 0x18042aaac: add r12, rcx
    r12 = v7379;

    // 0x18042aaaf: mov cl, byte ptr [rbp - 2]
    rcx = t15;

    // 0x18042aab2: or cl, byte ptr [rbp - 3]
    rcx = t15;

    // 0x18042aabd: or cl, dl
    rcx = t15;

    // 0x18042aabf: mov edx, ecx
    rdx = t16;

    // 0x18042aac1: mov cl, byte ptr [rbp - 0x38]
    rcx = t17;

    // 0x18042aac4: or cl, al
    rcx = t17;

    // 0x18042aac6: and cl, dl
    rcx = t18;

    // 0x18042aacb: mov rsi, rax
    rsi = v7453;

    // 0x18042aace: or rsi, qword ptr [rbp - 0x58]
    rsi = v6586;

    // 0x18042aad6: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3417;

    // 0x18042aadd: mov rdx, qword ptr [rbp - 0x130]
    rdx = v3780;

    // 0x18042aae4: sub rcx, rdx
    rcx = v7475;

    // 0x18042aaeb: add rcx, rdx
    rcx = v7477;

    // 0x18042aafe: mov r8, qword ptr [rbp - 0x158]
    r8 = v3430;

    // 0x18042ab05: mov r13, qword ptr [rbp - 0x100]
    r13 = v5179;

    // 0x18042ab0f: imul r13, r10
    r13 = v7518;

    // 0x18042ab25: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6268;

    // 0x18042ab37: mov rbx, rdi
    rbx = v7560;

    // 0x18042ab3a: mov rdi, rdx
    rdi = v7577;

    // 0x18042ab6c: and rsi, rdx
    rsi = v7596;

    // 0x18042ab76: sub rsi, r8
    rsi = v7647;

    // 0x18042ab7c: mov rbx, qword ptr [rbp - 0x10]
    rbx = v5604;

    // 0x18042ab84: add r8, rsi
    r8 = v7681;

    // 0x18042ab87: add rsi, r13
    rsi = v7526;

    // 0x18042ab8d: mov rcx, r14
    rcx = v7300;

    // 0x18042ab90: mov r13, qword ptr [rbp - 0x30]
    r13 = v5764;

    // 0x18042ab94: or rcx, r13
    rcx = v7711;

    // 0x18042ab9b: add rsi, r8
    rsi = v7685;

    // 0x18042ab9e: mov rdx, qword ptr [rbp - 0x168]
    rdx = v3443;

    // 0x18042aba5: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3972;

    // 0x18042abac: sub rdi, rdx
    rdi = t19;

    // 0x18042abaf: imul rdi, r10
    rdi = v7736;

    // 0x18042abb3: sub r15, rdx
    r15 = t20;

    // 0x18042abb6: sub r15, rdi
    r15 = t21;

    // 0x18042abbd: add r15, rdi
    r15 = v7744;

    // 0x18042abc0: add rdx, r15
    rdx = t22;

    // 0x18042abc3: neg r15
    r15 = t23;

    // 0x18042abca: add r15, rdx
    r15 = v7776;

    // 0x18042abcd: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3456;

    // 0x18042abd1: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5194;

    // 0x18042abd8: sub rcx, rdx
    rcx = v7804;

    // 0x18042abdb: mov r10, qword ptr [rbp - 0x38]
    r10 = v7457;

    // 0x18042abe3: add rcx, rdx
    rcx = v7806;

    // 0x18042abf4: mov rbx, qword ptr [rbp - 0x178]
    rbx = v3482;

    // 0x18042abfb: sub rbx, rcx
    rbx = v7845;

    // 0x18042ac03: mov rdx, qword ptr [rbp - 0x180]
    rdx = v3469;

    // 0x18042ac0a: sbb rdx, rdi
    rdx = v7857;

    // 0x18042ac0d: mov r8, qword ptr [rbp - 0x20]
    r8 = v3568;

    // 0x18042ac18: or rax, r8
    rax = v7869;

    // 0x18042ac1b: or rax, r13
    rax = v7711;

    // 0x18042ac1e: or rax, r14
    rax = v7300;

    // 0x18042ac25: mov r8, rdx
    r8 = v7897;

    // 0x18042ac2b: add rdx, r8
    rdx = v7901;

    // 0x18042ac2e: add rax, rcx
    rax = v7843;

    // 0x18042ac3c: mov rax, qword ptr [rbp - 0x68]
    rax = v6794;

    // 0x18042ac40: or rax, r9
    rax = v7943;

    // 0x18042ac54: or rcx, r11
    rcx = v7968;

    // 0x18042ac57: mov rax, qword ptr [rbp - 0xa0]
    rax = v3495;

    // 0x18042ac5e: sub rax, rcx
    rax = v7982;

    // 0x18042ac66: add rax, rcx
    rax = v7975;

    // 0x18042ac70: mov rax, qword ptr [rbp - 0xa8]
    rax = v3508;

    // 0x18042ac77: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3844;

    // 0x18042ac7e: sub rax, rdi
    rax = v8015;

    // 0x18042ac85: add rax, rdi
    rax = v8017;

    // 0x18042ac99: mov r13, qword ptr [rbp - 0x118]
    r13 = v4283;

    // 0x18042aca0: mov r11, r13
    r11 = v8052;

    // 0x18042acaa: mov rcx, r11
    rcx = v8063;

    // 0x18042acb1: mov r10, r11
    r10 = v8063;

    // 0x18042acbb: mov rdi, r13
    rdi = v8052;

    // 0x18042accf: mov rcx, r13
    rcx = v8103;

    // 0x18042acd6: mov rbx, r13
    rbx = v8103;

    // 0x18042ad08: mov rax, qword ptr [rbp - 0x88]
    rax = v4953;

    // 0x18042ad22: mov r11, qword ptr [rbp - 0x120]
    r11 = v4711;

    // 0x18042ad2d: add rdi, r8
    rdi = v8174;

    // 0x18042ad40: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3232;

    // 0x18042ad4b: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5716;

    // 0x18042ad55: sub rbx, r8
    rbx = v8239;

    // 0x18042ad5b: mov r14, qword ptr [rbp - 0x18]
    r14 = v6507;

    // 0x18042ad5f: imul rbx, r14
    rbx = v8255;

    // 0x18042ad63: mov r10, qword ptr [rbp - 0xd8]
    r10 = v2805;

    // 0x18042ad6a: mov rcx, r10
    rcx = v8269;

    // 0x18042ad70: sub rcx, r8
    rcx = v8273;

    // 0x18042ad83: add r8, rdi
    r8 = v8205;

    // 0x18042ad9b: add rcx, r9
    rcx = v8333;

    // 0x18042ad9e: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v3363;

    // 0x18042ada5: mov r8, qword ptr [rbp - 0x138]
    r8 = v4563;

    // 0x18042adcd: mov r11, qword ptr [rbp - 0x128]
    r11 = v4789;

    // 0x18042add4: sub r11, rdi
    r11 = v8380;

    // 0x18042addf: add r10, r11
    r10 = v8269;

    // 0x18042ade5: sub r9, rdi
    r9 = v8404;

    // 0x18042adf8: add rdi, r8
    rdi = v8394;

    // 0x18042adfb: add rdi, r11
    rdi = v8438;

    // 0x18042adfe: imul r10, r14
    r10 = v8430;

    // 0x18042ae02: mov rbx, r14
    rbx = v8263;

    // 0x18042ae2b: add r8, r9
    r8 = v8484;

    // 0x18042ae31: mov r9, qword ptr [rbp - 0x148]
    r9 = v4689;

    // 0x18042ae3f: mov r9, qword ptr [rbp - 0x170]
    r9 = v2673;

    // 0x18042ae46: mov r11, qword ptr [rbp - 0x60]
    r11 = v6474;

    // 0x18042ae4d: mov r14, qword ptr [rbp - 0x70]
    r14 = v6608;

    // 0x18042ae55: mov r14, qword ptr [rbp - 0x90]
    r14 = v6757;

    // 0x18042ae60: mov r14, qword ptr [rbp - 0x80]
    r14 = v7306;

    // 0x18042ae72: mov r14, qword ptr [rbp - 0x98]
    r14 = v7491;

    // 0x18042ae8e: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7822;

    // 0x18042ae99: mov rsi, qword ptr [rbp - 0x20]
    rsi = v7916;

    // 0x18042aeab: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7996;

    // 0x18042aeb9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v8031;

    // 0x18042aee4: mov r12, r9
    r12 = v8516;

    // 0x18042aeeb: or r10, r13
    r10 = v8716;

    // 0x18042aef8: imul rax, r10
    rax = v8725;

    // 0x18042af06: imul rdx, r10
    rdx = v8731;

    // 0x18042af17: imul rcx, rbx
    rcx = v8739;

    // 0x18042af30: sub rdx, rsi
    rdx = v8751;

    // 0x18042af45: sub rdx, rdi
    rdx = v8773;

    // 0x18042af64: add rax, rsi
    rax = v8825;

    // 0x18042af67: add rax, rdi
    rax = v8833;

    // 0x18042af6a: add rax, r8
    rax = v8841;

    // 0x18042af84: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v8690;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v8492;

    // 0x180390c4e: mov rsp, r12
    rsp = v8714;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t24;
    zmm0 = t25;
    zmm0 = t26;
    zmm0 = t27;
    zmm0 = t28;
    zmm0 = t29;
    zmm0 = t30;
    zmm0 = t31;

    // 0x180390c85: mov r12, rsp
    r12 = v9693;

    // 0x18123704d: mov rbp, rsp
    rbp = v9785;

    // 0x181237057: mov r13, r12
    r13 = v9702;

    // 0x181237086: mov rdx, r8
    rdx = v9826;

    // 0x181237090: mov rsi, r8
    rsi = v9826;

    // 0x1812370ad: or r11, rdi
    r11 = v9863;

    // 0x1812370be: mov r9, rdi
    r9 = v9904;

    // 0x1812370c1: mov rdi, rax
    rdi = v9822;

    // 0x1812370ca: sub r8, rax
    r8 = v9826;

    // 0x1812370e7: or rsi, r8
    rsi = v9957;

    // 0x1812370f4: mov rdi, rsi
    rdi = v10011;

    // 0x1812370f7: xor rdi, rdx
    rdi = v10018;

    // 0x1812370fe: mov rcx, rdi
    rcx = v10029;

    // 0x181237105: mov rax, rdi
    rax = v10029;

    // 0x181237120: mov r8, rsi
    r8 = v10011;

    // 0x181237123: xor r8, rdx
    r8 = v10069;

    // 0x18123712a: mov rcx, r8
    rcx = v10080;

    // 0x181237131: mov rdi, r8
    rdi = v10080;

    // 0x18123715c: mov r8, rsi
    r8 = v10011;

    // 0x18123715f: xor r8, rax
    r8 = v10136;

    // 0x181237166: mov rcx, r8
    rcx = v10147;

    // 0x18123716d: mov r10, r8
    r10 = v10147;

    // 0x181237190: or rcx, rdx
    rcx = v10129;

    // 0x1812371a0: mov r8, rsi
    r8 = v10011;

    // 0x1812371a3: xor r8, rdx
    r8 = v10219;

    // 0x1812371aa: mov rcx, r8
    rcx = v10230;

    // 0x1812371b1: mov r10, r8
    r10 = v10230;

    // 0x1812371bb: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v9746;

    // 0x1812371e4: imul r9, rcx
    r9 = v9923;

    // 0x1812371ec: mov r12, rcx
    r12 = v10293;

    // 0x181237212: xor rsi, rax
    rsi = v10347;

    // 0x181237219: mov rcx, rsi
    rcx = v10356;

    // 0x181237220: mov r8, rsi
    r8 = v10356;

    // 0x181237227: mov r15, qword ptr [r13 + 8]
    r15 = v8531;

    // 0x181237231: mov r14, r8
    r14 = v10387;

    // 0x18123723e: mov r10, r15
    r10 = v10378;

    // 0x181237241: xor r10, r8
    r10 = t32;

    // 0x181237244: imul r10, r8
    r10 = t33;

    // 0x181237248: mov rcx, r10
    rcx = v10407;

    // 0x18123724b: shr rcx, 0x3c
    rcx = t34;

    // 0x18123724f: mov rsi, r10
    rsi = v10407;

    // 0x181237252: shr rsi, 0x20
    rsi = t35;

    // 0x181237256: shr rsi, cl
    rsi = t36;

    // 0x181237264: xor rsi, r10
    rsi = t37;

    // 0x181237267: imul rsi, r8
    rsi = t38;

    // 0x181237275: mov r8, r15
    r8 = v10378;

    // 0x181237278: xor r8, rdi
    r8 = t39;

    // 0x18123727b: imul r8, rdi
    r8 = t40;

    // 0x18123727f: mov rcx, r8
    rcx = v10480;

    // 0x181237282: shr rcx, 0x3c
    rcx = t41;

    // 0x181237286: mov rax, r8
    rax = v10480;

    // 0x181237289: shr rax, 0x20
    rax = t42;

    // 0x18123728d: shr rax, cl
    rax = t43;

    // 0x181237290: xor rax, r8
    rax = t44;

    // 0x181237293: imul rax, rdi
    rax = t45;

    // 0x181237297: xor rsi, rax
    rsi = t46;

    // 0x1812372a4: mov r8, r15
    r8 = v10378;

    // 0x1812372a7: xor r8, rdi
    r8 = t47;

    // 0x1812372aa: imul r8, rdi
    r8 = t48;

    // 0x1812372ae: mov rcx, r8
    rcx = v10538;

    // 0x1812372b1: shr rcx, 0x3c
    rcx = t49;

    // 0x1812372b5: mov r10, r8
    r10 = v10538;

    // 0x1812372b8: shr r10, 0x20
    r10 = t50;

    // 0x1812372bc: shr r10, cl
    r10 = t51;

    // 0x1812372c9: xor rcx, rsi
    rcx = t52;

    // 0x1812372cc: xor r10, r8
    r10 = t53;

    // 0x1812372cf: imul r10, rdi
    r10 = t54;

    // 0x1812372d3: xor r10, rax
    r10 = t55;

    // 0x1812372e0: xor rdi, r10
    rdi = t56;

    // 0x1812372e3: or rdi, rcx
    rdi = t57;

    // 0x1812372f0: mov r8, r15
    r8 = v10378;

    // 0x1812372f7: xor r8, rsi
    r8 = t58;

    // 0x1812372fa: imul r8, rsi
    r8 = t59;

    // 0x1812372fe: mov rcx, r8
    rcx = v10632;

    // 0x181237301: shr rcx, 0x3c
    rcx = t60;

    // 0x181237305: mov r10, r8
    r10 = v10632;

    // 0x181237308: shr r10, 0x20
    r10 = t61;

    // 0x18123730c: shr r10, cl
    r10 = t62;

    // 0x18123730f: xor r10, r8
    r10 = t63;

    // 0x181237312: imul r10, rsi
    r10 = t64;

    // 0x181237316: xor r10, rax
    r10 = t65;

    // 0x181237323: xor rcx, r10
    rcx = t66;

    // 0x18123733d: mov r11, qword ptr [rbp - 0x50]
    r11 = v9809;

    // 0x181237345: add r11, qword ptr [r13 + 0x38]
    r11 = v2050;

    // 0x181237350: imul r8, rdx
    r8 = v10698;

    // 0x181237365: imul r8, r12
    r8 = v10750;

    // 0x181237383: imul rsi, r10
    rsi = v10784;

    // 0x18123738a: or rcx, rdi
    rcx = t67;

    // 0x18123738d: sete r10b
    r10 = t68;

    // 0x18123739b: xor r15, rdi
    r15 = t69;

    // 0x18123739e: imul r15, rdi
    r15 = t70;

    // 0x1812373a2: mov rcx, r15
    rcx = v10821;

    // 0x1812373a5: shr rcx, 0x3c
    rcx = t71;

    // 0x1812373a9: mov r11, r15
    r11 = v10821;

    // 0x1812373ac: shr r11, 0x20
    r11 = t72;

    // 0x1812373b0: shr r11, cl
    r11 = t73;

    // 0x1812373b3: mov rcx, r10
    rcx = v10810;

    // 0x1812373b6: and ecx, edx
    rcx = t74;

    // 0x1812373bf: xor r11, r15
    r11 = t75;

    // 0x1812373c2: imul r11, rdi
    r11 = t76;

    // 0x1812373c6: xor r11, rax
    r11 = t77;

    // 0x1812373cc: sub r11, rsi
    r11 = t78;

    // 0x1812373d9: add r12, r11
    r12 = t79;

    // 0x1812373dc: imul r12, rcx
    r12 = t80;

    // 0x181237401: add r12, rsi
    r12 = t81;

    // 0x181237415: mov rdx, rcx
    rdx = v10953;

    // 0x181237418: mov r8, rcx
    r8 = v10953;

    // 0x18123741b: xor rdx, rdi
    rdx = v10955;

    // 0x181237422: mov rcx, rdx
    rcx = v10968;

    // 0x181237429: mov rsi, rdx
    rsi = v10968;

    // 0x181237436: mov r10, r8
    r10 = v10959;

    // 0x181237443: xor r10, r11
    r10 = v11006;

    // 0x18123744a: mov rcx, r10
    rcx = v11015;

    // 0x181237451: mov rdx, r10
    rdx = v11015;

    // 0x181237469: mov rdi, r8
    rdi = v10959;

    // 0x181237476: xor rdi, r10
    rdi = v11068;

    // 0x18123747d: mov rcx, rdi
    rcx = v11077;

    // 0x181237484: mov r11, rdi
    r11 = v11077;

    // 0x18123749b: mov rsi, rcx
    rsi = v11108;

    // 0x1812374bf: mov r9, rbx
    r9 = v10259;

    // 0x1812374c4: mov r14, r13
    r14 = v9807;

    // 0x1812374d1: sub r10, r12
    r10 = t82;

    // 0x1812374db: imul r10, rcx
    r10 = v11181;

    // 0x1812374df: mov rcx, rsi
    rcx = v11115;

    // 0x1812374ec: mov rsi, r8
    rsi = v10959;

    // 0x1812374f9: xor rsi, rdi
    rsi = v11230;

    // 0x181237500: mov rcx, rsi
    rcx = v11239;

    // 0x181237507: mov r11, rsi
    r11 = v11239;

    // 0x181237533: mov rdi, rax
    rdi = v11320;

    // 0x181237536: mov rax, r8
    rax = v10959;

    // 0x181237543: xor rax, rsi
    rax = v11326;

    // 0x18123754a: mov rcx, rax
    rcx = v11335;

    // 0x181237551: mov r8, rax
    r8 = v11335;

    // 0x181237578: mov rax, r8
    rax = v11395;

    // 0x18123757b: sub rax, r12
    rax = t83;

    // 0x18123757e: sub rax, r10
    rax = t84;

    // 0x181237581: mov r15, r10
    r15 = v11202;

    // 0x181237592: add r10, rax
    r10 = t85;

    // 0x1812375c1: mov rdi, r8
    rdi = v11485;

    // 0x1812375c4: xor rdi, rdx
    rdi = v11487;

    // 0x1812375cb: mov rcx, rdi
    rcx = v11498;

    // 0x1812375d2: mov rsi, rdi
    rsi = v11498;

    // 0x1812375ed: mov r11, r8
    r11 = v11485;

    // 0x1812375f0: xor r11, rdi
    r11 = v11538;

    // 0x1812375f7: mov rcx, r11
    rcx = v11549;

    // 0x1812375fe: mov rdx, r11
    rdx = v11549;

    // 0x18123761c: mov r11, r8
    r11 = v11485;

    // 0x18123761f: xor r11, rdi
    r11 = v11596;

    // 0x181237626: mov rcx, r11
    rcx = v11607;

    // 0x18123762d: mov rbx, r11
    rbx = v11607;

    // 0x181237661: lea rbx, [r15 + r10]
    rbx = v11431;

    // 0x181237665: add rbx, r12
    rbx = t86;

    // 0x181237672: sub r13, rbx
    r13 = t87;

    // 0x18123767d: imul r13, rax
    r13 = v11693;

    // 0x181237692: mov rdx, r8
    rdx = v11485;

    // 0x181237695: xor rdx, r9
    rdx = v11727;

    // 0x18123769c: mov rcx, rdx
    rcx = v11738;

    // 0x1812376a3: mov rax, rdx
    rax = v11738;

    // 0x1812376ad: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9895;

    // 0x1812376b1: mov r11, qword ptr [rbp - 0x18]
    r11 = v10300;

    // 0x1812376b8: mov r11, r14
    r11 = v11177;

    // 0x1812376bb: mov r14, qword ptr [r14]
    r14 = v9725;

    // 0x1812376d0: mov r15, qword ptr [r11 + 0x78]
    r15 = v8544;

    // 0x1812376d8: mov r15, qword ptr [r11 + 0x80]
    r15 = v2049;

    // 0x1812376e6: mov r15, qword ptr [r11 + 0xa0]
    r15 = v8557;

    // 0x1812376f4: mov r15, qword ptr [r11 + 0x120]
    r15 = v7796;

    // 0x181237714: mov r15, qword ptr [rbp - 0x20]
    r15 = v10733;

    // 0x18123774f: xor r8, rax
    r8 = v11945;

    // 0x181237756: mov rcx, r8
    rcx = v11954;

    // 0x18123775d: mov rdi, r8
    rdi = v11954;

    // 0x181237771: sub rdi, r12
    rdi = t88;

    // 0x181237774: sub rdi, qword ptr [rbp - 0x60]
    rdi = t89;

    // 0x181237778: sub rdi, r10
    rdi = v12009;

    // 0x18123777b: sub rdi, r13
    rdi = t90;

    // 0x181237788: add rax, rdi
    rax = t91;

    // 0x18123778b: add rbx, r14
    rbx = t92;

    // 0x18123778e: add rbx, r13
    rbx = t93;

    // 0x18123779b: add rcx, rbx
    rcx = t94;

    // 0x1812377a2: add rcx, rax
    rcx = v12061;

    // 0x1812377a5: mov r8, rcx
    r8 = v12073;

    // 0x1812377ac: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11302;

    // 0x1812377b7: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10378;

    // 0x1812377bb: sub rsi, rax
    rsi = v12105;

    // 0x1812377be: mov r10, r15
    r10 = v11938;

    // 0x1812377c1: mov r9, qword ptr [rbp - 0x30]
    r9 = v11701;

    // 0x1812377c5: or r10, r9
    r10 = v12117;

    // 0x1812377c8: mov rdi, qword ptr [rbp - 0x38]
    rdi = v11168;

    // 0x1812377d0: mov bl, byte ptr [rbp - 2]
    rbx = t95;

    // 0x1812377e3: or rcx, r10
    rcx = v12119;

    // 0x1812377e6: imul rcx, rsi
    rcx = v12107;

    // 0x1812377ea: add rcx, rax
    rcx = v12173;

    // 0x1812377f8: or r9, r15
    r9 = v12207;

    // 0x1812377fb: mov rax, qword ptr [rbp - 0x10]
    rax = v11807;

    // 0x1812377ff: mov rdx, qword ptr [rbp - 0x18]
    rdx = v11846;

    // 0x181237803: sub rax, rdx
    rax = t96;

    // 0x18123780a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10293;

    // 0x181237811: mov rsi, rcx
    rsi = v12244;

    // 0x181237814: imul rsi, rax
    rsi = v12225;

    // 0x181237825: sub rax, rdx
    rax = t97;

    // 0x181237828: sub rax, rsi
    rax = t98;

    // 0x181237835: add r8, rax
    r8 = t99;

    // 0x181237842: imul r14, rcx
    r14 = v12287;

    // 0x181237854: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v10764;

    // 0x18123785b: imul rax, rdi
    rax = v12295;

    // 0x181237873: mov r13, qword ptr [rbp - 0xd0]
    r13 = v10853;

    // 0x18123787a: imul r15, r13
    r15 = t100;

    // 0x18123787e: or r13, rdi
    r13 = t101;

    // 0x181237881: mov rax, r9
    rax = v12214;

    // 0x181237884: or rax, r13
    rax = t102;

    // 0x181237887: mov r9, qword ptr [rbp - 0xb8]
    r9 = v11366;

    // 0x18123788e: or rax, r9
    rax = v12347;

    // 0x181237891: mov rdx, rax
    rdx = v12356;

    // 0x181237898: imul r8, r13
    r8 = t103;

    // 0x18123789c: or r13, rcx
    r13 = t104;

    // 0x1812378a9: imul rax, rcx
    rax = v12387;

    // 0x1812378ad: or rcx, rdx
    rcx = t105;

    // 0x1812378b0: imul rcx, qword ptr [rbp - 0xe0]
    rcx = t106;

    // 0x1812378b8: add rcx, qword ptr [rbp - 0x58]
    rcx = v12400;

    // 0x1812378c0: add r8, rsi
    r8 = t107;

    // 0x1812378c3: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11794;

    // 0x1812378de: imul rdx, rdi
    rdx = v12451;

    // 0x1812378fd: sub r14, r15
    r14 = t108;

    // 0x18123790a: add rsi, r14
    rsi = t109;

    // 0x18123790d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v11189;

    // 0x181237911: imul rsi, rcx
    rsi = v12503;

    // 0x181237915: sub r14, rsi
    r14 = t110;

    // 0x181237918: add rbx, r14
    rbx = t111;

    // 0x18123791f: mov rdi, r9
    rdi = v12354;

    // 0x181237922: or rdi, rcx
    rdi = v12511;

    // 0x181237925: mov r9, qword ptr [rbp - 0x18]
    r9 = v11846;

    // 0x181237929: add r9, r8
    r9 = t112;

    // 0x18123792c: mov rcx, qword ptr [rbp - 0x10]
    rcx = v12225;

    // 0x181237930: sub rcx, r8
    rcx = t113;

    // 0x181237933: neg r8
    r8 = t114;

    // 0x181237936: imul r8, rdi
    r8 = v12566;

    // 0x18123793a: add r9, r8
    r9 = t115;

    // 0x18123793d: sub rcx, r8
    rcx = t116;

    // 0x181237940: imul rcx, r10
    rcx = v12586;

    // 0x181237944: add rcx, r9
    rcx = t117;

    // 0x181237966: xor r9, qword ptr [rbp - 0x98]
    r9 = v12628;

    // 0x18123796d: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v11833;

    // 0x181237974: mov r8, qword ptr [rbp - 0xa8]
    r8 = v11820;

    // 0x18123797b: sub r8, rcx
    r8 = t118;

    // 0x18123797e: imul r13, r8
    r13 = t119;

    // 0x181237982: sub r9, rcx
    r9 = t120;

    // 0x181237985: sub r9, r13
    r9 = t121;

    // 0x181237988: imul r9, rdi
    r9 = v12667;

    // 0x18123798c: sub r8, r13
    r8 = t122;

    // 0x18123798f: lea rdi, [rcx + r13]
    rdi = t123;

    // 0x181237993: add rdi, r9
    rdi = t124;

    // 0x181237996: sub r8, r9
    r8 = t125;

    // 0x181237999: imul r8, r10
    r8 = v12697;

    // 0x18123799d: add r8, rdi
    r8 = t126;

    // 0x1812379a7: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v11859;

    // 0x1812379ae: sub rdi, rcx
    rdi = t127;

    // 0x1812379b1: imul rdi, r10
    rdi = v12730;

    // 0x1812379b5: add rdi, rcx
    rdi = t128;

    // 0x1812379d6: add rdi, qword ptr [rbp - 0x58]
    rdi = v9826;

    // 0x1812379e1: mov rdi, qword ptr [rbp - 0x48]
    rdi = v10440;

    // 0x1812379fc: add rcx, r12
    rcx = v12817;

    // 0x181237a06: sub r14, rbx
    r14 = v12517;

    // 0x181237a13: add rcx, r14
    rcx = t129;

    // 0x181237a16: imul rcx, r10
    rcx = v12854;

    // 0x181237a1e: add rax, r15
    rax = t130;

    // 0x181237a21: add rax, rsi
    rax = t131;

    // 0x181237a24: add rax, rbx
    rax = v12882;

    // 0x181237a27: add rax, rcx
    rax = t132;

    // 0x181237a34: add rcx, rax
    rcx = t133;

    // 0x181237a37: add rcx, qword ptr [rbp - 0x20]
    rcx = t134;

    // 0x181237a3b: mov r12, r11
    r12 = v11779;

    // 0x181237a45: pop rbp
    rbp = v8883;

    // 0x1803f26bb: mov rsp, r12
    rsp = v12924;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v12177;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v12404;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v12598;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v12709;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v12742;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v7399;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v12778;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = 0x0;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v7796;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = 0x0;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = 0x0;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = 0x0;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1803f26cb: ret
    rsp = 0x7fff001ff5e0;

    // 0x180405793: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x40;
    *(uint8_t*)0x7fff001fee39 = 0x57;
    *(uint64_t*)0x7fff001fee38 = 0x180405798;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t135;
    *(uint8_t*)0x7fff001fee4e = t136;
    *(uint8_t*)0x7fff001fee4d = t137;
    *(uint8_t*)0x7fff001fee4c = t138;
    *(uint8_t*)0x7fff001fee4b = t139;
    *(uint8_t*)0x7fff001fee4a = t140;
    *(uint8_t*)0x7fff001fee49 = t141;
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
    *(uint8_t*)0x7fff001fee7f = t142;
    *(uint8_t*)0x7fff001fee7e = t143;
    *(uint8_t*)0x7fff001fee7d = t144;
    *(uint8_t*)0x7fff001fee7c = t145;
    *(uint8_t*)0x7fff001fee7b = t146;
    *(uint8_t*)0x7fff001fee7a = t147;
    *(uint8_t*)0x7fff001fee79 = t148;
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
    *(uint8_t*)0x7fff001fee27 = t149;
    *(uint8_t*)0x7fff001fee26 = t150;
    *(uint8_t*)0x7fff001fee25 = t151;
    *(uint8_t*)0x7fff001fee24 = t152;
    *(uint8_t*)0x7fff001fee23 = t153;
    *(uint8_t*)0x7fff001fee22 = t154;
    *(uint8_t*)0x7fff001fee21 = t155;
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
    *(uint8_t*)0x7fff001feebf = t156;
    *(uint8_t*)0x7fff001feebe = t157;
    *(uint8_t*)0x7fff001feebd = t158;
    *(uint8_t*)0x7fff001feebc = t159;
    *(uint8_t*)0x7fff001feebb = t160;
    *(uint8_t*)0x7fff001feeba = t161;
    *(uint8_t*)0x7fff001feeb9 = t162;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t163;
    *(uint8_t*)0x7fff001feec6 = t164;
    *(uint8_t*)0x7fff001feec5 = t165;
    *(uint8_t*)0x7fff001feec4 = t166;
    *(uint8_t*)0x7fff001feec3 = t167;
    *(uint8_t*)0x7fff001feec2 = t168;
    *(uint8_t*)0x7fff001feec1 = t169;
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
    *(uint8_t*)0x7fff001feee7 = t170;
    *(uint8_t*)0x7fff001feee6 = t171;
    *(uint8_t*)0x7fff001feee5 = t172;
    *(uint8_t*)0x7fff001feee4 = t173;
    *(uint8_t*)0x7fff001feee3 = t174;
    *(uint8_t*)0x7fff001feee2 = t175;
    *(uint8_t*)0x7fff001feee1 = t176;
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
    *(uint8_t*)0x7fff001feeff = t177;
    *(uint8_t*)0x7fff001feefe = t178;
    *(uint8_t*)0x7fff001feefd = t179;
    *(uint8_t*)0x7fff001feefc = t180;
    *(uint8_t*)0x7fff001feefb = t181;
    *(uint8_t*)0x7fff001feefa = t182;
    *(uint8_t*)0x7fff001feef9 = t183;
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
    *(uint8_t*)0x7fff001fef0f = t184;
    *(uint8_t*)0x7fff001fef0e = t185;
    *(uint8_t*)0x7fff001fef0d = t186;
    *(uint8_t*)0x7fff001fef0c = t187;
    *(uint8_t*)0x7fff001fef0b = t188;
    *(uint8_t*)0x7fff001fef0a = t189;
    *(uint8_t*)0x7fff001fef09 = t190;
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
    *(uint8_t*)0x7fff001fef37 = t191;
    *(uint8_t*)0x7fff001fef36 = t192;
    *(uint8_t*)0x7fff001fef35 = t193;
    *(uint8_t*)0x7fff001fef34 = t194;
    *(uint8_t*)0x7fff001fef33 = t195;
    *(uint8_t*)0x7fff001fef32 = t196;
    *(uint8_t*)0x7fff001fef31 = t197;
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
    *(uint8_t*)0x7fff001fef67 = t198;
    *(uint8_t*)0x7fff001fef66 = t199;
    *(uint8_t*)0x7fff001fef65 = t200;
    *(uint8_t*)0x7fff001fef64 = t201;
    *(uint8_t*)0x7fff001fef63 = t202;
    *(uint8_t*)0x7fff001fef62 = t203;
    *(uint8_t*)0x7fff001fef61 = t204;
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
    *(uint8_t*)0x7fff001fef7f = t205;
    *(uint8_t*)0x7fff001fef7e = t206;
    *(uint8_t*)0x7fff001fef7d = t207;
    *(uint8_t*)0x7fff001fef7c = t208;
    *(uint8_t*)0x7fff001fef7b = t209;
    *(uint8_t*)0x7fff001fef7a = t210;
    *(uint8_t*)0x7fff001fef79 = t211;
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
    *(uint8_t*)0x7fff001fefbf = t212;
    *(uint8_t*)0x7fff001fefbe = t213;
    *(uint8_t*)0x7fff001fefbd = t214;
    *(uint8_t*)0x7fff001fefbc = t215;
    *(uint8_t*)0x7fff001fefbb = t216;
    *(uint8_t*)0x7fff001fefba = t217;
    *(uint8_t*)0x7fff001fefb9 = t218;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc8 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x1804057a2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1815e443a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1815e4448: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x1815e445d: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x180429c44: push rbp
    *(uint8_t*)0x7fff001fee37 = t212;
    *(uint8_t*)0x7fff001fee36 = t213;
    *(uint8_t*)0x7fff001fee35 = t214;
    *(uint8_t*)0x7fff001fee34 = t215;
    *(uint8_t*)0x7fff001fee33 = t216;
    *(uint8_t*)0x7fff001fee32 = t217;
    *(uint8_t*)0x7fff001fee31 = t218;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180429c53: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x76;
    *(uint8_t*)0x7fff001fed5e = 0xc3;
    *(uint8_t*)0x7fff001fed5d = 0x4b;
    *(uint8_t*)0x7fff001fed5c = 0xc8;
    *(uint8_t*)0x7fff001fed5b = 0xb1;
    *(uint8_t*)0x7fff001fed5a = 0xc3;
    *(uint8_t*)0x7fff001fed59 = 0xac;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x180429c76: cmp eax, 0x68
    *(bytes<0>*)<sym> = 0x3c0319;

    // 0x180429c91: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x6705c;

    // 0x180429d50: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3048;

    // 0x180429da3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x7b0901c6dc5a6afb;

    // 0x180429db0: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3232;

    // 0x180429dd7: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x15823eafee872191;

    // 0x180429dde: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = 0x0;

    // 0x180429dee: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x15823eafee872192;

    // 0x180429dfa: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t219;
    *(uint8_t*)0x7fff001fedc6 = t220;
    *(uint8_t*)0x7fff001fedc5 = t221;
    *(uint8_t*)0x7fff001fedc4 = t222;
    *(uint8_t*)0x7fff001fedc3 = t223;
    *(uint8_t*)0x7fff001fedc2 = t224;
    *(uint8_t*)0x7fff001fedc1 = t225;
    *(uint64_t*)0x7fff001fedc0 = v3301;

    // 0x180429e28: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x7f;
    *(uint8_t*)0x7fff001fed6a = 0xff;
    *(uint8_t*)0x7fff001fed69 = 0xb6;
    *(uint64_t*)0x7fff001fed68 = v3363;

    // 0x180429e34: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t226;
    *(uint8_t*)0x7fff001feda6 = t227;
    *(uint8_t*)0x7fff001feda5 = t228;
    *(uint8_t*)0x7fff001feda4 = t229;
    *(uint8_t*)0x7fff001feda3 = t230;
    *(uint8_t*)0x7fff001feda2 = t231;
    *(uint8_t*)0x7fff001feda1 = t232;
    *(uint64_t*)0x7fff001feda0 = v3376;

    // 0x180429e43: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t233;
    *(uint8_t*)0x7fff001fedb6 = t234;
    *(uint8_t*)0x7fff001fedb5 = t235;
    *(uint8_t*)0x7fff001fedb4 = t236;
    *(uint8_t*)0x7fff001fedb3 = t237;
    *(uint8_t*)0x7fff001fedb2 = t238;
    *(uint8_t*)0x7fff001fedb1 = t239;
    *(uint64_t*)0x7fff001fedb0 = v3389;

    // 0x180429e4f: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t240;
    *(uint8_t*)0x7fff001fecf6 = t241;
    *(uint8_t*)0x7fff001fecf5 = t242;
    *(uint8_t*)0x7fff001fecf4 = t243;
    *(uint8_t*)0x7fff001fecf3 = t244;
    *(uint8_t*)0x7fff001fecf2 = t245;
    *(uint8_t*)0x7fff001fecf1 = t246;
    *(uint64_t*)0x7fff001fecf0 = v3402;

    // 0x180429e66: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t247;
    *(uint8_t*)0x7fff001fed9e = t248;
    *(uint8_t*)0x7fff001fed9d = t249;
    *(uint8_t*)0x7fff001fed9c = t250;
    *(uint8_t*)0x7fff001fed9b = t251;
    *(uint8_t*)0x7fff001fed9a = t252;
    *(uint8_t*)0x7fff001fed99 = t253;
    *(uint64_t*)0x7fff001fed98 = v3417;

    // 0x180429e75: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x60;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x4;
    *(uint64_t*)0x7fff001fecd8 = v3430;

    // 0x180429e84: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t254;
    *(uint8_t*)0x7fff001fecce = t255;
    *(uint8_t*)0x7fff001feccd = t256;
    *(uint8_t*)0x7fff001feccc = t257;
    *(uint8_t*)0x7fff001feccb = t258;
    *(uint8_t*)0x7fff001fecca = t259;
    *(uint8_t*)0x7fff001fecc9 = t260;
    *(uint64_t*)0x7fff001fecc8 = v3443;

    // 0x180429e93: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = t261;
    *(uint8_t*)0x7fff001fedee = t262;
    *(uint8_t*)0x7fff001feded = t263;
    *(uint8_t*)0x7fff001fedec = t264;
    *(uint8_t*)0x7fff001fedeb = t265;
    *(uint8_t*)0x7fff001fedea = t266;
    *(uint8_t*)0x7fff001fede9 = t267;
    *(uint64_t*)0x7fff001fede8 = v3456;

    // 0x180429e9f: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v3469;

    // 0x180429eae: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3482;

    // 0x180429ebd: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3495;

    // 0x180429ecc: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t268;
    *(uint8_t*)0x7fff001fed8e = t269;
    *(uint8_t*)0x7fff001fed8d = t270;
    *(uint8_t*)0x7fff001fed8c = t271;
    *(uint8_t*)0x7fff001fed8b = t272;
    *(uint8_t*)0x7fff001fed8a = t273;
    *(uint8_t*)0x7fff001fed89 = t274;
    *(uint64_t*)0x7fff001fed88 = v3508;

    // 0x180429ed3: mov dword ptr [r8 + rdx], ebx
    *(uint8_t*)0x7fff001fec93 = 0xe1;
    *(uint8_t*)0x7fff001fec92 = 0xae;
    *(uint8_t*)0x7fff001fec91 = 0x45;
    *(uint8_t*)0x7fff001fec90 = 0xe4;
    *(uint32_t*)0x7fff001fec90 = 0xe1ae45e4;

    // 0x180429eee: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfac9731a3a3f55ab;

    // 0x180429f01: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xfac9731a3a3f55ac;

    // 0x180429f08: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3568;

    // 0x180429f60: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v3655;

    // 0x180429fd6: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v3780;

    // 0x18042a015: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v3844;

    // 0x18042a054: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v3908;

    // 0x18042a090: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3972;

    // 0x18042a108: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3299;

    // 0x18042a136: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4168;

    // 0x18042a171: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v4243;

    // 0x18042a182: mov qword ptr [rbp - 0x170], r12
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x7f;
    *(uint8_t*)0x7fff001fecc4 = 0xff;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x1f;
    *(uint8_t*)0x7fff001fecc1 = 0xee;
    *(uint64_t*)0x7fff001fecc0 = v2673;

    // 0x18042a26b: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4533;

    // 0x18042a273: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v4548;

    // 0x18042a27a: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = 0xa4;
    *(uint8_t*)0x7fff001fecfe = 0xe7;
    *(uint8_t*)0x7fff001fecfd = 0xe2;
    *(uint8_t*)0x7fff001fecfc = 0xc4;
    *(uint8_t*)0x7fff001fecfb = 0x38;
    *(uint8_t*)0x7fff001fecfa = 0x17;
    *(uint8_t*)0x7fff001fecf9 = 0xc2;
    *(uint64_t*)0x7fff001fecf8 = v4563;

    // 0x18042a294: mov qword ptr [rbp - 0x150], r12
    *(uint8_t*)0x7fff001fece7 = 0xe3;
    *(uint8_t*)0x7fff001fece6 = 0x6b;
    *(uint8_t*)0x7fff001fece5 = 0x7f;
    *(uint8_t*)0x7fff001fece4 = 0xfd;
    *(uint8_t*)0x7fff001fece3 = 0xff;
    *(uint8_t*)0x7fff001fece2 = 0x8f;
    *(uint8_t*)0x7fff001fece1 = 0xff;
    *(uint64_t*)0x7fff001fece0 = v4598;

    // 0x18042a2ac: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xc8;
    *(uint8_t*)0x7fff001fed1e = 0xa4;
    *(uint8_t*)0x7fff001fed1d = 0xc;
    *(uint8_t*)0x7fff001fed1c = 0xe0;
    *(uint8_t*)0x7fff001fed1b = 0xb8;
    *(uint8_t*)0x7fff001fed1a = 0x3c;
    *(uint8_t*)0x7fff001fed19 = 0x3;
    *(uint64_t*)0x7fff001fed18 = v4283;

    // 0x18042a2e2: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0x6d;
    *(uint8_t*)0x7fff001fecee = 0x94;
    *(uint8_t*)0x7fff001feced = 0x13;
    *(uint8_t*)0x7fff001fecec = 0x53;
    *(uint8_t*)0x7fff001feceb = 0xb9;
    *(uint8_t*)0x7fff001fecea = 0x5b;
    *(uint8_t*)0x7fff001fece9 = 0x3b;
    *(uint64_t*)0x7fff001fece8 = v4689;

    // 0x18042a2f7: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v4711;

    // 0x18042a338: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x85;
    *(uint8_t*)0x7fff001fed0e = 0x9e;
    *(uint8_t*)0x7fff001fed0d = 0x34;
    *(uint8_t*)0x7fff001fed0c = 0xf1;
    *(uint8_t*)0x7fff001fed0b = 0x43;
    *(uint8_t*)0x7fff001fed0a = 0x19;
    *(uint8_t*)0x7fff001fed09 = 0x50;
    *(uint64_t*)0x7fff001fed08 = v4789;

    // 0x18042a3c6: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4957;

    // 0x18042a3ee: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x18042a431: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x18042a47b: cmp r13, rax
    *(bytes<0>*)<sym> = 0x28d09759b7104dcb;

    // 0x18042a48c: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v5179;

    // 0x18042a4a1: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5194;

    // 0x18042a4b9: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x18042a4e5: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v5259;

    // 0x18042a4f3: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x75;
    *(uint8_t*)0x7fff001fed26 = 0xfd;
    *(uint8_t*)0x7fff001fed25 = 0x7;
    *(uint8_t*)0x7fff001fed24 = 0x73;
    *(uint8_t*)0x7fff001fed23 = 0x60;
    *(uint8_t*)0x7fff001fed22 = 0x19;
    *(uint8_t*)0x7fff001fed21 = 0xe9;
    *(uint64_t*)0x7fff001fed20 = v5290;

    // 0x18042a5bb: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = 0x81;
    *(uint8_t*)0x7fff001fedae = 0xdd;
    *(uint8_t*)0x7fff001fedad = 0x96;
    *(uint8_t*)0x7fff001fedac = 0xb7;
    *(uint8_t*)0x7fff001fedab = 0x3a;
    *(uint8_t*)0x7fff001fedaa = 0xd4;
    *(uint8_t*)0x7fff001feda9 = 0x81;
    *(uint64_t*)0x7fff001feda8 = v4953;

    // 0x18042a5d0: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5549;

    // 0x18042a5d7: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4866;

    // 0x18042a5de: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v5575;

    // 0x18042a5f2: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v5604;

    // 0x18042a63e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1a84fbc0604c0235;

    // 0x18042a67e: mov qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5764;

    // 0x18042a6c6: mov dword ptr [rbp - 0xac], eax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x18042a6db: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v5865;

    // 0x18042a6ed: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v5716;

    // 0x18042a6fd: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint8_t*)0x7fff001fed80 = 0x0;
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x18042a705: test r11d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a712: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a744: mov qword ptr [rbp - 0xe0], r9
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v6079;

    // 0x18042a74b: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a75d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a762: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7b8: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7c4: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6268;

    // 0x18042a7cd: test ecx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a7e1: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v6319;

    // 0x18042a848: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0xdd;
    *(uint8_t*)0x7fff001fedd6 = 0x2;
    *(uint8_t*)0x7fff001fedd5 = 0x84;
    *(uint8_t*)0x7fff001fedd4 = 0x99;
    *(uint8_t*)0x7fff001fedd3 = 0xdd;
    *(uint8_t*)0x7fff001fedd2 = 0xd;
    *(uint8_t*)0x7fff001fedd1 = 0x6d;
    *(uint64_t*)0x7fff001fedd0 = v6474;

    // 0x18042a85f: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6507;

    // 0x18042a886: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v6555;

    // 0x18042a88d: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6472;

    // 0x18042a894: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6586;

    // 0x18042a89f: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t275;
    *(uint8_t*)0x7fff001fedc6 = t276;
    *(uint8_t*)0x7fff001fedc5 = t277;
    *(uint8_t*)0x7fff001fedc4 = t278;
    *(uint8_t*)0x7fff001fedc3 = t279;
    *(uint8_t*)0x7fff001fedc2 = t280;
    *(uint8_t*)0x7fff001fedc1 = t281;
    *(uint64_t*)0x7fff001fedc0 = v6608;

    // 0x18042a904: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v6735;

    // 0x18042a90f: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t282;
    *(uint8_t*)0x7fff001feda6 = t283;
    *(uint8_t*)0x7fff001feda5 = t284;
    *(uint8_t*)0x7fff001feda4 = t285;
    *(uint8_t*)0x7fff001feda3 = t286;
    *(uint8_t*)0x7fff001feda2 = t287;
    *(uint8_t*)0x7fff001feda1 = t288;
    *(uint64_t*)0x7fff001feda0 = v6757;

    // 0x18042a925: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6794;

    // 0x18042a93e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a970: cmp dword ptr [rbp - 0xac], r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a97e: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9a2: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9a8: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9dd: cmp dword ptr [rbp - 0xb0], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9e8: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042a9fa: test r8d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042aa04: test r12d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042aa66: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t289;
    *(uint8_t*)0x7fff001fedb6 = t290;
    *(uint8_t*)0x7fff001fedb5 = t291;
    *(uint8_t*)0x7fff001fedb4 = t292;
    *(uint8_t*)0x7fff001fedb3 = t293;
    *(uint8_t*)0x7fff001fedb2 = t294;
    *(uint8_t*)0x7fff001fedb1 = t295;
    *(uint64_t*)0x7fff001fedb0 = v7306;

    // 0x18042aabf: mov edx, ecx
    *(bytes<0>*)<sym> = t296;

    // 0x18042aad2: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7457;

    // 0x18042aaee: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v7491;

    // 0x18042ab1c: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ab46: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042ab4f: test ebx, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x18042abe6: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7822;

    // 0x18042ac31: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7916;

    // 0x18042ac69: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7996;

    // 0x18042ac88: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8031;

    // 0x18042ae4a: mov qword ptr [r9], r11
    *(uint8_t*)0x7fff001fee47 = 0xdd;
    *(uint8_t*)0x7fff001fee46 = 0x2;
    *(uint8_t*)0x7fff001fee45 = 0x84;
    *(uint8_t*)0x7fff001fee44 = 0x99;
    *(uint8_t*)0x7fff001fee43 = 0xdd;
    *(uint8_t*)0x7fff001fee42 = 0xd;
    *(uint8_t*)0x7fff001fee41 = 0x6d;
    *(uint64_t*)0x7fff001fee40 = v8518;

    // 0x18042ae51: mov qword ptr [r9 + 8], r14
    *(uint8_t*)0x7fff001fee4f = t297;
    *(uint8_t*)0x7fff001fee4e = t298;
    *(uint8_t*)0x7fff001fee4d = t299;
    *(uint8_t*)0x7fff001fee4c = t300;
    *(uint8_t*)0x7fff001fee4b = t301;
    *(uint8_t*)0x7fff001fee4a = t302;
    *(uint8_t*)0x7fff001fee49 = t303;
    *(uint64_t*)0x7fff001fee48 = v8531;

    // 0x18042ae5c: mov qword ptr [r9 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = t304;
    *(uint8_t*)0x7fff001feebe = t305;
    *(uint8_t*)0x7fff001feebd = t306;
    *(uint8_t*)0x7fff001feebc = t307;
    *(uint8_t*)0x7fff001feebb = t308;
    *(uint8_t*)0x7fff001feeba = t309;
    *(uint8_t*)0x7fff001feeb9 = t310;
    *(uint64_t*)0x7fff001feeb8 = v8544;

    // 0x18042ae64: mov qword ptr [r9 + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t311;
    *(uint8_t*)0x7fff001feee6 = t312;
    *(uint8_t*)0x7fff001feee5 = t313;
    *(uint8_t*)0x7fff001feee4 = t314;
    *(uint8_t*)0x7fff001feee3 = t315;
    *(uint8_t*)0x7fff001feee2 = t316;
    *(uint8_t*)0x7fff001feee1 = t317;
    *(uint64_t*)0x7fff001feee0 = v8557;

    // 0x18042ae6b: mov qword ptr [r9 + 0xb8], r12
    *(uint8_t*)0x7fff001feeff = t318;
    *(uint8_t*)0x7fff001feefe = t319;
    *(uint8_t*)0x7fff001feefd = t320;
    *(uint8_t*)0x7fff001feefc = t321;
    *(uint8_t*)0x7fff001feefb = t322;
    *(uint8_t*)0x7fff001feefa = t323;
    *(uint8_t*)0x7fff001feef9 = t324;
    *(uint64_t*)0x7fff001feef8 = v7399;

    // 0x18042ae79: mov qword ptr [r9 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v8581;

    // 0x18042ae80: mov qword ptr [r9 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v7724;

    // 0x18042ae87: mov qword ptr [r9 + 0x120], r15
    *(uint8_t*)0x7fff001fef67 = t325;
    *(uint8_t*)0x7fff001fef66 = t326;
    *(uint8_t*)0x7fff001fef65 = t327;
    *(uint8_t*)0x7fff001fef64 = t328;
    *(uint8_t*)0x7fff001fef63 = t329;
    *(uint8_t*)0x7fff001fef62 = t330;
    *(uint8_t*)0x7fff001fef61 = t331;
    *(uint64_t*)0x7fff001fef60 = v7796;

    // 0x18042ae92: mov qword ptr [r9 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v8616;

    // 0x18042ae9d: mov qword ptr [r9 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v8629;

    // 0x18042aea4: mov qword ptr [r9 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v7935;

    // 0x18042aeb2: mov qword ptr [r9 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v8653;

    // 0x18042aec0: mov qword ptr [r9 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8666;

    // 0x18042aec7: mov qword ptr [r9 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v8337;

    // 0x18042aed6: mov qword ptr [r9 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x5;
    *(uint64_t*)0x7fff001fefe0 = v8690;

    // 0x18042aedd: mov qword ptr [r9 + 0x1a8], r8
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x1;
    *(uint8_t*)0x7fff001fefeb = 0x80;
    *(uint8_t*)0x7fff001fefea = 0x3b;
    *(uint8_t*)0x7fff001fefe9 = 0x8e;
    *(uint64_t*)0x7fff001fefe8 = v8492;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v8887;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff5af = 0x0;
    *(uint8_t*)0x7fff001ff5ae = 0x0;
    *(uint8_t*)0x7fff001ff5ad = 0x0;
    *(uint8_t*)0x7fff001ff5ac = 0x0;
    *(uint8_t*)0x7fff001ff5ab = 0x0;
    *(uint8_t*)0x7fff001ff5aa = 0x0;
    *(uint8_t*)0x7fff001ff5a9 = 0x0;
    *(uint128_t*)0x7fff001ff5a8 = 0x0;
    *(uint8_t*)0x7fff001ff5a7 = 0x0;
    *(uint8_t*)0x7fff001ff5a6 = 0x0;
    *(uint8_t*)0x7fff001ff5a5 = 0x0;
    *(uint8_t*)0x7fff001ff5a4 = 0x0;
    *(uint8_t*)0x7fff001ff5a3 = 0x0;
    *(uint8_t*)0x7fff001ff5a2 = 0x0;
    *(uint8_t*)0x7fff001ff5a1 = 0x0;
    *(uint8_t*)0x7fff001ff5a0 = 0x0;
    *(uint8_t*)0x7fff001ff59f = 0x0;
    *(uint8_t*)0x7fff001ff59e = 0x0;
    *(uint8_t*)0x7fff001ff59d = 0x0;
    *(uint8_t*)0x7fff001ff59c = 0x0;
    *(uint8_t*)0x7fff001ff59b = 0x0;
    *(uint8_t*)0x7fff001ff59a = 0x0;
    *(uint8_t*)0x7fff001ff599 = 0x0;
    *(uint128_t*)0x7fff001ff598 = 0x0;
    *(uint8_t*)0x7fff001ff597 = 0x0;
    *(uint8_t*)0x7fff001ff596 = 0x0;
    *(uint8_t*)0x7fff001ff595 = 0x0;
    *(uint8_t*)0x7fff001ff594 = 0x0;
    *(uint8_t*)0x7fff001ff593 = 0x0;
    *(uint8_t*)0x7fff001ff592 = 0x0;
    *(uint8_t*)0x7fff001ff591 = 0x0;
    *(uint8_t*)0x7fff001ff590 = 0x0;
    *(uint8_t*)0x7fff001ff58f = 0x0;
    *(uint8_t*)0x7fff001ff58e = 0x0;
    *(uint8_t*)0x7fff001ff58d = 0x0;
    *(uint8_t*)0x7fff001ff58c = 0x0;
    *(uint8_t*)0x7fff001ff58b = 0x0;
    *(uint8_t*)0x7fff001ff58a = 0x0;
    *(uint8_t*)0x7fff001ff589 = 0x0;
    *(uint128_t*)0x7fff001ff588 = 0x0;
    *(uint8_t*)0x7fff001ff587 = 0x0;
    *(uint8_t*)0x7fff001ff586 = 0x0;
    *(uint8_t*)0x7fff001ff585 = 0x0;
    *(uint8_t*)0x7fff001ff584 = 0x0;
    *(uint8_t*)0x7fff001ff583 = 0x0;
    *(uint8_t*)0x7fff001ff582 = 0x0;
    *(uint8_t*)0x7fff001ff581 = 0x0;
    *(uint8_t*)0x7fff001ff580 = 0x0;
    *(uint8_t*)0x7fff001ff57f = 0x0;
    *(uint8_t*)0x7fff001ff57e = 0x0;
    *(uint8_t*)0x7fff001ff57d = 0x0;
    *(uint8_t*)0x7fff001ff57c = 0x0;
    *(uint8_t*)0x7fff001ff57b = 0x0;
    *(uint8_t*)0x7fff001ff57a = 0x0;
    *(uint8_t*)0x7fff001ff579 = 0x0;
    *(uint128_t*)0x7fff001ff578 = 0x0;
    *(uint8_t*)0x7fff001ff577 = 0x0;
    *(uint8_t*)0x7fff001ff576 = 0x0;
    *(uint8_t*)0x7fff001ff575 = 0x0;
    *(uint8_t*)0x7fff001ff574 = 0x0;
    *(uint8_t*)0x7fff001ff573 = 0x0;
    *(uint8_t*)0x7fff001ff572 = 0x0;
    *(uint8_t*)0x7fff001ff571 = 0x0;
    *(uint8_t*)0x7fff001ff570 = 0x0;
    *(uint8_t*)0x7fff001ff56f = 0x0;
    *(uint8_t*)0x7fff001ff56e = 0x0;
    *(uint8_t*)0x7fff001ff56d = 0x0;
    *(uint8_t*)0x7fff001ff56c = 0x0;
    *(uint8_t*)0x7fff001ff56b = 0x0;
    *(uint8_t*)0x7fff001ff56a = 0x0;
    *(uint8_t*)0x7fff001ff569 = 0x0;
    *(uint128_t*)0x7fff001ff568 = 0x0;
    *(uint8_t*)0x7fff001ff567 = 0x0;
    *(uint8_t*)0x7fff001ff566 = 0x0;
    *(uint8_t*)0x7fff001ff565 = 0x0;
    *(uint8_t*)0x7fff001ff564 = 0x0;
    *(uint8_t*)0x7fff001ff563 = 0x0;
    *(uint8_t*)0x7fff001ff562 = 0x0;
    *(uint8_t*)0x7fff001ff561 = 0x0;
    *(uint8_t*)0x7fff001ff560 = 0x0;
    *(uint8_t*)0x7fff001ff55f = 0x0;
    *(uint8_t*)0x7fff001ff55e = 0x0;
    *(uint8_t*)0x7fff001ff55d = 0x0;
    *(uint8_t*)0x7fff001ff55c = 0x0;
    *(uint8_t*)0x7fff001ff55b = 0x0;
    *(uint8_t*)0x7fff001ff55a = 0x0;
    *(uint8_t*)0x7fff001ff559 = 0x0;
    *(uint128_t*)0x7fff001ff558 = 0x0;
    *(uint8_t*)0x7fff001ff557 = 0x0;
    *(uint8_t*)0x7fff001ff556 = 0x0;
    *(uint8_t*)0x7fff001ff555 = 0x0;
    *(uint8_t*)0x7fff001ff554 = 0x0;
    *(uint8_t*)0x7fff001ff553 = 0x0;
    *(uint8_t*)0x7fff001ff552 = 0x0;
    *(uint8_t*)0x7fff001ff551 = 0x0;
    *(uint8_t*)0x7fff001ff550 = 0x0;
    *(uint8_t*)0x7fff001ff54f = 0x0;
    *(uint8_t*)0x7fff001ff54e = 0x0;
    *(uint8_t*)0x7fff001ff54d = 0x0;
    *(uint8_t*)0x7fff001ff54c = 0x0;
    *(uint8_t*)0x7fff001ff54b = 0x0;
    *(uint8_t*)0x7fff001ff54a = 0x0;
    *(uint8_t*)0x7fff001ff549 = 0x0;
    *(uint128_t*)0x7fff001ff548 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t332;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff547 = v2543;
    *(uint8_t*)0x7fff001ff546 = v2544;
    *(uint8_t*)0x7fff001ff545 = v2545;
    *(uint8_t*)0x7fff001ff544 = v2546;
    *(uint8_t*)0x7fff001ff543 = v2547;
    *(uint8_t*)0x7fff001ff542 = v2548;
    *(uint8_t*)0x7fff001ff541 = v2549;
    *(uint8_t*)0x7fff001ff540 = v2550;
    *(uint8_t*)0x7fff001ff53f = v8606;
    *(uint8_t*)0x7fff001ff53e = v8607;
    *(uint8_t*)0x7fff001ff53d = v8608;
    *(uint8_t*)0x7fff001ff53c = v8609;
    *(uint8_t*)0x7fff001ff53b = v8610;
    *(uint8_t*)0x7fff001ff53a = v8611;
    *(uint8_t*)0x7fff001ff539 = v8612;
    *(uint128_t*)0x7fff001ff538 = v9123;
    *(uint8_t*)0x7fff001ff537 = 0x0;
    *(uint8_t*)0x7fff001ff536 = 0x0;
    *(uint8_t*)0x7fff001ff535 = 0x0;
    *(uint8_t*)0x7fff001ff534 = 0x0;
    *(uint8_t*)0x7fff001ff533 = 0x0;
    *(uint8_t*)0x7fff001ff532 = 0x0;
    *(uint8_t*)0x7fff001ff531 = 0x0;
    *(uint8_t*)0x7fff001ff530 = 0x0;
    *(uint8_t*)0x7fff001ff52f = 0x0;
    *(uint8_t*)0x7fff001ff52e = 0x0;
    *(uint8_t*)0x7fff001ff52d = 0x0;
    *(uint8_t*)0x7fff001ff52c = 0x0;
    *(uint8_t*)0x7fff001ff52b = 0x0;
    *(uint8_t*)0x7fff001ff52a = 0x0;
    *(uint8_t*)0x7fff001ff529 = 0x0;
    *(uint128_t*)0x7fff001ff528 = 0x0;
    *(uint8_t*)0x7fff001ff527 = 0x0;
    *(uint8_t*)0x7fff001ff526 = 0x0;
    *(uint8_t*)0x7fff001ff525 = 0x0;
    *(uint8_t*)0x7fff001ff524 = 0x0;
    *(uint8_t*)0x7fff001ff523 = 0x0;
    *(uint8_t*)0x7fff001ff522 = 0x0;
    *(uint8_t*)0x7fff001ff521 = 0x0;
    *(uint8_t*)0x7fff001ff520 = 0x0;
    *(uint8_t*)0x7fff001ff51f = 0x0;
    *(uint8_t*)0x7fff001ff51e = 0x0;
    *(uint8_t*)0x7fff001ff51d = 0x0;
    *(uint8_t*)0x7fff001ff51c = 0x0;
    *(uint8_t*)0x7fff001ff51b = 0x0;
    *(uint8_t*)0x7fff001ff51a = 0x0;
    *(uint8_t*)0x7fff001ff519 = 0x0;
    *(uint128_t*)0x7fff001ff518 = 0x0;
    *(uint8_t*)0x7fff001ff517 = 0x0;
    *(uint8_t*)0x7fff001ff516 = 0x0;
    *(uint8_t*)0x7fff001ff515 = 0x0;
    *(uint8_t*)0x7fff001ff514 = 0x0;
    *(uint8_t*)0x7fff001ff513 = 0x0;
    *(uint8_t*)0x7fff001ff512 = 0x0;
    *(uint8_t*)0x7fff001ff511 = 0x0;
    *(uint8_t*)0x7fff001ff510 = 0x0;
    *(uint128_t*)0x7fff001ff508 = 0x0;
    *(uint8_t*)0x7fff001ff507 = 0x0;
    *(uint8_t*)0x7fff001ff506 = 0x0;
    *(uint8_t*)0x7fff001ff505 = 0x0;
    *(uint8_t*)0x7fff001ff504 = 0x0;
    *(uint8_t*)0x7fff001ff503 = 0x0;
    *(uint8_t*)0x7fff001ff502 = 0x0;
    *(uint8_t*)0x7fff001ff501 = 0x0;
    *(uint8_t*)0x7fff001ff500 = 0x0;
    *(uint8_t*)0x7fff001ff4ff = 0x0;
    *(uint8_t*)0x7fff001ff4fe = 0x0;
    *(uint8_t*)0x7fff001ff4fd = 0x0;
    *(uint8_t*)0x7fff001ff4fc = 0x0;
    *(uint8_t*)0x7fff001ff4fb = 0x0;
    *(uint8_t*)0x7fff001ff4fa = 0x0;
    *(uint8_t*)0x7fff001ff4f9 = 0x0;
    *(uint128_t*)0x7fff001ff4f8 = 0x0;
    *(uint8_t*)0x7fff001ff4f7 = 0x0;
    *(uint8_t*)0x7fff001ff4f6 = 0x0;
    *(uint8_t*)0x7fff001ff4f5 = 0x0;
    *(uint8_t*)0x7fff001ff4f4 = 0x0;
    *(uint8_t*)0x7fff001ff4f3 = 0x0;
    *(uint8_t*)0x7fff001ff4f2 = 0x0;
    *(uint8_t*)0x7fff001ff4f1 = 0x0;
    *(uint8_t*)0x7fff001ff4f0 = 0x0;
    *(uint8_t*)0x7fff001ff4ef = 0x0;
    *(uint8_t*)0x7fff001ff4ee = 0x0;
    *(uint8_t*)0x7fff001ff4ed = 0x0;
    *(uint8_t*)0x7fff001ff4ec = 0x0;
    *(uint8_t*)0x7fff001ff4eb = 0x0;
    *(uint8_t*)0x7fff001ff4ea = 0x0;
    *(uint8_t*)0x7fff001ff4e9 = 0x0;
    *(uint128_t*)0x7fff001ff4e8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t333;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff4e7 = v2415;
    *(uint8_t*)0x7fff001ff4e6 = v2416;
    *(uint8_t*)0x7fff001ff4e5 = v2417;
    *(uint8_t*)0x7fff001ff4e4 = v2418;
    *(uint8_t*)0x7fff001ff4e3 = v2419;
    *(uint8_t*)0x7fff001ff4e2 = v2420;
    *(uint8_t*)0x7fff001ff4e1 = v2421;
    *(uint8_t*)0x7fff001ff4e0 = v2422;
    *(uint8_t*)0x7fff001ff4df = v2401;
    *(uint8_t*)0x7fff001ff4de = v2402;
    *(uint8_t*)0x7fff001ff4dd = v2403;
    *(uint8_t*)0x7fff001ff4dc = v2404;
    *(uint8_t*)0x7fff001ff4db = v2405;
    *(uint8_t*)0x7fff001ff4da = v2406;
    *(uint8_t*)0x7fff001ff4d9 = v2407;
    *(uint128_t*)0x7fff001ff4d8 = v9304;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t334;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff4d7 = v8571;
    *(uint8_t*)0x7fff001ff4d6 = v8572;
    *(uint8_t*)0x7fff001ff4d5 = v8573;
    *(uint8_t*)0x7fff001ff4d4 = v8574;
    *(uint8_t*)0x7fff001ff4d3 = v8575;
    *(uint8_t*)0x7fff001ff4d2 = v8576;
    *(uint8_t*)0x7fff001ff4d1 = v8577;
    *(uint8_t*)0x7fff001ff4d0 = v8578;
    *(uint8_t*)0x7fff001ff4cf = v2357;
    *(uint8_t*)0x7fff001ff4ce = v2358;
    *(uint8_t*)0x7fff001ff4cd = v2359;
    *(uint8_t*)0x7fff001ff4cc = v2360;
    *(uint8_t*)0x7fff001ff4cb = v2361;
    *(uint8_t*)0x7fff001ff4ca = v2362;
    *(uint8_t*)0x7fff001ff4c9 = v2363;
    *(uint128_t*)0x7fff001ff4c8 = v9335;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t335;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff4c7 = v2365;
    *(uint8_t*)0x7fff001ff4c6 = v2366;
    *(uint8_t*)0x7fff001ff4c5 = v2367;
    *(uint8_t*)0x7fff001ff4c4 = v2368;
    *(uint8_t*)0x7fff001ff4c3 = v2369;
    *(uint8_t*)0x7fff001ff4c2 = v2370;
    *(uint8_t*)0x7fff001ff4c1 = v2371;
    *(uint8_t*)0x7fff001ff4c0 = v2372;
    *(uint8_t*)0x7fff001ff4bf = v8560;
    *(uint8_t*)0x7fff001ff4be = v8561;
    *(uint8_t*)0x7fff001ff4bd = v8562;
    *(uint8_t*)0x7fff001ff4bc = v8563;
    *(uint8_t*)0x7fff001ff4bb = v8564;
    *(uint8_t*)0x7fff001ff4ba = v8565;
    *(uint8_t*)0x7fff001ff4b9 = v8566;
    *(uint128_t*)0x7fff001ff4b8 = v9366;
    *(uint8_t*)0x7fff001ff4b7 = 0x0;
    *(uint8_t*)0x7fff001ff4b6 = 0x0;
    *(uint8_t*)0x7fff001ff4b5 = 0x0;
    *(uint8_t*)0x7fff001ff4b4 = 0x0;
    *(uint8_t*)0x7fff001ff4b3 = 0x0;
    *(uint8_t*)0x7fff001ff4b2 = 0x0;
    *(uint8_t*)0x7fff001ff4b1 = 0x0;
    *(uint8_t*)0x7fff001ff4b0 = 0x0;
    *(uint8_t*)0x7fff001ff4af = 0x0;
    *(uint8_t*)0x7fff001ff4ae = 0x0;
    *(uint8_t*)0x7fff001ff4ad = 0x0;
    *(uint8_t*)0x7fff001ff4ac = 0x0;
    *(uint8_t*)0x7fff001ff4ab = 0x0;
    *(uint8_t*)0x7fff001ff4aa = 0x0;
    *(uint8_t*)0x7fff001ff4a9 = 0x0;
    *(uint128_t*)0x7fff001ff4a8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t336;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff4a7 = v2316;
    *(uint8_t*)0x7fff001ff4a6 = v2317;
    *(uint8_t*)0x7fff001ff4a5 = v2318;
    *(uint8_t*)0x7fff001ff4a4 = v2319;
    *(uint8_t*)0x7fff001ff4a3 = v2320;
    *(uint8_t*)0x7fff001ff4a2 = v2321;
    *(uint8_t*)0x7fff001ff4a1 = v2322;
    *(uint8_t*)0x7fff001ff4a0 = v2323;
    *(uint8_t*)0x7fff001ff49f = v2305;
    *(uint8_t*)0x7fff001ff49e = v2306;
    *(uint8_t*)0x7fff001ff49d = v2307;
    *(uint8_t*)0x7fff001ff49c = v2308;
    *(uint8_t*)0x7fff001ff49b = v2309;
    *(uint8_t*)0x7fff001ff49a = v2310;
    *(uint8_t*)0x7fff001ff499 = v2311;
    *(uint128_t*)0x7fff001ff498 = v9427;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t337;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff497 = v8547;
    *(uint8_t*)0x7fff001ff496 = v8548;
    *(uint8_t*)0x7fff001ff495 = v8549;
    *(uint8_t*)0x7fff001ff494 = v8550;
    *(uint8_t*)0x7fff001ff493 = v8551;
    *(uint8_t*)0x7fff001ff492 = v8552;
    *(uint8_t*)0x7fff001ff491 = v8553;
    *(uint8_t*)0x7fff001ff48f = v2275;
    *(uint8_t*)0x7fff001ff48e = v2276;
    *(uint8_t*)0x7fff001ff48d = v2277;
    *(uint8_t*)0x7fff001ff48c = v2278;
    *(uint8_t*)0x7fff001ff48b = v2279;
    *(uint8_t*)0x7fff001ff48a = v2280;
    *(uint8_t*)0x7fff001ff489 = v2281;
    *(uint128_t*)0x7fff001ff488 = v9458;
    *(uint8_t*)0x7fff001ff487 = 0x0;
    *(uint8_t*)0x7fff001ff486 = 0x0;
    *(uint8_t*)0x7fff001ff485 = 0x0;
    *(uint8_t*)0x7fff001ff484 = 0x0;
    *(uint8_t*)0x7fff001ff483 = 0x0;
    *(uint8_t*)0x7fff001ff482 = 0x0;
    *(uint8_t*)0x7fff001ff481 = 0x0;
    *(uint8_t*)0x7fff001ff480 = 0x0;
    *(uint8_t*)0x7fff001ff47f = 0x0;
    *(uint8_t*)0x7fff001ff47e = 0x0;
    *(uint8_t*)0x7fff001ff47d = 0x0;
    *(uint8_t*)0x7fff001ff47c = 0x0;
    *(uint8_t*)0x7fff001ff47b = 0x0;
    *(uint8_t*)0x7fff001ff47a = 0x0;
    *(uint8_t*)0x7fff001ff479 = 0x0;
    *(uint128_t*)0x7fff001ff478 = 0x0;
    *(uint8_t*)0x7fff001ff477 = 0x0;
    *(uint8_t*)0x7fff001ff476 = 0x0;
    *(uint8_t*)0x7fff001ff475 = 0x0;
    *(uint8_t*)0x7fff001ff474 = 0x0;
    *(uint8_t*)0x7fff001ff473 = 0x0;
    *(uint8_t*)0x7fff001ff472 = 0x0;
    *(uint8_t*)0x7fff001ff471 = 0x0;
    *(uint8_t*)0x7fff001ff470 = 0x0;
    *(uint8_t*)0x7fff001ff46f = 0x0;
    *(uint8_t*)0x7fff001ff46e = 0x0;
    *(uint8_t*)0x7fff001ff46d = 0x0;
    *(uint8_t*)0x7fff001ff46c = 0x1;
    *(uint8_t*)0x7fff001ff46b = 0x7f;
    *(uint8_t*)0x7fff001ff46a = 0xff;
    *(uint8_t*)0x7fff001ff469 = 0xb6;
    *(uint128_t*)0x7fff001ff468 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff467 = 0x0;
    *(uint8_t*)0x7fff001ff466 = 0x0;
    *(uint8_t*)0x7fff001ff465 = 0x0;
    *(uint8_t*)0x7fff001ff464 = 0x0;
    *(uint8_t*)0x7fff001ff463 = 0x0;
    *(uint8_t*)0x7fff001ff462 = 0x0;
    *(uint8_t*)0x7fff001ff461 = 0x0;
    *(uint8_t*)0x7fff001ff460 = 0x0;
    *(uint8_t*)0x7fff001ff45f = 0x0;
    *(uint8_t*)0x7fff001ff45e = 0x0;
    *(uint8_t*)0x7fff001ff45d = 0x0;
    *(uint8_t*)0x7fff001ff45c = 0x0;
    *(uint8_t*)0x7fff001ff45b = 0x0;
    *(uint8_t*)0x7fff001ff45a = 0x0;
    *(uint8_t*)0x7fff001ff459 = 0x0;
    *(uint128_t*)0x7fff001ff458 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t338;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff457 = v2165;
    *(uint8_t*)0x7fff001ff456 = v2166;
    *(uint8_t*)0x7fff001ff455 = v2167;
    *(uint8_t*)0x7fff001ff454 = v2168;
    *(uint8_t*)0x7fff001ff453 = v2169;
    *(uint8_t*)0x7fff001ff452 = v2170;
    *(uint8_t*)0x7fff001ff451 = v2171;
    *(uint8_t*)0x7fff001ff44f = v2146;
    *(uint8_t*)0x7fff001ff44e = v2147;
    *(uint8_t*)0x7fff001ff44d = v2148;
    *(uint8_t*)0x7fff001ff44c = v2149;
    *(uint8_t*)0x7fff001ff44b = v2150;
    *(uint8_t*)0x7fff001ff44a = v2151;
    *(uint8_t*)0x7fff001ff449 = v2152;
    *(uint128_t*)0x7fff001ff448 = v9579;
    *(uint8_t*)0x7fff001ff447 = 0x0;
    *(uint8_t*)0x7fff001ff446 = 0x0;
    *(uint8_t*)0x7fff001ff445 = 0x0;
    *(uint8_t*)0x7fff001ff444 = 0x0;
    *(uint8_t*)0x7fff001ff443 = 0x0;
    *(uint8_t*)0x7fff001ff442 = 0x0;
    *(uint8_t*)0x7fff001ff441 = 0x0;
    *(uint8_t*)0x7fff001ff440 = 0x0;
    *(uint8_t*)0x7fff001ff43f = 0x0;
    *(uint8_t*)0x7fff001ff43e = 0x0;
    *(uint8_t*)0x7fff001ff43d = 0x0;
    *(uint8_t*)0x7fff001ff43c = 0x0;
    *(uint8_t*)0x7fff001ff43b = 0x0;
    *(uint8_t*)0x7fff001ff43a = 0x0;
    *(uint8_t*)0x7fff001ff439 = 0x0;
    *(uint128_t*)0x7fff001ff438 = 0x0;
    *(uint8_t*)0x7fff001ff437 = 0x0;
    *(uint8_t*)0x7fff001ff436 = 0x0;
    *(uint8_t*)0x7fff001ff435 = 0x0;
    *(uint8_t*)0x7fff001ff434 = 0x0;
    *(uint8_t*)0x7fff001ff433 = 0x0;
    *(uint8_t*)0x7fff001ff432 = 0x0;
    *(uint8_t*)0x7fff001ff431 = 0x0;
    *(uint8_t*)0x7fff001ff430 = 0x0;
    *(uint8_t*)0x7fff001ff42f = 0x0;
    *(uint8_t*)0x7fff001ff42e = 0x0;
    *(uint8_t*)0x7fff001ff42d = 0x0;
    *(uint8_t*)0x7fff001ff42c = 0x0;
    *(uint8_t*)0x7fff001ff42b = 0x0;
    *(uint8_t*)0x7fff001ff42a = 0x0;
    *(uint8_t*)0x7fff001ff429 = 0x0;
    *(uint128_t*)0x7fff001ff428 = 0x2;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t339;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff427 = v8534;
    *(uint8_t*)0x7fff001ff426 = v8535;
    *(uint8_t*)0x7fff001ff425 = v8536;
    *(uint8_t*)0x7fff001ff424 = v8537;
    *(uint8_t*)0x7fff001ff423 = v8538;
    *(uint8_t*)0x7fff001ff422 = v8539;
    *(uint8_t*)0x7fff001ff421 = v8540;
    *(uint8_t*)0x7fff001ff41f = v8521;
    *(uint8_t*)0x7fff001ff41e = v8522;
    *(uint8_t*)0x7fff001ff41d = v8523;
    *(uint8_t*)0x7fff001ff41c = v8524;
    *(uint8_t*)0x7fff001ff41b = v8525;
    *(uint8_t*)0x7fff001ff41a = v8526;
    *(uint8_t*)0x7fff001ff419 = v8527;
    *(uint128_t*)0x7fff001ff418 = v9670;

    // 0x180a3e4c1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff418 = v9725;

    // 0x180a3e4d2: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff5bf = 0xef;
    *(uint8_t*)0x7fff001ff5be = 0x2a;
    *(uint8_t*)0x7fff001ff5bd = 0xf0;
    *(uint8_t*)0x7fff001ff5bc = 0x71;
    *(uint8_t*)0x7fff001ff5bb = 0xf;
    *(uint8_t*)0x7fff001ff5ba = 0xa5;
    *(uint8_t*)0x7fff001ff5b9 = 0x1e;
    *(uint64_t*)0x7fff001ff5b8 = v9746;

    // 0x18123704c: push rbp
    *(uint8_t*)0x7fff001ff407 = t340;
    *(uint8_t*)0x7fff001ff406 = t341;
    *(uint8_t*)0x7fff001ff405 = t342;
    *(uint8_t*)0x7fff001ff404 = t343;
    *(uint8_t*)0x7fff001ff403 = t344;
    *(uint8_t*)0x7fff001ff402 = t345;
    *(uint8_t*)0x7fff001ff401 = t346;
    *(uint64_t*)0x7fff001ff400 = v8883;

    // 0x181237062: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff3b7 = 0x0;
    *(uint8_t*)0x7fff001ff3b6 = 0x0;
    *(uint8_t*)0x7fff001ff3b5 = 0x0;
    *(uint8_t*)0x7fff001ff3b4 = 0x0;
    *(uint8_t*)0x7fff001ff3b3 = 0x0;
    *(uint8_t*)0x7fff001ff3b2 = 0x0;
    *(uint8_t*)0x7fff001ff3b1 = 0x0;
    *(uint64_t*)0x7fff001ff3b0 = v9809;

    // 0x181237093: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001ff3af = 0x0;
    *(uint8_t*)0x7fff001ff3ae = 0x0;
    *(uint8_t*)0x7fff001ff3ad = 0x0;
    *(uint8_t*)0x7fff001ff3ac = 0x0;
    *(uint8_t*)0x7fff001ff3ab = 0x0;
    *(uint8_t*)0x7fff001ff3aa = 0x0;
    *(uint8_t*)0x7fff001ff3a9 = 0x0;
    *(uint64_t*)0x7fff001ff3a8 = v9826;

    // 0x18123709e: cmp rdi, 0x48
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812370ba: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001ff3f0 = v9895;

    // 0x1812370d4: cmp r8, rdx
    *(bytes<0>*)<sym> = v9957;

    // 0x1812370da: cmp rdi, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x1812371d7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812371e8: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001ff3e8 = v10300;

    // 0x1812371ef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001ff33f = 0x0;
    *(uint8_t*)0x7fff001ff33e = 0x0;
    *(uint8_t*)0x7fff001ff33d = 0x0;
    *(uint8_t*)0x7fff001ff33c = 0x0;
    *(uint8_t*)0x7fff001ff33b = 0x0;
    *(uint8_t*)0x7fff001ff33a = 0x0;
    *(uint8_t*)0x7fff001ff339 = 0x0;
    *(uint64_t*)0x7fff001ff338 = v10293;

    // 0x181237202: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x64355f919372e56c;

    // 0x181237260: mov qword ptr [rbp - 0x48], r14
    *(uint8_t*)0x7fff001ff3bf = 0x14;
    *(uint8_t*)0x7fff001ff3be = 0xe1;
    *(uint8_t*)0x7fff001ff3bd = 0x13;
    *(uint8_t*)0x7fff001ff3bc = 0xa0;
    *(uint8_t*)0x7fff001ff3bb = 0x3d;
    *(uint8_t*)0x7fff001ff3ba = 0x27;
    *(uint8_t*)0x7fff001ff3b9 = 0xc3;
    *(uint64_t*)0x7fff001ff3b8 = v10440;

    // 0x1812372f3: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001ff3df = t347;
    *(uint8_t*)0x7fff001ff3de = t348;
    *(uint8_t*)0x7fff001ff3dd = t349;
    *(uint8_t*)0x7fff001ff3dc = t350;
    *(uint8_t*)0x7fff001ff3db = t351;
    *(uint8_t*)0x7fff001ff3da = t352;
    *(uint8_t*)0x7fff001ff3d9 = t353;
    *(uint64_t*)0x7fff001ff3d8 = v10378;

    // 0x181237349: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001ff327 = t354;
    *(uint8_t*)0x7fff001ff326 = t355;
    *(uint8_t*)0x7fff001ff325 = t356;
    *(uint8_t*)0x7fff001ff324 = t357;
    *(uint8_t*)0x7fff001ff323 = t358;
    *(uint8_t*)0x7fff001ff322 = t359;
    *(uint8_t*)0x7fff001ff321 = t360;
    *(uint64_t*)0x7fff001ff320 = v10714;

    // 0x181237354: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001ff3e0 = v10733;

    // 0x18123736f: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001ff32f = 0x0;
    *(uint8_t*)0x7fff001ff32e = 0x0;
    *(uint8_t*)0x7fff001ff32d = 0x0;
    *(uint8_t*)0x7fff001ff32c = 0x0;
    *(uint8_t*)0x7fff001ff32b = 0x0;
    *(uint8_t*)0x7fff001ff32a = 0x0;
    *(uint8_t*)0x7fff001ff329 = 0x0;
    *(uint64_t*)0x7fff001ff328 = v10764;

    // 0x1812373b6: and ecx, edx
    *(bytes<0>*)<sym> = t361;

    // 0x1812373b8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001ff337 = t362;
    *(uint8_t*)0x7fff001ff336 = t363;
    *(uint8_t*)0x7fff001ff335 = t364;
    *(uint8_t*)0x7fff001ff334 = t365;
    *(uint8_t*)0x7fff001ff333 = t366;
    *(uint8_t*)0x7fff001ff332 = t367;
    *(uint8_t*)0x7fff001ff331 = t368;
    *(uint64_t*)0x7fff001ff330 = v10853;

    // 0x1812373ea: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5b0d65643855448d;

    // 0x1812373ed: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff3fe = 0x0;

    // 0x1812373fb: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x5b0d65643855448e;

    // 0x18123749e: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001ff387 = 0x78;
    *(uint8_t*)0x7fff001ff386 = 0xa6;
    *(uint8_t*)0x7fff001ff385 = 0xf2;
    *(uint8_t*)0x7fff001ff384 = 0xbe;
    *(uint8_t*)0x7fff001ff383 = 0xcc;
    *(uint8_t*)0x7fff001ff382 = 0x8f;
    *(uint8_t*)0x7fff001ff381 = 0x75;
    *(uint64_t*)0x7fff001ff380 = v11108;

    // 0x1812374b9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001ff38f = 0xce;
    *(uint8_t*)0x7fff001ff38e = 0x65;
    *(uint8_t*)0x7fff001ff38d = 0xa7;
    *(uint8_t*)0x7fff001ff38c = 0x79;
    *(uint8_t*)0x7fff001ff38b = 0x8;
    *(uint8_t*)0x7fff001ff38a = 0xf6;
    *(uint8_t*)0x7fff001ff389 = 0x56;
    *(uint64_t*)0x7fff001ff388 = v11148;

    // 0x1812374d7: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff3c7 = 0x0;
    *(uint8_t*)0x7fff001ff3c6 = 0x0;
    *(uint8_t*)0x7fff001ff3c5 = 0x0;
    *(uint8_t*)0x7fff001ff3c4 = 0x0;
    *(uint8_t*)0x7fff001ff3c3 = 0x0;
    *(uint8_t*)0x7fff001ff3c2 = 0x0;
    *(uint8_t*)0x7fff001ff3c1 = 0x0;
    *(uint64_t*)0x7fff001ff3c0 = v11189;

    // 0x1812374e8: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001ff39f = 0x0;
    *(uint8_t*)0x7fff001ff39e = 0x0;
    *(uint8_t*)0x7fff001ff39d = 0x0;
    *(uint8_t*)0x7fff001ff39c = 0x0;
    *(uint8_t*)0x7fff001ff39b = 0x0;
    *(uint8_t*)0x7fff001ff39a = 0x0;
    *(uint8_t*)0x7fff001ff399 = 0x0;
    *(uint64_t*)0x7fff001ff398 = v10959;

    // 0x18123752c: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001ff397 = 0x3a;
    *(uint8_t*)0x7fff001ff396 = 0x1e;
    *(uint8_t*)0x7fff001ff395 = 0x1a;
    *(uint8_t*)0x7fff001ff394 = 0x2;
    *(uint8_t*)0x7fff001ff393 = 0xc9;
    *(uint8_t*)0x7fff001ff392 = 0xf2;
    *(uint8_t*)0x7fff001ff391 = 0x51;
    *(uint64_t*)0x7fff001ff390 = v11302;

    // 0x181237560: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001ff34f = 0x0;
    *(uint8_t*)0x7fff001ff34e = 0x0;
    *(uint8_t*)0x7fff001ff34d = 0x0;
    *(uint8_t*)0x7fff001ff34c = 0x0;
    *(uint8_t*)0x7fff001ff34b = 0x0;
    *(uint8_t*)0x7fff001ff34a = 0x0;
    *(uint8_t*)0x7fff001ff349 = 0x0;
    *(uint64_t*)0x7fff001ff348 = v11366;

    // 0x181237571: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001ff347 = 0xdd;
    *(uint8_t*)0x7fff001ff346 = 0xe0;
    *(uint8_t*)0x7fff001ff345 = 0x8f;
    *(uint8_t*)0x7fff001ff344 = 0x70;
    *(uint8_t*)0x7fff001ff343 = 0x7c;
    *(uint8_t*)0x7fff001ff342 = 0x29;
    *(uint8_t*)0x7fff001ff341 = 0x53;
    *(uint64_t*)0x7fff001ff340 = v11395;

    // 0x181237584: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001ff3a7 = t369;
    *(uint8_t*)0x7fff001ff3a6 = t370;
    *(uint8_t*)0x7fff001ff3a5 = t371;
    *(uint8_t*)0x7fff001ff3a4 = t372;
    *(uint8_t*)0x7fff001ff3a3 = t373;
    *(uint8_t*)0x7fff001ff3a2 = t374;
    *(uint8_t*)0x7fff001ff3a1 = t375;
    *(uint64_t*)0x7fff001ff3a0 = v11202;

    // 0x1812375a3: cmp r9, rax
    *(bytes<0>*)<sym> = 0x32f1b22fe79da694;

    // 0x1812375a6: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001ff3cf = 0xef;
    *(uint8_t*)0x7fff001ff3ce = 0x2a;
    *(uint8_t*)0x7fff001ff3cd = 0xf0;
    *(uint8_t*)0x7fff001ff3cc = 0x71;
    *(uint8_t*)0x7fff001ff3cb = 0xf;
    *(uint8_t*)0x7fff001ff3ca = 0xa5;
    *(uint8_t*)0x7fff001ff3c9 = 0x1e;
    *(uint64_t*)0x7fff001ff3c8 = v11168;

    // 0x1812375ad: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001ff3ff = 0x1;

    // 0x181237679: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001ff3d0 = v11701;

    // 0x1812376be: mov qword ptr [rbp - 0x88], r14
    *(uint8_t*)0x7fff001ff37f = 0xa;
    *(uint8_t*)0x7fff001ff37e = 0x80;
    *(uint8_t*)0x7fff001ff37d = 0xe7;
    *(uint8_t*)0x7fff001ff37c = 0xc0;
    *(uint8_t*)0x7fff001ff37b = 0xa9;
    *(uint8_t*)0x7fff001ff37a = 0xb3;
    *(uint8_t*)0x7fff001ff379 = 0xfa;
    *(uint64_t*)0x7fff001ff378 = v11781;

    // 0x1812376c9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001ff377 = 0x0;
    *(uint8_t*)0x7fff001ff376 = 0x0;
    *(uint8_t*)0x7fff001ff375 = 0x0;
    *(uint8_t*)0x7fff001ff374 = 0x1;
    *(uint8_t*)0x7fff001ff373 = 0x7f;
    *(uint8_t*)0x7fff001ff372 = 0xff;
    *(uint8_t*)0x7fff001ff371 = 0xb6;
    *(uint64_t*)0x7fff001ff370 = v11794;

    // 0x1812376d4: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001ff3f7 = t376;
    *(uint8_t*)0x7fff001ff3f6 = t377;
    *(uint8_t*)0x7fff001ff3f5 = t378;
    *(uint8_t*)0x7fff001ff3f4 = t379;
    *(uint8_t*)0x7fff001ff3f3 = t380;
    *(uint8_t*)0x7fff001ff3f2 = t381;
    *(uint8_t*)0x7fff001ff3f1 = t382;
    *(uint64_t*)0x7fff001ff3f0 = v11807;

    // 0x1812376df: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001ff35f = t383;
    *(uint8_t*)0x7fff001ff35e = t384;
    *(uint8_t*)0x7fff001ff35d = t385;
    *(uint8_t*)0x7fff001ff35c = t386;
    *(uint8_t*)0x7fff001ff35b = t387;
    *(uint8_t*)0x7fff001ff35a = t388;
    *(uint8_t*)0x7fff001ff359 = t389;
    *(uint64_t*)0x7fff001ff358 = v11820;

    // 0x1812376ed: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001ff367 = t390;
    *(uint8_t*)0x7fff001ff366 = t391;
    *(uint8_t*)0x7fff001ff365 = t392;
    *(uint8_t*)0x7fff001ff364 = t393;
    *(uint8_t*)0x7fff001ff363 = t394;
    *(uint8_t*)0x7fff001ff362 = t395;
    *(uint8_t*)0x7fff001ff361 = t396;
    *(uint64_t*)0x7fff001ff360 = v11833;

    // 0x1812376fb: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001ff3ef = t397;
    *(uint8_t*)0x7fff001ff3ee = t398;
    *(uint8_t*)0x7fff001ff3ed = t399;
    *(uint8_t*)0x7fff001ff3ec = t400;
    *(uint8_t*)0x7fff001ff3eb = t401;
    *(uint8_t*)0x7fff001ff3ea = t402;
    *(uint8_t*)0x7fff001ff3e9 = t403;
    *(uint64_t*)0x7fff001ff3e8 = v11846;

    // 0x181237706: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001ff357 = 0x0;
    *(uint8_t*)0x7fff001ff356 = 0x0;
    *(uint8_t*)0x7fff001ff355 = 0x0;
    *(uint8_t*)0x7fff001ff354 = 0x0;
    *(uint8_t*)0x7fff001ff353 = 0x0;
    *(uint8_t*)0x7fff001ff352 = 0x0;
    *(uint8_t*)0x7fff001ff351 = 0x0;
    *(uint64_t*)0x7fff001ff350 = v11859;

    // 0x18123770d: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001ff36f = 0x0;
    *(uint8_t*)0x7fff001ff36e = 0x0;
    *(uint8_t*)0x7fff001ff36d = 0x0;
    *(uint8_t*)0x7fff001ff36c = 0x0;
    *(uint8_t*)0x7fff001ff36b = 0x0;
    *(uint8_t*)0x7fff001ff36a = 0x0;
    *(uint8_t*)0x7fff001ff369 = 0x0;
    *(uint64_t*)0x7fff001ff368 = v11485;

    // 0x181237718: mov dword ptr [r15 + rcx], r8d
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint8_t*)0x7fff001ff318 = 0x0;
    *(uint32_t*)0x7fff001ff318 = 0x0;

    // 0x181237737: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x4b47746cf3ea15c7;

    // 0x1812377a8: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff3e7 = t404;
    *(uint8_t*)0x7fff001ff3e6 = t405;
    *(uint8_t*)0x7fff001ff3e5 = t406;
    *(uint8_t*)0x7fff001ff3e4 = t407;
    *(uint8_t*)0x7fff001ff3e3 = t408;
    *(uint8_t*)0x7fff001ff3e2 = t409;
    *(uint8_t*)0x7fff001ff3e1 = t410;
    *(uint64_t*)0x7fff001ff3e0 = v12073;

    // 0x1812377ed: mov qword ptr [r11], r8
    *(uint8_t*)0x7fff001ff41f = t411;
    *(uint8_t*)0x7fff001ff41e = t412;
    *(uint8_t*)0x7fff001ff41d = t413;
    *(uint8_t*)0x7fff001ff41c = t414;
    *(uint8_t*)0x7fff001ff41b = t415;
    *(uint8_t*)0x7fff001ff41a = t416;
    *(uint8_t*)0x7fff001ff419 = t417;
    *(uint64_t*)0x7fff001ff418 = v12081;

    // 0x1812377f0: mov qword ptr [r11 + 8], rcx
    *(uint8_t*)0x7fff001ff427 = t418;
    *(uint8_t*)0x7fff001ff426 = t419;
    *(uint8_t*)0x7fff001ff425 = t420;
    *(uint8_t*)0x7fff001ff424 = t421;
    *(uint8_t*)0x7fff001ff423 = t422;
    *(uint8_t*)0x7fff001ff422 = t423;
    *(uint8_t*)0x7fff001ff421 = t424;
    *(uint64_t*)0x7fff001ff420 = v12177;

    // 0x181237806: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001ff3f7 = t425;
    *(uint8_t*)0x7fff001ff3f6 = t426;
    *(uint8_t*)0x7fff001ff3f5 = t427;
    *(uint8_t*)0x7fff001ff3f4 = t428;
    *(uint8_t*)0x7fff001ff3f3 = t429;
    *(uint8_t*)0x7fff001ff3f2 = t430;
    *(uint8_t*)0x7fff001ff3f1 = t431;
    *(uint64_t*)0x7fff001ff3f0 = v12225;

    // 0x18123785f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001ff3df = 0x4;
    *(uint8_t*)0x7fff001ff3de = 0x73;
    *(uint8_t*)0x7fff001ff3dd = 0x55;
    *(uint8_t*)0x7fff001ff3dc = 0x65;
    *(uint8_t*)0x7fff001ff3db = 0xa0;
    *(uint8_t*)0x7fff001ff3da = 0xe5;
    *(uint8_t*)0x7fff001ff3d9 = 0x37;
    *(uint64_t*)0x7fff001ff3d8 = v12299;

    // 0x181237894: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001ff3d7 = t432;
    *(uint8_t*)0x7fff001ff3d6 = t433;
    *(uint8_t*)0x7fff001ff3d5 = t434;
    *(uint8_t*)0x7fff001ff3d4 = t435;
    *(uint8_t*)0x7fff001ff3d3 = t436;
    *(uint8_t*)0x7fff001ff3d2 = t437;
    *(uint8_t*)0x7fff001ff3d1 = t438;
    *(uint64_t*)0x7fff001ff3d0 = v12356;

    // 0x1812378bc: mov qword ptr [r11 + 0x38], rcx
    *(uint8_t*)0x7fff001ff457 = t439;
    *(uint8_t*)0x7fff001ff456 = t440;
    *(uint8_t*)0x7fff001ff455 = t441;
    *(uint8_t*)0x7fff001ff454 = t442;
    *(uint8_t*)0x7fff001ff453 = t443;
    *(uint8_t*)0x7fff001ff452 = t444;
    *(uint8_t*)0x7fff001ff451 = t445;
    *(uint64_t*)0x7fff001ff450 = v12404;

    // 0x181237947: mov qword ptr [r11 + 0x78], rcx
    *(uint8_t*)0x7fff001ff497 = t446;
    *(uint8_t*)0x7fff001ff496 = t447;
    *(uint8_t*)0x7fff001ff495 = t448;
    *(uint8_t*)0x7fff001ff494 = t449;
    *(uint8_t*)0x7fff001ff493 = t450;
    *(uint8_t*)0x7fff001ff492 = t451;
    *(uint8_t*)0x7fff001ff491 = t452;
    *(uint64_t*)0x7fff001ff490 = v12598;

    // 0x1812379a0: mov qword ptr [r11 + 0x80], r8
    *(uint8_t*)0x7fff001ff49f = t453;
    *(uint8_t*)0x7fff001ff49e = t454;
    *(uint8_t*)0x7fff001ff49d = t455;
    *(uint8_t*)0x7fff001ff49c = t456;
    *(uint8_t*)0x7fff001ff49b = t457;
    *(uint8_t*)0x7fff001ff49a = t458;
    *(uint8_t*)0x7fff001ff499 = t459;
    *(uint64_t*)0x7fff001ff498 = v12709;

    // 0x1812379b8: mov qword ptr [r11 + 0xa0], rdi
    *(uint8_t*)0x7fff001ff4bf = t460;
    *(uint8_t*)0x7fff001ff4be = t461;
    *(uint8_t*)0x7fff001ff4bd = t462;
    *(uint8_t*)0x7fff001ff4bc = t463;
    *(uint8_t*)0x7fff001ff4bb = t464;
    *(uint8_t*)0x7fff001ff4ba = t465;
    *(uint8_t*)0x7fff001ff4b9 = t466;
    *(uint64_t*)0x7fff001ff4b8 = v12742;

    // 0x1812379da: mov qword ptr [r11 + 0xf0], rdi
    *(uint8_t*)0x7fff001ff50f = 0x0;
    *(uint8_t*)0x7fff001ff50e = 0x0;
    *(uint8_t*)0x7fff001ff50d = 0x0;
    *(uint8_t*)0x7fff001ff50c = 0x0;
    *(uint8_t*)0x7fff001ff50b = 0x0;
    *(uint8_t*)0x7fff001ff50a = 0x0;
    *(uint8_t*)0x7fff001ff509 = 0x0;
    *(uint64_t*)0x7fff001ff508 = v12778;

    // 0x1812379ff: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001ff5b7 = 0x0;
    *(uint8_t*)0x7fff001ff5b6 = 0x0;
    *(uint8_t*)0x7fff001ff5b5 = 0x0;
    *(uint8_t*)0x7fff001ff5b4 = 0x1;
    *(uint8_t*)0x7fff001ff5b3 = 0x80;
    *(uint8_t*)0x7fff001ff5b2 = 0x3b;
    *(uint8_t*)0x7fff001ff5b1 = 0x22;
    *(uint64_t*)0x7fff001ff5b0 = v12825;

    // 0x1803f26be: call 0x180390039
    *(uint8_t*)0x7fff001ff417 = 0x0;
    *(uint8_t*)0x7fff001ff416 = 0x0;
    *(uint8_t*)0x7fff001ff415 = 0x0;
    *(uint8_t*)0x7fff001ff414 = 0x1;
    *(uint8_t*)0x7fff001ff413 = 0x80;
    *(uint8_t*)0x7fff001ff412 = 0x3f;
    *(uint8_t*)0x7fff001ff411 = 0x26;
    *(uint64_t*)0x7fff001ff410 = 0x1803f26c3;
```
