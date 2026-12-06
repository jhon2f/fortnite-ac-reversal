# Devirtualized pseudocode — chain driver_140490ea5

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140490ea5` |
| seed | `0x76ffd4adf6de603c` |
| insns_emulated | `4000` |
| expected_insns | `2768` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd24eec` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2597 |
| raw mem_writes | 4347 |
| stmts after lifting | 4758 |
| constant-only writes before fold | 2847 |
| constant-only writes after fold  | 2847 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 2166 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.29 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd24eee
```

## CSE common sub-expressions

```
    t1 = (v4678 - v4680)
    t2 = (v4682 + v4671)
    t3 = (v4698 + v4690)
    t4 = (v4897 * v4895)
    t5 = (v6989 * v6991)
    t6 = (v7003 * v6999)
    t7 = (v7005 + v6993)
    t8 = (v7019 * v7017)
    t9 = (v7061 * v6999)
   t10 = (v7067 * v7021)
   t11 = (v7053 + v7063)
   t12 = (v7074 + v7063)
   t13 = (v7009 + v7096)
   t14 = (v7086 - v7096)
   t15 = (v7191 + v7100)
   t16 = -(v7218)
   t17 = (v7232 * v7218)
   t18 = (v7234 - v7228)
   t19 = (v7246 + v7228)
   t20 = (v7218 + v7250)
   t21 = -(v7250)
   t22 = (v7274 + v7258)
   t23 = zext<?>(v7288)
   t24 = zext<?>(v7293)
   t25 = zext<?>(v7301)
   t26 = zext<?>(v7304)
   t27 = (v7312 >> 0x1a)
   t28 = zext<?>(v7321)
   t29 = zext<?>(v7324)
   t30 = zext<?>(v7340)
   t31 = zext<?>(v7349)
   t32 = (v7341 << 0x1a)
   t33 = (v7305 | v7357)
   t34 = (v7286 >> 0x34)
   t35 = concat(extract<63:16>(v7371), (extract<15:0>(v7371) + zext<?>(v7380)))
   t36 = (v7364 & v7394)
   t37 = zext<?>(v7404)
   t38 = (v7405 << 0x34)
   t39 = (v7396 | v7407)
   t40 = (v7421 * v7414)
   t41 = (v7427 * v7414)
   t42 = (v7429 + v3470)
   t43 = (v7513 + v7423)
   t44 = (v7573 - v7560)
   t45 = (v7589 + v7581)
   t46 = (v7538 - v7560)
   t47 = (v7599 + v7609)
   t48 = (v7621 - v7609)
   t49 = -(v7907)
   t50 = (v7933 * v7907)
   t51 = (v7935 - v7931)
   t52 = (v7947 + v7931)
   t53 = (v7907 + v7951)
   t54 = -(v7951)
   t55 = (v7975 + v7959)
   t56 = (v8743 * v3548)
   t57 = (v8785 - v8781)
   t58 = (v8795 + v8787)
   t59 = (v8770 + v8787)
   t60 = (v8781 + v8813)
   t61 = (v8805 - v8813)
   t62 = (v8835 + v8827)
   t63 = (v8845 * v8847)
   t64 = (v8855 * v8847)
   t65 = (v8849 + v8825)
   t66 = (v8862 - v8825)
   t67 = (v8902 + v8886)
   t68 = zext<?>(v9454)
   t69 = (v9459 ^ v9457)
   t70 = (v9461 * v9457)
   t71 = (v9472 >> 0x3c)
   t72 = (v9481 >> 0x20)
   t73 = (v9483 >> (zext<64>(extract<7:0>(v9474)) & 0x3f))
   t74 = (v9499 ^ v9497)
   t75 = (v9501 * v9497)
   t76 = (v9512 >> 0x3c)
   t77 = (v9521 >> 0x20)
   t78 = (v9523 >> (zext<64>(extract<7:0>(v9514)) & 0x3f))
   t79 = (v9490 ^ v9468)
   t80 = (v9537 * v9457)
   t81 = (v9530 ^ v9508)
   t82 = (v9548 * v9497)
   t83 = (v9555 ^ v9544)
   t84 = (v9566 ^ v9559)
   t85 = (v9577 ^ v9575)
   t86 = (v9579 * v9575)
   t87 = (v9590 >> 0x3c)
   t88 = (v9599 >> 0x20)
   t89 = (v9601 >> (zext<64>(extract<7:0>(v9592)) & 0x3f))
   t90 = (v9608 ^ v9586)
   t91 = (v9615 * v9575)
   t92 = (v9622 ^ v9544)
   t93 = (v9644 ^ v9637)
   t94 = (v9646 | v9568)
   t95 = concat(0x0, ((v9665 == 1) ? 0x1 : 0x0))
   t96 = (v9671 ^ v9669)
   t97 = (v9673 * v9669)
   t98 = (v9684 >> 0x3c)
   t99 = (v9693 >> 0x20)
  t100 = (v9695 >> (zext<64>(extract<7:0>(v9686)) & 0x3f))
  t101 = (v9702 ^ v9680)
  t102 = (v9709 * v9669)
  t103 = (v9716 ^ v9544)
  t104 = concat(0x0, ((v9735 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v9741)
  t106 = (v9446 * v9742)
  t107 = (v9811 - v9749)
  t108 = (v9749 + v9417)
  t109 = (v10019 * v9742)
  t110 = (v9803 - v10271)
  t111 = (v10271 + v10283)
  t112 = (v10407 ^ v10405)
  t113 = (v10409 * v10405)
  t114 = (v10420 >> 0x3c)
  t115 = (v10429 >> 0x20)
  t116 = (v10431 >> (zext<64>(extract<7:0>(v10422)) & 0x3f))
  t117 = (v10438 ^ v10416)
  t118 = (v10465 * v10405)
  t119 = (v10478 ^ v10476)
  t120 = (v10480 * v10476)
  t121 = (v10491 >> 0x3c)
  t122 = (v10500 >> 0x20)
  t123 = (v10502 >> (zext<64>(extract<7:0>(v10493)) & 0x3f))
  t124 = (v10509 ^ v10487)
  t125 = (v10516 * v10476)
  t126 = (v10523 ^ v10472)
  t127 = (v10534 ^ v10527)
  t128 = (v10545 ^ v10543)
  t129 = (v10558 * v10543)
  t130 = (v10569 >> 0x3c)
  t131 = (v10578 >> 0x20)
  t132 = (v10580 >> (zext<64>(extract<7:0>(v10571)) & 0x3f))
  t133 = (v10587 ^ v10565)
  t134 = (v10594 * v10543)
  t135 = (v10601 ^ v10472)
  t136 = (v10623 ^ v10605)
  t137 = (v10625 | v10536)
  t138 = concat(0x0, ((v10644 == 1) ? 0x1 : 0x0))
  t139 = (v9455 ^ v10648)
  t140 = (v10650 * v10648)
  t141 = (v10661 >> 0x3c)
  t142 = (v10670 >> 0x20)
  t143 = (v10672 >> (zext<64>(extract<7:0>(v10663)) & 0x3f))
  t144 = (v10679 ^ v10657)
  t145 = (v10686 * v10648)
  t146 = (v10693 ^ v10472)
  t147 = concat(0x0, ((v10712 == 1) ? 0x1 : 0x0))
  t148 = zext<?>(v10718)
  t149 = (v10757 * v10759)
  t150 = (v10778 * v10759)
  t151 = (v10786 * v10784)
  t152 = (v10780 + v10788)
  t153 = (v10845 & v10841)
  t154 = (0x1020 + v10843)
  t155 = (v10854 & v10841)
  t156 = (v10843 >> 0x2a)
  t157 = zext<?>(v10878)
  t158 = (v10879 << 0x2a)
  t159 = (v10887 | v10856)
  t160 = (v10901 - v10894)
  t161 = (v10894 - v10922)
  t162 = concat(extract<63:8>(v10856), 0x0)
  t163 = (v12110 + v10924)
  t164 = (v12212 * v9742)
  t165 = (v13191 - v13199)
  t166 = (v13209 + v13201)
  t167 = (v13211 + v13230)
  t168 = (v13199 + v13242)
  t169 = (v13290 * v13339)
  t170 = (v13242 + v13341)
  t171 = (v13331 - v13341)
  t172 = (v13372 + v13364)
  t173 = (v13374 + v13327)
  t174 = (v13531 ^ v13527)
  t175 = (v13533 * v13527)
  t176 = (v13544 >> 0x3c)
  t177 = (v13553 >> 0x20)
  t178 = (v13555 >> (zext<64>(extract<7:0>(v13546)) & 0x3f))
  t179 = (v13562 ^ v13540)
  t180 = (v13591 * v13527)
  t181 = (v13598 ^ v10472)
  t182 = (v13644 + v13636)
  t183 = (v13656 ^ v13654)
  t184 = (v13658 * v13654)
  t185 = (v13669 >> 0x3c)
  t186 = (v13678 >> 0x20)
  t187 = (v13680 >> (zext<64>(extract<7:0>(v13671)) & 0x3f))
  t188 = (v13687 ^ v13665)
  t189 = (v13694 * v13654)
  t190 = (v13701 ^ v9544)
  t191 = (v13646 * v10719)
  t192 = (v13705 - v13716)
  t193 = (v13732 + v13724)
  t194 = (v13734 * v13339)
  t195 = (v13742 + v13716)
  t196 = (v13832 - v13746)
  t197 = (v13810 - v13859)
  t198 = (v13911 + v13861)
  t199 = (v14290 - v13746)
  t200 = (v14363 + v14313)
  t201 = (v14422 - v13859)
  t202 = (v14452 + v14444)
  t203 = (v13746 + v9844)
  t204 = (v14494 + v14486)
  t205 = -(v14555)
  t206 = (v14557 * v9742)
  t207 = (v14565 + v14555)
  t208 = -(v14569)
  t209 = -(v15175)
  t210 = (v15191 - v14555)
  t211 = (v15193 + v15171)
  t212 = (v15231 * v15167)
  t213 = (v15233 + v15223)
  t214 = (v15294 * v15296)
  t215 = (v15304 * v15296)
  t216 = (v15312 * v15310)
  t217 = (v15314 + v15298)
  t218 = (v15306 * v15292)
  t219 = (v15330 * v15296)
  t220 = (v15332 + v15326)
  t221 = (v15336 + v9922)
  t222 = (v15296 * v15310)
  t223 = (v15346 * v9742)
  t224 = (v15326 - v15366)
  t225 = (v15370 + v15362)
  t226 = (v15354 - v15366)
  t227 = (v15366 + v15318)
  t228 = (v15474 * v15476)
  t229 = (v15482 * v15476)
  t230 = (v15490 * v15488)
  t231 = (v15492 + v15478)
  t232 = (v15504 * v15476)
  t233 = (v15484 * v15601)
  t234 = (v15476 * v15488)
  t235 = (v15622 + v15603)
  t236 = (v15630 + v15603)
  t237 = (v15634 * v15650)
  t238 = (v15496 + v15652)
  t239 = (v15642 - v15652)
  t240 = (v15817 * v15650)
  t241 = -(v15825)
  t242 = (v14874 + v15837)
  t243 = (v15813 + v15837)
  t244 = concat(extract<63:8>(v16039), 0x1)
  t245 = (v16099 * v16101)
  t246 = (v16525 * v9961)
  t247 = (v16550 * v16557)
  t248 = (v16563 * v16565)
  t249 = (v16567 + v16559)
  t250 = (v16598 & 0xffffffffffffff00)
  t251 = (v16609 + v16602)
  t252 = (v16611 + v10803)
  t253 = (v16600 * v16565)
  t254 = (v16631 * v16633)
  t255 = (v16639 - v16635)
  t256 = (v16641 + v16627)
  t257 = (v16619 - v16635)
  t258 = (v16635 + v16571)
  t259 = (v16744 + v16736)
  t260 = (v16746 * v16754)
  t261 = (v16768 - v16760)
  t262 = (v16778 + v16770)
  t263 = (v16794 - v16760)
  t264 = (v16814 + v16812)
  t265 = (v16760 + v9844)
  t266 = (v16846 + v16838)
  t267 = (v16889 * v16754)
  t268 = -(v16897)
  t269 = (v16909 + v16901)
  t270 = (v16911 * v16633)
  t271 = (v16901 - v16919)
  t272 = (v16931 + v16923)
  t273 = (v16945 + v16953)
  t274 = (v16969 + v16961)
  t275 = (v16983 + v16953)
  t276 = (v17003 + v16897)
  t277 = (v17011 + v16919)
  t278 = (v17051 + v14508)
  t279 = (v17067 + v17059)
  t280 = (v17245 * v17243)
  t281 = (v17251 >> 0x20)
  t282 = (v17260 >> 0x3c)
  t283 = (v17253 >> (zext<64>(extract<7:0>(v17262)) & 0x3f))
  t284 = (v17269 ^ v17247)
  t285 = (v17278 * v17243)
  t286 = (v17285 ^ v17239)
  t287 = (v17241 << 0x30)
  t288 = (v17296 | v17135)
  t289 = (v17310 * v17289)
  t290 = -(v17312)
  t291 = (v17328 * v17289)
  t292 = (v17334 ^ v17239)
  t293 = (v17336 ^ v17330)
  t294 = (v17350 * v17289)
  t295 = (v17356 - v17352)
  t296 = extract<63:56>(v2048)
  t297 = extract<55:48>(v2048)
  t298 = extract<47:40>(v2048)
  t299 = extract<39:32>(v2048)
  t300 = extract<31:24>(v2048)
  t301 = extract<23:16>(v2048)
  t302 = extract<15:8>(v2048)
  t303 = extract<63:56>(v2050)
  t304 = extract<55:48>(v2050)
  t305 = extract<47:40>(v2050)
  t306 = extract<39:32>(v2050)
  t307 = extract<31:24>(v2050)
  t308 = extract<23:16>(v2050)
  t309 = extract<15:8>(v2050)
  t310 = extract<63:56>(v2054)
  t311 = extract<55:48>(v2054)
  t312 = extract<47:40>(v2054)
  t313 = extract<39:32>(v2054)
  t314 = extract<31:24>(v2054)
  t315 = extract<23:16>(v2054)
  t316 = extract<15:8>(v2054)
  t317 = extract<63:56>(v2058)
  t318 = extract<55:48>(v2058)
  t319 = extract<47:40>(v2058)
  t320 = extract<39:32>(v2058)
  t321 = extract<31:24>(v2058)
  t322 = extract<23:16>(v2058)
  t323 = extract<15:8>(v2058)
  t324 = extract<63:56>(v2056)
  t325 = extract<55:48>(v2056)
  t326 = extract<47:40>(v2056)
  t327 = extract<39:32>(v2056)
  t328 = extract<31:24>(v2056)
  t329 = extract<23:16>(v2056)
  t330 = extract<15:8>(v2056)
  t331 = extract<63:56>(v2051)
  t332 = extract<55:48>(v2051)
  t333 = extract<47:40>(v2051)
  t334 = extract<39:32>(v2051)
  t335 = extract<31:24>(v2051)
  t336 = extract<23:16>(v2051)
  t337 = extract<15:8>(v2051)
  t338 = extract<63:56>(v2053)
  t339 = extract<55:48>(v2053)
  t340 = extract<47:40>(v2053)
  t341 = extract<39:32>(v2053)
  t342 = extract<31:24>(v2053)
  t343 = extract<23:16>(v2053)
  t344 = extract<15:8>(v2053)
  t345 = extract<63:56>(v2055)
  t346 = extract<55:48>(v2055)
  t347 = extract<47:40>(v2055)
  t348 = extract<39:32>(v2055)
  t349 = extract<31:24>(v2055)
  t350 = extract<23:16>(v2055)
  t351 = extract<15:8>(v2055)
  t352 = extract<63:56>(v2057)
  t353 = extract<55:48>(v2057)
  t354 = extract<47:40>(v2057)
  t355 = extract<39:32>(v2057)
  t356 = extract<31:24>(v2057)
  t357 = extract<23:16>(v2057)
  t358 = extract<15:8>(v2057)
  t359 = extract<63:56>(v2403)
  t360 = extract<55:48>(v2403)
  t361 = extract<47:40>(v2403)
  t362 = extract<39:32>(v2403)
  t363 = extract<31:24>(v2403)
  t364 = extract<23:16>(v2403)
  t365 = extract<15:8>(v2403)
  t366 = extract<63:56>(v2059)
  t367 = extract<55:48>(v2059)
  t368 = extract<47:40>(v2059)
  t369 = extract<39:32>(v2059)
  t370 = extract<31:24>(v2059)
  t371 = extract<23:16>(v2059)
  t372 = extract<15:8>(v2059)
  t373 = extract<63:56>(v2049)
  t374 = extract<55:48>(v2049)
  t375 = extract<47:40>(v2049)
  t376 = extract<39:32>(v2049)
  t377 = extract<31:24>(v2049)
  t378 = extract<23:16>(v2049)
  t379 = extract<15:8>(v2049)
  t380 = extract<63:56>(v3444)
  t381 = extract<55:48>(v3444)
  t382 = extract<47:40>(v3444)
  t383 = extract<39:32>(v3444)
  t384 = extract<31:24>(v3444)
  t385 = extract<23:16>(v3444)
  t386 = extract<15:8>(v3444)
  t387 = extract<63:56>(v3457)
  t388 = extract<55:48>(v3457)
  t389 = extract<47:40>(v3457)
  t390 = extract<39:32>(v3457)
  t391 = extract<31:24>(v3457)
  t392 = extract<23:16>(v3457)
  t393 = extract<15:8>(v3457)
  t394 = extract<63:56>(v3483)
  t395 = extract<55:48>(v3483)
  t396 = extract<47:40>(v3483)
  t397 = extract<39:32>(v3483)
  t398 = extract<31:24>(v3483)
  t399 = extract<23:16>(v3483)
  t400 = extract<15:8>(v3483)
  t401 = extract<63:56>(v3496)
  t402 = extract<55:48>(v3496)
  t403 = extract<47:40>(v3496)
  t404 = extract<39:32>(v3496)
  t405 = extract<31:24>(v3496)
  t406 = extract<23:16>(v3496)
  t407 = extract<15:8>(v3496)
  t408 = extract<63:56>(v3509)
  t409 = extract<55:48>(v3509)
  t410 = extract<47:40>(v3509)
  t411 = extract<39:32>(v3509)
  t412 = extract<31:24>(v3509)
  t413 = extract<23:16>(v3509)
  t414 = extract<15:8>(v3509)
  t415 = extract<63:56>(v3535)
  t416 = extract<55:48>(v3535)
  t417 = extract<47:40>(v3535)
  t418 = extract<39:32>(v3535)
  t419 = extract<31:24>(v3535)
  t420 = extract<23:16>(v3535)
  t421 = extract<15:8>(v3535)
  t422 = extract<63:56>(v3548)
  t423 = extract<55:48>(v3548)
  t424 = extract<47:40>(v3548)
  t425 = extract<39:32>(v3548)
  t426 = extract<31:24>(v3548)
  t427 = extract<23:16>(v3548)
  t428 = extract<15:8>(v3548)
  t429 = extract<63:56>(v3561)
  t430 = extract<55:48>(v3561)
  t431 = extract<47:40>(v3561)
  t432 = extract<39:32>(v3561)
  t433 = extract<31:24>(v3561)
  t434 = extract<23:16>(v3561)
  t435 = extract<15:8>(v3561)
  t436 = extract<63:56>(v4899)
  t437 = extract<55:48>(v4899)
  t438 = extract<47:40>(v4899)
  t439 = extract<39:32>(v4899)
  t440 = extract<31:24>(v4899)
  t441 = extract<23:16>(v4899)
  t442 = extract<15:8>(v4899)
  t443 = extract<63:56>(v4914)
  t444 = extract<55:48>(v4914)
  t445 = extract<47:40>(v4914)
  t446 = extract<39:32>(v4914)
  t447 = extract<31:24>(v4914)
  t448 = extract<23:16>(v4914)
  t449 = extract<15:8>(v4914)
  t450 = extract<63:56>(v7195)
  t451 = extract<55:48>(v7195)
  t452 = extract<47:40>(v7195)
  t453 = extract<39:32>(v7195)
  t454 = extract<31:24>(v7195)
  t455 = extract<23:16>(v7195)
  t456 = extract<15:8>(v7195)
  t457 = extract<31:0>(v7286)
  t458 = (v7288 & 0x3ffffff)
  t459 = extract<31:0>((0x10 + v7286))
  t460 = (v7301 & 0x3ffffff)
  t461 = extract<31:0>(v7314)
  t462 = (v7321 & 0x3ffffff)
  t463 = (v7304 - v7293)
  t464 = (extract<31:0>(v7314) + zext<?>(v7334))
  t465 = (0x3ffffff & v7340)
  t466 = (v7349 - v7324)
  t467 = (extract<15:0>(v7371) + zext<?>(v7380))
  t468 = zext<?>(v7403)
  t469 = extract<63:56>(v7517)
  t470 = extract<55:48>(v7517)
  t471 = extract<47:40>(v7517)
  t472 = extract<39:32>(v7517)
  t473 = extract<31:24>(v7517)
  t474 = extract<23:16>(v7517)
  t475 = extract<15:8>(v7517)
  t476 = extract<63:56>(v7635)
  t477 = extract<55:48>(v7635)
  t478 = extract<47:40>(v7635)
  t479 = extract<39:32>(v7635)
  t480 = extract<31:24>(v7635)
  t481 = extract<23:16>(v7635)
  t482 = extract<15:8>(v7635)
  t483 = extract<63:56>(v8205)
  t484 = extract<55:48>(v8205)
  t485 = extract<47:40>(v8205)
  t486 = extract<39:32>(v8205)
  t487 = extract<31:24>(v8205)
  t488 = extract<23:16>(v8205)
  t489 = extract<15:8>(v8205)
  t490 = extract<63:56>(v7278)
  t491 = extract<55:48>(v7278)
  t492 = extract<47:40>(v7278)
  t493 = extract<39:32>(v7278)
  t494 = extract<31:24>(v7278)
  t495 = extract<23:16>(v7278)
  t496 = extract<15:8>(v7278)
  t497 = extract<63:56>(v8229)
  t498 = extract<55:48>(v8229)
  t499 = extract<47:40>(v8229)
  t500 = extract<39:32>(v8229)
  t501 = extract<31:24>(v8229)
  t502 = extract<23:16>(v8229)
  t503 = extract<15:8>(v8229)
  t504 = extract<63:56>(v8242)
  t505 = extract<55:48>(v8242)
  t506 = extract<47:40>(v8242)
  t507 = extract<39:32>(v8242)
  t508 = extract<31:24>(v8242)
  t509 = extract<23:16>(v8242)
  t510 = extract<15:8>(v8242)
  t511 = extract<63:56>(v7979)
  t512 = extract<55:48>(v7979)
  t513 = extract<47:40>(v7979)
  t514 = extract<39:32>(v7979)
  t515 = extract<31:24>(v7979)
  t516 = extract<23:16>(v7979)
  t517 = extract<15:8>(v7979)
  t518 = extract<63:56>(v8575)
  t519 = extract<55:48>(v8575)
  t520 = extract<47:40>(v8575)
  t521 = extract<39:32>(v8575)
  t522 = extract<31:24>(v8575)
  t523 = extract<23:16>(v8575)
  t524 = extract<15:8>(v8575)
  t525 = extract<63:56>(v8697)
  t526 = extract<55:48>(v8697)
  t527 = extract<47:40>(v8697)
  t528 = extract<39:32>(v8697)
  t529 = extract<31:24>(v8697)
  t530 = extract<23:16>(v8697)
  t531 = extract<15:8>(v8697)
  t532 = extract<63:56>(v8751)
  t533 = extract<55:48>(v8751)
  t534 = extract<47:40>(v8751)
  t535 = extract<39:32>(v8751)
  t536 = extract<31:24>(v8751)
  t537 = extract<23:16>(v8751)
  t538 = extract<15:8>(v8751)
  t539 = extract<63:56>(v8906)
  t540 = extract<55:48>(v8906)
  t541 = extract<47:40>(v8906)
  t542 = extract<39:32>(v8906)
  t543 = extract<31:24>(v8906)
  t544 = extract<23:16>(v8906)
  t545 = extract<15:8>(v8906)
  t546 = extract<63:56>(v9362)
  t547 = extract<55:48>(v9362)
  t548 = extract<47:40>(v9362)
  t549 = extract<39:32>(v9362)
  t550 = extract<31:24>(v9362)
  t551 = extract<23:16>(v9362)
  t552 = extract<15:8>(v9362)
  t553 = extract<63:56>(v9389)
  t554 = extract<55:48>(v9389)
  t555 = extract<47:40>(v9389)
  t556 = extract<39:32>(v9389)
  t557 = extract<31:24>(v9389)
  t558 = extract<23:16>(v9389)
  t559 = extract<15:8>(v9389)
  t560 = extract<31:0>(v9389)
  t561 = extract<63:56>(v9544)
  t562 = extract<55:48>(v9544)
  t563 = extract<47:40>(v9544)
  t564 = extract<39:32>(v9544)
  t565 = extract<31:24>(v9544)
  t566 = extract<23:16>(v9544)
  t567 = extract<15:8>(v9544)
  t568 = (v9720 - v9727)
  t569 = (extract<31:0>(v9739) & extract<31:0>(v9667))
  t570 = extract<63:56>(v9742)
  t571 = extract<55:48>(v9742)
  t572 = extract<47:40>(v9742)
  t573 = extract<39:32>(v9742)
  t574 = extract<31:24>(v9741)
  t575 = extract<23:16>(v9741)
  t576 = extract<15:8>(v9741)
  t577 = extract<63:56>(v9857)
  t578 = extract<55:48>(v9857)
  t579 = extract<47:40>(v9857)
  t580 = extract<39:32>(v9857)
  t581 = extract<31:24>(v9857)
  t582 = extract<23:16>(v9857)
  t583 = extract<15:8>(v9857)
  t584 = extract<63:56>(v9870)
  t585 = extract<55:48>(v9870)
  t586 = extract<47:40>(v9870)
  t587 = extract<39:32>(v9870)
  t588 = extract<31:24>(v9870)
  t589 = extract<23:16>(v9870)
  t590 = extract<15:8>(v9870)
  t591 = extract<63:56>(v9896)
  t592 = extract<55:48>(v9896)
  t593 = extract<47:40>(v9896)
  t594 = extract<39:32>(v9896)
  t595 = extract<31:24>(v9896)
  t596 = extract<23:16>(v9896)
  t597 = extract<15:8>(v9896)
  t598 = extract<63:56>(v9922)
  t599 = extract<55:48>(v9922)
  t600 = extract<47:40>(v9922)
  t601 = extract<39:32>(v9922)
  t602 = extract<31:24>(v9922)
  t603 = extract<23:16>(v9922)
  t604 = extract<15:8>(v9922)
  t605 = extract<63:56>(v9935)
  t606 = extract<55:48>(v9935)
  t607 = extract<47:40>(v9935)
  t608 = extract<39:32>(v9935)
  t609 = extract<31:24>(v9935)
  t610 = extract<23:16>(v9935)
  t611 = extract<15:8>(v9935)
  t612 = extract<63:56>(v9961)
  t613 = extract<55:48>(v9961)
  t614 = extract<47:40>(v9961)
  t615 = extract<39:32>(v9961)
  t616 = extract<31:24>(v9961)
  t617 = extract<23:16>(v9961)
  t618 = extract<15:8>(v9961)
  t619 = extract<63:56>(v9974)
  t620 = extract<55:48>(v9974)
  t621 = extract<47:40>(v9974)
  t622 = extract<39:32>(v9974)
  t623 = extract<31:24>(v9974)
  t624 = extract<23:16>(v9974)
  t625 = extract<15:8>(v9974)
  t626 = extract<63:56>(v9455)
  t627 = extract<55:48>(v9455)
  t628 = extract<47:40>(v9455)
  t629 = extract<39:32>(v9455)
  t630 = extract<63:56>(v10472)
  t631 = extract<55:48>(v10472)
  t632 = extract<47:40>(v10472)
  t633 = extract<39:32>(v10472)
  t634 = extract<31:24>(v10472)
  t635 = extract<23:16>(v10472)
  t636 = extract<15:8>(v10472)
  t637 = (v10697 - v10704)
  t638 = (extract<31:0>(v10716) & extract<31:0>(v10646))
  t639 = extract<63:56>(v10719)
  t640 = extract<55:48>(v10719)
  t641 = extract<47:40>(v10719)
  t642 = extract<39:32>(v10719)
  t643 = extract<31:24>(v10718)
  t644 = extract<23:16>(v10718)
  t645 = extract<15:8>(v10718)
  t646 = extract<63:56>(v10739)
  t647 = extract<55:48>(v10739)
  t648 = extract<47:40>(v10739)
  t649 = extract<39:32>(v10739)
  t650 = extract<63:56>(v10761)
  t651 = extract<55:48>(v10761)
  t652 = extract<47:40>(v10761)
  t653 = extract<39:32>(v10761)
  t654 = extract<31:24>(v10761)
  t655 = extract<23:16>(v10761)
  t656 = extract<15:8>(v10761)
  t657 = extract<63:56>(v10788)
  t658 = extract<55:48>(v10788)
  t659 = extract<47:40>(v10788)
  t660 = extract<39:32>(v10788)
  t661 = extract<31:24>(v10788)
  t662 = extract<23:16>(v10788)
  t663 = extract<15:8>(v10788)
  t664 = extract<63:56>(v10803)
  t665 = extract<55:48>(v10803)
  t666 = extract<47:40>(v10803)
  t667 = extract<39:32>(v10803)
  t668 = extract<31:24>(v10803)
  t669 = extract<23:16>(v10803)
  t670 = extract<15:8>(v10803)
  t671 = extract<63:56>(v10822)
  t672 = extract<55:48>(v10822)
  t673 = extract<47:40>(v10822)
  t674 = extract<39:32>(v10822)
  t675 = extract<31:24>(v10822)
  t676 = extract<23:16>(v10822)
  t677 = extract<15:8>(v10822)
  t678 = (v10856 - v10847)
  t679 = (extract<31:0>(v10863) + zext<?>(v10872))
  t680 = extract<63:56>(v10903)
  t681 = extract<55:48>(v10903)
  t682 = extract<47:40>(v10903)
  t683 = extract<39:32>(v10903)
  t684 = extract<31:24>(v10903)
  t685 = extract<23:16>(v10903)
  t686 = extract<15:8>(v10903)
  t687 = extract<63:56>(v10924)
  t688 = extract<55:48>(v10924)
  t689 = extract<47:40>(v10924)
  t690 = extract<39:32>(v10924)
  t691 = extract<31:24>(v10924)
  t692 = extract<23:16>(v10924)
  t693 = extract<15:8>(v10924)
  t694 = extract<63:56>(v12355)
  t695 = extract<55:48>(v12355)
  t696 = extract<47:40>(v12355)
  t697 = extract<39:32>(v12355)
  t698 = extract<31:24>(v12355)
  t699 = extract<23:16>(v12355)
  t700 = extract<15:8>(v12355)
  t701 = extract<63:56>(v13345)
  t702 = extract<55:48>(v13345)
  t703 = extract<47:40>(v13345)
  t704 = extract<39:32>(v13345)
  t705 = extract<31:24>(v13345)
  t706 = extract<23:16>(v13345)
  t707 = extract<15:8>(v13345)
  t708 = extract<63:56>(v13382)
  t709 = extract<55:48>(v13382)
  t710 = extract<47:40>(v13382)
  t711 = extract<39:32>(v13382)
  t712 = extract<31:24>(v13382)
  t713 = extract<23:16>(v13382)
  t714 = extract<15:8>(v13382)
  t715 = extract<63:56>(v13602)
  t716 = extract<55:48>(v13602)
  t717 = extract<47:40>(v13602)
  t718 = extract<39:32>(v13602)
  t719 = extract<31:24>(v13602)
  t720 = extract<23:16>(v13602)
  t721 = extract<15:8>(v13602)
  t722 = extract<63:56>(v14508)
  t723 = extract<55:48>(v14508)
  t724 = extract<47:40>(v14508)
  t725 = extract<39:32>(v14508)
  t726 = extract<31:24>(v14508)
  t727 = extract<23:16>(v14508)
  t728 = extract<15:8>(v14508)
  t729 = extract<63:56>(v15273)
  t730 = extract<55:48>(v15273)
  t731 = extract<47:40>(v15273)
  t732 = extract<39:32>(v15273)
  t733 = extract<31:24>(v15273)
  t734 = extract<23:16>(v15273)
  t735 = extract<15:8>(v15273)
  t736 = extract<63:56>(v15453)
  t737 = extract<55:48>(v15453)
  t738 = extract<47:40>(v15453)
  t739 = extract<39:32>(v15453)
  t740 = extract<31:24>(v15453)
  t741 = extract<23:16>(v15453)
  t742 = extract<15:8>(v15453)
  t743 = extract<63:56>(v16013)
  t744 = extract<55:48>(v16013)
  t745 = extract<47:40>(v16013)
  t746 = extract<39:32>(v16013)
  t747 = extract<31:24>(v16013)
  t748 = extract<23:16>(v16013)
  t749 = extract<15:8>(v16013)
  t750 = extract<63:56>(v16026)
  t751 = extract<55:48>(v16026)
  t752 = extract<47:40>(v16026)
  t753 = extract<39:32>(v16026)
  t754 = extract<31:24>(v16026)
  t755 = extract<23:16>(v16026)
  t756 = extract<15:8>(v16026)
  t757 = extract<63:56>(v16039)
  t758 = extract<55:48>(v16039)
  t759 = extract<47:40>(v16039)
  t760 = extract<39:32>(v16039)
  t761 = extract<31:24>(v16039)
  t762 = extract<23:16>(v16039)
  t763 = extract<15:8>(v16039)
  t764 = extract<63:56>(v15704)
  t765 = extract<55:48>(v15704)
  t766 = extract<47:40>(v15704)
  t767 = extract<39:32>(v15704)
  t768 = extract<31:24>(v15704)
  t769 = extract<23:16>(v15704)
  t770 = extract<15:8>(v15704)
  t771 = extract<63:56>(v15994)
  t772 = extract<55:48>(v15994)
  t773 = extract<47:40>(v15994)
  t774 = extract<39:32>(v15994)
  t775 = extract<31:24>(v15994)
  t776 = extract<23:16>(v15994)
  t777 = extract<15:8>(v15994)
  t778 = extract<63:56>(v16111)
  t779 = extract<55:48>(v16111)
  t780 = extract<47:40>(v16111)
  t781 = extract<39:32>(v16111)
  t782 = extract<31:24>(v16111)
  t783 = extract<23:16>(v16111)
  t784 = extract<15:8>(v16111)
  t785 = extract<63:56>(v16533)
  t786 = extract<55:48>(v16533)
  t787 = extract<47:40>(v16533)
  t788 = extract<39:32>(v16533)
  t789 = extract<31:24>(v16533)
  t790 = extract<23:16>(v16533)
  t791 = extract<15:8>(v16533)
  t792 = extract<63:56>(v16699)
  t793 = extract<55:48>(v16699)
  t794 = extract<47:40>(v16699)
  t795 = extract<39:32>(v16699)
  t796 = extract<31:24>(v16699)
  t797 = extract<23:16>(v16699)
  t798 = extract<15:8>(v16699)
  t799 = extract<63:56>(v16856)
  t800 = extract<55:48>(v16856)
  t801 = extract<47:40>(v16856)
  t802 = extract<39:32>(v16856)
  t803 = extract<31:24>(v16856)
  t804 = extract<23:16>(v16856)
  t805 = extract<15:8>(v16856)
  t806 = extract<63:56>(v17117)
  t807 = extract<55:48>(v17117)
  t808 = extract<47:40>(v17117)
  t809 = extract<39:32>(v17117)
  t810 = extract<31:24>(v17117)
  t811 = extract<23:16>(v17117)
  t812 = extract<15:8>(v17117)
  t813 = extract<63:56>(v17125)
  t814 = extract<55:48>(v17125)
  t815 = extract<47:40>(v17125)
  t816 = extract<39:32>(v17125)
  t817 = extract<31:24>(v17125)
  t818 = extract<23:16>(v17125)
  t819 = extract<15:8>(v17125)
  t820 = extract<63:56>(v17157)
  t821 = extract<55:48>(v17157)
  t822 = extract<47:40>(v17157)
  t823 = extract<39:32>(v17157)
  t824 = extract<31:24>(v17157)
  t825 = extract<23:16>(v17157)
  t826 = extract<15:8>(v17157)
  t827 = extract<63:56>(v17155)
  t828 = extract<55:48>(v17155)
  t829 = extract<47:40>(v17155)
  t830 = extract<39:32>(v17155)
  t831 = extract<31:24>(v17155)
  t832 = extract<23:16>(v17155)
  t833 = extract<15:8>(v17155)
  t834 = extract<7:0>(v17303)
  t835 = (0x2 * extract<7:0>(v17303))
  t836 = (0x3 * extract<7:0>(v17303))
  t837 = (0x4 * extract<7:0>(v17303))
  t838 = (0x5 * extract<7:0>(v17303))
  t839 = (0x6 * extract<7:0>(v17303))
  t840 = (0x7 * extract<7:0>(v17303))
  t841 = (0x8 * extract<7:0>(v17303))
  t842 = (0x9 * extract<7:0>(v17303))
  t843 = (0xa * extract<7:0>(v17303))
  t844 = (0xb * extract<7:0>(v17303))
  t845 = (0xc * extract<7:0>(v17303))
  t846 = (0xd * extract<7:0>(v17303))
  t847 = (0xe * extract<7:0>(v17303))
  t848 = (0xf * extract<7:0>(v17303))
  t849 = (0x10 * extract<7:0>(v17303))
  t850 = (0x11 * extract<7:0>(v17303))
  t851 = (0x12 * extract<7:0>(v17303))
  t852 = (0x13 * extract<7:0>(v17303))
  t853 = (0x14 * extract<7:0>(v17303))
  t854 = (0x15 * extract<7:0>(v17303))
  t855 = (0x16 * extract<7:0>(v17303))
  t856 = (0x17 * extract<7:0>(v17303))
  t857 = (0x18 * extract<7:0>(v17303))
  t858 = (0x19 * extract<7:0>(v17303))
  t859 = (0x1a * extract<7:0>(v17303))
  t860 = (0x1b * extract<7:0>(v17303))
  t861 = (0x1c * extract<7:0>(v17303))
  t862 = (0x1d * extract<7:0>(v17303))
  t863 = (0x1e * extract<7:0>(v17303))
  t864 = (0x1f * extract<7:0>(v17303))
  t865 = (0x20 * extract<7:0>(v17303))
  t866 = (0x21 * extract<7:0>(v17303))
  t867 = (0x22 * extract<7:0>(v17303))
  t868 = (0x23 * extract<7:0>(v17303))
  t869 = (0x24 * extract<7:0>(v17303))
  t870 = (0x25 * extract<7:0>(v17303))
  t871 = (0x26 * extract<7:0>(v17303))
  t872 = (0x27 * extract<7:0>(v17303))
  t873 = (0x28 * extract<7:0>(v17303))
  t874 = (0x29 * extract<7:0>(v17303))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1419a68a0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141c73fe6: mov rbp, rsp
    rbp = v2770;

    // 0x141c73ff0: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x141c73ff8: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x141c74000: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x141c74097: imul rsi, rax
    rsi = v2849;

    // 0x141c740a2: mov rcx, r8
    rcx = v2794;

    // 0x141c740b3: mov rax, rcx
    rax = v3015;

    // 0x141c740b9: mov rdi, rax
    rdi = v3026;

    // 0x141c740c6: add rcx, rdx
    rcx = v3027;

    // 0x141c740d6: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x141c74116: add rax, rdi
    rax = v3031;

    // 0x141c7412a: mov rsi, rax
    rsi = v3111;

    // 0x141c7412d: mov r10, rax
    r10 = v3111;

    // 0x141c74130: xor rsi, rdi
    rsi = v3138;

    // 0x141c74137: mov rcx, rsi
    rcx = v3151;

    // 0x141c7413e: mov rdx, rsi
    rdx = v3151;

    // 0x141c74159: mov rdi, rax
    rdi = v3111;

    // 0x141c7415c: xor rdi, rsi
    rdi = v3191;

    // 0x141c74163: mov rcx, rdi
    rcx = v3202;

    // 0x141c7416a: mov rax, rdi
    rax = v3202;

    // 0x141c74195: mov rdi, r10
    rdi = v3142;

    // 0x141c74198: xor rdi, rdx
    rdi = v3258;

    // 0x141c7419f: mov rcx, rdi
    rcx = v3269;

    // 0x141c741a6: mov r8, r12
    r8 = v2673;

    // 0x141c741a9: mov r12, rdi
    r12 = v3269;

    // 0x141c741e2: mov rsi, r10
    rsi = v3142;

    // 0x141c741e5: xor rsi, rdx
    rsi = v3352;

    // 0x141c741ec: mov rcx, rsi
    rcx = v3363;

    // 0x141c741f3: mov rdi, rsi
    rdi = v3363;

    // 0x141c7421b: mov rax, qword ptr [r8]
    rax = v2710;

    // 0x141c74225: mov rax, qword ptr [r8 + 8]
    rax = v2048;

    // 0x141c7422d: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x141c7423d: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x141c74248: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x141c74256: mov rax, qword ptr [r8 + 0x100]
    rax = v2055;

    // 0x141c74272: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x141c74280: mov rax, qword ptr [r8 + 0x158]
    rax = v2059;

    // 0x141c7428e: mov rax, qword ptr [r8 + 0x170]
    rax = v2049;

    // 0x141c742d5: mov rsi, r8
    rsi = v3576;

    // 0x141c742ee: mov rdi, r10
    rdi = v3142;

    // 0x141c74313: or r11, rcx
    r11 = v3750;

    // 0x141c7431c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x141c7432b: mov rcx, r10
    rcx = v3142;

    // 0x141c74346: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3119;

    // 0x141c74380: or r11, rax
    r11 = v3902;

    // 0x141c7438d: mov rax, r11
    rax = v3918;

    // 0x141c74390: xor rax, rsi
    rax = v3925;

    // 0x141c74397: mov rcx, rax
    rcx = v3936;

    // 0x141c7439e: mov rdx, rax
    rdx = v3936;

    // 0x141c743b5: mov r8, r11
    r8 = v3918;

    // 0x141c743b8: xor r8, rdi
    r8 = v3972;

    // 0x141c743bf: mov rcx, r8
    rcx = v3983;

    // 0x141c743c6: mov rax, r8
    rax = v3983;

    // 0x141c743f8: mov rdi, r11
    rdi = v3918;

    // 0x141c743fb: xor rdi, rsi
    rdi = v4046;

    // 0x141c74402: mov rcx, rdi
    rcx = v4057;

    // 0x141c74409: mov r8, rdi
    r8 = v4057;

    // 0x141c74438: xor r11, rdi
    r11 = v4116;

    // 0x141c7443f: mov rcx, r11
    rcx = v4125;

    // 0x141c74446: mov r8, r11
    r8 = v4125;

    // 0x141c74491: imul rax, r13
    rax = v4229;

    // 0x141c74499: mov r10, qword ptr [rbp - 0xa8]
    r10 = v3062;

    // 0x141c744af: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2977;

    // 0x141c744b3: imul r15, rsi
    r15 = v4255;

    // 0x141c744d6: mov r14, qword ptr [rbp - 0x28]
    r14 = v2796;

    // 0x141c744ed: imul r9, r13
    r9 = v4329;

    // 0x141c744fd: imul rax, rsi
    rax = v4349;

    // 0x141c74518: mov r8, qword ptr [rbp - 0x50]
    r8 = v2792;

    // 0x141c7451f: mov rax, r11
    rax = v4398;

    // 0x141c74576: imul rbx, r13
    rbx = v4418;

    // 0x141c7457d: imul r9, qword ptr [rbp - 0x48]
    r9 = v4511;

    // 0x141c7459b: mov r15, qword ptr [rbp - 0x40]
    r15 = v2904;

    // 0x141c7459f: imul r8, r15
    r8 = v4541;

    // 0x141c745bb: imul r11, r13
    r11 = v4583;

    // 0x141c745c2: imul rsi, qword ptr [rbp - 0x18]
    rsi = v4603;

    // 0x141c745fb: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v3509;

    // 0x141c74609: sub rdx, r14
    rdx = t1;

    // 0x141c7460c: add rdx, rcx
    rdx = t2;

    // 0x141c74619: add r13, rdx
    r13 = t3;

    // 0x141c74629: mov r10, rdx
    r10 = v4708;

    // 0x141c7462c: xor r10, rsi
    r10 = v4710;

    // 0x141c74633: mov rcx, r10
    rcx = v4721;

    // 0x141c7463a: mov r9, r10
    r9 = v4721;

    // 0x141c74651: mov rbx, rdx
    rbx = v4708;

    // 0x141c74654: xor rbx, r10
    rbx = v4757;

    // 0x141c7465b: mov rcx, rbx
    rcx = v4768;

    // 0x141c74662: mov r11, rbx
    r11 = v4768;

    // 0x141c74684: mov r10, rdx
    r10 = v4708;

    // 0x141c74687: xor r10, rsi
    r10 = v4819;

    // 0x141c7468e: mov rcx, r10
    rcx = v4830;

    // 0x141c74695: mov rbx, r10
    rbx = v4830;

    // 0x141c7469c: shr rbx, cl
    rbx = v4845;

    // 0x141c746cd: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v3561;

    // 0x141c746d4: imul rsi, rax
    rsi = t4;

    // 0x141c746df: add r8, rsi
    r8 = v4899;

    // 0x141c74703: mov r11, rdx
    r11 = v4708;

    // 0x141c74706: xor r11, r10
    r11 = v4959;

    // 0x141c7470d: mov rcx, r11
    rcx = v4970;

    // 0x141c74714: mov rbx, r11
    rbx = v4970;

    // 0x141c74755: add r13, r14
    r13 = v4935;

    // 0x141c74758: imul r13, r15
    r13 = v5057;

    // 0x141c74789: mov r10, rcx
    r10 = v5029;

    // 0x141c7478c: mov r8, rcx
    r8 = v5029;

    // 0x141c7479a: mov rdi, rax
    rdi = v5082;

    // 0x141c7479d: mov r15, rax
    r15 = v5082;

    // 0x141c747cf: or rsi, r11
    rsi = v5227;

    // 0x141c747d9: mov r11, r8
    r11 = v5124;

    // 0x141c74831: or rsi, r11
    rsi = v5397;

    // 0x141c7483e: mov rdi, rsi
    rdi = v5413;

    // 0x141c74841: xor rdi, rax
    rdi = v5420;

    // 0x141c74848: mov rcx, rdi
    rcx = v5431;

    // 0x141c7484f: mov r10, rdi
    r10 = v5431;

    // 0x141c74863: mov r8, qword ptr [rbp - 0x10]
    r8 = v4650;

    // 0x141c74872: mov rbx, r10
    rbx = v5482;

    // 0x141c7487f: mov r8, rsi
    r8 = v5413;

    // 0x141c74882: xor r8, rax
    r8 = v5488;

    // 0x141c74889: mov rcx, r8
    rcx = v5499;

    // 0x141c74890: mov rdi, r8
    rdi = v5499;

    // 0x141c748a7: mov r10, rsi
    r10 = v5413;

    // 0x141c748aa: xor r10, r8
    r10 = v5535;

    // 0x141c748b1: mov rcx, r10
    rcx = v5546;

    // 0x141c748b8: mov r11, r10
    r11 = v5546;

    // 0x141c7490a: mov r11, rsi
    r11 = v5413;

    // 0x141c7490d: xor r11, r8
    r11 = v5654;

    // 0x141c74914: mov rcx, r11
    rcx = v5665;

    // 0x141c7491b: mov r14, r11
    r14 = v5665;

    // 0x141c7494d: or rcx, r10
    rcx = v5634;

    // 0x141c7495e: xor rsi, r10
    rsi = v5757;

    // 0x141c74965: mov rcx, rsi
    rcx = v5766;

    // 0x141c7496c: mov r11, rsi
    r11 = v5766;

    // 0x141c749a9: imul rax, rcx
    rax = v5610;

    // 0x141c749ad: mov r14, qword ptr [rbp - 0x48]
    r14 = v2934;

    // 0x141c749b4: mov r12, qword ptr [rbp - 0x28]
    r12 = v2796;

    // 0x141c749d2: mov rsi, qword ptr [rbp - 0x70]
    rsi = v2794;

    // 0x141c749d6: mov r11, rsi
    r11 = v5894;

    // 0x141c749d9: xor r11, r10
    r11 = v5892;

    // 0x141c749e0: mov rcx, r11
    rcx = v5905;

    // 0x141c749e7: mov rdi, r11
    rdi = v5905;

    // 0x141c749f9: imul rbx, rcx
    rbx = v5884;

    // 0x141c74a11: mov r10, rsi
    r10 = v5894;

    // 0x141c74a14: xor r10, r8
    r10 = v5970;

    // 0x141c74a1b: mov rcx, r10
    rcx = v5981;

    // 0x141c74a22: mov rax, r10
    rax = v5981;

    // 0x141c74a29: shr rax, cl
    rax = v5996;

    // 0x141c74a40: mov r10, rsi
    r10 = v5894;

    // 0x141c74a43: mov r13, rsi
    r13 = v5894;

    // 0x141c74a46: xor r10, r8
    r10 = v6028;

    // 0x141c74a4d: mov rcx, r10
    rcx = v6041;

    // 0x141c74a54: mov r11, r10
    r11 = v6041;

    // 0x141c74a82: mov rsi, qword ptr [rbp - 0x20]
    rsi = v4222;

    // 0x141c74a8d: mov r15, r14
    r15 = v5869;

    // 0x141c74a9d: imul r10, rsi
    r10 = v6130;

    // 0x141c74ab2: mov r11, r13
    r11 = v6032;

    // 0x141c74ab5: xor r11, r8
    r11 = v6151;

    // 0x141c74abc: mov rcx, r11
    rcx = v6162;

    // 0x141c74ac3: mov r14, r11
    r14 = v6162;

    // 0x141c74aed: mov r14, rsi
    r14 = v6233;

    // 0x141c74afa: mov r11, r13
    r11 = v6032;

    // 0x141c74afd: xor r11, r8
    r11 = v6237;

    // 0x141c74b04: mov rcx, r11
    rcx = v6248;

    // 0x141c74b0b: mov rsi, r11
    rsi = v6248;

    // 0x141c74b34: mov rax, rsi
    rax = v6308;

    // 0x141c74b47: xor rdx, r8
    rdx = v6344;

    // 0x141c74b4e: mov rcx, rdx
    rcx = v6353;

    // 0x141c74b55: mov rsi, rdx
    rsi = v6353;

    // 0x141c74b76: mov rcx, rsi
    rcx = v6403;

    // 0x141c74b8a: lea rdx, [r10 + rdi]
    rdx = v6138;

    // 0x141c74ba8: imul r8, rax
    r8 = v6448;

    // 0x141c74bb2: sub rcx, rdi
    rcx = v6481;

    // 0x141c74bcf: mov r15, qword ptr [rbp - 0x58]
    r15 = v3470;

    // 0x141c74bd3: mov r13, r15
    r13 = v6517;

    // 0x141c74bdd: mov rcx, r13
    rcx = v6528;

    // 0x141c74be4: mov r14, r13
    r14 = v6528;

    // 0x141c74bf8: mov r11, r15
    r11 = v6517;

    // 0x141c74c02: mov rcx, r11
    rcx = v6568;

    // 0x141c74c09: mov rax, r11
    rax = v6568;

    // 0x141c74c3b: mov r14, r15
    r14 = v6517;

    // 0x141c74c45: mov rcx, r14
    rcx = v6646;

    // 0x141c74c4c: mov r12, r14
    r12 = v6646;

    // 0x141c74c77: mov r12, r15
    r12 = v6517;

    // 0x141c74c81: mov rcx, r12
    rcx = v6713;

    // 0x141c74c88: mov r13, r12
    r13 = v6713;

    // 0x141c74cac: mov r12, qword ptr [rbp - 0x18]
    r12 = v5035;

    // 0x141c74cb0: mov r11, qword ptr [rbp - 0x40]
    r11 = v2904;

    // 0x141c74cc9: mov r9, rcx
    r9 = v6802;

    // 0x141c74cd6: mov r14, r15
    r14 = v6517;

    // 0x141c74ce0: mov rcx, r14
    rcx = v6822;

    // 0x141c74ce7: mov r13, r14
    r13 = v6822;

    // 0x141c74d02: mov rax, r13
    rax = v6862;

    // 0x141c74d0b: sub rax, rdi
    rax = v6890;

    // 0x141c74d11: sub rax, rsi
    rax = v6906;

    // 0x141c74d2b: add rdx, rsi
    rdx = v6940;

    // 0x141c74d3f: add rax, rcx
    rax = v6958;

    // 0x141c74d50: mov r8, qword ptr [rbp - 0x60]
    r8 = v3444;

    // 0x141c74d54: imul rcx, r8
    rcx = t5;

    // 0x141c74d58: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5847;

    // 0x141c74d5c: imul rsi, r8
    rsi = v6991;

    // 0x141c74d6a: imul rax, rsi
    rax = t6;

    // 0x141c74d6e: add rax, rcx
    rax = t7;

    // 0x141c74d7b: mov rdi, r8
    rdi = v6991;

    // 0x141c74d7e: mov r10, r8
    r10 = v6991;

    // 0x141c74d81: imul rdi, rdx
    rdi = t8;

    // 0x141c74d85: mov rcx, qword ptr [rbp - 0x28]
    rcx = v2796;

    // 0x141c74d8f: mov r8, qword ptr [rbp - 0x38]
    r8 = v4295;

    // 0x141c74d96: add r8, rdi
    r8 = v7023;

    // 0x141c74da3: imul rcx, rsi
    rcx = t9;

    // 0x141c74daa: imul rdx, r10
    rdx = t10;

    // 0x141c74dae: add r8, rcx
    r8 = t11;

    // 0x141c74db1: add rdx, rcx
    rdx = t12;

    // 0x141c74db4: mov r11, qword ptr [rbp - 0x50]
    r11 = v5934;

    // 0x141c74db8: imul r8, r11
    r8 = v7078;

    // 0x141c74dbc: add rax, r8
    rax = t13;

    // 0x141c74dbf: sub rdx, r8
    rdx = t14;

    // 0x141c74dc2: mov rcx, r9
    rcx = v6809;

    // 0x141c74dc5: mov r13, r9
    r13 = v6809;

    // 0x141c74dcc: mov r10, qword ptr [rbp - 0x90]
    r10 = v6456;

    // 0x141c74dd3: or rcx, r10
    rcx = v7131;

    // 0x141c74dd6: or rcx, r12
    rcx = v7133;

    // 0x141c74de1: mov r14, rcx
    r14 = v7140;

    // 0x141c74de4: mov r9, qword ptr [rbp - 0x98]
    r9 = v6279;

    // 0x141c74deb: or r14, r9
    r14 = v7169;

    // 0x141c74dee: mov rdi, qword ptr [rbp - 0x20]
    rdi = v6108;

    // 0x141c74df2: mov rcx, rdi
    rcx = v7180;

    // 0x141c74df8: imul rcx, rdx
    rcx = v7108;

    // 0x141c74dfc: add rcx, rax
    rcx = t15;

    // 0x141c74e06: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v5029;

    // 0x141c74e0d: mov rax, rbx
    rax = v7214;

    // 0x141c74e10: mov rcx, qword ptr [rbp - 0x68]
    rcx = v3457;

    // 0x141c74e14: sub rax, rcx
    rax = t16;

    // 0x141c74e17: imul rax, r11
    rax = v7220;

    // 0x141c74e25: imul r15, rcx
    r15 = t17;

    // 0x141c74e29: sub r15, rax
    r15 = t18;

    // 0x141c74e2c: imul r15, rdi
    r15 = v7238;

    // 0x141c74e30: add r15, rax
    r15 = t19;

    // 0x141c74e33: add rcx, r15
    rcx = t20;

    // 0x141c74e36: neg r15
    r15 = t21;

    // 0x141c74e39: imul r15, r14
    r15 = v7266;

    // 0x141c74e3d: add r15, rcx
    r15 = t22;

    // 0x141c74e40: mov r8, qword ptr [rbp - 0xa0]
    r8 = v3548;

    // 0x141c74e47: mov ecx, r8d
    rcx = t23;

    // 0x141c74e4f: and ecx, edi
    rcx = t24;

    // 0x141c74e51: lea eax, [r8 + 0x10]
    rax = t25;

    // 0x141c74e55: and eax, edi
    rax = t26;

    // 0x141c74e57: mov rdx, r8
    rdx = v7286;

    // 0x141c74e5a: shr rdx, 0x1a
    rdx = t27;

    // 0x141c74e5e: mov esi, edx
    rsi = t28;

    // 0x141c74e60: and esi, edi
    rsi = t29;

    // 0x141c74e64: adc edx, 0
    rdx = t30;

    // 0x141c74e67: and edi, edx
    rdi = t31;

    // 0x141c74e69: shl rdx, 0x1a
    rdx = t32;

    // 0x141c74e6d: or rax, rdx
    rax = t33;

    // 0x141c74e70: shr r8, 0x34
    r8 = t34;

    // 0x141c74e76: adc r8w, 0
    r8 = t35;

    // 0x141c74e85: and rax, rdx
    rax = t36;

    // 0x141c74e88: movzx ecx, r8w
    rcx = t37;

    // 0x141c74e8c: shl rcx, 0x34
    rcx = t38;

    // 0x141c74e90: or rax, rcx
    rax = t39;

    // 0x141c74e9d: imul rcx, rax
    rcx = t40;

    // 0x141c74eab: imul rdx, rax
    rdx = t41;

    // 0x141c74eaf: add rdx, qword ptr [rbp - 0x58]
    rdx = t42;

    // 0x141c74eb3: mov r8, r12
    r8 = v6780;

    // 0x141c74eb6: or r8, r13
    r8 = v7118;

    // 0x141c74eb9: mov rsi, r11
    rsi = v7094;

    // 0x141c74ebf: mov r12, r10
    r12 = v7131;

    // 0x141c74ec2: or rsi, r9
    rsi = v7452;

    // 0x141c74ec5: or rsi, r8
    rsi = v7461;

    // 0x141c74ecc: mov r10, qword ptr [rbp - 0x20]
    r10 = v6108;

    // 0x141c74ed7: or rsi, qword ptr [rbp - 0x10]
    rsi = v7488;

    // 0x141c74edb: imul rsi, rdx
    rsi = v7433;

    // 0x141c74edf: add rsi, rcx
    rsi = t43;

    // 0x141c74ee9: mov rsi, qword ptr [rbp - 0x78]
    rsi = v3483;

    // 0x141c74eed: sub rsi, rbx
    rsi = v7536;

    // 0x141c74ef0: or r9, r11
    r9 = v7094;

    // 0x141c74ef6: imul r9, rsi
    r9 = v7538;

    // 0x141c74f08: sub rcx, rbx
    rcx = v7566;

    // 0x141c74f0b: sub rcx, r9
    rcx = t44;

    // 0x141c74f18: add rdx, rcx
    rdx = t45;

    // 0x141c74f1b: lea rcx, [r9 + rbx]
    rcx = v7560;

    // 0x141c74f1f: sub rsi, r9
    rsi = t46;

    // 0x141c74f22: imul rdx, r12
    rdx = v7591;

    // 0x141c74f26: add rcx, rdx
    rcx = t47;

    // 0x141c74f29: mov rax, rsi
    rax = v7601;

    // 0x141c74f2c: sub rax, rdx
    rax = t48;

    // 0x141c74f33: add rax, rcx
    rax = v7613;

    // 0x141c74f3a: mov r9, qword ptr [rbp - 0x38]
    r9 = v4295;

    // 0x141c74f48: mov rsi, r9
    rsi = v7654;

    // 0x141c74f96: or r9, r12
    r9 = v7774;

    // 0x141c74fde: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3496;

    // 0x141c74fe5: mov rcx, r9
    rcx = v7879;

    // 0x141c74fe8: sub rcx, rdx
    rcx = t49;

    // 0x141c74feb: add rcx, rax
    rcx = v7911;

    // 0x141c74fee: imul rcx, r11
    rcx = v7919;

    // 0x141c74ff2: mov rax, rcx
    rax = v7927;

    // 0x141c74fff: imul rcx, rdx
    rcx = t50;

    // 0x141c75003: sub rcx, rax
    rcx = t51;

    // 0x141c75006: imul rcx, r10
    rcx = v7939;

    // 0x141c7500a: add rcx, rax
    rcx = t52;

    // 0x141c7500d: add rdx, rcx
    rdx = t53;

    // 0x141c75010: neg rcx
    rcx = t54;

    // 0x141c75013: imul rcx, r14
    rcx = v7967;

    // 0x141c75017: add rcx, rdx
    rcx = t55;

    // 0x141c7501a: mov rax, qword ptr [rbp - 0x10]
    rax = v5847;

    // 0x141c7501e: mov r10, qword ptr [rbp - 0x70]
    r10 = v2794;

    // 0x141c7504c: mov r8, qword ptr [rbp - 0x28]
    r8 = v2796;

    // 0x141c75060: mov rax, r13
    rax = v8003;

    // 0x141c75063: sub rax, r10
    rax = v8028;

    // 0x141c75066: add rsi, rax
    rsi = v8020;

    // 0x141c75069: mov rdx, qword ptr [rbp - 0x158]
    rdx = v3580;

    // 0x141c75073: mov r9, qword ptr [rbp - 0x138]
    r9 = v4191;

    // 0x141c75088: mov rbx, r9
    rbx = v8057;

    // 0x141c75091: imul rsi, r11
    rsi = v8038;

    // 0x141c75098: mov r9, r13
    r9 = v8089;

    // 0x141c7509b: sub r9, r10
    r9 = v8097;

    // 0x141c750cd: mov r11, qword ptr [rbp - 0x120]
    r11 = v5065;

    // 0x141c750df: mov r11, qword ptr [rbp - 0x168]
    r11 = v3282;

    // 0x141c750e6: mov r14, qword ptr [rbp - 0x40]
    r14 = v6970;

    // 0x141c750ed: mov r8, qword ptr [rbp - 0xe0]
    r8 = v7195;

    // 0x141c750fc: mov r8, qword ptr [rbp - 0xd8]
    r8 = v7517;

    // 0x141c75107: mov r8, qword ptr [rbp - 0x78]
    r8 = v7635;

    // 0x141c75127: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3142;

    // 0x141c75139: or rax, rcx
    rax = v8312;

    // 0x141c7514a: add rdi, r10
    rdi = v7989;

    // 0x141c75175: add r8, r9
    r8 = v8099;

    // 0x141c75178: add rdi, rsi
    rdi = v8085;

    // 0x141c7517b: mov rbx, qword ptr [rbp - 0x20]
    rbx = v6108;

    // 0x141c7517f: imul rdx, rbx
    rdx = v8351;

    // 0x141c7518f: mov r14, qword ptr [rbp - 0x98]
    r14 = v6279;

    // 0x141c7519a: sub r13, rax
    r13 = v8397;

    // 0x141c7519d: sub r8, rax
    r8 = v8405;

    // 0x141c751a0: add rdi, rax
    rdi = v8413;

    // 0x141c751a3: add rcx, r13
    rcx = v8427;

    // 0x141c751a6: mov r15, qword ptr [rbp - 0x90]
    r15 = v6456;

    // 0x141c751ad: imul rcx, r15
    rcx = v8451;

    // 0x141c751bf: sub r13, r8
    r13 = v8473;

    // 0x141c751c2: add rdi, r8
    rdi = v8489;

    // 0x141c751ca: add rdi, r13
    rdi = v8509;

    // 0x141c751d4: mov rax, qword ptr [rbp - 0x100]
    rax = v5728;

    // 0x141c751db: or rax, qword ptr [rbp - 0x110]
    rax = v5641;

    // 0x141c751e2: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v5830;

    // 0x141c751e9: mov r10, qword ptr [rbp - 0x68]
    r10 = v7488;

    // 0x141c751ed: or rcx, r10
    rcx = v8543;

    // 0x141c751f0: or rcx, rax
    rcx = v8545;

    // 0x141c751fd: imul rax, rcx
    rax = v8559;

    // 0x141c7520e: imul rcx, qword ptr [rbp - 0xb0]
    rcx = v3509;

    // 0x141c7522e: mov rsi, qword ptr [rbp - 0x10]
    rsi = v5847;

    // 0x141c75232: imul rdx, rsi
    rdx = v8592;

    // 0x141c75240: imul rax, rsi
    rax = v8606;

    // 0x141c7524e: imul rcx, rsi
    rcx = v8612;

    // 0x141c75252: mov r9, qword ptr [rbp - 0xb8]
    r9 = v3522;

    // 0x141c7526b: add rdi, qword ptr [rbp - 0x130]
    rdi = v5082;

    // 0x141c7528e: add r9, r8
    r9 = v8640;

    // 0x141c75295: add r9, rdi
    r9 = v8630;

    // 0x141c752a9: imul rsi, r10
    rsi = v8681;

    // 0x141c752ba: imul rdi, qword ptr [rbp - 0x170]
    rdi = v3535;

    // 0x141c752d0: or rsi, qword ptr [rbp - 0x178]
    rsi = v2874;

    // 0x141c752d7: or rsi, qword ptr [rbp - 0x58]
    rsi = v7443;

    // 0x141c752f3: add rsi, rdi
    rsi = v8741;

    // 0x141c752f6: imul rsi, qword ptr [rbp - 0xa0]
    rsi = t56;

    // 0x141c75305: mov r12, r11
    r12 = v8190;

    // 0x141c75316: mov r8, qword ptr [rbp - 0x140]
    r8 = v4914;

    // 0x141c7531d: mov r11, qword ptr [rbp - 0x50]
    r11 = v5934;

    // 0x141c75321: imul r8, r11
    r8 = v8777;

    // 0x141c75325: mov r9, qword ptr [rbp - 0x148]
    r9 = v4899;

    // 0x141c7532c: sub r9, r8
    r9 = t57;

    // 0x141c75339: add rdi, r9
    rdi = t58;

    // 0x141c7533c: add rsi, r9
    rsi = t59;

    // 0x141c7533f: imul rdi, rbx
    rdi = v8797;

    // 0x141c75343: add r8, rdi
    r8 = t60;

    // 0x141c75346: mov r9, r8
    r9 = v8817;

    // 0x141c75349: sub rsi, rdi
    rsi = t61;

    // 0x141c75356: add rdi, rsi
    rdi = t62;

    // 0x141c75363: mov r8, qword ptr [rbp - 0xc0]
    r8 = v3561;

    // 0x141c7536a: imul rsi, r8
    rsi = t63;

    // 0x141c7537b: imul r10, r8
    r10 = t64;

    // 0x141c7537f: add rsi, r9
    rsi = t65;

    // 0x141c75382: sub r10, r9
    r10 = t66;

    // 0x141c75389: add rsi, rdi
    rsi = v8866;

    // 0x141c7538c: sub r10, rdi
    r10 = v8874;

    // 0x141c7538f: imul r10, qword ptr [rbp - 0x60]
    r10 = v8894;

    // 0x141c75394: add r10, rsi
    r10 = t67;

    // 0x141c753ac: imul rsi, rbx
    rsi = v8927;

    // 0x141c753b0: mov r13, rbx
    r13 = v8383;

    // 0x141c753b6: mov rdi, qword ptr [rbp - 0x118]
    rdi = v6308;

    // 0x141c753d1: mov r10, r14
    r10 = v8421;

    // 0x141c753e1: sub r8, rdx
    r8 = v8977;

    // 0x141c753e4: mov rbx, r15
    rbx = v8459;

    // 0x141c753e7: imul r8, r15
    r8 = v8985;

    // 0x141c753eb: mov rdi, qword ptr [rbp - 0x108]
    rdi = v6403;

    // 0x141c753f5: sub rdi, rdx
    rdi = v9001;

    // 0x141c753fb: mov r9, rdi
    r9 = v9017;

    // 0x141c7540b: mov r14, qword ptr [rbp - 0x18]
    r14 = v6780;

    // 0x141c75413: mov r9, qword ptr [rbp - 0xf0]
    r9 = v6862;

    // 0x141c7541d: sub r9, rdx
    r9 = v9045;

    // 0x141c75423: sub r9, rdi
    r9 = v9061;

    // 0x141c75426: mov r15, r9
    r15 = v9069;

    // 0x141c7543d: add rsi, rdx
    rsi = v9089;

    // 0x141c75443: add rsi, rdi
    rsi = v9105;

    // 0x141c75453: mov r15, qword ptr [rbp - 0x48]
    r15 = v6809;

    // 0x141c7545b: add rdx, r9
    rdx = v9123;

    // 0x141c75473: imul rdx, r11
    rdx = v9158;

    // 0x141c75487: imul rsi, r13
    rsi = v9180;

    // 0x141c7549f: sub rcx, rdi
    rcx = v9192;

    // 0x141c754af: imul r8, rbx
    r8 = v9224;

    // 0x141c754c7: sub rcx, r9
    rcx = v9236;

    // 0x141c754e8: add rax, rdi
    rax = v9296;

    // 0x141c754ee: add rax, r9
    rax = v9312;

    // 0x141c754f1: add rax, r10
    rax = v9320;

    // 0x141c7550c: pop rbp
    rbp = v2057;

    // 0x142526294: mov rbp, rsp
    rbp = v9367;

    // 0x14252629e: mov rdx, qword ptr [r12 + 0x88]
    rdx = v8242;

    // 0x1425262aa: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1425262b9: mov rbx, qword ptr [r12 + 0x198]
    rbx = v9137;

    // 0x1425262e5: mov r13d, edx
    r13 = t68;

    // 0x1425262f2: mov r8, r13
    r8 = v9455;

    // 0x1425262f5: xor r8, rsi
    r8 = t69;

    // 0x1425262f8: imul r8, rsi
    r8 = t70;

    // 0x1425262fc: mov rcx, r8
    rcx = v9468;

    // 0x1425262ff: shr rcx, 0x3c
    rcx = t71;

    // 0x142526303: mov rdx, r8
    rdx = v9468;

    // 0x142526306: shr rdx, 0x20
    rdx = t72;

    // 0x14252630a: shr rdx, cl
    rdx = t73;

    // 0x142526317: mov r10, r13
    r10 = v9455;

    // 0x14252631a: xor r10, r9
    r10 = t74;

    // 0x14252631d: imul r10, r9
    r10 = t75;

    // 0x142526321: mov rcx, r10
    rcx = v9508;

    // 0x142526324: shr rcx, 0x3c
    rcx = t76;

    // 0x142526328: mov r11, r10
    r11 = v9508;

    // 0x14252632b: shr r11, 0x20
    r11 = t77;

    // 0x14252632f: shr r11, cl
    r11 = t78;

    // 0x142526332: xor rdx, r8
    rdx = t79;

    // 0x142526335: imul rdx, rsi
    rdx = t80;

    // 0x142526339: xor r11, r10
    r11 = t81;

    // 0x14252633c: imul r11, r9
    r11 = t82;

    // 0x142526340: xor r11, rdx
    r11 = t83;

    // 0x14252634d: xor r8, r11
    r8 = t84;

    // 0x14252635a: mov r9, r13
    r9 = v9455;

    // 0x14252635d: xor r9, rsi
    r9 = t85;

    // 0x142526360: imul r9, rsi
    r9 = t86;

    // 0x142526364: mov rcx, r9
    rcx = v9586;

    // 0x142526367: shr rcx, 0x3c
    rcx = t87;

    // 0x14252636b: mov r10, r9
    r10 = v9586;

    // 0x14252636e: shr r10, 0x20
    r10 = t88;

    // 0x142526372: shr r10, cl
    r10 = t89;

    // 0x142526375: xor r10, r9
    r10 = t90;

    // 0x142526378: imul r10, rsi
    r10 = t91;

    // 0x142526380: xor r10, rdx
    r10 = t92;

    // 0x14252638d: xor rcx, r10
    rcx = t93;

    // 0x142526392: or rcx, r8
    rcx = t94;

    // 0x142526395: sete sil
    rsi = t95;

    // 0x1425263a3: mov r9, r13
    r9 = v9455;

    // 0x1425263a6: xor r9, r8
    r9 = t96;

    // 0x1425263a9: imul r9, r8
    r9 = t97;

    // 0x1425263ad: mov rcx, r9
    rcx = v9680;

    // 0x1425263b0: shr rcx, 0x3c
    rcx = t98;

    // 0x1425263b4: mov r10, r9
    r10 = v9680;

    // 0x1425263b7: shr r10, 0x20
    r10 = t99;

    // 0x1425263bb: shr r10, cl
    r10 = t100;

    // 0x1425263be: xor r10, r9
    r10 = t101;

    // 0x1425263c1: imul r10, r8
    r10 = t102;

    // 0x1425263c5: xor r10, rdx
    r10 = t103;

    // 0x1425263db: sete r15b
    r15 = t104;

    // 0x1425263df: and r15d, esi
    r15 = t105;

    // 0x1425263e2: imul rdi, r15
    rdi = t106;

    // 0x142526414: mov rsi, rcx
    rsi = v9797;

    // 0x142526417: mov r10, rcx
    r10 = v9797;

    // 0x14252641d: mov rcx, rsi
    rcx = v9803;

    // 0x142526420: sub rcx, rdi
    rcx = t107;

    // 0x142526423: add rdi, r14
    rdi = t108;

    // 0x142526431: mov r9, qword ptr [r12]
    r9 = v8192;

    // 0x14252643c: mov r8, qword ptr [r12 + 8]
    r8 = v8205;

    // 0x142526448: mov r8, qword ptr [r12 + 0x30]
    r8 = v7278;

    // 0x142526454: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142526460: mov r9, qword ptr [r12 + 0xe8]
    r9 = v7979;

    // 0x14252646f: mov r9, qword ptr [r12 + 0xf0]
    r9 = v8513;

    // 0x14252647e: mov r9, qword ptr [r12 + 0xf8]
    r9 = v2053;

    // 0x14252648d: mov r9, qword ptr [r12 + 0x100]
    r9 = v8575;

    // 0x14252649c: mov r9, qword ptr [r12 + 0x128]
    r9 = v8662;

    // 0x1425264ab: mov r9, qword ptr [r12 + 0x158]
    r9 = v8751;

    // 0x1425264ba: mov r9, qword ptr [r12 + 0x170]
    r9 = v8906;

    // 0x1425264fb: mov rcx, r8
    rcx = v9883;

    // 0x14252651b: mov r10, r12
    r10 = v9987;

    // 0x14252651e: xor r10, r9
    r10 = v10064;

    // 0x142526525: mov rcx, r10
    rcx = v10075;

    // 0x14252652c: mov rax, r10
    rax = v10075;

    // 0x142526540: mov rbx, r12
    rbx = v9987;

    // 0x142526543: xor rbx, r11
    rbx = v10104;

    // 0x14252654a: mov rcx, rbx
    rcx = v10115;

    // 0x142526551: mov r14, rbx
    r14 = v10115;

    // 0x142526587: mov r11, r12
    r11 = v9987;

    // 0x14252658a: xor r11, r10
    r11 = v10182;

    // 0x142526591: mov rcx, r11
    rcx = v10204;

    // 0x142526598: mov rbx, r11
    rbx = v10204;

    // 0x1425265c0: imul rdi, r15
    rdi = t109;

    // 0x1425265c4: sub rsi, rdi
    rsi = t110;

    // 0x1425265cb: add rdi, r10
    rdi = t111;

    // 0x1425265ec: xor r12, r9
    r12 = v10328;

    // 0x1425265f3: mov rcx, r12
    rcx = v10337;

    // 0x1425265fa: mov r11, r12
    r11 = v10337;

    // 0x142526601: shr r11, cl
    r11 = v10352;

    // 0x142526622: mov r11, r9
    r11 = v10401;

    // 0x14252662f: mov r10, r13
    r10 = v9455;

    // 0x142526632: xor r10, r9
    r10 = t112;

    // 0x142526635: imul r10, r9
    r10 = t113;

    // 0x142526639: mov rcx, r10
    rcx = v10416;

    // 0x14252663c: shr rcx, 0x3c
    rcx = t114;

    // 0x142526640: mov rax, r10
    rax = v10416;

    // 0x142526643: shr rax, 0x20
    rax = t115;

    // 0x142526647: shr rax, cl
    rax = t116;

    // 0x14252664d: mov r14, r11
    r14 = v10445;

    // 0x142526657: xor rax, r10
    rax = t117;

    // 0x14252665a: imul rax, r9
    rax = t118;

    // 0x142526668: mov r10, r13
    r10 = v9455;

    // 0x14252666b: xor r10, r9
    r10 = t119;

    // 0x14252666e: imul r10, r9
    r10 = t120;

    // 0x142526672: mov rcx, r10
    rcx = v10487;

    // 0x142526675: shr rcx, 0x3c
    rcx = t121;

    // 0x142526679: mov r11, r10
    r11 = v10487;

    // 0x14252667c: shr r11, 0x20
    r11 = t122;

    // 0x142526680: shr r11, cl
    r11 = t123;

    // 0x142526683: xor r11, r10
    r11 = t124;

    // 0x142526686: imul r11, r9
    r11 = t125;

    // 0x14252668a: xor r11, rax
    r11 = t126;

    // 0x142526697: xor r9, r11
    r9 = t127;

    // 0x1425266a4: mov r11, r13
    r11 = v9455;

    // 0x1425266ae: xor r11, r10
    r11 = t128;

    // 0x1425266b1: imul r11, r10
    r11 = t129;

    // 0x1425266b5: mov rcx, r11
    rcx = v10565;

    // 0x1425266b8: shr rcx, 0x3c
    rcx = t130;

    // 0x1425266bc: mov rbx, r11
    rbx = v10565;

    // 0x1425266bf: shr rbx, 0x20
    rbx = t131;

    // 0x1425266c3: shr rbx, cl
    rbx = t132;

    // 0x1425266c6: xor rbx, r11
    rbx = t133;

    // 0x1425266c9: imul rbx, r10
    rbx = t134;

    // 0x1425266cd: xor rbx, rax
    rbx = t135;

    // 0x1425266e1: xor rcx, rbx
    rcx = t136;

    // 0x1425266e6: or rcx, r9
    rcx = t137;

    // 0x1425266e9: sete bl
    rbx = t138;

    // 0x1425266f6: xor r13, r9
    r13 = t139;

    // 0x1425266f9: imul r13, r9
    r13 = t140;

    // 0x1425266fd: mov rcx, r13
    rcx = v10657;

    // 0x142526700: shr rcx, 0x3c
    rcx = t141;

    // 0x142526704: mov r11, r13
    r11 = v10657;

    // 0x142526707: shr r11, 0x20
    r11 = t142;

    // 0x14252670b: shr r11, cl
    r11 = t143;

    // 0x14252670e: xor r11, r13
    r11 = t144;

    // 0x142526711: imul r11, r9
    r11 = t145;

    // 0x142526715: xor r11, rax
    r11 = t146;

    // 0x14252672a: sete cl
    rcx = t147;

    // 0x14252672d: and ecx, ebx
    rcx = t148;

    // 0x14252673a: or r14, rcx
    r14 = v10719;

    // 0x142526744: mov r9, r14
    r9 = v10739;

    // 0x142526747: mov r15, qword ptr [rbp - 0xe8]
    r15 = v9974;

    // 0x14252674e: imul r9, r15
    r9 = t149;

    // 0x142526767: imul rdi, r15
    rdi = t150;

    // 0x142526775: mov rcx, r9
    rcx = v10761;

    // 0x142526778: imul rcx, r10
    rcx = t151;

    // 0x142526783: add rdi, rcx
    rdi = t152;

    // 0x14252678d: add rsi, rdi
    rsi = v10803;

    // 0x1425267a1: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9389;

    // 0x1425267a5: mov rcx, rdx
    rcx = v10843;

    // 0x1425267a8: and rcx, rax
    rcx = t153;

    // 0x1425267ab: lea rsi, [rdx + 0x1020]
    rsi = t154;

    // 0x1425267b2: and rsi, rax
    rsi = t155;

    // 0x1425267b5: shr rdx, 0x2a
    rdx = t156;

    // 0x1425267bc: adc edx, 0
    rdx = t157;

    // 0x1425267bf: shl rdx, 0x2a
    rdx = t158;

    // 0x1425267c3: or rdx, rsi
    rdx = t159;

    // 0x1425267ca: sub r10, rdx
    r10 = t160;

    // 0x1425267d8: sub rdx, r10
    rdx = t161;

    // 0x1425267df: mov r13, qword ptr [rbp - 0xd8]
    r13 = v9909;

    // 0x1425267f7: sete sil
    rsi = t162;

    // 0x1425267fe: adc sil, 0xff
    rsi = t162;

    // 0x142526806: mov rax, r13
    rax = v10943;

    // 0x142526813: mov r14, rdi
    r14 = v10997;

    // 0x142526816: xor r14, r9
    r14 = v11001;

    // 0x14252681d: mov rcx, r14
    rcx = v11012;

    // 0x142526824: mov r11, r14
    r11 = v11012;

    // 0x14252683f: mov r15, rdi
    r15 = v10997;

    // 0x142526842: xor r15, r14
    r15 = v11052;

    // 0x142526849: mov rcx, r15
    rcx = v11063;

    // 0x142526850: mov r9, r15
    r9 = v11063;

    // 0x14252686e: mov r12, rdi
    r12 = v10997;

    // 0x142526871: xor r12, r15
    r12 = v11110;

    // 0x142526878: mov rcx, r12
    rcx = v11121;

    // 0x14252687f: mov r14, r12
    r14 = v11121;

    // 0x1425268aa: xor rdi, r11
    rdi = v11177;

    // 0x1425268b1: mov rcx, rdi
    rcx = v11186;

    // 0x1425268b8: mov r15, rdi
    r15 = v11186;

    // 0x1425268e9: sub sil, bl
    rsi = t162;

    // 0x1425268ec: and sil, 4
    rsi = t162;

    // 0x1425268f0: shr sil, 2
    rsi = t162;

    // 0x14252692c: mov r12, rcx
    r12 = v11337;

    // 0x1425269a2: mov r15, rdx
    r15 = v11542;

    // 0x1425269ce: mov rdx, r15
    rdx = v11549;

    // 0x142526a07: mov r15, r10
    r15 = v11576;

    // 0x142526a14: mov rbx, qword ptr [rbp - 0x60]
    rbx = v9415;

    // 0x142526a22: mov rcx, r8
    rcx = v11519;

    // 0x142526a3f: mov rdi, rcx
    rdi = v11786;

    // 0x142526a42: mov rdx, rcx
    rdx = v11786;

    // 0x142526a4c: mov rcx, rdi
    rcx = v11806;

    // 0x142526a53: mov rax, rdi
    rax = v11806;

    // 0x142526a6e: mov rdi, rdx
    rdi = v11797;

    // 0x142526a78: mov rcx, rdi
    rcx = v11857;

    // 0x142526a7f: mov r8, rdi
    r8 = v11857;

    // 0x142526aaa: mov rdi, rdx
    rdi = v11797;

    // 0x142526abb: mov rcx, rdi
    rcx = v11935;

    // 0x142526ac2: mov r9, rdi
    r9 = v11935;

    // 0x142526aec: or rcx, rsi
    rcx = v11906;

    // 0x142526afc: mov rdi, rdx
    rdi = v11797;

    // 0x142526b06: mov rcx, rdi
    rcx = v12029;

    // 0x142526b0d: mov r9, rdi
    r9 = v12029;

    // 0x142526b3c: mov rax, qword ptr [rbp - 0x18]
    rax = v10903;

    // 0x142526b40: imul rax, rcx
    rax = v12108;

    // 0x142526b44: add rax, qword ptr [rbp - 0x10]
    rax = t163;

    // 0x142526b63: mov rcx, rax
    rcx = v12141;

    // 0x142526b66: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9883;

    // 0x142526b95: mov r10, rdx
    r10 = v12204;

    // 0x142526bac: mov rax, rcx
    rax = v12147;

    // 0x142526bf6: imul r10, qword ptr [rbp - 0x48]
    r10 = t164;

    // 0x142526c4d: mov rax, qword ptr [rbp - 0x38]
    rax = v11549;

    // 0x142526c7d: mov r9, qword ptr [rbp - 0x30]
    r9 = v12293;

    // 0x142526ced: mov r11, qword ptr [rbp - 0x60]
    r11 = v9415;

    // 0x142526d4e: mov rdi, r10
    rdi = v12896;

    // 0x142526d58: mov rcx, rdi
    rcx = v12914;

    // 0x142526d5f: mov rdx, rdi
    rdx = v12914;

    // 0x142526d73: mov r9, r10
    r9 = v12896;

    // 0x142526d7d: mov rcx, r9
    rcx = v12954;

    // 0x142526d84: mov rax, r9
    rax = v12954;

    // 0x142526db9: mov rdi, r10
    rdi = v12896;

    // 0x142526dc3: mov rcx, rdi
    rcx = v13035;

    // 0x142526dca: mov r8, rdi
    r8 = v13035;

    // 0x142526df8: mov rdi, r10
    rdi = v12896;

    // 0x142526e02: mov rcx, rdi
    rcx = v13105;

    // 0x142526e09: mov r8, rdi
    r8 = v13105;

    // 0x142526e39: mov rbx, qword ptr [rbp - 0x20]
    rbx = v12166;

    // 0x142526e3d: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v12216;

    // 0x142526e47: mov rsi, qword ptr [rbp - 0x88]
    rsi = v12355;

    // 0x142526e4e: sub rcx, rsi
    rcx = t165;

    // 0x142526e5b: add rdx, rcx
    rdx = t166;

    // 0x142526e64: mov r8, qword ptr [rbp - 0x10]
    r8 = v12246;

    // 0x142526e68: imul r8, rcx
    r8 = v13228;

    // 0x142526e6c: add rdx, r8
    rdx = t167;

    // 0x142526e73: add rsi, r8
    rsi = t168;

    // 0x142526e76: mov r12, qword ptr [rbp - 0x50]
    r12 = v9795;

    // 0x142526eb0: mov r9, qword ptr [rbp - 0x18]
    r9 = v12147;

    // 0x142526ec4: imul rdi, rcx
    rdi = v13319;

    // 0x142526ecb: mov r9, qword ptr [rbp - 0x48]
    r9 = v9742;

    // 0x142526ecf: imul rsi, r9
    rsi = t169;

    // 0x142526ed3: add r8, rsi
    r8 = t170;

    // 0x142526eda: sub rdx, rsi
    rdx = t171;

    // 0x142526ee7: add rcx, rdx
    rcx = t172;

    // 0x142526eea: add rcx, rdi
    rcx = t173;

    // 0x142526f33: add rdx, rsi
    rdx = v13447;

    // 0x142526f47: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9987;

    // 0x142526f4b: xor rsi, rdx
    rsi = v13478;

    // 0x142526f52: mov rcx, rsi
    rcx = v13489;

    // 0x142526f59: mov rdi, rsi
    rdi = v13489;

    // 0x142526f66: mov r8, rdi
    r8 = v13518;

    // 0x142526f73: mov r15, qword ptr [rbp - 0x98]
    r15 = v9455;

    // 0x142526f7a: mov rdi, r15
    rdi = v13529;

    // 0x142526f7d: xor rdi, rsi
    rdi = t174;

    // 0x142526f80: imul rdi, rsi
    rdi = t175;

    // 0x142526f84: mov rcx, rdi
    rcx = v13540;

    // 0x142526f87: shr rcx, 0x3c
    rcx = t176;

    // 0x142526f8b: mov rbx, rdi
    rbx = v13540;

    // 0x142526f8e: shr rbx, 0x20
    rbx = t177;

    // 0x142526f92: shr rbx, cl
    rbx = t178;

    // 0x142526fa7: xor rbx, rdi
    rbx = t179;

    // 0x142526faa: imul rbx, rsi
    rbx = t180;

    // 0x142526fae: xor rbx, qword ptr [rbp - 0xa0]
    rbx = t181;

    // 0x142526fd1: mov rcx, rbx
    rcx = v13602;

    // 0x142526fd4: sub rcx, rsi
    rcx = v13634;

    // 0x142526fe1: add rdx, rcx
    rdx = t182;

    // 0x142526fee: mov rbx, r15
    rbx = v13529;

    // 0x142526ff1: xor rbx, rdi
    rbx = t183;

    // 0x142526ff4: imul rbx, rdi
    rbx = t184;

    // 0x142526ff8: mov rcx, rbx
    rcx = v13665;

    // 0x142526ffb: shr rcx, 0x3c
    rcx = t185;

    // 0x142526fff: mov r8, rbx
    r8 = v13665;

    // 0x142527002: shr r8, 0x20
    r8 = t186;

    // 0x142527006: shr r8, cl
    r8 = t187;

    // 0x142527009: xor r8, rbx
    r8 = t188;

    // 0x14252700c: imul r8, rdi
    r8 = t189;

    // 0x142527010: xor r8, qword ptr [rbp - 0x68]
    r8 = t190;

    // 0x142527014: imul rdx, qword ptr [rbp - 0xf8]
    rdx = t191;

    // 0x14252701c: add rdx, rsi
    rdx = v13712;

    // 0x14252701f: sub r8, rdx
    r8 = t192;

    // 0x14252702c: add rdi, r8
    rdi = t193;

    // 0x14252702f: imul rdi, r9
    rdi = t194;

    // 0x142527033: add rdi, rdx
    rdi = t195;

    // 0x142527047: mov rcx, r10
    rcx = v13763;

    // 0x14252704e: mov rsi, r10
    rsi = v13763;

    // 0x142527062: mov r9, rsi
    r9 = v13803;

    // 0x14252707c: sub r14, rdi
    r14 = t196;

    // 0x14252708a: lea rdx, [rdi + r14]
    rdx = v13746;

    // 0x14252708e: sub r9, rdx
    r9 = t197;

    // 0x14252709b: mov r11, qword ptr [rbp - 0x10]
    r11 = v13258;

    // 0x14252709f: mov rbx, r11
    rbx = v13871;

    // 0x1425270a2: xor rbx, r10
    rbx = v13869;

    // 0x1425270a9: mov rcx, rbx
    rcx = v13882;

    // 0x1425270b0: mov r8, rbx
    r8 = v13882;

    // 0x1425270c4: add rsi, r9
    rsi = t198;

    // 0x1425270d8: mov rbx, r11
    rbx = v13871;

    // 0x1425270db: xor rbx, r10
    rbx = v13932;

    // 0x1425270e2: mov rcx, rbx
    rcx = v13943;

    // 0x1425270e9: mov r9, rbx
    r9 = v13943;

    // 0x142527107: mov rbx, r11
    rbx = v13871;

    // 0x14252710a: xor rbx, r10
    rbx = v13990;

    // 0x142527111: mov rcx, rbx
    rcx = v14001;

    // 0x142527118: mov r15, rbx
    r15 = v14001;

    // 0x14252711f: shr r15, cl
    r15 = v14016;

    // 0x142527146: mov rax, qword ptr [rbp - 0x18]
    rax = v13382;

    // 0x142527174: mov r10, r11
    r10 = v13871;

    // 0x142527177: xor r10, r8
    r10 = v14125;

    // 0x14252717e: mov rcx, r10
    rcx = v14136;

    // 0x142527185: mov r15, r10
    r15 = v14136;

    // 0x1425271bc: mov r15, r11
    r15 = v13871;

    // 0x1425271bf: xor r15, r10
    r15 = v14219;

    // 0x1425271c6: mov rcx, r15
    rcx = v14230;

    // 0x1425271cd: mov r8, r15
    r8 = v14230;

    // 0x1425271ea: sub r8, rdi
    r8 = t199;

    // 0x1425271ed: sub r8, r14
    r8 = v14297;

    // 0x1425271f0: sub r8, rsi
    r8 = v14305;

    // 0x1425271fd: mov r11, qword ptr [rbp - 0xd0]
    r11 = v11797;

    // 0x142527204: mov rbx, r11
    rbx = v14323;

    // 0x14252720e: mov rcx, rbx
    rcx = v14334;

    // 0x142527215: mov r13, rbx
    r13 = v14334;

    // 0x142527229: add rcx, r8
    rcx = t200;

    // 0x14252722c: mov r9, qword ptr [rbp - 0x40]
    r9 = v12090;

    // 0x14252724c: mov r8, r13
    r8 = v14404;

    // 0x14252724f: sub r8, rdx
    r8 = t201;

    // 0x142527256: sub r8, rsi
    r8 = v14424;

    // 0x142527259: sub r8, rcx
    r8 = v14436;

    // 0x142527266: add rdx, r8
    rdx = t202;

    // 0x142527269: add rdi, qword ptr [rbp - 0x108]
    rdi = t203;

    // 0x142527270: add rdi, r14
    rdi = v14462;

    // 0x142527273: add rdi, rsi
    rdi = v14470;

    // 0x142527276: add rdi, rcx
    rdi = v14478;

    // 0x142527283: add rax, rdi
    rax = t204;

    // 0x14252728a: add rax, rdx
    rax = v14496;

    // 0x142527291: mov rax, qword ptr [rbp - 0x60]
    rax = v9415;

    // 0x14252729d: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9987;

    // 0x1425272a4: mov r9, qword ptr [rbp - 0xc0]
    r9 = v9857;

    // 0x1425272ab: sub rsi, r9
    rsi = t205;

    // 0x1425272ae: imul rsi, qword ptr [rbp - 0x48]
    rsi = t206;

    // 0x1425272b3: lea r13, [rsi + r9]
    r13 = t207;

    // 0x1425272b7: mov rdi, qword ptr [rbp - 0x10]
    rdi = v13258;

    // 0x1425272bb: sub rdi, r13
    rdi = t208;

    // 0x1425272c3: add r13, rdi
    r13 = v14569;

    // 0x1425272fe: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v11419;

    // 0x142527312: mov r8, qword ptr [rbp - 0x128]
    r8 = v11369;

    // 0x14252731c: mov r10, rcx
    r10 = v14696;

    // 0x14252731f: add r8, rdx
    r8 = v14687;

    // 0x142527322: mov rbx, qword ptr [rbp - 0x30]
    rbx = v12293;

    // 0x142527329: lea r15, [r8 + rcx]
    r15 = v14705;

    // 0x14252732d: sub r15, r10
    r15 = v14717;

    // 0x142527330: mov rax, r8
    rax = v14705;

    // 0x142527333: sub rax, r10
    rax = v14727;

    // 0x142527346: mov rbx, r15
    rbx = v14719;

    // 0x142527349: sub rbx, r11
    rbx = v14770;

    // 0x142527381: or rbx, rax
    rbx = v14867;

    // 0x14252738e: mov r10, rbx
    r10 = v14874;

    // 0x142527398: mov rcx, r10
    rcx = v14892;

    // 0x14252739f: mov rax, r10
    rax = v14892;

    // 0x1425273a9: mov rcx, qword ptr [rbp - 0x78]
    rcx = v13345;

    // 0x1425273ad: mov rdx, qword ptr [rbp - 0x118]
    rdx = v13459;

    // 0x1425273b4: mov r11, qword ptr [rbp - 0x18]
    r11 = v14068;

    // 0x1425273cd: mov r14, rbx
    r14 = v14874;

    // 0x1425273d7: mov rcx, r14
    rcx = v14960;

    // 0x1425273de: mov r15, r14
    r15 = v14960;

    // 0x142527411: mov r10, rcx
    r10 = v15018;

    // 0x14252741e: mov rax, qword ptr [rbp - 0x130]
    rax = v12128;

    // 0x142527431: add rcx, r10
    rcx = v15053;

    // 0x14252743b: add rcx, r12
    rcx = v14657;

    // 0x14252743e: add rax, rax
    rax = v15078;

    // 0x142527441: mov r10, rcx
    r10 = v15087;

    // 0x142527444: sub r10, rax
    r10 = v15103;

    // 0x14252745c: or r10, rax
    r10 = v15153;

    // 0x142527471: add rdi, rsi
    rdi = v14565;

    // 0x142527474: neg rdi
    rdi = t209;

    // 0x142527477: mov rsi, rdi
    rsi = v15183;

    // 0x14252747a: sub rsi, r9
    rsi = t210;

    // 0x14252747d: add rsi, rcx
    rsi = t211;

    // 0x142527480: mov r11, qword ptr [rbp - 0x68]
    r11 = v14083;

    // 0x142527488: add r13, rsi
    r13 = v14585;

    // 0x14252748b: sub rdi, rsi
    rdi = v15183;

    // 0x14252748e: mov rcx, r9
    rcx = v14555;

    // 0x142527491: imul rcx, rax
    rcx = t212;

    // 0x142527495: add rcx, rdi
    rcx = t213;

    // 0x142527498: mov r9, qword ptr [rbp - 0x38]
    r9 = v14261;

    // 0x1425274a0: add r13, rdi
    r13 = v15215;

    // 0x1425274a3: sub rcx, rdi
    rcx = v15237;

    // 0x1425274a6: mov r14, qword ptr [rbp - 0x40]
    r14 = v14375;

    // 0x1425274ae: add rcx, r13
    rcx = v15251;

    // 0x1425274c6: mov rdi, qword ptr [rbp - 0x140]
    rdi = v9870;

    // 0x1425274cd: imul rsi, rdi
    rsi = t214;

    // 0x1425274d1: mov r8, qword ptr [rbp - 0xe0]
    r8 = v10739;

    // 0x1425274d8: mov rcx, r8
    rcx = v15302;

    // 0x1425274db: imul rcx, rdi
    rcx = t215;

    // 0x1425274e9: mov rax, rcx
    rax = v15306;

    // 0x1425274ec: imul rax, r10
    rax = t216;

    // 0x1425274f0: add rax, rsi
    rax = t217;

    // 0x1425274f3: imul rcx, rdx
    rcx = t218;

    // 0x1425274fb: imul rdx, rdi
    rdx = t219;

    // 0x1425274ff: add rdx, rcx
    rdx = t220;

    // 0x142527502: mov rsi, qword ptr [rbp - 0x10]
    rsi = v13258;

    // 0x142527506: add rsi, rdx
    rsi = v15336;

    // 0x142527509: add rdx, qword ptr [rbp - 0x148]
    rdx = t221;

    // 0x142527510: imul rdi, r10
    rdi = t222;

    // 0x142527514: imul rsi, qword ptr [rbp - 0x48]
    rsi = t223;

    // 0x142527519: sub rcx, rsi
    rcx = t224;

    // 0x14252751c: add rcx, rdi
    rcx = t225;

    // 0x14252751f: sub rdx, rsi
    rdx = t226;

    // 0x142527522: add rsi, rax
    rsi = t227;

    // 0x14252752a: sub rcx, rdx
    rcx = v15378;

    // 0x14252752d: add rsi, rdx
    rsi = v15394;

    // 0x142527530: mov r13, r14
    r13 = v15267;

    // 0x142527533: or r13, r11
    r13 = v15209;

    // 0x142527536: or r13, r9
    r13 = v15245;

    // 0x142527541: add rsi, rcx
    rsi = v15414;

    // 0x142527556: mov r11, qword ptr [rbp - 0x150]
    r11 = v9896;

    // 0x14252755d: imul rdx, r11
    rdx = t228;

    // 0x142527561: mov rsi, r8
    rsi = v15302;

    // 0x142527564: imul rsi, r11
    rsi = t229;

    // 0x142527572: mov rdi, rsi
    rdi = v15484;

    // 0x142527575: imul rdi, r15
    rdi = t230;

    // 0x142527579: add rdi, rdx
    rdi = t231;

    // 0x142527580: imul rdx, r11
    rdx = t232;

    // 0x142527584: mov r8, qword ptr [rbp - 0x58]
    r8 = v9987;

    // 0x142527588: mov r10, r8
    r10 = v15510;

    // 0x1425275a9: and rcx, r9
    rcx = v15534;

    // 0x1425275bd: mov rcx, r8
    rcx = v15568;

    // 0x1425275d0: imul rsi, r8
    rsi = t233;

    // 0x1425275d4: add rcx, rdx
    rcx = v15506;

    // 0x1425275db: add rcx, rax
    rcx = v15607;

    // 0x1425275de: imul r11, r15
    r11 = t234;

    // 0x1425275e2: add rcx, rsi
    rcx = t235;

    // 0x1425275e5: add r11, rsi
    r11 = t236;

    // 0x1425275e8: mov r15, qword ptr [rbp - 0x48]
    r15 = v9742;

    // 0x1425275ec: imul rcx, r15
    rcx = t237;

    // 0x1425275f0: add rdi, rcx
    rdi = t238;

    // 0x1425275f3: sub r11, rcx
    r11 = t239;

    // 0x1425275f6: mov r10, qword ptr [rbp - 0x20]
    r10 = v13842;

    // 0x1425275fa: or r13, r10
    r13 = v15672;

    // 0x142527605: add r11, rdi
    r11 = v15656;

    // 0x142527608: mov rdi, r11
    rdi = v15696;

    // 0x142527615: mov r8, qword ptr [rbp - 0xd8]
    r8 = v9909;

    // 0x142527620: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10739;

    // 0x142527639: add r14, rax
    r14 = v15710;

    // 0x142527654: mov rdx, r8
    rdx = v15708;

    // 0x142527665: mov r9, qword ptr [rbp - 0x60]
    r9 = v9415;

    // 0x14252766c: add rax, rdx
    rax = v15752;

    // 0x14252767c: mov rax, qword ptr [rbp - 0x90]
    rax = v14637;

    // 0x142527692: mov r11, rax
    r11 = v15801;

    // 0x1425276a3: add rcx, r12
    rcx = v15769;

    // 0x1425276a6: imul rcx, r15
    rcx = t240;

    // 0x1425276aa: sub r12, rcx
    r12 = t241;

    // 0x1425276ad: add rdx, r12
    rdx = v15829;

    // 0x1425276b0: add rbx, rdx
    rbx = t242;

    // 0x1425276b3: add rax, rdx
    rax = t243;

    // 0x1425276cb: add rsi, r12
    rsi = v15829;

    // 0x1425276ce: add rdx, r12
    rdx = v15829;

    // 0x1425276d1: add rcx, r14
    rcx = v15825;

    // 0x1425276d8: sub rax, rbx
    rax = v15853;

    // 0x1425276db: sub rsi, rbx
    rsi = v15878;

    // 0x1425276de: sub rdx, rbx
    rdx = v15886;

    // 0x1425276e1: add rcx, rbx
    rcx = v15894;

    // 0x1425276e4: mov rbx, qword ptr [rbp - 0x68]
    rbx = v14083;

    // 0x1425276ec: sub rsi, rax
    rsi = v15914;

    // 0x1425276ef: sub rdx, rax
    rdx = v15922;

    // 0x1425276f2: add rcx, rax
    rcx = v15930;

    // 0x1425276fa: sub rdx, rsi
    rdx = v15952;

    // 0x1425276fd: add rcx, rsi
    rcx = v15960;

    // 0x142527700: mov rsi, qword ptr [rbp - 0x40]
    rsi = v14375;

    // 0x142527708: add rcx, rdx
    rcx = v15980;

    // 0x14252770b: mov rax, qword ptr [rbp - 0x80]
    rax = v14199;

    // 0x142527716: mov r13, qword ptr [rbp - 0x138]
    r13 = v8766;

    // 0x14252771d: mov rax, qword ptr [rbp - 0x50]
    rax = v14508;

    // 0x142527725: mov rax, qword ptr [rbp - 0xc0]
    rax = v15273;

    // 0x142527730: mov rax, qword ptr [rbp - 0x10]
    rax = v15453;

    // 0x142527746: setne al
    rax = t244;

    // 0x142527749: or al, byte ptr [rbp - 2]
    rax = t244;

    // 0x14252775d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v9935;

    // 0x142527764: imul rcx, rdx
    rcx = t245;

    // 0x14252776c: add rcx, rdx
    rcx = v16101;

    // 0x142527783: mov r14, qword ptr [rbp - 0x100]
    r14 = v9402;

    // 0x14252778a: mov rcx, r14
    rcx = v16139;

    // 0x14252778d: mov r12, qword ptr [rbp - 0x180]
    r12 = v9948;

    // 0x142527794: sub rcx, r12
    rcx = v16141;

    // 0x1425277a7: mov rcx, qword ptr [rbp - 0x30]
    rcx = v14805;

    // 0x1425277b9: mov rax, qword ptr [rbp - 0xb0]
    rax = v14729;

    // 0x1425277c3: or rax, rcx
    rax = v16184;

    // 0x1425277ca: add r12, rsi
    r12 = v16198;

    // 0x1425277d7: mov rdi, r14
    rdi = v16139;

    // 0x1425277de: sub rdi, r12
    rdi = v16214;

    // 0x1425277eb: mov r10, rax
    r10 = v16191;

    // 0x1425277f5: mov rcx, r10
    rcx = v16237;

    // 0x1425277fc: mov rdx, r10
    rdx = v16237;

    // 0x14252782b: mov rcx, rax
    rcx = v16296;

    // 0x142527832: mov r9, rax
    r9 = v16296;

    // 0x142527860: mov rdx, rcx
    rdx = v16354;

    // 0x142527871: add rsi, r8
    rsi = v16380;

    // 0x142527877: mov r15, qword ptr [rbp - 0x38]
    r15 = v14261;

    // 0x142527883: add r9, rsi
    r9 = v16402;

    // 0x142527886: mov r10, r14
    r10 = v16139;

    // 0x14252789b: or rcx, rdi
    rcx = v16373;

    // 0x1425278ac: sub rcx, r12
    rcx = v16464;

    // 0x1425278af: sub rcx, r8
    rcx = v16468;

    // 0x1425278b2: sub rcx, rsi
    rcx = v16476;

    // 0x1425278b5: mov r10, qword ptr [rbp - 0x40]
    r10 = v14375;

    // 0x1425278bd: add rcx, r9
    rcx = v16408;

    // 0x1425278e0: add rcx, rax
    rcx = v16523;

    // 0x1425278e3: imul rcx, qword ptr [rbp - 0x188]
    rcx = t246;

    // 0x1425278ff: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9974;

    // 0x142527906: imul rax, rsi
    rax = t247;

    // 0x14252790a: mov rdx, qword ptr [rbp - 0x158]
    rdx = v10761;

    // 0x14252791b: imul rdx, r8
    rdx = t248;

    // 0x14252791f: add rdx, rax
    rdx = t249;

    // 0x142527922: mov rax, qword ptr [rbp - 0x60]
    rax = v9415;

    // 0x14252792a: mov rcx, rax
    rcx = v16588;

    // 0x14252792d: mov rax, rsi
    rax = v16557;

    // 0x142527930: mov rdi, rsi
    rdi = v16557;

    // 0x142527933: and rax, 0xffffffffffffff00
    rax = t250;

    // 0x14252793c: add rcx, rax
    rcx = t251;

    // 0x14252793f: add rcx, qword ptr [rbp - 0x160]
    rcx = t252;

    // 0x142527946: imul rdi, r8
    rdi = t253;

    // 0x14252794a: mov rax, qword ptr [rbp - 0x168]
    rax = v10822;

    // 0x142527951: mov r9, qword ptr [rbp - 0x48]
    r9 = v9742;

    // 0x142527955: imul rax, r9
    rax = t254;

    // 0x142527959: mov rsi, qword ptr [rbp - 0x170]
    rsi = v10788;

    // 0x142527960: sub rsi, rax
    rsi = t255;

    // 0x142527963: add rsi, rdi
    rsi = t256;

    // 0x142527966: sub rcx, rax
    rcx = t257;

    // 0x142527969: mov r11, qword ptr [rbp - 0x20]
    r11 = v13842;

    // 0x142527971: sub rsi, rcx
    rsi = v16649;

    // 0x142527979: add rax, rdx
    rax = t258;

    // 0x14252797c: add rax, rcx
    rax = v16683;

    // 0x14252797f: add rax, rsi
    rax = v16691;

    // 0x14252799a: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v10445;

    // 0x1425279a5: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v13602;

    // 0x1425279ac: sub rdx, rcx
    rdx = v16734;

    // 0x1425279b9: add rax, rdx
    rax = t259;

    // 0x1425279bc: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10719;

    // 0x1425279c3: imul rax, rdi
    rax = t260;

    // 0x1425279c7: add rax, rcx
    rax = v16756;

    // 0x1425279ca: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13803;

    // 0x1425279d1: sub rdx, rax
    rdx = t261;

    // 0x1425279de: add rcx, rdx
    rcx = t262;

    // 0x1425279e1: mov r12, rbx
    r12 = v15938;

    // 0x1425279e8: mov rdx, qword ptr [rbp - 0x98]
    rdx = v14404;

    // 0x1425279ef: sub rdx, rax
    rdx = t263;

    // 0x1425279f2: sub rdx, rcx
    rdx = v16796;

    // 0x1425279f5: mov r8, rdx
    r8 = v16804;

    // 0x142527a02: add rdx, r8
    rdx = t264;

    // 0x142527a05: add rax, qword ptr [rbp - 0x108]
    rax = t265;

    // 0x142527a10: mov rbx, r10
    rbx = v16492;

    // 0x142527a13: add rax, rcx
    rax = v16824;

    // 0x142527a20: add rcx, rax
    rcx = t266;

    // 0x142527a23: add rcx, rdx
    rcx = v16848;

    // 0x142527a53: add rdx, rcx
    rdx = v16887;

    // 0x142527a56: imul rdx, rdi
    rdx = t267;

    // 0x142527a5a: sub rcx, rdx
    rcx = t268;

    // 0x142527a67: add rsi, rcx
    rsi = t269;

    // 0x142527a6a: imul rsi, r9
    rsi = t270;

    // 0x142527a6e: sub rcx, rsi
    rcx = t271;

    // 0x142527a7b: add rdi, rcx
    rdi = t272;

    // 0x142527a82: sub rcx, rdi
    rcx = v16923;

    // 0x142527a8f: lea r9, [rcx + r8]
    r9 = t273;

    // 0x142527a97: sub rcx, r9
    rcx = v16945;

    // 0x142527aa4: add r10, rcx
    r10 = t274;

    // 0x142527aab: sub rcx, r10
    rcx = v16961;

    // 0x142527aae: add rcx, r8
    rcx = t275;

    // 0x142527ab5: add rax, r14
    rax = v16139;

    // 0x142527ab8: add rax, rdx
    rax = t276;

    // 0x142527abb: add rax, rsi
    rax = t277;

    // 0x142527abe: add rax, rdi
    rax = v17019;

    // 0x142527ac1: add rax, r9
    rax = v17027;

    // 0x142527ac4: add rax, r10
    rax = v17035;

    // 0x142527ac7: add rax, rcx
    rax = v17043;

    // 0x142527aca: add rax, qword ptr [rbp - 0x50]
    rax = t278;

    // 0x142527ad8: add rcx, rax
    rcx = t279;

    // 0x142527adb: mov r12, r13
    r12 = v16011;

    // 0x142527ae5: pop rbp
    rbp = v9362;

    // 0x140396990: mov rsp, r12
    rsp = v17077;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16026;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v16039;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8229;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8242;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v15704;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v15994;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v16111;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v16498;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8697;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v16533;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v16699;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v17111;

    // 0x14014ff7b: mov rax, rcx
    rax = v17105;

    // 0x14014ff88: mov r10, rsi
    r10 = v17239;

    // 0x14014ff8b: imul r10, r8
    r10 = t280;

    // 0x14014ff8f: mov rbx, r10
    rbx = v17247;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t281;

    // 0x14014ff96: mov rcx, r10
    rcx = v17247;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t282;

    // 0x14014ff9d: shr rbx, cl
    rbx = t283;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v17161;

    // 0x14014ffa3: xor rbx, r10
    rbx = t284;

    // 0x14014ffa6: imul rbx, r8
    rbx = t285;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t286;

    // 0x14014ffad: shl rax, 0x30
    rax = t287;

    // 0x14014ffb1: or rax, r9
    rax = t288;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t289;

    // 0x14014ffc9: neg rcx
    rcx = t290;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t291;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t292;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t293;

    // 0x14014fff8: imul rdx, rbx
    rdx = t294;

    // 0x140150003: sub r9, rdx
    r9 = t295;

    // 0x140150006: mov rdx, rax
    rdx = v17303;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t296;
    *(uint8_t*)0x7fff001fee4e = t297;
    *(uint8_t*)0x7fff001fee4d = t298;
    *(uint8_t*)0x7fff001fee4c = t299;
    *(uint8_t*)0x7fff001fee4b = t300;
    *(uint8_t*)0x7fff001fee4a = t301;
    *(uint8_t*)0x7fff001fee49 = t302;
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
    *(uint8_t*)0x7fff001fee77 = t303;
    *(uint8_t*)0x7fff001fee76 = t304;
    *(uint8_t*)0x7fff001fee75 = t305;
    *(uint8_t*)0x7fff001fee74 = t306;
    *(uint8_t*)0x7fff001fee73 = t307;
    *(uint8_t*)0x7fff001fee72 = t308;
    *(uint8_t*)0x7fff001fee71 = t309;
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
    *(uint8_t*)0x7fff001fee97 = t310;
    *(uint8_t*)0x7fff001fee96 = t311;
    *(uint8_t*)0x7fff001fee95 = t312;
    *(uint8_t*)0x7fff001fee94 = t313;
    *(uint8_t*)0x7fff001fee93 = t314;
    *(uint8_t*)0x7fff001fee92 = t315;
    *(uint8_t*)0x7fff001fee91 = t316;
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
    *(uint8_t*)0x7fff001feecf = t317;
    *(uint8_t*)0x7fff001feece = t318;
    *(uint8_t*)0x7fff001feecd = t319;
    *(uint8_t*)0x7fff001feecc = t320;
    *(uint8_t*)0x7fff001feecb = t321;
    *(uint8_t*)0x7fff001feeca = t322;
    *(uint8_t*)0x7fff001feec9 = t323;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t324;
    *(uint8_t*)0x7fff001fee26 = t325;
    *(uint8_t*)0x7fff001fee25 = t326;
    *(uint8_t*)0x7fff001fee24 = t327;
    *(uint8_t*)0x7fff001fee23 = t328;
    *(uint8_t*)0x7fff001fee22 = t329;
    *(uint8_t*)0x7fff001fee21 = t330;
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
    *(uint8_t*)0x7fff001fef2f = t331;
    *(uint8_t*)0x7fff001fef2e = t332;
    *(uint8_t*)0x7fff001fef2d = t333;
    *(uint8_t*)0x7fff001fef2c = t334;
    *(uint8_t*)0x7fff001fef2b = t335;
    *(uint8_t*)0x7fff001fef2a = t336;
    *(uint8_t*)0x7fff001fef29 = t337;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t338;
    *(uint8_t*)0x7fff001fef3e = t339;
    *(uint8_t*)0x7fff001fef3d = t340;
    *(uint8_t*)0x7fff001fef3c = t341;
    *(uint8_t*)0x7fff001fef3b = t342;
    *(uint8_t*)0x7fff001fef3a = t343;
    *(uint8_t*)0x7fff001fef39 = t344;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t345;
    *(uint8_t*)0x7fff001fef46 = t346;
    *(uint8_t*)0x7fff001fef45 = t347;
    *(uint8_t*)0x7fff001fef44 = t348;
    *(uint8_t*)0x7fff001fef43 = t349;
    *(uint8_t*)0x7fff001fef42 = t350;
    *(uint8_t*)0x7fff001fef41 = t351;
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
    *(uint8_t*)0x7fff001fef67 = t352;
    *(uint8_t*)0x7fff001fef66 = t353;
    *(uint8_t*)0x7fff001fef65 = t354;
    *(uint8_t*)0x7fff001fef64 = t355;
    *(uint8_t*)0x7fff001fef63 = t356;
    *(uint8_t*)0x7fff001fef62 = t357;
    *(uint8_t*)0x7fff001fef61 = t358;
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
    *(uint8_t*)0x7fff001fef97 = t359;
    *(uint8_t*)0x7fff001fef96 = t360;
    *(uint8_t*)0x7fff001fef95 = t361;
    *(uint8_t*)0x7fff001fef94 = t362;
    *(uint8_t*)0x7fff001fef93 = t363;
    *(uint8_t*)0x7fff001fef92 = t364;
    *(uint8_t*)0x7fff001fef91 = t365;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t366;
    *(uint8_t*)0x7fff001fef9e = t367;
    *(uint8_t*)0x7fff001fef9d = t368;
    *(uint8_t*)0x7fff001fef9c = t369;
    *(uint8_t*)0x7fff001fef9b = t370;
    *(uint8_t*)0x7fff001fef9a = t371;
    *(uint8_t*)0x7fff001fef99 = t372;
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
    *(uint8_t*)0x7fff001fefb7 = t373;
    *(uint8_t*)0x7fff001fefb6 = t374;
    *(uint8_t*)0x7fff001fefb5 = t375;
    *(uint8_t*)0x7fff001fefb4 = t376;
    *(uint8_t*)0x7fff001fefb3 = t377;
    *(uint8_t*)0x7fff001fefb2 = t378;
    *(uint8_t*)0x7fff001fefb1 = t379;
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

    // 0x140490ebc: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1419a68b1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1419a68c2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141c73fe5: push rbp
    *(uint8_t*)0x7fff001fee37 = t352;
    *(uint8_t*)0x7fff001fee36 = t353;
    *(uint8_t*)0x7fff001fee35 = t354;
    *(uint8_t*)0x7fff001fee34 = t355;
    *(uint8_t*)0x7fff001fee33 = t356;
    *(uint8_t*)0x7fff001fee32 = t357;
    *(uint8_t*)0x7fff001fee31 = t358;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141c7401c: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x141c74020: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v2809;

    // 0x141c74040: cmp r10, rax
    *(bytes<0>*)<sym> = 0x279c6fac123a5285;

    // 0x141c74046: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v2874;

    // 0x141c74059: cmp r10, rax
    *(bytes<0>*)<sym> = 0x279c6fac123a5286;

    // 0x141c7405f: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v2904;

    // 0x141c7406f: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7158cc1a20a38658;

    // 0x141c74076: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2934;

    // 0x141c74084: cmp r10, rax
    *(bytes<0>*)<sym> = 0x7158cc1a20a38657;

    // 0x141c74087: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0b = 0x36;
    *(uint8_t*)0x7fff001fee0a = 0x5b;
    *(uint8_t*)0x7fff001fee09 = 0xdb;
    *(uint64_t*)0x7fff001fee08 = v2796;

    // 0x141c74093: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v2977;

    // 0x141c7409e: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v2794;

    // 0x141c740de: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v3062;

    // 0x141c7411c: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3119;

    // 0x141c741d5: mov dword ptr [rbp - 0x2c], edx
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x141c74211: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x6446659b13ded06e;

    // 0x141c74214: mov qword ptr [rbp - 0x168], r8
    *(uint64_t*)0x7fff001fecc8 = v3282;

    // 0x141c7421e: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6b = 0x3d;
    *(uint8_t*)0x7fff001fed6a = 0xfa;
    *(uint8_t*)0x7fff001fed69 = 0x8a;
    *(uint64_t*)0x7fff001fed68 = v3431;

    // 0x141c74229: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t380;
    *(uint8_t*)0x7fff001fedd6 = t381;
    *(uint8_t*)0x7fff001fedd5 = t382;
    *(uint8_t*)0x7fff001fedd4 = t383;
    *(uint8_t*)0x7fff001fedd3 = t384;
    *(uint8_t*)0x7fff001fedd2 = t385;
    *(uint8_t*)0x7fff001fedd1 = t386;
    *(uint64_t*)0x7fff001fedd0 = v3444;

    // 0x141c74231: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t387;
    *(uint8_t*)0x7fff001fedce = t388;
    *(uint8_t*)0x7fff001fedcd = t389;
    *(uint8_t*)0x7fff001fedcc = t390;
    *(uint8_t*)0x7fff001fedcb = t391;
    *(uint8_t*)0x7fff001fedca = t392;
    *(uint8_t*)0x7fff001fedc9 = t393;
    *(uint64_t*)0x7fff001fedc8 = v3457;

    // 0x141c74239: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v3470;

    // 0x141c74244: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t394;
    *(uint8_t*)0x7fff001fedbe = t395;
    *(uint8_t*)0x7fff001fedbd = t396;
    *(uint8_t*)0x7fff001fedbc = t397;
    *(uint8_t*)0x7fff001fedbb = t398;
    *(uint8_t*)0x7fff001fedba = t399;
    *(uint8_t*)0x7fff001fedb9 = t400;
    *(uint64_t*)0x7fff001fedb8 = v3483;

    // 0x141c7424f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t401;
    *(uint8_t*)0x7fff001fece6 = t402;
    *(uint8_t*)0x7fff001fece5 = t403;
    *(uint8_t*)0x7fff001fece4 = t404;
    *(uint8_t*)0x7fff001fece3 = t405;
    *(uint8_t*)0x7fff001fece2 = t406;
    *(uint8_t*)0x7fff001fece1 = t407;
    *(uint64_t*)0x7fff001fece0 = v3496;

    // 0x141c7425d: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t408;
    *(uint8_t*)0x7fff001fed86 = t409;
    *(uint8_t*)0x7fff001fed85 = t410;
    *(uint8_t*)0x7fff001fed84 = t411;
    *(uint8_t*)0x7fff001fed83 = t412;
    *(uint8_t*)0x7fff001fed82 = t413;
    *(uint8_t*)0x7fff001fed81 = t414;
    *(uint64_t*)0x7fff001fed80 = v3509;

    // 0x141c7426b: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v3522;

    // 0x141c74279: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = t415;
    *(uint8_t*)0x7fff001fecc6 = t416;
    *(uint8_t*)0x7fff001fecc5 = t417;
    *(uint8_t*)0x7fff001fecc4 = t418;
    *(uint8_t*)0x7fff001fecc3 = t419;
    *(uint8_t*)0x7fff001fecc2 = t420;
    *(uint8_t*)0x7fff001fecc1 = t421;
    *(uint64_t*)0x7fff001fecc0 = v3535;

    // 0x141c74287: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t422;
    *(uint8_t*)0x7fff001fed96 = t423;
    *(uint8_t*)0x7fff001fed95 = t424;
    *(uint8_t*)0x7fff001fed94 = t425;
    *(uint8_t*)0x7fff001fed93 = t426;
    *(uint8_t*)0x7fff001fed92 = t427;
    *(uint8_t*)0x7fff001fed91 = t428;
    *(uint64_t*)0x7fff001fed90 = v3548;

    // 0x141c74295: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t429;
    *(uint8_t*)0x7fff001fed76 = t430;
    *(uint8_t*)0x7fff001fed75 = t431;
    *(uint8_t*)0x7fff001fed74 = t432;
    *(uint8_t*)0x7fff001fed73 = t433;
    *(uint8_t*)0x7fff001fed72 = t434;
    *(uint8_t*)0x7fff001fed71 = t435;
    *(uint64_t*)0x7fff001fed70 = v3561;

    // 0x141c742b2: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3580;

    // 0x141c742bc: mov dword ptr [rbp - 0x20], r12d
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x141c742de: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c742f1: mov qword ptr [rbp - 0x160], r10
    *(uint64_t*)0x7fff001fecd0 = v3142;

    // 0x141c742ff: cmp edx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74332: test r13d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74343: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74350: test edi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c743e8: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74427: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74467: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74472: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v4191;

    // 0x141c7447d: mov dword ptr [rbp - 0x84], ecx
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x141c744c8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4295;

    // 0x141c74572: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v4222;

    // 0x141c745ea: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4650;

    // 0x141c746d8: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t436;
    *(uint8_t*)0x7fff001fecee = t437;
    *(uint8_t*)0x7fff001feced = t438;
    *(uint8_t*)0x7fff001fecec = t439;
    *(uint8_t*)0x7fff001feceb = t440;
    *(uint8_t*)0x7fff001fecea = t441;
    *(uint8_t*)0x7fff001fece9 = t442;
    *(uint64_t*)0x7fff001fece8 = v4899;

    // 0x141c746e2: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t443;
    *(uint8_t*)0x7fff001fecf6 = t444;
    *(uint8_t*)0x7fff001fecf5 = t445;
    *(uint8_t*)0x7fff001fecf4 = t446;
    *(uint8_t*)0x7fff001fecf3 = t447;
    *(uint8_t*)0x7fff001fecf2 = t448;
    *(uint8_t*)0x7fff001fecf1 = t449;
    *(uint64_t*)0x7fff001fecf0 = v4914;

    // 0x141c74732: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xc1ba9b14326c19e1;

    // 0x141c7474d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v5035;

    // 0x141c7475c: mov qword ptr [rbp - 0x120], r13
    *(uint64_t*)0x7fff001fed10 = v5065;

    // 0x141c7478f: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v5029;

    // 0x141c747a0: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v5082;

    // 0x141c747ad: test r11d, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c747b6: cmp r11d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c747e6: cmp edi, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c747f2: test r10d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74808: test edi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74867: mov qword ptr [rcx + r12], r8
    *(uint64_t*)0x7fff001fedb0 = v5462;

    // 0x141c748d0: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v5590;

    // 0x141c748f9: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v5641;

    // 0x141c74943: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v5728;

    // 0x141c7498c: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74993: mov qword ptr [rbp - 0xf8], rsi
    *(uint64_t*)0x7fff001fed38 = v5830;

    // 0x141c749a5: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5847;

    // 0x141c749f5: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v5934;

    // 0x141c74a89: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v6108;

    // 0x141c74ae6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x5146bb29793ab24;

    // 0x141c74b1c: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6279;

    // 0x141c74b2d: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v6308;

    // 0x141c74b79: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v6403;

    // 0x141c74ba1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v6456;

    // 0x141c74cfb: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v6862;

    // 0x141c74d42: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v6970;

    // 0x141c74dc8: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v6809;

    // 0x141c74dd9: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7140;

    // 0x141c74ddd: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v6780;

    // 0x141c74dff: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t450;
    *(uint8_t*)0x7fff001fed56 = t451;
    *(uint8_t*)0x7fff001fed55 = t452;
    *(uint8_t*)0x7fff001fed54 = t453;
    *(uint8_t*)0x7fff001fed53 = t454;
    *(uint8_t*)0x7fff001fed52 = t455;
    *(uint8_t*)0x7fff001fed51 = t456;
    *(uint64_t*)0x7fff001fed50 = v7195;

    // 0x141c74e47: mov ecx, r8d
    *(bytes<0>*)<sym> = t457;

    // 0x141c74e4f: and ecx, edi
    *(bytes<0>*)<sym> = t458;

    // 0x141c74e51: lea eax, [r8 + 0x10]
    *(bytes<0>*)<sym> = t459;

    // 0x141c74e55: and eax, edi
    *(bytes<0>*)<sym> = t460;

    // 0x141c74e5e: mov esi, edx
    *(bytes<0>*)<sym> = t461;

    // 0x141c74e60: and esi, edi
    *(bytes<0>*)<sym> = t462;

    // 0x141c74e62: cmp eax, ecx
    *(bytes<0>*)<sym> = t463;

    // 0x141c74e64: adc edx, 0
    *(bytes<0>*)<sym> = t464;

    // 0x141c74e67: and edi, edx
    *(bytes<0>*)<sym> = t465;

    // 0x141c74e74: cmp edi, esi
    *(bytes<0>*)<sym> = t466;

    // 0x141c74e88: movzx ecx, r8w
    *(bytes<0>*)<sym> = t467;
    *(bytes<0>*)<sym> = t468;

    // 0x141c74ec8: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v7443;

    // 0x141c74ed3: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7488;

    // 0x141c74ee2: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t469;
    *(uint8_t*)0x7fff001fed5e = t470;
    *(uint8_t*)0x7fff001fed5d = t471;
    *(uint8_t*)0x7fff001fed5c = t472;
    *(uint8_t*)0x7fff001fed5b = t473;
    *(uint8_t*)0x7fff001fed5a = t474;
    *(uint8_t*)0x7fff001fed59 = t475;
    *(uint64_t*)0x7fff001fed58 = v7517;

    // 0x141c74f36: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t476;
    *(uint8_t*)0x7fff001fedbe = t477;
    *(uint8_t*)0x7fff001fedbd = t478;
    *(uint8_t*)0x7fff001fedbc = t479;
    *(uint8_t*)0x7fff001fedbb = t480;
    *(uint8_t*)0x7fff001fedba = t481;
    *(uint8_t*)0x7fff001fedb9 = t482;
    *(uint64_t*)0x7fff001fedb8 = v7635;

    // 0x141c74f62: cmp r12d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74f70: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x80000001;

    // 0x141c74f99: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74fa6: cmp edx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c74fb3: test eax, 0x7ffe0001
    *(bytes<0>*)<sym> = 0x7ffe0001;

    // 0x141c74fbd: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xfffe0001;

    // 0x141c7509e: cmp bl, al
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c750a7: cmp al, r14b
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c750c4: cmp al, bl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141c750ea: mov qword ptr [r11], r14
    *(uint64_t*)0x7fff001fee40 = v8192;

    // 0x141c750f4: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t483;
    *(uint8_t*)0x7fff001fee4e = t484;
    *(uint8_t*)0x7fff001fee4d = t485;
    *(uint8_t*)0x7fff001fee4c = t486;
    *(uint8_t*)0x7fff001fee4b = t487;
    *(uint8_t*)0x7fff001fee4a = t488;
    *(uint8_t*)0x7fff001fee49 = t489;
    *(uint64_t*)0x7fff001fee48 = v8205;

    // 0x141c750f8: mov qword ptr [r11 + 0x30], r15
    *(uint8_t*)0x7fff001fee77 = t490;
    *(uint8_t*)0x7fff001fee76 = t491;
    *(uint8_t*)0x7fff001fee75 = t492;
    *(uint8_t*)0x7fff001fee74 = t493;
    *(uint8_t*)0x7fff001fee73 = t494;
    *(uint8_t*)0x7fff001fee72 = t495;
    *(uint8_t*)0x7fff001fee71 = t496;
    *(uint64_t*)0x7fff001fee70 = v7278;

    // 0x141c75103: mov qword ptr [r11 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t497;
    *(uint8_t*)0x7fff001fee8e = t498;
    *(uint8_t*)0x7fff001fee8d = t499;
    *(uint8_t*)0x7fff001fee8c = t500;
    *(uint8_t*)0x7fff001fee8b = t501;
    *(uint8_t*)0x7fff001fee8a = t502;
    *(uint8_t*)0x7fff001fee89 = t503;
    *(uint64_t*)0x7fff001fee88 = v8229;

    // 0x141c7510b: mov qword ptr [r11 + 0x88], r8
    *(uint8_t*)0x7fff001feecf = t504;
    *(uint8_t*)0x7fff001feece = t505;
    *(uint8_t*)0x7fff001feecd = t506;
    *(uint8_t*)0x7fff001feecc = t507;
    *(uint8_t*)0x7fff001feecb = t508;
    *(uint8_t*)0x7fff001feeca = t509;
    *(uint8_t*)0x7fff001feec9 = t510;
    *(uint64_t*)0x7fff001feec8 = v8242;

    // 0x141c75112: cmp bl, dl
    *(bytes<0>*)<sym> = 0xfc;

    // 0x141c75116: mov qword ptr [r11 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t511;
    *(uint8_t*)0x7fff001fef2e = t512;
    *(uint8_t*)0x7fff001fef2d = t513;
    *(uint8_t*)0x7fff001fef2c = t514;
    *(uint8_t*)0x7fff001fef2b = t515;
    *(uint8_t*)0x7fff001fef2a = t516;
    *(uint8_t*)0x7fff001fef29 = t517;
    *(uint64_t*)0x7fff001fef28 = v7979;

    // 0x141c751cd: mov qword ptr [r11 + 0xf0], rdi
    *(uint64_t*)0x7fff001fef30 = v8513;

    // 0x141c75216: mov qword ptr [r11 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t518;
    *(uint8_t*)0x7fff001fef46 = t519;
    *(uint8_t*)0x7fff001fef45 = t520;
    *(uint8_t*)0x7fff001fef44 = t521;
    *(uint8_t*)0x7fff001fef43 = t522;
    *(uint8_t*)0x7fff001fef42 = t523;
    *(uint8_t*)0x7fff001fef41 = t524;
    *(uint64_t*)0x7fff001fef40 = v8575;

    // 0x141c75298: mov qword ptr [r11 + 0x128], r9
    *(uint64_t*)0x7fff001fef68 = v8662;

    // 0x141c752c2: mov qword ptr [r11 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t525;
    *(uint8_t*)0x7fff001fef96 = t526;
    *(uint8_t*)0x7fff001fef95 = t527;
    *(uint8_t*)0x7fff001fef94 = t528;
    *(uint8_t*)0x7fff001fef93 = t529;
    *(uint8_t*)0x7fff001fef92 = t530;
    *(uint8_t*)0x7fff001fef91 = t531;
    *(uint64_t*)0x7fff001fef90 = v8697;

    // 0x141c752fe: mov qword ptr [r11 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t532;
    *(uint8_t*)0x7fff001fef9e = t533;
    *(uint8_t*)0x7fff001fef9d = t534;
    *(uint8_t*)0x7fff001fef9c = t535;
    *(uint8_t*)0x7fff001fef9b = t536;
    *(uint8_t*)0x7fff001fef9a = t537;
    *(uint8_t*)0x7fff001fef99 = t538;
    *(uint64_t*)0x7fff001fef98 = v8751;

    // 0x141c75397: mov qword ptr [r12 + 0x170], r10
    *(uint8_t*)0x7fff001fefb7 = t539;
    *(uint8_t*)0x7fff001fefb6 = t540;
    *(uint8_t*)0x7fff001fefb5 = t541;
    *(uint8_t*)0x7fff001fefb4 = t542;
    *(uint8_t*)0x7fff001fefb3 = t543;
    *(uint8_t*)0x7fff001fefb2 = t544;
    *(uint8_t*)0x7fff001fefb1 = t545;
    *(uint64_t*)0x7fff001fefb0 = v8906;

    // 0x141c7545e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9137;

    // 0x142526293: push rbp
    *(uint8_t*)0x7fff001fee37 = t546;
    *(uint8_t*)0x7fff001fee36 = t547;
    *(uint8_t*)0x7fff001fee35 = t548;
    *(uint8_t*)0x7fff001fee34 = t549;
    *(uint8_t*)0x7fff001fee33 = t550;
    *(uint8_t*)0x7fff001fee32 = t551;
    *(uint8_t*)0x7fff001fee31 = t552;
    *(uint64_t*)0x7fff001fee30 = v9362;

    // 0x1425262a6: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t553;
    *(uint8_t*)0x7fff001fee26 = t554;
    *(uint8_t*)0x7fff001fee25 = t555;
    *(uint8_t*)0x7fff001fee24 = t556;
    *(uint8_t*)0x7fff001fee23 = t557;
    *(uint8_t*)0x7fff001fee22 = t558;
    *(uint8_t*)0x7fff001fee21 = t559;
    *(uint64_t*)0x7fff001fee20 = v9389;

    // 0x1425262b2: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x1;
    *(uint8_t*)0x7fff001fed33 = 0x40;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x3d;
    *(uint64_t*)0x7fff001fed30 = v9402;

    // 0x1425262e5: mov r13d, edx
    *(bytes<0>*)<sym> = t560;

    // 0x14252637c: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t561;
    *(uint8_t*)0x7fff001fedce = t562;
    *(uint8_t*)0x7fff001fedcd = t563;
    *(uint8_t*)0x7fff001fedcc = t564;
    *(uint8_t*)0x7fff001fedcb = t565;
    *(uint8_t*)0x7fff001fedca = t566;
    *(uint8_t*)0x7fff001fedc9 = t567;
    *(uint64_t*)0x7fff001fedc8 = v9544;

    // 0x1425263d2: cmp r10, rcx
    *(bytes<0>*)<sym> = t568;

    // 0x1425263df: and r15d, esi
    *(bytes<0>*)<sym> = t569;

    // 0x1425263e6: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t570;
    *(uint8_t*)0x7fff001fedee = t571;
    *(uint8_t*)0x7fff001feded = t572;
    *(uint8_t*)0x7fff001fedec = t573;
    *(uint8_t*)0x7fff001fedeb = t574;
    *(uint8_t*)0x7fff001fedea = t575;
    *(uint8_t*)0x7fff001fede9 = t576;
    *(uint64_t*)0x7fff001fede8 = v9742;

    // 0x1425263f4: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd2e4806bfbd44c85;

    // 0x1425263f7: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142526407: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd2e4806bfbd44c86;

    // 0x14252642a: mov qword ptr [rbp - 0x138], r12
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x7f;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xee;
    *(uint64_t*)0x7fff001fecf8 = v8766;

    // 0x142526435: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0x3f;
    *(uint8_t*)0x7fff001fed2d = 0xf;
    *(uint8_t*)0x7fff001fed2c = 0xb1;
    *(uint8_t*)0x7fff001fed2b = 0x88;
    *(uint8_t*)0x7fff001fed2a = 0x16;
    *(uint8_t*)0x7fff001fed29 = 0x17;
    *(uint64_t*)0x7fff001fed28 = v9844;

    // 0x142526441: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t577;
    *(uint8_t*)0x7fff001fed76 = t578;
    *(uint8_t*)0x7fff001fed75 = t579;
    *(uint8_t*)0x7fff001fed74 = t580;
    *(uint8_t*)0x7fff001fed73 = t581;
    *(uint8_t*)0x7fff001fed72 = t582;
    *(uint8_t*)0x7fff001fed71 = t583;
    *(uint64_t*)0x7fff001fed70 = v9857;

    // 0x14252644d: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t584;
    *(uint8_t*)0x7fff001fecf6 = t585;
    *(uint8_t*)0x7fff001fecf5 = t586;
    *(uint8_t*)0x7fff001fecf4 = t587;
    *(uint8_t*)0x7fff001fecf3 = t588;
    *(uint8_t*)0x7fff001fecf2 = t589;
    *(uint8_t*)0x7fff001fecf1 = t590;
    *(uint64_t*)0x7fff001fecf0 = v9870;

    // 0x14252645c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v9883;

    // 0x142526468: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t591;
    *(uint8_t*)0x7fff001fece6 = t592;
    *(uint8_t*)0x7fff001fece5 = t593;
    *(uint8_t*)0x7fff001fece4 = t594;
    *(uint8_t*)0x7fff001fece3 = t595;
    *(uint8_t*)0x7fff001fece2 = t596;
    *(uint8_t*)0x7fff001fece1 = t597;
    *(uint64_t*)0x7fff001fece0 = v9896;

    // 0x142526477: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v9909;

    // 0x142526486: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t598;
    *(uint8_t*)0x7fff001fecee = t599;
    *(uint8_t*)0x7fff001feced = t600;
    *(uint8_t*)0x7fff001fecec = t601;
    *(uint8_t*)0x7fff001feceb = t602;
    *(uint8_t*)0x7fff001fecea = t603;
    *(uint8_t*)0x7fff001fece9 = t604;
    *(uint64_t*)0x7fff001fece8 = v9922;

    // 0x142526495: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t605;
    *(uint8_t*)0x7fff001fecbe = t606;
    *(uint8_t*)0x7fff001fecbd = t607;
    *(uint8_t*)0x7fff001fecbc = t608;
    *(uint8_t*)0x7fff001fecbb = t609;
    *(uint8_t*)0x7fff001fecba = t610;
    *(uint8_t*)0x7fff001fecb9 = t611;
    *(uint64_t*)0x7fff001fecb8 = v9935;

    // 0x1425264a4: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v9948;

    // 0x1425264b3: mov qword ptr [rbp - 0x188], r9
    *(uint8_t*)0x7fff001fecaf = t612;
    *(uint8_t*)0x7fff001fecae = t613;
    *(uint8_t*)0x7fff001fecad = t614;
    *(uint8_t*)0x7fff001fecac = t615;
    *(uint8_t*)0x7fff001fecab = t616;
    *(uint8_t*)0x7fff001fecaa = t617;
    *(uint8_t*)0x7fff001feca9 = t618;
    *(uint64_t*)0x7fff001feca8 = v9961;

    // 0x1425264c2: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t619;
    *(uint8_t*)0x7fff001fed4e = t620;
    *(uint8_t*)0x7fff001fed4d = t621;
    *(uint8_t*)0x7fff001fed4c = t622;
    *(uint8_t*)0x7fff001fed4b = t623;
    *(uint8_t*)0x7fff001fed4a = t624;
    *(uint8_t*)0x7fff001fed49 = t625;
    *(uint64_t*)0x7fff001fed48 = v9974;

    // 0x1425264d7: mov qword ptr [rbp - 0x60], rbx
    *(uint8_t*)0x7fff001fedd7 = 0x9a;
    *(uint8_t*)0x7fff001fedd6 = 0x66;
    *(uint8_t*)0x7fff001fedd5 = 0xc8;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0xa8;
    *(uint8_t*)0x7fff001fedd2 = 0x22;
    *(uint8_t*)0x7fff001fedd1 = 0x32;
    *(uint64_t*)0x7fff001fedd0 = v9415;

    // 0x142526583: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v9987;

    // 0x1425265ac: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v10151;

    // 0x1425265ce: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v9795;

    // 0x14252661b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8180e72e1a649760;

    // 0x142526650: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10445;

    // 0x1425266a7: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = t626;
    *(uint8_t*)0x7fff001fed9e = t627;
    *(uint8_t*)0x7fff001fed9d = t628;
    *(uint8_t*)0x7fff001fed9c = t629;
    *(uint8_t*)0x7fff001fed9b = t557;
    *(uint8_t*)0x7fff001fed9a = t558;
    *(uint8_t*)0x7fff001fed99 = t559;
    *(uint64_t*)0x7fff001fed98 = v9455;

    // 0x1425266d0: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t630;
    *(uint8_t*)0x7fff001fed96 = t631;
    *(uint8_t*)0x7fff001fed95 = t632;
    *(uint8_t*)0x7fff001fed94 = t633;
    *(uint8_t*)0x7fff001fed93 = t634;
    *(uint8_t*)0x7fff001fed92 = t635;
    *(uint8_t*)0x7fff001fed91 = t636;
    *(uint64_t*)0x7fff001fed90 = v10472;

    // 0x142526722: cmp r11, rcx
    *(bytes<0>*)<sym> = t637;

    // 0x14252672d: and ecx, ebx
    *(bytes<0>*)<sym> = t638;

    // 0x14252672f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t639;
    *(uint8_t*)0x7fff001fed3e = t640;
    *(uint8_t*)0x7fff001fed3d = t641;
    *(uint8_t*)0x7fff001fed3c = t642;
    *(uint8_t*)0x7fff001fed3b = t643;
    *(uint8_t*)0x7fff001fed3a = t644;
    *(uint8_t*)0x7fff001fed39 = t645;
    *(uint64_t*)0x7fff001fed38 = v10719;

    // 0x14252673d: mov qword ptr [rbp - 0xe0], r14
    *(uint8_t*)0x7fff001fed57 = t646;
    *(uint8_t*)0x7fff001fed56 = t647;
    *(uint8_t*)0x7fff001fed55 = t648;
    *(uint8_t*)0x7fff001fed54 = t649;
    *(uint8_t*)0x7fff001fed53 = t643;
    *(uint8_t*)0x7fff001fed52 = t644;
    *(uint8_t*)0x7fff001fed51 = t645;
    *(uint64_t*)0x7fff001fed50 = v10739;

    // 0x142526752: mov qword ptr [rbp - 0x158], r9
    *(uint8_t*)0x7fff001fecdf = t650;
    *(uint8_t*)0x7fff001fecde = t651;
    *(uint8_t*)0x7fff001fecdd = t652;
    *(uint8_t*)0x7fff001fecdc = t653;
    *(uint8_t*)0x7fff001fecdb = t654;
    *(uint8_t*)0x7fff001fecda = t655;
    *(uint8_t*)0x7fff001fecd9 = t656;
    *(uint64_t*)0x7fff001fecd8 = v10761;

    // 0x14252677c: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = t657;
    *(uint8_t*)0x7fff001fecc6 = t658;
    *(uint8_t*)0x7fff001fecc5 = t659;
    *(uint8_t*)0x7fff001fecc4 = t660;
    *(uint8_t*)0x7fff001fecc3 = t661;
    *(uint8_t*)0x7fff001fecc2 = t662;
    *(uint8_t*)0x7fff001fecc1 = t663;
    *(uint64_t*)0x7fff001fecc0 = v10788;

    // 0x142526786: mov qword ptr [rbp - 0x160], rdi
    *(uint8_t*)0x7fff001fecd7 = t664;
    *(uint8_t*)0x7fff001fecd6 = t665;
    *(uint8_t*)0x7fff001fecd5 = t666;
    *(uint8_t*)0x7fff001fecd4 = t667;
    *(uint8_t*)0x7fff001fecd3 = t668;
    *(uint8_t*)0x7fff001fecd2 = t669;
    *(uint8_t*)0x7fff001fecd1 = t670;
    *(uint64_t*)0x7fff001fecd0 = v10803;

    // 0x142526790: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = t671;
    *(uint8_t*)0x7fff001fecce = t672;
    *(uint8_t*)0x7fff001feccd = t673;
    *(uint8_t*)0x7fff001feccc = t674;
    *(uint8_t*)0x7fff001feccb = t675;
    *(uint8_t*)0x7fff001fecca = t676;
    *(uint8_t*)0x7fff001fecc9 = t677;
    *(uint64_t*)0x7fff001fecc8 = v10822;

    // 0x1425267b9: cmp rsi, rcx
    *(bytes<0>*)<sym> = t678;

    // 0x1425267bc: adc edx, 0
    *(bytes<0>*)<sym> = t679;

    // 0x1425267cd: mov qword ptr [rbp - 0x18], r10
    *(uint8_t*)0x7fff001fee1f = t680;
    *(uint8_t*)0x7fff001fee1e = t681;
    *(uint8_t*)0x7fff001fee1d = t682;
    *(uint8_t*)0x7fff001fee1c = t683;
    *(uint8_t*)0x7fff001fee1b = t684;
    *(uint8_t*)0x7fff001fee1a = t685;
    *(uint8_t*)0x7fff001fee19 = t686;
    *(uint64_t*)0x7fff001fee18 = v10903;

    // 0x1425267db: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t687;
    *(uint8_t*)0x7fff001fee26 = t688;
    *(uint8_t*)0x7fff001fee25 = t689;
    *(uint8_t*)0x7fff001fee24 = t690;
    *(uint8_t*)0x7fff001fee23 = t691;
    *(uint8_t*)0x7fff001fee22 = t692;
    *(uint8_t*)0x7fff001fee21 = t693;
    *(uint64_t*)0x7fff001fee20 = v10924;

    // 0x1425267f4: cmp cl, 0x1f
    *(bytes<0>*)<sym> = 0xe1;

    // 0x1425267fb: cmp cl, 1
    *(bytes<0>*)<sym> = 0xff;

    // 0x14252691a: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x1;

    // 0x142526956: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v11419;

    // 0x142526964: cmp bl, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x14252696a: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425269a7: test r13w, r13w
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1425269ae: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x1425269d1: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v11549;

    // 0x1425269d5: cmp sil, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425269de: test al, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425269ea: cmp r9b, r11b
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425269f5: test cl, 0x7f
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526a0a: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0xff;
    *(uint8_t*)0x7fff001fed12 = 0xff;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v11576;

    // 0x142526aad: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0xff;
    *(uint64_t*)0x7fff001fed60 = v11797;

    // 0x142526ad6: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v11893;

    // 0x142526b2b: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526b38: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v12090;

    // 0x142526b58: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v12128;

    // 0x142526b6d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v12147;

    // 0x142526b74: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12166;

    // 0x142526ba5: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v12216;

    // 0x142526bbf: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12246;

    // 0x142526bcc: mov qword ptr [rbp - 0x128], r12
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v11369;

    // 0x142526bea: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v12293;

    // 0x142526bfb: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = t694;
    *(uint8_t*)0x7fff001fedae = t695;
    *(uint8_t*)0x7fff001fedad = t696;
    *(uint8_t*)0x7fff001fedac = t697;
    *(uint8_t*)0x7fff001fedab = t698;
    *(uint8_t*)0x7fff001fedaa = t699;
    *(uint8_t*)0x7fff001feda9 = t700;
    *(uint64_t*)0x7fff001feda8 = v12355;

    // 0x142526c2a: cmp dx, ax
    *(bytes<0>*)<sym> = 0xc001;

    // 0x142526c33: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526c44: cmp cx, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526c71: mov dword ptr [rbp - 0x80], eax
    *(uint32_t*)0x7fff001fedb0 = 0x3;

    // 0x142526c76: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526cb1: mov dword ptr [rbp - 0x78], eax
    *(uint32_t*)0x7fff001fedb8 = 0x3;

    // 0x142526cbb: cmp word ptr [rbp - 0x38], r14w
    *(bytes<0>*)<sym> = 0xfffd;

    // 0x142526cc4: test di, di
    *(bytes<0>*)<sym> = 0x3;

    // 0x142526ce2: cmp r11w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526cfc: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = 0xed;

    // 0x142526d00: cmp r9w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526d07: test dx, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526d13: cmp word ptr [rbp - 0x78], r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526d1b: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142526da9: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x81a68d71b7151c77;

    // 0x142526de8: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x1f5c271a9823a8c4;

    // 0x142526e2c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xb0a81931dc8b6a7a;

    // 0x142526e82: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v13258;

    // 0x142526ed6: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t701;
    *(uint8_t*)0x7fff001fedbe = t702;
    *(uint8_t*)0x7fff001fedbd = t703;
    *(uint8_t*)0x7fff001fedbc = t704;
    *(uint8_t*)0x7fff001fedbb = t705;
    *(uint8_t*)0x7fff001fedba = t706;
    *(uint8_t*)0x7fff001fedb9 = t707;
    *(uint64_t*)0x7fff001fedb8 = v13345;

    // 0x142526eed: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t708;
    *(uint8_t*)0x7fff001fee1e = t709;
    *(uint8_t*)0x7fff001fee1d = t710;
    *(uint8_t*)0x7fff001fee1c = t711;
    *(uint8_t*)0x7fff001fee1b = t712;
    *(uint8_t*)0x7fff001fee1a = t713;
    *(uint8_t*)0x7fff001fee19 = t714;
    *(uint64_t*)0x7fff001fee18 = v13382;

    // 0x142526f36: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x14;
    *(uint8_t*)0x7fff001fed19 = 0xff;
    *(uint64_t*)0x7fff001fed18 = v13459;

    // 0x142526fa0: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xb5;
    *(uint8_t*)0x7fff001fed8e = 0xc1;
    *(uint8_t*)0x7fff001fed8d = 0x6c;
    *(uint8_t*)0x7fff001fed8c = 0x5d;
    *(uint8_t*)0x7fff001fed8b = 0xaa;
    *(uint8_t*)0x7fff001fed8a = 0x1b;
    *(uint8_t*)0x7fff001fed89 = 0x2;
    *(uint64_t*)0x7fff001fed88 = v13573;

    // 0x142526fb5: mov qword ptr [rbp - 0xb8], rbx
    *(uint8_t*)0x7fff001fed7f = t715;
    *(uint8_t*)0x7fff001fed7e = t716;
    *(uint8_t*)0x7fff001fed7d = t717;
    *(uint8_t*)0x7fff001fed7c = t718;
    *(uint8_t*)0x7fff001fed7b = t719;
    *(uint8_t*)0x7fff001fed7a = t720;
    *(uint8_t*)0x7fff001fed79 = t721;
    *(uint64_t*)0x7fff001fed78 = v13602;

    // 0x142527065: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x9b;
    *(uint8_t*)0x7fff001fed96 = 0x35;
    *(uint8_t*)0x7fff001fed95 = 0xf3;
    *(uint8_t*)0x7fff001fed94 = 0x70;
    *(uint8_t*)0x7fff001fed93 = 0x6f;
    *(uint8_t*)0x7fff001fed92 = 0xe9;
    *(uint8_t*)0x7fff001fed91 = 0x3c;
    *(uint64_t*)0x7fff001fed90 = v13803;

    // 0x142527082: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13842;

    // 0x14252714e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14068;

    // 0x142527155: mov qword ptr [rbp - 0x68], r13
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v14083;

    // 0x142527160: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x9f;
    *(uint8_t*)0x7fff001fedae = 0x2e;
    *(uint8_t*)0x7fff001fedad = 0xdf;
    *(uint8_t*)0x7fff001fedac = 0xfe;
    *(uint8_t*)0x7fff001fedab = 0x89;
    *(uint8_t*)0x7fff001fedaa = 0xcf;
    *(uint8_t*)0x7fff001feda9 = 0x4f;
    *(uint64_t*)0x7fff001feda8 = v14105;

    // 0x1425271ab: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = 0xf9;
    *(uint8_t*)0x7fff001fedb6 = 0xc7;
    *(uint8_t*)0x7fff001fedb5 = 0x6b;
    *(uint8_t*)0x7fff001fedb4 = 0x7a;
    *(uint8_t*)0x7fff001fedb3 = 0xcf;
    *(uint8_t*)0x7fff001fedb2 = 0xcf;
    *(uint8_t*)0x7fff001fedb1 = 0xbe;
    *(uint64_t*)0x7fff001fedb0 = v14199;

    // 0x1425271dc: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v14261;

    // 0x142527233: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v14375;

    // 0x142527245: mov qword ptr [rbp - 0x98], r13
    *(uint8_t*)0x7fff001fed9f = 0x1c;
    *(uint8_t*)0x7fff001fed9e = 0x7d;
    *(uint8_t*)0x7fff001fed9d = 0xb5;
    *(uint8_t*)0x7fff001fed9c = 0x44;
    *(uint8_t*)0x7fff001fed9b = 0xfc;
    *(uint8_t*)0x7fff001fed9a = 0x27;
    *(uint8_t*)0x7fff001fed99 = 0x14;
    *(uint64_t*)0x7fff001fed98 = v14404;

    // 0x14252728d: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t722;
    *(uint8_t*)0x7fff001fede6 = t723;
    *(uint8_t*)0x7fff001fede5 = t724;
    *(uint8_t*)0x7fff001fede4 = t725;
    *(uint8_t*)0x7fff001fede3 = t726;
    *(uint8_t*)0x7fff001fede2 = t727;
    *(uint8_t*)0x7fff001fede1 = t728;
    *(uint64_t*)0x7fff001fede0 = v14508;

    // 0x1425272cc: mov dword ptr [rbp - 0x24], ecx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0xf;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint32_t*)0x7fff001fee0c = 0xfff;

    // 0x1425272d5: cmp word ptr [rbp - 0x120], 0
    *(bytes<0>*)<sym> = 0xffff;

    // 0x1425272e7: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v14637;

    // 0x142527339: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0xff;
    *(uint64_t*)0x7fff001fed80 = v14729;

    // 0x14252734f: cmp rdx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x142527356: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14252735d: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v14805;

    // 0x142527361: cmp r15, rcx
    *(bytes<0>*)<sym> = v14719;

    // 0x14252736a: cmp r15, rbx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425273b8: mov qword ptr [r11 + rcx], rdx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v14923;

    // 0x142527449: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14252744f: cmp rcx, r10
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425274b1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t729;
    *(uint8_t*)0x7fff001fed76 = t730;
    *(uint8_t*)0x7fff001fed75 = t731;
    *(uint8_t*)0x7fff001fed74 = t732;
    *(uint8_t*)0x7fff001fed73 = t733;
    *(uint8_t*)0x7fff001fed72 = t734;
    *(uint8_t*)0x7fff001fed71 = t735;
    *(uint64_t*)0x7fff001fed70 = v15273;

    // 0x14252753d: mov qword ptr [rbp - 0x18], r13
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v15431;

    // 0x142527544: mov qword ptr [rbp - 0x10], rsi
    *(uint8_t*)0x7fff001fee27 = t736;
    *(uint8_t*)0x7fff001fee26 = t737;
    *(uint8_t*)0x7fff001fee25 = t738;
    *(uint8_t*)0x7fff001fee24 = t739;
    *(uint8_t*)0x7fff001fee23 = t740;
    *(uint8_t*)0x7fff001fee22 = t741;
    *(uint8_t*)0x7fff001fee21 = t742;
    *(uint64_t*)0x7fff001fee20 = v15453;

    // 0x1425275ae: cmp rcx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425275ba: cmp rcx, r8
    *(bytes<0>*)<sym> = v15536;

    // 0x1425275fd: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v15674;

    // 0x142527721: mov qword ptr [r13], rax
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v16013;

    // 0x14252772c: mov qword ptr [r13 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t750;
    *(uint8_t*)0x7fff001fee4e = t751;
    *(uint8_t*)0x7fff001fee4d = t752;
    *(uint8_t*)0x7fff001fee4c = t753;
    *(uint8_t*)0x7fff001fee4b = t754;
    *(uint8_t*)0x7fff001fee4a = t755;
    *(uint8_t*)0x7fff001fee49 = t756;
    *(uint64_t*)0x7fff001fee48 = v16026;

    // 0x142527734: mov qword ptr [r13 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t757;
    *(uint8_t*)0x7fff001fee76 = t758;
    *(uint8_t*)0x7fff001fee75 = t759;
    *(uint8_t*)0x7fff001fee74 = t760;
    *(uint8_t*)0x7fff001fee73 = t761;
    *(uint8_t*)0x7fff001fee72 = t762;
    *(uint8_t*)0x7fff001fee71 = t763;
    *(uint64_t*)0x7fff001fee70 = v16039;

    // 0x142527738: mov qword ptr [r13 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t764;
    *(uint8_t*)0x7fff001fef2e = t765;
    *(uint8_t*)0x7fff001fef2d = t766;
    *(uint8_t*)0x7fff001fef2c = t767;
    *(uint8_t*)0x7fff001fef2b = t768;
    *(uint8_t*)0x7fff001fef2a = t769;
    *(uint8_t*)0x7fff001fef29 = t770;
    *(uint64_t*)0x7fff001fef28 = v15704;

    // 0x14252773f: mov qword ptr [r13 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t771;
    *(uint8_t*)0x7fff001fef36 = t772;
    *(uint8_t*)0x7fff001fef35 = t773;
    *(uint8_t*)0x7fff001fef34 = t774;
    *(uint8_t*)0x7fff001fef33 = t775;
    *(uint8_t*)0x7fff001fef32 = t776;
    *(uint8_t*)0x7fff001fef31 = t777;
    *(uint64_t*)0x7fff001fef30 = v15994;

    // 0x14252776f: mov qword ptr [r13 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t778;
    *(uint8_t*)0x7fff001fef46 = t779;
    *(uint8_t*)0x7fff001fef45 = t780;
    *(uint8_t*)0x7fff001fef44 = t781;
    *(uint8_t*)0x7fff001fef43 = t782;
    *(uint8_t*)0x7fff001fef42 = t783;
    *(uint8_t*)0x7fff001fef41 = t784;
    *(uint64_t*)0x7fff001fef40 = v16111;

    // 0x142527891: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x140003dc3;

    // 0x1425278c0: mov qword ptr [r13 + 0x128], rcx
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v16498;

    // 0x1425278eb: mov qword ptr [r13 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t785;
    *(uint8_t*)0x7fff001fef9e = t786;
    *(uint8_t*)0x7fff001fef9d = t787;
    *(uint8_t*)0x7fff001fef9c = t788;
    *(uint8_t*)0x7fff001fef9b = t789;
    *(uint8_t*)0x7fff001fef9a = t790;
    *(uint8_t*)0x7fff001fef99 = t791;
    *(uint64_t*)0x7fff001fef98 = v16533;

    // 0x142527982: mov qword ptr [r13 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t792;
    *(uint8_t*)0x7fff001fefb6 = t793;
    *(uint8_t*)0x7fff001fefb5 = t794;
    *(uint8_t*)0x7fff001fefb4 = t795;
    *(uint8_t*)0x7fff001fefb3 = t796;
    *(uint8_t*)0x7fff001fefb2 = t797;
    *(uint8_t*)0x7fff001fefb1 = t798;
    *(uint64_t*)0x7fff001fefb0 = v16699;

    // 0x142527a26: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t799;
    *(uint8_t*)0x7fff001fefde = t800;
    *(uint8_t*)0x7fff001fefdd = t801;
    *(uint8_t*)0x7fff001fefdc = t802;
    *(uint8_t*)0x7fff001fefdb = t803;
    *(uint8_t*)0x7fff001fefda = t804;
    *(uint8_t*)0x7fff001fefd9 = t805;
    *(uint64_t*)0x7fff001fefd8 = v16856;

    // 0x140396993: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x39;
    *(uint8_t*)0x7fff001fee39 = 0x69;
    *(uint64_t*)0x7fff001fee38 = 0x140396998;

    // 0x1403969a0: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x39;
    *(uint8_t*)0x7fff001feff9 = 0x69;
    *(uint64_t*)0x7fff001feff8 = 0x1403969a4;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t806;
    *(uint8_t*)0x7fff001feff6 = t807;
    *(uint8_t*)0x7fff001feff5 = t808;
    *(uint8_t*)0x7fff001feff4 = t809;
    *(uint8_t*)0x7fff001feff3 = t810;
    *(uint8_t*)0x7fff001feff2 = t811;
    *(uint8_t*)0x7fff001feff1 = t812;
    *(uint64_t*)0x7fff001feff0 = v17117;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t813;
    *(uint8_t*)0x7fff001fefee = t814;
    *(uint8_t*)0x7fff001fefed = t815;
    *(uint8_t*)0x7fff001fefec = t816;
    *(uint8_t*)0x7fff001fefeb = t817;
    *(uint8_t*)0x7fff001fefea = t818;
    *(uint8_t*)0x7fff001fefe9 = t819;
    *(uint64_t*)0x7fff001fefe8 = v17125;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t820;
    *(uint8_t*)0x7fff001fefe6 = t821;
    *(uint8_t*)0x7fff001fefe5 = t822;
    *(uint8_t*)0x7fff001fefe4 = t823;
    *(uint8_t*)0x7fff001fefe3 = t824;
    *(uint8_t*)0x7fff001fefe2 = t825;
    *(uint8_t*)0x7fff001fefe1 = t826;
    *(uint64_t*)0x7fff001fefe0 = v17157;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t827;
    *(uint8_t*)0x7fff001fefde = t828;
    *(uint8_t*)0x7fff001fefdd = t829;
    *(uint8_t*)0x7fff001fefdc = t830;
    *(uint8_t*)0x7fff001fefdb = t831;
    *(uint8_t*)0x7fff001fefda = t832;
    *(uint8_t*)0x7fff001fefd9 = t833;
    *(uint64_t*)0x7fff001fefd8 = v17155;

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
    *(uint8_t*)0x0 = t834;
    *(uint8_t*)0x0 = t834;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t835;
    *(uint8_t*)0x0 = t835;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t836;
    *(uint8_t*)0x0 = t836;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t837;
    *(uint8_t*)0x0 = t837;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t838;
    *(uint8_t*)0x0 = t838;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t839;
    *(uint8_t*)0x0 = t839;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t840;
    *(uint8_t*)0x0 = t840;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t841;
    *(uint8_t*)0x0 = t841;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t842;
    *(uint8_t*)0x0 = t842;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t843;
    *(uint8_t*)0x0 = t843;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t844;
    *(uint8_t*)0x0 = t844;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t845;
    *(uint8_t*)0x0 = t845;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t846;
    *(uint8_t*)0x0 = t846;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t847;
    *(uint8_t*)0x0 = t847;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t848;
    *(uint8_t*)0x0 = t848;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t849;
    *(uint8_t*)0x0 = t849;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t850;
    *(uint8_t*)0x0 = t850;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t851;
    *(uint8_t*)0x0 = t851;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t852;
    *(uint8_t*)0x0 = t852;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t853;
    *(uint8_t*)0x0 = t853;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t854;
    *(uint8_t*)0x0 = t854;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t855;
    *(uint8_t*)0x0 = t855;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t856;
    *(uint8_t*)0x0 = t856;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t857;
    *(uint8_t*)0x0 = t857;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t858;
    *(uint8_t*)0x0 = t858;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t859;
    *(uint8_t*)0x0 = t859;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t860;
    *(uint8_t*)0x0 = t860;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t861;
    *(uint8_t*)0x0 = t861;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t862;
    *(uint8_t*)0x0 = t862;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t863;
    *(uint8_t*)0x0 = t863;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t864;
    *(uint8_t*)0x0 = t864;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t865;
    *(uint8_t*)0x0 = t865;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t866;
    *(uint8_t*)0x0 = t866;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t867;
    *(uint8_t*)0x0 = t867;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t868;
    *(uint8_t*)0x0 = t868;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t869;
    *(uint8_t*)0x0 = t869;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t870;
    *(uint8_t*)0x0 = t870;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t871;
    *(uint8_t*)0x0 = t871;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t872;
    *(uint8_t*)0x0 = t872;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t873;
    *(uint8_t*)0x0 = t873;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t874;
    *(uint8_t*)0x0 = t874;
```
