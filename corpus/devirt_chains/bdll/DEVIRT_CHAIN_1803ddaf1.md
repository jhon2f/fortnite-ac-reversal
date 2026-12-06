# Devirtualized pseudocode — chain bdll_1803ddaf1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ddaf1` |
| seed | `0xbff2700ea2ddf010` |
| insns_emulated | `4000` |
| expected_insns | `2479` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180f77670` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3607 |
| raw mem_writes | 3132 |
| stmts after lifting | 6739 |
| constant-only writes before fold | 4219 |
| constant-only writes after fold  | 4219 |
| byte-stores coalesced | 317 |
| stmts killed by DCE | 3539 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x1
   rcx = 0x0
   rdx = 0x0
   r12 = 0x334daee2d75ba89
   r13 = 0x0
   rsp = 0x7fff001fece8
   rip = 0x180f77674
```

## CSE common sub-expressions

```
    t1 = (v2863 - v2857)
    t2 = (v3112 - v2908)
    t3 = (v3492 - v2974)
    t4 = (v5516 - v5518)
    t5 = (v5520 + v5485)
    t6 = (v5528 - v5538)
    t7 = (v5555 + v5553)
    t8 = (v5557 + v5512)
    t9 = (v5538 + v5518)
   t10 = (v5573 + v5583)
   t11 = (v9165 * v9167)
   t12 = (v9167 - v9173)
   t13 = (v9173 + v9203)
   t14 = (v9209 - v9216)
   t15 = (v9274 + v9224)
   t16 = (v9355 - v9366)
   t17 = (v9376 + v9368)
   t18 = (v9169 - v9216)
   t19 = (v9396 - v9216)
   t20 = (v9461 + v9453)
   t21 = (v9175 - v9471)
   t22 = (v9568 * v9570)
   t23 = (v9570 - v9576)
   t24 = (v9578 + v9586)
   t25 = (v9572 - v9607)
   t26 = (v9611 - v9576)
   t27 = (v9619 + v9586)
   t28 = (v9588 - v9607)
   t29 = (v9607 + v3240)
   t30 = zext<?>(v9711)
   t31 = zext<?>(v9714)
   t32 = (v9722 >> 0x1f)
   t33 = concat(0x0, (((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v9759)
   t35 = (v9768 << 0x1f)
   t36 = (v9715 | v9770)
   t37 = (v9784 >> 0x3e)
   t38 = concat(extract<63:8>(v9760), ((v9798 == 1) ? 0x1 : 0x0))
   t39 = concat(0x0, ((((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0) & ((v9798 == 1) ? 0x1 : 0x0)))
   t40 = concat(0x0, (((((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0) & ((v9798 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9786)))
   t41 = (v9817 & v9777)
   t42 = zext<?>(v9827)
   t43 = (v9828 << 0x3e)
   t44 = (v9819 | v9830)
   t45 = (v9844 * v9837)
   t46 = (v9846 - v9707)
   t47 = (v9860 + v9707)
   t48 = (v9837 - v9864)
   t49 = -(v9900)
   t50 = (v9902 - v9707)
   t51 = (v9850 - v9886)
   t52 = -(v9954)
   t53 = (v10039 * v10041)
   t54 = (v10041 - v10047)
   t55 = (v10043 - v10047)
   t56 = (v10047 + v10057)
   t57 = (v10061 - v10057)
   t58 = (v10049 - v10057)
   t59 = (v11381 - v11373)
   t60 = (v11631 & v11629)
   t61 = (0x18 + v11627)
   t62 = (v11640 & v11629)
   t63 = (v11627 >> 0x28)
   t64 = zext<?>(v11664)
   t65 = (v11665 << 0x28)
   t66 = (v11673 | v11642)
   t67 = (v11716 - v11680)
   t68 = (v11760 - v11545)
   t69 = (v11379 - v12268)
   t70 = (v12270 - v12286)
   t71 = (v12303 + v12295)
   t72 = (v12286 + v12268)
   t73 = (v12317 + v12313)
   t74 = (v12335 ^ v12333)
   t75 = (v12337 * v12333)
   t76 = (v12348 >> 0x3c)
   t77 = (v12357 >> 0x20)
   t78 = (v12359 >> (zext<64>(extract<7:0>(v12350)) & 0x3f))
   t79 = (v12375 ^ v12373)
   t80 = (v12377 * v12373)
   t81 = (v12388 >> 0x3c)
   t82 = (v12397 >> 0x20)
   t83 = (v12399 >> (zext<64>(extract<7:0>(v12390)) & 0x3f))
   t84 = (v12366 ^ v12344)
   t85 = (v12413 * v12333)
   t86 = (v12406 ^ v12384)
   t87 = (v12424 * v12373)
   t88 = (v12431 ^ v12420)
   t89 = (v12442 + v12435)
   t90 = (v12454 ^ v12452)
   t91 = (v12456 * v12452)
   t92 = (v12467 >> 0x3c)
   t93 = (v12476 >> 0x20)
   t94 = (v12478 >> (zext<64>(extract<7:0>(v12469)) & 0x3f))
   t95 = (v12485 ^ v12463)
   t96 = (v12492 * v12452)
   t97 = (v12499 ^ v12420)
   t98 = (v12510 ^ v12503)
   t99 = (v12521 ^ v12519)
  t100 = (v12534 * v12519)
  t101 = (v12545 >> 0x3c)
  t102 = (v12554 >> 0x20)
  t103 = (v12556 >> (zext<64>(extract<7:0>(v12547)) & 0x3f))
  t104 = (v12563 ^ v12541)
  t105 = (v12570 * v12519)
  t106 = (v12577 ^ v12420)
  t107 = (v12588 ^ v12581)
  t108 = (v12590 | v12512)
  t109 = concat(0x0, ((v12609 == 1) ? 0x1 : 0x0))
  t110 = (v12615 ^ v12613)
  t111 = (v12617 * v12613)
  t112 = (v12628 >> 0x3c)
  t113 = (v12637 >> 0x20)
  t114 = (v12639 >> (zext<64>(extract<7:0>(v12630)) & 0x3f))
  t115 = (v12646 ^ v12624)
  t116 = (v12653 * v12613)
  t117 = (v12660 ^ v12420)
  t118 = concat(0x0, ((v12686 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v12764)
  t120 = (v12444 * v12772)
  t121 = (v12945 - v12930)
  t122 = (v12968 + v12930)
  t123 = (v13133 - v13140)
  t124 = (v13156 + v13148)
  t125 = (v13402 - v13212)
  t126 = (v13602 - v13212)
  t127 = (v13609 - v13425)
  t128 = (v13627 * v11545)
  t129 = (v13635 ^ v13633)
  t130 = (v13637 * v13633)
  t131 = (v13648 >> 0x3c)
  t132 = (v13657 >> 0x20)
  t133 = (v13659 >> (zext<64>(extract<7:0>(v13650)) & 0x3f))
  t134 = (v13673 + v13617)
  t135 = (v13666 ^ v13644)
  t136 = (v13683 * v13633)
  t137 = (v13696 ^ v13694)
  t138 = (v13698 * v13694)
  t139 = (v13709 >> 0x3c)
  t140 = (v13718 >> 0x20)
  t141 = (v13720 >> (zext<64>(extract<7:0>(v13711)) & 0x3f))
  t142 = (v13727 ^ v13705)
  t143 = (v13734 * v13694)
  t144 = (v13741 ^ v13690)
  t145 = (v13754 ^ v13752)
  t146 = (v13756 * v13752)
  t147 = (v13767 >> 0x3c)
  t148 = (v13776 >> 0x20)
  t149 = (v13778 >> (zext<64>(extract<7:0>(v13769)) & 0x3f))
  t150 = (v13792 ^ v13745)
  t151 = (v13785 ^ v13763)
  t152 = (v13801 * v13752)
  t153 = (v13808 ^ v13690)
  t154 = (v13819 ^ v13812)
  t155 = (v13821 | v13794)
  t156 = (v13837 ^ v13835)
  t157 = (v13839 * v13835)
  t158 = (v13850 >> 0x3c)
  t159 = (v13859 >> 0x20)
  t160 = (v13861 >> (zext<64>(extract<7:0>(v13852)) & 0x3f))
  t161 = (v13868 ^ v13846)
  t162 = (v13875 * v13835)
  t163 = (v13882 ^ v13690)
  t164 = (v13893 ^ v13886)
  t165 = (v13943 + v13212)
  t166 = (v13953 - v13945)
  t167 = (v13895 | v13828)
  t168 = concat(0x0, ((v13987 == 1) ? 0x1 : 0x0))
  t169 = zext<?>(v13993)
  t170 = (v14005 ^ v14003)
  t171 = (v14007 * v14003)
  t172 = (v14018 >> 0x3c)
  t173 = (v14027 >> 0x20)
  t174 = (v14029 >> (zext<64>(extract<7:0>(v14020)) & 0x3f))
  t175 = (v14036 ^ v14014)
  t176 = (v14043 * v14003)
  t177 = (v14050 ^ v13690)
  t178 = (v14072 - v13212)
  t179 = (v14074 - v13425)
  t180 = (v14090 - v13965)
  t181 = (v14106 + v14098)
  t182 = (v13945 + v11334)
  t183 = (v14116 + v13965)
  t184 = (v14132 + v14124)
  t185 = (v14108 * v14001)
  t186 = (v14134 + v14142)
  t187 = (v12718 - v14178)
  t188 = (v14190 + v14178)
  t189 = (v14202 - v14194)
  t190 = (v14220 - v14194)
  t191 = (v14234 - v14194)
  t192 = (v14249 + v14276)
  t193 = (v14259 - v14276)
  t194 = (v14296 + v14288)
  t195 = (v14146 | v13969)
  t196 = (v14298 * v14306)
  t197 = (v14313 + v14280)
  t198 = (v14325 - v14327)
  t199 = (v14366 - v14327)
  t200 = (v14418 - v14393)
  t201 = (v14420 + v14411)
  t202 = (v14393 + v14436)
  t203 = (v14428 - v14436)
  t204 = (v14456 + v14448)
  t205 = (v14458 * v14306)
  t206 = (v14466 + v14440)
  t207 = (v14502 - v14494)
  t208 = (v13629 - v14512)
  t209 = (v14571 - v14589)
  t210 = (v14601 * v14306)
  t211 = (v14609 + v14593)
  t212 = (v14529 - v14621)
  t213 = (v14623 + v14579)
  t214 = (v14639 + v14621)
  t215 = (v14621 * v14647)
  t216 = (v14649 - v14639)
  t217 = (v14653 * v14306)
  t218 = (v14661 + v14645)
  t219 = (v14739 - v14708)
  t220 = (v14753 - v14708)
  t221 = (v14763 + v14787)
  t222 = (v14779 - v14787)
  t223 = (v14809 + v14801)
  t224 = (v14811 * v14306)
  t225 = (v14819 + v14793)
  t226 = (v14831 - v14356)
  t227 = (v14841 + v14833)
  t228 = concat(extract<63:8>(v14833), 0x0)
  t229 = concat(extract<63:8>(v14823), 0x1)
  t230 = concat(extract<63:8>(v14823), 0x0)
  t231 = (v14977 * v14843)
  t232 = (v14984 + v14366)
  t233 = (v15009 * v14306)
  t234 = (v15013 + v14684)
  t235 = (v15114 * v14306)
  t236 = (v15165 + v14054)
  t237 = (v15192 * v15194)
  t238 = (v15200 * v15194)
  t239 = (v15206 + v15202)
  t240 = (v15202 - v15216)
  t241 = (v15228 + v15220)
  t242 = (v15250 + v15242)
  t243 = (v15242 - v15260)
  t244 = (v15272 + v15264)
  t245 = (v15294 + v15286)
  t246 = (v15286 - v15304)
  t247 = (v15316 + v15308)
  t248 = (v15318 * v14001)
  t249 = (v15196 + v11698)
  t250 = (v15330 + v15216)
  t251 = (v15346 + v15260)
  t252 = (v15362 + v15304)
  t253 = (v15370 + v15326)
  t254 = (v15386 + v15378)
  t255 = (v15388 + v14159)
  t256 = (v16389 - v16383)
  t257 = (v16638 - v16434)
  t258 = (v17018 - v16500)
  t259 = (v19042 - v19044)
  t260 = (v19046 + v19011)
  t261 = (v19054 - v19064)
  t262 = (v19081 + v19079)
  t263 = (v19083 + v19038)
  t264 = (v19064 + v19044)
  t265 = (v19099 + v19109)
  t266 = (v21001 ^ v20997)
  t267 = (v21003 * v20997)
  t268 = (v21014 >> 0x3c)
  t269 = (v21023 >> 0x20)
  t270 = (v21025 >> (zext<64>(extract<7:0>(v21016)) & 0x3f))
  t271 = (v21032 ^ v21010)
  t272 = (v21057 * v20997)
  t273 = (v21070 ^ v21068)
  t274 = (v21074 * v21068)
  t275 = (v21085 >> 0x3c)
  t276 = (v21094 >> 0x20)
  t277 = (v21096 >> (zext<64>(extract<7:0>(v21087)) & 0x3f))
  t278 = (v21103 ^ v21081)
  t279 = (v21110 * v21068)
  t280 = (v21117 ^ v21064)
  t281 = concat(0x0, ((v21183 == 1) ? 0x1 : 0x0))
  t282 = (v20999 ^ v21187)
  t283 = (v21189 * v21187)
  t284 = (v21200 >> 0x3c)
  t285 = (v21209 >> 0x20)
  t286 = (v21211 >> (zext<64>(extract<7:0>(v21202)) & 0x3f))
  t287 = (v21218 ^ v21196)
  t288 = (v21225 * v21187)
  t289 = zext<?>(v21236)
  t290 = (v21232 ^ v21064)
  t291 = concat(0x0, ((v21266 == 1) ? 0x1 : 0x0))
  t292 = (v21272 ^ v21270)
  t293 = (v21274 * v21270)
  t294 = (v21285 >> 0x3c)
  t295 = (v21294 >> 0x20)
  t296 = (v21296 >> (zext<64>(extract<7:0>(v21287)) & 0x3f))
  t297 = (v21303 ^ v21281)
  t298 = (v21310 * v21270)
  t299 = (v21317 ^ v21064)
  t300 = concat(0x0, ((v21336 == 1) ? 0x1 : 0x0))
  t301 = zext<?>(v21342)
  t302 = (v21354 ^ v21352)
  t303 = (v21356 * v21352)
  t304 = (v21367 >> 0x3c)
  t305 = (v21376 >> 0x20)
  t306 = (v21378 >> (zext<64>(extract<7:0>(v21369)) & 0x3f))
  t307 = zext<?>(v21392)
  t308 = (v21385 ^ v21363)
  t309 = (v21411 * v21352)
  t310 = (v21418 ^ v21064)
  t311 = (v21448 - v21440)
  t312 = (v21498 + v21450)
  t313 = (v21500 * v21393)
  t314 = (v21537 + v21440)
  t315 = (v21549 - v21541)
  t316 = (v21599 + v21551)
  t317 = (v21826 - v21541)
  t318 = (v21828 + v21785)
  t319 = (v21852 + v21844)
  t320 = (v21903 - v21895)
  t321 = (v22339 - v21541)
  t322 = (v22357 - v22030)
  t323 = (v22373 + v22365)
  t324 = (v21541 + v16329)
  t325 = (v22399 + v22030)
  t326 = (v22415 + v22407)
  t327 = (v22519 | v22488)
  t328 = (v22540 * v22476)
  t329 = (v22568 ^ v22564)
  t330 = (v22570 * v22564)
  t331 = (v22581 >> 0x3c)
  t332 = (v22590 >> 0x20)
  t333 = (v22592 >> (zext<64>(extract<7:0>(v22583)) & 0x3f))
  t334 = (v22599 ^ v22577)
  t335 = (v22625 * v22564)
  t336 = (v22638 ^ v22636)
  t337 = (v22640 * v22636)
  t338 = (v22651 >> 0x3c)
  t339 = (v22660 >> 0x20)
  t340 = (v22662 >> (zext<64>(extract<7:0>(v22653)) & 0x3f))
  t341 = (v22669 ^ v22647)
  t342 = (v22676 * v22636)
  t343 = (v22683 ^ v22632)
  t344 = (v22694 * v22696)
  t345 = (v22696 - v22702)
  t346 = (v22736 ^ v22687)
  t347 = (v22702 + v22732)
  t348 = (v22738 - v22745)
  t349 = (v22803 + v22753)
  t350 = (v22805 * v22486)
  t351 = (v22745 + v22891)
  t352 = (v22884 - v22895)
  t353 = (v22905 + v22897)
  t354 = (v22698 - v22745)
  t355 = (v22925 - v22745)
  t356 = (v22915 - v22891)
  t357 = (v22932 - v22891)
  t358 = (v22990 + v22982)
  t359 = (v22891 + v22732)
  t360 = (v22704 - v23000)
  t361 = (v23032 - v23050)
  t362 = (v23040 + v23050)
  t363 = (v23097 * v23099)
  t364 = (v23099 - v23105)
  t365 = (v23107 + v23115)
  t366 = (v23125 | v22712)
  t367 = (v23134 * v23117)
  t368 = (v23101 - v23136)
  t369 = (v23140 - v23105)
  t370 = (v23148 + v23115)
  t371 = (v23117 - v23136)
  t372 = (v23136 + v16766)
  t373 = (v23194 + v23211)
  t374 = zext<?>(v23240)
  t375 = extract<63:56>(v2059)
  t376 = extract<55:48>(v2059)
  t377 = extract<47:40>(v2059)
  t378 = extract<39:32>(v2059)
  t379 = extract<31:24>(v2059)
  t380 = extract<23:16>(v2059)
  t381 = extract<15:8>(v2059)
  t382 = extract<63:56>(v2050)
  t383 = extract<55:48>(v2050)
  t384 = extract<47:40>(v2050)
  t385 = extract<39:32>(v2050)
  t386 = extract<31:24>(v2050)
  t387 = extract<23:16>(v2050)
  t388 = extract<15:8>(v2050)
  t389 = extract<63:56>(v2056)
  t390 = extract<55:48>(v2056)
  t391 = extract<47:40>(v2056)
  t392 = extract<39:32>(v2056)
  t393 = extract<31:24>(v2056)
  t394 = extract<23:16>(v2056)
  t395 = extract<15:8>(v2056)
  t396 = extract<63:56>(v2048)
  t397 = extract<55:48>(v2048)
  t398 = extract<47:40>(v2048)
  t399 = extract<39:32>(v2048)
  t400 = extract<31:24>(v2048)
  t401 = extract<23:16>(v2048)
  t402 = extract<15:8>(v2048)
  t403 = extract<63:56>(v2049)
  t404 = extract<55:48>(v2049)
  t405 = extract<47:40>(v2049)
  t406 = extract<39:32>(v2049)
  t407 = extract<31:24>(v2049)
  t408 = extract<23:16>(v2049)
  t409 = extract<15:8>(v2049)
  t410 = extract<63:56>(v2055)
  t411 = extract<55:48>(v2055)
  t412 = extract<47:40>(v2055)
  t413 = extract<39:32>(v2055)
  t414 = extract<31:24>(v2055)
  t415 = extract<23:16>(v2055)
  t416 = extract<15:8>(v2055)
  t417 = extract<63:56>(v2054)
  t418 = extract<55:48>(v2054)
  t419 = extract<47:40>(v2054)
  t420 = extract<39:32>(v2054)
  t421 = extract<31:24>(v2054)
  t422 = extract<23:16>(v2054)
  t423 = extract<15:8>(v2054)
  t424 = extract<63:56>(v2051)
  t425 = extract<55:48>(v2051)
  t426 = extract<47:40>(v2051)
  t427 = extract<39:32>(v2051)
  t428 = extract<31:24>(v2051)
  t429 = extract<23:16>(v2051)
  t430 = extract<15:8>(v2051)
  t431 = extract<63:56>(v2247)
  t432 = extract<55:48>(v2247)
  t433 = extract<47:40>(v2247)
  t434 = extract<39:32>(v2247)
  t435 = extract<31:24>(v2247)
  t436 = extract<23:16>(v2247)
  t437 = extract<15:8>(v2247)
  t438 = extract<63:56>(v2058)
  t439 = extract<55:48>(v2058)
  t440 = extract<47:40>(v2058)
  t441 = extract<39:32>(v2058)
  t442 = extract<31:24>(v2058)
  t443 = extract<23:16>(v2058)
  t444 = extract<15:8>(v2058)
  t445 = extract<63:56>(v2053)
  t446 = extract<55:48>(v2053)
  t447 = extract<47:40>(v2053)
  t448 = extract<39:32>(v2053)
  t449 = extract<31:24>(v2053)
  t450 = extract<23:16>(v2053)
  t451 = extract<15:8>(v2053)
  t452 = extract<63:56>(v2057)
  t453 = extract<55:48>(v2057)
  t454 = extract<47:40>(v2057)
  t455 = extract<39:32>(v2057)
  t456 = extract<31:24>(v2057)
  t457 = extract<23:16>(v2057)
  t458 = extract<15:8>(v2057)
  t459 = extract<63:56>(v2816)
  t460 = extract<55:48>(v2816)
  t461 = extract<47:40>(v2816)
  t462 = extract<39:32>(v2816)
  t463 = extract<31:24>(v2816)
  t464 = extract<23:16>(v2816)
  t465 = extract<15:8>(v2816)
  t466 = extract<63:56>(v2831)
  t467 = extract<55:48>(v2831)
  t468 = extract<47:40>(v2831)
  t469 = extract<39:32>(v2831)
  t470 = extract<31:24>(v2831)
  t471 = extract<23:16>(v2831)
  t472 = extract<15:8>(v2831)
  t473 = extract<63:56>(v2844)
  t474 = extract<55:48>(v2844)
  t475 = extract<47:40>(v2844)
  t476 = extract<39:32>(v2844)
  t477 = extract<31:24>(v2844)
  t478 = extract<23:16>(v2844)
  t479 = extract<15:8>(v2844)
  t480 = extract<63:56>(v2857)
  t481 = extract<55:48>(v2857)
  t482 = extract<47:40>(v2857)
  t483 = extract<39:32>(v2857)
  t484 = extract<31:24>(v2857)
  t485 = extract<23:16>(v2857)
  t486 = extract<15:8>(v2857)
  t487 = extract<63:56>(v2922)
  t488 = extract<55:48>(v2922)
  t489 = extract<47:40>(v2922)
  t490 = extract<39:32>(v2922)
  t491 = extract<31:24>(v2922)
  t492 = extract<23:16>(v2922)
  t493 = extract<15:8>(v2922)
  t494 = extract<63:56>(v2948)
  t495 = extract<55:48>(v2948)
  t496 = extract<47:40>(v2948)
  t497 = extract<39:32>(v2948)
  t498 = extract<31:24>(v2948)
  t499 = extract<23:16>(v2948)
  t500 = extract<15:8>(v2948)
  t501 = extract<63:56>(v2908)
  t502 = extract<55:48>(v2908)
  t503 = extract<47:40>(v2908)
  t504 = extract<39:32>(v2908)
  t505 = extract<31:24>(v2908)
  t506 = extract<23:16>(v2908)
  t507 = extract<15:8>(v2908)
  t508 = extract<63:56>(v2974)
  t509 = extract<55:48>(v2974)
  t510 = extract<47:40>(v2974)
  t511 = extract<39:32>(v2974)
  t512 = extract<31:24>(v2974)
  t513 = extract<23:16>(v2974)
  t514 = extract<15:8>(v2974)
  t515 = extract<63:56>(v5587)
  t516 = extract<55:48>(v5587)
  t517 = extract<47:40>(v5587)
  t518 = extract<39:32>(v5587)
  t519 = extract<31:24>(v5587)
  t520 = extract<23:16>(v5587)
  t521 = extract<15:8>(v5587)
  t522 = extract<63:56>(v9077)
  t523 = extract<55:48>(v9077)
  t524 = extract<47:40>(v9077)
  t525 = extract<39:32>(v9077)
  t526 = extract<31:24>(v9077)
  t527 = extract<23:16>(v9077)
  t528 = extract<15:8>(v9077)
  t529 = extract<63:56>(v9547)
  t530 = extract<55:48>(v9547)
  t531 = extract<47:40>(v9547)
  t532 = extract<39:32>(v9547)
  t533 = extract<31:24>(v9547)
  t534 = extract<23:16>(v9547)
  t535 = extract<15:8>(v9547)
  t536 = extract<31:0>(v9707)
  t537 = (v9711 & 0x7fffffff)
  t538 = -(v9714)
  t539 = extract<63:56>(v9699)
  t540 = extract<55:48>(v9699)
  t541 = extract<47:40>(v9699)
  t542 = extract<39:32>(v9699)
  t543 = extract<31:24>(v9699)
  t544 = extract<23:16>(v9699)
  t545 = extract<15:8>(v9699)
  t546 = (extract<31:0>(v9724) + extract<31:0>(v9746))
  t547 = (v9759 & 0x7fffffff)
  t548 = (((((~(v9740) & ~(v9744)) == 1) ? 0x1 : 0x0) & ((v9798 == 1) ? 0x1 : 0x0)) + extract<7:0>(v9786))
  t549 = zext<?>(v9826)
  t550 = extract<63:56>(v10018)
  t551 = extract<55:48>(v10018)
  t552 = extract<47:40>(v10018)
  t553 = extract<39:32>(v10018)
  t554 = extract<31:24>(v10018)
  t555 = extract<23:16>(v10018)
  t556 = extract<15:8>(v10018)
  t557 = extract<63:56>(v10117)
  t558 = extract<55:48>(v10117)
  t559 = extract<47:40>(v10117)
  t560 = extract<39:32>(v10117)
  t561 = extract<31:24>(v10117)
  t562 = extract<23:16>(v10117)
  t563 = extract<15:8>(v10117)
  t564 = extract<63:56>(v10861)
  t565 = extract<55:48>(v10861)
  t566 = extract<47:40>(v10861)
  t567 = extract<39:32>(v10861)
  t568 = extract<31:24>(v10861)
  t569 = extract<23:16>(v10861)
  t570 = extract<15:8>(v10861)
  t571 = extract<63:56>(v11307)
  t572 = extract<55:48>(v11307)
  t573 = extract<47:40>(v11307)
  t574 = extract<39:32>(v11307)
  t575 = extract<31:24>(v11307)
  t576 = extract<23:16>(v11307)
  t577 = extract<15:8>(v11307)
  t578 = extract<63:56>(v11347)
  t579 = extract<55:48>(v11347)
  t580 = extract<47:40>(v11347)
  t581 = extract<39:32>(v11347)
  t582 = extract<31:24>(v11347)
  t583 = extract<23:16>(v11347)
  t584 = extract<15:8>(v11347)
  t585 = extract<63:56>(v11360)
  t586 = extract<55:48>(v11360)
  t587 = extract<47:40>(v11360)
  t588 = extract<39:32>(v11360)
  t589 = extract<31:24>(v11360)
  t590 = extract<23:16>(v11360)
  t591 = extract<15:8>(v11360)
  t592 = extract<63:56>(v11373)
  t593 = extract<55:48>(v11373)
  t594 = extract<47:40>(v11373)
  t595 = extract<39:32>(v11373)
  t596 = extract<31:24>(v11373)
  t597 = extract<23:16>(v11373)
  t598 = extract<15:8>(v11373)
  t599 = extract<63:56>(v11519)
  t600 = extract<55:48>(v11519)
  t601 = extract<47:40>(v11519)
  t602 = extract<39:32>(v11519)
  t603 = extract<31:24>(v11519)
  t604 = extract<23:16>(v11519)
  t605 = extract<15:8>(v11519)
  t606 = extract<63:56>(v11532)
  t607 = extract<55:48>(v11532)
  t608 = extract<47:40>(v11532)
  t609 = extract<39:32>(v11532)
  t610 = extract<31:24>(v11532)
  t611 = extract<23:16>(v11532)
  t612 = extract<15:8>(v11532)
  t613 = extract<63:56>(v11562)
  t614 = extract<55:48>(v11562)
  t615 = extract<47:40>(v11562)
  t616 = extract<39:32>(v11562)
  t617 = extract<31:24>(v11562)
  t618 = extract<23:16>(v11562)
  t619 = extract<15:8>(v11562)
  t620 = extract<63:56>(v11588)
  t621 = extract<55:48>(v11588)
  t622 = extract<47:40>(v11588)
  t623 = extract<39:32>(v11588)
  t624 = extract<31:24>(v11588)
  t625 = extract<23:16>(v11588)
  t626 = extract<15:8>(v11588)
  t627 = extract<63:56>(v11614)
  t628 = extract<55:48>(v11614)
  t629 = extract<47:40>(v11614)
  t630 = extract<39:32>(v11614)
  t631 = extract<31:24>(v11614)
  t632 = extract<23:16>(v11614)
  t633 = extract<15:8>(v11614)
  t634 = (v11642 - v11633)
  t635 = (extract<31:0>(v11649) + zext<?>(v11658))
  t636 = extract<63:56>(v11545)
  t637 = extract<55:48>(v11545)
  t638 = extract<47:40>(v11545)
  t639 = extract<39:32>(v11545)
  t640 = extract<31:24>(v11545)
  t641 = extract<23:16>(v11545)
  t642 = extract<15:8>(v11545)
  t643 = extract<63:56>(v11547)
  t644 = extract<55:48>(v11547)
  t645 = extract<47:40>(v11547)
  t646 = extract<39:32>(v11547)
  t647 = extract<31:24>(v11547)
  t648 = extract<23:16>(v11547)
  t649 = extract<15:8>(v11547)
  t650 = (v12664 - v12671)
  t651 = (extract<31:0>(v12722) & extract<31:0>(v12611))
  t652 = extract<63:56>(v12765)
  t653 = extract<55:48>(v12765)
  t654 = extract<47:40>(v12765)
  t655 = extract<39:32>(v12765)
  t656 = extract<31:24>(v12764)
  t657 = extract<23:16>(v12764)
  t658 = extract<15:8>(v12764)
  t659 = (extract<31:0>(v13991) & 0x1)
  t660 = extract<63:56>(v14054)
  t661 = extract<55:48>(v14054)
  t662 = extract<47:40>(v14054)
  t663 = extract<39:32>(v14054)
  t664 = extract<31:24>(v14054)
  t665 = extract<23:16>(v14054)
  t666 = extract<15:8>(v14054)
  t667 = extract<63:56>(v14001)
  t668 = extract<55:48>(v14001)
  t669 = extract<47:40>(v14001)
  t670 = extract<39:32>(v14001)
  t671 = extract<31:24>(v13993)
  t672 = extract<23:16>(v13993)
  t673 = extract<15:8>(v13993)
  t674 = extract<63:56>(v14159)
  t675 = extract<55:48>(v14159)
  t676 = extract<47:40>(v14159)
  t677 = extract<39:32>(v14159)
  t678 = extract<31:24>(v14159)
  t679 = extract<23:16>(v14159)
  t680 = extract<15:8>(v14159)
  t681 = extract<63:56>(v14665)
  t682 = extract<55:48>(v14665)
  t683 = extract<47:40>(v14665)
  t684 = extract<39:32>(v14665)
  t685 = extract<31:24>(v14665)
  t686 = extract<23:16>(v14665)
  t687 = extract<15:8>(v14665)
  t688 = extract<63:56>(v14889)
  t689 = extract<55:48>(v14889)
  t690 = extract<47:40>(v14889)
  t691 = extract<39:32>(v14889)
  t692 = extract<31:24>(v14889)
  t693 = extract<23:16>(v14889)
  t694 = extract<15:8>(v14889)
  t695 = extract<63:56>(v14317)
  t696 = extract<55:48>(v14317)
  t697 = extract<47:40>(v14317)
  t698 = extract<39:32>(v14317)
  t699 = extract<31:24>(v14317)
  t700 = extract<23:16>(v14317)
  t701 = extract<15:8>(v14317)
  t702 = extract<63:56>(v14470)
  t703 = extract<55:48>(v14470)
  t704 = extract<47:40>(v14470)
  t705 = extract<39:32>(v14470)
  t706 = extract<31:24>(v14470)
  t707 = extract<23:16>(v14470)
  t708 = extract<15:8>(v14470)
  t709 = extract<63:56>(v14613)
  t710 = extract<55:48>(v14613)
  t711 = extract<47:40>(v14613)
  t712 = extract<39:32>(v14613)
  t713 = extract<31:24>(v14613)
  t714 = extract<23:16>(v14613)
  t715 = extract<15:8>(v14613)
  t716 = extract<63:56>(v14935)
  t717 = extract<55:48>(v14935)
  t718 = extract<47:40>(v14935)
  t719 = extract<39:32>(v14935)
  t720 = extract<31:24>(v14935)
  t721 = extract<23:16>(v14935)
  t722 = extract<15:8>(v14935)
  t723 = extract<63:56>(v14823)
  t724 = extract<55:48>(v14823)
  t725 = extract<47:40>(v14823)
  t726 = extract<39:32>(v14823)
  t727 = extract<31:24>(v14823)
  t728 = extract<23:16>(v14823)
  t729 = extract<15:8>(v14823)
  t730 = extract<63:56>(v14988)
  t731 = extract<55:48>(v14988)
  t732 = extract<47:40>(v14988)
  t733 = extract<39:32>(v14988)
  t734 = extract<31:24>(v14988)
  t735 = extract<23:16>(v14988)
  t736 = extract<15:8>(v14988)
  t737 = extract<63:56>(v15017)
  t738 = extract<55:48>(v15017)
  t739 = extract<47:40>(v15017)
  t740 = extract<39:32>(v15017)
  t741 = extract<31:24>(v15017)
  t742 = extract<23:16>(v15017)
  t743 = extract<15:8>(v15017)
  t744 = extract<63:56>(v15144)
  t745 = extract<55:48>(v15144)
  t746 = extract<47:40>(v15144)
  t747 = extract<39:32>(v15144)
  t748 = extract<31:24>(v15144)
  t749 = extract<23:16>(v15144)
  t750 = extract<15:8>(v15144)
  t751 = extract<63:56>(v15173)
  t752 = extract<55:48>(v15173)
  t753 = extract<47:40>(v15173)
  t754 = extract<39:32>(v15173)
  t755 = extract<31:24>(v15173)
  t756 = extract<23:16>(v15173)
  t757 = extract<15:8>(v15173)
  t758 = extract<63:56>(v15466)
  t759 = extract<55:48>(v15466)
  t760 = extract<47:40>(v15466)
  t761 = extract<39:32>(v15466)
  t762 = extract<31:24>(v15466)
  t763 = extract<23:16>(v15466)
  t764 = extract<15:8>(v15466)
  t765 = extract<63:56>(v15432)
  t766 = extract<55:48>(v15432)
  t767 = extract<47:40>(v15432)
  t768 = extract<39:32>(v15432)
  t769 = extract<31:24>(v15432)
  t770 = extract<23:16>(v15432)
  t771 = extract<15:8>(v15432)
  t772 = extract<63:56>(v15581)
  t773 = extract<55:48>(v15581)
  t774 = extract<47:40>(v15581)
  t775 = extract<39:32>(v15581)
  t776 = extract<31:24>(v15581)
  t777 = extract<23:16>(v15581)
  t778 = extract<15:8>(v15581)
  t779 = extract<63:56>(v15438)
  t780 = extract<55:48>(v15438)
  t781 = extract<47:40>(v15438)
  t782 = extract<39:32>(v15438)
  t783 = extract<31:24>(v15438)
  t784 = extract<23:16>(v15438)
  t785 = extract<15:8>(v15438)
  t786 = extract<63:56>(v15571)
  t787 = extract<55:48>(v15571)
  t788 = extract<47:40>(v15571)
  t789 = extract<39:32>(v15571)
  t790 = extract<31:24>(v15571)
  t791 = extract<23:16>(v15571)
  t792 = extract<15:8>(v15571)
  t793 = extract<63:56>(v15446)
  t794 = extract<55:48>(v15446)
  t795 = extract<47:40>(v15446)
  t796 = extract<39:32>(v15446)
  t797 = extract<31:24>(v15446)
  t798 = extract<23:16>(v15446)
  t799 = extract<15:8>(v15446)
  t800 = extract<63:56>(v15448)
  t801 = extract<55:48>(v15448)
  t802 = extract<47:40>(v15448)
  t803 = extract<39:32>(v15448)
  t804 = extract<31:24>(v15448)
  t805 = extract<23:16>(v15448)
  t806 = extract<15:8>(v15448)
  t807 = extract<63:56>(v15454)
  t808 = extract<55:48>(v15454)
  t809 = extract<47:40>(v15454)
  t810 = extract<39:32>(v15454)
  t811 = extract<31:24>(v15454)
  t812 = extract<23:16>(v15454)
  t813 = extract<15:8>(v15454)
  t814 = extract<63:56>(v15458)
  t815 = extract<55:48>(v15458)
  t816 = extract<47:40>(v15458)
  t817 = extract<39:32>(v15458)
  t818 = extract<31:24>(v15458)
  t819 = extract<23:16>(v15458)
  t820 = extract<15:8>(v15458)
  t821 = extract<63:56>(v15460)
  t822 = extract<55:48>(v15460)
  t823 = extract<47:40>(v15460)
  t824 = extract<39:32>(v15460)
  t825 = extract<31:24>(v15460)
  t826 = extract<23:16>(v15460)
  t827 = extract<15:8>(v15460)
  t828 = extract<63:56>(v15773)
  t829 = extract<55:48>(v15773)
  t830 = extract<47:40>(v15773)
  t831 = extract<39:32>(v15773)
  t832 = extract<31:24>(v15773)
  t833 = extract<23:16>(v15773)
  t834 = extract<15:8>(v15773)
  t835 = extract<63:56>(v15468)
  t836 = extract<55:48>(v15468)
  t837 = extract<47:40>(v15468)
  t838 = extract<39:32>(v15468)
  t839 = extract<31:24>(v15468)
  t840 = extract<23:16>(v15468)
  t841 = extract<15:8>(v15468)
  t842 = extract<63:56>(v15474)
  t843 = extract<55:48>(v15474)
  t844 = extract<47:40>(v15474)
  t845 = extract<39:32>(v15474)
  t846 = extract<31:24>(v15474)
  t847 = extract<23:16>(v15474)
  t848 = extract<15:8>(v15474)
  t849 = extract<63:56>(v15478)
  t850 = extract<55:48>(v15478)
  t851 = extract<47:40>(v15478)
  t852 = extract<39:32>(v15478)
  t853 = extract<31:24>(v15478)
  t854 = extract<23:16>(v15478)
  t855 = extract<15:8>(v15478)
  t856 = extract<63:56>(v15488)
  t857 = extract<55:48>(v15488)
  t858 = extract<47:40>(v15488)
  t859 = extract<39:32>(v15488)
  t860 = extract<31:24>(v15488)
  t861 = extract<23:16>(v15488)
  t862 = extract<15:8>(v15488)
  t863 = extract<63:56>(v16342)
  t864 = extract<55:48>(v16342)
  t865 = extract<47:40>(v16342)
  t866 = extract<39:32>(v16342)
  t867 = extract<31:24>(v16342)
  t868 = extract<23:16>(v16342)
  t869 = extract<15:8>(v16342)
  t870 = extract<63:56>(v16357)
  t871 = extract<55:48>(v16357)
  t872 = extract<47:40>(v16357)
  t873 = extract<39:32>(v16357)
  t874 = extract<31:24>(v16357)
  t875 = extract<23:16>(v16357)
  t876 = extract<15:8>(v16357)
  t877 = extract<63:56>(v16370)
  t878 = extract<55:48>(v16370)
  t879 = extract<47:40>(v16370)
  t880 = extract<39:32>(v16370)
  t881 = extract<31:24>(v16370)
  t882 = extract<23:16>(v16370)
  t883 = extract<15:8>(v16370)
  t884 = extract<63:56>(v16383)
  t885 = extract<55:48>(v16383)
  t886 = extract<47:40>(v16383)
  t887 = extract<39:32>(v16383)
  t888 = extract<31:24>(v16383)
  t889 = extract<23:16>(v16383)
  t890 = extract<15:8>(v16383)
  t891 = extract<63:56>(v16448)
  t892 = extract<55:48>(v16448)
  t893 = extract<47:40>(v16448)
  t894 = extract<39:32>(v16448)
  t895 = extract<31:24>(v16448)
  t896 = extract<23:16>(v16448)
  t897 = extract<15:8>(v16448)
  t898 = extract<63:56>(v16461)
  t899 = extract<55:48>(v16461)
  t900 = extract<47:40>(v16461)
  t901 = extract<39:32>(v16461)
  t902 = extract<31:24>(v16461)
  t903 = extract<23:16>(v16461)
  t904 = extract<15:8>(v16461)
  t905 = extract<63:56>(v16474)
  t906 = extract<55:48>(v16474)
  t907 = extract<47:40>(v16474)
  t908 = extract<39:32>(v16474)
  t909 = extract<31:24>(v16474)
  t910 = extract<23:16>(v16474)
  t911 = extract<15:8>(v16474)
  t912 = extract<63:56>(v16434)
  t913 = extract<55:48>(v16434)
  t914 = extract<47:40>(v16434)
  t915 = extract<39:32>(v16434)
  t916 = extract<31:24>(v16434)
  t917 = extract<23:16>(v16434)
  t918 = extract<15:8>(v16434)
  t919 = extract<63:56>(v16500)
  t920 = extract<55:48>(v16500)
  t921 = extract<47:40>(v16500)
  t922 = extract<39:32>(v16500)
  t923 = extract<31:24>(v16500)
  t924 = extract<23:16>(v16500)
  t925 = extract<15:8>(v16500)
  t926 = extract<63:56>(v19113)
  t927 = extract<55:48>(v19113)
  t928 = extract<47:40>(v19113)
  t929 = extract<39:32>(v19113)
  t930 = extract<31:24>(v19113)
  t931 = extract<23:16>(v19113)
  t932 = extract<15:8>(v19113)
  t933 = (v21161 - v21168)
  t934 = (extract<31:0>(v21185) & 0x1)
  t935 = (v21244 - v21251)
  t936 = (v21321 - v21328)
  t937 = (extract<31:0>(v21340) & extract<31:0>(v21268))
  t938 = (v21342 & v21236)
  t939 = extract<63:56>(v21393)
  t940 = extract<55:48>(v21393)
  t941 = extract<47:40>(v21393)
  t942 = extract<39:32>(v21393)
  t943 = extract<31:24>(v21392)
  t944 = extract<23:16>(v21392)
  t945 = extract<15:8>(v21392)
  t946 = extract<63:56>(v21422)
  t947 = extract<55:48>(v21422)
  t948 = extract<47:40>(v21422)
  t949 = extract<39:32>(v21422)
  t950 = extract<31:24>(v21422)
  t951 = extract<23:16>(v21422)
  t952 = extract<15:8>(v21422)
  t953 = extract<63:56>(v22442)
  t954 = extract<55:48>(v22442)
  t955 = extract<47:40>(v22442)
  t956 = extract<39:32>(v22442)
  t957 = extract<31:24>(v22442)
  t958 = extract<23:16>(v22442)
  t959 = extract<15:8>(v22442)
  t960 = extract<63:56>(v22488)
  t961 = extract<55:48>(v22488)
  t962 = extract<47:40>(v22488)
  t963 = extract<39:32>(v22488)
  t964 = extract<63:56>(v22450)
  t965 = extract<55:48>(v22450)
  t966 = extract<47:40>(v22450)
  t967 = extract<39:32>(v22450)
  t968 = extract<31:24>(v22450)
  t969 = extract<23:16>(v22450)
  t970 = extract<15:8>(v22450)
  t971 = extract<63:56>(v22606)
  t972 = extract<55:48>(v22606)
  t973 = extract<47:40>(v22606)
  t974 = extract<39:32>(v22606)
  t975 = extract<31:24>(v22606)
  t976 = extract<23:16>(v22606)
  t977 = extract<15:8>(v22606)
  t978 = extract<63:56>(v23076)
  t979 = extract<55:48>(v23076)
  t980 = extract<47:40>(v23076)
  t981 = extract<39:32>(v23076)
  t982 = extract<31:24>(v23076)
  t983 = extract<23:16>(v23076)
  t984 = extract<15:8>(v23076)
  t985 = extract<31:0>(v23236)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180cee21a: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f75f69: mov rbp, rsp
    rbp = v2770;

    // 0x180f75f7a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f75f85: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f75f91: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180f75f96: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x180f75fa2: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x180f75fb1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x180f75fb9: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180f75fc8: mov rcx, rbx
    rcx = v2861;

    // 0x180f75fcb: sub rcx, rdx
    rcx = t1;

    // 0x180f75ff3: mov r11, qword ptr [r12 + 0xa0]
    r11 = v2055;

    // 0x180f76003: imul rcx, rax
    rcx = v2865;

    // 0x180f76007: mov r14, rax
    r14 = v2912;

    // 0x180f7600a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v2398;

    // 0x180f76012: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x180f76030: mov rax, qword ptr [r12 + 0x138]
    rax = v2053;

    // 0x180f7603f: mov r10, qword ptr [r12 + 0x170]
    r10 = v2411;

    // 0x180f7604e: mov r15, qword ptr [r12 + 0x178]
    r15 = v2057;

    // 0x180f7606f: mov rcx, rax
    rcx = v2976;

    // 0x180f76081: or rcx, rsi
    rcx = v2993;

    // 0x180f7609b: mov rax, r8
    rax = v2829;

    // 0x180f760a4: mov rsi, rbx
    rsi = v2861;

    // 0x180f760aa: imul rsi, r14
    rsi = v3070;

    // 0x180f760cc: mov rcx, rbx
    rcx = v2861;

    // 0x180f760d6: sub rcx, r11
    rcx = t2;

    // 0x180f760d9: imul rcx, r14
    rcx = v3125;

    // 0x180f760ee: mov rsi, rbx
    rsi = v2861;

    // 0x180f760f4: mov rdi, rsi
    rdi = v3159;

    // 0x180f76107: imul r8, r14
    r8 = v3179;

    // 0x180f7616b: imul rdi, r14
    rdi = v3291;

    // 0x180f761bc: mov rsi, rdx
    rsi = v3384;

    // 0x180f761bf: mov r11, rdx
    r11 = v3384;

    // 0x180f761d2: mov rdx, r13
    rdx = v2920;

    // 0x180f761f0: mov r12, r10
    r12 = v3442;

    // 0x180f761f3: add r8, rdi
    r8 = v3434;

    // 0x180f76203: mov rcx, r11
    rcx = v3394;

    // 0x180f76216: mov rcx, rbx
    rcx = v2861;

    // 0x180f7621d: sub rcx, r15
    rcx = t3;

    // 0x180f76220: imul rcx, r14
    rcx = v3505;

    // 0x180f76224: mov rax, qword ptr [rcx + r15]
    rax = v3330;

    // 0x180f7622f: imul r8, r14
    r8 = v3455;

    // 0x180f76233: mov r13, r14
    r13 = v2918;

    // 0x180f76244: mov r10, rax
    r10 = v3536;

    // 0x180f76247: xor r10, r9
    r10 = v3538;

    // 0x180f7624e: mov rcx, r10
    rcx = v3549;

    // 0x180f76255: mov r8, r10
    r8 = v3549;

    // 0x180f76269: mov r14, rax
    r14 = v3536;

    // 0x180f7626c: xor r14, rbx
    r14 = v3578;

    // 0x180f76273: mov rcx, r14
    rcx = v3589;

    // 0x180f7627a: mov r15, r14
    r15 = v3589;

    // 0x180f762af: mov r15, rax
    r15 = v3536;

    // 0x180f762b2: mov r10, rax
    r10 = v3536;

    // 0x180f762b5: xor r10, r9
    r10 = v3659;

    // 0x180f762bc: mov rcx, r10
    rcx = v3672;

    // 0x180f762c3: mov r14, r10
    r14 = v3672;

    // 0x180f762d7: mov rax, r12
    rax = v3453;

    // 0x180f762fc: mov r14, r15
    r14 = v3661;

    // 0x180f762ff: mov r12, r15
    r12 = v3661;

    // 0x180f76306: xor r14, r10
    r14 = v3751;

    // 0x180f7630d: mov rcx, r14
    rcx = v3775;

    // 0x180f76314: mov r15, r14
    r15 = v3775;

    // 0x180f76340: imul rcx, rdi
    rcx = v3484;

    // 0x180f76369: mov rcx, r11
    rcx = v3394;

    // 0x180f76383: imul rdi, r13
    rdi = v3883;

    // 0x180f7639a: mov rdi, r12
    rdi = v3755;

    // 0x180f763a1: or rdi, rcx
    rdi = v3948;

    // 0x180f763ae: mov r14, rdi
    r14 = v3970;

    // 0x180f763b1: xor r14, rbx
    r14 = v3977;

    // 0x180f763b8: mov rcx, r14
    rcx = v3988;

    // 0x180f763bf: mov r10, r14
    r10 = v3988;

    // 0x180f763d3: mov r12, rdi
    r12 = v3970;

    // 0x180f763d6: xor r12, r15
    r12 = v4017;

    // 0x180f763dd: mov rcx, r12
    rcx = v4028;

    // 0x180f763e4: mov r9, r12
    r9 = v4028;

    // 0x180f76419: mov r14, rdi
    r14 = v3970;

    // 0x180f7641c: xor r14, r10
    r14 = v4098;

    // 0x180f76423: mov rcx, r14
    rcx = v4109;

    // 0x180f7642a: mov r15, r14
    r15 = v4109;

    // 0x180f7645b: xor rdi, r14
    rdi = v4175;

    // 0x180f76462: mov rcx, rdi
    rcx = v4184;

    // 0x180f76469: mov r15, rdi
    r15 = v4184;

    // 0x180f764ae: imul r8, rax
    r8 = v3923;

    // 0x180f764bf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v2859;

    // 0x180f764c6: mov r10, r11
    r10 = v3394;

    // 0x180f764d9: imul rcx, r13
    rcx = v4294;

    // 0x180f764f1: mov r15, rdx
    r15 = v4339;

    // 0x180f764f4: xor r15, r14
    r15 = v4341;

    // 0x180f764fb: mov rcx, r15
    rcx = v4352;

    // 0x180f76502: mov r10, r15
    r10 = v4352;

    // 0x180f76516: mov rax, rdx
    rax = v4339;

    // 0x180f76519: xor rax, r12
    rax = v4381;

    // 0x180f76520: mov rcx, rax
    rcx = v4392;

    // 0x180f76527: mov r13, rax
    r13 = v4392;

    // 0x180f7655d: mov r15, rdx
    r15 = v4339;

    // 0x180f76560: xor r15, rax
    r15 = v4462;

    // 0x180f76567: mov rcx, r15
    rcx = v4473;

    // 0x180f7656e: mov r12, r15
    r12 = v4473;

    // 0x180f7659c: mov r12, rdx
    r12 = v4339;

    // 0x180f765a3: xor r12, r15
    r12 = v4532;

    // 0x180f765aa: mov rcx, r12
    rcx = v4554;

    // 0x180f765b1: mov r13, r12
    r13 = v4554;

    // 0x180f765e6: imul rax, r9
    rax = v4325;

    // 0x180f765ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v3416;

    // 0x180f7660e: mov r11, rsi
    r11 = v4304;

    // 0x180f76611: mov r12, qword ptr [rbp - 0xd8]
    r12 = v3394;

    // 0x180f76618: mov rax, r12
    rax = v4693;

    // 0x180f7662b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3534;

    // 0x180f7662f: imul rcx, rsi
    rcx = v4674;

    // 0x180f76646: or r9, rdx
    r9 = v4339;

    // 0x180f76653: mov rax, r9
    rax = v4743;

    // 0x180f76656: xor rax, rbx
    rax = v4750;

    // 0x180f7665d: mov rcx, rax
    rcx = v4761;

    // 0x180f76664: mov r8, rax
    r8 = v4761;

    // 0x180f7667b: mov r15, r9
    r15 = v4743;

    // 0x180f7667e: xor r15, rax
    r15 = v4797;

    // 0x180f76685: mov rcx, r15
    rcx = v4808;

    // 0x180f7668c: mov r14, r15
    r14 = v4808;

    // 0x180f766be: mov r8, r9
    r8 = v4743;

    // 0x180f766c1: xor r8, rax
    r8 = v4871;

    // 0x180f766c8: mov rcx, r8
    rcx = v4882;

    // 0x180f766cf: mov r15, r8
    r15 = v4882;

    // 0x180f76702: xor r9, rax
    r9 = v4945;

    // 0x180f76709: mov rcx, r9
    rcx = v4954;

    // 0x180f76710: mov r15, r9
    r15 = v4954;

    // 0x180f76739: mov rdx, qword ptr [rbp - 0x20]
    rdx = v4277;

    // 0x180f7674f: imul rax, r10
    rax = v4707;

    // 0x180f76756: mov r9, r13
    r9 = v4654;

    // 0x180f76776: mov r11, r12
    r11 = v4693;

    // 0x180f76779: mov rax, r12
    rax = v4693;

    // 0x180f7678c: imul rcx, rsi
    rcx = v5077;

    // 0x180f767a4: mov r13, rax
    r13 = v5122;

    // 0x180f767a7: mov rsi, rax
    rsi = v5122;

    // 0x180f767aa: xor r13, r12
    r13 = v5124;

    // 0x180f767b1: mov rcx, r13
    rcx = v5137;

    // 0x180f767b8: mov r15, r13
    r15 = v5137;

    // 0x180f767cc: mov r8, rsi
    r8 = v5128;

    // 0x180f767cf: xor r8, rax
    r8 = v5166;

    // 0x180f767d6: mov rcx, r8
    rcx = v5177;

    // 0x180f767dd: mov rdi, r8
    rdi = v5177;

    // 0x180f76813: mov rdi, rsi
    rdi = v5128;

    // 0x180f7681a: xor rdi, rax
    rdi = v5247;

    // 0x180f76821: mov rcx, rdi
    rcx = v5269;

    // 0x180f76828: mov r8, rdi
    r8 = v5269;

    // 0x180f76857: mov rdi, rsi
    rdi = v5128;

    // 0x180f7685a: xor rdi, rax
    rdi = v5328;

    // 0x180f76861: mov rcx, rdi
    rcx = v5339;

    // 0x180f76868: mov r8, rdi
    r8 = v5339;

    // 0x180f768b3: imul r10, rax
    r10 = v5108;

    // 0x180f768ba: mov r10, rsi
    r10 = v5471;

    // 0x180f768c7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2859;

    // 0x180f768ce: mov rdx, r11
    rdx = v5094;

    // 0x180f768e1: imul rsi, rax
    rsi = v5504;

    // 0x180f768e5: mov rax, qword ptr [rbp - 0x18]
    rax = v2920;

    // 0x180f768e9: mov r8, qword ptr [rbp - 0x70]
    r8 = v2974;

    // 0x180f768ed: sub rax, r8
    rax = t4;

    // 0x180f768f0: add rax, rcx
    rax = t5;

    // 0x180f76900: sub rax, rcx
    rax = t6;

    // 0x180f76903: mov rdx, rax
    rdx = v5545;

    // 0x180f76910: add rax, rdx
    rax = t7;

    // 0x180f76913: add rax, rsi
    rax = t8;

    // 0x180f76916: add rcx, r8
    rcx = t9;

    // 0x180f76919: mov r9, qword ptr [rbp - 0x60]
    r9 = v3534;

    // 0x180f7691d: imul rax, r9
    rax = v5565;

    // 0x180f76921: add rcx, rax
    rcx = t10;

    // 0x180f7693c: mov rcx, r11
    rcx = v5094;

    // 0x180f7695d: mov r8, qword ptr [rbp - 0x80]
    r8 = v3661;

    // 0x180f76961: mov rsi, r8
    rsi = v5659;

    // 0x180f76964: xor rsi, rdx
    rsi = v5657;

    // 0x180f7696b: mov rcx, rsi
    rcx = v5670;

    // 0x180f76972: mov rax, rsi
    rax = v5670;

    // 0x180f76989: mov rdi, r8
    rdi = v5659;

    // 0x180f7698c: xor rdi, rsi
    rdi = v5706;

    // 0x180f76993: mov rcx, rdi
    rcx = v5717;

    // 0x180f7699a: mov r11, rdi
    r11 = v5717;

    // 0x180f769bc: mov rsi, r8
    rsi = v5659;

    // 0x180f769bf: xor rsi, rdx
    rsi = v5768;

    // 0x180f769c6: mov rcx, rsi
    rcx = v5779;

    // 0x180f769cd: mov rdi, rsi
    rdi = v5779;

    // 0x180f76a02: imul r10, r9
    r10 = v5479;

    // 0x180f76a1f: mov rsi, r8
    rsi = v5659;

    // 0x180f76a22: xor rsi, rdx
    rsi = v5886;

    // 0x180f76a29: mov rcx, rsi
    rcx = v5897;

    // 0x180f76a30: mov rdi, rsi
    rdi = v5897;

    // 0x180f76a56: mov rdi, rdx
    rdi = v5961;

    // 0x180f76a59: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4339;

    // 0x180f76a61: add rcx, qword ptr [rbp - 0x50]
    rcx = v4723;

    // 0x180f76a6f: mov rsi, rcx
    rsi = v5974;

    // 0x180f76a72: mov r15, rcx
    r15 = v5974;

    // 0x180f76a75: xor rsi, rdx
    rsi = v5982;

    // 0x180f76a7c: mov rcx, rsi
    rcx = v5995;

    // 0x180f76a83: mov r9, rsi
    r9 = v5995;

    // 0x180f76a9a: mov r12, r9
    r12 = v6049;

    // 0x180f76aa7: mov rdx, r15
    rdx = v5986;

    // 0x180f76aaa: xor rdx, rax
    rdx = v6055;

    // 0x180f76ab1: mov rcx, rdx
    rcx = v6066;

    // 0x180f76ab8: mov rsi, rdx
    rsi = v6066;

    // 0x180f76ac9: mov r13, qword ptr [rbp - 0x78]
    r13 = v3453;

    // 0x180f76aef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5128;

    // 0x180f76af7: or rcx, r8
    rcx = v5659;

    // 0x180f76b04: mov rdx, rcx
    rdx = v6161;

    // 0x180f76b07: mov rbx, rcx
    rbx = v6161;

    // 0x180f76b0a: xor rdx, rax
    rdx = v6168;

    // 0x180f76b11: mov rcx, rdx
    rcx = v6181;

    // 0x180f76b18: mov rsi, rdx
    rsi = v6181;

    // 0x180f76b1f: shr rsi, cl
    rsi = v6196;

    // 0x180f76b29: mov rdi, rsi
    rdi = v6217;

    // 0x180f76b3a: mov rdx, rbx
    rdx = v6172;

    // 0x180f76b3d: xor rdx, rax
    rdx = v6234;

    // 0x180f76b44: mov rcx, rdx
    rcx = v6245;

    // 0x180f76b4b: mov rsi, rdx
    rsi = v6245;

    // 0x180f76b84: mov r9, qword ptr [rbp - 0x48]
    r9 = v3948;

    // 0x180f76b88: mov rsi, r9
    rsi = v6317;

    // 0x180f76b8b: xor rsi, rax
    rsi = v6315;

    // 0x180f76b92: mov rcx, rsi
    rcx = v6328;

    // 0x180f76b99: mov r10, rsi
    r10 = v6328;

    // 0x180f76bb4: mov rsi, r9
    rsi = v6317;

    // 0x180f76bb7: xor rsi, rax
    rsi = v6368;

    // 0x180f76bbe: mov rcx, rsi
    rcx = v6379;

    // 0x180f76bc5: mov r8, rsi
    r8 = v6379;

    // 0x180f76bff: mov rsi, r15
    rsi = v5986;

    // 0x180f76c06: mov r8, r15
    r8 = v5986;

    // 0x180f76c09: xor r8, rax
    r8 = v6456;

    // 0x180f76c10: mov rcx, r8
    rcx = v6480;

    // 0x180f76c17: mov r15, r8
    r15 = v6480;

    // 0x180f76c28: mov rdx, r12
    rdx = v6053;

    // 0x180f76c57: mov r8, rsi
    r8 = v6458;

    // 0x180f76c5a: xor r8, rax
    r8 = v6563;

    // 0x180f76c61: mov rcx, r8
    rcx = v6574;

    // 0x180f76c68: mov r12, r8
    r12 = v6574;

    // 0x180f76c9e: mov r12, r9
    r12 = v6317;

    // 0x180f76ca1: xor r12, rax
    r12 = v6644;

    // 0x180f76ca8: mov rcx, r12
    rcx = v6655;

    // 0x180f76caf: mov r8, r12
    r8 = v6655;

    // 0x180f76cb6: shr r8, cl
    r8 = v6670;

    // 0x180f76cec: mov rsi, rbx
    rsi = v6172;

    // 0x180f76cf3: mov rax, rbx
    rax = v6172;

    // 0x180f76cf6: xor rax, rdx
    rax = v6736;

    // 0x180f76cfd: mov rcx, rax
    rcx = v6760;

    // 0x180f76d04: mov r8, rax
    r8 = v6760;

    // 0x180f76d15: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6217;

    // 0x180f76d3c: mov rax, rsi
    rax = v6738;

    // 0x180f76d3f: xor rax, rdi
    rax = v6832;

    // 0x180f76d46: mov rcx, rax
    rcx = v6843;

    // 0x180f76d4d: mov r8, rax
    r8 = v6843;

    // 0x180f76d54: shr r8, cl
    r8 = v6858;

    // 0x180f76d82: xor r9, rax
    r9 = v6913;

    // 0x180f76d89: mov rcx, r9
    rcx = v6922;

    // 0x180f76d90: mov r8, r9
    r8 = v6922;

    // 0x180f76ddd: mov r15, rsi
    r15 = v7043;

    // 0x180f76de5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5608;

    // 0x180f76dfa: add rax, r13
    rax = v7075;

    // 0x180f76dfd: mov r11, rax
    r11 = v7083;

    // 0x180f76e0a: mov r9, qword ptr [rbp - 0x58]
    r9 = v2976;

    // 0x180f76e0e: mov rsi, r9
    rsi = v7095;

    // 0x180f76e11: xor rsi, rax
    rsi = v7093;

    // 0x180f76e18: mov rcx, rsi
    rcx = v7106;

    // 0x180f76e1f: mov r10, rsi
    r10 = v7106;

    // 0x180f76e33: mov r8, r9
    r8 = v7095;

    // 0x180f76e36: xor r8, rdi
    r8 = v7135;

    // 0x180f76e3d: mov rcx, r8
    rcx = v7146;

    // 0x180f76e44: mov rdx, r8
    rdx = v7146;

    // 0x180f76e66: mov rdi, r9
    rdi = v7095;

    // 0x180f76e69: xor rdi, rsi
    rdi = v7197;

    // 0x180f76e70: mov rcx, rdi
    rcx = v7208;

    // 0x180f76e77: mov rax, rdi
    rax = v7208;

    // 0x180f76e95: mov rdi, r9
    rdi = v7095;

    // 0x180f76e98: xor rdi, rsi
    rdi = v7255;

    // 0x180f76e9f: mov rcx, rdi
    rcx = v7266;

    // 0x180f76ea6: mov r8, rdi
    r8 = v7266;

    // 0x180f76ed4: mov r12, qword ptr [rbp - 0x60]
    r12 = v3534;

    // 0x180f76ed8: imul r11, r12
    r11 = v7091;

    // 0x180f76f0a: mov r8, r9
    r8 = v7095;

    // 0x180f76f0d: xor r8, rdi
    r8 = v7392;

    // 0x180f76f14: mov rcx, r8
    rcx = v7403;

    // 0x180f76f17: mov r9, r8
    r9 = v7403;

    // 0x180f76f41: mov r10, rdx
    r10 = v7467;

    // 0x180f76f4e: mov r8, qword ptr [rbp - 0x90]
    r8 = v2935;

    // 0x180f76f55: mov rdi, r8
    rdi = v7473;

    // 0x180f76f5f: mov rcx, rdi
    rcx = v7484;

    // 0x180f76f66: mov r9, rdi
    r9 = v7484;

    // 0x180f76f88: mov rsi, r8
    rsi = v7473;

    // 0x180f76f8b: mov r14, r8
    r14 = v7473;

    // 0x180f76f95: mov rcx, rsi
    rcx = v7555;

    // 0x180f76f9c: mov rdi, rsi
    rdi = v7555;

    // 0x180f76fb1: mov r10, qword ptr [rbp - 0x40]
    r10 = v2859;

    // 0x180f76fc9: sub rdx, rax
    rdx = v7621;

    // 0x180f76fcc: imul rdx, rcx
    rdx = v7623;

    // 0x180f76ff7: mov rcx, r8
    rcx = v7670;

    // 0x180f76ffe: mov rbx, r8
    rbx = v7670;

    // 0x180f77033: mov r8, r14
    r8 = v7546;

    // 0x180f7703d: mov rcx, r8
    rcx = v7754;

    // 0x180f77044: mov rbx, r8
    rbx = v7754;

    // 0x180f77070: mov r11, rcx
    r11 = v7815;

    // 0x180f7707d: mov r8, r14
    r8 = v7546;

    // 0x180f77087: mov rcx, r8
    rcx = v7835;

    // 0x180f7708e: mov rbx, r8
    rbx = v7835;

    // 0x180f770b0: add rdx, rax
    rdx = v7631;

    // 0x180f770b3: mov rsi, rbx
    rsi = v7893;

    // 0x180f770c3: mov r8, qword ptr [rbp - 0x80]
    r8 = v3661;

    // 0x180f770c7: xor r8, rdi
    r8 = v7929;

    // 0x180f770ce: mov rcx, r8
    rcx = v7940;

    // 0x180f770d5: mov r9, r8
    r9 = v7940;

    // 0x180f77105: add rax, rdx
    rax = v7911;

    // 0x180f77108: mov rdx, r9
    rdx = v7990;

    // 0x180f77118: mov r8, qword ptr [rbp - 0x30]
    r8 = v6172;

    // 0x180f7711c: xor r8, rdi
    r8 = v8030;

    // 0x180f77123: mov rcx, r8
    rcx = v8041;

    // 0x180f7712a: mov rsi, r8
    rsi = v8041;

    // 0x180f7714c: mov r9, rsi
    r9 = v8091;

    // 0x180f7715d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5986;

    // 0x180f77161: xor rsi, rdi
    rsi = v8111;

    // 0x180f77168: mov rcx, rsi
    rcx = v8122;

    // 0x180f7716f: mov rdx, rsi
    rdx = v8122;

    // 0x180f7718a: mov r8, qword ptr [rbp - 0x48]
    r8 = v3948;

    // 0x180f7718e: xor r8, rdi
    r8 = v8162;

    // 0x180f77195: mov rcx, r8
    rcx = v8173;

    // 0x180f7719c: mov rsi, r8
    rsi = v8173;

    // 0x180f771da: mov rcx, qword ptr [rbp - 0x18]
    rcx = v6024;

    // 0x180f771de: mov r14, r12
    r14 = v7331;

    // 0x180f771ec: mov rcx, r9
    rcx = v8098;

    // 0x180f771f5: sub rcx, r13
    rcx = v8307;

    // 0x180f77216: lea rcx, [rax + r13]
    rcx = v8012;

    // 0x180f7721a: add rcx, r10
    rcx = v8364;

    // 0x180f77234: mov rsi, qword ptr [rbp - 0x50]
    rsi = v4723;

    // 0x180f77238: mov r9, rsi
    r9 = v8386;

    // 0x180f7723b: xor r9, r8
    r9 = v8384;

    // 0x180f77242: mov rcx, r9
    rcx = v8397;

    // 0x180f77249: mov rdi, r9
    rdi = v8397;

    // 0x180f7725d: mov r15, rsi
    r15 = v8386;

    // 0x180f77260: xor r15, r11
    r15 = v8426;

    // 0x180f77267: mov rcx, r15
    rcx = v8437;

    // 0x180f7726e: mov r12, r15
    r12 = v8437;

    // 0x180f772b3: mov r9, rsi
    r9 = v8386;

    // 0x180f772b6: xor r9, r8
    r9 = v8538;

    // 0x180f772bd: mov rcx, r9
    rcx = v8549;

    // 0x180f772c4: mov r11, r9
    r11 = v8549;

    // 0x180f772f6: mov r11, rsi
    r11 = v8386;

    // 0x180f772f9: xor r11, r9
    r11 = v8615;

    // 0x180f77300: mov rcx, r11
    rcx = v8626;

    // 0x180f77307: mov r15, r11
    r15 = v8626;

    // 0x180f7732f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5855;

    // 0x180f77348: mov r11, qword ptr [rbp - 0xc0]
    r11 = v5587;

    // 0x180f77353: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v7333;

    // 0x180f77370: mov r11, rcx
    r11 = v8732;

    // 0x180f7737d: mov r9, rsi
    r9 = v8386;

    // 0x180f77380: xor r9, r8
    r9 = v8741;

    // 0x180f77387: mov rcx, r9
    rcx = v8752;

    // 0x180f7738e: mov rsi, r9
    rsi = v8752;

    // 0x180f773a9: mov rcx, rsi
    rcx = v8792;

    // 0x180f773af: sub rcx, r13
    rcx = v8812;

    // 0x180f773b2: sub rcx, r10
    rcx = v8820;

    // 0x180f773b5: sub rcx, rdx
    rcx = v8828;

    // 0x180f773cc: add rax, r13
    rax = v8854;

    // 0x180f773cf: add rax, r10
    rax = v8862;

    // 0x180f773d2: add rax, rdx
    rax = v8870;

    // 0x180f773e2: mov rdx, r11
    rdx = v8739;

    // 0x180f773ed: add rcx, rdi
    rcx = v8888;

    // 0x180f773f0: mov rsi, rcx
    rsi = v8913;

    // 0x180f773fa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v2816;

    // 0x180f77408: sub rcx, r14
    rcx = v8934;

    // 0x180f7740b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8275;

    // 0x180f7740f: mov r10, qword ptr [rbp - 0x28]
    r10 = v7864;

    // 0x180f77413: or rdi, r10
    rdi = v8957;

    // 0x180f7741a: mov rax, qword ptr [rbp - 0x78]
    rax = v8488;

    // 0x180f7741e: mov r11, qword ptr [rbp - 0x58]
    r11 = v7603;

    // 0x180f77422: or rax, r11
    rax = v8979;

    // 0x180f77425: mov r13, qword ptr [rbp - 0x20]
    r13 = v7513;

    // 0x180f77429: or rax, r13
    rax = v8981;

    // 0x180f7742c: or rax, rdi
    rax = v8990;

    // 0x180f7742f: or rax, rdx
    rax = v8997;

    // 0x180f77432: or rax, qword ptr [rbp - 0x30]
    rax = v9004;

    // 0x180f77436: imul rax, rcx
    rax = v8947;

    // 0x180f7743a: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x180f7744e: mov r9, qword ptr [rbp - 0x90]
    r9 = v2935;

    // 0x180f77455: mov rdi, r9
    rdi = v9037;

    // 0x180f7745f: mov rcx, rdi
    rcx = v9048;

    // 0x180f77466: mov rdx, rdi
    rdx = v9048;

    // 0x180f77470: add rax, r14
    rax = v9018;

    // 0x180f77488: mov rsi, r9
    rsi = v9037;

    // 0x180f77492: mov rcx, rsi
    rcx = v9118;

    // 0x180f77499: mov r12, rsi
    r12 = v9118;

    // 0x180f774a0: shr r12, cl
    r12 = v9133;

    // 0x180f774b7: mov rax, qword ptr [rbp - 0xe0]
    rax = v2831;

    // 0x180f774be: imul rdx, rax
    rdx = t11;

    // 0x180f774c2: mov r15, qword ptr [rbp - 0x118]
    r15 = v2948;

    // 0x180f774c9: sub rax, r15
    rax = t12;

    // 0x180f774cc: or r13, r11
    r13 = v8979;

    // 0x180f774cf: mov rsi, r13
    rsi = v9183;

    // 0x180f774d9: imul rsi, rax
    rsi = v9175;

    // 0x180f774ea: add r15, rsi
    r15 = t13;

    // 0x180f774ed: sub r8, r15
    r8 = t14;

    // 0x180f774fa: mov r14, qword ptr [rbp - 0x80]
    r14 = v3661;

    // 0x180f774fe: mov r11, r14
    r11 = v9234;

    // 0x180f77501: xor r11, r9
    r11 = v9232;

    // 0x180f77508: mov rcx, r11
    rcx = v9245;

    // 0x180f7750f: mov rbx, r11
    rbx = v9245;

    // 0x180f77516: shr rbx, cl
    rbx = v9260;

    // 0x180f77523: add rdi, r8
    rdi = t15;

    // 0x180f77537: mov r9, r14
    r9 = v9234;

    // 0x180f7753a: xor r9, r8
    r9 = v9295;

    // 0x180f77541: mov rcx, r9
    rcx = v9306;

    // 0x180f77548: mov r11, r9
    r11 = v9306;

    // 0x180f7756d: lea r8, [r15 + rdi]
    r8 = v9216;

    // 0x180f77571: sub r9, r8
    r9 = t16;

    // 0x180f7757e: add rcx, r9
    rcx = t17;

    // 0x180f77581: sub rdx, r15
    rdx = t18;

    // 0x180f77592: sub r9, r15
    r9 = t19;

    // 0x180f7759a: sub rdx, rdi
    rdx = v9386;

    // 0x180f7759d: sub rdx, rcx
    rdx = v9415;

    // 0x180f775a0: mov r15, qword ptr [rbp - 0x30]
    r15 = v8342;

    // 0x180f775a8: sub r9, rdi
    r9 = v9403;

    // 0x180f775ab: sub r9, rcx
    r9 = v9437;

    // 0x180f775ae: sub r9, rdx
    r9 = v9445;

    // 0x180f775bb: add r11, r9
    r11 = t20;

    // 0x180f775be: add rdi, rsi
    rdi = v9203;

    // 0x180f775c1: sub rax, rdi
    rax = t21;

    // 0x180f775c4: sub rax, rcx
    rax = v9479;

    // 0x180f775c7: add rcx, r8
    rcx = v9366;

    // 0x180f775ca: sub rax, rdx
    rax = v9487;

    // 0x180f775cd: add rcx, rdx
    rcx = v9495;

    // 0x180f775d0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8488;

    // 0x180f775d8: sub rax, r11
    rax = v9503;

    // 0x180f775db: add rcx, r11
    rcx = v9511;

    // 0x180f775de: mov r14, qword ptr [rbp - 0x60]
    r14 = v8739;

    // 0x180f775e6: add rcx, rax
    rcx = v9533;

    // 0x180f775e9: mov r10, qword ptr [rbp - 0x98]
    r10 = v2673;

    // 0x180f775fe: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v2844;

    // 0x180f77605: imul rsi, rdx
    rsi = t22;

    // 0x180f77609: mov r8, qword ptr [rbp - 0x120]
    r8 = v3220;

    // 0x180f77610: sub rdx, r8
    rdx = t23;

    // 0x180f7761d: add rdx, rdi
    rdx = t24;

    // 0x180f77620: mov rax, qword ptr [rbp - 0x50]
    rax = v8959;

    // 0x180f77624: or rax, r13
    rax = v9183;

    // 0x180f77627: mov rcx, rax
    rcx = v9598;

    // 0x180f7762a: imul rcx, rdx
    rcx = v9588;

    // 0x180f7762e: sub rsi, rcx
    rsi = t25;

    // 0x180f77631: sub rsi, r8
    rsi = t26;

    // 0x180f77634: add rsi, rdi
    rsi = t27;

    // 0x180f77637: sub rdx, rcx
    rdx = t28;

    // 0x180f7763a: add rcx, qword ptr [rbp - 0x128]
    rcx = t29;

    // 0x180f77645: mov r13, r15
    r13 = v9431;

    // 0x180f77648: sub rdx, rsi
    rdx = v9635;

    // 0x180f7764b: add rcx, rsi
    rcx = v9643;

    // 0x180f7764e: mov rsi, r14
    rsi = v9541;

    // 0x180f77651: or rsi, rbx
    rsi = v9519;

    // 0x180f77658: mov r15, rsi
    r15 = v9675;

    // 0x180f77662: add rcx, rdx
    rcx = v9665;

    // 0x180f77665: mov r11, qword ptr [rbp - 0x130]
    r11 = v2908;

    // 0x180f7766c: mov r8, qword ptr [rbp - 0x38]
    r8 = v8708;

    // 0x180f77670: lea esi, [r11 + r8]
    rsi = t30;

    // 0x180f77674: and esi, 0x7fffffff
    rsi = t31;

    // 0x180f7767a: mov rdx, r11
    rdx = v9707;

    // 0x180f7767d: shr rdx, 0x1f
    rdx = t32;

    // 0x180f77686: seta dil
    rdi = t33;

    // 0x180f77691: add edx, edi
    rdx = t34;

    // 0x180f77693: mov rcx, rdx
    rcx = v9760;

    // 0x180f77696: shl rcx, 0x1f
    rcx = t35;

    // 0x180f7769a: or rsi, rcx
    rsi = t36;

    // 0x180f7769d: mov rcx, r11
    rcx = v9707;

    // 0x180f776a0: shr rcx, 0x3e
    rcx = t37;

    // 0x180f776aa: sete dl
    rdx = t38;

    // 0x180f776ad: and dil, dl
    rdi = t39;

    // 0x180f776b0: add dil, cl
    rdi = t40;

    // 0x180f776bd: and rdx, rsi
    rdx = t41;

    // 0x180f776c0: movzx ecx, dil
    rcx = t42;

    // 0x180f776c4: shl rcx, 0x3e
    rcx = t43;

    // 0x180f776c8: or rdx, rcx
    rdx = t44;

    // 0x180f776d5: imul rcx, rdx
    rcx = t45;

    // 0x180f776d9: sub rcx, r11
    rcx = t46;

    // 0x180f776dc: mov rdi, rcx
    rdi = v9850;

    // 0x180f776df: imul rdi, qword ptr [rbp - 0x58]
    rdi = v9858;

    // 0x180f776e4: lea rsi, [rdi + r11]
    rsi = t47;

    // 0x180f776e8: sub rdx, rsi
    rdx = t48;

    // 0x180f776f0: add rsi, rdx
    rsi = v9864;

    // 0x180f776f3: add rdx, rdi
    rdx = v9860;

    // 0x180f77705: mov r8, rdx
    r8 = v9886;

    // 0x180f77708: neg r8
    r8 = t49;

    // 0x180f7770b: mov r9, r8
    r9 = v9902;

    // 0x180f7770e: sub r8, r11
    r8 = t50;

    // 0x180f77711: add r8, rdi
    r8 = v9912;

    // 0x180f77719: sub r8, r9
    r8 = v9920;

    // 0x180f77724: add rsi, rdi
    rsi = v9878;

    // 0x180f77727: add rdi, rdx
    rdi = v9886;

    // 0x180f7772a: sub rcx, rdx
    rcx = t51;

    // 0x180f7772d: sub rcx, r9
    rcx = v9962;

    // 0x180f77730: sub rcx, r8
    rcx = v9970;

    // 0x180f77733: neg rdi
    rdi = t52;

    // 0x180f7773a: add rsi, rdi
    rsi = v9946;

    // 0x180f7773d: sub rcx, rdi
    rcx = v9978;

    // 0x180f77744: add rcx, rsi
    rcx = v9998;

    // 0x180f77747: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2673;

    // 0x180f7775f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v2922;

    // 0x180f77766: imul rcx, rdx
    rcx = t53;

    // 0x180f7776a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v3517;

    // 0x180f77771: sub rdx, rsi
    rdx = t54;

    // 0x180f77774: imul rax, rdx
    rax = v10049;

    // 0x180f77778: sub rcx, rsi
    rcx = t55;

    // 0x180f7777b: add rsi, rax
    rsi = t56;

    // 0x180f7777e: sub rcx, rax
    rcx = t57;

    // 0x180f77781: sub rdx, rax
    rdx = t58;

    // 0x180f77788: add rsi, rcx
    rsi = v10069;

    // 0x180f7778b: sub rdx, rcx
    rdx = v10085;

    // 0x180f77792: add rdx, rsi
    rdx = v10097;

    // 0x180f777a6: mov r8, qword ptr [rbp - 0x90]
    r8 = v2935;

    // 0x180f777be: mov rsi, rcx
    rsi = v10146;

    // 0x180f777df: mov rdi, qword ptr [rbp - 0x70]
    rdi = v7348;

    // 0x180f777e6: mov rax, qword ptr [rbp - 0x58]
    rax = v7603;

    // 0x180f777ea: imul rcx, rax
    rcx = v10180;

    // 0x180f777f8: mov r11, qword ptr [rbp - 0x20]
    r11 = v7513;

    // 0x180f7780a: add r9, r10
    r9 = v10202;

    // 0x180f7780d: imul r9, rax
    r9 = v10204;

    // 0x180f77815: imul rax, rsi
    rax = v10154;

    // 0x180f77829: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7864;

    // 0x180f77831: add r13, rax
    r13 = v10227;

    // 0x180f77842: mov rax, qword ptr [rbp - 0x100]
    rax = v2961;

    // 0x180f77865: imul r12, qword ptr [rbp - 0xe0]
    r12 = v10306;

    // 0x180f7788c: mov rax, qword ptr [rbp - 0xf8]
    rax = v3050;

    // 0x180f77893: add r14, rax
    r14 = v10328;

    // 0x180f77899: mov rdi, rax
    rdi = v10338;

    // 0x180f778a5: mov rdi, r9
    rdi = v10364;

    // 0x180f778ab: mov r11, qword ptr [rbp - 0x38]
    r11 = v8708;

    // 0x180f778af: add r11, rdi
    r11 = v10374;

    // 0x180f778b2: mov rdx, rdi
    rdx = v10374;

    // 0x180f778c5: add rsi, rcx
    rsi = v10190;

    // 0x180f778d9: mov rdi, r13
    rdi = v10255;

    // 0x180f778df: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3661;

    // 0x180f778e3: add rcx, rdx
    rcx = v10392;

    // 0x180f778e6: sub rcx, r11
    rcx = v10454;

    // 0x180f778e9: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8275;

    // 0x180f77909: add rdi, qword ptr [rbp - 0xa8]
    rdi = v10511;

    // 0x180f77914: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8091;

    // 0x180f77922: sub rcx, r15
    rcx = v10545;

    // 0x180f77932: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8342;

    // 0x180f7793e: sub rax, r15
    rax = v10487;

    // 0x180f77941: sub rax, rdx
    rax = v10588;

    // 0x180f7796c: sub rdi, rbx
    rdi = v10519;

    // 0x180f7796f: mov rax, rcx
    rax = v10571;

    // 0x180f77976: lea rdx, [rbx + r13]
    rdx = v10255;

    // 0x180f7797a: add rdx, rdi
    rdx = v10655;

    // 0x180f77980: mov rcx, qword ptr [rbp - 0x78]
    rcx = v8488;

    // 0x180f77990: sub r10, r11
    r10 = v10614;

    // 0x180f779a8: sub r10, r8
    r10 = v10694;

    // 0x180f779bc: mov r11, r8
    r11 = v10745;

    // 0x180f779ee: or rax, qword ptr [rbp - 0x60]
    rax = v10831;

    // 0x180f779fc: imul rcx, rax
    rcx = v10845;

    // 0x180f77a0d: imul rax, qword ptr [rbp - 0x140]
    rax = v2857;

    // 0x180f77a15: mov r8, qword ptr [rbp - 0x98]
    r8 = v2673;

    // 0x180f77a23: mov rax, qword ptr [rbp - 0x90]
    rax = v2935;

    // 0x180f77a2e: mov rax, qword ptr [rbp - 0xf0]
    rax = v10146;

    // 0x180f77a38: add rcx, rbx
    rcx = v10880;

    // 0x180f77a3b: sub rax, rbx
    rax = v10884;

    // 0x180f77a3e: sub rax, rdx
    rax = v10900;

    // 0x180f77a41: sub rax, rdi
    rax = v10908;

    // 0x180f77a44: add rdi, rcx
    rdi = v10892;

    // 0x180f77a47: add rdi, rdx
    rdi = v10924;

    // 0x180f77a4a: mov rbx, qword ptr [rbp - 0x60]
    rbx = v8739;

    // 0x180f77a52: add rdi, rax
    rdi = v10932;

    // 0x180f77a5c: mov rdx, r8
    rdx = v10865;

    // 0x180f77a6e: add rax, qword ptr [rbp - 0x20]
    rax = v10374;

    // 0x180f77a72: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10405;

    // 0x180f77a76: sub rax, rcx
    rax = v10973;

    // 0x180f77a79: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v10472;

    // 0x180f77a80: sub rax, rdi
    rax = v10983;

    // 0x180f77a8f: sub r9, rcx
    r9 = v11005;

    // 0x180f77a92: sub r9, rdi
    r9 = v11013;

    // 0x180f77a95: sub r9, rax
    r9 = v11021;

    // 0x180f77aa4: add r12, rcx
    r12 = v11041;

    // 0x180f77aa7: add r12, rdi
    r12 = v11049;

    // 0x180f77aaa: add r12, rax
    r12 = v11057;

    // 0x180f77aba: add rax, r9
    rax = v11037;

    // 0x180f77ac4: mov rax, qword ptr [rbp - 0xc0]
    rax = v8792;

    // 0x180f77ace: sub rax, r15
    rax = v11104;

    // 0x180f77ad1: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10573;

    // 0x180f77ad5: sub rax, rdi
    rax = v11112;

    // 0x180f77ad8: mov r8, qword ptr [rbp - 0x50]
    r8 = v10679;

    // 0x180f77adc: sub rax, r8
    rax = v11122;

    // 0x180f77adf: mov rcx, rax
    rcx = v11132;

    // 0x180f77af6: add rsi, r15
    rsi = v11152;

    // 0x180f77af9: add rsi, rdi
    rsi = v11160;

    // 0x180f77afc: add rsi, r8
    rsi = v11168;

    // 0x180f77b10: add rcx, rax
    rcx = v11186;

    // 0x180f77b1a: sub r10, r11
    r10 = v10727;

    // 0x180f77b32: add r14, qword ptr [rbp - 0x18]
    r14 = v11239;

    // 0x180f77b36: add r14, qword ptr [rbp - 0x28]
    r14 = v11247;

    // 0x180f77b3a: add r14, r11
    r14 = v11255;

    // 0x180f77b3d: add r14, r10
    r14 = v11263;

    // 0x180f77b54: mov r12, rdx
    r12 = v10965;

    // 0x180f77b5e: pop rbp
    rbp = v2057;

    // 0x1801bed6f: mov rbp, rsp
    rbp = v11312;

    // 0x1801bed79: mov rax, qword ptr [r12]
    rax = v8921;

    // 0x1801bed81: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1801bed8d: mov rax, qword ptr [r12 + 0x38]
    rax = v9077;

    // 0x1801bed96: mov r10, qword ptr [r12 + 0xf0]
    r10 = v10861;

    // 0x1801bed9e: mov r9, r12
    r9 = v11297;

    // 0x1801beda1: mov r13, qword ptr [r12 + 0x198]
    r13 = v11198;

    // 0x1801bedb0: mov r8, rcx
    r8 = v11379;

    // 0x1801bedb3: sub r8, r10
    r8 = t59;

    // 0x1801bee10: or rdi, r14
    rdi = v11433;

    // 0x1801bee17: imul r8, rdi
    r8 = v11383;

    // 0x1801bee22: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1801bee27: mov rsi, qword ptr [r12 + 0x78]
    rsi = v9547;

    // 0x1801bee33: mov rsi, qword ptr [r12 + 0x80]
    rsi = v9699;

    // 0x1801bee42: mov rbx, qword ptr [r12 + 0xa0]
    rbx = v10018;

    // 0x1801bee4a: mov r12, qword ptr [r12 + 0xb8]
    r12 = v2054;

    // 0x1801bee52: mov rdx, qword ptr [r9 + 0xc0]
    rdx = v2398;

    // 0x1801bee5d: mov rsi, qword ptr [r9 + 0xc8]
    rsi = v10117;

    // 0x1801bee6b: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v10946;

    // 0x1801bee76: mov rsi, qword ptr [r9 + 0x138]
    rsi = v2053;

    // 0x1801bee84: mov rsi, qword ptr [r9 + 0x170]
    rsi = v11083;

    // 0x1801bee8f: mov rdx, qword ptr [r9 + 0x178]
    rdx = v2057;

    // 0x1801bee9a: mov r8, qword ptr [r8 + r10]
    r8 = v2948;

    // 0x1801beea8: mov r10, r8
    r10 = v11627;

    // 0x1801beeab: and r10, r9
    r10 = t60;

    // 0x1801beeae: lea r11, [r8 + 0x18]
    r11 = t61;

    // 0x1801beeb2: and r11, r9
    r11 = t62;

    // 0x1801beeb5: shr r8, 0x28
    r8 = t63;

    // 0x1801beebc: adc r8d, 0
    r8 = t64;

    // 0x1801beec0: shl r8, 0x28
    r8 = t65;

    // 0x1801beec4: or r8, r11
    r8 = t66;

    // 0x1801beede: mov rdx, rax
    rdx = v11517;

    // 0x1801beee7: mov r9, rcx
    r9 = v11379;

    // 0x1801beeea: sub r9, r8
    r9 = t67;

    // 0x1801beeed: imul r9, rdi
    r9 = v11718;

    // 0x1801bef0f: mov r8, rcx
    r8 = v11379;

    // 0x1801bef16: sub r8, rbx
    r8 = t68;

    // 0x1801bef19: imul r8, rdi
    r8 = v11773;

    // 0x1801bef2e: mov r9, rcx
    r9 = v11379;

    // 0x1801bef34: mov r10, r9
    r10 = v11807;

    // 0x1801bef47: imul r11, rdi
    r11 = v11827;

    // 0x1801befaa: imul r8, r15
    r8 = v11926;

    // 0x1801befce: imul r10, r14
    r10 = v11965;

    // 0x1801beffb: mov r14, qword ptr [rbp - 0x38]
    r14 = v11549;

    // 0x1801befff: mov rbx, r14
    rbx = v12024;

    // 0x1801bf01f: imul r11, rax
    r11 = v12054;

    // 0x1801bf043: imul rbx, rdi
    rbx = v12112;

    // 0x1801bf081: imul r14, rax
    r14 = v12170;

    // 0x1801bf085: add r10, r14
    r10 = v12196;

    // 0x1801bf0b3: imul r10, r15
    r10 = v12240;

    // 0x1801bf0bd: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11614;

    // 0x1801bf0c1: sub rcx, rsi
    rcx = t69;

    // 0x1801bf0c4: mov r11, rdi
    r11 = v11484;

    // 0x1801bf0c7: imul r11, rcx
    r11 = v12270;

    // 0x1801bf0d8: mov rdx, r13
    rdx = v11377;

    // 0x1801bf0db: sub rcx, rbx
    rcx = t70;

    // 0x1801bf0e8: add r9, rcx
    r9 = t71;

    // 0x1801bf0eb: imul r9, rdi
    r9 = v12305;

    // 0x1801bf0ef: add rbx, rsi
    rbx = t72;

    // 0x1801bf0f2: add rbx, r9
    rbx = t73;

    // 0x1801bf0ff: mov r10, r12
    r10 = v11547;

    // 0x1801bf102: xor r10, r9
    r10 = t74;

    // 0x1801bf105: imul r10, r9
    r10 = t75;

    // 0x1801bf109: mov rcx, r10
    rcx = v12344;

    // 0x1801bf10c: shr rcx, 0x3c
    rcx = t76;

    // 0x1801bf110: mov rdi, r10
    rdi = v12344;

    // 0x1801bf113: shr rdi, 0x20
    rdi = t77;

    // 0x1801bf117: shr rdi, cl
    rdi = t78;

    // 0x1801bf124: mov rax, r12
    rax = v11547;

    // 0x1801bf127: xor rax, r14
    rax = t79;

    // 0x1801bf12a: imul rax, r14
    rax = t80;

    // 0x1801bf12e: mov rcx, rax
    rcx = v12384;

    // 0x1801bf131: shr rcx, 0x3c
    rcx = t81;

    // 0x1801bf135: mov r13, rax
    r13 = v12384;

    // 0x1801bf138: shr r13, 0x20
    r13 = t82;

    // 0x1801bf13c: shr r13, cl
    r13 = t83;

    // 0x1801bf13f: xor rdi, r10
    rdi = t84;

    // 0x1801bf142: imul rdi, r9
    rdi = t85;

    // 0x1801bf146: xor r13, rax
    r13 = t86;

    // 0x1801bf149: imul r13, r14
    r13 = t87;

    // 0x1801bf14d: xor r13, rdi
    r13 = t88;

    // 0x1801bf15a: add r9, r13
    r9 = t89;

    // 0x1801bf167: mov r10, r12
    r10 = v11547;

    // 0x1801bf16a: xor r10, rax
    r10 = t90;

    // 0x1801bf16d: imul r10, rax
    r10 = t91;

    // 0x1801bf171: mov rcx, r10
    rcx = v12463;

    // 0x1801bf174: shr rcx, 0x3c
    rcx = t92;

    // 0x1801bf178: mov r14, r10
    r14 = v12463;

    // 0x1801bf17b: shr r14, 0x20
    r14 = t93;

    // 0x1801bf17f: shr r14, cl
    r14 = t94;

    // 0x1801bf182: xor r14, r10
    r14 = t95;

    // 0x1801bf185: imul r14, rax
    r14 = t96;

    // 0x1801bf189: xor r14, rdi
    r14 = t97;

    // 0x1801bf196: xor rax, r14
    rax = t98;

    // 0x1801bf1a3: mov r14, r12
    r14 = v11547;

    // 0x1801bf1ad: xor r14, r10
    r14 = t99;

    // 0x1801bf1b0: imul r14, r10
    r14 = t100;

    // 0x1801bf1b4: mov rcx, r14
    rcx = v12541;

    // 0x1801bf1b7: shr rcx, 0x3c
    rcx = t101;

    // 0x1801bf1bb: mov r13, r14
    r13 = v12541;

    // 0x1801bf1be: shr r13, 0x20
    r13 = t102;

    // 0x1801bf1c2: shr r13, cl
    r13 = t103;

    // 0x1801bf1c5: xor r13, r14
    r13 = t104;

    // 0x1801bf1c8: imul r13, r10
    r13 = t105;

    // 0x1801bf1cc: xor r13, rdi
    r13 = t106;

    // 0x1801bf1d9: xor rcx, r13
    rcx = t107;

    // 0x1801bf1df: or rcx, rax
    rcx = t108;

    // 0x1801bf1e2: sete r14b
    r14 = t109;

    // 0x1801bf1f0: mov r10, r12
    r10 = v11547;

    // 0x1801bf1f3: xor r10, rax
    r10 = t110;

    // 0x1801bf1f6: imul r10, rax
    r10 = t111;

    // 0x1801bf1fa: mov rcx, r10
    rcx = v12624;

    // 0x1801bf1fd: shr rcx, 0x3c
    rcx = t112;

    // 0x1801bf201: mov r13, r10
    r13 = v12624;

    // 0x1801bf204: shr r13, 0x20
    r13 = t113;

    // 0x1801bf208: shr r13, cl
    r13 = t114;

    // 0x1801bf20b: xor r13, r10
    r13 = t115;

    // 0x1801bf20e: imul r13, rax
    r13 = t116;

    // 0x1801bf212: xor r13, rdi
    r13 = t117;

    // 0x1801bf239: mov rax, qword ptr [r11 + rsi]
    rax = v11866;

    // 0x1801bf24e: mov r12, qword ptr [rax + rbx]
    r12 = v11866;

    // 0x1801bf252: sete cl
    rcx = t118;

    // 0x1801bf255: mov r8, rcx
    r8 = v12720;

    // 0x1801bf262: mov rsi, r12
    rsi = v12718;

    // 0x1801bf26c: mov rcx, rsi
    rcx = v12735;

    // 0x1801bf273: mov rdi, rsi
    rdi = v12735;

    // 0x1801bf27d: and r8d, r14d
    r8 = t119;

    // 0x1801bf280: mov r10, r8
    r10 = v12765;

    // 0x1801bf29b: mov r8, r12
    r8 = v12718;

    // 0x1801bf2a5: mov rcx, r8
    rcx = v12807;

    // 0x1801bf2ac: mov rsi, r8
    rsi = v12807;

    // 0x1801bf2d7: mov rdi, r12
    rdi = v12718;

    // 0x1801bf2e1: mov rcx, rdi
    rcx = v12874;

    // 0x1801bf2e8: mov r11, rdi
    r11 = v12874;

    // 0x1801bf309: imul r9, r10
    r9 = t120;

    // 0x1801bf310: mov r13, rdx
    r13 = v12293;

    // 0x1801bf320: sub rdi, r9
    rdi = t121;

    // 0x1801bf32a: imul rdi, rcx
    rdi = v12947;

    // 0x1801bf341: mov r8, r12
    r8 = v12718;

    // 0x1801bf34b: mov rcx, r8
    rcx = v12999;

    // 0x1801bf352: mov r11, r8
    r11 = v12999;

    // 0x1801bf380: mov r8, rcx
    r8 = v13062;

    // 0x1801bf391: mov rdx, r12
    rdx = v12718;

    // 0x1801bf39b: mov rcx, rdx
    rcx = v13093;

    // 0x1801bf3a2: mov r11, rdx
    r11 = v13093;

    // 0x1801bf3b6: add rdi, r9
    rdi = t122;

    // 0x1801bf3b9: sub r11, rdi
    r11 = t123;

    // 0x1801bf3c6: add r10, r11
    r10 = t124;

    // 0x1801bf3d7: mov r15, qword ptr [rbp - 0x48]
    r15 = v11601;

    // 0x1801bf3db: mov rsi, r15
    rsi = v13172;

    // 0x1801bf3de: xor rsi, rdx
    rsi = v13170;

    // 0x1801bf3e5: mov rcx, rsi
    rcx = v13183;

    // 0x1801bf3ec: mov rax, rsi
    rax = v13183;

    // 0x1801bf3f6: add r10, rdi
    r10 = v13140;

    // 0x1801bf40a: mov rsi, r15
    rsi = v13172;

    // 0x1801bf40d: xor rsi, rdx
    rsi = v13231;

    // 0x1801bf414: mov rcx, rsi
    rcx = v13242;

    // 0x1801bf41b: mov rdi, rsi
    rdi = v13242;

    // 0x1801bf43c: mov r9, rcx
    r9 = v13291;

    // 0x1801bf450: mov rdx, r15
    rdx = v13172;

    // 0x1801bf453: mov r8, r15
    r8 = v13172;

    // 0x1801bf456: xor rdx, rax
    rdx = v13311;

    // 0x1801bf45d: mov rcx, rdx
    rcx = v13324;

    // 0x1801bf464: mov rsi, rdx
    rsi = v13324;

    // 0x1801bf48c: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11433;

    // 0x1801bf49f: sub r15, r10
    r15 = t125;

    // 0x1801bf4a9: imul r15, rax
    r15 = v13404;

    // 0x1801bf4ad: mov rax, r9
    rax = v13298;

    // 0x1801bf4c2: mov rsi, r8
    rsi = v13315;

    // 0x1801bf4c5: xor rsi, rdx
    rsi = v13447;

    // 0x1801bf4cc: mov rcx, rsi
    rcx = v13458;

    // 0x1801bf4d3: mov r9, rsi
    r9 = v13458;

    // 0x1801bf508: mov rsi, rcx
    rsi = v13531;

    // 0x1801bf519: mov rdx, r8
    rdx = v13315;

    // 0x1801bf51c: xor rdx, rax
    rdx = v13551;

    // 0x1801bf523: mov rcx, rdx
    rcx = v13562;

    // 0x1801bf52a: mov rbx, rdx
    rbx = v13562;

    // 0x1801bf53e: sub rbx, r10
    rbx = t126;

    // 0x1801bf541: sub rbx, r15
    rbx = t127;

    // 0x1801bf552: imul r14, qword ptr [rbp - 0x28]
    r14 = t128;

    // 0x1801bf561: mov rdx, r14
    rdx = v13629;

    // 0x1801bf564: xor rdx, rax
    rdx = t129;

    // 0x1801bf567: imul rdx, rax
    rdx = t130;

    // 0x1801bf56b: mov rcx, rdx
    rcx = v13644;

    // 0x1801bf56e: shr rcx, 0x3c
    rcx = t131;

    // 0x1801bf572: mov r11, rdx
    r11 = v13644;

    // 0x1801bf575: shr r11, 0x20
    r11 = t132;

    // 0x1801bf579: shr r11, cl
    r11 = t133;

    // 0x1801bf586: add r9, rbx
    r9 = t134;

    // 0x1801bf589: xor r11, rdx
    r11 = t135;

    // 0x1801bf58c: imul r11, rax
    r11 = t136;

    // 0x1801bf59a: mov rdi, r14
    rdi = v13629;

    // 0x1801bf59d: xor rdi, rdx
    rdi = t137;

    // 0x1801bf5a0: imul rdi, rdx
    rdi = t138;

    // 0x1801bf5a4: mov rcx, rdi
    rcx = v13705;

    // 0x1801bf5a7: shr rcx, 0x3c
    rcx = t139;

    // 0x1801bf5ab: mov rax, rdi
    rax = v13705;

    // 0x1801bf5ae: shr rax, 0x20
    rax = t140;

    // 0x1801bf5b2: shr rax, cl
    rax = t141;

    // 0x1801bf5b5: xor rax, rdi
    rax = t142;

    // 0x1801bf5b8: imul rax, rdx
    rax = t143;

    // 0x1801bf5bc: xor rax, r11
    rax = t144;

    // 0x1801bf5c9: mov rdi, r14
    rdi = v13629;

    // 0x1801bf5cc: xor rdi, rdx
    rdi = t145;

    // 0x1801bf5cf: imul rdi, rdx
    rdi = t146;

    // 0x1801bf5d3: mov rcx, rdi
    rcx = v13763;

    // 0x1801bf5d6: shr rcx, 0x3c
    rcx = t147;

    // 0x1801bf5da: mov rbx, rdi
    rbx = v13763;

    // 0x1801bf5dd: shr rbx, 0x20
    rbx = t148;

    // 0x1801bf5e1: shr rbx, cl
    rbx = t149;

    // 0x1801bf5ee: xor rcx, rax
    rcx = t150;

    // 0x1801bf5f1: xor rbx, rdi
    rbx = t151;

    // 0x1801bf5f4: imul rbx, rdx
    rbx = t152;

    // 0x1801bf5f8: xor rbx, r11
    rbx = t153;

    // 0x1801bf605: xor rdi, rbx
    rdi = t154;

    // 0x1801bf608: or rdi, rcx
    rdi = t155;

    // 0x1801bf615: mov rdx, r14
    rdx = v13629;

    // 0x1801bf618: xor rdx, rax
    rdx = t156;

    // 0x1801bf61b: imul rdx, rax
    rdx = t157;

    // 0x1801bf61f: mov rcx, rdx
    rcx = v13846;

    // 0x1801bf622: shr rcx, 0x3c
    rcx = t158;

    // 0x1801bf626: mov rbx, rdx
    rbx = v13846;

    // 0x1801bf629: shr rbx, 0x20
    rbx = t159;

    // 0x1801bf62d: shr rbx, cl
    rbx = t160;

    // 0x1801bf630: xor rbx, rdx
    rbx = t161;

    // 0x1801bf633: imul rbx, rax
    rbx = t162;

    // 0x1801bf637: xor rbx, r11
    rbx = t163;

    // 0x1801bf644: xor rcx, rbx
    rcx = t164;

    // 0x1801bf64b: mov rdx, r13
    rdx = v12936;

    // 0x1801bf659: mov rsi, qword ptr [rbp - 0x18]
    rsi = v11994;

    // 0x1801bf661: lea rax, [r15 + r9]
    rax = v13425;

    // 0x1801bf665: add rax, r10
    rax = t165;

    // 0x1801bf672: sub rdx, rax
    rdx = t166;

    // 0x1801bf678: imul rdx, rbx
    rdx = v13955;

    // 0x1801bf67c: mov r13, rbx
    r13 = v13963;

    // 0x1801bf683: or rcx, rdi
    rcx = t167;

    // 0x1801bf68b: sete cl
    rcx = t168;

    // 0x1801bf68e: and ecx, esi
    rcx = t169;

    // 0x1801bf690: mov rsi, rcx
    rsi = v13994;

    // 0x1801bf69d: mov rdi, r14
    rdi = v13629;

    // 0x1801bf6a0: xor rdi, rbx
    rdi = t170;

    // 0x1801bf6a3: imul rdi, rbx
    rdi = t171;

    // 0x1801bf6a7: mov rcx, rdi
    rcx = v14014;

    // 0x1801bf6aa: shr rcx, 0x3c
    rcx = t172;

    // 0x1801bf6ae: mov r8, rdi
    r8 = v14014;

    // 0x1801bf6b1: shr r8, 0x20
    r8 = t173;

    // 0x1801bf6b5: shr r8, cl
    r8 = t174;

    // 0x1801bf6b8: xor r8, rdi
    r8 = t175;

    // 0x1801bf6bb: imul r8, rbx
    r8 = t176;

    // 0x1801bf6bf: xor r8, r11
    r8 = t177;

    // 0x1801bf6c6: mov rcx, r8
    rcx = v14054;

    // 0x1801bf6c9: sub rcx, r10
    rcx = t178;

    // 0x1801bf6cc: sub rcx, r15
    rcx = t179;

    // 0x1801bf6cf: sub rcx, r9
    rcx = v14082;

    // 0x1801bf6d2: sub rcx, rdx
    rcx = t180;

    // 0x1801bf6df: add rdi, rcx
    rdi = t181;

    // 0x1801bf6e2: add rax, qword ptr [rbp - 0x60]
    rax = t182;

    // 0x1801bf6e6: add rax, rdx
    rax = t183;

    // 0x1801bf6f3: add rcx, rax
    rcx = t184;

    // 0x1801bf6f6: imul rdi, rsi
    rdi = t185;

    // 0x1801bf6fa: mov rbx, rsi
    rbx = v14001;

    // 0x1801bf701: add rcx, rdi
    rcx = t186;

    // 0x1801bf708: mov rax, qword ptr [rbp - 0xa0]
    rax = v11547;

    // 0x1801bf70f: sub r12, rax
    r12 = t187;

    // 0x1801bf712: mov r15, qword ptr [rbp - 0x10]
    r15 = v12955;

    // 0x1801bf716: imul r12, r15
    r12 = v14180;

    // 0x1801bf71a: add r12, rax
    r12 = t188;

    // 0x1801bf71d: mov rax, qword ptr [rbp - 0x30]
    rax = v11360;

    // 0x1801bf721: sub rax, r12
    rax = t189;

    // 0x1801bf724: mov r10, qword ptr [rbp - 0x40]
    r10 = v13062;

    // 0x1801bf72c: mov rsi, rax
    rsi = v14214;

    // 0x1801bf72f: mov rax, qword ptr [rbp - 0x58]
    rax = v11575;

    // 0x1801bf733: sub rax, r12
    rax = t190;

    // 0x1801bf740: mov r9, qword ptr [rbp - 0x68]
    r9 = v12936;

    // 0x1801bf747: sub rcx, r12
    rcx = t191;

    // 0x1801bf74a: lea rdx, [r12 + rsi]
    rdx = v14194;

    // 0x1801bf74e: sub rax, rsi
    rax = v14222;

    // 0x1801bf751: sub rcx, rsi
    rcx = v14241;

    // 0x1801bf754: mov r11, qword ptr [rbp - 0x20]
    r11 = v13531;

    // 0x1801bf758: or r11, qword ptr [rbp - 0x50]
    r11 = v13412;

    // 0x1801bf75c: imul rax, r11
    rax = v14251;

    // 0x1801bf760: add rdx, rax
    rdx = t192;

    // 0x1801bf763: sub rcx, rax
    rcx = t193;

    // 0x1801bf770: add r12, rcx
    r12 = t194;

    // 0x1801bf773: or rbx, r13
    rbx = t195;

    // 0x1801bf776: imul r12, rbx
    r12 = t196;

    // 0x1801bf77a: add r12, rdx
    r12 = t197;

    // 0x1801bf77d: mov rax, qword ptr [rbp - 0xd0]
    rax = v11519;

    // 0x1801bf784: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v11588;

    // 0x1801bf78b: sub rax, rdi
    rax = t198;

    // 0x1801bf792: mov r13, r10
    r13 = v14212;

    // 0x1801bf795: mov rdx, rax
    rdx = v14337;

    // 0x1801bf7a5: mov rsi, qword ptr [rbp - 0x38]
    rsi = v11549;

    // 0x1801bf7bd: sub rax, rdi
    rax = t199;

    // 0x1801bf7c0: add rdi, rdx
    rdi = v14327;

    // 0x1801bf7c3: sub rax, rdx
    rax = v14385;

    // 0x1801bf7d3: mov r10, rsi
    r10 = v14354;

    // 0x1801bf7d6: sub r10, rdi
    r10 = t200;

    // 0x1801bf7d9: add r10, rdx
    r10 = t201;

    // 0x1801bf7dc: imul rax, r11
    rax = v14401;

    // 0x1801bf7e0: add rdi, rax
    rdi = t202;

    // 0x1801bf7e3: sub r10, rax
    r10 = t203;

    // 0x1801bf7f0: add r8, r10
    r8 = t204;

    // 0x1801bf7f3: imul r8, rbx
    r8 = t205;

    // 0x1801bf7f7: add r8, rdi
    r8 = t206;

    // 0x1801bf7fa: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v11866;

    // 0x1801bf801: mov rax, qword ptr [rbp - 0xa8]
    rax = v12690;

    // 0x1801bf80b: imul rdx, r15
    rdx = v14482;

    // 0x1801bf812: mov rax, qword ptr [rbp - 0xd8]
    rax = v11532;

    // 0x1801bf819: sub rax, rdx
    rax = t207;

    // 0x1801bf81c: mov rdi, rdx
    rdi = v14494;

    // 0x1801bf823: mov rdx, rax
    rdx = v14514;

    // 0x1801bf836: mov rax, r10
    rax = v14529;

    // 0x1801bf83c: sub r14, rdi
    r14 = t208;

    // 0x1801bf83f: add rdi, rdx
    rdi = v14512;

    // 0x1801bf842: sub rax, rdx
    rax = v14539;

    // 0x1801bf845: sub r14, rdx
    r14 = v14547;

    // 0x1801bf855: imul rax, r11
    rax = v14581;

    // 0x1801bf85c: sub r14, rax
    r14 = t209;

    // 0x1801bf85f: imul r14, rbx
    r14 = t210;

    // 0x1801bf863: add r14, rdi
    r14 = t211;

    // 0x1801bf866: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11545;

    // 0x1801bf86a: sub r10, rdx
    r10 = t212;

    // 0x1801bf86d: add r10, r15
    r10 = t213;

    // 0x1801bf870: imul r10, r11
    r10 = v14631;

    // 0x1801bf874: mov r15, r11
    r15 = v14269;

    // 0x1801bf877: lea rax, [r10 + rdx]
    rax = t214;

    // 0x1801bf885: imul rdx, rdi
    rdx = t215;

    // 0x1801bf889: sub rdx, r10
    rdx = t216;

    // 0x1801bf88c: imul rdx, rbx
    rdx = t217;

    // 0x1801bf890: add rdx, rax
    rdx = t218;

    // 0x1801bf897: mov r11, qword ptr [rbp - 0x58]
    r11 = v11575;

    // 0x1801bf89b: mov rax, qword ptr [rbp - 0xb0]
    rax = v12703;

    // 0x1801bf8a5: imul rax, qword ptr [rbp - 0x10]
    rax = v14688;

    // 0x1801bf8ad: mov rdi, rax
    rdi = v14700;

    // 0x1801bf8bd: mov rsi, r9
    rsi = v14232;

    // 0x1801bf8c0: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11549;

    // 0x1801bf8ca: mov r10, qword ptr [rbp - 0xf0]
    r10 = v11562;

    // 0x1801bf8d1: sub r10, rdi
    r10 = t219;

    // 0x1801bf8d8: mov rax, qword ptr [rbp - 0x108]
    rax = v11347;

    // 0x1801bf8df: sub rax, rdi
    rax = t220;

    // 0x1801bf8e2: add rdi, r10
    rdi = v14708;

    // 0x1801bf8e5: sub rax, r10
    rax = v14755;

    // 0x1801bf8e8: sub rdx, r10
    rdx = v14731;

    // 0x1801bf8eb: imul rax, r15
    rax = v14771;

    // 0x1801bf8ef: mov r9, r15
    r9 = v14643;

    // 0x1801bf8f2: add rdi, rax
    rdi = t221;

    // 0x1801bf8f5: sub rdx, rax
    rdx = t222;

    // 0x1801bf902: add rax, rdx
    rax = t223;

    // 0x1801bf905: imul rax, rbx
    rax = t224;

    // 0x1801bf909: add rax, rdi
    rax = t225;

    // 0x1801bf90c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v11373;

    // 0x1801bf913: sub rdx, rcx
    rdx = t226;

    // 0x1801bf920: add r10, rdx
    r10 = t227;

    // 0x1801bf923: mov r15, qword ptr [rbp - 0x88]
    r15 = v13507;

    // 0x1801bf93a: mov dl, byte ptr [rbp - 2]
    rdx = t228;

    // 0x1801bf947: mov r15, qword ptr [rbp - 0x100]
    r15 = v11297;

    // 0x1801bf94e: mov r13, qword ptr [rbp - 0x18]
    r13 = v14159;

    // 0x1801bf964: mov r8, qword ptr [rbp - 0x28]
    r8 = v14665;

    // 0x1801bf976: setne al
    rax = t229;

    // 0x1801bf979: or al, dl
    rax = t229;

    // 0x1801bf97b: and al, dil
    rax = t230;

    // 0x1801bf981: or rax, rbx
    rax = v14306;

    // 0x1801bf984: imul rax, r10
    rax = t231;

    // 0x1801bf988: add rax, qword ptr [rbp - 0x30]
    rax = t232;

    // 0x1801bf9a1: imul rax, rbx
    rax = t233;

    // 0x1801bf9a5: add rax, r11
    rax = t234;

    // 0x1801bf9bc: mov rsi, qword ptr [rbp - 0x48]
    rsi = v11601;

    // 0x1801bf9d0: or rcx, qword ptr [rbp - 0x110]
    rcx = v11471;

    // 0x1801bf9d7: or rcx, r9
    rcx = v14791;

    // 0x1801bf9da: mov rdi, qword ptr [rbp - 0x40]
    rdi = v13062;

    // 0x1801bf9de: or rcx, rdi
    rcx = v15072;

    // 0x1801bf9e1: imul rcx, rdx
    rcx = v15057;

    // 0x1801bf9e5: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v12133;

    // 0x1801bf9f2: mov rsi, rdx
    rsi = v15102;

    // 0x1801bfa02: imul rdx, rbx
    rdx = t235;

    // 0x1801bfa16: add rax, rdx
    rax = v15122;

    // 0x1801bfa2e: add rax, qword ptr [rbp - 0x70]
    rax = t236;

    // 0x1801bfa43: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v12765;

    // 0x1801bfa4a: imul rax, rcx
    rax = t237;

    // 0x1801bfa58: imul rdx, rcx
    rdx = t238;

    // 0x1801bfa66: add rcx, rdx
    rcx = t239;

    // 0x1801bfa69: imul rcx, qword ptr [rbp - 0x10]
    rcx = v15208;

    // 0x1801bfa6e: sub rdx, rcx
    rdx = t240;

    // 0x1801bfa7b: add rsi, rdx
    rsi = t241;

    // 0x1801bfa82: sub rdx, rsi
    rdx = v15220;

    // 0x1801bfa8f: add rdi, rdx
    rdi = t242;

    // 0x1801bfa92: imul rdi, qword ptr [rbp - 0x50]
    rdi = v15252;

    // 0x1801bfa97: sub rdx, rdi
    rdx = t243;

    // 0x1801bfaa4: add r8, rdx
    r8 = t244;

    // 0x1801bfaac: sub rdx, r8
    rdx = v15264;

    // 0x1801bfab9: add r9, rdx
    r9 = t245;

    // 0x1801bfabc: imul r9, qword ptr [rbp - 0x78]
    r9 = v15296;

    // 0x1801bfac1: sub rdx, r9
    rdx = t246;

    // 0x1801bface: add r10, rdx
    r10 = t247;

    // 0x1801bfad1: imul r10, qword ptr [rbp - 0x80]
    r10 = t248;

    // 0x1801bfad6: add rax, qword ptr [rbp - 0xe8]
    rax = t249;

    // 0x1801bfadd: add rax, rcx
    rax = t250;

    // 0x1801bfae0: add rax, rsi
    rax = v15338;

    // 0x1801bfae3: add rax, rdi
    rax = t251;

    // 0x1801bfae6: add rax, r8
    rax = v15354;

    // 0x1801bfae9: add rax, r9
    rax = t252;

    // 0x1801bfaec: add rax, r10
    rax = t253;

    // 0x1801bfaf9: add rcx, rax
    rcx = t254;

    // 0x1801bfafc: add rcx, qword ptr [rbp - 0x18]
    rcx = t255;

    // 0x1801bfb00: mov r12, r15
    r12 = v14887;

    // 0x1801bfb0a: pop rbp
    rbp = v11307;

    // 0x1803ddadc: mov rsp, r12
    rsp = v15404;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v14317;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v14470;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v14613;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v14935;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v14823;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v14988;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v15017;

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
    rax = v15144;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18022dfd2: mov rbx, r9
    rbx = v15460;

    // 0x18022dfd5: mov rdi, rcx
    rdi = v15446;

    // 0x18022e094: mov rbx, qword ptr [rsp + 0x60]
    rbx = v15466;

    // 0x18022e09d: pop rdi
    rdi = v15432;

    // 0x180390143: pop rax
    rax = v15569;

    // 0x18039025e: pop rbx
    rbx = v15571;

    // 0x18039025f: pop rax
    rax = v15649;

    // 0x1803901b4: pop rax
    rax = v15776;

    // 0x180cee21a: mov rax, qword ptr [r12]
    rax = v16203;

    // 0x180f75f69: mov rbp, rsp
    rbp = v16296;

    // 0x180f75f6c: sub rsp, 0x148
    rsp = 0x7fff001fece8;

    // 0x180f75f7a: mov rax, qword ptr [r12]
    rax = v16236;

    // 0x180f75f85: mov rax, qword ptr [r12 + 0x38]
    rax = v15438;

    // 0x180f75f91: mov r8, qword ptr [r12 + 0x50]
    r8 = v15760;

    // 0x180f75f96: mov rax, qword ptr [r12 + 0x78]
    rax = v15446;

    // 0x180f75fa2: mov rax, qword ptr [r12 + 0x80]
    rax = v15448;

    // 0x180f75fb1: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v15773;

    // 0x180f75fb9: mov r9, qword ptr [r12 + 0x198]
    r9 = v16257;

    // 0x180f75fc8: mov rcx, rbx
    rcx = v16387;

    // 0x180f75fcb: sub rcx, rdx
    rcx = t256;

    // 0x180f75ff3: mov r11, qword ptr [r12 + 0xa0]
    r11 = v15454;

    // 0x180f76003: imul rcx, rax
    rcx = v16391;

    // 0x180f76007: mov r14, rax
    r14 = v16438;

    // 0x180f7600a: mov r13, qword ptr [r12 + 0xc0]
    r13 = v15924;

    // 0x180f76012: mov rax, qword ptr [r12 + 0xc8]
    rax = v15460;

    // 0x180f76021: mov rax, qword ptr [r12 + 0xf8]
    rax = v15468;

    // 0x180f76030: mov rax, qword ptr [r12 + 0x138]
    rax = v15478;

    // 0x180f7603f: mov r10, qword ptr [r12 + 0x170]
    r10 = v15937;

    // 0x180f7604e: mov r15, qword ptr [r12 + 0x178]
    r15 = v15488;

    // 0x180f76056: mov rax, qword ptr [rcx + rdx]
    rax = v13507;

    // 0x180f7606f: mov rcx, rax
    rcx = v16502;

    // 0x180f7609b: mov rax, r8
    rax = v16355;

    // 0x180f760a4: mov rsi, rbx
    rsi = v16387;

    // 0x180f760aa: imul rsi, r14
    rsi = v16596;

    // 0x180f760cc: mov rcx, rbx
    rcx = v16387;

    // 0x180f760d6: sub rcx, r11
    rcx = t257;

    // 0x180f760d9: imul rcx, r14
    rcx = v16651;

    // 0x180f760ee: mov rsi, rbx
    rsi = v16387;

    // 0x180f760f4: mov rdi, rsi
    rdi = v16685;

    // 0x180f76107: imul r8, r14
    r8 = v16705;

    // 0x180f7616b: imul rdi, r14
    rdi = v16817;

    // 0x180f761bc: mov rsi, rdx
    rsi = v16910;

    // 0x180f761bf: mov r11, rdx
    r11 = v16910;

    // 0x180f761d2: mov rdx, r13
    rdx = v16446;

    // 0x180f761ec: imul rdi, r10
    rdi = v16932;

    // 0x180f761f0: mov r12, r10
    r12 = v16968;

    // 0x180f76203: mov rcx, r11
    rcx = v16920;

    // 0x180f76216: mov rcx, rbx
    rcx = v16387;

    // 0x180f7621d: sub rcx, r15
    rcx = t258;

    // 0x180f76220: imul rcx, r14
    rcx = v17031;

    // 0x180f76224: mov rax, qword ptr [rcx + r15]
    rax = v16856;

    // 0x180f7622f: imul r8, r14
    r8 = v16981;

    // 0x180f76233: mov r13, r14
    r13 = v16444;

    // 0x180f76244: mov r10, rax
    r10 = v17062;

    // 0x180f76247: xor r10, r9
    r10 = v17064;

    // 0x180f7624e: mov rcx, r10
    rcx = v17075;

    // 0x180f76255: mov r8, r10
    r8 = v17075;

    // 0x180f76269: mov r14, rax
    r14 = v17062;

    // 0x180f7626c: xor r14, rbx
    r14 = v17104;

    // 0x180f76273: mov rcx, r14
    rcx = v17115;

    // 0x180f7627a: mov r15, r14
    r15 = v17115;

    // 0x180f762af: mov r15, rax
    r15 = v17062;

    // 0x180f762b2: mov r10, rax
    r10 = v17062;

    // 0x180f762b5: xor r10, r9
    r10 = v17185;

    // 0x180f762bc: mov rcx, r10
    rcx = v17198;

    // 0x180f762c3: mov r14, r10
    r14 = v17198;

    // 0x180f762d7: mov rax, r12
    rax = v16979;

    // 0x180f762fc: mov r14, r15
    r14 = v17187;

    // 0x180f762ff: mov r12, r15
    r12 = v17187;

    // 0x180f76306: xor r14, r10
    r14 = v17277;

    // 0x180f7630d: mov rcx, r14
    rcx = v17301;

    // 0x180f76314: mov r15, r14
    r15 = v17301;

    // 0x180f76340: imul rcx, rdi
    rcx = v17010;

    // 0x180f76369: mov rcx, r11
    rcx = v16920;

    // 0x180f76383: imul rdi, r13
    rdi = v17409;

    // 0x180f7639a: mov rdi, r12
    rdi = v17281;

    // 0x180f763a1: or rdi, rcx
    rdi = v17474;

    // 0x180f763ae: mov r14, rdi
    r14 = v17496;

    // 0x180f763b1: xor r14, rbx
    r14 = v17503;

    // 0x180f763b8: mov rcx, r14
    rcx = v17514;

    // 0x180f763bf: mov r10, r14
    r10 = v17514;

    // 0x180f763d3: mov r12, rdi
    r12 = v17496;

    // 0x180f763d6: xor r12, r15
    r12 = v17543;

    // 0x180f763dd: mov rcx, r12
    rcx = v17554;

    // 0x180f763e4: mov r9, r12
    r9 = v17554;

    // 0x180f76419: mov r14, rdi
    r14 = v17496;

    // 0x180f7641c: xor r14, r10
    r14 = v17624;

    // 0x180f76423: mov rcx, r14
    rcx = v17635;

    // 0x180f7642a: mov r15, r14
    r15 = v17635;

    // 0x180f7645b: xor rdi, r14
    rdi = v17701;

    // 0x180f76462: mov rcx, rdi
    rcx = v17710;

    // 0x180f76469: mov r15, rdi
    r15 = v17710;

    // 0x180f764ae: imul r8, rax
    r8 = v17449;

    // 0x180f764bf: mov rsi, qword ptr [rbp - 0x40]
    rsi = v16385;

    // 0x180f764c6: mov r10, r11
    r10 = v16920;

    // 0x180f764d9: imul rcx, r13
    rcx = v17820;

    // 0x180f764f1: mov r15, rdx
    r15 = v17865;

    // 0x180f764f4: xor r15, r14
    r15 = v17867;

    // 0x180f764fb: mov rcx, r15
    rcx = v17878;

    // 0x180f76502: mov r10, r15
    r10 = v17878;

    // 0x180f76516: mov rax, rdx
    rax = v17865;

    // 0x180f76519: xor rax, r12
    rax = v17907;

    // 0x180f76520: mov rcx, rax
    rcx = v17918;

    // 0x180f76527: mov r13, rax
    r13 = v17918;

    // 0x180f7655d: mov r15, rdx
    r15 = v17865;

    // 0x180f76560: xor r15, rax
    r15 = v17988;

    // 0x180f76567: mov rcx, r15
    rcx = v17999;

    // 0x180f7656e: mov r12, r15
    r12 = v17999;

    // 0x180f7659c: mov r12, rdx
    r12 = v17865;

    // 0x180f765a3: xor r12, r15
    r12 = v18058;

    // 0x180f765aa: mov rcx, r12
    rcx = v18080;

    // 0x180f765b1: mov r13, r12
    r13 = v18080;

    // 0x180f765e6: imul rax, r9
    rax = v17851;

    // 0x180f765ea: mov r13, qword ptr [rbp - 0x28]
    r13 = v16942;

    // 0x180f7660e: mov r11, rsi
    r11 = v17830;

    // 0x180f76611: mov r12, qword ptr [rbp - 0xd8]
    r12 = v16920;

    // 0x180f76618: mov rax, r12
    rax = v18219;

    // 0x180f7662b: mov rsi, qword ptr [rbp - 0x60]
    rsi = v17060;

    // 0x180f7662f: imul rcx, rsi
    rcx = v18200;

    // 0x180f76646: or r9, rdx
    r9 = v17865;

    // 0x180f76653: mov rax, r9
    rax = v18269;

    // 0x180f76656: xor rax, rbx
    rax = v18276;

    // 0x180f7665d: mov rcx, rax
    rcx = v18287;

    // 0x180f76664: mov r8, rax
    r8 = v18287;

    // 0x180f7667b: mov r15, r9
    r15 = v18269;

    // 0x180f7667e: xor r15, rax
    r15 = v18323;

    // 0x180f76685: mov rcx, r15
    rcx = v18334;

    // 0x180f7668c: mov r14, r15
    r14 = v18334;

    // 0x180f766be: mov r8, r9
    r8 = v18269;

    // 0x180f766c1: xor r8, rax
    r8 = v18397;

    // 0x180f766c8: mov rcx, r8
    rcx = v18408;

    // 0x180f766cf: mov r15, r8
    r15 = v18408;

    // 0x180f76702: xor r9, rax
    r9 = v18471;

    // 0x180f76709: mov rcx, r9
    rcx = v18480;

    // 0x180f76710: mov r15, r9
    r15 = v18480;

    // 0x180f76739: mov rdx, qword ptr [rbp - 0x20]
    rdx = v17803;

    // 0x180f7674f: imul rax, r10
    rax = v18233;

    // 0x180f76756: mov r9, r13
    r9 = v18180;

    // 0x180f76776: mov r11, r12
    r11 = v18219;

    // 0x180f76779: mov rax, r12
    rax = v18219;

    // 0x180f7678c: imul rcx, rsi
    rcx = v18603;

    // 0x180f767a4: mov r13, rax
    r13 = v18648;

    // 0x180f767a7: mov rsi, rax
    rsi = v18648;

    // 0x180f767aa: xor r13, r12
    r13 = v18650;

    // 0x180f767b1: mov rcx, r13
    rcx = v18663;

    // 0x180f767b8: mov r15, r13
    r15 = v18663;

    // 0x180f767cc: mov r8, rsi
    r8 = v18654;

    // 0x180f767cf: xor r8, rax
    r8 = v18692;

    // 0x180f767d6: mov rcx, r8
    rcx = v18703;

    // 0x180f767dd: mov rdi, r8
    rdi = v18703;

    // 0x180f76813: mov rdi, rsi
    rdi = v18654;

    // 0x180f7681a: xor rdi, rax
    rdi = v18773;

    // 0x180f76821: mov rcx, rdi
    rcx = v18795;

    // 0x180f76828: mov r8, rdi
    r8 = v18795;

    // 0x180f76857: mov rdi, rsi
    rdi = v18654;

    // 0x180f7685a: xor rdi, rax
    rdi = v18854;

    // 0x180f76861: mov rcx, rdi
    rcx = v18865;

    // 0x180f76868: mov r8, rdi
    r8 = v18865;

    // 0x180f768b3: imul r10, rax
    r10 = v18634;

    // 0x180f768ba: mov r10, rsi
    r10 = v18997;

    // 0x180f768c7: mov rdi, qword ptr [rbp - 0x40]
    rdi = v16385;

    // 0x180f768ce: mov rdx, r11
    rdx = v18620;

    // 0x180f768e1: imul rsi, rax
    rsi = v19030;

    // 0x180f768e5: mov rax, qword ptr [rbp - 0x18]
    rax = v16446;

    // 0x180f768e9: mov r8, qword ptr [rbp - 0x70]
    r8 = v16500;

    // 0x180f768ed: sub rax, r8
    rax = t259;

    // 0x180f768f0: add rax, rcx
    rax = t260;

    // 0x180f76900: sub rax, rcx
    rax = t261;

    // 0x180f76903: mov rdx, rax
    rdx = v19071;

    // 0x180f76910: add rax, rdx
    rax = t262;

    // 0x180f76913: add rax, rsi
    rax = t263;

    // 0x180f76916: add rcx, r8
    rcx = t264;

    // 0x180f76919: mov r9, qword ptr [rbp - 0x60]
    r9 = v17060;

    // 0x180f7691d: imul rax, r9
    rax = v19091;

    // 0x180f76921: add rcx, rax
    rcx = t265;

    // 0x180f7693c: mov rcx, r11
    rcx = v18620;

    // 0x180f7695d: mov r8, qword ptr [rbp - 0x80]
    r8 = v17187;

    // 0x180f76961: mov rsi, r8
    rsi = v19185;

    // 0x180f76964: xor rsi, rdx
    rsi = v19183;

    // 0x180f7696b: mov rcx, rsi
    rcx = v19196;

    // 0x180f76972: mov rax, rsi
    rax = v19196;

    // 0x180f76989: mov rdi, r8
    rdi = v19185;

    // 0x180f7698c: xor rdi, rsi
    rdi = v19232;

    // 0x180f76993: mov rcx, rdi
    rcx = v19243;

    // 0x180f7699a: mov r11, rdi
    r11 = v19243;

    // 0x180f769bc: mov rsi, r8
    rsi = v19185;

    // 0x180f769bf: xor rsi, rdx
    rsi = v19294;

    // 0x180f769c6: mov rcx, rsi
    rcx = v19305;

    // 0x180f769cd: mov rdi, rsi
    rdi = v19305;

    // 0x180f76a02: imul r10, r9
    r10 = v19005;

    // 0x180f76a1f: mov rsi, r8
    rsi = v19185;

    // 0x180f76a22: xor rsi, rdx
    rsi = v19412;

    // 0x180f76a29: mov rcx, rsi
    rcx = v19423;

    // 0x180f76a30: mov rdi, rsi
    rdi = v19423;

    // 0x180f76a56: mov rdi, rdx
    rdi = v19487;

    // 0x180f76a59: mov rcx, qword ptr [rbp - 0x38]
    rcx = v17865;

    // 0x180f76a61: add rcx, qword ptr [rbp - 0x50]
    rcx = v18249;

    // 0x180f76a6f: mov rsi, rcx
    rsi = v19500;

    // 0x180f76a72: mov r15, rcx
    r15 = v19500;

    // 0x180f76a75: xor rsi, rdx
    rsi = v19508;

    // 0x180f76a7c: mov rcx, rsi
    rcx = v19521;

    // 0x180f76a83: mov r9, rsi
    r9 = v19521;

    // 0x180f76a9a: mov r12, r9
    r12 = v19575;

    // 0x180f76aa7: mov rdx, r15
    rdx = v19512;

    // 0x180f76aaa: xor rdx, rax
    rdx = v19581;

    // 0x180f76ab1: mov rcx, rdx
    rcx = v19592;

    // 0x180f76ab8: mov rsi, rdx
    rsi = v19592;

    // 0x180f76ac9: mov r13, qword ptr [rbp - 0x78]
    r13 = v16979;

    // 0x180f76aef: mov rcx, qword ptr [rbp - 0x30]
    rcx = v18654;

    // 0x180f76af7: or rcx, r8
    rcx = v19185;

    // 0x180f76b04: mov rdx, rcx
    rdx = v19687;

    // 0x180f76b07: mov rbx, rcx
    rbx = v19687;

    // 0x180f76b0a: xor rdx, rax
    rdx = v19694;

    // 0x180f76b11: mov rcx, rdx
    rcx = v19707;

    // 0x180f76b18: mov rsi, rdx
    rsi = v19707;

    // 0x180f76b1f: shr rsi, cl
    rsi = v19722;

    // 0x180f76b29: mov rdi, rsi
    rdi = v19743;

    // 0x180f76b3a: mov rdx, rbx
    rdx = v19698;

    // 0x180f76b3d: xor rdx, rax
    rdx = v19760;

    // 0x180f76b44: mov rcx, rdx
    rcx = v19771;

    // 0x180f76b4b: mov rsi, rdx
    rsi = v19771;

    // 0x180f76b84: mov r9, qword ptr [rbp - 0x48]
    r9 = v17474;

    // 0x180f76b88: mov rsi, r9
    rsi = v19843;

    // 0x180f76b8b: xor rsi, rax
    rsi = v19841;

    // 0x180f76b92: mov rcx, rsi
    rcx = v19854;

    // 0x180f76b99: mov r10, rsi
    r10 = v19854;

    // 0x180f76bb4: mov rsi, r9
    rsi = v19843;

    // 0x180f76bb7: xor rsi, rax
    rsi = v19894;

    // 0x180f76bbe: mov rcx, rsi
    rcx = v19905;

    // 0x180f76bc5: mov r8, rsi
    r8 = v19905;

    // 0x180f76bff: mov rsi, r15
    rsi = v19512;

    // 0x180f76c06: mov r8, r15
    r8 = v19512;

    // 0x180f76c09: xor r8, rax
    r8 = v19982;

    // 0x180f76c10: mov rcx, r8
    rcx = v20006;

    // 0x180f76c17: mov r15, r8
    r15 = v20006;

    // 0x180f76c28: mov rdx, r12
    rdx = v19579;

    // 0x180f76c57: mov r8, rsi
    r8 = v19984;

    // 0x180f76c5a: xor r8, rax
    r8 = v20089;

    // 0x180f76c61: mov rcx, r8
    rcx = v20100;

    // 0x180f76c68: mov r12, r8
    r12 = v20100;

    // 0x180f76c9e: mov r12, r9
    r12 = v19843;

    // 0x180f76ca1: xor r12, rax
    r12 = v20170;

    // 0x180f76ca8: mov rcx, r12
    rcx = v20181;

    // 0x180f76caf: mov r8, r12
    r8 = v20181;

    // 0x180f76cb6: shr r8, cl
    r8 = v20196;

    // 0x180f76cec: mov rsi, rbx
    rsi = v19698;

    // 0x180f76cf3: mov rax, rbx
    rax = v19698;

    // 0x180f76cf6: xor rax, rdx
    rax = v20262;

    // 0x180f76cfd: mov rcx, rax
    rcx = v20286;

    // 0x180f76d04: mov r8, rax
    r8 = v20286;

    // 0x180f76d15: mov rdx, qword ptr [rbp - 0x68]
    rdx = v19743;

    // 0x180f76d3c: mov rax, rsi
    rax = v20264;

    // 0x180f76d3f: xor rax, rdi
    rax = v20358;

    // 0x180f76d46: mov rcx, rax
    rcx = v20369;

    // 0x180f76d4d: mov r8, rax
    r8 = v20369;

    // 0x180f76d54: shr r8, cl
    r8 = v20384;

    // 0x180f76d82: xor r9, rax
    r9 = v20439;

    // 0x180f76d89: mov rcx, r9
    rcx = v20448;

    // 0x180f76d90: mov r8, r9
    r8 = v20448;

    // 0x180f76ddd: mov r15, rsi
    r15 = v20569;

    // 0x180f76de0: imul r13, qword ptr [rbp - 0x20]
    r13 = v19164;

    // 0x180f76de5: mov rcx, qword ptr [rbp - 0x70]
    rcx = v19134;

    // 0x180f76dfd: mov r11, rax
    r11 = v20609;

    // 0x180f76e0a: mov r9, qword ptr [rbp - 0x58]
    r9 = v16502;

    // 0x180f76e0e: mov rsi, r9
    rsi = v20621;

    // 0x180f76e18: mov rcx, rsi
    rcx = v20632;

    // 0x180f76e1f: mov r10, rsi
    r10 = v20632;

    // 0x180f76e33: mov r8, r9
    r8 = v20621;

    // 0x180f76e3d: mov rcx, r8
    rcx = v20672;

    // 0x180f76e44: mov rdx, r8
    rdx = v20672;

    // 0x180f76e66: mov rdi, r9
    rdi = v20621;

    // 0x180f76e70: mov rcx, rdi
    rcx = v20734;

    // 0x180f76e77: mov rax, rdi
    rax = v20734;

    // 0x180f76e95: mov rdi, r9
    rdi = v20621;

    // 0x180f76e9f: mov rcx, rdi
    rcx = v20792;

    // 0x180f76ea6: mov r8, rdi
    r8 = v20792;

    // 0x180f76ed4: mov r12, qword ptr [rbp - 0x60]
    r12 = v17060;

    // 0x180f76ed8: imul r11, r12
    r11 = v20617;

    // 0x180f76f0a: mov r8, r9
    r8 = v20621;

    // 0x180f76f14: mov rcx, r8
    rcx = v20929;

    // 0x180f76f17: mov r9, r8
    r9 = v20929;

    // 0x180f76f41: mov r10, rdx
    r10 = v20993;

    // 0x180f76f4e: mov r8, qword ptr [rbp - 0x90]
    r8 = v16461;

    // 0x180f76f55: mov rdi, r8
    rdi = v20999;

    // 0x180f76f58: xor rdi, rdx
    rdi = t266;

    // 0x180f76f5b: imul rdi, rdx
    rdi = t267;

    // 0x180f76f5f: mov rcx, rdi
    rcx = v21010;

    // 0x180f76f62: shr rcx, 0x3c
    rcx = t268;

    // 0x180f76f66: mov r9, rdi
    r9 = v21010;

    // 0x180f76f69: shr r9, 0x20
    r9 = t269;

    // 0x180f76f6d: shr r9, cl
    r9 = t270;

    // 0x180f76f77: xor r9, rdi
    r9 = t271;

    // 0x180f76f7a: imul r9, rdx
    r9 = t272;

    // 0x180f76f88: mov rsi, r8
    rsi = v20999;

    // 0x180f76f8b: mov r14, r8
    r14 = v20999;

    // 0x180f76f8e: xor rsi, rdx
    rsi = t273;

    // 0x180f76f91: imul rsi, rdx
    rsi = t274;

    // 0x180f76f95: mov rcx, rsi
    rcx = v21081;

    // 0x180f76f98: shr rcx, 0x3c
    rcx = t275;

    // 0x180f76f9c: mov rdi, rsi
    rdi = v21081;

    // 0x180f76f9f: shr rdi, 0x20
    rdi = t276;

    // 0x180f76fa3: shr rdi, cl
    rdi = t277;

    // 0x180f76fa6: xor rdi, rsi
    rdi = t278;

    // 0x180f76fa9: imul rdi, rdx
    rdi = t279;

    // 0x180f76fb1: mov r10, qword ptr [rbp - 0x40]
    r10 = v16385;

    // 0x180f76fc9: sub rdx, rax
    rdx = v21147;

    // 0x180f76fcc: imul rdx, rcx
    rdx = v21149;

    // 0x180f76fd0: xor rdi, r9
    rdi = t280;

    // 0x180f76fe2: sete sil
    rsi = t281;

    // 0x180f76ff0: xor r8, rdi
    r8 = t282;

    // 0x180f76ff3: imul r8, rdi
    r8 = t283;

    // 0x180f76ff7: mov rcx, r8
    rcx = v21196;

    // 0x180f76ffa: shr rcx, 0x3c
    rcx = t284;

    // 0x180f76ffe: mov rbx, r8
    rbx = v21196;

    // 0x180f77001: shr rbx, 0x20
    rbx = t285;

    // 0x180f77005: shr rbx, cl
    rbx = t286;

    // 0x180f77008: xor rbx, r8
    rbx = t287;

    // 0x180f7700b: imul rbx, rdi
    rbx = t288;

    // 0x180f7700f: and esi, r12d
    rsi = t289;

    // 0x180f77012: xor rbx, r9
    rbx = t290;

    // 0x180f77025: sete r11b
    r11 = t291;

    // 0x180f77033: mov r8, r14
    r8 = v21072;

    // 0x180f77036: xor r8, rdi
    r8 = t292;

    // 0x180f77039: imul r8, rdi
    r8 = t293;

    // 0x180f7703d: mov rcx, r8
    rcx = v21281;

    // 0x180f77040: shr rcx, 0x3c
    rcx = t294;

    // 0x180f77044: mov rbx, r8
    rbx = v21281;

    // 0x180f77047: shr rbx, 0x20
    rbx = t295;

    // 0x180f7704b: shr rbx, cl
    rbx = t296;

    // 0x180f7704e: xor rbx, r8
    rbx = t297;

    // 0x180f77051: imul rbx, rdi
    rbx = t298;

    // 0x180f77055: xor rbx, r9
    rbx = t299;

    // 0x180f7706a: sete cl
    rcx = t300;

    // 0x180f7706d: and ecx, r11d
    rcx = t301;

    // 0x180f77070: mov r11, rcx
    r11 = v21343;

    // 0x180f7707d: mov r8, r14
    r8 = v21072;

    // 0x180f77080: xor r8, rdi
    r8 = t302;

    // 0x180f77083: imul r8, rdi
    r8 = t303;

    // 0x180f77087: mov rcx, r8
    rcx = v21363;

    // 0x180f7708a: shr rcx, 0x3c
    rcx = t304;

    // 0x180f7708e: mov rbx, r8
    rbx = v21363;

    // 0x180f77091: shr rbx, 0x20
    rbx = t305;

    // 0x180f77095: shr rbx, cl
    rbx = t306;

    // 0x180f77098: and r11d, esi
    r11 = t307;

    // 0x180f7709f: xor rbx, r8
    rbx = t308;

    // 0x180f770a2: imul rbx, rdi
    rbx = t309;

    // 0x180f770a6: xor rbx, r9
    rbx = t310;

    // 0x180f770b0: add rdx, rax
    rdx = v21157;

    // 0x180f770b3: mov rsi, rbx
    rsi = v21422;

    // 0x180f770b6: sub rsi, rdx
    rsi = t311;

    // 0x180f770c3: mov r8, qword ptr [rbp - 0x80]
    r8 = v17187;

    // 0x180f770c7: xor r8, rdi
    r8 = v21458;

    // 0x180f770ce: mov rcx, r8
    rcx = v21469;

    // 0x180f770d5: mov r9, r8
    r9 = v21469;

    // 0x180f770e9: add rax, rsi
    rax = t312;

    // 0x180f77101: imul rax, r11
    rax = t313;

    // 0x180f77105: add rax, rdx
    rax = t314;

    // 0x180f77108: mov rdx, r9
    rdx = v21519;

    // 0x180f7710b: sub rdx, rax
    rdx = t315;

    // 0x180f77118: mov r8, qword ptr [rbp - 0x30]
    r8 = v19698;

    // 0x180f7711c: xor r8, rdi
    r8 = v21559;

    // 0x180f77123: mov rcx, r8
    rcx = v21570;

    // 0x180f7712a: mov rsi, r8
    rsi = v21570;

    // 0x180f7713e: add r13, rdx
    r13 = t316;

    // 0x180f7714c: mov r9, rsi
    r9 = v21620;

    // 0x180f7715d: mov rsi, qword ptr [rbp - 0x38]
    rsi = v19512;

    // 0x180f77161: xor rsi, rdi
    rsi = v21640;

    // 0x180f77168: mov rcx, rsi
    rcx = v21651;

    // 0x180f7716f: mov rdx, rsi
    rdx = v21651;

    // 0x180f7718a: mov r8, qword ptr [rbp - 0x48]
    r8 = v17474;

    // 0x180f7718e: xor r8, rdi
    r8 = v21691;

    // 0x180f77195: mov rcx, r8
    rcx = v21702;

    // 0x180f7719c: mov rsi, r8
    rsi = v21702;

    // 0x180f771da: mov rcx, qword ptr [rbp - 0x18]
    rcx = v19550;

    // 0x180f771de: mov r14, r12
    r14 = v20857;

    // 0x180f771ec: mov rcx, r9
    rcx = v21627;

    // 0x180f771ef: sub rcx, rax
    rcx = t317;

    // 0x180f771f2: add rcx, rsi
    rcx = t318;

    // 0x180f771f5: sub rcx, r13
    rcx = v21836;

    // 0x180f77202: add r10, rcx
    r10 = t319;

    // 0x180f77216: lea rcx, [rax + r13]
    rcx = v21541;

    // 0x180f7721a: add rcx, r10
    rcx = v21893;

    // 0x180f77227: sub rdx, rcx
    rdx = t320;

    // 0x180f77234: mov rsi, qword ptr [rbp - 0x50]
    rsi = v18249;

    // 0x180f77238: mov r9, rsi
    r9 = v21915;

    // 0x180f7723b: xor r9, r8
    r9 = v21913;

    // 0x180f77242: mov rcx, r9
    rcx = v21926;

    // 0x180f77249: mov rdi, r9
    rdi = v21926;

    // 0x180f7725d: mov r15, rsi
    r15 = v21915;

    // 0x180f77260: xor r15, r11
    r15 = v21955;

    // 0x180f77267: mov rcx, r15
    rcx = v21966;

    // 0x180f7726e: mov r12, r15
    r12 = v21966;

    // 0x180f7728d: imul rdx, rcx
    rdx = v21905;

    // 0x180f772b3: mov r9, rsi
    r9 = v21915;

    // 0x180f772b6: xor r9, r8
    r9 = v22067;

    // 0x180f772bd: mov rcx, r9
    rcx = v22078;

    // 0x180f772c4: mov r11, r9
    r11 = v22078;

    // 0x180f772f6: mov r11, rsi
    r11 = v21915;

    // 0x180f772f9: xor r11, r9
    r11 = v22144;

    // 0x180f77300: mov rcx, r11
    rcx = v22155;

    // 0x180f77307: mov r15, r11
    r15 = v22155;

    // 0x180f7732f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v19381;

    // 0x180f77348: mov r11, qword ptr [rbp - 0xc0]
    r11 = v19113;

    // 0x180f77353: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v20859;

    // 0x180f77370: mov r11, rcx
    r11 = v22261;

    // 0x180f7737d: mov r9, rsi
    r9 = v21915;

    // 0x180f77380: xor r9, r8
    r9 = v22270;

    // 0x180f77387: mov rcx, r9
    rcx = v22281;

    // 0x180f7738e: mov rsi, r9
    rsi = v22281;

    // 0x180f773a9: mov rcx, rsi
    rcx = v22321;

    // 0x180f773ac: sub rcx, rax
    rcx = t321;

    // 0x180f773af: sub rcx, r13
    rcx = v22341;

    // 0x180f773b2: sub rcx, r10
    rcx = v22349;

    // 0x180f773b5: sub rcx, rdx
    rcx = t322;

    // 0x180f773c2: add rdi, rcx
    rdi = t323;

    // 0x180f773c5: add rax, qword ptr [rbp - 0x108]
    rax = t324;

    // 0x180f773cc: add rax, r13
    rax = v22383;

    // 0x180f773cf: add rax, r10
    rax = v22391;

    // 0x180f773d2: add rax, rdx
    rax = t325;

    // 0x180f773df: add rcx, rax
    rcx = t326;

    // 0x180f773e2: mov rdx, r11
    rdx = v22268;

    // 0x180f773ed: add rcx, rdi
    rcx = v22417;

    // 0x180f773f0: mov rsi, rcx
    rsi = v22442;

    // 0x180f773fa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v16342;

    // 0x180f77408: sub rcx, r14
    rcx = v22463;

    // 0x180f7740b: mov rdi, qword ptr [rbp - 0x18]
    rdi = v21804;

    // 0x180f7740f: mov r10, qword ptr [rbp - 0x28]
    r10 = v21393;

    // 0x180f77413: or rdi, r10
    rdi = v22486;

    // 0x180f7741a: mov rax, qword ptr [rbp - 0x78]
    rax = v22017;

    // 0x180f7741e: mov r11, qword ptr [rbp - 0x58]
    r11 = v21129;

    // 0x180f77422: or rax, r11
    rax = v22506;

    // 0x180f77425: mov r13, qword ptr [rbp - 0x20]
    r13 = v21039;

    // 0x180f77429: or rax, r13
    rax = v22510;

    // 0x180f7742c: or rax, rdi
    rax = t327;

    // 0x180f7742f: or rax, rdx
    rax = v22526;

    // 0x180f77432: or rax, qword ptr [rbp - 0x30]
    rax = v22533;

    // 0x180f77436: imul rax, rcx
    rax = t328;

    // 0x180f7743a: mov r8, qword ptr [rbp - 0x98]
    r8 = v16199;

    // 0x180f7744e: mov r9, qword ptr [rbp - 0x90]
    r9 = v16461;

    // 0x180f77455: mov rdi, r9
    rdi = v22566;

    // 0x180f77458: xor rdi, rsi
    rdi = t329;

    // 0x180f7745b: imul rdi, rsi
    rdi = t330;

    // 0x180f7745f: mov rcx, rdi
    rcx = v22577;

    // 0x180f77462: shr rcx, 0x3c
    rcx = t331;

    // 0x180f77466: mov rdx, rdi
    rdx = v22577;

    // 0x180f77469: shr rdx, 0x20
    rdx = t332;

    // 0x180f7746d: shr rdx, cl
    rdx = t333;

    // 0x180f77470: add rax, r14
    rax = v22547;

    // 0x180f77477: xor rdx, rdi
    rdx = t334;

    // 0x180f7747a: imul rdx, rsi
    rdx = t335;

    // 0x180f77488: mov rsi, r9
    rsi = v22566;

    // 0x180f7748b: xor rsi, rax
    rsi = t336;

    // 0x180f7748e: imul rsi, rax
    rsi = t337;

    // 0x180f77492: mov rcx, rsi
    rcx = v22647;

    // 0x180f77495: shr rcx, 0x3c
    rcx = t338;

    // 0x180f77499: mov r12, rsi
    r12 = v22647;

    // 0x180f7749c: shr r12, 0x20
    r12 = t339;

    // 0x180f774a0: shr r12, cl
    r12 = t340;

    // 0x180f774a3: xor r12, rsi
    r12 = t341;

    // 0x180f774a6: imul r12, rax
    r12 = t342;

    // 0x180f774aa: xor r12, rdx
    r12 = t343;

    // 0x180f774b7: mov rax, qword ptr [rbp - 0xe0]
    rax = v16357;

    // 0x180f774be: imul rdx, rax
    rdx = t344;

    // 0x180f774c2: mov r15, qword ptr [rbp - 0x118]
    r15 = v16474;

    // 0x180f774c9: sub rax, r15
    rax = t345;

    // 0x180f774cc: or r13, r11
    r13 = v22508;

    // 0x180f774cf: mov rsi, r13
    rsi = v22712;

    // 0x180f774d9: imul rsi, rax
    rsi = v22704;

    // 0x180f774e7: xor r8, r12
    r8 = t346;

    // 0x180f774ea: add r15, rsi
    r15 = t347;

    // 0x180f774ed: sub r8, r15
    r8 = t348;

    // 0x180f774fa: mov r14, qword ptr [rbp - 0x80]
    r14 = v17187;

    // 0x180f774fe: mov r11, r14
    r11 = v22763;

    // 0x180f77501: xor r11, r9
    r11 = v22761;

    // 0x180f77508: mov rcx, r11
    rcx = v22774;

    // 0x180f7750f: mov rbx, r11
    rbx = v22774;

    // 0x180f77516: shr rbx, cl
    rbx = v22789;

    // 0x180f77523: add rdi, r8
    rdi = t349;

    // 0x180f77537: mov r9, r14
    r9 = v22763;

    // 0x180f7753a: xor r9, r8
    r9 = v22824;

    // 0x180f77541: mov rcx, r9
    rcx = v22835;

    // 0x180f77548: mov r11, r9
    r11 = v22835;

    // 0x180f77569: imul rdi, r10
    rdi = t350;

    // 0x180f7756d: lea r8, [r15 + rdi]
    r8 = t351;

    // 0x180f77571: sub r9, r8
    r9 = t352;

    // 0x180f7757e: add rcx, r9
    rcx = t353;

    // 0x180f77581: sub rdx, r15
    rdx = t354;

    // 0x180f77592: sub r9, r15
    r9 = t355;

    // 0x180f7759a: sub rdx, rdi
    rdx = t356;

    // 0x180f7759d: sub rdx, rcx
    rdx = v22944;

    // 0x180f775a0: mov r15, qword ptr [rbp - 0x30]
    r15 = v21871;

    // 0x180f775a8: sub r9, rdi
    r9 = t357;

    // 0x180f775ab: sub r9, rcx
    r9 = v22966;

    // 0x180f775ae: sub r9, rdx
    r9 = v22974;

    // 0x180f775bb: add r11, r9
    r11 = t358;

    // 0x180f775be: add rdi, rsi
    rdi = t359;

    // 0x180f775c1: sub rax, rdi
    rax = t360;

    // 0x180f775c4: sub rax, rcx
    rax = v23008;

    // 0x180f775c7: add rcx, r8
    rcx = v22895;

    // 0x180f775ca: sub rax, rdx
    rax = v23016;

    // 0x180f775cd: add rcx, rdx
    rcx = v23024;

    // 0x180f775d0: mov rbx, qword ptr [rbp - 0x78]
    rbx = v22017;

    // 0x180f775d4: imul r11, rbx
    r11 = v22992;

    // 0x180f775d8: sub rax, r11
    rax = t361;

    // 0x180f775db: add rcx, r11
    rcx = t362;

    // 0x180f775de: mov r14, qword ptr [rbp - 0x60]
    r14 = v22268;

    // 0x180f775e6: add rcx, rax
    rcx = v23062;

    // 0x180f775e9: mov r10, qword ptr [rbp - 0x98]
    r10 = v16199;

    // 0x180f775fe: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v16370;

    // 0x180f77605: imul rsi, rdx
    rsi = t363;

    // 0x180f77609: mov r8, qword ptr [rbp - 0x120]
    r8 = v16746;

    // 0x180f77610: sub rdx, r8
    rdx = t364;

    // 0x180f77613: movabs rdi, 0x4cfc55619bfa79a9
    rdi = 0x4cfc55619bfa79a9;

    // 0x180f7761d: add rdx, rdi
    rdx = t365;

    // 0x180f77620: mov rax, qword ptr [rbp - 0x50]
    rax = v22488;

    // 0x180f77624: or rax, r13
    rax = t366;

    // 0x180f77627: mov rcx, rax
    rcx = v23127;

    // 0x180f7762a: imul rcx, rdx
    rcx = t367;

    // 0x180f7762e: sub rsi, rcx
    rsi = t368;

    // 0x180f77631: sub rsi, r8
    rsi = t369;

    // 0x180f77634: add rsi, rdi
    rsi = t370;

    // 0x180f77637: sub rdx, rcx
    rdx = t371;

    // 0x180f7763a: add rcx, qword ptr [rbp - 0x128]
    rcx = t372;

    // 0x180f77645: mov r13, r15
    r13 = v22960;

    // 0x180f77648: sub rdx, rsi
    rdx = v23164;

    // 0x180f7764b: add rcx, rsi
    rcx = v23172;

    // 0x180f7764e: mov rsi, r14
    rsi = v23070;

    // 0x180f77651: or rsi, rbx
    rsi = v23048;

    // 0x180f77654: imul rdx, rsi
    rdx = v23186;

    // 0x180f77658: mov r15, rsi
    r15 = v23204;

    // 0x180f77662: add rcx, rdx
    rcx = t373;

    // 0x180f77665: mov r11, qword ptr [rbp - 0x130]
    r11 = v16434;

    // 0x180f7766c: mov r8, qword ptr [rbp - 0x38]
    r8 = v22237;

    // 0x180f77670: lea esi, [r11 + r8]
    rsi = t374;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t375;
    *(uint8_t*)0x7fff001fee4e = t376;
    *(uint8_t*)0x7fff001fee4d = t377;
    *(uint8_t*)0x7fff001fee4c = t378;
    *(uint8_t*)0x7fff001fee4b = t379;
    *(uint8_t*)0x7fff001fee4a = t380;
    *(uint8_t*)0x7fff001fee49 = t381;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t382;
    *(uint8_t*)0x7fff001fee7e = t383;
    *(uint8_t*)0x7fff001fee7d = t384;
    *(uint8_t*)0x7fff001fee7c = t385;
    *(uint8_t*)0x7fff001fee7b = t386;
    *(uint8_t*)0x7fff001fee7a = t387;
    *(uint8_t*)0x7fff001fee79 = t388;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t389;
    *(uint8_t*)0x7fff001fee26 = t390;
    *(uint8_t*)0x7fff001fee25 = t391;
    *(uint8_t*)0x7fff001fee24 = t392;
    *(uint8_t*)0x7fff001fee23 = t393;
    *(uint8_t*)0x7fff001fee22 = t394;
    *(uint8_t*)0x7fff001fee21 = t395;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t396;
    *(uint8_t*)0x7fff001feebe = t397;
    *(uint8_t*)0x7fff001feebd = t398;
    *(uint8_t*)0x7fff001feebc = t399;
    *(uint8_t*)0x7fff001feebb = t400;
    *(uint8_t*)0x7fff001feeba = t401;
    *(uint8_t*)0x7fff001feeb9 = t402;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t403;
    *(uint8_t*)0x7fff001feec6 = t404;
    *(uint8_t*)0x7fff001feec5 = t405;
    *(uint8_t*)0x7fff001feec4 = t406;
    *(uint8_t*)0x7fff001feec3 = t407;
    *(uint8_t*)0x7fff001feec2 = t408;
    *(uint8_t*)0x7fff001feec1 = t409;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t410;
    *(uint8_t*)0x7fff001feee6 = t411;
    *(uint8_t*)0x7fff001feee5 = t412;
    *(uint8_t*)0x7fff001feee4 = t413;
    *(uint8_t*)0x7fff001feee3 = t414;
    *(uint8_t*)0x7fff001feee2 = t415;
    *(uint8_t*)0x7fff001feee1 = t416;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t417;
    *(uint8_t*)0x7fff001feefe = t418;
    *(uint8_t*)0x7fff001feefd = t419;
    *(uint8_t*)0x7fff001feefc = t420;
    *(uint8_t*)0x7fff001feefb = t421;
    *(uint8_t*)0x7fff001feefa = t422;
    *(uint8_t*)0x7fff001feef9 = t423;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t424;
    *(uint8_t*)0x7fff001fef0e = t425;
    *(uint8_t*)0x7fff001fef0d = t426;
    *(uint8_t*)0x7fff001fef0c = t427;
    *(uint8_t*)0x7fff001fef0b = t428;
    *(uint8_t*)0x7fff001fef0a = t429;
    *(uint8_t*)0x7fff001fef09 = t430;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t431;
    *(uint8_t*)0x7fff001fef36 = t432;
    *(uint8_t*)0x7fff001fef35 = t433;
    *(uint8_t*)0x7fff001fef34 = t434;
    *(uint8_t*)0x7fff001fef33 = t435;
    *(uint8_t*)0x7fff001fef32 = t436;
    *(uint8_t*)0x7fff001fef31 = t437;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t445;
    *(uint8_t*)0x7fff001fef7e = t446;
    *(uint8_t*)0x7fff001fef7d = t447;
    *(uint8_t*)0x7fff001fef7c = t448;
    *(uint8_t*)0x7fff001fef7b = t449;
    *(uint8_t*)0x7fff001fef7a = t450;
    *(uint8_t*)0x7fff001fef79 = t451;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t452;
    *(uint8_t*)0x7fff001fefbe = t453;
    *(uint8_t*)0x7fff001fefbd = t454;
    *(uint8_t*)0x7fff001fefbc = t455;
    *(uint8_t*)0x7fff001fefbb = t456;
    *(uint8_t*)0x7fff001fefba = t457;
    *(uint8_t*)0x7fff001fefb9 = t458;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ddb08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180cee22b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180cee23c: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f75f68: push rbp
    *(uint8_t*)0x7fff001fee37 = t452;
    *(uint8_t*)0x7fff001fee36 = t453;
    *(uint8_t*)0x7fff001fee35 = t454;
    *(uint8_t*)0x7fff001fee34 = t455;
    *(uint8_t*)0x7fff001fee33 = t456;
    *(uint8_t*)0x7fff001fee32 = t457;
    *(uint8_t*)0x7fff001fee31 = t458;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f75f73: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v2673;

    // 0x180f75f7e: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v2803;

    // 0x180f75f8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t459;
    *(uint8_t*)0x7fff001fed26 = t460;
    *(uint8_t*)0x7fff001fed25 = t461;
    *(uint8_t*)0x7fff001fed24 = t462;
    *(uint8_t*)0x7fff001fed23 = t463;
    *(uint8_t*)0x7fff001fed22 = t464;
    *(uint8_t*)0x7fff001fed21 = t465;
    *(uint64_t*)0x7fff001fed20 = v2816;

    // 0x180f75f9b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t466;
    *(uint8_t*)0x7fff001fed56 = t467;
    *(uint8_t*)0x7fff001fed55 = t468;
    *(uint8_t*)0x7fff001fed54 = t469;
    *(uint8_t*)0x7fff001fed53 = t470;
    *(uint8_t*)0x7fff001fed52 = t471;
    *(uint8_t*)0x7fff001fed51 = t472;
    *(uint64_t*)0x7fff001fed50 = v2831;

    // 0x180f75faa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t473;
    *(uint8_t*)0x7fff001fed4e = t474;
    *(uint8_t*)0x7fff001fed4d = t475;
    *(uint8_t*)0x7fff001fed4c = t476;
    *(uint8_t*)0x7fff001fed4b = t477;
    *(uint8_t*)0x7fff001fed4a = t478;
    *(uint8_t*)0x7fff001fed49 = t479;
    *(uint64_t*)0x7fff001fed48 = v2844;

    // 0x180f75fce: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t480;
    *(uint8_t*)0x7fff001fecf6 = t481;
    *(uint8_t*)0x7fff001fecf5 = t482;
    *(uint8_t*)0x7fff001fecf4 = t483;
    *(uint8_t*)0x7fff001fecf3 = t484;
    *(uint8_t*)0x7fff001fecf2 = t485;
    *(uint8_t*)0x7fff001fecf1 = t486;
    *(uint64_t*)0x7fff001fecf0 = v2857;

    // 0x180f75fdf: cmp r9, rax
    *(bytes<0>*)<sym> = 0x83f355915b5738f5;

    // 0x180f75ff0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x83f355915b5738f6;

    // 0x180f7601a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t487;
    *(uint8_t*)0x7fff001fed46 = t488;
    *(uint8_t*)0x7fff001fed45 = t489;
    *(uint8_t*)0x7fff001fed44 = t490;
    *(uint8_t*)0x7fff001fed43 = t491;
    *(uint8_t*)0x7fff001fed42 = t492;
    *(uint8_t*)0x7fff001fed41 = t493;
    *(uint64_t*)0x7fff001fed40 = v2922;

    // 0x180f76029: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v2935;

    // 0x180f76038: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t494;
    *(uint8_t*)0x7fff001fed1e = t495;
    *(uint8_t*)0x7fff001fed1d = t496;
    *(uint8_t*)0x7fff001fed1c = t497;
    *(uint8_t*)0x7fff001fed1b = t498;
    *(uint8_t*)0x7fff001fed1a = t499;
    *(uint8_t*)0x7fff001fed19 = t500;
    *(uint64_t*)0x7fff001fed18 = v2948;

    // 0x180f76047: mov qword ptr [rbp - 0x100], r10
    *(uint64_t*)0x7fff001fed30 = v2961;

    // 0x180f7605a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2976;

    // 0x180f76076: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f760ae: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001feda8 = v3060;

    // 0x180f760cf: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t501;
    *(uint8_t*)0x7fff001fed06 = t502;
    *(uint8_t*)0x7fff001fed05 = t503;
    *(uint8_t*)0x7fff001fed04 = t504;
    *(uint8_t*)0x7fff001fed03 = t505;
    *(uint8_t*)0x7fff001fed02 = t506;
    *(uint8_t*)0x7fff001fed01 = t507;
    *(uint64_t*)0x7fff001fed00 = v2908;

    // 0x180f760dd: mov qword ptr [rcx + r11], rsi
    *(uint64_t*)0x7fff001feda8 = v3104;

    // 0x180f7610e: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v3050;

    // 0x180f76125: mov qword ptr [rbp - 0x120], rdi
    *(uint64_t*)0x7fff001fed10 = v3220;

    // 0x180f76139: mov qword ptr [rbp - 0x128], rdx
    *(uint64_t*)0x7fff001fed08 = v3240;

    // 0x180f7614a: mov qword ptr [rdi + rcx], rdx
    *(uint64_t*)0x7fff001feda8 = v3240;

    // 0x180f76199: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001feda8 = v3330;

    // 0x180f761aa: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2859;

    // 0x180f761b5: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v2920;

    // 0x180f76219: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t508;
    *(uint8_t*)0x7fff001fedc6 = t509;
    *(uint8_t*)0x7fff001fedc5 = t510;
    *(uint8_t*)0x7fff001fedc4 = t511;
    *(uint8_t*)0x7fff001fedc3 = t512;
    *(uint8_t*)0x7fff001fedc2 = t513;
    *(uint8_t*)0x7fff001fedc1 = t514;
    *(uint64_t*)0x7fff001fedc0 = v2974;

    // 0x180f76228: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3517;

    // 0x180f7629f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc279a366ffe2d6b;

    // 0x180f762da: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3453;

    // 0x180f762eb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaa187c76b068b41f;

    // 0x180f76302: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3661;

    // 0x180f76332: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69727d8d502f5c03;

    // 0x180f76344: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3416;

    // 0x180f7636c: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v3394;

    // 0x180f76387: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3534;

    // 0x180f76396: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3948;

    // 0x180f76409: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d558910ad27f0b8;

    // 0x180f7644a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d179e8f51bd2e35;

    // 0x180f76487: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe07cc312bddce016;

    // 0x180f764aa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4277;

    // 0x180f7654c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4f99f3bd5a3f8cc9;

    // 0x180f7658c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4dfdcb588e16baf3;

    // 0x180f7659f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v4339;

    // 0x180f765cf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2272e8677d27c8a;

    // 0x180f7663e: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v4723;

    // 0x180f766ae: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeaf19d1783251e97;

    // 0x180f766ed: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e2accf56392fd3e;

    // 0x180f7672e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ccbe33bbe194d4f;

    // 0x180f76802: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe5215355d5f14f2a;

    // 0x180f76816: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v5128;

    // 0x180f76846: cmp r8, rax
    *(bytes<0>*)<sym> = 0x991648f81de2f64a;

    // 0x180f76886: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7e891d71f3f01383;

    // 0x180f76924: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t515;
    *(uint8_t*)0x7fff001fed76 = t516;
    *(uint8_t*)0x7fff001fed75 = t517;
    *(uint8_t*)0x7fff001fed74 = t518;
    *(uint8_t*)0x7fff001fed73 = t519;
    *(uint8_t*)0x7fff001fed72 = t520;
    *(uint8_t*)0x7fff001fed71 = t521;
    *(uint64_t*)0x7fff001fed70 = v5587;

    // 0x180f76938: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v5608;

    // 0x180f7694f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v5638;

    // 0x180f769ee: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v5757;

    // 0x180f76a06: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v5855;

    // 0x180f76a50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x88cc68fc4003fbd5;

    // 0x180f76a8f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v6024;

    // 0x180f76adf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x14f25cd17e61ae05;

    // 0x180f76b2c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6217;

    // 0x180f76b6c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7cdb6e6996263568;

    // 0x180f76be5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2426cc8eccaad50;

    // 0x180f76c02: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v5986;

    // 0x180f76c2b: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v6053;

    // 0x180f76c42: cmp r15, rax
    *(bytes<0>*)<sym> = 0x89c5c54cefe10a8d;

    // 0x180f76c89: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8cc2d4e308ba988b;

    // 0x180f76cc3: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v6364;

    // 0x180f76cd7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2164ffb728675b33;

    // 0x180f76cef: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v6172;

    // 0x180f76d28: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x13a19a9598e20f74;

    // 0x180f76d6d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x564ed3af646a98ca;

    // 0x180f76db0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x88d86fd23ca9f140;

    // 0x180f76edc: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v7333;

    // 0x180f76ee6: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v7348;

    // 0x180f76f3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xc7f93b450c65057;

    // 0x180f76f73: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v7513;

    // 0x180f76fbb: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7603;

    // 0x180f76fdf: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x5dc9fa62c1de6c69;

    // 0x180f77022: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x2fcf9f2395e20225;

    // 0x180f77062: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x692d1e7e2a336a60;

    // 0x180f7709b: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7864;

    // 0x180f770a9: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v7893;

    // 0x180f770fa: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v7990;

    // 0x180f7714f: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v8091;

    // 0x180f771d3: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v8256;

    // 0x180f771e4: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8275;

    // 0x180f7720e: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v8342;

    // 0x180f77289: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8488;

    // 0x180f772a0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa70a6714bba0eb4c;

    // 0x180f772e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe516625e984a296c;

    // 0x180f77325: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7010fff244355663;

    // 0x180f7733a: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v8687;

    // 0x180f7735f: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8708;

    // 0x180f773a2: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v8792;

    // 0x180f773e5: mov qword ptr [rbp - 0x60], r11
    *(uint64_t*)0x7fff001fedd0 = v8739;

    // 0x180f773f3: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v8913;

    // 0x180f77401: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v8704;

    // 0x180f77416: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v8959;

    // 0x180f77441: mov qword ptr [r8], rsi
    *(uint64_t*)0x7fff001fee40 = v8921;

    // 0x180f77473: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t522;
    *(uint8_t*)0x7fff001fee7e = t523;
    *(uint8_t*)0x7fff001fee7d = t524;
    *(uint8_t*)0x7fff001fee7c = t525;
    *(uint8_t*)0x7fff001fee7b = t526;
    *(uint8_t*)0x7fff001fee7a = t527;
    *(uint8_t*)0x7fff001fee79 = t528;
    *(uint64_t*)0x7fff001fee78 = v9077;

    // 0x180f774d2: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v9183;

    // 0x180f775f0: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t529;
    *(uint8_t*)0x7fff001feebe = t530;
    *(uint8_t*)0x7fff001feebd = t531;
    *(uint8_t*)0x7fff001feebc = t532;
    *(uint8_t*)0x7fff001feebb = t533;
    *(uint8_t*)0x7fff001feeba = t534;
    *(uint8_t*)0x7fff001feeb9 = t535;
    *(uint64_t*)0x7fff001feeb8 = v9547;

    // 0x180f7765b: mov qword ptr [rbp - 0xe8], rsi
    *(uint64_t*)0x7fff001fed48 = v9675;

    // 0x180f77670: lea esi, [r11 + r8]
    *(bytes<0>*)<sym> = t536;

    // 0x180f77674: and esi, 0x7fffffff
    *(bytes<0>*)<sym> = t537;

    // 0x180f77683: cmp r8d, esi
    *(bytes<0>*)<sym> = t538;

    // 0x180f7768a: mov qword ptr [r10 + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t539;
    *(uint8_t*)0x7fff001feec6 = t540;
    *(uint8_t*)0x7fff001feec5 = t541;
    *(uint8_t*)0x7fff001feec4 = t542;
    *(uint8_t*)0x7fff001feec3 = t543;
    *(uint8_t*)0x7fff001feec2 = t544;
    *(uint8_t*)0x7fff001feec1 = t545;
    *(uint64_t*)0x7fff001feec0 = v9699;

    // 0x180f77691: add edx, edi
    *(bytes<0>*)<sym> = t546;

    // 0x180f776a4: test edx, 0x7fffffff
    *(bytes<0>*)<sym> = t547;

    // 0x180f776c0: movzx ecx, dil
    *(bytes<0>*)<sym> = t548;
    *(bytes<0>*)<sym> = t549;

    // 0x180f7774e: mov qword ptr [rdi + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t550;
    *(uint8_t*)0x7fff001feee6 = t551;
    *(uint8_t*)0x7fff001feee5 = t552;
    *(uint8_t*)0x7fff001feee4 = t553;
    *(uint8_t*)0x7fff001feee3 = t554;
    *(uint8_t*)0x7fff001feee2 = t555;
    *(uint8_t*)0x7fff001feee1 = t556;
    *(uint64_t*)0x7fff001feee0 = v10018;

    // 0x180f77795: mov qword ptr [rdi + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t557;
    *(uint8_t*)0x7fff001fef0e = t558;
    *(uint8_t*)0x7fff001fef0d = t559;
    *(uint8_t*)0x7fff001fef0c = t560;
    *(uint8_t*)0x7fff001fef0b = t561;
    *(uint8_t*)0x7fff001fef0a = t562;
    *(uint8_t*)0x7fff001fef09 = t563;
    *(uint64_t*)0x7fff001fef08 = v10117;

    // 0x180f777c1: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v10146;

    // 0x180f77811: mov qword ptr [rbp - 0x48], r9
    *(uint64_t*)0x7fff001fede8 = v10212;

    // 0x180f7784c: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v10274;

    // 0x180f77853: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v10265;

    // 0x180f778b5: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v10374;

    // 0x180f778bd: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v10405;

    // 0x180f778f1: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v10472;

    // 0x180f7793a: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v10573;

    // 0x180f77968: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v10626;

    // 0x180f7798c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v10679;

    // 0x180f779a4: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v10712;

    // 0x180f77a1c: mov qword ptr [r8 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t564;
    *(uint8_t*)0x7fff001fef36 = t565;
    *(uint8_t*)0x7fff001fef35 = t566;
    *(uint8_t*)0x7fff001fef34 = t567;
    *(uint8_t*)0x7fff001fef33 = t568;
    *(uint8_t*)0x7fff001fef32 = t569;
    *(uint8_t*)0x7fff001fef31 = t570;
    *(uint64_t*)0x7fff001fef30 = v10861;

    // 0x180f77a55: mov qword ptr [r8 + 0xf8], rdi
    *(uint64_t*)0x7fff001fef38 = v10946;

    // 0x180f77abd: mov qword ptr [r8 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11083;

    // 0x180f77b13: mov qword ptr [rdx + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v11198;

    // 0x1801bed6e: push rbp
    *(uint8_t*)0x7fff001fee37 = t571;
    *(uint8_t*)0x7fff001fee36 = t572;
    *(uint8_t*)0x7fff001fee35 = t573;
    *(uint8_t*)0x7fff001fee34 = t574;
    *(uint8_t*)0x7fff001fee33 = t575;
    *(uint8_t*)0x7fff001fee32 = t576;
    *(uint8_t*)0x7fff001fee31 = t577;
    *(uint64_t*)0x7fff001fee30 = v11307;

    // 0x1801bed7d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v11334;

    // 0x1801bed86: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t578;
    *(uint8_t*)0x7fff001fed2e = t579;
    *(uint8_t*)0x7fff001fed2d = t580;
    *(uint8_t*)0x7fff001fed2c = t581;
    *(uint8_t*)0x7fff001fed2b = t582;
    *(uint8_t*)0x7fff001fed2a = t583;
    *(uint8_t*)0x7fff001fed29 = t584;
    *(uint64_t*)0x7fff001fed28 = v11347;

    // 0x1801bed92: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t585;
    *(uint8_t*)0x7fff001fee06 = t586;
    *(uint8_t*)0x7fff001fee05 = t587;
    *(uint8_t*)0x7fff001fee04 = t588;
    *(uint8_t*)0x7fff001fee03 = t589;
    *(uint8_t*)0x7fff001fee02 = t590;
    *(uint8_t*)0x7fff001fee01 = t591;
    *(uint64_t*)0x7fff001fee00 = v11360;

    // 0x1801bedb6: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = t592;
    *(uint8_t*)0x7fff001fed3e = t593;
    *(uint8_t*)0x7fff001fed3d = t594;
    *(uint8_t*)0x7fff001fed3c = t595;
    *(uint8_t*)0x7fff001fed3b = t596;
    *(uint8_t*)0x7fff001fed3a = t597;
    *(uint8_t*)0x7fff001fed39 = t598;
    *(uint64_t*)0x7fff001fed38 = v11373;

    // 0x1801bedc7: cmp r13, rax
    *(bytes<0>*)<sym> = 0x37c8e4302a32faf5;

    // 0x1801beddb: cmp r13, rax
    *(bytes<0>*)<sym> = 0x37c8e4302a32faf6;

    // 0x1801bedef: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9e22ce7f602f089e;

    // 0x1801bee02: cmp r13, rsi
    *(bytes<0>*)<sym> = 0x9e22ce7f602f089d;

    // 0x1801bee09: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v11471;

    // 0x1801bee13: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v11433;

    // 0x1801bee1b: mov qword ptr [rbp - 0x100], r12
    *(uint64_t*)0x7fff001fed30 = v11297;

    // 0x1801bee2c: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t599;
    *(uint8_t*)0x7fff001fed66 = t600;
    *(uint8_t*)0x7fff001fed65 = t601;
    *(uint8_t*)0x7fff001fed64 = t602;
    *(uint8_t*)0x7fff001fed63 = t603;
    *(uint8_t*)0x7fff001fed62 = t604;
    *(uint8_t*)0x7fff001fed61 = t605;
    *(uint64_t*)0x7fff001fed60 = v11519;

    // 0x1801bee3b: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t606;
    *(uint8_t*)0x7fff001fed5e = t607;
    *(uint8_t*)0x7fff001fed5d = t608;
    *(uint8_t*)0x7fff001fed5c = t609;
    *(uint8_t*)0x7fff001fed5b = t610;
    *(uint8_t*)0x7fff001fed5a = t611;
    *(uint8_t*)0x7fff001fed59 = t612;
    *(uint64_t*)0x7fff001fed58 = v11532;

    // 0x1801bee59: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v11549;

    // 0x1801bee64: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t613;
    *(uint8_t*)0x7fff001fed46 = t614;
    *(uint8_t*)0x7fff001fed45 = t615;
    *(uint8_t*)0x7fff001fed44 = t616;
    *(uint8_t*)0x7fff001fed43 = t617;
    *(uint8_t*)0x7fff001fed42 = t618;
    *(uint8_t*)0x7fff001fed41 = t619;
    *(uint64_t*)0x7fff001fed40 = v11562;

    // 0x1801bee72: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v11575;

    // 0x1801bee7d: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t620;
    *(uint8_t*)0x7fff001fed6e = t621;
    *(uint8_t*)0x7fff001fed6d = t622;
    *(uint8_t*)0x7fff001fed6c = t623;
    *(uint8_t*)0x7fff001fed6b = t624;
    *(uint8_t*)0x7fff001fed6a = t625;
    *(uint8_t*)0x7fff001fed69 = t626;
    *(uint64_t*)0x7fff001fed68 = v11588;

    // 0x1801bee8b: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v11601;

    // 0x1801bee96: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = t627;
    *(uint8_t*)0x7fff001fee26 = t628;
    *(uint8_t*)0x7fff001fee25 = t629;
    *(uint8_t*)0x7fff001fee24 = t630;
    *(uint8_t*)0x7fff001fee23 = t631;
    *(uint8_t*)0x7fff001fee22 = t632;
    *(uint8_t*)0x7fff001fee21 = t633;
    *(uint64_t*)0x7fff001fee20 = v11614;

    // 0x1801beeb9: cmp r11, r10
    *(bytes<0>*)<sym> = t634;

    // 0x1801beebc: adc r8d, 0
    *(bytes<0>*)<sym> = t635;

    // 0x1801beef1: mov qword ptr [r9 + r8], r10
    *(uint64_t*)0x7fff001fed18 = v11708;

    // 0x1801bef12: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = t636;
    *(uint8_t*)0x7fff001fee0e = t637;
    *(uint8_t*)0x7fff001fee0d = t638;
    *(uint8_t*)0x7fff001fee0c = t639;
    *(uint8_t*)0x7fff001fee0b = t640;
    *(uint8_t*)0x7fff001fee0a = t641;
    *(uint8_t*)0x7fff001fee09 = t642;
    *(uint64_t*)0x7fff001fee08 = v11545;

    // 0x1801bef1d: mov qword ptr [r8 + rbx], r9
    *(uint64_t*)0x7fff001fed18 = v11752;

    // 0x1801bef6b: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v11866;

    // 0x1801bef7c: mov qword ptr [r10 + r8], r11
    *(uint64_t*)0x7fff001fed18 = v11866;

    // 0x1801befde: cmp r13, r11
    *(bytes<0>*)<sym> = 0x15f7e4243256de74;

    // 0x1801beff4: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v11698;

    // 0x1801bf01b: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11994;

    // 0x1801bf057: mov qword ptr [rbp - 0xe0], r11
    *(uint64_t*)0x7fff001fed50 = v12133;

    // 0x1801bf092: mov qword ptr [r11 + r8], r10
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x7f;
    *(uint8_t*)0x7fff001ff024 = 0xff;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x1f;
    *(uint8_t*)0x7fff001ff021 = 0xf1;
    *(uint64_t*)0x7fff001ff020 = v12200;

    // 0x1801bf1a6: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = t643;
    *(uint8_t*)0x7fff001fed96 = t644;
    *(uint8_t*)0x7fff001fed95 = t645;
    *(uint8_t*)0x7fff001fed94 = t646;
    *(uint8_t*)0x7fff001fed93 = t647;
    *(uint8_t*)0x7fff001fed92 = t648;
    *(uint8_t*)0x7fff001fed91 = t649;
    *(uint64_t*)0x7fff001fed90 = v11547;

    // 0x1801bf221: cmp r13, rax
    *(bytes<0>*)<sym> = t650;

    // 0x1801bf232: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v12690;

    // 0x1801bf23d: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v12703;

    // 0x1801bf27d: and r8d, r14d
    *(bytes<0>*)<sym> = t651;

    // 0x1801bf283: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t652;
    *(uint8_t*)0x7fff001fed7e = t653;
    *(uint8_t*)0x7fff001fed7d = t654;
    *(uint8_t*)0x7fff001fed7c = t655;
    *(uint8_t*)0x7fff001fed7b = t656;
    *(uint8_t*)0x7fff001fed7a = t657;
    *(uint8_t*)0x7fff001fed79 = t658;
    *(uint64_t*)0x7fff001fed78 = v12765;

    // 0x1801bf326: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v12955;

    // 0x1801bf370: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x9d3081f9db256d60;

    // 0x1801bf383: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13062;

    // 0x1801bf43f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v13291;

    // 0x1801bf485: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v13373;

    // 0x1801bf4a5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v13412;

    // 0x1801bf4f4: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v13507;

    // 0x1801bf50b: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v13531;

    // 0x1801bf64e: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v12936;

    // 0x1801bf67f: mov qword ptr [rbp - 0x78], rbx
    *(uint64_t*)0x7fff001fedb8 = v13963;

    // 0x1801bf68e: and ecx, esi
    *(bytes<0>*)<sym> = t659;

    // 0x1801bf6c2: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t660;
    *(uint8_t*)0x7fff001fedc6 = t661;
    *(uint8_t*)0x7fff001fedc5 = t662;
    *(uint8_t*)0x7fff001fedc4 = t663;
    *(uint8_t*)0x7fff001fedc3 = t664;
    *(uint8_t*)0x7fff001fedc2 = t665;
    *(uint8_t*)0x7fff001fedc1 = t666;
    *(uint64_t*)0x7fff001fedc0 = v14054;

    // 0x1801bf6fd: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t667;
    *(uint8_t*)0x7fff001fedb6 = t668;
    *(uint8_t*)0x7fff001fedb5 = t669;
    *(uint8_t*)0x7fff001fedb4 = t670;
    *(uint8_t*)0x7fff001fedb3 = t671;
    *(uint8_t*)0x7fff001fedb2 = t672;
    *(uint8_t*)0x7fff001fedb1 = t673;
    *(uint64_t*)0x7fff001fedb0 = v14001;

    // 0x1801bf704: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t674;
    *(uint8_t*)0x7fff001fee1e = t675;
    *(uint8_t*)0x7fff001fee1d = t676;
    *(uint8_t*)0x7fff001fee1c = t677;
    *(uint8_t*)0x7fff001fee1b = t678;
    *(uint8_t*)0x7fff001fee1a = t679;
    *(uint8_t*)0x7fff001fee19 = t680;
    *(uint64_t*)0x7fff001fee18 = v14159;

    // 0x1801bf7b9: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v14366;

    // 0x1801bf893: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t681;
    *(uint8_t*)0x7fff001fee0e = t682;
    *(uint8_t*)0x7fff001fee0d = t683;
    *(uint8_t*)0x7fff001fee0c = t684;
    *(uint8_t*)0x7fff001fee0b = t685;
    *(uint8_t*)0x7fff001fee0a = t686;
    *(uint8_t*)0x7fff001fee09 = t687;
    *(uint64_t*)0x7fff001fee08 = v14665;

    // 0x1801bf952: mov qword ptr [r15], r13
    *(uint8_t*)0x7fff001fee47 = t688;
    *(uint8_t*)0x7fff001fee46 = t689;
    *(uint8_t*)0x7fff001fee45 = t690;
    *(uint8_t*)0x7fff001fee44 = t691;
    *(uint8_t*)0x7fff001fee43 = t692;
    *(uint8_t*)0x7fff001fee42 = t693;
    *(uint8_t*)0x7fff001fee41 = t694;
    *(uint64_t*)0x7fff001fee40 = v14889;

    // 0x1801bf955: mov qword ptr [r15 + 0x38], r12
    *(uint8_t*)0x7fff001fee7f = t695;
    *(uint8_t*)0x7fff001fee7e = t696;
    *(uint8_t*)0x7fff001fee7d = t697;
    *(uint8_t*)0x7fff001fee7c = t698;
    *(uint8_t*)0x7fff001fee7b = t699;
    *(uint8_t*)0x7fff001fee7a = t700;
    *(uint8_t*)0x7fff001fee79 = t701;
    *(uint64_t*)0x7fff001fee78 = v14317;

    // 0x1801bf959: mov qword ptr [r15 + 0x78], r8
    *(uint8_t*)0x7fff001feebf = t702;
    *(uint8_t*)0x7fff001feebe = t703;
    *(uint8_t*)0x7fff001feebd = t704;
    *(uint8_t*)0x7fff001feebc = t705;
    *(uint8_t*)0x7fff001feebb = t706;
    *(uint8_t*)0x7fff001feeba = t707;
    *(uint8_t*)0x7fff001feeb9 = t708;
    *(uint64_t*)0x7fff001feeb8 = v14470;

    // 0x1801bf95d: mov qword ptr [r15 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t709;
    *(uint8_t*)0x7fff001feec6 = t710;
    *(uint8_t*)0x7fff001feec5 = t711;
    *(uint8_t*)0x7fff001feec4 = t712;
    *(uint8_t*)0x7fff001feec3 = t713;
    *(uint8_t*)0x7fff001feec2 = t714;
    *(uint8_t*)0x7fff001feec1 = t715;
    *(uint64_t*)0x7fff001feec0 = v14613;

    // 0x1801bf968: mov qword ptr [r15 + 0xa0], r8
    *(uint8_t*)0x7fff001feee7 = t716;
    *(uint8_t*)0x7fff001feee6 = t717;
    *(uint8_t*)0x7fff001feee5 = t718;
    *(uint8_t*)0x7fff001feee4 = t719;
    *(uint8_t*)0x7fff001feee3 = t720;
    *(uint8_t*)0x7fff001feee2 = t721;
    *(uint8_t*)0x7fff001feee1 = t722;
    *(uint64_t*)0x7fff001feee0 = v14935;

    // 0x1801bf96f: mov qword ptr [r15 + 0xc8], rax
    *(uint8_t*)0x7fff001fef0f = t723;
    *(uint8_t*)0x7fff001fef0e = t724;
    *(uint8_t*)0x7fff001fef0d = t725;
    *(uint8_t*)0x7fff001fef0c = t726;
    *(uint8_t*)0x7fff001fef0b = t727;
    *(uint8_t*)0x7fff001fef0a = t728;
    *(uint8_t*)0x7fff001fef09 = t729;
    *(uint64_t*)0x7fff001fef08 = v14823;

    // 0x1801bf98c: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t730;
    *(uint8_t*)0x7fff001fef36 = t731;
    *(uint8_t*)0x7fff001fef35 = t732;
    *(uint8_t*)0x7fff001fef34 = t733;
    *(uint8_t*)0x7fff001fef33 = t734;
    *(uint8_t*)0x7fff001fef32 = t735;
    *(uint8_t*)0x7fff001fef31 = t736;
    *(uint64_t*)0x7fff001fef30 = v14988;

    // 0x1801bf9a8: mov qword ptr [r15 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t737;
    *(uint8_t*)0x7fff001fef3e = t738;
    *(uint8_t*)0x7fff001fef3d = t739;
    *(uint8_t*)0x7fff001fef3c = t740;
    *(uint8_t*)0x7fff001fef3b = t741;
    *(uint8_t*)0x7fff001fef3a = t742;
    *(uint8_t*)0x7fff001fef39 = t743;
    *(uint64_t*)0x7fff001fef38 = v15017;

    // 0x1801bfa19: mov qword ptr [r15 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t744;
    *(uint8_t*)0x7fff001fefb6 = t745;
    *(uint8_t*)0x7fff001fefb5 = t746;
    *(uint8_t*)0x7fff001fefb4 = t747;
    *(uint8_t*)0x7fff001fefb3 = t748;
    *(uint8_t*)0x7fff001fefb2 = t749;
    *(uint8_t*)0x7fff001fefb1 = t750;
    *(uint64_t*)0x7fff001fefb0 = v15144;

    // 0x1801bfa32: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t751;
    *(uint8_t*)0x7fff001fefde = t752;
    *(uint8_t*)0x7fff001fefdd = t753;
    *(uint8_t*)0x7fff001fefdc = t754;
    *(uint8_t*)0x7fff001fefdb = t755;
    *(uint8_t*)0x7fff001fefda = t756;
    *(uint8_t*)0x7fff001fefd9 = t757;
    *(uint64_t*)0x7fff001fefd8 = v15173;

    // 0x1803ddaec: call 0x18022dfc8
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xda;
    *(uint64_t*)0x7fff001feff8 = 0x1803ddaf1;

    // 0x18022dfc8: mov qword ptr [rsp + 8], rbx
    *(uint8_t*)0x7fff001ff007 = t758;
    *(uint8_t*)0x7fff001ff006 = t759;
    *(uint8_t*)0x7fff001ff005 = t760;
    *(uint8_t*)0x7fff001ff004 = t761;
    *(uint8_t*)0x7fff001ff003 = t762;
    *(uint8_t*)0x7fff001ff002 = t763;
    *(uint8_t*)0x7fff001ff001 = t764;
    *(uint64_t*)0x7fff001ff000 = v15466;

    // 0x18022dfcd: push rdi
    *(uint8_t*)0x7fff001feff7 = t765;
    *(uint8_t*)0x7fff001feff6 = t766;
    *(uint8_t*)0x7fff001feff5 = t767;
    *(uint8_t*)0x7fff001feff4 = t768;
    *(uint8_t*)0x7fff001feff3 = t769;
    *(uint8_t*)0x7fff001feff2 = t770;
    *(uint8_t*)0x7fff001feff1 = t771;
    *(uint64_t*)0x7fff001feff0 = v15432;

    // 0x18022dfd8: test rcx, rcx
    *(bytes<0>*)<sym> = v15446;

    // 0x18022dfe1: test rbx, rbx
    *(bytes<0>*)<sym> = v15541;

    // 0x18022dfea: test rdx, rdx
    *(bytes<0>*)<sym> = v15448;

    // 0x1803ddaf9: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xda;
    *(uint64_t*)0x7fff001fee38 = 0x1803ddafe;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t772;
    *(uint8_t*)0x7fff001fee4e = t773;
    *(uint8_t*)0x7fff001fee4d = t774;
    *(uint8_t*)0x7fff001fee4c = t775;
    *(uint8_t*)0x7fff001fee4b = t776;
    *(uint8_t*)0x7fff001fee4a = t777;
    *(uint8_t*)0x7fff001fee49 = t778;
    *(uint64_t*)0x7fff001fee48 = v15581;

    // 0x18039013b: push rax
    *(uint64_t*)0x7fff001fee30 = v15569;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v15635;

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
    *(uint8_t*)0x7fff001fee7f = t779;
    *(uint8_t*)0x7fff001fee7e = t780;
    *(uint8_t*)0x7fff001fee7d = t781;
    *(uint8_t*)0x7fff001fee7c = t782;
    *(uint8_t*)0x7fff001fee7b = t783;
    *(uint8_t*)0x7fff001fee7a = t784;
    *(uint8_t*)0x7fff001fee79 = t785;
    *(uint64_t*)0x7fff001fee78 = v15438;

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
    *(uint64_t*)0x7fff001fee28 = v15649;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t786;
    *(uint8_t*)0x7fff001fee26 = t787;
    *(uint8_t*)0x7fff001fee25 = t788;
    *(uint8_t*)0x7fff001fee24 = t789;
    *(uint8_t*)0x7fff001fee23 = t790;
    *(uint8_t*)0x7fff001fee22 = t791;
    *(uint8_t*)0x7fff001fee21 = t792;
    *(uint64_t*)0x7fff001fee20 = v15571;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v15760;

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
    *(uint8_t*)0x7fff001feebf = t793;
    *(uint8_t*)0x7fff001feebe = t794;
    *(uint8_t*)0x7fff001feebd = t795;
    *(uint8_t*)0x7fff001feebc = t796;
    *(uint8_t*)0x7fff001feebb = t797;
    *(uint8_t*)0x7fff001feeba = t798;
    *(uint8_t*)0x7fff001feeb9 = t799;
    *(uint64_t*)0x7fff001feeb8 = v15446;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t800;
    *(uint8_t*)0x7fff001feec6 = t801;
    *(uint8_t*)0x7fff001feec5 = t802;
    *(uint8_t*)0x7fff001feec4 = t803;
    *(uint8_t*)0x7fff001feec3 = t804;
    *(uint8_t*)0x7fff001feec2 = t805;
    *(uint8_t*)0x7fff001feec1 = t806;
    *(uint64_t*)0x7fff001feec0 = v15448;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v15450;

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
    *(uint8_t*)0x7fff001feee7 = t807;
    *(uint8_t*)0x7fff001feee6 = t808;
    *(uint8_t*)0x7fff001feee5 = t809;
    *(uint8_t*)0x7fff001feee4 = t810;
    *(uint8_t*)0x7fff001feee3 = t811;
    *(uint8_t*)0x7fff001feee2 = t812;
    *(uint8_t*)0x7fff001feee1 = t813;
    *(uint64_t*)0x7fff001feee0 = v15454;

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
    *(uint8_t*)0x7fff001feeff = t814;
    *(uint8_t*)0x7fff001feefe = t815;
    *(uint8_t*)0x7fff001feefd = t816;
    *(uint8_t*)0x7fff001feefc = t817;
    *(uint8_t*)0x7fff001feefb = t818;
    *(uint8_t*)0x7fff001feefa = t819;
    *(uint8_t*)0x7fff001feef9 = t820;
    *(uint64_t*)0x7fff001feef8 = v15458;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v15776;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v15924;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t821;
    *(uint8_t*)0x7fff001fef0e = t822;
    *(uint8_t*)0x7fff001fef0d = t823;
    *(uint8_t*)0x7fff001fef0c = t824;
    *(uint8_t*)0x7fff001fef0b = t825;
    *(uint8_t*)0x7fff001fef0a = t826;
    *(uint8_t*)0x7fff001fef09 = t827;
    *(uint64_t*)0x7fff001fef08 = v15460;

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
    *(uint8_t*)0x7fff001fef37 = t828;
    *(uint8_t*)0x7fff001fef36 = t829;
    *(uint8_t*)0x7fff001fef35 = t830;
    *(uint8_t*)0x7fff001fef34 = t831;
    *(uint8_t*)0x7fff001fef33 = t832;
    *(uint8_t*)0x7fff001fef32 = t833;
    *(uint8_t*)0x7fff001fef31 = t834;
    *(uint64_t*)0x7fff001fef30 = v15773;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = t835;
    *(uint8_t*)0x7fff001fef3e = t836;
    *(uint8_t*)0x7fff001fef3d = t837;
    *(uint8_t*)0x7fff001fef3c = t838;
    *(uint8_t*)0x7fff001fef3b = t839;
    *(uint8_t*)0x7fff001fef3a = t840;
    *(uint8_t*)0x7fff001fef39 = t841;
    *(uint64_t*)0x7fff001fef38 = v15468;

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
    *(uint8_t*)0x7fff001fef67 = t842;
    *(uint8_t*)0x7fff001fef66 = t843;
    *(uint8_t*)0x7fff001fef65 = t844;
    *(uint8_t*)0x7fff001fef64 = t845;
    *(uint8_t*)0x7fff001fef63 = t846;
    *(uint8_t*)0x7fff001fef62 = t847;
    *(uint8_t*)0x7fff001fef61 = t848;
    *(uint64_t*)0x7fff001fef60 = v15474;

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
    *(uint8_t*)0x7fff001fef7f = t849;
    *(uint8_t*)0x7fff001fef7e = t850;
    *(uint8_t*)0x7fff001fef7d = t851;
    *(uint8_t*)0x7fff001fef7c = t852;
    *(uint8_t*)0x7fff001fef7b = t853;
    *(uint8_t*)0x7fff001fef7a = t854;
    *(uint8_t*)0x7fff001fef79 = t855;
    *(uint64_t*)0x7fff001fef78 = v15478;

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
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x80;
    *(uint8_t*)0x7fff001fefb2 = 0x10;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v15937;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t856;
    *(uint8_t*)0x7fff001fefbe = t857;
    *(uint8_t*)0x7fff001fefbd = t858;
    *(uint8_t*)0x7fff001fefbc = t859;
    *(uint8_t*)0x7fff001fefbb = t860;
    *(uint8_t*)0x7fff001fefba = t861;
    *(uint8_t*)0x7fff001fefb9 = t862;
    *(uint64_t*)0x7fff001fefb8 = v15488;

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
    *(uint64_t*)0x7fff001fefd0 = v15492;

    // 0x1803ddb08: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v16203;

    // 0x180cee22b: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v16236;

    // 0x180cee23c: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0xf7;
    *(uint8_t*)0x7fff001fefde = 0xf;
    *(uint8_t*)0x7fff001fefdd = 0x91;
    *(uint8_t*)0x7fff001fefdc = 0x31;
    *(uint8_t*)0x7fff001fefdb = 0x98;
    *(uint8_t*)0x7fff001fefda = 0x4f;
    *(uint8_t*)0x7fff001fefd9 = 0xf6;
    *(uint64_t*)0x7fff001fefd8 = v16257;

    // 0x180f75f68: push rbp
    *(uint8_t*)0x7fff001fee37 = t856;
    *(uint8_t*)0x7fff001fee36 = t857;
    *(uint8_t*)0x7fff001fee35 = t858;
    *(uint8_t*)0x7fff001fee34 = t859;
    *(uint8_t*)0x7fff001fee33 = t860;
    *(uint8_t*)0x7fff001fee32 = t861;
    *(uint8_t*)0x7fff001fee31 = t862;
    *(uint64_t*)0x7fff001fee30 = v15488;

    // 0x180f75f73: mov qword ptr [rbp - 0x98], r12
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xee;
    *(uint64_t*)0x7fff001fed98 = v16199;

    // 0x180f75f7e: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x66;
    *(uint8_t*)0x7fff001fed2e = 0xa5;
    *(uint8_t*)0x7fff001fed2d = 0x10;
    *(uint8_t*)0x7fff001fed2c = 0x36;
    *(uint8_t*)0x7fff001fed2b = 0x5f;
    *(uint8_t*)0x7fff001fed2a = 0x6f;
    *(uint8_t*)0x7fff001fed29 = 0xad;
    *(uint64_t*)0x7fff001fed28 = v16329;

    // 0x180f75f8a: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t863;
    *(uint8_t*)0x7fff001fed26 = t864;
    *(uint8_t*)0x7fff001fed25 = t865;
    *(uint8_t*)0x7fff001fed24 = t866;
    *(uint8_t*)0x7fff001fed23 = t867;
    *(uint8_t*)0x7fff001fed22 = t868;
    *(uint8_t*)0x7fff001fed21 = t869;
    *(uint64_t*)0x7fff001fed20 = v16342;

    // 0x180f75f9b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t870;
    *(uint8_t*)0x7fff001fed56 = t871;
    *(uint8_t*)0x7fff001fed55 = t872;
    *(uint8_t*)0x7fff001fed54 = t873;
    *(uint8_t*)0x7fff001fed53 = t874;
    *(uint8_t*)0x7fff001fed52 = t875;
    *(uint8_t*)0x7fff001fed51 = t876;
    *(uint64_t*)0x7fff001fed50 = v16357;

    // 0x180f75faa: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t877;
    *(uint8_t*)0x7fff001fed4e = t878;
    *(uint8_t*)0x7fff001fed4d = t879;
    *(uint8_t*)0x7fff001fed4c = t880;
    *(uint8_t*)0x7fff001fed4b = t881;
    *(uint8_t*)0x7fff001fed4a = t882;
    *(uint8_t*)0x7fff001fed49 = t883;
    *(uint64_t*)0x7fff001fed48 = v16370;

    // 0x180f75fce: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t884;
    *(uint8_t*)0x7fff001fecf6 = t885;
    *(uint8_t*)0x7fff001fecf5 = t886;
    *(uint8_t*)0x7fff001fecf4 = t887;
    *(uint8_t*)0x7fff001fecf3 = t888;
    *(uint8_t*)0x7fff001fecf2 = t889;
    *(uint8_t*)0x7fff001fecf1 = t890;
    *(uint64_t*)0x7fff001fecf0 = v16383;

    // 0x180f75fdf: cmp r9, rax
    *(bytes<0>*)<sym> = 0x83f355915b5738f5;

    // 0x180f75fe2: setb byte ptr [rbp - 9]
    *(uint8_t*)0x7fff001fee27 = 0x0;

    // 0x180f75ff0: cmp r9, rax
    *(bytes<0>*)<sym> = 0x83f355915b5738f6;

    // 0x180f7601a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t891;
    *(uint8_t*)0x7fff001fed46 = t892;
    *(uint8_t*)0x7fff001fed45 = t893;
    *(uint8_t*)0x7fff001fed44 = t894;
    *(uint8_t*)0x7fff001fed43 = t895;
    *(uint8_t*)0x7fff001fed42 = t896;
    *(uint8_t*)0x7fff001fed41 = t897;
    *(uint64_t*)0x7fff001fed40 = v16448;

    // 0x180f76029: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t898;
    *(uint8_t*)0x7fff001feda6 = t899;
    *(uint8_t*)0x7fff001feda5 = t900;
    *(uint8_t*)0x7fff001feda4 = t901;
    *(uint8_t*)0x7fff001feda3 = t902;
    *(uint8_t*)0x7fff001feda2 = t903;
    *(uint8_t*)0x7fff001feda1 = t904;
    *(uint64_t*)0x7fff001feda0 = v16461;

    // 0x180f76038: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t905;
    *(uint8_t*)0x7fff001fed1e = t906;
    *(uint8_t*)0x7fff001fed1d = t907;
    *(uint8_t*)0x7fff001fed1c = t908;
    *(uint8_t*)0x7fff001fed1b = t909;
    *(uint8_t*)0x7fff001fed1a = t910;
    *(uint8_t*)0x7fff001fed19 = t911;
    *(uint64_t*)0x7fff001fed18 = v16474;

    // 0x180f76047: mov qword ptr [rbp - 0x100], r10
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x80;
    *(uint8_t*)0x7fff001fed32 = 0x10;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v16487;

    // 0x180f7605a: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v16502;

    // 0x180f76076: cmp rsi, 0x18
    *(bytes<0>*)<sym> = 0x22bbf4146;

    // 0x180f760ae: mov qword ptr [rsi + rcx], rdi
    *(uint64_t*)0x7fff001feda8 = v16586;

    // 0x180f760cf: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t912;
    *(uint8_t*)0x7fff001fed06 = t913;
    *(uint8_t*)0x7fff001fed05 = t914;
    *(uint8_t*)0x7fff001fed04 = t915;
    *(uint8_t*)0x7fff001fed03 = t916;
    *(uint8_t*)0x7fff001fed02 = t917;
    *(uint8_t*)0x7fff001fed01 = t918;
    *(uint64_t*)0x7fff001fed00 = v16434;

    // 0x180f760dd: mov qword ptr [rcx + r11], rsi
    *(uint64_t*)0x7fff001feda8 = v16630;

    // 0x180f7610e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x7f;
    *(uint8_t*)0x7fff001fed3a = 0xff;
    *(uint8_t*)0x7fff001fed39 = 0xb6;
    *(uint64_t*)0x7fff001fed38 = v16576;

    // 0x180f76125: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0xed;
    *(uint8_t*)0x7fff001fed16 = 0x64;
    *(uint8_t*)0x7fff001fed15 = 0xc;
    *(uint8_t*)0x7fff001fed14 = 0x79;
    *(uint8_t*)0x7fff001fed13 = 0x34;
    *(uint8_t*)0x7fff001fed12 = 0xa9;
    *(uint8_t*)0x7fff001fed11 = 0x68;
    *(uint64_t*)0x7fff001fed10 = v16746;

    // 0x180f76139: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0xa0;
    *(uint8_t*)0x7fff001fed0e = 0x67;
    *(uint8_t*)0x7fff001fed0d = 0xb7;
    *(uint8_t*)0x7fff001fed0c = 0x17;
    *(uint8_t*)0x7fff001fed0b = 0x98;
    *(uint8_t*)0x7fff001fed0a = 0xae;
    *(uint8_t*)0x7fff001fed09 = 0xee;
    *(uint64_t*)0x7fff001fed08 = v16766;

    // 0x180f7614a: mov qword ptr [rdi + rcx], rdx
    *(uint64_t*)0x7fff001feda8 = v16766;

    // 0x180f76199: mov qword ptr [rsi + rcx], rdi
    *(uint8_t*)0x7fff001fedaf = 0x9e;
    *(uint8_t*)0x7fff001fedae = 0x98;
    *(uint8_t*)0x7fff001fedad = 0x49;
    *(uint8_t*)0x7fff001fedac = 0x19;
    *(uint8_t*)0x7fff001fedab = 0x6c;
    *(uint8_t*)0x7fff001fedaa = 0xd8;
    *(uint8_t*)0x7fff001feda9 = 0xb9;
    *(uint64_t*)0x7fff001feda8 = v16856;

    // 0x180f761aa: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = 0xf7;
    *(uint8_t*)0x7fff001fedf6 = 0xf;
    *(uint8_t*)0x7fff001fedf5 = 0x91;
    *(uint8_t*)0x7fff001fedf4 = 0x31;
    *(uint8_t*)0x7fff001fedf3 = 0x98;
    *(uint8_t*)0x7fff001fedf2 = 0x4f;
    *(uint8_t*)0x7fff001fedf1 = 0xf6;
    *(uint64_t*)0x7fff001fedf0 = v16385;

    // 0x180f761b5: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v16446;

    // 0x180f76219: mov qword ptr [rbp - 0x70], r15
    *(uint8_t*)0x7fff001fedc7 = t919;
    *(uint8_t*)0x7fff001fedc6 = t920;
    *(uint8_t*)0x7fff001fedc5 = t921;
    *(uint8_t*)0x7fff001fedc4 = t922;
    *(uint8_t*)0x7fff001fedc3 = t923;
    *(uint8_t*)0x7fff001fedc2 = t924;
    *(uint8_t*)0x7fff001fedc1 = t925;
    *(uint64_t*)0x7fff001fedc0 = v16500;

    // 0x180f76228: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x9e;
    *(uint8_t*)0x7fff001fecfe = 0x98;
    *(uint8_t*)0x7fff001fecfd = 0x49;
    *(uint8_t*)0x7fff001fecfc = 0x19;
    *(uint8_t*)0x7fff001fecfb = 0x6c;
    *(uint8_t*)0x7fff001fecfa = 0xd8;
    *(uint8_t*)0x7fff001fecf9 = 0xb9;
    *(uint64_t*)0x7fff001fecf8 = v17043;

    // 0x180f7629f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc279a366ffe2d6b;

    // 0x180f762da: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v16979;

    // 0x180f762eb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xaa187c76b068b41f;

    // 0x180f76302: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v17187;

    // 0x180f76332: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x69727d8d502f5c03;

    // 0x180f76344: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v16942;

    // 0x180f7636c: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = 0xff;
    *(uint8_t*)0x7fff001fed5e = 0xff;
    *(uint8_t*)0x7fff001fed5d = 0xff;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0xff;
    *(uint8_t*)0x7fff001fed5a = 0xff;
    *(uint8_t*)0x7fff001fed59 = 0xfc;
    *(uint64_t*)0x7fff001fed58 = v16920;

    // 0x180f76387: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v17060;

    // 0x180f76396: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v17474;

    // 0x180f76409: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x1d558910ad27f0b8;

    // 0x180f7644a: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x9d179e8f51bd2e35;

    // 0x180f76487: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe07cc312bddce016;

    // 0x180f764aa: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v17803;

    // 0x180f7654c: cmp r13, rax
    *(bytes<0>*)<sym> = 0x4f99f3bd5a3f8cc9;

    // 0x180f7658c: cmp r12, rax
    *(bytes<0>*)<sym> = 0x4dfdcb588e16baf3;

    // 0x180f7659f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v17865;

    // 0x180f765cf: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x2272e8677d27c8a;

    // 0x180f7663e: mov qword ptr [rbp - 0x50], r9
    *(uint64_t*)0x7fff001fede0 = v18249;

    // 0x180f766ae: cmp r8, rax
    *(bytes<0>*)<sym> = 0xeaf19d1783251e97;

    // 0x180f766ed: cmp r15, rax
    *(bytes<0>*)<sym> = 0x4e2accf56392fd3e;

    // 0x180f7672e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x9ccbe33bbe194d4f;

    // 0x180f76802: cmp rdi, rax
    *(bytes<0>*)<sym> = 0xe5215355d5f14f2a;

    // 0x180f76816: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v18654;

    // 0x180f76846: cmp r8, rax
    *(bytes<0>*)<sym> = 0x991648f81de2f64a;

    // 0x180f76886: cmp r8, rax
    *(bytes<0>*)<sym> = 0x7e891d71f3f01383;

    // 0x180f76924: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t926;
    *(uint8_t*)0x7fff001fed76 = t927;
    *(uint8_t*)0x7fff001fed75 = t928;
    *(uint8_t*)0x7fff001fed74 = t929;
    *(uint8_t*)0x7fff001fed73 = t930;
    *(uint8_t*)0x7fff001fed72 = t931;
    *(uint8_t*)0x7fff001fed71 = t932;
    *(uint64_t*)0x7fff001fed70 = v19113;

    // 0x180f76938: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v19134;

    // 0x180f7694f: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v19164;

    // 0x180f769ee: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v19283;

    // 0x180f76a06: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v19381;

    // 0x180f76a50: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x88cc68fc4003fbd5;

    // 0x180f76a8f: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v19550;

    // 0x180f76adf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x14f25cd17e61ae05;

    // 0x180f76ae5: mov dword ptr [rbp - 0xc8], ecx
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x180f76aeb: setne byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x180f76b2c: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v19743;

    // 0x180f76b6c: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x7cdb6e6996263568;

    // 0x180f76be5: cmp r8, rax
    *(bytes<0>*)<sym> = 0xe2426cc8eccaad50;

    // 0x180f76beb: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x180f76c02: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v19512;

    // 0x180f76c2b: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v19579;

    // 0x180f76c42: cmp r15, rax
    *(bytes<0>*)<sym> = 0x89c5c54cefe10a8d;

    // 0x180f76c49: setne byte ptr [rbp - 7]
    *(uint8_t*)0x7fff001fee29 = 0x1;

    // 0x180f76c89: cmp r12, rax
    *(bytes<0>*)<sym> = 0x8cc2d4e308ba988b;

    // 0x180f76c90: setne byte ptr [rbp - 6]
    *(uint8_t*)0x7fff001fee2a = 0x1;

    // 0x180f76cc3: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v19890;

    // 0x180f76cd7: cmp r8, rax
    *(bytes<0>*)<sym> = 0x2164ffb728675b33;

    // 0x180f76cde: setne byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x1;

    // 0x180f76cef: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v19698;

    // 0x180f76d28: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x13a19a9598e20f74;

    // 0x180f76d2e: setne byte ptr [rbp - 4]
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x180f76d6d: cmp r8, rax
    *(bytes<0>*)<sym> = 0x564ed3af646a98ca;

    // 0x180f76d74: setne byte ptr [rbp - 3]
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x180f76db0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x88d86fd23ca9f140;

    // 0x180f76db6: setne byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x180f76edc: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0xff;
    *(uint8_t*)0x7fff001fed96 = 0xff;
    *(uint8_t*)0x7fff001fed95 = 0xff;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0xff;
    *(uint8_t*)0x7fff001fed92 = 0xff;
    *(uint8_t*)0x7fff001fed91 = 0xff;
    *(uint64_t*)0x7fff001fed90 = v20859;

    // 0x180f76ee6: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0xa6;
    *(uint8_t*)0x7fff001fedc6 = 0xc;
    *(uint8_t*)0x7fff001fedc5 = 0x63;
    *(uint8_t*)0x7fff001fedc4 = 0xa7;
    *(uint8_t*)0x7fff001fedc3 = 0x30;
    *(uint8_t*)0x7fff001fedc2 = 0xbf;
    *(uint8_t*)0x7fff001fedc1 = 0x1a;
    *(uint64_t*)0x7fff001fedc0 = v20874;

    // 0x180f76f3b: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xccdbff9bf44d4262;

    // 0x180f76f73: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21039;

    // 0x180f76fbb: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21129;

    // 0x180f76fdf: cmp rdi, rcx
    *(bytes<0>*)<sym> = t933;

    // 0x180f7700f: and esi, r12d
    *(bytes<0>*)<sym> = t934;

    // 0x180f77022: cmp rbx, rcx
    *(bytes<0>*)<sym> = t935;

    // 0x180f77062: cmp rbx, rcx
    *(bytes<0>*)<sym> = t936;

    // 0x180f7706d: and ecx, r11d
    *(bytes<0>*)<sym> = t937;

    // 0x180f77098: and r11d, esi
    *(bytes<0>*)<sym> = t938;

    // 0x180f7709b: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = t939;
    *(uint8_t*)0x7fff001fee0e = t940;
    *(uint8_t*)0x7fff001fee0d = t941;
    *(uint8_t*)0x7fff001fee0c = t942;
    *(uint8_t*)0x7fff001fee0b = t943;
    *(uint8_t*)0x7fff001fee0a = t944;
    *(uint8_t*)0x7fff001fee09 = t945;
    *(uint64_t*)0x7fff001fee08 = v21393;

    // 0x180f770a9: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t946;
    *(uint8_t*)0x7fff001fed6e = t947;
    *(uint8_t*)0x7fff001fed6d = t948;
    *(uint8_t*)0x7fff001fed6c = t949;
    *(uint8_t*)0x7fff001fed6b = t950;
    *(uint8_t*)0x7fff001fed6a = t951;
    *(uint8_t*)0x7fff001fed69 = t952;
    *(uint64_t*)0x7fff001fed68 = v21422;

    // 0x180f770fa: mov qword ptr [rbp - 0xd0], r9
    *(uint8_t*)0x7fff001fed67 = 0x58;
    *(uint8_t*)0x7fff001fed66 = 0xb1;
    *(uint8_t*)0x7fff001fed65 = 0x3;
    *(uint8_t*)0x7fff001fed64 = 0xc2;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0xc9;
    *(uint8_t*)0x7fff001fed61 = 0xfc;
    *(uint64_t*)0x7fff001fed60 = v21519;

    // 0x180f7714f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x7;
    *(uint8_t*)0x7fff001fedce = 0x75;
    *(uint8_t*)0x7fff001fedcd = 0x8f;
    *(uint8_t*)0x7fff001fedcc = 0x69;
    *(uint8_t*)0x7fff001fedcb = 0xc4;
    *(uint8_t*)0x7fff001fedca = 0xb8;
    *(uint8_t*)0x7fff001fedc9 = 0x28;
    *(uint64_t*)0x7fff001fedc8 = v21620;

    // 0x180f771d3: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = 0x47;
    *(uint8_t*)0x7fff001fed7e = 0x62;
    *(uint8_t*)0x7fff001fed7d = 0xd;
    *(uint8_t*)0x7fff001fed7c = 0x5a;
    *(uint8_t*)0x7fff001fed7b = 0xa5;
    *(uint8_t*)0x7fff001fed7a = 0xf5;
    *(uint8_t*)0x7fff001fed79 = 0x57;
    *(uint64_t*)0x7fff001fed78 = v21785;

    // 0x180f771e4: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v21804;

    // 0x180f7720e: mov qword ptr [rbp - 0x30], r15
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21871;

    // 0x180f77289: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22017;

    // 0x180f772a0: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa70a6714bba0eb4c;

    // 0x180f772e5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xe516625e984a296c;

    // 0x180f77325: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7010fff244355663;

    // 0x180f7733a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22216;

    // 0x180f7735f: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v22237;

    // 0x180f773a2: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x19;
    *(uint8_t*)0x7fff001fed76 = 0xd9;
    *(uint8_t*)0x7fff001fed75 = 0xb9;
    *(uint8_t*)0x7fff001fed74 = 0x9;
    *(uint8_t*)0x7fff001fed73 = 0x40;
    *(uint8_t*)0x7fff001fed72 = 0xa;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v22321;

    // 0x180f773e5: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v22268;

    // 0x180f773f3: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t953;
    *(uint8_t*)0x7fff001fed86 = t954;
    *(uint8_t*)0x7fff001fed85 = t955;
    *(uint8_t*)0x7fff001fed84 = t956;
    *(uint8_t*)0x7fff001fed83 = t957;
    *(uint8_t*)0x7fff001fed82 = t958;
    *(uint8_t*)0x7fff001fed81 = t959;
    *(uint64_t*)0x7fff001fed80 = v22442;

    // 0x180f77401: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22233;

    // 0x180f77416: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t960;
    *(uint8_t*)0x7fff001fede6 = t961;
    *(uint8_t*)0x7fff001fede5 = t962;
    *(uint8_t*)0x7fff001fede4 = t963;
    *(uint8_t*)0x7fff001fede3 = t943;
    *(uint8_t*)0x7fff001fede2 = t944;
    *(uint8_t*)0x7fff001fede1 = t945;
    *(uint64_t*)0x7fff001fede0 = v22488;

    // 0x180f77441: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t964;
    *(uint8_t*)0x7fff001fee46 = t965;
    *(uint8_t*)0x7fff001fee45 = t966;
    *(uint8_t*)0x7fff001fee44 = t967;
    *(uint8_t*)0x7fff001fee43 = t968;
    *(uint8_t*)0x7fff001fee42 = t969;
    *(uint8_t*)0x7fff001fee41 = t970;
    *(uint64_t*)0x7fff001fee40 = v22450;

    // 0x180f77473: mov qword ptr [r8 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t971;
    *(uint8_t*)0x7fff001fee7e = t972;
    *(uint8_t*)0x7fff001fee7d = t973;
    *(uint8_t*)0x7fff001fee7c = t974;
    *(uint8_t*)0x7fff001fee7b = t975;
    *(uint8_t*)0x7fff001fee7a = t976;
    *(uint8_t*)0x7fff001fee79 = t977;
    *(uint64_t*)0x7fff001fee78 = v22606;

    // 0x180f774d2: mov qword ptr [rbp - 0xe0], r13
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22712;

    // 0x180f775f0: mov qword ptr [r10 + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t978;
    *(uint8_t*)0x7fff001feebe = t979;
    *(uint8_t*)0x7fff001feebd = t980;
    *(uint8_t*)0x7fff001feebc = t981;
    *(uint8_t*)0x7fff001feebb = t982;
    *(uint8_t*)0x7fff001feeba = t983;
    *(uint8_t*)0x7fff001feeb9 = t984;
    *(uint64_t*)0x7fff001feeb8 = v23076;

    // 0x180f7765b: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v23204;

    // 0x180f77670: lea esi, [r11 + r8]
    *(bytes<0>*)<sym> = t985;
```
