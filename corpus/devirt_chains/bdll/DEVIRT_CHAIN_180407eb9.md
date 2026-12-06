# Devirtualized pseudocode — chain bdll_180407eb9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x180407eb9` |
| seed | `0xb0ac659c20e3b7fe` |
| insns_emulated | `4000` |
| expected_insns | `2240` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc81c892fb47dcfba` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2120 |
| raw mem_writes | 5286 |
| stmts after lifting | 4190 |
| constant-only writes before fold | 2405 |
| constant-only writes after fold  | 2405 |
| byte-stores coalesced | 205 |
| stmts killed by DCE | 1778 |
| CSE duplicate RHS avoided | 55 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.26 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xc81c892fb47dcfbc
```

## CSE common sub-expressions

```
    t1 = (v3889 + v3773)
    t2 = (v3896 - v3880)
    t3 = (v3912 + v3904)
    t4 = (v3922 + v3880)
    t5 = -(v3926)
    t6 = (v3976 - v3926)
    t7 = (v3926 + v3972)
    t8 = (v3978 - v3972)
    t9 = (v4604 - v4392)
   t10 = (v4606 + v4595)
   t11 = (v4614 - v4624)
   t12 = (v4636 + v4628)
   t13 = zext<?>(v4657)
   t14 = zext<?>(v4666)
   t15 = zext<?>(v4681)
   t16 = zext<?>(v4690)
   t17 = (v4823 + v4602)
   t18 = (v4830 - v4814)
   t19 = (v4846 + v4838)
   t20 = (v4858 + v4814)
   t21 = (v4970 - v4862)
   t22 = (v5019 - v4862)
   t23 = (v4862 + v5015)
   t24 = (v5021 - v5015)
   t25 = (v5298 + v3773)
   t26 = (v5458 + v5343)
   t27 = (v5474 - v5466)
   t28 = (v5437 + v5476)
   t29 = (v5476 + v4569)
   t30 = (v5506 - v5502)
   t31 = (v5502 + v5466)
   t32 = (v5522 + v5530)
   t33 = (v5551 - v5571)
   t34 = (v5583 + v5575)
   t35 = (v5601 + v5593)
   t36 = (v7655 + v3773)
   t37 = (v7679 - v7662)
   t38 = (v7681 + v7689)
   t39 = (v7739 - v7662)
   t40 = (v7749 + v7689)
   t41 = (v7765 - v7790)
   t42 = (v7773 + v7790)
   t43 = (v7810 + v7802)
   t44 = (v7812 + v7829)
   t45 = (v7843 - v7841)
   t46 = (v7857 * v7841)
   t47 = (v7859 - v7853)
   t48 = (v7875 + v7841)
   t49 = -(v7875)
   t50 = (v7893 - v7841)
   t51 = (v7905 + v7895)
   t52 = (v7883 + v7921)
   t53 = (v7885 - v7921)
   t54 = (v7941 + v7925)
   t55 = concat(extract<63:8>(v7833), 0x1)
   t56 = concat(extract<63:8>(v7833), 0x0)
   t57 = (v8772 - v8697)
   t58 = (v8774 - v8716)
   t59 = (v8801 + v8793)
   t60 = (v8716 + v8697)
   t61 = (v8817 + v8811)
   t62 = (v9478 - v9189)
   t63 = (v9480 - v9252)
   t64 = (v9496 + v9488)
   t65 = (v9189 + v9506)
   t66 = (v9508 + v9252)
   t67 = (v9516 + v9524)
   t68 = (v9538 - v9355)
   t69 = (v9564 + v9556)
   t70 = (v9574 + v9355)
   t71 = (v9608 - v9601)
   t72 = (v9618 + v9610)
   t73 = (v9601 + v9506)
   t74 = (v9632 + v9628)
   t75 = (v9666 - v9659)
   t76 = (v9676 + v9668)
   t77 = (v9659 + v9506)
   t78 = (v9690 + v9686)
   t79 = (v9736 - v9729)
   t80 = (v9748 + v9740)
   t81 = (v9729 + v9506)
   t82 = (v9773 + v9769)
   t83 = (v9738 - v9791)
   t84 = (v9806 + v9798)
   t85 = (v9357 - v9506)
   t86 = (v9822 + v9829)
   t87 = (v9837 - v9791)
   t88 = (v9845 - v9816)
   t89 = (v9861 + v9853)
   t90 = (v9933 + v9829)
   t91 = (v9940 - v9791)
   t92 = (v9948 - v9816)
   t93 = (v9956 - v9871)
   t94 = (v9972 + v9964)
   t95 = (v9791 + v9506)
   t96 = (v9982 + v9816)
   t97 = (v9990 + v9871)
   t98 = zext<?>(v10029)
   t99 = zext<?>(v10034)
  t100 = (v10042 >> 0x1d)
  t101 = concat(0x0, ((v10062 == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v10070)
  t103 = (v10079 << 0x1d)
  t104 = (v10035 | v10081)
  t105 = (v10095 >> 0x3a)
  t106 = concat(extract<63:8>(v10071), ((v10109 == 1) ? 0x1 : 0x0))
  t107 = concat(0x0, (((v10062 == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)))
  t108 = concat(0x0, ((((v10062 == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10097)))
  t109 = (v10128 & v10088)
  t110 = zext<?>(v10138)
  t111 = (v10139 << 0x3a)
  t112 = (v10130 | v10141)
  t113 = (v10044 - zext<?>(v10170))
  t114 = (v10228 + zext<?>(v10211))
  t115 = zext<?>(v10240)
  t116 = zext<?>(v10243)
  t117 = zext<?>(v10251)
  t118 = (v10259 >> 0x1a)
  t119 = zext<?>(v10270)
  t120 = zext<?>(v10273)
  t121 = zext<?>(v10289)
  t122 = zext<?>(v10298)
  t123 = (v10290 << 0x1a)
  t124 = (v10252 | v10306)
  t125 = (v10320 >> 0x34)
  t126 = concat(extract<63:16>(v10322), (extract<15:0>(v10322) + zext<?>(v10331)))
  t127 = (v10345 & v10313)
  t128 = zext<?>(v10355)
  t129 = (v10356 << 0x34)
  t130 = (v10347 | v10358)
  t131 = (v10393 - zext<?>(v10387))
  t132 = (v10385 - v10203)
  t133 = (v10395 - (v10199 + zext<?>(v10405)))
  t134 = (v10230 + zext<?>(v10448))
  t135 = (v10473 - v10466)
  t136 = (v10483 + v10475)
  t137 = (v10466 + v10261)
  t138 = concat(extract<63:8>(v10497), 0x14)
  t139 = (v10505 + v10493)
  t140 = (v11100 ^ v11096)
  t141 = (v11102 * v11096)
  t142 = (v11113 >> 0x3c)
  t143 = (v11141 >> 0x20)
  t144 = zext<?>(v11152)
  t145 = (v11145 >> (zext<64>(extract<7:0>(v11115)) & 0x3f))
  t146 = (v11155 ^ v11109)
  t147 = (v11162 * v11096)
  t148 = (v11175 ^ v11173)
  t149 = (v11177 * v11173)
  t150 = (v11188 >> 0x3c)
  t151 = (v11197 >> 0x20)
  t152 = zext<?>(v11208)
  t153 = (v11201 >> (zext<64>(extract<7:0>(v11190)) & 0x3f))
  t154 = (v11211 ^ v11184)
  t155 = (v11218 * v11173)
  t156 = (v11169 ^ v11225)
  t157 = (v11274 ^ v11267)
  t158 = concat(0x0, ((v11288 == 1) ? 0x1 : 0x0))
  t159 = (v11318 ^ v11316)
  t160 = (v11320 * v11316)
  t161 = (v11331 >> 0x3c)
  t162 = (v11340 >> 0x20)
  t163 = zext<?>(v11351)
  t164 = (v11344 >> (zext<64>(extract<7:0>(v11333)) & 0x3f))
  t165 = zext<?>(v11361)
  t166 = zext<?>(v11364)
  t167 = (v11354 ^ v11327)
  t168 = (v11367 * v11316)
  t169 = (v11374 ^ v11225)
  t170 = (v11385 ^ v11378)
  t171 = zext<?>(v11405)
  t172 = concat(extract<63:8>(v10454), ((v11392 == 1) ? 0x1 : 0x0))
  t173 = (v11416 ^ v11414)
  t174 = (v11418 * v11414)
  t175 = (v11429 >> 0x3c)
  t176 = (v11438 >> 0x20)
  t177 = zext<?>(v11449)
  t178 = (v11442 >> (zext<64>(extract<7:0>(v11431)) & 0x3f))
  t179 = (v11452 ^ v11425)
  t180 = (v11482 * v11414)
  t181 = zext<?>(v11493)
  t182 = concat(extract<63:8>(v11494), (((v11288 == 1) ? 0x1 : 0x0) & ((v11392 == 1) ? 0x1 : 0x0)))
  t183 = concat(extract<63:8>(v11494), ((((v11288 == 1) ? 0x1 : 0x0) & ((v11392 == 1) ? 0x1 : 0x0)) & 0x1))
  t184 = (v11489 ^ v11225)
  t185 = (v11517 ^ v11510)
  t186 = concat(0x0, ((v11531 == 1) ? 0x1 : 0x0))
  t187 = (v11098 ^ v11553)
  t188 = (v11555 * v11553)
  t189 = (v11566 >> 0x3c)
  t190 = (v11575 >> 0x20)
  t191 = zext<?>(v11586)
  t192 = (v11579 >> (zext<64>(extract<7:0>(v11568)) & 0x3f))
  t193 = (v11589 ^ v11562)
  t194 = (v11596 * v11553)
  t195 = (v11603 ^ v11225)
  t196 = (v11607 - v11088)
  t197 = (v11627 - v11263)
  t198 = (v11727 + v11648)
  t199 = zext<?>(v11806)
  t200 = zext<?>(v11809)
  t201 = (v11729 * v11810)
  t202 = (v11635 + v11828)
  t203 = (v11843 + v11614)
  t204 = (v11853 - v11845)
  t205 = (v12203 - v11828)
  t206 = (v12227 + v12219)
  t207 = (v11845 + v9303)
  t208 = (v12253 + v12245)
  t209 = (v12328 - v12310)
  t210 = (v12338 + v12330)
  t211 = (v12387 + v12389)
  t212 = (v12391 + v12380)
  t213 = (v12407 - v12389)
  t214 = (v12409 - v12380)
  t215 = (v12425 + v12417)
  t216 = (v12439 | v11250)
  t217 = (v12515 * v12427)
  t218 = (v12522 + v12399)
  t219 = zext<?>(v12571)
  t220 = zext<?>(v12600)
  t221 = zext<?>(v12622)
  t222 = (v12623 | v12370)
  t223 = (v12646 - v12639)
  t224 = (v12648 + v12656)
  t225 = (v12630 - v12672)
  t226 = (v12680 + v12656)
  t227 = (v12658 - v12702)
  t228 = (v12737 - v12698)
  t229 = (v12761 + v12753)
  t230 = (v12763 * v12441)
  t231 = (v12775 - v12777)
  t232 = (v12779 * v12441)
  t233 = (v12802 | v12793)
  t234 = (v12818 * v12340)
  t235 = (v12831 + v12825)
  t236 = (v12860 + v12777)
  t237 = (v12875 - v12867)
  t238 = (v12885 + v12877)
  t239 = (v12893 - v12867)
  t240 = (v12903 + v12885)
  t241 = (v12925 - v12921)
  t242 = (v12933 + v12885)
  t243 = (v12911 - v12921)
  t244 = (v12963 * v12793)
  t245 = (v12975 + v12921)
  t246 = (v12991 - v12971)
  t247 = (v12999 + v12971)
  t248 = (v13023 + v13015)
  t249 = (v13069 - v12698)
  t250 = (v13085 - v12771)
  t251 = (v13101 + v13093)
  t252 = (v12698 + v12672)
  t253 = (v13119 - v12771)
  t254 = (v13127 + v12771)
  t255 = (v13173 + v13165)
  t256 = (v13197 - v13199)
  t257 = (v13201 - v12787)
  t258 = (v13221 + v13199)
  t259 = -(v13221)
  t260 = (v13265 - zext<?>(v13259))
  t261 = zext<?>(v13277)
  t262 = concat(extract<63:8>(v13278), (((v11531 == 1) ? 0x1 : 0x0) & ((v11392 == 1) ? 0x1 : 0x0)))
  t263 = concat(extract<63:8>(v13278), ((((v11531 == 1) ? 0x1 : 0x0) & ((v11392 == 1) ? 0x1 : 0x0)) & 0x1))
  t264 = zext<?>(v13297)
  t265 = zext<?>(v13302)
  t266 = zext<?>(v13328)
  t267 = (v13269 * v13329)
  t268 = (v13340 * v13329)
  t269 = (v13360 + zext<?>(v13354))
  t270 = (v13389 - zext<?>(v13383))
  t271 = -(v13406)
  t272 = -((v13336 + zext<?>(v13410)))
  t273 = (v13381 - v13348)
  t274 = (v13391 - (v13336 + zext<?>(v13426)))
  t275 = (v13362 + zext<?>(v13450))
  t276 = (v13416 - zext<?>(v13493))
  t277 = (v13456 + zext<?>(v13519))
  t278 = -(v13535)
  t279 = (v13537 * v12486)
  t280 = (v13535 + v13545)
  t281 = (v13551 - v13545)
  t282 = -(v13199)
  t283 = -(zext<?>(v13602))
  t284 = (v13647 | v11283)
  t285 = (v13649 | v11387)
  t286 = concat(0x7fff001fee, ((v13661 == 0) ? 0x1 : 0x0))
  t287 = concat(0x0, ((v13661 == 0) ? 0x1 : 0x0))
  t288 = zext<?>(v13786)
  t289 = zext<?>(v13817)
  t290 = (v14034 * v11810)
  t291 = (v14024 - v14042)
  t292 = (v14054 + v14046)
  t293 = (v14076 + v14068)
  t294 = (v14106 + v14042)
  t295 = (v14138 + v14130)
  t296 = (v14140 + v12287)
  t297 = zext<?>(v14232)
  t298 = zext<?>(v14243)
  t299 = (v14350 * v14348)
  t300 = (v14356 >> 0x20)
  t301 = (v14365 >> 0x3c)
  t302 = (v14358 >> (zext<64>(extract<7:0>(v14367)) & 0x3f))
  t303 = (v14374 ^ v14352)
  t304 = (v14381 * v14348)
  t305 = (v14388 ^ v14346)
  t306 = (v14399 * v14392)
  t307 = -(v14401)
  t308 = (v14417 * v14392)
  t309 = -(v14419)
  t310 = (v14435 * v14392)
  t311 = -(v14437)
  t312 = (v14453 * v14392)
  t313 = -(v14455)
  t314 = (v14471 * v14392)
  t315 = (v14477 ^ v14346)
  t316 = (v14479 ^ v14473)
  t317 = (v14493 * v14392)
  t318 = (v14499 - v14495)
  t319 = extract<63:56>(v2059)
  t320 = extract<55:48>(v2059)
  t321 = extract<47:40>(v2059)
  t322 = extract<39:32>(v2059)
  t323 = extract<31:24>(v2059)
  t324 = extract<23:16>(v2059)
  t325 = extract<15:8>(v2059)
  t326 = extract<63:56>(v2050)
  t327 = extract<55:48>(v2050)
  t328 = extract<47:40>(v2050)
  t329 = extract<39:32>(v2050)
  t330 = extract<31:24>(v2050)
  t331 = extract<23:16>(v2050)
  t332 = extract<15:8>(v2050)
  t333 = extract<63:56>(v2056)
  t334 = extract<55:48>(v2056)
  t335 = extract<47:40>(v2056)
  t336 = extract<39:32>(v2056)
  t337 = extract<31:24>(v2056)
  t338 = extract<23:16>(v2056)
  t339 = extract<15:8>(v2056)
  t340 = extract<63:56>(v2048)
  t341 = extract<55:48>(v2048)
  t342 = extract<47:40>(v2048)
  t343 = extract<39:32>(v2048)
  t344 = extract<31:24>(v2048)
  t345 = extract<23:16>(v2048)
  t346 = extract<15:8>(v2048)
  t347 = extract<63:56>(v2049)
  t348 = extract<55:48>(v2049)
  t349 = extract<47:40>(v2049)
  t350 = extract<39:32>(v2049)
  t351 = extract<31:24>(v2049)
  t352 = extract<23:16>(v2049)
  t353 = extract<15:8>(v2049)
  t354 = extract<63:56>(v2055)
  t355 = extract<55:48>(v2055)
  t356 = extract<47:40>(v2055)
  t357 = extract<39:32>(v2055)
  t358 = extract<31:24>(v2055)
  t359 = extract<23:16>(v2055)
  t360 = extract<15:8>(v2055)
  t361 = extract<63:56>(v2054)
  t362 = extract<55:48>(v2054)
  t363 = extract<47:40>(v2054)
  t364 = extract<39:32>(v2054)
  t365 = extract<31:24>(v2054)
  t366 = extract<23:16>(v2054)
  t367 = extract<15:8>(v2054)
  t368 = extract<63:56>(v2051)
  t369 = extract<55:48>(v2051)
  t370 = extract<47:40>(v2051)
  t371 = extract<39:32>(v2051)
  t372 = extract<31:24>(v2051)
  t373 = extract<23:16>(v2051)
  t374 = extract<15:8>(v2051)
  t375 = extract<63:56>(v2247)
  t376 = extract<55:48>(v2247)
  t377 = extract<47:40>(v2247)
  t378 = extract<39:32>(v2247)
  t379 = extract<31:24>(v2247)
  t380 = extract<23:16>(v2247)
  t381 = extract<15:8>(v2247)
  t382 = extract<63:56>(v2058)
  t383 = extract<55:48>(v2058)
  t384 = extract<47:40>(v2058)
  t385 = extract<39:32>(v2058)
  t386 = extract<31:24>(v2058)
  t387 = extract<23:16>(v2058)
  t388 = extract<15:8>(v2058)
  t389 = extract<63:56>(v2053)
  t390 = extract<55:48>(v2053)
  t391 = extract<47:40>(v2053)
  t392 = extract<39:32>(v2053)
  t393 = extract<31:24>(v2053)
  t394 = extract<23:16>(v2053)
  t395 = extract<15:8>(v2053)
  t396 = extract<63:56>(v2057)
  t397 = extract<55:48>(v2057)
  t398 = extract<47:40>(v2057)
  t399 = extract<39:32>(v2057)
  t400 = extract<31:24>(v2057)
  t401 = extract<23:16>(v2057)
  t402 = extract<15:8>(v2057)
  t403 = extract<63:56>(v3708)
  t404 = extract<55:48>(v3708)
  t405 = extract<47:40>(v3708)
  t406 = extract<39:32>(v3708)
  t407 = extract<31:24>(v3708)
  t408 = extract<23:16>(v3708)
  t409 = extract<15:8>(v3708)
  t410 = extract<63:56>(v3734)
  t411 = extract<55:48>(v3734)
  t412 = extract<47:40>(v3734)
  t413 = extract<39:32>(v3734)
  t414 = extract<31:24>(v3734)
  t415 = extract<23:16>(v3734)
  t416 = extract<15:8>(v3734)
  t417 = extract<63:56>(v3747)
  t418 = extract<55:48>(v3747)
  t419 = extract<47:40>(v3747)
  t420 = extract<39:32>(v3747)
  t421 = extract<31:24>(v3747)
  t422 = extract<23:16>(v3747)
  t423 = extract<15:8>(v3747)
  t424 = extract<63:56>(v3760)
  t425 = extract<55:48>(v3760)
  t426 = extract<47:40>(v3760)
  t427 = extract<39:32>(v3760)
  t428 = extract<31:24>(v3760)
  t429 = extract<23:16>(v3760)
  t430 = extract<15:8>(v3760)
  t431 = extract<63:56>(v3773)
  t432 = extract<55:48>(v3773)
  t433 = extract<47:40>(v3773)
  t434 = extract<39:32>(v3773)
  t435 = extract<31:24>(v3773)
  t436 = extract<23:16>(v3773)
  t437 = extract<15:8>(v3773)
  t438 = extract<63:56>(v3786)
  t439 = extract<55:48>(v3786)
  t440 = extract<47:40>(v3786)
  t441 = extract<39:32>(v3786)
  t442 = extract<31:24>(v3786)
  t443 = extract<23:16>(v3786)
  t444 = extract<15:8>(v3786)
  t445 = extract<63:56>(v3519)
  t446 = extract<55:48>(v3519)
  t447 = extract<47:40>(v3519)
  t448 = extract<39:32>(v3519)
  t449 = extract<31:24>(v3519)
  t450 = extract<23:16>(v3519)
  t451 = extract<15:8>(v3519)
  t452 = (extract<31:0>(v4655) - 0xf3736efd)
  t453 = (v4657 + 0xe5881527)
  t454 = (0xf3736efd + v4666)
  t455 = (v4681 + 0x1a77ead9)
  t456 = extract<31:24>(v4690)
  t457 = extract<23:16>(v4690)
  t458 = extract<15:8>(v4690)
  t459 = extract<7:0>(v4690)
  t460 = extract<15:8>(v5287)
  t461 = extract<15:0>(v5287)
  t462 = extract<63:56>(v5605)
  t463 = extract<55:48>(v5605)
  t464 = extract<47:40>(v5605)
  t465 = extract<39:32>(v5605)
  t466 = extract<31:24>(v5605)
  t467 = extract<23:16>(v5605)
  t468 = extract<15:8>(v5605)
  t469 = extract<63:56>(v7417)
  t470 = extract<55:48>(v7417)
  t471 = extract<47:40>(v7417)
  t472 = extract<39:32>(v7417)
  t473 = extract<31:24>(v7417)
  t474 = extract<23:16>(v7417)
  t475 = extract<15:8>(v7417)
  t476 = extract<63:56>(v7833)
  t477 = extract<55:48>(v7833)
  t478 = extract<47:40>(v7833)
  t479 = extract<39:32>(v7833)
  t480 = extract<31:24>(v7833)
  t481 = extract<23:16>(v7833)
  t482 = extract<15:8>(v7833)
  t483 = extract<63:56>(v7945)
  t484 = extract<55:48>(v7945)
  t485 = extract<47:40>(v7945)
  t486 = extract<39:32>(v7945)
  t487 = extract<31:24>(v7945)
  t488 = extract<23:16>(v7945)
  t489 = extract<15:8>(v7945)
  t490 = extract<63:56>(v8670)
  t491 = extract<55:48>(v8670)
  t492 = extract<47:40>(v8670)
  t493 = extract<39:32>(v8670)
  t494 = extract<31:24>(v8670)
  t495 = extract<23:16>(v8670)
  t496 = extract<15:8>(v8670)
  t497 = extract<63:56>(v8697)
  t498 = extract<55:48>(v8697)
  t499 = extract<47:40>(v8697)
  t500 = extract<39:32>(v8697)
  t501 = extract<31:24>(v8697)
  t502 = extract<23:16>(v8697)
  t503 = extract<15:8>(v8697)
  t504 = extract<63:56>(v8774)
  t505 = extract<55:48>(v8774)
  t506 = extract<47:40>(v8774)
  t507 = extract<39:32>(v8774)
  t508 = extract<31:24>(v8774)
  t509 = extract<23:16>(v8774)
  t510 = extract<15:8>(v8774)
  t511 = extract<63:56>(v9316)
  t512 = extract<55:48>(v9316)
  t513 = extract<47:40>(v9316)
  t514 = extract<39:32>(v9316)
  t515 = extract<31:24>(v9316)
  t516 = extract<23:16>(v9316)
  t517 = extract<15:8>(v9316)
  t518 = extract<63:56>(v9329)
  t519 = extract<55:48>(v9329)
  t520 = extract<47:40>(v9329)
  t521 = extract<39:32>(v9329)
  t522 = extract<31:24>(v9329)
  t523 = extract<23:16>(v9329)
  t524 = extract<15:8>(v9329)
  t525 = extract<63:56>(v9342)
  t526 = extract<55:48>(v9342)
  t527 = extract<47:40>(v9342)
  t528 = extract<39:32>(v9342)
  t529 = extract<31:24>(v9342)
  t530 = extract<23:16>(v9342)
  t531 = extract<15:8>(v9342)
  t532 = extract<63:56>(v9372)
  t533 = extract<55:48>(v9372)
  t534 = extract<47:40>(v9372)
  t535 = extract<39:32>(v9372)
  t536 = extract<31:24>(v9372)
  t537 = extract<23:16>(v9372)
  t538 = extract<15:8>(v9372)
  t539 = extract<63:56>(v9355)
  t540 = extract<55:48>(v9355)
  t541 = extract<47:40>(v9355)
  t542 = extract<39:32>(v9355)
  t543 = extract<31:24>(v9355)
  t544 = extract<23:16>(v9355)
  t545 = extract<15:8>(v9355)
  t546 = extract<63:56>(v9578)
  t547 = extract<55:48>(v9578)
  t548 = extract<47:40>(v9578)
  t549 = extract<39:32>(v9578)
  t550 = extract<31:24>(v9578)
  t551 = extract<23:16>(v9578)
  t552 = extract<15:8>(v9578)
  t553 = extract<63:56>(v10010)
  t554 = extract<55:48>(v10010)
  t555 = extract<47:40>(v10010)
  t556 = extract<39:32>(v10010)
  t557 = extract<31:24>(v10010)
  t558 = extract<23:16>(v10010)
  t559 = extract<15:8>(v10010)
  t560 = extract<31:0>((0x10 + v9506))
  t561 = (v10029 & 0x1fffffff)
  t562 = (v10034 - 0x10)
  t563 = (extract<31:0>(v10046) + extract<31:0>(v10068))
  t564 = (v10070 & 0x1fffffff)
  t565 = ((((v10062 == 1) ? 0x1 : 0x0) & ((v10109 == 1) ? 0x1 : 0x0)) + extract<7:0>(v10097))
  t566 = zext<?>(v10137)
  t567 = extract<63:56>(v10148)
  t568 = extract<55:48>(v10148)
  t569 = extract<47:40>(v10148)
  t570 = extract<39:32>(v10148)
  t571 = extract<31:24>(v10148)
  t572 = extract<23:16>(v10148)
  t573 = extract<15:8>(v10148)
  t574 = extract<31:0>(v10176)
  t575 = (v10240 & 0x3ffffff)
  t576 = (v10029 & 0x3ffffff)
  t577 = extract<31:0>(v10263)
  t578 = (v10270 & 0x3ffffff)
  t579 = (v10251 - v10243)
  t580 = (extract<31:0>(v10263) + zext<?>(v10283))
  t581 = (0x3ffffff & v10289)
  t582 = (v10298 - v10273)
  t583 = (extract<15:0>(v10322) + zext<?>(v10331))
  t584 = zext<?>(v10354)
  t585 = extract<63:56>(v10365)
  t586 = extract<55:48>(v10365)
  t587 = extract<47:40>(v10365)
  t588 = extract<39:32>(v10365)
  t589 = extract<31:24>(v10365)
  t590 = extract<23:16>(v10365)
  t591 = extract<15:8>(v10365)
  t592 = extract<63:56>(v10553)
  t593 = extract<55:48>(v10553)
  t594 = extract<47:40>(v10553)
  t595 = extract<39:32>(v10553)
  t596 = extract<31:24>(v10553)
  t597 = extract<23:16>(v10553)
  t598 = extract<15:8>(v10553)
  t599 = extract<31:0>(v11115)
  t600 = extract<31:0>(v11190)
  t601 = extract<63:56>(v11283)
  t602 = extract<55:48>(v11283)
  t603 = extract<47:40>(v11283)
  t604 = extract<39:32>(v11283)
  t605 = extract<31:24>(v11283)
  t606 = extract<23:16>(v11283)
  t607 = extract<15:8>(v11283)
  t608 = extract<31:0>(v11333)
  t609 = zext<?>(v10454)
  t610 = zext<?>(v10446)
  t611 = extract<63:56>(v11387)
  t612 = extract<55:48>(v11387)
  t613 = extract<47:40>(v11387)
  t614 = extract<39:32>(v11387)
  t615 = extract<31:24>(v11387)
  t616 = extract<23:16>(v11387)
  t617 = extract<15:8>(v11387)
  t618 = concat(v10454, v10446)
  t619 = ((v11392 == 1) ? 0x1 : 0x0)
  t620 = extract<31:0>(v11431)
  t621 = extract<63:56>(v10454)
  t622 = extract<55:48>(v10454)
  t623 = extract<47:40>(v10454)
  t624 = extract<39:32>(v10454)
  t625 = extract<31:24>(v10454)
  t626 = extract<23:16>(v10454)
  t627 = extract<15:8>(v10454)
  t628 = extract<7:0>(v10454)
  t629 = extract<63:56>(v10446)
  t630 = extract<55:48>(v10446)
  t631 = extract<47:40>(v10446)
  t632 = extract<39:32>(v10446)
  t633 = extract<31:24>(v10446)
  t634 = extract<23:16>(v10446)
  t635 = extract<15:8>(v10446)
  t636 = extract<31:0>(v11303)
  t637 = extract<63:56>(v11526)
  t638 = extract<55:48>(v11526)
  t639 = extract<47:40>(v11526)
  t640 = extract<39:32>(v11526)
  t641 = extract<31:24>(v11526)
  t642 = extract<23:16>(v11526)
  t643 = extract<15:8>(v11526)
  t644 = extract<31:0>(v11544)
  t645 = extract<31:0>(v11568)
  t646 = ((((v11288 == 1) ? 0x1 : 0x0) & ((v11392 == 1) ? 0x1 : 0x0)) & 0x1)
  t647 = zext<?>(v11805)
  t648 = (v11806 & extract<31:0>(v11544))
  t649 = extract<63:56>(v11810)
  t650 = extract<55:48>(v11810)
  t651 = extract<47:40>(v11810)
  t652 = extract<39:32>(v11810)
  t653 = extract<31:24>(v11809)
  t654 = extract<23:16>(v11809)
  t655 = extract<15:8>(v11809)
  t656 = extract<63:56>(v12287)
  t657 = extract<55:48>(v12287)
  t658 = extract<47:40>(v12287)
  t659 = extract<39:32>(v12287)
  t660 = extract<31:24>(v12287)
  t661 = extract<23:16>(v12287)
  t662 = extract<15:8>(v12287)
  t663 = extract<63:56>(v12340)
  t664 = extract<55:48>(v12340)
  t665 = extract<47:40>(v12340)
  t666 = extract<39:32>(v12340)
  t667 = extract<31:24>(v12340)
  t668 = extract<23:16>(v12340)
  t669 = extract<15:8>(v12340)
  t670 = extract<63:56>(v12486)
  t671 = extract<55:48>(v12486)
  t672 = extract<47:40>(v12486)
  t673 = extract<39:32>(v12486)
  t674 = extract<31:24>(v12486)
  t675 = extract<23:16>(v12486)
  t676 = extract<15:8>(v12486)
  t677 = extract<63:56>(v12552)
  t678 = extract<55:48>(v12552)
  t679 = extract<47:40>(v12552)
  t680 = extract<39:32>(v12552)
  t681 = extract<31:24>(v12552)
  t682 = extract<23:16>(v12552)
  t683 = extract<15:8>(v12552)
  t684 = (extract<31:0>(v12399) >> 0x12)
  t685 = extract<63:56>(v12572)
  t686 = extract<55:48>(v12572)
  t687 = extract<47:40>(v12572)
  t688 = extract<39:32>(v12572)
  t689 = extract<31:24>(v12571)
  t690 = extract<23:16>(v12571)
  t691 = extract<15:8>(v12571)
  t692 = (v12571 * 0x99a47979)
  t693 = (v12600 & 0xdee3fc12)
  t694 = extract<63:56>(v12839)
  t695 = extract<55:48>(v12839)
  t696 = extract<47:40>(v12839)
  t697 = extract<39:32>(v12839)
  t698 = extract<31:24>(v12839)
  t699 = extract<23:16>(v12839)
  t700 = extract<15:8>(v12839)
  t701 = extract<63:56>(v13039)
  t702 = extract<55:48>(v13039)
  t703 = extract<47:40>(v13039)
  t704 = extract<39:32>(v13039)
  t705 = extract<31:24>(v13039)
  t706 = extract<23:16>(v13039)
  t707 = extract<15:8>(v13039)
  t708 = ((((v11531 == 1) ? 0x1 : 0x0) & ((v11392 == 1) ? 0x1 : 0x0)) & 0x1)
  t709 = zext<?>(v13296)
  t710 = (extract<31:0>(v13300) & v13297)
  t711 = (v13302 | 0x1)
  t712 = extract<63:56>(v13665)
  t713 = extract<55:48>(v13665)
  t714 = extract<47:40>(v13665)
  t715 = extract<39:32>(v13665)
  t716 = extract<31:24>(v13665)
  t717 = extract<23:16>(v13665)
  t718 = extract<15:8>(v13665)
  t719 = extract<63:56>(v13678)
  t720 = extract<55:48>(v13678)
  t721 = extract<47:40>(v13678)
  t722 = extract<39:32>(v13678)
  t723 = extract<31:24>(v13678)
  t724 = extract<23:16>(v13678)
  t725 = extract<15:8>(v13678)
  t726 = extract<63:56>(v13691)
  t727 = extract<55:48>(v13691)
  t728 = extract<47:40>(v13691)
  t729 = extract<39:32>(v13691)
  t730 = extract<31:24>(v13691)
  t731 = extract<23:16>(v13691)
  t732 = extract<15:8>(v13691)
  t733 = extract<63:56>(v13187)
  t734 = extract<55:48>(v13187)
  t735 = extract<47:40>(v13187)
  t736 = extract<39:32>(v13187)
  t737 = extract<31:24>(v13187)
  t738 = extract<23:16>(v13187)
  t739 = extract<15:8>(v13187)
  t740 = extract<63:56>(v13715)
  t741 = extract<55:48>(v13715)
  t742 = extract<47:40>(v13715)
  t743 = extract<39:32>(v13715)
  t744 = extract<31:24>(v13715)
  t745 = extract<23:16>(v13715)
  t746 = extract<15:8>(v13715)
  t747 = extract<63:56>(v13245)
  t748 = extract<55:48>(v13245)
  t749 = extract<47:40>(v13245)
  t750 = extract<39:32>(v13245)
  t751 = extract<31:24>(v13245)
  t752 = extract<23:16>(v13245)
  t753 = extract<15:8>(v13245)
  t754 = extract<63:56>(v13525)
  t755 = extract<55:48>(v13525)
  t756 = extract<47:40>(v13525)
  t757 = extract<39:32>(v13525)
  t758 = extract<31:24>(v13525)
  t759 = extract<23:16>(v13525)
  t760 = extract<15:8>(v13525)
  t761 = extract<63:56>(v13517)
  t762 = extract<55:48>(v13517)
  t763 = extract<47:40>(v13517)
  t764 = extract<39:32>(v13517)
  t765 = extract<31:24>(v13517)
  t766 = extract<23:16>(v13517)
  t767 = extract<15:8>(v13517)
  t768 = extract<63:56>(v13596)
  t769 = extract<55:48>(v13596)
  t770 = extract<47:40>(v13596)
  t771 = extract<39:32>(v13596)
  t772 = extract<31:24>(v13596)
  t773 = extract<23:16>(v13596)
  t774 = extract<15:8>(v13596)
  t775 = ((v13661 == 0) ? 0x1 : 0x0)
  t776 = zext<?>(v13785)
  t777 = extract<63:56>(v13823)
  t778 = extract<55:48>(v13823)
  t779 = extract<47:40>(v13823)
  t780 = extract<39:32>(v13823)
  t781 = extract<31:24>(v13823)
  t782 = extract<23:16>(v13823)
  t783 = extract<15:8>(v13823)
  t784 = extract<63:56>(v13815)
  t785 = extract<55:48>(v13815)
  t786 = extract<47:40>(v13815)
  t787 = extract<39:32>(v13815)
  t788 = extract<31:24>(v13815)
  t789 = extract<23:16>(v13815)
  t790 = extract<15:8>(v13815)
  t791 = concat(v13740, v13741, v13742, v13743, v13744, v13745, v13746, v13747, v13751, v13752, v13753, v13754, v13755, v13756, v13757, v13758)
  t792 = concat(v13832, v13833, v13834, v13835, v13836, v13837, v13838, v13839, v13843, v13844, v13845, v13846, v13847, v13848, v13849, v13850)
  t793 = extract<63:56>(v14206)
  t794 = extract<55:48>(v14206)
  t795 = extract<47:40>(v14206)
  t796 = extract<39:32>(v14206)
  t797 = extract<31:24>(v14206)
  t798 = extract<23:16>(v14206)
  t799 = extract<15:8>(v14206)
  t800 = extract<63:56>(v14210)
  t801 = extract<55:48>(v14210)
  t802 = extract<47:40>(v14210)
  t803 = extract<39:32>(v14210)
  t804 = extract<31:24>(v14210)
  t805 = extract<23:16>(v14210)
  t806 = extract<15:8>(v14210)
  t807 = extract<63:56>(v14226)
  t808 = extract<55:48>(v14226)
  t809 = extract<47:40>(v14226)
  t810 = extract<39:32>(v14226)
  t811 = extract<31:24>(v14226)
  t812 = extract<23:16>(v14226)
  t813 = extract<15:8>(v14226)
  t814 = extract<63:56>(v14184)
  t815 = extract<55:48>(v14184)
  t816 = extract<47:40>(v14184)
  t817 = extract<39:32>(v14184)
  t818 = extract<31:24>(v14184)
  t819 = extract<23:16>(v14184)
  t820 = extract<15:8>(v14184)
  t821 = extract<63:56>(v14218)
  t822 = extract<55:48>(v14218)
  t823 = extract<47:40>(v14218)
  t824 = extract<39:32>(v14218)
  t825 = extract<31:24>(v14218)
  t826 = extract<23:16>(v14218)
  t827 = extract<15:8>(v14218)
  t828 = extract<7:0>(v14495)
  t829 = (0x2 * extract<7:0>(v14495))
  t830 = (0x3 * extract<7:0>(v14495))
  t831 = (0x4 * extract<7:0>(v14495))
  t832 = (0x5 * extract<7:0>(v14495))
  t833 = (0x6 * extract<7:0>(v14495))
  t834 = (0x7 * extract<7:0>(v14495))
  t835 = (0x8 * extract<7:0>(v14495))
  t836 = (0x9 * extract<7:0>(v14495))
  t837 = (0xa * extract<7:0>(v14495))
  t838 = (0xb * extract<7:0>(v14495))
  t839 = (0xc * extract<7:0>(v14495))
  t840 = (0xd * extract<7:0>(v14495))
  t841 = (0xe * extract<7:0>(v14495))
  t842 = (0xf * extract<7:0>(v14495))
  t843 = (0x10 * extract<7:0>(v14495))
  t844 = (0x11 * extract<7:0>(v14495))
  t845 = (0x12 * extract<7:0>(v14495))
  t846 = (0x13 * extract<7:0>(v14495))
  t847 = (0x14 * extract<7:0>(v14495))
  t848 = (0x15 * extract<7:0>(v14495))
  t849 = (0x16 * extract<7:0>(v14495))
  t850 = (0x17 * extract<7:0>(v14495))
  t851 = (0x18 * extract<7:0>(v14495))
  t852 = (0x19 * extract<7:0>(v14495))
  t853 = (0x1a * extract<7:0>(v14495))
  t854 = (0x1b * extract<7:0>(v14495))
  t855 = (0x1c * extract<7:0>(v14495))
  t856 = (0x1d * extract<7:0>(v14495))
  t857 = (0x1e * extract<7:0>(v14495))
  t858 = (0x1f * extract<7:0>(v14495))
  t859 = (0x20 * extract<7:0>(v14495))
  t860 = (0x21 * extract<7:0>(v14495))
  t861 = (0x22 * extract<7:0>(v14495))
  t862 = (0x23 * extract<7:0>(v14495))
  t863 = (0x24 * extract<7:0>(v14495))
  t864 = (0x25 * extract<7:0>(v14495))
  t865 = (0x26 * extract<7:0>(v14495))
  t866 = (0x27 * extract<7:0>(v14495))
  t867 = (0x28 * extract<7:0>(v14495))
  t868 = (0x29 * extract<7:0>(v14495))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180b1b171: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180d8a1ed: mov rbp, rsp
    rbp = v2770;

    // 0x180d8a1f7: mov r11, qword ptr [r12 + 0x170]
    r11 = v2411;

    // 0x180d8a1ff: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x180d8a20e: sub r14, r11
    r14 = v2796;

    // 0x180d8a238: imul rax, r14
    rax = v2798;

    // 0x180d8a23c: mov rsi, rax
    rsi = v2850;

    // 0x180d8a280: mov rax, r11
    rax = v2792;

    // 0x180d8a297: mov r8, rdx
    r8 = v2972;

    // 0x180d8a29e: or r10, r8
    r10 = v2928;

    // 0x180d8a2a1: mov rax, r11
    rax = v2792;

    // 0x180d8a2d0: or r10, r8
    r10 = v3050;

    // 0x180d8a2dd: mov r15, r11
    r15 = v2792;

    // 0x180d8a2e0: xor r15, r8
    r15 = v3064;

    // 0x180d8a2e7: mov rdx, r15
    rdx = v3075;

    // 0x180d8a2f6: mov rbx, r15
    rbx = v3075;

    // 0x180d8a317: mov r13, r11
    r13 = v2792;

    // 0x180d8a31a: xor r13, r12
    r13 = v3141;

    // 0x180d8a321: mov rdx, r13
    rdx = v3152;

    // 0x180d8a328: mov r15, r13
    r15 = v3152;

    // 0x180d8a332: shr r15, cl
    r15 = v3169;

    // 0x180d8a34d: mov r12, r11
    r12 = v2792;

    // 0x180d8a350: xor r12, r8
    r12 = v3207;

    // 0x180d8a357: mov rdx, r12
    rdx = v3218;

    // 0x180d8a35e: mov r13, r12
    r13 = v3218;

    // 0x180d8a393: lea r8, [rsi + r11]
    r8 = v2854;

    // 0x180d8a397: mov r15, r10
    r15 = v3057;

    // 0x180d8a3b1: mov rax, r11
    rax = v2792;

    // 0x180d8a3b4: xor rax, r13
    rax = v3319;

    // 0x180d8a3bb: mov rsi, rax
    rsi = v3330;

    // 0x180d8a3c2: mov rdx, rax
    rdx = v3330;

    // 0x180d8a403: add rax, r15
    rax = v3295;

    // 0x180d8a406: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2909;

    // 0x180d8a40a: imul rax, rdx
    rax = v3427;

    // 0x180d8a41d: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v2794;

    // 0x180d8a436: imul r14, rsi
    r14 = v3489;

    // 0x180d8a43a: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v2673;

    // 0x180d8a441: mov r12, qword ptr [rdi + 0x178]
    r12 = v2057;

    // 0x180d8a448: mov r10, r11
    r10 = v2792;

    // 0x180d8a44b: sub r12, r11
    r12 = v3503;

    // 0x180d8a44e: imul r12, rdx
    r12 = v3507;

    // 0x180d8a452: add r12, r11
    r12 = v3515;

    // 0x180d8a4a6: or r9, rax
    r9 = v3573;

    // 0x180d8a4ab: mov rax, r10
    rax = v3505;

    // 0x180d8a4bc: mov rsi, qword ptr [rdi]
    rsi = v2710;

    // 0x180d8a4c6: mov rsi, qword ptr [rdi + 8]
    rsi = v2059;

    // 0x180d8a4d1: mov r11, qword ptr [rdi + 0x50]
    r11 = v2234;

    // 0x180d8a4dc: mov rsi, qword ptr [rdi + 0x78]
    rsi = v2048;

    // 0x180d8a4e7: mov rsi, qword ptr [rdi + 0x80]
    rsi = v2049;

    // 0x180d8a4f5: mov rcx, qword ptr [rdi + 0xa0]
    rcx = v2055;

    // 0x180d8a500: mov rcx, qword ptr [rdi + 0xb8]
    rcx = v2054;

    // 0x180d8a50b: mov r13, qword ptr [rdi + 0x120]
    r13 = v2058;

    // 0x180d8a569: or r9, rax
    r9 = v3873;

    // 0x180d8a579: add r8, rcx
    r8 = t1;

    // 0x180d8a57c: sub r8, r9
    r8 = t2;

    // 0x180d8a589: add rax, r8
    rax = t3;

    // 0x180d8a58c: imul rax, qword ptr [rbp - 0x40]
    rax = v3914;

    // 0x180d8a591: add rax, r9
    rax = t4;

    // 0x180d8a59b: mov rdx, r10
    rdx = v3505;

    // 0x180d8a59e: sub r8, r10
    r8 = v3934;

    // 0x180d8a5a1: mov r10, qword ptr [rbp - 0x28]
    r10 = v3395;

    // 0x180d8a5a9: mov r9, rdx
    r9 = v3936;

    // 0x180d8a5ac: sub r9, rax
    r9 = t5;

    // 0x180d8a5af: add r9, r8
    r9 = v3954;

    // 0x180d8a5b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2909;

    // 0x180d8a5b6: imul r9, rsi
    r9 = v3962;

    // 0x180d8a5c1: sub r8, rax
    r8 = t6;

    // 0x180d8a5c4: add rax, r9
    rax = t7;

    // 0x180d8a5c7: sub r8, r9
    r8 = t8;

    // 0x180d8a5d7: mov rcx, rbx
    rcx = v3458;

    // 0x180d8a5da: sub r11, rdx
    r11 = v3721;

    // 0x180d8a5f1: mov r13, qword ptr [rbp - 0x68]
    r13 = v3468;

    // 0x180d8a5f5: imul r8, r13
    r8 = v3994;

    // 0x180d8a5f9: imul r11, rsi
    r11 = v4042;

    // 0x180d8a5fd: add r11, rdx
    r11 = v4056;

    // 0x180d8a61d: mov rdi, qword ptr [rbp - 0x38]
    rdi = v2937;

    // 0x180d8a625: mov r14, r11
    r14 = v4111;

    // 0x180d8a62c: or r8, r14
    r8 = v4085;

    // 0x180d8a640: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2992;

    // 0x180d8a658: or r8, r14
    r8 = v4171;

    // 0x180d8a662: mov r9, r12
    r9 = v4185;

    // 0x180d8a676: add r8, r9
    r8 = v4178;

    // 0x180d8a679: sub r11, r9
    r11 = v4203;

    // 0x180d8a683: mov r15, r13
    r15 = v4050;

    // 0x180d8a68a: imul r11, r9
    r11 = v4219;

    // 0x180d8a68e: mov r13, r9
    r13 = v4238;

    // 0x180d8a6c0: mov r14, r11
    r14 = v4306;

    // 0x180d8a6c7: or r8, r14
    r8 = v4282;

    // 0x180d8a6e5: or r8, r14
    r8 = v4362;

    // 0x180d8a6e8: mov r9, r12
    r9 = v4185;

    // 0x180d8a6f2: mov r12, r10
    r12 = v3946;

    // 0x180d8a6fc: mov r11, r10
    r11 = v4392;

    // 0x180d8a702: add r8, r9
    r8 = v4369;

    // 0x180d8a705: sub r11, r9
    r11 = v4396;

    // 0x180d8a708: imul r11, r13
    r11 = v4412;

    // 0x180d8a721: mov r13, rdx
    r13 = v3936;

    // 0x180d8a746: mov r14, r11
    r14 = v4489;

    // 0x180d8a74d: or r9, r14
    r9 = v4465;

    // 0x180d8a76b: or r9, r14
    r9 = v4545;

    // 0x180d8a778: mov rbx, r10
    rbx = v4392;

    // 0x180d8a782: add r8, r9
    r8 = v4571;

    // 0x180d8a78f: mov rsi, rcx
    rsi = v4011;

    // 0x180d8a795: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3773;

    // 0x180d8a799: mov r11, rcx
    r11 = v4602;

    // 0x180d8a79c: sub r11, r10
    r11 = t9;

    // 0x180d8a79f: add r11, r9
    r11 = t10;

    // 0x180d8a7a2: mov r12, qword ptr [rbp - 0x10]
    r12 = v2909;

    // 0x180d8a7a6: imul r8, r12
    r8 = v4583;

    // 0x180d8a7aa: sub r11, r8
    r11 = t11;

    // 0x180d8a7b7: add r9, r11
    r9 = t12;

    // 0x180d8a7c4: mov r14, qword ptr [rbp - 0x18]
    r14 = v3760;

    // 0x180d8a7c8: sub r14d, r11d
    r14 = t13;

    // 0x180d8a7cb: add r14d, 0xe5881527
    r14 = t14;

    // 0x180d8a7d2: mov rdx, r15
    rdx = v4236;

    // 0x180d8a7d5: imul r14d, edx
    r14 = t14;

    // 0x180d8a7d9: add r11d, r14d
    r11 = t15;

    // 0x180d8a7dc: add r11d, 0x1a77ead9
    r11 = t16;

    // 0x180d8a7e6: imul r9, r15
    r9 = v4638;

    // 0x180d8a804: mov r15, qword ptr [rbp - 0x70]
    r15 = v3580;

    // 0x180d8a816: or r9, r8
    r9 = v4724;

    // 0x180d8a820: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3661;

    // 0x180d8a841: or r9, r8
    r9 = v4807;

    // 0x180d8a851: add r11, rcx
    r11 = t17;

    // 0x180d8a854: sub r11, r9
    r11 = t18;

    // 0x180d8a861: add r8, r11
    r8 = t19;

    // 0x180d8a864: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2837;

    // 0x180d8a868: imul r8, rdi
    r8 = v4848;

    // 0x180d8a86c: add r8, r9
    r8 = t20;

    // 0x180d8a882: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2937;

    // 0x180d8a88a: mov r14, r11
    r14 = v4898;

    // 0x180d8a891: or r10, r14
    r10 = v4872;

    // 0x180d8a8ba: or r10, r14
    r10 = v4956;

    // 0x180d8a8bd: mov r11, r10
    r11 = v4963;

    // 0x180d8a8d6: sub r11, r8
    r11 = t21;

    // 0x180d8a8d9: add r11, r9
    r11 = v4997;

    // 0x180d8a8dc: mov rdx, r12
    rdx = v4622;

    // 0x180d8a8df: imul r11, r12
    r11 = v5005;

    // 0x180d8a8e3: mov r9, rbx
    r9 = v4569;

    // 0x180d8a8e6: sub r9, r8
    r9 = t22;

    // 0x180d8a8e9: add r8, r11
    r8 = t23;

    // 0x180d8a8ec: sub r9, r11
    r9 = t24;

    // 0x180d8a91e: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3936;

    // 0x180d8a925: sub r11, rcx
    r11 = v5075;

    // 0x180d8a928: imul r11, rdi
    r11 = v5096;

    // 0x180d8a94d: add r11, rcx
    r11 = v5104;

    // 0x180d8a950: mov r14, rcx
    r14 = v5094;

    // 0x180d8a953: imul r12, rdx
    r12 = v5135;

    // 0x180d8a95a: mov r10, qword ptr [rbp - 0x68]
    r10 = v3468;

    // 0x180d8a95e: imul r9, r10
    r9 = v5037;

    // 0x180d8a970: mov rdx, r15
    rdx = v4741;

    // 0x180d8a97c: or rax, rdx
    rax = v5184;

    // 0x180d8a982: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3661;

    // 0x180d8a99e: or rax, rcx
    rax = v5250;

    // 0x180d8a9a1: mov rcx, rbx
    rcx = v4569;

    // 0x180d8a9a7: imul rcx, rdi
    rcx = v5275;

    // 0x180d8a9ab: mov r11, qword ptr [rbp - 0x18]
    r11 = v3760;

    // 0x180d8a9be: mov r12, rsi
    r12 = v4593;

    // 0x180d8a9ed: imul rcx, rdi
    rcx = v5324;

    // 0x180d8a9fc: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2937;

    // 0x180d8aa03: mov r9, rdx
    r9 = v5366;

    // 0x180d8aa0a: or r15, r9
    r15 = v5336;

    // 0x180d8aa32: or r15, r9
    r15 = v5423;

    // 0x180d8aa44: add rax, qword ptr [rbp - 0x48]
    rax = t25;

    // 0x180d8aa48: add rax, rcx
    rax = t26;

    // 0x180d8aa55: sub rcx, rax
    rcx = t27;

    // 0x180d8aa58: add r15, rcx
    r15 = t28;

    // 0x180d8aa5b: add r15, rdx
    r15 = v5484;

    // 0x180d8aa5e: mov r9, qword ptr [rbp - 0x10]
    r9 = v2909;

    // 0x180d8aa62: imul r15, r9
    r15 = v5492;

    // 0x180d8aa66: add rcx, rbx
    rcx = t29;

    // 0x180d8aa69: sub rcx, r15
    rcx = t30;

    // 0x180d8aa6c: add r15, rax
    r15 = t31;

    // 0x180d8aa6f: imul rcx, r10
    rcx = v5514;

    // 0x180d8aa73: add r15, rcx
    r15 = t32;

    // 0x180d8aa87: mov r13, r14
    r13 = v5151;

    // 0x180d8aa8a: mov rdx, r11
    rdx = v5287;

    // 0x180d8aa8d: sub rdx, r14
    rdx = v5561;

    // 0x180d8aa90: imul rdx, rdi
    rdx = v5563;

    // 0x180d8aa94: sub rax, rdx
    rax = t33;

    // 0x180d8aaa1: add rcx, rax
    rcx = t34;

    // 0x180d8aaa4: add rdx, r14
    rdx = v5571;

    // 0x180d8aaa7: imul rcx, r9
    rcx = v5585;

    // 0x180d8aaab: add rcx, rdx
    rcx = t35;

    // 0x180d8aab2: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3536;

    // 0x180d8aac9: imul rax, qword ptr [rbp - 0x80]
    rax = v5636;

    // 0x180d8aadf: mov r9, r14
    r9 = v5151;

    // 0x180d8aae2: xor r9, rax
    r9 = v5667;

    // 0x180d8aae9: mov rsi, r9
    rsi = v5678;

    // 0x180d8aaf9: mov r8, r9
    r8 = v5678;

    // 0x180d8ab17: mov r9, r14
    r9 = v5151;

    // 0x180d8ab1a: xor r9, rax
    r9 = v5739;

    // 0x180d8ab21: mov rsi, r9
    rsi = v5750;

    // 0x180d8ab28: mov r10, r9
    r10 = v5750;

    // 0x180d8ab38: mov rbx, r10
    rbx = v5783;

    // 0x180d8ab45: mov r11, r14
    r11 = v5151;

    // 0x180d8ab48: xor r11, r10
    r11 = v5792;

    // 0x180d8ab4f: mov rsi, r11
    rsi = v5803;

    // 0x180d8ab56: mov r9, r11
    r9 = v5803;

    // 0x180d8ab7b: mov r10, r14
    r10 = v5151;

    // 0x180d8ab7e: xor r10, rax
    r10 = v5858;

    // 0x180d8ab85: mov rsi, r10
    rsi = v5869;

    // 0x180d8ab8c: mov r11, r10
    r11 = v5869;

    // 0x180d8abe3: mov r10, r14
    r10 = v5151;

    // 0x180d8abe6: xor r10, r9
    r10 = v5982;

    // 0x180d8abed: mov rsi, r10
    rsi = v5993;

    // 0x180d8abf4: mov r11, r10
    r11 = v5993;

    // 0x180d8ac1d: mov r11, rdx
    r11 = v6061;

    // 0x180d8ac2a: mov r9, r14
    r9 = v5151;

    // 0x180d8ac2d: xor r9, r8
    r9 = v6065;

    // 0x180d8ac34: mov rsi, r9
    rsi = v6076;

    // 0x180d8ac44: mov r10, r9
    r10 = v6076;

    // 0x180d8ac54: mov r14, r11
    r14 = v6126;

    // 0x180d8ac6c: mov r9, r13
    r9 = v5559;

    // 0x180d8ac6f: xor r9, r8
    r9 = v6157;

    // 0x180d8ac76: mov rsi, r9
    rsi = v6168;

    // 0x180d8ac7d: mov r11, r9
    r11 = v6168;

    // 0x180d8acab: mov r11, r13
    r11 = v5559;

    // 0x180d8acae: xor r11, r8
    r11 = v6228;

    // 0x180d8acb5: mov rsi, r11
    rsi = v6239;

    // 0x180d8acbc: mov rbx, r11
    rbx = v6239;

    // 0x180d8acc6: shr rbx, cl
    rbx = v6256;

    // 0x180d8acf7: sub r8, rax
    r8 = v6323;

    // 0x180d8acfa: imul r8, rsi
    r8 = v6325;

    // 0x180d8ad0e: mov r11, r13
    r11 = v5559;

    // 0x180d8ad11: xor r11, r9
    r11 = v6346;

    // 0x180d8ad18: mov rsi, r11
    rsi = v6357;

    // 0x180d8ad1f: mov r14, r11
    r14 = v6357;

    // 0x180d8ad29: shr r14, cl
    r14 = v6374;

    // 0x180d8ad33: mov rsi, rdi
    rsi = v4856;

    // 0x180d8ad58: mov r11, rdi
    r11 = v6433;

    // 0x180d8ad69: mov rbx, r13
    rbx = v5559;

    // 0x180d8ad6c: xor rbx, r9
    rbx = v6453;

    // 0x180d8ad73: mov rsi, rbx
    rsi = v6464;

    // 0x180d8ad7a: mov rdi, rbx
    rdi = v6464;

    // 0x180d8ad98: add r8, rax
    r8 = v6333;

    // 0x180d8ad9b: mov rax, rdi
    rax = v6508;

    // 0x180d8adb2: mov rax, rcx
    rax = v6554;

    // 0x180d8adbf: mov r10, r13
    r10 = v5559;

    // 0x180d8adc2: xor r10, r9
    r10 = v6560;

    // 0x180d8adc9: mov rdx, r10
    rdx = v6571;

    // 0x180d8add0: mov rsi, r10
    rsi = v6571;

    // 0x180d8ade1: add rax, r8
    rax = v6526;

    // 0x180d8ade4: mov r11, rax
    r11 = v6606;

    // 0x180d8adf1: mov r14, r13
    r14 = v5559;

    // 0x180d8adf4: xor r14, r8
    r14 = v6616;

    // 0x180d8adfb: mov rdx, r14
    rdx = v6627;

    // 0x180d8ae02: mov rax, r14
    rax = v6627;

    // 0x180d8ae2a: mov r9, r13
    r9 = v5559;

    // 0x180d8ae2d: xor r9, r8
    r9 = v6689;

    // 0x180d8ae34: mov rdx, r9
    rdx = v6700;

    // 0x180d8ae3b: mov r10, r9
    r10 = v6700;

    // 0x180d8ae6c: mov r8, qword ptr [rbp - 0x10]
    r8 = v2909;

    // 0x180d8ae8a: imul r9, rdx
    r9 = v6782;

    // 0x180d8aea6: mov r10, r13
    r10 = v5559;

    // 0x180d8aea9: xor r10, r8
    r10 = v6834;

    // 0x180d8aeb0: mov rdx, r10
    rdx = v6845;

    // 0x180d8aeb7: mov r14, r10
    r14 = v6845;

    // 0x180d8aefb: mov r8, r13
    r8 = v5559;

    // 0x180d8aefe: xor r8, rsi
    r8 = v6940;

    // 0x180d8af05: mov rdx, r8
    rdx = v6951;

    // 0x180d8af0c: mov r10, r8
    r10 = v6951;

    // 0x180d8af26: mov rbx, r11
    rbx = v6614;

    // 0x180d8af30: mov r11, r9
    r11 = v6803;

    // 0x180d8af54: mov rsi, r13
    rsi = v5559;

    // 0x180d8af57: mov r8, r13
    r8 = v5559;

    // 0x180d8af5a: xor r8, r9
    r8 = v7054;

    // 0x180d8af61: mov rdx, r8
    rdx = v7067;

    // 0x180d8af68: mov rdi, r12
    rdi = v5296;

    // 0x180d8af71: mov r12, r8
    r12 = v7067;

    // 0x180d8af8b: xor r13, r8
    r13 = v7126;

    // 0x180d8af92: mov rdx, r13
    rdx = v7135;

    // 0x180d8af99: mov r10, r13
    r10 = v7135;

    // 0x180d8afb6: mov r9, qword ptr [rbp - 0x68]
    r9 = v3468;

    // 0x180d8afc0: lea r13, [r11 + r14]
    r13 = v7023;

    // 0x180d8afdb: imul r8, rcx
    r8 = v7210;

    // 0x180d8b001: mov rdi, rsi
    rdi = v7056;

    // 0x180d8b004: mov rdx, rsi
    rdx = v7056;

    // 0x180d8b007: xor rdx, r11
    rdx = v7268;

    // 0x180d8b00e: mov rsi, rdx
    rsi = v7281;

    // 0x180d8b015: mov r10, rdx
    r10 = v7281;

    // 0x180d8b055: mov rdx, rdi
    rdx = v7270;

    // 0x180d8b058: mov r11, rdi
    r11 = v7270;

    // 0x180d8b05b: xor rdx, r9
    rdx = v7369;

    // 0x180d8b062: mov rdi, rdx
    rdi = v7382;

    // 0x180d8b069: mov r10, rdx
    r10 = v7382;

    // 0x180d8b080: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5605;

    // 0x180d8b0ab: mov r15, rcx
    r15 = v7476;

    // 0x180d8b0b8: mov r9, r11
    r9 = v7373;

    // 0x180d8b0bb: xor r9, rsi
    r9 = v7485;

    // 0x180d8b0c2: mov rdx, r9
    rdx = v7496;

    // 0x180d8b0c9: mov r10, r9
    r10 = v7496;

    // 0x180d8b0ee: sub r10, r14
    r10 = v7555;

    // 0x180d8b11c: mov r14, r15
    r14 = v7483;

    // 0x180d8b123: add rcx, rax
    rcx = v7607;

    // 0x180d8b134: mov rax, qword ptr [rbp - 0xa8]
    rax = v2794;

    // 0x180d8b13e: add rcx, qword ptr [rbp - 0x48]
    rcx = t36;

    // 0x180d8b14f: mov r10, qword ptr [rbp - 0x110]
    r10 = v3734;

    // 0x180d8b156: sub r10, rcx
    r10 = t37;

    // 0x180d8b163: add r10, rdx
    r10 = t38;

    // 0x180d8b176: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6433;

    // 0x180d8b17a: or rsi, rbx
    rsi = v7724;

    // 0x180d8b17d: mov r9, rsi
    r9 = v7726;

    // 0x180d8b184: mov r11, qword ptr [rbp - 0x118]
    r11 = v3786;

    // 0x180d8b18b: sub r11, rcx
    r11 = t39;

    // 0x180d8b18e: sub r11, r9
    r11 = v7741;

    // 0x180d8b191: add r11, rdx
    r11 = t40;

    // 0x180d8b194: sub r10, r9
    r10 = v7691;

    // 0x180d8b197: add r9, rcx
    r9 = v7662;

    // 0x180d8b19a: mov r15, qword ptr [rbp - 0x10]
    r15 = v6922;

    // 0x180d8b19e: or r15, qword ptr [rbp - 0x30]
    r15 = v6790;

    // 0x180d8b1a2: imul r11, r15
    r11 = v7757;

    // 0x180d8b1a6: sub r10, r11
    r10 = t41;

    // 0x180d8b1a9: add r9, r11
    r9 = t42;

    // 0x180d8b1b6: add rcx, r9
    rcx = t43;

    // 0x180d8b1b9: mov r8, qword ptr [rbp - 0x40]
    r8 = v7218;

    // 0x180d8b1bd: or r14, r8
    r14 = v7820;

    // 0x180d8b1c0: imul r10, r14
    r10 = v7794;

    // 0x180d8b1c4: add rcx, r10
    rcx = t44;

    // 0x180d8b1c7: mov r11, qword ptr [rbp - 0x120]
    r11 = v3747;

    // 0x180d8b1ce: mov r9, qword ptr [rbp - 0x128]
    r9 = v3708;

    // 0x180d8b1d5: sub r9, r11
    r9 = t45;

    // 0x180d8b1d8: imul r9, qword ptr [rbp - 0x38]
    r9 = v7845;

    // 0x180d8b1e7: imul rdx, r11
    rdx = t46;

    // 0x180d8b1eb: sub rdx, r9
    rdx = t47;

    // 0x180d8b1f2: add rdx, r9
    rdx = v7853;

    // 0x180d8b1f5: lea r9, [rdx + r11]
    r9 = t48;

    // 0x180d8b1f9: neg rdx
    rdx = t49;

    // 0x180d8b1fc: mov r10, rdx
    r10 = v7885;

    // 0x180d8b1ff: sub r10, r11
    r10 = t50;

    // 0x180d8b20f: add r11, r10
    r11 = t51;

    // 0x180d8b212: imul r11, r15
    r11 = v7913;

    // 0x180d8b216: add r9, r11
    r9 = t52;

    // 0x180d8b219: sub rdx, r11
    rdx = t53;

    // 0x180d8b21c: imul rdx, r14
    rdx = v7933;

    // 0x180d8b220: add rdx, r9
    rdx = t54;

    // 0x180d8b223: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v4963;

    // 0x180d8b22f: mov r13, qword ptr [rbp - 0xb0]
    r13 = v3936;

    // 0x180d8b23f: mov r10, qword ptr [rbp - 0x130]
    r10 = v3812;

    // 0x180d8b249: mov r11, qword ptr [rbp - 0x138]
    r11 = v3799;

    // 0x180d8b25d: mov r12, qword ptr [rbp - 0x60]
    r12 = v5648;

    // 0x180d8b279: or rdi, r8
    rdi = v7820;

    // 0x180d8b283: mov r12, qword ptr [rbp - 0x78]
    r12 = v6898;

    // 0x180d8b28b: mov r12, qword ptr [rbp - 0xc0]
    r12 = v2673;

    // 0x180d8b292: mov r8, qword ptr [rbp - 0x18]
    r8 = v7632;

    // 0x180d8b2a7: setne cl
    rcx = t55;

    // 0x180d8b2aa: or cl, r9b
    rcx = t55;

    // 0x180d8b2ad: and cl, al
    rcx = t56;

    // 0x180d8b2b2: or rcx, rdi
    rcx = v8029;

    // 0x180d8b2b5: mov rdi, r11
    rdi = v7975;

    // 0x180d8b2b8: imul rdi, rcx
    rdi = v8116;

    // 0x180d8b2bc: mov rax, rcx
    rax = v8109;

    // 0x180d8b2bf: mul r10
    rax = v7965;

    // 0x180d8b2c2: or rdx, rdi
    rdx = v8118;

    // 0x180d8b2db: mov rax, r13
    rax = v7957;

    // 0x180d8b2de: mov rdx, qword ptr [rbp - 0x100]
    rdx = v5054;

    // 0x180d8b2fc: sub rbx, rsi
    rbx = v8186;

    // 0x180d8b302: imul rbx, r15
    rbx = v8216;

    // 0x180d8b306: sub rax, rsi
    rax = v8196;

    // 0x180d8b30c: imul rax, r14
    rax = v8236;

    // 0x180d8b310: add rsi, qword ptr [rbp - 0x108]
    rsi = v5075;

    // 0x180d8b325: mov rdx, qword ptr [rbp - 0x140]
    rdx = v3838;

    // 0x180d8b32c: sub rdx, r13
    rdx = v8283;

    // 0x180d8b32f: mov rax, qword ptr [rbp - 0x148]
    rax = v3825;

    // 0x180d8b336: sbb rax, 0
    rax = v8293;

    // 0x180d8b342: add rdx, r13
    rdx = v7957;

    // 0x180d8b367: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6126;

    // 0x180d8b36f: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6508;

    // 0x180d8b376: sub rdx, rax
    rdx = v8365;

    // 0x180d8b386: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6433;

    // 0x180d8b38e: add rcx, rax
    rcx = v8361;

    // 0x180d8b39b: sub rax, rcx
    rax = v8399;

    // 0x180d8b39e: add rcx, qword ptr [rbp - 0xc8]
    rcx = v3695;

    // 0x180d8b3b2: mov r10, qword ptr [rbp - 0x40]
    r10 = v7218;

    // 0x180d8b3b6: imul rax, r10
    rax = v8401;

    // 0x180d8b3eb: add rcx, rdx
    rcx = v8464;

    // 0x180d8b3ee: imul rcx, qword ptr [rbp - 0x38]
    rcx = v8466;

    // 0x180d8b407: sub rdx, rsi
    rdx = v8478;

    // 0x180d8b417: imul rdi, qword ptr [rbp - 0x30]
    rdi = v8510;

    // 0x180d8b431: sub rdx, r8
    rdx = v8522;

    // 0x180d8b441: imul r9, r10
    r9 = v8554;

    // 0x180d8b45a: add rax, qword ptr [rbp - 0xb8]
    rax = v3721;

    // 0x180d8b464: add rax, rsi
    rax = v8596;

    // 0x180d8b46a: add rax, r8
    rax = v8612;

    // 0x180d8b470: add rax, r10
    rax = v8628;

    // 0x180d8b48b: pop rbp
    rbp = v2057;

    // 0x1814b9697: mov rbp, rsp
    rbp = v8675;

    // 0x1814b96a1: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x1814b96ad: mov r14, qword ptr [r12 + 0x170]
    r14 = v8264;

    // 0x1814b96b5: mov r15, qword ptr [r12 + 0x198]
    r15 = v8433;

    // 0x1814b96fc: sub rax, r8
    rax = t57;

    // 0x1814b9703: sub rax, rdi
    rax = t58;

    // 0x1814b9710: add rcx, rax
    rcx = t59;

    // 0x1814b9713: imul rcx, rdx
    rcx = v8803;

    // 0x1814b9717: mov r11, rdx
    r11 = v8770;

    // 0x1814b971a: add rdi, r8
    rdi = t60;

    // 0x1814b971d: add rdi, rcx
    rdi = t61;

    // 0x1814b972a: mov r8, r14
    r8 = v8710;

    // 0x1814b972d: xor r8, rax
    r8 = v8833;

    // 0x1814b9734: mov rdx, r8
    rdx = v8844;

    // 0x1814b9744: mov r9, r8
    r9 = v8844;

    // 0x1814b9762: mov r8, r14
    r8 = v8710;

    // 0x1814b9765: xor r8, rax
    r8 = v8905;

    // 0x1814b976c: mov rdx, r8
    rdx = v8916;

    // 0x1814b9773: mov r10, r8
    r10 = v8916;

    // 0x1814b97a3: mov r10, r14
    r10 = v8710;

    // 0x1814b97a6: xor r10, rax
    r10 = v8978;

    // 0x1814b97ad: mov rdx, r10
    rdx = v8989;

    // 0x1814b97b4: mov rbx, r10
    rbx = v8989;

    // 0x1814b97f2: mov r10, r14
    r10 = v8710;

    // 0x1814b97fc: xor r10, r8
    r10 = v9080;

    // 0x1814b9803: mov rdx, r10
    rdx = v9102;

    // 0x1814b980a: mov rbx, r10
    rbx = v9102;

    // 0x1814b9838: mov rdx, rcx
    rdx = v9167;

    // 0x1814b9859: mov r13, r15
    r13 = v8712;

    // 0x1814b987a: add rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1814b9886: mov r8, r11
    r8 = v8815;

    // 0x1814b9889: imul rax, r11
    rax = v9217;

    // 0x1814b98c0: mov rcx, qword ptr [r12]
    rcx = v8056;

    // 0x1814b98cb: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1814b98d4: mov rcx, qword ptr [r12 + 0x78]
    rcx = v7833;

    // 0x1814b98e0: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7945;

    // 0x1814b98ef: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1814b98f7: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x1814b990b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1814b991a: mov rcx, qword ptr [r12 + 0x148]
    rcx = v8144;

    // 0x1814b9929: mov rcx, qword ptr [r12 + 0x140]
    rcx = v8136;

    // 0x1814b9950: mov rcx, qword ptr [r12 + 0x188]
    rcx = v8319;

    // 0x1814b995f: mov rcx, qword ptr [r12 + 0x180]
    rcx = v8311;

    // 0x1814b997c: mov r9, qword ptr [rbp - 0x20]
    r9 = v8774;

    // 0x1814b9980: mov rdi, r9
    rdi = v9476;

    // 0x1814b9983: sub rdi, rbx
    rdi = t62;

    // 0x1814b9986: sub rdi, rax
    rdi = t63;

    // 0x1814b9993: add r10, rdi
    r10 = t64;

    // 0x1814b9996: mov r14, qword ptr [rbp - 0x40]
    r14 = v8697;

    // 0x1814b999a: add rbx, r14
    rbx = t65;

    // 0x1814b999d: add rbx, rax
    rbx = t66;

    // 0x1814b99a0: imul r10, rdx
    r10 = v9498;

    // 0x1814b99a4: add rbx, r10
    rbx = t67;

    // 0x1814b99b8: sub rax, rsi
    rax = t68;

    // 0x1814b99c5: add rdi, rax
    rdi = t69;

    // 0x1814b99c8: imul rdi, r8
    rdi = v9566;

    // 0x1814b99cc: add rdi, rsi
    rdi = t70;

    // 0x1814b99ea: mov rdi, r9
    rdi = v9476;

    // 0x1814b99ed: sub rdi, rax
    rdi = t71;

    // 0x1814b99fa: add r10, rdi
    r10 = t72;

    // 0x1814b99fd: imul r10, r8
    r10 = v9620;

    // 0x1814b9a01: add rax, r14
    rax = t73;

    // 0x1814b9a04: add rax, r10
    rax = t74;

    // 0x1814b9a22: mov rdi, r9
    rdi = v9476;

    // 0x1814b9a25: sub rdi, rax
    rdi = t75;

    // 0x1814b9a32: add r10, rdi
    r10 = t76;

    // 0x1814b9a35: imul r10, r8
    r10 = v9678;

    // 0x1814b9a39: add rax, r14
    rax = t77;

    // 0x1814b9a3c: add rax, r10
    rax = t78;

    // 0x1814b9a5a: mov rax, r9
    rax = v9476;

    // 0x1814b9a5d: mov r10, r9
    r10 = v9476;

    // 0x1814b9a60: sub rax, r15
    rax = t79;

    // 0x1814b9a6d: add rdi, rax
    rdi = t80;

    // 0x1814b9a74: imul rdi, r8
    rdi = v9750;

    // 0x1814b9a78: add r15, r14
    r15 = t81;

    // 0x1814b9a7b: add r15, rdi
    r15 = t82;

    // 0x1814b9a8b: sub r10, rdi
    r10 = t83;

    // 0x1814b9a98: add rax, r10
    rax = t84;

    // 0x1814b9a9b: imul rax, r8
    rax = v9808;

    // 0x1814b9aac: sub r11, r14
    r11 = t85;

    // 0x1814b9aaf: add rbx, r11
    rbx = t86;

    // 0x1814b9ab2: sub rbx, rdi
    rbx = t87;

    // 0x1814b9ab5: sub rbx, rax
    rbx = t88;

    // 0x1814b9ac2: add r10, rbx
    r10 = t89;

    // 0x1814b9ac5: imul r10, rdx
    r10 = v9863;

    // 0x1814b9b05: add rbx, r11
    rbx = t90;

    // 0x1814b9b08: sub rbx, rdi
    rbx = t91;

    // 0x1814b9b0b: sub rbx, rax
    rbx = t92;

    // 0x1814b9b0e: sub rbx, r10
    rbx = t93;

    // 0x1814b9b1b: add r8, rbx
    r8 = t94;

    // 0x1814b9b1e: add rdi, r14
    rdi = t95;

    // 0x1814b9b21: add rdi, rax
    rdi = t96;

    // 0x1814b9b24: add rdi, r10
    rdi = t97;

    // 0x1814b9b2b: add rdi, r8
    rdi = v9998;

    // 0x1814b9b32: lea r8d, [r14 + 0x10]
    r8 = t98;

    // 0x1814b9b36: mov eax, r8d
    rax = t98;

    // 0x1814b9b39: and eax, 0x1fffffff
    rax = t99;

    // 0x1814b9b3e: mov r10, r14
    r10 = v9506;

    // 0x1814b9b41: mov r13, r14
    r13 = v9506;

    // 0x1814b9b44: shr r10, 0x1d
    r10 = t100;

    // 0x1814b9b4d: setb bl
    rbx = t101;

    // 0x1814b9b50: add r10d, ebx
    r10 = t102;

    // 0x1814b9b53: mov r14, r10
    r14 = v10071;

    // 0x1814b9b56: shl r14, 0x1d
    r14 = t103;

    // 0x1814b9b5a: or rax, r14
    rax = t104;

    // 0x1814b9b5d: mov r14, r13
    r14 = v10044;

    // 0x1814b9b60: shr r14, 0x3a
    r14 = t105;

    // 0x1814b9b6b: sete r10b
    r10 = t106;

    // 0x1814b9b6f: and bl, r10b
    rbx = t107;

    // 0x1814b9b72: add bl, r14b
    rbx = t108;

    // 0x1814b9b7f: and r14, rax
    r14 = t109;

    // 0x1814b9b82: movzx eax, bl
    rax = t110;

    // 0x1814b9b85: shl rax, 0x3a
    rax = t111;

    // 0x1814b9b89: or r14, rax
    r14 = t112;

    // 0x1814b9b93: mov r11, qword ptr [rbp - 0x18]
    r11 = v9411;

    // 0x1814b9b97: sub r14, r11
    r14 = v10148;

    // 0x1814b9b9a: mov rcx, r13
    rcx = v10044;

    // 0x1814b9b9d: mov r9, qword ptr [rbp - 0x48]
    r9 = v9424;

    // 0x1814b9ba1: sbb r13, r9
    r13 = t113;

    // 0x1814b9bab: imul r13, rdx
    r13 = v10180;

    // 0x1814b9baf: imul r14, rdx
    r14 = v10168;

    // 0x1814b9bb3: mov rdx, r14
    rdx = v10203;

    // 0x1814b9bb6: add rdx, r11
    rdx = v10207;

    // 0x1814b9bc0: mov r12, r13
    r12 = v10199;

    // 0x1814b9bc3: adc r12, r9
    r12 = t114;

    // 0x1814b9bcb: mov r10d, ecx
    r10 = t115;

    // 0x1814b9bce: and r10d, ebx
    r10 = t116;

    // 0x1814b9bd1: and r8d, ebx
    r8 = t117;

    // 0x1814b9bd4: mov rax, rcx
    rax = v10176;

    // 0x1814b9bd7: mov rdi, rcx
    rdi = v10176;

    // 0x1814b9bda: shr rax, 0x1a
    rax = t118;

    // 0x1814b9bde: mov ecx, eax
    rcx = t119;

    // 0x1814b9be0: and ecx, ebx
    rcx = t120;

    // 0x1814b9be5: adc eax, 0
    rax = t121;

    // 0x1814b9be8: and ebx, eax
    rbx = t122;

    // 0x1814b9bea: shl rax, 0x1a
    rax = t123;

    // 0x1814b9bee: or r8, rax
    r8 = t124;

    // 0x1814b9bf1: mov rax, rdi
    rax = v10261;

    // 0x1814b9bf4: shr rax, 0x34
    rax = t125;

    // 0x1814b9bfa: adc ax, 0
    rax = t126;

    // 0x1814b9c08: and rcx, r8
    rcx = t127;

    // 0x1814b9c0b: movzx eax, ax
    rax = t128;

    // 0x1814b9c0e: shl rax, 0x34
    rax = t129;

    // 0x1814b9c12: or rcx, rax
    rcx = t130;

    // 0x1814b9c1c: mov r8, rcx
    r8 = v10365;

    // 0x1814b9c1f: sub r8, r11
    r8 = v10383;

    // 0x1814b9c22: mov rbx, rdi
    rbx = v10261;

    // 0x1814b9c25: sbb rbx, r9
    rbx = t131;

    // 0x1814b9c28: sub r8, r14
    r8 = t132;

    // 0x1814b9c2b: sbb rbx, r13
    rbx = t133;

    // 0x1814b9c38: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9359;

    // 0x1814b9c4f: add r8, rdx
    r8 = v10209;

    // 0x1814b9c52: adc rbx, r12
    rbx = t134;

    // 0x1814b9c5f: mov r13, qword ptr [rbp - 0x38]
    r13 = v9205;

    // 0x1814b9c66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v8774;

    // 0x1814b9c6a: sub rdx, rcx
    rdx = t135;

    // 0x1814b9c77: add rax, rdx
    rax = t136;

    // 0x1814b9c7a: imul rax, qword ptr [rbp - 0x10]
    rax = v10485;

    // 0x1814b9c7f: add rcx, rdi
    rcx = t137;

    // 0x1814b9c82: mov rdi, rcx
    rdi = v10497;

    // 0x1814b9c8f: mov r15, qword ptr [rbp - 0x98]
    r15 = v8710;

    // 0x1814b9c96: mov r9, r15
    r9 = v10509;

    // 0x1814b9c99: xor r9, r14
    r9 = v10507;

    // 0x1814b9ca0: mov rdx, r9
    rdx = v10520;

    // 0x1814b9ca7: mov rsi, r9
    rsi = v10520;

    // 0x1814b9caa: mov cl, byte ptr [rbp - 0x30]
    rcx = t138;

    // 0x1814b9cb5: add rdi, rax
    rdi = t139;

    // 0x1814b9cbf: mov r12, rsi
    r12 = v10572;

    // 0x1814b9ccc: mov r10, r15
    r10 = v10509;

    // 0x1814b9ccf: mov rdi, r15
    rdi = v10509;

    // 0x1814b9cd2: xor r10, rsi
    r10 = v10581;

    // 0x1814b9cd9: mov rdx, r10
    rdx = v10594;

    // 0x1814b9ce7: mov r9, r10
    r9 = v10594;

    // 0x1814b9d14: mov r10, r15
    r10 = v10509;

    // 0x1814b9d17: xor r10, rsi
    r10 = v10677;

    // 0x1814b9d1e: mov rdx, r10
    rdx = v10688;

    // 0x1814b9d25: mov r11, r10
    r11 = v10688;

    // 0x1814b9d53: mov r11, r15
    r11 = v10509;

    // 0x1814b9d56: xor r11, r10
    r11 = v10748;

    // 0x1814b9d5d: mov rdx, r11
    rdx = v10759;

    // 0x1814b9d64: mov r14, r11
    r14 = v10759;

    // 0x1814b9d9a: mov r10, qword ptr [rbp - 0x10]
    r10 = v9250;

    // 0x1814b9dae: sub r11, r14
    r11 = v10844;

    // 0x1814b9db8: imul r11, rdx
    r11 = v10846;

    // 0x1814b9dd0: xor r15, r10
    r15 = v10887;

    // 0x1814b9dd7: mov rdx, r15
    rdx = v10896;

    // 0x1814b9dde: mov r12, r15
    r12 = v10896;

    // 0x1814b9e10: mov r15, rdx
    r15 = v10963;

    // 0x1814b9e21: mov r10, rdi
    r10 = v10585;

    // 0x1814b9e24: xor r10, rsi
    r10 = v10983;

    // 0x1814b9e2b: mov rdx, r10
    rdx = v10994;

    // 0x1814b9e32: mov rdi, r10
    rdi = v10994;

    // 0x1814b9e3c: shr rdi, cl
    rdi = v11011;

    // 0x1814b9e50: add r11, r14
    r11 = v10867;

    // 0x1814b9e53: mov rax, rdi
    rax = v11038;

    // 0x1814b9e6a: add r13, r11
    r13 = v11056;

    // 0x1814b9e77: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8697;

    // 0x1814b9e7b: mov r11, rsi
    r11 = v11098;

    // 0x1814b9e7e: xor r11, r10
    r11 = t140;

    // 0x1814b9e81: imul r11, r10
    r11 = t141;

    // 0x1814b9e85: mov rdx, r11
    rdx = v11109;

    // 0x1814b9e88: shr rdx, 0x3c
    rdx = t142;

    // 0x1814b9e8c: mov r15, qword ptr [rbp - 0x38]
    r15 = v9205;

    // 0x1814b9e97: mov r9, r11
    r9 = v11109;

    // 0x1814b9e9c: shr r9, cl
    r9 = t143;

    // 0x1814b9e9f: mov ecx, edx
    rcx = t144;

    // 0x1814b9ea1: shr r9, cl
    r9 = t145;

    // 0x1814b9ea4: xor r9, r11
    r9 = t146;

    // 0x1814b9ea7: imul r9, r10
    r9 = t147;

    // 0x1814b9eb5: mov r14, rsi
    r14 = v11098;

    // 0x1814b9eb8: xor r14, r10
    r14 = t148;

    // 0x1814b9ebb: imul r14, r10
    r14 = t149;

    // 0x1814b9ebf: mov rdx, r14
    rdx = v11184;

    // 0x1814b9ec2: shr rdx, 0x3c
    rdx = t150;

    // 0x1814b9ec6: mov r11, r14
    r11 = v11184;

    // 0x1814b9ecb: shr r11, cl
    r11 = t151;

    // 0x1814b9ece: mov ecx, edx
    rcx = t152;

    // 0x1814b9ed0: shr r11, cl
    r11 = t153;

    // 0x1814b9ed3: xor r11, r14
    r11 = t154;

    // 0x1814b9ed6: imul r11, r10
    r11 = t155;

    // 0x1814b9edd: mov r12, qword ptr [rbp - 0xc0]
    r12 = v9299;

    // 0x1814b9efb: imul r14, rcx
    r14 = v11242;

    // 0x1814b9eff: xor r9, r11
    r9 = t156;

    // 0x1814b9f0e: xor rcx, r9
    rcx = t157;

    // 0x1814b9f18: sete dl
    rdx = t158;

    // 0x1814b9f1b: mov rdi, rdx
    rdi = v11301;

    // 0x1814b9f2f: mov r10, rsi
    r10 = v11098;

    // 0x1814b9f32: xor r10, r9
    r10 = t159;

    // 0x1814b9f35: imul r10, r9
    r10 = t160;

    // 0x1814b9f39: mov rdx, r10
    rdx = v11327;

    // 0x1814b9f3c: shr rdx, 0x3c
    rdx = t161;

    // 0x1814b9f40: mov r15, r10
    r15 = v11327;

    // 0x1814b9f45: shr r15, cl
    r15 = t162;

    // 0x1814b9f48: mov ecx, edx
    rcx = t163;

    // 0x1814b9f4a: shr r15, cl
    r15 = t164;

    // 0x1814b9f4d: movq xmm0, rbx
    zmm0 = t165;

    // 0x1814b9f52: movq xmm1, r8
    zmm1 = t166;

    // 0x1814b9f57: xor r15, r10
    r15 = t167;

    // 0x1814b9f5a: imul r15, r9
    r15 = t168;

    // 0x1814b9f5e: xor r15, r11
    r15 = t169;

    // 0x1814b9f6b: xor rcx, r15
    rcx = t170;

    // 0x1814b9f75: punpcklqdq xmm1, xmm0
    zmm1 = t171;

    // 0x1814b9f79: sete bl
    rbx = t172;

    // 0x1814b9f89: mov r9, rsi
    r9 = v11098;

    // 0x1814b9f8c: xor r9, r8
    r9 = t173;

    // 0x1814b9f8f: imul r9, r8
    r9 = t174;

    // 0x1814b9f93: mov rdx, r9
    rdx = v11425;

    // 0x1814b9f96: shr rdx, 0x3c
    rdx = t175;

    // 0x1814b9f9a: mov r10, r9
    r10 = v11425;

    // 0x1814b9f9f: shr r10, cl
    r10 = t176;

    // 0x1814b9fa2: mov ecx, edx
    rcx = t177;

    // 0x1814b9fa4: shr r10, cl
    r10 = t178;

    // 0x1814b9fb1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v10010;

    // 0x1814b9fba: xor r10, r9
    r10 = t179;

    // 0x1814b9fbd: imul r10, r8
    r10 = t180;

    // 0x1814b9fc1: mov r8d, edi
    r8 = t181;

    // 0x1814b9fc4: and r8b, bl
    r8 = t182;

    // 0x1814b9fc7: and r8b, r12b
    r8 = t183;

    // 0x1814b9fca: xor r10, r11
    r10 = t184;

    // 0x1814b9fd9: xor rcx, r10
    rcx = t185;

    // 0x1814b9fe3: sete dl
    rdx = t186;

    // 0x1814b9ff3: xor rsi, rdi
    rsi = t187;

    // 0x1814b9ff6: imul rsi, rdi
    rsi = t188;

    // 0x1814b9ffa: mov rdx, rsi
    rdx = v11562;

    // 0x1814b9ffd: shr rdx, 0x3c
    rdx = t189;

    // 0x1814ba001: mov r9, rsi
    r9 = v11562;

    // 0x1814ba006: shr r9, cl
    r9 = t190;

    // 0x1814ba009: mov ecx, edx
    rcx = t191;

    // 0x1814ba00b: shr r9, cl
    r9 = t192;

    // 0x1814ba00e: xor r9, rsi
    r9 = t193;

    // 0x1814ba011: imul r9, rdi
    r9 = t194;

    // 0x1814ba015: xor r9, r11
    r9 = t195;

    // 0x1814ba018: mov r12, r13
    r12 = v11088;

    // 0x1814ba01f: sub r9, r13
    r9 = t196;

    // 0x1814ba022: mov rbx, r14
    rbx = v11263;

    // 0x1814ba029: sub r9, r14
    r9 = t197;

    // 0x1814ba048: mov r11, rax
    r11 = v11658;

    // 0x1814ba04b: mov r15, rax
    r15 = v11658;

    // 0x1814ba04e: xor r11, r10
    r11 = v11662;

    // 0x1814ba055: mov rdx, r11
    rdx = v11675;

    // 0x1814ba05c: mov r13, qword ptr [rbp - 0x38]
    r13 = v9205;

    // 0x1814ba067: mov rdi, r11
    rdi = v11675;

    // 0x1814ba07e: add r14, r9
    r14 = t198;

    // 0x1814ba092: mov r10, r15
    r10 = v11666;

    // 0x1814ba095: mov rsi, r15
    rsi = v11666;

    // 0x1814ba098: xor r10, r9
    r10 = v11748;

    // 0x1814ba09f: mov rdx, r10
    rdx = v11761;

    // 0x1814ba0a6: mov r11, r10
    r11 = v11761;

    // 0x1814ba0b0: shr r11, cl
    r11 = v11778;

    // 0x1814ba0ba: movzx ecx, r8b
    rcx = t199;

    // 0x1814ba0be: and ecx, dword ptr [rbp - 0x48]
    rcx = t200;

    // 0x1814ba0c5: imul r14, rcx
    r14 = t201;

    // 0x1814ba0cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v9929;

    // 0x1814ba0d6: lea r13, [rbx + r14]
    r13 = t202;

    // 0x1814ba0da: add r13, r12
    r13 = t203;

    // 0x1814ba0e7: sub r9, r13
    r9 = t204;

    // 0x1814ba117: mov r10, rsi
    r10 = v11752;

    // 0x1814ba11a: mov rbx, rsi
    rbx = v11752;

    // 0x1814ba11d: xor r10, r8
    r10 = v11903;

    // 0x1814ba124: mov rdx, r10
    rdx = v11916;

    // 0x1814ba12b: mov r11, r10
    r11 = v11916;

    // 0x1814ba142: mov rdx, qword ptr [rbp - 0x28]
    rdx = v9359;

    // 0x1814ba146: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10553;

    // 0x1814ba17b: mov r10, rbx
    r10 = v11907;

    // 0x1814ba185: xor r10, r8
    r10 = v12007;

    // 0x1814ba18c: mov rdx, r10
    rdx = v12029;

    // 0x1814ba193: mov r11, r10
    r11 = v12029;

    // 0x1814ba1d5: xor rbx, r10
    rbx = v12122;

    // 0x1814ba1dc: mov rdx, rbx
    rdx = v12131;

    // 0x1814ba1e3: mov rsi, rbx
    rsi = v12131;

    // 0x1814ba201: mov rax, rsi
    rax = v12175;

    // 0x1814ba20c: sub rax, r14
    rax = t205;

    // 0x1814ba20f: sub rax, r9
    rax = v12211;

    // 0x1814ba21c: add rcx, rax
    rcx = t206;

    // 0x1814ba21f: add r13, qword ptr [rbp - 0xd0]
    r13 = t207;

    // 0x1814ba226: add r13, r9
    r13 = v12237;

    // 0x1814ba233: add rax, r13
    rax = t208;

    // 0x1814ba245: add rax, rcx
    rax = v12255;

    // 0x1814ba256: mov r13, qword ptr [rbp - 0x38]
    r13 = v9205;

    // 0x1814ba261: mov rax, qword ptr [rbp - 0x78]
    rax = v9316;

    // 0x1814ba265: sub rax, rcx
    rax = t209;

    // 0x1814ba272: add rcx, rax
    rcx = t210;

    // 0x1814ba2aa: mov r8, qword ptr [rbp - 0x40]
    r8 = v8697;

    // 0x1814ba2ae: add rdi, r8
    rdi = t211;

    // 0x1814ba2b1: add rdi, rax
    rdi = t212;

    // 0x1814ba2b4: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9355;

    // 0x1814ba2b8: sub rcx, r8
    rcx = t213;

    // 0x1814ba2bb: sub rcx, rax
    rcx = t214;

    // 0x1814ba2c8: add rax, rcx
    rax = t215;

    // 0x1814ba2d0: mov r10, qword ptr [rbp - 0x50]
    r10 = v11810;

    // 0x1814ba2d4: or r10, qword ptr [rbp - 0x58]
    r10 = t216;

    // 0x1814ba2e4: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v8740;

    // 0x1814ba2eb: or rcx, r8
    rcx = v12450;

    // 0x1814ba2ee: mov r11, qword ptr [rbp - 0x30]
    r11 = v10963;

    // 0x1814ba2f2: or rcx, r11
    rcx = v12477;

    // 0x1814ba2f5: or rcx, r10
    rcx = v12441;

    // 0x1814ba2ff: mov r8, rcx
    r8 = v12486;

    // 0x1814ba302: mov r12, qword ptr [rbp - 0x10]
    r12 = v11863;

    // 0x1814ba306: or r8, r12
    r8 = v12504;

    // 0x1814ba309: or r8, qword ptr [rbp - 0x18]
    r8 = v12508;

    // 0x1814ba30d: imul r8, rax
    r8 = t217;

    // 0x1814ba323: add r8, rdi
    r8 = t218;

    // 0x1814ba32a: shr edi, cl
    rdi = t219;

    // 0x1814ba339: mov eax, edi
    rax = t219;

    // 0x1814ba33b: imul eax, edx
    rax = t220;

    // 0x1814ba34d: and eax, ecx
    rax = t221;

    // 0x1814ba34f: or rax, rsi
    rax = t222;

    // 0x1814ba35f: mov r8, qword ptr [rbp - 0x88]
    r8 = v9342;

    // 0x1814ba366: sub r8, r9
    r8 = t223;

    // 0x1814ba373: add r8, rdi
    r8 = t224;

    // 0x1814ba376: mov rsi, qword ptr [rbp - 0x60]
    rsi = v9167;

    // 0x1814ba37e: add r9, rsi
    r9 = v12639;

    // 0x1814ba381: sub rax, r9
    rax = t225;

    // 0x1814ba384: add rax, rdi
    rax = t226;

    // 0x1814ba387: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10854;

    // 0x1814ba38b: imul rax, rdx
    rax = v12688;

    // 0x1814ba38f: add rsi, rax
    rsi = v12698;

    // 0x1814ba392: sub r8, rsi
    r8 = t227;

    // 0x1814ba395: mov r14, r8
    r14 = v12710;

    // 0x1814ba398: mov rsi, r8
    rsi = v12710;

    // 0x1814ba39f: mov rcx, r11
    rcx = v12477;

    // 0x1814ba3b2: sub rdi, rax
    rdi = t228;

    // 0x1814ba3b5: sub rdi, r14
    rdi = v12745;

    // 0x1814ba3c2: add r11, rdi
    r11 = t229;

    // 0x1814ba3c5: imul r11, r10
    r11 = t230;

    // 0x1814ba3c9: mov r15, qword ptr [rbp - 0xc8]
    r15 = v10148;

    // 0x1814ba3d0: mov rbx, qword ptr [rbp - 0x40]
    rbx = v8697;

    // 0x1814ba3d4: sub r15, rbx
    r15 = t231;

    // 0x1814ba3d7: imul r15, r10
    r15 = t232;

    // 0x1814ba3db: mov rdi, r10
    rdi = v12441;

    // 0x1814ba3de: or rdi, r12
    rdi = v12791;

    // 0x1814ba3e1: mov r8, rdx
    r8 = v12696;

    // 0x1814ba3e4: or r8, rcx
    r8 = v12800;

    // 0x1814ba3e7: or r8, rdi
    r8 = t233;

    // 0x1814ba3ea: mov r12, qword ptr [rbp - 0x18]
    r12 = v12265;

    // 0x1814ba3ee: or r8, r12
    r8 = v12809;

    // 0x1814ba3f1: imul r8, qword ptr [rbp - 0x78]
    r8 = t234;

    // 0x1814ba404: add rcx, r8
    rcx = t235;

    // 0x1814ba41b: add r8, rbx
    r8 = t236;

    // 0x1814ba41e: mov r13, qword ptr [rbp - 0x90]
    r13 = v9329;

    // 0x1814ba425: sub r13, r8
    r13 = t237;

    // 0x1814ba432: lea r10, [rbx + r13]
    r10 = t238;

    // 0x1814ba43b: mov rcx, qword ptr [rbp - 0x138]
    rcx = v9372;

    // 0x1814ba442: sub rcx, r8
    rcx = t239;

    // 0x1814ba445: sub rcx, r10
    rcx = v12895;

    // 0x1814ba448: add rcx, rbx
    rcx = t240;

    // 0x1814ba44b: mov rdx, rcx
    rdx = v12911;

    // 0x1814ba44e: imul rdx, qword ptr [rbp - 0x20]
    rdx = v12919;

    // 0x1814ba453: sub r13, r10
    r13 = v12877;

    // 0x1814ba456: sub r13, rdx
    r13 = t241;

    // 0x1814ba459: add r13, rbx
    r13 = t242;

    // 0x1814ba45c: mov rbx, r13
    rbx = v12941;

    // 0x1814ba464: sub rcx, rdx
    rcx = t243;

    // 0x1814ba467: sub rcx, rbx
    rcx = v12955;

    // 0x1814ba46a: imul rcx, rdi
    rcx = t244;

    // 0x1814ba46e: add r10, r8
    r10 = v12867;

    // 0x1814ba471: add r10, rdx
    r10 = t245;

    // 0x1814ba474: sub r13, rbx
    r13 = v12941;

    // 0x1814ba477: add r10, rbx
    r10 = v12983;

    // 0x1814ba47a: sub r13, rcx
    r13 = t246;

    // 0x1814ba47d: add r10, rcx
    r10 = t247;

    // 0x1814ba48a: add rcx, r10
    rcx = t248;

    // 0x1814ba491: mov rdx, r12
    rdx = v12816;

    // 0x1814ba494: add rcx, r13
    rcx = v13025;

    // 0x1814ba4a8: mov r12, qword ptr [rbp - 0x38]
    r12 = v9205;

    // 0x1814ba4b2: sub rcx, rax
    rcx = t249;

    // 0x1814ba4b5: sub rcx, r14
    rcx = v13077;

    // 0x1814ba4b8: sub rcx, r11
    rcx = t250;

    // 0x1814ba4c5: add rdi, rcx
    rdi = t251;

    // 0x1814ba4c8: add rax, r9
    rax = t252;

    // 0x1814ba4cb: sub rsi, r14
    rsi = v12720;

    // 0x1814ba4ce: add rax, r14
    rax = v13111;

    // 0x1814ba4d1: sub rsi, r11
    rsi = t253;

    // 0x1814ba4d4: add rax, r11
    rax = t254;

    // 0x1814ba4d7: mov r8, qword ptr [rbp - 0x10]
    r8 = v11863;

    // 0x1814ba4df: sub rsi, rdi
    rsi = v13135;

    // 0x1814ba4e2: add rax, rdi
    rax = v13143;

    // 0x1814ba4ef: add r10, rax
    r10 = t255;

    // 0x1814ba4f6: add r10, rsi
    r10 = v13175;

    // 0x1814ba4f9: mov r14, qword ptr [rbp - 0x120]
    r14 = v10365;

    // 0x1814ba500: mov rcx, r14
    rcx = v13195;

    // 0x1814ba503: mov r13, qword ptr [rbp - 0x40]
    r13 = v8697;

    // 0x1814ba507: sub rcx, r13
    rcx = t256;

    // 0x1814ba50a: sub rcx, r15
    rcx = t257;

    // 0x1814ba511: add rcx, r15
    rcx = v12787;

    // 0x1814ba514: lea rax, [rcx + r13]
    rax = t258;

    // 0x1814ba518: neg rcx
    rcx = t259;

    // 0x1814ba51f: mov r11, rdx
    r11 = v13037;

    // 0x1814ba522: add rcx, rax
    rcx = v13229;

    // 0x1814ba525: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9398;

    // 0x1814ba52c: mov r8, qword ptr [rbp - 0xc8]
    r8 = v10148;

    // 0x1814ba533: sub r8, rdi
    r8 = v13255;

    // 0x1814ba536: mov rsi, r13
    rsi = v13199;

    // 0x1814ba539: mov rdx, qword ptr [rbp - 0x148]
    rdx = v9385;

    // 0x1814ba540: sbb rsi, rdx
    rsi = t260;

    // 0x1814ba543: mov eax, dword ptr [rbp - 0x48]
    rax = t261;

    // 0x1814ba546: and al, byte ptr [rbp - 2]
    rax = t262;

    // 0x1814ba549: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v9299;

    // 0x1814ba550: and al, bl
    rax = t263;

    // 0x1814ba552: movzx eax, al
    rax = t264;

    // 0x1814ba555: mov r15, qword ptr [rbp - 0xf8]
    r15 = v11301;

    // 0x1814ba55c: and r15d, eax
    r15 = t265;

    // 0x1814ba55f: mov r9, r12
    r9 = v13060;

    // 0x1814ba56b: or r15d, eax
    r15 = t266;

    // 0x1814ba56e: imul rsi, r15
    rsi = t267;

    // 0x1814ba572: mov rax, r8
    rax = v13257;

    // 0x1814ba575: imul rax, r15
    rax = t268;

    // 0x1814ba579: mov r8, rax
    r8 = v13342;

    // 0x1814ba57c: mov rbx, rax
    rbx = v13342;

    // 0x1814ba57f: mov rax, rdi
    rax = v13253;

    // 0x1814ba582: add r8, rdi
    r8 = v13346;

    // 0x1814ba585: mov rdi, rsi
    rdi = v13336;

    // 0x1814ba588: adc rdi, rdx
    rdi = t269;

    // 0x1814ba58b: mov r12, qword ptr [rbp - 0xb8]
    r12 = v9929;

    // 0x1814ba595: mov r15, r14
    r15 = v13195;

    // 0x1814ba598: sub r15, rax
    r15 = v13379;

    // 0x1814ba59b: mov rax, r13
    rax = v13199;

    // 0x1814ba59e: sbb rax, rdx
    rax = t270;

    // 0x1814ba5a3: mov r14, rbx
    r14 = v13348;

    // 0x1814ba5a6: neg r14
    r14 = t271;

    // 0x1814ba5a9: sbb rdx, rsi
    rdx = t272;

    // 0x1814ba5ac: sub r15, rbx
    r15 = t273;

    // 0x1814ba5af: sbb rax, rsi
    rax = t274;

    // 0x1814ba5ba: add r8, r15
    r8 = v13352;

    // 0x1814ba5bd: adc rdi, rax
    rdi = t275;

    // 0x1814ba5d1: mov r9, qword ptr [rbp - 0xe0]
    r9 = v11994;

    // 0x1814ba5db: sub r14, r15
    r14 = v13408;

    // 0x1814ba5de: sbb rdx, rax
    rdx = t276;

    // 0x1814ba5e9: mov r15, r9
    r15 = v13484;

    // 0x1814ba5ec: add r14, r8
    r14 = v13448;

    // 0x1814ba5ef: adc rdx, rdi
    rdx = t277;

    // 0x1814ba5f2: mov rsi, qword ptr [rbp - 0x98]
    rsi = v8710;

    // 0x1814ba5f9: mov rax, qword ptr [rbp - 0xd8]
    rax = v12572;

    // 0x1814ba600: sub rsi, rax
    rsi = t278;

    // 0x1814ba603: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t279;

    // 0x1814ba60b: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11907;

    // 0x1814ba612: sub rdi, rax
    rdi = t278;

    // 0x1814ba615: add rax, rsi
    rax = t280;

    // 0x1814ba618: sub rdi, rsi
    rdi = t281;

    // 0x1814ba61b: mov rsi, r11
    rsi = v13243;

    // 0x1814ba61e: or rsi, qword ptr [rbp - 0x10]
    rsi = v11863;

    // 0x1814ba626: add rdi, rax
    rdi = v13559;

    // 0x1814ba629: mov r9, rdi
    r9 = v13588;

    // 0x1814ba62c: mov rdi, qword ptr [rbp - 0x150]
    rdi = v9450;

    // 0x1814ba633: sub rdi, r13
    rdi = t282;

    // 0x1814ba636: mov r8, qword ptr [rbp - 0x158]
    r8 = v9437;

    // 0x1814ba63d: sbb r8, 0
    r8 = t283;

    // 0x1814ba647: mov rbx, qword ptr [rbp - 0x80]
    rbx = v12450;

    // 0x1814ba657: mov r12, rbx
    r12 = v13638;

    // 0x1814ba65a: mov rax, qword ptr [rbp - 0x100]
    rax = v11526;

    // 0x1814ba661: or rax, qword ptr [rbp - 0x110]
    rax = t284;

    // 0x1814ba668: or rax, qword ptr [rbp - 0x108]
    rax = t285;

    // 0x1814ba66f: mov rax, qword ptr [rbp - 0x130]
    rax = v8054;

    // 0x1814ba676: mov rbx, qword ptr [rbp - 0x28]
    rbx = v12287;

    // 0x1814ba67d: mov rbx, qword ptr [rbp - 0x88]
    rbx = v12839;

    // 0x1814ba688: mov rbx, qword ptr [rbp - 0x90]
    rbx = v13039;

    // 0x1814ba69a: mov r10, qword ptr [rbp - 0x68]
    r10 = v12552;

    // 0x1814ba6c1: mov r10, rax
    r10 = v13663;

    // 0x1814ba6c4: setne al
    rax = t286;

    // 0x1814ba6c9: or cl, al
    rcx = t287;

    // 0x1814ba6cb: movzx eax, cl
    rax = t288;

    // 0x1814ba6d4: mov rcx, r8
    rcx = v13610;

    // 0x1814ba6db: mov rdx, rdi
    rdx = v13600;

    // 0x1814ba6e2: add rdx, r13
    rdx = v13199;

    // 0x1814ba6e5: adc rcx, 0
    rcx = t289;

    // 0x1814ba6f7: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10648;

    // 0x1814ba6fe: mov rcx, qword ptr [rbp - 0x118]
    rcx = v11038;

    // 0x1814ba715: mov rdi, qword ptr [rbp - 0x30]
    rdi = v10963;

    // 0x1814ba71d: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v12175;

    // 0x1814ba727: sub rcx, rax
    rcx = v13883;

    // 0x1814ba72a: mov rsi, rcx
    rsi = v13891;

    // 0x1814ba741: add rdx, rax
    rdx = v13911;

    // 0x1814ba755: add rax, rcx
    rax = v13929;

    // 0x1814ba778: add rax, rcx
    rax = v13966;

    // 0x1814ba77b: imul rax, qword ptr [rbp - 0x20]
    rax = v13968;

    // 0x1814ba794: sub rcx, rdx
    rcx = v13980;

    // 0x1814ba7a4: imul rsi, qword ptr [rbp - 0x58]
    rsi = v14012;

    // 0x1814ba7b9: imul rdi, qword ptr [rbp - 0x50]
    rdi = t290;

    // 0x1814ba7be: sub rcx, rdi
    rcx = t291;

    // 0x1814ba7cb: add r8, rcx
    r8 = t292;

    // 0x1814ba7d3: sub rcx, r8
    rcx = v14046;

    // 0x1814ba7e0: add r9, rcx
    r9 = t293;

    // 0x1814ba7ee: add rax, rdx
    rax = v14090;

    // 0x1814ba7f4: add rax, rdi
    rax = t294;

    // 0x1814ba7f7: add rax, r8
    rax = v14114;

    // 0x1814ba7fa: add rax, r9
    rax = v14122;

    // 0x1814ba807: add rcx, rax
    rcx = t295;

    // 0x1814ba80a: add rcx, qword ptr [rbp - 0x28]
    rcx = t296;

    // 0x1814ba80e: mov r12, r10
    r12 = v13772;

    // 0x1814ba818: pop rbp
    rbp = v8670;

    // 0x1803edc25: mov rsp, r12
    rsp = v14156;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v13678;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v13691;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v13187;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v13715;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v13245;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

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
    rsi = v2058;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = t297;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v13596;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = t298;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x180185a9d: mov rsi, rdx
    rsi = v14200;

    // 0x180185aa0: mov rbx, rcx
    rbx = v14198;

    // 0x180185aad: mov rdx, rcx
    rdx = v14198;

    // 0x180185ab0: imul rdx, rax
    rdx = t299;

    // 0x180185ab4: mov r15, rdx
    r15 = v14352;

    // 0x180185ab7: shr r15, 0x20
    r15 = t300;

    // 0x180185abb: mov rcx, rdx
    rcx = v14352;

    // 0x180185abe: shr rcx, 0x3c
    rcx = t301;

    // 0x180185ac2: shr r15, cl
    r15 = t302;

    // 0x180185ac5: xor r15, rdx
    r15 = t303;

    // 0x180185ac8: imul r15, rax
    r15 = t304;

    // 0x180185acc: xor r15, rbx
    r15 = t305;

    // 0x180185ad9: imul rax, r15
    rax = t306;

    // 0x180185ae4: neg rax
    rax = t307;

    // 0x180185ae7: mov rdi, qword ptr [rcx + rax]
    rdi = 0x0;

    // 0x180185af5: imul rax, r15
    rax = t308;

    // 0x180185b00: neg rax
    rax = t309;

    // 0x180185b03: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x180185b11: imul rax, r15
    rax = t310;

    // 0x180185b1c: neg rax
    rax = t311;

    // 0x180185b1f: mov r14, qword ptr [rdx + rax]
    r14 = 0x0;

    // 0x180185b2d: imul rax, r15
    rax = t312;

    // 0x180185b38: neg rax
    rax = t313;

    // 0x180185b3b: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x180185b49: imul rax, r15
    rax = t314;

    // 0x180185b57: xor r8, rbx
    r8 = t315;

    // 0x180185b5a: xor r8, rax
    r8 = t316;

    // 0x180185b67: imul rax, r15
    rax = t317;

    // 0x180185b72: sub r9, rax
    r9 = t318;

    // 0x180185b75: call r9
    rsp = 0x7fff001fef98;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t319;
    *(uint8_t*)0x7fff001fee4e = t320;
    *(uint8_t*)0x7fff001fee4d = t321;
    *(uint8_t*)0x7fff001fee4c = t322;
    *(uint8_t*)0x7fff001fee4b = t323;
    *(uint8_t*)0x7fff001fee4a = t324;
    *(uint8_t*)0x7fff001fee49 = t325;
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
    *(uint8_t*)0x7fff001fee7f = t326;
    *(uint8_t*)0x7fff001fee7e = t327;
    *(uint8_t*)0x7fff001fee7d = t328;
    *(uint8_t*)0x7fff001fee7c = t329;
    *(uint8_t*)0x7fff001fee7b = t330;
    *(uint8_t*)0x7fff001fee7a = t331;
    *(uint8_t*)0x7fff001fee79 = t332;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t333;
    *(uint8_t*)0x7fff001fee26 = t334;
    *(uint8_t*)0x7fff001fee25 = t335;
    *(uint8_t*)0x7fff001fee24 = t336;
    *(uint8_t*)0x7fff001fee23 = t337;
    *(uint8_t*)0x7fff001fee22 = t338;
    *(uint8_t*)0x7fff001fee21 = t339;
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
    *(uint8_t*)0x7fff001feebf = t340;
    *(uint8_t*)0x7fff001feebe = t341;
    *(uint8_t*)0x7fff001feebd = t342;
    *(uint8_t*)0x7fff001feebc = t343;
    *(uint8_t*)0x7fff001feebb = t344;
    *(uint8_t*)0x7fff001feeba = t345;
    *(uint8_t*)0x7fff001feeb9 = t346;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t347;
    *(uint8_t*)0x7fff001feec6 = t348;
    *(uint8_t*)0x7fff001feec5 = t349;
    *(uint8_t*)0x7fff001feec4 = t350;
    *(uint8_t*)0x7fff001feec3 = t351;
    *(uint8_t*)0x7fff001feec2 = t352;
    *(uint8_t*)0x7fff001feec1 = t353;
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
    *(uint8_t*)0x7fff001feee7 = t354;
    *(uint8_t*)0x7fff001feee6 = t355;
    *(uint8_t*)0x7fff001feee5 = t356;
    *(uint8_t*)0x7fff001feee4 = t357;
    *(uint8_t*)0x7fff001feee3 = t358;
    *(uint8_t*)0x7fff001feee2 = t359;
    *(uint8_t*)0x7fff001feee1 = t360;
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
    *(uint8_t*)0x7fff001feeff = t361;
    *(uint8_t*)0x7fff001feefe = t362;
    *(uint8_t*)0x7fff001feefd = t363;
    *(uint8_t*)0x7fff001feefc = t364;
    *(uint8_t*)0x7fff001feefb = t365;
    *(uint8_t*)0x7fff001feefa = t366;
    *(uint8_t*)0x7fff001feef9 = t367;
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
    *(uint8_t*)0x7fff001fef0f = t368;
    *(uint8_t*)0x7fff001fef0e = t369;
    *(uint8_t*)0x7fff001fef0d = t370;
    *(uint8_t*)0x7fff001fef0c = t371;
    *(uint8_t*)0x7fff001fef0b = t372;
    *(uint8_t*)0x7fff001fef0a = t373;
    *(uint8_t*)0x7fff001fef09 = t374;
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
    *(uint8_t*)0x7fff001fef37 = t375;
    *(uint8_t*)0x7fff001fef36 = t376;
    *(uint8_t*)0x7fff001fef35 = t377;
    *(uint8_t*)0x7fff001fef34 = t378;
    *(uint8_t*)0x7fff001fef33 = t379;
    *(uint8_t*)0x7fff001fef32 = t380;
    *(uint8_t*)0x7fff001fef31 = t381;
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
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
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
    *(uint8_t*)0x7fff001fef7f = t389;
    *(uint8_t*)0x7fff001fef7e = t390;
    *(uint8_t*)0x7fff001fef7d = t391;
    *(uint8_t*)0x7fff001fef7c = t392;
    *(uint8_t*)0x7fff001fef7b = t393;
    *(uint8_t*)0x7fff001fef7a = t394;
    *(uint8_t*)0x7fff001fef79 = t395;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t396;
    *(uint8_t*)0x7fff001fefbe = t397;
    *(uint8_t*)0x7fff001fefbd = t398;
    *(uint8_t*)0x7fff001fefbc = t399;
    *(uint8_t*)0x7fff001fefbb = t400;
    *(uint8_t*)0x7fff001fefba = t401;
    *(uint8_t*)0x7fff001fefb9 = t402;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x180407ed0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180b1b182: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180b1b193: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180d8a1ec: push rbp
    *(uint8_t*)0x7fff001fee37 = t396;
    *(uint8_t*)0x7fff001fee36 = t397;
    *(uint8_t*)0x7fff001fee35 = t398;
    *(uint8_t*)0x7fff001fee34 = t399;
    *(uint8_t*)0x7fff001fee33 = t400;
    *(uint8_t*)0x7fff001fee32 = t401;
    *(uint8_t*)0x7fff001fee31 = t402;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180d8a21b: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x75cab46dbab63a45;

    // 0x180d8a22e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x75cab46dbab63a46;

    // 0x180d8a234: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v2837;

    // 0x180d8a23f: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v2850;

    // 0x180d8a24d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x477ccf94dc24bf0f;

    // 0x180d8a260: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x477ccf94dc24bf10;

    // 0x180d8a263: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v2794;

    // 0x180d8a26d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2909;

    // 0x180d8a287: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2937;

    // 0x180d8a28d: cmp r10d, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a2a8: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v2992;

    // 0x180d8a2af: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a306: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x180d8a3e3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xca4771f7fdfc18dd;

    // 0x180d8a3f1: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3395;

    // 0x180d8a424: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x1b1dc9fda9d84448;

    // 0x180d8a42b: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v3468;

    // 0x180d8a469: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3536;

    // 0x180d8a47a: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180d8a484: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3580;

    // 0x180d8a494: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180d8a497: cmp r9d, esi
    *(bytes<0>*)<sym> = 0x8;

    // 0x180d8a4b2: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3661;

    // 0x180d8a4b6: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a4bf: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v3695;

    // 0x180d8a4ca: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = t403;
    *(uint8_t*)0x7fff001fed0e = t404;
    *(uint8_t*)0x7fff001fed0d = t405;
    *(uint8_t*)0x7fff001fed0c = t406;
    *(uint8_t*)0x7fff001fed0b = t407;
    *(uint8_t*)0x7fff001fed0a = t408;
    *(uint8_t*)0x7fff001fed09 = t409;
    *(uint64_t*)0x7fff001fed08 = v3708;

    // 0x180d8a4d5: mov qword ptr [rbp - 0xb8], r11
    *(uint64_t*)0x7fff001fed78 = v3721;

    // 0x180d8a4e0: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t410;
    *(uint8_t*)0x7fff001fed26 = t411;
    *(uint8_t*)0x7fff001fed25 = t412;
    *(uint8_t*)0x7fff001fed24 = t413;
    *(uint8_t*)0x7fff001fed23 = t414;
    *(uint8_t*)0x7fff001fed22 = t415;
    *(uint8_t*)0x7fff001fed21 = t416;
    *(uint64_t*)0x7fff001fed20 = v3734;

    // 0x180d8a4ee: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t417;
    *(uint8_t*)0x7fff001fed16 = t418;
    *(uint8_t*)0x7fff001fed15 = t419;
    *(uint8_t*)0x7fff001fed14 = t420;
    *(uint8_t*)0x7fff001fed13 = t421;
    *(uint8_t*)0x7fff001fed12 = t422;
    *(uint8_t*)0x7fff001fed11 = t423;
    *(uint64_t*)0x7fff001fed10 = v3747;

    // 0x180d8a4fc: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t424;
    *(uint8_t*)0x7fff001fee1e = t425;
    *(uint8_t*)0x7fff001fee1d = t426;
    *(uint8_t*)0x7fff001fee1c = t427;
    *(uint8_t*)0x7fff001fee1b = t428;
    *(uint8_t*)0x7fff001fee1a = t429;
    *(uint8_t*)0x7fff001fee19 = t430;
    *(uint64_t*)0x7fff001fee18 = v3760;

    // 0x180d8a507: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t431;
    *(uint8_t*)0x7fff001fedee = t432;
    *(uint8_t*)0x7fff001feded = t433;
    *(uint8_t*)0x7fff001fedec = t434;
    *(uint8_t*)0x7fff001fedeb = t435;
    *(uint8_t*)0x7fff001fedea = t436;
    *(uint8_t*)0x7fff001fede9 = t437;
    *(uint64_t*)0x7fff001fede8 = v3773;

    // 0x180d8a512: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t438;
    *(uint8_t*)0x7fff001fed1e = t439;
    *(uint8_t*)0x7fff001fed1d = t440;
    *(uint8_t*)0x7fff001fed1c = t441;
    *(uint8_t*)0x7fff001fed1b = t442;
    *(uint8_t*)0x7fff001fed1a = t443;
    *(uint8_t*)0x7fff001fed19 = t444;
    *(uint64_t*)0x7fff001fed18 = v3786;

    // 0x180d8a520: mov qword ptr [rbp - 0x138], r13
    *(uint64_t*)0x7fff001fecf8 = v3799;

    // 0x180d8a52e: mov qword ptr [rbp - 0x130], r13
    *(uint64_t*)0x7fff001fed00 = v3812;

    // 0x180d8a53c: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v3825;

    // 0x180d8a54a: mov qword ptr [rbp - 0x140], r13
    *(uint64_t*)0x7fff001fecf0 = v3838;

    // 0x180d8a551: mov qword ptr [r14 + r8], r12
    *(uint8_t*)0x7fff001fed57 = t445;
    *(uint8_t*)0x7fff001fed56 = t446;
    *(uint8_t*)0x7fff001fed55 = t447;
    *(uint8_t*)0x7fff001fed54 = t448;
    *(uint8_t*)0x7fff001fed53 = t449;
    *(uint8_t*)0x7fff001fed52 = t450;
    *(uint8_t*)0x7fff001fed51 = t451;
    *(uint64_t*)0x7fff001fed50 = v3519;

    // 0x180d8a5dd: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v4013;

    // 0x180d8a600: mov qword ptr [r8 + rax], r11
    *(uint64_t*)0x7fff001fed50 = v4060;

    // 0x180d8a615: cmp r8d, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a632: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a691: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v4238;

    // 0x180d8a6b4: cmp r8d, 0x1c
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a6cd: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a71d: mov dword ptr [r11 + r8], r9d
    *(uint32_t*)0x7fff001fed50 = 0x124b1508;

    // 0x180d8a724: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v3936;

    // 0x180d8a73a: cmp r9d, 0x28
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a753: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a7c8: sub r14d, r11d
    *(bytes<0>*)<sym> = t452;

    // 0x180d8a7cb: add r14d, 0xe5881527
    *(bytes<0>*)<sym> = t453;

    // 0x180d8a7d9: add r11d, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x180d8a7dc: add r11d, 0x1a77ead9
    *(bytes<0>*)<sym> = t455;

    // 0x180d8a7ea: mov dword ptr [r9 + r8], r11d
    *(uint8_t*)0x27 = t456;
    *(uint8_t*)0x26 = t457;
    *(uint8_t*)0x25 = t458;
    *(uint8_t*)0x24 = t459;
    *(uint32_t*)0x24 = v4690;

    // 0x180d8a801: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x10;

    // 0x180d8a81c: cmp r11d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a87a: cmp r10d, 0x10
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a897: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a8c0: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v4963;

    // 0x180d8a903: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v5054;

    // 0x180d8a917: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v5075;

    // 0x180d8a962: mov qword ptr [r9 + r8], r12
    *(uint64_t*)0x7fff001fed50 = v5157;

    // 0x180d8a96d: cmp eax, r13d
    *(bytes<0>*)<sym> = 0x18;

    // 0x180d8a97f: cmp ecx, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8a9af: mov word ptr [rcx + rax], r11w
    *(uint8_t*)0x7fff001fed51 = t460;
    *(uint16_t*)0x7fff001fed50 = t461;

    // 0x180d8a9f4: cmp r15d, 0x20
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8aa10: test edx, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d8aaae: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t462;
    *(uint8_t*)0x7fff001fee1e = t463;
    *(uint8_t*)0x7fff001fee1d = t464;
    *(uint8_t*)0x7fff001fee1c = t465;
    *(uint8_t*)0x7fff001fee1b = t466;
    *(uint8_t*)0x7fff001fee1a = t467;
    *(uint8_t*)0x7fff001fee19 = t468;
    *(uint64_t*)0x7fff001fee18 = v5605;

    // 0x180d8aad1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5648;

    // 0x180d8abc0: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v5938;

    // 0x180d8ac17: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xf63452bc2d3c688;

    // 0x180d8ac57: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v6126;

    // 0x180d8ace9: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v6305;

    // 0x180d8ad46: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5458492746d08e23;

    // 0x180d8ad5b: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v6433;

    // 0x180d8ad91: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v6508;

    // 0x180d8ae86: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6790;

    // 0x180d8ae91: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v6807;

    // 0x180d8aedb: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v6898;

    // 0x180d8aeed: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v6922;

    // 0x180d8af29: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v6614;

    // 0x180d8af33: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v6803;

    // 0x180d8afd7: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7218;

    // 0x180d8afee: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xb574ac6157272f8b;

    // 0x180d8aff4: mov dword ptr [rbp - 0x1c], ebx
    *(uint32_t*)0x7fff001fee14 = 0x0;

    // 0x180d8b03d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xe1b62c381f824c4f;

    // 0x180d8b045: mov dword ptr [rbp - 0x8c], edx
    *(uint32_t*)0x7fff001feda4 = 0x0;

    // 0x180d8b084: mov qword ptr [rcx + r15], rdi
    *(uint8_t*)0x7fff001fed57 = t469;
    *(uint8_t*)0x7fff001fed56 = t470;
    *(uint8_t*)0x7fff001fed55 = t471;
    *(uint8_t*)0x7fff001fed54 = t472;
    *(uint8_t*)0x7fff001fed53 = t473;
    *(uint8_t*)0x7fff001fed52 = t474;
    *(uint8_t*)0x7fff001fed51 = t475;
    *(uint64_t*)0x7fff001fed50 = v7417;

    // 0x180d8b09e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x8157e22c3527e69f;

    // 0x180d8b11f: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v7483;

    // 0x180d8b126: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v7632;

    // 0x180d8b261: movdqu xmmword ptr [r9 + r12], xmm0
    *(uint128_t*)0x7fff001fed50 = 0x10;

    // 0x180d8b296: mov qword ptr [r12], r8
    *(uint64_t*)0x7fff001fee40 = v8056;

    // 0x180d8b29a: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t476;
    *(uint8_t*)0x7fff001feebe = t477;
    *(uint8_t*)0x7fff001feebd = t478;
    *(uint8_t*)0x7fff001feebc = t479;
    *(uint8_t*)0x7fff001feebb = t480;
    *(uint8_t*)0x7fff001feeba = t481;
    *(uint8_t*)0x7fff001feeb9 = t482;
    *(uint64_t*)0x7fff001feeb8 = v7833;

    // 0x180d8b29f: mov qword ptr [r12 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t483;
    *(uint8_t*)0x7fff001feec6 = t484;
    *(uint8_t*)0x7fff001feec5 = t485;
    *(uint8_t*)0x7fff001feec4 = t486;
    *(uint8_t*)0x7fff001feec3 = t487;
    *(uint8_t*)0x7fff001feec2 = t488;
    *(uint8_t*)0x7fff001feec1 = t489;
    *(uint64_t*)0x7fff001feec0 = v7945;

    // 0x180d8b2cb: mov qword ptr [r12 + 0x148], rdx
    *(uint64_t*)0x7fff001fef88 = v8144;

    // 0x180d8b2d3: mov qword ptr [r12 + 0x140], rax
    *(uint64_t*)0x7fff001fef80 = v8136;

    // 0x180d8b31d: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8264;

    // 0x180d8b349: mov qword ptr [r12 + 0x188], rax
    *(uint64_t*)0x7fff001fefc8 = v8319;

    // 0x180d8b351: mov qword ptr [r12 + 0x180], rdx
    *(uint64_t*)0x7fff001fefc0 = v8311;

    // 0x180d8b3bd: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8433;

    // 0x1814b9696: push rbp
    *(uint8_t*)0x7fff001fee37 = t490;
    *(uint8_t*)0x7fff001fee36 = t491;
    *(uint8_t*)0x7fff001fee35 = t492;
    *(uint8_t*)0x7fff001fee34 = t493;
    *(uint8_t*)0x7fff001fee33 = t494;
    *(uint8_t*)0x7fff001fee32 = t495;
    *(uint8_t*)0x7fff001fee31 = t496;
    *(uint64_t*)0x7fff001fee30 = v8670;

    // 0x1814b96a9: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t497;
    *(uint8_t*)0x7fff001fedf6 = t498;
    *(uint8_t*)0x7fff001fedf5 = t499;
    *(uint8_t*)0x7fff001fedf4 = t500;
    *(uint8_t*)0x7fff001fedf3 = t501;
    *(uint8_t*)0x7fff001fedf2 = t502;
    *(uint8_t*)0x7fff001fedf1 = t503;
    *(uint64_t*)0x7fff001fedf0 = v8697;

    // 0x1814b96d6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x34dbb652430c4ceb;

    // 0x1814b96dc: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v8740;

    // 0x1814b96ef: cmp r15, rax
    *(bytes<0>*)<sym> = 0x34dbb652430c4cec;

    // 0x1814b96ff: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v8774;

    // 0x1814b97cf: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v8901;

    // 0x1814b97f5: mov qword ptr [rbp - 0x98], r14
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8710;

    // 0x1814b982b: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x94fcdbcb594ac404;

    // 0x1814b983b: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9167;

    // 0x1814b987f: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x7f;
    *(uint8_t*)0x7fff001fecd2 = 0xff;
    *(uint8_t*)0x7fff001fecd1 = 0xb6;
    *(uint64_t*)0x7fff001fecd0 = v9231;

    // 0x1814b9899: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x173315aa1820f11d;

    // 0x1814b989f: mov dword ptr [rbp - 0xac], edx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x1814b98b1: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x173315aa1820f11e;

    // 0x1814b98c4: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x92;
    *(uint8_t*)0x7fff001fed66 = 0x8f;
    *(uint8_t*)0x7fff001fed65 = 0x2;
    *(uint8_t*)0x7fff001fed64 = 0xd1;
    *(uint8_t*)0x7fff001fed63 = 0xcd;
    *(uint8_t*)0x7fff001fed62 = 0x9b;
    *(uint8_t*)0x7fff001fed61 = 0xa7;
    *(uint64_t*)0x7fff001fed60 = v9303;

    // 0x1814b98d0: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v9316;

    // 0x1814b98d9: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t518;
    *(uint8_t*)0x7fff001feda6 = t519;
    *(uint8_t*)0x7fff001feda5 = t520;
    *(uint8_t*)0x7fff001feda4 = t521;
    *(uint8_t*)0x7fff001feda3 = t522;
    *(uint8_t*)0x7fff001feda2 = t523;
    *(uint8_t*)0x7fff001feda1 = t524;
    *(uint64_t*)0x7fff001feda0 = v9329;

    // 0x1814b98e8: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t525;
    *(uint8_t*)0x7fff001fedae = t526;
    *(uint8_t*)0x7fff001fedad = t527;
    *(uint8_t*)0x7fff001fedac = t528;
    *(uint8_t*)0x7fff001fedab = t529;
    *(uint8_t*)0x7fff001fedaa = t530;
    *(uint8_t*)0x7fff001feda9 = t531;
    *(uint64_t*)0x7fff001feda8 = v9342;

    // 0x1814b9907: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v9359;

    // 0x1814b9913: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t532;
    *(uint8_t*)0x7fff001fecfe = t533;
    *(uint8_t*)0x7fff001fecfd = t534;
    *(uint8_t*)0x7fff001fecfc = t535;
    *(uint8_t*)0x7fff001fecfb = t536;
    *(uint8_t*)0x7fff001fecfa = t537;
    *(uint8_t*)0x7fff001fecf9 = t538;
    *(uint64_t*)0x7fff001fecf8 = v9372;

    // 0x1814b9922: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v9385;

    // 0x1814b9931: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9398;

    // 0x1814b9940: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v9411;

    // 0x1814b994c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint64_t*)0x7fff001fede8 = v9424;

    // 0x1814b9958: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9437;

    // 0x1814b9967: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v9450;

    // 0x1814b9978: mov qword ptr [r10 + rdi], r14
    *(uint64_t*)0x7fff001fecc0 = v8710;

    // 0x1814b99b4: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t539;
    *(uint8_t*)0x7fff001fedb6 = t540;
    *(uint8_t*)0x7fff001fedb5 = t541;
    *(uint8_t*)0x7fff001fedb4 = t542;
    *(uint8_t*)0x7fff001fedb3 = t543;
    *(uint8_t*)0x7fff001fedb2 = t544;
    *(uint8_t*)0x7fff001fedb1 = t545;
    *(uint64_t*)0x7fff001fedb0 = v9355;

    // 0x1814b99d9: mov qword ptr [rax + rbx], rdi
    *(uint8_t*)0x7fff001fecc7 = t546;
    *(uint8_t*)0x7fff001fecc6 = t547;
    *(uint8_t*)0x7fff001fecc5 = t548;
    *(uint8_t*)0x7fff001fecc4 = t549;
    *(uint8_t*)0x7fff001fecc3 = t550;
    *(uint8_t*)0x7fff001fecc2 = t551;
    *(uint8_t*)0x7fff001fecc1 = t552;
    *(uint64_t*)0x7fff001fecc0 = v9578;

    // 0x1814b9a11: mov dword ptr [rdi + rax], r15d
    *(uint32_t*)0x7fff001fecc0 = 0x400;

    // 0x1814b9a49: movups xmmword ptr [rdi + rax], xmm0
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint8_t*)0x7fff001fecc8 = 0x0;
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint128_t*)0x7fff001fecc0 = 0x0;

    // 0x1814b9a70: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v9250;

    // 0x1814b9ad5: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xf57ced9de1a4b4f3;

    // 0x1814b9adb: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1814b9aed: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = 0xa3;
    *(uint8_t*)0x7fff001fedfe = 0xa6;
    *(uint8_t*)0x7fff001fedfd = 0x37;
    *(uint8_t*)0x7fff001fedfc = 0x31;
    *(uint8_t*)0x7fff001fedfb = 0x95;
    *(uint8_t*)0x7fff001fedfa = 0x5a;
    *(uint8_t*)0x7fff001fedf9 = 0xc1;
    *(uint64_t*)0x7fff001fedf8 = v9205;

    // 0x1814b9af1: cmp r13, rbx
    *(bytes<0>*)<sym> = 0xf57ced9de1a4b4f4;

    // 0x1814b9b2e: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t553;
    *(uint8_t*)0x7fff001fede6 = t554;
    *(uint8_t*)0x7fff001fede5 = t555;
    *(uint8_t*)0x7fff001fede4 = t556;
    *(uint8_t*)0x7fff001fede3 = t557;
    *(uint8_t*)0x7fff001fede2 = t558;
    *(uint8_t*)0x7fff001fede1 = t559;
    *(uint64_t*)0x7fff001fede0 = v10010;

    // 0x1814b9b32: lea r8d, [r14 + 0x10]
    *(bytes<0>*)<sym> = t560;

    // 0x1814b9b39: and eax, 0x1fffffff
    *(bytes<0>*)<sym> = t561;

    // 0x1814b9b4a: cmp eax, 0x10
    *(bytes<0>*)<sym> = t562;

    // 0x1814b9b50: add r10d, ebx
    *(bytes<0>*)<sym> = t563;

    // 0x1814b9b64: test r10d, 0x1fffffff
    *(bytes<0>*)<sym> = t564;

    // 0x1814b9b82: movzx eax, bl
    *(bytes<0>*)<sym> = t565;
    *(bytes<0>*)<sym> = t566;

    // 0x1814b9b8c: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = t567;
    *(uint8_t*)0x7fff001fed6e = t568;
    *(uint8_t*)0x7fff001fed6d = t569;
    *(uint8_t*)0x7fff001fed6c = t570;
    *(uint8_t*)0x7fff001fed6b = t571;
    *(uint8_t*)0x7fff001fed6a = t572;
    *(uint8_t*)0x7fff001fed69 = t573;
    *(uint64_t*)0x7fff001fed68 = v10148;

    // 0x1814b9ba4: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9299;

    // 0x1814b9bb9: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xee;
    *(uint64_t*)0x7fff001fed00 = v8054;

    // 0x1814b9bcb: mov r10d, ecx
    *(bytes<0>*)<sym> = t574;

    // 0x1814b9bce: and r10d, ebx
    *(bytes<0>*)<sym> = t575;

    // 0x1814b9bd1: and r8d, ebx
    *(bytes<0>*)<sym> = t576;

    // 0x1814b9bde: mov ecx, eax
    *(bytes<0>*)<sym> = t577;

    // 0x1814b9be0: and ecx, ebx
    *(bytes<0>*)<sym> = t578;

    // 0x1814b9be2: cmp r8d, r10d
    *(bytes<0>*)<sym> = t579;

    // 0x1814b9be5: adc eax, 0
    *(bytes<0>*)<sym> = t580;

    // 0x1814b9be8: and ebx, eax
    *(bytes<0>*)<sym> = t581;

    // 0x1814b9bf8: cmp ebx, ecx
    *(bytes<0>*)<sym> = t582;

    // 0x1814b9c0b: movzx eax, ax
    *(bytes<0>*)<sym> = t583;
    *(bytes<0>*)<sym> = t584;

    // 0x1814b9c15: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = t585;
    *(uint8_t*)0x7fff001fed16 = t586;
    *(uint8_t*)0x7fff001fed15 = t587;
    *(uint8_t*)0x7fff001fed14 = t588;
    *(uint8_t*)0x7fff001fed13 = t589;
    *(uint8_t*)0x7fff001fed12 = t590;
    *(uint8_t*)0x7fff001fed11 = t591;
    *(uint64_t*)0x7fff001fed10 = v10365;

    // 0x1814b9c40: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9929;

    // 0x1814b9cb8: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t592;
    *(uint8_t*)0x7fff001fee1e = t593;
    *(uint8_t*)0x7fff001fee1d = t594;
    *(uint8_t*)0x7fff001fee1c = t595;
    *(uint8_t*)0x7fff001fee1b = t596;
    *(uint8_t*)0x7fff001fee1a = t597;
    *(uint8_t*)0x7fff001fee19 = t598;
    *(uint64_t*)0x7fff001fee18 = v10553;

    // 0x1814b9cfc: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0xa2;
    *(uint8_t*)0x7fff001fed0e = 0x18;
    *(uint8_t*)0x7fff001fed0d = 0xdf;
    *(uint8_t*)0x7fff001fed0c = 0x1c;
    *(uint8_t*)0x7fff001fed0b = 0x32;
    *(uint8_t*)0x7fff001fed0a = 0x3c;
    *(uint8_t*)0x7fff001fed09 = 0x9c;
    *(uint64_t*)0x7fff001fed08 = v10648;

    // 0x1814b9db4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10854;

    // 0x1814b9dff: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x188c15f4e44f4159;

    // 0x1814b9e13: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10963;

    // 0x1814b9e49: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x2d;
    *(uint8_t*)0x7fff001fed1e = 0x52;
    *(uint8_t*)0x7fff001fed1d = 0xff;
    *(uint8_t*)0x7fff001fed1c = 0x82;
    *(uint8_t*)0x7fff001fed1b = 0xf9;
    *(uint8_t*)0x7fff001fed1a = 0x84;
    *(uint8_t*)0x7fff001fed19 = 0x8c;
    *(uint64_t*)0x7fff001fed18 = v11038;

    // 0x1814b9e9f: mov ecx, edx
    *(bytes<0>*)<sym> = t599;

    // 0x1814b9ece: mov ecx, edx
    *(bytes<0>*)<sym> = t600;

    // 0x1814b9ef7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11250;

    // 0x1814b9f11: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = t601;
    *(uint8_t*)0x7fff001fed26 = t602;
    *(uint8_t*)0x7fff001fed25 = t603;
    *(uint8_t*)0x7fff001fed24 = t604;
    *(uint8_t*)0x7fff001fed23 = t605;
    *(uint8_t*)0x7fff001fed22 = t606;
    *(uint8_t*)0x7fff001fed21 = t607;
    *(uint64_t*)0x7fff001fed20 = v11283;

    // 0x1814b9f1e: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11301;

    // 0x1814b9f48: mov ecx, edx
    *(bytes<0>*)<sym> = t608;

    // 0x1814b9f4d: movq xmm0, rbx
    *(bytes<0>*)<sym> = t609;

    // 0x1814b9f52: movq xmm1, r8
    *(bytes<0>*)<sym> = t610;

    // 0x1814b9f6e: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t611;
    *(uint8_t*)0x7fff001fed2e = t612;
    *(uint8_t*)0x7fff001fed2d = t613;
    *(uint8_t*)0x7fff001fed2c = t614;
    *(uint8_t*)0x7fff001fed2b = t615;
    *(uint8_t*)0x7fff001fed2a = t616;
    *(uint8_t*)0x7fff001fed29 = t617;
    *(uint64_t*)0x7fff001fed28 = v11387;

    // 0x1814b9f75: punpcklqdq xmm1, xmm0
    *(bytes<0>*)<sym> = t618;

    // 0x1814b9f7c: mov byte ptr [rbp - 2], bl
    *(uint8_t*)0x7fff001fee2e = t619;
    *(uint8_t*)0x7fff001fee2e = t619;

    // 0x1814b9fa2: mov ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x1814b9fb5: movdqu xmmword ptr [rcx + rdx], xmm1
    *(uint8_t*)0x7fff001ff08f = t621;
    *(uint8_t*)0x7fff001ff08e = t622;
    *(uint8_t*)0x7fff001ff08d = t623;
    *(uint8_t*)0x7fff001ff08c = t624;
    *(uint8_t*)0x7fff001ff08b = t625;
    *(uint8_t*)0x7fff001ff08a = t626;
    *(uint8_t*)0x7fff001ff089 = t627;
    *(uint8_t*)0x7fff001ff088 = t628;
    *(uint8_t*)0x7fff001ff087 = t629;
    *(uint8_t*)0x7fff001ff086 = t630;
    *(uint8_t*)0x7fff001ff085 = t631;
    *(uint8_t*)0x7fff001ff084 = t632;
    *(uint8_t*)0x7fff001ff083 = t633;
    *(uint8_t*)0x7fff001ff082 = t634;
    *(uint8_t*)0x7fff001ff081 = t635;
    *(uint128_t*)0x7fff001ff080 = v11405;

    // 0x1814b9fc1: mov r8d, edi
    *(bytes<0>*)<sym> = t636;

    // 0x1814b9fdc: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t637;
    *(uint8_t*)0x7fff001fed36 = t638;
    *(uint8_t*)0x7fff001fed35 = t639;
    *(uint8_t*)0x7fff001fed34 = t640;
    *(uint8_t*)0x7fff001fed33 = t641;
    *(uint8_t*)0x7fff001fed32 = t642;
    *(uint8_t*)0x7fff001fed31 = t643;
    *(uint64_t*)0x7fff001fed30 = v11526;

    // 0x1814b9fe6: mov dword ptr [rbp - 0x48], edx
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint32_t*)0x7fff001fede8 = t644;

    // 0x1814ba009: mov ecx, edx
    *(bytes<0>*)<sym> = t645;

    // 0x1814ba01b: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v11088;

    // 0x1814ba025: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v11263;

    // 0x1814ba0ba: movzx ecx, r8b
    *(bytes<0>*)<sym> = t646;
    *(bytes<0>*)<sym> = t647;

    // 0x1814ba0be: and ecx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t648;

    // 0x1814ba0c1: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t649;
    *(uint8_t*)0x7fff001fede6 = t650;
    *(uint8_t*)0x7fff001fede5 = t651;
    *(uint8_t*)0x7fff001fede4 = t652;
    *(uint8_t*)0x7fff001fede3 = t653;
    *(uint8_t*)0x7fff001fede2 = t654;
    *(uint8_t*)0x7fff001fede1 = t655;
    *(uint64_t*)0x7fff001fede0 = v11810;

    // 0x1814ba0ed: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11863;

    // 0x1814ba102: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x5762bc1b00a7a4b4;

    // 0x1814ba109: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1814ba163: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xebe956d0b2ef0755;

    // 0x1814ba16a: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11994;

    // 0x1814ba17e: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v11907;

    // 0x1814ba1bc: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x16a426004867a2bb;

    // 0x1814ba1c5: mov dword ptr [rbp - 0xa4], edx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x1814ba1fa: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = 0x95;
    *(uint8_t*)0x7fff001fed46 = 0x7f;
    *(uint8_t*)0x7fff001fed45 = 0x86;
    *(uint8_t*)0x7fff001fed44 = 0x8a;
    *(uint8_t*)0x7fff001fed43 = 0xe9;
    *(uint8_t*)0x7fff001fed42 = 0x73;
    *(uint8_t*)0x7fff001fed41 = 0x6d;
    *(uint64_t*)0x7fff001fed40 = v12175;

    // 0x1814ba23d: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v12265;

    // 0x1814ba248: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t656;
    *(uint8_t*)0x7fff001fee0e = t657;
    *(uint8_t*)0x7fff001fee0d = t658;
    *(uint8_t*)0x7fff001fee0c = t659;
    *(uint8_t*)0x7fff001fee0b = t660;
    *(uint8_t*)0x7fff001fee0a = t661;
    *(uint8_t*)0x7fff001fee09 = t662;
    *(uint64_t*)0x7fff001fee08 = v12287;

    // 0x1814ba25d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xad;
    *(uint8_t*)0x7fff001fedc6 = 0xf3;
    *(uint8_t*)0x7fff001fedc5 = 0x1f;
    *(uint8_t*)0x7fff001fedc4 = 0x4d;
    *(uint8_t*)0x7fff001fedc3 = 0x45;
    *(uint8_t*)0x7fff001fedc2 = 0x5d;
    *(uint8_t*)0x7fff001fedc1 = 0x9c;
    *(uint64_t*)0x7fff001fedc0 = v12310;

    // 0x1814ba275: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t663;
    *(uint8_t*)0x7fff001fedbe = t664;
    *(uint8_t*)0x7fff001fedbd = t665;
    *(uint8_t*)0x7fff001fedbc = t666;
    *(uint8_t*)0x7fff001fedbb = t667;
    *(uint8_t*)0x7fff001fedba = t668;
    *(uint8_t*)0x7fff001fedb9 = t669;
    *(uint64_t*)0x7fff001fedb8 = v12340;

    // 0x1814ba2e0: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v12450;

    // 0x1814ba2f8: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = t670;
    *(uint8_t*)0x7fff001fed96 = t671;
    *(uint8_t*)0x7fff001fed95 = t672;
    *(uint8_t*)0x7fff001fed94 = t673;
    *(uint8_t*)0x7fff001fed93 = t674;
    *(uint8_t*)0x7fff001fed92 = t675;
    *(uint8_t*)0x7fff001fed91 = t676;
    *(uint64_t*)0x7fff001fed90 = v12486;

    // 0x1814ba326: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t677;
    *(uint8_t*)0x7fff001fedce = t678;
    *(uint8_t*)0x7fff001fedcd = t679;
    *(uint8_t*)0x7fff001fedcc = t680;
    *(uint8_t*)0x7fff001fedcb = t681;
    *(uint8_t*)0x7fff001fedca = t682;
    *(uint8_t*)0x7fff001fedc9 = t683;
    *(uint64_t*)0x7fff001fedc8 = v12552;

    // 0x1814ba32a: shr edi, cl
    *(bytes<0>*)<sym> = t684;

    // 0x1814ba32c: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = t685;
    *(uint8_t*)0x7fff001fed5e = t686;
    *(uint8_t*)0x7fff001fed5d = t687;
    *(uint8_t*)0x7fff001fed5c = t688;
    *(uint8_t*)0x7fff001fed5b = t689;
    *(uint8_t*)0x7fff001fed5a = t690;
    *(uint8_t*)0x7fff001fed59 = t691;
    *(uint64_t*)0x7fff001fed58 = v12572;

    // 0x1814ba33b: imul eax, edx
    *(bytes<0>*)<sym> = t692;

    // 0x1814ba34d: and eax, ecx
    *(bytes<0>*)<sym> = t693;

    // 0x1814ba407: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t694;
    *(uint8_t*)0x7fff001fedae = t695;
    *(uint8_t*)0x7fff001fedad = t696;
    *(uint8_t*)0x7fff001fedac = t697;
    *(uint8_t*)0x7fff001fedab = t698;
    *(uint8_t*)0x7fff001fedaa = t699;
    *(uint8_t*)0x7fff001feda9 = t700;
    *(uint64_t*)0x7fff001feda8 = v12839;

    // 0x1814ba497: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t701;
    *(uint8_t*)0x7fff001feda6 = t702;
    *(uint8_t*)0x7fff001feda5 = t703;
    *(uint8_t*)0x7fff001feda4 = t704;
    *(uint8_t*)0x7fff001feda3 = t705;
    *(uint8_t*)0x7fff001feda2 = t706;
    *(uint8_t*)0x7fff001feda1 = t707;
    *(uint64_t*)0x7fff001feda0 = v13039;

    // 0x1814ba543: mov eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = t644;

    // 0x1814ba552: movzx eax, al
    *(bytes<0>*)<sym> = t708;
    *(bytes<0>*)<sym> = t709;

    // 0x1814ba55c: and r15d, eax
    *(bytes<0>*)<sym> = t710;

    // 0x1814ba56b: or r15d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x1814ba67a: mov qword ptr [rax], rbx
    *(uint8_t*)0x7fff001fee47 = t712;
    *(uint8_t*)0x7fff001fee46 = t713;
    *(uint8_t*)0x7fff001fee45 = t714;
    *(uint8_t*)0x7fff001fee44 = t715;
    *(uint8_t*)0x7fff001fee43 = t716;
    *(uint8_t*)0x7fff001fee42 = t717;
    *(uint8_t*)0x7fff001fee41 = t718;
    *(uint64_t*)0x7fff001fee40 = v13665;

    // 0x1814ba684: mov qword ptr [rax + 0x38], rbx
    *(uint8_t*)0x7fff001fee7f = t719;
    *(uint8_t*)0x7fff001fee7e = t720;
    *(uint8_t*)0x7fff001fee7d = t721;
    *(uint8_t*)0x7fff001fee7c = t722;
    *(uint8_t*)0x7fff001fee7b = t723;
    *(uint8_t*)0x7fff001fee7a = t724;
    *(uint8_t*)0x7fff001fee79 = t725;
    *(uint64_t*)0x7fff001fee78 = v13678;

    // 0x1814ba68f: mov qword ptr [rax + 0x78], rbx
    *(uint8_t*)0x7fff001feebf = t726;
    *(uint8_t*)0x7fff001feebe = t727;
    *(uint8_t*)0x7fff001feebd = t728;
    *(uint8_t*)0x7fff001feebc = t729;
    *(uint8_t*)0x7fff001feebb = t730;
    *(uint8_t*)0x7fff001feeba = t731;
    *(uint8_t*)0x7fff001feeb9 = t732;
    *(uint64_t*)0x7fff001feeb8 = v13691;

    // 0x1814ba693: mov qword ptr [rax + 0x80], r10
    *(uint8_t*)0x7fff001feec7 = t733;
    *(uint8_t*)0x7fff001feec6 = t734;
    *(uint8_t*)0x7fff001feec5 = t735;
    *(uint8_t*)0x7fff001feec4 = t736;
    *(uint8_t*)0x7fff001feec3 = t737;
    *(uint8_t*)0x7fff001feec2 = t738;
    *(uint8_t*)0x7fff001feec1 = t739;
    *(uint64_t*)0x7fff001feec0 = v13187;

    // 0x1814ba69e: mov qword ptr [rax + 0xa0], r10
    *(uint8_t*)0x7fff001feee7 = t740;
    *(uint8_t*)0x7fff001feee6 = t741;
    *(uint8_t*)0x7fff001feee5 = t742;
    *(uint8_t*)0x7fff001feee4 = t743;
    *(uint8_t*)0x7fff001feee3 = t744;
    *(uint8_t*)0x7fff001feee2 = t745;
    *(uint8_t*)0x7fff001feee1 = t746;
    *(uint64_t*)0x7fff001feee0 = v13715;

    // 0x1814ba6a5: mov qword ptr [rax + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t747;
    *(uint8_t*)0x7fff001feefe = t748;
    *(uint8_t*)0x7fff001feefd = t749;
    *(uint8_t*)0x7fff001feefc = t750;
    *(uint8_t*)0x7fff001feefb = t751;
    *(uint8_t*)0x7fff001feefa = t752;
    *(uint8_t*)0x7fff001feef9 = t753;
    *(uint64_t*)0x7fff001feef8 = v13245;

    // 0x1814ba6ac: mov qword ptr [rax + 0x148], rdx
    *(uint8_t*)0x7fff001fef8f = t754;
    *(uint8_t*)0x7fff001fef8e = t755;
    *(uint8_t*)0x7fff001fef8d = t756;
    *(uint8_t*)0x7fff001fef8c = t757;
    *(uint8_t*)0x7fff001fef8b = t758;
    *(uint8_t*)0x7fff001fef8a = t759;
    *(uint8_t*)0x7fff001fef89 = t760;
    *(uint64_t*)0x7fff001fef88 = v13525;

    // 0x1814ba6b3: mov qword ptr [rax + 0x140], r14
    *(uint8_t*)0x7fff001fef87 = t761;
    *(uint8_t*)0x7fff001fef86 = t762;
    *(uint8_t*)0x7fff001fef85 = t763;
    *(uint8_t*)0x7fff001fef84 = t764;
    *(uint8_t*)0x7fff001fef83 = t765;
    *(uint8_t*)0x7fff001fef82 = t766;
    *(uint8_t*)0x7fff001fef81 = t767;
    *(uint64_t*)0x7fff001fef80 = v13517;

    // 0x1814ba6ba: mov qword ptr [rax + 0x170], r9
    *(uint8_t*)0x7fff001fefb7 = t768;
    *(uint8_t*)0x7fff001fefb6 = t769;
    *(uint8_t*)0x7fff001fefb5 = t770;
    *(uint8_t*)0x7fff001fefb4 = t771;
    *(uint8_t*)0x7fff001fefb3 = t772;
    *(uint8_t*)0x7fff001fefb2 = t773;
    *(uint8_t*)0x7fff001fefb1 = t774;
    *(uint64_t*)0x7fff001fefb0 = v13596;

    // 0x1814ba6cb: movzx eax, cl
    *(bytes<0>*)<sym> = t775;
    *(bytes<0>*)<sym> = t776;

    // 0x1814ba6e9: mov qword ptr [r10 + 0x188], rcx
    *(uint8_t*)0x7fff001fefcf = t777;
    *(uint8_t*)0x7fff001fefce = t778;
    *(uint8_t*)0x7fff001fefcd = t779;
    *(uint8_t*)0x7fff001fefcc = t780;
    *(uint8_t*)0x7fff001fefcb = t781;
    *(uint8_t*)0x7fff001fefca = t782;
    *(uint8_t*)0x7fff001fefc9 = t783;
    *(uint64_t*)0x7fff001fefc8 = v13823;

    // 0x1814ba6f0: mov qword ptr [r10 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = t784;
    *(uint8_t*)0x7fff001fefc6 = t785;
    *(uint8_t*)0x7fff001fefc5 = t786;
    *(uint8_t*)0x7fff001fefc4 = t787;
    *(uint8_t*)0x7fff001fefc3 = t788;
    *(uint8_t*)0x7fff001fefc2 = t789;
    *(uint8_t*)0x7fff001fefc1 = t790;
    *(uint64_t*)0x7fff001fefc0 = v13815;

    // 0x1814ba758: mov qword ptr [r10 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13941;

    // 0x1803edc28: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xdc;
    *(uint64_t*)0x7fff001fee38 = 0x1803edc2d;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    *(bytes<0>*)<sym> = t791;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    *(bytes<0>*)<sym> = t792;

    // 0x1803edc35: call 0x180185a90
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xdc;
    *(uint64_t*)0x7fff001feff8 = 0x1803edc3a;

    // 0x180185a90: push r15
    *(uint8_t*)0x7fff001feff7 = t793;
    *(uint8_t*)0x7fff001feff6 = t794;
    *(uint8_t*)0x7fff001feff5 = t795;
    *(uint8_t*)0x7fff001feff4 = t796;
    *(uint8_t*)0x7fff001feff3 = t797;
    *(uint8_t*)0x7fff001feff2 = t798;
    *(uint8_t*)0x7fff001feff1 = t799;
    *(uint64_t*)0x7fff001feff0 = v14206;

    // 0x180185a92: push r14
    *(uint8_t*)0x7fff001fefef = t800;
    *(uint8_t*)0x7fff001fefee = t801;
    *(uint8_t*)0x7fff001fefed = t802;
    *(uint8_t*)0x7fff001fefec = t803;
    *(uint8_t*)0x7fff001fefeb = t804;
    *(uint8_t*)0x7fff001fefea = t805;
    *(uint8_t*)0x7fff001fefe9 = t806;
    *(uint64_t*)0x7fff001fefe8 = v14210;

    // 0x180185a94: push r12
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x60;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x4;
    *(uint64_t*)0x7fff001fefe0 = v14220;

    // 0x180185a96: push rsi
    *(uint8_t*)0x7fff001fefdf = t807;
    *(uint8_t*)0x7fff001fefde = t808;
    *(uint8_t*)0x7fff001fefdd = t809;
    *(uint8_t*)0x7fff001fefdc = t810;
    *(uint8_t*)0x7fff001fefdb = t811;
    *(uint8_t*)0x7fff001fefda = t812;
    *(uint8_t*)0x7fff001fefd9 = t813;
    *(uint64_t*)0x7fff001fefd8 = v14226;

    // 0x180185a97: push rdi
    *(uint8_t*)0x7fff001fefd7 = t814;
    *(uint8_t*)0x7fff001fefd6 = t815;
    *(uint8_t*)0x7fff001fefd5 = t816;
    *(uint8_t*)0x7fff001fefd4 = t817;
    *(uint8_t*)0x7fff001fefd3 = t818;
    *(uint8_t*)0x7fff001fefd2 = t819;
    *(uint8_t*)0x7fff001fefd1 = t820;
    *(uint64_t*)0x7fff001fefd0 = v14184;

    // 0x180185a98: push rbx
    *(uint8_t*)0x7fff001fefcf = t821;
    *(uint8_t*)0x7fff001fefce = t822;
    *(uint8_t*)0x7fff001fefcd = t823;
    *(uint8_t*)0x7fff001fefcc = t824;
    *(uint8_t*)0x7fff001fefcb = t825;
    *(uint8_t*)0x7fff001fefca = t826;
    *(uint8_t*)0x7fff001fefc9 = t827;
    *(uint64_t*)0x7fff001fefc8 = v14218;

    // 0x180185b75: call r9
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x80;
    *(uint8_t*)0x7fff001fef9a = 0x18;
    *(uint8_t*)0x7fff001fef99 = 0x5b;
    *(uint64_t*)0x7fff001fef98 = 0x180185b78;

    // 0xc81c892fb47dc2da: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0xc81c892fb47dc2dc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0xc81c892fb47dc2de: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0xc81c892fb47dc2e0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0xc81c892fb47dc2e2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0xc81c892fb47dc2e4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;

    // 0xc81c892fb47dc2e6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0xc81c892fb47dc2e8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0xc81c892fb47dc2ea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0xc81c892fb47dc2ec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0xc81c892fb47dc2ee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0xc81c892fb47dc2f0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0xc81c892fb47dc2f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0xc81c892fb47dc2f4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0xc81c892fb47dc2f6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0xc81c892fb47dc2f8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0xc81c892fb47dc2fa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0xc81c892fb47dc2fc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0xc81c892fb47dc2fe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0xc81c892fb47dc300: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0xc81c892fb47dc302: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0xc81c892fb47dc304: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0xc81c892fb47dc306: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0xc81c892fb47dc308: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0xc81c892fb47dc30a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0xc81c892fb47dc30c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0xc81c892fb47dc30e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0xc81c892fb47dc310: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0xc81c892fb47dc312: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0xc81c892fb47dc314: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0xc81c892fb47dc316: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0xc81c892fb47dc318: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0xc81c892fb47dc31a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0xc81c892fb47dc31c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0xc81c892fb47dc31e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0xc81c892fb47dc320: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0xc81c892fb47dc322: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0xc81c892fb47dc324: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0xc81c892fb47dc326: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0xc81c892fb47dc328: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0xc81c892fb47dc32a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;
```
