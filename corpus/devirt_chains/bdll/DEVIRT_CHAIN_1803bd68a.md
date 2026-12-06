# Devirtualized pseudocode — chain bdll_1803bd68a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bd68a` |
| seed | `0x1cd9a3d656c6c40` |
| insns_emulated | `4000` |
| expected_insns | `1737` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x8292ba29dc4feff1` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1623 |
| raw mem_writes | 6100 |
| stmts after lifting | 3489 |
| constant-only writes before fold | 2005 |
| constant-only writes after fold  | 2005 |
| byte-stores coalesced | 178 |
| stmts killed by DCE | 1278 |
| CSE duplicate RHS avoided | 63 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.98 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x8292ba29dc4feff3
```

## CSE common sub-expressions

```
    t1 = (v4256 - v4258)
    t2 = (v4283 & v4285)
    t3 = (0x8 + v4258)
    t4 = (v4294 & v4285)
    t5 = (v4303 >> 0x22)
    t6 = zext<?>(v4320)
    t7 = zext<?>(v4334)
    t8 = (v4335 << 0x22)
    t9 = (v4343 | v4296)
   t10 = (v4368 - v4350)
   t11 = (0xc + v4258)
   t12 = (v4428 & v4285)
   t13 = zext<?>(v4447)
   t14 = zext<?>(v4450)
   t15 = (v4451 << 0x22)
   t16 = (v4459 | v4432)
   t17 = (v4577 - v4473)
   t18 = (0x10 + v4430)
   t19 = (v4795 & v4797)
   t20 = zext<?>(v4816)
   t21 = (v4817 << 0x22)
   t22 = (v4825 | v4799)
   t23 = (v4852 >> 0x2)
   t24 = (v4874 & v4872)
   t25 = (v4894 >> 0x13)
   t26 = (v4896 * v4914)
   t27 = (v4876 * 0x3104ba49)
   t28 = (v4920 + v4916)
   t29 = zext<?>(v4941)
   t30 = (v4997 >> 0x11)
   t31 = zext<?>(v5006)
   t32 = (v5030 - v4839)
   t33 = zext<?>(v5057)
   t34 = zext<?>(v5060)
   t35 = zext<?>(v5068)
   t36 = zext<?>(v5080)
   t37 = zext<?>(v5088)
   t38 = zext<?>(v5099)
   t39 = zext<?>(v5107)
   t40 = zext<?>(v5116)
   t41 = zext<?>(v5124)
   t42 = concat(extract<63:16>(v5022), (extract<15:0>(v4999) + zext<?>(v5135)))
   t43 = zext<?>(v5149)
   t44 = zext<?>(v5152)
   t45 = zext<?>(v5177)
   t46 = zext<?>(v5180)
   t47 = zext<?>(v5188)
   t48 = concat(0x0, (((~(v5216) & ~(v5220)) == 1) ? 0x1 : 0x0))
   t49 = zext<?>(v5240)
   t50 = concat(extract<63:16>(v5022), ((extract<15:0>(v4999) + zext<?>(v5135)) + zext<?>(v5226)))
   t51 = zext<?>(v5251)
   t52 = zext<?>(v5260)
   t53 = (v5279 + 0x14)
   t54 = (v5281 & v5289)
   t55 = zext<?>(v5308)
   t56 = zext<?>(v5311)
   t57 = (v5312 << 0x22)
   t58 = (v5320 | v5291)
   t59 = (v5445 - v5334)
   t60 = (0x18 + v5655)
   t61 = (v5657 & v5659)
   t62 = zext<?>(v5678)
   t63 = zext<?>(v5681)
   t64 = (v5682 << 0x22)
   t65 = (v5696 | v5661)
   t66 = (v5843 - v5710)
   t67 = (0x1c + v5655)
   t68 = (v6116 & v5659)
   t69 = zext<?>(v6133)
   t70 = (v6134 << 0x22)
   t71 = (v6142 | v6118)
   t72 = (v6167 - v6149)
   t73 = (v8011 * v8013)
   t74 = (v8015 - v8019)
   t75 = (v8039 - v8019)
   t76 = (v8041 - v8035)
   t77 = (v8035 + v8019)
   t78 = (v8057 + v8072)
   t79 = -(v8097)
   t80 = (v8107 + v8097)
   t81 = (v8346 - v8181)
   t82 = (v8348 - v8277)
   t83 = (v8356 - v8316)
   t84 = (v8384 + v8376)
   t85 = (v8412 + v8420)
   t86 = (v8443 * v8445)
   t87 = zext<?>(v8451)
   t88 = zext<?>(v8456)
   t89 = (v8464 >> 0x22)
   t90 = zext<?>(v8473)
   t91 = (v8481 >> 0x1f)
   t92 = zext<?>(v8490)
   t93 = zext<?>(v8493)
   t94 = zext<?>(v8501)
   t95 = zext<?>(v8504)
   t96 = zext<?>(v8512)
   t97 = zext<?>(v8520)
   t98 = zext<?>(v8528)
   t99 = zext<?>(v8531)
  t100 = (v8521 + (v8532 * 0x8))
  t101 = zext<?>(v8549)
  t102 = (v8550 << 0x22)
  t103 = (v8571 | v8539)
  t104 = (v8585 * v8578)
  t105 = -(v8601)
  t106 = (v8619 + v8601)
  t107 = -(v8623)
  t108 = (v8647 + v8631)
  t109 = zext<?>(v9357)
  t110 = zext<?>(v9366)
  t111 = (v9330 - v9389)
  t112 = (v9391 + v9382)
  t113 = (v9418 + v9389)
  t114 = (v9476 - v9455)
  t115 = (v9488 + v9480)
  t116 = (v9467 - v9455)
  t117 = (v9502 - v9498)
  t118 = (v9518 + v9510)
  t119 = (v8445 - v9455)
  t120 = (v9455 + v9498)
  t121 = (v9528 - v9498)
  t122 = (v9572 + v9556)
  t123 = (v9597 - v9604)
  t124 = (v9614 + v9606)
  t125 = (v9604 + v9816)
  t126 = (v9973 - v9820)
  t127 = (v9964 - v9820)
  t128 = (v9820 + v9985)
  t129 = (v9989 - v9985)
  t130 = (v9985 + v9816)
  t131 = -(v10033)
  t132 = (v10049 + v10025)
  t133 = zext<?>(v10471)
  t134 = zext<?>(v10500)
  t135 = (v10501 + v10501)
  t136 = (v10490 - v10508)
  t137 = (v10524 + v10516)
  t138 = (v10526 & v10543)
  t139 = (v10559 * v10552)
  t140 = (v10597 * v4876)
  t141 = (v9728 * v4854)
  t142 = (v9687 * v4896)
  t143 = (v10607 + v10603)
  t144 = (v10611 << 0x11)
  t145 = (v10619 + v10599)
  t146 = zext<?>(v10667)
  t147 = (v10681 + v10657)
  t148 = zext<?>(v10798)
  t149 = (v10799 + v10799)
  t150 = (v10767 - v10806)
  t151 = (v10814 & v10824)
  t152 = (v10816 & v11417)
  t153 = zext<?>(v11436)
  t154 = zext<?>(v11643)
  t155 = zext<?>(v11665)
  t156 = (v11666 << 0x22)
  t157 = (v11674 | v11419)
  t158 = (v11688 * v11681)
  t159 = (v11690 - v11694)
  t160 = (v11681 - v11694)
  t161 = (v11694 + v11706)
  t162 = (v11710 - v11706)
  t163 = (v11706 + v10940)
  t164 = -(v11756)
  t165 = (v11772 + v11748)
  t166 = (v12230 * v12228)
  t167 = (v12236 >> 0x20)
  t168 = (v12245 >> 0x3c)
  t169 = (v12238 >> (zext<64>(extract<7:0>(v12247)) & 0x3f))
  t170 = (v12254 ^ v12232)
  t171 = (v12263 * v12228)
  t172 = (v12270 ^ v12226)
  t173 = (v12281 * v12274)
  t174 = -(v12283)
  t175 = (v12299 * v12274)
  t176 = -(v12301)
  t177 = (v12317 * v12274)
  t178 = -(v12319)
  t179 = (v12335 * v12274)
  t180 = (v12341 ^ v12226)
  t181 = (v12343 ^ v12337)
  t182 = (v12357 * v12274)
  t183 = (v12363 - v12359)
  t184 = extract<63:56>(v2059)
  t185 = extract<55:48>(v2059)
  t186 = extract<47:40>(v2059)
  t187 = extract<39:32>(v2059)
  t188 = extract<31:24>(v2059)
  t189 = extract<23:16>(v2059)
  t190 = extract<15:8>(v2059)
  t191 = extract<63:56>(v2050)
  t192 = extract<55:48>(v2050)
  t193 = extract<47:40>(v2050)
  t194 = extract<39:32>(v2050)
  t195 = extract<31:24>(v2050)
  t196 = extract<23:16>(v2050)
  t197 = extract<15:8>(v2050)
  t198 = extract<63:56>(v2056)
  t199 = extract<55:48>(v2056)
  t200 = extract<47:40>(v2056)
  t201 = extract<39:32>(v2056)
  t202 = extract<31:24>(v2056)
  t203 = extract<23:16>(v2056)
  t204 = extract<15:8>(v2056)
  t205 = extract<63:56>(v2048)
  t206 = extract<55:48>(v2048)
  t207 = extract<47:40>(v2048)
  t208 = extract<39:32>(v2048)
  t209 = extract<31:24>(v2048)
  t210 = extract<23:16>(v2048)
  t211 = extract<15:8>(v2048)
  t212 = extract<63:56>(v2049)
  t213 = extract<55:48>(v2049)
  t214 = extract<47:40>(v2049)
  t215 = extract<39:32>(v2049)
  t216 = extract<31:24>(v2049)
  t217 = extract<23:16>(v2049)
  t218 = extract<15:8>(v2049)
  t219 = extract<63:56>(v2055)
  t220 = extract<55:48>(v2055)
  t221 = extract<47:40>(v2055)
  t222 = extract<39:32>(v2055)
  t223 = extract<31:24>(v2055)
  t224 = extract<23:16>(v2055)
  t225 = extract<15:8>(v2055)
  t226 = extract<63:56>(v2054)
  t227 = extract<55:48>(v2054)
  t228 = extract<47:40>(v2054)
  t229 = extract<39:32>(v2054)
  t230 = extract<31:24>(v2054)
  t231 = extract<23:16>(v2054)
  t232 = extract<15:8>(v2054)
  t233 = extract<63:56>(v2051)
  t234 = extract<55:48>(v2051)
  t235 = extract<47:40>(v2051)
  t236 = extract<39:32>(v2051)
  t237 = extract<31:24>(v2051)
  t238 = extract<23:16>(v2051)
  t239 = extract<15:8>(v2051)
  t240 = extract<63:56>(v2247)
  t241 = extract<55:48>(v2247)
  t242 = extract<47:40>(v2247)
  t243 = extract<39:32>(v2247)
  t244 = extract<31:24>(v2247)
  t245 = extract<23:16>(v2247)
  t246 = extract<15:8>(v2247)
  t247 = extract<63:56>(v2058)
  t248 = extract<55:48>(v2058)
  t249 = extract<47:40>(v2058)
  t250 = extract<39:32>(v2058)
  t251 = extract<31:24>(v2058)
  t252 = extract<23:16>(v2058)
  t253 = extract<15:8>(v2058)
  t254 = extract<63:56>(v2053)
  t255 = extract<55:48>(v2053)
  t256 = extract<47:40>(v2053)
  t257 = extract<39:32>(v2053)
  t258 = extract<31:24>(v2053)
  t259 = extract<23:16>(v2053)
  t260 = extract<15:8>(v2053)
  t261 = extract<63:56>(v2057)
  t262 = extract<55:48>(v2057)
  t263 = extract<47:40>(v2057)
  t264 = extract<39:32>(v2057)
  t265 = extract<31:24>(v2057)
  t266 = extract<23:16>(v2057)
  t267 = extract<15:8>(v2057)
  t268 = extract<63:56>(v2805)
  t269 = extract<55:48>(v2805)
  t270 = extract<47:40>(v2805)
  t271 = extract<39:32>(v2805)
  t272 = extract<31:24>(v2805)
  t273 = extract<23:16>(v2805)
  t274 = extract<15:8>(v2805)
  t275 = extract<63:56>(v2924)
  t276 = extract<55:48>(v2924)
  t277 = extract<47:40>(v2924)
  t278 = extract<39:32>(v2924)
  t279 = extract<31:24>(v2924)
  t280 = extract<23:16>(v2924)
  t281 = extract<15:8>(v2924)
  t282 = extract<63:56>(v2983)
  t283 = extract<55:48>(v2983)
  t284 = extract<47:40>(v2983)
  t285 = extract<39:32>(v2983)
  t286 = extract<31:24>(v2983)
  t287 = extract<23:16>(v2983)
  t288 = extract<15:8>(v2983)
  t289 = extract<63:56>(v2996)
  t290 = extract<55:48>(v2996)
  t291 = extract<47:40>(v2996)
  t292 = extract<39:32>(v2996)
  t293 = extract<31:24>(v2996)
  t294 = extract<23:16>(v2996)
  t295 = extract<15:8>(v2996)
  t296 = extract<63:56>(v3009)
  t297 = extract<55:48>(v3009)
  t298 = extract<47:40>(v3009)
  t299 = extract<39:32>(v3009)
  t300 = extract<31:24>(v3009)
  t301 = extract<23:16>(v3009)
  t302 = extract<15:8>(v3009)
  t303 = extract<63:56>(v3022)
  t304 = extract<55:48>(v3022)
  t305 = extract<47:40>(v3022)
  t306 = extract<39:32>(v3022)
  t307 = extract<31:24>(v3022)
  t308 = extract<23:16>(v3022)
  t309 = extract<15:8>(v3022)
  t310 = extract<63:56>(v4268)
  t311 = extract<55:48>(v4268)
  t312 = extract<47:40>(v4268)
  t313 = extract<39:32>(v4268)
  t314 = extract<31:24>(v4268)
  t315 = extract<23:16>(v4268)
  t316 = extract<15:8>(v4268)
  t317 = (v4296 - v4287)
  t318 = extract<31:0>(v4305)
  t319 = extract<63:56>(v4305)
  t320 = extract<55:48>(v4305)
  t321 = extract<47:40>(v4305)
  t322 = extract<39:32>(v4305)
  t323 = extract<31:24>(v4305)
  t324 = extract<23:16>(v4305)
  t325 = extract<15:8>(v4305)
  t326 = (v4320 + zext<?>(v4314))
  t327 = extract<63:56>(v4350)
  t328 = extract<55:48>(v4350)
  t329 = extract<47:40>(v4350)
  t330 = extract<39:32>(v4350)
  t331 = extract<31:24>(v4350)
  t332 = extract<23:16>(v4350)
  t333 = extract<15:8>(v4350)
  t334 = extract<63:56>(v4378)
  t335 = extract<55:48>(v4378)
  t336 = extract<47:40>(v4378)
  t337 = extract<39:32>(v4378)
  t338 = extract<31:24>(v4378)
  t339 = extract<23:16>(v4378)
  t340 = extract<15:8>(v4378)
  t341 = (v4432 - v4287)
  t342 = (v4447 + zext<?>(v4441))
  t343 = extract<63:56>(v4466)
  t344 = extract<55:48>(v4466)
  t345 = extract<47:40>(v4466)
  t346 = extract<39:32>(v4466)
  t347 = extract<31:24>(v4466)
  t348 = extract<23:16>(v4466)
  t349 = extract<15:8>(v4466)
  t350 = extract<63:56>(v4587)
  t351 = extract<55:48>(v4587)
  t352 = extract<47:40>(v4587)
  t353 = extract<39:32>(v4587)
  t354 = extract<31:24>(v4587)
  t355 = extract<23:16>(v4587)
  t356 = extract<15:8>(v4587)
  t357 = (v4799 - v4287)
  t358 = (extract<31:0>(v4814) + zext<?>(v4808))
  t359 = extract<63:56>(v4832)
  t360 = extract<55:48>(v4832)
  t361 = extract<47:40>(v4832)
  t362 = extract<39:32>(v4832)
  t363 = extract<31:24>(v4832)
  t364 = extract<23:16>(v4832)
  t365 = extract<15:8>(v4832)
  t366 = extract<63:56>(v4854)
  t367 = extract<55:48>(v4854)
  t368 = extract<47:40>(v4854)
  t369 = extract<39:32>(v4854)
  t370 = extract<31:24>(v4854)
  t371 = extract<23:16>(v4854)
  t372 = extract<15:8>(v4854)
  t373 = extract<63:56>(v4876)
  t374 = extract<55:48>(v4876)
  t375 = extract<47:40>(v4876)
  t376 = extract<39:32>(v4876)
  t377 = extract<31:24>(v4876)
  t378 = extract<23:16>(v4876)
  t379 = extract<15:8>(v4876)
  t380 = extract<63:56>(v4896)
  t381 = extract<55:48>(v4896)
  t382 = extract<47:40>(v4896)
  t383 = extract<39:32>(v4896)
  t384 = extract<31:24>(v4896)
  t385 = extract<23:16>(v4896)
  t386 = extract<15:8>(v4896)
  t387 = extract<31:0>(v4924)
  t388 = extract<63:56>(v4924)
  t389 = extract<55:48>(v4924)
  t390 = extract<47:40>(v4924)
  t391 = extract<39:32>(v4924)
  t392 = extract<31:24>(v4924)
  t393 = extract<23:16>(v4924)
  t394 = extract<15:8>(v4924)
  t395 = extract<31:0>(v4999)
  t396 = extract<63:56>(v5042)
  t397 = extract<55:48>(v5042)
  t398 = extract<47:40>(v5042)
  t399 = extract<39:32>(v5042)
  t400 = extract<31:24>(v5042)
  t401 = extract<23:16>(v5042)
  t402 = extract<15:8>(v5042)
  t403 = extract<31:0>(v4957)
  t404 = (v5057 & 0x1ffff)
  t405 = (v4941 & 0x1ffff)
  t406 = (v4941 & 0x1ce7)
  t407 = (0x1ce7 + v4941)
  t408 = (v5080 + v5080)
  t409 = (v5088 & 0x1ffff)
  t410 = -(v5107)
  t411 = (v5068 - v5060)
  t412 = extract<31:0>((v4980 + v5125))
  t413 = (v5149 + 0x1ce7)
  t414 = extract<31:0>(v5169)
  t415 = (v5177 & 0x1f43)
  t416 = (v5152 & 0x1ffff)
  t417 = extract<63:56>(v5189)
  t418 = extract<55:48>(v5189)
  t419 = extract<47:40>(v5189)
  t420 = extract<39:32>(v5189)
  t421 = extract<31:24>(v5188)
  t422 = extract<23:16>(v5188)
  t423 = extract<15:8>(v5188)
  t424 = (v5188 - v5116)
  t425 = (v5116 - v5099)
  t426 = extract<31:0>((v5222 + (v5181 * 0x2)))
  t427 = (extract<31:0>(v5243) - v5240)
  t428 = (v5251 << 0x11)
  t429 = extract<63:56>(v5261)
  t430 = extract<55:48>(v5261)
  t431 = extract<47:40>(v5261)
  t432 = extract<39:32>(v5261)
  t433 = extract<31:24>(v5260)
  t434 = extract<23:16>(v5260)
  t435 = extract<15:8>(v5260)
  t436 = (v5291 - 0x14)
  t437 = extract<31:0>(v5306)
  t438 = (v5308 + zext<?>(v5300))
  t439 = extract<63:56>(v5327)
  t440 = extract<55:48>(v5327)
  t441 = extract<47:40>(v5327)
  t442 = extract<39:32>(v5327)
  t443 = extract<31:24>(v5327)
  t444 = extract<23:16>(v5327)
  t445 = extract<15:8>(v5327)
  t446 = extract<63:56>(v5455)
  t447 = extract<55:48>(v5455)
  t448 = extract<47:40>(v5455)
  t449 = extract<39:32>(v5455)
  t450 = extract<31:24>(v5455)
  t451 = extract<23:16>(v5455)
  t452 = extract<15:8>(v5455)
  t453 = (v5661 - v4287)
  t454 = extract<31:0>(v5676)
  t455 = (v5678 + zext<?>(v5670))
  t456 = extract<63:56>(v5703)
  t457 = extract<55:48>(v5703)
  t458 = extract<47:40>(v5703)
  t459 = extract<39:32>(v5703)
  t460 = extract<31:24>(v5703)
  t461 = extract<23:16>(v5703)
  t462 = extract<15:8>(v5703)
  t463 = extract<63:56>(v5853)
  t464 = extract<55:48>(v5853)
  t465 = extract<47:40>(v5853)
  t466 = extract<39:32>(v5853)
  t467 = extract<31:24>(v5853)
  t468 = extract<23:16>(v5853)
  t469 = extract<15:8>(v5853)
  t470 = (v6118 - 0x1c)
  t471 = (extract<31:0>(v5676) + zext<?>(v6127))
  t472 = extract<63:56>(v6149)
  t473 = extract<55:48>(v6149)
  t474 = extract<47:40>(v6149)
  t475 = extract<39:32>(v6149)
  t476 = extract<31:24>(v6149)
  t477 = extract<23:16>(v6149)
  t478 = extract<15:8>(v6149)
  t479 = extract<63:56>(v6177)
  t480 = extract<55:48>(v6177)
  t481 = extract<47:40>(v6177)
  t482 = extract<39:32>(v6177)
  t483 = extract<31:24>(v6177)
  t484 = extract<23:16>(v6177)
  t485 = extract<15:8>(v6177)
  t486 = extract<63:56>(v8076)
  t487 = extract<55:48>(v8076)
  t488 = extract<47:40>(v8076)
  t489 = extract<39:32>(v8076)
  t490 = extract<31:24>(v8076)
  t491 = extract<23:16>(v8076)
  t492 = extract<15:8>(v8076)
  t493 = extract<63:56>(v8113)
  t494 = extract<55:48>(v8113)
  t495 = extract<47:40>(v8113)
  t496 = extract<39:32>(v8113)
  t497 = extract<31:24>(v8113)
  t498 = extract<23:16>(v8113)
  t499 = extract<15:8>(v8113)
  t500 = extract<63:56>(v8424)
  t501 = extract<55:48>(v8424)
  t502 = extract<47:40>(v8424)
  t503 = extract<39:32>(v8424)
  t504 = extract<31:24>(v8424)
  t505 = extract<23:16>(v8424)
  t506 = extract<15:8>(v8424)
  t507 = extract<31:0>(v8447)
  t508 = (v8451 & 0x1ffff)
  t509 = (extract<31:0>(v8466) & 0x1ffff)
  t510 = extract<31:0>(v8483)
  t511 = (v8490 & 0x7)
  t512 = extract<31:0>((v8494 + (v8474 * 0x8)))
  t513 = (extract<31:0>(v8483) & 0x3ff00000)
  t514 = (v8504 | v8501)
  t515 = (v8456 << 0x3)
  t516 = (v8528 & 0x7ffe0000)
  t517 = (v8539 - v8521)
  t518 = (v8512 + zext<?>(v8543))
  t519 = extract<63:56>(v8651)
  t520 = extract<55:48>(v8651)
  t521 = extract<47:40>(v8651)
  t522 = extract<39:32>(v8651)
  t523 = extract<31:24>(v8651)
  t524 = extract<23:16>(v8651)
  t525 = extract<15:8>(v8651)
  t526 = (v5188 + v5260)
  t527 = (v9357 + 0xbe860000)
  t528 = extract<31:24>(v9366)
  t529 = extract<23:16>(v9366)
  t530 = extract<15:8>(v9366)
  t531 = extract<63:56>(v9422)
  t532 = extract<55:48>(v9422)
  t533 = extract<47:40>(v9422)
  t534 = extract<39:32>(v9422)
  t535 = extract<31:24>(v9422)
  t536 = extract<23:16>(v9422)
  t537 = extract<15:8>(v9422)
  t538 = extract<63:56>(v9576)
  t539 = extract<55:48>(v9576)
  t540 = extract<47:40>(v9576)
  t541 = extract<39:32>(v9576)
  t542 = extract<31:24>(v9576)
  t543 = extract<23:16>(v9576)
  t544 = extract<15:8>(v9576)
  t545 = extract<63:56>(v10053)
  t546 = extract<55:48>(v10053)
  t547 = extract<47:40>(v10053)
  t548 = extract<39:32>(v10053)
  t549 = extract<31:24>(v10053)
  t550 = extract<23:16>(v10053)
  t551 = extract<15:8>(v10053)
  t552 = extract<31:0>(v10462)
  t553 = (v10471 & 0xa5eaa1a6)
  t554 = extract<63:56>(v10561)
  t555 = extract<55:48>(v10561)
  t556 = extract<47:40>(v10561)
  t557 = extract<39:32>(v10561)
  t558 = extract<31:24>(v10561)
  t559 = extract<23:16>(v10561)
  t560 = extract<15:8>(v10561)
  t561 = extract<31:0>(v10626)
  t562 = extract<63:56>(v10668)
  t563 = extract<55:48>(v10668)
  t564 = extract<47:40>(v10668)
  t565 = extract<39:32>(v10668)
  t566 = extract<31:24>(v10626)
  t567 = extract<23:16>(v10626)
  t568 = extract<15:8>(v10626)
  t569 = (0xa5eaa1a6 & extract<31:0>(v10626))
  t570 = extract<63:56>(v10940)
  t571 = extract<55:48>(v10940)
  t572 = extract<47:40>(v10940)
  t573 = extract<39:32>(v10940)
  t574 = extract<31:24>(v10940)
  t575 = extract<23:16>(v10940)
  t576 = extract<15:8>(v10940)
  t577 = extract<63:56>(v10955)
  t578 = extract<55:48>(v10955)
  t579 = extract<47:40>(v10955)
  t580 = extract<39:32>(v10955)
  t581 = extract<31:24>(v10955)
  t582 = extract<23:16>(v10955)
  t583 = extract<15:8>(v10955)
  t584 = extract<63:56>(v11001)
  t585 = extract<55:48>(v11001)
  t586 = extract<47:40>(v11001)
  t587 = extract<39:32>(v11001)
  t588 = extract<31:24>(v11001)
  t589 = extract<23:16>(v11001)
  t590 = extract<15:8>(v11001)
  t591 = (v11426 - v11419)
  t592 = zext<?>(v11430)
  t593 = (v11426 - v10668)
  t594 = extract<63:56>(v11565)
  t595 = extract<55:48>(v11565)
  t596 = extract<47:40>(v11565)
  t597 = extract<39:32>(v11565)
  t598 = extract<31:24>(v11565)
  t599 = extract<23:16>(v11565)
  t600 = extract<15:8>(v11565)
  t601 = extract<63:56>(v11578)
  t602 = extract<55:48>(v11578)
  t603 = extract<47:40>(v11578)
  t604 = extract<39:32>(v11578)
  t605 = extract<31:24>(v11578)
  t606 = extract<23:16>(v11578)
  t607 = extract<15:8>(v11578)
  t608 = extract<63:56>(v11591)
  t609 = extract<55:48>(v11591)
  t610 = extract<47:40>(v11591)
  t611 = extract<39:32>(v11591)
  t612 = extract<31:24>(v11591)
  t613 = extract<23:16>(v11591)
  t614 = extract<15:8>(v11591)
  t615 = extract<63:56>(v11604)
  t616 = extract<55:48>(v11604)
  t617 = extract<47:40>(v11604)
  t618 = extract<39:32>(v11604)
  t619 = extract<31:24>(v11604)
  t620 = extract<23:16>(v11604)
  t621 = extract<15:8>(v11604)
  t622 = extract<63:56>(v11617)
  t623 = extract<55:48>(v11617)
  t624 = extract<47:40>(v11617)
  t625 = extract<39:32>(v11617)
  t626 = extract<31:24>(v11617)
  t627 = extract<23:16>(v11617)
  t628 = extract<15:8>(v11617)
  t629 = extract<63:56>(v11630)
  t630 = extract<55:48>(v11630)
  t631 = extract<47:40>(v11630)
  t632 = extract<39:32>(v11630)
  t633 = extract<31:24>(v11630)
  t634 = extract<23:16>(v11630)
  t635 = extract<15:8>(v11630)
  t636 = zext<?>(v11544)
  t637 = extract<63:56>(v11652)
  t638 = extract<55:48>(v11652)
  t639 = extract<47:40>(v11652)
  t640 = extract<39:32>(v11652)
  t641 = extract<31:24>(v11652)
  t642 = extract<23:16>(v11652)
  t643 = extract<15:8>(v11652)
  t644 = (v11643 - v11436)
  t645 = extract<63:56>(v11776)
  t646 = extract<55:48>(v11776)
  t647 = extract<47:40>(v11776)
  t648 = extract<39:32>(v11776)
  t649 = extract<31:24>(v11776)
  t650 = extract<23:16>(v11776)
  t651 = extract<15:8>(v11776)
  t652 = extract<63:56>(v12106)
  t653 = extract<55:48>(v12106)
  t654 = extract<47:40>(v12106)
  t655 = extract<39:32>(v12106)
  t656 = extract<31:24>(v12106)
  t657 = extract<23:16>(v12106)
  t658 = extract<15:8>(v12106)
  t659 = extract<63:56>(v12122)
  t660 = extract<55:48>(v12122)
  t661 = extract<47:40>(v12122)
  t662 = extract<39:32>(v12122)
  t663 = extract<31:24>(v12122)
  t664 = extract<23:16>(v12122)
  t665 = extract<15:8>(v12122)
  t666 = extract<63:56>(v12080)
  t667 = extract<55:48>(v12080)
  t668 = extract<47:40>(v12080)
  t669 = extract<39:32>(v12080)
  t670 = extract<31:24>(v12080)
  t671 = extract<23:16>(v12080)
  t672 = extract<15:8>(v12080)
  t673 = extract<63:56>(v12136)
  t674 = extract<55:48>(v12136)
  t675 = extract<47:40>(v12136)
  t676 = extract<39:32>(v12136)
  t677 = extract<31:24>(v12136)
  t678 = extract<23:16>(v12136)
  t679 = extract<15:8>(v12136)
  t680 = extract<63:56>(v12114)
  t681 = extract<55:48>(v12114)
  t682 = extract<47:40>(v12114)
  t683 = extract<39:32>(v12114)
  t684 = extract<31:24>(v12114)
  t685 = extract<23:16>(v12114)
  t686 = extract<15:8>(v12114)
  t687 = extract<7:0>(v12359)
  t688 = (0x2 * extract<7:0>(v12359))
  t689 = (0x3 * extract<7:0>(v12359))
  t690 = (0x4 * extract<7:0>(v12359))
  t691 = (0x5 * extract<7:0>(v12359))
  t692 = (0x6 * extract<7:0>(v12359))
  t693 = (0x7 * extract<7:0>(v12359))
  t694 = (0x8 * extract<7:0>(v12359))
  t695 = (0x9 * extract<7:0>(v12359))
  t696 = (0xa * extract<7:0>(v12359))
  t697 = (0xb * extract<7:0>(v12359))
  t698 = (0xc * extract<7:0>(v12359))
  t699 = (0xd * extract<7:0>(v12359))
  t700 = (0xe * extract<7:0>(v12359))
  t701 = (0xf * extract<7:0>(v12359))
  t702 = (0x10 * extract<7:0>(v12359))
  t703 = (0x11 * extract<7:0>(v12359))
  t704 = (0x12 * extract<7:0>(v12359))
  t705 = (0x13 * extract<7:0>(v12359))
  t706 = (0x14 * extract<7:0>(v12359))
  t707 = (0x15 * extract<7:0>(v12359))
  t708 = (0x16 * extract<7:0>(v12359))
  t709 = (0x17 * extract<7:0>(v12359))
  t710 = (0x18 * extract<7:0>(v12359))
  t711 = (0x19 * extract<7:0>(v12359))
  t712 = (0x1a * extract<7:0>(v12359))
  t713 = (0x1b * extract<7:0>(v12359))
  t714 = (0x1c * extract<7:0>(v12359))
  t715 = (0x1d * extract<7:0>(v12359))
  t716 = (0x1e * extract<7:0>(v12359))
  t717 = (0x1f * extract<7:0>(v12359))
  t718 = (0x20 * extract<7:0>(v12359))
  t719 = (0x21 * extract<7:0>(v12359))
  t720 = (0x22 * extract<7:0>(v12359))
  t721 = (0x23 * extract<7:0>(v12359))
  t722 = (0x24 * extract<7:0>(v12359))
  t723 = (0x25 * extract<7:0>(v12359))
  t724 = (0x26 * extract<7:0>(v12359))
  t725 = (0x27 * extract<7:0>(v12359))
  t726 = (0x28 * extract<7:0>(v12359))
  t727 = (0x29 * extract<7:0>(v12359))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180189c5f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x18072cf6a: mov rbp, rsp
    rbp = v2770;

    // 0x18072cf74: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x18072cf7f: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x18072cf8b: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x18072cf97: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x18072cf9f: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x18072cfd5: mov rax, rsi
    rax = v2833;

    // 0x18072cfdc: mov r9, r8
    r9 = v2877;

    // 0x18072cfe7: mov r8, rdi
    r8 = v2831;

    // 0x18072cfed: mov rsi, rdx
    rsi = v2896;

    // 0x18072d000: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x18072d00c: imul rdi, r9
    rdi = v2916;

    // 0x18072d013: mov r14, r8
    r14 = v2894;

    // 0x18072d029: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x18072d035: mov rsi, qword ptr [r12 + 0xc8]
    rsi = v2051;

    // 0x18072d044: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x18072d053: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x18072d062: mov rsi, qword ptr [r12 + 0x170]
    rsi = v2411;

    // 0x18072d08e: mov r9, rsi
    r9 = v3052;

    // 0x18072d091: xor r9, r8
    r9 = v3054;

    // 0x18072d098: mov rcx, r9
    rcx = v3065;

    // 0x18072d09f: mov rdi, r9
    rdi = v3065;

    // 0x18072d0ba: mov r10, rsi
    r10 = v3052;

    // 0x18072d0bd: xor r10, r9
    r10 = v3105;

    // 0x18072d0c4: mov rcx, r10
    rcx = v3116;

    // 0x18072d0cb: mov r8, r10
    r8 = v3116;

    // 0x18072d0e9: mov r10, rsi
    r10 = v3052;

    // 0x18072d0ec: xor r10, r9
    r10 = v3163;

    // 0x18072d0f3: mov rcx, r10
    rcx = v3174;

    // 0x18072d0fa: mov r11, r10
    r11 = v3174;

    // 0x18072d135: mov r10, rsi
    r10 = v3052;

    // 0x18072d138: xor r10, r8
    r10 = v3246;

    // 0x18072d13f: mov rcx, r10
    rcx = v3257;

    // 0x18072d146: mov r11, r10
    r11 = v3257;

    // 0x18072d1a5: mov r9, rsi
    r9 = v3052;

    // 0x18072d1ac: mov r10, rsi
    r10 = v3052;

    // 0x18072d23c: imul rcx, rsi
    rcx = v3362;

    // 0x18072d246: mov r14, qword ptr [rbp - 0x38]
    r14 = v2877;

    // 0x18072d24a: imul rdi, r14
    rdi = v3656;

    // 0x18072d262: mov rbx, r10
    rbx = v3687;

    // 0x18072d292: mov r11, qword ptr [rbp - 0x10]
    r11 = v2894;

    // 0x18072d2a9: imul r9, r10
    r9 = v3726;

    // 0x18072d2d2: imul rsi, r14
    rsi = v3817;

    // 0x18072d2e3: mov r10, rax
    r10 = v2875;

    // 0x18072d306: imul rdi, rbx
    rdi = v3858;

    // 0x18072d330: mov rcx, rdi
    rcx = v3929;

    // 0x18072d34b: imul rsi, rax
    rsi = v3943;

    // 0x18072d34f: mov r11, rax
    r11 = v3960;

    // 0x18072d373: mov rdx, rdi
    rdx = v3929;

    // 0x18072d386: imul rsi, r11
    rsi = v4012;

    // 0x18072d3a8: mov rsi, rdi
    rsi = v3929;

    // 0x18072d3ab: mov rbx, rdi
    rbx = v3929;

    // 0x18072d3be: imul r9, r11
    r9 = v4059;

    // 0x18072d3cf: mov rdx, r10
    rdx = v3838;

    // 0x18072d3e5: imul r10, r11
    r10 = v4100;

    // 0x18072d3f9: mov rdi, rbx
    rdi = v4047;

    // 0x18072d40c: imul r13, r11
    r13 = v4141;

    // 0x18072d420: mov rdi, rbx
    rdi = v4047;

    // 0x18072d433: imul rcx, r11
    rcx = v4182;

    // 0x18072d44b: mov rdi, rdx
    rdi = v4081;

    // 0x18072d466: mov rax, rbx
    rax = v4047;

    // 0x18072d469: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2983;

    // 0x18072d46d: sub rax, rcx
    rax = t1;

    // 0x18072d470: imul rax, r11
    rax = v4260;

    // 0x18072d478: mov r12, rcx
    r12 = v4258;

    // 0x18072d485: and r12, rdx
    r12 = t2;

    // 0x18072d488: lea rax, [rcx + 8]
    rax = t3;

    // 0x18072d48c: and rax, rdx
    rax = t4;

    // 0x18072d48f: mov r15, rcx
    r15 = v4258;

    // 0x18072d492: shr r15, 0x22
    r15 = t5;

    // 0x18072d499: mov esi, r15d
    rsi = t6;

    // 0x18072d4a0: adc esi, 0
    rsi = t7;

    // 0x18072d4a3: shl rsi, 0x22
    rsi = t8;

    // 0x18072d4a7: or rsi, rax
    rsi = t9;

    // 0x18072d4b1: mov rax, rbx
    rax = v4047;

    // 0x18072d4b4: sub rax, rsi
    rax = t10;

    // 0x18072d4b7: imul rax, r11
    rax = v4370;

    // 0x18072d4db: lea rax, [rcx + 0xc]
    rax = t11;

    // 0x18072d4df: mov r14, rcx
    r14 = v4258;

    // 0x18072d4e2: and rax, rdx
    rax = t12;

    // 0x18072d4e8: mov edx, r15d
    rdx = t13;

    // 0x18072d4eb: adc edx, 0
    rdx = t14;

    // 0x18072d4ee: shl rdx, 0x22
    rdx = t15;

    // 0x18072d4f2: or rdx, rax
    rdx = t16;

    // 0x18072d4f5: mov rdi, rdx
    rdi = v4466;

    // 0x18072d4ff: mov rax, r8
    rax = v4034;

    // 0x18072d505: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3978;

    // 0x18072d50f: mov rsi, rax
    rsi = v4486;

    // 0x18072d537: sub rdx, rdi
    rdx = t17;

    // 0x18072d53a: imul rdx, r11
    rdx = v4579;

    // 0x18072d5c5: lea rax, [r14 + 0x10]
    rax = t18;

    // 0x18072d5d3: and rax, rcx
    rax = t19;

    // 0x18072d5d9: mov rcx, qword ptr [rbp - 0x50]
    rcx = v4305;

    // 0x18072d5dd: adc ecx, 0
    rcx = t20;

    // 0x18072d5e0: shl rcx, 0x22
    rcx = t21;

    // 0x18072d5e4: or rcx, rax
    rcx = t22;

    // 0x18072d5e7: mov r9, rcx
    r9 = v4832;

    // 0x18072d5f1: mov rax, r12
    rax = v4287;

    // 0x18072d5f4: shr rax, 2
    rax = t23;

    // 0x18072d604: mov rcx, rax
    rcx = v4854;

    // 0x18072d607: and rcx, rdx
    rcx = t24;

    // 0x18072d611: mov rax, r12
    rax = v4287;

    // 0x18072d614: shr rax, 0x13
    rax = t25;

    // 0x18072d629: imul rax, rdx
    rax = t26;

    // 0x18072d62d: imul rcx, rcx, 0x3104ba49
    rcx = t27;

    // 0x18072d634: add rcx, rax
    rcx = t28;

    // 0x18072d63b: lea r15d, [rsi + rcx]
    r15 = t29;

    // 0x18072d63f: mov rdi, rsi
    rdi = v4759;

    // 0x18072d649: mov rsi, rcx
    rsi = v4924;

    // 0x18072d653: mov r8d, r15d
    r8 = t29;

    // 0x18072d656: sub r15d, eax
    r15 = t29;

    // 0x18072d659: sub r15d, eax
    r15 = t29;

    // 0x18072d661: mov rbx, rsi
    rbx = v4957;

    // 0x18072d664: shr rbx, 0x11
    rbx = t30;

    // 0x18072d668: add ebx, ecx
    rbx = t31;

    // 0x18072d66d: sub ebx, eax
    rbx = t31;

    // 0x18072d673: sub rax, r9
    rax = t32;

    // 0x18072d676: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3966;

    // 0x18072d67d: imul rax, r14
    rax = v5032;

    // 0x18072d688: mov eax, esi
    rax = t33;

    // 0x18072d68a: and eax, r11d
    rax = t34;

    // 0x18072d68d: and r8d, r11d
    r8 = t35;

    // 0x18072d695: mov esi, r15d
    rsi = t29;

    // 0x18072d698: and esi, ecx
    rsi = t36;

    // 0x18072d69a: add ecx, r15d
    rcx = t37;

    // 0x18072d69d: mov r9d, r15d
    r9 = t29;

    // 0x18072d6a0: and r9d, r11d
    r9 = t38;

    // 0x18072d6a3: add esi, esi
    rsi = t39;

    // 0x18072d6a5: and ecx, r11d
    rcx = t40;

    // 0x18072d6a8: neg esi
    rsi = t41;

    // 0x18072d6ad: adc bx, 0
    rbx = t42;

    // 0x18072d6b1: lea edi, [r15 + rsi]
    rdi = t43;

    // 0x18072d6b5: add edi, 0x1ce7
    rdi = t44;

    // 0x18072d6be: sbb bx, 0
    rbx = t42;

    // 0x18072d6c2: mov eax, ebx
    rax = t45;

    // 0x18072d6c4: and eax, 0x1f43
    rax = t46;

    // 0x18072d6c9: and edi, r11d
    rdi = t47;

    // 0x18072d6d7: seta sil
    rsi = t48;

    // 0x18072d6fa: lea eax, [rsi + rax*2]
    rax = t49;

    // 0x18072d6fd: adc bx, 0
    rbx = t50;

    // 0x18072d701: sub ebx, eax
    rbx = t51;

    // 0x18072d703: shl ebx, 0x11
    rbx = t52;

    // 0x18072d70d: mov rax, qword ptr [rbp - 0x18]
    rax = v2983;

    // 0x18072d711: add rax, 0x14
    rax = t53;

    // 0x18072d71f: and rax, rcx
    rax = t54;

    // 0x18072d726: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4305;

    // 0x18072d72a: mov ecx, edx
    rcx = t55;

    // 0x18072d72c: adc ecx, 0
    rcx = t56;

    // 0x18072d72f: shl rcx, 0x22
    rcx = t57;

    // 0x18072d733: or rcx, rax
    rcx = t58;

    // 0x18072d736: mov r9, rcx
    r9 = v5327;

    // 0x18072d740: mov rcx, r8
    rcx = v5238;

    // 0x18072d74b: mov r10, r8
    r10 = v5238;

    // 0x18072d762: mov r10, rdi
    r10 = v5234;

    // 0x18072d77a: mov rax, rbx
    rax = v5443;

    // 0x18072d77d: sub rax, r9
    rax = t59;

    // 0x18072d780: imul rax, r14
    rax = v5447;

    // 0x18072d784: mov r8, r14
    r8 = v5040;

    // 0x18072d7fe: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2983;

    // 0x18072d802: lea rax, [rdi + 0x18]
    rax = t60;

    // 0x18072d810: and rax, r13
    rax = t61;

    // 0x18072d816: mov r14, rdx
    r14 = v5306;

    // 0x18072d819: mov esi, r14d
    rsi = t62;

    // 0x18072d81c: adc esi, 0
    rsi = t63;

    // 0x18072d829: mov r9, qword ptr [rbp - 0x88]
    r9 = v4194;

    // 0x18072d834: shl rsi, 0x22
    rsi = t64;

    // 0x18072d838: or rsi, rax
    rsi = t65;

    // 0x18072d83b: mov rcx, rsi
    rcx = v5703;

    // 0x18072d845: mov rax, qword ptr [rbp - 0x20]
    rax = v3315;

    // 0x18072d849: mov rsi, rax
    rsi = v5723;

    // 0x18072d883: add rax, rdx
    rax = v5785;

    // 0x18072d893: mov rdx, rax
    rdx = v5793;

    // 0x18072d89f: mov rax, rbx
    rax = v5443;

    // 0x18072d8a2: sub rax, rcx
    rax = t66;

    // 0x18072d8a5: imul rax, r8
    rax = v5845;

    // 0x18072d8b2: mov r10, rdx
    r10 = v5823;

    // 0x18072d929: mov rsi, qword ptr [rbp - 0x48]
    rsi = v4237;

    // 0x18072d92d: mov r9, qword ptr [rbp - 0x68]
    r9 = v4268;

    // 0x18072d94b: lea rax, [rdi + 0x1c]
    rax = t67;

    // 0x18072d94f: and rax, r13
    rax = t68;

    // 0x18072d956: adc r14d, 0
    r14 = t69;

    // 0x18072d95a: shl r14, 0x22
    r14 = t70;

    // 0x18072d95e: or r14, rax
    r14 = t71;

    // 0x18072d969: sub rax, r14
    rax = t72;

    // 0x18072d96c: imul rax, r8
    rax = v6169;

    // 0x18072d981: mov r14, qword ptr [rbp - 8]
    r14 = v4081;

    // 0x18072d9a6: mov rdi, qword ptr [rbp - 0x58]
    rdi = v3035;

    // 0x18072d9aa: mov rax, rdi
    rax = v6226;

    // 0x18072d9ad: xor rax, rsi
    rax = v6224;

    // 0x18072d9b4: mov rcx, rax
    rcx = v6237;

    // 0x18072d9bb: mov rdx, rax
    rdx = v6237;

    // 0x18072d9d2: mov r10, rdi
    r10 = v6226;

    // 0x18072d9d5: xor r10, r9
    r10 = v6273;

    // 0x18072d9dc: mov rcx, r10
    rcx = v6284;

    // 0x18072d9e3: mov rax, r10
    rax = v6284;

    // 0x18072da02: mov r9, rdi
    r9 = v6226;

    // 0x18072da05: xor r9, rsi
    r9 = v6328;

    // 0x18072da0c: mov rcx, r9
    rcx = v6339;

    // 0x18072da13: mov r10, r9
    r10 = v6339;

    // 0x18072da3e: mov r11, rdi
    r11 = v6226;

    // 0x18072da41: xor r11, r9
    r11 = v6395;

    // 0x18072da48: mov rcx, r11
    rcx = v6406;

    // 0x18072da4f: mov r10, r11
    r10 = v6406;

    // 0x18072da6d: mov r11, rdi
    r11 = v6226;

    // 0x18072da70: xor r11, r9
    r11 = v6453;

    // 0x18072da77: mov rcx, r11
    rcx = v6464;

    // 0x18072da7e: mov rbx, r11
    rbx = v6464;

    // 0x18072dac5: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3631;

    // 0x18072dad5: imul r10, rcx
    r10 = v6545;

    // 0x18072daf9: mov r11, rdi
    r11 = v6600;

    // 0x18072dafc: xor r11, rsi
    r11 = v6604;

    // 0x18072db03: mov rcx, r11
    rcx = v6615;

    // 0x18072db0a: mov rdx, r11
    rdx = v6615;

    // 0x18072db1e: mov rbx, rdi
    rbx = v6600;

    // 0x18072db21: xor rbx, r9
    rbx = v6644;

    // 0x18072db28: mov rcx, rbx
    rcx = v6655;

    // 0x18072db2f: mov r15, rbx
    r15 = v6655;

    // 0x18072db61: mov r11, rdi
    r11 = v6600;

    // 0x18072db64: xor r11, r9
    r11 = v6722;

    // 0x18072db6b: mov rcx, r11
    rcx = v6733;

    // 0x18072db72: mov rbx, r11
    rbx = v6733;

    // 0x18072db96: mov r12, qword ptr [rbp - 0x38]
    r12 = v2877;

    // 0x18072dbae: imul r14, rax
    r14 = v6813;

    // 0x18072dbb2: or rcx, rsi
    rcx = v6715;

    // 0x18072dbc3: mov r11, rdi
    r11 = v6600;

    // 0x18072dbc6: xor r11, r9
    r11 = v6834;

    // 0x18072dbcd: mov rcx, r11
    rcx = v6845;

    // 0x18072dbd4: mov rbx, r11
    rbx = v6845;

    // 0x18072dbfd: mov rbx, rax
    rbx = v6916;

    // 0x18072dc0a: mov r11, rdi
    r11 = v6600;

    // 0x18072dc0d: xor r11, r9
    r11 = v6920;

    // 0x18072dc14: mov rcx, r11
    rcx = v6931;

    // 0x18072dc1b: mov rax, r11
    rax = v6931;

    // 0x18072dc2b: mov r13, rbx
    r13 = v6962;

    // 0x18072dc43: mov rsi, rax
    rsi = v6993;

    // 0x18072dc56: mov rax, qword ptr [rbp - 0x118]
    rax = v5234;

    // 0x18072dc5d: mov rbx, rax
    rbx = v7031;

    // 0x18072dc60: xor rbx, r9
    rbx = v7029;

    // 0x18072dc67: mov rcx, rbx
    rcx = v7042;

    // 0x18072dc6e: mov r11, rbx
    r11 = v7042;

    // 0x18072dc96: mov rbx, rax
    rbx = v7031;

    // 0x18072dc99: xor rbx, r9
    rbx = v7092;

    // 0x18072dca0: mov rcx, rbx
    rcx = v7103;

    // 0x18072dca7: mov rsi, rbx
    rsi = v7103;

    // 0x18072dcd2: mov rbx, rax
    rbx = v7031;

    // 0x18072dcd5: xor rbx, r11
    rbx = v7159;

    // 0x18072dcdc: mov rcx, rbx
    rcx = v7170;

    // 0x18072dce3: mov r15, rbx
    r15 = v7170;

    // 0x18072dd04: imul r8, r13
    r8 = v7073;

    // 0x18072dd19: mov rbx, rax
    rbx = v7031;

    // 0x18072dd1c: mov rdx, rax
    rdx = v7031;

    // 0x18072dd1f: xor rbx, r9
    rbx = v7239;

    // 0x18072dd26: mov rcx, rbx
    rcx = v7252;

    // 0x18072dd2d: mov r15, rbx
    r15 = v7252;

    // 0x18072dd60: mov rbx, rdx
    rbx = v7243;

    // 0x18072dd63: xor rbx, r9
    rbx = v7325;

    // 0x18072dd6a: mov rcx, rbx
    rcx = v7336;

    // 0x18072dd71: mov r15, rbx
    r15 = v7336;

    // 0x18072dda2: mov r13, qword ptr [rbp - 0x78]
    r13 = v3785;

    // 0x18072dda6: mov rbx, r13
    rbx = v7429;

    // 0x18072dda9: xor rbx, r9
    rbx = v7427;

    // 0x18072ddb0: mov rcx, rbx
    rcx = v7440;

    // 0x18072ddb7: mov r11, rbx
    r11 = v7440;

    // 0x18072dddf: mov rbx, r13
    rbx = v7429;

    // 0x18072dde2: xor rbx, r9
    rbx = v7490;

    // 0x18072dde9: mov rcx, rbx
    rcx = v7501;

    // 0x18072ddf0: mov r15, rbx
    r15 = v7501;

    // 0x18072de0e: mov rbx, r13
    rbx = v7429;

    // 0x18072de11: xor rbx, r9
    rbx = v7548;

    // 0x18072de18: mov rcx, rbx
    rcx = v7559;

    // 0x18072de1f: mov r12, rbx
    r12 = v7559;

    // 0x18072de51: mov rax, qword ptr [rbp - 8]
    rax = v4081;

    // 0x18072de57: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3689;

    // 0x18072de67: add r15, rsi
    r15 = v7643;

    // 0x18072de81: imul r12, rax
    r12 = v7661;

    // 0x18072de97: mov rdx, r13
    rdx = v7429;

    // 0x18072de9a: xor rdx, r9
    rdx = v7702;

    // 0x18072dea1: mov rcx, rdx
    rcx = v7713;

    // 0x18072dea8: mov rax, rdx
    rax = v7713;

    // 0x18072ded3: mov r9, rdx
    r9 = v7781;

    // 0x18072dee0: mov rdx, r13
    rdx = v7429;

    // 0x18072dee3: xor rdx, rax
    rdx = v7790;

    // 0x18072deea: mov rcx, rdx
    rcx = v7801;

    // 0x18072def1: mov rbx, rdx
    rbx = v7801;

    // 0x18072df0c: mov rax, rbx
    rax = v7841;

    // 0x18072df18: sub rax, rsi
    rax = v7877;

    // 0x18072df42: mov r8, r9
    r8 = v7788;

    // 0x18072df50: add rax, rcx
    rax = v7929;

    // 0x18072df5a: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3746;

    // 0x18072df61: sub rsi, r13
    rsi = v7973;

    // 0x18072df64: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7975;

    // 0x18072df69: mov r11, qword ptr [rbp - 0x38]
    r11 = v7367;

    // 0x18072df6d: mov rdx, r11
    rdx = v7987;

    // 0x18072df70: mov r9, qword ptr [rbp - 0x48]
    r9 = v6962;

    // 0x18072df74: or rdx, r9
    rdx = v7991;

    // 0x18072df77: mov rax, rdx
    rax = v7993;

    // 0x18072df7a: mov r12, qword ptr [rbp - 0x68]
    r12 = v6793;

    // 0x18072df8b: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v2805;

    // 0x18072df92: imul r10, rcx
    r10 = t73;

    // 0x18072df96: add rsi, r13
    rsi = v7983;

    // 0x18072df99: sub r10, rsi
    r10 = t74;

    // 0x18072df9c: imul r10, rax
    r10 = v8027;

    // 0x18072dfa0: mov rax, rcx
    rax = v8013;

    // 0x18072dfa3: sub rax, rsi
    rax = t75;

    // 0x18072dfa6: sub rax, r10
    rax = t76;

    // 0x18072dfa9: add r10, rsi
    r10 = t77;

    // 0x18072dfac: or r8, qword ptr [rbp - 0x88]
    r8 = v7669;

    // 0x18072dfb3: imul rax, r8
    rax = v8049;

    // 0x18072dfb7: add r10, rax
    r10 = t78;

    // 0x18072dfc1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3907;

    // 0x18072dfc5: mov rax, qword ptr [rbp - 0xc8]
    rax = v2924;

    // 0x18072dfcc: sub rcx, rax
    rcx = t79;

    // 0x18072dfcf: imul rcx, r8
    rcx = v8099;

    // 0x18072dfd3: mov r15, r8
    r15 = v8065;

    // 0x18072dfd6: add rcx, rax
    rcx = t80;

    // 0x18072dfea: mov r8, rdi
    r8 = v6600;

    // 0x18072dfed: xor r8, rax
    r8 = v8132;

    // 0x18072dff4: mov rcx, r8
    rcx = v8143;

    // 0x18072dffb: mov r10, r8
    r10 = v8143;

    // 0x18072e028: xor rdi, rax
    rdi = v8200;

    // 0x18072e02f: mov rcx, rdi
    rcx = v8209;

    // 0x18072e036: mov r8, rdi
    r8 = v8209;

    // 0x18072e05b: imul r10, r12
    r10 = v8269;

    // 0x18072e08e: imul rax, r9
    rax = v8308;

    // 0x18072e0a5: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3022;

    // 0x18072e0ac: sub rdi, rsi
    rdi = t81;

    // 0x18072e0af: sub rdi, r10
    rdi = t82;

    // 0x18072e0b6: sub rdi, rax
    rdi = t83;

    // 0x18072e0b9: sub rdi, r8
    rdi = v8368;

    // 0x18072e0c6: add rsi, rdi
    rsi = t84;

    // 0x18072e0cc: add rax, r8
    rax = v8394;

    // 0x18072e0dc: imul rsi, r15
    rsi = v8386;

    // 0x18072e0e0: add rcx, rsi
    rcx = t85;

    // 0x18072e0f4: mov r13, qword ptr [rbp - 0x120]
    r13 = v2996;

    // 0x18072e0fb: imul rax, r13
    rax = t86;

    // 0x18072e0ff: mov ecx, eax
    rcx = t87;

    // 0x18072e106: and ecx, edi
    rcx = t88;

    // 0x18072e108: mov rsi, rax
    rsi = v8447;

    // 0x18072e10b: shr rsi, 0x22
    rsi = t89;

    // 0x18072e10f: and esi, edi
    rsi = t90;

    // 0x18072e111: mov rdi, rax
    rdi = v8447;

    // 0x18072e114: shr rdi, 0x1f
    rdi = t91;

    // 0x18072e118: mov r8d, edi
    r8 = t92;

    // 0x18072e11b: and r8d, 7
    r8 = t93;

    // 0x18072e11f: lea esi, [r8 + rsi*8]
    rsi = t94;

    // 0x18072e123: and edi, 0x3ff00000
    rdi = t95;

    // 0x18072e129: or edi, esi
    rdi = t96;

    // 0x18072e12b: shl ecx, 3
    rcx = t97;

    // 0x18072e12e: mov esi, eax
    rsi = t98;

    // 0x18072e130: and esi, 0x7ffe0000
    rsi = t99;

    // 0x18072e136: lea rsi, [rcx + rsi*8]
    rsi = t100;

    // 0x18072e13d: adc edi, 0
    rdi = t101;

    // 0x18072e140: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4350;

    // 0x18072e147: mov r8, qword ptr [rbp - 0x160]
    r8 = v4378;

    // 0x18072e158: shl rdi, 0x22
    rdi = t102;

    // 0x18072e15c: or rdi, rsi
    rdi = t103;

    // 0x18072e169: imul rcx, rdi
    rcx = t104;

    // 0x18072e16d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v2970;

    // 0x18072e171: sub rcx, rsi
    rcx = v8587;

    // 0x18072e174: imul rcx, r12
    rcx = v8593;

    // 0x18072e186: sub rdi, rcx
    rdi = t105;

    // 0x18072e189: imul rdi, rdx
    rdi = v8611;

    // 0x18072e18d: add rdi, rcx
    rdi = t106;

    // 0x18072e190: add rsi, rdi
    rsi = v8623;

    // 0x18072e193: neg rdi
    rdi = t107;

    // 0x18072e196: imul rdi, r15
    rdi = v8639;

    // 0x18072e19a: add rdi, rsi
    rdi = t108;

    // 0x18072e1a4: mov r14, qword ptr [rbp - 0x58]
    r14 = v3035;

    // 0x18072e1b5: mov rbx, rdx
    rbx = v8672;

    // 0x18072e1b8: xor rbx, r11
    rbx = v8674;

    // 0x18072e1bf: mov rcx, rbx
    rcx = v8685;

    // 0x18072e1c6: mov r10, rbx
    r10 = v8685;

    // 0x18072e1da: mov r8, rdx
    r8 = v8672;

    // 0x18072e1dd: xor r8, rdi
    r8 = v8714;

    // 0x18072e1e4: mov rcx, r8
    rcx = v8725;

    // 0x18072e1eb: mov rsi, r8
    rsi = v8725;

    // 0x18072e21d: mov r9, rdx
    r9 = v8672;

    // 0x18072e220: xor r9, r8
    r9 = v8792;

    // 0x18072e227: mov rcx, r9
    rcx = v8803;

    // 0x18072e22e: mov r10, r9
    r10 = v8803;

    // 0x18072e25c: xor rdx, rdi
    rdx = v8866;

    // 0x18072e263: mov rcx, rdx
    rcx = v8875;

    // 0x18072e26a: mov r9, rdx
    r9 = v8875;

    // 0x18072e271: shr r9, cl
    r9 = v8890;

    // 0x18072e2ee: mov rsi, qword ptr [rbp - 0x190]
    rsi = v4715;

    // 0x18072e2f5: mov rdi, qword ptr [rbp - 0x180]
    rdi = v4777;

    // 0x18072e306: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4466;

    // 0x18072e30d: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4587;

    // 0x18072e33b: mov r8, qword ptr [rbp - 0x78]
    r8 = v3785;

    // 0x18072e33f: mov r9, r8
    r9 = v9209;

    // 0x18072e348: mov rdx, rcx
    rdx = v9221;

    // 0x18072e34e: mov rsi, r9
    rsi = v9213;

    // 0x18072e351: sub r9, rdx
    r9 = v9213;

    // 0x18072e35e: mov rdi, rcx
    rdi = v9221;

    // 0x18072e361: and rdi, rdx
    rdi = v9248;

    // 0x18072e364: and rsi, rdx
    rsi = v9248;

    // 0x18072e384: and r9, rdx
    r9 = v9248;

    // 0x18072e38d: mov rcx, qword ptr [rbp - 0x170]
    rcx = v5189;

    // 0x18072e394: mov rdx, qword ptr [rbp - 0x168]
    rdx = v5261;

    // 0x18072e39b: add ecx, edx
    rcx = t109;

    // 0x18072e39d: add ecx, 0xbe860000
    rcx = t110;

    // 0x18072e3aa: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2983;

    // 0x18072e3ae: sub r9, rcx
    r9 = t111;

    // 0x18072e3b1: add r9, r8
    r9 = t112;

    // 0x18072e3b8: imul r9, r15
    r9 = v9399;

    // 0x18072e3bc: add r9, rcx
    r9 = t113;

    // 0x18072e3c3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3907;

    // 0x18072e3c7: sub rax, rcx
    rax = v8447;

    // 0x18072e3ca: imul rax, r12
    rax = v9443;

    // 0x18072e3ce: add rax, rcx
    rax = v9451;

    // 0x18072e3db: mov r8, qword ptr [rbp - 0x10]
    r8 = v8249;

    // 0x18072e3f0: sub rsi, rax
    rsi = t114;

    // 0x18072e3fd: add rdi, rsi
    rdi = t115;

    // 0x18072e400: imul rdi, qword ptr [rbp - 0x48]
    rdi = v9490;

    // 0x18072e405: sub rdx, rax
    rdx = t116;

    // 0x18072e408: sub rdx, rdi
    rdx = t117;

    // 0x18072e415: add rsi, rdx
    rsi = t118;

    // 0x18072e418: sub r13, rax
    r13 = t119;

    // 0x18072e41b: add rax, rdi
    rax = t120;

    // 0x18072e41e: sub r13, rdi
    r13 = t121;

    // 0x18072e426: add rax, rsi
    rax = v9536;

    // 0x18072e429: sub r13, rsi
    r13 = v9544;

    // 0x18072e42c: imul r13, r15
    r13 = v9564;

    // 0x18072e430: add r13, rax
    r13 = t122;

    // 0x18072e448: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3009;

    // 0x18072e44f: sub rax, rcx
    rax = t123;

    // 0x18072e45c: add rdi, rax
    rdi = t124;

    // 0x18072e47c: mov rdx, qword ptr [rbp - 0x80]
    rdx = v5694;

    // 0x18072e482: add rax, rax
    rax = v9647;

    // 0x18072e485: lea r11, [rdx + r9]
    r11 = v9635;

    // 0x18072e489: mov r15, rdx
    r15 = v9645;

    // 0x18072e48c: mov r10, r11
    r10 = v9662;

    // 0x18072e48f: sub r11, rax
    r11 = v9662;

    // 0x18072e4ac: mov rax, rdx
    rax = v9687;

    // 0x18072e4b8: mov rbx, rax
    rbx = v9699;

    // 0x18072e4bf: mov rax, rdx
    rax = v9687;

    // 0x18072e4c9: mov rsi, qword ptr [rbp - 0x148]
    rsi = v5727;

    // 0x18072e4d3: mov r8, qword ptr [rbp - 0x20]
    r8 = v5765;

    // 0x18072e4de: mov rsi, qword ptr [rbp - 0x150]
    rsi = v5747;

    // 0x18072e4f3: mov r14, r11
    r14 = v9668;

    // 0x18072e4f6: lea rbx, [r11 + r8]
    rbx = v9668;

    // 0x18072e4fd: add r11, r11
    r11 = v9791;

    // 0x18072e500: mov r8, rbx
    r8 = v9789;

    // 0x18072e503: sub rbx, r11
    rbx = v9789;

    // 0x18072e506: imul rdi, r12
    rdi = v9616;

    // 0x18072e50a: add rcx, rdi
    rcx = t125;

    // 0x18072e53b: mov r15, qword ptr [rbp - 0xc0]
    r15 = v4832;

    // 0x18072e542: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v5042;

    // 0x18072e549: mov r13d, dword ptr [rbp - 0x30]
    r13 = t110;

    // 0x18072e55a: mov rsi, qword ptr [rbp - 0x188]
    rsi = v5576;

    // 0x18072e561: mov r8, qword ptr [rbp - 0x178]
    r8 = v5637;

    // 0x18072e57d: or r11, rbx
    r11 = v9875;

    // 0x18072e58e: sub rsi, rcx
    rsi = t126;

    // 0x18072e591: imul rsi, qword ptr [rbp - 0x48]
    rsi = v9977;

    // 0x18072e596: sub r11, rcx
    r11 = t127;

    // 0x18072e599: add rcx, rsi
    rcx = t128;

    // 0x18072e59c: sub r11, rsi
    r11 = t129;

    // 0x18072e59f: add rsi, rdi
    rsi = t130;

    // 0x18072e5a7: add rcx, r11
    rcx = v9997;

    // 0x18072e5aa: add rsi, r11
    rsi = v10013;

    // 0x18072e5ad: neg rsi
    rsi = t131;

    // 0x18072e5b0: imul rsi, qword ptr [rbp - 0x60]
    rsi = v10041;

    // 0x18072e5b5: add rsi, rcx
    rsi = t132;

    // 0x18072e5bf: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4759;

    // 0x18072e5c6: mov rsi, rcx
    rsi = v10072;

    // 0x18072e5c9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3978;

    // 0x18072e5cd: add rsi, rdi
    rsi = v10076;

    // 0x18072e5d2: add rcx, rcx
    rcx = v10086;

    // 0x18072e5d5: mov rdi, rcx
    rdi = v10093;

    // 0x18072e5df: mov r11, rsi
    r11 = v10078;

    // 0x18072e5e2: sub r11, rcx
    r11 = v10114;

    // 0x18072e5ec: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v4486;

    // 0x18072e5f6: add rbx, rsi
    rbx = v10078;

    // 0x18072e5f9: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5238;

    // 0x18072e600: mov rcx, r8
    rcx = v10152;

    // 0x18072e603: add rcx, rbx
    rcx = v10144;

    // 0x18072e606: sub rcx, rdi
    rcx = v10156;

    // 0x18072e609: sub rbx, rdi
    rbx = v10144;

    // 0x18072e60c: add r11, r11
    r11 = v10137;

    // 0x18072e616: sub rbx, r11
    rbx = v10172;

    // 0x18072e623: mov r14, qword ptr [rbp - 0x118]
    r14 = v5234;

    // 0x18072e62a: mov r13, qword ptr [rbp - 0x80]
    r13 = v5694;

    // 0x18072e632: add rdi, rcx
    rdi = v10164;

    // 0x18072e635: add rbx, rbx
    rbx = v10218;

    // 0x18072e638: sub rcx, r11
    rcx = v10164;

    // 0x18072e63b: mov r9, rcx
    r9 = v10247;

    // 0x18072e63e: sub r9, rbx
    r9 = v10255;

    // 0x18072e64b: mov rsi, r13
    rsi = v10227;

    // 0x18072e64e: mov r13, rcx
    r13 = v10247;

    // 0x18072e651: add rcx, rsi
    rcx = v10283;

    // 0x18072e654: mov rsi, qword ptr [rbp - 0x198]
    rsi = v5823;

    // 0x18072e65e: add r8, rdi
    r8 = v10231;

    // 0x18072e661: sub rcx, rbx
    rcx = v10287;

    // 0x18072e66f: sub rcx, r10
    rcx = v10307;

    // 0x18072e672: sub rdi, r11
    rdi = v10231;

    // 0x18072e675: sub rdi, rbx
    rdi = v10336;

    // 0x18072e678: mov r12, rdi
    r12 = v10344;

    // 0x18072e67b: sub r12, r10
    r12 = v10352;

    // 0x18072e689: add rcx, rcx
    rcx = v10384;

    // 0x18072e68c: mov r10, r12
    r10 = v10354;

    // 0x18072e68f: sub r10, rcx
    r10 = v10399;

    // 0x18072e69c: sub r8, rcx
    r8 = v10299;

    // 0x18072e69f: sub r8, r11
    r8 = v10420;

    // 0x18072e6a2: sub r8, rbx
    r8 = v10428;

    // 0x18072e6a5: add r14, r14
    r14 = v10411;

    // 0x18072e6a8: sub r8, r14
    r8 = v10436;

    // 0x18072e6ae: mov r11, qword ptr [rbp - 0x1d8]
    r11 = v4924;

    // 0x18072e6b8: mov r11d, r11d
    r11 = t133;

    // 0x18072e6bb: add r8, r11
    r8 = v10472;

    // 0x18072e6be: add r9, r9
    r9 = v10464;

    // 0x18072e6c1: sub r8, r9
    r8 = v10474;

    // 0x18072e6c4: mov r9d, r8d
    r9 = t133;

    // 0x18072e6c7: and r9d, 0xa5eaa1a6
    r9 = t134;

    // 0x18072e6ce: add r9, r9
    r9 = t135;

    // 0x18072e6d1: sub r8, r9
    r8 = t136;

    // 0x18072e6da: add r9, r8
    r9 = t137;

    // 0x18072e6f5: and r9, r11
    r9 = t138;

    // 0x18072e6f8: or r9, r8
    r9 = v10545;

    // 0x18072e705: imul rsi, r9
    rsi = t139;

    // 0x18072e728: mov r8, rsi
    r8 = v10587;

    // 0x18072e72b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9699;

    // 0x18072e72f: imul rsi, qword ptr [rbp - 0xf8]
    rsi = t140;

    // 0x18072e737: imul rax, qword ptr [rbp - 0x108]
    rax = t141;

    // 0x18072e73f: imul rdx, qword ptr [rbp - 0x100]
    rdx = t142;

    // 0x18072e747: add rdx, rax
    rdx = t143;

    // 0x18072e74a: shl rdx, 0x11
    rdx = t144;

    // 0x18072e74e: add rdx, rsi
    rdx = t145;

    // 0x18072e751: add rdi, r8
    rdi = v10595;

    // 0x18072e754: mov r14, r8
    r14 = v10595;

    // 0x18072e75b: mov r8, qword ptr [rbp - 0x20]
    r8 = v9768;

    // 0x18072e75f: lea rax, [r8 + rdi]
    rax = v10634;

    // 0x18072e763: sub rdi, rcx
    rdi = v10634;

    // 0x18072e766: mov r9d, edx
    r9 = t146;

    // 0x18072e76d: sub r9, rcx
    r9 = v10668;

    // 0x18072e770: add r9, rax
    r9 = t147;

    // 0x18072e773: mov rbx, r10
    rbx = v10401;

    // 0x18072e779: add r10, r10
    r10 = v10699;

    // 0x18072e77c: mov rax, rdi
    rax = v10659;

    // 0x18072e77f: sub rax, r10
    rax = v10714;

    // 0x18072e782: mov r12, rax
    r12 = v10716;

    // 0x18072e788: mov r15, rdi
    r15 = v10659;

    // 0x18072e78b: add rdi, r8
    rdi = v10659;

    // 0x18072e78e: sub r9, r10
    r9 = v10689;

    // 0x18072e791: sub rdi, r10
    rdi = v10735;

    // 0x18072e794: add rax, rax
    rax = v10726;

    // 0x18072e797: sub r9, rax
    r9 = v10743;

    // 0x18072e79a: mov rcx, rdi
    rcx = v10751;

    // 0x18072e79d: sub rcx, rax
    rcx = v10775;

    // 0x18072e7a6: and eax, edx
    rax = t148;

    // 0x18072e7a8: add rax, rax
    rax = t149;

    // 0x18072e7ab: mov rsi, r9
    rsi = v10767;

    // 0x18072e7ae: sub r9, rax
    r9 = t150;

    // 0x18072e7b1: mov rax, r11
    rax = v10543;

    // 0x18072e7b4: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v10116;

    // 0x18072e7be: mov r8, qword ptr [rbp - 0xf0]
    r8 = v10172;

    // 0x18072e7c8: mov r10, qword ptr [rbp - 0xa8]
    r10 = v10199;

    // 0x18072e7d5: mov r14, qword ptr [rbp - 0xb0]
    r14 = v10257;

    // 0x18072e7df: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10307;

    // 0x18072e7f8: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3035;

    // 0x18072e7fc: mov rbx, qword ptr [rbp - 0x18]
    rbx = v10561;

    // 0x18072e800: sub rbx, rcx
    rbx = v10930;

    // 0x18072e803: imul rbx, qword ptr [rbp - 0x68]
    rbx = v10932;

    // 0x18072e80c: add rcx, rbx
    rcx = v10940;

    // 0x18072e820: mov r15, r12
    r15 = v10992;

    // 0x18072e823: and rsi, rax
    rsi = t151;

    // 0x18072e839: mov r12, r8
    r12 = v10837;

    // 0x18072e83c: mov r8, rdx
    r8 = v10828;

    // 0x18072e842: mov rax, qword ptr [rbp - 0x1e8]
    rax = v5327;

    // 0x18072e849: mov rdx, qword ptr [rbp - 0x1e0]
    rdx = v5455;

    // 0x18072e859: mov rax, qword ptr [rbp - 0xb8]
    rax = v10078;

    // 0x18072e86a: mov rax, qword ptr [rbp - 0x1b0]
    rax = v6025;

    // 0x18072e871: mov rdx, qword ptr [rbp - 0x1a8]
    rdx = v6098;

    // 0x18072e882: mov rdx, qword ptr [rbp - 0x1c8]
    rdx = v5703;

    // 0x18072e889: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v5853;

    // 0x18072e894: mov rdx, qword ptr [rbp - 0x10]
    rdx = v10595;

    // 0x18072e8ea: mov r11, qword ptr [rbp - 0x28]
    r11 = v10910;

    // 0x18072e8f7: mov rsi, r15
    rsi = v10999;

    // 0x18072e903: mov rax, r11
    rax = v11265;

    // 0x18072e90a: mov r15, qword ptr [rbp - 0xf8]
    r15 = v11151;

    // 0x18072e92c: mov r11, qword ptr [rbp - 0x10]
    r11 = v10595;

    // 0x18072e942: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10974;

    // 0x18072e959: and r9, r11
    r9 = t152;

    // 0x18072e95c: mov r11, qword ptr [rbp - 0x108]
    r11 = v11001;

    // 0x18072e966: adc eax, r13d
    rax = t153;

    // 0x18072e983: mov rcx, qword ptr [rbp - 0x50]
    rcx = v6149;

    // 0x18072e987: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v6177;

    // 0x18072e98e: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v6205;

    // 0x18072e9a0: mov r12, qword ptr [rbp - 0x1f0]
    r12 = v2673;

    // 0x18072e9a7: mov r10, qword ptr [rbp - 0x138]
    r10 = v7954;

    // 0x18072e9b2: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v8076;

    // 0x18072e9be: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v8113;

    // 0x18072e9ca: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v8424;

    // 0x18072e9d9: mov rcx, qword ptr [rbp - 0x98]
    rcx = v8651;

    // 0x18072e9e8: mov rcx, qword ptr [rbp - 0x78]
    rcx = v9422;

    // 0x18072e9f4: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9576;

    // 0x18072ea03: adc edx, dword ptr [rbp - 8]
    rdx = t154;

    // 0x18072ea06: mov rcx, qword ptr [rbp - 0x110]
    rcx = v10053;

    // 0x18072ea15: sub edx, eax
    rdx = t155;

    // 0x18072ea17: shl rdx, 0x22
    rdx = t156;

    // 0x18072ea1b: or rdx, r9
    rdx = t157;

    // 0x18072ea28: imul rax, rdx
    rax = t158;

    // 0x18072ea2c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v10955;

    // 0x18072ea30: sub rax, rcx
    rax = t159;

    // 0x18072ea33: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6962;

    // 0x18072ea37: imul rax, rdi
    rax = v11696;

    // 0x18072ea3b: sub rdx, rcx
    rdx = t160;

    // 0x18072ea3e: add rcx, rax
    rcx = t161;

    // 0x18072ea41: sub rdx, rax
    rdx = t162;

    // 0x18072ea44: add rax, qword ptr [rbp - 0x18]
    rax = t163;

    // 0x18072ea48: mov r8, qword ptr [rbp - 0x38]
    r8 = v7367;

    // 0x18072ea50: add rcx, rdx
    rcx = v11718;

    // 0x18072ea53: add rax, rdx
    rax = v11734;

    // 0x18072ea56: neg rax
    rax = t164;

    // 0x18072ea59: imul rax, qword ptr [rbp - 0x60]
    rax = v11764;

    // 0x18072ea5e: add rax, rcx
    rax = t165;

    // 0x18072ea7a: imul rax, rdi
    rax = v11797;

    // 0x18072ea7e: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7841;

    // 0x18072eaa9: mov r11, qword ptr [rbp - 0x140]
    r11 = v7788;

    // 0x18072eab4: add rdx, rcx
    rdx = v11839;

    // 0x18072eac9: mov rax, qword ptr [rbp - 0x1b8]
    rax = v6571;

    // 0x18072ead0: imul rcx, rax
    rcx = v11872;

    // 0x18072eae5: imul rdx, rax
    rdx = v11888;

    // 0x18072eaf6: imul rax, qword ptr [rbp - 0x68]
    rax = v11896;

    // 0x18072eb0b: imul rsi, rdi
    rsi = v11918;

    // 0x18072eb23: sub rdx, rdi
    rdx = v11930;

    // 0x18072eb33: imul r8, qword ptr [rbp - 0x88]
    r8 = v11962;

    // 0x18072eb55: add rax, rdi
    rax = v12004;

    // 0x18072eb5b: add rax, r9
    rax = v12020;

    // 0x18072eb75: pop rbp
    rbp = v2057;

    // 0x1803ef91f: mov rsp, r12
    rsp = v11550;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11565;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v11578;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v11591;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v11604;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11617;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11630;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v11652;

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
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11776;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x18019f203: mov rdi, rcx
    rdi = v12094;

    // 0x18019f210: mov r8, rcx
    r8 = v12094;

    // 0x18019f213: imul r8, rax
    r8 = t166;

    // 0x18019f217: mov r14, r8
    r14 = v12232;

    // 0x18019f21a: shr r14, 0x20
    r14 = t167;

    // 0x18019f21e: mov rcx, r8
    rcx = v12232;

    // 0x18019f221: shr rcx, 0x3c
    rcx = t168;

    // 0x18019f225: shr r14, cl
    r14 = t169;

    // 0x18019f228: mov rsi, rdx
    rsi = v12096;

    // 0x18019f22b: xor r14, r8
    r14 = t170;

    // 0x18019f22e: imul r14, rax
    r14 = t171;

    // 0x18019f232: xor r14, rdi
    r14 = t172;

    // 0x18019f23f: imul rax, r14
    rax = t173;

    // 0x18019f24a: neg rax
    rax = t174;

    // 0x18019f24d: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x18019f25b: imul rax, r14
    rax = t175;

    // 0x18019f266: neg rax
    rax = t176;

    // 0x18019f269: mov rbx, qword ptr [rdx + rax]
    rbx = 0x0;

    // 0x18019f277: imul rax, r14
    rax = t177;

    // 0x18019f282: neg rax
    rax = t178;

    // 0x18019f285: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x18019f293: imul rax, r14
    rax = t179;

    // 0x18019f2a1: xor r8, rdi
    r8 = t180;

    // 0x18019f2a4: xor r8, rax
    r8 = t181;

    // 0x18019f2b1: imul rax, r14
    rax = t182;

    // 0x18019f2bc: sub r9, rax
    r9 = t183;

    // 0x18019f2bf: call r9
    rsp = 0x7fff001fefa8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t184;
    *(uint8_t*)0x7fff001fee4e = t185;
    *(uint8_t*)0x7fff001fee4d = t186;
    *(uint8_t*)0x7fff001fee4c = t187;
    *(uint8_t*)0x7fff001fee4b = t188;
    *(uint8_t*)0x7fff001fee4a = t189;
    *(uint8_t*)0x7fff001fee49 = t190;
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
    *(uint8_t*)0x7fff001fee7f = t191;
    *(uint8_t*)0x7fff001fee7e = t192;
    *(uint8_t*)0x7fff001fee7d = t193;
    *(uint8_t*)0x7fff001fee7c = t194;
    *(uint8_t*)0x7fff001fee7b = t195;
    *(uint8_t*)0x7fff001fee7a = t196;
    *(uint8_t*)0x7fff001fee79 = t197;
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
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t198;
    *(uint8_t*)0x7fff001fee26 = t199;
    *(uint8_t*)0x7fff001fee25 = t200;
    *(uint8_t*)0x7fff001fee24 = t201;
    *(uint8_t*)0x7fff001fee23 = t202;
    *(uint8_t*)0x7fff001fee22 = t203;
    *(uint8_t*)0x7fff001fee21 = t204;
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
    *(uint8_t*)0x7fff001feebf = t205;
    *(uint8_t*)0x7fff001feebe = t206;
    *(uint8_t*)0x7fff001feebd = t207;
    *(uint8_t*)0x7fff001feebc = t208;
    *(uint8_t*)0x7fff001feebb = t209;
    *(uint8_t*)0x7fff001feeba = t210;
    *(uint8_t*)0x7fff001feeb9 = t211;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t212;
    *(uint8_t*)0x7fff001feec6 = t213;
    *(uint8_t*)0x7fff001feec5 = t214;
    *(uint8_t*)0x7fff001feec4 = t215;
    *(uint8_t*)0x7fff001feec3 = t216;
    *(uint8_t*)0x7fff001feec2 = t217;
    *(uint8_t*)0x7fff001feec1 = t218;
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
    *(uint8_t*)0x7fff001feee7 = t219;
    *(uint8_t*)0x7fff001feee6 = t220;
    *(uint8_t*)0x7fff001feee5 = t221;
    *(uint8_t*)0x7fff001feee4 = t222;
    *(uint8_t*)0x7fff001feee3 = t223;
    *(uint8_t*)0x7fff001feee2 = t224;
    *(uint8_t*)0x7fff001feee1 = t225;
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
    *(uint8_t*)0x7fff001feeff = t226;
    *(uint8_t*)0x7fff001feefe = t227;
    *(uint8_t*)0x7fff001feefd = t228;
    *(uint8_t*)0x7fff001feefc = t229;
    *(uint8_t*)0x7fff001feefb = t230;
    *(uint8_t*)0x7fff001feefa = t231;
    *(uint8_t*)0x7fff001feef9 = t232;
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
    *(uint8_t*)0x7fff001fef0f = t233;
    *(uint8_t*)0x7fff001fef0e = t234;
    *(uint8_t*)0x7fff001fef0d = t235;
    *(uint8_t*)0x7fff001fef0c = t236;
    *(uint8_t*)0x7fff001fef0b = t237;
    *(uint8_t*)0x7fff001fef0a = t238;
    *(uint8_t*)0x7fff001fef09 = t239;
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
    *(uint8_t*)0x7fff001fef37 = t240;
    *(uint8_t*)0x7fff001fef36 = t241;
    *(uint8_t*)0x7fff001fef35 = t242;
    *(uint8_t*)0x7fff001fef34 = t243;
    *(uint8_t*)0x7fff001fef33 = t244;
    *(uint8_t*)0x7fff001fef32 = t245;
    *(uint8_t*)0x7fff001fef31 = t246;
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
    *(uint8_t*)0x7fff001fef67 = t247;
    *(uint8_t*)0x7fff001fef66 = t248;
    *(uint8_t*)0x7fff001fef65 = t249;
    *(uint8_t*)0x7fff001fef64 = t250;
    *(uint8_t*)0x7fff001fef63 = t251;
    *(uint8_t*)0x7fff001fef62 = t252;
    *(uint8_t*)0x7fff001fef61 = t253;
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
    *(uint8_t*)0x7fff001fef7f = t254;
    *(uint8_t*)0x7fff001fef7e = t255;
    *(uint8_t*)0x7fff001fef7d = t256;
    *(uint8_t*)0x7fff001fef7c = t257;
    *(uint8_t*)0x7fff001fef7b = t258;
    *(uint8_t*)0x7fff001fef7a = t259;
    *(uint8_t*)0x7fff001fef79 = t260;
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
    *(uint8_t*)0x7fff001fefbf = t261;
    *(uint8_t*)0x7fff001fefbe = t262;
    *(uint8_t*)0x7fff001fefbd = t263;
    *(uint8_t*)0x7fff001fefbc = t264;
    *(uint8_t*)0x7fff001fefbb = t265;
    *(uint8_t*)0x7fff001fefba = t266;
    *(uint8_t*)0x7fff001fefb9 = t267;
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

    // 0x1803bd6a1: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180189c70: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180189c81: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x18072cf69: push rbp
    *(uint8_t*)0x7fff001fee37 = t261;
    *(uint8_t*)0x7fff001fee36 = t262;
    *(uint8_t*)0x7fff001fee35 = t263;
    *(uint8_t*)0x7fff001fee34 = t264;
    *(uint8_t*)0x7fff001fee33 = t265;
    *(uint8_t*)0x7fff001fee32 = t266;
    *(uint8_t*)0x7fff001fee31 = t267;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x18072cf78: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x31;
    *(uint8_t*)0x7fff001fed06 = 0xd3;
    *(uint8_t*)0x7fff001fed05 = 0xb8;
    *(uint8_t*)0x7fff001fed04 = 0x40;
    *(uint8_t*)0x7fff001fed03 = 0x8f;
    *(uint8_t*)0x7fff001fed02 = 0x56;
    *(uint8_t*)0x7fff001fed01 = 0xa1;
    *(uint64_t*)0x7fff001fed00 = v2792;

    // 0x18072cf84: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t268;
    *(uint8_t*)0x7fff001fed5e = t269;
    *(uint8_t*)0x7fff001fed5d = t270;
    *(uint8_t*)0x7fff001fed5c = t271;
    *(uint8_t*)0x7fff001fed5b = t272;
    *(uint8_t*)0x7fff001fed5a = t273;
    *(uint8_t*)0x7fff001fed59 = t274;
    *(uint64_t*)0x7fff001fed58 = v2805;

    // 0x18072cf90: mov qword ptr [rbp - 0x1f8], rax
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x1;
    *(uint8_t*)0x7fff001fec3b = 0x7f;
    *(uint8_t*)0x7fff001fec3a = 0xff;
    *(uint8_t*)0x7fff001fec39 = 0xb6;
    *(uint64_t*)0x7fff001fec38 = v2818;

    // 0x18072cfbe: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5bd4d4a285bc2abb;

    // 0x18072cfd2: cmp rsi, rdx
    *(bytes<0>*)<sym> = 0x5bd4d4a285bc2abc;

    // 0x18072cfdf: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2877;

    // 0x18072d005: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t275;
    *(uint8_t*)0x7fff001fed6e = t276;
    *(uint8_t*)0x7fff001fed6d = t277;
    *(uint8_t*)0x7fff001fed6c = t278;
    *(uint8_t*)0x7fff001fed6b = t279;
    *(uint8_t*)0x7fff001fed6a = t280;
    *(uint8_t*)0x7fff001fed69 = t281;
    *(uint64_t*)0x7fff001fed68 = v2924;

    // 0x18072d016: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2894;

    // 0x18072d025: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2970;

    // 0x18072d031: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t282;
    *(uint8_t*)0x7fff001fee1e = t283;
    *(uint8_t*)0x7fff001fee1d = t284;
    *(uint8_t*)0x7fff001fee1c = t285;
    *(uint8_t*)0x7fff001fee1b = t286;
    *(uint8_t*)0x7fff001fee1a = t287;
    *(uint8_t*)0x7fff001fee19 = t288;
    *(uint64_t*)0x7fff001fee18 = v2983;

    // 0x18072d03d: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t289;
    *(uint8_t*)0x7fff001fed16 = t290;
    *(uint8_t*)0x7fff001fed15 = t291;
    *(uint8_t*)0x7fff001fed14 = t292;
    *(uint8_t*)0x7fff001fed13 = t293;
    *(uint8_t*)0x7fff001fed12 = t294;
    *(uint8_t*)0x7fff001fed11 = t295;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x18072d04c: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t296;
    *(uint8_t*)0x7fff001fed26 = t297;
    *(uint8_t*)0x7fff001fed25 = t298;
    *(uint8_t*)0x7fff001fed24 = t299;
    *(uint8_t*)0x7fff001fed23 = t300;
    *(uint8_t*)0x7fff001fed22 = t301;
    *(uint8_t*)0x7fff001fed21 = t302;
    *(uint64_t*)0x7fff001fed20 = v3009;

    // 0x18072d05b: mov qword ptr [rbp - 0xe0], rsi
    *(uint8_t*)0x7fff001fed57 = t303;
    *(uint8_t*)0x7fff001fed56 = t304;
    *(uint8_t*)0x7fff001fed55 = t305;
    *(uint8_t*)0x7fff001fed54 = t306;
    *(uint8_t*)0x7fff001fed53 = t307;
    *(uint8_t*)0x7fff001fed52 = t308;
    *(uint8_t*)0x7fff001fed51 = t309;
    *(uint64_t*)0x7fff001fed50 = v3022;

    // 0x18072d06a: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3035;

    // 0x18072d174: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v3315;

    // 0x18072d1c2: mov qword ptr [rbp - 0x1f0], r12
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x7f;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x1f;
    *(uint8_t*)0x7fff001fec41 = 0xee;
    *(uint64_t*)0x7fff001fec40 = v2673;

    // 0x18072d1d8: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d1eb: cmp r12d, r14d
    *(bytes<0>*)<sym> = 0x8;

    // 0x18072d1f8: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d20c: cmp r10d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d238: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v3631;

    // 0x18072d25b: cmp rax, rsi
    *(bytes<0>*)<sym> = 0x37f0201fcdca5406;

    // 0x18072d29c: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x45;
    *(uint8_t*)0x7fff001fecde = 0x43;
    *(uint8_t*)0x7fff001fecdd = 0xfa;
    *(uint8_t*)0x7fff001fecdc = 0x4f;
    *(uint8_t*)0x7fff001fecdb = 0x16;
    *(uint8_t*)0x7fff001fecda = 0x9a;
    *(uint8_t*)0x7fff001fecd9 = 0xbb;
    *(uint64_t*)0x7fff001fecd8 = v3746;

    // 0x18072d2b1: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x18072d2ff: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v3689;

    // 0x18072d31b: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3907;

    // 0x18072d362: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v3978;

    // 0x18072d43a: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4194;

    // 0x18072d44e: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v4081;

    // 0x18072d462: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v4237;

    // 0x18072d474: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t310;
    *(uint8_t*)0x7fff001fedce = t311;
    *(uint8_t*)0x7fff001fedcd = t312;
    *(uint8_t*)0x7fff001fedcc = t313;
    *(uint8_t*)0x7fff001fedcb = t314;
    *(uint8_t*)0x7fff001fedca = t315;
    *(uint8_t*)0x7fff001fedc9 = t316;
    *(uint64_t*)0x7fff001fedc8 = v4268;

    // 0x18072d496: cmp rax, r12
    *(bytes<0>*)<sym> = t317;

    // 0x18072d499: mov esi, r15d
    *(bytes<0>*)<sym> = t318;

    // 0x18072d49c: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = t319;
    *(uint8_t*)0x7fff001fede6 = t320;
    *(uint8_t*)0x7fff001fede5 = t321;
    *(uint8_t*)0x7fff001fede4 = t322;
    *(uint8_t*)0x7fff001fede3 = t323;
    *(uint8_t*)0x7fff001fede2 = t324;
    *(uint8_t*)0x7fff001fede1 = t325;
    *(uint64_t*)0x7fff001fede0 = v4305;

    // 0x18072d4a0: adc esi, 0
    *(bytes<0>*)<sym> = t326;

    // 0x18072d4aa: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t327;
    *(uint8_t*)0x7fff001fed9e = t328;
    *(uint8_t*)0x7fff001fed9d = t329;
    *(uint8_t*)0x7fff001fed9c = t330;
    *(uint8_t*)0x7fff001fed9b = t331;
    *(uint8_t*)0x7fff001fed9a = t332;
    *(uint8_t*)0x7fff001fed99 = t333;
    *(uint64_t*)0x7fff001fed98 = v4350;

    // 0x18072d4bb: mov qword ptr [rbp - 0xe8], r11
    *(uint64_t*)0x7fff001fed48 = v3966;

    // 0x18072d4c2: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t334;
    *(uint8_t*)0x7fff001fecd6 = t335;
    *(uint8_t*)0x7fff001fecd5 = t336;
    *(uint8_t*)0x7fff001fecd4 = t337;
    *(uint8_t*)0x7fff001fecd3 = t338;
    *(uint8_t*)0x7fff001fecd2 = t339;
    *(uint8_t*)0x7fff001fecd1 = t340;
    *(uint64_t*)0x7fff001fecd0 = v4378;

    // 0x18072d4d5: mov dword ptr [rbp - 0x124], eax
    *(uint8_t*)0x7fff001fed0f = 0x94;
    *(uint8_t*)0x7fff001fed0e = 0x96;
    *(uint8_t*)0x7fff001fed0d = 0xf7;
    *(uint8_t*)0x7fff001fed0c = 0x6b;
    *(uint32_t*)0x7fff001fed0c = 0x9496f76b;

    // 0x18072d4e5: cmp rax, r12
    *(bytes<0>*)<sym> = t341;

    // 0x18072d4e8: mov edx, r15d
    *(bytes<0>*)<sym> = t318;

    // 0x18072d4eb: adc edx, 0
    *(bytes<0>*)<sym> = t342;

    // 0x18072d4f8: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t343;
    *(uint8_t*)0x7fff001fed8e = t344;
    *(uint8_t*)0x7fff001fed8d = t345;
    *(uint8_t*)0x7fff001fed8c = t346;
    *(uint8_t*)0x7fff001fed8b = t347;
    *(uint8_t*)0x7fff001fed8a = t348;
    *(uint8_t*)0x7fff001fed89 = t349;
    *(uint64_t*)0x7fff001fed88 = v4466;

    // 0x18072d512: mov qword ptr [rbp - 0xf0], rax
    *(uint64_t*)0x7fff001fed40 = v4486;

    // 0x18072d53e: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t350;
    *(uint8_t*)0x7fff001fed96 = t351;
    *(uint8_t*)0x7fff001fed95 = t352;
    *(uint8_t*)0x7fff001fed94 = t353;
    *(uint8_t*)0x7fff001fed93 = t354;
    *(uint8_t*)0x7fff001fed92 = t355;
    *(uint8_t*)0x7fff001fed91 = t356;
    *(uint64_t*)0x7fff001fed90 = v4587;

    // 0x18072d570: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d57c: cmp ebx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d597: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1;
    *(uint8_t*)0x7fff001feca1 = 0xca;
    *(uint64_t*)0x7fff001feca0 = v4715;

    // 0x18072d59e: cmp edx, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d5a5: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d5be: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4777;

    // 0x18072d5d6: cmp rax, r12
    *(bytes<0>*)<sym> = t357;

    // 0x18072d5dd: adc ecx, 0
    *(bytes<0>*)<sym> = t358;

    // 0x18072d5ea: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t359;
    *(uint8_t*)0x7fff001fed76 = t360;
    *(uint8_t*)0x7fff001fed75 = t361;
    *(uint8_t*)0x7fff001fed74 = t362;
    *(uint8_t*)0x7fff001fed73 = t363;
    *(uint8_t*)0x7fff001fed72 = t364;
    *(uint8_t*)0x7fff001fed71 = t365;
    *(uint64_t*)0x7fff001fed70 = v4832;

    // 0x18072d5f8: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t366;
    *(uint8_t*)0x7fff001fed2e = t367;
    *(uint8_t*)0x7fff001fed2d = t368;
    *(uint8_t*)0x7fff001fed2c = t369;
    *(uint8_t*)0x7fff001fed2b = t370;
    *(uint8_t*)0x7fff001fed2a = t371;
    *(uint8_t*)0x7fff001fed29 = t372;
    *(uint64_t*)0x7fff001fed28 = v4854;

    // 0x18072d60a: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t373;
    *(uint8_t*)0x7fff001fed3e = t374;
    *(uint8_t*)0x7fff001fed3d = t375;
    *(uint8_t*)0x7fff001fed3c = t376;
    *(uint8_t*)0x7fff001fed3b = t377;
    *(uint8_t*)0x7fff001fed3a = t378;
    *(uint8_t*)0x7fff001fed39 = t379;
    *(uint64_t*)0x7fff001fed38 = v4876;

    // 0x18072d618: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t380;
    *(uint8_t*)0x7fff001fed36 = t381;
    *(uint8_t*)0x7fff001fed35 = t382;
    *(uint8_t*)0x7fff001fed34 = t383;
    *(uint8_t*)0x7fff001fed33 = t384;
    *(uint8_t*)0x7fff001fed32 = t385;
    *(uint8_t*)0x7fff001fed31 = t386;
    *(uint64_t*)0x7fff001fed30 = v4896;

    // 0x18072d63b: lea r15d, [rsi + rcx]
    *(bytes<0>*)<sym> = t387;

    // 0x18072d642: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v4759;

    // 0x18072d64c: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t388;
    *(uint8_t*)0x7fff001fec5e = t389;
    *(uint8_t*)0x7fff001fec5d = t390;
    *(uint8_t*)0x7fff001fec5c = t391;
    *(uint8_t*)0x7fff001fec5b = t392;
    *(uint8_t*)0x7fff001fec5a = t393;
    *(uint8_t*)0x7fff001fec59 = t394;
    *(uint64_t*)0x7fff001fec58 = v4924;

    // 0x18072d668: add ebx, ecx
    *(bytes<0>*)<sym> = t395;

    // 0x18072d681: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t396;
    *(uint8_t*)0x7fff001fed7e = t397;
    *(uint8_t*)0x7fff001fed7d = t398;
    *(uint8_t*)0x7fff001fed7c = t399;
    *(uint8_t*)0x7fff001fed7b = t400;
    *(uint8_t*)0x7fff001fed7a = t401;
    *(uint8_t*)0x7fff001fed79 = t402;
    *(uint64_t*)0x7fff001fed78 = v5042;

    // 0x18072d688: mov eax, esi
    *(bytes<0>*)<sym> = t403;

    // 0x18072d68a: and eax, r11d
    *(bytes<0>*)<sym> = t404;

    // 0x18072d68d: and r8d, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x18072d698: and esi, ecx
    *(bytes<0>*)<sym> = t406;

    // 0x18072d69a: add ecx, r15d
    *(bytes<0>*)<sym> = t407;

    // 0x18072d6a0: and r9d, r11d
    *(bytes<0>*)<sym> = t405;

    // 0x18072d6a3: add esi, esi
    *(bytes<0>*)<sym> = t408;

    // 0x18072d6a5: and ecx, r11d
    *(bytes<0>*)<sym> = t409;

    // 0x18072d6a8: neg esi
    *(bytes<0>*)<sym> = t410;

    // 0x18072d6aa: cmp r8d, eax
    *(bytes<0>*)<sym> = t411;

    // 0x18072d6b1: lea edi, [r15 + rsi]
    *(bytes<0>*)<sym> = t412;

    // 0x18072d6b5: add edi, 0x1ce7
    *(bytes<0>*)<sym> = t413;

    // 0x18072d6bb: cmp r8d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d6c2: mov eax, ebx
    *(bytes<0>*)<sym> = t414;

    // 0x18072d6c4: and eax, 0x1f43
    *(bytes<0>*)<sym> = t415;

    // 0x18072d6c9: and edi, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x18072d6cc: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = t417;
    *(uint8_t*)0x7fff001fecc6 = t418;
    *(uint8_t*)0x7fff001fecc5 = t419;
    *(uint8_t*)0x7fff001fecc4 = t420;
    *(uint8_t*)0x7fff001fecc3 = t421;
    *(uint8_t*)0x7fff001fecc2 = t422;
    *(uint8_t*)0x7fff001fecc1 = t423;
    *(uint64_t*)0x7fff001fecc0 = v5189;

    // 0x18072d6d5: cmp edi, ecx
    *(bytes<0>*)<sym> = t424;

    // 0x18072d6db: cmp ecx, r9d
    *(bytes<0>*)<sym> = t425;

    // 0x18072d6fa: lea eax, [rsi + rax*2]
    *(bytes<0>*)<sym> = t426;

    // 0x18072d701: sub ebx, eax
    *(bytes<0>*)<sym> = t427;

    // 0x18072d703: shl ebx, 0x11
    *(bytes<0>*)<sym> = t428;

    // 0x18072d706: mov qword ptr [rbp - 0x168], rbx
    *(uint8_t*)0x7fff001feccf = t429;
    *(uint8_t*)0x7fff001fecce = t430;
    *(uint8_t*)0x7fff001feccd = t431;
    *(uint8_t*)0x7fff001feccc = t432;
    *(uint8_t*)0x7fff001feccb = t433;
    *(uint8_t*)0x7fff001fecca = t434;
    *(uint8_t*)0x7fff001fecc9 = t435;
    *(uint64_t*)0x7fff001fecc8 = v5261;

    // 0x18072d722: cmp rax, 0x14
    *(bytes<0>*)<sym> = t436;

    // 0x18072d72a: mov ecx, edx
    *(bytes<0>*)<sym> = t437;

    // 0x18072d72c: adc ecx, 0
    *(bytes<0>*)<sym> = t438;

    // 0x18072d739: mov qword ptr [rbp - 0x1e8], rcx
    *(uint8_t*)0x7fff001fec4f = t439;
    *(uint8_t*)0x7fff001fec4e = t440;
    *(uint8_t*)0x7fff001fec4d = t441;
    *(uint8_t*)0x7fff001fec4c = t442;
    *(uint8_t*)0x7fff001fec4b = t443;
    *(uint8_t*)0x7fff001fec4a = t444;
    *(uint8_t*)0x7fff001fec49 = t445;
    *(uint64_t*)0x7fff001fec48 = v5327;

    // 0x18072d74e: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v5238;

    // 0x18072d765: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v5234;

    // 0x18072d787: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = t446;
    *(uint8_t*)0x7fff001fec56 = t447;
    *(uint8_t*)0x7fff001fec55 = t448;
    *(uint8_t*)0x7fff001fec54 = t449;
    *(uint8_t*)0x7fff001fec53 = t450;
    *(uint8_t*)0x7fff001fec52 = t451;
    *(uint8_t*)0x7fff001fec51 = t452;
    *(uint64_t*)0x7fff001fec50 = v5455;

    // 0x18072d7b9: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d7c0: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d7d9: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0xb1;
    *(uint64_t*)0x7fff001feca8 = v5576;

    // 0x18072d7e2: cmp esi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d7e8: cmp r13d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d7f7: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5637;

    // 0x18072d813: cmp rax, r12
    *(bytes<0>*)<sym> = t453;

    // 0x18072d819: mov esi, r14d
    *(bytes<0>*)<sym> = t454;

    // 0x18072d81c: adc esi, 0
    *(bytes<0>*)<sym> = t455;

    // 0x18072d83e: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t456;
    *(uint8_t*)0x7fff001fec6e = t457;
    *(uint8_t*)0x7fff001fec6d = t458;
    *(uint8_t*)0x7fff001fec6c = t459;
    *(uint8_t*)0x7fff001fec6b = t460;
    *(uint8_t*)0x7fff001fec6a = t461;
    *(uint8_t*)0x7fff001fec69 = t462;
    *(uint64_t*)0x7fff001fec68 = v5703;

    // 0x18072d850: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v5727;

    // 0x18072d85f: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v5747;

    // 0x18072d86a: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5765;

    // 0x18072d88f: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v5694;

    // 0x18072d8a9: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = t463;
    *(uint8_t*)0x7fff001fec76 = t464;
    *(uint8_t*)0x7fff001fec75 = t465;
    *(uint8_t*)0x7fff001fec74 = t466;
    *(uint8_t*)0x7fff001fec73 = t467;
    *(uint8_t*)0x7fff001fec72 = t468;
    *(uint8_t*)0x7fff001fec71 = t469;
    *(uint64_t*)0x7fff001fec70 = v5853;

    // 0x18072d8b5: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v5823;

    // 0x18072d8f2: cmp r12d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d8f9: cmp r12d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d91b: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x1;
    *(uint8_t*)0x7fff001fec81 = 0x33;
    *(uint64_t*)0x7fff001fec80 = v6025;

    // 0x18072d922: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072d931: mov qword ptr [r9 + rdi], rsi
    *(uint64_t*)0x7fff001fedc0 = v6059;

    // 0x18072d935: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x1333f;

    // 0x18072d944: mov qword ptr [rbp - 0x1a8], r10
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v6098;

    // 0x18072d952: cmp rax, 0x1c
    *(bytes<0>*)<sym> = t470;

    // 0x18072d956: adc r14d, 0
    *(bytes<0>*)<sym> = t471;

    // 0x18072d961: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = t472;
    *(uint8_t*)0x7fff001fede6 = t473;
    *(uint8_t*)0x7fff001fede5 = t474;
    *(uint8_t*)0x7fff001fede4 = t475;
    *(uint8_t*)0x7fff001fede3 = t476;
    *(uint8_t*)0x7fff001fede2 = t477;
    *(uint8_t*)0x7fff001fede1 = t478;
    *(uint64_t*)0x7fff001fede0 = v6149;

    // 0x18072d970: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t479;
    *(uint8_t*)0x7fff001fed4e = t480;
    *(uint8_t*)0x7fff001fed4d = t481;
    *(uint8_t*)0x7fff001fed4c = t482;
    *(uint8_t*)0x7fff001fed4b = t483;
    *(uint8_t*)0x7fff001fed4a = t484;
    *(uint8_t*)0x7fff001fed49 = t485;
    *(uint64_t*)0x7fff001fed48 = v6177;

    // 0x18072d995: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x2c;
    *(uint8_t*)0x7fff001fec66 = 0xc;
    *(uint8_t*)0x7fff001fec65 = 0xf2;
    *(uint8_t*)0x7fff001fec64 = 0x16;
    *(uint8_t*)0x7fff001fec63 = 0x36;
    *(uint8_t*)0x7fff001fec62 = 0x7f;
    *(uint8_t*)0x7fff001fec61 = 0xd1;
    *(uint64_t*)0x7fff001fec60 = v6205;

    // 0x18072dace: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v6571;

    // 0x18072db9d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6793;

    // 0x18072dbf7: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072dc2e: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6962;

    // 0x18072dc3c: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = 0x26;
    *(uint8_t*)0x7fff001fec96 = 0x1d;
    *(uint8_t*)0x7fff001fec95 = 0x15;
    *(uint8_t*)0x7fff001fec94 = 0x11;
    *(uint8_t*)0x7fff001fec93 = 0xaa;
    *(uint8_t*)0x7fff001fec92 = 0x4e;
    *(uint8_t*)0x7fff001fec91 = 0x57;
    *(uint64_t*)0x7fff001fec90 = v6993;

    // 0x18072dd50: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xa5eea49056b529ed;

    // 0x18072dd81: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7367;

    // 0x18072de7a: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7669;

    // 0x18072dec8: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x3f47505c4a1566fa;

    // 0x18072df05: mov qword ptr [rbp - 0x90], rbx
    *(uint8_t*)0x7fff001feda7 = 0x93;
    *(uint8_t*)0x7fff001feda6 = 0x59;
    *(uint8_t*)0x7fff001feda5 = 0x39;
    *(uint8_t*)0x7fff001feda4 = 0x49;
    *(uint8_t*)0x7fff001feda3 = 0x1e;
    *(uint8_t*)0x7fff001feda2 = 0x6c;
    *(uint8_t*)0x7fff001feda1 = 0xc0;
    *(uint64_t*)0x7fff001feda0 = v7841;

    // 0x18072df45: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7788;

    // 0x18072df53: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x2a;
    *(uint8_t*)0x7fff001fecfe = 0xde;
    *(uint8_t*)0x7fff001fecfd = 0x6a;
    *(uint8_t*)0x7fff001fecfc = 0x6d;
    *(uint8_t*)0x7fff001fecfb = 0x7b;
    *(uint8_t*)0x7fff001fecfa = 0x3b;
    *(uint8_t*)0x7fff001fecf9 = 0x32;
    *(uint64_t*)0x7fff001fecf8 = v7954;

    // 0x18072dfba: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = t486;
    *(uint8_t*)0x7fff001fed5e = t487;
    *(uint8_t*)0x7fff001fed5d = t488;
    *(uint8_t*)0x7fff001fed5c = t489;
    *(uint8_t*)0x7fff001fed5b = t490;
    *(uint8_t*)0x7fff001fed5a = t491;
    *(uint8_t*)0x7fff001fed59 = t492;
    *(uint64_t*)0x7fff001fed58 = v8076;

    // 0x18072dfd9: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t493;
    *(uint8_t*)0x7fff001fed6e = t494;
    *(uint8_t*)0x7fff001fed6d = t495;
    *(uint8_t*)0x7fff001fed6c = t496;
    *(uint8_t*)0x7fff001fed6b = t497;
    *(uint8_t*)0x7fff001fed6a = t498;
    *(uint8_t*)0x7fff001fed69 = t499;
    *(uint64_t*)0x7fff001fed68 = v8113;

    // 0x18072e04a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8249;

    // 0x18072e0e3: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t500;
    *(uint8_t*)0x7fff001fed56 = t501;
    *(uint8_t*)0x7fff001fed55 = t502;
    *(uint8_t*)0x7fff001fed54 = t503;
    *(uint8_t*)0x7fff001fed53 = t504;
    *(uint8_t*)0x7fff001fed52 = t505;
    *(uint8_t*)0x7fff001fed51 = t506;
    *(uint64_t*)0x7fff001fed50 = v8424;

    // 0x18072e0ff: mov ecx, eax
    *(bytes<0>*)<sym> = t507;

    // 0x18072e106: and ecx, edi
    *(bytes<0>*)<sym> = t508;

    // 0x18072e10f: and esi, edi
    *(bytes<0>*)<sym> = t509;

    // 0x18072e118: mov r8d, edi
    *(bytes<0>*)<sym> = t510;

    // 0x18072e11b: and r8d, 7
    *(bytes<0>*)<sym> = t511;

    // 0x18072e11f: lea esi, [r8 + rsi*8]
    *(bytes<0>*)<sym> = t512;

    // 0x18072e123: and edi, 0x3ff00000
    *(bytes<0>*)<sym> = t513;

    // 0x18072e129: or edi, esi
    *(bytes<0>*)<sym> = t514;

    // 0x18072e12b: shl ecx, 3
    *(bytes<0>*)<sym> = t515;

    // 0x18072e12e: mov esi, eax
    *(bytes<0>*)<sym> = t507;

    // 0x18072e130: and esi, 0x7ffe0000
    *(bytes<0>*)<sym> = t516;

    // 0x18072e13a: cmp rsi, rcx
    *(bytes<0>*)<sym> = t517;

    // 0x18072e13d: adc edi, 0
    *(bytes<0>*)<sym> = t518;

    // 0x18072e19d: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t519;
    *(uint8_t*)0x7fff001fed9e = t520;
    *(uint8_t*)0x7fff001fed9d = t521;
    *(uint8_t*)0x7fff001fed9c = t522;
    *(uint8_t*)0x7fff001fed9b = t523;
    *(uint8_t*)0x7fff001fed9a = t524;
    *(uint8_t*)0x7fff001fed99 = t525;
    *(uint64_t*)0x7fff001fed98 = v8651;

    // 0x18072e2b9: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e2c9: cmp r8w, di
    *(bytes<0>*)<sym> = 0x1;

    // 0x18072e2d6: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e2ea: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e36d: test rcx, rcx
    *(bytes<0>*)<sym> = v9221;

    // 0x18072e37a: cmp rsi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e387: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e39b: add ecx, edx
    *(bytes<0>*)<sym> = t526;

    // 0x18072e39d: add ecx, 0xbe860000
    *(bytes<0>*)<sym> = t527;

    // 0x18072e3a3: mov dword ptr [rbp - 0x30], ecx
    *(uint8_t*)0x7fff001fee03 = t528;
    *(uint8_t*)0x7fff001fee02 = t529;
    *(uint8_t*)0x7fff001fee01 = t530;
    *(uint32_t*)0x7fff001fee00 = v9366;

    // 0x18072e3b4: mov qword ptr [rbp - 0x60], r15
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8111;

    // 0x18072e3bf: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = t531;
    *(uint8_t*)0x7fff001fedbe = t532;
    *(uint8_t*)0x7fff001fedbd = t533;
    *(uint8_t*)0x7fff001fedbc = t534;
    *(uint8_t*)0x7fff001fedbb = t535;
    *(uint8_t*)0x7fff001fedba = t536;
    *(uint8_t*)0x7fff001fedb9 = t537;
    *(uint64_t*)0x7fff001fedb8 = v9422;

    // 0x18072e433: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = t538;
    *(uint8_t*)0x7fff001fed16 = t539;
    *(uint8_t*)0x7fff001fed15 = t540;
    *(uint8_t*)0x7fff001fed14 = t541;
    *(uint8_t*)0x7fff001fed13 = t542;
    *(uint8_t*)0x7fff001fed12 = t543;
    *(uint8_t*)0x7fff001fed11 = t544;
    *(uint64_t*)0x7fff001fed10 = v9576;

    // 0x18072e4bb: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9699;

    // 0x18072e4ef: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9768;

    // 0x18072e527: cmp r15, r10
    *(bytes<0>*)<sym> = 0xffffffff60caccc1;

    // 0x18072e534: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e54d: mov dword ptr [rsi + r15], r13d
    *(uint8_t*)0x7fff001fedc3 = t528;
    *(uint8_t*)0x7fff001fedc2 = t529;
    *(uint8_t*)0x7fff001fedc1 = t530;
    *(uint32_t*)0x7fff001fedc0 = v9366;

    // 0x18072e551: cmp r8, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e557: cmp r10, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e570: mov dword ptr [rbp - 0xc0], esi
    *(uint8_t*)0x7fff001fed73 = 0x51;
    *(uint8_t*)0x7fff001fed72 = 0x1c;
    *(uint8_t*)0x7fff001fed71 = 0xb1;
    *(uint32_t*)0x7fff001fed70 = 0x511cb186;

    // 0x18072e5b8: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t545;
    *(uint8_t*)0x7fff001fed26 = t546;
    *(uint8_t*)0x7fff001fed25 = t547;
    *(uint8_t*)0x7fff001fed24 = t548;
    *(uint8_t*)0x7fff001fed23 = t549;
    *(uint8_t*)0x7fff001fed22 = t550;
    *(uint8_t*)0x7fff001fed21 = t551;
    *(uint64_t*)0x7fff001fed20 = v10053;

    // 0x18072e5d8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v10078;

    // 0x18072e5e5: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v10116;

    // 0x18072e60f: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10172;

    // 0x18072e619: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10199;

    // 0x18072e641: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10257;

    // 0x18072e668: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10307;

    // 0x18072e67e: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v10354;

    // 0x18072e682: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10328;

    // 0x18072e6b8: mov r11d, r11d
    *(bytes<0>*)<sym> = t552;

    // 0x18072e6c7: and r9d, 0xa5eaa1a6
    *(bytes<0>*)<sym> = t553;

    // 0x18072e709: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t554;
    *(uint8_t*)0x7fff001fee1e = t555;
    *(uint8_t*)0x7fff001fee1d = t556;
    *(uint8_t*)0x7fff001fee1c = t557;
    *(uint8_t*)0x7fff001fee1b = t558;
    *(uint8_t*)0x7fff001fee1a = t559;
    *(uint8_t*)0x7fff001fee19 = t560;
    *(uint64_t*)0x7fff001fee18 = v10561;

    // 0x18072e757: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0xa5;
    *(uint8_t*)0x7fff001fee22 = 0xea;
    *(uint8_t*)0x7fff001fee21 = 0xa1;
    *(uint64_t*)0x7fff001fee20 = v10595;

    // 0x18072e766: mov r9d, edx
    *(bytes<0>*)<sym> = t561;

    // 0x18072e769: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t562;
    *(uint8_t*)0x7fff001fedb6 = t563;
    *(uint8_t*)0x7fff001fedb5 = t564;
    *(uint8_t*)0x7fff001fedb4 = t565;
    *(uint8_t*)0x7fff001fedb3 = t566;
    *(uint8_t*)0x7fff001fedb2 = t567;
    *(uint8_t*)0x7fff001fedb1 = t568;
    *(uint64_t*)0x7fff001fedb0 = v10668;

    // 0x18072e7a0: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v10777;

    // 0x18072e7a6: and eax, edx
    *(bytes<0>*)<sym> = t569;

    // 0x18072e7e9: and qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = 0x0;

    // 0x18072e7ed: and qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint64_t*)0x7fff001fee28 = 0x0;

    // 0x18072e7f4: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10910;

    // 0x18072e808: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t570;
    *(uint8_t*)0x7fff001fee1e = t571;
    *(uint8_t*)0x7fff001fee1d = t572;
    *(uint8_t*)0x7fff001fee1c = t573;
    *(uint8_t*)0x7fff001fee1b = t574;
    *(uint8_t*)0x7fff001fee1a = t575;
    *(uint8_t*)0x7fff001fee19 = t576;
    *(uint64_t*)0x7fff001fee18 = v10940;

    // 0x18072e80f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t577;
    *(uint8_t*)0x7fff001fedde = t578;
    *(uint8_t*)0x7fff001feddd = t579;
    *(uint8_t*)0x7fff001feddc = t580;
    *(uint8_t*)0x7fff001feddb = t581;
    *(uint8_t*)0x7fff001fedda = t582;
    *(uint8_t*)0x7fff001fedd9 = t583;
    *(uint64_t*)0x7fff001fedd8 = v10955;

    // 0x18072e816: mov qword ptr [rbp - 0x100], r15
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0xa5;
    *(uint8_t*)0x7fff001fed32 = 0xea;
    *(uint8_t*)0x7fff001fed31 = 0xa1;
    *(uint64_t*)0x7fff001fed30 = v10974;

    // 0x18072e826: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t584;
    *(uint8_t*)0x7fff001fed2e = t585;
    *(uint8_t*)0x7fff001fed2d = t586;
    *(uint8_t*)0x7fff001fed2c = t587;
    *(uint8_t*)0x7fff001fed2b = t588;
    *(uint8_t*)0x7fff001fed2a = t589;
    *(uint8_t*)0x7fff001fed29 = t590;
    *(uint64_t*)0x7fff001fed28 = v11001;

    // 0x18072e830: and qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0xa5;
    *(uint8_t*)0x7fff001fee12 = 0xea;
    *(uint8_t*)0x7fff001fee11 = 0xa1;
    *(uint64_t*)0x7fff001fee10 = 0xa5eaa1a6;

    // 0x18072e836: cmp rdx, r8
    *(bytes<0>*)<sym> = v10828;

    // 0x18072e860: cmp rax, qword ptr [rbp - 0x40]
    *(bytes<0>*)<sym> = v11076;

    // 0x18072e867: cmp rax, r8
    *(bytes<0>*)<sym> = v11076;

    // 0x18072e890: mov dword ptr [r8 + rdx], eax
    *(uint32_t*)0x7fff001fedc0 = 0x9f35333f;

    // 0x18072e89e: cmp r10, r13
    *(bytes<0>*)<sym> = v10846;

    // 0x18072e8a5: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11151;

    // 0x18072e8ae: cmp r10, r12
    *(bytes<0>*)<sym> = v10846;

    // 0x18072e8b5: mov dword ptr [rbp - 0x40], esi
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x18072e8bb: cmp r14, r11
    *(bytes<0>*)<sym> = v10862;

    // 0x18072e8c5: cmp r14, r13
    *(bytes<0>*)<sym> = v10862;

    // 0x18072e8d3: cmp qword ptr [rbp - 0x118], r13
    *(bytes<0>*)<sym> = v5234;

    // 0x18072e8e0: cmp qword ptr [rbp - 0x30], r11
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e8ee: cmp r11, r13
    *(bytes<0>*)<sym> = v11265;

    // 0x18072e8fa: cmp r15, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e900: mov dword ptr [rbp - 8], eax
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint32_t*)0x7fff001fee28 = 0x0;

    // 0x18072e93a: cmp qword ptr [rbp - 0x20], rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e949: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x18072e963: cmp r11, r9
    *(bytes<0>*)<sym> = t591;

    // 0x18072e966: adc eax, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x18072e97c: cmp rdi, qword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = v11399;

    // 0x18072e995: mov qword ptr [rdi + rcx], r8
    *(uint8_t*)0x7fff001fedc7 = 0x2c;
    *(uint8_t*)0x7fff001fedc6 = 0xc;
    *(uint8_t*)0x7fff001fedc5 = 0xf2;
    *(uint8_t*)0x7fff001fedc4 = 0x16;
    *(uint8_t*)0x7fff001fedc3 = 0x36;
    *(uint8_t*)0x7fff001fedc2 = 0x7f;
    *(uint8_t*)0x7fff001fedc1 = 0xd1;
    *(uint64_t*)0x7fff001fedc0 = v11521;

    // 0x18072e99c: cmp r11, qword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t593;

    // 0x18072e9ae: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = 0x2a;
    *(uint8_t*)0x7fff001fee46 = 0xde;
    *(uint8_t*)0x7fff001fee45 = 0x6a;
    *(uint8_t*)0x7fff001fee44 = 0x6d;
    *(uint8_t*)0x7fff001fee43 = 0x7b;
    *(uint8_t*)0x7fff001fee42 = 0x3b;
    *(uint8_t*)0x7fff001fee41 = 0x32;
    *(uint64_t*)0x7fff001fee40 = v11552;

    // 0x18072e9b9: mov qword ptr [r12 + 0x38], rcx
    *(uint8_t*)0x7fff001fee7f = t594;
    *(uint8_t*)0x7fff001fee7e = t595;
    *(uint8_t*)0x7fff001fee7d = t596;
    *(uint8_t*)0x7fff001fee7c = t597;
    *(uint8_t*)0x7fff001fee7b = t598;
    *(uint8_t*)0x7fff001fee7a = t599;
    *(uint8_t*)0x7fff001fee79 = t600;
    *(uint64_t*)0x7fff001fee78 = v11565;

    // 0x18072e9c5: mov qword ptr [r12 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t601;
    *(uint8_t*)0x7fff001feebe = t602;
    *(uint8_t*)0x7fff001feebd = t603;
    *(uint8_t*)0x7fff001feebc = t604;
    *(uint8_t*)0x7fff001feebb = t605;
    *(uint8_t*)0x7fff001feeba = t606;
    *(uint8_t*)0x7fff001feeb9 = t607;
    *(uint64_t*)0x7fff001feeb8 = v11578;

    // 0x18072e9d1: mov qword ptr [r12 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t608;
    *(uint8_t*)0x7fff001feec6 = t609;
    *(uint8_t*)0x7fff001feec5 = t610;
    *(uint8_t*)0x7fff001feec4 = t611;
    *(uint8_t*)0x7fff001feec3 = t612;
    *(uint8_t*)0x7fff001feec2 = t613;
    *(uint8_t*)0x7fff001feec1 = t614;
    *(uint64_t*)0x7fff001feec0 = v11591;

    // 0x18072e9e0: mov qword ptr [r12 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t615;
    *(uint8_t*)0x7fff001feece = t616;
    *(uint8_t*)0x7fff001feecd = t617;
    *(uint8_t*)0x7fff001feecc = t618;
    *(uint8_t*)0x7fff001feecb = t619;
    *(uint8_t*)0x7fff001feeca = t620;
    *(uint8_t*)0x7fff001feec9 = t621;
    *(uint64_t*)0x7fff001feec8 = v11604;

    // 0x18072e9ec: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001feeff = t622;
    *(uint8_t*)0x7fff001feefe = t623;
    *(uint8_t*)0x7fff001feefd = t624;
    *(uint8_t*)0x7fff001feefc = t625;
    *(uint8_t*)0x7fff001feefb = t626;
    *(uint8_t*)0x7fff001feefa = t627;
    *(uint8_t*)0x7fff001feef9 = t628;
    *(uint64_t*)0x7fff001feef8 = v11617;

    // 0x18072e9fb: mov qword ptr [r12 + 0xc8], rcx
    *(uint8_t*)0x7fff001fef0f = t629;
    *(uint8_t*)0x7fff001fef0e = t630;
    *(uint8_t*)0x7fff001fef0d = t631;
    *(uint8_t*)0x7fff001fef0c = t632;
    *(uint8_t*)0x7fff001fef0b = t633;
    *(uint8_t*)0x7fff001fef0a = t634;
    *(uint8_t*)0x7fff001fef09 = t635;
    *(uint64_t*)0x7fff001fef08 = v11630;

    // 0x18072ea03: adc edx, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t636;

    // 0x18072ea0d: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v11652;

    // 0x18072ea15: sub edx, eax
    *(bytes<0>*)<sym> = t644;

    // 0x18072ea61: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t645;
    *(uint8_t*)0x7fff001fefb6 = t646;
    *(uint8_t*)0x7fff001fefb5 = t647;
    *(uint8_t*)0x7fff001fefb4 = t648;
    *(uint8_t*)0x7fff001fefb3 = t649;
    *(uint8_t*)0x7fff001fefb2 = t650;
    *(uint8_t*)0x7fff001fefb1 = t651;
    *(uint64_t*)0x7fff001fefb0 = v11776;

    // 0x18072eab7: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11853;

    // 0x1803ef922: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xf9;
    *(uint64_t*)0x7fff001fee38 = 0x1803ef927;

    // 0x1803ef92f: call 0x18019f1f9
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xf9;
    *(uint64_t*)0x7fff001feff8 = 0x1803ef934;

    // 0x18019f1f9: push r14
    *(uint8_t*)0x7fff001feff7 = t652;
    *(uint8_t*)0x7fff001feff6 = t653;
    *(uint8_t*)0x7fff001feff5 = t654;
    *(uint8_t*)0x7fff001feff4 = t655;
    *(uint8_t*)0x7fff001feff3 = t656;
    *(uint8_t*)0x7fff001feff2 = t657;
    *(uint8_t*)0x7fff001feff1 = t658;
    *(uint64_t*)0x7fff001feff0 = v12106;

    // 0x18019f1fb: push rsi
    *(uint8_t*)0x7fff001fefef = t659;
    *(uint8_t*)0x7fff001fefee = t660;
    *(uint8_t*)0x7fff001fefed = t661;
    *(uint8_t*)0x7fff001fefec = t662;
    *(uint8_t*)0x7fff001fefeb = t663;
    *(uint8_t*)0x7fff001fefea = t664;
    *(uint8_t*)0x7fff001fefe9 = t665;
    *(uint64_t*)0x7fff001fefe8 = v12122;

    // 0x18019f1fc: push rdi
    *(uint8_t*)0x7fff001fefe7 = t666;
    *(uint8_t*)0x7fff001fefe6 = t667;
    *(uint8_t*)0x7fff001fefe5 = t668;
    *(uint8_t*)0x7fff001fefe4 = t669;
    *(uint8_t*)0x7fff001fefe3 = t670;
    *(uint8_t*)0x7fff001fefe2 = t671;
    *(uint8_t*)0x7fff001fefe1 = t672;
    *(uint64_t*)0x7fff001fefe0 = v12080;

    // 0x18019f1fd: push rbp
    *(uint8_t*)0x7fff001fefdf = t673;
    *(uint8_t*)0x7fff001fefde = t674;
    *(uint8_t*)0x7fff001fefdd = t675;
    *(uint8_t*)0x7fff001fefdc = t676;
    *(uint8_t*)0x7fff001fefdb = t677;
    *(uint8_t*)0x7fff001fefda = t678;
    *(uint8_t*)0x7fff001fefd9 = t679;
    *(uint64_t*)0x7fff001fefd8 = v12136;

    // 0x18019f1fe: push rbx
    *(uint8_t*)0x7fff001fefd7 = t680;
    *(uint8_t*)0x7fff001fefd6 = t681;
    *(uint8_t*)0x7fff001fefd5 = t682;
    *(uint8_t*)0x7fff001fefd4 = t683;
    *(uint8_t*)0x7fff001fefd3 = t684;
    *(uint8_t*)0x7fff001fefd2 = t685;
    *(uint8_t*)0x7fff001fefd1 = t686;
    *(uint64_t*)0x7fff001fefd0 = v12114;

    // 0x18019f2bf: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x80;
    *(uint8_t*)0x7fff001fefaa = 0x19;
    *(uint8_t*)0x7fff001fefa9 = 0xf2;
    *(uint64_t*)0x7fff001fefa8 = 0x18019f2c2;

    // 0x8292ba29dc4fdf17: add byte ptr [rax], al
    *(uint8_t*)0x0 = t687;
    *(uint8_t*)0x0 = t687;

    // 0x8292ba29dc4fdf19: add byte ptr [rax], al
    *(uint8_t*)0x0 = t688;
    *(uint8_t*)0x0 = t688;

    // 0x8292ba29dc4fdf1b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t689;
    *(uint8_t*)0x0 = t689;

    // 0x8292ba29dc4fdf1d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t690;
    *(uint8_t*)0x0 = t690;

    // 0x8292ba29dc4fdf1f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t691;
    *(uint8_t*)0x0 = t691;

    // 0x8292ba29dc4fdf21: add byte ptr [rax], al
    *(uint8_t*)0x0 = t692;
    *(uint8_t*)0x0 = t692;

    // 0x8292ba29dc4fdf23: add byte ptr [rax], al
    *(uint8_t*)0x0 = t693;
    *(uint8_t*)0x0 = t693;

    // 0x8292ba29dc4fdf25: add byte ptr [rax], al
    *(uint8_t*)0x0 = t694;
    *(uint8_t*)0x0 = t694;

    // 0x8292ba29dc4fdf27: add byte ptr [rax], al
    *(uint8_t*)0x0 = t695;
    *(uint8_t*)0x0 = t695;

    // 0x8292ba29dc4fdf29: add byte ptr [rax], al
    *(uint8_t*)0x0 = t696;
    *(uint8_t*)0x0 = t696;

    // 0x8292ba29dc4fdf2b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t697;
    *(uint8_t*)0x0 = t697;

    // 0x8292ba29dc4fdf2d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t698;
    *(uint8_t*)0x0 = t698;

    // 0x8292ba29dc4fdf2f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t699;
    *(uint8_t*)0x0 = t699;

    // 0x8292ba29dc4fdf31: add byte ptr [rax], al
    *(uint8_t*)0x0 = t700;
    *(uint8_t*)0x0 = t700;

    // 0x8292ba29dc4fdf33: add byte ptr [rax], al
    *(uint8_t*)0x0 = t701;
    *(uint8_t*)0x0 = t701;

    // 0x8292ba29dc4fdf35: add byte ptr [rax], al
    *(uint8_t*)0x0 = t702;
    *(uint8_t*)0x0 = t702;

    // 0x8292ba29dc4fdf37: add byte ptr [rax], al
    *(uint8_t*)0x0 = t703;
    *(uint8_t*)0x0 = t703;

    // 0x8292ba29dc4fdf39: add byte ptr [rax], al
    *(uint8_t*)0x0 = t704;
    *(uint8_t*)0x0 = t704;

    // 0x8292ba29dc4fdf3b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t705;
    *(uint8_t*)0x0 = t705;

    // 0x8292ba29dc4fdf3d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t706;
    *(uint8_t*)0x0 = t706;

    // 0x8292ba29dc4fdf3f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t707;
    *(uint8_t*)0x0 = t707;

    // 0x8292ba29dc4fdf41: add byte ptr [rax], al
    *(uint8_t*)0x0 = t708;
    *(uint8_t*)0x0 = t708;

    // 0x8292ba29dc4fdf43: add byte ptr [rax], al
    *(uint8_t*)0x0 = t709;
    *(uint8_t*)0x0 = t709;

    // 0x8292ba29dc4fdf45: add byte ptr [rax], al
    *(uint8_t*)0x0 = t710;
    *(uint8_t*)0x0 = t710;

    // 0x8292ba29dc4fdf47: add byte ptr [rax], al
    *(uint8_t*)0x0 = t711;
    *(uint8_t*)0x0 = t711;

    // 0x8292ba29dc4fdf49: add byte ptr [rax], al
    *(uint8_t*)0x0 = t712;
    *(uint8_t*)0x0 = t712;

    // 0x8292ba29dc4fdf4b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t713;
    *(uint8_t*)0x0 = t713;

    // 0x8292ba29dc4fdf4d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t714;
    *(uint8_t*)0x0 = t714;

    // 0x8292ba29dc4fdf4f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t715;
    *(uint8_t*)0x0 = t715;

    // 0x8292ba29dc4fdf51: add byte ptr [rax], al
    *(uint8_t*)0x0 = t716;
    *(uint8_t*)0x0 = t716;

    // 0x8292ba29dc4fdf53: add byte ptr [rax], al
    *(uint8_t*)0x0 = t717;
    *(uint8_t*)0x0 = t717;

    // 0x8292ba29dc4fdf55: add byte ptr [rax], al
    *(uint8_t*)0x0 = t718;
    *(uint8_t*)0x0 = t718;

    // 0x8292ba29dc4fdf57: add byte ptr [rax], al
    *(uint8_t*)0x0 = t719;
    *(uint8_t*)0x0 = t719;

    // 0x8292ba29dc4fdf59: add byte ptr [rax], al
    *(uint8_t*)0x0 = t720;
    *(uint8_t*)0x0 = t720;

    // 0x8292ba29dc4fdf5b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t721;
    *(uint8_t*)0x0 = t721;

    // 0x8292ba29dc4fdf5d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t722;
    *(uint8_t*)0x0 = t722;

    // 0x8292ba29dc4fdf5f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t723;
    *(uint8_t*)0x0 = t723;

    // 0x8292ba29dc4fdf61: add byte ptr [rax], al
    *(uint8_t*)0x0 = t724;
    *(uint8_t*)0x0 = t724;

    // 0x8292ba29dc4fdf63: add byte ptr [rax], al
    *(uint8_t*)0x0 = t725;
    *(uint8_t*)0x0 = t725;

    // 0x8292ba29dc4fdf65: add byte ptr [rax], al
    *(uint8_t*)0x0 = t726;
    *(uint8_t*)0x0 = t726;

    // 0x8292ba29dc4fdf67: add byte ptr [rax], al
    *(uint8_t*)0x0 = t727;
    *(uint8_t*)0x0 = t727;
```
