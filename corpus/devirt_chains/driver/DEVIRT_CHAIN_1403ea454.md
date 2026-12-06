# Devirtualized pseudocode — chain driver_1403ea454

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403ea454` |
| seed | `0xb6412ef8c722009a` |
| insns_emulated | `4000` |
| expected_insns | `2448` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb92cee7ad4d3420` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1691 |
| raw mem_writes | 6664 |
| stmts after lifting | 8355 |
| constant-only writes before fold | 6721 |
| constant-only writes after fold  | 6721 |
| byte-stores coalesced | 286 |
| stmts killed by DCE | 6011 |
| CSE duplicate RHS avoided | 49 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x48fc0a871f53ed69
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xeb92cee7ad4d3422
```

## CSE common sub-expressions

```
    t1 = (v3550 >> 0x23)
    t2 = (0x8 + v3548)
    t3 = (v3559 & v3561)
    t4 = zext<?>(v3578)
    t5 = zext<?>(v3581)
    t6 = (v3582 << 0x23)
    t7 = (v3590 | v3563)
    t8 = (v3604 - v3597)
    t9 = (v3835 - v3548)
   t10 = (v3948 - v3548)
   t11 = (0x2 + v3548)
   t12 = (v3978 & v3980)
   t13 = zext<?>(v3997)
   t14 = (v3998 << 0x23)
   t15 = (v4008 | v3982)
   t16 = (v4231 - v4015)
   t17 = (v4362 - v4015)
   t18 = (v4401 & v3980)
   t19 = (v4421 >> 0x23)
   t20 = (v4399 + 0x8)
   t21 = (v4430 & v3980)
   t22 = zext<?>(v4453)
   t23 = zext<?>(v4456)
   t24 = (v4457 << 0x23)
   t25 = (v4467 | v4438)
   t26 = (v4690 - v4474)
   t27 = (v4848 - v4474)
   t28 = (v5104 - v5106)
   t29 = (v5242 - v5106)
   t30 = (0x2 + v5106)
   t31 = (v5274 & v5276)
   t32 = zext<?>(v5293)
   t33 = (v5294 << 0x23)
   t34 = (v5304 | v5278)
   t35 = (v5531 - v5311)
   t36 = (v5658 - v5311)
   t37 = (v7597 ^ v7593)
   t38 = (v7599 * v7593)
   t39 = (v7610 >> 0x3c)
   t40 = (v7619 >> 0x20)
   t41 = (v7621 >> (zext<64>(extract<7:0>(v7612)) & 0x3f))
   t42 = (v7628 ^ v7606)
   t43 = (v7645 * v7593)
   t44 = (v7658 ^ v7656)
   t45 = (v7660 * v7656)
   t46 = (v7671 >> 0x3c)
   t47 = (v7680 >> 0x20)
   t48 = (v7682 >> (zext<64>(extract<7:0>(v7673)) & 0x3f))
   t49 = (v7689 ^ v7667)
   t50 = (v7696 * v7656)
   t51 = (v7703 ^ v7652)
   t52 = (v7716 ^ v7714)
   t53 = (v7718 * v7714)
   t54 = (v7729 >> 0x3c)
   t55 = (v7738 >> 0x20)
   t56 = (v7740 >> (zext<64>(extract<7:0>(v7731)) & 0x3f))
   t57 = (v7754 ^ v7707)
   t58 = (v7747 ^ v7725)
   t59 = (v7763 * v7714)
   t60 = (v7770 ^ v7652)
   t61 = (v7781 ^ v7774)
   t62 = (v7783 | v7756)
   t63 = (v7799 ^ v7797)
   t64 = (v7801 * v7797)
   t65 = (v7812 >> 0x3c)
   t66 = (v7821 >> 0x20)
   t67 = (v7823 >> (zext<64>(extract<7:0>(v7814)) & 0x3f))
   t68 = (v7830 ^ v7808)
   t69 = (v7837 * v7797)
   t70 = (v7844 ^ v7652)
   t71 = (v7855 ^ v7848)
   t72 = (v7857 | v7790)
   t73 = concat(0x0, ((v7936 == 1) ? 0x1 : 0x0))
   t74 = zext<?>(v7980)
   t75 = zext<?>(v7988)
   t76 = (v8066 * v7989)
   t77 = (v8092 + v8100)
   t78 = zext<?>(v8125)
   t79 = (v8130 | v8128)
   t80 = -(v8132)
   t81 = (v8139 + v8126)
   t82 = (v8147 + 0xfff)
   t83 = (v8126 + v8128)
   t84 = concat(0x0, ((v8180 == 1) ? 0x1 : 0x0))
   t85 = zext<?>(v8196)
   t86 = (v8197 << 0x23)
   t87 = (v8155 & v8212)
   t88 = (v8214 | v8205)
   t89 = (v8230 - v8221)
   t90 = zext<?>(v8328)
   t91 = (v8329 - v8221)
   t92 = (v8221 + v8301)
   t93 = (v8336 - v8301)
   t94 = (v8123 >> 0x36)
   t95 = (v8352 * v7996)
   t96 = (v8384 + v8344)
   t97 = (v8396 - v8377)
   t98 = (v8438 >> 0xc)
   t99 = (v8447 - v8377)
  t100 = (v8377 + v8406)
  t101 = (v8449 - v8406)
  t102 = (v8465 * v7996)
  t103 = (v8473 + v8457)
  t104 = (v8514 - v8516)
  t105 = (v8537 | v7996)
  t106 = (v8546 * v8518)
  t107 = (v8548 + v8516)
  t108 = (v8560 - v8228)
  t109 = (v8562 * v8539)
  t110 = (v8570 + v8228)
  t111 = (v8950 | v7876)
  t112 = (v9003 & v9005)
  t113 = (v9007 + v9007)
  t114 = (v9005 + v9022)
  t115 = (v9024 - v9014)
  t116 = (v9026 & v8830)
  t117 = (v9043 >> 0x23)
  t118 = (v9005 >> 0x22)
  t119 = zext<?>(v9059)
  t120 = zext<?>(v9075)
  t121 = (v9028 & v8830)
  t122 = zext<?>(v9099)
  t123 = zext<?>(v9108)
  t124 = (v9109 << 0x23)
  t125 = (v9117 | v9084)
  t126 = (v9133 - v9124)
  t127 = (v9149 - v9124)
  t128 = (v9159 - v9145)
  t129 = (v9145 + v9124)
  t130 = (v9161 * v8948)
  t131 = (v9179 + v9169)
  t132 = (v9212 * v8539)
  t133 = (v9220 + v3429)
  t134 = (v9151 * v8539)
  t135 = (v9243 + v9124)
  t136 = (v9266 - v9131)
  t137 = (v8440 - v9131)
  t138 = (v9280 - v9276)
  t139 = (v9288 * v9177)
  t140 = (v9296 + v9276)
  t141 = (v9300 + v9131)
  t142 = (v9447 - v9451)
  t143 = (v9461 + v9453)
  t144 = (v9601 - v9517)
  t145 = (v9613 + v9605)
  t146 = (v9745 - v9517)
  t147 = (v9765 + v9757)
  t148 = (v9897 - v9517)
  t149 = (v9925 + v9917)
  t150 = (v10059 - v9517)
  t151 = (v10105 - v9517)
  t152 = (v10149 + v10141)
  t153 = (v10168 - v9517)
  t154 = (v10252 + v10244)
  t155 = (v10292 * v8952)
  t156 = (v10300 + v10284)
  t157 = (v10325 * v10327)
  t158 = (v10329 + v3021)
  t159 = (v10653 * v10327)
  t160 = (v10681 + v10661)
  t161 = (v10697 + v10689)
  t162 = (v10699 + v8104)
  t163 = zext<?>(v11521)
  t164 = zext<?>(v11598)
  t165 = zext<?>(v11675)
  t166 = zext<?>(v11828)
  t167 = zext<?>(v12057)
  t168 = zext<?>(v12096)
  t169 = zext<?>(v12173)
  t170 = zext<?>(v12288)
  t171 = zext<?>(v12327)
  t172 = zext<?>(v12366)
  t173 = (v12717 ^ v12514)
  t174 = (v13057 * v13055)
  t175 = (v13063 >> 0x20)
  t176 = (v13072 >> 0x3c)
  t177 = (v13065 >> (zext<64>(extract<7:0>(v13074)) & 0x3f))
  t178 = (v13081 ^ v13059)
  t179 = (v13090 * v13055)
  t180 = (v13097 ^ v13051)
  t181 = (v13122 * v13101)
  t182 = -(v13124)
  t183 = (v13140 * v13101)
  t184 = (v13146 ^ v13051)
  t185 = (v13148 ^ v13142)
  t186 = (v13162 * v13101)
  t187 = (v13168 - v13164)
  t188 = extract<63:56>(v2048)
  t189 = extract<55:48>(v2048)
  t190 = extract<47:40>(v2048)
  t191 = extract<39:32>(v2048)
  t192 = extract<31:24>(v2048)
  t193 = extract<23:16>(v2048)
  t194 = extract<15:8>(v2048)
  t195 = extract<63:56>(v2050)
  t196 = extract<55:48>(v2050)
  t197 = extract<47:40>(v2050)
  t198 = extract<39:32>(v2050)
  t199 = extract<31:24>(v2050)
  t200 = extract<23:16>(v2050)
  t201 = extract<15:8>(v2050)
  t202 = extract<63:56>(v2054)
  t203 = extract<55:48>(v2054)
  t204 = extract<47:40>(v2054)
  t205 = extract<39:32>(v2054)
  t206 = extract<31:24>(v2054)
  t207 = extract<23:16>(v2054)
  t208 = extract<15:8>(v2054)
  t209 = extract<63:56>(v2058)
  t210 = extract<55:48>(v2058)
  t211 = extract<47:40>(v2058)
  t212 = extract<39:32>(v2058)
  t213 = extract<31:24>(v2058)
  t214 = extract<23:16>(v2058)
  t215 = extract<15:8>(v2058)
  t216 = extract<63:56>(v2056)
  t217 = extract<55:48>(v2056)
  t218 = extract<47:40>(v2056)
  t219 = extract<39:32>(v2056)
  t220 = extract<31:24>(v2056)
  t221 = extract<23:16>(v2056)
  t222 = extract<15:8>(v2056)
  t223 = extract<63:56>(v2051)
  t224 = extract<55:48>(v2051)
  t225 = extract<47:40>(v2051)
  t226 = extract<39:32>(v2051)
  t227 = extract<31:24>(v2051)
  t228 = extract<23:16>(v2051)
  t229 = extract<15:8>(v2051)
  t230 = extract<63:56>(v2053)
  t231 = extract<55:48>(v2053)
  t232 = extract<47:40>(v2053)
  t233 = extract<39:32>(v2053)
  t234 = extract<31:24>(v2053)
  t235 = extract<23:16>(v2053)
  t236 = extract<15:8>(v2053)
  t237 = extract<63:56>(v2055)
  t238 = extract<55:48>(v2055)
  t239 = extract<47:40>(v2055)
  t240 = extract<39:32>(v2055)
  t241 = extract<31:24>(v2055)
  t242 = extract<23:16>(v2055)
  t243 = extract<15:8>(v2055)
  t244 = extract<63:56>(v2057)
  t245 = extract<55:48>(v2057)
  t246 = extract<47:40>(v2057)
  t247 = extract<39:32>(v2057)
  t248 = extract<31:24>(v2057)
  t249 = extract<23:16>(v2057)
  t250 = extract<15:8>(v2057)
  t251 = extract<63:56>(v2403)
  t252 = extract<55:48>(v2403)
  t253 = extract<47:40>(v2403)
  t254 = extract<39:32>(v2403)
  t255 = extract<31:24>(v2403)
  t256 = extract<23:16>(v2403)
  t257 = extract<15:8>(v2403)
  t258 = extract<63:56>(v2059)
  t259 = extract<55:48>(v2059)
  t260 = extract<47:40>(v2059)
  t261 = extract<39:32>(v2059)
  t262 = extract<31:24>(v2059)
  t263 = extract<23:16>(v2059)
  t264 = extract<15:8>(v2059)
  t265 = extract<63:56>(v2049)
  t266 = extract<55:48>(v2049)
  t267 = extract<47:40>(v2049)
  t268 = extract<39:32>(v2049)
  t269 = extract<31:24>(v2049)
  t270 = extract<23:16>(v2049)
  t271 = extract<15:8>(v2049)
  t272 = extract<63:56>(v2805)
  t273 = extract<55:48>(v2805)
  t274 = extract<47:40>(v2805)
  t275 = extract<39:32>(v2805)
  t276 = extract<31:24>(v2805)
  t277 = extract<23:16>(v2805)
  t278 = extract<15:8>(v2805)
  t279 = extract<63:56>(v2818)
  t280 = extract<55:48>(v2818)
  t281 = extract<47:40>(v2818)
  t282 = extract<39:32>(v2818)
  t283 = extract<31:24>(v2818)
  t284 = extract<23:16>(v2818)
  t285 = extract<15:8>(v2818)
  t286 = extract<63:56>(v2897)
  t287 = extract<55:48>(v2897)
  t288 = extract<47:40>(v2897)
  t289 = extract<39:32>(v2897)
  t290 = extract<31:24>(v2897)
  t291 = extract<23:16>(v2897)
  t292 = extract<15:8>(v2897)
  t293 = extract<63:56>(v2930)
  t294 = extract<55:48>(v2930)
  t295 = extract<47:40>(v2930)
  t296 = extract<39:32>(v2930)
  t297 = extract<31:24>(v2930)
  t298 = extract<23:16>(v2930)
  t299 = extract<15:8>(v2930)
  t300 = extract<63:56>(v2956)
  t301 = extract<55:48>(v2956)
  t302 = extract<47:40>(v2956)
  t303 = extract<39:32>(v2956)
  t304 = extract<31:24>(v2956)
  t305 = extract<23:16>(v2956)
  t306 = extract<15:8>(v2956)
  t307 = extract<63:56>(v2982)
  t308 = extract<55:48>(v2982)
  t309 = extract<47:40>(v2982)
  t310 = extract<39:32>(v2982)
  t311 = extract<31:24>(v2982)
  t312 = extract<23:16>(v2982)
  t313 = extract<15:8>(v2982)
  t314 = extract<63:56>(v2995)
  t315 = extract<55:48>(v2995)
  t316 = extract<47:40>(v2995)
  t317 = extract<39:32>(v2995)
  t318 = extract<31:24>(v2995)
  t319 = extract<23:16>(v2995)
  t320 = extract<15:8>(v2995)
  t321 = extract<63:56>(v3008)
  t322 = extract<55:48>(v3008)
  t323 = extract<47:40>(v3008)
  t324 = extract<39:32>(v3008)
  t325 = extract<31:24>(v3008)
  t326 = extract<23:16>(v3008)
  t327 = extract<15:8>(v3008)
  t328 = extract<63:56>(v3021)
  t329 = extract<55:48>(v3021)
  t330 = extract<47:40>(v3021)
  t331 = extract<39:32>(v3021)
  t332 = extract<31:24>(v3021)
  t333 = extract<23:16>(v3021)
  t334 = extract<15:8>(v3021)
  t335 = (v3563 - 0x8)
  t336 = extract<31:0>(v3552)
  t337 = (v3578 + zext<?>(v3572))
  t338 = (v3982 - 0x2)
  t339 = (extract<31:0>(v3552) + zext<?>(v3991))
  t340 = extract<63:56>(v4403)
  t341 = extract<55:48>(v4403)
  t342 = extract<47:40>(v4403)
  t343 = extract<39:32>(v4403)
  t344 = extract<31:24>(v4403)
  t345 = extract<23:16>(v4403)
  t346 = extract<15:8>(v4403)
  t347 = (v4438 - 0x8)
  t348 = extract<31:0>(v4423)
  t349 = (v4453 + zext<?>(v4447))
  t350 = (v5278 - v4403)
  t351 = (extract<31:0>(v4423) + zext<?>(v5287))
  t352 = (extract<31:0>(v7938) | 0x1)
  t353 = (v7980 & 0x1)
  t354 = extract<63:56>(v8104)
  t355 = extract<55:48>(v8104)
  t356 = extract<47:40>(v8104)
  t357 = extract<39:32>(v8104)
  t358 = extract<31:24>(v8104)
  t359 = extract<23:16>(v8104)
  t360 = extract<15:8>(v8104)
  t361 = extract<31:0>(v8123)
  t362 = (v8163 - v8128)
  t363 = (v8163 - v8155)
  t364 = (extract<31:0>(v8186) - zext<?>(v8190))
  t365 = (0xfff & extract<31:0>(v8326))
  t366 = extract<63:56>(v7996)
  t367 = extract<55:48>(v7996)
  t368 = extract<47:40>(v7996)
  t369 = extract<39:32>(v7996)
  t370 = extract<31:24>(v7988)
  t371 = extract<23:16>(v7988)
  t372 = extract<15:8>(v7988)
  t373 = extract<63:56>(v8518)
  t374 = extract<55:48>(v8518)
  t375 = extract<47:40>(v8518)
  t376 = extract<39:32>(v8518)
  t377 = extract<31:24>(v8518)
  t378 = extract<23:16>(v8518)
  t379 = extract<15:8>(v8518)
  t380 = extract<63:56>(v8574)
  t381 = extract<55:48>(v8574)
  t382 = extract<47:40>(v8574)
  t383 = extract<39:32>(v8574)
  t384 = extract<31:24>(v8574)
  t385 = extract<23:16>(v8574)
  t386 = extract<15:8>(v8574)
  t387 = extract<63:56>(v8611)
  t388 = extract<55:48>(v8611)
  t389 = extract<47:40>(v8611)
  t390 = extract<39:32>(v8611)
  t391 = extract<31:24>(v8611)
  t392 = extract<23:16>(v8611)
  t393 = extract<15:8>(v8611)
  t394 = extract<63:56>(v8388)
  t395 = extract<55:48>(v8388)
  t396 = extract<47:40>(v8388)
  t397 = extract<39:32>(v8388)
  t398 = extract<31:24>(v8388)
  t399 = extract<23:16>(v8388)
  t400 = extract<15:8>(v8388)
  t401 = extract<63:56>(v8488)
  t402 = extract<55:48>(v8488)
  t403 = extract<47:40>(v8488)
  t404 = extract<39:32>(v8488)
  t405 = extract<31:24>(v8488)
  t406 = extract<23:16>(v8488)
  t407 = extract<15:8>(v8488)
  t408 = extract<63:56>(v8552)
  t409 = extract<55:48>(v8552)
  t410 = extract<47:40>(v8552)
  t411 = extract<39:32>(v8552)
  t412 = extract<31:24>(v8552)
  t413 = extract<23:16>(v8552)
  t414 = extract<15:8>(v8552)
  t415 = extract<63:56>(v8882)
  t416 = extract<55:48>(v8882)
  t417 = extract<47:40>(v8882)
  t418 = extract<39:32>(v8882)
  t419 = extract<31:24>(v8882)
  t420 = extract<23:16>(v8882)
  t421 = extract<15:8>(v8882)
  t422 = extract<63:56>(v8952)
  t423 = extract<55:48>(v8952)
  t424 = extract<47:40>(v8952)
  t425 = extract<39:32>(v8952)
  t426 = extract<31:24>(v8952)
  t427 = extract<23:16>(v8952)
  t428 = extract<15:8>(v8952)
  t429 = (extract<31:0>(v9052) & 0x1aca34c9)
  t430 = (v9036 - v9022)
  t431 = (extract<31:0>(v9045) + zext<?>(v9069))
  t432 = (v9036 - v9084)
  t433 = (v9075 - (v9059 + zext<?>(v9093)))
  t434 = (v9099 + 0x1d651a64)
  t435 = extract<63:56>(v9183)
  t436 = extract<55:48>(v9183)
  t437 = extract<47:40>(v9183)
  t438 = extract<39:32>(v9183)
  t439 = extract<31:24>(v9183)
  t440 = extract<23:16>(v9183)
  t441 = extract<15:8>(v9183)
  t442 = extract<63:56>(v9224)
  t443 = extract<55:48>(v9224)
  t444 = extract<47:40>(v9224)
  t445 = extract<39:32>(v9224)
  t446 = extract<31:24>(v9224)
  t447 = extract<23:16>(v9224)
  t448 = extract<15:8>(v9224)
  t449 = extract<63:56>(v9247)
  t450 = extract<55:48>(v9247)
  t451 = extract<47:40>(v9247)
  t452 = extract<39:32>(v9247)
  t453 = extract<31:24>(v9247)
  t454 = extract<23:16>(v9247)
  t455 = extract<15:8>(v9247)
  t456 = extract<63:56>(v9308)
  t457 = extract<55:48>(v9308)
  t458 = extract<47:40>(v9308)
  t459 = extract<39:32>(v9308)
  t460 = extract<31:24>(v9308)
  t461 = extract<23:16>(v9308)
  t462 = extract<15:8>(v9308)
  t463 = extract<63:56>(v10304)
  t464 = extract<55:48>(v10304)
  t465 = extract<47:40>(v10304)
  t466 = extract<39:32>(v10304)
  t467 = extract<31:24>(v10304)
  t468 = extract<23:16>(v10304)
  t469 = extract<15:8>(v10304)
  t470 = extract<63:56>(v10333)
  t471 = extract<55:48>(v10333)
  t472 = extract<47:40>(v10333)
  t473 = extract<39:32>(v10333)
  t474 = extract<31:24>(v10333)
  t475 = extract<23:16>(v10333)
  t476 = extract<15:8>(v10333)
  t477 = extract<63:56>(v10741)
  t478 = extract<55:48>(v10741)
  t479 = extract<47:40>(v10741)
  t480 = extract<39:32>(v10741)
  t481 = extract<31:24>(v10741)
  t482 = extract<23:16>(v10741)
  t483 = extract<15:8>(v10741)
  t484 = extract<63:56>(v10747)
  t485 = extract<55:48>(v10747)
  t486 = extract<47:40>(v10747)
  t487 = extract<39:32>(v10747)
  t488 = extract<31:24>(v10747)
  t489 = extract<23:16>(v10747)
  t490 = extract<15:8>(v10747)
  t491 = extract<63:56>(v10753)
  t492 = extract<55:48>(v10753)
  t493 = extract<47:40>(v10753)
  t494 = extract<39:32>(v10753)
  t495 = extract<31:24>(v10753)
  t496 = extract<23:16>(v10753)
  t497 = extract<15:8>(v10753)
  t498 = extract<63:56>(v10761)
  t499 = extract<55:48>(v10761)
  t500 = extract<47:40>(v10761)
  t501 = extract<39:32>(v10761)
  t502 = extract<31:24>(v10761)
  t503 = extract<23:16>(v10761)
  t504 = extract<15:8>(v10761)
  t505 = extract<63:56>(v10773)
  t506 = extract<55:48>(v10773)
  t507 = extract<47:40>(v10773)
  t508 = extract<39:32>(v10773)
  t509 = extract<31:24>(v10773)
  t510 = extract<23:16>(v10773)
  t511 = extract<15:8>(v10773)
  t512 = extract<63:56>(v11041)
  t513 = extract<55:48>(v11041)
  t514 = extract<47:40>(v11041)
  t515 = extract<39:32>(v11041)
  t516 = extract<31:24>(v11041)
  t517 = extract<23:16>(v11041)
  t518 = extract<15:8>(v11041)
  t519 = extract<63:56>(v11088)
  t520 = extract<55:48>(v11088)
  t521 = extract<47:40>(v11088)
  t522 = extract<39:32>(v11088)
  t523 = extract<31:24>(v11088)
  t524 = extract<23:16>(v11088)
  t525 = extract<15:8>(v11088)
  t526 = extract<63:56>(v10791)
  t527 = extract<55:48>(v10791)
  t528 = extract<47:40>(v10791)
  t529 = extract<39:32>(v10791)
  t530 = extract<31:24>(v10791)
  t531 = extract<23:16>(v10791)
  t532 = extract<15:8>(v10791)
  t533 = extract<63:56>(v10771)
  t534 = extract<55:48>(v10771)
  t535 = extract<47:40>(v10771)
  t536 = extract<39:32>(v10771)
  t537 = extract<31:24>(v10771)
  t538 = extract<23:16>(v10771)
  t539 = extract<15:8>(v10771)
  t540 = extract<63:56>(v11166)
  t541 = extract<55:48>(v11166)
  t542 = extract<47:40>(v11166)
  t543 = extract<39:32>(v11166)
  t544 = extract<31:24>(v11166)
  t545 = extract<23:16>(v11166)
  t546 = extract<15:8>(v11166)
  t547 = extract<63:56>(v10775)
  t548 = extract<55:48>(v10775)
  t549 = extract<47:40>(v10775)
  t550 = extract<39:32>(v10775)
  t551 = extract<31:24>(v10775)
  t552 = extract<23:16>(v10775)
  t553 = extract<15:8>(v10775)
  t554 = extract<63:56>(v10777)
  t555 = extract<55:48>(v10777)
  t556 = extract<47:40>(v10777)
  t557 = extract<39:32>(v10777)
  t558 = extract<31:24>(v10777)
  t559 = extract<23:16>(v10777)
  t560 = extract<15:8>(v10777)
  t561 = extract<63:56>(v10783)
  t562 = extract<55:48>(v10783)
  t563 = extract<47:40>(v10783)
  t564 = extract<39:32>(v10783)
  t565 = extract<31:24>(v10783)
  t566 = extract<23:16>(v10783)
  t567 = extract<15:8>(v10783)
  t568 = extract<63:56>(v11163)
  t569 = extract<55:48>(v11163)
  t570 = extract<47:40>(v11163)
  t571 = extract<39:32>(v11163)
  t572 = extract<31:24>(v11163)
  t573 = extract<23:16>(v11163)
  t574 = extract<15:8>(v11163)
  t575 = extract<63:56>(v10793)
  t576 = extract<55:48>(v10793)
  t577 = extract<47:40>(v10793)
  t578 = extract<39:32>(v10793)
  t579 = extract<31:24>(v10793)
  t580 = extract<23:16>(v10793)
  t581 = extract<15:8>(v10793)
  t582 = extract<63:56>(v10797)
  t583 = extract<55:48>(v10797)
  t584 = extract<47:40>(v10797)
  t585 = extract<39:32>(v10797)
  t586 = extract<31:24>(v10797)
  t587 = extract<23:16>(v10797)
  t588 = extract<15:8>(v10797)
  t589 = concat(v10854, v10855, v10856, v10857, v10858, v10859, v10860, v10861, v10835, v10836, v10837, v10838, v10839, v10840, v10841, v10842)
  t590 = concat(v10884, v10885, v10886, v10887, v10888, v10889, v10890, v10891, v10865, v10866, v10867, v10868, v10869, v10870, v10871, v10872)
  t591 = concat(v10925, v10926, v10927, v10928, v10929, v10930, v10931, v10932, v10914, v10915, v10916, v10917, v10918, v10919, v10920, v10921)
  t592 = concat(v11031, v11032, v11033, v11034, v11035, v11036, v11037, v11038, v10993, v10994, v10995, v10996, v10997, v10998, v10999, v11000)
  t593 = concat(v11221, v11222, v11223, v11224, v11225, v11226, v11227, v11228, v11210, v11211, v11212, v11213, v11214, v11215, v11216, v11217)
  t594 = concat(v11243, v11244, v11245, v11246, v11247, v11248, v11249, v11250, v11232, v11233, v11234, v11235, v11236, v11237, v11238, v11239)
  t595 = concat(v11284, v11285, v11286, v11287, v11288, v11289, v11290, v11291, v11265, v11266, v11267, v11268, v11269, v11270, v11271, v11272)
  t596 = concat(v11344, v11345, v11346, v11347, v11348, v11349, v11350, v11351, v11325, v11326, v11327, v11328, v11329, v11330, v11331, v11332)
  t597 = concat(v11374, v11375, v11376, v11377, v11378, v11379, v11380, v11381, v11355, v11356, v11357, v11358, v11359, v11360, v11361, v11362)
  t598 = concat(v11385, v11386, v11387, v11388, v11389, v11390, v11391, v11392, v11366, v11367, v11368, v11369, v11370, v11371, v11372, v11373)
  t599 = extract<63:56>(v12516)
  t600 = extract<55:48>(v12516)
  t601 = extract<47:40>(v12516)
  t602 = extract<39:32>(v12516)
  t603 = extract<31:24>(v12516)
  t604 = extract<23:16>(v12516)
  t605 = extract<15:8>(v12516)
  t606 = extract<63:56>(v12506)
  t607 = extract<55:48>(v12506)
  t608 = extract<47:40>(v12506)
  t609 = extract<39:32>(v12506)
  t610 = extract<31:24>(v12506)
  t611 = extract<23:16>(v12506)
  t612 = extract<15:8>(v12506)
  t613 = extract<63:56>(v12508)
  t614 = extract<55:48>(v12508)
  t615 = extract<47:40>(v12508)
  t616 = extract<39:32>(v12508)
  t617 = extract<31:24>(v12508)
  t618 = extract<23:16>(v12508)
  t619 = extract<15:8>(v12508)
  t620 = extract<63:56>(v12522)
  t621 = extract<55:48>(v12522)
  t622 = extract<47:40>(v12522)
  t623 = extract<39:32>(v12522)
  t624 = extract<31:24>(v12522)
  t625 = extract<23:16>(v12522)
  t626 = extract<15:8>(v12522)
  t627 = extract<63:56>(v12518)
  t628 = extract<55:48>(v12518)
  t629 = extract<47:40>(v12518)
  t630 = extract<39:32>(v12518)
  t631 = extract<31:24>(v12518)
  t632 = extract<23:16>(v12518)
  t633 = extract<15:8>(v12518)
  t634 = extract<63:56>(v12520)
  t635 = extract<55:48>(v12520)
  t636 = extract<47:40>(v12520)
  t637 = extract<39:32>(v12520)
  t638 = extract<31:24>(v12520)
  t639 = extract<23:16>(v12520)
  t640 = extract<15:8>(v12520)
  t641 = extract<63:56>(v12524)
  t642 = extract<55:48>(v12524)
  t643 = extract<47:40>(v12524)
  t644 = extract<39:32>(v12524)
  t645 = extract<31:24>(v12524)
  t646 = extract<23:16>(v12524)
  t647 = extract<15:8>(v12524)
  t648 = extract<63:56>(v12719)
  t649 = extract<55:48>(v12719)
  t650 = extract<47:40>(v12719)
  t651 = extract<39:32>(v12719)
  t652 = extract<31:24>(v12719)
  t653 = extract<23:16>(v12719)
  t654 = extract<15:8>(v12719)
  t655 = extract<63:56>(v12500)
  t656 = extract<55:48>(v12500)
  t657 = extract<47:40>(v12500)
  t658 = extract<39:32>(v12500)
  t659 = extract<31:24>(v12500)
  t660 = extract<23:16>(v12500)
  t661 = extract<15:8>(v12500)
  t662 = extract<63:56>(v12514)
  t663 = extract<55:48>(v12514)
  t664 = extract<47:40>(v12514)
  t665 = extract<39:32>(v12514)
  t666 = extract<31:24>(v12514)
  t667 = extract<23:16>(v12514)
  t668 = extract<15:8>(v12514)
  t669 = extract<63:56>(v12502)
  t670 = extract<55:48>(v12502)
  t671 = extract<47:40>(v12502)
  t672 = extract<39:32>(v12502)
  t673 = extract<31:24>(v12502)
  t674 = extract<23:16>(v12502)
  t675 = extract<15:8>(v12502)
  t676 = extract<63:56>(v12929)
  t677 = extract<55:48>(v12929)
  t678 = extract<47:40>(v12929)
  t679 = extract<39:32>(v12929)
  t680 = extract<31:24>(v12929)
  t681 = extract<23:16>(v12929)
  t682 = extract<15:8>(v12929)
  t683 = extract<63:56>(v12937)
  t684 = extract<55:48>(v12937)
  t685 = extract<47:40>(v12937)
  t686 = extract<39:32>(v12937)
  t687 = extract<31:24>(v12937)
  t688 = extract<23:16>(v12937)
  t689 = extract<15:8>(v12937)
  t690 = extract<63:56>(v12967)
  t691 = extract<55:48>(v12967)
  t692 = extract<47:40>(v12967)
  t693 = extract<39:32>(v12967)
  t694 = extract<31:24>(v12967)
  t695 = extract<23:16>(v12967)
  t696 = extract<15:8>(v12967)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a025c: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406f5904: mov rbp, rsp
    rbp = v2770;

    // 0x1406f590e: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406f5919: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406f5925: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406f5936: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x1406f593e: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x1406f5965: mov rdx, rcx
    rdx = v2863;

    // 0x1406f5972: mov rdi, rax
    rdi = v2869;

    // 0x1406f5985: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1406f598e: imul r8, rdx
    r8 = v2889;

    // 0x1406f5998: mov r15, qword ptr [r12 + 0x88]
    r15 = v2058;

    // 0x1406f59a7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1406f59b6: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1406f59c2: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1406f59ce: mov r8, qword ptr [r12 + 0x100]
    r8 = v2055;

    // 0x1406f59dd: mov r13, qword ptr [r12 + 0x150]
    r13 = v2403;

    // 0x1406f59ec: mov r10, qword ptr [r12 + 0x158]
    r10 = v2059;

    // 0x1406f59fb: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1406f5a25: mov rdi, rax
    rdi = v2869;

    // 0x1406f5a38: imul r8, rdx
    r8 = v3068;

    // 0x1406f5a5d: mov rdi, rax
    rdi = v2869;

    // 0x1406f5a70: imul r8, rdx
    r8 = v3130;

    // 0x1406f5a95: mov rsi, rax
    rsi = v2869;

    // 0x1406f5aa8: imul rdi, rdx
    rdi = v3192;

    // 0x1406f5ad1: mov rsi, rax
    rsi = v2869;

    // 0x1406f5ae4: imul rdi, rdx
    rdi = v3265;

    // 0x1406f5b09: mov rsi, rax
    rsi = v2869;

    // 0x1406f5b1c: imul rdi, rdx
    rdi = v3327;

    // 0x1406f5b52: mov rdi, rsi
    rdi = v3390;

    // 0x1406f5b6c: mov r8, rsi
    r8 = v3421;

    // 0x1406f5b8c: imul rax, rdx
    rax = v3450;

    // 0x1406f5bb2: mov rcx, r13
    rcx = v3501;

    // 0x1406f5bc5: imul rsi, rdx
    rsi = v3515;

    // 0x1406f5bda: mov r11, qword ptr [rbp - 0x90]
    r11 = v3021;

    // 0x1406f5be1: mov rax, r11
    rax = v3548;

    // 0x1406f5be4: shr rax, 0x23
    rax = t1;

    // 0x1406f5be8: lea rcx, [r11 + 8]
    rcx = t2;

    // 0x1406f5bf6: and rcx, rsi
    rcx = t3;

    // 0x1406f5bfd: mov esi, eax
    rsi = t4;

    // 0x1406f5bff: adc esi, 0
    rsi = t5;

    // 0x1406f5c02: shl rsi, 0x23
    rsi = t6;

    // 0x1406f5c06: or rsi, rcx
    rsi = t7;

    // 0x1406f5c09: mov rcx, r13
    rcx = v3501;

    // 0x1406f5c0c: sub rcx, rsi
    rcx = t8;

    // 0x1406f5c0f: imul rcx, rdx
    rcx = v3606;

    // 0x1406f5c13: mov r14, rdx
    r14 = v2865;

    // 0x1406f5c16: mov rcx, qword ptr [rcx + rsi]
    rcx = v3429;

    // 0x1406f5c24: mov rdi, rcx
    rdi = v3620;

    // 0x1406f5c27: mov r9, rcx
    r9 = v3620;

    // 0x1406f5c31: mov rcx, rdi
    rcx = v3635;

    // 0x1406f5c38: mov rdx, rdi
    rdx = v3635;

    // 0x1406f5c53: mov r8, r9
    r8 = v3626;

    // 0x1406f5c5d: mov rcx, r8
    rcx = v3686;

    // 0x1406f5c64: mov rsi, r8
    rsi = v3686;

    // 0x1406f5c82: mov r8, r9
    r8 = v3626;

    // 0x1406f5c85: mov r10, r9
    r10 = v3626;

    // 0x1406f5c96: mov rcx, r8
    rcx = v3757;

    // 0x1406f5c9d: mov r9, r8
    r9 = v3757;

    // 0x1406f5cd6: mov rsi, rdi
    rsi = v3833;

    // 0x1406f5cd9: mov r15, rdi
    r15 = v3833;

    // 0x1406f5cdc: sub rsi, r11
    rsi = t9;

    // 0x1406f5cf2: mov r9, r10
    r9 = v3737;

    // 0x1406f5cfc: mov rcx, r9
    rcx = v3874;

    // 0x1406f5d03: mov r10, r9
    r10 = v3874;

    // 0x1406f5d32: mov rbx, rcx
    rbx = v3935;

    // 0x1406f5d35: mov rcx, r13
    rcx = v3501;

    // 0x1406f5d38: sub rcx, r11
    rcx = t10;

    // 0x1406f5d3b: sub rcx, rsi
    rcx = v3950;

    // 0x1406f5d3e: add rsi, r11
    rsi = v3548;

    // 0x1406f5d41: imul rcx, r14
    rcx = v3958;

    // 0x1406f5d45: lea rdi, [r11 + 2]
    rdi = t11;

    // 0x1406f5d53: and rdi, r11
    rdi = t12;

    // 0x1406f5d5a: adc eax, 0
    rax = t13;

    // 0x1406f5d61: shl rax, 0x23
    rax = t14;

    // 0x1406f5d65: or rax, rdi
    rax = t15;

    // 0x1406f5d72: mov r8, rcx
    r8 = v4006;

    // 0x1406f5d75: mov r10, rcx
    r10 = v4006;

    // 0x1406f5d7f: mov rcx, r8
    rcx = v4035;

    // 0x1406f5d86: mov rsi, r8
    rsi = v4035;

    // 0x1406f5d9d: mov r9, r10
    r9 = v4026;

    // 0x1406f5da7: mov rcx, r9
    rcx = v4082;

    // 0x1406f5dae: mov rdx, r9
    rdx = v4082;

    // 0x1406f5dd0: mov r8, r10
    r8 = v4026;

    // 0x1406f5de1: mov rcx, r8
    rcx = v4155;

    // 0x1406f5de8: mov r9, r8
    r9 = v4155;

    // 0x1406f5e1a: mov rsi, r15
    rsi = v3837;

    // 0x1406f5e1d: sub rsi, rax
    rsi = t16;

    // 0x1406f5e33: mov r9, r10
    r9 = v4026;

    // 0x1406f5e3d: mov rcx, r9
    rcx = v4268;

    // 0x1406f5e44: mov r10, r9
    r10 = v4268;

    // 0x1406f5e72: mov rcx, r8
    rcx = v4329;

    // 0x1406f5e75: mov r15, r8
    r15 = v4329;

    // 0x1406f5e7f: or rcx, rbx
    rcx = v3946;

    // 0x1406f5e86: mov r8, r13
    r8 = v3501;

    // 0x1406f5e89: sub r8, rax
    r8 = t17;

    // 0x1406f5e8c: lea r9, [rcx + rax]
    r9 = v4015;

    // 0x1406f5e90: sub r8, rcx
    r8 = v4364;

    // 0x1406f5e93: imul r8, r14
    r8 = v4374;

    // 0x1406f5e97: mov r13, r14
    r13 = v3618;

    // 0x1406f5e9e: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2956;

    // 0x1406f5ea2: mov rax, rcx
    rax = v4399;

    // 0x1406f5ea5: and rax, r11
    rax = t18;

    // 0x1406f5eac: mov rax, rcx
    rax = v4399;

    // 0x1406f5eaf: shr rax, 0x23
    rax = t19;

    // 0x1406f5eb3: add rcx, 8
    rcx = t20;

    // 0x1406f5eb7: and rcx, r11
    rcx = t21;

    // 0x1406f5ebe: mov esi, eax
    rsi = t22;

    // 0x1406f5ec0: adc esi, 0
    rsi = t23;

    // 0x1406f5ec8: shl rsi, 0x23
    rsi = t24;

    // 0x1406f5ecc: or rsi, rcx
    rsi = t25;

    // 0x1406f5ed9: mov r10, r8
    r10 = v4465;

    // 0x1406f5edc: mov r14, r8
    r14 = v4465;

    // 0x1406f5ee6: mov rcx, r10
    rcx = v4494;

    // 0x1406f5eed: mov r8, r10
    r8 = v4494;

    // 0x1406f5f04: mov r11, r14
    r11 = v4485;

    // 0x1406f5f0e: mov rcx, r11
    rcx = v4541;

    // 0x1406f5f15: mov rdx, r11
    rdx = v4541;

    // 0x1406f5f37: mov r10, r14
    r10 = v4485;

    // 0x1406f5f48: mov rcx, r10
    rcx = v4614;

    // 0x1406f5f4f: mov r11, r10
    r11 = v4614;

    // 0x1406f5f88: sub r8, rsi
    r8 = t26;

    // 0x1406f5f9f: mov r11, r14
    r11 = v4485;

    // 0x1406f5fa9: mov rcx, r11
    rcx = v4727;

    // 0x1406f5fb0: mov r14, r11
    r14 = v4727;

    // 0x1406f5fe4: or rdi, r15
    rdi = v4338;

    // 0x1406f5fe7: mov rcx, rdi
    rcx = v4806;

    // 0x1406f5ff5: or rcx, rbx
    rcx = v3946;

    // 0x1406f6003: sub r8, rsi
    r8 = t27;

    // 0x1406f6006: add rsi, rcx
    rsi = v4474;

    // 0x1406f6009: sub r8, rcx
    r8 = v4850;

    // 0x1406f600c: imul r8, r13
    r8 = v4866;

    // 0x1406f6010: mov rcx, qword ptr [r8 + rsi]
    rcx = v3429;

    // 0x1406f601e: mov r9, rcx
    r9 = v4878;

    // 0x1406f6021: mov r11, rcx
    r11 = v4878;

    // 0x1406f602b: mov rcx, r9
    rcx = v4893;

    // 0x1406f6032: mov rsi, r9
    rsi = v4893;

    // 0x1406f6049: mov r10, r11
    r10 = v4884;

    // 0x1406f6053: mov rcx, r10
    rcx = v4940;

    // 0x1406f6061: mov r14, r10
    r14 = v4940;

    // 0x1406f6083: mov r9, r11
    r9 = v4884;

    // 0x1406f6094: mov rcx, r9
    rcx = v5024;

    // 0x1406f609b: mov r10, r9
    r10 = v5024;

    // 0x1406f60bc: mov r15, r14
    r15 = v4991;

    // 0x1406f60d7: mov rsi, r12
    rsi = v5102;

    // 0x1406f60da: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2956;

    // 0x1406f60de: sub rsi, rdx
    rsi = t28;

    // 0x1406f60f5: mov r10, r11
    r10 = v4884;

    // 0x1406f60ff: mov rcx, r10
    rcx = v5143;

    // 0x1406f6106: mov r14, r10
    r14 = v5143;

    // 0x1406f6138: or r13, rbx
    r13 = v3946;

    // 0x1406f613b: or r13, rdi
    r13 = v4806;

    // 0x1406f6149: mov rcx, r14
    rcx = v5240;

    // 0x1406f614c: sub rcx, rdx
    rcx = t29;

    // 0x1406f614f: sub rcx, rsi
    rcx = v5244;

    // 0x1406f6152: add rsi, rdx
    rsi = v5106;

    // 0x1406f6155: mov r11, qword ptr [rbp - 8]
    r11 = v3618;

    // 0x1406f6159: imul rcx, r11
    rcx = v5252;

    // 0x1406f615d: lea r8, [rdx + 2]
    r8 = t30;

    // 0x1406f616b: and r8, rdx
    r8 = t31;

    // 0x1406f6172: adc eax, 0
    rax = t32;

    // 0x1406f6179: shl rax, 0x23
    rax = t33;

    // 0x1406f617d: or rax, r8
    rax = t34;

    // 0x1406f618a: mov rdi, rcx
    rdi = v5302;

    // 0x1406f618d: mov rdx, rcx
    rdx = v5302;

    // 0x1406f6197: mov rcx, rdi
    rcx = v5331;

    // 0x1406f619e: mov r8, rdi
    r8 = v5331;

    // 0x1406f61ab: mov r10, r8
    r10 = v5360;

    // 0x1406f61b8: mov r9, rdx
    r9 = v5322;

    // 0x1406f61c2: mov rcx, r9
    rcx = v5380;

    // 0x1406f61c9: mov rdi, r9
    rdi = v5380;

    // 0x1406f61eb: mov r8, rdx
    r8 = v5322;

    // 0x1406f61fc: mov rcx, r8
    rcx = v5453;

    // 0x1406f6203: mov r9, r8
    r9 = v5453;

    // 0x1406f6224: mov r15, r10
    r15 = v5409;

    // 0x1406f6238: mov rsi, r12
    rsi = v5102;

    // 0x1406f623b: sub rsi, rax
    rsi = t35;

    // 0x1406f6251: mov r9, rdx
    r9 = v5322;

    // 0x1406f625b: mov rcx, r9
    rcx = v5568;

    // 0x1406f6262: mov r10, r9
    r10 = v5568;

    // 0x1406f6291: or r13, rcx
    r13 = v5629;

    // 0x1406f6298: mov rcx, r14
    rcx = v5240;

    // 0x1406f629b: sub rcx, rax
    rcx = t36;

    // 0x1406f629e: add rax, rsi
    rax = v5311;

    // 0x1406f62a1: sub rcx, rsi
    rcx = v5660;

    // 0x1406f62a4: imul rcx, r11
    rcx = v5676;

    // 0x1406f62b6: mov rax, rcx
    rax = v5688;

    // 0x1406f62b9: mov r8, rcx
    r8 = v5688;

    // 0x1406f62c3: mov rcx, rax
    rcx = v5703;

    // 0x1406f62ca: mov rdx, rax
    rdx = v5703;

    // 0x1406f62e1: mov rdi, r8
    rdi = v5694;

    // 0x1406f62eb: mov rcx, rdi
    rcx = v5750;

    // 0x1406f62f2: mov r15, rdi
    r15 = v5750;

    // 0x1406f6314: mov rsi, r8
    rsi = v5694;

    // 0x1406f6325: mov rcx, rsi
    rcx = v5823;

    // 0x1406f632c: mov rdi, rsi
    rdi = v5823;

    // 0x1406f635a: mov rdx, r12
    rdx = v5102;

    // 0x1406f635d: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2833;

    // 0x1406f6377: mov rdi, r8
    rdi = v5694;

    // 0x1406f6381: mov rcx, rdi
    rcx = v5927;

    // 0x1406f6388: mov r8, rdi
    r8 = v5927;

    // 0x1406f63d8: mov rdi, qword ptr [rbp - 0x80]
    rdi = v2969;

    // 0x1406f63dc: mov r9, rdi
    r9 = v6033;

    // 0x1406f63df: xor r9, r8
    r9 = v6031;

    // 0x1406f63e6: mov rcx, r9
    rcx = v6044;

    // 0x1406f63ed: mov rsi, r9
    rsi = v6044;

    // 0x1406f6415: mov r8, rdi
    r8 = v6033;

    // 0x1406f6418: xor r8, rax
    r8 = v6094;

    // 0x1406f641f: mov rcx, r8
    rcx = v6105;

    // 0x1406f6426: mov r9, r8
    r9 = v6105;

    // 0x1406f6451: mov rax, rdi
    rax = v6033;

    // 0x1406f6454: xor rax, r8
    rax = v6161;

    // 0x1406f645b: mov rcx, rax
    rcx = v6172;

    // 0x1406f6462: mov r9, rax
    r9 = v6172;

    // 0x1406f6487: or r13, r14
    r13 = v5988;

    // 0x1406f6496: or rax, rdx
    rax = v6154;

    // 0x1406f64a7: xor rdi, r14
    rdi = v6268;

    // 0x1406f64ae: mov rcx, rdi
    rcx = v6277;

    // 0x1406f64b5: mov rdx, rdi
    rdx = v6277;

    // 0x1406f64e1: mov r9, rax
    r9 = v6338;

    // 0x1406f64eb: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2835;

    // 0x1406f64f8: mov rsi, rdx
    rsi = v6358;

    // 0x1406f6509: mov rdx, qword ptr [rbp - 8]
    rdx = v3618;

    // 0x1406f6517: imul r10, r9
    r10 = v6075;

    // 0x1406f6523: sub rcx, r8
    rcx = v6424;

    // 0x1406f6526: imul rcx, rdx
    rcx = v6432;

    // 0x1406f652a: mov r10, rdx
    r10 = v6396;

    // 0x1406f652d: add r8, qword ptr [rbp - 0x20]
    r8 = v2833;

    // 0x1406f654c: mov rdx, rsi
    rdx = v6371;

    // 0x1406f6562: imul rcx, r9
    rcx = v6488;

    // 0x1406f65b9: mov r9, qword ptr [rbp - 0xc0]
    r9 = v5694;

    // 0x1406f65c7: mov rcx, r9
    rcx = v6575;

    // 0x1406f65ce: mov r11, r9
    r11 = v6575;

    // 0x1406f65d8: imul r8, r10
    r8 = v6538;

    // 0x1406f65dc: mov r12, r10
    r12 = v6444;

    // 0x1406f65f3: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v5322;

    // 0x1406f65fa: mov r8, rbx
    r8 = v6631;

    // 0x1406f6604: mov rcx, r8
    rcx = v6642;

    // 0x1406f660b: mov r9, r8
    r9 = v6642;

    // 0x1406f6640: mov rcx, r9
    rcx = v6700;

    // 0x1406f6643: sub rcx, r8
    rcx = v6732;

    // 0x1406f665d: mov r10, qword ptr [rbp - 0xd0]
    r10 = v4884;

    // 0x1406f666b: mov rcx, r10
    rcx = v6763;

    // 0x1406f6672: mov r11, r10
    r11 = v6763;

    // 0x1406f6690: add rax, r8
    rax = v6728;

    // 0x1406f6693: mov rcx, r11
    rcx = v6803;

    // 0x1406f6696: sub rcx, rax
    rcx = v6833;

    // 0x1406f66b0: mov r9, qword ptr [rbp - 0xe8]
    r9 = v4485;

    // 0x1406f66be: mov rcx, r9
    rcx = v6864;

    // 0x1406f66c5: mov r11, r9
    r11 = v6864;

    // 0x1406f66e6: add r14, rax
    r14 = v6825;

    // 0x1406f66e9: mov r8, r11
    r8 = v6904;

    // 0x1406f66ec: sub r8, r14
    r8 = v6934;

    // 0x1406f66f9: mov r11, rbx
    r11 = v6631;

    // 0x1406f6703: mov rcx, r11
    rcx = v6955;

    // 0x1406f670a: mov rax, r11
    rax = v6955;

    // 0x1406f6711: shr rax, cl
    rax = v6970;

    // 0x1406f6721: mov r15, rcx
    r15 = v6986;

    // 0x1406f6735: mov r9, rbx
    r9 = v6631;

    // 0x1406f673f: mov rcx, r9
    rcx = v7018;

    // 0x1406f6746: mov r11, r9
    r11 = v7018;

    // 0x1406f6771: mov r11, rbx
    r11 = v6631;

    // 0x1406f6774: mov r10, rbx
    r10 = v6631;

    // 0x1406f677e: mov rcx, r11
    rcx = v7087;

    // 0x1406f6785: mov rbx, r11
    rbx = v7087;

    // 0x1406f67a6: sub rsi, rdi
    rsi = v6502;

    // 0x1406f67a9: imul rsi, r12
    rsi = v7143;

    // 0x1406f67ad: add rdi, qword ptr [rbp - 0x20]
    rdi = v2833;

    // 0x1406f67d9: mov r9, r10
    r9 = v7078;

    // 0x1406f67e3: mov rcx, r9
    rcx = v7216;

    // 0x1406f67ea: mov r11, r9
    r11 = v7216;

    // 0x1406f681c: mov r8, rcx
    r8 = v7301;

    // 0x1406f6829: mov rsi, r10
    rsi = v7078;

    // 0x1406f6833: mov rcx, rsi
    rcx = v7316;

    // 0x1406f683a: mov rdi, rsi
    rdi = v7316;

    // 0x1406f6859: sub rdi, rsi
    rdi = v7374;

    // 0x1406f6873: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v4026;

    // 0x1406f6881: mov rcx, rdx
    rcx = v7412;

    // 0x1406f6888: mov rdi, rdx
    rdi = v7412;

    // 0x1406f68a8: add rsi, r9
    rsi = v7470;

    // 0x1406f68ab: mov rax, rdi
    rax = v7452;

    // 0x1406f68ae: sub rax, rsi
    rax = v7482;

    // 0x1406f68bb: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3626;

    // 0x1406f68c9: mov rcx, rdi
    rcx = v7503;

    // 0x1406f68d0: mov r11, rdi
    r11 = v7503;

    // 0x1406f6901: add rsi, r8
    rsi = v7571;

    // 0x1406f6904: mov rax, r11
    rax = v7553;

    // 0x1406f6907: sub rax, rsi
    rax = v7583;

    // 0x1406f6914: mov rbx, qword ptr [rbp - 0x58]
    rbx = v2897;

    // 0x1406f6918: mov r11, rbx
    r11 = v7595;

    // 0x1406f691b: xor r11, rdx
    r11 = t37;

    // 0x1406f691e: imul r11, rdx
    r11 = t38;

    // 0x1406f6922: mov rcx, r11
    rcx = v7606;

    // 0x1406f6925: shr rcx, 0x3c
    rcx = t39;

    // 0x1406f6929: mov r13, r11
    r13 = v7606;

    // 0x1406f692c: shr r13, 0x20
    r13 = t40;

    // 0x1406f6930: shr r13, cl
    r13 = t41;

    // 0x1406f6940: xor r13, r11
    r13 = t42;

    // 0x1406f6943: imul r13, rdx
    r13 = t43;

    // 0x1406f6951: mov r11, rbx
    r11 = v7595;

    // 0x1406f6954: xor r11, rdx
    r11 = t44;

    // 0x1406f6957: imul r11, rdx
    r11 = t45;

    // 0x1406f695b: mov rcx, r11
    rcx = v7667;

    // 0x1406f695e: shr rcx, 0x3c
    rcx = t46;

    // 0x1406f6962: mov rax, r11
    rax = v7667;

    // 0x1406f6965: shr rax, 0x20
    rax = t47;

    // 0x1406f6969: shr rax, cl
    rax = t48;

    // 0x1406f696c: xor rax, r11
    rax = t49;

    // 0x1406f696f: imul rax, rdx
    rax = t50;

    // 0x1406f6973: xor rax, r13
    rax = t51;

    // 0x1406f6980: mov r11, rbx
    r11 = v7595;

    // 0x1406f6983: xor r11, rdx
    r11 = t52;

    // 0x1406f6986: imul r11, rdx
    r11 = t53;

    // 0x1406f698a: mov rcx, r11
    rcx = v7725;

    // 0x1406f698d: shr rcx, 0x3c
    rcx = t54;

    // 0x1406f6991: mov r12, r11
    r12 = v7725;

    // 0x1406f6994: shr r12, 0x20
    r12 = t55;

    // 0x1406f6998: shr r12, cl
    r12 = t56;

    // 0x1406f69a5: xor rcx, rax
    rcx = t57;

    // 0x1406f69a8: xor r12, r11
    r12 = t58;

    // 0x1406f69ab: imul r12, rdx
    r12 = t59;

    // 0x1406f69af: xor r12, r13
    r12 = t60;

    // 0x1406f69bc: xor rdx, r12
    rdx = t61;

    // 0x1406f69bf: or rdx, rcx
    rdx = t62;

    // 0x1406f69cc: mov r11, rbx
    r11 = v7595;

    // 0x1406f69cf: xor r11, rax
    r11 = t63;

    // 0x1406f69d2: imul r11, rax
    r11 = t64;

    // 0x1406f69d6: mov rcx, r11
    rcx = v7808;

    // 0x1406f69d9: shr rcx, 0x3c
    rcx = t65;

    // 0x1406f69dd: mov r12, r11
    r12 = v7808;

    // 0x1406f69e0: shr r12, 0x20
    r12 = t66;

    // 0x1406f69e4: shr r12, cl
    r12 = t67;

    // 0x1406f69e7: xor r12, r11
    r12 = t68;

    // 0x1406f69ea: imul r12, rax
    r12 = t69;

    // 0x1406f69ee: xor r12, r13
    r12 = t70;

    // 0x1406f69fb: xor rcx, r12
    rcx = t71;

    // 0x1406f69fe: mov r15, qword ptr [rbp - 0x78]
    r15 = v3946;

    // 0x1406f6a06: mov r11, qword ptr [rbp - 0x18]
    r11 = v2835;

    // 0x1406f6a0d: mov rbx, qword ptr [rbp - 8]
    rbx = v3618;

    // 0x1406f6a14: add rsi, rdi
    rsi = v7866;

    // 0x1406f6a21: sub rax, rsi
    rax = v7891;

    // 0x1406f6a2a: imul rax, r10
    rax = v7901;

    // 0x1406f6a35: or rcx, rdx
    rcx = t72;

    // 0x1406f6a38: sete r13b
    r13 = t73;

    // 0x1406f6a46: mov r11, qword ptr [rbp - 0x80]
    r11 = v2969;

    // 0x1406f6a4a: xor r11, rdx
    r11 = v7940;

    // 0x1406f6a51: mov rcx, r11
    rcx = v7951;

    // 0x1406f6a58: mov r12, r11
    r12 = v7951;

    // 0x1406f6a62: or r13d, dword ptr [rbp - 0x138]
    r13 = t74;

    // 0x1406f6a69: and r13d, ebx
    r13 = t75;

    // 0x1406f6a6c: mov rbx, r13
    rbx = v7989;

    // 0x1406f6a7a: sub r12, r14
    r12 = v8009;

    // 0x1406f6a7d: sub r12, qword ptr [rbp - 0x120]
    r12 = v8016;

    // 0x1406f6a84: sub r12, r9
    r12 = v8024;

    // 0x1406f6a87: sub r12, r8
    r12 = v8032;

    // 0x1406f6a8a: sub r12, rdi
    r12 = v8040;

    // 0x1406f6a9d: add rsi, qword ptr [rbp - 0x110]
    rsi = v2792;

    // 0x1406f6ab4: imul rcx, r13
    rcx = t76;

    // 0x1406f6ab8: add rax, rcx
    rax = t77;

    // 0x1406f6abf: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2956;

    // 0x1406f6ac3: mov ecx, edi
    rcx = t78;

    // 0x1406f6aca: mov rax, rcx
    rax = v8126;

    // 0x1406f6acd: or rax, rdx
    rax = t79;

    // 0x1406f6ad0: neg rax
    rax = t80;

    // 0x1406f6ad3: add rax, rcx
    rax = t81;

    // 0x1406f6ad6: add rax, 0xfff
    rax = t82;

    // 0x1406f6adc: add rcx, rdx
    rcx = t83;

    // 0x1406f6ae4: setb sil
    rsi = t84;

    // 0x1406f6aeb: sbb esi, 0
    rsi = t85;

    // 0x1406f6aee: shl rsi, 0x23
    rsi = t86;

    // 0x1406f6afc: and rax, rcx
    rax = t87;

    // 0x1406f6aff: or rax, rsi
    rax = t88;

    // 0x1406f6b02: mov r12, qword ptr [rbp - 0xf0]
    r12 = v2805;

    // 0x1406f6b09: mov rcx, r12
    rcx = v8228;

    // 0x1406f6b0c: sub rcx, rax
    rcx = t89;

    // 0x1406f6b0f: mov rsi, r15
    rsi = v7864;

    // 0x1406f6b12: or rsi, r10
    rsi = v7876;

    // 0x1406f6b19: mov rdx, qword ptr [rbp - 0x88]
    rdx = v4806;

    // 0x1406f6b20: or rdx, rsi
    rdx = v8242;

    // 0x1406f6b23: mov r14, qword ptr [rbp - 0x50]
    r14 = v5204;

    // 0x1406f6b27: or rdx, r14
    rdx = v8262;

    // 0x1406f6b2a: mov r13, qword ptr [rbp - 0x10]
    r13 = v5629;

    // 0x1406f6b2e: or rdx, r13
    rdx = v8271;

    // 0x1406f6b31: or rdx, qword ptr [rbp - 0x38]
    rdx = v8280;

    // 0x1406f6b35: or rdx, qword ptr [rbp - 0x40]
    rdx = v8287;

    // 0x1406f6b39: imul rcx, rdx
    rcx = v8232;

    // 0x1406f6b3d: mov r10, rdx
    r10 = v8294;

    // 0x1406f6b40: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2835;

    // 0x1406f6b52: mov r8, qword ptr [rbp - 0xe0]
    r8 = v2995;

    // 0x1406f6b59: and esi, r8d
    rsi = t90;

    // 0x1406f6b5c: sub rsi, rax
    rsi = t91;

    // 0x1406f6b5f: add rax, rcx
    rax = t92;

    // 0x1406f6b62: sub rsi, rcx
    rsi = t93;

    // 0x1406f6b6d: shr rdi, cl
    rdi = t94;

    // 0x1406f6b70: imul rsi, rbx
    rsi = t95;

    // 0x1406f6b74: add rsi, rax
    rsi = t96;

    // 0x1406f6b77: mov rax, qword ptr [rbp - 0x100]
    rax = v2818;

    // 0x1406f6b7e: sub rax, rdi
    rax = t97;

    // 0x1406f6b81: imul rax, r10
    rax = v8398;

    // 0x1406f6b8c: mov rcx, rdx
    rcx = v8307;

    // 0x1406f6b95: mov rdx, r8
    rdx = v8326;

    // 0x1406f6b98: shr rdx, cl
    rdx = t98;

    // 0x1406f6b9b: mov rcx, rdx
    rcx = v8440;

    // 0x1406f6b9e: sub rcx, rdi
    rcx = t99;

    // 0x1406f6ba1: add rdi, rax
    rdi = t100;

    // 0x1406f6ba4: sub rcx, rax
    rcx = t101;

    // 0x1406f6ba7: imul rcx, rbx
    rcx = t102;

    // 0x1406f6baf: add rcx, rdi
    rcx = t103;

    // 0x1406f6bbc: mov rax, qword ptr [rbp - 0x20]
    rax = v2833;

    // 0x1406f6bd1: mov rax, qword ptr [rbp - 0x58]
    rax = v2897;

    // 0x1406f6bd5: mov r11, qword ptr [rbp - 0x90]
    r11 = v3021;

    // 0x1406f6bdc: sub rax, r11
    rax = t104;

    // 0x1406f6be3: mov r8, r10
    r8 = v8305;

    // 0x1406f6be6: or r8, rbx
    r8 = t105;

    // 0x1406f6be9: mov r10, r8
    r10 = v8539;

    // 0x1406f6bec: imul r10, rax
    r10 = t106;

    // 0x1406f6bf0: add r10, r11
    r10 = t107;

    // 0x1406f6bf3: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2930;

    // 0x1406f6bfa: sub r11, r12
    r11 = t108;

    // 0x1406f6bfd: imul r11, r8
    r11 = t109;

    // 0x1406f6c01: add r11, r12
    r11 = t110;

    // 0x1406f6c0d: mov r11, qword ptr [rbp - 0x128]
    r11 = v7283;

    // 0x1406f6c1b: mov r15, qword ptr [rbp - 0xc8]
    r15 = v2673;

    // 0x1406f6c22: mov rbx, qword ptr [rbp - 8]
    rbx = v8104;

    // 0x1406f6c38: mov rbx, qword ptr [rbp - 0x98]
    rbx = v4788;

    // 0x1406f6c3f: or rbx, r14
    rbx = v8269;

    // 0x1406f6c42: or rbx, r13
    rbx = v8278;

    // 0x1406f6c45: or rbx, qword ptr [rbp - 0x40]
    rbx = v5988;

    // 0x1406f6c55: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3626;

    // 0x1406f6c5c: mov r14, rsi
    r14 = v8691;

    // 0x1406f6c66: mov rcx, r14
    rcx = v8702;

    // 0x1406f6c6d: mov r10, r14
    r10 = v8702;

    // 0x1406f6c99: mov rcx, rsi
    rcx = v8762;

    // 0x1406f6ca0: mov r9, rsi
    r9 = v8762;

    // 0x1406f6cce: mov rcx, r10
    rcx = v8820;

    // 0x1406f6cde: mov r13, qword ptr [rbp - 0x20]
    r13 = v2833;

    // 0x1406f6ce9: mov r14, r13
    r14 = v8839;

    // 0x1406f6cfa: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8574;

    // 0x1406f6d19: sub rdi, rax
    rdi = v8920;

    // 0x1406f6d21: add rdi, rax
    rdi = v8738;

    // 0x1406f6d24: mov rax, qword ptr [rbp - 0x28]
    rax = v7996;

    // 0x1406f6d28: mov rsi, rax
    rsi = v8948;

    // 0x1406f6d2b: or rsi, qword ptr [rbp - 0x30]
    rsi = t111;

    // 0x1406f6d33: lea rcx, [rdi + r13]
    rcx = v8839;

    // 0x1406f6d3e: add rdi, rcx
    rdi = v8970;

    // 0x1406f6d52: mov r14, qword ptr [rbp - 0xf0]
    r14 = v2805;

    // 0x1406f6d59: and rcx, r14
    rcx = t112;

    // 0x1406f6d5c: add rcx, rcx
    rcx = t113;

    // 0x1406f6d69: lea r10, [r14 + rdi]
    r10 = t114;

    // 0x1406f6d6d: mov r11, r10
    r11 = v9024;

    // 0x1406f6d70: sub r10, rcx
    r10 = t115;

    // 0x1406f6d73: and r11, r12
    r11 = t116;

    // 0x1406f6d76: mov rcx, r14
    rcx = v9005;

    // 0x1406f6d79: shr rcx, 0x23
    rcx = t117;

    // 0x1406f6d7d: shr r14, 0x22
    r14 = t118;

    // 0x1406f6d81: and r14d, 0x1aca34c9
    r14 = t119;

    // 0x1406f6d8b: adc ecx, 0
    rcx = t120;

    // 0x1406f6d8e: and r10, r12
    r10 = t121;

    // 0x1406f6d94: sbb ecx, r14d
    rcx = t122;

    // 0x1406f6d97: add ecx, 0x1d651a64
    rcx = t123;

    // 0x1406f6d9d: shl rcx, 0x23
    rcx = t124;

    // 0x1406f6da1: or rcx, r10
    rcx = t125;

    // 0x1406f6da4: mov r11, qword ptr [rbp - 0x48]
    r11 = v2956;

    // 0x1406f6da8: mov rdi, r11
    rdi = v9131;

    // 0x1406f6dab: sub rdi, rcx
    rdi = t126;

    // 0x1406f6dae: mov r12, qword ptr [rbp - 0x88]
    r12 = v8305;

    // 0x1406f6db5: imul rdi, r12
    rdi = v9135;

    // 0x1406f6db9: mov rsi, qword ptr [rbp - 0x170]
    rsi = v2982;

    // 0x1406f6dc0: sub rsi, rcx
    rsi = t127;

    // 0x1406f6dc3: mov r10, rsi
    r10 = v9151;

    // 0x1406f6dc6: sub r10, rdi
    r10 = t128;

    // 0x1406f6dc9: add rdi, rcx
    rdi = t129;

    // 0x1406f6dcc: mov r14, rax
    r14 = v8948;

    // 0x1406f6dcf: imul r10, rax
    r10 = t130;

    // 0x1406f6dd3: add r10, rdi
    r10 = t131;

    // 0x1406f6ddd: mov rdi, qword ptr [rbp - 0x168]
    rdi = v3390;

    // 0x1406f6de7: add rdi, qword ptr [rbp - 0x80]
    rdi = v9204;

    // 0x1406f6deb: imul rdi, r8
    rdi = t132;

    // 0x1406f6def: add rdi, qword ptr [rbp - 0x160]
    rdi = t133;

    // 0x1406f6dfd: imul rsi, r8
    rsi = t134;

    // 0x1406f6e01: add rsi, rcx
    rsi = t135;

    // 0x1406f6e0b: mov rax, qword ptr [rbp - 0xe0]
    rax = v2995;

    // 0x1406f6e12: sub rax, r11
    rax = t136;

    // 0x1406f6e15: imul rax, r12
    rax = v9268;

    // 0x1406f6e19: sub rdx, r11
    rdx = t137;

    // 0x1406f6e1c: sub rdx, rax
    rdx = t138;

    // 0x1406f6e1f: imul rdx, r14
    rdx = t139;

    // 0x1406f6e23: add rdx, rax
    rdx = t140;

    // 0x1406f6e26: add rdx, r11
    rdx = t141;

    // 0x1406f6e3a: mov rax, qword ptr [rbp - 0xc0]
    rax = v5694;

    // 0x1406f6e41: mov r8, rax
    r8 = v9329;

    // 0x1406f6e4b: mov rcx, r8
    rcx = v9340;

    // 0x1406f6e52: mov rdi, r8
    rdi = v9340;

    // 0x1406f6e70: mov rcx, rax
    rcx = v9385;

    // 0x1406f6e77: mov r10, rax
    r10 = v9385;

    // 0x1406f6eaa: mov rax, qword ptr [rbp - 0x100]
    rax = v2818;

    // 0x1406f6eb1: sub rcx, rax
    rcx = t142;

    // 0x1406f6ebe: add r8, rcx
    r8 = t143;

    // 0x1406f6ed0: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5322;

    // 0x1406f6ed7: mov r11, rdx
    r11 = v9477;

    // 0x1406f6ee1: mov rcx, r11
    rcx = v9488;

    // 0x1406f6ee8: mov r10, r11
    r10 = v9488;

    // 0x1406f6ef2: add r8, rax
    r8 = v9451;

    // 0x1406f6f06: mov rcx, rdx
    rcx = v9534;

    // 0x1406f6f0d: mov r12, rdx
    r12 = v9534;

    // 0x1406f6f39: sub rcx, r8
    rcx = t144;

    // 0x1406f6f46: add r11, rcx
    r11 = t145;

    // 0x1406f6f53: mov rax, qword ptr [rbp - 0xd0]
    rax = v4884;

    // 0x1406f6f5a: mov r10, rax
    r10 = v9625;

    // 0x1406f6f64: mov rcx, r10
    rcx = v9636;

    // 0x1406f6f6b: mov r14, r10
    r14 = v9636;

    // 0x1406f6f8d: mov rcx, rax
    rcx = v9685;

    // 0x1406f6f94: mov r10, rax
    r10 = v9685;

    // 0x1406f6fbe: sub rcx, r8
    rcx = t146;

    // 0x1406f6fc1: sub rcx, r11
    rcx = v9749;

    // 0x1406f6fce: add r12, rcx
    r12 = t147;

    // 0x1406f6fdb: mov rax, qword ptr [rbp - 0xe8]
    rax = v4485;

    // 0x1406f6fe2: mov r10, rax
    r10 = v9777;

    // 0x1406f6fec: mov rcx, r10
    rcx = v9788;

    // 0x1406f6ff3: mov r14, r10
    r14 = v9788;

    // 0x1406f7015: mov rcx, rax
    rcx = v9837;

    // 0x1406f701c: mov r10, rax
    r10 = v9837;

    // 0x1406f7046: sub rcx, r8
    rcx = t148;

    // 0x1406f7049: sub rcx, r11
    rcx = v9901;

    // 0x1406f704c: sub rcx, r12
    rcx = v9909;

    // 0x1406f7059: add rdi, rcx
    rdi = t149;

    // 0x1406f7066: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v4026;

    // 0x1406f706d: mov r14, rsi
    r14 = v9937;

    // 0x1406f7077: mov rcx, r14
    rcx = v9948;

    // 0x1406f707e: mov rdx, r14
    rdx = v9948;

    // 0x1406f709c: mov rcx, rsi
    rcx = v9993;

    // 0x1406f70a3: mov rax, rsi
    rax = v9993;

    // 0x1406f70c8: mov r15, qword ptr [rbp - 0x98]
    r15 = v4788;

    // 0x1406f70d3: mov rax, qword ptr [rbp - 0x178]
    rax = v3008;

    // 0x1406f70da: sub rax, r8
    rax = t150;

    // 0x1406f70dd: sub rax, r11
    rax = v10061;

    // 0x1406f70e0: sub rax, r12
    rax = v10069;

    // 0x1406f70e3: sub rax, rdi
    rax = v10077;

    // 0x1406f70e6: mov rcx, rax
    rcx = v10085;

    // 0x1406f70e9: mov r14, rax
    r14 = v10085;

    // 0x1406f70ec: mov r13, qword ptr [rbp - 0x38]
    r13 = v7345;

    // 0x1406f7102: sub rdx, r8
    rdx = t151;

    // 0x1406f7105: sub rdx, r11
    rdx = v10109;

    // 0x1406f7108: sub rdx, r12
    rdx = v10117;

    // 0x1406f710b: sub rdx, rdi
    rdx = v10125;

    // 0x1406f710e: sub rdx, rcx
    rdx = v10133;

    // 0x1406f711b: add r10, rdx
    r10 = t152;

    // 0x1406f712f: sub rax, r8
    rax = t153;

    // 0x1406f7132: lea rdx, [r8 + r11]
    rdx = v9517;

    // 0x1406f7136: sub rax, r11
    rax = v10172;

    // 0x1406f7139: add rdx, r12
    rdx = v10180;

    // 0x1406f713c: sub rax, r12
    rax = v10182;

    // 0x1406f713f: add rdx, rdi
    rdx = v10190;

    // 0x1406f7142: sub rax, rdi
    rax = v10198;

    // 0x1406f7145: mov r9, qword ptr [rbp - 0xa8]
    r9 = v4329;

    // 0x1406f7150: sub rax, rcx
    rax = v10214;

    // 0x1406f7153: add rcx, r10
    rcx = v10224;

    // 0x1406f7156: sub rax, r10
    rax = v10228;

    // 0x1406f7163: add rdi, rax
    rdi = t154;

    // 0x1406f7166: add rdx, rcx
    rdx = v10206;

    // 0x1406f7169: sub r14, rcx
    r14 = v10095;

    // 0x1406f716c: mov r8, qword ptr [rbp - 0x78]
    r8 = v3946;

    // 0x1406f7174: add rdx, rdi
    rdx = v10262;

    // 0x1406f7177: sub r14, rdi
    r14 = v10270;

    // 0x1406f717a: imul r14, qword ptr [rbp - 0x18]
    r14 = t155;

    // 0x1406f717f: add r14, rdx
    r14 = t156;

    // 0x1406f7182: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x1406f7191: mov rax, qword ptr [rbp - 0x58]
    rax = v8518;

    // 0x1406f7195: mov r11, qword ptr [rbp - 0x28]
    r11 = v7996;

    // 0x1406f7199: imul rax, r11
    rax = t157;

    // 0x1406f719d: add rax, qword ptr [rbp - 0x90]
    rax = t158;

    // 0x1406f71b6: mov r10, qword ptr [rbp - 0x30]
    r10 = v7876;

    // 0x1406f71ba: imul rax, r10
    rax = v10352;

    // 0x1406f71d3: mov rcx, qword ptr [rbp - 0x158]
    rcx = v6671;

    // 0x1406f71da: mov rdx, qword ptr [rbp - 0x70]
    rdx = v6700;

    // 0x1406f71f3: add rax, rcx
    rax = v10381;

    // 0x1406f71f6: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6803;

    // 0x1406f720f: add rcx, rax
    rcx = v10407;

    // 0x1406f7212: mov rdx, qword ptr [rbp - 0x150]
    rdx = v6904;

    // 0x1406f722d: add rax, rcx
    rax = v10439;

    // 0x1406f7230: mov rdx, qword ptr [rbp - 0x148]
    rdx = v7452;

    // 0x1406f724b: add rcx, rax
    rcx = v10471;

    // 0x1406f724e: mov rdx, qword ptr [rbp - 0x140]
    rdx = v7553;

    // 0x1406f7269: add rax, rcx
    rax = v10503;

    // 0x1406f7279: imul rcx, r10
    rcx = v10545;

    // 0x1406f729c: mov rax, rbx
    rax = v8675;

    // 0x1406f72b7: lea rdx, [rbx + rcx]
    rdx = v10602;

    // 0x1406f72bf: mov rsi, qword ptr [rbp - 0x60]
    rsi = v8242;

    // 0x1406f72c3: or rsi, r9
    rsi = v10610;

    // 0x1406f72d4: sub rbx, rdx
    rbx = v10598;

    // 0x1406f72d7: add rdi, rbx
    rdi = v10619;

    // 0x1406f72da: imul rdi, rsi
    rdi = v10633;

    // 0x1406f72e4: imul rbx, r11
    rbx = t159;

    // 0x1406f72e8: add rax, qword ptr [rbp - 0x108]
    rax = v2943;

    // 0x1406f72ef: add rax, rdx
    rax = v10665;

    // 0x1406f72f5: add rax, rbx
    rax = t160;

    // 0x1406f7302: add rcx, rax
    rcx = t161;

    // 0x1406f7305: add rcx, qword ptr [rbp - 8]
    rcx = t162;

    // 0x1406f7310: pop rbp
    rbp = v2057;

    // 0x140427d31: mov rsp, r12
    rsp = v10312;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8388;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8488;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8552;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8882;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v9183;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9224;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v9247;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9308;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10304;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10333;

    // 0x14038d2f8: pop rax
    rax = v10773;

    // 0x14038d313: pop rax
    rax = v11041;

    // 0x14038d3d5: pop rbx
    rbx = v10791;

    // 0x14038d3d6: pop rax
    rax = v11088;

    // 0x1414e57a4: mov rax, qword ptr [r12 + 0xb8]
    rax = v11150;

    // 0x14038efbe: mov rbx, qword ptr [r12 + 0x198]
    rbx = v11466;

    // 0x14038efcd: mov rsp, r12
    rsp = v11433;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t163;
    zmm0 = t164;
    zmm0 = t165;
    zmm0 = t166;
    zmm0 = t167;
    zmm0 = t168;
    zmm0 = t169;
    zmm0 = t170;
    zmm0 = t171;
    zmm0 = t172;

    // 0x14038f004: mov r12, rsp
    r12 = v11506;

    // 0x14017657a: mov rdx, qword ptr [r12]
    rdx = v10741;

    // 0x14017657e: mov rcx, qword ptr [r12 + 0x28]
    rcx = v10747;

    // 0x140176588: mov r9, qword ptr [r12 + 0x48]
    r9 = v10753;

    // 0x14017658d: mov r10, qword ptr [r12 + 0x80]
    r10 = v10761;

    // 0x1401765a5: mov rdi, qword ptr [r12 + 0xe0]
    rdi = v10771;

    // 0x1401765ad: mov r11, qword ptr [r12 + 0xf8]
    r11 = v10777;

    // 0x1401765b5: mov rbx, qword ptr [r12 + 0x118]
    rbx = v10783;

    // 0x1401765bd: mov r14, qword ptr [r12 + 0x148]
    r14 = v11163;

    // 0x1401765c5: mov r15, qword ptr [r12 + 0x150]
    r15 = v10793;

    // 0x1401765cd: mov r13, qword ptr [r12 + 0x168]
    r13 = v10797;

    // 0x140176656: xor r9, rdi
    r9 = t173;

    // 0x140f9efae: mov rax, qword ptr [r12 + 0xa0]
    rax = v12759;

    // 0x1403d97ca: mov rsp, r12
    rsp = v12481;

    // 0x14038d3d8: mov rcx, qword ptr [rsp + 8]
    rcx = v12699;

    // 0x14038d3dd: movups xmm2, xmmword ptr [rsp + 0x10]
    zmm2 = 0x0;

    // 0x14038d3e2: movups xmm12, xmmword ptr [rsp + 0x20]
    zmm12 = 0x0;

    // 0x14038d3e8: mov r8, qword ptr [rsp + 0x30]
    r8 = v12719;

    // 0x14038d3ed: movups xmm9, xmmword ptr [rsp + 0x38]
    zmm9 = 0x0;

    // 0x14038d3f3: mov r12, qword ptr [rsp + 0x48]
    r12 = 0x600000000400;

    // 0x14038d3f8: mov r14, qword ptr [rsp + 0x50]
    r14 = v12500;

    // 0x14038d3fd: movups xmm3, xmmword ptr [rsp + 0x58]
    zmm3 = 0x0;

    // 0x14038d402: movups xmm8, xmmword ptr [rsp + 0x68]
    zmm8 = 0x0;

    // 0x14038d408: movups xmm5, xmmword ptr [rsp + 0x78]
    zmm5 = 0x0;

    // 0x14038d40d: mov rsi, qword ptr [rsp + 0x88]
    rsi = v12514;

    // 0x14038d415: movups xmm15, xmmword ptr [rsp + 0x98]
    zmm15 = 0x0;

    // 0x14038d41e: movups xmm7, xmmword ptr [rsp + 0xb0]
    zmm7 = 0x0;

    // 0x14038d426: movups xmm14, xmmword ptr [rsp + 0xc8]
    zmm14 = 0x0;

    // 0x14038d42f: movups xmm6, xmmword ptr [rsp + 0xd8]
    zmm6 = 0x0;

    // 0x14038d437: mov r9, qword ptr [rsp + 0xe8]
    r9 = v12692;

    // 0x14038d43f: mov rax, qword ptr [rsp + 0xf0]
    rax = v12627;

    // 0x14038d447: mov r13, qword ptr [rsp + 0xf8]
    r13 = v10775;

    // 0x14038d44f: mov r15, qword ptr [rsp + 0x100]
    r15 = v12502;

    // 0x14038d457: mov r11, qword ptr [rsp + 0x108]
    r11 = 0x0;

    // 0x14038d45f: movups xmm11, xmmword ptr [rsp + 0x110]
    zmm11 = 0x0;

    // 0x14038d468: mov rbp, qword ptr [rsp + 0x120]
    rbp = v10783;

    // 0x14038d478: movups xmm4, xmmword ptr [rsp + 0x130]
    zmm4 = 0x0;

    // 0x14038d480: movups xmm10, xmmword ptr [rsp + 0x140]
    zmm10 = 0x0;

    // 0x14038d489: mov rbx, qword ptr [rsp + 0x150]
    rbx = v12719;

    // 0x14038d491: mov rdi, qword ptr [rsp + 0x158]
    rdi = v12860;

    // 0x14038d499: movups xmm0, xmmword ptr [rsp + 0x160]
    zmm0 = 0x0;

    // 0x14038d4a1: mov rdx, qword ptr [rsp + 0x170]
    rdx = v12688;

    // 0x14038d4a9: movups xmm1, xmmword ptr [rsp + 0x178]
    zmm1 = 0x0;

    // 0x14038d4b1: movups xmm13, xmmword ptr [rsp + 0x188]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12923;

    // 0x14014ff7b: mov rax, rcx
    rax = v12917;

    // 0x14014ff88: mov r10, rsi
    r10 = v13051;

    // 0x14014ff8b: imul r10, r8
    r10 = t174;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13059;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t175;

    // 0x14014ff96: mov rcx, r10
    rcx = v13059;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t176;

    // 0x14014ff9d: shr rbx, cl
    rbx = t177;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12973;

    // 0x14014ffa3: xor rbx, r10
    rbx = t178;

    // 0x14014ffa6: imul rbx, r8
    rbx = t179;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t180;

    // 0x14014ffb1: or rax, r9
    rax = v12947;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t181;

    // 0x14014ffc9: neg rcx
    rcx = t182;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t183;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t184;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t185;

    // 0x14014fff8: imul rdx, rbx
    rdx = t186;

    // 0x140150003: sub r9, rdx
    r9 = t187;

    // 0x140150006: mov rdx, rax
    rdx = v13115;

    // 0x140150009: call r9
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t188;
    *(uint8_t*)0x7fff001fee4e = t189;
    *(uint8_t*)0x7fff001fee4d = t190;
    *(uint8_t*)0x7fff001fee4c = t191;
    *(uint8_t*)0x7fff001fee4b = t192;
    *(uint8_t*)0x7fff001fee4a = t193;
    *(uint8_t*)0x7fff001fee49 = t194;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t195;
    *(uint8_t*)0x7fff001fee76 = t196;
    *(uint8_t*)0x7fff001fee75 = t197;
    *(uint8_t*)0x7fff001fee74 = t198;
    *(uint8_t*)0x7fff001fee73 = t199;
    *(uint8_t*)0x7fff001fee72 = t200;
    *(uint8_t*)0x7fff001fee71 = t201;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t202;
    *(uint8_t*)0x7fff001fee96 = t203;
    *(uint8_t*)0x7fff001fee95 = t204;
    *(uint8_t*)0x7fff001fee94 = t205;
    *(uint8_t*)0x7fff001fee93 = t206;
    *(uint8_t*)0x7fff001fee92 = t207;
    *(uint8_t*)0x7fff001fee91 = t208;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t209;
    *(uint8_t*)0x7fff001feece = t210;
    *(uint8_t*)0x7fff001feecd = t211;
    *(uint8_t*)0x7fff001feecc = t212;
    *(uint8_t*)0x7fff001feecb = t213;
    *(uint8_t*)0x7fff001feeca = t214;
    *(uint8_t*)0x7fff001feec9 = t215;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t216;
    *(uint8_t*)0x7fff001fee26 = t217;
    *(uint8_t*)0x7fff001fee25 = t218;
    *(uint8_t*)0x7fff001fee24 = t219;
    *(uint8_t*)0x7fff001fee23 = t220;
    *(uint8_t*)0x7fff001fee22 = t221;
    *(uint8_t*)0x7fff001fee21 = t222;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t223;
    *(uint8_t*)0x7fff001fef2e = t224;
    *(uint8_t*)0x7fff001fef2d = t225;
    *(uint8_t*)0x7fff001fef2c = t226;
    *(uint8_t*)0x7fff001fef2b = t227;
    *(uint8_t*)0x7fff001fef2a = t228;
    *(uint8_t*)0x7fff001fef29 = t229;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t230;
    *(uint8_t*)0x7fff001fef3e = t231;
    *(uint8_t*)0x7fff001fef3d = t232;
    *(uint8_t*)0x7fff001fef3c = t233;
    *(uint8_t*)0x7fff001fef3b = t234;
    *(uint8_t*)0x7fff001fef3a = t235;
    *(uint8_t*)0x7fff001fef39 = t236;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t237;
    *(uint8_t*)0x7fff001fef46 = t238;
    *(uint8_t*)0x7fff001fef45 = t239;
    *(uint8_t*)0x7fff001fef44 = t240;
    *(uint8_t*)0x7fff001fef43 = t241;
    *(uint8_t*)0x7fff001fef42 = t242;
    *(uint8_t*)0x7fff001fef41 = t243;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t244;
    *(uint8_t*)0x7fff001fef66 = t245;
    *(uint8_t*)0x7fff001fef65 = t246;
    *(uint8_t*)0x7fff001fef64 = t247;
    *(uint8_t*)0x7fff001fef63 = t248;
    *(uint8_t*)0x7fff001fef62 = t249;
    *(uint8_t*)0x7fff001fef61 = t250;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t251;
    *(uint8_t*)0x7fff001fef96 = t252;
    *(uint8_t*)0x7fff001fef95 = t253;
    *(uint8_t*)0x7fff001fef94 = t254;
    *(uint8_t*)0x7fff001fef93 = t255;
    *(uint8_t*)0x7fff001fef92 = t256;
    *(uint8_t*)0x7fff001fef91 = t257;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t258;
    *(uint8_t*)0x7fff001fef9e = t259;
    *(uint8_t*)0x7fff001fef9d = t260;
    *(uint8_t*)0x7fff001fef9c = t261;
    *(uint8_t*)0x7fff001fef9b = t262;
    *(uint8_t*)0x7fff001fef9a = t263;
    *(uint8_t*)0x7fff001fef99 = t264;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t265;
    *(uint8_t*)0x7fff001fefb6 = t266;
    *(uint8_t*)0x7fff001fefb5 = t267;
    *(uint8_t*)0x7fff001fefb4 = t268;
    *(uint8_t*)0x7fff001fefb3 = t269;
    *(uint8_t*)0x7fff001fefb2 = t270;
    *(uint8_t*)0x7fff001fefb1 = t271;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403ea46b: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a026d: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a027e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1406f5903: push rbp
    *(uint8_t*)0x7fff001fee37 = t244;
    *(uint8_t*)0x7fff001fee36 = t245;
    *(uint8_t*)0x7fff001fee35 = t246;
    *(uint8_t*)0x7fff001fee34 = t247;
    *(uint8_t*)0x7fff001fee33 = t248;
    *(uint8_t*)0x7fff001fee32 = t249;
    *(uint8_t*)0x7fff001fee31 = t250;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1406f5912: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = 0x79;
    *(uint8_t*)0x7fff001fed26 = 0x8e;
    *(uint8_t*)0x7fff001fed25 = 0xbd;
    *(uint8_t*)0x7fff001fed24 = 0x96;
    *(uint8_t*)0x7fff001fed23 = 0xee;
    *(uint8_t*)0x7fff001fed22 = 0xa7;
    *(uint8_t*)0x7fff001fed21 = 0xf8;
    *(uint64_t*)0x7fff001fed20 = v2792;

    // 0x1406f591e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t272;
    *(uint8_t*)0x7fff001fed46 = t273;
    *(uint8_t*)0x7fff001fed45 = t274;
    *(uint8_t*)0x7fff001fed44 = t275;
    *(uint8_t*)0x7fff001fed43 = t276;
    *(uint8_t*)0x7fff001fed42 = t277;
    *(uint8_t*)0x7fff001fed41 = t278;
    *(uint64_t*)0x7fff001fed40 = v2805;

    // 0x1406f592a: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t279;
    *(uint8_t*)0x7fff001fed36 = t280;
    *(uint8_t*)0x7fff001fed35 = t281;
    *(uint8_t*)0x7fff001fed34 = t282;
    *(uint8_t*)0x7fff001fed33 = t283;
    *(uint8_t*)0x7fff001fed32 = t284;
    *(uint8_t*)0x7fff001fed31 = t285;
    *(uint64_t*)0x7fff001fed30 = v2818;

    // 0x1406f595f: cmp r9, rax
    *(bytes<0>*)<sym> = 0x40a71af7d7bb0702;

    // 0x1406f598a: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t286;
    *(uint8_t*)0x7fff001fedde = t287;
    *(uint8_t*)0x7fff001feddd = t288;
    *(uint8_t*)0x7fff001feddc = t289;
    *(uint8_t*)0x7fff001feddb = t290;
    *(uint8_t*)0x7fff001fedda = t291;
    *(uint8_t*)0x7fff001fedd9 = t292;
    *(uint64_t*)0x7fff001fedd8 = v2897;

    // 0x1406f59a0: mov qword ptr [rbp - 0xa0], r15
    *(uint8_t*)0x7fff001fed97 = t293;
    *(uint8_t*)0x7fff001fed96 = t294;
    *(uint8_t*)0x7fff001fed95 = t295;
    *(uint8_t*)0x7fff001fed94 = t296;
    *(uint8_t*)0x7fff001fed93 = t297;
    *(uint8_t*)0x7fff001fed92 = t298;
    *(uint8_t*)0x7fff001fed91 = t299;
    *(uint64_t*)0x7fff001fed90 = v2930;

    // 0x1406f59af: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x1;
    *(uint8_t*)0x7fff001fed2b = 0x40;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x3d;
    *(uint64_t*)0x7fff001fed28 = v2943;

    // 0x1406f59be: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t300;
    *(uint8_t*)0x7fff001fedee = t301;
    *(uint8_t*)0x7fff001feded = t302;
    *(uint8_t*)0x7fff001fedec = t303;
    *(uint8_t*)0x7fff001fedeb = t304;
    *(uint8_t*)0x7fff001fedea = t305;
    *(uint8_t*)0x7fff001fede9 = t306;
    *(uint64_t*)0x7fff001fede8 = v2956;

    // 0x1406f59ca: mov qword ptr [rbp - 0x80], rdi
    *(uint64_t*)0x7fff001fedb0 = v2969;

    // 0x1406f59d6: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t307;
    *(uint8_t*)0x7fff001fecc6 = t308;
    *(uint8_t*)0x7fff001fecc5 = t309;
    *(uint8_t*)0x7fff001fecc4 = t310;
    *(uint8_t*)0x7fff001fecc3 = t311;
    *(uint8_t*)0x7fff001fecc2 = t312;
    *(uint8_t*)0x7fff001fecc1 = t313;
    *(uint64_t*)0x7fff001fecc0 = v2982;

    // 0x1406f59e5: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = t314;
    *(uint8_t*)0x7fff001fed56 = t315;
    *(uint8_t*)0x7fff001fed55 = t316;
    *(uint8_t*)0x7fff001fed54 = t317;
    *(uint8_t*)0x7fff001fed53 = t318;
    *(uint8_t*)0x7fff001fed52 = t319;
    *(uint8_t*)0x7fff001fed51 = t320;
    *(uint64_t*)0x7fff001fed50 = v2995;

    // 0x1406f59f4: mov qword ptr [rbp - 0x178], r10
    *(uint8_t*)0x7fff001fecbf = t321;
    *(uint8_t*)0x7fff001fecbe = t322;
    *(uint8_t*)0x7fff001fecbd = t323;
    *(uint8_t*)0x7fff001fecbc = t324;
    *(uint8_t*)0x7fff001fecbb = t325;
    *(uint8_t*)0x7fff001fecba = t326;
    *(uint8_t*)0x7fff001fecb9 = t327;
    *(uint64_t*)0x7fff001fecb8 = v3008;

    // 0x1406f5a03: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t328;
    *(uint8_t*)0x7fff001feda6 = t329;
    *(uint8_t*)0x7fff001feda5 = t330;
    *(uint8_t*)0x7fff001feda4 = t331;
    *(uint8_t*)0x7fff001feda3 = t332;
    *(uint8_t*)0x7fff001feda2 = t333;
    *(uint8_t*)0x7fff001feda1 = t334;
    *(uint64_t*)0x7fff001feda0 = v3021;

    // 0x1406f5a14: mov qword ptr [rdi + rsi], r8
    *(uint8_t*)0x7fff001fed87 = t307;
    *(uint8_t*)0x7fff001fed86 = t308;
    *(uint8_t*)0x7fff001fed85 = t309;
    *(uint8_t*)0x7fff001fed84 = t310;
    *(uint8_t*)0x7fff001fed83 = t311;
    *(uint8_t*)0x7fff001fed82 = t312;
    *(uint8_t*)0x7fff001fed81 = t313;
    *(uint64_t*)0x7fff001fed80 = v2982;

    // 0x1406f5a4c: mov qword ptr [rdi + rsi], rcx
    *(uint8_t*)0x7fff001fed87 = t286;
    *(uint8_t*)0x7fff001fed86 = t287;
    *(uint8_t*)0x7fff001fed85 = t288;
    *(uint8_t*)0x7fff001fed84 = t289;
    *(uint8_t*)0x7fff001fed83 = t290;
    *(uint8_t*)0x7fff001fed82 = t291;
    *(uint8_t*)0x7fff001fed81 = t292;
    *(uint64_t*)0x7fff001fed80 = v2897;

    // 0x1406f5a84: mov qword ptr [rdi + rsi], r14
    *(uint64_t*)0x7fff001fed80 = v2831;

    // 0x1406f5abc: mov qword ptr [rsi + rcx], r15
    *(uint8_t*)0x7fff001fed87 = t293;
    *(uint8_t*)0x7fff001fed86 = t294;
    *(uint8_t*)0x7fff001fed85 = t295;
    *(uint8_t*)0x7fff001fed84 = t296;
    *(uint8_t*)0x7fff001fed83 = t297;
    *(uint8_t*)0x7fff001fed82 = t298;
    *(uint8_t*)0x7fff001fed81 = t299;
    *(uint64_t*)0x7fff001fed80 = v2930;

    // 0x1406f5acd: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2835;

    // 0x1406f5af8: mov qword ptr [rsi + rcx], r10
    *(uint8_t*)0x7fff001fed87 = t321;
    *(uint8_t*)0x7fff001fed86 = t322;
    *(uint8_t*)0x7fff001fed85 = t323;
    *(uint8_t*)0x7fff001fed84 = t324;
    *(uint8_t*)0x7fff001fed83 = t325;
    *(uint8_t*)0x7fff001fed82 = t326;
    *(uint8_t*)0x7fff001fed81 = t327;
    *(uint64_t*)0x7fff001fed80 = v3008;

    // 0x1406f5b23: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v2833;

    // 0x1406f5b34: mov qword ptr [rsi + rcx], r13
    *(uint8_t*)0x7fff001fed87 = t314;
    *(uint8_t*)0x7fff001fed86 = t315;
    *(uint8_t*)0x7fff001fed85 = t316;
    *(uint8_t*)0x7fff001fed84 = t317;
    *(uint8_t*)0x7fff001fed83 = t318;
    *(uint8_t*)0x7fff001fed82 = t319;
    *(uint8_t*)0x7fff001fed81 = t320;
    *(uint64_t*)0x7fff001fed80 = v2995;

    // 0x1406f5b55: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x58;
    *(uint8_t*)0x7fff001fecce = 0x3d;
    *(uint8_t*)0x7fff001feccd = 0x80;
    *(uint8_t*)0x7fff001feccc = 0x7c;
    *(uint8_t*)0x7fff001feccb = 0xf4;
    *(uint8_t*)0x7fff001fecca = 0xde;
    *(uint8_t*)0x7fff001fecc9 = 0xd4;
    *(uint64_t*)0x7fff001fecc8 = v3390;

    // 0x1406f5b90: mov qword ptr [rax + r8], rsi
    *(uint64_t*)0x7fff001fed80 = v3442;

    // 0x1406f5b94: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0xa7;
    *(uint8_t*)0x7fff001fecd6 = 0xc2;
    *(uint8_t*)0x7fff001fecd5 = 0xff;
    *(uint8_t*)0x7fff001fecd4 = 0x82;
    *(uint8_t*)0x7fff001fecd3 = 0xb;
    *(uint8_t*)0x7fff001fecd2 = 0x41;
    *(uint8_t*)0x7fff001fecd1 = 0x1b;
    *(uint64_t*)0x7fff001fecd0 = v3429;

    // 0x1406f5bd6: mov qword ptr [rax + rsi], r8
    *(uint64_t*)0x7fff001fed80 = v3429;

    // 0x1406f5bf9: cmp rcx, 8
    *(bytes<0>*)<sym> = t335;

    // 0x1406f5bfd: mov esi, eax
    *(bytes<0>*)<sym> = t336;

    // 0x1406f5bff: adc esi, 0
    *(bytes<0>*)<sym> = t337;

    // 0x1406f5c88: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0xa7;
    *(uint8_t*)0x7fff001fed5e = 0xc2;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0x82;
    *(uint8_t*)0x7fff001fed5b = 0xb;
    *(uint8_t*)0x7fff001fed5a = 0x41;
    *(uint8_t*)0x7fff001fed59 = 0x1b;
    *(uint64_t*)0x7fff001fed58 = v3626;

    // 0x1406f5cbe: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v3671;

    // 0x1406f5d21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x77be876537d682a4;

    // 0x1406f5d56: cmp rdi, 2
    *(bytes<0>*)<sym> = t338;

    // 0x1406f5d5a: adc eax, 0
    *(bytes<0>*)<sym> = t339;

    // 0x1406f5dd3: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x1b;
    *(uint64_t*)0x7fff001fed38 = v4026;

    // 0x1406f5e09: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v4122;

    // 0x1406f5e62: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x50e37521da412d47;

    // 0x1406f5e78: mov qword ptr [rbp - 0xa8], r8
    *(uint64_t*)0x7fff001fed88 = v4329;

    // 0x1406f5e9a: mov qword ptr [rbp - 8], r14
    *(uint64_t*)0x7fff001fee28 = v3618;

    // 0x1406f5ea8: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t340;
    *(uint8_t*)0x7fff001fee26 = t341;
    *(uint8_t*)0x7fff001fee25 = t342;
    *(uint8_t*)0x7fff001fee24 = t343;
    *(uint8_t*)0x7fff001fee23 = t344;
    *(uint8_t*)0x7fff001fee22 = t345;
    *(uint8_t*)0x7fff001fee21 = t346;
    *(uint64_t*)0x7fff001fee20 = v4403;

    // 0x1406f5eba: cmp rcx, 8
    *(bytes<0>*)<sym> = t347;

    // 0x1406f5ebe: mov esi, eax
    *(bytes<0>*)<sym> = t348;

    // 0x1406f5ec0: adc esi, 0
    *(bytes<0>*)<sym> = t349;

    // 0x1406f5f3a: mov qword ptr [rbp - 0xe8], r14
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x1b;
    *(uint64_t*)0x7fff001fed48 = v4485;

    // 0x1406f5f70: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4581;

    // 0x1406f5fce: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5499a05eac8780be;

    // 0x1406f5fdd: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v4788;

    // 0x1406f5fea: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v4806;

    // 0x1406f5ff1: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v3946;

    // 0x1406f605a: mov qword ptr [rbp - 0xc8], r12
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x1406f6086: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0xa7;
    *(uint8_t*)0x7fff001fed66 = 0xc2;
    *(uint8_t*)0x7fff001fed65 = 0xff;
    *(uint8_t*)0x7fff001fed64 = 0x82;
    *(uint8_t*)0x7fff001fed63 = 0xb;
    *(uint8_t*)0x7fff001fed62 = 0x41;
    *(uint8_t*)0x7fff001fed61 = 0x1b;
    *(uint64_t*)0x7fff001fed60 = v4884;

    // 0x1406f60bf: mov qword ptr [rbp - 0x68], r14
    *(uint64_t*)0x7fff001fedc8 = v4991;

    // 0x1406f6124: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xb5532375ad30e059;

    // 0x1406f6134: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v5204;

    // 0x1406f616e: cmp r8, qword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t350;

    // 0x1406f6172: adc eax, 0
    *(bytes<0>*)<sym> = t351;

    // 0x1406f61ee: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v5322;

    // 0x1406f6227: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v5409;

    // 0x1406f6280: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9ce58008a06714d7;

    // 0x1406f628d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5629;

    // 0x1406f6317: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v5694;

    // 0x1406f63a6: cmp r8, rax
    *(bytes<0>*)<sym> = 0x924f843e6205aba9;

    // 0x1406f63b6: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v5988;

    // 0x1406f6473: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v6090;

    // 0x1406f64d3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406f64e4: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6338;

    // 0x1406f6531: mov dword ptr [rcx + r8 - 0x68], eax
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x2;
    *(uint32_t*)0x7fff001ff020 = 0x2;

    // 0x1406f6618: mov qword ptr [rbp - 0x158], r11
    *(uint8_t*)0x7fff001fecdf = 0xe7;
    *(uint8_t*)0x7fff001fecde = 0x92;
    *(uint8_t*)0x7fff001fecdd = 0xbd;
    *(uint8_t*)0x7fff001fecdc = 0x9a;
    *(uint8_t*)0x7fff001fecdb = 0x9d;
    *(uint8_t*)0x7fff001fecda = 0x96;
    *(uint8_t*)0x7fff001fecd9 = 0x52;
    *(uint64_t*)0x7fff001fecd8 = v6671;

    // 0x1406f662a: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v6700;

    // 0x1406f6687: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v6803;

    // 0x1406f66da: mov qword ptr [rbp - 0x150], r11
    *(uint8_t*)0x7fff001fece7 = 0x2d;
    *(uint8_t*)0x7fff001fece6 = 0x3d;
    *(uint8_t*)0x7fff001fece5 = 0xdf;
    *(uint8_t*)0x7fff001fece4 = 0x5a;
    *(uint8_t*)0x7fff001fece3 = 0x8c;
    *(uint8_t*)0x7fff001fece2 = 0xa0;
    *(uint8_t*)0x7fff001fece1 = 0x7;
    *(uint64_t*)0x7fff001fece0 = v6904;

    // 0x1406f67b9: mov qword ptr [rbp - 0x120], r15
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v7163;

    // 0x1406f67c5: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = 0xf7;
    *(uint8_t*)0x7fff001fed06 = 0xf6;
    *(uint8_t*)0x7fff001fed05 = 0xff;
    *(uint8_t*)0x7fff001fed04 = 0x7b;
    *(uint8_t*)0x7fff001fed03 = 0xfd;
    *(uint8_t*)0x7fff001fed02 = 0xff;
    *(uint8_t*)0x7fff001fed01 = 0xcf;
    *(uint64_t*)0x7fff001fed00 = v7185;

    // 0x1406f67f4: mov qword ptr [rsi + rdi - 0x80], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1d;
    *(uint8_t*)0x7fff001ff009 = 0xd6;
    *(uint64_t*)0x7fff001ff008 = v6610;

    // 0x1406f6812: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x72;
    *(uint8_t*)0x7fff001fed0e = 0x1e;
    *(uint8_t*)0x7fff001fed0d = 0x27;
    *(uint8_t*)0x7fff001fed0c = 0x10;
    *(uint8_t*)0x7fff001fed0b = 0x3b;
    *(uint8_t*)0x7fff001fed0a = 0x73;
    *(uint8_t*)0x7fff001fed09 = 0x9d;
    *(uint64_t*)0x7fff001fed08 = v7283;

    // 0x1406f6847: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v7345;

    // 0x1406f689d: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x46;
    *(uint8_t*)0x7fff001fecee = 0x62;
    *(uint8_t*)0x7fff001feced = 0x22;
    *(uint8_t*)0x7fff001fecec = 0xf1;
    *(uint8_t*)0x7fff001feceb = 0x26;
    *(uint8_t*)0x7fff001fecea = 0xf1;
    *(uint8_t*)0x7fff001fece9 = 0xf8;
    *(uint64_t*)0x7fff001fece8 = v7452;

    // 0x1406f68f2: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0x85;
    *(uint8_t*)0x7fff001fecf6 = 0x85;
    *(uint8_t*)0x7fff001fecf5 = 0x3f;
    *(uint8_t*)0x7fff001fecf4 = 0xf;
    *(uint8_t*)0x7fff001fecf3 = 0x16;
    *(uint8_t*)0x7fff001fecf2 = 0x2f;
    *(uint8_t*)0x7fff001fecf1 = 0x26;
    *(uint64_t*)0x7fff001fecf0 = v7553;

    // 0x1406f6a2e: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v7876;

    // 0x1406f6a62: or r13d, dword ptr [rbp - 0x138]
    *(bytes<0>*)<sym> = t352;

    // 0x1406f6a69: and r13d, ebx
    *(bytes<0>*)<sym> = t353;

    // 0x1406f6abb: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t354;
    *(uint8_t*)0x7fff001fee2e = t355;
    *(uint8_t*)0x7fff001fee2d = t356;
    *(uint8_t*)0x7fff001fee2c = t357;
    *(uint8_t*)0x7fff001fee2b = t358;
    *(uint8_t*)0x7fff001fee2a = t359;
    *(uint8_t*)0x7fff001fee29 = t360;
    *(uint64_t*)0x7fff001fee28 = v8104;

    // 0x1406f6ac3: mov ecx, edi
    *(bytes<0>*)<sym> = t361;

    // 0x1406f6ae1: cmp rcx, rdx
    *(bytes<0>*)<sym> = t362;

    // 0x1406f6ae8: cmp rcx, rax
    *(bytes<0>*)<sym> = t363;

    // 0x1406f6aeb: sbb esi, 0
    *(bytes<0>*)<sym> = t364;

    // 0x1406f6b15: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v8242;

    // 0x1406f6b59: and esi, r8d
    *(bytes<0>*)<sym> = t365;

    // 0x1406f6b85: mov qword ptr [rbp - 0x88], r10
    *(uint64_t*)0x7fff001feda8 = v8305;

    // 0x1406f6bab: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t366;
    *(uint8_t*)0x7fff001fee0e = t367;
    *(uint8_t*)0x7fff001fee0d = t368;
    *(uint8_t*)0x7fff001fee0c = t369;
    *(uint8_t*)0x7fff001fee0b = t370;
    *(uint8_t*)0x7fff001fee0a = t371;
    *(uint8_t*)0x7fff001fee09 = t372;
    *(uint64_t*)0x7fff001fee08 = v7996;

    // 0x1406f6bdf: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t373;
    *(uint8_t*)0x7fff001fedde = t374;
    *(uint8_t*)0x7fff001feddd = t375;
    *(uint8_t*)0x7fff001feddc = t376;
    *(uint8_t*)0x7fff001feddb = t377;
    *(uint8_t*)0x7fff001fedda = t378;
    *(uint8_t*)0x7fff001fedd9 = t379;
    *(uint64_t*)0x7fff001fedd8 = v8518;

    // 0x1406f6c04: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t380;
    *(uint8_t*)0x7fff001fed96 = t381;
    *(uint8_t*)0x7fff001fed95 = t382;
    *(uint8_t*)0x7fff001fed94 = t383;
    *(uint8_t*)0x7fff001fed93 = t384;
    *(uint8_t*)0x7fff001fed92 = t385;
    *(uint8_t*)0x7fff001fed91 = t386;
    *(uint64_t*)0x7fff001fed90 = v8574;

    // 0x1406f6c26: mov qword ptr [r15], rbx
    *(uint8_t*)0x7fff001fee47 = t387;
    *(uint8_t*)0x7fff001fee46 = t388;
    *(uint8_t*)0x7fff001fee45 = t389;
    *(uint8_t*)0x7fff001fee44 = t390;
    *(uint8_t*)0x7fff001fee43 = t391;
    *(uint8_t*)0x7fff001fee42 = t392;
    *(uint8_t*)0x7fff001fee41 = t393;
    *(uint64_t*)0x7fff001fee40 = v8611;

    // 0x1406f6c29: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t394;
    *(uint8_t*)0x7fff001fee4e = t395;
    *(uint8_t*)0x7fff001fee4d = t396;
    *(uint8_t*)0x7fff001fee4c = t397;
    *(uint8_t*)0x7fff001fee4b = t398;
    *(uint8_t*)0x7fff001fee4a = t399;
    *(uint8_t*)0x7fff001fee49 = t400;
    *(uint64_t*)0x7fff001fee48 = v8388;

    // 0x1406f6c2d: mov qword ptr [r15 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t401;
    *(uint8_t*)0x7fff001fee76 = t402;
    *(uint8_t*)0x7fff001fee75 = t403;
    *(uint8_t*)0x7fff001fee74 = t404;
    *(uint8_t*)0x7fff001fee73 = t405;
    *(uint8_t*)0x7fff001fee72 = t406;
    *(uint8_t*)0x7fff001fee71 = t407;
    *(uint64_t*)0x7fff001fee70 = v8488;

    // 0x1406f6c31: mov qword ptr [r15 + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t408;
    *(uint8_t*)0x7fff001fee96 = t409;
    *(uint8_t*)0x7fff001fee95 = t410;
    *(uint8_t*)0x7fff001fee94 = t411;
    *(uint8_t*)0x7fff001fee93 = t412;
    *(uint8_t*)0x7fff001fee92 = t413;
    *(uint8_t*)0x7fff001fee91 = t414;
    *(uint64_t*)0x7fff001fee90 = v8552;

    // 0x1406f6cf4: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x1406f6d01: mov qword ptr [r15 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t415;
    *(uint8_t*)0x7fff001feece = t416;
    *(uint8_t*)0x7fff001feecd = t417;
    *(uint8_t*)0x7fff001feecc = t418;
    *(uint8_t*)0x7fff001feecb = t419;
    *(uint8_t*)0x7fff001feeca = t420;
    *(uint8_t*)0x7fff001feec9 = t421;
    *(uint64_t*)0x7fff001feec8 = v8882;

    // 0x1406f6d2f: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t422;
    *(uint8_t*)0x7fff001fee1e = t423;
    *(uint8_t*)0x7fff001fee1d = t424;
    *(uint8_t*)0x7fff001fee1c = t425;
    *(uint8_t*)0x7fff001fee1b = t426;
    *(uint8_t*)0x7fff001fee1a = t427;
    *(uint8_t*)0x7fff001fee19 = t428;
    *(uint64_t*)0x7fff001fee18 = v8952;

    // 0x1406f6d41: mov qword ptr [r15 + 0xa8], rdi
    *(uint64_t*)0x7fff001feee8 = v8984;

    // 0x1406f6d81: and r14d, 0x1aca34c9
    *(bytes<0>*)<sym> = t429;

    // 0x1406f6d88: cmp r11, rdi
    *(bytes<0>*)<sym> = t430;

    // 0x1406f6d8b: adc ecx, 0
    *(bytes<0>*)<sym> = t431;

    // 0x1406f6d91: cmp r11, r10
    *(bytes<0>*)<sym> = t432;

    // 0x1406f6d94: sbb ecx, r14d
    *(bytes<0>*)<sym> = t433;

    // 0x1406f6d97: add ecx, 0x1d651a64
    *(bytes<0>*)<sym> = t434;

    // 0x1406f6dd6: mov qword ptr [r15 + 0xe8], r10
    *(uint8_t*)0x7fff001fef2f = t435;
    *(uint8_t*)0x7fff001fef2e = t436;
    *(uint8_t*)0x7fff001fef2d = t437;
    *(uint8_t*)0x7fff001fef2c = t438;
    *(uint8_t*)0x7fff001fef2b = t439;
    *(uint8_t*)0x7fff001fef2a = t440;
    *(uint8_t*)0x7fff001fef29 = t441;
    *(uint64_t*)0x7fff001fef28 = v9183;

    // 0x1406f6df6: mov qword ptr [r15 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = t442;
    *(uint8_t*)0x7fff001fef36 = t443;
    *(uint8_t*)0x7fff001fef35 = t444;
    *(uint8_t*)0x7fff001fef34 = t445;
    *(uint8_t*)0x7fff001fef33 = t446;
    *(uint8_t*)0x7fff001fef32 = t447;
    *(uint8_t*)0x7fff001fef31 = t448;
    *(uint64_t*)0x7fff001fef30 = v9224;

    // 0x1406f6e04: mov qword ptr [r15 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t449;
    *(uint8_t*)0x7fff001fef46 = t450;
    *(uint8_t*)0x7fff001fef45 = t451;
    *(uint8_t*)0x7fff001fef44 = t452;
    *(uint8_t*)0x7fff001fef43 = t453;
    *(uint8_t*)0x7fff001fef42 = t454;
    *(uint8_t*)0x7fff001fef41 = t455;
    *(uint64_t*)0x7fff001fef40 = v9247;

    // 0x1406f6e29: mov qword ptr [r15 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t456;
    *(uint8_t*)0x7fff001fef96 = t457;
    *(uint8_t*)0x7fff001fef95 = t458;
    *(uint8_t*)0x7fff001fef94 = t459;
    *(uint8_t*)0x7fff001fef93 = t460;
    *(uint8_t*)0x7fff001fef92 = t461;
    *(uint8_t*)0x7fff001fef91 = t462;
    *(uint64_t*)0x7fff001fef90 = v9308;

    // 0x1406f7189: mov qword ptr [r12 + 0x158], r14
    *(uint8_t*)0x7fff001fef9f = t463;
    *(uint8_t*)0x7fff001fef9e = t464;
    *(uint8_t*)0x7fff001fef9d = t465;
    *(uint8_t*)0x7fff001fef9c = t466;
    *(uint8_t*)0x7fff001fef9b = t467;
    *(uint8_t*)0x7fff001fef9a = t468;
    *(uint8_t*)0x7fff001fef99 = t469;
    *(uint64_t*)0x7fff001fef98 = v10304;

    // 0x1406f71a4: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t470;
    *(uint8_t*)0x7fff001fefb6 = t471;
    *(uint8_t*)0x7fff001fefb5 = t472;
    *(uint8_t*)0x7fff001fefb4 = t473;
    *(uint8_t*)0x7fff001fefb3 = t474;
    *(uint8_t*)0x7fff001fefb2 = t475;
    *(uint8_t*)0x7fff001fefb1 = t476;
    *(uint64_t*)0x7fff001fefb0 = v10333;

    // 0x1406f71cb: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v10362;

    // 0x1406f7294: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v10575;

    // 0x140427d41: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x7d;
    *(uint64_t*)0x7fff001feff8 = 0x140427d45;

    // 0x140407324: call 0x14038d2b0
    *(uint64_t*)0x7fff001fee30 = 0x140407329;

    // 0x14038d2b0: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fee3f = t477;
    *(uint8_t*)0x7fff001fee3e = t478;
    *(uint8_t*)0x7fff001fee3d = t479;
    *(uint8_t*)0x7fff001fee3c = t480;
    *(uint8_t*)0x7fff001fee3b = t481;
    *(uint8_t*)0x7fff001fee3a = t482;
    *(uint8_t*)0x7fff001fee39 = t483;
    *(uint64_t*)0x7fff001fee38 = v10741;

    // 0x14038d2c0: mov qword ptr [rsp + 0x30], r8
    *(uint8_t*)0x7fff001fee67 = t484;
    *(uint8_t*)0x7fff001fee66 = t485;
    *(uint8_t*)0x7fff001fee65 = t486;
    *(uint8_t*)0x7fff001fee64 = t487;
    *(uint8_t*)0x7fff001fee63 = t488;
    *(uint8_t*)0x7fff001fee62 = t489;
    *(uint8_t*)0x7fff001fee61 = t490;
    *(uint64_t*)0x7fff001fee60 = v10747;

    // 0x14038d2c5: movups xmmword ptr [rsp + 0x38], xmm9
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x14038d2cb: mov qword ptr [rsp + 0x48], r12
    *(uint64_t*)0x7fff001fee78 = v10751;

    // 0x14038d2d0: mov qword ptr [rsp + 0x50], r14
    *(uint8_t*)0x7fff001fee87 = t491;
    *(uint8_t*)0x7fff001fee86 = t492;
    *(uint8_t*)0x7fff001fee85 = t493;
    *(uint8_t*)0x7fff001fee84 = t494;
    *(uint8_t*)0x7fff001fee83 = t495;
    *(uint8_t*)0x7fff001fee82 = t496;
    *(uint8_t*)0x7fff001fee81 = t497;
    *(uint64_t*)0x7fff001fee80 = v10753;

    // 0x14038d2d5: movups xmmword ptr [rsp + 0x58], xmm3
    *(uint128_t*)0x7fff001fee88 = 0x0;

    // 0x14038d2da: movups xmmword ptr [rsp + 0x68], xmm8
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d2e0: movups xmmword ptr [rsp + 0x78], xmm5
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d2e5: mov qword ptr [rsp + 0x88], rsi
    *(uint8_t*)0x7fff001feebf = t498;
    *(uint8_t*)0x7fff001feebe = t499;
    *(uint8_t*)0x7fff001feebd = t500;
    *(uint8_t*)0x7fff001feebc = t501;
    *(uint8_t*)0x7fff001feebb = t502;
    *(uint8_t*)0x7fff001feeba = t503;
    *(uint8_t*)0x7fff001feeb9 = t504;
    *(uint64_t*)0x7fff001feeb8 = v10761;

    // 0x14038d2ed: push rax
    *(uint8_t*)0x7fff001fee2f = t505;
    *(uint8_t*)0x7fff001fee2e = t506;
    *(uint8_t*)0x7fff001fee2d = t507;
    *(uint8_t*)0x7fff001fee2c = t508;
    *(uint8_t*)0x7fff001fee2b = t509;
    *(uint8_t*)0x7fff001fee2a = t510;
    *(uint8_t*)0x7fff001fee29 = t511;
    *(uint64_t*)0x7fff001fee28 = v10773;

    // 0x14038d2f0: mov qword ptr [rsp + 0x98], rax
    *(uint64_t*)0x7fff001feec0 = v11027;

    // 0x14038d302: push rax
    *(uint8_t*)0x7fff001fee2f = t512;
    *(uint8_t*)0x7fff001fee2e = t513;
    *(uint8_t*)0x7fff001fee2d = t514;
    *(uint8_t*)0x7fff001fee2c = t515;
    *(uint8_t*)0x7fff001fee2b = t516;
    *(uint8_t*)0x7fff001fee2a = t517;
    *(uint8_t*)0x7fff001fee29 = t518;
    *(uint64_t*)0x7fff001fee28 = v11041;

    // 0x14038d30b: mov qword ptr [rsp + 0xb0], rax
    *(uint64_t*)0x7fff001feed8 = v11075;

    // 0x14038d31c: call 0x14038d3bb
    *(uint64_t*)0x7fff001fee28 = 0x14038d321;

    // 0x14038d3bb: push rax
    *(uint8_t*)0x7fff001fee27 = t519;
    *(uint8_t*)0x7fff001fee26 = t520;
    *(uint8_t*)0x7fff001fee25 = t521;
    *(uint8_t*)0x7fff001fee24 = t522;
    *(uint8_t*)0x7fff001fee23 = t523;
    *(uint8_t*)0x7fff001fee22 = t524;
    *(uint8_t*)0x7fff001fee21 = t525;
    *(uint64_t*)0x7fff001fee20 = v11088;

    // 0x14038d3bc: push rbx
    *(uint8_t*)0x7fff001fee1f = t526;
    *(uint8_t*)0x7fff001fee1e = t527;
    *(uint8_t*)0x7fff001fee1d = t528;
    *(uint8_t*)0x7fff001fee1c = t529;
    *(uint8_t*)0x7fff001fee1b = t530;
    *(uint8_t*)0x7fff001fee1a = t531;
    *(uint8_t*)0x7fff001fee19 = t532;
    *(uint64_t*)0x7fff001fee18 = v10791;

    // 0x14038d3cd: mov qword ptr [rsp + 0xd8], rbx
    *(uint64_t*)0x7fff001feef0 = v11150;

    // 0x14038d321: movups xmmword ptr [rsp + 0xc8], xmm14
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;

    // 0x14038d32a: movups xmmword ptr [rsp + 0xd8], xmm6
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d332: mov qword ptr [rsp + 0xe8], r9
    *(uint8_t*)0x7fff001fef1f = t533;
    *(uint8_t*)0x7fff001fef1e = t534;
    *(uint8_t*)0x7fff001fef1d = t535;
    *(uint8_t*)0x7fff001fef1c = t536;
    *(uint8_t*)0x7fff001fef1b = t537;
    *(uint8_t*)0x7fff001fef1a = t538;
    *(uint8_t*)0x7fff001fef19 = t539;
    *(uint64_t*)0x7fff001fef18 = v10771;

    // 0x14038d33a: mov qword ptr [rsp + 0xf0], rax
    *(uint8_t*)0x7fff001fef27 = t540;
    *(uint8_t*)0x7fff001fef26 = t541;
    *(uint8_t*)0x7fff001fef25 = t542;
    *(uint8_t*)0x7fff001fef24 = t543;
    *(uint8_t*)0x7fff001fef23 = t544;
    *(uint8_t*)0x7fff001fef22 = t545;
    *(uint8_t*)0x7fff001fef21 = t546;
    *(uint64_t*)0x7fff001fef20 = v11166;

    // 0x14038d342: mov qword ptr [rsp + 0xf8], r13
    *(uint8_t*)0x7fff001fef2f = t547;
    *(uint8_t*)0x7fff001fef2e = t548;
    *(uint8_t*)0x7fff001fef2d = t549;
    *(uint8_t*)0x7fff001fef2c = t550;
    *(uint8_t*)0x7fff001fef2b = t551;
    *(uint8_t*)0x7fff001fef2a = t552;
    *(uint8_t*)0x7fff001fef29 = t553;
    *(uint64_t*)0x7fff001fef28 = v10775;

    // 0x14038d34a: mov qword ptr [rsp + 0x100], r15
    *(uint8_t*)0x7fff001fef37 = t554;
    *(uint8_t*)0x7fff001fef36 = t555;
    *(uint8_t*)0x7fff001fef35 = t556;
    *(uint8_t*)0x7fff001fef34 = t557;
    *(uint8_t*)0x7fff001fef33 = t558;
    *(uint8_t*)0x7fff001fef32 = t559;
    *(uint8_t*)0x7fff001fef31 = t560;
    *(uint64_t*)0x7fff001fef30 = v10777;

    // 0x14038d352: mov qword ptr [rsp + 0x108], r11
    *(uint64_t*)0x7fff001fef38 = v10779;

    // 0x14038d35a: movups xmmword ptr [rsp + 0x110], xmm11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d363: mov qword ptr [rsp + 0x120], rbp
    *(uint8_t*)0x7fff001fef57 = t561;
    *(uint8_t*)0x7fff001fef56 = t562;
    *(uint8_t*)0x7fff001fef55 = t563;
    *(uint8_t*)0x7fff001fef54 = t564;
    *(uint8_t*)0x7fff001fef53 = t565;
    *(uint8_t*)0x7fff001fef52 = t566;
    *(uint8_t*)0x7fff001fef51 = t567;
    *(uint64_t*)0x7fff001fef50 = v10783;

    // 0x14038d36b: mov qword ptr [rsp + 0x128], r10
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint64_t*)0x7fff001fef58 = v10785;

    // 0x14038d373: movups xmmword ptr [rsp + 0x130], xmm4
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint128_t*)0x7fff001fef60 = 0x0;

    // 0x14038d37b: movups xmmword ptr [rsp + 0x140], xmm10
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

    // 0x14038d384: mov qword ptr [rsp + 0x150], rbx
    *(uint8_t*)0x7fff001fef87 = t568;
    *(uint8_t*)0x7fff001fef86 = t569;
    *(uint8_t*)0x7fff001fef85 = t570;
    *(uint8_t*)0x7fff001fef84 = t571;
    *(uint8_t*)0x7fff001fef83 = t572;
    *(uint8_t*)0x7fff001fef82 = t573;
    *(uint8_t*)0x7fff001fef81 = t574;
    *(uint64_t*)0x7fff001fef80 = v11163;

    // 0x14038d38c: mov qword ptr [rsp + 0x158], rdi
    *(uint8_t*)0x7fff001fef8f = t575;
    *(uint8_t*)0x7fff001fef8e = t576;
    *(uint8_t*)0x7fff001fef8d = t577;
    *(uint8_t*)0x7fff001fef8c = t578;
    *(uint8_t*)0x7fff001fef8b = t579;
    *(uint8_t*)0x7fff001fef8a = t580;
    *(uint8_t*)0x7fff001fef89 = t581;
    *(uint64_t*)0x7fff001fef88 = v10793;

    // 0x14038d394: movups xmmword ptr [rsp + 0x160], xmm0
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d39c: mov qword ptr [rsp + 0x170], rdx
    *(uint8_t*)0x7fff001fefa7 = t582;
    *(uint8_t*)0x7fff001fefa6 = t583;
    *(uint8_t*)0x7fff001fefa5 = t584;
    *(uint8_t*)0x7fff001fefa4 = t585;
    *(uint8_t*)0x7fff001fefa3 = t586;
    *(uint8_t*)0x7fff001fefa2 = t587;
    *(uint8_t*)0x7fff001fefa1 = t588;
    *(uint64_t*)0x7fff001fefa0 = v10797;

    // 0x14038d3a4: movups xmmword ptr [rsp + 0x178], xmm1
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint128_t*)0x7fff001fefa8 = 0x0;

    // 0x14038d3ac: movups xmmword ptr [rsp + 0x188], xmm13
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x1414e57bf: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd0 = v11466;

    // 0x14038efd4: test rax, rax
    *(bytes<0>*)<sym> = v11488;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t589;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed7f = v10854;
    *(uint8_t*)0x7fff001fed7e = v10855;
    *(uint8_t*)0x7fff001fed7d = v10856;
    *(uint8_t*)0x7fff001fed7c = v10857;
    *(uint8_t*)0x7fff001fed7b = v10858;
    *(uint8_t*)0x7fff001fed7a = v10859;
    *(uint8_t*)0x7fff001fed79 = v10860;
    *(uint8_t*)0x7fff001fed77 = v10835;
    *(uint8_t*)0x7fff001fed76 = v10836;
    *(uint8_t*)0x7fff001fed75 = v10837;
    *(uint8_t*)0x7fff001fed74 = v10838;
    *(uint8_t*)0x7fff001fed73 = v10839;
    *(uint8_t*)0x7fff001fed72 = v10840;
    *(uint8_t*)0x7fff001fed71 = v10841;
    *(uint128_t*)0x7fff001fed70 = v11521;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint128_t*)0x7fff001fed80 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t590;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fed9f = v10884;
    *(uint8_t*)0x7fff001fed9e = v10885;
    *(uint8_t*)0x7fff001fed9d = v10886;
    *(uint8_t*)0x7fff001fed9c = v10887;
    *(uint8_t*)0x7fff001fed9b = v10888;
    *(uint8_t*)0x7fff001fed9a = v10889;
    *(uint8_t*)0x7fff001fed99 = v10890;
    *(uint8_t*)0x7fff001fed97 = v10865;
    *(uint8_t*)0x7fff001fed96 = v10866;
    *(uint8_t*)0x7fff001fed95 = v10867;
    *(uint8_t*)0x7fff001fed94 = v10868;
    *(uint8_t*)0x7fff001fed93 = v10869;
    *(uint8_t*)0x7fff001fed92 = v10870;
    *(uint8_t*)0x7fff001fed91 = v10871;
    *(uint128_t*)0x7fff001fed90 = v11598;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint128_t*)0x7fff001feda0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t591;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedbf = v10925;
    *(uint8_t*)0x7fff001fedbe = v10926;
    *(uint8_t*)0x7fff001fedbd = v10927;
    *(uint8_t*)0x7fff001fedbc = v10928;
    *(uint8_t*)0x7fff001fedbb = v10929;
    *(uint8_t*)0x7fff001fedba = v10930;
    *(uint8_t*)0x7fff001fedb9 = v10931;
    *(uint8_t*)0x7fff001fedb7 = v10914;
    *(uint8_t*)0x7fff001fedb6 = v10915;
    *(uint8_t*)0x7fff001fedb5 = v10916;
    *(uint8_t*)0x7fff001fedb4 = v10917;
    *(uint8_t*)0x7fff001fedb3 = v10918;
    *(uint8_t*)0x7fff001fedb2 = v10919;
    *(uint8_t*)0x7fff001fedb1 = v10920;
    *(uint128_t*)0x7fff001fedb0 = v11675;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint128_t*)0x7fff001fedc0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint128_t*)0x7fff001fedd0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint128_t*)0x7fff001fede0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t592;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fedff = v11031;
    *(uint8_t*)0x7fff001fedfe = v11032;
    *(uint8_t*)0x7fff001fedfd = v11033;
    *(uint8_t*)0x7fff001fedfc = v11034;
    *(uint8_t*)0x7fff001fedfb = v11035;
    *(uint8_t*)0x7fff001fedfa = v11036;
    *(uint8_t*)0x7fff001fedf9 = v11037;
    *(uint8_t*)0x7fff001fedf7 = v10993;
    *(uint8_t*)0x7fff001fedf6 = v10994;
    *(uint8_t*)0x7fff001fedf5 = v10995;
    *(uint8_t*)0x7fff001fedf4 = v10996;
    *(uint8_t*)0x7fff001fedf3 = v10997;
    *(uint8_t*)0x7fff001fedf2 = v10998;
    *(uint8_t*)0x7fff001fedf1 = v10999;
    *(uint128_t*)0x7fff001fedf0 = v11828;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint128_t*)0x7fff001fee00 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint128_t*)0x7fff001fee10 = 0x7fff001feff8;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x40;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x3d;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x140003dc30000000000000000;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint128_t*)0x7fff001fee40 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t593;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = v11221;
    *(uint8_t*)0x7fff001fee5e = v11222;
    *(uint8_t*)0x7fff001fee5d = v11223;
    *(uint8_t*)0x7fff001fee5c = v11224;
    *(uint8_t*)0x7fff001fee5b = v11225;
    *(uint8_t*)0x7fff001fee5a = v11226;
    *(uint8_t*)0x7fff001fee59 = v11227;
    *(uint8_t*)0x7fff001fee57 = v11210;
    *(uint8_t*)0x7fff001fee56 = v11211;
    *(uint8_t*)0x7fff001fee55 = v11212;
    *(uint8_t*)0x7fff001fee54 = v11213;
    *(uint8_t*)0x7fff001fee53 = v11214;
    *(uint8_t*)0x7fff001fee52 = v11215;
    *(uint8_t*)0x7fff001fee51 = v11216;
    *(uint128_t*)0x7fff001fee50 = v12057;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t594;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v11243;
    *(uint8_t*)0x7fff001fee6e = v11244;
    *(uint8_t*)0x7fff001fee6d = v11245;
    *(uint8_t*)0x7fff001fee6c = v11246;
    *(uint8_t*)0x7fff001fee6b = v11247;
    *(uint8_t*)0x7fff001fee6a = v11248;
    *(uint8_t*)0x7fff001fee69 = v11249;
    *(uint8_t*)0x7fff001fee67 = v11232;
    *(uint8_t*)0x7fff001fee66 = v11233;
    *(uint8_t*)0x7fff001fee65 = v11234;
    *(uint8_t*)0x7fff001fee64 = v11235;
    *(uint8_t*)0x7fff001fee63 = v11236;
    *(uint8_t*)0x7fff001fee62 = v11237;
    *(uint8_t*)0x7fff001fee61 = v11238;
    *(uint128_t*)0x7fff001fee60 = v12096;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t595;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = v11284;
    *(uint8_t*)0x7fff001fee8e = v11285;
    *(uint8_t*)0x7fff001fee8d = v11286;
    *(uint8_t*)0x7fff001fee8c = v11287;
    *(uint8_t*)0x7fff001fee8b = v11288;
    *(uint8_t*)0x7fff001fee8a = v11289;
    *(uint8_t*)0x7fff001fee89 = v11290;
    *(uint8_t*)0x7fff001fee87 = v11265;
    *(uint8_t*)0x7fff001fee86 = v11266;
    *(uint8_t*)0x7fff001fee85 = v11267;
    *(uint8_t*)0x7fff001fee84 = v11268;
    *(uint8_t*)0x7fff001fee83 = v11269;
    *(uint8_t*)0x7fff001fee82 = v11270;
    *(uint8_t*)0x7fff001fee81 = v11271;
    *(uint128_t*)0x7fff001fee80 = v12173;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint128_t*)0x7fff001fee90 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t596;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = v11344;
    *(uint8_t*)0x7fff001feebe = v11345;
    *(uint8_t*)0x7fff001feebd = v11346;
    *(uint8_t*)0x7fff001feebc = v11347;
    *(uint8_t*)0x7fff001feebb = v11348;
    *(uint8_t*)0x7fff001feeba = v11349;
    *(uint8_t*)0x7fff001feeb9 = v11350;
    *(uint8_t*)0x7fff001feeb7 = v11325;
    *(uint8_t*)0x7fff001feeb6 = v11326;
    *(uint8_t*)0x7fff001feeb5 = v11327;
    *(uint8_t*)0x7fff001feeb4 = v11328;
    *(uint8_t*)0x7fff001feeb3 = v11329;
    *(uint8_t*)0x7fff001feeb2 = v11330;
    *(uint8_t*)0x7fff001feeb1 = v11331;
    *(uint128_t*)0x7fff001feeb0 = v12288;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t597;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = v11374;
    *(uint8_t*)0x7fff001feece = v11375;
    *(uint8_t*)0x7fff001feecd = v11376;
    *(uint8_t*)0x7fff001feecc = v11377;
    *(uint8_t*)0x7fff001feecb = v11378;
    *(uint8_t*)0x7fff001feeca = v11379;
    *(uint8_t*)0x7fff001feec9 = v11380;
    *(uint8_t*)0x7fff001feec7 = v11355;
    *(uint8_t*)0x7fff001feec6 = v11356;
    *(uint8_t*)0x7fff001feec5 = v11357;
    *(uint8_t*)0x7fff001feec4 = v11358;
    *(uint8_t*)0x7fff001feec3 = v11359;
    *(uint8_t*)0x7fff001feec2 = v11360;
    *(uint8_t*)0x7fff001feec1 = v11361;
    *(uint128_t*)0x7fff001feec0 = v12327;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038eff2: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t598;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = v11385;
    *(uint8_t*)0x7fff001feede = v11386;
    *(uint8_t*)0x7fff001feedd = v11387;
    *(uint8_t*)0x7fff001feedc = v11388;
    *(uint8_t*)0x7fff001feedb = v11389;
    *(uint8_t*)0x7fff001feeda = v11390;
    *(uint8_t*)0x7fff001feed9 = v11391;
    *(uint8_t*)0x7fff001feed7 = v11366;
    *(uint8_t*)0x7fff001feed6 = v11367;
    *(uint8_t*)0x7fff001feed5 = v11368;
    *(uint8_t*)0x7fff001feed4 = v11369;
    *(uint8_t*)0x7fff001feed3 = v11370;
    *(uint8_t*)0x7fff001feed2 = v11371;
    *(uint8_t*)0x7fff001feed1 = v11372;
    *(uint128_t*)0x7fff001feed0 = v12366;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038eff7: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038efff: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1401765d5: mov qword ptr [rsi - 8], r11
    *(uint8_t*)0x7fff001feff7 = t599;
    *(uint8_t*)0x7fff001feff6 = t600;
    *(uint8_t*)0x7fff001feff5 = t601;
    *(uint8_t*)0x7fff001feff4 = t602;
    *(uint8_t*)0x7fff001feff3 = t603;
    *(uint8_t*)0x7fff001feff2 = t604;
    *(uint8_t*)0x7fff001feff1 = t605;
    *(uint64_t*)0x7fff001feff0 = v12516;

    // 0x1401765d9: mov qword ptr [rsi - 0x10], r9
    *(uint8_t*)0x7fff001fefef = t606;
    *(uint8_t*)0x7fff001fefee = t607;
    *(uint8_t*)0x7fff001fefed = t608;
    *(uint8_t*)0x7fff001fefec = t609;
    *(uint8_t*)0x7fff001fefeb = t610;
    *(uint8_t*)0x7fff001fefea = t611;
    *(uint8_t*)0x7fff001fefe9 = t612;
    *(uint64_t*)0x7fff001fefe8 = v12506;

    // 0x1401765dd: mov qword ptr [rsi - 0x18], r8
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v12504;

    // 0x1401765e1: mov qword ptr [rsi - 0x20], r10
    *(uint8_t*)0x7fff001fefdf = t613;
    *(uint8_t*)0x7fff001fefde = t614;
    *(uint8_t*)0x7fff001fefdd = t615;
    *(uint8_t*)0x7fff001fefdc = t616;
    *(uint8_t*)0x7fff001fefdb = t617;
    *(uint8_t*)0x7fff001fefda = t618;
    *(uint8_t*)0x7fff001fefd9 = t619;
    *(uint64_t*)0x7fff001fefd8 = v12508;

    // 0x1401765e5: mov qword ptr [rsi - 0x28], r15
    *(uint8_t*)0x7fff001fefd7 = t620;
    *(uint8_t*)0x7fff001fefd6 = t621;
    *(uint8_t*)0x7fff001fefd5 = t622;
    *(uint8_t*)0x7fff001fefd4 = t623;
    *(uint8_t*)0x7fff001fefd3 = t624;
    *(uint8_t*)0x7fff001fefd2 = t625;
    *(uint8_t*)0x7fff001fefd1 = t626;
    *(uint64_t*)0x7fff001fefd0 = v12522;

    // 0x1401765e9: mov qword ptr [rsi - 0x30], rbx
    *(uint8_t*)0x7fff001fefcf = t627;
    *(uint8_t*)0x7fff001fefce = t628;
    *(uint8_t*)0x7fff001fefcd = t629;
    *(uint8_t*)0x7fff001fefcc = t630;
    *(uint8_t*)0x7fff001fefcb = t631;
    *(uint8_t*)0x7fff001fefca = t632;
    *(uint8_t*)0x7fff001fefc9 = t633;
    *(uint64_t*)0x7fff001fefc8 = v12518;

    // 0x1401765ed: mov qword ptr [rsi - 0x38], r14
    *(uint8_t*)0x7fff001fefc7 = t634;
    *(uint8_t*)0x7fff001fefc6 = t635;
    *(uint8_t*)0x7fff001fefc5 = t636;
    *(uint8_t*)0x7fff001fefc4 = t637;
    *(uint8_t*)0x7fff001fefc3 = t638;
    *(uint8_t*)0x7fff001fefc2 = t639;
    *(uint8_t*)0x7fff001fefc1 = t640;
    *(uint64_t*)0x7fff001fefc0 = v12520;

    // 0x1401765f5: mov qword ptr [rsi - 0x70], 0xeac2255
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0xe;
    *(uint8_t*)0x7fff001fef8a = 0xac;
    *(uint8_t*)0x7fff001fef89 = 0x22;
    *(uint64_t*)0x7fff001fef88 = 0xeac2255;

    // 0x1401765fd: mov qword ptr [rax + 0x373f55], r8
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v12603;

    // 0x140176608: mov dword ptr [rsi - 0x68], 0x30
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint32_t*)0x7fff001fef90 = 0x30;

    // 0x14017660f: mov qword ptr [rsi - 0x60], 0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = 0x0;

    // 0x140176617: mov dword ptr [rsi - 0x50], 0x240
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x2;
    *(uint32_t*)0x7fff001fefa8 = 0x240;

    // 0x14017661e: mov qword ptr [rsi - 0x58], r13
    *(uint8_t*)0x7fff001fefa7 = t641;
    *(uint8_t*)0x7fff001fefa6 = t642;
    *(uint8_t*)0x7fff001fefa5 = t643;
    *(uint8_t*)0x7fff001fefa4 = t644;
    *(uint8_t*)0x7fff001fefa3 = t645;
    *(uint8_t*)0x7fff001fefa2 = t646;
    *(uint8_t*)0x7fff001fefa1 = t647;
    *(uint64_t*)0x7fff001fefa0 = v12524;

    // 0x140176625: movups xmmword ptr [rsi - 0x48], xmm0
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x140176648: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v12699;

    // 0x140176659: mov qword ptr [r12 + 0x28], r9
    *(uint8_t*)0x7fff001fed9f = t648;
    *(uint8_t*)0x7fff001fed9e = t649;
    *(uint8_t*)0x7fff001fed9d = t650;
    *(uint8_t*)0x7fff001fed9c = t651;
    *(uint8_t*)0x7fff001fed9b = t652;
    *(uint8_t*)0x7fff001fed9a = t653;
    *(uint8_t*)0x7fff001fed99 = t654;
    *(uint64_t*)0x7fff001fed98 = v12719;

    // 0x14017665e: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fedbf = t655;
    *(uint8_t*)0x7fff001fedbe = t656;
    *(uint8_t*)0x7fff001fedbd = t657;
    *(uint8_t*)0x7fff001fedbc = t658;
    *(uint8_t*)0x7fff001fedbb = t659;
    *(uint8_t*)0x7fff001fedba = t660;
    *(uint8_t*)0x7fff001fedb9 = t661;
    *(uint64_t*)0x7fff001fedb8 = v12500;

    // 0x140176663: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001fedf7 = t662;
    *(uint8_t*)0x7fff001fedf6 = t663;
    *(uint8_t*)0x7fff001fedf5 = t664;
    *(uint8_t*)0x7fff001fedf4 = t665;
    *(uint8_t*)0x7fff001fedf3 = t666;
    *(uint8_t*)0x7fff001fedf2 = t667;
    *(uint8_t*)0x7fff001fedf1 = t668;
    *(uint64_t*)0x7fff001fedf0 = v12514;

    // 0x140176672: mov qword ptr [r12 + 0xa0], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xef;
    *(uint64_t*)0x7fff001fee10 = v12759;

    // 0x14017667a: mov qword ptr [r12 + 0xe0], r11
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v12692;

    // 0x140176682: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x7f;
    *(uint8_t*)0x7fff001fee5c = 0xff;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x1f;
    *(uint8_t*)0x7fff001fee59 = 0xef;
    *(uint64_t*)0x7fff001fee58 = v12627;

    // 0x14017668a: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fee6f = t669;
    *(uint8_t*)0x7fff001fee6e = t670;
    *(uint8_t*)0x7fff001fee6d = t671;
    *(uint8_t*)0x7fff001fee6c = t672;
    *(uint8_t*)0x7fff001fee6b = t673;
    *(uint8_t*)0x7fff001fee6a = t674;
    *(uint8_t*)0x7fff001fee69 = t675;
    *(uint64_t*)0x7fff001fee68 = v12502;

    // 0x140176692: mov qword ptr [r12 + 0x148], r9
    *(uint8_t*)0x7fff001feebf = t648;
    *(uint8_t*)0x7fff001feebe = t649;
    *(uint8_t*)0x7fff001feebd = t650;
    *(uint8_t*)0x7fff001feebc = t651;
    *(uint8_t*)0x7fff001feebb = t652;
    *(uint8_t*)0x7fff001feeba = t653;
    *(uint8_t*)0x7fff001feeb9 = t654;
    *(uint64_t*)0x7fff001feeb8 = v12719;

    // 0x14017669a: mov qword ptr [r12 + 0x168], r10
    *(uint64_t*)0x7fff001feed8 = v12688;

    // 0x140f9efc5: mov qword ptr [rax + 8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x1;
    *(uint8_t*)0x7fff001fef3b = 0x40;
    *(uint8_t*)0x7fff001fef3a = 0x14;
    *(uint8_t*)0x7fff001fef39 = 0xff;
    *(uint64_t*)0x7fff001fef38 = v12847;

    // 0x140f9efd3: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0xff;
    *(uint8_t*)0x7fff001feec4 = 0xff;
    *(uint8_t*)0x7fff001feec3 = 0xff;
    *(uint8_t*)0x7fff001feec2 = 0xff;
    *(uint8_t*)0x7fff001feec1 = 0xff;
    *(uint64_t*)0x7fff001feec0 = v12860;

    // 0x140f9efde: movups xmmword ptr [r12 + 0x158], xmm0
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x1403d97cd: call 0x14038d3d8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint8_t*)0x7fff001fed6b = 0x40;
    *(uint8_t*)0x7fff001fed6a = 0x3d;
    *(uint8_t*)0x7fff001fed69 = 0x97;
    *(uint64_t*)0x7fff001fed68 = 0x1403d97d2;

    // 0x1403d97da: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x1;
    *(uint8_t*)0x7fff001fef2b = 0x40;
    *(uint8_t*)0x7fff001fef2a = 0x3d;
    *(uint8_t*)0x7fff001fef29 = 0x97;
    *(uint64_t*)0x7fff001fef28 = 0x1403d97de;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001fef27 = t676;
    *(uint8_t*)0x7fff001fef26 = t677;
    *(uint8_t*)0x7fff001fef25 = t678;
    *(uint8_t*)0x7fff001fef24 = t679;
    *(uint8_t*)0x7fff001fef23 = t680;
    *(uint8_t*)0x7fff001fef22 = t681;
    *(uint8_t*)0x7fff001fef21 = t682;
    *(uint64_t*)0x7fff001fef20 = v12929;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fef1f = t683;
    *(uint8_t*)0x7fff001fef1e = t684;
    *(uint8_t*)0x7fff001fef1d = t685;
    *(uint8_t*)0x7fff001fef1c = t686;
    *(uint8_t*)0x7fff001fef1b = t687;
    *(uint8_t*)0x7fff001fef1a = t688;
    *(uint8_t*)0x7fff001fef19 = t689;
    *(uint64_t*)0x7fff001fef18 = v12937;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0xff;
    *(uint8_t*)0x7fff001fef14 = 0xff;
    *(uint8_t*)0x7fff001fef13 = 0xff;
    *(uint8_t*)0x7fff001fef12 = 0xff;
    *(uint8_t*)0x7fff001fef11 = 0xff;
    *(uint64_t*)0x7fff001fef10 = v12969;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fef0f = t690;
    *(uint8_t*)0x7fff001fef0e = t691;
    *(uint8_t*)0x7fff001fef0d = t692;
    *(uint8_t*)0x7fff001fef0c = t693;
    *(uint8_t*)0x7fff001fef0b = t694;
    *(uint8_t*)0x7fff001fef0a = t695;
    *(uint8_t*)0x7fff001fef09 = t696;
    *(uint64_t*)0x7fff001fef08 = v12967;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x15;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint64_t*)0x7fff001feed8 = 0x14015000c;

    // 0xeb92cee7ad4d3420: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
