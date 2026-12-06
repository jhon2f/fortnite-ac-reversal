# Devirtualized pseudocode — chain driver_140457711

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140457711` |
| seed | `0xd012904a5ab37a73` |
| insns_emulated | `4000` |
| expected_insns | `1451` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf6d224181fdd984` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2357 |
| raw mem_writes | 4962 |
| stmts after lifting | 4659 |
| constant-only writes before fold | 2665 |
| constant-only writes after fold  | 2665 |
| byte-stores coalesced | 227 |
| stmts killed by DCE | 2024 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.88 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0xae2b1fcd2eafd0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0xaf6d224181fdd986
```

## CSE common sub-expressions

```
    t1 = (v8357 - v8359)
    t2 = (v8359 + v8425)
    t3 = (v8431 - v8435)
    t4 = (v8425 + v8453)
    t5 = (v8361 - v8457)
    t6 = (v8500 - v8435)
    t7 = (v8506 + v8493)
    t8 = (v8514 - v8453)
    t9 = (v8532 - v8528)
   t10 = (v8548 + v8540)
   t11 = (v8453 + v8435)
   t12 = (v8558 + v8528)
   t13 = -(v8586)
   t14 = (v8576 + v8586)
   t15 = (v8598 + v8606)
   t16 = (v8644 - v8646)
   t17 = (v8646 + v8658)
   t18 = (v8664 - v8668)
   t19 = (v8658 + v8686)
   t20 = (v8648 - v8690)
   t21 = (v8714 - v8684)
   t22 = (v8721 - v8686)
   t23 = (v8729 - v8708)
   t24 = (v8745 + v8737)
   t25 = (v8686 + v8684)
   t26 = (v8698 - v8708)
   t27 = (v8755 + v8708)
   t28 = (v8763 - v8779)
   t29 = (v8771 + v8779)
   t30 = (v8791 + v8799)
   t31 = (v9170 - v9168)
   t32 = (v9168 + v9182)
   t33 = (v9188 - v9192)
   t34 = (v9182 + v9219)
   t35 = (v9172 - v9223)
   t36 = (v8960 - v9192)
   t37 = (v9269 - v9219)
   t38 = (v9277 - v9254)
   t39 = (v9293 + v9285)
   t40 = (v9444 - v9442)
   t41 = (v9454 + v9442)
   t42 = (v9219 + v9192)
   t43 = (v9659 - v9661)
   t44 = (v9651 + v9661)
   t45 = (v9663 - v9312)
   t46 = (v9671 + v9312)
   t47 = (v9687 + v9695)
   t48 = (v10478 * v10463)
   t49 = (v10486 ^ v10484)
   t50 = (v10490 * v10484)
   t51 = (v10501 >> 0x3c)
   t52 = (v10510 >> 0x20)
   t53 = (v10512 >> (zext<64>(extract<7:0>(v10503)) & 0x3f))
   t54 = (v10519 ^ v10497)
   t55 = (v10526 * v10484)
   t56 = (v10539 ^ v10537)
   t57 = (v10543 * v10537)
   t58 = (v10554 >> 0x3c)
   t59 = (v10563 >> 0x20)
   t60 = (v10565 >> (zext<64>(extract<7:0>(v10556)) & 0x3f))
   t61 = (v10572 ^ v10550)
   t62 = (v10579 * v10537)
   t63 = (v10533 ^ v10586)
   t64 = (v10597 ^ v10590)
   t65 = (v10488 ^ v10606)
   t66 = (v10619 * v10606)
   t67 = (v10630 >> 0x3c)
   t68 = (v10639 >> 0x20)
   t69 = (v10641 >> (zext<64>(extract<7:0>(v10632)) & 0x3f))
   t70 = (v10648 ^ v10626)
   t71 = (v10655 * v10606)
   t72 = (v10662 ^ v10586)
   t73 = (v10686 ^ v10684)
   t74 = (v10688 * v10684)
   t75 = (v10699 >> 0x3c)
   t76 = (v10708 >> 0x20)
   t77 = (v10710 >> (zext<64>(extract<7:0>(v10701)) & 0x3f))
   t78 = (v10724 ^ v10666)
   t79 = (v10726 | v10599)
   t80 = (v10717 ^ v10695)
   t81 = (v10740 * v10684)
   t82 = (v10747 ^ v10586)
   t83 = (v10758 ^ v10751)
   t84 = (v10760 | v10733)
   t85 = concat(0x0, ((v10785 == 1) ? 0x1 : 0x0))
   t86 = (v12219 ^ v12217)
   t87 = (v12221 * v12217)
   t88 = (v12232 >> 0x3c)
   t89 = (v12241 >> 0x20)
   t90 = (v12243 >> (zext<64>(extract<7:0>(v12234)) & 0x3f))
   t91 = (v12250 ^ v12228)
   t92 = (v12277 * v12217)
   t93 = (v12290 ^ v12288)
   t94 = (v12292 * v12288)
   t95 = (v12303 >> 0x3c)
   t96 = (v12312 >> 0x20)
   t97 = (v12314 >> (zext<64>(extract<7:0>(v12305)) & 0x3f))
   t98 = (v12330 ^ v12328)
   t99 = (v12332 * v12328)
  t100 = (v12343 >> 0x3c)
  t101 = (v12352 >> 0x20)
  t102 = (v12354 >> (zext<64>(extract<7:0>(v12345)) & 0x3f))
  t103 = (v12321 ^ v12299)
  t104 = (v12368 * v12288)
  t105 = (v12361 ^ v12339)
  t106 = (v12379 * v12328)
  t107 = (v12386 ^ v12284)
  t108 = (v12397 ^ v12390)
  t109 = (v12408 ^ v12406)
  t110 = (v12410 * v12406)
  t111 = (v12421 >> 0x3c)
  t112 = (v12430 >> 0x20)
  t113 = (v12432 >> (zext<64>(extract<7:0>(v12423)) & 0x3f))
  t114 = (v12439 ^ v12417)
  t115 = (v12446 * v12406)
  t116 = (v12453 ^ v12284)
  t117 = (v12464 ^ v12457)
  t118 = (v12375 ^ v12284)
  t119 = (v12506 + v12488)
  t120 = (v12466 | v12399)
  t121 = concat(0x0, ((v12528 == 1) ? 0x1 : 0x0))
  t122 = (v12534 ^ v12532)
  t123 = (v12536 * v12532)
  t124 = (v12547 >> 0x3c)
  t125 = (v12556 >> 0x20)
  t126 = (v12558 >> (zext<64>(extract<7:0>(v12549)) & 0x3f))
  t127 = (v12565 ^ v12543)
  t128 = (v12572 * v12532)
  t129 = (v12579 ^ v12284)
  t130 = concat(0x0, ((v12598 == 1) ? 0x1 : 0x0))
  t131 = zext<?>(v12774)
  t132 = (v12797 ^ v12795)
  t133 = (v12799 * v12795)
  t134 = (v12810 >> 0x3c)
  t135 = (v12819 >> 0x20)
  t136 = (v12821 >> (zext<64>(extract<7:0>(v12812)) & 0x3f))
  t137 = (v12828 ^ v12806)
  t138 = (v12844 ^ v12842)
  t139 = (v12846 * v12842)
  t140 = (v12857 >> 0x3c)
  t141 = (v12866 >> 0x20)
  t142 = (v12868 >> (zext<64>(extract<7:0>(v12859)) & 0x3f))
  t143 = (v12835 * v12795)
  t144 = (v12875 ^ v12853)
  t145 = (v12886 * v12842)
  t146 = (v12893 ^ v12882)
  t147 = (v12906 ^ v12904)
  t148 = (v12908 * v12904)
  t149 = (v12919 >> 0x3c)
  t150 = (v12928 >> 0x20)
  t151 = (v12930 >> (zext<64>(extract<7:0>(v12921)) & 0x3f))
  t152 = (v12944 ^ v12897)
  t153 = (v12937 ^ v12915)
  t154 = (v12964 * v12904)
  t155 = (v12971 ^ v12882)
  t156 = (v12982 ^ v12975)
  t157 = (v12508 * v12782)
  t158 = (v13028 - v13002)
  t159 = (v12946 | v12984)
  t160 = concat(0x0, ((v13047 == 1) ? 0x1 : 0x0))
  t161 = (v13053 ^ v13051)
  t162 = (v13066 * v13051)
  t163 = (v13077 >> 0x3c)
  t164 = (v13086 >> 0x20)
  t165 = (v13088 >> (zext<64>(extract<7:0>(v13079)) & 0x3f))
  t166 = (v13095 ^ v13073)
  t167 = (v13117 * v13051)
  t168 = concat(0x0, (0x1 & ((v13047 == 1) ? 0x1 : 0x0)))
  t169 = (v13124 ^ v12882)
  t170 = (v13142 ^ v13135)
  t171 = concat(0x0, ((v13156 == 1) ? 0x1 : 0x0))
  t172 = zext<?>(v13172)
  t173 = zext<?>(v13175)
  t174 = (v12704 ^ v13183)
  t175 = (v13185 * v13183)
  t176 = (v13196 >> 0x3c)
  t177 = (v13205 >> 0x20)
  t178 = (v13207 >> (zext<64>(extract<7:0>(v13198)) & 0x3f))
  t179 = (v13214 ^ v13192)
  t180 = (v13221 * v13183)
  t181 = (v13228 ^ v12882)
  t182 = (v13038 + v13002)
  t183 = (v13232 - v13239)
  t184 = (v13255 + v13247)
  t185 = (v13257 * v13176)
  t186 = (v13271 ^ v13269)
  t187 = (v13273 * v13269)
  t188 = (v13284 >> 0x3c)
  t189 = (v13293 >> 0x20)
  t190 = (v13295 >> (zext<64>(extract<7:0>(v13286)) & 0x3f))
  t191 = (v13265 + v13239)
  t192 = (v13302 ^ v13280)
  t193 = (v13317 * v13269)
  t194 = (v13330 ^ v13328)
  t195 = (v13332 * v13328)
  t196 = (v13343 >> 0x3c)
  t197 = (v13352 >> 0x20)
  t198 = (v13354 >> (zext<64>(extract<7:0>(v13345)) & 0x3f))
  t199 = (v13361 ^ v13339)
  t200 = (v13368 * v13328)
  t201 = (v13390 - v13309)
  t202 = (v13375 ^ v13324)
  t203 = (v13424 ^ v13417)
  t204 = concat(0x0, ((v13438 == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v13453)
  t206 = (v13465 ^ v13463)
  t207 = (v13467 * v13463)
  t208 = (v13478 >> 0x3c)
  t209 = (v13487 >> 0x20)
  t210 = (v13489 >> (zext<64>(extract<7:0>(v13480)) & 0x3f))
  t211 = (v13496 ^ v13474)
  t212 = (v13518 * v13463)
  t213 = (v13525 ^ v13324)
  t214 = (v13545 ^ v13538)
  t215 = concat(0x0, ((v13559 == 1) ? 0x1 : 0x0))
  t216 = zext<?>(v13574)
  t217 = (v13586 ^ v13584)
  t218 = (v13588 * v13584)
  t219 = (v13599 >> 0x3c)
  t220 = (v13608 >> 0x20)
  t221 = (v13610 >> (zext<64>(extract<7:0>(v13601)) & 0x3f))
  t222 = (v13617 ^ v13595)
  t223 = (v13624 * v13584)
  t224 = (v13631 ^ v13324)
  t225 = (v13642 ^ v13635)
  t226 = concat(0x0, ((v13649 == 1) ? 0x1 : 0x0))
  t227 = zext<?>(v13675)
  t228 = (v13687 ^ v13685)
  t229 = (v13689 * v13685)
  t230 = (v13700 >> 0x3c)
  t231 = (v13709 >> 0x20)
  t232 = (v13711 >> (zext<64>(extract<7:0>(v13702)) & 0x3f))
  t233 = (v13718 ^ v13696)
  t234 = (v13732 * v13685)
  t235 = (v13739 ^ v13324)
  t236 = (v13761 - v13309)
  t237 = (v13783 ^ v13779)
  t238 = (v13785 * v13779)
  t239 = (v13796 >> 0x3c)
  t240 = (v13805 >> 0x20)
  t241 = (v13807 >> (zext<64>(extract<7:0>(v13798)) & 0x3f))
  t242 = (v13821 + v13771)
  t243 = (v13814 ^ v13792)
  t244 = (v13831 * v13779)
  t245 = (v13838 ^ v10586)
  t246 = (v13842 - v13309)
  t247 = (v13896 - v13855)
  t248 = (v13933 + v13925)
  t249 = (v13855 + v12600)
  t250 = (v13959 + v13951)
  t251 = (v13176 | v13010)
  t252 = -(v12215)
  t253 = (v14042 * v14024)
  t254 = (v14067 * v12691)
  t255 = (v14050 + v12215)
  t256 = (v14069 - v14084)
  t257 = (v14106 - v14084)
  t258 = (v14124 - v14084)
  t259 = (v14199 & v14195)
  t260 = (v14201 + v14201)
  t261 = (v14195 + v14197)
  t262 = (v14216 - v14208)
  t263 = (v14236 & v14234)
  t264 = (v14224 & v14234)
  t265 = (v14252 >> 0x24)
  t266 = (v14261 >> 0x23)
  t267 = zext<?>(v14270)
  t268 = (v14226 & v14234)
  t269 = concat(0x0, (((~(v14294) & ~(v14298)) == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v14302)
  t271 = zext<?>(v14318)
  t272 = zext<?>(v14327)
  t273 = zext<?>(v14336)
  t274 = (v14337 << 0x24)
  t275 = (v14345 | v14278)
  t276 = (v14359 - v14361)
  t277 = (v14363 * v14054)
  t278 = (v14379 - v14361)
  t279 = (v14386 - v14371)
  t280 = (v14402 + v14394)
  t281 = (v14361 + v14416)
  t282 = -(v14416)
  t283 = (v14538 * v14518)
  t284 = (v14590 | v12946)
  t285 = (v14197 - v14352)
  t286 = concat(extract<63:8>(v14518), 0x0)
  t287 = (v14592 | v12984)
  t288 = zext<?>(v14629)
  t289 = concat(0x0, ((v14623 == 0) ? 0x1 : 0x0))
  t290 = concat(0x0, (((v14623 == 0) ? 0x1 : 0x0) & 0xfa))
  t291 = zext<?>(v14649)
  t292 = (v14599 * v14661)
  t293 = (v14679 + v14352)
  t294 = -(v14787)
  t295 = (v14797 * v14805)
  t296 = (v14815 * v12704)
  t297 = (v14817 - v14787)
  t298 = (v14823 - v14811)
  t299 = (v14821 + v14843)
  t300 = -(v14843)
  t301 = (v14900 * v14805)
  t302 = (v14908 + v14888)
  t303 = -(v14912)
  t304 = (v14948 * v14630)
  t305 = (v14950 - v14912)
  t306 = (v15056 * v15030)
  t307 = (v15104 & v15106)
  t308 = (v14630 + v15102)
  t309 = (v15115 & v15106)
  t310 = (v15130 >> 0x24)
  t311 = zext<?>(v15147)
  t312 = (v15148 << 0x24)
  t313 = (v15156 | v15123)
  t314 = (v15170 * v15163)
  t315 = (v15176 * v15163)
  t316 = (v15178 + v15102)
  t317 = (v15190 + v15172)
  t318 = (v15202 | v13433)
  t319 = concat(extract<63:8>(v15102), 0x1)
  t320 = concat(extract<63:8>(v15163), 0xfa)
  t321 = concat(extract<63:8>(v15163), 0xfb)
  t322 = (v15204 | v13644)
  t323 = concat(0x7fff001fee, ((v15227 == 0) ? 0x1 : 0x0))
  t324 = concat(0x7fff001fee, (((v15227 == 0) ? 0x1 : 0x0) | 0x1))
  t325 = concat(0x7fff001fee, ((((v15227 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb))
  t326 = zext<?>(v15379)
  t327 = (v15389 * v12691)
  t328 = (v15391 * v15382)
  t329 = (v15395 + v14069)
  t330 = (v15442 * v15440)
  t331 = (v15513 * v14661)
  t332 = (v15544 * v12665)
  t333 = -(v15555)
  t334 = (v15559 * v15567)
  t335 = (v15551 - v15555)
  t336 = (v15573 - v15569)
  t337 = (v15555 + v15595)
  t338 = -(v15595)
  t339 = (v15646 + v12488)
  t340 = zext<?>(v15662)
  t341 = zext<?>(v15672)
  t342 = zext<?>(v15675)
  t343 = (v15692 + v13743)
  t344 = zext<?>(v15717)
  t345 = zext<?>(v15720)
  t346 = zext<?>(v15733)
  t347 = zext<?>(v15746)
  t348 = (v15654 >> 0x20)
  t349 = (v15700 >> 0x20)
  t350 = zext<?>(v15788)
  t351 = zext<?>(v15801)
  t352 = zext<?>(v15812)
  t353 = (v15874 * v15876)
  t354 = (v15882 + v15878)
  t355 = (v15884 * v15567)
  t356 = (v15878 - v15892)
  t357 = (v15904 + v15896)
  t358 = (v15876 * v15918)
  t359 = (v15918 + v15924)
  t360 = (v15952 + v15944)
  t361 = (v15974 + v15966)
  t362 = (v15920 + v10346)
  t363 = (v15988 + v15892)
  t364 = (v16020 + v15231)
  t365 = (v16030 + v16038)
  t366 = (v16220 * v16218)
  t367 = (v16226 >> 0x20)
  t368 = (v16235 >> 0x3c)
  t369 = (v16228 >> (zext<64>(extract<7:0>(v16237)) & 0x3f))
  t370 = (v16244 ^ v16222)
  t371 = (v16253 * v16218)
  t372 = (v16260 ^ v16214)
  t373 = (v16216 << 0x30)
  t374 = (v16271 | v16110)
  t375 = (v16285 * v16264)
  t376 = -(v16287)
  t377 = (v16303 * v16264)
  t378 = (v16309 ^ v16214)
  t379 = (v16311 ^ v16305)
  t380 = (v16325 * v16264)
  t381 = (v16331 - v16327)
  t382 = extract<63:56>(v2048)
  t383 = extract<55:48>(v2048)
  t384 = extract<47:40>(v2048)
  t385 = extract<39:32>(v2048)
  t386 = extract<31:24>(v2048)
  t387 = extract<23:16>(v2048)
  t388 = extract<15:8>(v2048)
  t389 = extract<63:56>(v2050)
  t390 = extract<55:48>(v2050)
  t391 = extract<47:40>(v2050)
  t392 = extract<39:32>(v2050)
  t393 = extract<31:24>(v2050)
  t394 = extract<23:16>(v2050)
  t395 = extract<15:8>(v2050)
  t396 = extract<63:56>(v2054)
  t397 = extract<55:48>(v2054)
  t398 = extract<47:40>(v2054)
  t399 = extract<39:32>(v2054)
  t400 = extract<31:24>(v2054)
  t401 = extract<23:16>(v2054)
  t402 = extract<15:8>(v2054)
  t403 = extract<63:56>(v2058)
  t404 = extract<55:48>(v2058)
  t405 = extract<47:40>(v2058)
  t406 = extract<39:32>(v2058)
  t407 = extract<31:24>(v2058)
  t408 = extract<23:16>(v2058)
  t409 = extract<15:8>(v2058)
  t410 = extract<63:56>(v2056)
  t411 = extract<55:48>(v2056)
  t412 = extract<47:40>(v2056)
  t413 = extract<39:32>(v2056)
  t414 = extract<31:24>(v2056)
  t415 = extract<23:16>(v2056)
  t416 = extract<15:8>(v2056)
  t417 = extract<63:56>(v2051)
  t418 = extract<55:48>(v2051)
  t419 = extract<47:40>(v2051)
  t420 = extract<39:32>(v2051)
  t421 = extract<31:24>(v2051)
  t422 = extract<23:16>(v2051)
  t423 = extract<15:8>(v2051)
  t424 = extract<63:56>(v2053)
  t425 = extract<55:48>(v2053)
  t426 = extract<47:40>(v2053)
  t427 = extract<39:32>(v2053)
  t428 = extract<31:24>(v2053)
  t429 = extract<23:16>(v2053)
  t430 = extract<15:8>(v2053)
  t431 = extract<63:56>(v2055)
  t432 = extract<55:48>(v2055)
  t433 = extract<47:40>(v2055)
  t434 = extract<39:32>(v2055)
  t435 = extract<31:24>(v2055)
  t436 = extract<23:16>(v2055)
  t437 = extract<15:8>(v2055)
  t438 = extract<63:56>(v2057)
  t439 = extract<55:48>(v2057)
  t440 = extract<47:40>(v2057)
  t441 = extract<39:32>(v2057)
  t442 = extract<31:24>(v2057)
  t443 = extract<23:16>(v2057)
  t444 = extract<15:8>(v2057)
  t445 = extract<63:56>(v2403)
  t446 = extract<55:48>(v2403)
  t447 = extract<47:40>(v2403)
  t448 = extract<39:32>(v2403)
  t449 = extract<31:24>(v2403)
  t450 = extract<23:16>(v2403)
  t451 = extract<15:8>(v2403)
  t452 = extract<63:56>(v2059)
  t453 = extract<55:48>(v2059)
  t454 = extract<47:40>(v2059)
  t455 = extract<39:32>(v2059)
  t456 = extract<31:24>(v2059)
  t457 = extract<23:16>(v2059)
  t458 = extract<15:8>(v2059)
  t459 = extract<63:56>(v2049)
  t460 = extract<55:48>(v2049)
  t461 = extract<47:40>(v2049)
  t462 = extract<39:32>(v2049)
  t463 = extract<31:24>(v2049)
  t464 = extract<23:16>(v2049)
  t465 = extract<15:8>(v2049)
  t466 = extract<63:56>(v4314)
  t467 = extract<55:48>(v4314)
  t468 = extract<47:40>(v4314)
  t469 = extract<39:32>(v4314)
  t470 = extract<31:24>(v4314)
  t471 = extract<23:16>(v4314)
  t472 = extract<15:8>(v4314)
  t473 = extract<63:56>(v4342)
  t474 = extract<55:48>(v4342)
  t475 = extract<47:40>(v4342)
  t476 = extract<39:32>(v4342)
  t477 = extract<31:24>(v4342)
  t478 = extract<23:16>(v4342)
  t479 = extract<15:8>(v4342)
  t480 = extract<63:56>(v4355)
  t481 = extract<55:48>(v4355)
  t482 = extract<47:40>(v4355)
  t483 = extract<39:32>(v4355)
  t484 = extract<31:24>(v4355)
  t485 = extract<23:16>(v4355)
  t486 = extract<15:8>(v4355)
  t487 = extract<63:56>(v4368)
  t488 = extract<55:48>(v4368)
  t489 = extract<47:40>(v4368)
  t490 = extract<39:32>(v4368)
  t491 = extract<31:24>(v4368)
  t492 = extract<23:16>(v4368)
  t493 = extract<15:8>(v4368)
  t494 = extract<63:56>(v4394)
  t495 = extract<55:48>(v4394)
  t496 = extract<47:40>(v4394)
  t497 = extract<39:32>(v4394)
  t498 = extract<31:24>(v4394)
  t499 = extract<23:16>(v4394)
  t500 = extract<15:8>(v4394)
  t501 = extract<63:56>(v4407)
  t502 = extract<55:48>(v4407)
  t503 = extract<47:40>(v4407)
  t504 = extract<39:32>(v4407)
  t505 = extract<31:24>(v4407)
  t506 = extract<23:16>(v4407)
  t507 = extract<15:8>(v4407)
  t508 = extract<63:56>(v4420)
  t509 = extract<55:48>(v4420)
  t510 = extract<47:40>(v4420)
  t511 = extract<39:32>(v4420)
  t512 = extract<31:24>(v4420)
  t513 = extract<23:16>(v4420)
  t514 = extract<15:8>(v4420)
  t515 = extract<63:56>(v4433)
  t516 = extract<55:48>(v4433)
  t517 = extract<47:40>(v4433)
  t518 = extract<39:32>(v4433)
  t519 = extract<31:24>(v4433)
  t520 = extract<23:16>(v4433)
  t521 = extract<15:8>(v4433)
  t522 = extract<63:56>(v4446)
  t523 = extract<55:48>(v4446)
  t524 = extract<47:40>(v4446)
  t525 = extract<39:32>(v4446)
  t526 = extract<31:24>(v4446)
  t527 = extract<23:16>(v4446)
  t528 = extract<15:8>(v4446)
  t529 = extract<63:56>(v4459)
  t530 = extract<55:48>(v4459)
  t531 = extract<47:40>(v4459)
  t532 = extract<39:32>(v4459)
  t533 = extract<31:24>(v4459)
  t534 = extract<23:16>(v4459)
  t535 = extract<15:8>(v4459)
  t536 = extract<63:56>(v8610)
  t537 = extract<55:48>(v8610)
  t538 = extract<47:40>(v8610)
  t539 = extract<39:32>(v8610)
  t540 = extract<31:24>(v8610)
  t541 = extract<23:16>(v8610)
  t542 = extract<15:8>(v8610)
  t543 = extract<63:56>(v8803)
  t544 = extract<55:48>(v8803)
  t545 = extract<47:40>(v8803)
  t546 = extract<39:32>(v8803)
  t547 = extract<31:24>(v8803)
  t548 = extract<23:16>(v8803)
  t549 = extract<15:8>(v8803)
  t550 = extract<63:56>(v8822)
  t551 = extract<55:48>(v8822)
  t552 = extract<47:40>(v8822)
  t553 = extract<39:32>(v8822)
  t554 = extract<31:24>(v8822)
  t555 = extract<23:16>(v8822)
  t556 = extract<15:8>(v8822)
  t557 = extract<63:56>(v9192)
  t558 = extract<55:48>(v9192)
  t559 = extract<47:40>(v9192)
  t560 = extract<39:32>(v9192)
  t561 = extract<31:24>(v9192)
  t562 = extract<23:16>(v9192)
  t563 = extract<15:8>(v9192)
  t564 = extract<63:56>(v9231)
  t565 = extract<55:48>(v9231)
  t566 = extract<47:40>(v9231)
  t567 = extract<39:32>(v9231)
  t568 = extract<31:24>(v9231)
  t569 = extract<23:16>(v9231)
  t570 = extract<15:8>(v9231)
  t571 = extract<63:56>(v9254)
  t572 = extract<55:48>(v9254)
  t573 = extract<47:40>(v9254)
  t574 = extract<39:32>(v9254)
  t575 = extract<31:24>(v9254)
  t576 = extract<23:16>(v9254)
  t577 = extract<15:8>(v9254)
  t578 = extract<63:56>(v9458)
  t579 = extract<55:48>(v9458)
  t580 = extract<47:40>(v9458)
  t581 = extract<39:32>(v9458)
  t582 = extract<31:24>(v9458)
  t583 = extract<23:16>(v9458)
  t584 = extract<15:8>(v9458)
  t585 = extract<63:56>(v9511)
  t586 = extract<55:48>(v9511)
  t587 = extract<47:40>(v9511)
  t588 = extract<39:32>(v9511)
  t589 = extract<31:24>(v9511)
  t590 = extract<23:16>(v9511)
  t591 = extract<15:8>(v9511)
  t592 = extract<63:56>(v9638)
  t593 = extract<55:48>(v9638)
  t594 = extract<47:40>(v9638)
  t595 = extract<39:32>(v9638)
  t596 = extract<31:24>(v9638)
  t597 = extract<23:16>(v9638)
  t598 = extract<15:8>(v9638)
  t599 = extract<63:56>(v9701)
  t600 = extract<55:48>(v9701)
  t601 = extract<47:40>(v9701)
  t602 = extract<39:32>(v9701)
  t603 = extract<31:24>(v9701)
  t604 = extract<23:16>(v9701)
  t605 = extract<15:8>(v9701)
  t606 = extract<63:56>(v10234)
  t607 = extract<55:48>(v10234)
  t608 = extract<47:40>(v10234)
  t609 = extract<39:32>(v10234)
  t610 = extract<31:24>(v10234)
  t611 = extract<23:16>(v10234)
  t612 = extract<15:8>(v10234)
  t613 = extract<63:56>(v10463)
  t614 = extract<55:48>(v10463)
  t615 = extract<47:40>(v10463)
  t616 = extract<39:32>(v10463)
  t617 = extract<31:24>(v10463)
  t618 = extract<23:16>(v10463)
  t619 = extract<15:8>(v10463)
  t620 = extract<63:56>(v10488)
  t621 = extract<55:48>(v10488)
  t622 = extract<47:40>(v10488)
  t623 = extract<39:32>(v10488)
  t624 = extract<31:24>(v10488)
  t625 = extract<23:16>(v10488)
  t626 = extract<15:8>(v10488)
  t627 = extract<63:56>(v10586)
  t628 = extract<55:48>(v10586)
  t629 = extract<47:40>(v10586)
  t630 = extract<39:32>(v10586)
  t631 = extract<31:24>(v10586)
  t632 = extract<23:16>(v10586)
  t633 = extract<15:8>(v10586)
  t634 = extract<63:56>(v12488)
  t635 = extract<55:48>(v12488)
  t636 = extract<47:40>(v12488)
  t637 = extract<39:32>(v12488)
  t638 = extract<31:24>(v12488)
  t639 = extract<23:16>(v12488)
  t640 = extract<15:8>(v12488)
  t641 = (v12583 - v12590)
  t642 = extract<63:56>(v12613)
  t643 = extract<55:48>(v12613)
  t644 = extract<47:40>(v12613)
  t645 = extract<39:32>(v12613)
  t646 = extract<31:24>(v12613)
  t647 = extract<23:16>(v12613)
  t648 = extract<15:8>(v12613)
  t649 = extract<63:56>(v12626)
  t650 = extract<55:48>(v12626)
  t651 = extract<47:40>(v12626)
  t652 = extract<39:32>(v12626)
  t653 = extract<31:24>(v12626)
  t654 = extract<23:16>(v12626)
  t655 = extract<15:8>(v12626)
  t656 = extract<63:56>(v12639)
  t657 = extract<55:48>(v12639)
  t658 = extract<47:40>(v12639)
  t659 = extract<39:32>(v12639)
  t660 = extract<31:24>(v12639)
  t661 = extract<23:16>(v12639)
  t662 = extract<15:8>(v12639)
  t663 = extract<63:56>(v12652)
  t664 = extract<55:48>(v12652)
  t665 = extract<47:40>(v12652)
  t666 = extract<39:32>(v12652)
  t667 = extract<31:24>(v12652)
  t668 = extract<23:16>(v12652)
  t669 = extract<15:8>(v12652)
  t670 = extract<63:56>(v12665)
  t671 = extract<55:48>(v12665)
  t672 = extract<47:40>(v12665)
  t673 = extract<39:32>(v12665)
  t674 = extract<31:24>(v12665)
  t675 = extract<23:16>(v12665)
  t676 = extract<15:8>(v12665)
  t677 = extract<63:56>(v12678)
  t678 = extract<55:48>(v12678)
  t679 = extract<47:40>(v12678)
  t680 = extract<39:32>(v12678)
  t681 = extract<31:24>(v12678)
  t682 = extract<23:16>(v12678)
  t683 = extract<15:8>(v12678)
  t684 = extract<63:56>(v12691)
  t685 = extract<55:48>(v12691)
  t686 = extract<47:40>(v12691)
  t687 = extract<39:32>(v12691)
  t688 = extract<31:24>(v12691)
  t689 = extract<23:16>(v12691)
  t690 = extract<15:8>(v12691)
  t691 = extract<63:56>(v12706)
  t692 = extract<55:48>(v12706)
  t693 = extract<47:40>(v12706)
  t694 = extract<39:32>(v12706)
  t695 = extract<31:24>(v12706)
  t696 = extract<23:16>(v12706)
  t697 = extract<15:8>(v12706)
  t698 = (extract<31:0>(v12772) & extract<31:0>(v12530))
  t699 = extract<63:56>(v12775)
  t700 = extract<55:48>(v12775)
  t701 = extract<47:40>(v12775)
  t702 = extract<39:32>(v12775)
  t703 = extract<31:24>(v12774)
  t704 = extract<23:16>(v12774)
  t705 = extract<15:8>(v12774)
  t706 = extract<63:56>(v12946)
  t707 = extract<55:48>(v12946)
  t708 = extract<47:40>(v12946)
  t709 = extract<39:32>(v12946)
  t710 = extract<31:24>(v12946)
  t711 = extract<23:16>(v12946)
  t712 = extract<15:8>(v12946)
  t713 = extract<63:56>(v12984)
  t714 = extract<55:48>(v12984)
  t715 = extract<47:40>(v12984)
  t716 = extract<39:32>(v12984)
  t717 = extract<31:24>(v12984)
  t718 = extract<23:16>(v12984)
  t719 = extract<15:8>(v12984)
  t720 = extract<63:56>(v12704)
  t721 = extract<55:48>(v12704)
  t722 = extract<47:40>(v12704)
  t723 = extract<39:32>(v12704)
  t724 = extract<31:24>(v12704)
  t725 = extract<23:16>(v12704)
  t726 = extract<15:8>(v12704)
  t727 = extract<63:56>(v12215)
  t728 = extract<55:48>(v12215)
  t729 = extract<47:40>(v12215)
  t730 = extract<39:32>(v12215)
  t731 = extract<31:24>(v12215)
  t732 = extract<23:16>(v12215)
  t733 = extract<15:8>(v12215)
  t734 = extract<63:56>(v13151)
  t735 = extract<55:48>(v13151)
  t736 = extract<47:40>(v13151)
  t737 = extract<39:32>(v13151)
  t738 = extract<31:24>(v13151)
  t739 = extract<23:16>(v13151)
  t740 = extract<15:8>(v13151)
  t741 = (0x1 & ((v13047 == 1) ? 0x1 : 0x0))
  t742 = zext<?>(v13171)
  t743 = (extract<31:0>(v13169) & v13172)
  t744 = extract<63:56>(v13433)
  t745 = extract<55:48>(v13433)
  t746 = extract<47:40>(v13433)
  t747 = extract<39:32>(v13433)
  t748 = extract<31:24>(v13433)
  t749 = extract<23:16>(v13433)
  t750 = extract<15:8>(v13433)
  t751 = extract<31:0>(v13451)
  t752 = extract<63:56>(v13554)
  t753 = extract<55:48>(v13554)
  t754 = extract<47:40>(v13554)
  t755 = extract<39:32>(v13554)
  t756 = extract<31:24>(v13554)
  t757 = extract<23:16>(v13554)
  t758 = extract<15:8>(v13554)
  t759 = extract<31:0>(v13572)
  t760 = ((v13559 == 1) ? 0x1 : 0x0)
  t761 = extract<63:56>(v13644)
  t762 = extract<55:48>(v13644)
  t763 = extract<47:40>(v13644)
  t764 = extract<39:32>(v13644)
  t765 = extract<31:24>(v13644)
  t766 = extract<23:16>(v13644)
  t767 = extract<15:8>(v13644)
  t768 = extract<31:0>(v13664)
  t769 = (v13574 & extract<31:0>(v13664))
  t770 = extract<63:56>(v13743)
  t771 = extract<55:48>(v13743)
  t772 = extract<47:40>(v13743)
  t773 = extract<39:32>(v13743)
  t774 = extract<31:24>(v13743)
  t775 = extract<23:16>(v13743)
  t776 = extract<15:8>(v13743)
  t777 = extract<63:56>(v14005)
  t778 = extract<55:48>(v14005)
  t779 = extract<47:40>(v14005)
  t780 = extract<39:32>(v14005)
  t781 = extract<31:24>(v14005)
  t782 = extract<23:16>(v14005)
  t783 = extract<15:8>(v14005)
  t784 = extract<63:56>(v14024)
  t785 = extract<55:48>(v14024)
  t786 = extract<47:40>(v14024)
  t787 = extract<39:32>(v14024)
  t788 = extract<31:24>(v14024)
  t789 = extract<23:16>(v14024)
  t790 = extract<15:8>(v14024)
  t791 = extract<63:56>(v14069)
  t792 = extract<55:48>(v14069)
  t793 = extract<47:40>(v14069)
  t794 = extract<39:32>(v14069)
  t795 = extract<31:24>(v14069)
  t796 = extract<23:16>(v14069)
  t797 = extract<15:8>(v14069)
  t798 = (extract<31:0>(v14263) & 0x1bd69a)
  t799 = (v14278 - v14245)
  t800 = (extract<31:0>(v14300) | v14270)
  t801 = (v14245 - v14238)
  t802 = (extract<31:0>(v14254) + zext<?>(v14312))
  t803 = (v14318 - v14302)
  t804 = (v14327 + 0xdeb4d)
  t805 = zext<?>(v13114)
  t806 = (((v14623 == 0) ? 0x1 : 0x0) & 0xfa)
  t807 = zext<?>(v14648)
  t808 = extract<63:56>(v14661)
  t809 = extract<55:48>(v14661)
  t810 = extract<47:40>(v14661)
  t811 = extract<39:32>(v14661)
  t812 = extract<31:24>(v14649)
  t813 = extract<23:16>(v14649)
  t814 = extract<15:8>(v14649)
  t815 = extract<63:56>(v14683)
  t816 = extract<55:48>(v14683)
  t817 = extract<47:40>(v14683)
  t818 = extract<39:32>(v14683)
  t819 = extract<31:24>(v14683)
  t820 = extract<23:16>(v14683)
  t821 = extract<15:8>(v14683)
  t822 = (v15123 - v15108)
  t823 = (extract<31:0>(v15132) + zext<?>(v15141))
  t824 = extract<63:56>(v15231)
  t825 = extract<55:48>(v15231)
  t826 = extract<47:40>(v15231)
  t827 = extract<39:32>(v15231)
  t828 = extract<31:24>(v15231)
  t829 = extract<23:16>(v15231)
  t830 = extract<15:8>(v15231)
  t831 = extract<63:56>(v14187)
  t832 = extract<55:48>(v14187)
  t833 = extract<47:40>(v14187)
  t834 = extract<39:32>(v14187)
  t835 = extract<31:24>(v14187)
  t836 = extract<23:16>(v14187)
  t837 = extract<15:8>(v14187)
  t838 = extract<63:56>(v14488)
  t839 = extract<55:48>(v14488)
  t840 = extract<47:40>(v14488)
  t841 = extract<39:32>(v14488)
  t842 = extract<31:24>(v14488)
  t843 = extract<23:16>(v14488)
  t844 = extract<15:8>(v14488)
  t845 = extract<63:56>(v14582)
  t846 = extract<55:48>(v14582)
  t847 = extract<47:40>(v14582)
  t848 = extract<39:32>(v14582)
  t849 = extract<31:24>(v14582)
  t850 = extract<23:16>(v14582)
  t851 = extract<15:8>(v14582)
  t852 = extract<63:56>(v15290)
  t853 = extract<55:48>(v15290)
  t854 = extract<47:40>(v15290)
  t855 = extract<39:32>(v15290)
  t856 = extract<31:24>(v15290)
  t857 = extract<23:16>(v15290)
  t858 = extract<15:8>(v15290)
  t859 = extract<63:56>(v14871)
  t860 = extract<55:48>(v14871)
  t861 = extract<47:40>(v14871)
  t862 = extract<39:32>(v14871)
  t863 = extract<31:24>(v14871)
  t864 = extract<23:16>(v14871)
  t865 = extract<15:8>(v14871)
  t866 = extract<63:56>(v15022)
  t867 = extract<55:48>(v15022)
  t868 = extract<47:40>(v15022)
  t869 = extract<39:32>(v15022)
  t870 = extract<31:24>(v15022)
  t871 = extract<23:16>(v15022)
  t872 = extract<15:8>(v15022)
  t873 = extract<63:56>(v15094)
  t874 = extract<55:48>(v15094)
  t875 = extract<47:40>(v15094)
  t876 = extract<39:32>(v15094)
  t877 = extract<31:24>(v15094)
  t878 = extract<23:16>(v15094)
  t879 = extract<15:8>(v15094)
  t880 = extract<63:56>(v15194)
  t881 = extract<55:48>(v15194)
  t882 = extract<47:40>(v15194)
  t883 = extract<39:32>(v15194)
  t884 = extract<31:24>(v15194)
  t885 = extract<23:16>(v15194)
  t886 = extract<15:8>(v15194)
  t887 = ((((v15227 == 0) ? 0x1 : 0x0) | 0x1) & 0xfb)
  t888 = zext<?>(v15378)
  t889 = extract<63:56>(v15399)
  t890 = extract<55:48>(v15399)
  t891 = extract<47:40>(v15399)
  t892 = extract<39:32>(v15399)
  t893 = extract<31:24>(v15399)
  t894 = extract<23:16>(v15399)
  t895 = extract<15:8>(v15399)
  t896 = extract<63:56>(v15490)
  t897 = extract<55:48>(v15490)
  t898 = extract<47:40>(v15490)
  t899 = extract<39:32>(v15490)
  t900 = extract<31:24>(v15490)
  t901 = extract<23:16>(v15490)
  t902 = extract<15:8>(v15490)
  t903 = extract<63:56>(v15525)
  t904 = extract<55:48>(v15525)
  t905 = extract<47:40>(v15525)
  t906 = extract<39:32>(v15525)
  t907 = extract<31:24>(v15525)
  t908 = extract<23:16>(v15525)
  t909 = extract<15:8>(v15525)
  t910 = extract<63:56>(v15623)
  t911 = extract<55:48>(v15623)
  t912 = extract<47:40>(v15623)
  t913 = extract<39:32>(v15623)
  t914 = extract<31:24>(v15623)
  t915 = extract<23:16>(v15623)
  t916 = extract<15:8>(v15623)
  t917 = (v15672 & extract<31:0>(v13451))
  t918 = extract<31:0>(v15700)
  t919 = (v15717 - extract<31:0>(v15654))
  t920 = extract<31:0>(v15654)
  t921 = (0xb4efb67f - v15733)
  t922 = extract<31:24>(v15654)
  t923 = extract<23:16>(v15654)
  t924 = extract<15:8>(v15654)
  t925 = (extract<31:0>(v15781) - extract<31:0>(v15774))
  t926 = extract<31:0>(v15774)
  t927 = (0x85db429a - v15801)
  t928 = extract<31:24>(v15774)
  t929 = extract<23:16>(v15774)
  t930 = extract<15:8>(v15774)
  t931 = extract<7:0>(v15774)
  t932 = extract<63:56>(v16092)
  t933 = extract<55:48>(v16092)
  t934 = extract<47:40>(v16092)
  t935 = extract<39:32>(v16092)
  t936 = extract<31:24>(v16092)
  t937 = extract<23:16>(v16092)
  t938 = extract<15:8>(v16092)
  t939 = extract<63:56>(v16100)
  t940 = extract<55:48>(v16100)
  t941 = extract<47:40>(v16100)
  t942 = extract<39:32>(v16100)
  t943 = extract<31:24>(v16100)
  t944 = extract<23:16>(v16100)
  t945 = extract<15:8>(v16100)
  t946 = extract<63:56>(v16132)
  t947 = extract<55:48>(v16132)
  t948 = extract<47:40>(v16132)
  t949 = extract<39:32>(v16132)
  t950 = extract<31:24>(v16132)
  t951 = extract<23:16>(v16132)
  t952 = extract<15:8>(v16132)
  t953 = extract<63:56>(v16130)
  t954 = extract<55:48>(v16130)
  t955 = extract<47:40>(v16130)
  t956 = extract<39:32>(v16130)
  t957 = extract<31:24>(v16130)
  t958 = extract<23:16>(v16130)
  t959 = extract<15:8>(v16130)
  t960 = extract<7:0>(v16278)
  t961 = (0x2 * extract<7:0>(v16278))
  t962 = (0x3 * extract<7:0>(v16278))
  t963 = (0x4 * extract<7:0>(v16278))
  t964 = (0x5 * extract<7:0>(v16278))
  t965 = (0x6 * extract<7:0>(v16278))
  t966 = (0x7 * extract<7:0>(v16278))
  t967 = (0x8 * extract<7:0>(v16278))
  t968 = (0x9 * extract<7:0>(v16278))
  t969 = (0xa * extract<7:0>(v16278))
  t970 = (0xb * extract<7:0>(v16278))
  t971 = (0xc * extract<7:0>(v16278))
  t972 = (0xd * extract<7:0>(v16278))
  t973 = (0xe * extract<7:0>(v16278))
  t974 = (0xf * extract<7:0>(v16278))
  t975 = (0x10 * extract<7:0>(v16278))
  t976 = (0x11 * extract<7:0>(v16278))
  t977 = (0x12 * extract<7:0>(v16278))
  t978 = (0x13 * extract<7:0>(v16278))
  t979 = (0x14 * extract<7:0>(v16278))
  t980 = (0x15 * extract<7:0>(v16278))
  t981 = (0x16 * extract<7:0>(v16278))
  t982 = (0x17 * extract<7:0>(v16278))
  t983 = (0x18 * extract<7:0>(v16278))
  t984 = (0x19 * extract<7:0>(v16278))
  t985 = (0x1a * extract<7:0>(v16278))
  t986 = (0x1b * extract<7:0>(v16278))
  t987 = (0x1c * extract<7:0>(v16278))
  t988 = (0x1d * extract<7:0>(v16278))
  t989 = (0x1e * extract<7:0>(v16278))
  t990 = (0x1f * extract<7:0>(v16278))
  t991 = (0x20 * extract<7:0>(v16278))
  t992 = (0x21 * extract<7:0>(v16278))
  t993 = (0x22 * extract<7:0>(v16278))
  t994 = (0x23 * extract<7:0>(v16278))
  t995 = (0x24 * extract<7:0>(v16278))
  t996 = (0x25 * extract<7:0>(v16278))
  t997 = (0x26 * extract<7:0>(v16278))
  t998 = (0x27 * extract<7:0>(v16278))
  t999 = (0x28 * extract<7:0>(v16278))
  t1000 = (0x29 * extract<7:0>(v16278))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140ef9731: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1406490eb: mov rbp, rsp
    rbp = v2791;

    // 0x1406490f5: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1406490fd: mov r9, qword ptr [r12 + 0xf0]
    r9 = v2406;

    // 0x140649105: mov rdi, qword ptr [r12 + 0x1a8]
    rdi = v2752;

    // 0x140649120: mov rdx, rax
    rdx = v2830;

    // 0x140649156: mov rdx, rdi
    rdx = v2817;

    // 0x140649190: sub rax, rcx
    rax = v2987;

    // 0x140649193: imul rax, rdi
    rax = v2995;

    // 0x140649197: mov r10, rdi
    r10 = v2953;

    // 0x14064919d: add r14, rcx
    r14 = v3009;

    // 0x1406491c1: mov rsi, r9
    rsi = v2815;

    // 0x1406491c4: xor rsi, rax
    rsi = v3052;

    // 0x1406491cb: mov rcx, rsi
    rcx = v3063;

    // 0x1406491d2: mov rdi, rsi
    rdi = v3063;

    // 0x1406491df: mov rbx, rdi
    rbx = v3092;

    // 0x1406491ec: mov rdi, r9
    rdi = v2815;

    // 0x1406491ef: xor rdi, rsi
    rdi = v3101;

    // 0x1406491f6: mov rcx, rdi
    rcx = v3112;

    // 0x1406491fd: mov r8, rdi
    r8 = v3112;

    // 0x140649215: mov r15, rbx
    r15 = v3141;

    // 0x14064923c: mov r8, r9
    r8 = v2815;

    // 0x140649246: mov rsi, r9
    rsi = v2815;

    // 0x140649249: xor rsi, rax
    rsi = v3193;

    // 0x140649250: mov rcx, rsi
    rcx = v3217;

    // 0x140649257: mov rdi, rsi
    rdi = v3217;

    // 0x140649294: mov rsi, r8
    rsi = v3195;

    // 0x140649297: xor rsi, rax
    rsi = v3303;

    // 0x14064929e: mov rcx, rsi
    rcx = v3314;

    // 0x1406492a5: mov rdi, rsi
    rdi = v3314;

    // 0x1406492bb: mov r9, rax
    r9 = v3356;

    // 0x1406492ed: mov rdi, rcx
    rdi = v3400;

    // 0x1406492f0: mov r8, rcx
    r8 = v3400;

    // 0x1406492fa: mov rcx, rdi
    rcx = v3415;

    // 0x140649301: mov rsi, rdi
    rsi = v3415;

    // 0x14064931c: mov rdi, r8
    rdi = v3406;

    // 0x140649326: mov rcx, rdi
    rcx = v3466;

    // 0x14064932d: mov rdx, rdi
    rdx = v3466;

    // 0x14064937b: mov rdi, r8
    rdi = v3406;

    // 0x14064937e: mov r9, r8
    r9 = v3406;

    // 0x14064938f: mov rcx, rdi
    rcx = v3610;

    // 0x140649396: mov r8, rdi
    r8 = v3610;

    // 0x1406493db: mov r8, r9
    r8 = v3590;

    // 0x1406493e5: mov rcx, r8
    rcx = v3716;

    // 0x1406493ec: mov r9, r8
    r9 = v3716;

    // 0x1406493f3: shr r9, cl
    r9 = v3731;

    // 0x14064942e: mov r10, rsi
    r10 = v3793;

    // 0x140649438: mov rcx, r10
    rcx = v3806;

    // 0x14064943f: mov r8, r10
    r8 = v3806;

    // 0x140649463: mov r10, rsi
    r10 = v3793;

    // 0x14064946d: mov rcx, r10
    rcx = v3875;

    // 0x140649474: mov rdi, r10
    rdi = v3875;

    // 0x14064948f: mov rax, qword ptr [rbp - 0x28]
    rax = v2902;

    // 0x1406494c0: mov r9, rsi
    r9 = v3793;

    // 0x1406494ca: mov rcx, r9
    rcx = v3983;

    // 0x1406494d1: mov r10, r9
    r10 = v3983;

    // 0x140649514: mov rcx, rsi
    rcx = v4067;

    // 0x14064951b: mov r9, rsi
    r9 = v4067;

    // 0x140649542: mov r9, rax
    r9 = v3928;

    // 0x14064956c: or rdx, rdi
    rdx = v4139;

    // 0x140649580: mov r11, qword ptr [rbp - 0x40]
    r11 = v2912;

    // 0x140649584: or r11, rax
    r11 = v4215;

    // 0x140649591: or r11, rax
    r11 = v4242;

    // 0x140649594: or r11, rdx
    r11 = v4255;

    // 0x1406495a8: imul rax, r11
    rax = v4287;

    // 0x1406495c0: imul rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1406495d0: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1406495db: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1406495e4: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1406495f0: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1406495fc: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x14064960b: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x14064961a: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140649629: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x140649638: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x140649647: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x140649656: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1406496aa: mov rdx, rcx
    rdx = v4513;

    // 0x1406496ad: mov r8, rcx
    r8 = v4513;

    // 0x1406496b0: xor rdx, rax
    rdx = v4515;

    // 0x1406496b7: mov rcx, rdx
    rcx = v4528;

    // 0x1406496be: mov rsi, rdx
    rsi = v4528;

    // 0x1406496d5: mov rdi, r8
    rdi = v4519;

    // 0x1406496d8: mov r14, r8
    r14 = v4519;

    // 0x1406496db: xor rdi, rdx
    rdi = v4564;

    // 0x1406496e2: mov rcx, rdi
    rcx = v4577;

    // 0x1406496e9: mov r8, rdi
    r8 = v4577;

    // 0x14064970b: mov r13, r9
    r13 = v4133;

    // 0x14064973a: mov r9, r14
    r9 = v4568;

    // 0x14064973d: xor r9, rsi
    r9 = v4668;

    // 0x140649744: mov rcx, r9
    rcx = v4679;

    // 0x14064974b: mov r10, r9
    r10 = v4679;

    // 0x14064977c: mov r10, r14
    r10 = v4568;

    // 0x14064977f: xor r10, r9
    r10 = v4745;

    // 0x140649786: mov rcx, r10
    rcx = v4756;

    // 0x14064978d: mov r11, r10
    r11 = v4756;

    // 0x1406497bf: mov r9, r14
    r9 = v4568;

    // 0x1406497c2: xor r9, r11
    r9 = v4822;

    // 0x1406497c9: mov rcx, r9
    rcx = v4833;

    // 0x1406497d0: mov r10, r9
    r10 = v4833;

    // 0x1406497e7: mov r15, r14
    r15 = v4568;

    // 0x1406497ea: xor r15, rbx
    r15 = v4869;

    // 0x1406497f1: mov rcx, r15
    rcx = v4880;

    // 0x1406497f8: mov r9, r15
    r9 = v4880;

    // 0x140649835: mov r11, r14
    r11 = v4568;

    // 0x140649838: xor r11, r10
    r11 = v4959;

    // 0x14064983f: mov rcx, r11
    rcx = v4970;

    // 0x140649846: mov rbx, r11
    rbx = v4970;

    // 0x140649882: mov r11, r14
    r11 = v4568;

    // 0x140649885: xor r11, r10
    r11 = v5045;

    // 0x14064988c: mov rcx, r11
    rcx = v5056;

    // 0x140649893: mov rbx, r11
    rbx = v5056;

    // 0x1406498c8: or rsi, rax
    rsi = v4743;

    // 0x1406498d8: or r9, qword ptr [rbp - 0x38]
    r9 = v2830;

    // 0x1406498dc: or rsi, r9
    rsi = v5145;

    // 0x1406498df: mov r12, r9
    r12 = v5170;

    // 0x1406498e6: mov rax, qword ptr [rbp - 0x10]
    rax = v2852;

    // 0x1406498ed: imul rsi, rax
    rsi = v5199;

    // 0x1406498f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2813;

    // 0x140649902: mov r9, qword ptr [rbp - 0x68]
    r9 = v3007;

    // 0x140649906: imul rdi, r9
    rdi = v5219;

    // 0x14064992a: add rax, r14
    rax = v4568;

    // 0x14064993e: mov rsi, rax
    rsi = v5292;

    // 0x140649941: xor rsi, rdx
    rsi = v5311;

    // 0x140649948: mov rcx, rsi
    rcx = v5322;

    // 0x14064994f: mov rdi, rsi
    rdi = v5322;

    // 0x140649966: mov r8, rax
    r8 = v5292;

    // 0x140649969: xor r8, rsi
    r8 = v5358;

    // 0x140649970: mov rcx, r8
    rcx = v5369;

    // 0x140649977: mov r11, r8
    r11 = v5369;

    // 0x1406499c6: mov rbx, rax
    rbx = v5292;

    // 0x1406499c9: xor rbx, r11
    rbx = v5458;

    // 0x1406499d0: mov rcx, rbx
    rcx = v5469;

    // 0x1406499d7: mov r15, rbx
    r15 = v5469;

    // 0x1406499e8: or rsi, r12
    rsi = v5456;

    // 0x140649a0c: xor rax, rbx
    rax = v5542;

    // 0x140649a13: mov rcx, rax
    rcx = v5551;

    // 0x140649a1a: mov r15, rax
    r15 = v5551;

    // 0x140649a40: or rcx, r11
    rcx = v5615;

    // 0x140649a43: or rcx, rsi
    rcx = v5617;

    // 0x140649a46: mov rax, qword ptr [rbp - 0x10]
    rax = v2852;

    // 0x140649a4d: imul rcx, rax
    rcx = v5633;

    // 0x140649a5e: imul r8, r9
    r8 = v5653;

    // 0x140649a79: mov rsi, r14
    rsi = v4568;

    // 0x140649a80: or rsi, rax
    rsi = v5691;

    // 0x140649a8d: mov rdi, rsi
    rdi = v5713;

    // 0x140649a90: xor rdi, r8
    rdi = v5720;

    // 0x140649a97: mov rcx, rdi
    rcx = v5731;

    // 0x140649a9e: mov rax, rdi
    rax = v5731;

    // 0x140649aa5: shr rax, cl
    rax = v5746;

    // 0x140649ab2: mov rbx, rsi
    rbx = v5713;

    // 0x140649ab5: xor rbx, r11
    rbx = v5760;

    // 0x140649abc: mov rcx, rbx
    rcx = v5771;

    // 0x140649ac3: mov r9, rbx
    r9 = v5771;

    // 0x140649b12: mov r14, qword ptr [rbp - 0x30]
    r14 = v5261;

    // 0x140649b16: mov rdi, r14
    rdi = v5862;

    // 0x140649b19: xor rdi, rax
    rdi = v5860;

    // 0x140649b20: mov rcx, rdi
    rcx = v5873;

    // 0x140649b27: mov r12, rdi
    r12 = v5873;

    // 0x140649b42: mov r15, r14
    r15 = v5862;

    // 0x140649b45: xor r15, rax
    r15 = v5913;

    // 0x140649b4c: mov rcx, r15
    rcx = v5924;

    // 0x140649b53: mov rdi, r15
    rdi = v5924;

    // 0x140649b88: mov r13, rsi
    r13 = v5713;

    // 0x140649b8b: xor r13, rax
    r13 = v5997;

    // 0x140649b92: mov rcx, r13
    rcx = v6008;

    // 0x140649b99: mov rdi, r13
    rdi = v6008;

    // 0x140649bcb: mov rdi, r14
    rdi = v5862;

    // 0x140649bce: xor rdi, rax
    rdi = v6074;

    // 0x140649bd5: mov rcx, rdi
    rcx = v6085;

    // 0x140649bdc: mov r13, rdi
    r13 = v6085;

    // 0x140649c0c: xor r14, rdi
    r14 = v6151;

    // 0x140649c13: mov rcx, r14
    rcx = v6160;

    // 0x140649c1a: mov r13, r14
    r13 = v6160;

    // 0x140649c4c: xor rsi, rdi
    rsi = v6226;

    // 0x140649c53: mov rcx, rsi
    rcx = v6235;

    // 0x140649c5a: mov r14, rsi
    r14 = v6235;

    // 0x140649c82: or rax, r15
    rax = v6149;

    // 0x140649c88: or r8, qword ptr [rbp - 0x108]
    r8 = v6072;

    // 0x140649c8f: or rax, r13
    rax = v6308;

    // 0x140649c92: or rax, r8
    rax = v6322;

    // 0x140649c9f: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2852;

    // 0x140649ca6: imul rax, rcx
    rax = v6358;

    // 0x140649cb8: mov r14, qword ptr [rbp - 0x68]
    r14 = v3007;

    // 0x140649cbc: imul r10, r14
    r10 = v6378;

    // 0x140649cd1: mov r10, qword ptr [rbp - 0x88]
    r10 = v5274;

    // 0x140649cd8: or r10, r11
    r10 = v6418;

    // 0x140649ce5: mov rdx, r10
    rdx = v6422;

    // 0x140649ce8: xor rdx, rax
    rdx = v6429;

    // 0x140649cef: mov rcx, rdx
    rcx = v6440;

    // 0x140649cf6: mov r12, rdx
    r12 = v6440;

    // 0x140649d0d: mov rsi, r10
    rsi = v6422;

    // 0x140649d10: xor rsi, rdx
    rsi = v6476;

    // 0x140649d17: mov rcx, rsi
    rcx = v6487;

    // 0x140649d1e: mov rdi, rsi
    rdi = v6487;

    // 0x140649d3d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2902;

    // 0x140649d70: mov rdi, r10
    rdi = v6422;

    // 0x140649d73: xor rdi, rsi
    rdi = v6578;

    // 0x140649d7a: mov rcx, rdi
    rcx = v6589;

    // 0x140649d81: mov r9, rdi
    r9 = v6589;

    // 0x140649db2: mov r9, r10
    r9 = v6422;

    // 0x140649db5: xor r9, rdi
    r9 = v6655;

    // 0x140649dbc: mov rcx, r9
    rcx = v6666;

    // 0x140649dbf: mov r10, r9
    r10 = v6666;

    // 0x140649dea: or rdi, rsi
    rdi = v6730;

    // 0x140649df0: or r8, qword ptr [rbp - 0x80]
    r8 = v6739;

    // 0x140649dfa: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2852;

    // 0x140649e02: imul r8, rax
    r8 = v6769;

    // 0x140649e0d: imul rdx, r14
    rdx = v6783;

    // 0x140649e38: mov rsi, rcx
    rsi = v6834;

    // 0x140649e48: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3506;

    // 0x140649e4c: imul rsi, rcx
    rsi = v6846;

    // 0x140649e70: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v3050;

    // 0x140649e77: imul rcx, rsi
    rcx = v6894;

    // 0x140649ebc: imul rdx, rsi
    rdx = v6960;

    // 0x140649ec7: add r11, qword ptr [rbp - 0x100]
    r11 = v4568;

    // 0x140649ed8: mov rdx, r11
    rdx = v7005;

    // 0x140649edb: xor rdx, rsi
    rdx = v7013;

    // 0x140649ee2: mov rcx, rdx
    rcx = v7024;

    // 0x140649ee9: mov rbx, rdx
    rbx = v7024;

    // 0x140649f00: mov rdi, r11
    rdi = v7005;

    // 0x140649f03: xor rdi, rdx
    rdi = v7060;

    // 0x140649f0a: mov rcx, rdi
    rcx = v7071;

    // 0x140649f11: mov r10, rdi
    r10 = v7071;

    // 0x140649f22: mov r13, qword ptr [rbp - 0x90]
    r13 = v5691;

    // 0x140649f2d: add r13, qword ptr [rbp - 0x30]
    r13 = v5261;

    // 0x140649f3b: mov r15, r13
    r15 = v7120;

    // 0x140649f3e: xor r15, r14
    r15 = v7128;

    // 0x140649f45: mov rcx, r15
    rcx = v7139;

    // 0x140649f4c: mov rsi, r15
    rsi = v7139;

    // 0x140649f60: mov r12, r13
    r12 = v7120;

    // 0x140649f63: xor r12, rdi
    r12 = v7168;

    // 0x140649f6a: mov rcx, r12
    rcx = v7179;

    // 0x140649f71: mov r9, r12
    r9 = v7179;

    // 0x140649f89: mov r15, qword ptr [rbp - 0x28]
    r15 = v2902;

    // 0x140649fbd: mov rdi, r11
    rdi = v7005;

    // 0x140649fc0: xor rdi, rsi
    rdi = v7281;

    // 0x140649fc7: mov rcx, rdi
    rcx = v7292;

    // 0x140649fce: mov r14, rdi
    r14 = v7292;

    // 0x14064a008: mov rdi, r11
    rdi = v7005;

    // 0x14064a00b: xor rdi, rsi
    rdi = v7376;

    // 0x14064a012: mov rcx, rdi
    rcx = v7387;

    // 0x14064a019: mov r14, rdi
    r14 = v7387;

    // 0x14064a04d: xor r11, rdi
    r11 = v7463;

    // 0x14064a054: mov rcx, r11
    rcx = v7472;

    // 0x14064a05b: mov r14, r11
    r14 = v7472;

    // 0x14064a092: mov r11, r13
    r11 = v7120;

    // 0x14064a095: xor r11, rdi
    r11 = v7555;

    // 0x14064a09c: mov rcx, r11
    rcx = v7566;

    // 0x14064a0a3: mov rbx, r11
    rbx = v7566;

    // 0x14064a0e8: mov r8, r13
    r8 = v7120;

    // 0x14064a0eb: xor r8, rsi
    r8 = v7658;

    // 0x14064a0f2: mov rcx, r8
    rcx = v7669;

    // 0x14064a0f9: mov r10, r8
    r10 = v7669;

    // 0x14064a13a: xor r13, rax
    r13 = v7761;

    // 0x14064a141: mov rcx, r13
    rcx = v7770;

    // 0x14064a148: mov r8, r13
    r8 = v7770;

    // 0x14064a194: sub rax, rdx
    rax = v7873;

    // 0x14064a19c: add rax, rdx
    rax = v7858;

    // 0x14064a1a9: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3406;

    // 0x14064a1b7: mov rcx, r8
    rcx = v7906;

    // 0x14064a1be: mov rdx, r8
    rdx = v7906;

    // 0x14064a1eb: sub rbx, rax
    rbx = v7971;

    // 0x14064a1ee: imul rbx, r15
    rbx = v7973;

    // 0x14064a1f2: lea r10, [rax + rbx]
    r10 = v7981;

    // 0x14064a203: imul rsi, qword ptr [rbp - 0x60]
    rsi = v7989;

    // 0x14064a212: mov r12, qword ptr [rbp - 0xa8]
    r12 = v4329;

    // 0x14064a223: sub rdx, rax
    rdx = v7946;

    // 0x14064a244: lea rdx, [rsi + r8]
    rdx = v7997;

    // 0x14064a255: mov r11, qword ptr [rbp - 0x138]
    r11 = v2815;

    // 0x14064a25c: xor r11, r9
    r11 = v8088;

    // 0x14064a263: mov rcx, r11
    rcx = v8099;

    // 0x14064a26a: mov r14, r11
    r14 = v8099;

    // 0x14064a271: shr r14, cl
    r14 = v8114;

    // 0x14064a296: mov r9, r12
    r9 = v8003;

    // 0x14064a2a6: sub r14, rax
    r14 = v8149;

    // 0x14064a2af: sub r14, r8
    r14 = v8203;

    // 0x14064a2b2: mov r12, qword ptr [rbp - 0x110]
    r12 = v4242;

    // 0x14064a2b9: imul rcx, r12
    rcx = v8130;

    // 0x14064a2cd: add rax, r9
    rax = v8158;

    // 0x14064a2e6: mov r15, qword ptr [rbp - 0x70]
    r15 = v4177;

    // 0x14064a2ea: imul rsi, r15
    rsi = v8235;

    // 0x14064a2f5: mov rax, qword ptr [rbp - 0x10]
    rax = v7450;

    // 0x14064a304: or rdi, qword ptr [rbp - 0x88]
    rdi = v7642;

    // 0x14064a30b: mov rcx, qword ptr [rbp - 0x20]
    rcx = v7834;

    // 0x14064a30f: or rcx, rdi
    rcx = v8337;

    // 0x14064a316: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4342;

    // 0x14064a31a: mov r8, qword ptr [rbp - 0x150]
    r8 = v4433;

    // 0x14064a321: sub rdi, r8
    rdi = t1;

    // 0x14064a33c: add rsi, r14
    rsi = v8375;

    // 0x14064a33f: mov r9, qword ptr [rbp - 0x58]
    r9 = v5170;

    // 0x14064a34b: or r9, qword ptr [rbp - 0x30]
    r9 = v7542;

    // 0x14064a355: mov rax, r9
    rax = v8416;

    // 0x14064a358: imul rax, rdi
    rax = v8361;

    // 0x14064a36e: add r8, rax
    r8 = t2;

    // 0x14064a371: sub rcx, r8
    rcx = t3;

    // 0x14064a374: mov r11, qword ptr [rbp - 0x98]
    r11 = v7953;

    // 0x14064a37b: imul rcx, r11
    rcx = v8443;

    // 0x14064a37f: add rax, rcx
    rax = t4;

    // 0x14064a382: sub rdi, rax
    rdi = t5;

    // 0x14064a38f: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8473;

    // 0x14064a3ab: mov r13, qword ptr [rbp - 0x28]
    r13 = v2902;

    // 0x14064a3b2: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2813;

    // 0x14064a3b6: imul rax, rsi
    rax = v8500;

    // 0x14064a3ba: sub rsi, r8
    rsi = t6;

    // 0x14064a3bd: add rsi, rdx
    rsi = t7;

    // 0x14064a3c0: mov rdx, rdi
    rdx = v8465;

    // 0x14064a3c3: mov rbx, rdi
    rbx = v8465;

    // 0x14064a3c6: mov r10, qword ptr [rbp - 0x78]
    r10 = v4195;

    // 0x14064a3ca: imul rdx, r10
    rdx = v8522;

    // 0x14064a3ce: sub rsi, rcx
    rsi = t8;

    // 0x14064a3d1: sub rsi, rdx
    rsi = t9;

    // 0x14064a3de: add rdi, rsi
    rdi = t10;

    // 0x14064a3e1: add rcx, r8
    rcx = t11;

    // 0x14064a3e4: mov rsi, rbx
    rsi = v8524;

    // 0x14064a3ea: add rcx, rdx
    rcx = t12;

    // 0x14064a3ed: mov rbx, r12
    rbx = v8219;

    // 0x14064a3f0: imul rdi, r12
    rdi = v8550;

    // 0x14064a3f4: sub rsi, rdi
    rsi = t13;

    // 0x14064a3f7: add rcx, rdi
    rcx = t14;

    // 0x14064a3fa: imul rsi, r15
    rsi = v8590;

    // 0x14064a3fe: add rcx, rsi
    rcx = t15;

    // 0x14064a401: mov r12, qword ptr [rbp - 0xb0]
    r12 = v2673;

    // 0x14064a408: mov rdx, qword ptr [rbp - 0x50]
    rdx = v8291;

    // 0x14064a415: mov r8, qword ptr [rbp - 0x160]
    r8 = v4355;

    // 0x14064a41c: mov rsi, qword ptr [rbp - 0x158]
    rsi = v4407;

    // 0x14064a423: sub r8, rsi
    r8 = t16;

    // 0x14064a426: mov rcx, r9
    rcx = v8416;

    // 0x14064a429: imul rcx, r8
    rcx = v8648;

    // 0x14064a43f: add rsi, rcx
    rsi = t17;

    // 0x14064a442: sub rdx, rsi
    rdx = t18;

    // 0x14064a445: mov r15, rsi
    r15 = v8668;

    // 0x14064a448: imul rdx, r11
    rdx = v8676;

    // 0x14064a44c: add rcx, rdx
    rcx = t19;

    // 0x14064a44f: sub r8, rcx
    r8 = t20;

    // 0x14064a452: mov rcx, r8
    rcx = v8698;

    // 0x14064a455: imul rcx, r10
    rcx = v8706;

    // 0x14064a466: sub rsi, r15
    rsi = t21;

    // 0x14064a469: sub rsi, rdx
    rsi = t22;

    // 0x14064a46c: sub rsi, rcx
    rsi = t23;

    // 0x14064a479: add rdi, rsi
    rdi = t24;

    // 0x14064a47c: add rdx, r15
    rdx = t25;

    // 0x14064a47f: sub r8, rcx
    r8 = t26;

    // 0x14064a482: add rdx, rcx
    rdx = t27;

    // 0x14064a485: imul rdi, rbx
    rdi = v8747;

    // 0x14064a489: sub r8, rdi
    r8 = t28;

    // 0x14064a48c: add rdx, rdi
    rdx = t29;

    // 0x14064a48f: imul r8, qword ptr [rbp - 0x70]
    r8 = v8783;

    // 0x14064a494: add rdx, r8
    rdx = t30;

    // 0x14064a49c: mov rdx, qword ptr [rbp - 0x168]
    rdx = v4314;

    // 0x14064a4cf: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v4329;

    // 0x14064a4eb: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2830;

    // 0x14064a545: mov r15, qword ptr [rbp - 0x60]
    r15 = v4139;

    // 0x14064a574: sub r14, qword ptr [rbp - 0x48]
    r14 = v8371;

    // 0x14064a582: add rax, r14
    rax = v9103;

    // 0x14064a585: imul rax, r11
    rax = v9105;

    // 0x14064a59d: imul rax, r15
    rax = v9138;

    // 0x14064a5a5: or r15, rcx
    r15 = v9024;

    // 0x14064a5a8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4446;

    // 0x14064a5af: mov r8, qword ptr [rbp - 0xb8]
    r8 = v4459;

    // 0x14064a5b6: sub r8, rdx
    r8 = t31;

    // 0x14064a5b9: mov r13, r9
    r13 = v8416;

    // 0x14064a5bc: imul r9, r8
    r9 = v9172;

    // 0x14064a5d2: add rdx, r9
    rdx = t32;

    // 0x14064a5dc: sub rcx, rdx
    rcx = t33;

    // 0x14064a5df: imul rcx, r11
    rcx = v9211;

    // 0x14064a5e3: add r9, rcx
    r9 = t34;

    // 0x14064a5e6: sub r8, r9
    r8 = t35;

    // 0x14064a5f0: mov rax, qword ptr [rbp - 0x78]
    rax = v4195;

    // 0x14064a5f4: mov r9, rax
    r9 = v9250;

    // 0x14064a5f7: imul rax, r8
    rax = v9231;

    // 0x14064a5ff: sub r12, rdx
    r12 = t36;

    // 0x14064a602: sub r12, rcx
    r12 = t37;

    // 0x14064a605: sub r12, rax
    r12 = t38;

    // 0x14064a612: add r8, r12
    r8 = t39;

    // 0x14064a615: mov rax, qword ptr [rbp - 0x110]
    rax = v4242;

    // 0x14064a61f: imul r8, rax
    r8 = v9295;

    // 0x14064a634: mov rdx, qword ptr [rbp - 0x118]
    rdx = v3835;

    // 0x14064a643: sub r14, r12
    r14 = v9316;

    // 0x14064a653: imul r12, rax
    r12 = v9361;

    // 0x14064a65b: or rax, r11
    rax = v9303;

    // 0x14064a65e: or rax, r15
    rax = v9384;

    // 0x14064a661: or rax, rdx
    rax = v9391;

    // 0x14064a664: mov r12, qword ptr [rbp - 0x70]
    r12 = v4177;

    // 0x14064a66b: or rax, qword ptr [rbp - 0x108]
    rax = v9407;

    // 0x14064a676: or rax, qword ptr [rbp - 0x10]
    rax = v9421;

    // 0x14064a67e: mov rdx, qword ptr [rbp - 0x178]
    rdx = v4368;

    // 0x14064a685: mov r15, qword ptr [rbp - 0x170]
    r15 = v4394;

    // 0x14064a68c: sub r15, rdx
    r15 = t40;

    // 0x14064a68f: imul rax, r15
    rax = v9446;

    // 0x14064a693: add rax, rdx
    rax = t41;

    // 0x14064a696: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2673;

    // 0x14064a6a4: mov r15, qword ptr [rbp - 8]
    r15 = v6812;

    // 0x14064a6a8: or r15, qword ptr [rbp - 0x190]
    r15 = v4215;

    // 0x14064a6af: mov rax, qword ptr [rbp - 0x138]
    rax = v2815;

    // 0x14064a6b6: mov rdx, qword ptr [rbp - 0x180]
    rdx = v4420;

    // 0x14064a6bd: sub rdx, rax
    rdx = v9490;

    // 0x14064a6c0: or r15, r12
    r15 = v9405;

    // 0x14064a6c3: imul r15, rdx
    r15 = v9492;

    // 0x14064a6c7: add r15, rax
    r15 = v9507;

    // 0x14064a6ce: mov rdx, qword ptr [rbp - 0x100]
    rdx = v4568;

    // 0x14064a6d5: sub rax, rdx
    rax = v9488;

    // 0x14064a6e6: mov r12, qword ptr [rbp - 0x188]
    r12 = v4472;

    // 0x14064a6f1: sub r15, rdx
    r15 = v9548;

    // 0x14064a6f4: sub r15, r13
    r15 = v9552;

    // 0x14064a6f7: imul r15, r11
    r15 = v9560;

    // 0x14064a6fb: add rdx, r13
    rdx = v9540;

    // 0x14064a6fe: sub rax, r13
    rax = v9532;

    // 0x14064a701: add rdx, r15
    rdx = v9568;

    // 0x14064a707: mov r15, qword ptr [rbp - 0x70]
    r15 = v4177;

    // 0x14064a70e: imul rax, r9
    rax = v9596;

    // 0x14064a715: mov r13, qword ptr [rbp - 0xb0]
    r13 = v2673;

    // 0x14064a723: mov rax, qword ptr [rbp - 8]
    rax = v9511;

    // 0x14064a72e: add rcx, qword ptr [rbp - 0xc0]
    rcx = t42;

    // 0x14064a735: mov rax, qword ptr [rbp - 0xb8]
    rax = v9231;

    // 0x14064a73c: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9254;

    // 0x14064a740: sub rax, rdx
    rax = t43;

    // 0x14064a743: add rcx, rdx
    rcx = t44;

    // 0x14064a746: sub rax, r8
    rax = t45;

    // 0x14064a749: add rcx, r8
    rcx = t46;

    // 0x14064a74c: imul rax, r15
    rax = v9679;

    // 0x14064a750: mov r8, r15
    r8 = v9604;

    // 0x14064a753: add rcx, rax
    rcx = t47;

    // 0x14064a7ae: mov r15, qword ptr [rbp - 0x140]
    r15 = v8168;

    // 0x14064a7dd: mov rax, qword ptr [rbp - 0xa0]
    rax = v3406;

    // 0x14064a7e9: mov r9, qword ptr [rbp - 0x28]
    r9 = v9080;

    // 0x14064a7f3: mov rdi, r15
    rdi = v9813;

    // 0x14064a811: mov r12, r13
    r12 = v9625;

    // 0x14064a81b: mov rsi, qword ptr [rbp - 0x130]
    rsi = v4381;

    // 0x14064a822: mov rax, qword ptr [rbp - 0xa8]
    rax = v4329;

    // 0x14064a839: mov rax, qword ptr [rbp - 0x120]
    rax = v4485;

    // 0x14064a852: mov rax, qword ptr [rbp - 0x128]
    rax = v4498;

    // 0x14064a867: mov rax, qword ptr [rbp - 0x80]
    rax = v8013;

    // 0x14064a884: mov rdx, qword ptr [rbp - 0x60]
    rdx = v9369;

    // 0x14064a898: imul r14, r8
    r14 = v10140;

    // 0x14064a89c: add rax, rsi
    rax = v10022;

    // 0x14064a89f: add rax, qword ptr [rbp - 0x48]
    rax = v10152;

    // 0x14064a8ab: add rax, qword ptr [rbp - 0x38]
    rax = v10176;

    // 0x14064a8cd: pop rbp
    rbp = v2057;

    // 0x1409b3f7f: mov rbp, rsp
    rbp = v10239;

    // 0x1409b3fdc: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1409b400a: mov rcx, r8
    rcx = v10375;

    // 0x1409b4024: add rdi, rdx
    rdi = v10407;

    // 0x1409b404b: mov rsi, qword ptr [r12 + 8]
    rsi = v8610;

    // 0x1409b4062: imul rcx, rsi
    rcx = t48;

    // 0x1409b4070: mov rdi, rcx
    rdi = v10480;

    // 0x1409b4073: mov r9, rcx
    r9 = v10480;

    // 0x1409b4076: xor rdi, rdx
    rdi = t49;

    // 0x1409b4079: imul rdi, rdx
    rdi = t50;

    // 0x1409b407d: mov rcx, rdi
    rcx = v10497;

    // 0x1409b4080: shr rcx, 0x3c
    rcx = t51;

    // 0x1409b4084: mov rsi, rdi
    rsi = v10497;

    // 0x1409b4087: shr rsi, 0x20
    rsi = t52;

    // 0x1409b408b: shr rsi, cl
    rsi = t53;

    // 0x1409b408e: xor rsi, rdi
    rsi = t54;

    // 0x1409b4091: imul rsi, rdx
    rsi = t55;

    // 0x1409b409f: mov rdi, r9
    rdi = v10488;

    // 0x1409b40a2: mov r10, r9
    r10 = v10488;

    // 0x1409b40a5: xor rdi, rdx
    rdi = t56;

    // 0x1409b40a8: imul rdi, rdx
    rdi = t57;

    // 0x1409b40ac: mov rcx, rdi
    rcx = v10550;

    // 0x1409b40af: shr rcx, 0x3c
    rcx = t58;

    // 0x1409b40b3: mov rax, rdi
    rax = v10550;

    // 0x1409b40b6: shr rax, 0x20
    rax = t59;

    // 0x1409b40ba: shr rax, cl
    rax = t60;

    // 0x1409b40bd: xor rax, rdi
    rax = t61;

    // 0x1409b40c0: imul rax, rdx
    rax = t62;

    // 0x1409b40c4: xor rsi, rax
    rsi = t63;

    // 0x1409b40d1: xor rdx, rsi
    rdx = t64;

    // 0x1409b40e2: xor r9, rdi
    r9 = t65;

    // 0x1409b40e5: imul r9, rdi
    r9 = t66;

    // 0x1409b40e9: mov rcx, r9
    rcx = v10626;

    // 0x1409b40ec: shr rcx, 0x3c
    rcx = t67;

    // 0x1409b40f0: mov rsi, r9
    rsi = v10626;

    // 0x1409b40f3: shr rsi, 0x20
    rsi = t68;

    // 0x1409b40f7: shr rsi, cl
    rsi = t69;

    // 0x1409b40fa: xor rsi, r9
    rsi = t70;

    // 0x1409b40fd: imul rsi, rdi
    rsi = t71;

    // 0x1409b4101: xor rsi, rax
    rsi = t72;

    // 0x1409b4112: mov r9, r10
    r9 = v10541;

    // 0x1409b4115: xor r9, rdi
    r9 = t73;

    // 0x1409b4118: imul r9, rdi
    r9 = t74;

    // 0x1409b411c: mov rcx, r9
    rcx = v10695;

    // 0x1409b411f: shr rcx, 0x3c
    rcx = t75;

    // 0x1409b4123: mov r10, r9
    r10 = v10695;

    // 0x1409b4126: shr r10, 0x20
    r10 = t76;

    // 0x1409b412a: shr r10, cl
    r10 = t77;

    // 0x1409b4137: xor rcx, rsi
    rcx = t78;

    // 0x1409b413a: or rcx, rdx
    rcx = t79;

    // 0x1409b413d: xor r10, r9
    r10 = t80;

    // 0x1409b4140: imul r10, rdi
    r10 = t81;

    // 0x1409b4144: xor r10, rax
    r10 = t82;

    // 0x1409b4151: xor rdx, r10
    rdx = t83;

    // 0x1409b415f: or rdx, rcx
    rdx = t84;

    // 0x1409b4167: sete cl
    rcx = t85;

    // 0x1409b417a: or rdx, rcx
    rdx = v10818;

    // 0x1409b418e: imul rcx, rdx
    rcx = v10843;

    // 0x1409b419f: mov rsi, rdx
    rsi = v10851;

    // 0x1409b41af: mov rcx, r8
    rcx = v10375;

    // 0x1409b41d0: add rax, rdx
    rax = v10905;

    // 0x1409b41fe: add rax, rcx
    rax = v10963;

    // 0x1409b4215: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v8502;

    // 0x1409b4227: mov rcx, rax
    rcx = v11003;

    // 0x1409b424a: imul rcx, rdx
    rcx = v11023;

    // 0x1409b428d: imul r8, qword ptr [rbp - 0x10]
    r8 = v11134;

    // 0x1409b42ba: sub rax, rdx
    rax = v11185;

    // 0x1409b42cd: add r8, rdx
    r8 = v11211;

    // 0x1409b42d4: add r8, rcx
    r8 = v11219;

    // 0x1409b42e8: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v9617;

    // 0x1409b42fc: mov r13, rdx
    r13 = v11265;

    // 0x1409b4310: mov r8, r14
    r8 = v11303;

    // 0x1409b4322: add r8, rax
    r8 = v11316;

    // 0x1409b432c: mov r10, r15
    r10 = v11339;

    // 0x1409b4333: add r10, r8
    r10 = v11331;

    // 0x1409b4343: mov rcx, r10
    rcx = v11352;

    // 0x1409b437b: mov r11, rcx
    r11 = v11371;

    // 0x1409b43d0: mov r13, qword ptr [rbp - 0xd0]
    r13 = v11265;

    // 0x1409b449d: mov r15, qword ptr [rbp - 0xb8]
    r15 = v10261;

    // 0x1409b44f0: btr r9, 0x3f
    r9 = v11902;

    // 0x1409b4512: mov rax, qword ptr [rbp - 0xd8]
    rax = v10346;

    // 0x1409b4536: mov rbx, qword ptr [rbp - 0x10]
    rbx = v10333;

    // 0x1409b453a: imul rcx, rbx
    rcx = v12108;

    // 0x1409b4553: add r13, r9
    r13 = v12061;

    // 0x1409b4566: mov r14, r15
    r14 = v11916;

    // 0x1409b4576: mov rdi, rcx
    rdi = v12190;

    // 0x1409b458b: mov r12, qword ptr [rbp - 0xc8]
    r12 = v10013;

    // 0x1409b4592: mov r15, qword ptr [r12 + 0x158]
    r15 = v2059;

    // 0x1409b45a4: mov rsi, r15
    rsi = v12215;

    // 0x1409b45a7: xor rsi, rdx
    rsi = t86;

    // 0x1409b45aa: imul rsi, rdx
    rsi = t87;

    // 0x1409b45ae: mov rcx, rsi
    rcx = v12228;

    // 0x1409b45b1: shr rcx, 0x3c
    rcx = t88;

    // 0x1409b45b5: mov r10, rsi
    r10 = v12228;

    // 0x1409b45b8: shr r10, 0x20
    r10 = t89;

    // 0x1409b45bc: shr r10, cl
    r10 = t90;

    // 0x1409b45cc: mov r9, rdi
    r9 = v12267;

    // 0x1409b45cf: xor r10, rsi
    r10 = t91;

    // 0x1409b45d2: imul r10, rdx
    r10 = t92;

    // 0x1409b45e0: mov rdx, r15
    rdx = v12215;

    // 0x1409b45e3: xor rdx, rax
    rdx = t93;

    // 0x1409b45e6: imul rdx, rax
    rdx = t94;

    // 0x1409b45ea: mov rcx, rdx
    rcx = v12299;

    // 0x1409b45ed: shr rcx, 0x3c
    rcx = t95;

    // 0x1409b45f1: mov r11, rdx
    r11 = v12299;

    // 0x1409b45f4: shr r11, 0x20
    r11 = t96;

    // 0x1409b45f8: shr r11, cl
    r11 = t97;

    // 0x1409b4605: mov rdi, r15
    rdi = v12215;

    // 0x1409b4608: xor rdi, rsi
    rdi = t98;

    // 0x1409b460b: imul rdi, rsi
    rdi = t99;

    // 0x1409b460f: mov rcx, rdi
    rcx = v12339;

    // 0x1409b4612: shr rcx, 0x3c
    rcx = t100;

    // 0x1409b4616: mov r8, rdi
    r8 = v12339;

    // 0x1409b4619: shr r8, 0x20
    r8 = t101;

    // 0x1409b461d: shr r8, cl
    r8 = t102;

    // 0x1409b4620: xor r11, rdx
    r11 = t103;

    // 0x1409b4623: imul r11, rax
    r11 = t104;

    // 0x1409b4627: xor r8, rdi
    r8 = t105;

    // 0x1409b462a: imul r8, rsi
    r8 = t106;

    // 0x1409b462e: xor r8, r10
    r8 = t107;

    // 0x1409b463b: xor rdx, r8
    rdx = t108;

    // 0x1409b4648: mov rsi, r15
    rsi = v12215;

    // 0x1409b464b: xor rsi, rax
    rsi = t109;

    // 0x1409b464e: imul rsi, rax
    rsi = t110;

    // 0x1409b4652: mov rcx, rsi
    rcx = v12417;

    // 0x1409b4655: shr rcx, 0x3c
    rcx = t111;

    // 0x1409b4659: mov rdi, rsi
    rdi = v12417;

    // 0x1409b465c: shr rdi, 0x20
    rdi = t112;

    // 0x1409b4660: shr rdi, cl
    rdi = t113;

    // 0x1409b4663: xor rdi, rsi
    rdi = t114;

    // 0x1409b4666: imul rdi, rax
    rdi = t115;

    // 0x1409b466a: xor rdi, r10
    rdi = t116;

    // 0x1409b4677: xor rcx, rdi
    rcx = t117;

    // 0x1409b4689: xor r11, r10
    r11 = t118;

    // 0x1409b469d: add r9, r11
    r9 = t119;

    // 0x1409b46a2: or rcx, rdx
    rcx = t120;

    // 0x1409b46a5: sete al
    rax = t121;

    // 0x1409b46b2: mov rsi, r15
    rsi = v12215;

    // 0x1409b46b5: xor rsi, rdx
    rsi = t122;

    // 0x1409b46b8: imul rsi, rdx
    rsi = t123;

    // 0x1409b46bc: mov rcx, rsi
    rcx = v12543;

    // 0x1409b46bf: shr rcx, 0x3c
    rcx = t124;

    // 0x1409b46c3: mov rdi, rsi
    rdi = v12543;

    // 0x1409b46c6: shr rdi, 0x20
    rdi = t125;

    // 0x1409b46ca: shr rdi, cl
    rdi = t126;

    // 0x1409b46cd: xor rdi, rsi
    rdi = t127;

    // 0x1409b46d0: imul rdi, rdx
    rdi = t128;

    // 0x1409b46d4: xor rdi, r10
    rdi = t129;

    // 0x1409b46e4: mov rdx, qword ptr [r12]
    rdx = v8620;

    // 0x1409b46ec: mov rdx, qword ptr [r12 + 0x30]
    rdx = v8803;

    // 0x1409b46f8: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1409b4704: mov rdx, qword ptr [r12 + 0x88]
    rdx = v8822;

    // 0x1409b4710: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v9458;

    // 0x1409b471f: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x1409b472b: mov rdx, qword ptr [r12 + 0x100]
    rdx = v9638;

    // 0x1409b473a: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x1409b4746: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1409b474e: mov rdx, qword ptr [r12 + 0x170]
    rdx = v9701;

    // 0x1409b4767: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10415;

    // 0x1409b4780: mov rdx, qword ptr [rbp - 0x90]
    rdx = v10913;

    // 0x1409b4799: mov rdx, qword ptr [rbp - 0x88]
    rdx = v10971;

    // 0x1409b47b0: sete cl
    rcx = t130;

    // 0x1409b47b3: and ecx, eax
    rcx = t131;

    // 0x1409b47b5: mov r8, rcx
    r8 = v12775;

    // 0x1409b47c9: mov rsi, r11
    rsi = v12704;

    // 0x1409b47cc: xor rsi, rax
    rsi = t132;

    // 0x1409b47cf: imul rsi, rax
    rsi = t133;

    // 0x1409b47d3: mov rcx, rsi
    rcx = v12806;

    // 0x1409b47d6: shr rcx, 0x3c
    rcx = t134;

    // 0x1409b47da: mov rdx, rsi
    rdx = v12806;

    // 0x1409b47dd: shr rdx, 0x20
    rdx = t135;

    // 0x1409b47e1: shr rdx, cl
    rdx = t136;

    // 0x1409b47e4: xor rdx, rsi
    rdx = t137;

    // 0x1409b47f1: mov r10, r11
    r10 = v12704;

    // 0x1409b47f4: xor r10, rdi
    r10 = t138;

    // 0x1409b47f7: imul r10, rdi
    r10 = t139;

    // 0x1409b47fb: mov rcx, r10
    rcx = v12853;

    // 0x1409b47fe: shr rcx, 0x3c
    rcx = t140;

    // 0x1409b4802: mov rsi, r10
    rsi = v12853;

    // 0x1409b4805: shr rsi, 0x20
    rsi = t141;

    // 0x1409b4809: shr rsi, cl
    rsi = t142;

    // 0x1409b480c: imul rdx, rax
    rdx = t143;

    // 0x1409b4810: xor rsi, r10
    rsi = t144;

    // 0x1409b4813: imul rsi, rdi
    rsi = t145;

    // 0x1409b4817: xor rsi, rdx
    rsi = t146;

    // 0x1409b4824: mov rdi, r11
    rdi = v12704;

    // 0x1409b4827: xor rdi, rax
    rdi = t147;

    // 0x1409b482a: imul rdi, rax
    rdi = t148;

    // 0x1409b482e: mov rcx, rdi
    rcx = v12915;

    // 0x1409b4831: shr rcx, 0x3c
    rcx = t149;

    // 0x1409b4835: mov r10, rdi
    r10 = v12915;

    // 0x1409b4838: shr r10, 0x20
    r10 = t150;

    // 0x1409b483c: shr r10, cl
    r10 = t151;

    // 0x1409b4849: xor rcx, rsi
    rcx = t152;

    // 0x1409b4853: xor r10, rdi
    r10 = t153;

    // 0x1409b4856: imul r10, rax
    r10 = t154;

    // 0x1409b485a: xor r10, rdx
    r10 = t155;

    // 0x1409b4867: xor rdi, r10
    rdi = t156;

    // 0x1409b4871: imul r9, r8
    r9 = t157;

    // 0x1409b4878: mov r12, r14
    r12 = v12186;

    // 0x1409b488b: sub rax, r9
    rax = t158;

    // 0x1409b488e: imul rax, rsi
    rax = v13030;

    // 0x1409b4892: or rcx, rdi
    rcx = t159;

    // 0x1409b4895: sete sil
    rsi = t160;

    // 0x1409b48a3: mov rdi, r11
    rdi = v12704;

    // 0x1409b48ad: xor rdi, r8
    rdi = t161;

    // 0x1409b48b0: imul rdi, r8
    rdi = t162;

    // 0x1409b48b4: mov rcx, rdi
    rcx = v13073;

    // 0x1409b48b7: shr rcx, 0x3c
    rcx = t163;

    // 0x1409b48bb: mov r10, rdi
    r10 = v13073;

    // 0x1409b48be: shr r10, 0x20
    r10 = t164;

    // 0x1409b48c2: shr r10, cl
    r10 = t165;

    // 0x1409b48cf: mov r14, qword ptr [rbp - 0x38]
    r14 = v11076;

    // 0x1409b48d7: xor r10, rdi
    r10 = t166;

    // 0x1409b48da: imul r10, r8
    r10 = t167;

    // 0x1409b48de: and bl, sil
    rbx = t168;

    // 0x1409b48e1: xor r10, rdx
    r10 = t169;

    // 0x1409b48f1: xor rsi, r10
    rsi = t170;

    // 0x1409b48fb: sete r14b
    r14 = t171;

    // 0x1409b48ff: movzx ecx, bl
    rcx = t172;

    // 0x1409b4902: and r14d, ecx
    r14 = t173;

    // 0x1409b490f: xor r11, rsi
    r11 = t174;

    // 0x1409b4912: imul r11, rsi
    r11 = t175;

    // 0x1409b4916: mov rcx, r11
    rcx = v13192;

    // 0x1409b4919: shr rcx, 0x3c
    rcx = t176;

    // 0x1409b491d: mov r10, r11
    r10 = v13192;

    // 0x1409b4920: shr r10, 0x20
    r10 = t177;

    // 0x1409b4924: shr r10, cl
    r10 = t178;

    // 0x1409b4927: xor r10, r11
    r10 = t179;

    // 0x1409b492a: imul r10, rsi
    r10 = t180;

    // 0x1409b492e: xor r10, rdx
    r10 = t181;

    // 0x1409b4931: add rax, r9
    rax = t182;

    // 0x1409b4934: sub r10, rax
    r10 = t183;

    // 0x1409b4941: add rdx, r10
    rdx = t184;

    // 0x1409b4944: imul rdx, r14
    rdx = t185;

    // 0x1409b4952: mov r8, r15
    r8 = v12215;

    // 0x1409b4955: xor r8, rsi
    r8 = t186;

    // 0x1409b4958: imul r8, rsi
    r8 = t187;

    // 0x1409b495c: mov rcx, r8
    rcx = v13280;

    // 0x1409b495f: shr rcx, 0x3c
    rcx = t188;

    // 0x1409b4963: mov rdi, r8
    rdi = v13280;

    // 0x1409b4966: shr rdi, 0x20
    rdi = t189;

    // 0x1409b496a: shr rdi, cl
    rdi = t190;

    // 0x1409b496d: add rdx, rax
    rdx = t191;

    // 0x1409b4970: xor rdi, r8
    rdi = t192;

    // 0x1409b4973: imul rdi, rsi
    rdi = t193;

    // 0x1409b4981: mov rsi, r15
    rsi = v12215;

    // 0x1409b4984: xor rsi, rax
    rsi = t194;

    // 0x1409b4987: imul rsi, rax
    rsi = t195;

    // 0x1409b498b: mov rcx, rsi
    rcx = v13339;

    // 0x1409b498e: shr rcx, 0x3c
    rcx = t196;

    // 0x1409b4992: mov r8, rsi
    r8 = v13339;

    // 0x1409b4995: shr r8, 0x20
    r8 = t197;

    // 0x1409b4999: shr r8, cl
    r8 = t198;

    // 0x1409b499c: xor r8, rsi
    r8 = t199;

    // 0x1409b499f: imul r8, rax
    r8 = t200;

    // 0x1409b49a6: mov rbx, qword ptr [rbp - 0x68]
    rbx = v10303;

    // 0x1409b49b6: sub rsi, rdx
    rsi = t201;

    // 0x1409b49c4: xor r8, rdi
    r8 = t202;

    // 0x1409b49d3: xor rcx, r8
    rcx = t203;

    // 0x1409b49dd: sete al
    rax = t204;

    // 0x1409b49e0: mov r11d, eax
    r11 = t205;

    // 0x1409b49f3: mov r8, r15
    r8 = v12215;

    // 0x1409b49f6: xor r8, rax
    r8 = t206;

    // 0x1409b49f9: imul r8, rax
    r8 = t207;

    // 0x1409b49fd: mov rcx, r8
    rcx = v13474;

    // 0x1409b4a00: shr rcx, 0x3c
    rcx = t208;

    // 0x1409b4a04: mov r10, r8
    r10 = v13474;

    // 0x1409b4a07: shr r10, 0x20
    r10 = t209;

    // 0x1409b4a0b: shr r10, cl
    r10 = t210;

    // 0x1409b4a18: mov r9, qword ptr [rbp - 0x80]
    r9 = v11231;

    // 0x1409b4a20: xor r10, r8
    r10 = t211;

    // 0x1409b4a23: imul r10, rax
    r10 = t212;

    // 0x1409b4a27: mov eax, r11d
    rax = t205;

    // 0x1409b4a2c: xor r10, rdi
    r10 = t213;

    // 0x1409b4a3b: xor r8, r10
    r8 = t214;

    // 0x1409b4a45: sete cl
    rcx = t215;

    // 0x1409b4a48: mov ebx, ecx
    rbx = t216;

    // 0x1409b4a5a: mov r9, r15
    r9 = v12215;

    // 0x1409b4a5d: xor r9, r8
    r9 = t217;

    // 0x1409b4a60: imul r9, r8
    r9 = t218;

    // 0x1409b4a64: mov rcx, r9
    rcx = v13595;

    // 0x1409b4a67: shr rcx, 0x3c
    rcx = t219;

    // 0x1409b4a6b: mov r10, r9
    r10 = v13595;

    // 0x1409b4a6e: shr r10, 0x20
    r10 = t220;

    // 0x1409b4a72: shr r10, cl
    r10 = t221;

    // 0x1409b4a75: xor r10, r9
    r10 = t222;

    // 0x1409b4a78: imul r10, r8
    r10 = t223;

    // 0x1409b4a7c: xor r10, rdi
    r10 = t224;

    // 0x1409b4a89: xor rcx, r10
    rcx = t225;

    // 0x1409b4a99: sete r8b
    r8 = t226;

    // 0x1409b4aa1: mov ecx, ebx
    rcx = t216;

    // 0x1409b4aa3: and ecx, r8d
    rcx = t227;

    // 0x1409b4aa6: mov rbx, rcx
    rbx = v13676;

    // 0x1409b4ab3: mov r9, r15
    r9 = v12215;

    // 0x1409b4ab6: xor r9, r8
    r9 = t228;

    // 0x1409b4ab9: imul r9, r8
    r9 = t229;

    // 0x1409b4abd: mov rcx, r9
    rcx = v13696;

    // 0x1409b4ac0: shr rcx, 0x3c
    rcx = t230;

    // 0x1409b4ac4: mov r10, r9
    r10 = v13696;

    // 0x1409b4ac7: shr r10, 0x20
    r10 = t231;

    // 0x1409b4acb: shr r10, cl
    r10 = t232;

    // 0x1409b4ad0: xor r10, r9
    r10 = t233;

    // 0x1409b4ad3: imul r10, r8
    r10 = t234;

    // 0x1409b4ad7: xor r10, rdi
    r10 = t235;

    // 0x1409b4ae1: mov rax, r10
    rax = v13743;

    // 0x1409b4ae4: sub rax, rdx
    rax = t236;

    // 0x1409b4ae7: sub rax, rsi
    rax = v13763;

    // 0x1409b4af4: mov r10, qword ptr [rbp - 0x28]
    r10 = v10488;

    // 0x1409b4af8: mov r9, r10
    r9 = v13781;

    // 0x1409b4afb: xor r9, r8
    r9 = t237;

    // 0x1409b4afe: imul r9, r8
    r9 = t238;

    // 0x1409b4b02: mov rcx, r9
    rcx = v13792;

    // 0x1409b4b05: shr rcx, 0x3c
    rcx = t239;

    // 0x1409b4b09: mov rdi, r9
    rdi = v13792;

    // 0x1409b4b0c: shr rdi, 0x20
    rdi = t240;

    // 0x1409b4b10: shr rdi, cl
    rdi = t241;

    // 0x1409b4b1d: add rcx, rax
    rcx = t242;

    // 0x1409b4b20: xor rdi, r9
    rdi = t243;

    // 0x1409b4b23: imul rdi, r8
    rdi = t244;

    // 0x1409b4b27: xor rdi, qword ptr [rbp - 0x30]
    rdi = t245;

    // 0x1409b4b33: add rax, rdx
    rax = v13309;

    // 0x1409b4b36: sub rdi, rdx
    rdi = t246;

    // 0x1409b4b39: sub rdi, rsi
    rdi = v13863;

    // 0x1409b4b3c: sub rdi, rcx
    rdi = v13871;

    // 0x1409b4b52: sub rdx, rax
    rdx = t247;

    // 0x1409b4b5c: mov r8, rcx
    r8 = v13906;

    // 0x1409b4b63: sub rdi, rdx
    rdi = v13879;

    // 0x1409b4b70: add rsi, rdi
    rsi = t248;

    // 0x1409b4b73: add rax, qword ptr [rbp - 0x20]
    rax = t249;

    // 0x1409b4b77: add rax, rdx
    rax = v13943;

    // 0x1409b4b84: add rcx, rax
    rcx = t250;

    // 0x1409b4b87: mov rdi, rcx
    rdi = v13961;

    // 0x1409b4b8a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v10791;

    // 0x1409b4b95: mov r9, r12
    r9 = v13008;

    // 0x1409b4b9e: mov rax, qword ptr [rbp - 0x48]
    rax = v12740;

    // 0x1409b4ba5: add rdi, rsi
    rdi = v13969;

    // 0x1409b4baf: or r14, qword ptr [rbp - 0x78]
    r14 = t251;

    // 0x1409b4bba: sub rax, r15
    rax = t252;

    // 0x1409b4bbd: imul rax, r14
    rax = t253;

    // 0x1409b4bc1: mov r12, r14
    r12 = v14024;

    // 0x1409b4bd2: imul r13, qword ptr [rbp - 0x58]
    r13 = t254;

    // 0x1409b4bdb: add rax, r15
    rax = t255;

    // 0x1409b4bde: sub r13, rax
    r13 = t256;

    // 0x1409b4be1: mov r11, qword ptr [rbp - 0x38]
    r11 = v13400;

    // 0x1409b4be9: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10463;

    // 0x1409b4bed: sub rsi, rax
    rsi = t257;

    // 0x1409b4bf0: sub rsi, r13
    rsi = v14108;

    // 0x1409b4bf3: mov rcx, r10
    rcx = v13781;

    // 0x1409b4bf6: sub rcx, rax
    rcx = t258;

    // 0x1409b4bf9: sub rcx, r13
    rcx = v14126;

    // 0x1409b4bfc: add r13, rax
    r13 = v14084;

    // 0x1409b4bff: mov rax, rsi
    rax = v14116;

    // 0x1409b4c06: sub rcx, rax
    rcx = v14134;

    // 0x1409b4c09: add r13, rax
    r13 = v14142;

    // 0x1409b4c0c: mov rax, rdx
    rax = v13971;

    // 0x1409b4c0f: or rax, r8
    rax = v13912;

    // 0x1409b4c16: mov r10, rax
    r10 = v14174;

    // 0x1409b4c19: add r13, rcx
    r13 = v14164;

    // 0x1409b4c26: mov r14, qword ptr [rbp - 0x18]
    r14 = v12639;

    // 0x1409b4c2a: mov rax, r14
    rax = v14197;

    // 0x1409b4c2d: and rax, rcx
    rax = t259;

    // 0x1409b4c30: add rax, rax
    rax = t260;

    // 0x1409b4c33: add rcx, r14
    rcx = t261;

    // 0x1409b4c36: mov rdx, rcx
    rdx = v14216;

    // 0x1409b4c39: sub rcx, rax
    rcx = t262;

    // 0x1409b4c46: mov rsi, r14
    rsi = v14197;

    // 0x1409b4c49: and rsi, r15
    rsi = t263;

    // 0x1409b4c4c: and rdx, r15
    rdx = t264;

    // 0x1409b4c4f: mov rax, r14
    rax = v14197;

    // 0x1409b4c52: shr rax, 0x24
    rax = t265;

    // 0x1409b4c56: mov rdi, r14
    rdi = v14197;

    // 0x1409b4c59: shr rdi, 0x23
    rdi = t266;

    // 0x1409b4c5d: and edi, 0x1bd69a
    rdi = t267;

    // 0x1409b4c63: and rcx, r15
    rcx = t268;

    // 0x1409b4c6c: seta r8b
    r8 = t269;

    // 0x1409b4c70: or r8d, edi
    r8 = t270;

    // 0x1409b4c76: adc eax, 0
    rax = t271;

    // 0x1409b4c79: sub eax, r8d
    rax = t272;

    // 0x1409b4c7c: add eax, 0xdeb4d
    rax = t273;

    // 0x1409b4c81: shl rax, 0x24
    rax = t274;

    // 0x1409b4c85: or rax, rcx
    rax = t275;

    // 0x1409b4c88: mov rcx, rax
    rcx = v14352;

    // 0x1409b4c8b: mov rdi, qword ptr [rbp - 0x128]
    rdi = v12613;

    // 0x1409b4c92: sub rcx, rdi
    rcx = t276;

    // 0x1409b4c95: imul rcx, r12
    rcx = t277;

    // 0x1409b4ca3: mov r12, r9
    r12 = v13979;

    // 0x1409b4ca9: sub rsi, rdi
    rsi = t278;

    // 0x1409b4cac: sub rsi, rcx
    rsi = t279;

    // 0x1409b4cb9: add r9, rsi
    r9 = t280;

    // 0x1409b4cc0: add r9, rcx
    r9 = v14371;

    // 0x1409b4cc3: add rdi, r9
    rdi = t281;

    // 0x1409b4cc6: mov rcx, r10
    rcx = v14185;

    // 0x1409b4cc9: mov r15, r10
    r15 = v14185;

    // 0x1409b4cda: or rcx, rbx
    rcx = v13725;

    // 0x1409b4ce1: neg r9
    r9 = t282;

    // 0x1409b4ce8: add r9, rdi
    r9 = v14424;

    // 0x1409b4ceb: mov rcx, rbx
    rcx = v13725;

    // 0x1409b4cee: or rcx, r11
    rcx = v14100;

    // 0x1409b4cf5: mov rbx, r11
    rbx = v14100;

    // 0x1409b4cf8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v12626;

    // 0x1409b4d11: add rdi, rdx
    rdi = v14518;

    // 0x1409b4d1e: imul r8, rdx
    r8 = t283;

    // 0x1409b4d30: add r8, r10
    r8 = v14540;

    // 0x1409b4d38: add rdi, r8
    rdi = v14530;

    // 0x1409b4d3b: sub r10, r8
    r10 = v14546;

    // 0x1409b4d43: add r10, rdi
    r10 = v14562;

    // 0x1409b4d46: mov rsi, qword ptr [rbp - 0x100]
    rsi = v13151;

    // 0x1409b4d4d: or rsi, qword ptr [rbp - 0x108]
    rsi = t284;

    // 0x1409b4d54: sub r14, rax
    r14 = t285;

    // 0x1409b4d5a: mov dl, byte ptr [rbp - 0x98]
    rdx = t286;

    // 0x1409b4d62: or rsi, qword ptr [rbp - 0x110]
    rsi = t287;

    // 0x1409b4d70: mov rdi, qword ptr [rbp - 0x148]
    rdi = v12473;

    // 0x1409b4d77: movzx r11d, byte ptr [rdi + rsi]
    r11 = t288;

    // 0x1409b4d7c: setne r8b
    r8 = t289;

    // 0x1409b4d80: or r8b, dl
    r8 = t289;

    // 0x1409b4d83: and r8b, cl
    r8 = t290;

    // 0x1409b4d86: movzx ecx, r8b
    rcx = t291;

    // 0x1409b4d8a: or rcx, rbx
    rcx = v14650;

    // 0x1409b4d8d: mov rdi, qword ptr [rbp - 0x40]
    rdi = v14458;

    // 0x1409b4d91: or rcx, rdi
    rcx = v14652;

    // 0x1409b4d9b: imul r14, rcx
    r14 = t292;

    // 0x1409b4d9f: add r14, rax
    r14 = t293;

    // 0x1409b4da6: mov rax, qword ptr [rbp - 0x60]
    rax = v10999;

    // 0x1409b4dbc: add rcx, rax
    rcx = v14702;

    // 0x1409b4dc3: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12740;

    // 0x1409b4dc7: mov rax, rsi
    rax = v14733;

    // 0x1409b4def: mov rcx, qword ptr [rbp - 0x150]
    rcx = v12652;

    // 0x1409b4df6: sub rsi, rcx
    rsi = t294;

    // 0x1409b4df9: add rsi, rax
    rsi = v14789;

    // 0x1409b4dfc: mov rdx, qword ptr [rbp - 0x30]
    rdx = v14024;

    // 0x1409b4e00: imul rsi, rdx
    rsi = t295;

    // 0x1409b4e04: mov r8, rsi
    r8 = v14807;

    // 0x1409b4e15: imul rsi, qword ptr [rbp - 0xc0]
    rsi = t296;

    // 0x1409b4e1d: mov rax, rcx
    rax = v14787;

    // 0x1409b4e20: sub rsi, rcx
    rsi = t297;

    // 0x1409b4e23: sub rsi, r8
    rsi = t298;

    // 0x1409b4e2a: add rsi, r8
    rsi = v14811;

    // 0x1409b4e2d: add rax, rsi
    rax = t299;

    // 0x1409b4e30: neg rsi
    rsi = t300;

    // 0x1409b4e37: add rsi, rax
    rsi = v14851;

    // 0x1409b4e47: mov rcx, qword ptr [rbp - 0x160]
    rcx = v12061;

    // 0x1409b4e5e: imul r14, rdx
    r14 = t301;

    // 0x1409b4e62: add r14, rcx
    r14 = t302;

    // 0x1409b4e6f: mov rax, qword ptr [rbp - 0xd0]
    rax = v11265;

    // 0x1409b4e88: sub r12, r14
    r12 = t303;

    // 0x1409b4e8b: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14498;

    // 0x1409b4e9d: imul rax, r11
    rax = t304;

    // 0x1409b4ea1: sub rax, r14
    rax = t305;

    // 0x1409b4ea4: sub rdx, r14
    rdx = t303;

    // 0x1409b4ea7: add r14, r12
    r14 = v14912;

    // 0x1409b4eaa: sub rax, r12
    rax = v14954;

    // 0x1409b4ead: sub rdx, r12
    rdx = v14962;

    // 0x1409b4eb0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13906;

    // 0x1409b4eb8: add r14, rax
    r14 = v14970;

    // 0x1409b4ebb: sub rdx, rax
    rdx = v14986;

    // 0x1409b4ebe: mov r8, qword ptr [rbp - 0x70]
    r8 = v10791;

    // 0x1409b4ec6: add rdx, r14
    rdx = v15000;

    // 0x1409b4ec9: mov rbx, qword ptr [rbp - 0x50]
    rbx = v12665;

    // 0x1409b4eed: add rcx, rbx
    rcx = v15030;

    // 0x1409b4efa: imul rax, rbx
    rax = t306;

    // 0x1409b4efe: add rax, r12
    rax = v15058;

    // 0x1409b4f05: add rcx, rax
    rcx = v15048;

    // 0x1409b4f08: sub r12, rax
    r12 = v15038;

    // 0x1409b4f0f: add r12, rcx
    r12 = v15074;

    // 0x1409b4f12: mov rbx, qword ptr [rbp - 0x158]
    rbx = v12678;

    // 0x1409b4f19: mov rax, rbx
    rax = v15102;

    // 0x1409b4f26: and rax, rcx
    rax = t307;

    // 0x1409b4f29: add r11, rbx
    r11 = t308;

    // 0x1409b4f2c: and r11, rcx
    r11 = t309;

    // 0x1409b4f2f: mov rcx, rbx
    rcx = v15102;

    // 0x1409b4f32: shr rcx, 0x24
    rcx = t310;

    // 0x1409b4f39: adc ecx, 0
    rcx = t311;

    // 0x1409b4f3c: shl rcx, 0x24
    rcx = t312;

    // 0x1409b4f40: or rcx, r11
    rcx = t313;

    // 0x1409b4f4d: imul rax, rcx
    rax = t314;

    // 0x1409b4f5b: imul rdi, rcx
    rdi = t315;

    // 0x1409b4f5f: add rdi, rbx
    rdi = t316;

    // 0x1409b4f62: imul rdi, qword ptr [rbp - 0x188]
    rdi = v15182;

    // 0x1409b4f6a: add rdi, rax
    rdi = t317;

    // 0x1409b4f6d: mov rax, qword ptr [rbp - 0x120]
    rax = v13554;

    // 0x1409b4f74: or rax, qword ptr [rbp - 0x130]
    rax = t318;

    // 0x1409b4f7b: mov bl, byte ptr [rbp - 1]
    rbx = t319;

    // 0x1409b4f7e: mov cl, byte ptr [rbp - 2]
    rcx = t320;

    // 0x1409b4f81: or cl, bl
    rcx = t321;

    // 0x1409b4f83: or rax, qword ptr [rbp - 0x118]
    rax = t322;

    // 0x1409b4f8a: mov rax, qword ptr [rbp - 0xc8]
    rax = v10013;

    // 0x1409b4f91: mov r8, qword ptr [rbp - 0xe8]
    r8 = v14005;

    // 0x1409b4fa3: mov r9, qword ptr [rbp - 0x180]
    r9 = v11250;

    // 0x1409b4fb2: mov r8, qword ptr [rbp - 0x18]
    r8 = v14683;

    // 0x1409b4fbd: mov r8, qword ptr [rbp - 0x60]
    r8 = v14714;

    // 0x1409b4fe4: mov r12, rax
    r12 = v15229;

    // 0x1409b4fe7: setne al
    rax = t323;

    // 0x1409b4fea: or al, bl
    rax = t324;

    // 0x1409b4fec: and al, cl
    rax = t325;

    // 0x1409b4fee: movzx eax, al
    rax = t326;

    // 0x1409b4ff1: or rax, qword ptr [rbp - 0xe0]
    rax = v15380;

    // 0x1409b5002: imul rcx, qword ptr [rbp - 0x58]
    rcx = t327;

    // 0x1409b5007: imul rcx, rax
    rcx = t328;

    // 0x1409b500b: add rcx, qword ptr [rbp - 0x78]
    rcx = t329;

    // 0x1409b5017: mov rax, qword ptr [rbp - 0xc0]
    rax = v12704;

    // 0x1409b501e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14498;

    // 0x1409b502a: mov rdx, rcx
    rdx = v15422;

    // 0x1409b502d: add r15, rax
    r15 = v15418;

    // 0x1409b5030: mov rcx, rax
    rcx = v15418;

    // 0x1409b503d: imul rax, rcx
    rax = t330;

    // 0x1409b504f: add rax, rcx
    rax = v15444;

    // 0x1409b5052: mov r13, qword ptr [rbp - 0x10]
    r13 = v13906;

    // 0x1409b505a: add r15, rax
    r15 = v15432;

    // 0x1409b505d: sub rcx, rax
    rcx = v15450;

    // 0x1409b5060: mov r11, qword ptr [rbp - 0x70]
    r11 = v10791;

    // 0x1409b5068: add rcx, r15
    rcx = v15468;

    // 0x1409b5073: mov rax, qword ptr [rbp - 0xf0]
    rax = v12215;

    // 0x1409b507a: mov rcx, qword ptr [rbp - 0x168]
    rcx = v12723;

    // 0x1409b5081: sub rax, rcx
    rax = v15509;

    // 0x1409b5084: imul rax, qword ptr [rbp - 0x98]
    rax = t331;

    // 0x1409b508c: add rax, rcx
    rax = v15521;

    // 0x1409b509a: imul r14, qword ptr [rbp - 0x50]
    r14 = t332;

    // 0x1409b509f: mov rax, qword ptr [rbp - 0x170]
    rax = v12706;

    // 0x1409b50a6: mov rcx, qword ptr [rbp - 0x88]
    rcx = v12757;

    // 0x1409b50ad: sub rcx, rax
    rcx = t333;

    // 0x1409b50b0: mov r10, qword ptr [rbp - 0x30]
    r10 = v14024;

    // 0x1409b50b4: imul rcx, r10
    rcx = t334;

    // 0x1409b50b8: sub r14, rax
    r14 = t335;

    // 0x1409b50bb: sub r14, rcx
    r14 = t336;

    // 0x1409b50be: mov r9, qword ptr [rbp - 0x38]
    r9 = v13400;

    // 0x1409b50c6: add r14, rcx
    r14 = v15569;

    // 0x1409b50c9: add rax, r14
    rax = t337;

    // 0x1409b50cc: neg r14
    r14 = t338;

    // 0x1409b50d4: add r14, rax
    r14 = v15603;

    // 0x1409b50e9: mov r8, qword ptr [rbp - 0x20]
    r8 = v12600;

    // 0x1409b50f0: add rax, qword ptr [rbp - 0x178]
    rax = t339;

    // 0x1409b50f7: mov ecx, dword ptr [rbp - 0xac]
    rcx = t340;

    // 0x1409b5100: mov ebx, dword ptr [rbp - 0x80]
    rbx = t341;

    // 0x1409b5103: and ebx, dword ptr [rbp - 0xb0]
    rbx = t342;

    // 0x1409b5118: add rcx, qword ptr [rbp - 0x140]
    rcx = t343;

    // 0x1409b511f: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10476;

    // 0x1409b512c: mov edx, ecx
    rdx = t344;

    // 0x1409b512e: sub edx, eax
    rdx = t345;

    // 0x1409b5133: add edx, eax
    rdx = t346;

    // 0x1409b513e: sub edi, edx
    rdi = t347;

    // 0x1409b5143: add edi, edx
    rdi = t346;

    // 0x1409b514d: shr rax, 0x20
    rax = t348;

    // 0x1409b5151: shr rcx, 0x20
    rcx = t349;

    // 0x1409b5155: sub ecx, eax
    rcx = t350;

    // 0x1409b515a: add ecx, eax
    rcx = t351;

    // 0x1409b5161: sub eax, ecx
    rax = t352;

    // 0x1409b5166: add eax, ecx
    rax = t351;

    // 0x1409b51a1: mov rax, qword ptr [rbp - 0x90]
    rax = v12775;

    // 0x1409b51a8: imul rdx, rax
    rdx = t353;

    // 0x1409b51b6: add rcx, rdx
    rcx = t354;

    // 0x1409b51b9: imul rcx, r10
    rcx = t355;

    // 0x1409b51bd: sub rdx, rcx
    rdx = t356;

    // 0x1409b51ca: add rsi, rdx
    rsi = t357;

    // 0x1409b51db: imul rax, rdi
    rax = t358;

    // 0x1409b51df: sub rdx, rsi
    rdx = v15896;

    // 0x1409b51e2: add rdi, rdx
    rdi = t359;

    // 0x1409b51ed: sub rdx, rdi
    rdx = v15924;

    // 0x1409b51fa: add r8, rdx
    r8 = t360;

    // 0x1409b5201: sub rdx, r8
    rdx = v15944;

    // 0x1409b520e: add r9, rdx
    r9 = t361;

    // 0x1409b5215: add rax, qword ptr [rbp - 0xd8]
    rax = t362;

    // 0x1409b521c: add rax, rcx
    rax = t363;

    // 0x1409b521f: add rax, rsi
    rax = v15996;

    // 0x1409b5222: add rax, rdi
    rax = v16004;

    // 0x1409b5225: add rax, r8
    rax = v16012;

    // 0x1409b5232: add rcx, r9
    rcx = v16028;

    // 0x1409b5235: add rax, qword ptr [r12]
    rax = t364;

    // 0x1409b5239: add rcx, rax
    rcx = t365;

    // 0x1409b5243: pop rbp
    rbp = v10234;

    // 0x1403fdaec: mov rsp, r12
    rsp = v15360;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v14187;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v14488;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v15266;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v14582;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v15290;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v14871;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15022;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v15094;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v15194;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v15399;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v15490;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v15525;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v15623;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v16086;

    // 0x14014ff7b: mov rax, rcx
    rax = v16080;

    // 0x14014ff88: mov r10, rsi
    r10 = v16214;

    // 0x14014ff8b: imul r10, r8
    r10 = t366;

    // 0x14014ff8f: mov rbx, r10
    rbx = v16222;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t367;

    // 0x14014ff96: mov rcx, r10
    rcx = v16222;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t368;

    // 0x14014ff9d: shr rbx, cl
    rbx = t369;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v16136;

    // 0x14014ffa3: xor rbx, r10
    rbx = t370;

    // 0x14014ffa6: imul rbx, r8
    rbx = t371;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t372;

    // 0x14014ffad: shl rax, 0x30
    rax = t373;

    // 0x14014ffb1: or rax, r9
    rax = t374;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t375;

    // 0x14014ffc9: neg rcx
    rcx = t376;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t377;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t378;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t379;

    // 0x14014fff8: imul rdx, rbx
    rdx = t380;

    // 0x140150003: sub r9, rdx
    r9 = t381;

    // 0x140150006: mov rdx, rax
    rdx = v16278;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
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
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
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
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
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
    *(uint8_t*)0x7fff001feecf = t403;
    *(uint8_t*)0x7fff001feece = t404;
    *(uint8_t*)0x7fff001feecd = t405;
    *(uint8_t*)0x7fff001feecc = t406;
    *(uint8_t*)0x7fff001feecb = t407;
    *(uint8_t*)0x7fff001feeca = t408;
    *(uint8_t*)0x7fff001feec9 = t409;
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
    *(uint8_t*)0x7fff001fee27 = t410;
    *(uint8_t*)0x7fff001fee26 = t411;
    *(uint8_t*)0x7fff001fee25 = t412;
    *(uint8_t*)0x7fff001fee24 = t413;
    *(uint8_t*)0x7fff001fee23 = t414;
    *(uint8_t*)0x7fff001fee22 = t415;
    *(uint8_t*)0x7fff001fee21 = t416;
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
    *(uint8_t*)0x7fff001fef2f = t417;
    *(uint8_t*)0x7fff001fef2e = t418;
    *(uint8_t*)0x7fff001fef2d = t419;
    *(uint8_t*)0x7fff001fef2c = t420;
    *(uint8_t*)0x7fff001fef2b = t421;
    *(uint8_t*)0x7fff001fef2a = t422;
    *(uint8_t*)0x7fff001fef29 = t423;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t424;
    *(uint8_t*)0x7fff001fef3e = t425;
    *(uint8_t*)0x7fff001fef3d = t426;
    *(uint8_t*)0x7fff001fef3c = t427;
    *(uint8_t*)0x7fff001fef3b = t428;
    *(uint8_t*)0x7fff001fef3a = t429;
    *(uint8_t*)0x7fff001fef39 = t430;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t431;
    *(uint8_t*)0x7fff001fef46 = t432;
    *(uint8_t*)0x7fff001fef45 = t433;
    *(uint8_t*)0x7fff001fef44 = t434;
    *(uint8_t*)0x7fff001fef43 = t435;
    *(uint8_t*)0x7fff001fef42 = t436;
    *(uint8_t*)0x7fff001fef41 = t437;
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
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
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
    *(uint8_t*)0x7fff001fef97 = t445;
    *(uint8_t*)0x7fff001fef96 = t446;
    *(uint8_t*)0x7fff001fef95 = t447;
    *(uint8_t*)0x7fff001fef94 = t448;
    *(uint8_t*)0x7fff001fef93 = t449;
    *(uint8_t*)0x7fff001fef92 = t450;
    *(uint8_t*)0x7fff001fef91 = t451;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t452;
    *(uint8_t*)0x7fff001fef9e = t453;
    *(uint8_t*)0x7fff001fef9d = t454;
    *(uint8_t*)0x7fff001fef9c = t455;
    *(uint8_t*)0x7fff001fef9b = t456;
    *(uint8_t*)0x7fff001fef9a = t457;
    *(uint8_t*)0x7fff001fef99 = t458;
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
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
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

    // 0x140457728: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140ef9742: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140ef974d: movups xmmword ptr [r12 + 0x198], xmm0
    *(uint128_t*)0x7fff001fefd8 = 0x5b0646ba88d5b0c73f8e0ceea0f8815d;

    // 0x140ef9763: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2752;

    // 0x1406490ea: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140649123: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v2830;

    // 0x140649131: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2852;

    // 0x140649159: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x4f6133e40166a239;

    // 0x140649160: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2912;

    // 0x140649170: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x4f6133e40166a23a;

    // 0x140649173: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2902;

    // 0x140649182: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2813;

    // 0x140649189: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2968;

    // 0x1406491b0: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x4e3ec3f07523e28;

    // 0x140649224: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14064922c: mov dword ptr [rbp - 0xec], ecx
    *(uint32_t*)0x7fff001fed44 = 0x1;

    // 0x14064923f: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v2815;

    // 0x14064926b: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v3163;

    // 0x14064927b: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140649284: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1406492cd: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1406492d5: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x1;

    // 0x140649341: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v3506;

    // 0x14064934c: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v3007;

    // 0x140649362: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x4475c6d5b5285c10;

    // 0x14064936b: mov dword ptr [rbp - 0xe4], edi
    *(uint32_t*)0x7fff001fed4c = 0x0;

    // 0x140649381: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v3406;

    // 0x1406493ac: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3502;

    // 0x1406493c2: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x3e6b50da49eb303d;

    // 0x1406493cb: mov dword ptr [rbp - 0xe0], esi
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x14064940a: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x699665ba382a23d0;

    // 0x140649415: mov dword ptr [rbp - 0xdc], ecx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x14064944b: mov qword ptr [rbp - 0x118], rdx
    *(uint64_t*)0x7fff001fed18 = v3835;

    // 0x140649485: mov qword ptr [rbp - 0xf8], r13
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x1406494a5: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xa286f672fe49c524;

    // 0x1406494af: mov dword ptr [rbp - 0xd8], r9d
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x1406494f2: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x47d22859e6ef8ef5;

    // 0x1406494fc: mov dword ptr [rbp - 0xd4], r8d
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x14064953f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfafd0454cd8041bf;

    // 0x14064954e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v4139;

    // 0x14064955a: mov dword ptr [rbp - 0xd0], eax
    *(uint32_t*)0x7fff001fed60 = 0x0;

    // 0x140649568: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v4177;

    // 0x14064956f: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v4195;

    // 0x140649579: mov qword ptr [rbp - 0x190], rax
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4215;

    // 0x14064958a: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v4242;

    // 0x14064959a: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v4269;

    // 0x1406495b9: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1406495c9: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t466;
    *(uint8_t*)0x7fff001fecce = t467;
    *(uint8_t*)0x7fff001feccd = t468;
    *(uint8_t*)0x7fff001feccc = t469;
    *(uint8_t*)0x7fff001feccb = t470;
    *(uint8_t*)0x7fff001fecca = t471;
    *(uint8_t*)0x7fff001fecc9 = t472;
    *(uint64_t*)0x7fff001fecc8 = v4314;

    // 0x1406495d4: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4329;

    // 0x1406495e0: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t473;
    *(uint8_t*)0x7fff001fedee = t474;
    *(uint8_t*)0x7fff001feded = t475;
    *(uint8_t*)0x7fff001fedec = t476;
    *(uint8_t*)0x7fff001fedeb = t477;
    *(uint8_t*)0x7fff001fedea = t478;
    *(uint8_t*)0x7fff001fede9 = t479;
    *(uint64_t*)0x7fff001fede8 = v4342;

    // 0x1406495e9: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t480;
    *(uint8_t*)0x7fff001fecd6 = t481;
    *(uint8_t*)0x7fff001fecd5 = t482;
    *(uint8_t*)0x7fff001fecd4 = t483;
    *(uint8_t*)0x7fff001fecd3 = t484;
    *(uint8_t*)0x7fff001fecd2 = t485;
    *(uint8_t*)0x7fff001fecd1 = t486;
    *(uint64_t*)0x7fff001fecd0 = v4355;

    // 0x1406495f5: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t487;
    *(uint8_t*)0x7fff001fecbe = t488;
    *(uint8_t*)0x7fff001fecbd = t489;
    *(uint8_t*)0x7fff001fecbc = t490;
    *(uint8_t*)0x7fff001fecbb = t491;
    *(uint8_t*)0x7fff001fecba = t492;
    *(uint8_t*)0x7fff001fecb9 = t493;
    *(uint64_t*)0x7fff001fecb8 = v4368;

    // 0x140649604: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v4381;

    // 0x140649613: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t494;
    *(uint8_t*)0x7fff001fecc6 = t495;
    *(uint8_t*)0x7fff001fecc5 = t496;
    *(uint8_t*)0x7fff001fecc4 = t497;
    *(uint8_t*)0x7fff001fecc3 = t498;
    *(uint8_t*)0x7fff001fecc2 = t499;
    *(uint8_t*)0x7fff001fecc1 = t500;
    *(uint64_t*)0x7fff001fecc0 = v4394;

    // 0x140649622: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = t501;
    *(uint8_t*)0x7fff001fecde = t502;
    *(uint8_t*)0x7fff001fecdd = t503;
    *(uint8_t*)0x7fff001fecdc = t504;
    *(uint8_t*)0x7fff001fecdb = t505;
    *(uint8_t*)0x7fff001fecda = t506;
    *(uint8_t*)0x7fff001fecd9 = t507;
    *(uint64_t*)0x7fff001fecd8 = v4407;

    // 0x140649631: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t508;
    *(uint8_t*)0x7fff001fecb6 = t509;
    *(uint8_t*)0x7fff001fecb5 = t510;
    *(uint8_t*)0x7fff001fecb4 = t511;
    *(uint8_t*)0x7fff001fecb3 = t512;
    *(uint8_t*)0x7fff001fecb2 = t513;
    *(uint8_t*)0x7fff001fecb1 = t514;
    *(uint64_t*)0x7fff001fecb0 = v4420;

    // 0x140649640: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t515;
    *(uint8_t*)0x7fff001fece6 = t516;
    *(uint8_t*)0x7fff001fece5 = t517;
    *(uint8_t*)0x7fff001fece4 = t518;
    *(uint8_t*)0x7fff001fece3 = t519;
    *(uint8_t*)0x7fff001fece2 = t520;
    *(uint8_t*)0x7fff001fece1 = t521;
    *(uint64_t*)0x7fff001fece0 = v4433;

    // 0x14064964f: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t522;
    *(uint8_t*)0x7fff001fed76 = t523;
    *(uint8_t*)0x7fff001fed75 = t524;
    *(uint8_t*)0x7fff001fed74 = t525;
    *(uint8_t*)0x7fff001fed73 = t526;
    *(uint8_t*)0x7fff001fed72 = t527;
    *(uint8_t*)0x7fff001fed71 = t528;
    *(uint64_t*)0x7fff001fed70 = v4446;

    // 0x14064965e: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t529;
    *(uint8_t*)0x7fff001fed7e = t530;
    *(uint8_t*)0x7fff001fed7d = t531;
    *(uint8_t*)0x7fff001fed7c = t532;
    *(uint8_t*)0x7fff001fed7b = t533;
    *(uint8_t*)0x7fff001fed7a = t534;
    *(uint8_t*)0x7fff001fed79 = t535;
    *(uint64_t*)0x7fff001fed78 = v4459;

    // 0x14064966d: mov qword ptr [rbp - 0x188], rax
    *(uint64_t*)0x7fff001feca8 = v4472;

    // 0x14064967c: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v4485;

    // 0x14064968b: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4498;

    // 0x14064972a: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x2fb3b109043b499c;

    // 0x14064976b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xcdc9bc99d022b71f;

    // 0x1406497ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4b4e0b7a29ff1b6;

    // 0x14064981c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xa0c1ce28ec0e6227;

    // 0x140649825: mov dword ptr [rbp - 0xc8], ebx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x140649867: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x395955712a4c445c;

    // 0x140649871: mov dword ptr [rbp - 0xcc], r10d
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1406498ba: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xa0a8e6e49c8c3555;

    // 0x1406498c1: mov dword ptr [rbp - 0xc4], r10d
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1406498d1: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v5152;

    // 0x1406498e2: mov qword ptr [rbp - 0x58], r9
    *(uint64_t*)0x7fff001fedd8 = v5170;

    // 0x14064991b: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5261;

    // 0x140649923: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v5274;

    // 0x14064992d: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v4568;

    // 0x1406499b5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x16dfa2089d084356;

    // 0x1406499fb: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xdb4291c2b12b527c;

    // 0x140649a3a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x5635c64af2e0922a;

    // 0x140649a72: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5691;

    // 0x140649b02: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x6cf900b66ce6e775;

    // 0x140649b77: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8955d0b50cfec89d;

    // 0x140649bba: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x62d7604df851ac62;

    // 0x140649bfc: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xda6963c0357f51e0;

    // 0x140649c3b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x38f74948649a7a17;

    // 0x140649c7b: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1afa07fd544b6502;

    // 0x140649c98: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6336;

    // 0x140649d60: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x9b2b0e19337e58e7;

    // 0x140649da1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfe150af3bae38c7a;

    // 0x140649de3: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x8361bd886bbae286;

    // 0x140649e1d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x4e3ec3f07523e27;

    // 0x140649e24: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v6812;

    // 0x140649ff7: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v7363;

    // 0x14064a03f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v7450;

    // 0x14064a084: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v7542;

    // 0x14064a0b7: mov qword ptr [rcx + r8], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x40;
    *(uint8_t*)0x7fff001fec9a = 0x25;
    *(uint8_t*)0x7fff001fec99 = 0xc0;
    *(uint64_t*)0x7fff001fec98 = v6990;

    // 0x14064a120: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7732;

    // 0x14064a168: cmp r8, rax
    *(bytes<0>*)<sym> = 0x1e0ad513a25d21c4;

    // 0x14064a16e: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7834;

    // 0x14064a183: mov qword ptr [rbp - 0x148], r13
    *(uint64_t*)0x7fff001fece8 = v7851;

    // 0x14064a1da: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v7953;

    // 0x14064a21f: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8013;

    // 0x14064a29f: mov qword ptr [rbp - 0x140], r10
    *(uint64_t*)0x7fff001fecf0 = v8168;

    // 0x14064a2f1: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v8291;

    // 0x14064a300: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8312;

    // 0x14064a312: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8339;

    // 0x14064a347: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v8387;

    // 0x14064a40c: mov qword ptr [r12], rdx
    *(uint64_t*)0x7fff001fee40 = v8620;

    // 0x14064a410: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
    *(uint64_t*)0x7fff001fee48 = v8610;

    // 0x14064a497: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t543;
    *(uint8_t*)0x7fff001fee76 = t544;
    *(uint8_t*)0x7fff001fee75 = t545;
    *(uint8_t*)0x7fff001fee74 = t546;
    *(uint8_t*)0x7fff001fee73 = t547;
    *(uint8_t*)0x7fff001fee72 = t548;
    *(uint8_t*)0x7fff001fee71 = t549;
    *(uint64_t*)0x7fff001fee70 = v8803;

    // 0x14064a4a3: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t550;
    *(uint8_t*)0x7fff001feece = t551;
    *(uint8_t*)0x7fff001feecd = t552;
    *(uint8_t*)0x7fff001feecc = t553;
    *(uint8_t*)0x7fff001feecb = t554;
    *(uint8_t*)0x7fff001feeca = t555;
    *(uint8_t*)0x7fff001feec9 = t556;
    *(uint64_t*)0x7fff001feec8 = v8822;

    // 0x14064a4ab: mov qword ptr [r12 + 0xa8], rax
    *(uint64_t*)0x7fff001feee8 = v8502;

    // 0x14064a4f9: mov dword ptr [rbp - 0x58], esi
    *(uint32_t*)0x7fff001fedd8 = 0xbc705d73;

    // 0x14064a570: mov qword ptr [rbp - 0x28], r13
    *(uint64_t*)0x7fff001fee08 = v9080;

    // 0x14064a589: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v9113;

    // 0x14064a5a1: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9146;

    // 0x14064a5d5: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t557;
    *(uint8_t*)0x7fff001fed76 = t558;
    *(uint8_t*)0x7fff001fed75 = t559;
    *(uint8_t*)0x7fff001fed74 = t560;
    *(uint8_t*)0x7fff001fed73 = t561;
    *(uint8_t*)0x7fff001fed72 = t562;
    *(uint8_t*)0x7fff001fed71 = t563;
    *(uint64_t*)0x7fff001fed70 = v9192;

    // 0x14064a5e9: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t564;
    *(uint8_t*)0x7fff001fed7e = t565;
    *(uint8_t*)0x7fff001fed7d = t566;
    *(uint8_t*)0x7fff001fed7c = t567;
    *(uint8_t*)0x7fff001fed7b = t568;
    *(uint8_t*)0x7fff001fed7a = t569;
    *(uint8_t*)0x7fff001fed79 = t570;
    *(uint64_t*)0x7fff001fed78 = v9231;

    // 0x14064a5fb: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t571;
    *(uint8_t*)0x7fff001fedbe = t572;
    *(uint8_t*)0x7fff001fedbd = t573;
    *(uint8_t*)0x7fff001fedbc = t574;
    *(uint8_t*)0x7fff001fedbb = t575;
    *(uint8_t*)0x7fff001fedba = t576;
    *(uint8_t*)0x7fff001fedb9 = t577;
    *(uint64_t*)0x7fff001fedb8 = v9254;

    // 0x14064a63f: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v9336;

    // 0x14064a657: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v9369;

    // 0x14064a69d: mov qword ptr [rdx + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t578;
    *(uint8_t*)0x7fff001fef2e = t579;
    *(uint8_t*)0x7fff001fef2d = t580;
    *(uint8_t*)0x7fff001fef2c = t581;
    *(uint8_t*)0x7fff001fef2b = t582;
    *(uint8_t*)0x7fff001fef2a = t583;
    *(uint8_t*)0x7fff001fef29 = t584;
    *(uint64_t*)0x7fff001fef28 = v9458;

    // 0x14064a6ca: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t585;
    *(uint8_t*)0x7fff001fee2e = t586;
    *(uint8_t*)0x7fff001fee2d = t587;
    *(uint8_t*)0x7fff001fee2c = t588;
    *(uint8_t*)0x7fff001fee2b = t589;
    *(uint8_t*)0x7fff001fee2a = t590;
    *(uint8_t*)0x7fff001fee29 = t591;
    *(uint64_t*)0x7fff001fee28 = v9511;

    // 0x14064a71c: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v9617;

    // 0x14064a727: mov qword ptr [r13 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t592;
    *(uint8_t*)0x7fff001fef46 = t593;
    *(uint8_t*)0x7fff001fef45 = t594;
    *(uint8_t*)0x7fff001fef44 = t595;
    *(uint8_t*)0x7fff001fef43 = t596;
    *(uint8_t*)0x7fff001fef42 = t597;
    *(uint8_t*)0x7fff001fef41 = t598;
    *(uint64_t*)0x7fff001fef40 = v9638;

    // 0x14064a756: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t599;
    *(uint8_t*)0x7fff001fefb6 = t600;
    *(uint8_t*)0x7fff001fefb5 = t601;
    *(uint8_t*)0x7fff001fefb4 = t602;
    *(uint8_t*)0x7fff001fefb3 = t603;
    *(uint8_t*)0x7fff001fefb2 = t604;
    *(uint8_t*)0x7fff001fefb1 = t605;
    *(uint64_t*)0x7fff001fefb0 = v9701;

    // 0x14064a847: mov dword ptr [r13 + 0x1a0], eax
    *(uint32_t*)0x7fff001fefe0 = 0x404954ba;

    // 0x14064a860: mov dword ptr [r13 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x1;

    // 0x14064a86b: mov qword ptr [r13 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10109;

    // 0x1409b3f7e: push rbp
    *(uint8_t*)0x7fff001fee37 = t606;
    *(uint8_t*)0x7fff001fee36 = t607;
    *(uint8_t*)0x7fff001fee35 = t608;
    *(uint8_t*)0x7fff001fee34 = t609;
    *(uint8_t*)0x7fff001fee33 = t610;
    *(uint8_t*)0x7fff001fee32 = t611;
    *(uint8_t*)0x7fff001fee31 = t612;
    *(uint64_t*)0x7fff001fee30 = v10234;

    // 0x1409b3fa8: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd0759908566392cf;

    // 0x1409b3fab: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1409b3fbb: cmp r15, rax
    *(bytes<0>*)<sym> = 0xd0759908566392d0;

    // 0x1409b3fc1: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10303;

    // 0x1409b3fd1: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa32ea4484513944;

    // 0x1409b3fd8: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10333;

    // 0x1409b3fee: cmp r15, rax
    *(bytes<0>*)<sym> = 0xa32ea4484513943;

    // 0x1409b4027: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v10415;

    // 0x1409b4035: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xad4d107845d85181;

    // 0x1409b4048: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xad4d107845d85182;

    // 0x1409b4050: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t613;
    *(uint8_t*)0x7fff001fedf6 = t614;
    *(uint8_t*)0x7fff001fedf5 = t615;
    *(uint8_t*)0x7fff001fedf4 = t616;
    *(uint8_t*)0x7fff001fedf3 = t617;
    *(uint8_t*)0x7fff001fedf2 = t618;
    *(uint8_t*)0x7fff001fedf1 = t619;
    *(uint64_t*)0x7fff001fedf0 = v10463;

    // 0x1409b40de: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t620;
    *(uint8_t*)0x7fff001fee0e = t621;
    *(uint8_t*)0x7fff001fee0d = t622;
    *(uint8_t*)0x7fff001fee0c = t623;
    *(uint8_t*)0x7fff001fee0b = t624;
    *(uint8_t*)0x7fff001fee0a = t625;
    *(uint8_t*)0x7fff001fee09 = t626;
    *(uint64_t*)0x7fff001fee08 = v10488;

    // 0x1409b4104: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t627;
    *(uint8_t*)0x7fff001fee06 = t628;
    *(uint8_t*)0x7fff001fee05 = t629;
    *(uint8_t*)0x7fff001fee04 = t630;
    *(uint8_t*)0x7fff001fee03 = t631;
    *(uint8_t*)0x7fff001fee02 = t632;
    *(uint8_t*)0x7fff001fee01 = t633;
    *(uint64_t*)0x7fff001fee00 = v10586;

    // 0x1409b415b: mov byte ptr [rbp - 2], sil
    *(uint8_t*)0x7fff001fee2e = 0xfa;

    // 0x1409b416d: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10791;

    // 0x1409b417d: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v10825;

    // 0x1409b41c6: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x3d;
    *(uint64_t*)0x7fff001fed58 = v10346;

    // 0x1409b41d3: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v10913;

    // 0x1409b4201: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v10971;

    // 0x1409b423d: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10476;

    // 0x1409b4251: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v10999;

    // 0x1409b4258: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v11076;

    // 0x1409b4276: mov qword ptr [rbp - 0xb8], r15
    *(uint8_t*)0x7fff001fed7f = 0x73;
    *(uint8_t*)0x7fff001fed7e = 0xad;
    *(uint8_t*)0x7fff001fed7d = 0xf7;
    *(uint8_t*)0x7fff001fed7c = 0x24;
    *(uint8_t*)0x7fff001fed7b = 0xcf;
    *(uint8_t*)0x7fff001fed7a = 0x4a;
    *(uint8_t*)0x7fff001fed79 = 0x63;
    *(uint64_t*)0x7fff001fed78 = v10261;

    // 0x1409b42d7: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0x23;
    *(uint8_t*)0x7fff001fedb6 = 0xcd;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xad;
    *(uint64_t*)0x7fff001fedb0 = v11231;

    // 0x1409b42e1: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x60;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x4;
    *(uint64_t*)0x7fff001fecb0 = v11250;

    // 0x1409b42f0: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v11265;

    // 0x1409b431e: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v11316;

    // 0x1409b435b: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v10013;

    // 0x1409b438f: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b4395: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1409b439a: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b43a2: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1409b43c6: mov dword ptr [rbp - 0x50], esi
    *(uint32_t*)0x7fff001fede0 = 0x13d63e;

    // 0x1409b43f7: cmp qword ptr [rbp - 0x58], r8
    *(bytes<0>*)<sym> = v11316;

    // 0x1409b4419: cmp rcx, r8
    *(bytes<0>*)<sym> = v11371;

    // 0x1409b4426: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b442e: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b4457: cmp dword ptr [rbp - 0x50], edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44a7: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44b5: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44d3: test ebx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b44de: cmp r12d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1409b451c: mov qword ptr [rbp - 0x160], r9
    *(uint8_t*)0x7fff001fecd7 = 0xb4;
    *(uint8_t*)0x7fff001fecd6 = 0x73;
    *(uint8_t*)0x7fff001fecd5 = 0xee;
    *(uint8_t*)0x7fff001fecd4 = 0x7a;
    *(uint8_t*)0x7fff001fecd3 = 0xc7;
    *(uint8_t*)0x7fff001fecd2 = 0xc8;
    *(uint8_t*)0x7fff001fecd1 = 0xba;
    *(uint64_t*)0x7fff001fecd0 = v12061;

    // 0x1409b4682: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v12473;

    // 0x1409b468c: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t634;
    *(uint8_t*)0x7fff001fecbe = t635;
    *(uint8_t*)0x7fff001fecbd = t636;
    *(uint8_t*)0x7fff001fecbc = t637;
    *(uint8_t*)0x7fff001fecbb = t638;
    *(uint8_t*)0x7fff001fecba = t639;
    *(uint8_t*)0x7fff001fecb9 = t640;
    *(uint64_t*)0x7fff001fecb8 = v12488;

    // 0x1409b46e1: cmp rdi, rcx
    *(bytes<0>*)<sym> = t641;

    // 0x1409b46e8: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x7d;
    *(uint8_t*)0x7fff001fee16 = 0xd6;
    *(uint8_t*)0x7fff001fee15 = 0x5d;
    *(uint8_t*)0x7fff001fee14 = 0x7b;
    *(uint8_t*)0x7fff001fee13 = 0xf4;
    *(uint8_t*)0x7fff001fee12 = 0x58;
    *(uint8_t*)0x7fff001fee11 = 0xdc;
    *(uint64_t*)0x7fff001fee10 = v12600;

    // 0x1409b46f1: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t642;
    *(uint8_t*)0x7fff001fed0e = t643;
    *(uint8_t*)0x7fff001fed0d = t644;
    *(uint8_t*)0x7fff001fed0c = t645;
    *(uint8_t*)0x7fff001fed0b = t646;
    *(uint8_t*)0x7fff001fed0a = t647;
    *(uint8_t*)0x7fff001fed09 = t648;
    *(uint64_t*)0x7fff001fed08 = v12613;

    // 0x1409b46fd: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t649;
    *(uint8_t*)0x7fff001fecfe = t650;
    *(uint8_t*)0x7fff001fecfd = t651;
    *(uint8_t*)0x7fff001fecfc = t652;
    *(uint8_t*)0x7fff001fecfb = t653;
    *(uint8_t*)0x7fff001fecfa = t654;
    *(uint8_t*)0x7fff001fecf9 = t655;
    *(uint64_t*)0x7fff001fecf8 = v12626;

    // 0x1409b470c: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t656;
    *(uint8_t*)0x7fff001fee1e = t657;
    *(uint8_t*)0x7fff001fee1d = t658;
    *(uint8_t*)0x7fff001fee1c = t659;
    *(uint8_t*)0x7fff001fee1b = t660;
    *(uint8_t*)0x7fff001fee1a = t661;
    *(uint8_t*)0x7fff001fee19 = t662;
    *(uint64_t*)0x7fff001fee18 = v12639;

    // 0x1409b4718: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t663;
    *(uint8_t*)0x7fff001fece6 = t664;
    *(uint8_t*)0x7fff001fece5 = t665;
    *(uint8_t*)0x7fff001fece4 = t666;
    *(uint8_t*)0x7fff001fece3 = t667;
    *(uint8_t*)0x7fff001fece2 = t668;
    *(uint8_t*)0x7fff001fece1 = t669;
    *(uint64_t*)0x7fff001fece0 = v12652;

    // 0x1409b4727: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t670;
    *(uint8_t*)0x7fff001fede6 = t671;
    *(uint8_t*)0x7fff001fede5 = t672;
    *(uint8_t*)0x7fff001fede4 = t673;
    *(uint8_t*)0x7fff001fede3 = t674;
    *(uint8_t*)0x7fff001fede2 = t675;
    *(uint8_t*)0x7fff001fede1 = t676;
    *(uint64_t*)0x7fff001fede0 = v12665;

    // 0x1409b4733: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t677;
    *(uint8_t*)0x7fff001fecde = t678;
    *(uint8_t*)0x7fff001fecdd = t679;
    *(uint8_t*)0x7fff001fecdc = t680;
    *(uint8_t*)0x7fff001fecdb = t681;
    *(uint8_t*)0x7fff001fecda = t682;
    *(uint8_t*)0x7fff001fecd9 = t683;
    *(uint64_t*)0x7fff001fecd8 = v12678;

    // 0x1409b4742: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t684;
    *(uint8_t*)0x7fff001fedde = t685;
    *(uint8_t*)0x7fff001feddd = t686;
    *(uint8_t*)0x7fff001feddc = t687;
    *(uint8_t*)0x7fff001feddb = t688;
    *(uint8_t*)0x7fff001fedda = t689;
    *(uint8_t*)0x7fff001fedd9 = t690;
    *(uint64_t*)0x7fff001fedd8 = v12691;

    // 0x1409b4756: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t691;
    *(uint8_t*)0x7fff001fecc6 = t692;
    *(uint8_t*)0x7fff001fecc5 = t693;
    *(uint8_t*)0x7fff001fecc4 = t694;
    *(uint8_t*)0x7fff001fecc3 = t695;
    *(uint8_t*)0x7fff001fecc2 = t696;
    *(uint8_t*)0x7fff001fecc1 = t697;
    *(uint64_t*)0x7fff001fecc0 = v12706;

    // 0x1409b476f: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v12723;

    // 0x1409b478b: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12740;

    // 0x1409b47a4: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12757;

    // 0x1409b47b3: and ecx, eax
    *(bytes<0>*)<sym> = t698;

    // 0x1409b47b8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t699;
    *(uint8_t*)0x7fff001feda6 = t700;
    *(uint8_t*)0x7fff001feda5 = t701;
    *(uint8_t*)0x7fff001feda4 = t702;
    *(uint8_t*)0x7fff001feda3 = t703;
    *(uint8_t*)0x7fff001feda2 = t704;
    *(uint8_t*)0x7fff001feda1 = t705;
    *(uint64_t*)0x7fff001feda0 = v12775;

    // 0x1409b484c: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t706;
    *(uint8_t*)0x7fff001fed2e = t707;
    *(uint8_t*)0x7fff001fed2d = t708;
    *(uint8_t*)0x7fff001fed2c = t709;
    *(uint8_t*)0x7fff001fed2b = t710;
    *(uint8_t*)0x7fff001fed2a = t711;
    *(uint8_t*)0x7fff001fed29 = t712;
    *(uint64_t*)0x7fff001fed28 = v12946;

    // 0x1409b486a: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t713;
    *(uint8_t*)0x7fff001fed26 = t714;
    *(uint8_t*)0x7fff001fed25 = t715;
    *(uint8_t*)0x7fff001fed24 = t716;
    *(uint8_t*)0x7fff001fed23 = t717;
    *(uint8_t*)0x7fff001fed22 = t718;
    *(uint8_t*)0x7fff001fed21 = t719;
    *(uint64_t*)0x7fff001fed20 = v12984;

    // 0x1409b487d: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v13010;

    // 0x1409b48a6: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t720;
    *(uint8_t*)0x7fff001fed76 = t721;
    *(uint8_t*)0x7fff001fed75 = t722;
    *(uint8_t*)0x7fff001fed74 = t723;
    *(uint8_t*)0x7fff001fed73 = t724;
    *(uint8_t*)0x7fff001fed72 = t725;
    *(uint8_t*)0x7fff001fed71 = t726;
    *(uint64_t*)0x7fff001fed70 = v12704;

    // 0x1409b48d3: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001fed8f = t727;
    *(uint8_t*)0x7fff001fed8e = t728;
    *(uint8_t*)0x7fff001fed8d = t729;
    *(uint8_t*)0x7fff001fed8c = t730;
    *(uint8_t*)0x7fff001fed8b = t731;
    *(uint8_t*)0x7fff001fed8a = t732;
    *(uint8_t*)0x7fff001fed89 = t733;
    *(uint64_t*)0x7fff001fed88 = v12215;

    // 0x1409b48f4: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t734;
    *(uint8_t*)0x7fff001fed36 = t735;
    *(uint8_t*)0x7fff001fed35 = t736;
    *(uint8_t*)0x7fff001fed34 = t737;
    *(uint8_t*)0x7fff001fed33 = t738;
    *(uint8_t*)0x7fff001fed32 = t739;
    *(uint8_t*)0x7fff001fed31 = t740;
    *(uint64_t*)0x7fff001fed30 = v13151;

    // 0x1409b48ff: movzx ecx, bl
    *(bytes<0>*)<sym> = t741;
    *(bytes<0>*)<sym> = t742;

    // 0x1409b4902: and r14d, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1409b49bc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v13400;

    // 0x1409b49d6: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t744;
    *(uint8_t*)0x7fff001fed06 = t745;
    *(uint8_t*)0x7fff001fed05 = t746;
    *(uint8_t*)0x7fff001fed04 = t747;
    *(uint8_t*)0x7fff001fed03 = t748;
    *(uint8_t*)0x7fff001fed02 = t749;
    *(uint8_t*)0x7fff001fed01 = t750;
    *(uint64_t*)0x7fff001fed00 = v13433;

    // 0x1409b49e0: mov r11d, eax
    *(bytes<0>*)<sym> = t751;

    // 0x1409b49e3: mov dword ptr [rbp - 0xb0], eax
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint32_t*)0x7fff001fed80 = t751;

    // 0x1409b4a1c: mov qword ptr [rcx + r9], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12169;

    // 0x1409b4a3e: mov qword ptr [rbp - 0x120], r8
    *(uint8_t*)0x7fff001fed17 = t752;
    *(uint8_t*)0x7fff001fed16 = t753;
    *(uint8_t*)0x7fff001fed15 = t754;
    *(uint8_t*)0x7fff001fed14 = t755;
    *(uint8_t*)0x7fff001fed13 = t756;
    *(uint8_t*)0x7fff001fed12 = t757;
    *(uint8_t*)0x7fff001fed11 = t758;
    *(uint64_t*)0x7fff001fed10 = v13554;

    // 0x1409b4a48: mov ebx, ecx
    *(bytes<0>*)<sym> = t759;

    // 0x1409b4a4a: mov dword ptr [rbp - 0xac], ecx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = t760;
    *(uint32_t*)0x7fff001fed84 = t759;

    // 0x1409b4a8c: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = t761;
    *(uint8_t*)0x7fff001fed1e = t762;
    *(uint8_t*)0x7fff001fed1d = t763;
    *(uint8_t*)0x7fff001fed1c = t764;
    *(uint8_t*)0x7fff001fed1b = t765;
    *(uint8_t*)0x7fff001fed1a = t766;
    *(uint8_t*)0x7fff001fed19 = t767;
    *(uint64_t*)0x7fff001fed18 = v13644;

    // 0x1409b4a9d: mov dword ptr [rbp - 0x80], r8d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = t768;

    // 0x1409b4aa3: and ecx, r8d
    *(bytes<0>*)<sym> = t769;

    // 0x1409b4ada: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = t770;
    *(uint8_t*)0x7fff001fecf6 = t771;
    *(uint8_t*)0x7fff001fecf5 = t772;
    *(uint8_t*)0x7fff001fecf4 = t773;
    *(uint8_t*)0x7fff001fecf3 = t774;
    *(uint8_t*)0x7fff001fecf2 = t775;
    *(uint8_t*)0x7fff001fecf1 = t776;
    *(uint64_t*)0x7fff001fecf0 = v13743;

    // 0x1409b4b5f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13906;

    // 0x1409b4ba8: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t777;
    *(uint8_t*)0x7fff001fed4e = t778;
    *(uint8_t*)0x7fff001fed4d = t779;
    *(uint8_t*)0x7fff001fed4c = t780;
    *(uint8_t*)0x7fff001fed4b = t781;
    *(uint8_t*)0x7fff001fed4a = t782;
    *(uint8_t*)0x7fff001fed49 = t783;
    *(uint64_t*)0x7fff001fed48 = v14005;

    // 0x1409b4bb3: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t727;
    *(uint8_t*)0x7fff001fed46 = t728;
    *(uint8_t*)0x7fff001fed45 = t729;
    *(uint8_t*)0x7fff001fed44 = t730;
    *(uint8_t*)0x7fff001fed43 = t731;
    *(uint8_t*)0x7fff001fed42 = t732;
    *(uint8_t*)0x7fff001fed41 = t733;
    *(uint64_t*)0x7fff001fed40 = v12215;

    // 0x1409b4bc4: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = t784;
    *(uint8_t*)0x7fff001fee06 = t785;
    *(uint8_t*)0x7fff001fee05 = t786;
    *(uint8_t*)0x7fff001fee04 = t787;
    *(uint8_t*)0x7fff001fee03 = t788;
    *(uint8_t*)0x7fff001fee02 = t789;
    *(uint8_t*)0x7fff001fee01 = t790;
    *(uint64_t*)0x7fff001fee00 = v14024;

    // 0x1409b4bd7: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t791;
    *(uint8_t*)0x7fff001fedbe = t792;
    *(uint8_t*)0x7fff001fedbd = t793;
    *(uint8_t*)0x7fff001fedbc = t794;
    *(uint8_t*)0x7fff001fedbb = t795;
    *(uint8_t*)0x7fff001fedba = t796;
    *(uint8_t*)0x7fff001fedb9 = t797;
    *(uint64_t*)0x7fff001fedb8 = v14069;

    // 0x1409b4c5d: and edi, 0x1bd69a
    *(bytes<0>*)<sym> = t798;

    // 0x1409b4c69: cmp rcx, rdx
    *(bytes<0>*)<sym> = t799;

    // 0x1409b4c70: or r8d, edi
    *(bytes<0>*)<sym> = t800;

    // 0x1409b4c73: cmp rdx, rsi
    *(bytes<0>*)<sym> = t801;

    // 0x1409b4c76: adc eax, 0
    *(bytes<0>*)<sym> = t802;

    // 0x1409b4c79: sub eax, r8d
    *(bytes<0>*)<sym> = t803;

    // 0x1409b4c7c: add eax, 0xdeb4d
    *(bytes<0>*)<sym> = t804;

    // 0x1409b4ccc: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v14185;

    // 0x1409b4cd3: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v13725;

    // 0x1409b4cdd: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14458;

    // 0x1409b4cf1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14498;

    // 0x1409b4d77: movzx r11d, byte ptr [rdi + rsi]
    *(bytes<0>*)<sym> = t805;

    // 0x1409b4d86: movzx ecx, r8b
    *(bytes<0>*)<sym> = t806;
    *(bytes<0>*)<sym> = t807;

    // 0x1409b4d94: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t808;
    *(uint8_t*)0x7fff001fed9e = t809;
    *(uint8_t*)0x7fff001fed9d = t810;
    *(uint8_t*)0x7fff001fed9c = t811;
    *(uint8_t*)0x7fff001fed9b = t812;
    *(uint8_t*)0x7fff001fed9a = t813;
    *(uint8_t*)0x7fff001fed99 = t814;
    *(uint64_t*)0x7fff001fed98 = v14661;

    // 0x1409b4da2: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = t815;
    *(uint8_t*)0x7fff001fee1e = t816;
    *(uint8_t*)0x7fff001fee1d = t817;
    *(uint8_t*)0x7fff001fee1c = t818;
    *(uint8_t*)0x7fff001fee1b = t819;
    *(uint8_t*)0x7fff001fee1a = t820;
    *(uint8_t*)0x7fff001fee19 = t821;
    *(uint64_t*)0x7fff001fee18 = v14683;

    // 0x1409b4dbf: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x7f;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x1f;
    *(uint8_t*)0x7fff001fedd1 = 0xf0;
    *(uint64_t*)0x7fff001fedd0 = v14714;

    // 0x1409b4f36: cmp r11, rax
    *(bytes<0>*)<sym> = t822;

    // 0x1409b4f39: adc ecx, 0
    *(bytes<0>*)<sym> = t823;

    // 0x1409b4f98: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t824;
    *(uint8_t*)0x7fff001fee46 = t825;
    *(uint8_t*)0x7fff001fee45 = t826;
    *(uint8_t*)0x7fff001fee44 = t827;
    *(uint8_t*)0x7fff001fee43 = t828;
    *(uint8_t*)0x7fff001fee42 = t829;
    *(uint8_t*)0x7fff001fee41 = t830;
    *(uint64_t*)0x7fff001fee40 = v15231;

    // 0x1409b4f9b: mov qword ptr [rax + 8], r13
    *(uint8_t*)0x7fff001fee4f = t831;
    *(uint8_t*)0x7fff001fee4e = t832;
    *(uint8_t*)0x7fff001fee4d = t833;
    *(uint8_t*)0x7fff001fee4c = t834;
    *(uint8_t*)0x7fff001fee4b = t835;
    *(uint8_t*)0x7fff001fee4a = t836;
    *(uint8_t*)0x7fff001fee49 = t837;
    *(uint64_t*)0x7fff001fee48 = v14187;

    // 0x1409b4f9f: mov qword ptr [rax + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t838;
    *(uint8_t*)0x7fff001fee76 = t839;
    *(uint8_t*)0x7fff001fee75 = t840;
    *(uint8_t*)0x7fff001fee74 = t841;
    *(uint8_t*)0x7fff001fee73 = t842;
    *(uint8_t*)0x7fff001fee72 = t843;
    *(uint8_t*)0x7fff001fee71 = t844;
    *(uint64_t*)0x7fff001fee70 = v14488;

    // 0x1409b4faa: mov qword ptr [rax + 0x48], r9
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v15266;

    // 0x1409b4fae: mov qword ptr [rax + 0x50], r10
    *(uint8_t*)0x7fff001fee97 = t845;
    *(uint8_t*)0x7fff001fee96 = t846;
    *(uint8_t*)0x7fff001fee95 = t847;
    *(uint8_t*)0x7fff001fee94 = t848;
    *(uint8_t*)0x7fff001fee93 = t849;
    *(uint8_t*)0x7fff001fee92 = t850;
    *(uint8_t*)0x7fff001fee91 = t851;
    *(uint64_t*)0x7fff001fee90 = v14582;

    // 0x1409b4fb6: mov qword ptr [rax + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t852;
    *(uint8_t*)0x7fff001feece = t853;
    *(uint8_t*)0x7fff001feecd = t854;
    *(uint8_t*)0x7fff001feecc = t855;
    *(uint8_t*)0x7fff001feecb = t856;
    *(uint8_t*)0x7fff001feeca = t857;
    *(uint8_t*)0x7fff001feec9 = t858;
    *(uint64_t*)0x7fff001feec8 = v15290;

    // 0x1409b4fc1: mov qword ptr [rax + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v15303;

    // 0x1409b4fc8: mov qword ptr [rax + 0xe8], rsi
    *(uint8_t*)0x7fff001fef2f = t859;
    *(uint8_t*)0x7fff001fef2e = t860;
    *(uint8_t*)0x7fff001fef2d = t861;
    *(uint8_t*)0x7fff001fef2c = t862;
    *(uint8_t*)0x7fff001fef2b = t863;
    *(uint8_t*)0x7fff001fef2a = t864;
    *(uint8_t*)0x7fff001fef29 = t865;
    *(uint64_t*)0x7fff001fef28 = v14871;

    // 0x1409b4fcf: mov qword ptr [rax + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t866;
    *(uint8_t*)0x7fff001fef36 = t867;
    *(uint8_t*)0x7fff001fef35 = t868;
    *(uint8_t*)0x7fff001fef34 = t869;
    *(uint8_t*)0x7fff001fef33 = t870;
    *(uint8_t*)0x7fff001fef32 = t871;
    *(uint8_t*)0x7fff001fef31 = t872;
    *(uint64_t*)0x7fff001fef30 = v15022;

    // 0x1409b4fd6: mov qword ptr [rax + 0xf8], r12
    *(uint8_t*)0x7fff001fef3f = t873;
    *(uint8_t*)0x7fff001fef3e = t874;
    *(uint8_t*)0x7fff001fef3d = t875;
    *(uint8_t*)0x7fff001fef3c = t876;
    *(uint8_t*)0x7fff001fef3b = t877;
    *(uint8_t*)0x7fff001fef3a = t878;
    *(uint8_t*)0x7fff001fef39 = t879;
    *(uint64_t*)0x7fff001fef38 = v15094;

    // 0x1409b4fdd: mov qword ptr [rax + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t880;
    *(uint8_t*)0x7fff001fef46 = t881;
    *(uint8_t*)0x7fff001fef45 = t882;
    *(uint8_t*)0x7fff001fef44 = t883;
    *(uint8_t*)0x7fff001fef43 = t884;
    *(uint8_t*)0x7fff001fef42 = t885;
    *(uint8_t*)0x7fff001fef41 = t886;
    *(uint64_t*)0x7fff001fef40 = v15194;

    // 0x1409b4fee: movzx eax, al
    *(bytes<0>*)<sym> = t887;
    *(bytes<0>*)<sym> = t888;

    // 0x1409b500f: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t889;
    *(uint8_t*)0x7fff001fef66 = t890;
    *(uint8_t*)0x7fff001fef65 = t891;
    *(uint8_t*)0x7fff001fef64 = t892;
    *(uint8_t*)0x7fff001fef63 = t893;
    *(uint8_t*)0x7fff001fef62 = t894;
    *(uint8_t*)0x7fff001fef61 = t895;
    *(uint64_t*)0x7fff001fef60 = v15399;

    // 0x1409b506b: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t896;
    *(uint8_t*)0x7fff001fef96 = t897;
    *(uint8_t*)0x7fff001fef95 = t898;
    *(uint8_t*)0x7fff001fef94 = t899;
    *(uint8_t*)0x7fff001fef93 = t900;
    *(uint8_t*)0x7fff001fef92 = t901;
    *(uint8_t*)0x7fff001fef91 = t902;
    *(uint64_t*)0x7fff001fef90 = v15490;

    // 0x1409b508f: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t903;
    *(uint8_t*)0x7fff001fef9e = t904;
    *(uint8_t*)0x7fff001fef9d = t905;
    *(uint8_t*)0x7fff001fef9c = t906;
    *(uint8_t*)0x7fff001fef9b = t907;
    *(uint8_t*)0x7fff001fef9a = t908;
    *(uint8_t*)0x7fff001fef99 = t909;
    *(uint64_t*)0x7fff001fef98 = v15525;

    // 0x1409b50d7: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t910;
    *(uint8_t*)0x7fff001fefb6 = t911;
    *(uint8_t*)0x7fff001fefb5 = t912;
    *(uint8_t*)0x7fff001fefb4 = t913;
    *(uint8_t*)0x7fff001fefb3 = t914;
    *(uint8_t*)0x7fff001fefb2 = t915;
    *(uint8_t*)0x7fff001fefb1 = t916;
    *(uint64_t*)0x7fff001fefb0 = v15623;

    // 0x1409b50f7: mov ecx, dword ptr [rbp - 0xac]
    *(bytes<0>*)<sym> = t759;

    // 0x1409b5100: mov ebx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t768;

    // 0x1409b5103: and ebx, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t917;

    // 0x1409b512c: mov edx, ecx
    *(bytes<0>*)<sym> = t918;

    // 0x1409b512e: sub edx, eax
    *(bytes<0>*)<sym> = t919;

    // 0x1409b5133: add edx, eax
    *(bytes<0>*)<sym> = t920;

    // 0x1409b513e: sub edi, edx
    *(bytes<0>*)<sym> = t921;

    // 0x1409b5145: mov dword ptr [r12 + 0x198], edi
    *(uint8_t*)0x7fff001fefdb = t922;
    *(uint8_t*)0x7fff001fefda = t923;
    *(uint8_t*)0x7fff001fefd9 = t924;
    *(uint32_t*)0x7fff001fefd8 = v15733;

    // 0x1409b5155: sub ecx, eax
    *(bytes<0>*)<sym> = t925;

    // 0x1409b515a: add ecx, eax
    *(bytes<0>*)<sym> = t926;

    // 0x1409b5161: sub eax, ecx
    *(bytes<0>*)<sym> = t927;

    // 0x1409b5168: mov dword ptr [r12 + 0x19c], eax
    *(uint8_t*)0x7fff001fefdf = t928;
    *(uint8_t*)0x7fff001fefde = t929;
    *(uint8_t*)0x7fff001fefdd = t930;
    *(uint8_t*)0x7fff001fefdc = t931;
    *(uint32_t*)0x7fff001fefdc = v15801;

    // 0x1409b517a: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v15840;

    // 0x1409b518f: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v15855;

    // 0x1403fdaef: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1403fdaf4;

    // 0x1403fdafc: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0xdb;
    *(uint64_t*)0x7fff001feff8 = 0x1403fdb00;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t932;
    *(uint8_t*)0x7fff001feff6 = t933;
    *(uint8_t*)0x7fff001feff5 = t934;
    *(uint8_t*)0x7fff001feff4 = t935;
    *(uint8_t*)0x7fff001feff3 = t936;
    *(uint8_t*)0x7fff001feff2 = t937;
    *(uint8_t*)0x7fff001feff1 = t938;
    *(uint64_t*)0x7fff001feff0 = v16092;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t939;
    *(uint8_t*)0x7fff001fefee = t940;
    *(uint8_t*)0x7fff001fefed = t941;
    *(uint8_t*)0x7fff001fefec = t942;
    *(uint8_t*)0x7fff001fefeb = t943;
    *(uint8_t*)0x7fff001fefea = t944;
    *(uint8_t*)0x7fff001fefe9 = t945;
    *(uint64_t*)0x7fff001fefe8 = v16100;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t946;
    *(uint8_t*)0x7fff001fefe6 = t947;
    *(uint8_t*)0x7fff001fefe5 = t948;
    *(uint8_t*)0x7fff001fefe4 = t949;
    *(uint8_t*)0x7fff001fefe3 = t950;
    *(uint8_t*)0x7fff001fefe2 = t951;
    *(uint8_t*)0x7fff001fefe1 = t952;
    *(uint64_t*)0x7fff001fefe0 = v16132;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t953;
    *(uint8_t*)0x7fff001fefde = t954;
    *(uint8_t*)0x7fff001fefdd = t955;
    *(uint8_t*)0x7fff001fefdc = t956;
    *(uint8_t*)0x7fff001fefdb = t957;
    *(uint8_t*)0x7fff001fefda = t958;
    *(uint8_t*)0x7fff001fefd9 = t959;
    *(uint64_t*)0x7fff001fefd8 = v16130;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0xaf6d224181fdced0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t960;
    *(uint8_t*)0x0 = t960;

    // 0xaf6d224181fdced2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0xaf6d224181fdced4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0xaf6d224181fdced6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0xaf6d224181fdced8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0xaf6d224181fdceda: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0xaf6d224181fdcedc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0xaf6d224181fdcede: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0xaf6d224181fdcee0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0xaf6d224181fdcee2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0xaf6d224181fdcee4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0xaf6d224181fdcee6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0xaf6d224181fdcee8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0xaf6d224181fdceea: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0xaf6d224181fdceec: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0xaf6d224181fdceee: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0xaf6d224181fdcef0: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0xaf6d224181fdcef2: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0xaf6d224181fdcef4: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0xaf6d224181fdcef6: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0xaf6d224181fdcef8: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0xaf6d224181fdcefa: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0xaf6d224181fdcefc: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0xaf6d224181fdcefe: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0xaf6d224181fdcf00: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0xaf6d224181fdcf02: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0xaf6d224181fdcf04: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0xaf6d224181fdcf06: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0xaf6d224181fdcf08: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xaf6d224181fdcf0a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xaf6d224181fdcf0c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xaf6d224181fdcf0e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xaf6d224181fdcf10: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xaf6d224181fdcf12: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xaf6d224181fdcf14: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xaf6d224181fdcf16: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xaf6d224181fdcf18: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xaf6d224181fdcf1a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xaf6d224181fdcf1c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xaf6d224181fdcf1e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xaf6d224181fdcf20: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;
```
