# Devirtualized pseudocode — chain driver_140498436

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140498436` |
| seed | `0x93e5bad6f2f1956` |
| insns_emulated | `4000` |
| expected_insns | `1191` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1576` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1105 |
| raw mem_writes | 6844 |
| stmts after lifting | 2539 |
| constant-only writes before fold | 1459 |
| constant-only writes after fold  | 1459 |
| byte-stores coalesced | 132 |
| stmts killed by DCE | 798 |
| CSE duplicate RHS avoided | 62 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.20 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x600000000400
   rdx = 0x7fff001ff040
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1578
```

## CSE common sub-expressions

```
    t1 = (v3556 + v3740)
    t2 = (v4326 * v3517)
    t3 = (v4338 & v4173)
    t4 = (v4360 & v4173)
    t5 = (v4334 >> 0x25)
    t6 = zext<?>(v4408)
    t7 = (v4409 << 0x25)
    t8 = (v4417 | v4368)
    t9 = (v4433 ^ v4431)
   t10 = (v4435 * v4431)
   t11 = (v4446 >> 0x3c)
   t12 = (v4455 >> 0x20)
   t13 = (v4457 >> (zext<64>(extract<7:0>(v4448)) & 0x3f))
   t14 = (v4473 ^ v4471)
   t15 = (v4475 * v4471)
   t16 = (v4486 >> 0x3c)
   t17 = (v4495 >> 0x20)
   t18 = (v4497 >> (zext<64>(extract<7:0>(v4488)) & 0x3f))
   t19 = (v4464 ^ v4442)
   t20 = (v4511 * v4431)
   t21 = (v4504 ^ v4482)
   t22 = (v4522 * v4471)
   t23 = (v4518 ^ v4529)
   t24 = (v4540 ^ v4533)
   t25 = (v4551 ^ v4549)
   t26 = (v4553 * v4549)
   t27 = (v4564 >> 0x3c)
   t28 = (v4573 >> 0x20)
   t29 = (v4575 >> (zext<64>(extract<7:0>(v4566)) & 0x3f))
   t30 = (v4582 ^ v4560)
   t31 = (v4589 * v4549)
   t32 = (v4596 ^ v4529)
   t33 = (v4618 ^ v4600)
   t34 = (v4634 | v4542)
   t35 = concat(0x0, ((v4641 == 1) ? 0x1 : 0x0))
   t36 = (v4647 ^ v4645)
   t37 = (v4649 * v4645)
   t38 = (v4660 >> 0x3c)
   t39 = (v4669 >> 0x20)
   t40 = (v4671 >> (zext<64>(extract<7:0>(v4662)) & 0x3f))
   t41 = (v4678 ^ v4656)
   t42 = (v4685 * v4645)
   t43 = (v4692 ^ v4529)
   t44 = (v4703 ^ v4696)
   t45 = concat(0x0, ((v4710 == 1) ? 0x1 : 0x0))
   t46 = zext<?>(v4716)
   t47 = (v4307 * v4724)
   t48 = (v4770 + v4766)
   t49 = -(v4766)
   t50 = (v4792 + v4772)
   t51 = (v4705 | v4620)
   t52 = (v5312 | v4542)
   t53 = concat(0x0, ((v5340 == 0) ? 0x1 : 0x0))
   t54 = (v5381 * v4844)
   t55 = (v5392 - v5388)
   t56 = (v5410 + v5388)
   t57 = (v5426 + v5418)
   t58 = (v5428 + v5436)
   t59 = zext<?>(v5509)
   t60 = (v5507 >> 0x20)
   t61 = zext<?>(v5582)
   t62 = (v5595 >> 0x1b)
   t63 = zext<?>(v5622)
   t64 = zext<?>(v5625)
   t65 = zext<?>(v5633)
   t66 = zext<?>(v5641)
   t67 = (v5649 >> 0x1c)
   t68 = zext<?>(v5667)
   t69 = zext<?>(v5670)
   t70 = zext<?>(v5722)
   t71 = zext<?>(v5746)
   t72 = (v5738 << 0x1c)
   t73 = (v5642 | v5754)
   t74 = (v5768 >> 0x37)
   t75 = (v5793 >> 0x38)
   t76 = concat(extract<63:8>(v5671), (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
   t77 = concat(0x0, (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
   t78 = concat(extract<63:8>(v5723), 0x0)
   t79 = concat(0x0, extract<7:0>(v5795))
   t80 = concat(0x0, (extract<7:0>(v5795) + (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0)))
   t81 = (v5931 & v5761)
   t82 = zext<?>(v5941)
   t83 = (v5942 << 0x38)
   t84 = (v5933 | v5944)
   t85 = (v6010 - v5958)
   t86 = (v6037 + v6029)
   t87 = (v4424 ^ v6477)
   t88 = (v6479 * v6477)
   t89 = (v6490 >> 0x3c)
   t90 = (v6499 >> 0x20)
   t91 = (v6501 >> (zext<64>(extract<7:0>(v6492)) & 0x3f))
   t92 = (v6508 ^ v6486)
   t93 = (v6527 * v6477)
   t94 = (v6542 ^ v6538)
   t95 = (v6544 * v6538)
   t96 = (v6555 >> 0x3c)
   t97 = (v6564 >> 0x20)
   t98 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
   t99 = (v6534 ^ v4529)
  t100 = (v6573 ^ v6551)
  t101 = (v6598 * v6538)
  t102 = (v6611 ^ v6609)
  t103 = (v6613 * v6609)
  t104 = (v6624 >> 0x3c)
  t105 = (v6633 >> 0x20)
  t106 = (v6635 >> (zext<64>(extract<7:0>(v6626)) & 0x3f))
  t107 = (v6642 ^ v6620)
  t108 = (v6649 * v6609)
  t109 = (v6656 ^ v6605)
  t110 = (v6667 ^ v6660)
  t111 = (v6689 ^ v6687)
  t112 = (v6691 * v6687)
  t113 = (v6702 >> 0x3c)
  t114 = (v6711 >> 0x20)
  t115 = (v6713 >> (zext<64>(extract<7:0>(v6704)) & 0x3f))
  t116 = (v6720 ^ v6698)
  t117 = (v6727 * v6687)
  t118 = (v6734 ^ v6605)
  t119 = (v6747 ^ v6745)
  t120 = (v6749 * v6745)
  t121 = (v6760 >> 0x3c)
  t122 = (v6769 >> 0x20)
  t123 = (v6771 >> (zext<64>(extract<7:0>(v6762)) & 0x3f))
  t124 = (v6785 ^ v6738)
  t125 = (v6778 ^ v6756)
  t126 = (v6805 * v6745)
  t127 = (v6812 ^ v6605)
  t128 = (v6823 ^ v6816)
  t129 = (v6866 + v6858)
  t130 = (v6904 | v6669)
  t131 = (v6906 | v6832)
  t132 = concat(0x0, ((v6925 == 1) ? 0x1 : 0x0))
  t133 = (v6540 ^ v6929)
  t134 = (v6931 * v6929)
  t135 = (v6942 >> 0x3c)
  t136 = (v6951 >> 0x20)
  t137 = (v6953 >> (zext<64>(extract<7:0>(v6944)) & 0x3f))
  t138 = (v6960 ^ v6938)
  t139 = (v6967 * v6929)
  t140 = (v6974 ^ v6605)
  t141 = (v7014 + v7006)
  t142 = (v7139 + v7131)
  t143 = (v7141 + v7253)
  t144 = (v7409 - v7411)
  t145 = concat(0x0, (((v5340 == 0) ? 0x1 : 0x0) | 0x1))
  t146 = zext<?>(v7433)
  t147 = (v7647 - v7654)
  t148 = (v7678 | v6787)
  t149 = (v7680 | v6669)
  t150 = concat(0x0, ((v7726 == 0) ? 0x1 : 0x0))
  t151 = concat(0x0, (((v7726 == 0) ? 0x1 : 0x0) | 0x1))
  t152 = concat(0x0, (0xfb & (((v7726 == 0) ? 0x1 : 0x0) | 0x1)))
  t153 = zext<?>(v7784)
  t154 = zext<?>(v7787)
  t155 = concat(extract<63:8>(v7434), (v7432 | 0x1))
  t156 = concat(0x7fff001fee, (0x1 | (v7432 | 0x1)))
  t157 = zext<?>(v7819)
  t158 = zext<?>(v7822)
  t159 = (v7832 * v7691)
  t160 = (v7862 - v7864)
  t161 = -(v7905)
  t162 = (v7953 + v7945)
  t163 = (v7955 + v7253)
  t164 = -(v7919)
  t165 = (v8284 * v8286)
  t166 = (v8298 * v8292)
  t167 = (v8300 + v8288)
  t168 = (v8296 * v8286)
  t169 = (v8320 + v8312)
  t170 = (v8292 * v8335)
  t171 = (v8341 + v8327)
  t172 = (v8343 + v8337)
  t173 = -(v8382)
  t174 = (v8452 - v8450)
  t175 = (v8468 - v8450)
  t176 = (v8499 + v8491)
  t177 = (v8532 + v8286)
  t178 = (v8748 + v6978)
  t179 = extract<63:56>(v2048)
  t180 = extract<55:48>(v2048)
  t181 = extract<47:40>(v2048)
  t182 = extract<39:32>(v2048)
  t183 = extract<31:24>(v2048)
  t184 = extract<23:16>(v2048)
  t185 = extract<15:8>(v2048)
  t186 = extract<63:56>(v2050)
  t187 = extract<55:48>(v2050)
  t188 = extract<47:40>(v2050)
  t189 = extract<39:32>(v2050)
  t190 = extract<31:24>(v2050)
  t191 = extract<23:16>(v2050)
  t192 = extract<15:8>(v2050)
  t193 = extract<63:56>(v2054)
  t194 = extract<55:48>(v2054)
  t195 = extract<47:40>(v2054)
  t196 = extract<39:32>(v2054)
  t197 = extract<31:24>(v2054)
  t198 = extract<23:16>(v2054)
  t199 = extract<15:8>(v2054)
  t200 = extract<63:56>(v2058)
  t201 = extract<55:48>(v2058)
  t202 = extract<47:40>(v2058)
  t203 = extract<39:32>(v2058)
  t204 = extract<31:24>(v2058)
  t205 = extract<23:16>(v2058)
  t206 = extract<15:8>(v2058)
  t207 = extract<63:56>(v2056)
  t208 = extract<55:48>(v2056)
  t209 = extract<47:40>(v2056)
  t210 = extract<39:32>(v2056)
  t211 = extract<31:24>(v2056)
  t212 = extract<23:16>(v2056)
  t213 = extract<15:8>(v2056)
  t214 = extract<63:56>(v2051)
  t215 = extract<55:48>(v2051)
  t216 = extract<47:40>(v2051)
  t217 = extract<39:32>(v2051)
  t218 = extract<31:24>(v2051)
  t219 = extract<23:16>(v2051)
  t220 = extract<15:8>(v2051)
  t221 = extract<63:56>(v2053)
  t222 = extract<55:48>(v2053)
  t223 = extract<47:40>(v2053)
  t224 = extract<39:32>(v2053)
  t225 = extract<31:24>(v2053)
  t226 = extract<23:16>(v2053)
  t227 = extract<15:8>(v2053)
  t228 = extract<63:56>(v2055)
  t229 = extract<55:48>(v2055)
  t230 = extract<47:40>(v2055)
  t231 = extract<39:32>(v2055)
  t232 = extract<31:24>(v2055)
  t233 = extract<23:16>(v2055)
  t234 = extract<15:8>(v2055)
  t235 = extract<63:56>(v2057)
  t236 = extract<55:48>(v2057)
  t237 = extract<47:40>(v2057)
  t238 = extract<39:32>(v2057)
  t239 = extract<31:24>(v2057)
  t240 = extract<23:16>(v2057)
  t241 = extract<15:8>(v2057)
  t242 = extract<63:56>(v2403)
  t243 = extract<55:48>(v2403)
  t244 = extract<47:40>(v2403)
  t245 = extract<39:32>(v2403)
  t246 = extract<31:24>(v2403)
  t247 = extract<23:16>(v2403)
  t248 = extract<15:8>(v2403)
  t249 = extract<63:56>(v2059)
  t250 = extract<55:48>(v2059)
  t251 = extract<47:40>(v2059)
  t252 = extract<39:32>(v2059)
  t253 = extract<31:24>(v2059)
  t254 = extract<23:16>(v2059)
  t255 = extract<15:8>(v2059)
  t256 = extract<63:56>(v2049)
  t257 = extract<55:48>(v2049)
  t258 = extract<47:40>(v2049)
  t259 = extract<39:32>(v2049)
  t260 = extract<31:24>(v2049)
  t261 = extract<23:16>(v2049)
  t262 = extract<15:8>(v2049)
  t263 = extract<63:56>(v3426)
  t264 = extract<55:48>(v3426)
  t265 = extract<47:40>(v3426)
  t266 = extract<39:32>(v3426)
  t267 = extract<31:24>(v3426)
  t268 = extract<23:16>(v3426)
  t269 = extract<15:8>(v3426)
  t270 = extract<63:56>(v3439)
  t271 = extract<55:48>(v3439)
  t272 = extract<47:40>(v3439)
  t273 = extract<39:32>(v3439)
  t274 = extract<31:24>(v3439)
  t275 = extract<23:16>(v3439)
  t276 = extract<15:8>(v3439)
  t277 = extract<63:56>(v3465)
  t278 = extract<55:48>(v3465)
  t279 = extract<47:40>(v3465)
  t280 = extract<39:32>(v3465)
  t281 = extract<31:24>(v3465)
  t282 = extract<23:16>(v3465)
  t283 = extract<15:8>(v3465)
  t284 = extract<63:56>(v3491)
  t285 = extract<55:48>(v3491)
  t286 = extract<47:40>(v3491)
  t287 = extract<39:32>(v3491)
  t288 = extract<31:24>(v3491)
  t289 = extract<23:16>(v3491)
  t290 = extract<15:8>(v3491)
  t291 = extract<63:56>(v3504)
  t292 = extract<55:48>(v3504)
  t293 = extract<47:40>(v3504)
  t294 = extract<39:32>(v3504)
  t295 = extract<31:24>(v3504)
  t296 = extract<23:16>(v3504)
  t297 = extract<15:8>(v3504)
  t298 = extract<63:56>(v3517)
  t299 = extract<55:48>(v3517)
  t300 = extract<47:40>(v3517)
  t301 = extract<39:32>(v3517)
  t302 = extract<31:24>(v3517)
  t303 = extract<23:16>(v3517)
  t304 = extract<15:8>(v3517)
  t305 = extract<63:56>(v3530)
  t306 = extract<55:48>(v3530)
  t307 = extract<47:40>(v3530)
  t308 = extract<39:32>(v3530)
  t309 = extract<31:24>(v3530)
  t310 = extract<23:16>(v3530)
  t311 = extract<15:8>(v3530)
  t312 = extract<63:56>(v3543)
  t313 = extract<55:48>(v3543)
  t314 = extract<47:40>(v3543)
  t315 = extract<39:32>(v3543)
  t316 = extract<31:24>(v3543)
  t317 = extract<23:16>(v3543)
  t318 = extract<15:8>(v3543)
  t319 = extract<63:56>(v3759)
  t320 = extract<55:48>(v3759)
  t321 = extract<47:40>(v3759)
  t322 = extract<39:32>(v3759)
  t323 = extract<31:24>(v3759)
  t324 = extract<23:16>(v3759)
  t325 = extract<15:8>(v3759)
  t326 = extract<31:0>(v4393)
  t327 = extract<63:56>(v4529)
  t328 = extract<55:48>(v4529)
  t329 = extract<47:40>(v4529)
  t330 = extract<39:32>(v4529)
  t331 = extract<31:24>(v4529)
  t332 = extract<23:16>(v4529)
  t333 = extract<15:8>(v4529)
  t334 = (extract<31:0>(v4714) & extract<31:0>(v4643))
  t335 = extract<63:56>(v4717)
  t336 = extract<55:48>(v4717)
  t337 = extract<47:40>(v4717)
  t338 = extract<39:32>(v4717)
  t339 = extract<31:24>(v4716)
  t340 = extract<23:16>(v4716)
  t341 = extract<15:8>(v4716)
  t342 = extract<31:0>(v5507)
  t343 = extract<31:0>(v5565)
  t344 = (v5622 & 0xfffffff)
  t345 = (v5582 & 0xfffffff)
  t346 = extract<31:0>(v5651)
  t347 = (extract<31:0>(v5651) & 0xfffffff)
  t348 = (v5667 & 0xfffffff)
  t349 = (0xfffffff & v5667)
  t350 = (v5670 - v5722)
  t351 = (extract<7:0>(v5795) + (((~(v5811) & ~(v5815)) == 1) ? 0x1 : 0x0))
  t352 = zext<?>(v5940)
  t353 = extract<63:56>(v5958)
  t354 = extract<55:48>(v5958)
  t355 = extract<47:40>(v5958)
  t356 = extract<39:32>(v5958)
  t357 = extract<31:24>(v5958)
  t358 = extract<23:16>(v5958)
  t359 = extract<15:8>(v5958)
  t360 = extract<63:56>(v6053)
  t361 = extract<55:48>(v6053)
  t362 = extract<47:40>(v6053)
  t363 = extract<39:32>(v6053)
  t364 = extract<31:24>(v6053)
  t365 = extract<23:16>(v6053)
  t366 = extract<15:8>(v6053)
  t367 = extract<63:56>(v6580)
  t368 = extract<55:48>(v6580)
  t369 = extract<47:40>(v6580)
  t370 = extract<39:32>(v6580)
  t371 = extract<31:24>(v6580)
  t372 = extract<23:16>(v6580)
  t373 = extract<15:8>(v6580)
  t374 = extract<63:56>(v6669)
  t375 = extract<55:48>(v6669)
  t376 = extract<47:40>(v6669)
  t377 = extract<39:32>(v6669)
  t378 = extract<31:24>(v6669)
  t379 = extract<23:16>(v6669)
  t380 = extract<15:8>(v6669)
  t381 = extract<63:56>(v6787)
  t382 = extract<55:48>(v6787)
  t383 = extract<47:40>(v6787)
  t384 = extract<39:32>(v6787)
  t385 = extract<31:24>(v6787)
  t386 = extract<23:16>(v6787)
  t387 = extract<15:8>(v6787)
  t388 = extract<63:56>(v6825)
  t389 = extract<55:48>(v6825)
  t390 = extract<47:40>(v6825)
  t391 = extract<39:32>(v6825)
  t392 = extract<31:24>(v6825)
  t393 = extract<23:16>(v6825)
  t394 = extract<15:8>(v6825)
  t395 = extract<63:56>(v6978)
  t396 = extract<55:48>(v6978)
  t397 = extract<47:40>(v6978)
  t398 = extract<39:32>(v6978)
  t399 = extract<31:24>(v6978)
  t400 = extract<23:16>(v6978)
  t401 = extract<15:8>(v6978)
  t402 = (((v5340 == 0) ? 0x1 : 0x0) | 0x1)
  t403 = zext<?>(v7432)
  t404 = extract<63:56>(v7676)
  t405 = extract<55:48>(v7676)
  t406 = extract<47:40>(v7676)
  t407 = extract<39:32>(v7676)
  t408 = extract<31:24>(v7676)
  t409 = extract<23:16>(v7676)
  t410 = extract<15:8>(v7676)
  t411 = (0xfb & (((v7726 == 0) ? 0x1 : 0x0) | 0x1))
  t412 = zext<?>(v7783)
  t413 = (v7784 & v7433)
  t414 = (0x1 | (v7432 | 0x1))
  t415 = zext<?>(v7818)
  t416 = (v7819 & v7787)
  t417 = extract<63:56>(v7843)
  t418 = extract<55:48>(v7843)
  t419 = extract<47:40>(v7843)
  t420 = extract<39:32>(v7843)
  t421 = extract<31:24>(v7843)
  t422 = extract<23:16>(v7843)
  t423 = extract<15:8>(v7843)
  t424 = extract<63:56>(v7880)
  t425 = extract<55:48>(v7880)
  t426 = extract<47:40>(v7880)
  t427 = extract<39:32>(v7880)
  t428 = extract<31:24>(v7880)
  t429 = extract<23:16>(v7880)
  t430 = extract<15:8>(v7880)
  t431 = extract<63:56>(v8261)
  t432 = extract<55:48>(v8261)
  t433 = extract<47:40>(v8261)
  t434 = extract<39:32>(v8261)
  t435 = extract<31:24>(v8261)
  t436 = extract<23:16>(v8261)
  t437 = extract<15:8>(v8261)
  t438 = extract<63:56>(v8363)
  t439 = extract<55:48>(v8363)
  t440 = extract<47:40>(v8363)
  t441 = extract<39:32>(v8363)
  t442 = extract<31:24>(v8363)
  t443 = extract<23:16>(v8363)
  t444 = extract<15:8>(v8363)
  t445 = extract<63:56>(v8400)
  t446 = extract<55:48>(v8400)
  t447 = extract<47:40>(v8400)
  t448 = extract<39:32>(v8400)
  t449 = extract<31:24>(v8400)
  t450 = extract<23:16>(v8400)
  t451 = extract<15:8>(v8400)
  t452 = extract<63:56>(v8435)
  t453 = extract<55:48>(v8435)
  t454 = extract<47:40>(v8435)
  t455 = extract<39:32>(v8435)
  t456 = extract<31:24>(v8435)
  t457 = extract<23:16>(v8435)
  t458 = extract<15:8>(v8435)
  t459 = extract<63:56>(v8513)
  t460 = extract<55:48>(v8513)
  t461 = extract<47:40>(v8513)
  t462 = extract<39:32>(v8513)
  t463 = extract<31:24>(v8513)
  t464 = extract<23:16>(v8513)
  t465 = extract<15:8>(v8513)
  t466 = extract<63:56>(v8756)
  t467 = extract<55:48>(v8756)
  t468 = extract<47:40>(v8756)
  t469 = extract<39:32>(v8756)
  t470 = extract<31:24>(v8756)
  t471 = extract<23:16>(v8756)
  t472 = extract<15:8>(v8756)
  t473 = extract<7:0>(v8959)
  t474 = (0x2 * extract<7:0>(v8959))
  t475 = (0x3 * extract<7:0>(v8959))
  t476 = (0x4 * extract<7:0>(v8959))
  t477 = (0x5 * extract<7:0>(v8959))
  t478 = (0x6 * extract<7:0>(v8959))
  t479 = (0x7 * extract<7:0>(v8959))
  t480 = (0x8 * extract<7:0>(v8959))
  t481 = (0x9 * extract<7:0>(v8959))
  t482 = (0xa * extract<7:0>(v8959))
  t483 = (0xb * extract<7:0>(v8959))
  t484 = (0xc * extract<7:0>(v8959))
  t485 = (0xd * extract<7:0>(v8959))
  t486 = (0xe * extract<7:0>(v8959))
  t487 = (0xf * extract<7:0>(v8959))
  t488 = (0x10 * extract<7:0>(v8959))
  t489 = (0x11 * extract<7:0>(v8959))
  t490 = (0x12 * extract<7:0>(v8959))
  t491 = (0x13 * extract<7:0>(v8959))
  t492 = (0x14 * extract<7:0>(v8959))
  t493 = (0x15 * extract<7:0>(v8959))
  t494 = (0x16 * extract<7:0>(v8959))
  t495 = (0x17 * extract<7:0>(v8959))
  t496 = (0x18 * extract<7:0>(v8959))
  t497 = (0x19 * extract<7:0>(v8959))
  t498 = (0x1a * extract<7:0>(v8959))
  t499 = (0x1b * extract<7:0>(v8959))
  t500 = (0x1c * extract<7:0>(v8959))
  t501 = (0x1d * extract<7:0>(v8959))
  t502 = (0x1e * extract<7:0>(v8959))
  t503 = (0x1f * extract<7:0>(v8959))
  t504 = (0x20 * extract<7:0>(v8959))
  t505 = (0x21 * extract<7:0>(v8959))
  t506 = (0x22 * extract<7:0>(v8959))
  t507 = (0x23 * extract<7:0>(v8959))
  t508 = (0x24 * extract<7:0>(v8959))
  t509 = (0x25 * extract<7:0>(v8959))
  t510 = (0x26 * extract<7:0>(v8959))
  t511 = (0x27 * extract<7:0>(v8959))
  t512 = (0x28 * extract<7:0>(v8959))
  t513 = (0x29 * extract<7:0>(v8959))
  t514 = (0x2a * extract<7:0>(v8959))
  t515 = (0x2b * extract<7:0>(v8959))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141e6476e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406e6939: mov rbp, rsp
    rbp = v2770;

    // 0x1406e6943: mov r13, r12
    r13 = v2673;

    // 0x1406e6946: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1406e694e: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1406e6956: mov r12, qword ptr [r12 + 0x198]
    r12 = v2731;

    // 0x1406e698c: mov r11, r15
    r11 = v2794;

    // 0x1406e69bd: mov rdi, r14
    rdi = v2796;

    // 0x1406e69c0: xor rdi, rsi
    rdi = v2894;

    // 0x1406e69c7: mov rcx, rdi
    rcx = v2905;

    // 0x1406e69ce: mov rax, rdi
    rax = v2905;

    // 0x1406e69e2: mov r9, r14
    r9 = v2796;

    // 0x1406e69e5: xor r9, r8
    r9 = v2934;

    // 0x1406e69ec: mov rcx, r9
    rcx = v2945;

    // 0x1406e69f3: mov r10, r9
    r10 = v2945;

    // 0x1406e6a12: mov rcx, rbx
    rcx = v2844;

    // 0x1406e6a1f: mov rsi, r10
    rsi = v2994;

    // 0x1406e6a45: mov r9, r14
    r9 = v2796;

    // 0x1406e6a48: xor r9, rax
    r9 = v3044;

    // 0x1406e6a4f: mov rcx, r9
    rcx = v3066;

    // 0x1406e6a56: mov r10, r9
    r10 = v3066;

    // 0x1406e6a8f: mov r10, r14
    r10 = v2796;

    // 0x1406e6a92: xor r10, r9
    r10 = v3140;

    // 0x1406e6a99: mov rcx, r10
    rcx = v3151;

    // 0x1406e6aa0: mov r14, r10
    r14 = v3151;

    // 0x1406e6ae1: mov rcx, r12
    rcx = v2798;

    // 0x1406e6b08: mov rax, r13
    rax = v2792;

    // 0x1406e6b0b: mov rdi, r15
    rdi = v2794;

    // 0x1406e6b15: mov r9, rbx
    r9 = v3310;

    // 0x1406e6b4a: mov r9, qword ptr [rbp - 0x30]
    r9 = v3228;

    // 0x1406e6b4e: imul rdx, r9
    rdx = v2886;

    // 0x1406e6b52: mov rsi, qword ptr [rbp - 0x40]
    rsi = v3000;

    // 0x1406e6b59: mov r13, qword ptr [rbp - 0x28]
    r13 = v2831;

    // 0x1406e6b68: mov rcx, qword ptr [rax]
    rcx = v2710;

    // 0x1406e6b6f: mov rcx, qword ptr [rax + 8]
    rcx = v2048;

    // 0x1406e6b7a: mov rcx, qword ptr [rax + 0x30]
    rcx = v2050;

    // 0x1406e6b8d: mov rcx, qword ptr [rax + 0x50]
    rcx = v2054;

    // 0x1406e6b98: mov rcx, qword ptr [rax + 0xc0]
    rcx = v2390;

    // 0x1406e6ba6: mov rcx, qword ptr [rax + 0xe8]
    rcx = v2051;

    // 0x1406e6bb4: mov rcx, qword ptr [rax + 0xf8]
    rcx = v2053;

    // 0x1406e6bc2: mov rcx, qword ptr [rax + 0x100]
    rcx = v2055;

    // 0x1406e6bd0: mov rcx, qword ptr [rax + 0x120]
    rcx = v2057;

    // 0x1406e6bde: mov rcx, qword ptr [rax + 0x150]
    rcx = v2403;

    // 0x1406e6bec: mov rcx, qword ptr [rax + 0x170]
    rcx = v2049;

    // 0x1406e6c0a: imul r15, rax
    r15 = v3330;

    // 0x1406e6c1f: mov r15, qword ptr [rbp - 0x58]
    r15 = v2798;

    // 0x1406e6c26: mov rdx, rbx
    rdx = v3310;

    // 0x1406e6c29: mov r11, rbx
    r11 = v3310;

    // 0x1406e6c3f: mov r11, rdi
    r11 = v3340;

    // 0x1406e6c4f: imul rbx, rax
    rbx = v3639;

    // 0x1406e6c56: mov rdi, r9
    rdi = v3380;

    // 0x1406e6c59: imul r12, r9
    r12 = v3278;

    // 0x1406e6c75: mov rsi, r15
    rsi = v3616;

    // 0x1406e6c97: add rcx, r8
    rcx = t1;

    // 0x1406e6cb3: mov r13, qword ptr [rbp - 0x50]
    r13 = v2796;

    // 0x1406e6cb7: mov r8, r13
    r8 = v3788;

    // 0x1406e6cc7: mov rbx, r13
    rbx = v3788;

    // 0x1406e6cdc: or r15, rax
    r15 = v3801;

    // 0x1406e6cec: mov r9, rsi
    r9 = v3717;

    // 0x1406e6d00: mov rax, qword ptr [rbp - 0x48]
    rax = v3558;

    // 0x1406e6d19: add r8, rcx
    r8 = v3904;

    // 0x1406e6d26: imul r8, rdi
    r8 = v3912;

    // 0x1406e6d3a: mov r12, rdx
    r12 = v3625;

    // 0x1406e6d41: mov rcx, rdx
    rcx = v3625;

    // 0x1406e6d64: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3584;

    // 0x1406e6d68: imul r15, rdx
    r15 = v3976;

    // 0x1406e6d6f: mov r15, rsi
    r15 = v3920;

    // 0x1406e6d72: mov rax, qword ptr [rbp - 0x20]
    rax = v3693;

    // 0x1406e6d88: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2831;

    // 0x1406e6d9c: mov r14, rsi
    r14 = v4046;

    // 0x1406e6dc0: imul rsi, rdx
    rsi = v4092;

    // 0x1406e6de1: mov rdx, r8
    rdx = v4054;

    // 0x1406e6de4: mov rax, r8
    rax = v4054;

    // 0x1406e6dea: add rax, rax
    rax = v4136;

    // 0x1406e6ded: add rsi, r8
    rsi = v4130;

    // 0x1406e6df0: mov rdi, rsi
    rdi = v4151;

    // 0x1406e6df3: sub rsi, rax
    rsi = v4151;

    // 0x1406e6e12: add r10, qword ptr [rbp - 0xd0]
    r10 = v3740;

    // 0x1406e6e20: mov rax, rdx
    rax = v4132;

    // 0x1406e6e23: mov rcx, rdx
    rcx = v4132;

    // 0x1406e6e3f: lea rdx, [rax + r13]
    rdx = v4263;

    // 0x1406e6e5a: add rdx, rbx
    rdx = v4292;

    // 0x1406e6e77: imul r10, qword ptr [rbp - 0xd8]
    r10 = t2;

    // 0x1406e6e7f: mov rax, r10
    rax = v4334;

    // 0x1406e6e82: and rax, r8
    rax = t3;

    // 0x1406e6e85: mov rsi, rcx
    rsi = v4225;

    // 0x1406e6e8f: add rcx, r10
    rcx = v4334;

    // 0x1406e6e92: and rcx, r8
    rcx = t4;

    // 0x1406e6ea0: shr r10, 0x25
    r10 = t5;

    // 0x1406e6ea7: adc r10d, esi
    r10 = t6;

    // 0x1406e6eaa: shl r10, 0x25
    r10 = t7;

    // 0x1406e6eae: or r10, rcx
    r10 = t8;

    // 0x1406e6ebb: mov rbx, r10
    rbx = v4424;

    // 0x1406e6ebe: xor rbx, r9
    rbx = t9;

    // 0x1406e6ec1: imul rbx, r9
    rbx = t10;

    // 0x1406e6ec5: mov rcx, rbx
    rcx = v4442;

    // 0x1406e6ec8: shr rcx, 0x3c
    rcx = t11;

    // 0x1406e6ecc: mov r8, rbx
    r8 = v4442;

    // 0x1406e6ecf: shr r8, 0x20
    r8 = t12;

    // 0x1406e6ed3: shr r8, cl
    r8 = t13;

    // 0x1406e6ee0: mov rsi, r10
    rsi = v4424;

    // 0x1406e6ee3: xor rsi, rax
    rsi = t14;

    // 0x1406e6ee6: imul rsi, rax
    rsi = t15;

    // 0x1406e6eea: mov rcx, rsi
    rcx = v4482;

    // 0x1406e6eed: shr rcx, 0x3c
    rcx = t16;

    // 0x1406e6ef1: mov rdi, rsi
    rdi = v4482;

    // 0x1406e6ef4: shr rdi, 0x20
    rdi = t17;

    // 0x1406e6ef8: shr rdi, cl
    rdi = t18;

    // 0x1406e6efb: xor r8, rbx
    r8 = t19;

    // 0x1406e6efe: imul r8, r9
    r8 = t20;

    // 0x1406e6f02: xor rdi, rsi
    rdi = t21;

    // 0x1406e6f05: imul rdi, rax
    rdi = t22;

    // 0x1406e6f09: xor r8, rdi
    r8 = t23;

    // 0x1406e6f16: xor r12, r8
    r12 = t24;

    // 0x1406e6f23: mov rsi, r10
    rsi = v4424;

    // 0x1406e6f26: xor rsi, rax
    rsi = t25;

    // 0x1406e6f29: imul rsi, rax
    rsi = t26;

    // 0x1406e6f2d: mov rcx, rsi
    rcx = v4560;

    // 0x1406e6f30: shr rcx, 0x3c
    rcx = t27;

    // 0x1406e6f34: mov r8, rsi
    r8 = v4560;

    // 0x1406e6f37: shr r8, 0x20
    r8 = t28;

    // 0x1406e6f3b: shr r8, cl
    r8 = t29;

    // 0x1406e6f3e: xor r8, rsi
    r8 = t30;

    // 0x1406e6f41: imul r8, rax
    r8 = t31;

    // 0x1406e6f45: xor r8, rdi
    r8 = t32;

    // 0x1406e6f59: xor r13, r8
    r13 = t33;

    // 0x1406e6f5f: mov rax, r13
    rax = v4620;

    // 0x1406e6f62: or rax, r12
    rax = t34;

    // 0x1406e6f65: sete r8b
    r8 = t35;

    // 0x1406e6f73: mov rsi, r10
    rsi = v4424;

    // 0x1406e6f76: xor rsi, rax
    rsi = t36;

    // 0x1406e6f79: imul rsi, rax
    rsi = t37;

    // 0x1406e6f7d: mov rcx, rsi
    rcx = v4656;

    // 0x1406e6f80: shr rcx, 0x3c
    rcx = t38;

    // 0x1406e6f84: mov r14, rsi
    r14 = v4656;

    // 0x1406e6f87: shr r14, 0x20
    r14 = t39;

    // 0x1406e6f8b: shr r14, cl
    r14 = t40;

    // 0x1406e6f8e: xor r14, rsi
    r14 = t41;

    // 0x1406e6f91: imul r14, rax
    r14 = t42;

    // 0x1406e6f95: xor r14, rdi
    r14 = t43;

    // 0x1406e6fa2: xor r11, r14
    r11 = t44;

    // 0x1406e6faa: sete al
    rax = t45;

    // 0x1406e6fad: and eax, r8d
    rax = t46;

    // 0x1406e6fb0: mov rsi, rax
    rsi = v4717;

    // 0x1406e6fc1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2798;

    // 0x1406e6fd9: imul rdx, rsi
    rdx = t47;

    // 0x1406e6fdd: mov rax, qword ptr [rbp - 0x40]
    rax = v3000;

    // 0x1406e6fe1: add rax, rdx
    rax = t48;

    // 0x1406e6fe9: sub rcx, rdx
    rcx = t49;

    // 0x1406e6fec: imul rcx, qword ptr [rbp - 0x30]
    rcx = v4784;

    // 0x1406e6ff1: add rcx, rax
    rcx = t50;

    // 0x1406e7000: mov r14, qword ptr [rcx + rax]
    r14 = v4175;

    // 0x1406e7018: mov rcx, qword ptr [rbp - 0x10]
    rcx = v3625;

    // 0x1406e703d: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3452;

    // 0x1406e7041: mov rax, rsi
    rax = v4872;

    // 0x1406e7054: mov rcx, r14
    rcx = v4810;

    // 0x1406e7088: mov rsi, r14
    rsi = v4971;

    // 0x1406e7092: mov rcx, rsi
    rcx = v4989;

    // 0x1406e7099: mov rdi, rsi
    rdi = v4989;

    // 0x1406e70b4: mov rsi, r14
    rsi = v4971;

    // 0x1406e70be: mov rcx, rsi
    rcx = v5040;

    // 0x1406e70c5: mov r8, rsi
    r8 = v5040;

    // 0x1406e70ff: mov rsi, r14
    rsi = v4971;

    // 0x1406e7109: mov rcx, rsi
    rcx = v5128;

    // 0x1406e7110: mov r8, rsi
    r8 = v5128;

    // 0x1406e7117: shr r8, cl
    r8 = v5143;

    // 0x1406e714c: mov rsi, r14
    rsi = v4971;

    // 0x1406e7156: mov rcx, rsi
    rcx = v5231;

    // 0x1406e715d: mov r8, rsi
    r8 = v5231;

    // 0x1406e7194: or r11, r13
    r11 = t51;

    // 0x1406e719e: or r11, r12
    r11 = t52;

    // 0x1406e71a1: setne cl
    rcx = t53;

    // 0x1406e71a4: mov rdx, rcx
    rdx = v5342;

    // 0x1406e71ae: mov rsi, qword ptr [rbp - 0x38]
    rsi = v2848;

    // 0x1406e71c7: or rax, rdx
    rax = v5344;

    // 0x1406e71ca: imul rax, r15
    rax = t54;

    // 0x1406e71ce: add rcx, r15
    rcx = v4844;

    // 0x1406e71d1: sub rcx, rax
    rcx = t55;

    // 0x1406e71d4: mov r12, qword ptr [rbp - 0x10]
    r12 = v4854;

    // 0x1406e71db: add r9, rax
    r9 = t56;

    // 0x1406e71e8: add rax, r9
    rax = t57;

    // 0x1406e71eb: imul rcx, qword ptr [rbp - 0x30]
    rcx = v5400;

    // 0x1406e71f0: add rax, rcx
    rax = t58;

    // 0x1406e71f7: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2798;

    // 0x1406e7201: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x1406e7205: mov rsi, rdi
    rsi = v5473;

    // 0x1406e7210: add r12, rax
    r12 = v5448;

    // 0x1406e7217: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3504;

    // 0x1406e721e: mov eax, edx
    rax = t59;

    // 0x1406e722d: shr rdx, cl
    rdx = t60;

    // 0x1406e7237: add rsi, rax
    rsi = v5525;

    // 0x1406e723a: add rdx, rsi
    rdx = v5547;

    // 0x1406e723f: mov r12, qword ptr [rbp - 0xa8]
    r12 = v3465;

    // 0x1406e724b: lea r8d, [rdx + r12]
    r8 = t61;

    // 0x1406e724f: mov eax, r8d
    rax = t61;

    // 0x1406e7252: sub r8d, ecx
    r8 = t61;

    // 0x1406e7255: mov rdi, r12
    rdi = v5565;

    // 0x1406e7258: shr rdi, 0x1b
    rdi = t62;

    // 0x1406e725c: mov rcx, rdx
    rcx = v5555;

    // 0x1406e726b: mov ecx, r12d
    rcx = t63;

    // 0x1406e726e: and ecx, r9d
    rcx = t64;

    // 0x1406e7271: and eax, r9d
    rax = t65;

    // 0x1406e7274: and r8d, r9d
    r8 = t66;

    // 0x1406e7277: mov r15, r12
    r15 = v5565;

    // 0x1406e727a: shr r15, 0x1c
    r15 = t67;

    // 0x1406e727e: mov r11, rdx
    r11 = v5555;

    // 0x1406e7285: lea r13d, [r11 + r15]
    r13 = t68;

    // 0x1406e7289: and r15d, r9d
    r15 = t69;

    // 0x1406e729c: add r13d, esi
    r13 = t68;

    // 0x1406e729f: mov ecx, r13d
    rcx = t68;

    // 0x1406e72a2: and ecx, r9d
    rcx = t70;

    // 0x1406e72a5: sub r13d, edi
    r13 = t68;

    // 0x1406e72a8: sub r13d, ebx
    r13 = t68;

    // 0x1406e72ab: and r9d, r13d
    r9 = t71;

    // 0x1406e72ae: shl r13, 0x1c
    r13 = t72;

    // 0x1406e72b2: or r8, r13
    r8 = t73;

    // 0x1406e72b5: mov rax, r12
    rax = v5565;

    // 0x1406e72b8: shr rax, 0x37
    rax = t74;

    // 0x1406e72bc: mov r13, rdx
    r13 = v5555;

    // 0x1406e72c5: mov rdx, r12
    rdx = v5565;

    // 0x1406e72c8: shr rdx, 0x38
    rdx = t75;

    // 0x1406e72d3: seta r15b
    r15 = t76;

    // 0x1406e72e8: or sil, r15b
    rsi = t77;

    // 0x1406e72ee: seta cl
    rcx = t78;

    // 0x1406e7306: add r13b, dl
    r13 = t79;

    // 0x1406e7309: add r13b, sil
    r13 = t80;

    // 0x1406e730c: sub r13b, bl
    r13 = t80;

    // 0x1406e7319: and rcx, r8
    rcx = t81;

    // 0x1406e731c: movzx eax, r13b
    rax = t82;

    // 0x1406e7320: shl rax, 0x38
    rax = t83;

    // 0x1406e7324: or rcx, rax
    rcx = t84;

    // 0x1406e7327: mov rsi, rcx
    rsi = v5951;

    // 0x1406e7334: mov r11, qword ptr [rbp - 0x58]
    r11 = v2798;

    // 0x1406e7358: imul rdx, qword ptr [rbp - 0x30]
    rdx = v5990;

    // 0x1406e736e: sub rax, rsi
    rax = t85;

    // 0x1406e737b: add rcx, rax
    rcx = t86;

    // 0x1406e737e: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2831;

    // 0x1406e7386: add rcx, rsi
    rcx = v5958;

    // 0x1406e7393: mov rdx, qword ptr [rbp - 0x10]
    rdx = v5488;

    // 0x1406e73a5: mov r9, qword ptr [rbp - 0x50]
    r9 = v2796;

    // 0x1406e73a9: mov rdx, r9
    rdx = v6078;

    // 0x1406e73ac: xor rdx, rax
    rdx = v6076;

    // 0x1406e73b3: mov rcx, rdx
    rcx = v6089;

    // 0x1406e73ba: mov rdi, rdx
    rdi = v6089;

    // 0x1406e73ce: mov r8, r9
    r8 = v6078;

    // 0x1406e73d1: mov r15, r9
    r15 = v6078;

    // 0x1406e73d4: xor r8, rsi
    r8 = v6118;

    // 0x1406e73db: mov rcx, r8
    rcx = v6131;

    // 0x1406e73e2: mov r9, r8
    r9 = v6131;

    // 0x1406e7414: mov rsi, r15
    rsi = v6122;

    // 0x1406e7417: xor rsi, rax
    rsi = v6199;

    // 0x1406e741e: mov rcx, rsi
    rcx = v6210;

    // 0x1406e7425: mov r8, rsi
    r8 = v6210;

    // 0x1406e7450: mov r8, r15
    r8 = v6122;

    // 0x1406e7453: xor r8, rax
    r8 = v6266;

    // 0x1406e745a: mov rcx, r8
    rcx = v6277;

    // 0x1406e7461: mov r9, r8
    r9 = v6277;

    // 0x1406e7468: shr r9, cl
    r9 = v6292;

    // 0x1406e7494: mov r8, r15
    r8 = v6122;

    // 0x1406e7497: xor r8, rsi
    r8 = v6349;

    // 0x1406e749e: mov rcx, r8
    rcx = v6360;

    // 0x1406e74a5: mov r9, r8
    r9 = v6360;

    // 0x1406e74d8: mov r15, r11
    r15 = v5962;

    // 0x1406e74e0: mov rsi, rax
    rsi = v6447;

    // 0x1406e74f1: sub r13, rdx
    r13 = v6467;

    // 0x1406e74fe: xor r10, rax
    r10 = t87;

    // 0x1406e7501: imul r10, rax
    r10 = t88;

    // 0x1406e7505: mov rcx, r10
    rcx = v6486;

    // 0x1406e7508: shr rcx, 0x3c
    rcx = t89;

    // 0x1406e750c: mov r9, r10
    r9 = v6486;

    // 0x1406e750f: shr r9, 0x20
    r9 = t90;

    // 0x1406e7513: shr r9, cl
    r9 = t91;

    // 0x1406e751a: add r13, rdx
    r13 = v6439;

    // 0x1406e751d: xor r9, r10
    r9 = t92;

    // 0x1406e7520: imul r9, rax
    r9 = t93;

    // 0x1406e752e: mov r10, r12
    r10 = v5565;

    // 0x1406e7531: mov rsi, r12
    rsi = v5565;

    // 0x1406e7534: xor rsi, rax
    rsi = t94;

    // 0x1406e7537: imul rsi, rax
    rsi = t95;

    // 0x1406e753b: mov rcx, rsi
    rcx = v6551;

    // 0x1406e753e: shr rcx, 0x3c
    rcx = t96;

    // 0x1406e7542: mov rdx, rsi
    rdx = v6551;

    // 0x1406e7545: shr rdx, 0x20
    rdx = t97;

    // 0x1406e7549: shr rdx, cl
    rdx = t98;

    // 0x1406e754c: xor r9, qword ptr [rbp - 0x88]
    r9 = t99;

    // 0x1406e755a: xor rdx, rsi
    rdx = t100;

    // 0x1406e755d: imul rdx, rax
    rdx = t101;

    // 0x1406e756b: mov rsi, r12
    rsi = v5565;

    // 0x1406e756e: xor rsi, rax
    rsi = t102;

    // 0x1406e7571: imul rsi, rax
    rsi = t103;

    // 0x1406e7575: mov rcx, rsi
    rcx = v6620;

    // 0x1406e7578: shr rcx, 0x3c
    rcx = t104;

    // 0x1406e757c: mov rdi, rsi
    rdi = v6620;

    // 0x1406e757f: shr rdi, 0x20
    rdi = t105;

    // 0x1406e7583: shr rdi, cl
    rdi = t106;

    // 0x1406e7586: xor rdi, rsi
    rdi = t107;

    // 0x1406e7589: imul rdi, rax
    rdi = t108;

    // 0x1406e758d: xor rdi, rdx
    rdi = t109;

    // 0x1406e759a: xor r11, rdi
    r11 = t110;

    // 0x1406e75ae: mov rdi, r12
    rdi = v5565;

    // 0x1406e75b1: xor rdi, rsi
    rdi = t111;

    // 0x1406e75b4: imul rdi, rsi
    rdi = t112;

    // 0x1406e75b8: mov rcx, rdi
    rcx = v6698;

    // 0x1406e75bb: shr rcx, 0x3c
    rcx = t113;

    // 0x1406e75bf: mov rax, rdi
    rax = v6698;

    // 0x1406e75c2: shr rax, 0x20
    rax = t114;

    // 0x1406e75c6: shr rax, cl
    rax = t115;

    // 0x1406e75c9: xor rax, rdi
    rax = t116;

    // 0x1406e75cc: imul rax, rsi
    rax = t117;

    // 0x1406e75d0: xor rax, rdx
    rax = t118;

    // 0x1406e75dd: mov rdi, r12
    rdi = v5565;

    // 0x1406e75e0: xor rdi, rsi
    rdi = t119;

    // 0x1406e75e3: imul rdi, rsi
    rdi = t120;

    // 0x1406e75e7: mov rcx, rdi
    rcx = v6756;

    // 0x1406e75ea: shr rcx, 0x3c
    rcx = t121;

    // 0x1406e75ee: mov r8, rdi
    r8 = v6756;

    // 0x1406e75f1: shr r8, 0x20
    r8 = t122;

    // 0x1406e75f5: shr r8, cl
    r8 = t123;

    // 0x1406e7602: xor rcx, rax
    rcx = t124;

    // 0x1406e760c: xor r8, rdi
    r8 = t125;

    // 0x1406e760f: imul r8, rsi
    r8 = t126;

    // 0x1406e7613: xor r8, rdx
    r8 = t127;

    // 0x1406e7620: xor rax, r8
    rax = t128;

    // 0x1406e7623: mov rdi, rax
    rdi = v6825;

    // 0x1406e7635: sub r9, r13
    r9 = v6580;

    // 0x1406e7642: add rsi, r9
    rsi = t129;

    // 0x1406e7645: mov r12, qword ptr [rbp - 0x18]
    r12 = v4717;

    // 0x1406e7649: mov r15, rbx
    r15 = v6047;

    // 0x1406e7653: mov rbx, r12
    rbx = v6880;

    // 0x1406e765a: mov rax, rcx
    rax = v6787;

    // 0x1406e765d: or rax, r11
    rax = t130;

    // 0x1406e7663: or rax, rdi
    rax = t131;

    // 0x1406e7666: sete r11b
    r11 = t132;

    // 0x1406e7674: xor r10, rax
    r10 = t133;

    // 0x1406e7677: imul r10, rax
    r10 = t134;

    // 0x1406e767b: mov rcx, r10
    rcx = v6938;

    // 0x1406e767e: shr rcx, 0x3c
    rcx = t135;

    // 0x1406e7682: mov rdi, r10
    rdi = v6938;

    // 0x1406e7685: shr rdi, 0x20
    rdi = t136;

    // 0x1406e7689: shr rdi, cl
    rdi = t137;

    // 0x1406e768c: xor rdi, r10
    rdi = t138;

    // 0x1406e768f: imul rdi, rax
    rdi = t139;

    // 0x1406e7693: xor rdi, rdx
    rdi = t140;

    // 0x1406e769a: mov rcx, rdi
    rcx = v6978;

    // 0x1406e769d: sub rcx, r13
    rcx = v6996;

    // 0x1406e76a0: sub rcx, rsi
    rcx = v6998;

    // 0x1406e76ad: add rax, rcx
    rax = t141;

    // 0x1406e76b0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5203;

    // 0x1406e76d5: mov rcx, r14
    rcx = v7051;

    // 0x1406e76dc: mov rdi, r14
    rdi = v7051;

    // 0x1406e76e9: mov r12, rdx
    r12 = v7080;

    // 0x1406e7706: sub r9, r10
    r9 = v6858;

    // 0x1406e7713: add r8, r9
    r8 = t142;

    // 0x1406e7716: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3228;

    // 0x1406e7727: mov r14, qword ptr [rbp - 0x50]
    r14 = v2796;

    // 0x1406e772b: xor r14, r9
    r14 = v7158;

    // 0x1406e7732: mov rcx, r14
    rcx = v7169;

    // 0x1406e7739: mov r11, r14
    r11 = v7169;

    // 0x1406e7755: mov rcx, r11
    rcx = v7209;

    // 0x1406e7758: sub rcx, r13
    rcx = v7227;

    // 0x1406e775b: sub rcx, rsi
    rcx = v7229;

    // 0x1406e775e: sub rcx, rax
    rcx = v7237;

    // 0x1406e7768: add r8, rdi
    r8 = t143;

    // 0x1406e7773: sub rcx, r8
    rcx = v7245;

    // 0x1406e7787: sub rcx, rax
    rcx = v7291;

    // 0x1406e7797: add r13, qword ptr [rbp - 0x68]
    r13 = v3413;

    // 0x1406e779b: add r13, r10
    r13 = v7331;

    // 0x1406e779e: add r13, r8
    r13 = v7339;

    // 0x1406e77a1: add r13, rax
    r13 = v7347;

    // 0x1406e77b1: mov rax, qword ptr [rbp - 0x48]
    rax = v3558;

    // 0x1406e77bb: mov rbx, rax
    rbx = v7375;

    // 0x1406e77be: add rcx, rsi
    rcx = v7365;

    // 0x1406e77c1: mov r11, rcx
    r11 = v7388;

    // 0x1406e77cb: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3426;

    // 0x1406e77d2: mov r8, qword ptr [rbp - 0x78]
    r8 = v3452;

    // 0x1406e77d6: sub rsi, r8
    rsi = t144;

    // 0x1406e77dd: mov rax, qword ptr [rbp - 0x110]
    rax = v5342;

    // 0x1406e77e4: or al, r9b
    rax = t145;

    // 0x1406e77e7: movzx eax, al
    rax = t146;

    // 0x1406e77ea: mov r14, qword ptr [rbp - 0x60]
    r14 = v6447;

    // 0x1406e77f3: mov r10, r12
    r10 = v7087;

    // 0x1406e77f6: or r10, rdx
    r10 = v7151;

    // 0x1406e77fd: mov r15, rdx
    r15 = v7151;

    // 0x1406e7800: or rcx, qword ptr [rbp - 0x10]
    rcx = v7107;

    // 0x1406e7804: or rcx, r10
    rcx = v7449;

    // 0x1406e780b: mov rdi, qword ptr [rbp - 0x20]
    rdi = v4020;

    // 0x1406e7812: sub rdi, rcx
    rdi = v7489;

    // 0x1406e7819: mov r10, rbx
    r10 = v7386;

    // 0x1406e781c: add rdi, rcx
    rdi = v7483;

    // 0x1406e781f: add rdi, r8
    rdi = v7411;

    // 0x1406e7826: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2798;

    // 0x1406e7830: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v4225;

    // 0x1406e7844: mov rdx, qword ptr [rbp - 0x128]
    rdx = v4175;

    // 0x1406e784b: mov r13, qword ptr [rbp - 0x120]
    r13 = v4245;

    // 0x1406e7863: mov rsi, qword ptr [rbp - 0x118]
    rsi = v4375;

    // 0x1406e7880: mov rcx, qword ptr [rbp - 0x140]
    rcx = v3439;

    // 0x1406e7887: sub rsi, rcx
    rsi = t147;

    // 0x1406e788e: add rsi, rcx
    rsi = v7654;

    // 0x1406e7891: mov r13, rsi
    r13 = v7668;

    // 0x1406e7894: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v6825;

    // 0x1406e789b: or rdx, qword ptr [rbp - 0xf8]
    rdx = t148;

    // 0x1406e78a2: mov rdi, qword ptr [rbp - 0x50]
    rdi = v2796;

    // 0x1406e78a6: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3465;

    // 0x1406e78ad: sub rcx, rdi
    rcx = v7689;

    // 0x1406e78c3: or rdx, qword ptr [rbp - 0x100]
    rdx = t149;

    // 0x1406e78ca: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3295;

    // 0x1406e78d4: mov r9, qword ptr [rbp - 0x20]
    r9 = v7519;

    // 0x1406e78e0: mov r9, rdx
    r9 = v7728;

    // 0x1406e78e3: setne bl
    rbx = t150;

    // 0x1406e78e6: or bl, r8b
    rbx = t151;

    // 0x1406e78e9: and sil, bl
    rsi = t152;

    // 0x1406e78ec: movzx esi, sil
    rsi = t153;

    // 0x1406e78f0: and esi, eax
    rsi = t154;

    // 0x1406e78f2: or al, byte ptr [rbp - 4]
    rax = t155;

    // 0x1406e78fb: or dl, al
    rdx = t156;

    // 0x1406e78fd: movzx eax, dl
    rax = t157;

    // 0x1406e7900: and eax, esi
    rax = t158;

    // 0x1406e7902: mov r13, r15
    r13 = v7467;

    // 0x1406e7905: or eax, r13d
    rax = t158;

    // 0x1406e7908: imul rax, rcx
    rax = t159;

    // 0x1406e790c: add rax, rdi
    rax = v7839;

    // 0x1406e7913: mov rax, qword ptr [rbp - 0xb8]
    rax = v4810;

    // 0x1406e791a: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3491;

    // 0x1406e7921: sub rax, rsi
    rax = t160;

    // 0x1406e7928: mov r8, r10
    r8 = v7509;

    // 0x1406e792b: add rax, rsi
    rax = v7864;

    // 0x1406e7943: mov rax, qword ptr [rbp - 0x108]
    rax = v5958;

    // 0x1406e794a: sub r9, rax
    r9 = t161;

    // 0x1406e7951: add r9, rax
    r9 = v7905;

    // 0x1406e7962: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7107;

    // 0x1406e796a: mov rax, qword ptr [rbp - 0x88]
    rax = v6580;

    // 0x1406e7971: sub rax, r10
    rax = v7943;

    // 0x1406e797e: add r15, rax
    r15 = t162;

    // 0x1406e7981: add r15, qword ptr [rbp - 0x80]
    r15 = t163;

    // 0x1406e799e: add rax, rdi
    rax = v7977;

    // 0x1406e79a9: sub rdi, rax
    rdi = v7973;

    // 0x1406e79b6: add rdx, rdi
    rdx = v8010;

    // 0x1406e79b9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6880;

    // 0x1406e79c5: mov rax, rcx
    rax = v7937;

    // 0x1406e79c8: or rbx, rcx
    rbx = v7937;

    // 0x1406e79cb: sub rdi, rdx
    rdi = v8002;

    // 0x1406e79d8: add rcx, rdi
    rcx = v8054;

    // 0x1406e79e3: or r12, rbx
    r12 = v7714;

    // 0x1406e79e6: mov rsi, r13
    rsi = v7830;

    // 0x1406e79ed: or rsi, r8
    rsi = v7878;

    // 0x1406e79f0: or rsi, r12
    rsi = v8079;

    // 0x1406e79f3: mov rdx, r12
    rdx = v8079;

    // 0x1406e79f6: mov r11, qword ptr [rbp - 0x40]
    r11 = v7087;

    // 0x1406e79fa: or rdx, r11
    rdx = v8113;

    // 0x1406e79fd: or rsi, r11
    rsi = v8106;

    // 0x1406e7a04: sub rdi, rcx
    rdi = v8046;

    // 0x1406e7a11: add rax, rdi
    rax = v8143;

    // 0x1406e7a1c: or r11, rbx
    r11 = v8039;

    // 0x1406e7a29: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2796;

    // 0x1406e7a31: sub rcx, r9
    rcx = t164;

    // 0x1406e7a38: sub rax, r9
    rax = t164;

    // 0x1406e7a3b: mov r14, qword ptr [rbp - 0x150]
    r14 = v4033;

    // 0x1406e7a42: sub r14, r9
    r14 = t164;

    // 0x1406e7a45: add r9, rcx
    r9 = v7919;

    // 0x1406e7a48: sub rax, rcx
    rax = v8195;

    // 0x1406e7a4b: sub r14, rcx
    r14 = v8205;

    // 0x1406e7a52: add r9, rax
    r9 = v8213;

    // 0x1406e7a55: sub r14, rax
    r14 = v8229;

    // 0x1406e7a5c: add r14, r9
    r14 = v8241;

    // 0x1406e7a5f: mov r12, qword ptr [rbp - 0xc0]
    r12 = v3295;

    // 0x1406e7a7c: mov r14, qword ptr [rbp - 0xb0]
    r14 = v3504;

    // 0x1406e7a83: imul rcx, r14
    rcx = t165;

    // 0x1406e7a87: imul rdx, r14
    rdx = v8286;

    // 0x1406e7a99: imul rax, rdx
    rax = t166;

    // 0x1406e7a9d: add rax, rcx
    rax = t167;

    // 0x1406e7aa0: imul r9, r14
    r9 = t168;

    // 0x1406e7aae: mov r8, qword ptr [rbp - 0x58]
    r8 = v2798;

    // 0x1406e7ab5: add rcx, r9
    rcx = t169;

    // 0x1406e7ac2: imul rdx, r9
    rdx = t170;

    // 0x1406e7ad0: add r9, rcx
    r9 = t171;

    // 0x1406e7ad3: add r9, rdx
    r9 = t172;

    // 0x1406e7ada: add r9, rax
    r9 = v8304;

    // 0x1406e7ae5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3517;

    // 0x1406e7aec: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4225;

    // 0x1406e7af3: sub rcx, rax
    rcx = t173;

    // 0x1406e7af6: mov r9, qword ptr [rbp - 0x48]
    r9 = v7878;

    // 0x1406e7afe: add rcx, rax
    rcx = v8382;

    // 0x1406e7b13: imul rax, rsi
    rax = v8419;

    // 0x1406e7b24: imul rcx, qword ptr [rbp - 0x170]
    rcx = v3530;

    // 0x1406e7b34: mov rcx, qword ptr [rbp - 0x178]
    rcx = v3543;

    // 0x1406e7b3b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4810;

    // 0x1406e7b42: sub rdx, rcx
    rdx = t174;

    // 0x1406e7b56: sub rax, rcx
    rax = t175;

    // 0x1406e7b59: add rcx, rdx
    rcx = v8450;

    // 0x1406e7b5c: sub rax, rdx
    rax = v8475;

    // 0x1406e7b69: add rdx, rax
    rdx = t176;

    // 0x1406e7b70: add rdx, rcx
    rdx = v8483;

    // 0x1406e7b7b: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3740;

    // 0x1406e7b82: add rdx, r14
    rdx = t177;

    // 0x1406e7b85: mov rax, qword ptr [rbp - 0x60]
    rax = v6447;

    // 0x1406e7b89: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3759;

    // 0x1406e7b94: sub rdx, rax
    rdx = v8534;

    // 0x1406e7b9b: sub rcx, rax
    rcx = v8544;

    // 0x1406e7b9e: sub rcx, rdx
    rcx = v8562;

    // 0x1406e7ba6: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4204;

    // 0x1406e7bad: sub rsi, rax
    rsi = v8582;

    // 0x1406e7bb0: add rax, qword ptr [rbp - 0x168]
    rax = v3719;

    // 0x1406e7bb7: sub rsi, rdx
    rsi = v8584;

    // 0x1406e7bba: add rax, rdx
    rax = v8592;

    // 0x1406e7bbd: sub rsi, rcx
    rsi = v8600;

    // 0x1406e7bc0: add rax, rcx
    rax = v8608;

    // 0x1406e7bd4: add rcx, rsi
    rcx = v8634;

    // 0x1406e7bdf: mov rax, qword ptr [rbp - 0x30]
    rax = v7209;

    // 0x1406e7be3: sub rax, r10
    rax = v8665;

    // 0x1406e7be6: sub rax, r15
    rax = v8667;

    // 0x1406e7be9: mov rcx, rax
    rcx = v8675;

    // 0x1406e7bf9: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3413;

    // 0x1406e7bfd: add r10, rdx
    r10 = v8695;

    // 0x1406e7c00: add r10, r15
    r10 = v8697;

    // 0x1406e7c14: add rcx, rax
    rcx = v8715;

    // 0x1406e7c2c: add rax, qword ptr [rbp - 0x70]
    rax = t178;

    // 0x1406e7c47: mov r8, qword ptr [rbp - 0x10]
    r8 = v8153;

    // 0x1406e7c4b: sub rdi, r8
    rdi = v8135;

    // 0x1406e7c58: add rcx, rdi
    rcx = v8791;

    // 0x1406e7c5f: sub rdi, rcx
    rdi = v8783;

    // 0x1406e7c6c: add rdx, rdi
    rdx = v8813;

    // 0x1406e7c73: add rax, qword ptr [rbp - 0xe0]
    rax = v3478;

    // 0x1406e7c7a: add rax, qword ptr [rbp - 0x20]
    rax = v8827;

    // 0x1406e7c7e: add rax, qword ptr [rbp - 0x78]
    rax = v8835;

    // 0x1406e7c82: add rax, qword ptr [rbp - 0x18]
    rax = v8843;

    // 0x1406e7c86: add rax, r8
    rax = v8851;

    // 0x1406e7c89: add rax, rcx
    rax = v8859;

    // 0x1406e7c8c: add rax, rdx
    rax = v8867;

    // 0x1406e7caa: pop rbp
    rbp = v2057;

    // 0x1403d88d4: mov rsp, r12
    rsp = v8269;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7741;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7676;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7843;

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
    r9 = v7880;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8261;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8363;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8400;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8435;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8513;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8646;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403d88e4: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t179;
    *(uint8_t*)0x7fff001fee4e = t180;
    *(uint8_t*)0x7fff001fee4d = t181;
    *(uint8_t*)0x7fff001fee4c = t182;
    *(uint8_t*)0x7fff001fee4b = t183;
    *(uint8_t*)0x7fff001fee4a = t184;
    *(uint8_t*)0x7fff001fee49 = t185;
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
    *(uint8_t*)0x7fff001fee77 = t186;
    *(uint8_t*)0x7fff001fee76 = t187;
    *(uint8_t*)0x7fff001fee75 = t188;
    *(uint8_t*)0x7fff001fee74 = t189;
    *(uint8_t*)0x7fff001fee73 = t190;
    *(uint8_t*)0x7fff001fee72 = t191;
    *(uint8_t*)0x7fff001fee71 = t192;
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
    *(uint8_t*)0x7fff001fee97 = t193;
    *(uint8_t*)0x7fff001fee96 = t194;
    *(uint8_t*)0x7fff001fee95 = t195;
    *(uint8_t*)0x7fff001fee94 = t196;
    *(uint8_t*)0x7fff001fee93 = t197;
    *(uint8_t*)0x7fff001fee92 = t198;
    *(uint8_t*)0x7fff001fee91 = t199;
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
    *(uint8_t*)0x7fff001feecf = t200;
    *(uint8_t*)0x7fff001feece = t201;
    *(uint8_t*)0x7fff001feecd = t202;
    *(uint8_t*)0x7fff001feecc = t203;
    *(uint8_t*)0x7fff001feecb = t204;
    *(uint8_t*)0x7fff001feeca = t205;
    *(uint8_t*)0x7fff001feec9 = t206;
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
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t207;
    *(uint8_t*)0x7fff001fee26 = t208;
    *(uint8_t*)0x7fff001fee25 = t209;
    *(uint8_t*)0x7fff001fee24 = t210;
    *(uint8_t*)0x7fff001fee23 = t211;
    *(uint8_t*)0x7fff001fee22 = t212;
    *(uint8_t*)0x7fff001fee21 = t213;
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
    *(uint8_t*)0x7fff001fef2f = t214;
    *(uint8_t*)0x7fff001fef2e = t215;
    *(uint8_t*)0x7fff001fef2d = t216;
    *(uint8_t*)0x7fff001fef2c = t217;
    *(uint8_t*)0x7fff001fef2b = t218;
    *(uint8_t*)0x7fff001fef2a = t219;
    *(uint8_t*)0x7fff001fef29 = t220;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t221;
    *(uint8_t*)0x7fff001fef3e = t222;
    *(uint8_t*)0x7fff001fef3d = t223;
    *(uint8_t*)0x7fff001fef3c = t224;
    *(uint8_t*)0x7fff001fef3b = t225;
    *(uint8_t*)0x7fff001fef3a = t226;
    *(uint8_t*)0x7fff001fef39 = t227;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t228;
    *(uint8_t*)0x7fff001fef46 = t229;
    *(uint8_t*)0x7fff001fef45 = t230;
    *(uint8_t*)0x7fff001fef44 = t231;
    *(uint8_t*)0x7fff001fef43 = t232;
    *(uint8_t*)0x7fff001fef42 = t233;
    *(uint8_t*)0x7fff001fef41 = t234;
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
    *(uint8_t*)0x7fff001fef67 = t235;
    *(uint8_t*)0x7fff001fef66 = t236;
    *(uint8_t*)0x7fff001fef65 = t237;
    *(uint8_t*)0x7fff001fef64 = t238;
    *(uint8_t*)0x7fff001fef63 = t239;
    *(uint8_t*)0x7fff001fef62 = t240;
    *(uint8_t*)0x7fff001fef61 = t241;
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
    *(uint8_t*)0x7fff001fef97 = t242;
    *(uint8_t*)0x7fff001fef96 = t243;
    *(uint8_t*)0x7fff001fef95 = t244;
    *(uint8_t*)0x7fff001fef94 = t245;
    *(uint8_t*)0x7fff001fef93 = t246;
    *(uint8_t*)0x7fff001fef92 = t247;
    *(uint8_t*)0x7fff001fef91 = t248;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t249;
    *(uint8_t*)0x7fff001fef9e = t250;
    *(uint8_t*)0x7fff001fef9d = t251;
    *(uint8_t*)0x7fff001fef9c = t252;
    *(uint8_t*)0x7fff001fef9b = t253;
    *(uint8_t*)0x7fff001fef9a = t254;
    *(uint8_t*)0x7fff001fef99 = t255;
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
    *(uint8_t*)0x7fff001fefb7 = t256;
    *(uint8_t*)0x7fff001fefb6 = t257;
    *(uint8_t*)0x7fff001fefb5 = t258;
    *(uint8_t*)0x7fff001fefb4 = t259;
    *(uint8_t*)0x7fff001fefb3 = t260;
    *(uint8_t*)0x7fff001fefb2 = t261;
    *(uint8_t*)0x7fff001fefb1 = t262;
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

    // 0x14049844d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141e6477f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141e64790: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406e6938: push rbp
    *(uint8_t*)0x7fff001fee37 = t235;
    *(uint8_t*)0x7fff001fee36 = t236;
    *(uint8_t*)0x7fff001fee35 = t237;
    *(uint8_t*)0x7fff001fee34 = t238;
    *(uint8_t*)0x7fff001fee33 = t239;
    *(uint8_t*)0x7fff001fee32 = t240;
    *(uint8_t*)0x7fff001fee31 = t241;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406e6968: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd258f846a286e9ed;

    // 0x1406e696b: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x1406e697b: cmp r12, rax
    *(bytes<0>*)<sym> = 0xd258f846a286e9ee;

    // 0x1406e6981: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2831;

    // 0x1406e69a2: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v2848;

    // 0x1406e6a18: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3000;

    // 0x1406e6a2c: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6a41: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v2796;

    // 0x1406e6a6a: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v3026;

    // 0x1406e6a7b: cmp r10, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6ac3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6ad3: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3228;

    // 0x1406e6ae4: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x99;
    *(uint8_t*)0x7fff001fedde = 0xa1;
    *(uint8_t*)0x7fff001feddd = 0xae;
    *(uint8_t*)0x7fff001feddc = 0x4d;
    *(uint8_t*)0x7fff001feddb = 0x47;
    *(uint8_t*)0x7fff001fedda = 0xd1;
    *(uint8_t*)0x7fff001fedd9 = 0xe2;
    *(uint64_t*)0x7fff001fedd8 = v2798;

    // 0x1406e6b0e: mov qword ptr [rbp - 0x60], r15
    *(uint64_t*)0x7fff001fedd0 = v2794;

    // 0x1406e6b61: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xee;
    *(uint64_t*)0x7fff001fed70 = v3295;

    // 0x1406e6b6b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0xf2;
    *(uint8_t*)0x7fff001fedce = 0xe1;
    *(uint8_t*)0x7fff001fedcd = 0x8d;
    *(uint8_t*)0x7fff001fedcc = 0xd7;
    *(uint8_t*)0x7fff001fedcb = 0xb8;
    *(uint8_t*)0x7fff001fedca = 0xf5;
    *(uint8_t*)0x7fff001fedc9 = 0x9d;
    *(uint64_t*)0x7fff001fedc8 = v3413;

    // 0x1406e6b73: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t263;
    *(uint8_t*)0x7fff001fecfe = t264;
    *(uint8_t*)0x7fff001fecfd = t265;
    *(uint8_t*)0x7fff001fecfc = t266;
    *(uint8_t*)0x7fff001fecfb = t267;
    *(uint8_t*)0x7fff001fecfa = t268;
    *(uint8_t*)0x7fff001fecf9 = t269;
    *(uint64_t*)0x7fff001fecf8 = v3426;

    // 0x1406e6b7e: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t270;
    *(uint8_t*)0x7fff001fecf6 = t271;
    *(uint8_t*)0x7fff001fecf5 = t272;
    *(uint8_t*)0x7fff001fecf4 = t273;
    *(uint8_t*)0x7fff001fecf3 = t274;
    *(uint8_t*)0x7fff001fecf2 = t275;
    *(uint8_t*)0x7fff001fecf1 = t276;
    *(uint64_t*)0x7fff001fecf0 = v3439;

    // 0x1406e6b89: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3452;

    // 0x1406e6b91: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t277;
    *(uint8_t*)0x7fff001fed8e = t278;
    *(uint8_t*)0x7fff001fed8d = t279;
    *(uint8_t*)0x7fff001fed8c = t280;
    *(uint8_t*)0x7fff001fed8b = t281;
    *(uint8_t*)0x7fff001fed8a = t282;
    *(uint8_t*)0x7fff001fed89 = t283;
    *(uint64_t*)0x7fff001fed88 = v3465;

    // 0x1406e6b9f: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v3478;

    // 0x1406e6bad: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t284;
    *(uint8_t*)0x7fff001fecee = t285;
    *(uint8_t*)0x7fff001feced = t286;
    *(uint8_t*)0x7fff001fecec = t287;
    *(uint8_t*)0x7fff001feceb = t288;
    *(uint8_t*)0x7fff001fecea = t289;
    *(uint8_t*)0x7fff001fece9 = t290;
    *(uint64_t*)0x7fff001fece8 = v3491;

    // 0x1406e6bbb: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t291;
    *(uint8_t*)0x7fff001fed86 = t292;
    *(uint8_t*)0x7fff001fed85 = t293;
    *(uint8_t*)0x7fff001fed84 = t294;
    *(uint8_t*)0x7fff001fed83 = t295;
    *(uint8_t*)0x7fff001fed82 = t296;
    *(uint8_t*)0x7fff001fed81 = t297;
    *(uint64_t*)0x7fff001fed80 = v3504;

    // 0x1406e6bc9: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t298;
    *(uint8_t*)0x7fff001fed5e = t299;
    *(uint8_t*)0x7fff001fed5d = t300;
    *(uint8_t*)0x7fff001fed5c = t301;
    *(uint8_t*)0x7fff001fed5b = t302;
    *(uint8_t*)0x7fff001fed5a = t303;
    *(uint8_t*)0x7fff001fed59 = t304;
    *(uint64_t*)0x7fff001fed58 = v3517;

    // 0x1406e6bd7: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t305;
    *(uint8_t*)0x7fff001fecc6 = t306;
    *(uint8_t*)0x7fff001fecc5 = t307;
    *(uint8_t*)0x7fff001fecc4 = t308;
    *(uint8_t*)0x7fff001fecc3 = t309;
    *(uint8_t*)0x7fff001fecc2 = t310;
    *(uint8_t*)0x7fff001fecc1 = t311;
    *(uint64_t*)0x7fff001fecc0 = v3530;

    // 0x1406e6be5: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fecbf = t312;
    *(uint8_t*)0x7fff001fecbe = t313;
    *(uint8_t*)0x7fff001fecbd = t314;
    *(uint8_t*)0x7fff001fecbc = t315;
    *(uint8_t*)0x7fff001fecbb = t316;
    *(uint8_t*)0x7fff001fecba = t317;
    *(uint8_t*)0x7fff001fecb9 = t318;
    *(uint64_t*)0x7fff001fecb8 = v3543;

    // 0x1406e6bf8: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3558;

    // 0x1406e6c0e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v3584;

    // 0x1406e6c64: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v3693;

    // 0x1406e6c7c: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = 0x12;
    *(uint8_t*)0x7fff001fecce = 0xc7;
    *(uint8_t*)0x7fff001feccd = 0xf6;
    *(uint8_t*)0x7fff001feccc = 0x4d;
    *(uint8_t*)0x7fff001feccb = 0x1c;
    *(uint8_t*)0x7fff001fecca = 0x1c;
    *(uint8_t*)0x7fff001fecc9 = 0x9e;
    *(uint64_t*)0x7fff001fecc8 = v3719;

    // 0x1406e6c90: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0xff;
    *(uint8_t*)0x7fff001fed66 = 0xff;
    *(uint8_t*)0x7fff001fed65 = 0x80;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0xff;
    *(uint8_t*)0x7fff001fed62 = 0xe0;
    *(uint8_t*)0x7fff001fed61 = 0xf;
    *(uint64_t*)0x7fff001fed60 = v3740;

    // 0x1406e6c9a: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t319;
    *(uint8_t*)0x7fff001fecd6 = t320;
    *(uint8_t*)0x7fff001fecd5 = t321;
    *(uint8_t*)0x7fff001fecd4 = t322;
    *(uint8_t*)0x7fff001fecd3 = t323;
    *(uint8_t*)0x7fff001fecd2 = t324;
    *(uint8_t*)0x7fff001fecd1 = t325;
    *(uint64_t*)0x7fff001fecd0 = v3759;

    // 0x1406e6cce: cmp rax, r8
    *(bytes<0>*)<sym> = v3801;

    // 0x1406e6d07: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3880;

    // 0x1406e6d3d: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3625;

    // 0x1406e6d79: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4020;

    // 0x1406e6d81: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v4033;

    // 0x1406e6d9f: mov qword ptr [rcx + r15], rax
    *(uint64_t*)0x7fff001fed98 = v4033;

    // 0x1406e6e07: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0xe;
    *(uint8_t*)0x7fff001fed0b = 0x4b;
    *(uint8_t*)0x7fff001fed0a = 0xbb;
    *(uint8_t*)0x7fff001fed09 = 0x7;
    *(uint64_t*)0x7fff001fed08 = v4175;

    // 0x1406e6e0e: mov qword ptr [rcx + r15], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0xe;
    *(uint8_t*)0x7fff001fed9b = 0x4b;
    *(uint8_t*)0x7fff001fed9a = 0xbb;
    *(uint8_t*)0x7fff001fed99 = 0x7;
    *(uint64_t*)0x7fff001fed98 = v4175;

    // 0x1406e6e19: mov qword ptr [rbp - 0x158], r10
    *(uint8_t*)0x7fff001fecdf = 0xff;
    *(uint8_t*)0x7fff001fecde = 0xff;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0xff;
    *(uint8_t*)0x7fff001fecda = 0xe0;
    *(uint8_t*)0x7fff001fecd9 = 0xf;
    *(uint64_t*)0x7fff001fecd8 = v4204;

    // 0x1406e6e29: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4227;

    // 0x1406e6e33: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0xe;
    *(uint8_t*)0x7fff001fed13 = 0x4b;
    *(uint8_t*)0x7fff001fed12 = 0xbb;
    *(uint8_t*)0x7fff001fed11 = 0x7;
    *(uint64_t*)0x7fff001fed10 = v4245;

    // 0x1406e6e46: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6e88: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4225;

    // 0x1406e6e99: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v4375;

    // 0x1406e6ea4: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e6ea7: adc r10d, esi
    *(bytes<0>*)<sym> = t326;

    // 0x1406e6f48: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = t327;
    *(uint8_t*)0x7fff001fedae = t328;
    *(uint8_t*)0x7fff001fedad = t329;
    *(uint8_t*)0x7fff001fedac = t330;
    *(uint8_t*)0x7fff001fedab = t331;
    *(uint8_t*)0x7fff001fedaa = t332;
    *(uint8_t*)0x7fff001feda9 = t333;
    *(uint64_t*)0x7fff001feda8 = v4529;

    // 0x1406e6fad: and eax, r8d
    *(bytes<0>*)<sym> = t334;

    // 0x1406e6fb3: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t335;
    *(uint8_t*)0x7fff001fee1e = t336;
    *(uint8_t*)0x7fff001fee1d = t337;
    *(uint8_t*)0x7fff001fee1c = t338;
    *(uint8_t*)0x7fff001fee1b = t339;
    *(uint8_t*)0x7fff001fee1a = t340;
    *(uint8_t*)0x7fff001fee19 = t341;
    *(uint64_t*)0x7fff001fee18 = v4717;

    // 0x1406e7004: mov qword ptr [rbp - 0xb8], r14
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0xe;
    *(uint8_t*)0x7fff001fed7b = 0x4b;
    *(uint8_t*)0x7fff001fed7a = 0xbb;
    *(uint8_t*)0x7fff001fed79 = 0x7;
    *(uint64_t*)0x7fff001fed78 = v4810;

    // 0x1406e7039: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v4854;

    // 0x1406e7062: cmp rax, 1
    *(bytes<0>*)<sym> = 0x1ffffffbff;

    // 0x1406e7070: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xffffffee4bbb077a;

    // 0x1406e70e5: cmp r8, rax
    *(bytes<0>*)<sym> = 0x39dd8a6cd1cfec46;

    // 0x1406e70eb: mov dword ptr [rbp - 0xa0], ebx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1406e70f1: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x1406e7124: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v5025;

    // 0x1406e7134: cmp r8, rax
    *(bytes<0>*)<sym> = 0x470d71ab53e4843e;

    // 0x1406e713a: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5203;

    // 0x1406e713e: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1406e717f: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x99eeb0b409b1a626;

    // 0x1406e718a: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1406e7190: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1406e71a7: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5342;

    // 0x1406e7213: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v5488;

    // 0x1406e721e: mov eax, edx
    *(bytes<0>*)<sym> = t342;

    // 0x1406e724b: lea r8d, [rdx + r12]
    *(bytes<0>*)<sym> = t343;

    // 0x1406e726b: mov ecx, r12d
    *(bytes<0>*)<sym> = t343;

    // 0x1406e726e: and ecx, r9d
    *(bytes<0>*)<sym> = t344;

    // 0x1406e7271: and eax, r9d
    *(bytes<0>*)<sym> = t345;

    // 0x1406e7274: and r8d, r9d
    *(bytes<0>*)<sym> = t345;

    // 0x1406e7285: lea r13d, [r11 + r15]
    *(bytes<0>*)<sym> = t346;

    // 0x1406e7289: and r15d, r9d
    *(bytes<0>*)<sym> = t347;

    // 0x1406e728e: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e7296: cmp r8d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e72a2: and ecx, r9d
    *(bytes<0>*)<sym> = t348;

    // 0x1406e72ab: and r9d, r13d
    *(bytes<0>*)<sym> = t349;

    // 0x1406e72d0: cmp r15d, ecx
    *(bytes<0>*)<sym> = t350;

    // 0x1406e72da: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e72eb: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e72f5: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e731c: movzx eax, r13b
    *(bytes<0>*)<sym> = t351;
    *(bytes<0>*)<sym> = t352;

    // 0x1406e7367: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t353;
    *(uint8_t*)0x7fff001fed2e = t354;
    *(uint8_t*)0x7fff001fed2d = t355;
    *(uint8_t*)0x7fff001fed2c = t356;
    *(uint8_t*)0x7fff001fed2b = t357;
    *(uint8_t*)0x7fff001fed2a = t358;
    *(uint8_t*)0x7fff001fed29 = t359;
    *(uint64_t*)0x7fff001fed28 = v5958;

    // 0x1406e7397: mov qword ptr [rax + rdx], rcx
    *(uint8_t*)0x7fff001ff00f = t360;
    *(uint8_t*)0x7fff001ff00e = t361;
    *(uint8_t*)0x7fff001ff00d = t362;
    *(uint8_t*)0x7fff001ff00c = t363;
    *(uint8_t*)0x7fff001ff00b = t364;
    *(uint8_t*)0x7fff001ff00a = t365;
    *(uint8_t*)0x7fff001ff009 = t366;
    *(uint64_t*)0x7fff001ff008 = v6053;

    // 0x1406e74c3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa7d1fe7ac412c264;

    // 0x1406e74d0: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6421;

    // 0x1406e74e3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6447;

    // 0x1406e7553: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t367;
    *(uint8_t*)0x7fff001fedae = t368;
    *(uint8_t*)0x7fff001fedad = t369;
    *(uint8_t*)0x7fff001fedac = t370;
    *(uint8_t*)0x7fff001fedab = t371;
    *(uint8_t*)0x7fff001fedaa = t372;
    *(uint8_t*)0x7fff001feda9 = t373;
    *(uint64_t*)0x7fff001feda8 = v6580;

    // 0x1406e759d: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = t374;
    *(uint8_t*)0x7fff001fed36 = t375;
    *(uint8_t*)0x7fff001fed35 = t376;
    *(uint8_t*)0x7fff001fed34 = t377;
    *(uint8_t*)0x7fff001fed33 = t378;
    *(uint8_t*)0x7fff001fed32 = t379;
    *(uint8_t*)0x7fff001fed31 = t380;
    *(uint64_t*)0x7fff001fed30 = v6669;

    // 0x1406e7605: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t381;
    *(uint8_t*)0x7fff001fed3e = t382;
    *(uint8_t*)0x7fff001fed3d = t383;
    *(uint8_t*)0x7fff001fed3c = t384;
    *(uint8_t*)0x7fff001fed3b = t385;
    *(uint8_t*)0x7fff001fed3a = t386;
    *(uint8_t*)0x7fff001fed39 = t387;
    *(uint64_t*)0x7fff001fed38 = v6787;

    // 0x1406e7626: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t388;
    *(uint8_t*)0x7fff001fed46 = t389;
    *(uint8_t*)0x7fff001fed45 = t390;
    *(uint8_t*)0x7fff001fed44 = t391;
    *(uint8_t*)0x7fff001fed43 = t392;
    *(uint8_t*)0x7fff001fed42 = t393;
    *(uint8_t*)0x7fff001fed41 = t394;
    *(uint64_t*)0x7fff001fed40 = v6825;

    // 0x1406e7632: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0xfa;

    // 0x1406e7656: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6880;

    // 0x1406e7696: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t395;
    *(uint8_t*)0x7fff001fedc6 = t396;
    *(uint8_t*)0x7fff001fedc5 = t397;
    *(uint8_t*)0x7fff001fedc4 = t398;
    *(uint8_t*)0x7fff001fedc3 = t399;
    *(uint8_t*)0x7fff001fedc2 = t400;
    *(uint8_t*)0x7fff001fedc1 = t401;
    *(uint64_t*)0x7fff001fedc0 = v6978;

    // 0x1406e76fa: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v7107;

    // 0x1406e7751: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x59;
    *(uint8_t*)0x7fff001fee06 = 0x9c;
    *(uint8_t*)0x7fff001fee05 = 0x8b;
    *(uint8_t*)0x7fff001fee04 = 0x5;
    *(uint8_t*)0x7fff001fee03 = 0x1e;
    *(uint8_t*)0x7fff001fee02 = 0x97;
    *(uint8_t*)0x7fff001fee01 = 0x78;
    *(uint64_t*)0x7fff001fee00 = v7209;

    // 0x1406e7764: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0xaa;
    *(uint8_t*)0x7fff001fedb6 = 0xdf;
    *(uint8_t*)0x7fff001fedb5 = 0xd4;
    *(uint8_t*)0x7fff001fedb4 = 0x46;
    *(uint8_t*)0x7fff001fedb3 = 0x9d;
    *(uint8_t*)0x7fff001fedb2 = 0x96;
    *(uint8_t*)0x7fff001fedb1 = 0xa1;
    *(uint64_t*)0x7fff001fedb0 = v7253;

    // 0x1406e776f: mov qword ptr [rbp - 0x40], r12
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7087;

    // 0x1406e77c4: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x96;
    *(uint8_t*)0x7fff001feda6 = 0xfb;
    *(uint8_t*)0x7fff001feda5 = 0xd9;
    *(uint8_t*)0x7fff001feda4 = 0xe5;
    *(uint8_t*)0x7fff001feda3 = 0x35;
    *(uint8_t*)0x7fff001feda2 = 0xc2;
    *(uint8_t*)0x7fff001feda1 = 0xf8;
    *(uint64_t*)0x7fff001feda0 = v7388;

    // 0x1406e77e7: movzx eax, al
    *(bytes<0>*)<sym> = t402;
    *(bytes<0>*)<sym> = t403;

    // 0x1406e77f9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7449;

    // 0x1406e7822: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v7519;

    // 0x1406e7852: cmp rdx, r13
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406e785c: cmp r13, qword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = v7580;

    // 0x1406e78d1: mov qword ptr [rdx], r11
    *(uint8_t*)0x7fff001fee47 = 0x96;
    *(uint8_t*)0x7fff001fee46 = 0xfb;
    *(uint8_t*)0x7fff001fee45 = 0xd9;
    *(uint8_t*)0x7fff001fee44 = 0xe5;
    *(uint8_t*)0x7fff001fee43 = 0x35;
    *(uint8_t*)0x7fff001fee42 = 0xc2;
    *(uint8_t*)0x7fff001fee41 = 0xf8;
    *(uint64_t*)0x7fff001fee40 = v7396;

    // 0x1406e78d8: mov qword ptr [rdx + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x60;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x4;
    *(uint64_t*)0x7fff001fee48 = v7741;

    // 0x1406e78dc: mov qword ptr [rdx + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t404;
    *(uint8_t*)0x7fff001fee76 = t405;
    *(uint8_t*)0x7fff001fee75 = t406;
    *(uint8_t*)0x7fff001fee74 = t407;
    *(uint8_t*)0x7fff001fee73 = t408;
    *(uint8_t*)0x7fff001fee72 = t409;
    *(uint8_t*)0x7fff001fee71 = t410;
    *(uint64_t*)0x7fff001fee70 = v7676;

    // 0x1406e78ec: movzx esi, sil
    *(bytes<0>*)<sym> = t411;
    *(bytes<0>*)<sym> = t412;

    // 0x1406e78f0: and esi, eax
    *(bytes<0>*)<sym> = t413;

    // 0x1406e78fd: movzx eax, dl
    *(bytes<0>*)<sym> = t414;
    *(bytes<0>*)<sym> = t415;

    // 0x1406e7900: and eax, esi
    *(bytes<0>*)<sym> = t416;

    // 0x1406e790f: mov qword ptr [r9 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t417;
    *(uint8_t*)0x7fff001fee96 = t418;
    *(uint8_t*)0x7fff001fee95 = t419;
    *(uint8_t*)0x7fff001fee94 = t420;
    *(uint8_t*)0x7fff001fee93 = t421;
    *(uint8_t*)0x7fff001fee92 = t422;
    *(uint8_t*)0x7fff001fee91 = t423;
    *(uint64_t*)0x7fff001fee90 = v7843;

    // 0x1406e792e: mov qword ptr [r9 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t424;
    *(uint8_t*)0x7fff001fef2e = t425;
    *(uint8_t*)0x7fff001fef2d = t426;
    *(uint8_t*)0x7fff001fef2c = t427;
    *(uint8_t*)0x7fff001fef2b = t428;
    *(uint8_t*)0x7fff001fef2a = t429;
    *(uint8_t*)0x7fff001fef29 = t430;
    *(uint64_t*)0x7fff001fef28 = v7880;

    // 0x1406e79a5: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v7987;

    // 0x1406e79c1: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8022;

    // 0x1406e79df: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8064;

    // 0x1406e79e9: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7878;

    // 0x1406e7a18: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8153;

    // 0x1406e7a66: mov qword ptr [r12 + 0xf0], r14
    *(uint8_t*)0x7fff001fef37 = t431;
    *(uint8_t*)0x7fff001fef36 = t432;
    *(uint8_t*)0x7fff001fef35 = t433;
    *(uint8_t*)0x7fff001fef34 = t434;
    *(uint8_t*)0x7fff001fef33 = t435;
    *(uint8_t*)0x7fff001fef32 = t436;
    *(uint8_t*)0x7fff001fef31 = t437;
    *(uint64_t*)0x7fff001fef30 = v8261;

    // 0x1406e7add: mov qword ptr [r12 + 0xf8], r9
    *(uint8_t*)0x7fff001fef3f = t438;
    *(uint8_t*)0x7fff001fef3e = t439;
    *(uint8_t*)0x7fff001fef3d = t440;
    *(uint8_t*)0x7fff001fef3c = t441;
    *(uint8_t*)0x7fff001fef3b = t442;
    *(uint8_t*)0x7fff001fef3a = t443;
    *(uint8_t*)0x7fff001fef39 = t444;
    *(uint64_t*)0x7fff001fef38 = v8363;

    // 0x1406e7b01: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t445;
    *(uint8_t*)0x7fff001fef46 = t446;
    *(uint8_t*)0x7fff001fef45 = t447;
    *(uint8_t*)0x7fff001fef44 = t448;
    *(uint8_t*)0x7fff001fef43 = t449;
    *(uint8_t*)0x7fff001fef42 = t450;
    *(uint8_t*)0x7fff001fef41 = t451;
    *(uint64_t*)0x7fff001fef40 = v8400;

    // 0x1406e7b2c: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t452;
    *(uint8_t*)0x7fff001fef66 = t453;
    *(uint8_t*)0x7fff001fef65 = t454;
    *(uint8_t*)0x7fff001fef64 = t455;
    *(uint8_t*)0x7fff001fef63 = t456;
    *(uint8_t*)0x7fff001fef62 = t457;
    *(uint8_t*)0x7fff001fef61 = t458;
    *(uint64_t*)0x7fff001fef60 = v8435;

    // 0x1406e7b73: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t459;
    *(uint8_t*)0x7fff001fef96 = t460;
    *(uint8_t*)0x7fff001fef95 = t461;
    *(uint8_t*)0x7fff001fef94 = t462;
    *(uint8_t*)0x7fff001fef93 = t463;
    *(uint8_t*)0x7fff001fef92 = t464;
    *(uint8_t*)0x7fff001fef91 = t465;
    *(uint64_t*)0x7fff001fef90 = v8513;

    // 0x1406e7bd7: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x7f;
    *(uint8_t*)0x7fff001fefb4 = 0xff;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x1f;
    *(uint8_t*)0x7fff001fefb1 = 0xf0;
    *(uint64_t*)0x7fff001fefb0 = v8646;

    // 0x1406e7c17: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3d;
    *(uint8_t*)0x7fff001fefde = 0x86;
    *(uint8_t*)0x7fff001fefdd = 0xa0;
    *(uint8_t*)0x7fff001fefdc = 0x39;
    *(uint8_t*)0x7fff001fefdb = 0xfe;
    *(uint8_t*)0x7fff001fefda = 0x59;
    *(uint8_t*)0x7fff001fefd9 = 0xc7;
    *(uint64_t*)0x7fff001fefd8 = v8727;

    // 0x1406e7c30: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t466;
    *(uint8_t*)0x7fff001fefe6 = t467;
    *(uint8_t*)0x7fff001fefe5 = t468;
    *(uint8_t*)0x7fff001fefe4 = t469;
    *(uint8_t*)0x7fff001fefe3 = t470;
    *(uint8_t*)0x7fff001fefe2 = t471;
    *(uint8_t*)0x7fff001fefe1 = t472;
    *(uint64_t*)0x7fff001fefe0 = v8756;

    // 0x1403d88d7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x88;
    *(uint64_t*)0x7fff001fee38 = 0x1403d88dc;

    // 0x1403d88e4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x88;
    *(uint64_t*)0x7fff001feff8 = 0x1403d88e8;

    // 0x0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t473;
    *(uint8_t*)0x0 = t473;

    // 0x2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t474;
    *(uint8_t*)0x0 = t474;

    // 0x4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t475;
    *(uint8_t*)0x0 = t475;

    // 0x6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t476;
    *(uint8_t*)0x0 = t476;

    // 0x8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t477;
    *(uint8_t*)0x0 = t477;

    // 0xa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t478;
    *(uint8_t*)0x0 = t478;

    // 0xc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t479;
    *(uint8_t*)0x0 = t479;

    // 0xe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t480;
    *(uint8_t*)0x0 = t480;

    // 0x10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t481;
    *(uint8_t*)0x0 = t481;

    // 0x12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t482;
    *(uint8_t*)0x0 = t482;

    // 0x14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t483;
    *(uint8_t*)0x0 = t483;

    // 0x16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t484;
    *(uint8_t*)0x0 = t484;

    // 0x18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t485;
    *(uint8_t*)0x0 = t485;

    // 0x1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t486;
    *(uint8_t*)0x0 = t486;

    // 0x1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t487;
    *(uint8_t*)0x0 = t487;

    // 0x1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t488;
    *(uint8_t*)0x0 = t488;

    // 0x20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t489;
    *(uint8_t*)0x0 = t489;

    // 0x22: add byte ptr [rax], al
    *(uint8_t*)0x0 = t490;
    *(uint8_t*)0x0 = t490;

    // 0x24: add byte ptr [rax], al
    *(uint8_t*)0x0 = t491;
    *(uint8_t*)0x0 = t491;

    // 0x26: add byte ptr [rax], al
    *(uint8_t*)0x0 = t492;
    *(uint8_t*)0x0 = t492;

    // 0x28: add byte ptr [rax], al
    *(uint8_t*)0x0 = t493;
    *(uint8_t*)0x0 = t493;

    // 0x2a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t494;
    *(uint8_t*)0x0 = t494;

    // 0x2c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t495;
    *(uint8_t*)0x0 = t495;

    // 0x2e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t496;
    *(uint8_t*)0x0 = t496;

    // 0x30: add byte ptr [rax], al
    *(uint8_t*)0x0 = t497;
    *(uint8_t*)0x0 = t497;

    // 0x32: add byte ptr [rax], al
    *(uint8_t*)0x0 = t498;
    *(uint8_t*)0x0 = t498;

    // 0x34: add byte ptr [rax], al
    *(uint8_t*)0x0 = t499;
    *(uint8_t*)0x0 = t499;

    // 0x36: add byte ptr [rax], al
    *(uint8_t*)0x0 = t500;
    *(uint8_t*)0x0 = t500;

    // 0x38: add byte ptr [rax], al
    *(uint8_t*)0x0 = t501;
    *(uint8_t*)0x0 = t501;

    // 0x3a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t502;
    *(uint8_t*)0x0 = t502;

    // 0x3c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t503;
    *(uint8_t*)0x0 = t503;

    // 0x3e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t504;
    *(uint8_t*)0x0 = t504;

    // 0x40: add byte ptr [rax], al
    *(uint8_t*)0x0 = t505;
    *(uint8_t*)0x0 = t505;

    // 0x42: add byte ptr [rax], al
    *(uint8_t*)0x0 = t506;
    *(uint8_t*)0x0 = t506;

    // 0x44: add byte ptr [rax], al
    *(uint8_t*)0x0 = t507;
    *(uint8_t*)0x0 = t507;

    // 0x46: add byte ptr [rax], al
    *(uint8_t*)0x0 = t508;
    *(uint8_t*)0x0 = t508;

    // 0x48: add byte ptr [rax], al
    *(uint8_t*)0x0 = t509;
    *(uint8_t*)0x0 = t509;

    // 0x4a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t510;
    *(uint8_t*)0x0 = t510;

    // 0x4c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t511;
    *(uint8_t*)0x0 = t511;

    // 0x4e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t512;
    *(uint8_t*)0x0 = t512;

    // 0x50: add byte ptr [rax], al
    *(uint8_t*)0x0 = t513;
    *(uint8_t*)0x0 = t513;

    // 0x52: add byte ptr [rax], al
    *(uint8_t*)0x0 = t514;
    *(uint8_t*)0x0 = t514;

    // 0x54: add byte ptr [rax], al
    *(uint8_t*)0x0 = t515;
    *(uint8_t*)0x0 = t515;
```
