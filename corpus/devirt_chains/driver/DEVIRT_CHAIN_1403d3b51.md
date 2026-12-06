# Devirtualized pseudocode — chain driver_1403d3b51

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d3b51` |
| seed | `0x22766d8168a18e57` |
| insns_emulated | `4000` |
| expected_insns | `1537` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x4650545b62922e40` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1425 |
| raw mem_writes | 6309 |
| stmts after lifting | 7734 |
| constant-only writes before fold | 6580 |
| constant-only writes after fold  | 6580 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 5831 |
| CSE duplicate RHS avoided | 14 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x4650545b62921b7e
   rcx = 0x14019317d
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x4650545b62922e42
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4454)
    t2 = (v4471 << 0x32)
    t3 = (v6456 ^ v6452)
    t4 = (v6458 * v6452)
    t5 = (v6469 >> 0x3c)
    t6 = (v6478 >> 0x20)
    t7 = (v6480 >> (zext<64>(extract<7:0>(v6471)) & 0x3f))
    t8 = (v6487 ^ v6465)
    t9 = (v6506 * v6452)
   t10 = (v6519 ^ v6517)
   t11 = (v6521 * v6517)
   t12 = (v6532 >> 0x3c)
   t13 = (v6541 >> 0x20)
   t14 = (v6543 >> (zext<64>(extract<7:0>(v6534)) & 0x3f))
   t15 = (v6550 ^ v6528)
   t16 = (v6557 * v6517)
   t17 = (v6513 ^ v6564)
   t18 = (v6577 ^ v6575)
   t19 = (v6579 * v6575)
   t20 = (v6590 >> 0x3c)
   t21 = (v6599 >> 0x20)
   t22 = (v6601 >> (zext<64>(extract<7:0>(v6592)) & 0x3f))
   t23 = (v6615 ^ v6568)
   t24 = (v6608 ^ v6586)
   t25 = (v6624 * v6575)
   t26 = (v6631 ^ v6564)
   t27 = (v6642 ^ v6635)
   t28 = (v6644 | v6617)
   t29 = (v6660 ^ v6658)
   t30 = (v6664 * v6658)
   t31 = (v6675 >> 0x3c)
   t32 = (v6684 >> 0x20)
   t33 = (v6686 >> (zext<64>(extract<7:0>(v6677)) & 0x3f))
   t34 = (v6693 ^ v6671)
   t35 = (v6700 * v6658)
   t36 = (v6707 ^ v6564)
   t37 = (v6718 ^ v6711)
   t38 = (v6720 | v6651)
   t39 = concat(0x0, ((v6778 == 1) ? 0x1 : 0x0))
   t40 = (v6808 ^ v6806)
   t41 = (v6810 * v6806)
   t42 = (v6821 >> 0x3c)
   t43 = (v6830 >> 0x20)
   t44 = (v6832 >> (zext<64>(extract<7:0>(v6823)) & 0x3f))
   t45 = (v6839 ^ v6817)
   t46 = (v6846 * v6806)
   t47 = (v6853 ^ v6564)
   t48 = (v6880 + v6872)
   t49 = (v7457 ^ v7453)
   t50 = (v7459 * v7453)
   t51 = (v7470 >> 0x3c)
   t52 = (v7479 >> 0x20)
   t53 = (v7481 >> (zext<64>(extract<7:0>(v7472)) & 0x3f))
   t54 = (v7488 ^ v7466)
   t55 = (v7511 * v7453)
   t56 = (v7524 ^ v7522)
   t57 = (v7528 * v7522)
   t58 = (v7539 >> 0x3c)
   t59 = (v7548 >> 0x20)
   t60 = (v7550 >> (zext<64>(extract<7:0>(v7541)) & 0x3f))
   t61 = (v7557 ^ v7535)
   t62 = (v7564 * v7522)
   t63 = (v7571 ^ v7518)
   t64 = (v7582 ^ v7575)
   t65 = (v7593 ^ v7591)
   t66 = (v7595 * v7591)
   t67 = (v7606 >> 0x3c)
   t68 = (v7615 >> 0x20)
   t69 = (v7617 >> (zext<64>(extract<7:0>(v7608)) & 0x3f))
   t70 = (v7624 ^ v7602)
   t71 = (v7631 * v7591)
   t72 = (v7638 ^ v7518)
   t73 = (v7651 ^ v7649)
   t74 = (v7653 * v7649)
   t75 = (v7664 >> 0x3c)
   t76 = (v7673 >> 0x20)
   t77 = (v7675 >> (zext<64>(extract<7:0>(v7666)) & 0x3f))
   t78 = (v7689 ^ v7642)
   t79 = (v7691 | v7584)
   t80 = (v7682 ^ v7660)
   t81 = (v7705 * v7649)
   t82 = (v7712 ^ v7518)
   t83 = (v7725 ^ v7723)
   t84 = (v7727 * v7723)
   t85 = (v7738 >> 0x3c)
   t86 = (v7747 >> 0x20)
   t87 = (v7749 >> (zext<64>(extract<7:0>(v7740)) & 0x3f))
   t88 = (v7763 ^ v7716)
   t89 = (v7756 ^ v7734)
   t90 = (v7772 * v7723)
   t91 = (v7779 ^ v7518)
   t92 = (v7895 + v7887)
   t93 = (v7765 | v7698)
   t94 = concat(0x0, ((v7917 == 1) ? 0x1 : 0x0))
   t95 = (v8195 & v8191)
   t96 = (v8197 + v8197)
   t97 = (v8191 + v8193)
   t98 = (v8212 - v8204)
   t99 = (v8232 & v8230)
  t100 = (v8220 & v8230)
  t101 = (v8222 & v8230)
  t102 = (v8261 >> 0x25)
  t103 = (v8193 >> 0x24)
  t104 = zext<?>(v8277)
  t105 = concat(0x0, (((~(v8294) & ~(v8298)) == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v8302)
  t107 = zext<?>(v8318)
  t108 = zext<?>(v8327)
  t109 = zext<?>(v8336)
  t110 = (v8337 << 0x25)
  t111 = (v8248 + v8364)
  t112 = (v8372 + v8345)
  t113 = (v8420 * v8427)
  t114 = (v8429 - v8352)
  t115 = (v8427 - v8352)
  t116 = (v8500 >> 0x22)
  t117 = (v8517 + v8502)
  t118 = (v8449 + v8360)
  t119 = (v8561 + v8360)
  t120 = (v8561 + v8575)
  t121 = (v8575 + v8449)
  t122 = (v8741 - v8743)
  t123 = (v8826 + v8743)
  t124 = concat(0x6000000004, ((v7917 == 0) ? 0x1 : 0x0))
  t125 = concat(0x6000000004, (((v7917 == 0) ? 0x1 : 0x0) | 0x1))
  t126 = concat(extract<63:8>(v8830), 0x1)
  t127 = concat(0x6000000004, ((((v7917 == 0) ? 0x1 : 0x0) | 0x1) & 0x29))
  t128 = zext<?>(v8883)
  t129 = concat(0x6000000004, ((v6778 == 0) ? 0x1 : 0x0))
  t130 = concat(0x6000000004, (((v6778 == 0) ? 0x1 : 0x0) | 0x1))
  t131 = concat(0xf7dfcfffff37ff, (0x1 & (((v6778 == 0) ? 0x1 : 0x0) | 0x1)))
  t132 = concat(0xf7dfcfffff37ff, ((0x1 & (((v6778 == 0) ? 0x1 : 0x0) | 0x1)) & ((((v7917 == 0) ? 0x1 : 0x0) | 0x1) & 0x29)))
  t133 = zext<?>(v8962)
  t134 = zext<?>(v9001)
  t135 = zext<?>(v9006)
  t136 = zext<?>(v9014)
  t137 = zext<?>(v9019)
  t138 = zext<?>(v9028)
  t139 = zext<?>(v9033)
  t140 = zext<?>(v9041)
  t141 = zext<?>(v9049)
  t142 = (v9057 >> 0x19)
  t143 = zext<?>(v9066)
  t144 = zext<?>(v9069)
  t145 = (v9079 >> 0x19)
  t146 = zext<?>(v9088)
  t147 = zext<?>(v9091)
  t148 = concat(0x0, (((~(v9108) & ~(v9112)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((~(v9125) & ~(v9129)) == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v9133)
  t151 = zext<?>(v9144)
  t152 = zext<?>(v9152)
  t153 = zext<?>(v9161)
  t154 = zext<?>(v9170)
  t155 = (v9162 << 0x19)
  t156 = (v9050 | v9178)
  t157 = (v9192 >> 0x32)
  t158 = (v8999 >> 0x32)
  t159 = zext<?>(v9219)
  t160 = zext<?>(v9222)
  t161 = concat(0x0, (((~(v9239) & ~(v9243)) == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v9264)
  t163 = concat(0x0, ((v9285 == 1) ? 0x1 : 0x0))
  t164 = zext<?>(v9289)
  t165 = zext<?>(v9297)
  t166 = concat(0x0, (((~(v9314) & ~(v9318)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v9374)
  t168 = zext<?>(v9383)
  t169 = concat(0x0, ((v9404 == 1) ? 0x1 : 0x0))
  t170 = zext<?>(v9408)
  t171 = zext<?>(v9416)
  t172 = zext<?>(v9424)
  t173 = zext<?>(v9435)
  t174 = zext<?>(v9444)
  t175 = zext<?>(v9453)
  t176 = (v9185 & v9462)
  t177 = (v9454 << 0x32)
  t178 = (v9464 | v9471)
  t179 = (v9485 - v9478)
  t180 = (v9497 + v9478)
  t181 = (v9655 - v9653)
  t182 = (v9478 - v9669)
  t183 = -(v9738)
  t184 = (v9806 + v9618)
  t185 = (v9885 + v9806)
  t186 = (v9907 + v9806)
  t187 = (v9935 + v9927)
  t188 = (v10008 + v10000)
  t189 = (v10088 + v10080)
  t190 = (v10123 - v10125)
  t191 = (v10135 + v10125)
  t192 = (v10295 - v10302)
  t193 = (v10312 + v10304)
  t194 = (v10334 - v10326)
  t195 = (v10359 - v10326)
  t196 = (v10567 + v7783)
  t197 = extract<63:56>(v2048)
  t198 = extract<55:48>(v2048)
  t199 = extract<47:40>(v2048)
  t200 = extract<39:32>(v2048)
  t201 = extract<31:24>(v2048)
  t202 = extract<23:16>(v2048)
  t203 = extract<15:8>(v2048)
  t204 = extract<63:56>(v2050)
  t205 = extract<55:48>(v2050)
  t206 = extract<47:40>(v2050)
  t207 = extract<39:32>(v2050)
  t208 = extract<31:24>(v2050)
  t209 = extract<23:16>(v2050)
  t210 = extract<15:8>(v2050)
  t211 = extract<63:56>(v2054)
  t212 = extract<55:48>(v2054)
  t213 = extract<47:40>(v2054)
  t214 = extract<39:32>(v2054)
  t215 = extract<31:24>(v2054)
  t216 = extract<23:16>(v2054)
  t217 = extract<15:8>(v2054)
  t218 = extract<63:56>(v2058)
  t219 = extract<55:48>(v2058)
  t220 = extract<47:40>(v2058)
  t221 = extract<39:32>(v2058)
  t222 = extract<31:24>(v2058)
  t223 = extract<23:16>(v2058)
  t224 = extract<15:8>(v2058)
  t225 = extract<63:56>(v2056)
  t226 = extract<55:48>(v2056)
  t227 = extract<47:40>(v2056)
  t228 = extract<39:32>(v2056)
  t229 = extract<31:24>(v2056)
  t230 = extract<23:16>(v2056)
  t231 = extract<15:8>(v2056)
  t232 = extract<63:56>(v2051)
  t233 = extract<55:48>(v2051)
  t234 = extract<47:40>(v2051)
  t235 = extract<39:32>(v2051)
  t236 = extract<31:24>(v2051)
  t237 = extract<23:16>(v2051)
  t238 = extract<15:8>(v2051)
  t239 = extract<63:56>(v2053)
  t240 = extract<55:48>(v2053)
  t241 = extract<47:40>(v2053)
  t242 = extract<39:32>(v2053)
  t243 = extract<31:24>(v2053)
  t244 = extract<23:16>(v2053)
  t245 = extract<15:8>(v2053)
  t246 = extract<63:56>(v2055)
  t247 = extract<55:48>(v2055)
  t248 = extract<47:40>(v2055)
  t249 = extract<39:32>(v2055)
  t250 = extract<31:24>(v2055)
  t251 = extract<23:16>(v2055)
  t252 = extract<15:8>(v2055)
  t253 = extract<63:56>(v2057)
  t254 = extract<55:48>(v2057)
  t255 = extract<47:40>(v2057)
  t256 = extract<39:32>(v2057)
  t257 = extract<31:24>(v2057)
  t258 = extract<23:16>(v2057)
  t259 = extract<15:8>(v2057)
  t260 = extract<63:56>(v2403)
  t261 = extract<55:48>(v2403)
  t262 = extract<47:40>(v2403)
  t263 = extract<39:32>(v2403)
  t264 = extract<31:24>(v2403)
  t265 = extract<23:16>(v2403)
  t266 = extract<15:8>(v2403)
  t267 = extract<63:56>(v2059)
  t268 = extract<55:48>(v2059)
  t269 = extract<47:40>(v2059)
  t270 = extract<39:32>(v2059)
  t271 = extract<31:24>(v2059)
  t272 = extract<23:16>(v2059)
  t273 = extract<15:8>(v2059)
  t274 = extract<63:56>(v2049)
  t275 = extract<55:48>(v2049)
  t276 = extract<47:40>(v2049)
  t277 = extract<39:32>(v2049)
  t278 = extract<31:24>(v2049)
  t279 = extract<23:16>(v2049)
  t280 = extract<15:8>(v2049)
  t281 = extract<63:56>(v3573)
  t282 = extract<55:48>(v3573)
  t283 = extract<47:40>(v3573)
  t284 = extract<39:32>(v3573)
  t285 = extract<31:24>(v3573)
  t286 = extract<23:16>(v3573)
  t287 = extract<15:8>(v3573)
  t288 = extract<63:56>(v3586)
  t289 = extract<55:48>(v3586)
  t290 = extract<47:40>(v3586)
  t291 = extract<39:32>(v3586)
  t292 = extract<31:24>(v3586)
  t293 = extract<23:16>(v3586)
  t294 = extract<15:8>(v3586)
  t295 = extract<63:56>(v3612)
  t296 = extract<55:48>(v3612)
  t297 = extract<47:40>(v3612)
  t298 = extract<39:32>(v3612)
  t299 = extract<31:24>(v3612)
  t300 = extract<23:16>(v3612)
  t301 = extract<15:8>(v3612)
  t302 = extract<63:56>(v3625)
  t303 = extract<55:48>(v3625)
  t304 = extract<47:40>(v3625)
  t305 = extract<39:32>(v3625)
  t306 = extract<31:24>(v3625)
  t307 = extract<23:16>(v3625)
  t308 = extract<15:8>(v3625)
  t309 = extract<63:56>(v3651)
  t310 = extract<55:48>(v3651)
  t311 = extract<47:40>(v3651)
  t312 = extract<39:32>(v3651)
  t313 = extract<31:24>(v3651)
  t314 = extract<23:16>(v3651)
  t315 = extract<15:8>(v3651)
  t316 = extract<63:56>(v3664)
  t317 = extract<55:48>(v3664)
  t318 = extract<47:40>(v3664)
  t319 = extract<39:32>(v3664)
  t320 = extract<31:24>(v3664)
  t321 = extract<23:16>(v3664)
  t322 = extract<15:8>(v3664)
  t323 = extract<63:56>(v3677)
  t324 = extract<55:48>(v3677)
  t325 = extract<47:40>(v3677)
  t326 = extract<39:32>(v3677)
  t327 = extract<31:24>(v3677)
  t328 = extract<23:16>(v3677)
  t329 = extract<15:8>(v3677)
  t330 = extract<63:56>(v3690)
  t331 = extract<55:48>(v3690)
  t332 = extract<47:40>(v3690)
  t333 = extract<39:32>(v3690)
  t334 = extract<31:24>(v3690)
  t335 = extract<23:16>(v3690)
  t336 = extract<15:8>(v3690)
  t337 = extract<63:56>(v3703)
  t338 = extract<55:48>(v3703)
  t339 = extract<47:40>(v3703)
  t340 = extract<39:32>(v3703)
  t341 = extract<31:24>(v3703)
  t342 = extract<23:16>(v3703)
  t343 = extract<15:8>(v3703)
  t344 = extract<63:56>(v3716)
  t345 = extract<55:48>(v3716)
  t346 = extract<47:40>(v3716)
  t347 = extract<39:32>(v3716)
  t348 = extract<31:24>(v3716)
  t349 = extract<23:16>(v3716)
  t350 = extract<15:8>(v3716)
  t351 = extract<63:56>(v3755)
  t352 = extract<55:48>(v3755)
  t353 = extract<47:40>(v3755)
  t354 = extract<39:32>(v3755)
  t355 = extract<31:24>(v3755)
  t356 = extract<23:16>(v3755)
  t357 = extract<15:8>(v3755)
  t358 = (extract<31:0>(v4452) << 0xa)
  t359 = extract<63:56>(v4497)
  t360 = extract<55:48>(v4497)
  t361 = extract<47:40>(v4497)
  t362 = extract<39:32>(v4497)
  t363 = extract<31:24>(v4497)
  t364 = extract<23:16>(v4497)
  t365 = extract<15:8>(v4497)
  t366 = extract<63:56>(v4586)
  t367 = extract<55:48>(v4586)
  t368 = extract<47:40>(v4586)
  t369 = extract<39:32>(v4586)
  t370 = extract<31:24>(v4586)
  t371 = extract<23:16>(v4586)
  t372 = extract<15:8>(v4586)
  t373 = extract<63:56>(v4504)
  t374 = extract<55:48>(v4504)
  t375 = extract<47:40>(v4504)
  t376 = extract<39:32>(v4504)
  t377 = extract<31:24>(v4504)
  t378 = extract<23:16>(v4504)
  t379 = extract<15:8>(v4504)
  t380 = extract<63:56>(v4677)
  t381 = extract<55:48>(v4677)
  t382 = extract<47:40>(v4677)
  t383 = extract<39:32>(v4677)
  t384 = extract<31:24>(v4677)
  t385 = extract<23:16>(v4677)
  t386 = extract<15:8>(v4677)
  t387 = extract<63:56>(v5360)
  t388 = extract<55:48>(v5360)
  t389 = extract<47:40>(v5360)
  t390 = extract<39:32>(v5360)
  t391 = extract<31:24>(v5360)
  t392 = extract<23:16>(v5360)
  t393 = extract<15:8>(v5360)
  t394 = extract<63:56>(v5373)
  t395 = extract<55:48>(v5373)
  t396 = extract<47:40>(v5373)
  t397 = extract<39:32>(v5373)
  t398 = extract<31:24>(v5373)
  t399 = extract<23:16>(v5373)
  t400 = extract<15:8>(v5373)
  t401 = ((v6778 == 0) ? 0x1 : 0x0)
  t402 = extract<63:56>(v7783)
  t403 = extract<55:48>(v7783)
  t404 = extract<47:40>(v7783)
  t405 = extract<39:32>(v7783)
  t406 = extract<31:24>(v7783)
  t407 = extract<23:16>(v7783)
  t408 = extract<15:8>(v7783)
  t409 = ((v7917 == 0) ? 0x1 : 0x0)
  t410 = (extract<31:0>(v8270) & 0x5e076e6)
  t411 = (v8248 - v8241)
  t412 = (extract<31:0>(v8300) | v8277)
  t413 = (v8241 - v8234)
  t414 = (extract<31:0>(v8263) + zext<?>(v8312))
  t415 = (v8318 - v8302)
  t416 = (v8327 + 0x6f03b73)
  t417 = extract<63:56>(v8830)
  t418 = extract<55:48>(v8830)
  t419 = extract<47:40>(v8830)
  t420 = extract<39:32>(v8830)
  t421 = extract<31:24>(v8830)
  t422 = extract<23:16>(v8830)
  t423 = extract<15:8>(v8830)
  t424 = extract<31:0>(v8876)
  t425 = ((0x1 & (((v6778 == 0) ? 0x1 : 0x0) | 0x1)) & ((((v7917 == 0) ? 0x1 : 0x0) | 0x1) & 0x29))
  t426 = zext<?>(v8961)
  t427 = extract<31:0>(v8999)
  t428 = (v9001 | extract<31:0>(v9004))
  t429 = extract<31:0>((v8999 + v9004))
  t430 = (v9014 - v9006)
  t431 = (v9028 & 0x1ffffff)
  t432 = (v9014 & 0x1ffffff)
  t433 = (v9019 & 0x1ffffff)
  t434 = extract<31:0>(v9059)
  t435 = (v9066 & 0x1ffffff)
  t436 = extract<31:0>((v9059 + v9081))
  t437 = (extract<31:0>(v9059) | extract<31:0>(v9081))
  t438 = (v9033 - v9041)
  t439 = (v9049 - v9041)
  t440 = (v9088 + extract<31:0>(v9114))
  t441 = (v9133 & 0x1ffffff)
  t442 = (v9133 - v9091)
  t443 = (v9152 - extract<31:0>(v9131))
  t444 = (0x1ffffff & v9161)
  t445 = extract<63:56>(v9201)
  t446 = extract<55:48>(v9201)
  t447 = extract<47:40>(v9201)
  t448 = extract<39:32>(v9201)
  t449 = extract<31:24>(v9201)
  t450 = extract<23:16>(v9201)
  t451 = extract<15:8>(v9201)
  t452 = extract<31:0>(v9201)
  t453 = (v9219 | extract<31:0>(v9194))
  t454 = (v9069 - v9144)
  t455 = (extract<31:0>(v9081) + extract<31:0>(v9114))
  t456 = (v9264 & 0x1ffffff)
  t457 = (extract<31:0>(v9287) & extract<31:0>(v9114))
  t458 = (v9289 | extract<31:0>(v9245))
  t459 = (v9170 - v9144)
  t460 = extract<63:56>(v9348)
  t461 = extract<55:48>(v9348)
  t462 = extract<47:40>(v9348)
  t463 = extract<39:32>(v9348)
  t464 = extract<31:24>(v9348)
  t465 = extract<23:16>(v9348)
  t466 = extract<15:8>(v9348)
  t467 = (v9091 + extract<31:0>(v9131))
  t468 = -(v9374)
  t469 = (v9383 & 0x1ffffff)
  t470 = (extract<31:0>(v9406) & extract<31:0>(v9131))
  t471 = (v9408 | extract<31:0>(v9372))
  t472 = (v9416 + v9222)
  t473 = (extract<31:0>(v9433) + extract<31:0>(v9194))
  t474 = (v9435 + v9297)
  t475 = (v9444 - v9424)
  t476 = extract<63:56>(v9501)
  t477 = extract<55:48>(v9501)
  t478 = extract<47:40>(v9501)
  t479 = extract<39:32>(v9501)
  t480 = extract<31:24>(v9501)
  t481 = extract<23:16>(v9501)
  t482 = extract<15:8>(v9501)
  t483 = extract<63:56>(v9634)
  t484 = extract<55:48>(v9634)
  t485 = extract<47:40>(v9634)
  t486 = extract<39:32>(v9634)
  t487 = extract<31:24>(v9634)
  t488 = extract<23:16>(v9634)
  t489 = extract<15:8>(v9634)
  t490 = extract<63:56>(v9717)
  t491 = extract<55:48>(v9717)
  t492 = extract<47:40>(v9717)
  t493 = extract<39:32>(v9717)
  t494 = extract<31:24>(v9717)
  t495 = extract<23:16>(v9717)
  t496 = extract<15:8>(v9717)
  t497 = extract<63:56>(v10104)
  t498 = extract<55:48>(v10104)
  t499 = extract<47:40>(v10104)
  t500 = extract<39:32>(v10104)
  t501 = extract<31:24>(v10104)
  t502 = extract<23:16>(v10104)
  t503 = extract<15:8>(v10104)
  t504 = extract<63:56>(v10139)
  t505 = extract<55:48>(v10139)
  t506 = extract<47:40>(v10139)
  t507 = extract<39:32>(v10139)
  t508 = extract<31:24>(v10139)
  t509 = extract<23:16>(v10139)
  t510 = extract<15:8>(v10139)
  t511 = extract<63:56>(v10417)
  t512 = extract<55:48>(v10417)
  t513 = extract<47:40>(v10417)
  t514 = extract<39:32>(v10417)
  t515 = extract<31:24>(v10417)
  t516 = extract<23:16>(v10417)
  t517 = extract<15:8>(v10417)
  t518 = extract<63:56>(v10575)
  t519 = extract<55:48>(v10575)
  t520 = extract<47:40>(v10575)
  t521 = extract<39:32>(v10575)
  t522 = extract<31:24>(v10575)
  t523 = extract<23:16>(v10575)
  t524 = extract<15:8>(v10575)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14003c20d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14293eab1: mov rbp, rsp
    rbp = v2783;

    // 0x14293eabb: mov rcx, qword ptr [r12 + 0x1a0]
    rcx = v2744;

    // 0x14293eb22: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14293eb56: mov rcx, rax
    rcx = v2950;

    // 0x14293eb59: mov rsi, rax
    rsi = v2950;

    // 0x14293eb7a: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x14293eb8c: mov r10, r14
    r10 = v3004;

    // 0x14293eb8f: xor r10, r9
    r10 = v3006;

    // 0x14293eb96: mov rcx, r10
    rcx = v3017;

    // 0x14293eb9d: mov rdi, r10
    rdi = v3017;

    // 0x14293ebb1: mov rbx, r14
    rbx = v3004;

    // 0x14293ebb4: xor rbx, r11
    rbx = v3046;

    // 0x14293ebbb: mov rcx, rbx
    rcx = v3057;

    // 0x14293ebc2: mov rax, rbx
    rax = v3057;

    // 0x14293ebdd: mov r11, rax
    r11 = v3104;

    // 0x14293ebfd: mov r9, r14
    r9 = v3004;

    // 0x14293ec00: xor r9, rdi
    r9 = v3133;

    // 0x14293ec07: mov rcx, r9
    rcx = v3144;

    // 0x14293ec0e: mov r10, r9
    r10 = v3144;

    // 0x14293ec43: mov r9, r14
    r9 = v3004;

    // 0x14293ec46: xor r9, rdi
    r9 = v3218;

    // 0x14293ec4d: mov rcx, r9
    rcx = v3229;

    // 0x14293ec54: mov r10, r9
    r10 = v3229;

    // 0x14293ec8d: mov r9, r15
    r9 = v2909;

    // 0x14293eca8: imul r8, rax
    r8 = v2996;

    // 0x14293ecac: mov r15, rax
    r15 = v3345;

    // 0x14293ecbf: mov rbx, r14
    rbx = v3004;

    // 0x14293ecd3: mov rdx, r14
    rdx = v3004;

    // 0x14293ecf2: or r9, r8
    r9 = v3405;

    // 0x14293ecf8: mov r8, r14
    r8 = v3004;

    // 0x14293ed1f: or r9, r11
    r9 = v3516;

    // 0x14293ed22: mov r11, rsi
    r11 = v2954;

    // 0x14293ed2b: imul r11, r15
    r11 = v3532;

    // 0x14293ed32: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14293ed3d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14293ed46: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14293ed5e: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x14293ed67: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x14293ed73: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14293ed82: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14293ed91: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x14293eda0: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x14293edaf: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x14293edbe: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x14293edcd: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14293edf7: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14293ee06: mov rax, qword ptr [r12 + 0x198]
    rax = v2729;

    // 0x14293ee89: mov r15, r14
    r15 = v3918;

    // 0x14293ee90: or r11, r15
    r11 = v3894;

    // 0x14293eeb8: or r11, r15
    r11 = v3976;

    // 0x14293eebb: mov r10, rsi
    r10 = v2954;

    // 0x14293eec4: mov rax, qword ptr [rbp - 0x28]
    rax = v3345;

    // 0x14293eec8: imul r10, rax
    r10 = v3992;

    // 0x14293eecf: mov rcx, rbx
    rcx = v3383;

    // 0x14293eed2: mov r11, rbx
    r11 = v3383;

    // 0x14293eed8: mov r14, rsi
    r14 = v2954;

    // 0x14293eedb: sub r14, rbx
    r14 = v4034;

    // 0x14293eede: imul r14, rax
    r14 = v4036;

    // 0x14293eee2: mov rbx, rax
    rbx = v4008;

    // 0x14293ef1e: mov r12, r15
    r12 = v4132;

    // 0x14293ef25: or r11, r12
    r11 = v4108;

    // 0x14293ef43: or r11, r12
    r11 = v4199;

    // 0x14293ef46: mov r14, rsi
    r14 = v2954;

    // 0x14293ef49: mov r9, rsi
    r9 = v2954;

    // 0x14293ef52: imul r14, rbx
    r14 = v4217;

    // 0x14293ef63: mov rax, qword ptr [rbp - 0x10]
    rax = v2805;

    // 0x14293ef94: mov rsi, rcx
    rsi = v4022;

    // 0x14293efb2: mov rax, rcx
    rax = v4339;

    // 0x14293efb9: or r12, rax
    r12 = v4315;

    // 0x14293efde: or r12, rax
    r12 = v4397;

    // 0x14293efe1: mov r11, r9
    r11 = v4215;

    // 0x14293efea: imul r11, rbx
    r11 = v4413;

    // 0x14293eff1: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3781;

    // 0x14293eff8: mov rax, r9
    rax = v4441;

    // 0x14293efff: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3703;

    // 0x14293f006: shl ecx, 0xa
    rcx = t1;

    // 0x14293f009: lea r12d, [rax + rcx]
    r12 = t1;

    // 0x14293f00f: sub r12d, ecx
    r12 = t1;

    // 0x14293f012: shl r12, 0x32
    r12 = t2;

    // 0x14293f016: mov rax, r9
    rax = v4441;

    // 0x14293f026: or rax, r12
    rax = v4479;

    // 0x14293f029: mov r9, rax
    r9 = v4497;

    // 0x14293f054: or r12, rdx
    r12 = v4525;

    // 0x14293f05c: mov rax, qword ptr [rbp - 0x18]
    rax = v3612;

    // 0x14293f078: or r12, rax
    r12 = v4627;

    // 0x14293f082: mov rax, rsi
    rax = v4641;

    // 0x14293f08b: imul rax, rbx
    rax = v4645;

    // 0x14293f096: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3716;

    // 0x14293f0a8: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x14293f0af: mov rdx, qword ptr [rbp - 0x88]
    rdx = v3638;

    // 0x14293f0b9: mov rcx, rsi
    rcx = v4703;

    // 0x14293f0cc: mov rcx, rdx
    rcx = v4701;

    // 0x14293f0e2: imul r8, rbx
    r8 = v4723;

    // 0x14293f116: imul r9, rbx
    r9 = v4790;

    // 0x14293f12a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2956;

    // 0x14293f13e: mov r10, qword ptr [rbp - 0x80]
    r10 = v4022;

    // 0x14293f190: mov rcx, r10
    rcx = v4857;

    // 0x14293f1ae: mov rsi, r14
    rsi = v5024;

    // 0x14293f1b1: xor rsi, r12
    rsi = v5026;

    // 0x14293f1b8: mov rcx, rsi
    rcx = v5037;

    // 0x14293f1bf: mov r15, rsi
    r15 = v5037;

    // 0x14293f1d6: mov r13, r14
    r13 = v5024;

    // 0x14293f1d9: xor r13, rsi
    r13 = v5073;

    // 0x14293f1e0: mov rcx, r13
    rcx = v5084;

    // 0x14293f1e7: mov r11, r13
    r11 = v5084;

    // 0x14293f209: mov r12, r14
    r12 = v5024;

    // 0x14293f20c: xor r12, rsi
    r12 = v5135;

    // 0x14293f213: mov rcx, r12
    rcx = v5146;

    // 0x14293f21a: mov r13, r12
    r13 = v5146;

    // 0x14293f255: xor r14, r15
    r14 = v5218;

    // 0x14293f25c: mov rcx, r14
    rcx = v5227;

    // 0x14293f263: mov r12, r14
    r12 = v5227;

    // 0x14293f28b: mov r11, qword ptr [rbp - 0x58]
    r11 = v4916;

    // 0x14293f2b2: imul r9, rax
    r9 = v4849;

    // 0x14293f2b9: mov rdx, qword ptr [rdx + rdi]
    rdx = v4677;

    // 0x14293f2c1: mov rdx, qword ptr [r8 + rdi]
    rdx = v4677;

    // 0x14293f2cc: mov r15, qword ptr [rbp - 0x30]
    r15 = v2896;

    // 0x14293f2d4: lea rsi, [r11 + rcx]
    rsi = v5292;

    // 0x14293f2db: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2909;

    // 0x14293f2fc: mov r13, qword ptr [rbp - 0x10]
    r13 = v2805;

    // 0x14293f303: mov rax, qword ptr [rbp - 0x38]
    rax = v2956;

    // 0x14293f31a: imul r8, qword ptr [rbp - 0x28]
    r8 = v5445;

    // 0x14293f327: sub rdi, rdx
    rdi = v5465;

    // 0x14293f337: mov rdi, r11
    rdi = v5292;

    // 0x14293f33d: add rdi, rcx
    rdi = v5497;

    // 0x14293f340: add rdi, rdx
    rdi = v5505;

    // 0x14293f343: mov rax, qword ptr [rbp - 0x78]
    rax = v2939;

    // 0x14293f34b: add rdi, rsi
    rdi = v5513;

    // 0x14293f352: mov r12, qword ptr [rbp - 0x80]
    r12 = v4022;

    // 0x14293f356: mov rcx, r12
    rcx = v5546;

    // 0x14293f386: add rcx, rdx
    rcx = v5559;

    // 0x14293f3ae: mov r9, rcx
    r9 = v5578;

    // 0x14293f3b5: mov r8, rcx
    r8 = v5578;

    // 0x14293f3f7: mov r11, rcx
    r11 = v5578;

    // 0x14293f46a: mov rbx, r13
    rbx = v5424;

    // 0x14293f47d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3638;

    // 0x14293f4a1: mov r11, r15
    r11 = v5386;

    // 0x14293f4a8: sub rsi, rdx
    rsi = v5983;

    // 0x14293f4bc: add rdi, r8
    rdi = v5917;

    // 0x14293f4bf: add rdi, rdx
    rdi = v6019;

    // 0x14293f4d3: mov rdi, r12
    rdi = v5546;

    // 0x14293f4d6: xor rdi, rsi
    rdi = v6046;

    // 0x14293f4dd: mov rcx, rdi
    rcx = v6057;

    // 0x14293f4e4: mov rdx, rdi
    rdx = v6057;

    // 0x14293f4fb: mov r8, r12
    r8 = v5546;

    // 0x14293f4fe: xor r8, rdi
    r8 = v6093;

    // 0x14293f505: mov rcx, r8
    rcx = v6104;

    // 0x14293f50c: mov r9, r8
    r9 = v6104;

    // 0x14293f521: mov r10, r9
    r10 = v6144;

    // 0x14293f52e: mov rdi, r12
    rdi = v5546;

    // 0x14293f531: xor rdi, rsi
    rdi = v6150;

    // 0x14293f538: mov rcx, rdi
    rcx = v6161;

    // 0x14293f53f: mov r9, rdi
    r9 = v6161;

    // 0x14293f56a: mov rdi, r12
    rdi = v5546;

    // 0x14293f56d: xor rdi, rsi
    rdi = v6217;

    // 0x14293f574: mov rcx, rdi
    rcx = v6228;

    // 0x14293f57b: mov r9, rdi
    r9 = v6228;

    // 0x14293f5c6: xor r12, r8
    r12 = v6328;

    // 0x14293f5cd: mov rcx, r12
    rcx = v6337;

    // 0x14293f5d4: mov r10, r12
    r10 = v6337;

    // 0x14293f60c: mov rax, rcx
    rax = v6422;

    // 0x14293f620: sub r14, rsi
    r14 = v6442;

    // 0x14293f62d: mov r10, qword ptr [rbp - 0x18]
    r10 = v3612;

    // 0x14293f631: mov r8, r10
    r8 = v6454;

    // 0x14293f634: xor r8, rdx
    r8 = t3;

    // 0x14293f637: imul r8, rdx
    r8 = t4;

    // 0x14293f63b: mov rcx, r8
    rcx = v6465;

    // 0x14293f63e: shr rcx, 0x3c
    rcx = t5;

    // 0x14293f642: mov rdi, r8
    rdi = v6465;

    // 0x14293f645: shr rdi, 0x20
    rdi = t6;

    // 0x14293f649: shr rdi, cl
    rdi = t7;

    // 0x14293f650: add r14, rsi
    r14 = v6416;

    // 0x14293f653: xor rdi, r8
    rdi = t8;

    // 0x14293f656: imul rdi, rdx
    rdi = t9;

    // 0x14293f664: mov r8, r10
    r8 = v6454;

    // 0x14293f667: xor r8, rsi
    r8 = t10;

    // 0x14293f66a: imul r8, rsi
    r8 = t11;

    // 0x14293f66e: mov rcx, r8
    rcx = v6528;

    // 0x14293f671: shr rcx, 0x3c
    rcx = t12;

    // 0x14293f675: mov rdx, r8
    rdx = v6528;

    // 0x14293f678: shr rdx, 0x20
    rdx = t13;

    // 0x14293f67c: shr rdx, cl
    rdx = t14;

    // 0x14293f67f: xor rdx, r8
    rdx = t15;

    // 0x14293f682: imul rdx, rsi
    rdx = t16;

    // 0x14293f686: xor rdi, rdx
    rdi = t17;

    // 0x14293f693: mov r8, r10
    r8 = v6454;

    // 0x14293f696: xor r8, rsi
    r8 = t18;

    // 0x14293f699: imul r8, rsi
    r8 = t19;

    // 0x14293f69d: mov rcx, r8
    rcx = v6586;

    // 0x14293f6a0: shr rcx, 0x3c
    rcx = t20;

    // 0x14293f6a4: mov r9, r8
    r9 = v6586;

    // 0x14293f6a7: shr r9, 0x20
    r9 = t21;

    // 0x14293f6ab: shr r9, cl
    r9 = t22;

    // 0x14293f6b8: xor rcx, rdi
    rcx = t23;

    // 0x14293f6bb: xor r9, r8
    r9 = t24;

    // 0x14293f6be: imul r9, rsi
    r9 = t25;

    // 0x14293f6c2: xor r9, rdx
    r9 = t26;

    // 0x14293f6cf: xor rsi, r9
    rsi = t27;

    // 0x14293f6d2: or rsi, rcx
    rsi = t28;

    // 0x14293f6df: mov r8, r10
    r8 = v6454;

    // 0x14293f6e2: mov rbx, r10
    rbx = v6454;

    // 0x14293f6e5: xor r8, rdi
    r8 = t29;

    // 0x14293f6e8: imul r8, rdi
    r8 = t30;

    // 0x14293f6ec: mov rcx, r8
    rcx = v6671;

    // 0x14293f6ef: shr rcx, 0x3c
    rcx = t31;

    // 0x14293f6f3: mov r9, r8
    r9 = v6671;

    // 0x14293f6f6: shr r9, 0x20
    r9 = t32;

    // 0x14293f6fa: shr r9, cl
    r9 = t33;

    // 0x14293f6fd: xor r9, r8
    r9 = t34;

    // 0x14293f700: imul r9, rdi
    r9 = t35;

    // 0x14293f704: xor r9, rdx
    r9 = t36;

    // 0x14293f711: xor rcx, r9
    rcx = t37;

    // 0x14293f714: mov rdi, r15
    rdi = v5386;

    // 0x14293f717: mov rax, qword ptr [rbp - 0x40]
    rax = v5335;

    // 0x14293f72f: sub r10, r14
    r10 = v6751;

    // 0x14293f73d: or rcx, rsi
    rcx = t38;

    // 0x14293f746: sete r15b
    r15 = t39;

    // 0x14293f75f: mov rsi, rbx
    rsi = v6662;

    // 0x14293f762: xor rsi, rax
    rsi = t40;

    // 0x14293f765: imul rsi, rax
    rsi = t41;

    // 0x14293f769: mov rcx, rsi
    rcx = v6817;

    // 0x14293f76c: shr rcx, 0x3c
    rcx = t42;

    // 0x14293f770: mov rdi, rsi
    rdi = v6817;

    // 0x14293f773: shr rdi, 0x20
    rdi = t43;

    // 0x14293f777: shr rdi, cl
    rdi = t44;

    // 0x14293f77a: xor rdi, rsi
    rdi = t45;

    // 0x14293f77d: imul rdi, rax
    rdi = t46;

    // 0x14293f781: xor rdi, rdx
    rdi = t47;

    // 0x14293f784: sub rdi, r14
    rdi = v6857;

    // 0x14293f787: sub rdi, r10
    rdi = v6864;

    // 0x14293f794: add rbx, rdi
    rbx = t48;

    // 0x14293f7a1: mov r11, qword ptr [rbp - 0xa8]
    r11 = v2909;

    // 0x14293f7a8: mov rsi, r11
    rsi = v6892;

    // 0x14293f7b2: mov rcx, rsi
    rcx = v6903;

    // 0x14293f7b9: mov rdx, rsi
    rdx = v6903;

    // 0x14293f7d0: mov r9, r11
    r9 = v6892;

    // 0x14293f7da: mov rcx, r9
    rcx = v6950;

    // 0x14293f7e1: mov rsi, r9
    rsi = v6950;

    // 0x14293f803: mov rdi, r11
    rdi = v6892;

    // 0x14293f80d: mov rcx, rdi
    rcx = v7012;

    // 0x14293f814: mov r9, rdi
    r9 = v7012;

    // 0x14293f82b: mov r12, rcx
    r12 = v7043;

    // 0x14293f84c: mov r9, rax
    r9 = v7083;

    // 0x14293f860: mov rsi, r11
    rsi = v6892;

    // 0x14293f86a: mov rcx, rsi
    rcx = v7114;

    // 0x14293f871: mov rdi, rsi
    rdi = v7114;

    // 0x14293f892: mov rsi, rax
    rsi = v7163;

    // 0x14293f8a0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2805;

    // 0x14293f8ab: mov rdi, qword ptr [rbp - 0x20]
    rdi = v2866;

    // 0x14293f8b3: mov r15, r10
    r15 = v6769;

    // 0x14293f8ba: mov r10, rbx
    r10 = v7183;

    // 0x14293f8c8: add r8, r14
    r8 = v6498;

    // 0x14293f8d5: sub r13, r8
    r13 = v7249;

    // 0x14293f8e6: mov rax, r9
    rax = v7090;

    // 0x14293f8f4: mov rbx, rcx
    rbx = v7299;

    // 0x14293f901: mov r9, r11
    r9 = v6892;

    // 0x14293f90b: mov rcx, r9
    rcx = v7314;

    // 0x14293f912: mov r11, r9
    r11 = v7314;

    // 0x14293f92c: sub r11, r14
    r11 = v7372;

    // 0x14293f92f: sub r11, r15
    r11 = v7379;

    // 0x14293f932: mov r14, r15
    r14 = v7213;

    // 0x14293f935: sub r11, r10
    r11 = v7387;

    // 0x14293f938: mov rsi, r13
    rsi = v7272;

    // 0x14293f942: sub r11, r13
    r11 = v7397;

    // 0x14293f956: mov rdx, rax
    rdx = v7436;

    // 0x14293f96a: mov r13, qword ptr [rbp - 0x18]
    r13 = v3612;

    // 0x14293f96e: mov r11, r13
    r11 = v7455;

    // 0x14293f971: xor r11, rax
    r11 = t49;

    // 0x14293f974: imul r11, rax
    r11 = t50;

    // 0x14293f978: mov rcx, r11
    rcx = v7466;

    // 0x14293f97b: shr rcx, 0x3c
    rcx = t51;

    // 0x14293f97f: mov r9, r11
    r9 = v7466;

    // 0x14293f982: shr r9, 0x20
    r9 = t52;

    // 0x14293f986: shr r9, cl
    r9 = t53;

    // 0x14293f989: add r8, rsi
    r8 = v7405;

    // 0x14293f98c: add r8, rdx
    r8 = v7440;

    // 0x14293f98f: xor r9, r11
    r9 = t54;

    // 0x14293f992: imul r9, rax
    r9 = t55;

    // 0x14293f9a0: mov r11, r13
    r11 = v7455;

    // 0x14293f9a3: mov rsi, r13
    rsi = v7455;

    // 0x14293f9a6: xor r11, rax
    r11 = t56;

    // 0x14293f9a9: imul r11, rax
    r11 = t57;

    // 0x14293f9ad: mov rcx, r11
    rcx = v7535;

    // 0x14293f9b0: shr rcx, 0x3c
    rcx = t58;

    // 0x14293f9b4: mov rbx, r11
    rbx = v7535;

    // 0x14293f9b7: shr rbx, 0x20
    rbx = t59;

    // 0x14293f9bb: shr rbx, cl
    rbx = t60;

    // 0x14293f9be: xor rbx, r11
    rbx = t61;

    // 0x14293f9c1: imul rbx, rax
    rbx = t62;

    // 0x14293f9c5: xor rbx, r9
    rbx = t63;

    // 0x14293f9d2: xor rdx, rbx
    rdx = t64;

    // 0x14293f9df: mov rbx, r13
    rbx = v7455;

    // 0x14293f9e2: xor rbx, r11
    rbx = t65;

    // 0x14293f9e5: imul rbx, r11
    rbx = t66;

    // 0x14293f9e9: mov rcx, rbx
    rcx = v7602;

    // 0x14293f9ec: shr rcx, 0x3c
    rcx = t67;

    // 0x14293f9f0: mov r12, rbx
    r12 = v7602;

    // 0x14293f9f3: shr r12, 0x20
    r12 = t68;

    // 0x14293f9f7: shr r12, cl
    r12 = t69;

    // 0x14293f9fa: xor r12, rbx
    r12 = t70;

    // 0x14293f9fd: imul r12, r11
    r12 = t71;

    // 0x14293fa01: xor r12, r9
    r12 = t72;

    // 0x14293fa0e: mov rax, rsi
    rax = v7526;

    // 0x14293fa11: xor rax, r13
    rax = t73;

    // 0x14293fa14: imul rax, r13
    rax = t74;

    // 0x14293fa18: mov rcx, rax
    rcx = v7660;

    // 0x14293fa1b: shr rcx, 0x3c
    rcx = t75;

    // 0x14293fa1f: mov r11, rax
    r11 = v7660;

    // 0x14293fa22: shr r11, 0x20
    r11 = t76;

    // 0x14293fa26: shr r11, cl
    r11 = t77;

    // 0x14293fa33: xor rbx, r12
    rbx = t78;

    // 0x14293fa36: or rbx, rdx
    rbx = t79;

    // 0x14293fa39: xor r11, rax
    r11 = t80;

    // 0x14293fa3c: imul r11, r13
    r11 = t81;

    // 0x14293fa40: xor r11, r9
    r11 = t82;

    // 0x14293fa4d: mov rdx, rsi
    rdx = v7526;

    // 0x14293fa50: xor rdx, rax
    rdx = t83;

    // 0x14293fa53: imul rdx, rax
    rdx = t84;

    // 0x14293fa57: mov rcx, rdx
    rcx = v7734;

    // 0x14293fa5a: shr rcx, 0x3c
    rcx = t85;

    // 0x14293fa5e: mov rdi, rdx
    rdi = v7734;

    // 0x14293fa61: shr rdi, 0x20
    rdi = t86;

    // 0x14293fa65: shr rdi, cl
    rdi = t87;

    // 0x14293fa72: xor rcx, r11
    rcx = t88;

    // 0x14293fa75: xor rdi, rdx
    rdi = t89;

    // 0x14293fa78: imul rdi, rax
    rdi = t90;

    // 0x14293fa7c: xor rdi, r9
    rdi = t91;

    // 0x14293fa7f: mov rdx, rdi
    rdx = v7783;

    // 0x14293fa89: mov rax, qword ptr [rbp - 0x78]
    rax = v2939;

    // 0x14293fa9a: sub r9, r8
    r9 = v7812;

    // 0x14293faa8: mov r10, qword ptr [rbp - 0x98]
    r10 = v6498;

    // 0x14293faaf: sub rdx, r10
    rdx = v7790;

    // 0x14293fab2: sub rdx, r15
    rdx = v7841;

    // 0x14293fab5: mov r15, qword ptr [rbp - 0x30]
    r15 = v7183;

    // 0x14293fab9: sub rdx, r15
    rdx = v7849;

    // 0x14293fabc: mov r13, qword ptr [rbp - 0xf0]
    r13 = v7272;

    // 0x14293fac3: sub rdx, r13
    rdx = v7859;

    // 0x14293fac6: mov r12, qword ptr [rbp - 0x90]
    r12 = v7436;

    // 0x14293facd: sub rdx, r12
    rdx = v7869;

    // 0x14293fad0: sub rdx, r9
    rdx = v7879;

    // 0x14293fadd: add rsi, rdx
    rsi = t92;

    // 0x14293fae2: or rcx, rbx
    rcx = t93;

    // 0x14293fae5: sete dl
    rdx = t94;

    // 0x14293faf6: mov rax, qword ptr [rbp - 0x80]
    rax = v4022;

    // 0x14293fafa: xor rax, rdi
    rax = v7925;

    // 0x14293fb01: mov rcx, rax
    rcx = v7936;

    // 0x14293fb08: mov r11, rax
    r11 = v7936;

    // 0x14293fb24: sub r11, r10
    r11 = v7976;

    // 0x14293fb27: sub r11, r14
    r11 = v7994;

    // 0x14293fb2a: sub r11, r15
    r11 = v8002;

    // 0x14293fb2d: sub r11, r13
    r11 = v8010;

    // 0x14293fb30: sub r11, r12
    r11 = v8018;

    // 0x14293fb33: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2939;

    // 0x14293fb3d: mov r12, rdx
    r12 = v8036;

    // 0x14293fb40: sub r11, r9
    r11 = v8026;

    // 0x14293fb43: sub r11, rsi
    r11 = v8049;

    // 0x14293fb53: add r8, qword ptr [rbp - 0xe8]
    r8 = v3560;

    // 0x14293fb5a: add r8, r9
    r8 = v8075;

    // 0x14293fb5d: add r8, rsi
    r8 = v8083;

    // 0x14293fb6d: mov rax, qword ptr [rbp - 0x28]
    rax = v3345;

    // 0x14293fb7b: add rcx, rdx
    rcx = v8101;

    // 0x14293fb8c: mov r13, qword ptr [rbp - 0x10]
    r13 = v2805;

    // 0x14293fb9d: mov r11, qword ptr [rbp - 0x88]
    r11 = v3638;

    // 0x14293fba4: mov rax, r11
    rax = v8165;

    // 0x14293fbc5: mov r14, qword ptr [rbp - 0x60]
    r14 = v3625;

    // 0x14293fbc9: mov rdx, r14
    rdx = v8193;

    // 0x14293fbcc: and rdx, rax
    rdx = t95;

    // 0x14293fbcf: add rdx, rdx
    rdx = t96;

    // 0x14293fbd2: add rax, r14
    rax = t97;

    // 0x14293fbd5: mov rcx, rax
    rcx = v8212;

    // 0x14293fbd8: sub rax, rdx
    rax = t98;

    // 0x14293fbe5: mov rdi, r14
    rdi = v8193;

    // 0x14293fbe8: and rdi, rdx
    rdi = t99;

    // 0x14293fbeb: and rcx, rdx
    rcx = t100;

    // 0x14293fbee: and rax, rdx
    rax = t101;

    // 0x14293fbf1: mov r15, qword ptr [rbp - 0x48]
    r15 = v6398;

    // 0x14293fbf9: mov r10, r14
    r10 = v8193;

    // 0x14293fbfc: shr r10, 0x25
    r10 = t102;

    // 0x14293fc00: shr r14, 0x24
    r14 = t103;

    // 0x14293fc04: and r14d, 0x5e076e6
    r14 = t104;

    // 0x14293fc10: seta dl
    rdx = t105;

    // 0x14293fc13: or edx, r14d
    rdx = t106;

    // 0x14293fc19: adc r10d, 0
    r10 = t107;

    // 0x14293fc1d: sub r10d, edx
    r10 = t108;

    // 0x14293fc20: add r10d, 0x6f03b73
    r10 = t109;

    // 0x14293fc27: shl r10, 0x25
    r10 = t110;

    // 0x14293fc38: mov rdi, rdx
    rdi = v8360;

    // 0x14293fc3e: add rax, rdi
    rax = t111;

    // 0x14293fc41: add rax, r10
    rax = t112;

    // 0x14293fc44: mov r8, qword ptr [rbp - 0x20]
    r8 = v7343;

    // 0x14293fc48: or r8, qword ptr [rbp - 0xa0]
    r8 = v7259;

    // 0x14293fc53: sub rax, r9
    rax = v8380;

    // 0x14293fc61: mov r11, qword ptr [rbp - 0x68]
    r11 = v3573;

    // 0x14293fc65: imul rsi, r11
    rsi = t113;

    // 0x14293fc69: sub rsi, rbx
    rsi = t114;

    // 0x14293fc6c: sub rsi, r9
    rsi = v8433;

    // 0x14293fc6f: sub rsi, rax
    rsi = v8441;

    // 0x14293fc72: sub r11, rbx
    r11 = t115;

    // 0x14293fc75: sub r11, r9
    r11 = v8457;

    // 0x14293fc78: sub r11, rax
    r11 = v8465;

    // 0x14293fc84: mov r13, qword ptr [rbp - 0x50]
    r13 = v5360;

    // 0x14293fc88: mov r10, r13
    r10 = v8498;

    // 0x14293fc8b: shr r10, cl
    r10 = t116;

    // 0x14293fc8e: add rax, r9
    rax = v8257;

    // 0x14293fc91: sub rdi, rax
    rdi = v8364;

    // 0x14293fc94: add rdi, r10
    rdi = t117;

    // 0x14293fc97: lea rcx, [rsi + rdx]
    rcx = t118;

    // 0x14293fc9b: mov r10, qword ptr [rbp - 0x40]
    r10 = v6738;

    // 0x14293fca3: mov r9, r8
    r9 = v8390;

    // 0x14293fca6: or r9, qword ptr [rbp - 0x38]
    r9 = v6788;

    // 0x14293fcb1: sub r11, rcx
    r11 = v8473;

    // 0x14293fcb4: lea r8, [r11 + rdx]
    r8 = t119;

    // 0x14293fcbc: sub rdx, r8
    rdx = v8360;

    // 0x14293fcbf: add r11, rdx
    r11 = t120;

    // 0x14293fcc2: add rdx, rsi
    rdx = t121;

    // 0x14293fcc5: add rax, rbx
    rax = v8352;

    // 0x14293fcc8: sub rdi, rcx
    rdi = v8525;

    // 0x14293fccb: sub rdx, rcx
    rdx = v8591;

    // 0x14293fcce: add rax, rcx
    rax = v8599;

    // 0x14293fcd1: sub rdi, r8
    rdi = v8607;

    // 0x14293fcd4: add rax, r8
    rax = v8623;

    // 0x14293fcdc: sub r11, rdi
    r11 = v8583;

    // 0x14293fcdf: sub rdx, rdi
    rdx = v8615;

    // 0x14293fce2: add rax, rdi
    rax = v8639;

    // 0x14293fced: sub rdx, r11
    rdx = v8659;

    // 0x14293fcf0: add rax, r11
    rax = v8667;

    // 0x14293fd00: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8111;

    // 0x14293fd08: add rcx, rdx
    rcx = v8708;

    // 0x14293fd12: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3586;

    // 0x14293fd19: mov rsi, qword ptr [rbp - 0x140]
    rsi = v3599;

    // 0x14293fd20: sub rdx, rsi
    rdx = t122;

    // 0x14293fd3e: mov r8, r12
    r8 = v8047;

    // 0x14293fd41: or r8, rdi
    r8 = v8716;

    // 0x14293fd48: or r8, r9
    r8 = v8770;

    // 0x14293fd4f: imul rdx, r8
    rdx = v8745;

    // 0x14293fd53: add rdx, rsi
    rdx = t123;

    // 0x14293fd5d: mov sil, byte ptr [rbp - 1]
    rsi = t124;

    // 0x14293fd61: or sil, cl
    rsi = t125;

    // 0x14293fd66: mov dl, byte ptr [rbp - 5]
    rdx = t126;

    // 0x14293fd6d: and sil, al
    rsi = t127;

    // 0x14293fd70: mov r8d, esi
    r8 = t128;

    // 0x14293fd73: mov rax, qword ptr [rbp - 0xf8]
    rax = v7163;

    // 0x14293fd84: mov sil, byte ptr [rbp - 3]
    rsi = t129;

    // 0x14293fd88: or sil, cl
    rsi = t130;

    // 0x14293fd97: and al, sil
    rax = t131;

    // 0x14293fd9a: and al, r8b
    rax = t132;

    // 0x14293fdaa: movzx eax, al
    rax = t133;

    // 0x14293fdbb: mov rax, qword ptr [rbp - 0xa8]
    rax = v2909;

    // 0x14293fdca: add rsi, rax
    rsi = v8981;

    // 0x14293fdcd: mov r14, r13
    r14 = v8498;

    // 0x14293fdd0: mov eax, r14d
    rax = t134;

    // 0x14293fdd3: mov r13, qword ptr [rbp - 0xd0]
    r13 = v3677;

    // 0x14293fdda: or eax, r13d
    rax = t135;

    // 0x14293fddd: lea ecx, [r14 + r13]
    rcx = t136;

    // 0x14293fde1: mov edx, ecx
    rdx = t136;

    // 0x14293fde3: sub ecx, eax
    rcx = t137;

    // 0x14293fde5: mov edi, r14d
    rdi = t138;

    // 0x14293fded: and edi, eax
    rdi = t139;

    // 0x14293fdef: and edx, eax
    rdx = t140;

    // 0x14293fdf1: and ecx, eax
    rcx = t141;

    // 0x14293fdf3: mov r8, r14
    r8 = v8999;

    // 0x14293fdf6: shr r8, 0x19
    r8 = t142;

    // 0x14293fdfa: mov r11d, r8d
    r11 = t143;

    // 0x14293fdfd: and r11d, eax
    r11 = t144;

    // 0x14293fe06: mov r9, r13
    r9 = v9004;

    // 0x14293fe09: shr r9, 0x19
    r9 = t145;

    // 0x14293fe0d: lea r10d, [r8 + r9]
    r10 = t146;

    // 0x14293fe11: or r8d, r9d
    r8 = t147;

    // 0x14293fe18: seta al
    rax = t148;

    // 0x14293fe1f: seta bl
    rbx = t149;

    // 0x14293fe22: add r10d, eax
    r10 = t150;

    // 0x14293fe25: mov edx, r10d
    rdx = t150;

    // 0x14293fe28: and edx, r12d
    rdx = t151;

    // 0x14293fe2b: sub r10d, r8d
    r10 = t152;

    // 0x14293fe2e: sub r10d, ebx
    r10 = t153;

    // 0x14293fe31: and r12d, r10d
    r12 = t154;

    // 0x14293fe34: shl r10, 0x19
    r10 = t155;

    // 0x14293fe38: or rcx, r10
    rcx = t156;

    // 0x14293fe3b: mov r10, r13
    r10 = v9004;

    // 0x14293fe3e: shr r10, 0x32
    r10 = t157;

    // 0x14293fe42: shr r14, 0x32
    r14 = t158;

    // 0x14293fe4a: mov edi, r14d
    rdi = t159;

    // 0x14293fe4d: or edi, r10d
    rdi = t160;

    // 0x14293fe56: seta r15b
    r15 = t161;

    // 0x14293fe64: mov r13, qword ptr [rbp - 0x58]
    r13 = v5527;

    // 0x14293fe68: mov r14, qword ptr [rbp - 0x120]
    r14 = v6027;

    // 0x14293fe73: add r9d, eax
    r9 = t162;

    // 0x14293fe80: sete r11b
    r11 = t163;

    // 0x14293fe84: and r11d, eax
    r11 = t164;

    // 0x14293fe87: or r11d, r15d
    r11 = t165;

    // 0x14293fe8f: mov r12, qword ptr [rbp - 0x148]
    r12 = v2673;

    // 0x14293fe96: mov r9, qword ptr [rbp - 0x70]
    r9 = v8133;

    // 0x14293fe9e: mov r9, qword ptr [rbp - 0x90]
    r9 = v8722;

    // 0x14293feaa: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8830;

    // 0x14293febe: seta al
    rax = t166;

    // 0x14293fec1: add r8d, ebx
    r8 = t167;

    // 0x14293fec4: neg r8d
    r8 = t168;

    // 0x14293fed0: sete dl
    rdx = t169;

    // 0x14293fed3: and edx, ebx
    rdx = t170;

    // 0x14293fed5: or edx, eax
    rdx = t171;

    // 0x14293fed7: add edx, edi
    rdx = t172;

    // 0x14293fed9: mov rsi, qword ptr [rbp - 0x50]
    rsi = v9201;

    // 0x14293fedd: add esi, r10d
    rsi = t173;

    // 0x14293fee0: add esi, r11d
    rsi = t174;

    // 0x14293fee3: sub esi, edx
    rsi = t175;

    // 0x14293feef: and rcx, rax
    rcx = t176;

    // 0x14293fef2: shl rsi, 0x32
    rsi = t177;

    // 0x14293fef6: or rcx, rsi
    rcx = t178;

    // 0x14293fef9: mov rax, qword ptr [rbp - 0x150]
    rax = v3651;

    // 0x14293ff00: sub rax, rcx
    rax = t179;

    // 0x14293ff03: mov r10, qword ptr [rbp - 0x60]
    r10 = v8808;

    // 0x14293ff07: imul rax, r10
    rax = v9487;

    // 0x14293ff0b: add rax, rcx
    rax = t180;

    // 0x14293ff16: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6398;

    // 0x14293ff1a: mov rax, rsi
    rax = v9520;

    // 0x14293ff1d: mov r9, qword ptr [rbp - 0x18]
    r9 = v7822;

    // 0x14293ff21: or rax, r9
    rax = v9524;

    // 0x14293ff24: mov r13, qword ptr [rbp - 0xc8]
    r13 = v6422;

    // 0x14293ff2b: or rax, r13
    rax = v9533;

    // 0x14293ff2e: mov r8, qword ptr [rbp - 0x20]
    r8 = v8390;

    // 0x14293ff32: or rax, r8
    rax = v9542;

    // 0x14293ff35: mov rdx, qword ptr [rbp - 0x28]
    rdx = v8111;

    // 0x14293ff39: or rdx, qword ptr [rbp - 0x38]
    rdx = v6788;

    // 0x14293ff3d: or rdx, qword ptr [rbp - 0x30]
    rdx = v8047;

    // 0x14293ff41: or rdx, rax
    rdx = v9544;

    // 0x14293ff44: or rdx, qword ptr [rbp - 0x40]
    rdx = v6738;

    // 0x14293ff48: mov rbx, qword ptr [rbp - 0x80]
    rbx = v4022;

    // 0x14293ff4c: mov rax, rbx
    rax = v9581;

    // 0x14293ff4f: mov rdi, qword ptr [rbp - 0x128]
    rdi = v5917;

    // 0x14293ff5d: add rax, rdi
    rax = v9585;

    // 0x14293ff68: mov r15, qword ptr [rbp - 0xe0]
    r15 = v3664;

    // 0x14293ff6f: mov rax, r15
    rax = v9618;

    // 0x14293ff72: sub rax, rbx
    rax = v9620;

    // 0x14293ff75: imul rax, r10
    rax = v9622;

    // 0x14293ff79: add rax, rbx
    rax = v9630;

    // 0x14293ff84: mov rax, qword ptr [rbp - 0xd0]
    rax = v3677;

    // 0x14293ff8b: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3768;

    // 0x14293ff92: sub rdx, rax
    rdx = t181;

    // 0x14293ff99: add rax, rdx
    rax = v9653;

    // 0x14293ff9c: sub rcx, rax
    rcx = t182;

    // 0x14293ffa3: add rax, rcx
    rax = v9669;

    // 0x14293ffa6: add rcx, rdx
    rcx = v9665;

    // 0x14293ffb1: add rcx, rax
    rcx = v9689;

    // 0x14293ffbc: mov rdx, rsi
    rdx = v9520;

    // 0x14293ffbf: mov rax, qword ptr [rbp - 0x160]
    rax = v3690;

    // 0x14293ffe6: add rdx, rax
    rdx = v9738;

    // 0x14293fff3: mov r10, rbx
    r10 = v9581;

    // 0x14293fff6: xor r10, r14
    r10 = v9764;

    // 0x14293fffd: mov rcx, r10
    rcx = v9775;

    // 0x142940004: mov rdi, r10
    rdi = v9775;

    // 0x14294000e: mov r9, r8
    r9 = v9746;

    // 0x142940011: sub r9, rax
    r9 = t183;

    // 0x14294001e: mov rax, rbx
    rax = v9581;

    // 0x142940021: xor rax, r11
    rax = v9814;

    // 0x142940028: mov rcx, rax
    rcx = v9825;

    // 0x14294002f: mov rbx, rax
    rbx = v9825;

    // 0x142940057: lea rax, [r9 + r15]
    rax = t184;

    // 0x14294005b: mov r10, r13
    r10 = v9533;

    // 0x142940069: add rcx, r9
    rcx = t185;

    // 0x14294006c: add rsi, r9
    rsi = t186;

    // 0x14294006f: sub r9, rax
    r9 = v9806;

    // 0x14294007c: add rdi, r9
    rdi = t187;

    // 0x14294007f: mov r13, qword ptr [rbp - 0x40]
    r13 = v6738;

    // 0x142940087: mov r14, qword ptr [rbp - 0xa0]
    r14 = v8543;

    // 0x14294008e: mov r9, r14
    r9 = v9951;

    // 0x142940091: mov r15, qword ptr [rbp - 0x18]
    r15 = v7822;

    // 0x142940095: or r9, r15
    r9 = v9955;

    // 0x142940098: sub r8, rax
    r8 = v9746;

    // 0x14294009b: sub r8, rdi
    r8 = v9964;

    // 0x1429400a2: sub rcx, rax
    rcx = v9911;

    // 0x1429400a5: sub rcx, rdi
    rcx = v9984;

    // 0x1429400a8: sub rcx, r8
    rcx = v9992;

    // 0x1429400b5: add r9, rcx
    r9 = t188;

    // 0x1429400b8: add rdx, rax
    rdx = v9756;

    // 0x1429400bb: sub rsi, rax
    rsi = v9919;

    // 0x1429400be: add rdx, rdi
    rdx = v10018;

    // 0x1429400c1: sub rsi, rdi
    rsi = v10026;

    // 0x1429400c4: add rdx, r8
    rdx = v10034;

    // 0x1429400c7: sub rsi, r8
    rsi = v10042;

    // 0x1429400ca: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8047;

    // 0x1429400d2: add rdx, r9
    rdx = v10050;

    // 0x1429400d5: sub rsi, r9
    rsi = v10058;

    // 0x1429400e2: add rax, rsi
    rax = t189;

    // 0x1429400e5: mov r11, qword ptr [rbp - 0x28]
    r11 = v8111;

    // 0x1429400ed: add rax, rdx
    rax = v10072;

    // 0x1429400f8: mov rax, qword ptr [rbp - 0xd8]
    rax = v3703;

    // 0x1429400ff: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v4497;

    // 0x142940106: sub rax, rcx
    rax = t190;

    // 0x142940109: imul rax, qword ptr [rbp - 0x60]
    rax = v10127;

    // 0x14294010e: add rax, rcx
    rax = t191;

    // 0x142940119: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3742;

    // 0x142940131: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3729;

    // 0x14294014b: mov rsi, rdx
    rsi = v10190;

    // 0x142940160: or rax, qword ptr [rbp - 0x98]
    rax = v8770;

    // 0x142940167: or rax, rbx
    rax = v10225;

    // 0x14294016e: mul rcx
    rax = v10182;

    // 0x142940171: or rdx, rsi
    rdx = v10239;

    // 0x1429401a0: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v3664;

    // 0x1429401a7: sub rcx, rdx
    rcx = t192;

    // 0x1429401b4: add rax, rcx
    rax = t193;

    // 0x1429401bb: add rax, rdx
    rax = v10302;

    // 0x1429401be: mov rcx, qword ptr [rbp - 0x190]
    rcx = v3755;

    // 0x1429401c5: sub rcx, rax
    rcx = t194;

    // 0x1429401c8: mov r9, r13
    r9 = v9945;

    // 0x1429401cb: mov rsi, r14
    rsi = v9951;

    // 0x1429401ce: or rsi, r13
    rsi = v9945;

    // 0x1429401d5: mov rdx, qword ptr [rbp - 0x138]
    rdx = v5373;

    // 0x1429401dc: sub rdx, rax
    rdx = t195;

    // 0x1429401df: add rax, rsi
    rax = v10326;

    // 0x1429401e2: sub rdx, rsi
    rdx = v10361;

    // 0x1429401e5: sub rcx, rsi
    rcx = v10336;

    // 0x1429401ec: add rax, rdx
    rax = v10369;

    // 0x1429401ef: sub rcx, rdx
    rcx = v10385;

    // 0x1429401f7: add rcx, rax
    rcx = v10397;

    // 0x14294020c: mov r8, qword ptr [rbp - 0x130]
    r8 = v6284;

    // 0x14294021a: lea rcx, [r8 + rax]
    rcx = v10438;

    // 0x14294021e: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v3560;

    // 0x142940235: mov rdx, qword ptr [rbp - 0x110]
    rdx = v7976;

    // 0x142940243: sub rdx, rsi
    rdx = v10476;

    // 0x142940256: add r8, rax
    r8 = v10506;

    // 0x142940259: add r8, rsi
    r8 = v10514;

    // 0x14294026d: mov r14, r11
    r14 = v10098;

    // 0x142940270: add rax, rcx
    rax = v10532;

    // 0x142940288: add rax, qword ptr [rbp - 0x118]
    rax = t196;

    // 0x1429402a1: mov r13, qword ptr [rbp - 0x48]
    r13 = v6398;

    // 0x1429402b3: lea rcx, [r11 + rax]
    rcx = v10602;

    // 0x1429402bb: sub r11, rcx
    r11 = v10598;

    // 0x1429402c8: lea rdx, [r11 + rsi]
    rdx = v10618;

    // 0x1429402d0: sub r11, rdx
    r11 = v10610;

    // 0x1429402d3: add rax, r11
    rax = v10602;

    // 0x1429402db: sub r11, rax
    r11 = v10626;

    // 0x1429402e8: add rdi, r11
    rdi = v10654;

    // 0x1429402f0: sub r11, rdi
    r11 = v10646;

    // 0x1429402fd: add r8, r11
    r8 = v10676;

    // 0x142940304: sub r11, r8
    r11 = v10668;

    // 0x142940311: add r9, r11
    r9 = v10698;

    // 0x142940318: mov r10, r13
    r10 = v10596;

    // 0x14294031f: sub r11, r9
    r11 = v10690;

    // 0x142940322: add r11, rsi
    r11 = v10618;

    // 0x142940329: add r10, qword ptr [rbp - 0x88]
    r10 = v3638;

    // 0x142940330: add r10, rcx
    r10 = v10738;

    // 0x142940333: add r10, rdx
    r10 = v10746;

    // 0x142940336: add r10, rax
    r10 = v10754;

    // 0x142940339: add r10, rdi
    r10 = v10762;

    // 0x14294033c: add r10, r8
    r10 = v10770;

    // 0x14294033f: add r10, r9
    r10 = v10778;

    // 0x142940342: add r10, r11
    r10 = v10786;

    // 0x14294035d: pop rbp
    rbp = v2057;

    // 0x1403a7acd: mov rsp, r12
    rsp = v9320;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9335;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9348;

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
    r9 = v9501;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9599;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9634;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9717;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10104;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10139;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10417;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403a7add: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t197;
    *(uint8_t*)0x7fff001fee4e = t198;
    *(uint8_t*)0x7fff001fee4d = t199;
    *(uint8_t*)0x7fff001fee4c = t200;
    *(uint8_t*)0x7fff001fee4b = t201;
    *(uint8_t*)0x7fff001fee4a = t202;
    *(uint8_t*)0x7fff001fee49 = t203;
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
    *(uint8_t*)0x7fff001fee77 = t204;
    *(uint8_t*)0x7fff001fee76 = t205;
    *(uint8_t*)0x7fff001fee75 = t206;
    *(uint8_t*)0x7fff001fee74 = t207;
    *(uint8_t*)0x7fff001fee73 = t208;
    *(uint8_t*)0x7fff001fee72 = t209;
    *(uint8_t*)0x7fff001fee71 = t210;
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
    *(uint8_t*)0x7fff001fee97 = t211;
    *(uint8_t*)0x7fff001fee96 = t212;
    *(uint8_t*)0x7fff001fee95 = t213;
    *(uint8_t*)0x7fff001fee94 = t214;
    *(uint8_t*)0x7fff001fee93 = t215;
    *(uint8_t*)0x7fff001fee92 = t216;
    *(uint8_t*)0x7fff001fee91 = t217;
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
    *(uint8_t*)0x7fff001feecf = t218;
    *(uint8_t*)0x7fff001feece = t219;
    *(uint8_t*)0x7fff001feecd = t220;
    *(uint8_t*)0x7fff001feecc = t221;
    *(uint8_t*)0x7fff001feecb = t222;
    *(uint8_t*)0x7fff001feeca = t223;
    *(uint8_t*)0x7fff001feec9 = t224;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t225;
    *(uint8_t*)0x7fff001fee26 = t226;
    *(uint8_t*)0x7fff001fee25 = t227;
    *(uint8_t*)0x7fff001fee24 = t228;
    *(uint8_t*)0x7fff001fee23 = t229;
    *(uint8_t*)0x7fff001fee22 = t230;
    *(uint8_t*)0x7fff001fee21 = t231;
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
    *(uint8_t*)0x7fff001fef2f = t232;
    *(uint8_t*)0x7fff001fef2e = t233;
    *(uint8_t*)0x7fff001fef2d = t234;
    *(uint8_t*)0x7fff001fef2c = t235;
    *(uint8_t*)0x7fff001fef2b = t236;
    *(uint8_t*)0x7fff001fef2a = t237;
    *(uint8_t*)0x7fff001fef29 = t238;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t239;
    *(uint8_t*)0x7fff001fef3e = t240;
    *(uint8_t*)0x7fff001fef3d = t241;
    *(uint8_t*)0x7fff001fef3c = t242;
    *(uint8_t*)0x7fff001fef3b = t243;
    *(uint8_t*)0x7fff001fef3a = t244;
    *(uint8_t*)0x7fff001fef39 = t245;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t246;
    *(uint8_t*)0x7fff001fef46 = t247;
    *(uint8_t*)0x7fff001fef45 = t248;
    *(uint8_t*)0x7fff001fef44 = t249;
    *(uint8_t*)0x7fff001fef43 = t250;
    *(uint8_t*)0x7fff001fef42 = t251;
    *(uint8_t*)0x7fff001fef41 = t252;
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
    *(uint8_t*)0x7fff001fef67 = t253;
    *(uint8_t*)0x7fff001fef66 = t254;
    *(uint8_t*)0x7fff001fef65 = t255;
    *(uint8_t*)0x7fff001fef64 = t256;
    *(uint8_t*)0x7fff001fef63 = t257;
    *(uint8_t*)0x7fff001fef62 = t258;
    *(uint8_t*)0x7fff001fef61 = t259;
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
    *(uint8_t*)0x7fff001fef97 = t260;
    *(uint8_t*)0x7fff001fef96 = t261;
    *(uint8_t*)0x7fff001fef95 = t262;
    *(uint8_t*)0x7fff001fef94 = t263;
    *(uint8_t*)0x7fff001fef93 = t264;
    *(uint8_t*)0x7fff001fef92 = t265;
    *(uint8_t*)0x7fff001fef91 = t266;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t267;
    *(uint8_t*)0x7fff001fef9e = t268;
    *(uint8_t*)0x7fff001fef9d = t269;
    *(uint8_t*)0x7fff001fef9c = t270;
    *(uint8_t*)0x7fff001fef9b = t271;
    *(uint8_t*)0x7fff001fef9a = t272;
    *(uint8_t*)0x7fff001fef99 = t273;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t274;
    *(uint8_t*)0x7fff001fefb6 = t275;
    *(uint8_t*)0x7fff001fefb5 = t276;
    *(uint8_t*)0x7fff001fefb4 = t277;
    *(uint8_t*)0x7fff001fefb3 = t278;
    *(uint8_t*)0x7fff001fefb2 = t279;
    *(uint8_t*)0x7fff001fefb1 = t280;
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

    // 0x1403d3b68: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14003c21e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14003c22c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14003c241: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x14293eab0: push rbp
    *(uint8_t*)0x7fff001fee37 = t253;
    *(uint8_t*)0x7fff001fee36 = t254;
    *(uint8_t*)0x7fff001fee35 = t255;
    *(uint8_t*)0x7fff001fee34 = t256;
    *(uint8_t*)0x7fff001fee33 = t257;
    *(uint8_t*)0x7fff001fee32 = t258;
    *(uint8_t*)0x7fff001fee31 = t259;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14293eacd: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc8af4d7be464383;

    // 0x14293ead0: setb byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x14293eade: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9c635a01d07a64bb;

    // 0x14293eae1: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x14293eaef: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x57d8e1dcf96dea29;

    // 0x14293eaf2: setb byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x14293eb02: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x9c635a01d07a64bc;

    // 0x14293eb08: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2866;

    // 0x14293eb18: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xfc8af4d7be464384;

    // 0x14293eb1e: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2896;

    // 0x14293eb37: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x57d8e1dcf96dea2a;

    // 0x14293eb3a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x33;
    *(uint8_t*)0x7fff001fee26 = 0x41;
    *(uint8_t*)0x7fff001fee25 = 0x23;
    *(uint8_t*)0x7fff001fee24 = 0x74;
    *(uint8_t*)0x7fff001fee23 = 0xec;
    *(uint8_t*)0x7fff001fee22 = 0x22;
    *(uint8_t*)0x7fff001fee21 = 0x8;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x14293eb5f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v2956;

    // 0x14293eb63: mov qword ptr [rbp - 0xa8], r15
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v2909;

    // 0x14293ebea: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ebf0: mov byte ptr [rbp - 7], al
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x14293ec22: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3115;

    // 0x14293ec30: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ec78: cmp r10, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ec80: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x1;
    *(uint32_t*)0x7fff001fed74 = 0x1;

    // 0x14293ecaf: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3345;

    // 0x14293ecc9: mov dword ptr [rbp - 0x58], ecx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x14293ecde: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x14293ece1: cmp r9d, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x14293ecff: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ed36: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x63;
    *(uint8_t*)0x7fff001fed4d = 0x54;
    *(uint8_t*)0x7fff001fed4c = 0x87;
    *(uint8_t*)0x7fff001fed4b = 0x70;
    *(uint8_t*)0x7fff001fed4a = 0xa0;
    *(uint8_t*)0x7fff001fed49 = 0x9b;
    *(uint64_t*)0x7fff001fed48 = v3560;

    // 0x14293ed42: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t281;
    *(uint8_t*)0x7fff001fedce = t282;
    *(uint8_t*)0x7fff001fedcd = t283;
    *(uint8_t*)0x7fff001fedcc = t284;
    *(uint8_t*)0x7fff001fedcb = t285;
    *(uint8_t*)0x7fff001fedca = t286;
    *(uint8_t*)0x7fff001fedc9 = t287;
    *(uint64_t*)0x7fff001fedc8 = v3573;

    // 0x14293ed4b: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t288;
    *(uint8_t*)0x7fff001fed86 = t289;
    *(uint8_t*)0x7fff001fed85 = t290;
    *(uint8_t*)0x7fff001fed84 = t291;
    *(uint8_t*)0x7fff001fed83 = t292;
    *(uint8_t*)0x7fff001fed82 = t293;
    *(uint8_t*)0x7fff001fed81 = t294;
    *(uint64_t*)0x7fff001fed80 = v3586;

    // 0x14293ed57: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v3599;

    // 0x14293ed63: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t295;
    *(uint8_t*)0x7fff001fee1e = t296;
    *(uint8_t*)0x7fff001fee1d = t297;
    *(uint8_t*)0x7fff001fee1c = t298;
    *(uint8_t*)0x7fff001fee1b = t299;
    *(uint8_t*)0x7fff001fee1a = t300;
    *(uint8_t*)0x7fff001fee19 = t301;
    *(uint64_t*)0x7fff001fee18 = v3612;

    // 0x14293ed6f: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t302;
    *(uint8_t*)0x7fff001fedd6 = t303;
    *(uint8_t*)0x7fff001fedd5 = t304;
    *(uint8_t*)0x7fff001fedd4 = t305;
    *(uint8_t*)0x7fff001fedd3 = t306;
    *(uint8_t*)0x7fff001fedd2 = t307;
    *(uint8_t*)0x7fff001fedd1 = t308;
    *(uint64_t*)0x7fff001fedd0 = v3625;

    // 0x14293ed7b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v3638;

    // 0x14293ed8a: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t309;
    *(uint8_t*)0x7fff001fece6 = t310;
    *(uint8_t*)0x7fff001fece5 = t311;
    *(uint8_t*)0x7fff001fece4 = t312;
    *(uint8_t*)0x7fff001fece3 = t313;
    *(uint8_t*)0x7fff001fece2 = t314;
    *(uint8_t*)0x7fff001fece1 = t315;
    *(uint64_t*)0x7fff001fece0 = v3651;

    // 0x14293ed99: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t316;
    *(uint8_t*)0x7fff001fed56 = t317;
    *(uint8_t*)0x7fff001fed55 = t318;
    *(uint8_t*)0x7fff001fed54 = t319;
    *(uint8_t*)0x7fff001fed53 = t320;
    *(uint8_t*)0x7fff001fed52 = t321;
    *(uint8_t*)0x7fff001fed51 = t322;
    *(uint64_t*)0x7fff001fed50 = v3664;

    // 0x14293eda8: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t323;
    *(uint8_t*)0x7fff001fed66 = t324;
    *(uint8_t*)0x7fff001fed65 = t325;
    *(uint8_t*)0x7fff001fed64 = t326;
    *(uint8_t*)0x7fff001fed63 = t327;
    *(uint8_t*)0x7fff001fed62 = t328;
    *(uint8_t*)0x7fff001fed61 = t329;
    *(uint64_t*)0x7fff001fed60 = v3677;

    // 0x14293edb7: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t330;
    *(uint8_t*)0x7fff001fecd6 = t331;
    *(uint8_t*)0x7fff001fecd5 = t332;
    *(uint8_t*)0x7fff001fecd4 = t333;
    *(uint8_t*)0x7fff001fecd3 = t334;
    *(uint8_t*)0x7fff001fecd2 = t335;
    *(uint8_t*)0x7fff001fecd1 = t336;
    *(uint64_t*)0x7fff001fecd0 = v3690;

    // 0x14293edc6: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t337;
    *(uint8_t*)0x7fff001fed5e = t338;
    *(uint8_t*)0x7fff001fed5d = t339;
    *(uint8_t*)0x7fff001fed5c = t340;
    *(uint8_t*)0x7fff001fed5b = t341;
    *(uint8_t*)0x7fff001fed5a = t342;
    *(uint8_t*)0x7fff001fed59 = t343;
    *(uint64_t*)0x7fff001fed58 = v3703;

    // 0x14293edd5: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t344;
    *(uint8_t*)0x7fff001fedee = t345;
    *(uint8_t*)0x7fff001feded = t346;
    *(uint8_t*)0x7fff001fedec = t347;
    *(uint8_t*)0x7fff001fedeb = t348;
    *(uint8_t*)0x7fff001fedea = t349;
    *(uint8_t*)0x7fff001fede9 = t350;
    *(uint64_t*)0x7fff001fede8 = v3716;

    // 0x14293ede1: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v3729;

    // 0x14293edf0: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3742;

    // 0x14293edff: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = t351;
    *(uint8_t*)0x7fff001feca6 = t352;
    *(uint8_t*)0x7fff001feca5 = t353;
    *(uint8_t*)0x7fff001feca4 = t354;
    *(uint8_t*)0x7fff001feca3 = t355;
    *(uint8_t*)0x7fff001feca2 = t356;
    *(uint8_t*)0x7fff001feca1 = t357;
    *(uint64_t*)0x7fff001feca0 = v3755;

    // 0x14293ee0e: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0xc5;
    *(uint8_t*)0x7fff001fecde = 0xcd;
    *(uint8_t*)0x7fff001fecdd = 0x45;
    *(uint8_t*)0x7fff001fecdc = 0x52;
    *(uint8_t*)0x7fff001fecdb = 0xc7;
    *(uint8_t*)0x7fff001fecda = 0x17;
    *(uint8_t*)0x7fff001fecd9 = 0xce;
    *(uint64_t*)0x7fff001fecd8 = v3768;

    // 0x14293ee19: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3781;

    // 0x14293ee32: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x6f;
    *(uint8_t*)0x7fff001fecce = 0x82;
    *(uint8_t*)0x7fff001feccd = 0x30;
    *(uint8_t*)0x7fff001feccc = 0x53;
    *(uint8_t*)0x7fff001feccb = 0x64;
    *(uint8_t*)0x7fff001fecca = 0xbd;
    *(uint8_t*)0x7fff001fecc9 = 0xd2;
    *(uint64_t*)0x7fff001fecc8 = v3800;

    // 0x14293ee48: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = 0xb9;
    *(uint8_t*)0x7fff001fecb6 = 0x36;
    *(uint8_t*)0x7fff001fecb5 = 0x2c;
    *(uint8_t*)0x7fff001fecb4 = 0xec;
    *(uint8_t*)0x7fff001fecb3 = 0xa1;
    *(uint8_t*)0x7fff001fecb2 = 0xfc;
    *(uint8_t*)0x7fff001fecb1 = 0x55;
    *(uint64_t*)0x7fff001fecb0 = v3827;

    // 0x14293ee53: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = 0xff;
    *(uint8_t*)0x7fff001fecae = 0xff;
    *(uint8_t*)0x7fff001fecad = 0xff;
    *(uint8_t*)0x7fff001fecac = 0xff;
    *(uint8_t*)0x7fff001fecab = 0xff;
    *(uint8_t*)0x7fff001fecaa = 0xff;
    *(uint8_t*)0x7fff001feca9 = 0xff;
    *(uint64_t*)0x7fff001feca8 = v3846;

    // 0x14293ee7d: cmp r11d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ee96: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293eef6: movdqu xmmword ptr [r14 + rdi], xmm0
    *(uint8_t*)0x7fff001fec8f = 0xff;
    *(uint8_t*)0x7fff001fec8e = 0xff;
    *(uint8_t*)0x7fff001fec8d = 0xff;
    *(uint8_t*)0x7fff001fec8c = 0xff;
    *(uint8_t*)0x7fff001fec8b = 0xff;
    *(uint8_t*)0x7fff001fec8a = 0xff;
    *(uint8_t*)0x7fff001fec89 = 0xff;
    *(uint8_t*)0x7fff001fec88 = 0xff;
    *(uint128_t*)0x7fff001fec80 = 0xffffffffffffffffb9362ceca1fc550e;

    // 0x14293ef0b: cmp r11d, 0x30
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ef17: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x7f;
    *(uint8_t*)0x7fff001fecec = 0xff;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x1f;
    *(uint8_t*)0x7fff001fece9 = 0xee;
    *(uint64_t*)0x7fff001fece8 = v2673;

    // 0x14293ef2b: test r15d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293ef7b: mov qword ptr [r14 + rdi], r15
    *(uint64_t*)0x7fff001fec80 = v4258;

    // 0x14293ef97: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v4022;

    // 0x14293efa6: cmp r12d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293efbe: test ecx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f006: shl ecx, 0xa
    *(bytes<0>*)<sym> = t358;

    // 0x14293f02c: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t359;
    *(uint8_t*)0x7fff001fed7e = t360;
    *(uint8_t*)0x7fff001fed7d = t361;
    *(uint8_t*)0x7fff001fed7c = t362;
    *(uint8_t*)0x7fff001fed7b = t363;
    *(uint8_t*)0x7fff001fed7a = t364;
    *(uint8_t*)0x7fff001fed79 = t365;
    *(uint64_t*)0x7fff001fed78 = v4497;

    // 0x14293f043: cmp r12d, dword ptr [rbp - 0x58]
    *(bytes<0>*)<sym> = 0x28;

    // 0x14293f04a: mov dword ptr [r14 + rdi], r15d
    *(uint32_t*)0x7fff001fec80 = 0xa25b6d72;

    // 0x14293f059: cmp eax, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f060: mov qword ptr [r11 + rdi], rax
    *(uint8_t*)0x7fff001fec87 = t366;
    *(uint8_t*)0x7fff001fec86 = t367;
    *(uint8_t*)0x7fff001fec85 = t368;
    *(uint8_t*)0x7fff001fec84 = t369;
    *(uint8_t*)0x7fff001fec83 = t370;
    *(uint8_t*)0x7fff001fec82 = t371;
    *(uint8_t*)0x7fff001fec81 = t372;
    *(uint64_t*)0x7fff001fec80 = v4586;

    // 0x14293f064: mov qword ptr [r10 + rdi], r9
    *(uint8_t*)0x7fff001fec87 = t373;
    *(uint8_t*)0x7fff001fec86 = t374;
    *(uint8_t*)0x7fff001fec85 = t375;
    *(uint8_t*)0x7fff001fec84 = t376;
    *(uint8_t*)0x7fff001fec83 = t377;
    *(uint8_t*)0x7fff001fec82 = t378;
    *(uint8_t*)0x7fff001fec81 = t379;
    *(uint64_t*)0x7fff001fec80 = v4504;

    // 0x14293f09a: mov qword ptr [rax + rdi], rcx
    *(uint8_t*)0x7fff001fec87 = t380;
    *(uint8_t*)0x7fff001fec86 = t381;
    *(uint8_t*)0x7fff001fec85 = t382;
    *(uint8_t*)0x7fff001fec84 = t383;
    *(uint8_t*)0x7fff001fec83 = t384;
    *(uint8_t*)0x7fff001fec82 = t385;
    *(uint8_t*)0x7fff001fec81 = t386;
    *(uint64_t*)0x7fff001fec80 = v4677;

    // 0x14293f158: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v2939;

    // 0x14293f171: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4916;

    // 0x14293f17b: cmp ecx, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x14293f182: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x2;

    // 0x14293f2ae: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5335;

    // 0x14293f2bd: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t387;
    *(uint8_t*)0x7fff001fede6 = t388;
    *(uint8_t*)0x7fff001fede5 = t389;
    *(uint8_t*)0x7fff001fede4 = t390;
    *(uint8_t*)0x7fff001fede3 = t391;
    *(uint8_t*)0x7fff001fede2 = t392;
    *(uint8_t*)0x7fff001fede1 = t393;
    *(uint64_t*)0x7fff001fede0 = v5360;

    // 0x14293f2c5: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t394;
    *(uint8_t*)0x7fff001fecfe = t395;
    *(uint8_t*)0x7fff001fecfd = t396;
    *(uint8_t*)0x7fff001fecfc = t397;
    *(uint8_t*)0x7fff001fecfb = t398;
    *(uint8_t*)0x7fff001fecfa = t399;
    *(uint8_t*)0x7fff001fecf9 = t400;
    *(uint64_t*)0x7fff001fecf8 = v5373;

    // 0x14293f34e: mov qword ptr [rbp - 0x58], rdi
    *(uint8_t*)0x7fff001feddf = 0xa8;
    *(uint8_t*)0x7fff001fedde = 0x6f;
    *(uint8_t*)0x7fff001feddd = 0x8f;
    *(uint8_t*)0x7fff001feddc = 0x6e;
    *(uint8_t*)0x7fff001feddb = 0xfe;
    *(uint8_t*)0x7fff001fedda = 0xaf;
    *(uint8_t*)0x7fff001fedd9 = 0x73;
    *(uint64_t*)0x7fff001fedd8 = v5527;

    // 0x14293f3c5: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f3ce: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f405: cmp r10d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f40c: test r9d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f423: test r8d, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f431: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x14293f487: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = 0x46;
    *(uint8_t*)0x7fff001fed0e = 0x50;
    *(uint8_t*)0x7fff001fed0d = 0x54;
    *(uint8_t*)0x7fff001fed0c = 0x5b;
    *(uint8_t*)0x7fff001fed0b = 0x62;
    *(uint8_t*)0x7fff001fed0a = 0x92;
    *(uint8_t*)0x7fff001fed09 = 0x1b;
    *(uint64_t*)0x7fff001fed08 = v5917;

    // 0x14293f4c2: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x46;
    *(uint8_t*)0x7fff001fed16 = 0x50;
    *(uint8_t*)0x7fff001fed15 = 0x54;
    *(uint8_t*)0x7fff001fed14 = 0x5b;
    *(uint8_t*)0x7fff001fed13 = 0x62;
    *(uint8_t*)0x7fff001fed12 = 0x92;
    *(uint8_t*)0x7fff001fed11 = 0x1b;
    *(uint64_t*)0x7fff001fed10 = v6027;

    // 0x14293f59f: mov qword ptr [rbp - 0x130], r10
    *(uint8_t*)0x7fff001fed07 = 0x6c;
    *(uint8_t*)0x7fff001fed06 = 0x51;
    *(uint8_t*)0x7fff001fed05 = 0x59;
    *(uint8_t*)0x7fff001fed04 = 0x9f;
    *(uint8_t*)0x7fff001fed03 = 0xc8;
    *(uint8_t*)0x7fff001fed02 = 0x15;
    *(uint8_t*)0x7fff001fed01 = 0x45;
    *(uint64_t*)0x7fff001fed00 = v6284;

    // 0x14293f5f2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5f27106d14c7d62b;

    // 0x14293f5ff: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6398;

    // 0x14293f60f: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v6422;

    // 0x14293f721: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6738;

    // 0x14293f74a: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = t401;
    *(uint8_t*)0x7fff001fee2d = t401;

    // 0x14293f751: mov qword ptr [rbp - 0x38], r15
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v6788;

    // 0x14293f82e: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0xd5;
    *(uint8_t*)0x7fff001fed36 = 0xcc;
    *(uint8_t*)0x7fff001fed35 = 0x8e;
    *(uint8_t*)0x7fff001fed34 = 0xfa;
    *(uint8_t*)0x7fff001fed33 = 0x6f;
    *(uint8_t*)0x7fff001fed32 = 0x22;
    *(uint8_t*)0x7fff001fed31 = 0x4;
    *(uint64_t*)0x7fff001fed30 = v7043;

    // 0x14293f84f: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0xd7;
    *(uint8_t*)0x7fff001fed2e = 0x52;
    *(uint8_t*)0x7fff001fed2d = 0x49;
    *(uint8_t*)0x7fff001fed2c = 0xe6;
    *(uint8_t*)0x7fff001fed2b = 0x74;
    *(uint8_t*)0x7fff001fed2a = 0x32;
    *(uint8_t*)0x7fff001fed29 = 0xec;
    *(uint64_t*)0x7fff001fed28 = v7083;

    // 0x14293f895: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x72;
    *(uint8_t*)0x7fff001fed3e = 0xcd;
    *(uint8_t*)0x7fff001fed3d = 0x7;
    *(uint8_t*)0x7fff001fed3c = 0x3;
    *(uint8_t*)0x7fff001fed3b = 0xb1;
    *(uint8_t*)0x7fff001fed3a = 0x27;
    *(uint8_t*)0x7fff001fed39 = 0x57;
    *(uint64_t*)0x7fff001fed38 = v7163;

    // 0x14293f8a8: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x28;

    // 0x14293f8bd: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v7183;

    // 0x14293f8c1: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6498;

    // 0x14293f8db: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v7259;

    // 0x14293f91e: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v7343;

    // 0x14293f93b: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7272;

    // 0x14293f959: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v7436;

    // 0x14293fa82: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t402;
    *(uint8_t*)0x7fff001fed1e = t403;
    *(uint8_t*)0x7fff001fed1d = t404;
    *(uint8_t*)0x7fff001fed1c = t405;
    *(uint8_t*)0x7fff001fed1b = t406;
    *(uint8_t*)0x7fff001fed1a = t407;
    *(uint8_t*)0x7fff001fed19 = t408;
    *(uint64_t*)0x7fff001fed18 = v7783;

    // 0x14293faa0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7822;

    // 0x14293fae8: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t409;
    *(uint8_t*)0x7fff001fee2f = t409;

    // 0x14293fb1d: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0xc;
    *(uint8_t*)0x7fff001fed26 = 0x34;
    *(uint8_t*)0x7fff001fed25 = 0x25;
    *(uint8_t*)0x7fff001fed24 = 0x5f;
    *(uint8_t*)0x7fff001fed23 = 0x8;
    *(uint8_t*)0x7fff001fed22 = 0xb9;
    *(uint8_t*)0x7fff001fed21 = 0x41;
    *(uint64_t*)0x7fff001fed20 = v7976;

    // 0x14293fb73: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v8111;

    // 0x14293fb7e: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xa9;
    *(uint8_t*)0x7fff001fedc6 = 0x97;
    *(uint8_t*)0x7fff001fedc5 = 0xff;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x32;
    *(uint8_t*)0x7fff001fedc2 = 0x34;
    *(uint8_t*)0x7fff001fedc1 = 0xd4;
    *(uint64_t*)0x7fff001fedc0 = v8133;

    // 0x14293fc04: and r14d, 0x5e076e6
    *(bytes<0>*)<sym> = t410;

    // 0x14293fc0d: cmp rax, rcx
    *(bytes<0>*)<sym> = t411;

    // 0x14293fc13: or edx, r14d
    *(bytes<0>*)<sym> = t412;

    // 0x14293fc16: cmp rcx, rdi
    *(bytes<0>*)<sym> = t413;

    // 0x14293fc19: adc r10d, 0
    *(bytes<0>*)<sym> = t414;

    // 0x14293fc1d: sub r10d, edx
    *(bytes<0>*)<sym> = t415;

    // 0x14293fc20: add r10d, 0x6f03b73
    *(bytes<0>*)<sym> = t416;

    // 0x14293fc4f: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8390;

    // 0x14293fcaa: mov qword ptr [rbp - 0xa0], r9
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8543;

    // 0x14293fce5: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v8047;

    // 0x14293fd0b: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x40;
    *(uint8_t*)0x7fff001feda2 = 0x19;
    *(uint8_t*)0x7fff001feda1 = 0x31;
    *(uint64_t*)0x7fff001feda0 = v8722;

    // 0x14293fd37: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8770;

    // 0x14293fd44: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8790;

    // 0x14293fd4b: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8808;

    // 0x14293fd56: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t417;
    *(uint8_t*)0x7fff001fed86 = t418;
    *(uint8_t*)0x7fff001fed85 = t419;
    *(uint8_t*)0x7fff001fed84 = t420;
    *(uint8_t*)0x7fff001fed83 = t421;
    *(uint8_t*)0x7fff001fed82 = t422;
    *(uint8_t*)0x7fff001fed81 = t423;
    *(uint64_t*)0x7fff001fed80 = v8830;

    // 0x14293fd70: mov r8d, esi
    *(bytes<0>*)<sym> = t424;

    // 0x14293fdaa: movzx eax, al
    *(bytes<0>*)<sym> = t425;
    *(bytes<0>*)<sym> = t426;

    // 0x14293fdd0: mov eax, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x14293fdda: or eax, r13d
    *(bytes<0>*)<sym> = t428;

    // 0x14293fddd: lea ecx, [r14 + r13]
    *(bytes<0>*)<sym> = t429;

    // 0x14293fde3: sub ecx, eax
    *(bytes<0>*)<sym> = t430;

    // 0x14293fde5: mov edi, r14d
    *(bytes<0>*)<sym> = t427;

    // 0x14293fded: and edi, eax
    *(bytes<0>*)<sym> = t431;

    // 0x14293fdef: and edx, eax
    *(bytes<0>*)<sym> = t432;

    // 0x14293fdf1: and ecx, eax
    *(bytes<0>*)<sym> = t433;

    // 0x14293fdfa: mov r11d, r8d
    *(bytes<0>*)<sym> = t434;

    // 0x14293fdfd: and r11d, eax
    *(bytes<0>*)<sym> = t435;

    // 0x14293fe0d: lea r10d, [r8 + r9]
    *(bytes<0>*)<sym> = t436;

    // 0x14293fe11: or r8d, r9d
    *(bytes<0>*)<sym> = t437;

    // 0x14293fe16: cmp edi, edx
    *(bytes<0>*)<sym> = t438;

    // 0x14293fe1d: cmp ecx, edx
    *(bytes<0>*)<sym> = t439;

    // 0x14293fe22: add r10d, eax
    *(bytes<0>*)<sym> = t440;

    // 0x14293fe28: and edx, r12d
    *(bytes<0>*)<sym> = t441;

    // 0x14293fe2b: sub r10d, r8d
    *(bytes<0>*)<sym> = t442;

    // 0x14293fe2e: sub r10d, ebx
    *(bytes<0>*)<sym> = t443;

    // 0x14293fe31: and r12d, r10d
    *(bytes<0>*)<sym> = t444;

    // 0x14293fe46: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t445;
    *(uint8_t*)0x7fff001fede6 = t446;
    *(uint8_t*)0x7fff001fede5 = t447;
    *(uint8_t*)0x7fff001fede4 = t448;
    *(uint8_t*)0x7fff001fede3 = t449;
    *(uint8_t*)0x7fff001fede2 = t450;
    *(uint8_t*)0x7fff001fede1 = t451;
    *(uint64_t*)0x7fff001fede0 = v9201;

    // 0x14293fe4a: mov edi, r14d
    *(bytes<0>*)<sym> = t452;

    // 0x14293fe4d: or edi, r10d
    *(bytes<0>*)<sym> = t453;

    // 0x14293fe53: cmp r11d, edx
    *(bytes<0>*)<sym> = t454;

    // 0x14293fe6f: mov qword ptr [r11 + r13], r14
    *(uint8_t*)0x7fff001ff00f = 0x46;
    *(uint8_t*)0x7fff001ff00e = 0x50;
    *(uint8_t*)0x7fff001ff00d = 0x54;
    *(uint8_t*)0x7fff001ff00c = 0x5b;
    *(uint8_t*)0x7fff001ff00b = 0x62;
    *(uint8_t*)0x7fff001ff00a = 0x92;
    *(uint8_t*)0x7fff001ff009 = 0x1b;
    *(uint64_t*)0x7fff001ff008 = v9251;

    // 0x14293fe73: add r9d, eax
    *(bytes<0>*)<sym> = t455;

    // 0x14293fe79: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t456;

    // 0x14293fe84: and r11d, eax
    *(bytes<0>*)<sym> = t457;

    // 0x14293fe87: or r11d, r15d
    *(bytes<0>*)<sym> = t458;

    // 0x14293fe8c: cmp r12d, edx
    *(bytes<0>*)<sym> = t459;

    // 0x14293fe9a: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0xa9;
    *(uint8_t*)0x7fff001fee46 = 0x97;
    *(uint8_t*)0x7fff001fee45 = 0xff;
    *(uint8_t*)0x7fff001fee44 = 0xff;
    *(uint8_t*)0x7fff001fee43 = 0x32;
    *(uint8_t*)0x7fff001fee42 = 0x34;
    *(uint8_t*)0x7fff001fee41 = 0xd4;
    *(uint64_t*)0x7fff001fee40 = v9322;

    // 0x14293fea5: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x1;
    *(uint8_t*)0x7fff001fee4b = 0x40;
    *(uint8_t*)0x7fff001fee4a = 0x19;
    *(uint8_t*)0x7fff001fee49 = 0x31;
    *(uint64_t*)0x7fff001fee48 = v9335;

    // 0x14293feb1: mov qword ptr [r12 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t460;
    *(uint8_t*)0x7fff001fee76 = t461;
    *(uint8_t*)0x7fff001fee75 = t462;
    *(uint8_t*)0x7fff001fee74 = t463;
    *(uint8_t*)0x7fff001fee73 = t464;
    *(uint8_t*)0x7fff001fee72 = t465;
    *(uint8_t*)0x7fff001fee71 = t466;
    *(uint64_t*)0x7fff001fee70 = v9348;

    // 0x14293feb6: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8991;

    // 0x14293fec1: add r8d, ebx
    *(bytes<0>*)<sym> = t467;

    // 0x14293fec4: neg r8d
    *(bytes<0>*)<sym> = t468;

    // 0x14293fec9: test r8d, 0x1ffffff
    *(bytes<0>*)<sym> = t469;

    // 0x14293fed3: and edx, ebx
    *(bytes<0>*)<sym> = t470;

    // 0x14293fed5: or edx, eax
    *(bytes<0>*)<sym> = t471;

    // 0x14293fed7: add edx, edi
    *(bytes<0>*)<sym> = t472;

    // 0x14293fedd: add esi, r10d
    *(bytes<0>*)<sym> = t473;

    // 0x14293fee0: add esi, r11d
    *(bytes<0>*)<sym> = t474;

    // 0x14293fee3: sub esi, edx
    *(bytes<0>*)<sym> = t475;

    // 0x14293ff0e: mov qword ptr [r12 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t476;
    *(uint8_t*)0x7fff001fef2e = t477;
    *(uint8_t*)0x7fff001fef2d = t478;
    *(uint8_t*)0x7fff001fef2c = t479;
    *(uint8_t*)0x7fff001fef2b = t480;
    *(uint8_t*)0x7fff001fef2a = t481;
    *(uint8_t*)0x7fff001fef29 = t482;
    *(uint64_t*)0x7fff001fef28 = v9501;

    // 0x14293ff60: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x46;
    *(uint8_t*)0x7fff001fef36 = 0x50;
    *(uint8_t*)0x7fff001fef35 = 0x54;
    *(uint8_t*)0x7fff001fef34 = 0x5b;
    *(uint8_t*)0x7fff001fef33 = 0x62;
    *(uint8_t*)0x7fff001fef32 = 0x92;
    *(uint8_t*)0x7fff001fef31 = 0x1b;
    *(uint64_t*)0x7fff001fef30 = v9599;

    // 0x14293ff7c: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t483;
    *(uint8_t*)0x7fff001fef3e = t484;
    *(uint8_t*)0x7fff001fef3d = t485;
    *(uint8_t*)0x7fff001fef3c = t486;
    *(uint8_t*)0x7fff001fef3b = t487;
    *(uint8_t*)0x7fff001fef3a = t488;
    *(uint8_t*)0x7fff001fef39 = t489;
    *(uint64_t*)0x7fff001fef38 = v9634;

    // 0x14293ffb4: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t490;
    *(uint8_t*)0x7fff001fef46 = t491;
    *(uint8_t*)0x7fff001fef45 = t492;
    *(uint8_t*)0x7fff001fef44 = t493;
    *(uint8_t*)0x7fff001fef43 = t494;
    *(uint8_t*)0x7fff001fef42 = t495;
    *(uint8_t*)0x7fff001fef41 = t496;
    *(uint64_t*)0x7fff001fef40 = v9717;

    // 0x1429400f0: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t497;
    *(uint8_t*)0x7fff001fef66 = t498;
    *(uint8_t*)0x7fff001fef65 = t499;
    *(uint8_t*)0x7fff001fef64 = t500;
    *(uint8_t*)0x7fff001fef63 = t501;
    *(uint8_t*)0x7fff001fef62 = t502;
    *(uint8_t*)0x7fff001fef61 = t503;
    *(uint64_t*)0x7fff001fef60 = v10104;

    // 0x142940111: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t504;
    *(uint8_t*)0x7fff001fef96 = t505;
    *(uint8_t*)0x7fff001fef95 = t506;
    *(uint8_t*)0x7fff001fef94 = t507;
    *(uint8_t*)0x7fff001fef93 = t508;
    *(uint8_t*)0x7fff001fef92 = t509;
    *(uint8_t*)0x7fff001fef91 = t510;
    *(uint64_t*)0x7fff001fef90 = v10139;

    // 0x142940182: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = v10263;

    // 0x14294018a: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v10255;

    // 0x1429401fa: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t511;
    *(uint8_t*)0x7fff001fefb6 = t512;
    *(uint8_t*)0x7fff001fefb5 = t513;
    *(uint8_t*)0x7fff001fefb4 = t514;
    *(uint8_t*)0x7fff001fefb3 = t515;
    *(uint8_t*)0x7fff001fefb2 = t516;
    *(uint8_t*)0x7fff001fefb1 = t517;
    *(uint64_t*)0x7fff001fefb0 = v10417;

    // 0x142940273: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x97;
    *(uint8_t*)0x7fff001fefde = 0x84;
    *(uint8_t*)0x7fff001fefdd = 0xcb;
    *(uint8_t*)0x7fff001fefdc = 0x18;
    *(uint8_t*)0x7fff001fefdb = 0x45;
    *(uint8_t*)0x7fff001fefda = 0x30;
    *(uint8_t*)0x7fff001fefd9 = 0x53;
    *(uint64_t*)0x7fff001fefd8 = v10546;

    // 0x14294028f: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t518;
    *(uint8_t*)0x7fff001fefe6 = t519;
    *(uint8_t*)0x7fff001fefe5 = t520;
    *(uint8_t*)0x7fff001fefe4 = t521;
    *(uint8_t*)0x7fff001fefe3 = t522;
    *(uint8_t*)0x7fff001fefe2 = t523;
    *(uint8_t*)0x7fff001fefe1 = t524;
    *(uint64_t*)0x7fff001fefe0 = v10575;

    // 0x1403a7ad0: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x7a;
    *(uint64_t*)0x7fff001fee38 = 0x1403a7ad5;

    // 0x1403a7add: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x7a;
    *(uint64_t*)0x7fff001feff8 = 0x1403a7ae1;

    // 0x4650545b62922e40: add byte ptr [rax], al
    *(uint8_t*)0x4650545b62921b7e = 0x3c;
```
