# Devirtualized pseudocode — chain bdll_1803bcb4f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bcb4f` |
| seed | `0x3d41080ec649d835` |
| insns_emulated | `4000` |
| expected_insns | `5355` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1802928d3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3078 |
| raw mem_writes | 10735 |
| stmts after lifting | 13813 |
| constant-only writes before fold | 11834 |
| constant-only writes after fold  | 11834 |
| byte-stores coalesced | 735 |
| stmts killed by DCE | 2843 |
| CSE duplicate RHS avoided | 70 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.29 |

## Final register state (meta.final_regs)

```
   rax = 0x7fff001ff598
   rcx = 0x7fff002013a0
   rdx = 0x8
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x1802928d8
```

## CSE common sub-expressions

```
    t1 = (v7316 * v7318)
    t2 = (v7360 * v7362)
    t3 = (v7391 * v7393)
    t4 = (v9268 + v9249)
    t5 = (v9328 + v9309)
    t6 = (v11715 & v11717)
    t7 = (v11719 + v11719)
    t8 = (v11707 + v11717)
    t9 = (v11734 - v11726)
   t10 = (v11759 + v11757)
   t11 = (v11791 & v11793)
   t12 = (v11736 & v11793)
   t13 = (v11809 >> 0x2a)
   t14 = (v11717 >> 0x29)
   t15 = zext<?>(v11841)
   t16 = zext<?>(v11857)
   t17 = (v11738 & v11793)
   t18 = zext<?>(v11881)
   t19 = (v11882 << 0x2a)
   t20 = (v11890 + v11866)
   t21 = (v11897 + v11907)
   t22 = (v11915 + v11757)
   t23 = (v11983 + v12018)
   t24 = (v12051 + v12049)
   t25 = (v12207 + v12215)
   t26 = (v12231 & v12227)
   t27 = (v12233 + v12233)
   t28 = (v12229 + v12227)
   t29 = (v12248 - v12240)
   t30 = (v12256 & v12266)
   t31 = (v12258 & v12266)
   t32 = zext<?>(v12282)
   t33 = concat(0x0, (((~(v12299) & ~(v12303)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v12307)
   t35 = zext<?>(v12364)
   t36 = zext<?>(v12384)
   t37 = zext<?>(v12393)
   t38 = (v12394 << 0x2a)
   t39 = (v12402 | v12275)
   t40 = (v12431 & 0xffffffffffffff00)
   t41 = (v12435 - v12409)
   t42 = (v12444 + v12442)
   t43 = (v12433 - v12409)
   t44 = (v12510 + v12494)
   t45 = (v15474 ^ v15470)
   t46 = (v15476 * v15470)
   t47 = (v15487 >> 0x3c)
   t48 = (v15496 >> 0x20)
   t49 = (v15498 >> (zext<64>(extract<7:0>(v15489)) & 0x3f))
   t50 = (v15505 ^ v15483)
   t51 = (v15521 ^ v15519)
   t52 = (v15523 * v15519)
   t53 = (v15534 >> 0x3c)
   t54 = (v15543 >> 0x20)
   t55 = (v15545 >> (zext<64>(extract<7:0>(v15536)) & 0x3f))
   t56 = (v15512 * v15470)
   t57 = (v15563 ^ v14871)
   t58 = (v15567 * v14871)
   t59 = (v15578 >> 0x3c)
   t60 = (v15587 >> 0x20)
   t61 = (v15589 >> (zext<64>(extract<7:0>(v15580)) & 0x3f))
   t62 = (v15552 ^ v15530)
   t63 = (v15603 * v15519)
   t64 = (v15596 ^ v15574)
   t65 = (v15614 * v14871)
   t66 = (v15621 ^ v15559)
   t67 = (v15632 ^ v15625)
   t68 = (v15643 ^ v15641)
   t69 = (v15645 * v15641)
   t70 = (v15656 >> 0x3c)
   t71 = (v15665 >> 0x20)
   t72 = (v15667 >> (zext<64>(extract<7:0>(v15658)) & 0x3f))
   t73 = (v15674 ^ v15652)
   t74 = (v15681 * v15641)
   t75 = (v15610 ^ v15559)
   t76 = (v15688 ^ v15559)
   t77 = (v15706 ^ v15699)
   t78 = (v15743 ^ v15730)
   t79 = (v15745 | v15634)
   t80 = (v15763 | v15708)
   t81 = concat(0x0, ((v15793 == 0) ? 0x1 : 0x0))
   t82 = (v16471 ^ v16467)
   t83 = (v16473 * v16467)
   t84 = (v16484 >> 0x3c)
   t85 = (v16493 >> 0x20)
   t86 = (v16495 >> (zext<64>(extract<7:0>(v16486)) & 0x3f))
   t87 = (v16511 ^ v16509)
   t88 = (v16513 * v16509)
   t89 = (v16524 >> 0x3c)
   t90 = (v16533 >> 0x20)
   t91 = (v16535 >> (zext<64>(extract<7:0>(v16526)) & 0x3f))
   t92 = (v16502 ^ v16480)
   t93 = (v16549 * v16467)
   t94 = (v16542 ^ v16520)
   t95 = (v16560 * v16509)
   t96 = (v16567 ^ v16556)
   t97 = (v16578 ^ v16571)
   t98 = (v16589 ^ v16587)
   t99 = (v16591 * v16587)
  t100 = (v16602 >> 0x3c)
  t101 = (v16611 >> 0x20)
  t102 = (v16613 >> (zext<64>(extract<7:0>(v16604)) & 0x3f))
  t103 = (v16620 ^ v16598)
  t104 = (v16627 * v16587)
  t105 = (v16634 ^ v16556)
  t106 = (v16645 ^ v16638)
  t107 = (v16656 ^ v16654)
  t108 = (v16658 * v16654)
  t109 = (v16669 >> 0x3c)
  t110 = (v16678 >> 0x20)
  t111 = (v16680 >> (zext<64>(extract<7:0>(v16671)) & 0x3f))
  t112 = (v16647 | v16580)
  t113 = (v16687 ^ v16665)
  t114 = (v16701 * v16654)
  t115 = (v16708 ^ v16556)
  t116 = (v16719 ^ v16712)
  t117 = (v16721 | v16694)
  t118 = concat(0x0, ((v16757 == 1) ? 0x1 : 0x0))
  t119 = (v16763 ^ v16761)
  t120 = (v16765 * v16761)
  t121 = (v16776 >> 0x3c)
  t122 = (v16785 >> 0x20)
  t123 = (v16787 >> (zext<64>(extract<7:0>(v16778)) & 0x3f))
  t124 = (v16794 ^ v16772)
  t125 = (v16825 * v16761)
  t126 = (v16832 ^ v16556)
  t127 = (v16854 - v15797)
  t128 = (v16890 + v16882)
  t129 = (v16967 - v16969)
  t130 = (v16994 * v16969)
  t131 = concat(0x0, ((v17160 == 1) ? 0x1 : 0x0))
  t132 = zext<?>(v17195)
  t133 = zext<?>(v17198)
  t134 = zext<?>(v17206)
  t135 = zext<?>(v17209)
  t136 = zext<?>(v17217)
  t137 = zext<?>(v17220)
  t138 = concat(0x0, extract<15:0>(v17220))
  t139 = zext<?>(v17264)
  t140 = zext<?>(v17272)
  t141 = (v17280 * v17273)
  t142 = (v17286 * v17273)
  t143 = (v17358 + v17288)
  t144 = (v17443 + v17450)
  t145 = (v17282 + v17476)
  t146 = (v17360 - v17476)
  t147 = (v17460 + v17450)
  t148 = (v17510 + v17450)
  t149 = (v17500 - v17472)
  t150 = (v17517 - v17472)
  t151 = (v17609 + v17601)
  t152 = (v17682 - v17324)
  t153 = (v17684 - v17673)
  t154 = (v17692 + v17700)
  t155 = concat(extract<63:8>(v17641), 0x1)
  t156 = concat(extract<63:8>(v17641), 0x0)
  t157 = (v17812 * v17680)
  t158 = (v17814 - v17324)
  t159 = (v17822 - v17673)
  t160 = (v17846 + v17700)
  t161 = concat(0x0, ((v18153 == 1) ? 0x1 : 0x0))
  t162 = zext<?>(v18192)
  t163 = (v18193 | v18200)
  t164 = zext<?>(v18232)
  t165 = zext<?>(v18235)
  t166 = (v18243 * v18111)
  t167 = (v18284 - v18275)
  t168 = (v18286 + v18294)
  t169 = (v18304 * v18296)
  t170 = (v18323 - v18311)
  t171 = (v18339 + v18331)
  t172 = (v18349 * v18282)
  t173 = (v18351 - v18275)
  t174 = (v18359 - v18311)
  t175 = (v18375 + v18294)
  t176 = (v18311 + v18275)
  t177 = (v18407 + v18399)
  t178 = (v17943 - v18442)
  t179 = (v18505 * v18507)
  t180 = (v18526 * v18524)
  t181 = (v18528 + v18509)
  t182 = (v18548 * v18507)
  t183 = (v18550 + v18544)
  t184 = (v18520 * v18503)
  t185 = (v18507 * v18524)
  t186 = (v18554 + v18562)
  t187 = (v18566 + v18562)
  t188 = (v18934 + v18926)
  t189 = (v19233 + v19376)
  t190 = (v19400 - 0x80)
  t191 = (v19578 - 0x80)
  t192 = (v19755 - 0x80)
  t193 = (v19932 - 0x80)
  t194 = (v20109 - 0x80)
  t195 = (v20286 - 0x80)
  t196 = (v20463 - 0x80)
  t197 = (v20640 - 0x80)
  t198 = (v20817 - 0x80)
  t199 = (v20994 - 0x80)
  t200 = (v21171 - 0x80)
  t201 = (v21348 - 0x80)
  t202 = (v21525 - 0x80)
  t203 = (v21702 - 0x80)
  t204 = (v21879 - 0x80)
  t205 = (v22056 - 0x80)
  t206 = (v22233 - 0x80)
  t207 = (v22410 - 0x80)
  t208 = (v22587 - 0x80)
  t209 = (v22764 - 0x80)
  t210 = (v22941 - 0x80)
  t211 = (v23118 - 0x80)
  t212 = (v23295 - 0x80)
  t213 = (v23472 - 0x80)
  t214 = (v23649 - 0x80)
  t215 = (v23826 - 0x80)
  t216 = (v24003 - 0x80)
  t217 = (v24180 - 0x80)
  t218 = (v24357 - 0x80)
  t219 = (v24534 - 0x80)
  t220 = (v24711 - 0x80)
  t221 = (v24888 - 0x80)
  t222 = (v25065 - 0x80)
  t223 = (v25242 - 0x80)
  t224 = (v25419 - 0x80)
  t225 = (v25596 - 0x80)
  t226 = (v25773 - 0x80)
  t227 = (v25950 - 0x80)
  t228 = (v26127 - 0x80)
  t229 = (v26304 - 0x80)
  t230 = (v26481 - 0x80)
  t231 = (v26658 - 0x80)
  t232 = (v26835 - 0x80)
  t233 = (v27012 - 0x80)
  t234 = (v27189 - 0x80)
  t235 = (v27366 - 0x80)
  t236 = (v27543 - 0x80)
  t237 = (v27720 - 0x80)
  t238 = (v27897 - 0x80)
  t239 = (v28074 - 0x80)
  t240 = (v28251 - 0x80)
  t241 = (v28428 - 0x80)
  t242 = (v28605 - 0x80)
  t243 = (v28782 - 0x80)
  t244 = (v28959 - 0x80)
  t245 = (v29136 - 0x80)
  t246 = (v29313 - 0x80)
  t247 = (v29490 - 0x80)
  t248 = (v29667 - 0x80)
  t249 = (v29844 - 0x80)
  t250 = extract<63:56>(v2059)
  t251 = extract<55:48>(v2059)
  t252 = extract<47:40>(v2059)
  t253 = extract<39:32>(v2059)
  t254 = extract<31:24>(v2059)
  t255 = extract<23:16>(v2059)
  t256 = extract<15:8>(v2059)
  t257 = extract<63:56>(v2050)
  t258 = extract<55:48>(v2050)
  t259 = extract<47:40>(v2050)
  t260 = extract<39:32>(v2050)
  t261 = extract<31:24>(v2050)
  t262 = extract<23:16>(v2050)
  t263 = extract<15:8>(v2050)
  t264 = extract<63:56>(v2056)
  t265 = extract<55:48>(v2056)
  t266 = extract<47:40>(v2056)
  t267 = extract<39:32>(v2056)
  t268 = extract<31:24>(v2056)
  t269 = extract<23:16>(v2056)
  t270 = extract<15:8>(v2056)
  t271 = extract<63:56>(v2048)
  t272 = extract<55:48>(v2048)
  t273 = extract<47:40>(v2048)
  t274 = extract<39:32>(v2048)
  t275 = extract<31:24>(v2048)
  t276 = extract<23:16>(v2048)
  t277 = extract<15:8>(v2048)
  t278 = extract<63:56>(v2049)
  t279 = extract<55:48>(v2049)
  t280 = extract<47:40>(v2049)
  t281 = extract<39:32>(v2049)
  t282 = extract<31:24>(v2049)
  t283 = extract<23:16>(v2049)
  t284 = extract<15:8>(v2049)
  t285 = extract<63:56>(v2055)
  t286 = extract<55:48>(v2055)
  t287 = extract<47:40>(v2055)
  t288 = extract<39:32>(v2055)
  t289 = extract<31:24>(v2055)
  t290 = extract<23:16>(v2055)
  t291 = extract<15:8>(v2055)
  t292 = extract<63:56>(v2054)
  t293 = extract<55:48>(v2054)
  t294 = extract<47:40>(v2054)
  t295 = extract<39:32>(v2054)
  t296 = extract<31:24>(v2054)
  t297 = extract<23:16>(v2054)
  t298 = extract<15:8>(v2054)
  t299 = extract<63:56>(v2051)
  t300 = extract<55:48>(v2051)
  t301 = extract<47:40>(v2051)
  t302 = extract<39:32>(v2051)
  t303 = extract<31:24>(v2051)
  t304 = extract<23:16>(v2051)
  t305 = extract<15:8>(v2051)
  t306 = extract<63:56>(v2247)
  t307 = extract<55:48>(v2247)
  t308 = extract<47:40>(v2247)
  t309 = extract<39:32>(v2247)
  t310 = extract<31:24>(v2247)
  t311 = extract<23:16>(v2247)
  t312 = extract<15:8>(v2247)
  t313 = extract<63:56>(v2058)
  t314 = extract<55:48>(v2058)
  t315 = extract<47:40>(v2058)
  t316 = extract<39:32>(v2058)
  t317 = extract<31:24>(v2058)
  t318 = extract<23:16>(v2058)
  t319 = extract<15:8>(v2058)
  t320 = extract<63:56>(v2053)
  t321 = extract<55:48>(v2053)
  t322 = extract<47:40>(v2053)
  t323 = extract<39:32>(v2053)
  t324 = extract<31:24>(v2053)
  t325 = extract<23:16>(v2053)
  t326 = extract<15:8>(v2053)
  t327 = extract<63:56>(v2057)
  t328 = extract<55:48>(v2057)
  t329 = extract<47:40>(v2057)
  t330 = extract<39:32>(v2057)
  t331 = extract<31:24>(v2057)
  t332 = extract<23:16>(v2057)
  t333 = extract<15:8>(v2057)
  t334 = extract<63:56>(v3666)
  t335 = extract<55:48>(v3666)
  t336 = extract<47:40>(v3666)
  t337 = extract<39:32>(v3666)
  t338 = extract<31:24>(v3666)
  t339 = extract<23:16>(v3666)
  t340 = extract<15:8>(v3666)
  t341 = extract<63:56>(v3692)
  t342 = extract<55:48>(v3692)
  t343 = extract<47:40>(v3692)
  t344 = extract<39:32>(v3692)
  t345 = extract<31:24>(v3692)
  t346 = extract<23:16>(v3692)
  t347 = extract<15:8>(v3692)
  t348 = extract<63:56>(v3705)
  t349 = extract<55:48>(v3705)
  t350 = extract<47:40>(v3705)
  t351 = extract<39:32>(v3705)
  t352 = extract<31:24>(v3705)
  t353 = extract<23:16>(v3705)
  t354 = extract<15:8>(v3705)
  t355 = extract<63:56>(v7328)
  t356 = extract<55:48>(v7328)
  t357 = extract<47:40>(v7328)
  t358 = extract<39:32>(v7328)
  t359 = extract<31:24>(v7328)
  t360 = extract<23:16>(v7328)
  t361 = extract<15:8>(v7328)
  t362 = extract<63:56>(v7372)
  t363 = extract<55:48>(v7372)
  t364 = extract<47:40>(v7372)
  t365 = extract<39:32>(v7372)
  t366 = extract<31:24>(v7372)
  t367 = extract<23:16>(v7372)
  t368 = extract<15:8>(v7372)
  t369 = extract<63:56>(v7403)
  t370 = extract<55:48>(v7403)
  t371 = extract<47:40>(v7403)
  t372 = extract<39:32>(v7403)
  t373 = extract<31:24>(v7403)
  t374 = extract<23:16>(v7403)
  t375 = extract<15:8>(v7403)
  t376 = extract<63:56>(v9270)
  t377 = extract<55:48>(v9270)
  t378 = extract<47:40>(v9270)
  t379 = extract<39:32>(v9270)
  t380 = extract<31:24>(v9270)
  t381 = extract<23:16>(v9270)
  t382 = extract<15:8>(v9270)
  t383 = extract<63:56>(v9330)
  t384 = extract<55:48>(v9330)
  t385 = extract<47:40>(v9330)
  t386 = extract<39:32>(v9330)
  t387 = extract<31:24>(v9330)
  t388 = extract<23:16>(v9330)
  t389 = extract<15:8>(v9330)
  t390 = extract<63:56>(v9426)
  t391 = extract<55:48>(v9426)
  t392 = extract<47:40>(v9426)
  t393 = extract<39:32>(v9426)
  t394 = extract<31:24>(v9426)
  t395 = extract<23:16>(v9426)
  t396 = extract<15:8>(v9426)
  t397 = extract<63:56>(v9439)
  t398 = extract<55:48>(v9439)
  t399 = extract<47:40>(v9439)
  t400 = extract<39:32>(v9439)
  t401 = extract<31:24>(v9439)
  t402 = extract<23:16>(v9439)
  t403 = extract<15:8>(v9439)
  t404 = extract<63:56>(v9452)
  t405 = extract<55:48>(v9452)
  t406 = extract<47:40>(v9452)
  t407 = extract<39:32>(v9452)
  t408 = extract<31:24>(v9452)
  t409 = extract<23:16>(v9452)
  t410 = extract<15:8>(v9452)
  t411 = (0x247996 & extract<31:0>(v11827))
  t412 = (v11802 - v11795)
  t413 = ((0x123ccb + extract<31:0>(v11811)) + zext<?>(v11851))
  t414 = (v11802 - v11866)
  t415 = (v11857 - (v11841 + zext<?>(v11875)))
  t416 = (extract<31:0>(v11827) & 0x49ef0)
  t417 = (v12275 - v12268)
  t418 = (extract<31:0>(v12305) | v12282)
  t419 = (v12268 - v12227)
  t420 = extract<63:56>(v12022)
  t421 = extract<55:48>(v12022)
  t422 = extract<47:40>(v12022)
  t423 = extract<39:32>(v12022)
  t424 = extract<31:24>(v12022)
  t425 = extract<23:16>(v12022)
  t426 = extract<15:8>(v12022)
  t427 = (extract<31:0>(v11811) + zext<?>(v12317))
  t428 = extract<63:56>(v12219)
  t429 = extract<55:48>(v12219)
  t430 = extract<47:40>(v12219)
  t431 = extract<39:32>(v12219)
  t432 = extract<31:24>(v12219)
  t433 = extract<23:16>(v12219)
  t434 = extract<15:8>(v12219)
  t435 = (v12364 - v12307)
  t436 = (v12384 + 0x24f78)
  t437 = extract<63:56>(v12514)
  t438 = extract<55:48>(v12514)
  t439 = extract<47:40>(v12514)
  t440 = extract<39:32>(v12514)
  t441 = extract<31:24>(v12514)
  t442 = extract<23:16>(v12514)
  t443 = extract<15:8>(v12514)
  t444 = extract<63:56>(v12614)
  t445 = extract<55:48>(v12614)
  t446 = extract<47:40>(v12614)
  t447 = extract<39:32>(v12614)
  t448 = extract<31:24>(v12614)
  t449 = extract<23:16>(v12614)
  t450 = extract<15:8>(v12614)
  t451 = extract<63:56>(v13723)
  t452 = extract<55:48>(v13723)
  t453 = extract<47:40>(v13723)
  t454 = extract<39:32>(v13723)
  t455 = extract<31:24>(v13723)
  t456 = extract<23:16>(v13723)
  t457 = extract<15:8>(v13723)
  t458 = extract<63:56>(v13736)
  t459 = extract<55:48>(v13736)
  t460 = extract<47:40>(v13736)
  t461 = extract<39:32>(v13736)
  t462 = extract<31:24>(v13736)
  t463 = extract<23:16>(v13736)
  t464 = extract<15:8>(v13736)
  t465 = extract<63:56>(v13749)
  t466 = extract<55:48>(v13749)
  t467 = extract<47:40>(v13749)
  t468 = extract<39:32>(v13749)
  t469 = extract<31:24>(v13749)
  t470 = extract<23:16>(v13749)
  t471 = extract<15:8>(v13749)
  t472 = extract<63:56>(v13762)
  t473 = extract<55:48>(v13762)
  t474 = extract<47:40>(v13762)
  t475 = extract<39:32>(v13762)
  t476 = extract<31:24>(v13762)
  t477 = extract<23:16>(v13762)
  t478 = extract<15:8>(v13762)
  t479 = extract<63:56>(v13788)
  t480 = extract<55:48>(v13788)
  t481 = extract<47:40>(v13788)
  t482 = extract<39:32>(v13788)
  t483 = extract<31:24>(v13788)
  t484 = extract<23:16>(v13788)
  t485 = extract<15:8>(v13788)
  t486 = extract<63:56>(v13814)
  t487 = extract<55:48>(v13814)
  t488 = extract<47:40>(v13814)
  t489 = extract<39:32>(v13814)
  t490 = extract<31:24>(v13814)
  t491 = extract<23:16>(v13814)
  t492 = extract<15:8>(v13814)
  t493 = extract<63:56>(v13827)
  t494 = extract<55:48>(v13827)
  t495 = extract<47:40>(v13827)
  t496 = extract<39:32>(v13827)
  t497 = extract<31:24>(v13827)
  t498 = extract<23:16>(v13827)
  t499 = extract<15:8>(v13827)
  t500 = extract<63:56>(v13853)
  t501 = extract<55:48>(v13853)
  t502 = extract<47:40>(v13853)
  t503 = extract<39:32>(v13853)
  t504 = extract<31:24>(v13853)
  t505 = extract<23:16>(v13853)
  t506 = extract<15:8>(v13853)
  t507 = extract<63:56>(v13866)
  t508 = extract<55:48>(v13866)
  t509 = extract<47:40>(v13866)
  t510 = extract<39:32>(v13866)
  t511 = extract<31:24>(v13866)
  t512 = extract<23:16>(v13866)
  t513 = extract<15:8>(v13866)
  t514 = extract<63:56>(v13892)
  t515 = extract<55:48>(v13892)
  t516 = extract<47:40>(v13892)
  t517 = extract<39:32>(v13892)
  t518 = extract<31:24>(v13892)
  t519 = extract<23:16>(v13892)
  t520 = extract<15:8>(v13892)
  t521 = extract<63:56>(v13786)
  t522 = extract<55:48>(v13786)
  t523 = extract<47:40>(v13786)
  t524 = extract<39:32>(v13786)
  t525 = extract<31:24>(v13786)
  t526 = extract<23:16>(v13786)
  t527 = extract<15:8>(v13786)
  t528 = extract<63:56>(v14946)
  t529 = extract<55:48>(v14946)
  t530 = extract<47:40>(v14946)
  t531 = extract<39:32>(v14946)
  t532 = extract<31:24>(v14946)
  t533 = extract<23:16>(v14946)
  t534 = extract<15:8>(v14946)
  t535 = extract<63:56>(v14959)
  t536 = extract<55:48>(v14959)
  t537 = extract<47:40>(v14959)
  t538 = extract<39:32>(v14959)
  t539 = extract<31:24>(v14959)
  t540 = extract<23:16>(v14959)
  t541 = extract<15:8>(v14959)
  t542 = extract<63:56>(v15294)
  t543 = extract<55:48>(v15294)
  t544 = extract<47:40>(v15294)
  t545 = extract<39:32>(v15294)
  t546 = extract<31:24>(v15294)
  t547 = extract<23:16>(v15294)
  t548 = extract<15:8>(v15294)
  t549 = extract<63:56>(v15692)
  t550 = extract<55:48>(v15692)
  t551 = extract<47:40>(v15692)
  t552 = extract<39:32>(v15692)
  t553 = extract<31:24>(v15692)
  t554 = extract<23:16>(v15692)
  t555 = extract<15:8>(v15692)
  t556 = extract<63:56>(v15634)
  t557 = extract<55:48>(v15634)
  t558 = extract<47:40>(v15634)
  t559 = extract<39:32>(v15634)
  t560 = extract<31:24>(v15634)
  t561 = extract<23:16>(v15634)
  t562 = extract<15:8>(v15634)
  t563 = extract<63:56>(v15708)
  t564 = extract<55:48>(v15708)
  t565 = extract<47:40>(v15708)
  t566 = extract<39:32>(v15708)
  t567 = extract<31:24>(v15708)
  t568 = extract<23:16>(v15708)
  t569 = extract<15:8>(v15708)
  t570 = extract<63:56>(v15565)
  t571 = extract<55:48>(v15565)
  t572 = extract<47:40>(v15565)
  t573 = extract<39:32>(v15565)
  t574 = extract<31:24>(v15565)
  t575 = extract<23:16>(v15565)
  t576 = extract<15:8>(v15565)
  t577 = extract<63:56>(v15942)
  t578 = extract<55:48>(v15942)
  t579 = extract<47:40>(v15942)
  t580 = extract<39:32>(v15942)
  t581 = extract<31:24>(v15942)
  t582 = extract<23:16>(v15942)
  t583 = extract<15:8>(v15942)
  t584 = extract<63:56>(v16239)
  t585 = extract<55:48>(v16239)
  t586 = extract<47:40>(v16239)
  t587 = extract<39:32>(v16239)
  t588 = extract<31:24>(v16239)
  t589 = extract<23:16>(v16239)
  t590 = extract<15:8>(v16239)
  t591 = extract<63:56>(v16836)
  t592 = extract<55:48>(v16836)
  t593 = extract<47:40>(v16836)
  t594 = extract<39:32>(v16836)
  t595 = extract<31:24>(v16836)
  t596 = extract<23:16>(v16836)
  t597 = extract<15:8>(v16836)
  t598 = extract<63:56>(v17033)
  t599 = extract<55:48>(v17033)
  t600 = extract<47:40>(v17033)
  t601 = extract<39:32>(v17033)
  t602 = extract<31:24>(v17033)
  t603 = extract<23:16>(v17033)
  t604 = extract<15:8>(v17033)
  t605 = (v15692 - v17152)
  t606 = extract<31:0>(v17193)
  t607 = (v17195 & 0xfffff)
  t608 = (v17206 & 0xfffff)
  t609 = (v17217 >> 0x14)
  t610 = (extract<31:0>(v17256) << 0x14)
  t611 = (v17264 | v17209)
  t612 = extract<63:56>((v15634 | v18137))
  t613 = extract<55:48>((v15634 | v18137))
  t614 = extract<47:40>((v15634 | v18137))
  t615 = extract<39:32>((v15634 | v18137))
  t616 = extract<31:24>((v15634 | v18137))
  t617 = extract<23:16>((v15634 | v18137))
  t618 = extract<15:8>((v15634 | v18137))
  t619 = (v15634 | v18137)
  t620 = extract<63:56>(v17661)
  t621 = extract<55:48>(v17661)
  t622 = extract<47:40>(v17661)
  t623 = extract<39:32>(v17661)
  t624 = extract<31:24>(v17661)
  t625 = extract<23:16>(v17661)
  t626 = extract<15:8>(v17661)
  t627 = (extract<31:0>(v17162) & extract<31:0>(v18190))
  t628 = extract<31:0>(v18202)
  t629 = (v18232 & 0x1)
  t630 = extract<63:56>(v18254)
  t631 = extract<55:48>(v18254)
  t632 = extract<47:40>(v18254)
  t633 = extract<39:32>(v18254)
  t634 = extract<31:24>(v18254)
  t635 = extract<23:16>(v18254)
  t636 = extract<15:8>(v18254)
  t637 = extract<63:56>(v18423)
  t638 = extract<55:48>(v18423)
  t639 = extract<47:40>(v18423)
  t640 = extract<39:32>(v18423)
  t641 = extract<31:24>(v18423)
  t642 = extract<23:16>(v18423)
  t643 = extract<15:8>(v18423)
  t644 = extract<63:56>(v18621)
  t645 = extract<55:48>(v18621)
  t646 = extract<47:40>(v18621)
  t647 = extract<39:32>(v18621)
  t648 = extract<31:24>(v18621)
  t649 = extract<23:16>(v18621)
  t650 = extract<15:8>(v18621)
  t651 = extract<63:56>(v18654)
  t652 = extract<55:48>(v18654)
  t653 = extract<47:40>(v18654)
  t654 = extract<39:32>(v18654)
  t655 = extract<31:24>(v18654)
  t656 = extract<23:16>(v18654)
  t657 = extract<15:8>(v18654)
  t658 = (v19233 - 0xf)
  t659 = (v19233 - 0x20)
  t660 = (v19233 - 0x80000)
  t661 = (v30021 - 0x80)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180f8194f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1812f77ca: mov rbp, rsp
    rbp = v2783;

    // 0x1812f77d4: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x1812f77dc: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2729;

    // 0x1812f77e4: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v2744;

    // 0x1812f77f6: mov rcx, rsi
    rcx = v2807;

    // 0x1812f7803: mov rax, rsi
    rax = v2807;

    // 0x1812f7806: mov r8, rsi
    r8 = v2807;

    // 0x1812f7821: mov rdx, r15
    rdx = v2872;

    // 0x1812f782e: mov rdi, r8
    rdi = v2833;

    // 0x1812f7831: mov r11, r8
    r11 = v2833;

    // 0x1812f783b: mov rcx, rdi
    rcx = v2889;

    // 0x1812f7842: mov r8, rdi
    r8 = v2889;

    // 0x1812f7856: mov r9, r8
    r9 = v2933;

    // 0x1812f7863: mov rdi, r11
    rdi = v2880;

    // 0x1812f7866: mov rbx, r11
    rbx = v2880;

    // 0x1812f7870: mov rcx, rdi
    rcx = v2952;

    // 0x1812f7877: mov r8, rdi
    r8 = v2952;

    // 0x1812f787e: shr r8, cl
    r8 = v2967;

    // 0x1812f788b: mov r11, r9
    r11 = v2937;

    // 0x1812f78a5: mov r8, rbx
    r8 = v2943;

    // 0x1812f78b3: mov rcx, r8
    rcx = v3032;

    // 0x1812f78ba: mov r9, r8
    r9 = v3032;

    // 0x1812f78f2: mov r8, rbx
    r8 = v2943;

    // 0x1812f78fc: mov rcx, r8
    rcx = v3126;

    // 0x1812f7903: mov r9, r8
    r9 = v3126;

    // 0x1812f795b: mov rcx, r15
    rcx = v2872;

    // 0x1812f7975: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x1812f798d: mov r9, rcx
    r9 = v3300;

    // 0x1812f7990: mov r15, rcx
    r15 = v3300;

    // 0x1812f7993: xor r9, r8
    r9 = v3302;

    // 0x1812f799a: mov rcx, r9
    rcx = v3315;

    // 0x1812f79a1: mov r13, r9
    r13 = v3315;

    // 0x1812f79b8: mov rbx, r15
    rbx = v3306;

    // 0x1812f79bb: xor rbx, r10
    rbx = v3351;

    // 0x1812f79c2: mov rcx, rbx
    rcx = v3362;

    // 0x1812f79c9: mov r9, rbx
    r9 = v3362;

    // 0x1812f79eb: mov r10, r15
    r10 = v3306;

    // 0x1812f79f5: xor r10, r8
    r10 = v3413;

    // 0x1812f79fc: mov rcx, r10
    rcx = v3435;

    // 0x1812f7a03: mov rbx, r10
    rbx = v3435;

    // 0x1812f7a0a: shr rbx, cl
    rbx = v3450;

    // 0x1812f7a39: mov r8, r10
    r8 = v3511;

    // 0x1812f7a3f: sub r8, rdx
    r8 = v3515;

    // 0x1812f7a46: imul r8, r11
    r8 = v3523;

    // 0x1812f7a4f: or r9, rcx
    r9 = v3466;

    // 0x1812f7a5f: mov r9, r15
    r9 = v3306;

    // 0x1812f7a62: xor r9, rcx
    r9 = v3570;

    // 0x1812f7a69: mov r15, rcx
    r15 = v3570;

    // 0x1812f7a6c: mov rcx, r9
    rcx = v3581;

    // 0x1812f7a73: mov r10, r9
    r10 = v3581;

    // 0x1812f7a94: lea rax, [rdx + rax]
    rax = v2865;

    // 0x1812f7a9f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1812f7aaa: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1812f7ab6: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x1812f7ac2: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1812f7ad1: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1812f7af8: mov r12, r14
    r12 = v3546;

    // 0x1812f7b08: imul rdi, r13
    rdi = v3279;

    // 0x1812f7b16: imul rax, r11
    rax = v3777;

    // 0x1812f7b2c: mov r14, qword ptr [rbp - 0x30]
    r14 = v2809;

    // 0x1812f7b33: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3250;

    // 0x1812f7b37: mov rsi, rbx
    rsi = v3804;

    // 0x1812f7b47: mov r9, rcx
    r9 = v3791;

    // 0x1812f7b4a: mov r10, rcx
    r10 = v3791;

    // 0x1812f7b4d: xor r9, r8
    r9 = v3816;

    // 0x1812f7b54: mov rcx, r9
    rcx = v3829;

    // 0x1812f7b5b: mov rdx, r9
    rdx = v3829;

    // 0x1812f7b83: mov r9, r10
    r9 = v3820;

    // 0x1812f7b86: mov r8, r10
    r8 = v3820;

    // 0x1812f7b89: xor r8, rsi
    r8 = v3879;

    // 0x1812f7b90: mov rcx, r8
    rcx = v3892;

    // 0x1812f7b97: mov r10, r8
    r10 = v3892;

    // 0x1812f7bd2: mov rsi, r9
    rsi = v3881;

    // 0x1812f7bd5: mov r11, r9
    r11 = v3881;

    // 0x1812f7bdc: xor rsi, rdx
    rsi = v3974;

    // 0x1812f7be3: mov rcx, rsi
    rcx = v3998;

    // 0x1812f7bea: mov r9, rsi
    r9 = v3998;

    // 0x1812f7bfe: mov r15, r10
    r15 = v3928;

    // 0x1812f7c2a: mov r9, r11
    r9 = v3978;

    // 0x1812f7c2d: xor r9, rdx
    r9 = v4093;

    // 0x1812f7c34: mov rcx, r9
    rcx = v4104;

    // 0x1812f7c3b: mov r10, r9
    r10 = v4104;

    // 0x1812f7c6c: or rsi, r8
    rsi = v3972;

    // 0x1812f7c6f: or rdx, r13
    rdx = v3735;

    // 0x1812f7c72: mov rcx, rdx
    rcx = v4193;

    // 0x1812f7c75: or rcx, rsi
    rcx = v4200;

    // 0x1812f7c78: imul rcx, rdi
    rcx = v3860;

    // 0x1812f7c93: mov r11, qword ptr [rbp - 0x18]
    r11 = v3237;

    // 0x1812f7c97: imul rdi, r11
    rdi = v4242;

    // 0x1812f7cb0: mov rdi, rbx
    rdi = v3804;

    // 0x1812f7cc0: mov r10, rax
    r10 = v4258;

    // 0x1812f7cc3: mov r14, rax
    r14 = v4258;

    // 0x1812f7cc6: xor r10, r9
    r10 = v4279;

    // 0x1812f7ccd: mov rcx, r10
    rcx = v4292;

    // 0x1812f7cd4: mov r8, r10
    r8 = v4292;

    // 0x1812f7cfc: mov r10, r14
    r10 = v4283;

    // 0x1812f7cff: mov r9, r14
    r9 = v4283;

    // 0x1812f7d02: xor r9, rdi
    r9 = v4342;

    // 0x1812f7d09: mov rcx, r9
    rcx = v4355;

    // 0x1812f7d10: mov r14, r9
    r14 = v4355;

    // 0x1812f7d24: mov r15, r14
    r15 = v4391;

    // 0x1812f7d52: mov r9, r10
    r9 = v4344;

    // 0x1812f7d5c: xor r9, r8
    r9 = v4439;

    // 0x1812f7d63: mov rcx, r9
    rcx = v4461;

    // 0x1812f7d6a: mov r14, r9
    r14 = v4461;

    // 0x1812f7da7: or rdi, rsi
    rdi = v4186;

    // 0x1812f7db4: mov r14, r10
    r14 = v4344;

    // 0x1812f7db7: xor r14, rsi
    r14 = v4561;

    // 0x1812f7dbe: mov rcx, r14
    rcx = v4572;

    // 0x1812f7dc5: mov r9, r14
    r9 = v4572;

    // 0x1812f7dcc: shr r9, cl
    r9 = v4587;

    // 0x1812f7dcf: or rdi, r8
    rdi = v4552;

    // 0x1812f7dfc: or r15, rdx
    r15 = v4193;

    // 0x1812f7dff: mov rcx, r15
    rcx = v4661;

    // 0x1812f7e02: or rcx, rdi
    rcx = v4668;

    // 0x1812f7e05: imul rcx, rax
    rcx = v4323;

    // 0x1812f7e1c: imul rax, r11
    rax = v4699;

    // 0x1812f7e43: mov r13, r12
    r13 = v4713;

    // 0x1812f7e46: xor r13, r8
    r13 = v4732;

    // 0x1812f7e4d: mov rcx, r13
    rcx = v4743;

    // 0x1812f7e54: mov rax, r13
    rax = v4743;

    // 0x1812f7e7c: mov r13, r12
    r13 = v4713;

    // 0x1812f7e7f: xor r13, r11
    r13 = v4793;

    // 0x1812f7e86: mov rcx, r13
    rcx = v4804;

    // 0x1812f7e8d: mov r14, r13
    r14 = v4804;

    // 0x1812f7e94: shr r14, cl
    r14 = v4819;

    // 0x1812f7eca: mov r10, r12
    r10 = v4713;

    // 0x1812f7ecd: xor r10, rax
    r10 = v4886;

    // 0x1812f7ed4: mov rcx, r10
    rcx = v4897;

    // 0x1812f7edb: mov r9, r10
    r9 = v4897;

    // 0x1812f7f16: mov rbx, r12
    rbx = v4713;

    // 0x1812f7f19: xor rbx, r9
    rbx = v4979;

    // 0x1812f7f20: mov rcx, rbx
    rcx = v4990;

    // 0x1812f7f27: mov r10, rbx
    r10 = v4990;

    // 0x1812f7f5a: or r9, rax
    r9 = v4977;

    // 0x1812f7f5d: or r11, r15
    r11 = v4661;

    // 0x1812f7f60: or r11, r9
    r11 = v5083;

    // 0x1812f7f63: or r11, rdi
    r11 = v5090;

    // 0x1812f7f66: imul r11, rsi
    r11 = v4774;

    // 0x1812f7f7b: mov r8, rax
    r8 = v5118;

    // 0x1812f7f88: mov rdi, qword ptr [rbp - 8]
    rdi = v3718;

    // 0x1812f7f8c: mov rdx, rdi
    rdx = v5130;

    // 0x1812f7f8f: xor rdx, rax
    rdx = v5128;

    // 0x1812f7f96: mov rcx, rdx
    rcx = v5141;

    // 0x1812f7f9d: mov rsi, rdx
    rsi = v5141;

    // 0x1812f7faa: mov r15, r8
    r15 = v5170;

    // 0x1812f7fb4: mov r10, rsi
    r10 = v5187;

    // 0x1812f7fc1: mov rsi, rdi
    rsi = v5130;

    // 0x1812f7fc4: xor rsi, rax
    rsi = v5193;

    // 0x1812f7fcb: mov rcx, rsi
    rcx = v5204;

    // 0x1812f7fd2: mov rdx, rsi
    rdx = v5204;

    // 0x1812f7fe9: mov r11, rdi
    r11 = v5130;

    // 0x1812f7fec: xor rdi, rsi
    rdi = v5240;

    // 0x1812f7ff3: mov rcx, rdi
    rcx = v5251;

    // 0x1812f7ffa: mov r9, rdi
    r9 = v5251;

    // 0x1812f800f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3237;

    // 0x1812f8013: imul r15, rbx
    r15 = v5178;

    // 0x1812f805b: mov r9, r11
    r9 = v5242;

    // 0x1812f805e: xor r9, rsi
    r9 = v5376;

    // 0x1812f8065: mov rcx, r9
    rcx = v5387;

    // 0x1812f806c: mov r10, r9
    r10 = v5387;

    // 0x1812f80ad: mov r9, r11
    r9 = v5242;

    // 0x1812f80b0: xor r9, rdi
    r9 = v5479;

    // 0x1812f80b7: mov rcx, r9
    rcx = v5490;

    // 0x1812f80be: mov r10, r9
    r10 = v5490;

    // 0x1812f80f5: mov r15, rcx
    r15 = v5571;

    // 0x1812f80fc: mov r10, qword ptr [rbp - 0x40]
    r10 = v2943;

    // 0x1812f8100: mov rdx, r10
    rdx = v5591;

    // 0x1812f8114: mov rcx, rdx
    rcx = v5604;

    // 0x1812f811b: mov rdi, rdx
    rdi = v5604;

    // 0x1812f8132: mov r9, r10
    r9 = v5591;

    // 0x1812f8135: mov r11, r10
    r11 = v5591;

    // 0x1812f813f: mov rcx, r9
    rcx = v5653;

    // 0x1812f8146: mov rdx, r9
    rdx = v5653;

    // 0x1812f8168: mov r9, r10
    r9 = v5591;

    // 0x1812f8172: mov rcx, r9
    rcx = v5715;

    // 0x1812f8179: mov r10, r9
    r10 = v5715;

    // 0x1812f81be: mov rdi, r11
    rdi = v5644;

    // 0x1812f81c8: mov rcx, rdi
    rcx = v5811;

    // 0x1812f81cf: mov r9, rdi
    r9 = v5811;

    // 0x1812f820b: mov rdi, r11
    rdi = v5644;

    // 0x1812f820e: mov r9, r11
    r9 = v5644;

    // 0x1812f8218: mov rcx, rdi
    rcx = v5903;

    // 0x1812f821f: mov r15, rdi
    r15 = v5903;

    // 0x1812f8233: mov rdx, r15
    rdx = v5943;

    // 0x1812f8236: sub rdx, r8
    rdx = v5950;

    // 0x1812f824a: mov rcx, r9
    rcx = v5969;

    // 0x1812f8251: mov r10, r9
    r10 = v5969;

    // 0x1812f827b: add r13, r8
    r13 = v5780;

    // 0x1812f8284: mov r9, rbx
    r9 = v5295;

    // 0x1812f82ad: mov rbx, qword ptr [rbp - 0x20]
    rbx = v5061;

    // 0x1812f82b9: mov r11, rbx
    r11 = v6119;

    // 0x1812f82ca: xor r12, rdx
    r12 = v6139;

    // 0x1812f82d1: mov rcx, r12
    rcx = v6148;

    // 0x1812f82d8: mov rax, r12
    rax = v6148;

    // 0x1812f82f3: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v4344;

    // 0x1812f82fa: xor rdi, rsi
    rdi = v6188;

    // 0x1812f8301: mov rcx, rdi
    rcx = v6199;

    // 0x1812f8308: mov rdx, rdi
    rdx = v6199;

    // 0x1812f830f: shr rdx, cl
    rdx = v6214;

    // 0x1812f832d: mov r8, qword ptr [rbp - 0x78]
    r8 = v3881;

    // 0x1812f8331: xor r8, rsi
    r8 = v6253;

    // 0x1812f8338: mov rcx, r8
    rcx = v6264;

    // 0x1812f833f: mov r14, r8
    r14 = v6264;

    // 0x1812f8360: mov rbx, r10
    rbx = v6019;

    // 0x1812f8363: sub rbx, r13
    rbx = v6335;

    // 0x1812f837b: mov r12, r9
    r12 = v6058;

    // 0x1812f838f: sub r8, r10
    r8 = v6372;

    // 0x1812f8399: imul r8, rax
    r8 = v6374;

    // 0x1812f839d: mov rax, r14
    rax = v6327;

    // 0x1812f83a0: sub rax, r13
    rax = v6399;

    // 0x1812f83a3: sub rax, rbx
    rax = v6401;

    // 0x1812f83b3: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3306;

    // 0x1812f83ba: xor rsi, rdx
    rsi = v6425;

    // 0x1812f83c1: mov rcx, rsi
    rcx = v6436;

    // 0x1812f83c8: mov r9, rsi
    r9 = v6436;

    // 0x1812f83ee: imul rcx, r11
    rcx = v6467;

    // 0x1812f83f6: mov rax, r9
    rax = v6486;

    // 0x1812f83f9: sub rax, r13
    rax = v6519;

    // 0x1812f83fc: sub rax, rbx
    rax = v6521;

    // 0x1812f840f: mov r11, qword ptr [rbp - 0x48]
    r11 = v3287;

    // 0x1812f8413: mov r9, r11
    r9 = v6555;

    // 0x1812f8416: xor r9, rdx
    r9 = v6553;

    // 0x1812f841d: mov rcx, r9
    rcx = v6566;

    // 0x1812f8424: mov rsi, r9
    rsi = v6566;

    // 0x1812f843b: mov rdi, rcx
    rdi = v6597;

    // 0x1812f844f: mov r9, r11
    r9 = v6555;

    // 0x1812f8452: xor r9, rdx
    r9 = v6618;

    // 0x1812f8459: mov rcx, r9
    rcx = v6629;

    // 0x1812f8460: mov rax, r9
    rax = v6629;

    // 0x1812f8471: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3735;

    // 0x1812f8482: imul rdi, rcx
    rdi = v6605;

    // 0x1812f84a9: mov r9, r11
    r9 = v6555;

    // 0x1812f84ac: mov rdi, r11
    rdi = v6555;

    // 0x1812f84af: xor r9, rsi
    r9 = v6730;

    // 0x1812f84b6: mov rcx, r9
    rcx = v6743;

    // 0x1812f84bd: mov r11, r9
    r11 = v6743;

    // 0x1812f84e7: mov r9, rdi
    r9 = v6734;

    // 0x1812f84ea: mov r12, rdi
    r12 = v6734;

    // 0x1812f84f7: xor r9, rdi
    r9 = v6820;

    // 0x1812f84fe: mov rcx, r9
    rcx = v6829;

    // 0x1812f8505: mov r11, r9
    r11 = v6829;

    // 0x1812f852a: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v5297;

    // 0x1812f8553: mov r9, r12
    r9 = v6818;

    // 0x1812f8556: xor r9, rsi
    r9 = v6932;

    // 0x1812f855d: mov rcx, r9
    rcx = v6943;

    // 0x1812f8564: mov rdi, r9
    rdi = v6943;

    // 0x1812f857b: mov r11, qword ptr [rbp - 8]
    r11 = v3718;

    // 0x1812f857f: mov r12, r11
    r12 = v6981;

    // 0x1812f8582: xor r12, rdx
    r12 = v6979;

    // 0x1812f8589: mov rcx, r12
    rcx = v6992;

    // 0x1812f8590: mov r9, r12
    r9 = v6992;

    // 0x1812f85b2: xor r11, rax
    r11 = v7043;

    // 0x1812f85b9: mov rcx, r11
    rcx = v7052;

    // 0x1812f85c0: mov rsi, r11
    rsi = v7052;

    // 0x1812f85ff: mov rsi, qword ptr [rbp - 0x38]
    rsi = v5571;

    // 0x1812f8607: add rdx, rcx
    rdx = v7110;

    // 0x1812f860a: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v3653;

    // 0x1812f8611: mov rax, rcx
    rax = v7149;

    // 0x1812f8614: mov r11, rdx
    r11 = v7141;

    // 0x1812f8625: mov rdx, rdi
    rdx = v7025;

    // 0x1812f8628: sub rdx, r13
    rdx = v7193;

    // 0x1812f862b: sub rdx, rbx
    rdx = v7195;

    // 0x1812f8631: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6504;

    // 0x1812f8638: mov r9, qword ptr [rbp - 0x68]
    r9 = v6689;

    // 0x1812f864c: add r10, rcx
    r10 = v7149;

    // 0x1812f8665: mov rdi, qword ptr [rbp - 0x18]
    rdi = v6914;

    // 0x1812f866d: add rdx, rax
    rdx = v7283;

    // 0x1812f867e: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3666;

    // 0x1812f8685: imul rax, rcx
    rax = t1;

    // 0x1812f868d: add rax, rcx
    rax = v7318;

    // 0x1812f8690: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2673;

    // 0x1812f86a8: mov rdx, qword ptr [rbp - 0x90]
    rdx = v3692;

    // 0x1812f86af: imul rax, rdx
    rax = t2;

    // 0x1812f86b7: add rax, rdx
    rax = v7362;

    // 0x1812f86cb: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3705;

    // 0x1812f86d2: imul rax, rdx
    rax = t3;

    // 0x1812f86da: add rax, rdx
    rax = v7393;

    // 0x1812f86e4: mov rdx, qword ptr [rbp - 0x108]
    rdx = v5450;

    // 0x1812f86f2: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2943;

    // 0x1812f86f6: mov rax, rdi
    rax = v7431;

    // 0x1812f871a: mov rcx, rsi
    rcx = v7135;

    // 0x1812f8728: sub r15, rax
    r15 = v7469;

    // 0x1812f8738: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v5872;

    // 0x1812f875f: add r12, r15
    r12 = v7511;

    // 0x1812f876d: mov rcx, rsi
    rcx = v7495;

    // 0x1812f8770: mov rbx, qword ptr [rbp - 0x78]
    rbx = v6382;

    // 0x1812f8774: or rcx, rbx
    rcx = v7538;

    // 0x1812f8777: mov r10, qword ptr [rbp - 0x50]
    r10 = v3187;

    // 0x1812f877b: or rcx, r10
    rcx = v7540;

    // 0x1812f8785: or rcx, rdx
    rcx = v7556;

    // 0x1812f8788: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3287;

    // 0x1812f878f: imul rcx, rdx
    rcx = v7572;

    // 0x1812f8793: mov rsi, qword ptr [rbp - 0x70]
    rsi = v6890;

    // 0x1812f87a3: mov r11, qword ptr [rbp - 0x20]
    r11 = v6119;

    // 0x1812f87ab: add rcx, rsi
    rcx = v7620;

    // 0x1812f87b5: sub rdx, rsi
    rdx = v7602;

    // 0x1812f87c6: mov rsi, rdi
    rsi = v7431;

    // 0x1812f87d0: mov rcx, rsi
    rcx = v7673;

    // 0x1812f87d7: mov r8, rsi
    r8 = v7673;

    // 0x1812f87f2: mov rsi, rdi
    rsi = v7431;

    // 0x1812f87fc: mov rcx, rsi
    rcx = v7724;

    // 0x1812f87ff: mov rdi, rsi
    rdi = v7724;

    // 0x1812f8824: mov rsi, qword ptr [rbp - 8]
    rsi = v7141;

    // 0x1812f882b: sub rcx, r9
    rcx = v7782;

    // 0x1812f883b: add r13, rax
    r13 = v7465;

    // 0x1812f883e: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6019;

    // 0x1812f8842: sub rcx, r13
    rcx = v7816;

    // 0x1812f8852: mov rax, r10
    rax = v7547;

    // 0x1812f886f: sub r10, rdx
    r10 = v7866;

    // 0x1812f8872: mov rdx, rbx
    rdx = v7538;

    // 0x1812f8875: imul r10, rbx
    r10 = v7868;

    // 0x1812f8879: sub r14, r13
    r14 = v6327;

    // 0x1812f887c: sub r14, rcx
    r14 = v7882;

    // 0x1812f8893: mov rcx, r11
    rcx = v7618;

    // 0x1812f8896: imul rbx, r11
    rbx = v7908;

    // 0x1812f889a: sub r15, r12
    r15 = v7507;

    // 0x1812f88a5: sub r15, rax
    r15 = v7926;

    // 0x1812f88b2: lea rax, [r15 + r11]
    rax = v7957;

    // 0x1812f88b6: imul rax, rdx
    rax = v7959;

    // 0x1812f88ce: mov rax, rcx
    rax = v7920;

    // 0x1812f88d1: imul r12, rcx
    r12 = v7986;

    // 0x1812f88e9: sub rcx, r9
    rcx = v8016;

    // 0x1812f88ec: sub rcx, r8
    rcx = v8024;

    // 0x1812f88fc: imul rdi, rax
    rdi = v8042;

    // 0x1812f890a: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v3306;

    // 0x1812f8911: mov rax, rsi
    rax = v8056;

    // 0x1812f8914: xor rax, rcx
    rax = v8054;

    // 0x1812f891b: mov rcx, rax
    rcx = v8067;

    // 0x1812f8922: mov rdx, rax
    rdx = v8067;

    // 0x1812f8939: xor rsi, r14
    rsi = v8103;

    // 0x1812f8940: mov rcx, rsi
    rcx = v8112;

    // 0x1812f8947: mov rax, rsi
    rax = v8112;

    // 0x1812f897a: sub rcx, r9
    rcx = v8174;

    // 0x1812f897d: sub rcx, r8
    rcx = v8182;

    // 0x1812f8990: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6486;

    // 0x1812f8994: sub rcx, r13
    rcx = v8216;

    // 0x1812f8997: sub rcx, qword ptr [rbp - 0x28]
    rcx = v8218;

    // 0x1812f89a1: mov rdx, rcx
    rdx = v8242;

    // 0x1812f89b1: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v6671;

    // 0x1812f89bc: imul rcx, rdx
    rcx = v8254;

    // 0x1812f89c6: imul r11, rdx
    r11 = v8280;

    // 0x1812f89ca: mov r13, qword ptr [rbp - 0x18]
    r13 = v6914;

    // 0x1812f89ce: or rdx, r13
    rdx = v8262;

    // 0x1812f89d1: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7643;

    // 0x1812f89d9: add rsi, qword ptr [rbp - 0x98]
    rsi = v7624;

    // 0x1812f89e0: mov r14, qword ptr [rbp - 0xc0]
    r14 = v2673;

    // 0x1812f89ee: mov rdx, qword ptr [rbp - 0x60]
    rdx = v7174;

    // 0x1812f89f2: sub rdx, r9
    rdx = v8328;

    // 0x1812f89f5: sub rdx, r8
    rdx = v8330;

    // 0x1812f89fb: sub rdx, rax
    rdx = v8346;

    // 0x1812f89fe: mov rsi, rdx
    rsi = v8354;

    // 0x1812f8a0e: add r9, qword ptr [rbp - 8]
    r9 = v7141;

    // 0x1812f8a12: add r9, r8
    r9 = v8374;

    // 0x1812f8a18: add r9, rax
    r9 = v8390;

    // 0x1812f8a2c: add rax, rdx
    rax = v8408;

    // 0x1812f8a36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3679;

    // 0x1812f8a3d: mov rax, qword ptr [rbp - 0xc8]
    rax = v3653;

    // 0x1812f8a47: add rax, qword ptr [rbp - 0x88]
    rax = v8443;

    // 0x1812f8a54: mov rsi, rax
    rsi = v8467;

    // 0x1812f8a91: add rax, rdx
    rax = v8439;

    // 0x1812f8a94: add rax, qword ptr [rbp - 0x90]
    rax = v8534;

    // 0x1812f8a9b: add rax, qword ptr [rbp - 0x50]
    rax = v8542;

    // 0x1812f8aa9: add rax, rcx
    rax = v8574;

    // 0x1812f8abd: mov r12, r14
    r12 = v8315;

    // 0x1812f8ac7: pop rbp
    rbp = v2057;

    // 0x180392d36: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v8487;

    // 0x180392d3e: mov rax, qword ptr [r12 + 0x198]
    rax = v8420;

    // 0x18009d61d: mov rax, qword ptr [r12]
    rax = v7297;

    // 0x18090f154: mov rbp, rsp
    rbp = v8705;

    // 0x18090f15e: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2398;

    // 0x18090f166: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8307;

    // 0x18090f16e: mov r14, qword ptr [r12 + 0x1a0]
    r14 = v8666;

    // 0x18090f197: mov rdi, rcx
    rdi = v8729;

    // 0x18090f19a: mov r8, rcx
    r8 = v8729;

    // 0x18090f19d: xor rdi, r10
    rdi = v8744;

    // 0x18090f1a4: mov rcx, rdi
    rcx = v8757;

    // 0x18090f1ab: mov r9, rdi
    r9 = v8757;

    // 0x18090f1cc: mov rbx, r8
    rbx = v8748;

    // 0x18090f1cf: mov r15, r8
    r15 = v8748;

    // 0x18090f1d2: xor rbx, r11
    rbx = v8803;

    // 0x18090f1d9: mov rcx, rbx
    rcx = v8816;

    // 0x18090f1e0: mov rdi, rbx
    rdi = v8816;

    // 0x18090f216: mov r11, r15
    r11 = v8807;

    // 0x18090f21d: xor r11, r9
    r11 = v8886;

    // 0x18090f224: mov rcx, r11
    rcx = v8908;

    // 0x18090f22b: mov rbx, r11
    rbx = v8908;

    // 0x18090f24e: or rcx, r10
    rcx = v8879;

    // 0x18090f25e: mov r10, r15
    r10 = v8807;

    // 0x18090f261: xor r10, r9
    r10 = v8980;

    // 0x18090f268: mov rcx, r10
    rcx = v8991;

    // 0x18090f26f: mov r11, r10
    r11 = v8991;

    // 0x18090f29e: imul r8, rcx
    r8 = v8847;

    // 0x18090f2c5: mov r15, r14
    r15 = v8731;

    // 0x18090f2dd: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x18090f2e9: imul rsi, r9
    rsi = v9161;

    // 0x18090f316: mov rsi, rdx
    rsi = v9148;

    // 0x18090f31c: mov rdx, rsi
    rdx = v9228;

    // 0x18090f330: mov r8, qword ptr [r12 + 0x38]
    r8 = v7328;

    // 0x18090f335: add r8, rdx
    r8 = t4;

    // 0x18090f35d: mov rdx, qword ptr [r12 + 0x78]
    rdx = v2048;

    // 0x18090f362: add rdx, rsi
    rdx = t5;

    // 0x18090f37b: mov r9, rsi
    r9 = v9349;

    // 0x18090f3a8: mov rdx, qword ptr [r12]
    rdx = v8645;

    // 0x18090f3b3: mov rdx, qword ptr [r12 + 8]
    rdx = v2059;

    // 0x18090f3bc: mov rdx, qword ptr [r12 + 0x80]
    rdx = v7372;

    // 0x18090f3cb: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2247;

    // 0x18090f3e1: mov r9, qword ptr [r12 + 0x198]
    r9 = v8626;

    // 0x18090f418: mov r8, r10
    r8 = v9122;

    // 0x18090f421: imul r8, rax
    r8 = v9540;

    // 0x18090f42f: mov rcx, r9
    rcx = v9476;

    // 0x18090f43c: mov rax, r9
    rax = v9476;

    // 0x18090f453: mov rbx, r9
    rbx = v9476;

    // 0x18090f456: mov r14, r9
    r14 = v9476;

    // 0x18090f459: xor rbx, r11
    rbx = v9599;

    // 0x18090f460: mov rcx, rbx
    rcx = v9612;

    // 0x18090f467: mov r9, rbx
    r9 = v9612;

    // 0x18090f475: or rax, rdx
    rax = v9567;

    // 0x18090f489: mov rbx, r14
    rbx = v9603;

    // 0x18090f48c: xor rbx, r11
    rbx = v9666;

    // 0x18090f493: mov rcx, rbx
    rcx = v9677;

    // 0x18090f49a: mov r12, rbx
    r12 = v9677;

    // 0x18090f4a1: shr r12, cl
    r12 = v9692;

    // 0x18090f4b8: mov rbx, r14
    rbx = v9603;

    // 0x18090f4bb: mov rdx, r14
    rdx = v9603;

    // 0x18090f4c2: xor rbx, r11
    rbx = v9724;

    // 0x18090f4c9: mov rcx, rbx
    rcx = v9748;

    // 0x18090f4d0: mov r14, rbx
    r14 = v9748;

    // 0x18090f506: or r9, rcx
    r9 = v9779;

    // 0x18090f516: mov r11, rdx
    r11 = v9728;

    // 0x18090f519: xor r11, r9
    r11 = v9845;

    // 0x18090f520: mov rcx, r11
    rcx = v9856;

    // 0x18090f527: mov r14, r11
    r14 = v9856;

    // 0x18090f556: mov r10, rcx
    r10 = v9919;

    // 0x18090f567: mov r8, qword ptr [rbp - 0x80]
    r8 = v8807;

    // 0x18090f56b: xor r8, rsi
    r8 = v9939;

    // 0x18090f572: mov rcx, r8
    rcx = v9950;

    // 0x18090f579: mov r9, r8
    r9 = v9950;

    // 0x18090f583: imul r13, r10
    r13 = v9813;

    // 0x18090f59b: mov r8, rdx
    r8 = v9913;

    // 0x18090f5a5: mov rcx, r8
    rcx = v10013;

    // 0x18090f5ac: mov rsi, r8
    rsi = v10013;

    // 0x18090f5d1: mov r8, rdx
    r8 = v9913;

    // 0x18090f5db: mov rcx, r8
    rcx = v10082;

    // 0x18090f5e2: mov rax, r8
    rax = v10082;

    // 0x18090f60d: mov rdi, rdx
    rdi = v9913;

    // 0x18090f617: mov rcx, rdi
    rcx = v10149;

    // 0x18090f61e: mov r11, rdi
    r11 = v10149;

    // 0x18090f63f: imul r13, qword ptr [rbp - 0x10]
    r13 = v9983;

    // 0x18090f667: imul rsi, qword ptr [rbp - 0x50]
    rsi = v10246;

    // 0x18090f66c: mov r10, qword ptr [rbp - 0x18]
    r10 = v9109;

    // 0x18090f676: mov r13, r15
    r13 = v9107;

    // 0x18090f691: imul rdi, r9
    rdi = v10273;

    // 0x18090f6a5: mov r11, rdx
    r11 = v9913;

    // 0x18090f6af: mov rcx, r11
    rcx = v10318;

    // 0x18090f6b6: mov r14, r11
    r14 = v10318;

    // 0x18090f6f8: mov r11, rdx
    r11 = v9913;

    // 0x18090f702: mov rcx, r11
    rcx = v10417;

    // 0x18090f709: mov r9, r11
    r9 = v10417;

    // 0x18090f727: mov rax, r9
    rax = v10457;

    // 0x18090f744: mov r11, rdx
    r11 = v9913;

    // 0x18090f74e: mov rcx, r11
    rcx = v10514;

    // 0x18090f755: mov rax, r11
    rax = v10514;

    // 0x18090f769: mov r14, rdx
    r14 = v9913;

    // 0x18090f773: mov rcx, r14
    rcx = v10554;

    // 0x18090f77a: mov r15, r14
    r15 = v10554;

    // 0x18090f7ac: mov rbx, rdx
    rbx = v9913;

    // 0x18090f7b6: mov rcx, rbx
    rcx = v10632;

    // 0x18090f7bd: mov r14, rbx
    r14 = v10632;

    // 0x18090f7f5: mov r10, rdx
    r10 = v9913;

    // 0x18090f806: mov rcx, r10
    rcx = v10730;

    // 0x18090f80d: mov r11, r10
    r11 = v10730;

    // 0x18090f834: mov r8, rsi
    r8 = v10794;

    // 0x18090f848: mov rcx, rdx
    rcx = v10807;

    // 0x18090f84f: mov r11, rdx
    r11 = v10807;

    // 0x18090f86d: add r9, rdi
    r9 = v10475;

    // 0x18090f88a: mov rdx, qword ptr [rbp - 0x70]
    rdx = v9603;

    // 0x18090f88e: mov rsi, rdx
    rsi = v10902;

    // 0x18090f891: xor rsi, rax
    rsi = v10900;

    // 0x18090f898: mov rcx, rsi
    rcx = v10913;

    // 0x18090f89f: mov rdi, rsi
    rdi = v10913;

    // 0x18090f8be: mov rax, r13
    rax = v10269;

    // 0x18090f8c5: mov r10, qword ptr [rbp - 0x10]
    r10 = v9516;

    // 0x18090f8d0: lea r11, [r9 + r14]
    r11 = v10874;

    // 0x18090f8e8: imul r8, rax
    r8 = v11012;

    // 0x18090f8ec: mov rax, rdi
    rax = v10953;

    // 0x18090f8f2: sub rax, r14
    rax = v11039;

    // 0x18090f902: mov rbx, rdx
    rbx = v10902;

    // 0x18090f905: xor rbx, rdi
    rbx = v11063;

    // 0x18090f90c: mov rcx, rbx
    rcx = v11074;

    // 0x18090f913: mov r12, rbx
    r12 = v11074;

    // 0x18090f91a: shr r12, cl
    r12 = v11089;

    // 0x18090f93b: mov rax, rdx
    rax = v10902;

    // 0x18090f93e: mov rbx, rdx
    rbx = v10902;

    // 0x18090f941: xor rbx, rdi
    rbx = v11124;

    // 0x18090f948: mov rcx, rbx
    rcx = v11137;

    // 0x18090f94f: mov rdx, rbx
    rdx = v11137;

    // 0x18090f956: shr rdx, cl
    rdx = v11152;

    // 0x18090f960: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9919;

    // 0x18090f967: mov r9, r10
    r9 = v10988;

    // 0x18090f991: mov r15, rax
    r15 = v11126;

    // 0x18090f994: mov r10, rax
    r10 = v11126;

    // 0x18090f997: xor r15, rdi
    r15 = v11229;

    // 0x18090f99e: mov rcx, r15
    rcx = v11242;

    // 0x18090f9a5: mov r12, r15
    r12 = v11242;

    // 0x18090f9d9: xor rax, r15
    rax = v11315;

    // 0x18090f9e0: mov rcx, rax
    rcx = v11324;

    // 0x18090f9e7: mov r12, rax
    r12 = v11324;

    // 0x18090f9f5: mov r9, qword ptr [rbp - 0x20]
    r9 = v10205;

    // 0x18090fa24: mov r9, rax
    r9 = v11405;

    // 0x18090fa35: mov rdi, r10
    rdi = v11233;

    // 0x18090fa38: xor rdi, rax
    rdi = v11425;

    // 0x18090fa3f: mov rcx, rdi
    rcx = v11436;

    // 0x18090fa46: mov r10, rdi
    r10 = v11436;

    // 0x18090fa5e: mov rcx, r10
    rcx = v11476;

    // 0x18090fa65: sub rcx, r14
    rcx = v11496;

    // 0x18090fa6b: sub rcx, rsi
    rcx = v11512;

    // 0x18090fa85: add r11, rsi
    r11 = v11546;

    // 0x18090fa92: mov r8, qword ptr [rbp - 0x90]
    r8 = v9913;

    // 0x18090fa99: mov rdi, r8
    rdi = v11564;

    // 0x18090faa3: mov rcx, rdi
    rcx = v11575;

    // 0x18090faaa: mov rsi, rdi
    rsi = v11575;

    // 0x18090fab8: add r11, rax
    r11 = v11554;

    // 0x18090fad0: mov rdi, r8
    rdi = v11564;

    // 0x18090fada: mov rcx, rdi
    rcx = v11649;

    // 0x18090fae1: mov rdx, rdi
    rdx = v11649;

    // 0x18090fb0f: mov rsi, r9
    rsi = v11707;

    // 0x18090fb12: mov r12, qword ptr [rbp - 0x28]
    r12 = v9426;

    // 0x18090fb16: and rsi, r12
    rsi = t6;

    // 0x18090fb19: add rsi, rsi
    rsi = t7;

    // 0x18090fb1c: lea rax, [r9 + r12]
    rax = t8;

    // 0x18090fb20: mov rcx, rax
    rcx = v11734;

    // 0x18090fb23: sub rax, rsi
    rax = t9;

    // 0x18090fb26: mov rsi, qword ptr [rbp - 0x68]
    rsi = v10269;

    // 0x18090fb3b: mov r15, qword ptr [rbp - 0xa8]
    r15 = v9270;

    // 0x18090fb42: add r15, r10
    r15 = t10;

    // 0x18090fb4c: or rdi, qword ptr [rbp - 0x48]
    rdi = v10388;

    // 0x18090fb50: mov rsi, rdi
    rsi = v11778;

    // 0x18090fb57: mov r13, r12
    r13 = v11717;

    // 0x18090fb64: and r13, r11
    r13 = t11;

    // 0x18090fb67: and rcx, r11
    rcx = t12;

    // 0x18090fb6a: mov r14, r12
    r14 = v11717;

    // 0x18090fb6d: shr r14, 0x2a
    r14 = t13;

    // 0x18090fb71: mov r8, r9
    r8 = v11707;

    // 0x18090fb78: shr r12, 0x29
    r12 = t14;

    // 0x18090fb80: and r9d, r12d
    r9 = t15;

    // 0x18090fb86: adc r8d, r14d
    r8 = t16;

    // 0x18090fb89: and rax, r11
    rax = t17;

    // 0x18090fb8f: sbb r8d, r9d
    r8 = t18;

    // 0x18090fb92: shl r8, 0x2a
    r8 = t19;

    // 0x18090fb96: add r8, rax
    r8 = t20;

    // 0x18090fb99: mov rax, qword ptr [rbp - 0xb0]
    rax = v9249;

    // 0x18090fba0: sub rax, rsi
    rax = v11905;

    // 0x18090fba3: add r8, rax
    r8 = t21;

    // 0x18090fba6: add r8, r10
    r8 = t22;

    // 0x18090fba9: sub r15, rsi
    r15 = v11761;

    // 0x18090fbac: mov r11, qword ptr [rbp - 0x78]
    r11 = v9148;

    // 0x18090fbb0: mov rax, qword ptr [rbp - 0xb8]
    rax = v9208;

    // 0x18090fbba: add rax, rsi
    rax = v11943;

    // 0x18090fbbd: mov rbx, qword ptr [rbp - 0x60]
    rbx = v10838;

    // 0x18090fbc5: sub r15, r8
    r15 = v11931;

    // 0x18090fbc8: add rax, r8
    rax = v11951;

    // 0x18090fbd8: mov r10, qword ptr [rbp - 0x30]
    r10 = v11179;

    // 0x18090fbe4: or r10, qword ptr [rbp - 0x20]
    r10 = v11993;

    // 0x18090fbe8: imul r15, r10
    r15 = v11965;

    // 0x18090fbec: add r8, r15
    r8 = t23;

    // 0x18090fc13: mov r13, qword ptr [rbp - 0xd0]
    r13 = v9330;

    // 0x18090fc1a: add r13, rax
    r13 = t24;

    // 0x18090fc1d: mov rcx, rdi
    rcx = v11778;

    // 0x18090fc24: mov r15, r9
    r15 = v12041;

    // 0x18090fc34: mov rax, qword ptr [rbp - 0xc0]
    rax = v9349;

    // 0x18090fc67: sub rax, rcx
    rax = v12118;

    // 0x18090fc6d: sub r13, rcx
    r13 = v12053;

    // 0x18090fc70: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v9291;

    // 0x18090fc7a: add rsi, rcx
    rsi = v12169;

    // 0x18090fc81: sub r13, r9
    r13 = v12159;

    // 0x18090fc84: add rsi, r9
    rsi = v12177;

    // 0x18090fc94: imul r13, r10
    r13 = v12189;

    // 0x18090fc98: add rcx, r13
    rcx = t25;

    // 0x18090fca5: mov r11, qword ptr [rbp - 0x28]
    r11 = v9426;

    // 0x18090fca9: mov r9, r11
    r9 = v12229;

    // 0x18090fcac: and r9, rsi
    r9 = t26;

    // 0x18090fcaf: add r9, r9
    r9 = t27;

    // 0x18090fcb2: add r11, rsi
    r11 = t28;

    // 0x18090fcb5: mov r15, r11
    r15 = v12248;

    // 0x18090fcb8: sub r11, r9
    r11 = t29;

    // 0x18090fcc5: and r15, rax
    r15 = t30;

    // 0x18090fcc8: and r11, rax
    r11 = t31;

    // 0x18090fccb: and r12d, 0x49ef0
    r12 = t32;

    // 0x18090fcd8: seta r13b
    r13 = t33;

    // 0x18090fcdc: or r13d, r12d
    r13 = t34;

    // 0x18090fcec: mov rax, qword ptr [rbp - 0x38]
    rax = v11608;

    // 0x18090fcfc: mov rax, qword ptr [rbp - 0x98]
    rax = v8608;

    // 0x18090fd0a: adc r14d, 0
    r14 = t35;

    // 0x18090fd12: sub r14d, r13d
    r14 = t36;

    // 0x18090fd15: add r14d, 0x24f78
    r14 = t37;

    // 0x18090fd1c: shl r14, 0x2a
    r14 = t38;

    // 0x18090fd20: or r14, r11
    r14 = t39;

    // 0x18090fd29: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v9439;

    // 0x18090fd30: mov rcx, rsi
    rcx = v12431;

    // 0x18090fd33: and rsi, 0xffffffffffffff00
    rsi = t40;

    // 0x18090fd3d: sub rsi, r14
    rsi = t41;

    // 0x18090fd40: add rsi, rdx
    rsi = t42;

    // 0x18090fd43: sub rcx, r14
    rcx = t43;

    // 0x18090fd4a: lea rdx, [rdi + r14]
    rdx = v12409;

    // 0x18090fd4e: sub rsi, rdi
    rsi = v12452;

    // 0x18090fd51: sub rcx, rdi
    rcx = v12460;

    // 0x18090fd58: add rdx, rsi
    rdx = v12472;

    // 0x18090fd5b: sub rcx, rsi
    rcx = v12482;

    // 0x18090fd5e: imul rcx, r10
    rcx = v12502;

    // 0x18090fd62: add rcx, rdx
    rcx = t44;

    // 0x18090fd6c: mov r10, rax
    r10 = v12340;

    // 0x18090fd6f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v8807;

    // 0x18090fd73: mov rax, qword ptr [rbp - 0x108]
    rax = v9452;

    // 0x18090fd7a: sub rax, rsi
    rax = v12537;

    // 0x18090fd87: mov r8, qword ptr [rbp - 0x50]
    r8 = v9052;

    // 0x18090fd8b: imul rdx, r8
    rdx = v12547;

    // 0x18090fd9c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10281;

    // 0x18090fda3: imul r12, rcx
    r12 = v12557;

    // 0x18090fda7: or rcx, r8
    rcx = v12565;

    // 0x18090fdaa: mov r11, qword ptr [rbp - 0x20]
    r11 = v11405;

    // 0x18090fdae: or rcx, r11
    rcx = v12571;

    // 0x18090fdb5: mov r14, qword ptr [rbp - 0x48]
    r14 = v10388;

    // 0x18090fdb9: or rcx, r14
    rcx = v12587;

    // 0x18090fdbc: or rcx, rbx
    rcx = v12596;

    // 0x18090fdbf: imul rcx, rax
    rcx = v12539;

    // 0x18090fdc3: add rcx, rsi
    rcx = v12610;

    // 0x18090fdcd: mov r9, r10
    r9 = v12533;

    // 0x18090fdda: mov rax, qword ptr [rbp - 0x68]
    rax = v10269;

    // 0x18090fdee: imul rdi, r8
    rdi = v12648;

    // 0x18090fe13: mov rbx, r14
    rbx = v12594;

    // 0x18090fe19: sub r10, r8
    r10 = v12693;

    // 0x18090fe26: mov rax, qword ptr [rbp - 0x70]
    rax = v9603;

    // 0x18090fe2a: mov r15, rax
    r15 = v12711;

    // 0x18090fe2d: xor r15, r14
    r15 = v12709;

    // 0x18090fe34: mov rcx, r15
    rcx = v12722;

    // 0x18090fe3b: mov r13, r15
    r13 = v12722;

    // 0x18090fe63: mov r14, rax
    r14 = v12711;

    // 0x18090fe66: xor r14, r10
    r14 = v12772;

    // 0x18090fe6d: mov rcx, r14
    rcx = v12783;

    // 0x18090fe74: mov r15, r14
    r15 = v12783;

    // 0x18090fe95: mov r15, qword ptr [rbp - 0x18]
    r15 = v11020;

    // 0x18090fe99: imul rsi, r15
    rsi = v12753;

    // 0x18090fea0: sub rcx, r8
    rcx = v12845;

    // 0x18090feb3: mov r13, qword ptr [rbp - 0x30]
    r13 = v11179;

    // 0x18090febe: sub rax, r8
    rax = v12885;

    // 0x18090fec4: sub rax, r10
    rax = v12901;

    // 0x18090fed4: add r8, rdi
    r8 = v12660;

    // 0x18090feda: add r8, r10
    r8 = v12935;

    // 0x18090feea: mov r14, r11
    r14 = v12578;

    // 0x18090fef1: add rsi, rcx
    rsi = v12953;

    // 0x18090fef4: mov r11, r9
    r11 = v12633;

    // 0x18090fefe: mov r10, qword ptr [rbp - 0x78]
    r10 = v9148;

    // 0x18090ff02: mov rax, qword ptr [rbp - 0x100]
    rax = v10042;

    // 0x18090ff19: mov r9, qword ptr [rbp - 0x50]
    r9 = v9052;

    // 0x18090ff1d: imul rcx, r9
    rcx = v13002;

    // 0x18090ff21: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9228;

    // 0x18090ff43: add rsi, rcx
    rsi = v13012;

    // 0x18090ff50: imul rcx, r15
    rcx = v13058;

    // 0x18090ff54: mov rax, qword ptr [rbp - 0xa0]
    rax = v10953;

    // 0x18090ff72: mov rax, qword ptr [rbp - 0x40]
    rax = v11476;

    // 0x18090ff7f: sub rax, rdi
    rax = v13120;

    // 0x18090ff8f: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9413;

    // 0x18090ff9f: add rbx, rdi
    rbx = v13164;

    // 0x18090ffb3: add rcx, r8
    rcx = v13182;

    // 0x18090ffc7: imul rax, r9
    rax = v13213;

    // 0x18090ffe1: sub rdx, rsi
    rdx = v13219;

    // 0x18090fff6: sub rdx, rdi
    rdx = v13235;

    // 0x180910006: imul r8, qword ptr [rbp - 0x10]
    r8 = v13267;

    // 0x18091001b: add rax, rsi
    rax = v13307;

    // 0x18091001e: add rax, rdi
    rax = v13315;

    // 0x180910024: add rax, rdx
    rax = v13331;

    // 0x180910027: mov rcx, rax
    rcx = v13339;

    // 0x18091003b: mov r12, r11
    r12 = v12975;

    // 0x180910045: pop rbp
    rbp = v8622;

    // 0x1803f9212: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v13194;

    // 0x1803f921a: mov rax, qword ptr [r12 + 0x198]
    rax = v12967;

    // 0x1800e25fd: mov rax, qword ptr [r12]
    rax = v12327;

    // 0x180d4387b: mov rbp, rsp
    rbp = v13464;

    // 0x180d43885: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x180d4388a: mov r10, qword ptr [r12 + 0x1a0]
    r10 = v13425;

    // 0x180d438c4: mov r11, rsi
    r11 = v13535;

    // 0x180d438cb: mov r8, qword ptr [r12 + 0x198]
    r8 = v13385;

    // 0x180d438ed: or rsi, rbx
    rsi = v13569;

    // 0x180d438fa: mov rdi, r13
    rdi = v13597;

    // 0x180d4390d: imul rcx, rsi
    rcx = v13611;

    // 0x180d43927: mov r15, rsi
    r15 = v13648;

    // 0x180d4392e: mov rdi, r8
    rdi = v13550;

    // 0x180d43954: mov rax, qword ptr [r12]
    rax = v13404;

    // 0x180d4395f: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180d43968: mov rax, qword ptr [r12 + 0x38]
    rax = v12022;

    // 0x180d43974: mov rax, qword ptr [r12 + 0x78]
    rax = v12219;

    // 0x180d43980: mov rax, qword ptr [r12 + 0x80]
    rax = v12514;

    // 0x180d43996: mov r14, qword ptr [r12 + 0xa0]
    r14 = v2055;

    // 0x180d4399e: mov r8, qword ptr [r12 + 0xb8]
    r8 = v2054;

    // 0x180d439ad: mov rax, qword ptr [r12 + 0xc0]
    rax = v2398;

    // 0x180d439bc: mov r8, qword ptr [r12 + 0xc8]
    r8 = v2051;

    // 0x180d439c8: mov r8, qword ptr [r12 + 0xf0]
    r8 = v12614;

    // 0x180d439e6: mov r8, qword ptr [r12 + 0x120]
    r8 = v7403;

    // 0x180d439f5: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x180d43a04: mov r8, qword ptr [r12 + 0x170]
    r8 = v8307;

    // 0x180d43a10: mov r8, qword ptr [r12 + 0x178]
    r8 = v2057;

    // 0x180d43a26: mov rcx, qword ptr [r9 + rcx]
    rcx = v9249;

    // 0x180d43a38: add rsi, rdi
    rsi = v13927;

    // 0x180d43a3b: imul rsi, r15
    rsi = v13935;

    // 0x180d43a53: mov rcx, rdx
    rcx = v13486;

    // 0x180d43a70: add r9, rsi
    r9 = v13943;

    // 0x180d43aa1: mov rsi, rax
    rsi = v13801;

    // 0x180d43bea: mov rbx, qword ptr [rbp - 0x50]
    rbx = v13879;

    // 0x180d43bee: mov r10, rbx
    r10 = v14427;

    // 0x180d43bf1: xor r10, rsi
    r10 = v14425;

    // 0x180d43bf8: mov rcx, r10
    rcx = v14438;

    // 0x180d43bff: mov rdi, r10
    rdi = v14438;

    // 0x180d43c13: mov r12, rbx
    r12 = v14427;

    // 0x180d43c16: xor r12, r11
    r12 = v14467;

    // 0x180d43c1d: mov rcx, r12
    rcx = v14478;

    // 0x180d43c24: mov rdx, r12
    rdx = v14478;

    // 0x180d43c56: mov r10, rbx
    r10 = v14427;

    // 0x180d43c59: xor r10, rdi
    r10 = v14546;

    // 0x180d43c60: mov rcx, r10
    rcx = v14557;

    // 0x180d43c67: mov r11, r10
    r11 = v14557;

    // 0x180d43c92: mov r11, rbx
    r11 = v14427;

    // 0x180d43c95: xor r11, rdi
    r11 = v14613;

    // 0x180d43c9c: mov rcx, r11
    rcx = v14624;

    // 0x180d43ca3: mov r12, r11
    r12 = v14624;

    // 0x180d43cc4: mov r11, qword ptr [rbp - 0x30]
    r11 = v13516;

    // 0x180d43cc8: mov rsi, qword ptr [rbp - 0x28]
    rsi = v14132;

    // 0x180d43cd8: mov rax, qword ptr [rbp - 0x20]
    rax = v14224;

    // 0x180d43ce4: mov rax, qword ptr [rbp - 0x18]
    rax = v14262;

    // 0x180d43cf0: mov rax, qword ptr [rbp - 0x10]
    rax = v14300;

    // 0x180d43cfc: mov rax, qword ptr [rbp - 8]
    rax = v14338;

    // 0x180d43d12: mov r14, qword ptr [rbp - 0x38]
    r14 = v13488;

    // 0x180d43d69: mov rax, rbx
    rax = v14427;

    // 0x180d43d6c: xor rax, r10
    rax = v14871;

    // 0x180d43d73: mov rcx, rax
    rcx = v14882;

    // 0x180d43d7a: mov r12, rax
    r12 = v14882;

    // 0x180d43d9d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13788;

    // 0x180d43da8: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v13866;

    // 0x180d43db3: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v13840;

    // 0x180d43dce: mov r12, qword ptr [rbp - 0xe0]
    r12 = v13550;

    // 0x180d43dd5: mov rdx, r12
    rdx = v14996;

    // 0x180d43dd8: xor rdx, r11
    rdx = v14994;

    // 0x180d43ddf: mov rcx, rdx
    rcx = v15007;

    // 0x180d43de6: mov rax, rdx
    rax = v15007;

    // 0x180d43dfd: mov r8, r12
    r8 = v14996;

    // 0x180d43e00: xor r8, rdx
    r8 = v15043;

    // 0x180d43e07: mov rcx, r8
    rcx = v15054;

    // 0x180d43e0e: mov r9, r8
    r9 = v15054;

    // 0x180d43e30: mov r8, r12
    r8 = v14996;

    // 0x180d43e33: xor r8, rdx
    r8 = v15105;

    // 0x180d43e3a: mov rcx, r8
    rcx = v15116;

    // 0x180d43e41: mov r11, r8
    r11 = v15116;

    // 0x180d43e77: mov r15, qword ptr [rbp - 0x48]
    r15 = v13648;

    // 0x180d43e8b: sub rax, r13
    rax = v15207;

    // 0x180d43e98: imul rax, rdx
    rax = v15209;

    // 0x180d43eb3: mov r11, r12
    r11 = v14996;

    // 0x180d43eb6: xor r11, r8
    r11 = v15254;

    // 0x180d43ebd: mov rcx, r11
    rcx = v15265;

    // 0x180d43ec4: mov rbx, r11
    rbx = v15265;

    // 0x180d43ece: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13853;

    // 0x180d43ed5: mov r14, qword ptr [rbp - 0x20]
    r14 = v14698;

    // 0x180d43f12: mov r8, r12
    r8 = v14996;

    // 0x180d43f15: xor r8, rdx
    r8 = v15373;

    // 0x180d43f1c: mov rcx, r8
    rcx = v15384;

    // 0x180d43f23: mov r11, r8
    r11 = v15384;

    // 0x180d43f37: add rax, r13
    rax = v15230;

    // 0x180d43f41: mov rcx, r11
    rcx = v15424;

    // 0x180d43f5e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v13723;

    // 0x180d43f62: mov rdx, rbx
    rdx = v15472;

    // 0x180d43f65: xor rdx, r14
    rdx = t45;

    // 0x180d43f68: imul rdx, r14
    rdx = t46;

    // 0x180d43f6c: mov rcx, rdx
    rcx = v15483;

    // 0x180d43f6f: shr rcx, 0x3c
    rcx = t47;

    // 0x180d43f73: mov rsi, rdx
    rsi = v15483;

    // 0x180d43f76: shr rsi, 0x20
    rsi = t48;

    // 0x180d43f7a: shr rsi, cl
    rsi = t49;

    // 0x180d43f7d: xor rsi, rdx
    rsi = t50;

    // 0x180d43f8a: mov r11, rbx
    r11 = v15472;

    // 0x180d43f8d: xor r11, r9
    r11 = t51;

    // 0x180d43f90: imul r11, r9
    r11 = t52;

    // 0x180d43f94: mov rcx, r11
    rcx = v15530;

    // 0x180d43f97: shr rcx, 0x3c
    rcx = t53;

    // 0x180d43f9b: mov r12, r11
    r12 = v15530;

    // 0x180d43f9e: shr r12, 0x20
    r12 = t54;

    // 0x180d43fa2: shr r12, cl
    r12 = t55;

    // 0x180d43fa5: imul rsi, r14
    rsi = t56;

    // 0x180d43fa9: mov rdx, rbx
    rdx = v15472;

    // 0x180d43fac: mov r14, rbx
    r14 = v15472;

    // 0x180d43faf: xor rdx, r10
    rdx = t57;

    // 0x180d43fb2: imul rdx, r10
    rdx = t58;

    // 0x180d43fb6: mov rcx, rdx
    rcx = v15574;

    // 0x180d43fb9: shr rcx, 0x3c
    rcx = t59;

    // 0x180d43fbd: mov rbx, rdx
    rbx = v15574;

    // 0x180d43fc0: shr rbx, 0x20
    rbx = t60;

    // 0x180d43fc4: shr rbx, cl
    rbx = t61;

    // 0x180d43fc7: xor r12, r11
    r12 = t62;

    // 0x180d43fca: imul r12, r9
    r12 = t63;

    // 0x180d43fce: xor rbx, rdx
    rbx = t64;

    // 0x180d43fd1: imul rbx, r10
    rbx = t65;

    // 0x180d43fd5: xor rbx, rsi
    rbx = t66;

    // 0x180d43fe2: xor r11, rbx
    r11 = t67;

    // 0x180d43fef: mov r9, r14
    r9 = v15565;

    // 0x180d43ff2: xor r9, rdx
    r9 = t68;

    // 0x180d43ff5: imul r9, rdx
    r9 = t69;

    // 0x180d43ff9: mov rcx, r9
    rcx = v15652;

    // 0x180d43ffc: shr rcx, 0x3c
    rcx = t70;

    // 0x180d44000: mov r10, r9
    r10 = v15652;

    // 0x180d44003: shr r10, 0x20
    r10 = t71;

    // 0x180d44007: shr r10, cl
    r10 = t72;

    // 0x180d4400a: xor r10, r9
    r10 = t73;

    // 0x180d4400d: imul r10, rdx
    r10 = t74;

    // 0x180d44011: xor r12, rsi
    r12 = t75;

    // 0x180d44014: xor r10, rsi
    r10 = t76;

    // 0x180d44021: xor rdx, r10
    rdx = t77;

    // 0x180d4403d: mov rcx, r12
    rcx = v15692;

    // 0x180d44040: xor rcx, rsi
    rcx = t78;

    // 0x180d4404a: or rcx, r11
    rcx = t79;

    // 0x180d44057: or rcx, rdx
    rcx = t80;

    // 0x180d4405a: setne r9b
    r9 = t81;

    // 0x180d4405e: add r8, rax
    r8 = v15431;

    // 0x180d44061: mov rsi, qword ptr [rbp - 0x98]
    rsi = v14048;

    // 0x180d44068: mov rdx, rsi
    rdx = v15805;

    // 0x180d4407b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v13907;

    // 0x180d44082: mov rcx, r11
    rcx = v15826;

    // 0x180d44085: sub rcx, rsi
    rcx = v15828;

    // 0x180d4408b: mov r10, qword ptr [rbp - 0x58]
    r10 = v13535;

    // 0x180d440a7: mov rax, r11
    rax = v15826;

    // 0x180d440ae: mov r9, rsi
    r9 = v15805;

    // 0x180d440bb: mov r11, qword ptr [rbp - 0x18]
    r11 = v14715;

    // 0x180d440ca: mov rdx, qword ptr [rbp - 0x80]
    rdx = v13892;

    // 0x180d440ce: mov r11, qword ptr [rbp - 0x10]
    r11 = v14732;

    // 0x180d440ea: mov rbx, rax
    rbx = v15972;

    // 0x180d440f4: mov rcx, rbx
    rcx = v15990;

    // 0x180d440fb: mov r9, rbx
    r9 = v15990;

    // 0x180d4410f: mov r14, rax
    r14 = v15972;

    // 0x180d44119: mov rcx, r14
    rcx = v16030;

    // 0x180d44120: mov r15, r14
    r15 = v16030;

    // 0x180d44142: mov r11, rax
    r11 = v15972;

    // 0x180d4414c: mov rcx, r11
    rcx = v16092;

    // 0x180d44153: mov rbx, r11
    rbx = v16092;

    // 0x180d44178: mov rcx, r15
    rcx = v16132;

    // 0x180d44192: mov rdx, rbx
    rdx = v16161;

    // 0x180d441a8: mov r14, rax
    r14 = v15972;

    // 0x180d441b2: mov rcx, r14
    rcx = v16210;

    // 0x180d441b9: mov r13, r14
    r13 = v16210;

    // 0x180d441c3: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v13827;

    // 0x180d441ca: mov rsi, rdi
    rsi = v14815;

    // 0x180d441cd: mov r15, qword ptr [rbp - 8]
    r15 = v14749;

    // 0x180d441d5: mov rcx, qword ptr [rbp - 0x118]
    rcx = v14379;

    // 0x180d441dc: mov rdi, qword ptr [rbp - 0x100]
    rdi = v14825;

    // 0x180d441ee: mov rcx, r10
    rcx = v15845;

    // 0x180d4421f: mov rcx, rax
    rcx = v16335;

    // 0x180d44226: mov r11, rax
    r11 = v16335;

    // 0x180d4423e: mov rcx, r11
    rcx = v16375;

    // 0x180d4424b: sub rcx, r12
    rcx = v16395;

    // 0x180d44267: add rcx, r8
    rcx = v15797;

    // 0x180d44281: mov r10, qword ptr [rbp - 0x70]
    r10 = v13814;

    // 0x180d44285: mov r11, r10
    r11 = v16469;

    // 0x180d44288: xor r11, rdi
    r11 = t82;

    // 0x180d4428b: imul r11, rdi
    r11 = t83;

    // 0x180d4428f: mov rcx, r11
    rcx = v16480;

    // 0x180d44292: shr rcx, 0x3c
    rcx = t84;

    // 0x180d44296: mov r15, r11
    r15 = v16480;

    // 0x180d44299: shr r15, 0x20
    r15 = t85;

    // 0x180d4429d: shr r15, cl
    r15 = t86;

    // 0x180d442aa: mov r14, r10
    r14 = v16469;

    // 0x180d442ad: xor r14, rdx
    r14 = t87;

    // 0x180d442b0: imul r14, rdx
    r14 = t88;

    // 0x180d442b4: mov rcx, r14
    rcx = v16520;

    // 0x180d442b7: shr rcx, 0x3c
    rcx = t89;

    // 0x180d442bb: mov r12, r14
    r12 = v16520;

    // 0x180d442be: shr r12, 0x20
    r12 = t90;

    // 0x180d442c2: shr r12, cl
    r12 = t91;

    // 0x180d442c5: xor r15, r11
    r15 = t92;

    // 0x180d442c8: imul r15, rdi
    r15 = t93;

    // 0x180d442cc: xor r12, r14
    r12 = t94;

    // 0x180d442cf: imul r12, rdx
    r12 = t95;

    // 0x180d442d3: xor r12, r15
    r12 = t96;

    // 0x180d442e0: xor rdi, r12
    rdi = t97;

    // 0x180d442ed: mov r11, r10
    r11 = v16469;

    // 0x180d442f0: xor r11, rdx
    r11 = t98;

    // 0x180d442f3: imul r11, rdx
    r11 = t99;

    // 0x180d442f7: mov rcx, r11
    rcx = v16598;

    // 0x180d442fa: shr rcx, 0x3c
    rcx = t100;

    // 0x180d442fe: mov r14, r11
    r14 = v16598;

    // 0x180d44301: shr r14, 0x20
    r14 = t101;

    // 0x180d44305: shr r14, cl
    r14 = t102;

    // 0x180d44308: xor r14, r11
    r14 = t103;

    // 0x180d4430b: imul r14, rdx
    r14 = t104;

    // 0x180d4430f: xor r14, r15
    r14 = t105;

    // 0x180d4431c: xor r11, r14
    r11 = t106;

    // 0x180d44329: mov r14, r10
    r14 = v16469;

    // 0x180d4432c: xor r14, rdx
    r14 = t107;

    // 0x180d4432f: imul r14, rdx
    r14 = t108;

    // 0x180d44333: mov rcx, r14
    rcx = v16665;

    // 0x180d44336: shr rcx, 0x3c
    rcx = t109;

    // 0x180d4433a: mov r12, r14
    r12 = v16665;

    // 0x180d4433d: shr r12, 0x20
    r12 = t110;

    // 0x180d44341: shr r12, cl
    r12 = t111;

    // 0x180d44344: or r11, rdi
    r11 = t112;

    // 0x180d44347: xor r12, r14
    r12 = t113;

    // 0x180d4434a: imul r12, rdx
    r12 = t114;

    // 0x180d4434e: xor r12, r15
    r12 = t115;

    // 0x180d4435b: xor rcx, r12
    rcx = t116;

    // 0x180d4435e: mov rbx, qword ptr [rbp - 0x30]
    rbx = v13516;

    // 0x180d44371: or rcx, r11
    rcx = t117;

    // 0x180d44374: sete dil
    rdi = t118;

    // 0x180d44382: mov r12, r10
    r12 = v16469;

    // 0x180d44385: xor r12, rdx
    r12 = t119;

    // 0x180d44388: imul r12, rdx
    r12 = t120;

    // 0x180d4438c: mov rcx, r12
    rcx = v16772;

    // 0x180d4438f: shr rcx, 0x3c
    rcx = t121;

    // 0x180d44393: mov r10, r12
    r10 = v16772;

    // 0x180d44396: shr r10, 0x20
    r10 = t122;

    // 0x180d4439a: shr r10, cl
    r10 = t123;

    // 0x180d4439d: mov rcx, qword ptr [rbp - 0x68]
    rcx = v14796;

    // 0x180d443a1: mov r11, qword ptr [rbp - 0x60]
    r11 = v14840;

    // 0x180d443b2: xor r10, r12
    r10 = t124;

    // 0x180d443b5: imul r10, rdx
    r10 = t125;

    // 0x180d443b9: xor r10, r15
    r10 = t126;

    // 0x180d443c0: mov rcx, r10
    rcx = v16836;

    // 0x180d443c3: sub rcx, r8
    rcx = t127;

    // 0x180d443c6: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v15875;

    // 0x180d443cd: sub rcx, rsi
    rcx = v16856;

    // 0x180d443d0: sub rcx, r9
    rcx = v16866;

    // 0x180d443d3: sub rcx, rax
    rcx = v16874;

    // 0x180d443e0: add rdx, rcx
    rdx = t128;

    // 0x180d443ea: add r8, rsi
    r8 = v16900;

    // 0x180d443ed: add r8, rax
    r8 = v16908;

    // 0x180d443f0: add r8, r9
    r8 = v16916;

    // 0x180d44404: add rax, rdx
    rax = v16934;

    // 0x180d44407: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v13367;

    // 0x180d44411: mov rax, qword ptr [rbp - 0xb8]
    rax = v13749;

    // 0x180d44418: mov rdx, qword ptr [rbp - 0x40]
    rdx = v13723;

    // 0x180d4441c: sub rax, rdx
    rax = t129;

    // 0x180d44431: imul rcx, rdx
    rcx = t130;

    // 0x180d44435: add rdx, rax
    rdx = v16969;

    // 0x180d44438: sub rcx, rax
    rcx = v16996;

    // 0x180d44443: mov rdi, qword ptr [rbp - 0x88]
    rdi = v13788;

    // 0x180d4444a: add rcx, rdx
    rcx = v17000;

    // 0x180d44604: sete dil
    rdi = t131;

    // 0x180d44608: mov r10, qword ptr [rbp - 0x78]
    r10 = v15327;

    // 0x180d44623: mov rbx, qword ptr [rbp - 0x38]
    rbx = v13488;

    // 0x180d44633: mov rax, qword ptr [rbp - 0xa8]
    rax = v13853;

    // 0x180d4463a: mov r9d, eax
    r9 = t132;

    // 0x180d4463d: and r9d, ecx
    r9 = t133;

    // 0x180d44640: lea r11d, [r12 + rax]
    r11 = t134;

    // 0x180d44644: and r11d, ecx
    r11 = t135;

    // 0x180d44647: mov ecx, eax
    rcx = t136;

    // 0x180d44649: shr ecx, 0x14
    rcx = t137;

    // 0x180d4465a: adc r14w, cx
    r14 = t138;

    // 0x180d4465e: shl r14d, 0x14
    r14 = t139;

    // 0x180d44662: or r14d, r11d
    r14 = t140;

    // 0x180d4466f: imul r9, r14
    r9 = t141;

    // 0x180d4467d: imul rcx, r14
    rcx = t142;

    // 0x180d4469b: mov r8, qword ptr [rbp - 0x98]
    r8 = v14048;

    // 0x180d446a2: mov r12, r8
    r12 = v17311;

    // 0x180d446b2: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v13801;

    // 0x180d446bd: lea r13, [r11 + r8]
    r13 = v17326;

    // 0x180d446c1: mov rsi, r8
    rsi = v17311;

    // 0x180d446d7: mov rax, qword ptr [rbp - 0x150]
    rax = v13736;

    // 0x180d446de: add rax, rcx
    rax = t143;

    // 0x180d446e1: mov r14, rax
    r14 = v17360;

    // 0x180d4470e: sub rcx, r14
    rcx = v17288;

    // 0x180d4471f: add r11, rcx
    r11 = t144;

    // 0x180d44722: imul r11, qword ptr [rbp - 0x90]
    r11 = v17464;

    // 0x180d4472a: add r14, r11
    r14 = v17472;

    // 0x180d4472d: add r9, r14
    r9 = t145;

    // 0x180d44730: sub rax, r14
    rax = t146;

    // 0x180d44733: add r15, rcx
    r15 = t147;

    // 0x180d44743: add rsi, rcx
    rsi = t148;

    // 0x180d44746: sub r15, r11
    r15 = t149;

    // 0x180d44749: sub rsi, r11
    rsi = t150;

    // 0x180d44751: add r9, r15
    r9 = v17484;

    // 0x180d44754: sub rax, r15
    rax = v17492;

    // 0x180d44757: sub rsi, r15
    rsi = v17533;

    // 0x180d4475a: mov r8, qword ptr [rbp - 0x18]
    r8 = v16319;

    // 0x180d4475e: mov rcx, r8
    rcx = v17569;

    // 0x180d44761: mov r13, r8
    r13 = v17569;

    // 0x180d44764: mov r12, qword ptr [rbp - 0x48]
    r12 = v15847;

    // 0x180d44768: or rcx, r12
    rcx = v17575;

    // 0x180d4476f: mov r8, rax
    r8 = v17553;

    // 0x180d44776: sub rsi, r8
    rsi = v17561;

    // 0x180d44783: add r11, rsi
    r11 = t151;

    // 0x180d44786: add r9, r8
    r9 = v17545;

    // 0x180d44789: sub rax, r8
    rax = v17553;

    // 0x180d4478c: mov rcx, qword ptr [rbp - 8]
    rcx = v16739;

    // 0x180d44794: add r9, r11
    r9 = v17619;

    // 0x180d44797: sub rax, r11
    rax = v17627;

    // 0x180d4479f: add rax, r9
    rax = v17641;

    // 0x180d447ac: mov rcx, rbx
    rcx = v17177;

    // 0x180d447b2: mov r15, qword ptr [rbp - 0xb8]
    r15 = v13749;

    // 0x180d447b9: mov rsi, r15
    rsi = v17680;

    // 0x180d447bc: sub rsi, rdx
    rsi = t152;

    // 0x180d447bf: sub rsi, r11
    rsi = t153;

    // 0x180d447cc: add rsi, r14
    rsi = t154;

    // 0x180d447e2: setne r9b
    r9 = t155;

    // 0x180d447e6: or r9b, bl
    r9 = t155;

    // 0x180d447e9: and r9b, r8b
    r9 = t156;

    // 0x180d447f0: or r10, r12
    r10 = v17575;

    // 0x180d447f3: or r10, r13
    r10 = v17573;

    // 0x180d44807: mov r8, r9
    r8 = v17777;

    // 0x180d4480d: sub r8, r10
    r8 = v17786;

    // 0x180d44827: imul r8, r15
    r8 = t157;

    // 0x180d44830: sub r8, rdx
    r8 = t158;

    // 0x180d44833: sub r8, r11
    r8 = t159;

    // 0x180d44836: sub r8, rsi
    r8 = v17830;

    // 0x180d44839: sub r8, r10
    r8 = v17838;

    // 0x180d4483c: add r8, r14
    r8 = t160;

    // 0x180d44842: add r11, r10
    r11 = v17862;

    // 0x180d44845: add r11, rsi
    r11 = v17870;

    // 0x180d44855: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16818;

    // 0x180d4485d: add r14, r8
    r14 = v17888;

    // 0x180d4486a: mov rdx, qword ptr [rbp - 0x58]
    rdx = v17060;

    // 0x180d4489a: mov r13, qword ptr [rbp - 0x160]
    r13 = v13762;

    // 0x180d448a1: lea r11, [r15 + r13]
    r11 = v17943;

    // 0x180d448a5: mov rdx, r11
    rdx = v17945;

    // 0x180d448ad: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15366;

    // 0x180d448b1: or rsi, qword ptr [rbp - 0x90]
    rsi = v15217;

    // 0x180d448b8: sub r15, rdx
    r15 = v17920;

    // 0x180d448bb: add r12, r15
    r12 = v17962;

    // 0x180d448c2: add rdx, r12
    rdx = v17978;

    // 0x180d448c5: add r10, rdx
    r10 = v17982;

    // 0x180d448c8: sub r11, rdx
    r11 = v17945;

    // 0x180d448d8: add rdx, r15
    rdx = v18008;

    // 0x180d448db: sub rdx, r12
    rdx = v18015;

    // 0x180d448de: mov r8, r11
    r8 = v17998;

    // 0x180d448e6: sub rdx, r8
    rdx = v18023;

    // 0x180d448f6: add r10, r8
    r10 = v18033;

    // 0x180d448f9: sub r11, r8
    r11 = v17998;

    // 0x180d448fc: mov r8, qword ptr [rbp - 8]
    r8 = v16739;

    // 0x180d44904: add r10, r15
    r10 = v18073;

    // 0x180d44907: sub r11, r15
    r11 = v18063;

    // 0x180d4490a: mov rdx, rbx
    rdx = v17896;

    // 0x180d44911: add r11, r10
    r11 = v18077;

    // 0x180d44914: mov rcx, qword ptr [rbp - 0x88]
    rcx = v13788;

    // 0x180d4491b: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14048;

    // 0x180d44922: sub rcx, rbx
    rcx = v18107;

    // 0x180d44925: mov r10, rdx
    r10 = v18093;

    // 0x180d44928: or r10, r8
    r10 = v18071;

    // 0x180d4492b: mov r15, r8
    r15 = v18071;

    // 0x180d44930: mov r8, qword ptr [rbp - 0x128]
    r8 = v15708;

    // 0x180d4493e: mov r12, qword ptr [rbp - 0xf0]
    r12 = v13367;

    // 0x180d44957: sete dl
    rdx = t161;

    // 0x180d4495a: and edi, edx
    rdi = t162;

    // 0x180d4495c: mov rdx, qword ptr [rbp - 0x158]
    rdx = v13569;

    // 0x180d44963: or rdi, rdx
    rdi = t163;

    // 0x180d44971: mov edx, edi
    rdx = t164;

    // 0x180d44973: and edx, eax
    rdx = t165;

    // 0x180d44975: or rdx, r10
    rdx = v18236;

    // 0x180d44978: imul rdx, rcx
    rdx = t166;

    // 0x180d4497c: add rdx, rbx
    rdx = v18250;

    // 0x180d44995: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v13827;

    // 0x180d4499c: mov r11, rbx
    r11 = v18282;

    // 0x180d4499f: sub r11, rdx
    r11 = t167;

    // 0x180d449ac: add r11, r8
    r11 = t168;

    // 0x180d449af: or rdi, qword ptr [rbp - 0x18]
    rdi = v18202;

    // 0x180d449b3: imul rdi, r11
    rdi = t169;

    // 0x180d449c1: sub r9, rdi
    r9 = t170;

    // 0x180d449ce: add r11, r9
    r11 = t171;

    // 0x180d449db: imul r9, rbx
    r9 = t172;

    // 0x180d449e3: sub r9, rdx
    r9 = t173;

    // 0x180d449e6: sub r9, rdi
    r9 = t174;

    // 0x180d449e9: sub r9, r11
    r9 = v18367;

    // 0x180d449ec: add r9, r8
    r9 = t175;

    // 0x180d449ef: add rdi, rdx
    rdi = t176;

    // 0x180d449f2: add rdi, r11
    rdi = v18391;

    // 0x180d449ff: add rdx, rdi
    rdx = t177;

    // 0x180d44a02: mov rbx, qword ptr [rbp - 0x10]
    rbx = v16818;

    // 0x180d44a0a: add rdx, r9
    rdx = v18409;

    // 0x180d44a15: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v13840;

    // 0x180d44a1c: sub r13, rdx
    r13 = t178;

    // 0x180d44a31: add rdx, r13
    rdx = v18442;

    // 0x180d44a34: sub rax, r13
    rax = v18458;

    // 0x180d44a3b: mov r15, rbx
    r15 = v18417;

    // 0x180d44a3e: add rax, rdx
    rax = v18462;

    // 0x180d44a57: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v13853;

    // 0x180d44a5e: imul r8, rcx
    r8 = t179;

    // 0x180d44a62: or rsi, qword ptr [rbp - 0x28]
    rsi = v17955;

    // 0x180d44a66: imul rsi, rcx
    rsi = v18507;

    // 0x180d44a74: mov rax, rsi
    rax = v18520;

    // 0x180d44a77: imul rax, r9
    rax = t180;

    // 0x180d44a7b: add rax, r8
    rax = t181;

    // 0x180d44a88: mov r11, qword ptr [rbp - 0xd0]
    r11 = v13907;

    // 0x180d44a97: imul r8, rcx
    r8 = t182;

    // 0x180d44a9b: add r8, r11
    r8 = t183;

    // 0x180d44a9e: imul rsi, rdx
    rsi = t184;

    // 0x180d44aa2: imul rcx, r9
    rcx = t185;

    // 0x180d44aa6: add r8, rsi
    r8 = t186;

    // 0x180d44aa9: add rcx, rsi
    rcx = t187;

    // 0x180d44aac: mov r14, qword ptr [rbp - 0x48]
    r14 = v15847;

    // 0x180d44ab4: add rax, r8
    rax = v18532;

    // 0x180d44ab7: sub rcx, r8
    rcx = v18578;

    // 0x180d44aba: mov r13, qword ptr [rbp - 0x18]
    r13 = v16319;

    // 0x180d44abe: or r10, r13
    r10 = v18608;

    // 0x180d44ac5: add r10, rax
    r10 = v18592;

    // 0x180d44ad0: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v13866;

    // 0x180d44ad7: mov rax, rsi
    rax = v18640;

    // 0x180d44aec: add rdx, rsi
    rdx = v18640;

    // 0x180d44b01: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v13550;

    // 0x180d44b0c: mov rdi, qword ptr [rbp - 0x50]
    rdi = v13879;

    // 0x180d44b10: sub rsi, rdi
    rsi = v18675;

    // 0x180d44b13: mov rbx, qword ptr [rbp - 0x90]
    rbx = v15217;

    // 0x180d44b22: sub rdx, rax
    rdx = v18677;

    // 0x180d44b25: mov r11, qword ptr [rbp - 0x20]
    r11 = v15366;

    // 0x180d44b3f: sub r8, r9
    r8 = v18715;

    // 0x180d44b54: sub rcx, rdi
    rcx = v18741;

    // 0x180d44b5e: sub rcx, rsi
    rcx = v18751;

    // 0x180d44b61: add rax, rdx
    rax = v18709;

    // 0x180d44b64: sub rcx, rdx
    rcx = v18759;

    // 0x180d44b67: add rax, r9
    rax = v18737;

    // 0x180d44b6a: sub rcx, r9
    rcx = v18775;

    // 0x180d44b6d: sub r8, r9
    r8 = v18721;

    // 0x180d44b70: mov r10, qword ptr [rbp - 8]
    r10 = v16739;

    // 0x180d44b78: add rax, rcx
    rax = v18809;

    // 0x180d44b7b: sub r8, rcx
    r8 = v18799;

    // 0x180d44b82: add r8, rax
    r8 = v18813;

    // 0x180d44b97: mov rsi, qword ptr [rbp - 0x140]
    rsi = v15424;

    // 0x180d44baf: sub rax, rsi
    rax = v18868;

    // 0x180d44bba: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16375;

    // 0x180d44bbe: sub rdi, rcx
    rdi = v18884;

    // 0x180d44bce: mov rdi, qword ptr [rbp - 0x70]
    rdi = v16836;

    // 0x180d44bd2: sub rdi, rsi
    rdi = v18904;

    // 0x180d44bd5: sub rdi, rax
    rdi = v18906;

    // 0x180d44bdc: sub rdi, rdx
    rdi = v18914;

    // 0x180d44be9: add rax, rdi
    rax = t188;

    // 0x180d44bec: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v13710;

    // 0x180d44bf3: add rsi, rcx
    rsi = v18944;

    // 0x180d44bfa: add rsi, rdx
    rsi = v18946;

    // 0x180d44c0a: add rcx, rax
    rcx = v18968;

    // 0x180d44c1f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14987;

    // 0x180d44c3f: add rcx, rsi
    rcx = v19009;

    // 0x180d44c42: imul rcx, rbx
    rcx = v19011;

    // 0x180d44c5b: sub rsi, rdi
    rsi = v19023;

    // 0x180d44c6f: sub rsi, r8
    rsi = v19039;

    // 0x180d44c79: sub rsi, rdx
    rsi = v19061;

    // 0x180d44c8d: sub rsi, r9
    rsi = v19081;

    // 0x180d44ca1: mov rsi, qword ptr [rbp - 0x168]
    rsi = v13486;

    // 0x180d44ca8: add rsi, rax
    rsi = v19125;

    // 0x180d44cae: add rsi, rdi
    rsi = v19135;

    // 0x180d44cb1: add rsi, r8
    rsi = v19143;

    // 0x180d44cb4: add rsi, rdx
    rsi = v19151;

    // 0x180d44cb7: add rsi, r9
    rsi = v19159;

    // 0x180d44cba: add rsi, r10
    rsi = v19167;

    // 0x180d44cd5: pop rbp
    rbp = v13381;

    // 0x1803ad043: mov rsp, r12
    rsp = v18155;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v17033;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v17661;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v17902;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v18099;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v2055;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v18254;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v18423;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v18484;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v18621;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v18654;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v18833;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v2057;

    // 0x1803ad053: call 0x1802925d0
    rsp = 0x7fff001feff8;

    // 0x1802925d0: mov rax, rcx
    rax = v19241;

    // 0x1802925d3: mov r9, rcx
    r9 = v19241;

    // 0x1802925d6: lea r10, [rip - 0x2925dd]
    r10 = 0x180000000;

    // 0x1802925ea: imul r11, rdx
    r11 = 0x0;

    // 0x180292680: punpcklqdq xmm0, xmm0
    zmm0 = 0x0;

    // 0x180292896: mov r9, rcx
    r9 = v19241;

    // 0x18029289d: sub r9, 0x10
    r9 = 0xfffffffffffffff8;

    // 0x1802928a4: sub rdx, r9
    rdx = 0x8;

    // 0x1802928a7: add r8, r9
    r8 = t189;

    // 0x1802928ee: sub r8, 0x80
    r8 = t190;
    r8 = t191;
    r8 = t192;
    r8 = t193;
    r8 = t194;
    r8 = t195;
    r8 = t196;
    r8 = t197;
    r8 = t198;
    r8 = t199;
    r8 = t200;
    r8 = t201;
    r8 = t202;
    r8 = t203;
    r8 = t204;
    r8 = t205;
    r8 = t206;
    r8 = t207;
    r8 = t208;
    r8 = t209;
    r8 = t210;
    r8 = t211;
    r8 = t212;
    r8 = t213;
    r8 = t214;
    r8 = t215;
    r8 = t216;
    r8 = t217;
    r8 = t218;
    r8 = t219;
    r8 = t220;
    r8 = t221;
    r8 = t222;
    r8 = t223;
    r8 = t224;
    r8 = t225;
    r8 = t226;
    r8 = t227;
    r8 = t228;
    r8 = t229;
    r8 = t230;
    r8 = t231;
    r8 = t232;
    r8 = t233;
    r8 = t234;
    r8 = t235;
    r8 = t236;
    r8 = t237;
    r8 = t238;
    r8 = t239;
    r8 = t240;
    r8 = t241;
    r8 = t242;
    r8 = t243;
    r8 = t244;
    r8 = t245;
    r8 = t246;
    r8 = t247;
    r8 = t248;

    // 0x1802928e7: add rcx, 0x80
    rcx = 0x7fff002013a0;

    // 0x1802928ee: sub r8, 0x80
    r8 = t249;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t250;
    *(uint8_t*)0x7fff001fee4e = t251;
    *(uint8_t*)0x7fff001fee4d = t252;
    *(uint8_t*)0x7fff001fee4c = t253;
    *(uint8_t*)0x7fff001fee4b = t254;
    *(uint8_t*)0x7fff001fee4a = t255;
    *(uint8_t*)0x7fff001fee49 = t256;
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
    *(uint8_t*)0x7fff001fee7f = t257;
    *(uint8_t*)0x7fff001fee7e = t258;
    *(uint8_t*)0x7fff001fee7d = t259;
    *(uint8_t*)0x7fff001fee7c = t260;
    *(uint8_t*)0x7fff001fee7b = t261;
    *(uint8_t*)0x7fff001fee7a = t262;
    *(uint8_t*)0x7fff001fee79 = t263;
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
    *(uint8_t*)0x7fff001fee27 = t264;
    *(uint8_t*)0x7fff001fee26 = t265;
    *(uint8_t*)0x7fff001fee25 = t266;
    *(uint8_t*)0x7fff001fee24 = t267;
    *(uint8_t*)0x7fff001fee23 = t268;
    *(uint8_t*)0x7fff001fee22 = t269;
    *(uint8_t*)0x7fff001fee21 = t270;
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
    *(uint8_t*)0x7fff001feebf = t271;
    *(uint8_t*)0x7fff001feebe = t272;
    *(uint8_t*)0x7fff001feebd = t273;
    *(uint8_t*)0x7fff001feebc = t274;
    *(uint8_t*)0x7fff001feebb = t275;
    *(uint8_t*)0x7fff001feeba = t276;
    *(uint8_t*)0x7fff001feeb9 = t277;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t278;
    *(uint8_t*)0x7fff001feec6 = t279;
    *(uint8_t*)0x7fff001feec5 = t280;
    *(uint8_t*)0x7fff001feec4 = t281;
    *(uint8_t*)0x7fff001feec3 = t282;
    *(uint8_t*)0x7fff001feec2 = t283;
    *(uint8_t*)0x7fff001feec1 = t284;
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
    *(uint8_t*)0x7fff001feee7 = t285;
    *(uint8_t*)0x7fff001feee6 = t286;
    *(uint8_t*)0x7fff001feee5 = t287;
    *(uint8_t*)0x7fff001feee4 = t288;
    *(uint8_t*)0x7fff001feee3 = t289;
    *(uint8_t*)0x7fff001feee2 = t290;
    *(uint8_t*)0x7fff001feee1 = t291;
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
    *(uint8_t*)0x7fff001feeff = t292;
    *(uint8_t*)0x7fff001feefe = t293;
    *(uint8_t*)0x7fff001feefd = t294;
    *(uint8_t*)0x7fff001feefc = t295;
    *(uint8_t*)0x7fff001feefb = t296;
    *(uint8_t*)0x7fff001feefa = t297;
    *(uint8_t*)0x7fff001feef9 = t298;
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
    *(uint8_t*)0x7fff001fef0f = t299;
    *(uint8_t*)0x7fff001fef0e = t300;
    *(uint8_t*)0x7fff001fef0d = t301;
    *(uint8_t*)0x7fff001fef0c = t302;
    *(uint8_t*)0x7fff001fef0b = t303;
    *(uint8_t*)0x7fff001fef0a = t304;
    *(uint8_t*)0x7fff001fef09 = t305;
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
    *(uint8_t*)0x7fff001fef37 = t306;
    *(uint8_t*)0x7fff001fef36 = t307;
    *(uint8_t*)0x7fff001fef35 = t308;
    *(uint8_t*)0x7fff001fef34 = t309;
    *(uint8_t*)0x7fff001fef33 = t310;
    *(uint8_t*)0x7fff001fef32 = t311;
    *(uint8_t*)0x7fff001fef31 = t312;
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
    *(uint8_t*)0x7fff001fef67 = t313;
    *(uint8_t*)0x7fff001fef66 = t314;
    *(uint8_t*)0x7fff001fef65 = t315;
    *(uint8_t*)0x7fff001fef64 = t316;
    *(uint8_t*)0x7fff001fef63 = t317;
    *(uint8_t*)0x7fff001fef62 = t318;
    *(uint8_t*)0x7fff001fef61 = t319;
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
    *(uint8_t*)0x7fff001fef7f = t320;
    *(uint8_t*)0x7fff001fef7e = t321;
    *(uint8_t*)0x7fff001fef7d = t322;
    *(uint8_t*)0x7fff001fef7c = t323;
    *(uint8_t*)0x7fff001fef7b = t324;
    *(uint8_t*)0x7fff001fef7a = t325;
    *(uint8_t*)0x7fff001fef79 = t326;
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
    *(uint8_t*)0x7fff001fefbf = t327;
    *(uint8_t*)0x7fff001fefbe = t328;
    *(uint8_t*)0x7fff001fefbd = t329;
    *(uint8_t*)0x7fff001fefbc = t330;
    *(uint8_t*)0x7fff001fefbb = t331;
    *(uint8_t*)0x7fff001fefba = t332;
    *(uint8_t*)0x7fff001fefb9 = t333;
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

    // 0x1803bcb66: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180f81960: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180f8196e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x180f81983: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1812f77c9: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1812f780d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x68;

    // 0x1812f78a8: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v2943;

    // 0x1812f78ce: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v2999;

    // 0x1812f7921: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x9b7cd986d593258d;

    // 0x1812f792e: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3187;

    // 0x1812f7943: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2809;

    // 0x1812f7947: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x11cea4eeeb8a8d1c;

    // 0x1812f7961: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3250;

    // 0x1812f797d: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3287;

    // 0x1812f79ee: mov qword ptr [rbp - 0xd0], r15
    *(uint64_t*)0x7fff001fed60 = v3306;

    // 0x1812f7a24: mov qword ptr [rbp - 0x80], r13
    *(uint64_t*)0x7fff001fedb0 = v3391;

    // 0x1812f7a42: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3237;

    // 0x1812f7a91: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7a98: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v2673;

    // 0x1812f7aa3: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v3653;

    // 0x1812f7aaf: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t334;
    *(uint8_t*)0x7fff001fedae = t335;
    *(uint8_t*)0x7fff001fedad = t336;
    *(uint8_t*)0x7fff001fedac = t337;
    *(uint8_t*)0x7fff001fedab = t338;
    *(uint8_t*)0x7fff001fedaa = t339;
    *(uint8_t*)0x7fff001feda9 = t340;
    *(uint64_t*)0x7fff001feda8 = v3666;

    // 0x1812f7abb: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v3679;

    // 0x1812f7aca: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t341;
    *(uint8_t*)0x7fff001feda6 = t342;
    *(uint8_t*)0x7fff001feda5 = t343;
    *(uint8_t*)0x7fff001feda4 = t344;
    *(uint8_t*)0x7fff001feda3 = t345;
    *(uint8_t*)0x7fff001feda2 = t346;
    *(uint8_t*)0x7fff001feda1 = t347;
    *(uint64_t*)0x7fff001feda0 = v3692;

    // 0x1812f7ad9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t348;
    *(uint8_t*)0x7fff001fed9e = t349;
    *(uint8_t*)0x7fff001fed9d = t350;
    *(uint8_t*)0x7fff001fed9c = t351;
    *(uint8_t*)0x7fff001fed9b = t352;
    *(uint8_t*)0x7fff001fed9a = t353;
    *(uint8_t*)0x7fff001fed99 = t354;
    *(uint64_t*)0x7fff001fed98 = v3705;

    // 0x1812f7ae4: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3718;

    // 0x1812f7b0c: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v3735;

    // 0x1812f7bba: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7bc1: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee20 = 0x1;

    // 0x1812f7bd8: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v3881;

    // 0x1812f7c01: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v3928;

    // 0x1812f7c13: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7c5e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7c7c: mov qword ptr [rbp - 0x38], r12
    *(uint64_t*)0x7fff001fedf8 = v3750;

    // 0x1812f7d36: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7d3d: mov dword ptr [rbp - 0xb4], r9d
    *(uint32_t*)0x7fff001fed7c = 0x1;

    // 0x1812f7d55: mov qword ptr [rbp - 0xf0], r10
    *(uint64_t*)0x7fff001fed40 = v4344;

    // 0x1812f7d7b: mov qword ptr [rbp - 0xe8], r15
    *(uint64_t*)0x7fff001fed48 = v4402;

    // 0x1812f7d95: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7d9c: mov dword ptr [rbp - 0xb0], r9d
    *(uint32_t*)0x7fff001fed80 = 0x1;

    // 0x1812f7deb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7df2: mov dword ptr [rbp - 0xac], esi
    *(uint32_t*)0x7fff001fed84 = 0x1;

    // 0x1812f7eb0: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7eb6: mov dword ptr [rbp - 0xa8], ebx
    *(uint32_t*)0x7fff001fed88 = 0x1;

    // 0x1812f7efd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7f03: mov dword ptr [rbp - 0xa4], ebx
    *(uint32_t*)0x7fff001fed8c = 0x1;

    // 0x1812f7f4b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1812f7f52: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v5061;

    // 0x1812f8017: mov qword ptr [rbp - 0xe0], r15
    *(uint64_t*)0x7fff001fed50 = v5297;

    // 0x1812f8021: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v5312;

    // 0x1812f804a: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v5363;

    // 0x1812f8093: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v5450;

    // 0x1812f80de: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x58dc62f5fbfdd149;

    // 0x1812f80e4: mov qword ptr [rbp - 0x100], rdx
    *(uint64_t*)0x7fff001fed30 = v5554;

    // 0x1812f80f8: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5571;

    // 0x1812f81ed: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xf95ff49826bf49bc;

    // 0x1812f81fa: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v5872;

    // 0x1812f8273: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6019;

    // 0x1812f82bc: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6119;

    // 0x1812f8395: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v6382;

    // 0x1812f83ea: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6486;

    // 0x1812f83f2: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6504;

    // 0x1812f847b: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v6671;

    // 0x1812f8486: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v6689;

    // 0x1812f8499: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0xab41363a84997eb8;

    // 0x1812f84e0: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7b05a528f5e674b;

    // 0x1812f8523: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfe13282af2f2add4;

    // 0x1812f8535: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6890;

    // 0x1812f8545: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v6914;

    // 0x1812f8617: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v7141;

    // 0x1812f8621: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v7174;

    // 0x1812f8670: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7297;

    // 0x1812f8697: mov qword ptr [rcx], rdx
    *(uint64_t*)0x7fff001fee40 = v7297;

    // 0x1812f869a: mov qword ptr [rcx + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t355;
    *(uint8_t*)0x7fff001fee7e = t356;
    *(uint8_t*)0x7fff001fee7d = t357;
    *(uint8_t*)0x7fff001fee7c = t358;
    *(uint8_t*)0x7fff001fee7b = t359;
    *(uint8_t*)0x7fff001fee7a = t360;
    *(uint8_t*)0x7fff001fee79 = t361;
    *(uint64_t*)0x7fff001fee78 = v7328;

    // 0x1812f86ba: mov qword ptr [rcx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t362;
    *(uint8_t*)0x7fff001feec6 = t363;
    *(uint8_t*)0x7fff001feec5 = t364;
    *(uint8_t*)0x7fff001feec4 = t365;
    *(uint8_t*)0x7fff001feec3 = t366;
    *(uint8_t*)0x7fff001feec2 = t367;
    *(uint8_t*)0x7fff001feec1 = t368;
    *(uint64_t*)0x7fff001feec0 = v7372;

    // 0x1812f86dd: mov qword ptr [rcx + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t369;
    *(uint8_t*)0x7fff001fef66 = t370;
    *(uint8_t*)0x7fff001fef65 = t371;
    *(uint8_t*)0x7fff001fef64 = t372;
    *(uint8_t*)0x7fff001fef63 = t373;
    *(uint8_t*)0x7fff001fef62 = t374;
    *(uint8_t*)0x7fff001fef61 = t375;
    *(uint64_t*)0x7fff001fef60 = v7403;

    // 0x1812f8766: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v7521;

    // 0x1812f87ae: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v7624;

    // 0x1812f87b8: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v7643;

    // 0x1812f8859: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v7838;

    // 0x1812f8861: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v7853;

    // 0x1812f88a1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v7934;

    // 0x1812f88ba: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v7961;

    // 0x1812f89e7: mov qword ptr [r14 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v8307;

    // 0x1812f8a2f: mov qword ptr [r14 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8420;

    // 0x1812f8a67: mov qword ptr [r14 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8487;

    // 0x180392d4a: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8626;

    // 0x18009d62e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8645;

    // 0x18009d63f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v8666;

    // 0x18090f153: push rbp
    *(uint64_t*)0x7fff001fee30 = v8622;

    // 0x18090f219: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v8807;

    // 0x18090f28d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f29a: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v9052;

    // 0x18090f2ac: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8fd31e5d2a64a7c5;

    // 0x18090f2c2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8fd31e5d2a64a7c6;

    // 0x18090f2cc: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v9109;

    // 0x18090f2e2: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v9148;

    // 0x18090f30f: mov qword ptr [rbp - 0xb8], r8
    *(uint64_t*)0x7fff001fed78 = v9208;

    // 0x18090f31f: mov qword ptr [rbp - 0x110], rsi
    *(uint64_t*)0x7fff001fed20 = v9228;

    // 0x18090f329: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v9249;

    // 0x18090f338: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t376;
    *(uint8_t*)0x7fff001fed8e = t377;
    *(uint8_t*)0x7fff001fed8d = t378;
    *(uint8_t*)0x7fff001fed8c = t379;
    *(uint8_t*)0x7fff001fed8b = t380;
    *(uint8_t*)0x7fff001fed8a = t381;
    *(uint8_t*)0x7fff001fed89 = t382;
    *(uint64_t*)0x7fff001fed88 = v9270;

    // 0x18090f34c: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v9291;

    // 0x18090f356: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v9309;

    // 0x18090f365: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t383;
    *(uint8_t*)0x7fff001fed66 = t384;
    *(uint8_t*)0x7fff001fed65 = t385;
    *(uint8_t*)0x7fff001fed64 = t386;
    *(uint8_t*)0x7fff001fed63 = t387;
    *(uint8_t*)0x7fff001fed62 = t388;
    *(uint8_t*)0x7fff001fed61 = t389;
    *(uint64_t*)0x7fff001fed60 = v9330;

    // 0x18090f374: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v9349;

    // 0x18090f382: mov qword ptr [rbp - 0xc8], r9
    *(uint64_t*)0x7fff001fed68 = v9364;

    // 0x18090f39f: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x400;

    // 0x18090f3ac: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9413;

    // 0x18090f3b8: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t390;
    *(uint8_t*)0x7fff001fee0e = t391;
    *(uint8_t*)0x7fff001fee0d = t392;
    *(uint8_t*)0x7fff001fee0c = t393;
    *(uint8_t*)0x7fff001fee0b = t394;
    *(uint8_t*)0x7fff001fee0a = t395;
    *(uint8_t*)0x7fff001fee09 = t396;
    *(uint64_t*)0x7fff001fee08 = v9426;

    // 0x18090f3c4: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t397;
    *(uint8_t*)0x7fff001fed3e = t398;
    *(uint8_t*)0x7fff001fed3d = t399;
    *(uint8_t*)0x7fff001fed3c = t400;
    *(uint8_t*)0x7fff001fed3b = t401;
    *(uint8_t*)0x7fff001fed3a = t402;
    *(uint8_t*)0x7fff001fed39 = t403;
    *(uint64_t*)0x7fff001fed38 = v9439;

    // 0x18090f3d3: mov qword ptr [rbp - 0x98], r12
    *(uint64_t*)0x7fff001fed98 = v8608;

    // 0x18090f3da: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t404;
    *(uint8_t*)0x7fff001fed2e = t405;
    *(uint8_t*)0x7fff001fed2d = t406;
    *(uint8_t*)0x7fff001fed2c = t407;
    *(uint8_t*)0x7fff001fed2b = t408;
    *(uint8_t*)0x7fff001fed2a = t409;
    *(uint8_t*)0x7fff001fed29 = t410;
    *(uint64_t*)0x7fff001fed28 = v9452;

    // 0x18090f3f3: mov word ptr [rdx + rax], cx
    *(uint16_t*)0x7fff001feddc = 0x24a8;

    // 0x18090f40a: cmp r14, rax
    *(bytes<0>*)<sym> = 0x23cebb09a568abee;

    // 0x18090f410: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9516;

    // 0x18090f443: cmp rdx, rcx
    *(bytes<0>*)<sym> = v9567;

    // 0x18090f4be: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v9603;

    // 0x18090f545: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18090f559: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9919;

    // 0x18090f5b9: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v10042;

    // 0x18090f644: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v10205;

    // 0x18090f68a: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v10281;

    // 0x18090f6d7: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x74f5e6e59240fc1;

    // 0x18090f6ea: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v10388;

    // 0x18090f71d: mov qword ptr [rbp - 0xf0], r9
    *(uint64_t*)0x7fff001fed40 = v10457;

    // 0x18090f7f8: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v9913;

    // 0x18090f82d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xd7dd203dbb1510f8;

    // 0x18090f85f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v10838;

    // 0x18090f8b3: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v10953;

    // 0x18090f8c1: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v10269;

    // 0x18090f8cc: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v10874;

    // 0x18090f8e4: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v11020;

    // 0x18090f96a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v11179;

    // 0x18090f981: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x911f0fe46208c671;

    // 0x18090f9c8: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa91fdc153a87cba1;

    // 0x18090f9fd: mov dword ptr [r9 + rcx], r13d
    *(uint32_t*)0x7fff001fed1c = 0xeac;

    // 0x18090fa15: cmp r12, rax
    *(bytes<0>*)<sym> = 0x35ef8d909e207166;

    // 0x18090fa27: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v11405;

    // 0x18090fa5a: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v11476;

    // 0x18090fabb: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v11608;

    // 0x18090fb80: and r9d, r12d
    *(bytes<0>*)<sym> = t411;

    // 0x18090fb83: cmp rcx, r13
    *(bytes<0>*)<sym> = t412;

    // 0x18090fb86: adc r8d, r14d
    *(bytes<0>*)<sym> = t413;

    // 0x18090fb8c: cmp rcx, rax
    *(bytes<0>*)<sym> = t414;

    // 0x18090fb8f: sbb r8d, r9d
    *(bytes<0>*)<sym> = t415;

    // 0x18090fbe0: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v11993;

    // 0x18090fc45: cmp rax, r15
    *(bytes<0>*)<sym> = 0x400;

    // 0x18090fccb: and r12d, 0x49ef0
    *(bytes<0>*)<sym> = t416;

    // 0x18090fcd5: cmp r11, r15
    *(bytes<0>*)<sym> = t417;

    // 0x18090fcdc: or r13d, r12d
    *(bytes<0>*)<sym> = t418;

    // 0x18090fcdf: cmp r15, rsi
    *(bytes<0>*)<sym> = t419;

    // 0x18090fcf8: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v12327;

    // 0x18090fd03: mov qword ptr [rax], rsi
    *(uint64_t*)0x7fff001fee40 = v12327;

    // 0x18090fd06: mov qword ptr [rax + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t420;
    *(uint8_t*)0x7fff001fee7e = t421;
    *(uint8_t*)0x7fff001fee7d = t422;
    *(uint8_t*)0x7fff001fee7c = t423;
    *(uint8_t*)0x7fff001fee7b = t424;
    *(uint8_t*)0x7fff001fee7a = t425;
    *(uint8_t*)0x7fff001fee79 = t426;
    *(uint64_t*)0x7fff001fee78 = v12022;

    // 0x18090fd0a: adc r14d, 0
    *(bytes<0>*)<sym> = t427;

    // 0x18090fd0e: mov qword ptr [rax + 0x78], rcx
    *(uint8_t*)0x7fff001feebf = t428;
    *(uint8_t*)0x7fff001feebe = t429;
    *(uint8_t*)0x7fff001feebd = t430;
    *(uint8_t*)0x7fff001feebc = t431;
    *(uint8_t*)0x7fff001feebb = t432;
    *(uint8_t*)0x7fff001feeba = t433;
    *(uint8_t*)0x7fff001feeb9 = t434;
    *(uint64_t*)0x7fff001feeb8 = v12219;

    // 0x18090fd12: sub r14d, r13d
    *(bytes<0>*)<sym> = t435;

    // 0x18090fd15: add r14d, 0x24f78
    *(bytes<0>*)<sym> = t436;

    // 0x18090fd65: mov qword ptr [rax + 0x80], rcx
    *(uint8_t*)0x7fff001feec7 = t437;
    *(uint8_t*)0x7fff001feec6 = t438;
    *(uint8_t*)0x7fff001feec5 = t439;
    *(uint8_t*)0x7fff001feec4 = t440;
    *(uint8_t*)0x7fff001feec3 = t441;
    *(uint8_t*)0x7fff001feec2 = t442;
    *(uint8_t*)0x7fff001feec1 = t443;
    *(uint64_t*)0x7fff001feec0 = v12514;

    // 0x18090fdc6: mov qword ptr [r10 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t444;
    *(uint8_t*)0x7fff001fef36 = t445;
    *(uint8_t*)0x7fff001fef35 = t446;
    *(uint8_t*)0x7fff001fef34 = t447;
    *(uint8_t*)0x7fff001fef33 = t448;
    *(uint8_t*)0x7fff001fef32 = t449;
    *(uint8_t*)0x7fff001fef31 = t450;
    *(uint64_t*)0x7fff001fef30 = v12614;

    // 0x18090fef7: mov qword ptr [r9 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v12967;

    // 0x18090ffb6: mov qword ptr [r11 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v13194;

    // 0x1803f9226: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13385;

    // 0x1800e260e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v13404;

    // 0x1800e261f: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = 0xa2;
    *(uint8_t*)0x7fff001fefe6 = 0x4b;
    *(uint8_t*)0x7fff001fefe5 = 0x4;
    *(uint8_t*)0x7fff001fefe4 = 0xe9;
    *(uint8_t*)0x7fff001fefe3 = 0xc0;
    *(uint8_t*)0x7fff001fefe2 = 0x9e;
    *(uint8_t*)0x7fff001fefe1 = 0x6;
    *(uint64_t*)0x7fff001fefe0 = v13425;

    // 0x180d4387a: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x39;
    *(uint8_t*)0x7fff001fee31 = 0x99;
    *(uint64_t*)0x7fff001fee30 = v13381;

    // 0x180d438ab: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xda3532733f38c0d8;

    // 0x180d438bd: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf63c4600962ce368;

    // 0x180d438c7: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v13535;

    // 0x180d438df: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xf63c4600962ce367;

    // 0x180d438e6: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v13569;

    // 0x180d43920: cmp r10, rax
    *(bytes<0>*)<sym> = 0x64be4bf9aeac0b86;

    // 0x180d4392a: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v13648;

    // 0x180d43931: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v13550;

    // 0x180d4394d: cmp rsi, 8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d43958: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x45;
    *(uint8_t*)0x7fff001fed4e = 0x76;
    *(uint8_t*)0x7fff001fed4d = 0xf0;
    *(uint8_t*)0x7fff001fed4c = 0xfe;
    *(uint8_t*)0x7fff001fed4b = 0x97;
    *(uint8_t*)0x7fff001fed4a = 0xa3;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v13710;

    // 0x180d43964: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t451;
    *(uint8_t*)0x7fff001fedf6 = t452;
    *(uint8_t*)0x7fff001fedf5 = t453;
    *(uint8_t*)0x7fff001fedf4 = t454;
    *(uint8_t*)0x7fff001fedf3 = t455;
    *(uint8_t*)0x7fff001fedf2 = t456;
    *(uint8_t*)0x7fff001fedf1 = t457;
    *(uint64_t*)0x7fff001fedf0 = v13723;

    // 0x180d4396d: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t458;
    *(uint8_t*)0x7fff001fece6 = t459;
    *(uint8_t*)0x7fff001fece5 = t460;
    *(uint8_t*)0x7fff001fece4 = t461;
    *(uint8_t*)0x7fff001fece3 = t462;
    *(uint8_t*)0x7fff001fece2 = t463;
    *(uint8_t*)0x7fff001fece1 = t464;
    *(uint64_t*)0x7fff001fece0 = v13736;

    // 0x180d43979: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t465;
    *(uint8_t*)0x7fff001fed7e = t466;
    *(uint8_t*)0x7fff001fed7d = t467;
    *(uint8_t*)0x7fff001fed7c = t468;
    *(uint8_t*)0x7fff001fed7b = t469;
    *(uint8_t*)0x7fff001fed7a = t470;
    *(uint8_t*)0x7fff001fed79 = t471;
    *(uint64_t*)0x7fff001fed78 = v13749;

    // 0x180d43988: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t472;
    *(uint8_t*)0x7fff001fecd6 = t473;
    *(uint8_t*)0x7fff001fecd5 = t474;
    *(uint8_t*)0x7fff001fecd4 = t475;
    *(uint8_t*)0x7fff001fecd3 = t476;
    *(uint8_t*)0x7fff001fecd2 = t477;
    *(uint8_t*)0x7fff001fecd1 = t478;
    *(uint64_t*)0x7fff001fecd0 = v13762;

    // 0x180d4398f: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x7f;
    *(uint8_t*)0x7fff001fed44 = 0xff;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x1f;
    *(uint8_t*)0x7fff001fed41 = 0xee;
    *(uint64_t*)0x7fff001fed40 = v13367;

    // 0x180d439a6: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t479;
    *(uint8_t*)0x7fff001fedae = t480;
    *(uint8_t*)0x7fff001fedad = t481;
    *(uint8_t*)0x7fff001fedac = t482;
    *(uint8_t*)0x7fff001fedab = t483;
    *(uint8_t*)0x7fff001fedaa = t484;
    *(uint8_t*)0x7fff001feda9 = t485;
    *(uint64_t*)0x7fff001feda8 = v13788;

    // 0x180d439b5: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v13801;

    // 0x180d439c4: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t486;
    *(uint8_t*)0x7fff001fedc6 = t487;
    *(uint8_t*)0x7fff001fedc5 = t488;
    *(uint8_t*)0x7fff001fedc4 = t489;
    *(uint8_t*)0x7fff001fedc3 = t490;
    *(uint8_t*)0x7fff001fedc2 = t491;
    *(uint8_t*)0x7fff001fedc1 = t492;
    *(uint64_t*)0x7fff001fedc0 = v13814;

    // 0x180d439d0: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = t493;
    *(uint8_t*)0x7fff001fed76 = t494;
    *(uint8_t*)0x7fff001fed75 = t495;
    *(uint8_t*)0x7fff001fed74 = t496;
    *(uint8_t*)0x7fff001fed73 = t497;
    *(uint8_t*)0x7fff001fed72 = t498;
    *(uint8_t*)0x7fff001fed71 = t499;
    *(uint64_t*)0x7fff001fed70 = v13827;

    // 0x180d439df: mov qword ptr [rbp - 0xc8], r8
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x60;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x4;
    *(uint64_t*)0x7fff001fed68 = v13840;

    // 0x180d439ee: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = t500;
    *(uint8_t*)0x7fff001fed8e = t501;
    *(uint8_t*)0x7fff001fed8d = t502;
    *(uint8_t*)0x7fff001fed8c = t503;
    *(uint8_t*)0x7fff001fed8b = t504;
    *(uint8_t*)0x7fff001fed8a = t505;
    *(uint8_t*)0x7fff001fed89 = t506;
    *(uint64_t*)0x7fff001fed88 = v13853;

    // 0x180d439fd: mov qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t507;
    *(uint8_t*)0x7fff001fed5e = t508;
    *(uint8_t*)0x7fff001fed5d = t509;
    *(uint8_t*)0x7fff001fed5c = t510;
    *(uint8_t*)0x7fff001fed5b = t511;
    *(uint8_t*)0x7fff001fed5a = t512;
    *(uint8_t*)0x7fff001fed59 = t513;
    *(uint64_t*)0x7fff001fed58 = v13866;

    // 0x180d43a0c: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v13879;

    // 0x180d43a18: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t514;
    *(uint8_t*)0x7fff001fedb6 = t515;
    *(uint8_t*)0x7fff001fedb5 = t516;
    *(uint8_t*)0x7fff001fedb4 = t517;
    *(uint8_t*)0x7fff001fedb3 = t518;
    *(uint8_t*)0x7fff001fedb2 = t519;
    *(uint8_t*)0x7fff001fedb1 = t520;
    *(uint64_t*)0x7fff001fedb0 = v13892;

    // 0x180d43a2a: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x35;
    *(uint8_t*)0x7fff001fed66 = 0x89;
    *(uint8_t*)0x7fff001fed65 = 0xe3;
    *(uint8_t*)0x7fff001fed64 = 0x47;
    *(uint8_t*)0x7fff001fed63 = 0xf1;
    *(uint8_t*)0x7fff001fed62 = 0xbd;
    *(uint8_t*)0x7fff001fed61 = 0x11;
    *(uint64_t*)0x7fff001fed60 = v13907;

    // 0x180d43a4c: mov qword ptr [rbp - 0x168], rdx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x7f;
    *(uint8_t*)0x7fff001fecca = 0xff;
    *(uint8_t*)0x7fff001fecc9 = 0xb6;
    *(uint64_t*)0x7fff001fecc8 = v13486;

    // 0x180d43a81: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v13516;

    // 0x180d43a8d: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v14048;

    // 0x180d43abb: mov qword ptr [r9 + r13], r14
    *(uint8_t*)0x7fff001fed87 = t521;
    *(uint8_t*)0x7fff001fed86 = t522;
    *(uint8_t*)0x7fff001fed85 = t523;
    *(uint8_t*)0x7fff001fed84 = t524;
    *(uint8_t*)0x7fff001fed83 = t525;
    *(uint8_t*)0x7fff001fed82 = t526;
    *(uint8_t*)0x7fff001fed81 = t527;
    *(uint64_t*)0x7fff001fed80 = v13786;

    // 0x180d43adc: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14132;

    // 0x180d43b37: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14224;

    // 0x180d43b58: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14262;

    // 0x180d43b79: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14300;

    // 0x180d43b9a: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v14338;

    // 0x180d43ba8: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0xa2;
    *(uint8_t*)0x7fff001fedfe = 0x4b;
    *(uint8_t*)0x7fff001fedfd = 0x4;
    *(uint8_t*)0x7fff001fedfc = 0xe9;
    *(uint8_t*)0x7fff001fedfb = 0xc0;
    *(uint8_t*)0x7fff001fedfa = 0x9e;
    *(uint8_t*)0x7fff001fedf9 = 0x6;
    *(uint64_t*)0x7fff001fedf8 = v13488;

    // 0x180d43bbc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0xeb;
    *(uint8_t*)0x7fff001fed1e = 0x2b;
    *(uint8_t*)0x7fff001fed1d = 0xcd;
    *(uint8_t*)0x7fff001fed1c = 0xab;
    *(uint8_t*)0x7fff001fed1b = 0xa;
    *(uint8_t*)0x7fff001fed1a = 0x2e;
    *(uint8_t*)0x7fff001fed19 = 0x18;
    *(uint64_t*)0x7fff001fed18 = v14379;

    // 0x180d43ce0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v14698;

    // 0x180d43cec: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v14715;

    // 0x180d43cf8: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14732;

    // 0x180d43d04: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v14749;

    // 0x180d43d2a: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = 0x34;
    *(uint8_t*)0x7fff001fecee = 0x5c;
    *(uint8_t*)0x7fff001feced = 0x45;
    *(uint8_t*)0x7fff001fecec = 0x94;
    *(uint8_t*)0x7fff001feceb = 0xca;
    *(uint8_t*)0x7fff001fecea = 0x18;
    *(uint8_t*)0x7fff001fece9 = 0x48;
    *(uint64_t*)0x7fff001fece8 = v14775;

    // 0x180d43d34: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0xe4;
    *(uint8_t*)0x7fff001fedce = 0xec;
    *(uint8_t*)0x7fff001fedcd = 0xb1;
    *(uint8_t*)0x7fff001fedcc = 0x9c;
    *(uint64_t*)0x7fff001fedc8 = v14796;

    // 0x180d43d46: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v14825;

    // 0x180d43d51: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v14840;

    // 0x180d43d9a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x9f53ea522bcff93;

    // 0x180d43da4: mov qword ptr [rsi + rdi], rcx
    *(uint8_t*)0x7fff001fed87 = t528;
    *(uint8_t*)0x7fff001fed86 = t529;
    *(uint8_t*)0x7fff001fed85 = t530;
    *(uint8_t*)0x7fff001fed84 = t531;
    *(uint8_t*)0x7fff001fed83 = t532;
    *(uint8_t*)0x7fff001fed82 = t533;
    *(uint8_t*)0x7fff001fed81 = t534;
    *(uint64_t*)0x7fff001fed80 = v14946;

    // 0x180d43daf: mov qword ptr [r9 + rdi], rcx
    *(uint8_t*)0x7fff001fed87 = t535;
    *(uint8_t*)0x7fff001fed86 = t536;
    *(uint8_t*)0x7fff001fed85 = t537;
    *(uint8_t*)0x7fff001fed84 = t538;
    *(uint8_t*)0x7fff001fed83 = t539;
    *(uint8_t*)0x7fff001fed82 = t540;
    *(uint8_t*)0x7fff001fed81 = t541;
    *(uint64_t*)0x7fff001fed80 = v14959;

    // 0x180d43dba: mov qword ptr [r15 + rdi], rcx
    *(uint64_t*)0x7fff001fed80 = v14972;

    // 0x180d43e6f: mov qword ptr [rbp - 0x28], rbx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v14987;

    // 0x180d43e91: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v15217;

    // 0x180d43e9f: mov qword ptr [rbp - 0x138], r8
    *(uint64_t*)0x7fff001fecf8 = v15234;

    // 0x180d43ed9: mov qword ptr [r14 + rdi], rcx
    *(uint8_t*)0x7fff001fed87 = t542;
    *(uint8_t*)0x7fff001fed86 = t543;
    *(uint8_t*)0x7fff001fed85 = t544;
    *(uint8_t*)0x7fff001fed84 = t545;
    *(uint8_t*)0x7fff001fed83 = t546;
    *(uint8_t*)0x7fff001fed82 = t547;
    *(uint8_t*)0x7fff001fed81 = t548;
    *(uint64_t*)0x7fff001fed80 = v15294;

    // 0x180d43ef7: mov qword ptr [rbp - 0x78], rbx
    *(uint8_t*)0x7fff001fedbf = 0x6a;
    *(uint8_t*)0x7fff001fedbe = 0xbe;
    *(uint8_t*)0x7fff001fedbd = 0xac;
    *(uint8_t*)0x7fff001fedbc = 0x43;
    *(uint8_t*)0x7fff001fedbb = 0x36;
    *(uint8_t*)0x7fff001fedba = 0xad;
    *(uint8_t*)0x7fff001fedb9 = 0x35;
    *(uint64_t*)0x7fff001fedb8 = v15327;

    // 0x180d43efb: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x59c41e7a80b41bac;

    // 0x180d43f3a: mov qword ptr [rbp - 0x140], r11
    *(uint8_t*)0x7fff001fecf7 = 0xea;
    *(uint8_t*)0x7fff001fecf6 = 0xdf;
    *(uint8_t*)0x7fff001fecf5 = 0x58;
    *(uint8_t*)0x7fff001fecf4 = 0xe3;
    *(uint8_t*)0x7fff001fecf3 = 0xd7;
    *(uint8_t*)0x7fff001fecf2 = 0x5e;
    *(uint8_t*)0x7fff001fecf1 = 0x34;
    *(uint64_t*)0x7fff001fecf0 = v15424;

    // 0x180d44024: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v15366;

    // 0x180d44036: mov qword ptr [rbp - 0x120], r12
    *(uint8_t*)0x7fff001fed17 = t549;
    *(uint8_t*)0x7fff001fed16 = t550;
    *(uint8_t*)0x7fff001fed15 = t551;
    *(uint8_t*)0x7fff001fed14 = t552;
    *(uint8_t*)0x7fff001fed13 = t553;
    *(uint8_t*)0x7fff001fed12 = t554;
    *(uint8_t*)0x7fff001fed11 = t555;
    *(uint64_t*)0x7fff001fed10 = v15692;

    // 0x180d44043: mov qword ptr [rbp - 0x130], r11
    *(uint8_t*)0x7fff001fed07 = t556;
    *(uint8_t*)0x7fff001fed06 = t557;
    *(uint8_t*)0x7fff001fed05 = t558;
    *(uint8_t*)0x7fff001fed04 = t559;
    *(uint8_t*)0x7fff001fed03 = t560;
    *(uint8_t*)0x7fff001fed02 = t561;
    *(uint8_t*)0x7fff001fed01 = t562;
    *(uint64_t*)0x7fff001fed00 = v15634;

    // 0x180d44050: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t563;
    *(uint8_t*)0x7fff001fed0e = t564;
    *(uint8_t*)0x7fff001fed0d = t565;
    *(uint8_t*)0x7fff001fed0c = t566;
    *(uint8_t*)0x7fff001fed0b = t567;
    *(uint8_t*)0x7fff001fed0a = t568;
    *(uint8_t*)0x7fff001fed09 = t569;
    *(uint64_t*)0x7fff001fed08 = v15708;

    // 0x180d4409f: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v15847;

    // 0x180d440b5: cmp rcx, rdx
    *(bytes<0>*)<sym> = v15838;

    // 0x180d440bf: mov qword ptr [r11 + rdi], r14
    *(uint8_t*)0x7fff001fed87 = t570;
    *(uint8_t*)0x7fff001fed86 = t571;
    *(uint8_t*)0x7fff001fed85 = t572;
    *(uint8_t*)0x7fff001fed84 = t573;
    *(uint8_t*)0x7fff001fed83 = t574;
    *(uint8_t*)0x7fff001fed82 = t575;
    *(uint8_t*)0x7fff001fed81 = t576;
    *(uint64_t*)0x7fff001fed80 = v15565;

    // 0x180d440c3: cmp rdx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180d440d2: mov qword ptr [r11 + rdi], rdx
    *(uint8_t*)0x7fff001fed87 = t577;
    *(uint8_t*)0x7fff001fed86 = t578;
    *(uint8_t*)0x7fff001fed85 = t579;
    *(uint8_t*)0x7fff001fed84 = t580;
    *(uint8_t*)0x7fff001fed83 = t581;
    *(uint8_t*)0x7fff001fed82 = t582;
    *(uint8_t*)0x7fff001fed81 = t583;
    *(uint64_t*)0x7fff001fed80 = v15942;

    // 0x180d44171: mov qword ptr [rbp - 0x110], r15
    *(uint8_t*)0x7fff001fed27 = 0x6e;
    *(uint8_t*)0x7fff001fed26 = 0xc2;
    *(uint8_t*)0x7fff001fed25 = 0x1a;
    *(uint8_t*)0x7fff001fed24 = 0x23;
    *(uint8_t*)0x7fff001fed23 = 0xec;
    *(uint8_t*)0x7fff001fed22 = 0xc7;
    *(uint8_t*)0x7fff001fed21 = 0x44;
    *(uint64_t*)0x7fff001fed20 = v16132;

    // 0x180d4418b: mov qword ptr [rbp - 0x108], rbx
    *(uint8_t*)0x7fff001fed2f = 0xba;
    *(uint8_t*)0x7fff001fed2e = 0x8e;
    *(uint8_t*)0x7fff001fed2d = 0xe0;
    *(uint8_t*)0x7fff001fed2c = 0x37;
    *(uint8_t*)0x7fff001fed2b = 0x82;
    *(uint8_t*)0x7fff001fed2a = 0x8f;
    *(uint8_t*)0x7fff001fed29 = 0x2d;
    *(uint64_t*)0x7fff001fed28 = v16161;

    // 0x180d441d1: mov qword ptr [r15 + rdi], rcx
    *(uint8_t*)0x7fff001fed87 = t584;
    *(uint8_t*)0x7fff001fed86 = t585;
    *(uint8_t*)0x7fff001fed85 = t586;
    *(uint8_t*)0x7fff001fed84 = t587;
    *(uint8_t*)0x7fff001fed83 = t588;
    *(uint8_t*)0x7fff001fed82 = t589;
    *(uint8_t*)0x7fff001fed81 = t590;
    *(uint64_t*)0x7fff001fed80 = v16239;

    // 0x180d441e3: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001fed80 = v16256;

    // 0x180d44202: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x833ad62d333f800a;

    // 0x180d4423a: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = 0xae;
    *(uint8_t*)0x7fff001fedb6 = 0x94;
    *(uint8_t*)0x7fff001fedb5 = 0x61;
    *(uint8_t*)0x7fff001fedb4 = 0x3d;
    *(uint8_t*)0x7fff001fedb3 = 0x33;
    *(uint8_t*)0x7fff001fedb2 = 0xf;
    *(uint8_t*)0x7fff001fedb1 = 0x54;
    *(uint64_t*)0x7fff001fedb0 = v16375;

    // 0x180d44244: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v15875;

    // 0x180d4425b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v16319;

    // 0x180d443ac: mov qword ptr [r11 + rsi], rcx
    *(uint8_t*)0x7fff001fed87 = 0xe4;
    *(uint8_t*)0x7fff001fed86 = 0xec;
    *(uint8_t*)0x7fff001fed85 = 0xb1;
    *(uint8_t*)0x7fff001fed84 = 0x9c;
    *(uint8_t*)0x7fff001fed83 = 0x4;
    *(uint8_t*)0x7fff001fed82 = 0xa1;
    *(uint8_t*)0x7fff001fed81 = 0xc7;
    *(uint64_t*)0x7fff001fed80 = v16801;

    // 0x180d443bc: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = t591;
    *(uint8_t*)0x7fff001fedc6 = t592;
    *(uint8_t*)0x7fff001fedc5 = t593;
    *(uint8_t*)0x7fff001fedc4 = t594;
    *(uint8_t*)0x7fff001fedc3 = t595;
    *(uint8_t*)0x7fff001fedc2 = t596;
    *(uint8_t*)0x7fff001fedc1 = t597;
    *(uint64_t*)0x7fff001fedc0 = v16836;

    // 0x180d4440e: mov qword ptr [rsi], rax
    *(uint8_t*)0x7fff001fee47 = 0xd6;
    *(uint8_t*)0x7fff001fee46 = 0x8b;
    *(uint8_t*)0x7fff001fee45 = 0xd5;
    *(uint8_t*)0x7fff001fee44 = 0x3;
    *(uint8_t*)0x7fff001fee43 = 0x9;
    *(uint8_t*)0x7fff001fee42 = 0xf1;
    *(uint8_t*)0x7fff001fee41 = 0x9f;
    *(uint64_t*)0x7fff001fee40 = v16946;

    // 0x180d4441f: mov qword ptr [rbp - 8], r14
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v16739;

    // 0x180d4443b: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v16818;

    // 0x180d4444d: mov qword ptr [rsi + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t598;
    *(uint8_t*)0x7fff001fee4e = t599;
    *(uint8_t*)0x7fff001fee4d = t600;
    *(uint8_t*)0x7fff001fee4c = t601;
    *(uint8_t*)0x7fff001fee4b = t602;
    *(uint8_t*)0x7fff001fee4a = t603;
    *(uint8_t*)0x7fff001fee49 = t604;
    *(uint64_t*)0x7fff001fee48 = v17033;

    // 0x180d44451: test rdi, rdi
    *(bytes<0>*)<sym> = v17031;

    // 0x180d445b6: cmp r13, rax
    *(bytes<0>*)<sym> = 0x833ad62d333f800a;

    // 0x180d445bc: mov dword ptr [rbp - 0x40], ecx
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint32_t*)0x7fff001fedf0 = 0x1;

    // 0x180d445cb: cmp qword ptr [rbp - 0x108], rax
    *(bytes<0>*)<sym> = 0x879e53a4507d9c1c;

    // 0x180d445d5: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x180d445e4: cmp qword ptr [rbp - 0x110], rax
    *(bytes<0>*)<sym> = 0x9971fdeb9fe436ad;

    // 0x180d445ee: mov dword ptr [rbp - 0x60], ecx
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint32_t*)0x7fff001fedd0 = 0x1;

    // 0x180d445fd: cmp qword ptr [rbp - 0x120], rax
    *(bytes<0>*)<sym> = t605;

    // 0x180d44627: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x64be4bf9aeac0b85;

    // 0x180d4463a: mov r9d, eax
    *(bytes<0>*)<sym> = t606;

    // 0x180d4463d: and r9d, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x180d44640: lea r11d, [r12 + rax]
    *(bytes<0>*)<sym> = t606;

    // 0x180d44644: and r11d, ecx
    *(bytes<0>*)<sym> = t608;

    // 0x180d44647: mov ecx, eax
    *(bytes<0>*)<sym> = t606;

    // 0x180d44649: shr ecx, 0x14
    *(bytes<0>*)<sym> = t609;

    // 0x180d4464c: mov qword ptr [rbp - 0x58], r12
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v17060;

    // 0x180d44657: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180d4465e: shl r14d, 0x14
    *(bytes<0>*)<sym> = t610;

    // 0x180d44662: or r14d, r11d
    *(bytes<0>*)<sym> = t611;

    // 0x180d446f4: cmp r12, r13
    *(bytes<0>*)<sym> = 0xffffffff001ff000;

    // 0x180d446fe: cmp r15, r13
    *(bytes<0>*)<sym> = 0xfffffffffffffa68;

    // 0x180d4476b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v17577;

    // 0x180d447db: or qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001fecff = 0xfb;
    *(uint8_t*)0x7fff001fecfe = 0xd7;
    *(uint8_t*)0x7fff001fecfd = 0xff;
    *(uint8_t*)0x7fff001fecfc = 0xff;
    *(uint8_t*)0x7fff001fecfb = 0xb3;
    *(uint8_t*)0x7fff001fecfa = 0x7f;
    *(uint8_t*)0x7fff001fecf9 = 0xff;
    *(uint64_t*)0x7fff001fecf8 = 0xfbd7ffffb37ffff4;

    // 0x180d44937: or qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t612;
    *(uint8_t*)0x7fff001fed06 = t613;
    *(uint8_t*)0x7fff001fed05 = t614;
    *(uint8_t*)0x7fff001fed04 = t615;
    *(uint8_t*)0x7fff001fed03 = t616;
    *(uint8_t*)0x7fff001fed02 = t617;
    *(uint8_t*)0x7fff001fed01 = t618;
    *(uint64_t*)0x7fff001fed00 = t619;

    // 0x180d44945: mov qword ptr [r12 + 0x38], rax
    *(uint8_t*)0x7fff001fee7f = t620;
    *(uint8_t*)0x7fff001fee7e = t621;
    *(uint8_t*)0x7fff001fee7d = t622;
    *(uint8_t*)0x7fff001fee7c = t623;
    *(uint8_t*)0x7fff001fee7b = t624;
    *(uint8_t*)0x7fff001fee7a = t625;
    *(uint8_t*)0x7fff001fee79 = t626;
    *(uint64_t*)0x7fff001fee78 = v17661;

    // 0x180d4494a: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xf5;
    *(uint64_t*)0x7fff001feeb8 = v17902;

    // 0x180d4494f: mov qword ptr [r12 + 0x80], r11
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint64_t*)0x7fff001feec0 = v18099;

    // 0x180d4495a: and edi, edx
    *(bytes<0>*)<sym> = t627;

    // 0x180d44971: mov edx, edi
    *(bytes<0>*)<sym> = t628;

    // 0x180d44973: and edx, eax
    *(bytes<0>*)<sym> = t629;

    // 0x180d4497f: mov qword ptr [r12 + 0xb8], rdx
    *(uint8_t*)0x7fff001feeff = t630;
    *(uint8_t*)0x7fff001feefe = t631;
    *(uint8_t*)0x7fff001feefd = t632;
    *(uint8_t*)0x7fff001feefc = t633;
    *(uint8_t*)0x7fff001feefb = t634;
    *(uint8_t*)0x7fff001feefa = t635;
    *(uint8_t*)0x7fff001feef9 = t636;
    *(uint64_t*)0x7fff001feef8 = v18254;

    // 0x180d44a0d: mov qword ptr [r12 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = t637;
    *(uint8_t*)0x7fff001fef36 = t638;
    *(uint8_t*)0x7fff001fef35 = t639;
    *(uint8_t*)0x7fff001fef34 = t640;
    *(uint8_t*)0x7fff001fef33 = t641;
    *(uint8_t*)0x7fff001fef32 = t642;
    *(uint8_t*)0x7fff001fef31 = t643;
    *(uint64_t*)0x7fff001fef30 = v18423;

    // 0x180d44a41: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v18484;

    // 0x180d44ac8: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t644;
    *(uint8_t*)0x7fff001fef66 = t645;
    *(uint8_t*)0x7fff001fef65 = t646;
    *(uint8_t*)0x7fff001fef64 = t647;
    *(uint8_t*)0x7fff001fef63 = t648;
    *(uint8_t*)0x7fff001fef62 = t649;
    *(uint8_t*)0x7fff001fef61 = t650;
    *(uint64_t*)0x7fff001fef60 = v18621;

    // 0x180d44aef: mov qword ptr [r12 + 0x138], rdx
    *(uint8_t*)0x7fff001fef7f = t651;
    *(uint8_t*)0x7fff001fef7e = t652;
    *(uint8_t*)0x7fff001fef7d = t653;
    *(uint8_t*)0x7fff001fef7c = t654;
    *(uint8_t*)0x7fff001fef7b = t655;
    *(uint8_t*)0x7fff001fef7a = t656;
    *(uint8_t*)0x7fff001fef79 = t657;
    *(uint64_t*)0x7fff001fef78 = v18654;

    // 0x180d44b85: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v18833;

    // 0x180d44c0d: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x3d;
    *(uint8_t*)0x7fff001fefde = 0xa3;
    *(uint8_t*)0x7fff001fefdd = 0xec;
    *(uint8_t*)0x7fff001fefdc = 0x48;
    *(uint8_t*)0x7fff001fefdb = 0xaa;
    *(uint8_t*)0x7fff001fefda = 0x69;
    *(uint8_t*)0x7fff001fefd9 = 0x10;
    *(uint64_t*)0x7fff001fefd8 = v18976;

    // 0x1803ad046: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xd0;
    *(uint64_t*)0x7fff001fee38 = 0x1803ad04b;

    // 0x1803ad053: call 0x1802925d0
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xd0;
    *(uint64_t*)0x7fff001feff8 = 0x1803ad058;

    // 0x1802925f3: cmp r8, 0xf
    *(bytes<0>*)<sym> = t658;

    // 0x180292684: cmp r8, 0x20
    *(bytes<0>*)<sym> = t659;

    // 0x180292696: cmp dword ptr [rip + 0x7797b], 3
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x180292880: cmp r8, qword ptr [rip + 0x77799]
    *(bytes<0>*)<sym> = t660;

    // 0x180292889: test byte ptr [rip + 0x77944], 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x1802928aa: cmp r8, 0x80
    *(bytes<0>*)<sym> = t190;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff5af = 0x0;
    *(uint8_t*)0x7fff001ff5ae = 0x0;
    *(uint8_t*)0x7fff001ff5ad = 0x0;
    *(uint8_t*)0x7fff001ff5ac = 0x0;
    *(uint8_t*)0x7fff001ff5ab = 0x0;
    *(uint8_t*)0x7fff001ff5aa = 0x0;
    *(uint8_t*)0x7fff001ff5a9 = 0x0;
    *(uint8_t*)0x7fff001ff5a8 = 0x0;
    *(uint8_t*)0x7fff001ff5a7 = 0x0;
    *(uint8_t*)0x7fff001ff5a6 = 0x0;
    *(uint8_t*)0x7fff001ff5a5 = 0x0;
    *(uint8_t*)0x7fff001ff5a4 = 0x0;
    *(uint8_t*)0x7fff001ff5a3 = 0x0;
    *(uint8_t*)0x7fff001ff5a2 = 0x0;
    *(uint8_t*)0x7fff001ff5a1 = 0x0;
    *(uint128_t*)0x7fff001ff5a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff5bf = 0x0;
    *(uint8_t*)0x7fff001ff5be = 0x0;
    *(uint8_t*)0x7fff001ff5bd = 0x0;
    *(uint8_t*)0x7fff001ff5bc = 0x0;
    *(uint8_t*)0x7fff001ff5bb = 0x0;
    *(uint8_t*)0x7fff001ff5ba = 0x0;
    *(uint8_t*)0x7fff001ff5b9 = 0x0;
    *(uint8_t*)0x7fff001ff5b8 = 0x0;
    *(uint8_t*)0x7fff001ff5b7 = 0x0;
    *(uint8_t*)0x7fff001ff5b6 = 0x0;
    *(uint8_t*)0x7fff001ff5b5 = 0x0;
    *(uint8_t*)0x7fff001ff5b4 = 0x0;
    *(uint8_t*)0x7fff001ff5b3 = 0x0;
    *(uint8_t*)0x7fff001ff5b2 = 0x0;
    *(uint8_t*)0x7fff001ff5b1 = 0x0;
    *(uint128_t*)0x7fff001ff5b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff5cf = 0x0;
    *(uint8_t*)0x7fff001ff5ce = 0x0;
    *(uint8_t*)0x7fff001ff5cd = 0x0;
    *(uint8_t*)0x7fff001ff5cc = 0x0;
    *(uint8_t*)0x7fff001ff5cb = 0x0;
    *(uint8_t*)0x7fff001ff5ca = 0x0;
    *(uint8_t*)0x7fff001ff5c9 = 0x0;
    *(uint8_t*)0x7fff001ff5c8 = 0x0;
    *(uint8_t*)0x7fff001ff5c7 = 0x0;
    *(uint8_t*)0x7fff001ff5c6 = 0x0;
    *(uint8_t*)0x7fff001ff5c5 = 0x0;
    *(uint8_t*)0x7fff001ff5c4 = 0x0;
    *(uint8_t*)0x7fff001ff5c3 = 0x0;
    *(uint8_t*)0x7fff001ff5c2 = 0x0;
    *(uint8_t*)0x7fff001ff5c1 = 0x0;
    *(uint128_t*)0x7fff001ff5c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff5df = 0x0;
    *(uint8_t*)0x7fff001ff5de = 0x0;
    *(uint8_t*)0x7fff001ff5dd = 0x0;
    *(uint8_t*)0x7fff001ff5dc = 0x0;
    *(uint8_t*)0x7fff001ff5db = 0x0;
    *(uint8_t*)0x7fff001ff5da = 0x0;
    *(uint8_t*)0x7fff001ff5d9 = 0x0;
    *(uint8_t*)0x7fff001ff5d8 = 0x0;
    *(uint8_t*)0x7fff001ff5d7 = 0x0;
    *(uint8_t*)0x7fff001ff5d6 = 0x0;
    *(uint8_t*)0x7fff001ff5d5 = 0x0;
    *(uint8_t*)0x7fff001ff5d4 = 0x0;
    *(uint8_t*)0x7fff001ff5d3 = 0x0;
    *(uint8_t*)0x7fff001ff5d2 = 0x0;
    *(uint8_t*)0x7fff001ff5d1 = 0x0;
    *(uint128_t*)0x7fff001ff5d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff5ef = 0x0;
    *(uint8_t*)0x7fff001ff5ee = 0x0;
    *(uint8_t*)0x7fff001ff5ed = 0x0;
    *(uint8_t*)0x7fff001ff5ec = 0x0;
    *(uint8_t*)0x7fff001ff5eb = 0x0;
    *(uint8_t*)0x7fff001ff5ea = 0x0;
    *(uint8_t*)0x7fff001ff5e9 = 0x0;
    *(uint8_t*)0x7fff001ff5e8 = 0x0;
    *(uint8_t*)0x7fff001ff5e7 = 0x0;
    *(uint8_t*)0x7fff001ff5e6 = 0x0;
    *(uint8_t*)0x7fff001ff5e5 = 0x0;
    *(uint8_t*)0x7fff001ff5e4 = 0x0;
    *(uint8_t*)0x7fff001ff5e3 = 0x0;
    *(uint8_t*)0x7fff001ff5e2 = 0x0;
    *(uint8_t*)0x7fff001ff5e1 = 0x0;
    *(uint128_t*)0x7fff001ff5e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff5ff = 0x0;
    *(uint8_t*)0x7fff001ff5fe = 0x0;
    *(uint8_t*)0x7fff001ff5fd = 0x0;
    *(uint8_t*)0x7fff001ff5fc = 0x0;
    *(uint8_t*)0x7fff001ff5fb = 0x0;
    *(uint8_t*)0x7fff001ff5fa = 0x0;
    *(uint8_t*)0x7fff001ff5f9 = 0x0;
    *(uint8_t*)0x7fff001ff5f8 = 0x0;
    *(uint8_t*)0x7fff001ff5f7 = 0x0;
    *(uint8_t*)0x7fff001ff5f6 = 0x0;
    *(uint8_t*)0x7fff001ff5f5 = 0x0;
    *(uint8_t*)0x7fff001ff5f4 = 0x0;
    *(uint8_t*)0x7fff001ff5f3 = 0x0;
    *(uint8_t*)0x7fff001ff5f2 = 0x0;
    *(uint8_t*)0x7fff001ff5f1 = 0x0;
    *(uint128_t*)0x7fff001ff5f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff60f = 0x0;
    *(uint8_t*)0x7fff001ff60e = 0x0;
    *(uint8_t*)0x7fff001ff60d = 0x0;
    *(uint8_t*)0x7fff001ff60c = 0x0;
    *(uint8_t*)0x7fff001ff60b = 0x0;
    *(uint8_t*)0x7fff001ff60a = 0x0;
    *(uint8_t*)0x7fff001ff609 = 0x0;
    *(uint8_t*)0x7fff001ff608 = 0x0;
    *(uint8_t*)0x7fff001ff607 = 0x0;
    *(uint8_t*)0x7fff001ff606 = 0x0;
    *(uint8_t*)0x7fff001ff605 = 0x0;
    *(uint8_t*)0x7fff001ff604 = 0x0;
    *(uint8_t*)0x7fff001ff603 = 0x0;
    *(uint8_t*)0x7fff001ff602 = 0x0;
    *(uint8_t*)0x7fff001ff601 = 0x0;
    *(uint128_t*)0x7fff001ff600 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff61f = 0x0;
    *(uint8_t*)0x7fff001ff61e = 0x0;
    *(uint8_t*)0x7fff001ff61d = 0x0;
    *(uint8_t*)0x7fff001ff61c = 0x0;
    *(uint8_t*)0x7fff001ff61b = 0x0;
    *(uint8_t*)0x7fff001ff61a = 0x0;
    *(uint8_t*)0x7fff001ff619 = 0x0;
    *(uint8_t*)0x7fff001ff618 = 0x0;
    *(uint8_t*)0x7fff001ff617 = 0x0;
    *(uint8_t*)0x7fff001ff616 = 0x0;
    *(uint8_t*)0x7fff001ff615 = 0x0;
    *(uint8_t*)0x7fff001ff614 = 0x0;
    *(uint8_t*)0x7fff001ff613 = 0x0;
    *(uint8_t*)0x7fff001ff612 = 0x0;
    *(uint8_t*)0x7fff001ff611 = 0x0;
    *(uint128_t*)0x7fff001ff610 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t191;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff62f = 0x0;
    *(uint8_t*)0x7fff001ff62e = 0x0;
    *(uint8_t*)0x7fff001ff62d = 0x0;
    *(uint8_t*)0x7fff001ff62c = 0x0;
    *(uint8_t*)0x7fff001ff62b = 0x0;
    *(uint8_t*)0x7fff001ff62a = 0x0;
    *(uint8_t*)0x7fff001ff629 = 0x0;
    *(uint8_t*)0x7fff001ff628 = 0x0;
    *(uint8_t*)0x7fff001ff627 = 0x0;
    *(uint8_t*)0x7fff001ff626 = 0x0;
    *(uint8_t*)0x7fff001ff625 = 0x0;
    *(uint8_t*)0x7fff001ff624 = 0x0;
    *(uint8_t*)0x7fff001ff623 = 0x0;
    *(uint8_t*)0x7fff001ff622 = 0x0;
    *(uint8_t*)0x7fff001ff621 = 0x0;
    *(uint128_t*)0x7fff001ff620 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff63f = 0x0;
    *(uint8_t*)0x7fff001ff63e = 0x0;
    *(uint8_t*)0x7fff001ff63d = 0x0;
    *(uint8_t*)0x7fff001ff63c = 0x0;
    *(uint8_t*)0x7fff001ff63b = 0x0;
    *(uint8_t*)0x7fff001ff63a = 0x0;
    *(uint8_t*)0x7fff001ff639 = 0x0;
    *(uint8_t*)0x7fff001ff638 = 0x0;
    *(uint8_t*)0x7fff001ff637 = 0x0;
    *(uint8_t*)0x7fff001ff636 = 0x0;
    *(uint8_t*)0x7fff001ff635 = 0x0;
    *(uint8_t*)0x7fff001ff634 = 0x0;
    *(uint8_t*)0x7fff001ff633 = 0x0;
    *(uint8_t*)0x7fff001ff632 = 0x0;
    *(uint8_t*)0x7fff001ff631 = 0x0;
    *(uint128_t*)0x7fff001ff630 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff64f = 0x0;
    *(uint8_t*)0x7fff001ff64e = 0x0;
    *(uint8_t*)0x7fff001ff64d = 0x0;
    *(uint8_t*)0x7fff001ff64c = 0x0;
    *(uint8_t*)0x7fff001ff64b = 0x0;
    *(uint8_t*)0x7fff001ff64a = 0x0;
    *(uint8_t*)0x7fff001ff649 = 0x0;
    *(uint8_t*)0x7fff001ff648 = 0x0;
    *(uint8_t*)0x7fff001ff647 = 0x0;
    *(uint8_t*)0x7fff001ff646 = 0x0;
    *(uint8_t*)0x7fff001ff645 = 0x0;
    *(uint8_t*)0x7fff001ff644 = 0x0;
    *(uint8_t*)0x7fff001ff643 = 0x0;
    *(uint8_t*)0x7fff001ff642 = 0x0;
    *(uint8_t*)0x7fff001ff641 = 0x0;
    *(uint128_t*)0x7fff001ff640 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff65f = 0x0;
    *(uint8_t*)0x7fff001ff65e = 0x0;
    *(uint8_t*)0x7fff001ff65d = 0x0;
    *(uint8_t*)0x7fff001ff65c = 0x0;
    *(uint8_t*)0x7fff001ff65b = 0x0;
    *(uint8_t*)0x7fff001ff65a = 0x0;
    *(uint8_t*)0x7fff001ff659 = 0x0;
    *(uint8_t*)0x7fff001ff658 = 0x0;
    *(uint8_t*)0x7fff001ff657 = 0x0;
    *(uint8_t*)0x7fff001ff656 = 0x0;
    *(uint8_t*)0x7fff001ff655 = 0x0;
    *(uint8_t*)0x7fff001ff654 = 0x0;
    *(uint8_t*)0x7fff001ff653 = 0x0;
    *(uint8_t*)0x7fff001ff652 = 0x0;
    *(uint8_t*)0x7fff001ff651 = 0x0;
    *(uint128_t*)0x7fff001ff650 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff66f = 0x0;
    *(uint8_t*)0x7fff001ff66e = 0x0;
    *(uint8_t*)0x7fff001ff66d = 0x0;
    *(uint8_t*)0x7fff001ff66c = 0x0;
    *(uint8_t*)0x7fff001ff66b = 0x0;
    *(uint8_t*)0x7fff001ff66a = 0x0;
    *(uint8_t*)0x7fff001ff669 = 0x0;
    *(uint8_t*)0x7fff001ff668 = 0x0;
    *(uint8_t*)0x7fff001ff667 = 0x0;
    *(uint8_t*)0x7fff001ff666 = 0x0;
    *(uint8_t*)0x7fff001ff665 = 0x0;
    *(uint8_t*)0x7fff001ff664 = 0x0;
    *(uint8_t*)0x7fff001ff663 = 0x0;
    *(uint8_t*)0x7fff001ff662 = 0x0;
    *(uint8_t*)0x7fff001ff661 = 0x0;
    *(uint128_t*)0x7fff001ff660 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff67f = 0x0;
    *(uint8_t*)0x7fff001ff67e = 0x0;
    *(uint8_t*)0x7fff001ff67d = 0x0;
    *(uint8_t*)0x7fff001ff67c = 0x0;
    *(uint8_t*)0x7fff001ff67b = 0x0;
    *(uint8_t*)0x7fff001ff67a = 0x0;
    *(uint8_t*)0x7fff001ff679 = 0x0;
    *(uint8_t*)0x7fff001ff678 = 0x0;
    *(uint8_t*)0x7fff001ff677 = 0x0;
    *(uint8_t*)0x7fff001ff676 = 0x0;
    *(uint8_t*)0x7fff001ff675 = 0x0;
    *(uint8_t*)0x7fff001ff674 = 0x0;
    *(uint8_t*)0x7fff001ff673 = 0x0;
    *(uint8_t*)0x7fff001ff672 = 0x0;
    *(uint8_t*)0x7fff001ff671 = 0x0;
    *(uint128_t*)0x7fff001ff670 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff68f = 0x0;
    *(uint8_t*)0x7fff001ff68e = 0x0;
    *(uint8_t*)0x7fff001ff68d = 0x0;
    *(uint8_t*)0x7fff001ff68c = 0x0;
    *(uint8_t*)0x7fff001ff68b = 0x0;
    *(uint8_t*)0x7fff001ff68a = 0x0;
    *(uint8_t*)0x7fff001ff689 = 0x0;
    *(uint8_t*)0x7fff001ff688 = 0x0;
    *(uint8_t*)0x7fff001ff687 = 0x0;
    *(uint8_t*)0x7fff001ff686 = 0x0;
    *(uint8_t*)0x7fff001ff685 = 0x0;
    *(uint8_t*)0x7fff001ff684 = 0x0;
    *(uint8_t*)0x7fff001ff683 = 0x0;
    *(uint8_t*)0x7fff001ff682 = 0x0;
    *(uint8_t*)0x7fff001ff681 = 0x0;
    *(uint128_t*)0x7fff001ff680 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff69f = 0x0;
    *(uint8_t*)0x7fff001ff69e = 0x0;
    *(uint8_t*)0x7fff001ff69d = 0x0;
    *(uint8_t*)0x7fff001ff69c = 0x0;
    *(uint8_t*)0x7fff001ff69b = 0x0;
    *(uint8_t*)0x7fff001ff69a = 0x0;
    *(uint8_t*)0x7fff001ff699 = 0x0;
    *(uint8_t*)0x7fff001ff698 = 0x0;
    *(uint8_t*)0x7fff001ff697 = 0x0;
    *(uint8_t*)0x7fff001ff696 = 0x0;
    *(uint8_t*)0x7fff001ff695 = 0x0;
    *(uint8_t*)0x7fff001ff694 = 0x0;
    *(uint8_t*)0x7fff001ff693 = 0x0;
    *(uint8_t*)0x7fff001ff692 = 0x0;
    *(uint8_t*)0x7fff001ff691 = 0x0;
    *(uint128_t*)0x7fff001ff690 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t192;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff6af = 0x0;
    *(uint8_t*)0x7fff001ff6ae = 0x0;
    *(uint8_t*)0x7fff001ff6ad = 0x0;
    *(uint8_t*)0x7fff001ff6ac = 0x0;
    *(uint8_t*)0x7fff001ff6ab = 0x0;
    *(uint8_t*)0x7fff001ff6aa = 0x0;
    *(uint8_t*)0x7fff001ff6a9 = 0x0;
    *(uint8_t*)0x7fff001ff6a8 = 0x0;
    *(uint8_t*)0x7fff001ff6a7 = 0x0;
    *(uint8_t*)0x7fff001ff6a6 = 0x0;
    *(uint8_t*)0x7fff001ff6a5 = 0x0;
    *(uint8_t*)0x7fff001ff6a4 = 0x0;
    *(uint8_t*)0x7fff001ff6a3 = 0x0;
    *(uint8_t*)0x7fff001ff6a2 = 0x0;
    *(uint8_t*)0x7fff001ff6a1 = 0x0;
    *(uint128_t*)0x7fff001ff6a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff6bf = 0x0;
    *(uint8_t*)0x7fff001ff6be = 0x0;
    *(uint8_t*)0x7fff001ff6bd = 0x0;
    *(uint8_t*)0x7fff001ff6bc = 0x0;
    *(uint8_t*)0x7fff001ff6bb = 0x0;
    *(uint8_t*)0x7fff001ff6ba = 0x0;
    *(uint8_t*)0x7fff001ff6b9 = 0x0;
    *(uint8_t*)0x7fff001ff6b8 = 0x0;
    *(uint8_t*)0x7fff001ff6b7 = 0x0;
    *(uint8_t*)0x7fff001ff6b6 = 0x0;
    *(uint8_t*)0x7fff001ff6b5 = 0x0;
    *(uint8_t*)0x7fff001ff6b4 = 0x0;
    *(uint8_t*)0x7fff001ff6b3 = 0x0;
    *(uint8_t*)0x7fff001ff6b2 = 0x0;
    *(uint8_t*)0x7fff001ff6b1 = 0x0;
    *(uint128_t*)0x7fff001ff6b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff6cf = 0x0;
    *(uint8_t*)0x7fff001ff6ce = 0x0;
    *(uint8_t*)0x7fff001ff6cd = 0x0;
    *(uint8_t*)0x7fff001ff6cc = 0x0;
    *(uint8_t*)0x7fff001ff6cb = 0x0;
    *(uint8_t*)0x7fff001ff6ca = 0x0;
    *(uint8_t*)0x7fff001ff6c9 = 0x0;
    *(uint8_t*)0x7fff001ff6c8 = 0x0;
    *(uint8_t*)0x7fff001ff6c7 = 0x0;
    *(uint8_t*)0x7fff001ff6c6 = 0x0;
    *(uint8_t*)0x7fff001ff6c5 = 0x0;
    *(uint8_t*)0x7fff001ff6c4 = 0x0;
    *(uint8_t*)0x7fff001ff6c3 = 0x0;
    *(uint8_t*)0x7fff001ff6c2 = 0x0;
    *(uint8_t*)0x7fff001ff6c1 = 0x0;
    *(uint128_t*)0x7fff001ff6c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff6df = 0x0;
    *(uint8_t*)0x7fff001ff6de = 0x0;
    *(uint8_t*)0x7fff001ff6dd = 0x0;
    *(uint8_t*)0x7fff001ff6dc = 0x0;
    *(uint8_t*)0x7fff001ff6db = 0x0;
    *(uint8_t*)0x7fff001ff6da = 0x0;
    *(uint8_t*)0x7fff001ff6d9 = 0x0;
    *(uint8_t*)0x7fff001ff6d8 = 0x0;
    *(uint8_t*)0x7fff001ff6d7 = 0x0;
    *(uint8_t*)0x7fff001ff6d6 = 0x0;
    *(uint8_t*)0x7fff001ff6d5 = 0x0;
    *(uint8_t*)0x7fff001ff6d4 = 0x0;
    *(uint8_t*)0x7fff001ff6d3 = 0x0;
    *(uint8_t*)0x7fff001ff6d2 = 0x0;
    *(uint8_t*)0x7fff001ff6d1 = 0x0;
    *(uint128_t*)0x7fff001ff6d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff6ef = 0x0;
    *(uint8_t*)0x7fff001ff6ee = 0x0;
    *(uint8_t*)0x7fff001ff6ed = 0x0;
    *(uint8_t*)0x7fff001ff6ec = 0x0;
    *(uint8_t*)0x7fff001ff6eb = 0x0;
    *(uint8_t*)0x7fff001ff6ea = 0x0;
    *(uint8_t*)0x7fff001ff6e9 = 0x0;
    *(uint8_t*)0x7fff001ff6e8 = 0x0;
    *(uint8_t*)0x7fff001ff6e7 = 0x0;
    *(uint8_t*)0x7fff001ff6e6 = 0x0;
    *(uint8_t*)0x7fff001ff6e5 = 0x0;
    *(uint8_t*)0x7fff001ff6e4 = 0x0;
    *(uint8_t*)0x7fff001ff6e3 = 0x0;
    *(uint8_t*)0x7fff001ff6e2 = 0x0;
    *(uint8_t*)0x7fff001ff6e1 = 0x0;
    *(uint128_t*)0x7fff001ff6e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff6ff = 0x0;
    *(uint8_t*)0x7fff001ff6fe = 0x0;
    *(uint8_t*)0x7fff001ff6fd = 0x0;
    *(uint8_t*)0x7fff001ff6fc = 0x0;
    *(uint8_t*)0x7fff001ff6fb = 0x0;
    *(uint8_t*)0x7fff001ff6fa = 0x0;
    *(uint8_t*)0x7fff001ff6f9 = 0x0;
    *(uint8_t*)0x7fff001ff6f8 = 0x0;
    *(uint8_t*)0x7fff001ff6f7 = 0x0;
    *(uint8_t*)0x7fff001ff6f6 = 0x0;
    *(uint8_t*)0x7fff001ff6f5 = 0x0;
    *(uint8_t*)0x7fff001ff6f4 = 0x0;
    *(uint8_t*)0x7fff001ff6f3 = 0x0;
    *(uint8_t*)0x7fff001ff6f2 = 0x0;
    *(uint8_t*)0x7fff001ff6f1 = 0x0;
    *(uint128_t*)0x7fff001ff6f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff70f = 0x0;
    *(uint8_t*)0x7fff001ff70e = 0x0;
    *(uint8_t*)0x7fff001ff70d = 0x0;
    *(uint8_t*)0x7fff001ff70c = 0x0;
    *(uint8_t*)0x7fff001ff70b = 0x0;
    *(uint8_t*)0x7fff001ff70a = 0x0;
    *(uint8_t*)0x7fff001ff709 = 0x0;
    *(uint8_t*)0x7fff001ff708 = 0x0;
    *(uint8_t*)0x7fff001ff707 = 0x0;
    *(uint8_t*)0x7fff001ff706 = 0x0;
    *(uint8_t*)0x7fff001ff705 = 0x0;
    *(uint8_t*)0x7fff001ff704 = 0x0;
    *(uint8_t*)0x7fff001ff703 = 0x0;
    *(uint8_t*)0x7fff001ff702 = 0x0;
    *(uint8_t*)0x7fff001ff701 = 0x0;
    *(uint128_t*)0x7fff001ff700 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff71f = 0x0;
    *(uint8_t*)0x7fff001ff71e = 0x0;
    *(uint8_t*)0x7fff001ff71d = 0x0;
    *(uint8_t*)0x7fff001ff71c = 0x0;
    *(uint8_t*)0x7fff001ff71b = 0x0;
    *(uint8_t*)0x7fff001ff71a = 0x0;
    *(uint8_t*)0x7fff001ff719 = 0x0;
    *(uint8_t*)0x7fff001ff718 = 0x0;
    *(uint8_t*)0x7fff001ff717 = 0x0;
    *(uint8_t*)0x7fff001ff716 = 0x0;
    *(uint8_t*)0x7fff001ff715 = 0x0;
    *(uint8_t*)0x7fff001ff714 = 0x0;
    *(uint8_t*)0x7fff001ff713 = 0x0;
    *(uint8_t*)0x7fff001ff712 = 0x0;
    *(uint8_t*)0x7fff001ff711 = 0x0;
    *(uint128_t*)0x7fff001ff710 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t193;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff72f = 0x0;
    *(uint8_t*)0x7fff001ff72e = 0x0;
    *(uint8_t*)0x7fff001ff72d = 0x0;
    *(uint8_t*)0x7fff001ff72c = 0x0;
    *(uint8_t*)0x7fff001ff72b = 0x0;
    *(uint8_t*)0x7fff001ff72a = 0x0;
    *(uint8_t*)0x7fff001ff729 = 0x0;
    *(uint8_t*)0x7fff001ff728 = 0x0;
    *(uint8_t*)0x7fff001ff727 = 0x0;
    *(uint8_t*)0x7fff001ff726 = 0x0;
    *(uint8_t*)0x7fff001ff725 = 0x0;
    *(uint8_t*)0x7fff001ff724 = 0x0;
    *(uint8_t*)0x7fff001ff723 = 0x0;
    *(uint8_t*)0x7fff001ff722 = 0x0;
    *(uint8_t*)0x7fff001ff721 = 0x0;
    *(uint128_t*)0x7fff001ff720 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff73f = 0x0;
    *(uint8_t*)0x7fff001ff73e = 0x0;
    *(uint8_t*)0x7fff001ff73d = 0x0;
    *(uint8_t*)0x7fff001ff73c = 0x0;
    *(uint8_t*)0x7fff001ff73b = 0x0;
    *(uint8_t*)0x7fff001ff73a = 0x0;
    *(uint8_t*)0x7fff001ff739 = 0x0;
    *(uint8_t*)0x7fff001ff738 = 0x0;
    *(uint8_t*)0x7fff001ff737 = 0x0;
    *(uint8_t*)0x7fff001ff736 = 0x0;
    *(uint8_t*)0x7fff001ff735 = 0x0;
    *(uint8_t*)0x7fff001ff734 = 0x0;
    *(uint8_t*)0x7fff001ff733 = 0x0;
    *(uint8_t*)0x7fff001ff732 = 0x0;
    *(uint8_t*)0x7fff001ff731 = 0x0;
    *(uint128_t*)0x7fff001ff730 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff74f = 0x0;
    *(uint8_t*)0x7fff001ff74e = 0x0;
    *(uint8_t*)0x7fff001ff74d = 0x0;
    *(uint8_t*)0x7fff001ff74c = 0x0;
    *(uint8_t*)0x7fff001ff74b = 0x0;
    *(uint8_t*)0x7fff001ff74a = 0x0;
    *(uint8_t*)0x7fff001ff749 = 0x0;
    *(uint8_t*)0x7fff001ff748 = 0x0;
    *(uint8_t*)0x7fff001ff747 = 0x0;
    *(uint8_t*)0x7fff001ff746 = 0x0;
    *(uint8_t*)0x7fff001ff745 = 0x0;
    *(uint8_t*)0x7fff001ff744 = 0x0;
    *(uint8_t*)0x7fff001ff743 = 0x0;
    *(uint8_t*)0x7fff001ff742 = 0x0;
    *(uint8_t*)0x7fff001ff741 = 0x0;
    *(uint128_t*)0x7fff001ff740 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff75f = 0x0;
    *(uint8_t*)0x7fff001ff75e = 0x0;
    *(uint8_t*)0x7fff001ff75d = 0x0;
    *(uint8_t*)0x7fff001ff75c = 0x0;
    *(uint8_t*)0x7fff001ff75b = 0x0;
    *(uint8_t*)0x7fff001ff75a = 0x0;
    *(uint8_t*)0x7fff001ff759 = 0x0;
    *(uint8_t*)0x7fff001ff758 = 0x0;
    *(uint8_t*)0x7fff001ff757 = 0x0;
    *(uint8_t*)0x7fff001ff756 = 0x0;
    *(uint8_t*)0x7fff001ff755 = 0x0;
    *(uint8_t*)0x7fff001ff754 = 0x0;
    *(uint8_t*)0x7fff001ff753 = 0x0;
    *(uint8_t*)0x7fff001ff752 = 0x0;
    *(uint8_t*)0x7fff001ff751 = 0x0;
    *(uint128_t*)0x7fff001ff750 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff76f = 0x0;
    *(uint8_t*)0x7fff001ff76e = 0x0;
    *(uint8_t*)0x7fff001ff76d = 0x0;
    *(uint8_t*)0x7fff001ff76c = 0x0;
    *(uint8_t*)0x7fff001ff76b = 0x0;
    *(uint8_t*)0x7fff001ff76a = 0x0;
    *(uint8_t*)0x7fff001ff769 = 0x0;
    *(uint8_t*)0x7fff001ff768 = 0x0;
    *(uint8_t*)0x7fff001ff767 = 0x0;
    *(uint8_t*)0x7fff001ff766 = 0x0;
    *(uint8_t*)0x7fff001ff765 = 0x0;
    *(uint8_t*)0x7fff001ff764 = 0x0;
    *(uint8_t*)0x7fff001ff763 = 0x0;
    *(uint8_t*)0x7fff001ff762 = 0x0;
    *(uint8_t*)0x7fff001ff761 = 0x0;
    *(uint128_t*)0x7fff001ff760 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff77f = 0x0;
    *(uint8_t*)0x7fff001ff77e = 0x0;
    *(uint8_t*)0x7fff001ff77d = 0x0;
    *(uint8_t*)0x7fff001ff77c = 0x0;
    *(uint8_t*)0x7fff001ff77b = 0x0;
    *(uint8_t*)0x7fff001ff77a = 0x0;
    *(uint8_t*)0x7fff001ff779 = 0x0;
    *(uint8_t*)0x7fff001ff778 = 0x0;
    *(uint8_t*)0x7fff001ff777 = 0x0;
    *(uint8_t*)0x7fff001ff776 = 0x0;
    *(uint8_t*)0x7fff001ff775 = 0x0;
    *(uint8_t*)0x7fff001ff774 = 0x0;
    *(uint8_t*)0x7fff001ff773 = 0x0;
    *(uint8_t*)0x7fff001ff772 = 0x0;
    *(uint8_t*)0x7fff001ff771 = 0x0;
    *(uint128_t*)0x7fff001ff770 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff78f = 0x0;
    *(uint8_t*)0x7fff001ff78e = 0x0;
    *(uint8_t*)0x7fff001ff78d = 0x0;
    *(uint8_t*)0x7fff001ff78c = 0x0;
    *(uint8_t*)0x7fff001ff78b = 0x0;
    *(uint8_t*)0x7fff001ff78a = 0x0;
    *(uint8_t*)0x7fff001ff789 = 0x0;
    *(uint8_t*)0x7fff001ff788 = 0x0;
    *(uint8_t*)0x7fff001ff787 = 0x0;
    *(uint8_t*)0x7fff001ff786 = 0x0;
    *(uint8_t*)0x7fff001ff785 = 0x0;
    *(uint8_t*)0x7fff001ff784 = 0x0;
    *(uint8_t*)0x7fff001ff783 = 0x0;
    *(uint8_t*)0x7fff001ff782 = 0x0;
    *(uint8_t*)0x7fff001ff781 = 0x0;
    *(uint128_t*)0x7fff001ff780 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff79f = 0x0;
    *(uint8_t*)0x7fff001ff79e = 0x0;
    *(uint8_t*)0x7fff001ff79d = 0x0;
    *(uint8_t*)0x7fff001ff79c = 0x0;
    *(uint8_t*)0x7fff001ff79b = 0x0;
    *(uint8_t*)0x7fff001ff79a = 0x0;
    *(uint8_t*)0x7fff001ff799 = 0x0;
    *(uint8_t*)0x7fff001ff798 = 0x0;
    *(uint8_t*)0x7fff001ff797 = 0x0;
    *(uint8_t*)0x7fff001ff796 = 0x0;
    *(uint8_t*)0x7fff001ff795 = 0x0;
    *(uint8_t*)0x7fff001ff794 = 0x0;
    *(uint8_t*)0x7fff001ff793 = 0x0;
    *(uint8_t*)0x7fff001ff792 = 0x0;
    *(uint8_t*)0x7fff001ff791 = 0x0;
    *(uint128_t*)0x7fff001ff790 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t194;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff7af = 0x0;
    *(uint8_t*)0x7fff001ff7ae = 0x0;
    *(uint8_t*)0x7fff001ff7ad = 0x0;
    *(uint8_t*)0x7fff001ff7ac = 0x0;
    *(uint8_t*)0x7fff001ff7ab = 0x0;
    *(uint8_t*)0x7fff001ff7aa = 0x0;
    *(uint8_t*)0x7fff001ff7a9 = 0x0;
    *(uint8_t*)0x7fff001ff7a8 = 0x0;
    *(uint8_t*)0x7fff001ff7a7 = 0x0;
    *(uint8_t*)0x7fff001ff7a6 = 0x0;
    *(uint8_t*)0x7fff001ff7a5 = 0x0;
    *(uint8_t*)0x7fff001ff7a4 = 0x0;
    *(uint8_t*)0x7fff001ff7a3 = 0x0;
    *(uint8_t*)0x7fff001ff7a2 = 0x0;
    *(uint8_t*)0x7fff001ff7a1 = 0x0;
    *(uint128_t*)0x7fff001ff7a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff7bf = 0x0;
    *(uint8_t*)0x7fff001ff7be = 0x0;
    *(uint8_t*)0x7fff001ff7bd = 0x0;
    *(uint8_t*)0x7fff001ff7bc = 0x0;
    *(uint8_t*)0x7fff001ff7bb = 0x0;
    *(uint8_t*)0x7fff001ff7ba = 0x0;
    *(uint8_t*)0x7fff001ff7b9 = 0x0;
    *(uint8_t*)0x7fff001ff7b8 = 0x0;
    *(uint8_t*)0x7fff001ff7b7 = 0x0;
    *(uint8_t*)0x7fff001ff7b6 = 0x0;
    *(uint8_t*)0x7fff001ff7b5 = 0x0;
    *(uint8_t*)0x7fff001ff7b4 = 0x0;
    *(uint8_t*)0x7fff001ff7b3 = 0x0;
    *(uint8_t*)0x7fff001ff7b2 = 0x0;
    *(uint8_t*)0x7fff001ff7b1 = 0x0;
    *(uint128_t*)0x7fff001ff7b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff7cf = 0x0;
    *(uint8_t*)0x7fff001ff7ce = 0x0;
    *(uint8_t*)0x7fff001ff7cd = 0x0;
    *(uint8_t*)0x7fff001ff7cc = 0x0;
    *(uint8_t*)0x7fff001ff7cb = 0x0;
    *(uint8_t*)0x7fff001ff7ca = 0x0;
    *(uint8_t*)0x7fff001ff7c9 = 0x0;
    *(uint8_t*)0x7fff001ff7c8 = 0x0;
    *(uint8_t*)0x7fff001ff7c7 = 0x0;
    *(uint8_t*)0x7fff001ff7c6 = 0x0;
    *(uint8_t*)0x7fff001ff7c5 = 0x0;
    *(uint8_t*)0x7fff001ff7c4 = 0x0;
    *(uint8_t*)0x7fff001ff7c3 = 0x0;
    *(uint8_t*)0x7fff001ff7c2 = 0x0;
    *(uint8_t*)0x7fff001ff7c1 = 0x0;
    *(uint128_t*)0x7fff001ff7c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff7df = 0x0;
    *(uint8_t*)0x7fff001ff7de = 0x0;
    *(uint8_t*)0x7fff001ff7dd = 0x0;
    *(uint8_t*)0x7fff001ff7dc = 0x0;
    *(uint8_t*)0x7fff001ff7db = 0x0;
    *(uint8_t*)0x7fff001ff7da = 0x0;
    *(uint8_t*)0x7fff001ff7d9 = 0x0;
    *(uint8_t*)0x7fff001ff7d8 = 0x0;
    *(uint8_t*)0x7fff001ff7d7 = 0x0;
    *(uint8_t*)0x7fff001ff7d6 = 0x0;
    *(uint8_t*)0x7fff001ff7d5 = 0x0;
    *(uint8_t*)0x7fff001ff7d4 = 0x0;
    *(uint8_t*)0x7fff001ff7d3 = 0x0;
    *(uint8_t*)0x7fff001ff7d2 = 0x0;
    *(uint8_t*)0x7fff001ff7d1 = 0x0;
    *(uint128_t*)0x7fff001ff7d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff7ef = 0x0;
    *(uint8_t*)0x7fff001ff7ee = 0x0;
    *(uint8_t*)0x7fff001ff7ed = 0x0;
    *(uint8_t*)0x7fff001ff7ec = 0x0;
    *(uint8_t*)0x7fff001ff7eb = 0x0;
    *(uint8_t*)0x7fff001ff7ea = 0x0;
    *(uint8_t*)0x7fff001ff7e9 = 0x0;
    *(uint8_t*)0x7fff001ff7e8 = 0x0;
    *(uint8_t*)0x7fff001ff7e7 = 0x0;
    *(uint8_t*)0x7fff001ff7e6 = 0x0;
    *(uint8_t*)0x7fff001ff7e5 = 0x0;
    *(uint8_t*)0x7fff001ff7e4 = 0x0;
    *(uint8_t*)0x7fff001ff7e3 = 0x0;
    *(uint8_t*)0x7fff001ff7e2 = 0x0;
    *(uint8_t*)0x7fff001ff7e1 = 0x0;
    *(uint128_t*)0x7fff001ff7e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff7ff = 0x0;
    *(uint8_t*)0x7fff001ff7fe = 0x0;
    *(uint8_t*)0x7fff001ff7fd = 0x0;
    *(uint8_t*)0x7fff001ff7fc = 0x0;
    *(uint8_t*)0x7fff001ff7fb = 0x0;
    *(uint8_t*)0x7fff001ff7fa = 0x0;
    *(uint8_t*)0x7fff001ff7f9 = 0x0;
    *(uint8_t*)0x7fff001ff7f8 = 0x0;
    *(uint8_t*)0x7fff001ff7f7 = 0x0;
    *(uint8_t*)0x7fff001ff7f6 = 0x0;
    *(uint8_t*)0x7fff001ff7f5 = 0x0;
    *(uint8_t*)0x7fff001ff7f4 = 0x0;
    *(uint8_t*)0x7fff001ff7f3 = 0x0;
    *(uint8_t*)0x7fff001ff7f2 = 0x0;
    *(uint8_t*)0x7fff001ff7f1 = 0x0;
    *(uint128_t*)0x7fff001ff7f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff80f = 0x0;
    *(uint8_t*)0x7fff001ff80e = 0x0;
    *(uint8_t*)0x7fff001ff80d = 0x0;
    *(uint8_t*)0x7fff001ff80c = 0x0;
    *(uint8_t*)0x7fff001ff80b = 0x0;
    *(uint8_t*)0x7fff001ff80a = 0x0;
    *(uint8_t*)0x7fff001ff809 = 0x0;
    *(uint8_t*)0x7fff001ff808 = 0x0;
    *(uint8_t*)0x7fff001ff807 = 0x0;
    *(uint8_t*)0x7fff001ff806 = 0x0;
    *(uint8_t*)0x7fff001ff805 = 0x0;
    *(uint8_t*)0x7fff001ff804 = 0x0;
    *(uint8_t*)0x7fff001ff803 = 0x0;
    *(uint8_t*)0x7fff001ff802 = 0x0;
    *(uint8_t*)0x7fff001ff801 = 0x0;
    *(uint128_t*)0x7fff001ff800 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff81f = 0x0;
    *(uint8_t*)0x7fff001ff81e = 0x0;
    *(uint8_t*)0x7fff001ff81d = 0x0;
    *(uint8_t*)0x7fff001ff81c = 0x0;
    *(uint8_t*)0x7fff001ff81b = 0x0;
    *(uint8_t*)0x7fff001ff81a = 0x0;
    *(uint8_t*)0x7fff001ff819 = 0x0;
    *(uint8_t*)0x7fff001ff818 = 0x0;
    *(uint8_t*)0x7fff001ff817 = 0x0;
    *(uint8_t*)0x7fff001ff816 = 0x0;
    *(uint8_t*)0x7fff001ff815 = 0x0;
    *(uint8_t*)0x7fff001ff814 = 0x0;
    *(uint8_t*)0x7fff001ff813 = 0x0;
    *(uint8_t*)0x7fff001ff812 = 0x0;
    *(uint8_t*)0x7fff001ff811 = 0x0;
    *(uint128_t*)0x7fff001ff810 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t195;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff82f = 0x0;
    *(uint8_t*)0x7fff001ff82e = 0x0;
    *(uint8_t*)0x7fff001ff82d = 0x0;
    *(uint8_t*)0x7fff001ff82c = 0x0;
    *(uint8_t*)0x7fff001ff82b = 0x0;
    *(uint8_t*)0x7fff001ff82a = 0x0;
    *(uint8_t*)0x7fff001ff829 = 0x0;
    *(uint8_t*)0x7fff001ff828 = 0x0;
    *(uint8_t*)0x7fff001ff827 = 0x0;
    *(uint8_t*)0x7fff001ff826 = 0x0;
    *(uint8_t*)0x7fff001ff825 = 0x0;
    *(uint8_t*)0x7fff001ff824 = 0x0;
    *(uint8_t*)0x7fff001ff823 = 0x0;
    *(uint8_t*)0x7fff001ff822 = 0x0;
    *(uint8_t*)0x7fff001ff821 = 0x0;
    *(uint128_t*)0x7fff001ff820 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff83f = 0x0;
    *(uint8_t*)0x7fff001ff83e = 0x0;
    *(uint8_t*)0x7fff001ff83d = 0x0;
    *(uint8_t*)0x7fff001ff83c = 0x0;
    *(uint8_t*)0x7fff001ff83b = 0x0;
    *(uint8_t*)0x7fff001ff83a = 0x0;
    *(uint8_t*)0x7fff001ff839 = 0x0;
    *(uint8_t*)0x7fff001ff838 = 0x0;
    *(uint8_t*)0x7fff001ff837 = 0x0;
    *(uint8_t*)0x7fff001ff836 = 0x0;
    *(uint8_t*)0x7fff001ff835 = 0x0;
    *(uint8_t*)0x7fff001ff834 = 0x0;
    *(uint8_t*)0x7fff001ff833 = 0x0;
    *(uint8_t*)0x7fff001ff832 = 0x0;
    *(uint8_t*)0x7fff001ff831 = 0x0;
    *(uint128_t*)0x7fff001ff830 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff84f = 0x0;
    *(uint8_t*)0x7fff001ff84e = 0x0;
    *(uint8_t*)0x7fff001ff84d = 0x0;
    *(uint8_t*)0x7fff001ff84c = 0x0;
    *(uint8_t*)0x7fff001ff84b = 0x0;
    *(uint8_t*)0x7fff001ff84a = 0x0;
    *(uint8_t*)0x7fff001ff849 = 0x0;
    *(uint8_t*)0x7fff001ff848 = 0x0;
    *(uint8_t*)0x7fff001ff847 = 0x0;
    *(uint8_t*)0x7fff001ff846 = 0x0;
    *(uint8_t*)0x7fff001ff845 = 0x0;
    *(uint8_t*)0x7fff001ff844 = 0x0;
    *(uint8_t*)0x7fff001ff843 = 0x0;
    *(uint8_t*)0x7fff001ff842 = 0x0;
    *(uint8_t*)0x7fff001ff841 = 0x0;
    *(uint128_t*)0x7fff001ff840 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff85f = 0x0;
    *(uint8_t*)0x7fff001ff85e = 0x0;
    *(uint8_t*)0x7fff001ff85d = 0x0;
    *(uint8_t*)0x7fff001ff85c = 0x0;
    *(uint8_t*)0x7fff001ff85b = 0x0;
    *(uint8_t*)0x7fff001ff85a = 0x0;
    *(uint8_t*)0x7fff001ff859 = 0x0;
    *(uint8_t*)0x7fff001ff858 = 0x0;
    *(uint8_t*)0x7fff001ff857 = 0x0;
    *(uint8_t*)0x7fff001ff856 = 0x0;
    *(uint8_t*)0x7fff001ff855 = 0x0;
    *(uint8_t*)0x7fff001ff854 = 0x0;
    *(uint8_t*)0x7fff001ff853 = 0x0;
    *(uint8_t*)0x7fff001ff852 = 0x0;
    *(uint8_t*)0x7fff001ff851 = 0x0;
    *(uint128_t*)0x7fff001ff850 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff86f = 0x0;
    *(uint8_t*)0x7fff001ff86e = 0x0;
    *(uint8_t*)0x7fff001ff86d = 0x0;
    *(uint8_t*)0x7fff001ff86c = 0x0;
    *(uint8_t*)0x7fff001ff86b = 0x0;
    *(uint8_t*)0x7fff001ff86a = 0x0;
    *(uint8_t*)0x7fff001ff869 = 0x0;
    *(uint8_t*)0x7fff001ff868 = 0x0;
    *(uint8_t*)0x7fff001ff867 = 0x0;
    *(uint8_t*)0x7fff001ff866 = 0x0;
    *(uint8_t*)0x7fff001ff865 = 0x0;
    *(uint8_t*)0x7fff001ff864 = 0x0;
    *(uint8_t*)0x7fff001ff863 = 0x0;
    *(uint8_t*)0x7fff001ff862 = 0x0;
    *(uint8_t*)0x7fff001ff861 = 0x0;
    *(uint128_t*)0x7fff001ff860 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff87f = 0x0;
    *(uint8_t*)0x7fff001ff87e = 0x0;
    *(uint8_t*)0x7fff001ff87d = 0x0;
    *(uint8_t*)0x7fff001ff87c = 0x0;
    *(uint8_t*)0x7fff001ff87b = 0x0;
    *(uint8_t*)0x7fff001ff87a = 0x0;
    *(uint8_t*)0x7fff001ff879 = 0x0;
    *(uint8_t*)0x7fff001ff878 = 0x0;
    *(uint8_t*)0x7fff001ff877 = 0x0;
    *(uint8_t*)0x7fff001ff876 = 0x0;
    *(uint8_t*)0x7fff001ff875 = 0x0;
    *(uint8_t*)0x7fff001ff874 = 0x0;
    *(uint8_t*)0x7fff001ff873 = 0x0;
    *(uint8_t*)0x7fff001ff872 = 0x0;
    *(uint8_t*)0x7fff001ff871 = 0x0;
    *(uint128_t*)0x7fff001ff870 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff88f = 0x0;
    *(uint8_t*)0x7fff001ff88e = 0x0;
    *(uint8_t*)0x7fff001ff88d = 0x0;
    *(uint8_t*)0x7fff001ff88c = 0x0;
    *(uint8_t*)0x7fff001ff88b = 0x0;
    *(uint8_t*)0x7fff001ff88a = 0x0;
    *(uint8_t*)0x7fff001ff889 = 0x0;
    *(uint8_t*)0x7fff001ff888 = 0x0;
    *(uint8_t*)0x7fff001ff887 = 0x0;
    *(uint8_t*)0x7fff001ff886 = 0x0;
    *(uint8_t*)0x7fff001ff885 = 0x0;
    *(uint8_t*)0x7fff001ff884 = 0x0;
    *(uint8_t*)0x7fff001ff883 = 0x0;
    *(uint8_t*)0x7fff001ff882 = 0x0;
    *(uint8_t*)0x7fff001ff881 = 0x0;
    *(uint128_t*)0x7fff001ff880 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff89f = 0x0;
    *(uint8_t*)0x7fff001ff89e = 0x0;
    *(uint8_t*)0x7fff001ff89d = 0x0;
    *(uint8_t*)0x7fff001ff89c = 0x0;
    *(uint8_t*)0x7fff001ff89b = 0x0;
    *(uint8_t*)0x7fff001ff89a = 0x0;
    *(uint8_t*)0x7fff001ff899 = 0x0;
    *(uint8_t*)0x7fff001ff898 = 0x0;
    *(uint8_t*)0x7fff001ff897 = 0x0;
    *(uint8_t*)0x7fff001ff896 = 0x0;
    *(uint8_t*)0x7fff001ff895 = 0x0;
    *(uint8_t*)0x7fff001ff894 = 0x0;
    *(uint8_t*)0x7fff001ff893 = 0x0;
    *(uint8_t*)0x7fff001ff892 = 0x0;
    *(uint8_t*)0x7fff001ff891 = 0x0;
    *(uint128_t*)0x7fff001ff890 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t196;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff8af = 0x0;
    *(uint8_t*)0x7fff001ff8ae = 0x0;
    *(uint8_t*)0x7fff001ff8ad = 0x0;
    *(uint8_t*)0x7fff001ff8ac = 0x0;
    *(uint8_t*)0x7fff001ff8ab = 0x0;
    *(uint8_t*)0x7fff001ff8aa = 0x0;
    *(uint8_t*)0x7fff001ff8a9 = 0x0;
    *(uint8_t*)0x7fff001ff8a8 = 0x0;
    *(uint8_t*)0x7fff001ff8a7 = 0x0;
    *(uint8_t*)0x7fff001ff8a6 = 0x0;
    *(uint8_t*)0x7fff001ff8a5 = 0x0;
    *(uint8_t*)0x7fff001ff8a4 = 0x0;
    *(uint8_t*)0x7fff001ff8a3 = 0x0;
    *(uint8_t*)0x7fff001ff8a2 = 0x0;
    *(uint8_t*)0x7fff001ff8a1 = 0x0;
    *(uint128_t*)0x7fff001ff8a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff8bf = 0x0;
    *(uint8_t*)0x7fff001ff8be = 0x0;
    *(uint8_t*)0x7fff001ff8bd = 0x0;
    *(uint8_t*)0x7fff001ff8bc = 0x0;
    *(uint8_t*)0x7fff001ff8bb = 0x0;
    *(uint8_t*)0x7fff001ff8ba = 0x0;
    *(uint8_t*)0x7fff001ff8b9 = 0x0;
    *(uint8_t*)0x7fff001ff8b8 = 0x0;
    *(uint8_t*)0x7fff001ff8b7 = 0x0;
    *(uint8_t*)0x7fff001ff8b6 = 0x0;
    *(uint8_t*)0x7fff001ff8b5 = 0x0;
    *(uint8_t*)0x7fff001ff8b4 = 0x0;
    *(uint8_t*)0x7fff001ff8b3 = 0x0;
    *(uint8_t*)0x7fff001ff8b2 = 0x0;
    *(uint8_t*)0x7fff001ff8b1 = 0x0;
    *(uint128_t*)0x7fff001ff8b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff8cf = 0x0;
    *(uint8_t*)0x7fff001ff8ce = 0x0;
    *(uint8_t*)0x7fff001ff8cd = 0x0;
    *(uint8_t*)0x7fff001ff8cc = 0x0;
    *(uint8_t*)0x7fff001ff8cb = 0x0;
    *(uint8_t*)0x7fff001ff8ca = 0x0;
    *(uint8_t*)0x7fff001ff8c9 = 0x0;
    *(uint8_t*)0x7fff001ff8c8 = 0x0;
    *(uint8_t*)0x7fff001ff8c7 = 0x0;
    *(uint8_t*)0x7fff001ff8c6 = 0x0;
    *(uint8_t*)0x7fff001ff8c5 = 0x0;
    *(uint8_t*)0x7fff001ff8c4 = 0x0;
    *(uint8_t*)0x7fff001ff8c3 = 0x0;
    *(uint8_t*)0x7fff001ff8c2 = 0x0;
    *(uint8_t*)0x7fff001ff8c1 = 0x0;
    *(uint128_t*)0x7fff001ff8c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff8df = 0x0;
    *(uint8_t*)0x7fff001ff8de = 0x0;
    *(uint8_t*)0x7fff001ff8dd = 0x0;
    *(uint8_t*)0x7fff001ff8dc = 0x0;
    *(uint8_t*)0x7fff001ff8db = 0x0;
    *(uint8_t*)0x7fff001ff8da = 0x0;
    *(uint8_t*)0x7fff001ff8d9 = 0x0;
    *(uint8_t*)0x7fff001ff8d8 = 0x0;
    *(uint8_t*)0x7fff001ff8d7 = 0x0;
    *(uint8_t*)0x7fff001ff8d6 = 0x0;
    *(uint8_t*)0x7fff001ff8d5 = 0x0;
    *(uint8_t*)0x7fff001ff8d4 = 0x0;
    *(uint8_t*)0x7fff001ff8d3 = 0x0;
    *(uint8_t*)0x7fff001ff8d2 = 0x0;
    *(uint8_t*)0x7fff001ff8d1 = 0x0;
    *(uint128_t*)0x7fff001ff8d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff8ef = 0x0;
    *(uint8_t*)0x7fff001ff8ee = 0x0;
    *(uint8_t*)0x7fff001ff8ed = 0x0;
    *(uint8_t*)0x7fff001ff8ec = 0x0;
    *(uint8_t*)0x7fff001ff8eb = 0x0;
    *(uint8_t*)0x7fff001ff8ea = 0x0;
    *(uint8_t*)0x7fff001ff8e9 = 0x0;
    *(uint8_t*)0x7fff001ff8e8 = 0x0;
    *(uint8_t*)0x7fff001ff8e7 = 0x0;
    *(uint8_t*)0x7fff001ff8e6 = 0x0;
    *(uint8_t*)0x7fff001ff8e5 = 0x0;
    *(uint8_t*)0x7fff001ff8e4 = 0x0;
    *(uint8_t*)0x7fff001ff8e3 = 0x0;
    *(uint8_t*)0x7fff001ff8e2 = 0x0;
    *(uint8_t*)0x7fff001ff8e1 = 0x0;
    *(uint128_t*)0x7fff001ff8e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff8ff = 0x0;
    *(uint8_t*)0x7fff001ff8fe = 0x0;
    *(uint8_t*)0x7fff001ff8fd = 0x0;
    *(uint8_t*)0x7fff001ff8fc = 0x0;
    *(uint8_t*)0x7fff001ff8fb = 0x0;
    *(uint8_t*)0x7fff001ff8fa = 0x0;
    *(uint8_t*)0x7fff001ff8f9 = 0x0;
    *(uint8_t*)0x7fff001ff8f8 = 0x0;
    *(uint8_t*)0x7fff001ff8f7 = 0x0;
    *(uint8_t*)0x7fff001ff8f6 = 0x0;
    *(uint8_t*)0x7fff001ff8f5 = 0x0;
    *(uint8_t*)0x7fff001ff8f4 = 0x0;
    *(uint8_t*)0x7fff001ff8f3 = 0x0;
    *(uint8_t*)0x7fff001ff8f2 = 0x0;
    *(uint8_t*)0x7fff001ff8f1 = 0x0;
    *(uint128_t*)0x7fff001ff8f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff90f = 0x0;
    *(uint8_t*)0x7fff001ff90e = 0x0;
    *(uint8_t*)0x7fff001ff90d = 0x0;
    *(uint8_t*)0x7fff001ff90c = 0x0;
    *(uint8_t*)0x7fff001ff90b = 0x0;
    *(uint8_t*)0x7fff001ff90a = 0x0;
    *(uint8_t*)0x7fff001ff909 = 0x0;
    *(uint8_t*)0x7fff001ff908 = 0x0;
    *(uint8_t*)0x7fff001ff907 = 0x0;
    *(uint8_t*)0x7fff001ff906 = 0x0;
    *(uint8_t*)0x7fff001ff905 = 0x0;
    *(uint8_t*)0x7fff001ff904 = 0x0;
    *(uint8_t*)0x7fff001ff903 = 0x0;
    *(uint8_t*)0x7fff001ff902 = 0x0;
    *(uint8_t*)0x7fff001ff901 = 0x0;
    *(uint128_t*)0x7fff001ff900 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff91f = 0x0;
    *(uint8_t*)0x7fff001ff91e = 0x0;
    *(uint8_t*)0x7fff001ff91d = 0x0;
    *(uint8_t*)0x7fff001ff91c = 0x0;
    *(uint8_t*)0x7fff001ff91b = 0x0;
    *(uint8_t*)0x7fff001ff91a = 0x0;
    *(uint8_t*)0x7fff001ff919 = 0x0;
    *(uint8_t*)0x7fff001ff918 = 0x0;
    *(uint8_t*)0x7fff001ff917 = 0x0;
    *(uint8_t*)0x7fff001ff916 = 0x0;
    *(uint8_t*)0x7fff001ff915 = 0x0;
    *(uint8_t*)0x7fff001ff914 = 0x0;
    *(uint8_t*)0x7fff001ff913 = 0x0;
    *(uint8_t*)0x7fff001ff912 = 0x0;
    *(uint8_t*)0x7fff001ff911 = 0x0;
    *(uint128_t*)0x7fff001ff910 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t197;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff92f = 0x0;
    *(uint8_t*)0x7fff001ff92e = 0x0;
    *(uint8_t*)0x7fff001ff92d = 0x0;
    *(uint8_t*)0x7fff001ff92c = 0x0;
    *(uint8_t*)0x7fff001ff92b = 0x0;
    *(uint8_t*)0x7fff001ff92a = 0x0;
    *(uint8_t*)0x7fff001ff929 = 0x0;
    *(uint8_t*)0x7fff001ff928 = 0x0;
    *(uint8_t*)0x7fff001ff927 = 0x0;
    *(uint8_t*)0x7fff001ff926 = 0x0;
    *(uint8_t*)0x7fff001ff925 = 0x0;
    *(uint8_t*)0x7fff001ff924 = 0x0;
    *(uint8_t*)0x7fff001ff923 = 0x0;
    *(uint8_t*)0x7fff001ff922 = 0x0;
    *(uint8_t*)0x7fff001ff921 = 0x0;
    *(uint128_t*)0x7fff001ff920 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff93f = 0x0;
    *(uint8_t*)0x7fff001ff93e = 0x0;
    *(uint8_t*)0x7fff001ff93d = 0x0;
    *(uint8_t*)0x7fff001ff93c = 0x0;
    *(uint8_t*)0x7fff001ff93b = 0x0;
    *(uint8_t*)0x7fff001ff93a = 0x0;
    *(uint8_t*)0x7fff001ff939 = 0x0;
    *(uint8_t*)0x7fff001ff938 = 0x0;
    *(uint8_t*)0x7fff001ff937 = 0x0;
    *(uint8_t*)0x7fff001ff936 = 0x0;
    *(uint8_t*)0x7fff001ff935 = 0x0;
    *(uint8_t*)0x7fff001ff934 = 0x0;
    *(uint8_t*)0x7fff001ff933 = 0x0;
    *(uint8_t*)0x7fff001ff932 = 0x0;
    *(uint8_t*)0x7fff001ff931 = 0x0;
    *(uint128_t*)0x7fff001ff930 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff94f = 0x0;
    *(uint8_t*)0x7fff001ff94e = 0x0;
    *(uint8_t*)0x7fff001ff94d = 0x0;
    *(uint8_t*)0x7fff001ff94c = 0x0;
    *(uint8_t*)0x7fff001ff94b = 0x0;
    *(uint8_t*)0x7fff001ff94a = 0x0;
    *(uint8_t*)0x7fff001ff949 = 0x0;
    *(uint8_t*)0x7fff001ff948 = 0x0;
    *(uint8_t*)0x7fff001ff947 = 0x0;
    *(uint8_t*)0x7fff001ff946 = 0x0;
    *(uint8_t*)0x7fff001ff945 = 0x0;
    *(uint8_t*)0x7fff001ff944 = 0x0;
    *(uint8_t*)0x7fff001ff943 = 0x0;
    *(uint8_t*)0x7fff001ff942 = 0x0;
    *(uint8_t*)0x7fff001ff941 = 0x0;
    *(uint128_t*)0x7fff001ff940 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff95f = 0x0;
    *(uint8_t*)0x7fff001ff95e = 0x0;
    *(uint8_t*)0x7fff001ff95d = 0x0;
    *(uint8_t*)0x7fff001ff95c = 0x0;
    *(uint8_t*)0x7fff001ff95b = 0x0;
    *(uint8_t*)0x7fff001ff95a = 0x0;
    *(uint8_t*)0x7fff001ff959 = 0x0;
    *(uint8_t*)0x7fff001ff958 = 0x0;
    *(uint8_t*)0x7fff001ff957 = 0x0;
    *(uint8_t*)0x7fff001ff956 = 0x0;
    *(uint8_t*)0x7fff001ff955 = 0x0;
    *(uint8_t*)0x7fff001ff954 = 0x0;
    *(uint8_t*)0x7fff001ff953 = 0x0;
    *(uint8_t*)0x7fff001ff952 = 0x0;
    *(uint8_t*)0x7fff001ff951 = 0x0;
    *(uint128_t*)0x7fff001ff950 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff96f = 0x0;
    *(uint8_t*)0x7fff001ff96e = 0x0;
    *(uint8_t*)0x7fff001ff96d = 0x0;
    *(uint8_t*)0x7fff001ff96c = 0x0;
    *(uint8_t*)0x7fff001ff96b = 0x0;
    *(uint8_t*)0x7fff001ff96a = 0x0;
    *(uint8_t*)0x7fff001ff969 = 0x0;
    *(uint8_t*)0x7fff001ff968 = 0x0;
    *(uint8_t*)0x7fff001ff967 = 0x0;
    *(uint8_t*)0x7fff001ff966 = 0x0;
    *(uint8_t*)0x7fff001ff965 = 0x0;
    *(uint8_t*)0x7fff001ff964 = 0x0;
    *(uint8_t*)0x7fff001ff963 = 0x0;
    *(uint8_t*)0x7fff001ff962 = 0x0;
    *(uint8_t*)0x7fff001ff961 = 0x0;
    *(uint128_t*)0x7fff001ff960 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff97f = 0x0;
    *(uint8_t*)0x7fff001ff97e = 0x0;
    *(uint8_t*)0x7fff001ff97d = 0x0;
    *(uint8_t*)0x7fff001ff97c = 0x0;
    *(uint8_t*)0x7fff001ff97b = 0x0;
    *(uint8_t*)0x7fff001ff97a = 0x0;
    *(uint8_t*)0x7fff001ff979 = 0x0;
    *(uint8_t*)0x7fff001ff978 = 0x0;
    *(uint8_t*)0x7fff001ff977 = 0x0;
    *(uint8_t*)0x7fff001ff976 = 0x0;
    *(uint8_t*)0x7fff001ff975 = 0x0;
    *(uint8_t*)0x7fff001ff974 = 0x0;
    *(uint8_t*)0x7fff001ff973 = 0x0;
    *(uint8_t*)0x7fff001ff972 = 0x0;
    *(uint8_t*)0x7fff001ff971 = 0x0;
    *(uint128_t*)0x7fff001ff970 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ff98f = 0x0;
    *(uint8_t*)0x7fff001ff98e = 0x0;
    *(uint8_t*)0x7fff001ff98d = 0x0;
    *(uint8_t*)0x7fff001ff98c = 0x0;
    *(uint8_t*)0x7fff001ff98b = 0x0;
    *(uint8_t*)0x7fff001ff98a = 0x0;
    *(uint8_t*)0x7fff001ff989 = 0x0;
    *(uint8_t*)0x7fff001ff988 = 0x0;
    *(uint8_t*)0x7fff001ff987 = 0x0;
    *(uint8_t*)0x7fff001ff986 = 0x0;
    *(uint8_t*)0x7fff001ff985 = 0x0;
    *(uint8_t*)0x7fff001ff984 = 0x0;
    *(uint8_t*)0x7fff001ff983 = 0x0;
    *(uint8_t*)0x7fff001ff982 = 0x0;
    *(uint8_t*)0x7fff001ff981 = 0x0;
    *(uint128_t*)0x7fff001ff980 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ff99f = 0x0;
    *(uint8_t*)0x7fff001ff99e = 0x0;
    *(uint8_t*)0x7fff001ff99d = 0x0;
    *(uint8_t*)0x7fff001ff99c = 0x0;
    *(uint8_t*)0x7fff001ff99b = 0x0;
    *(uint8_t*)0x7fff001ff99a = 0x0;
    *(uint8_t*)0x7fff001ff999 = 0x0;
    *(uint8_t*)0x7fff001ff998 = 0x0;
    *(uint8_t*)0x7fff001ff997 = 0x0;
    *(uint8_t*)0x7fff001ff996 = 0x0;
    *(uint8_t*)0x7fff001ff995 = 0x0;
    *(uint8_t*)0x7fff001ff994 = 0x0;
    *(uint8_t*)0x7fff001ff993 = 0x0;
    *(uint8_t*)0x7fff001ff992 = 0x0;
    *(uint8_t*)0x7fff001ff991 = 0x0;
    *(uint128_t*)0x7fff001ff990 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t198;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ff9af = 0x0;
    *(uint8_t*)0x7fff001ff9ae = 0x0;
    *(uint8_t*)0x7fff001ff9ad = 0x0;
    *(uint8_t*)0x7fff001ff9ac = 0x0;
    *(uint8_t*)0x7fff001ff9ab = 0x0;
    *(uint8_t*)0x7fff001ff9aa = 0x0;
    *(uint8_t*)0x7fff001ff9a9 = 0x0;
    *(uint8_t*)0x7fff001ff9a8 = 0x0;
    *(uint8_t*)0x7fff001ff9a7 = 0x0;
    *(uint8_t*)0x7fff001ff9a6 = 0x0;
    *(uint8_t*)0x7fff001ff9a5 = 0x0;
    *(uint8_t*)0x7fff001ff9a4 = 0x0;
    *(uint8_t*)0x7fff001ff9a3 = 0x0;
    *(uint8_t*)0x7fff001ff9a2 = 0x0;
    *(uint8_t*)0x7fff001ff9a1 = 0x0;
    *(uint128_t*)0x7fff001ff9a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ff9bf = 0x0;
    *(uint8_t*)0x7fff001ff9be = 0x0;
    *(uint8_t*)0x7fff001ff9bd = 0x0;
    *(uint8_t*)0x7fff001ff9bc = 0x0;
    *(uint8_t*)0x7fff001ff9bb = 0x0;
    *(uint8_t*)0x7fff001ff9ba = 0x0;
    *(uint8_t*)0x7fff001ff9b9 = 0x0;
    *(uint8_t*)0x7fff001ff9b8 = 0x0;
    *(uint8_t*)0x7fff001ff9b7 = 0x0;
    *(uint8_t*)0x7fff001ff9b6 = 0x0;
    *(uint8_t*)0x7fff001ff9b5 = 0x0;
    *(uint8_t*)0x7fff001ff9b4 = 0x0;
    *(uint8_t*)0x7fff001ff9b3 = 0x0;
    *(uint8_t*)0x7fff001ff9b2 = 0x0;
    *(uint8_t*)0x7fff001ff9b1 = 0x0;
    *(uint128_t*)0x7fff001ff9b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ff9cf = 0x0;
    *(uint8_t*)0x7fff001ff9ce = 0x0;
    *(uint8_t*)0x7fff001ff9cd = 0x0;
    *(uint8_t*)0x7fff001ff9cc = 0x0;
    *(uint8_t*)0x7fff001ff9cb = 0x0;
    *(uint8_t*)0x7fff001ff9ca = 0x0;
    *(uint8_t*)0x7fff001ff9c9 = 0x0;
    *(uint8_t*)0x7fff001ff9c8 = 0x0;
    *(uint8_t*)0x7fff001ff9c7 = 0x0;
    *(uint8_t*)0x7fff001ff9c6 = 0x0;
    *(uint8_t*)0x7fff001ff9c5 = 0x0;
    *(uint8_t*)0x7fff001ff9c4 = 0x0;
    *(uint8_t*)0x7fff001ff9c3 = 0x0;
    *(uint8_t*)0x7fff001ff9c2 = 0x0;
    *(uint8_t*)0x7fff001ff9c1 = 0x0;
    *(uint128_t*)0x7fff001ff9c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ff9df = 0x0;
    *(uint8_t*)0x7fff001ff9de = 0x0;
    *(uint8_t*)0x7fff001ff9dd = 0x0;
    *(uint8_t*)0x7fff001ff9dc = 0x0;
    *(uint8_t*)0x7fff001ff9db = 0x0;
    *(uint8_t*)0x7fff001ff9da = 0x0;
    *(uint8_t*)0x7fff001ff9d9 = 0x0;
    *(uint8_t*)0x7fff001ff9d8 = 0x0;
    *(uint8_t*)0x7fff001ff9d7 = 0x0;
    *(uint8_t*)0x7fff001ff9d6 = 0x0;
    *(uint8_t*)0x7fff001ff9d5 = 0x0;
    *(uint8_t*)0x7fff001ff9d4 = 0x0;
    *(uint8_t*)0x7fff001ff9d3 = 0x0;
    *(uint8_t*)0x7fff001ff9d2 = 0x0;
    *(uint8_t*)0x7fff001ff9d1 = 0x0;
    *(uint128_t*)0x7fff001ff9d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ff9ef = 0x0;
    *(uint8_t*)0x7fff001ff9ee = 0x0;
    *(uint8_t*)0x7fff001ff9ed = 0x0;
    *(uint8_t*)0x7fff001ff9ec = 0x0;
    *(uint8_t*)0x7fff001ff9eb = 0x0;
    *(uint8_t*)0x7fff001ff9ea = 0x0;
    *(uint8_t*)0x7fff001ff9e9 = 0x0;
    *(uint8_t*)0x7fff001ff9e8 = 0x0;
    *(uint8_t*)0x7fff001ff9e7 = 0x0;
    *(uint8_t*)0x7fff001ff9e6 = 0x0;
    *(uint8_t*)0x7fff001ff9e5 = 0x0;
    *(uint8_t*)0x7fff001ff9e4 = 0x0;
    *(uint8_t*)0x7fff001ff9e3 = 0x0;
    *(uint8_t*)0x7fff001ff9e2 = 0x0;
    *(uint8_t*)0x7fff001ff9e1 = 0x0;
    *(uint128_t*)0x7fff001ff9e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ff9ff = 0x0;
    *(uint8_t*)0x7fff001ff9fe = 0x0;
    *(uint8_t*)0x7fff001ff9fd = 0x0;
    *(uint8_t*)0x7fff001ff9fc = 0x0;
    *(uint8_t*)0x7fff001ff9fb = 0x0;
    *(uint8_t*)0x7fff001ff9fa = 0x0;
    *(uint8_t*)0x7fff001ff9f9 = 0x0;
    *(uint8_t*)0x7fff001ff9f8 = 0x0;
    *(uint8_t*)0x7fff001ff9f7 = 0x0;
    *(uint8_t*)0x7fff001ff9f6 = 0x0;
    *(uint8_t*)0x7fff001ff9f5 = 0x0;
    *(uint8_t*)0x7fff001ff9f4 = 0x0;
    *(uint8_t*)0x7fff001ff9f3 = 0x0;
    *(uint8_t*)0x7fff001ff9f2 = 0x0;
    *(uint8_t*)0x7fff001ff9f1 = 0x0;
    *(uint128_t*)0x7fff001ff9f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffa0f = 0x0;
    *(uint8_t*)0x7fff001ffa0e = 0x0;
    *(uint8_t*)0x7fff001ffa0d = 0x0;
    *(uint8_t*)0x7fff001ffa0c = 0x0;
    *(uint8_t*)0x7fff001ffa0b = 0x0;
    *(uint8_t*)0x7fff001ffa0a = 0x0;
    *(uint8_t*)0x7fff001ffa09 = 0x0;
    *(uint8_t*)0x7fff001ffa08 = 0x0;
    *(uint8_t*)0x7fff001ffa07 = 0x0;
    *(uint8_t*)0x7fff001ffa06 = 0x0;
    *(uint8_t*)0x7fff001ffa05 = 0x0;
    *(uint8_t*)0x7fff001ffa04 = 0x0;
    *(uint8_t*)0x7fff001ffa03 = 0x0;
    *(uint8_t*)0x7fff001ffa02 = 0x0;
    *(uint8_t*)0x7fff001ffa01 = 0x0;
    *(uint128_t*)0x7fff001ffa00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffa1f = 0x0;
    *(uint8_t*)0x7fff001ffa1e = 0x0;
    *(uint8_t*)0x7fff001ffa1d = 0x0;
    *(uint8_t*)0x7fff001ffa1c = 0x0;
    *(uint8_t*)0x7fff001ffa1b = 0x0;
    *(uint8_t*)0x7fff001ffa1a = 0x0;
    *(uint8_t*)0x7fff001ffa19 = 0x0;
    *(uint8_t*)0x7fff001ffa18 = 0x0;
    *(uint8_t*)0x7fff001ffa17 = 0x0;
    *(uint8_t*)0x7fff001ffa16 = 0x0;
    *(uint8_t*)0x7fff001ffa15 = 0x0;
    *(uint8_t*)0x7fff001ffa14 = 0x0;
    *(uint8_t*)0x7fff001ffa13 = 0x0;
    *(uint8_t*)0x7fff001ffa12 = 0x0;
    *(uint8_t*)0x7fff001ffa11 = 0x0;
    *(uint128_t*)0x7fff001ffa10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t199;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffa2f = 0x0;
    *(uint8_t*)0x7fff001ffa2e = 0x0;
    *(uint8_t*)0x7fff001ffa2d = 0x0;
    *(uint8_t*)0x7fff001ffa2c = 0x0;
    *(uint8_t*)0x7fff001ffa2b = 0x0;
    *(uint8_t*)0x7fff001ffa2a = 0x0;
    *(uint8_t*)0x7fff001ffa29 = 0x0;
    *(uint8_t*)0x7fff001ffa28 = 0x0;
    *(uint8_t*)0x7fff001ffa27 = 0x0;
    *(uint8_t*)0x7fff001ffa26 = 0x0;
    *(uint8_t*)0x7fff001ffa25 = 0x0;
    *(uint8_t*)0x7fff001ffa24 = 0x0;
    *(uint8_t*)0x7fff001ffa23 = 0x0;
    *(uint8_t*)0x7fff001ffa22 = 0x0;
    *(uint8_t*)0x7fff001ffa21 = 0x0;
    *(uint128_t*)0x7fff001ffa20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffa3f = 0x0;
    *(uint8_t*)0x7fff001ffa3e = 0x0;
    *(uint8_t*)0x7fff001ffa3d = 0x0;
    *(uint8_t*)0x7fff001ffa3c = 0x0;
    *(uint8_t*)0x7fff001ffa3b = 0x0;
    *(uint8_t*)0x7fff001ffa3a = 0x0;
    *(uint8_t*)0x7fff001ffa39 = 0x0;
    *(uint8_t*)0x7fff001ffa38 = 0x0;
    *(uint8_t*)0x7fff001ffa37 = 0x0;
    *(uint8_t*)0x7fff001ffa36 = 0x0;
    *(uint8_t*)0x7fff001ffa35 = 0x0;
    *(uint8_t*)0x7fff001ffa34 = 0x0;
    *(uint8_t*)0x7fff001ffa33 = 0x0;
    *(uint8_t*)0x7fff001ffa32 = 0x0;
    *(uint8_t*)0x7fff001ffa31 = 0x0;
    *(uint128_t*)0x7fff001ffa30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffa4f = 0x0;
    *(uint8_t*)0x7fff001ffa4e = 0x0;
    *(uint8_t*)0x7fff001ffa4d = 0x0;
    *(uint8_t*)0x7fff001ffa4c = 0x0;
    *(uint8_t*)0x7fff001ffa4b = 0x0;
    *(uint8_t*)0x7fff001ffa4a = 0x0;
    *(uint8_t*)0x7fff001ffa49 = 0x0;
    *(uint8_t*)0x7fff001ffa48 = 0x0;
    *(uint8_t*)0x7fff001ffa47 = 0x0;
    *(uint8_t*)0x7fff001ffa46 = 0x0;
    *(uint8_t*)0x7fff001ffa45 = 0x0;
    *(uint8_t*)0x7fff001ffa44 = 0x0;
    *(uint8_t*)0x7fff001ffa43 = 0x0;
    *(uint8_t*)0x7fff001ffa42 = 0x0;
    *(uint8_t*)0x7fff001ffa41 = 0x0;
    *(uint128_t*)0x7fff001ffa40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffa5f = 0x0;
    *(uint8_t*)0x7fff001ffa5e = 0x0;
    *(uint8_t*)0x7fff001ffa5d = 0x0;
    *(uint8_t*)0x7fff001ffa5c = 0x0;
    *(uint8_t*)0x7fff001ffa5b = 0x0;
    *(uint8_t*)0x7fff001ffa5a = 0x0;
    *(uint8_t*)0x7fff001ffa59 = 0x0;
    *(uint8_t*)0x7fff001ffa58 = 0x0;
    *(uint8_t*)0x7fff001ffa57 = 0x0;
    *(uint8_t*)0x7fff001ffa56 = 0x0;
    *(uint8_t*)0x7fff001ffa55 = 0x0;
    *(uint8_t*)0x7fff001ffa54 = 0x0;
    *(uint8_t*)0x7fff001ffa53 = 0x0;
    *(uint8_t*)0x7fff001ffa52 = 0x0;
    *(uint8_t*)0x7fff001ffa51 = 0x0;
    *(uint128_t*)0x7fff001ffa50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffa6f = 0x0;
    *(uint8_t*)0x7fff001ffa6e = 0x0;
    *(uint8_t*)0x7fff001ffa6d = 0x0;
    *(uint8_t*)0x7fff001ffa6c = 0x0;
    *(uint8_t*)0x7fff001ffa6b = 0x0;
    *(uint8_t*)0x7fff001ffa6a = 0x0;
    *(uint8_t*)0x7fff001ffa69 = 0x0;
    *(uint8_t*)0x7fff001ffa68 = 0x0;
    *(uint8_t*)0x7fff001ffa67 = 0x0;
    *(uint8_t*)0x7fff001ffa66 = 0x0;
    *(uint8_t*)0x7fff001ffa65 = 0x0;
    *(uint8_t*)0x7fff001ffa64 = 0x0;
    *(uint8_t*)0x7fff001ffa63 = 0x0;
    *(uint8_t*)0x7fff001ffa62 = 0x0;
    *(uint8_t*)0x7fff001ffa61 = 0x0;
    *(uint128_t*)0x7fff001ffa60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffa7f = 0x0;
    *(uint8_t*)0x7fff001ffa7e = 0x0;
    *(uint8_t*)0x7fff001ffa7d = 0x0;
    *(uint8_t*)0x7fff001ffa7c = 0x0;
    *(uint8_t*)0x7fff001ffa7b = 0x0;
    *(uint8_t*)0x7fff001ffa7a = 0x0;
    *(uint8_t*)0x7fff001ffa79 = 0x0;
    *(uint8_t*)0x7fff001ffa78 = 0x0;
    *(uint8_t*)0x7fff001ffa77 = 0x0;
    *(uint8_t*)0x7fff001ffa76 = 0x0;
    *(uint8_t*)0x7fff001ffa75 = 0x0;
    *(uint8_t*)0x7fff001ffa74 = 0x0;
    *(uint8_t*)0x7fff001ffa73 = 0x0;
    *(uint8_t*)0x7fff001ffa72 = 0x0;
    *(uint8_t*)0x7fff001ffa71 = 0x0;
    *(uint128_t*)0x7fff001ffa70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffa8f = 0x0;
    *(uint8_t*)0x7fff001ffa8e = 0x0;
    *(uint8_t*)0x7fff001ffa8d = 0x0;
    *(uint8_t*)0x7fff001ffa8c = 0x0;
    *(uint8_t*)0x7fff001ffa8b = 0x0;
    *(uint8_t*)0x7fff001ffa8a = 0x0;
    *(uint8_t*)0x7fff001ffa89 = 0x0;
    *(uint8_t*)0x7fff001ffa88 = 0x0;
    *(uint8_t*)0x7fff001ffa87 = 0x0;
    *(uint8_t*)0x7fff001ffa86 = 0x0;
    *(uint8_t*)0x7fff001ffa85 = 0x0;
    *(uint8_t*)0x7fff001ffa84 = 0x0;
    *(uint8_t*)0x7fff001ffa83 = 0x0;
    *(uint8_t*)0x7fff001ffa82 = 0x0;
    *(uint8_t*)0x7fff001ffa81 = 0x0;
    *(uint128_t*)0x7fff001ffa80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffa9f = 0x0;
    *(uint8_t*)0x7fff001ffa9e = 0x0;
    *(uint8_t*)0x7fff001ffa9d = 0x0;
    *(uint8_t*)0x7fff001ffa9c = 0x0;
    *(uint8_t*)0x7fff001ffa9b = 0x0;
    *(uint8_t*)0x7fff001ffa9a = 0x0;
    *(uint8_t*)0x7fff001ffa99 = 0x0;
    *(uint8_t*)0x7fff001ffa98 = 0x0;
    *(uint8_t*)0x7fff001ffa97 = 0x0;
    *(uint8_t*)0x7fff001ffa96 = 0x0;
    *(uint8_t*)0x7fff001ffa95 = 0x0;
    *(uint8_t*)0x7fff001ffa94 = 0x0;
    *(uint8_t*)0x7fff001ffa93 = 0x0;
    *(uint8_t*)0x7fff001ffa92 = 0x0;
    *(uint8_t*)0x7fff001ffa91 = 0x0;
    *(uint128_t*)0x7fff001ffa90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t200;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffaaf = 0x0;
    *(uint8_t*)0x7fff001ffaae = 0x0;
    *(uint8_t*)0x7fff001ffaad = 0x0;
    *(uint8_t*)0x7fff001ffaac = 0x0;
    *(uint8_t*)0x7fff001ffaab = 0x0;
    *(uint8_t*)0x7fff001ffaaa = 0x0;
    *(uint8_t*)0x7fff001ffaa9 = 0x0;
    *(uint8_t*)0x7fff001ffaa8 = 0x0;
    *(uint8_t*)0x7fff001ffaa7 = 0x0;
    *(uint8_t*)0x7fff001ffaa6 = 0x0;
    *(uint8_t*)0x7fff001ffaa5 = 0x0;
    *(uint8_t*)0x7fff001ffaa4 = 0x0;
    *(uint8_t*)0x7fff001ffaa3 = 0x0;
    *(uint8_t*)0x7fff001ffaa2 = 0x0;
    *(uint8_t*)0x7fff001ffaa1 = 0x0;
    *(uint128_t*)0x7fff001ffaa0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffabf = 0x0;
    *(uint8_t*)0x7fff001ffabe = 0x0;
    *(uint8_t*)0x7fff001ffabd = 0x0;
    *(uint8_t*)0x7fff001ffabc = 0x0;
    *(uint8_t*)0x7fff001ffabb = 0x0;
    *(uint8_t*)0x7fff001ffaba = 0x0;
    *(uint8_t*)0x7fff001ffab9 = 0x0;
    *(uint8_t*)0x7fff001ffab8 = 0x0;
    *(uint8_t*)0x7fff001ffab7 = 0x0;
    *(uint8_t*)0x7fff001ffab6 = 0x0;
    *(uint8_t*)0x7fff001ffab5 = 0x0;
    *(uint8_t*)0x7fff001ffab4 = 0x0;
    *(uint8_t*)0x7fff001ffab3 = 0x0;
    *(uint8_t*)0x7fff001ffab2 = 0x0;
    *(uint8_t*)0x7fff001ffab1 = 0x0;
    *(uint128_t*)0x7fff001ffab0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffacf = 0x0;
    *(uint8_t*)0x7fff001fface = 0x0;
    *(uint8_t*)0x7fff001ffacd = 0x0;
    *(uint8_t*)0x7fff001ffacc = 0x0;
    *(uint8_t*)0x7fff001ffacb = 0x0;
    *(uint8_t*)0x7fff001ffaca = 0x0;
    *(uint8_t*)0x7fff001ffac9 = 0x0;
    *(uint8_t*)0x7fff001ffac8 = 0x0;
    *(uint8_t*)0x7fff001ffac7 = 0x0;
    *(uint8_t*)0x7fff001ffac6 = 0x0;
    *(uint8_t*)0x7fff001ffac5 = 0x0;
    *(uint8_t*)0x7fff001ffac4 = 0x0;
    *(uint8_t*)0x7fff001ffac3 = 0x0;
    *(uint8_t*)0x7fff001ffac2 = 0x0;
    *(uint8_t*)0x7fff001ffac1 = 0x0;
    *(uint128_t*)0x7fff001ffac0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffadf = 0x0;
    *(uint8_t*)0x7fff001ffade = 0x0;
    *(uint8_t*)0x7fff001ffadd = 0x0;
    *(uint8_t*)0x7fff001ffadc = 0x0;
    *(uint8_t*)0x7fff001ffadb = 0x0;
    *(uint8_t*)0x7fff001ffada = 0x0;
    *(uint8_t*)0x7fff001ffad9 = 0x0;
    *(uint8_t*)0x7fff001ffad8 = 0x0;
    *(uint8_t*)0x7fff001ffad7 = 0x0;
    *(uint8_t*)0x7fff001ffad6 = 0x0;
    *(uint8_t*)0x7fff001ffad5 = 0x0;
    *(uint8_t*)0x7fff001ffad4 = 0x0;
    *(uint8_t*)0x7fff001ffad3 = 0x0;
    *(uint8_t*)0x7fff001ffad2 = 0x0;
    *(uint8_t*)0x7fff001ffad1 = 0x0;
    *(uint128_t*)0x7fff001ffad0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffaef = 0x0;
    *(uint8_t*)0x7fff001ffaee = 0x0;
    *(uint8_t*)0x7fff001ffaed = 0x0;
    *(uint8_t*)0x7fff001ffaec = 0x0;
    *(uint8_t*)0x7fff001ffaeb = 0x0;
    *(uint8_t*)0x7fff001ffaea = 0x0;
    *(uint8_t*)0x7fff001ffae9 = 0x0;
    *(uint8_t*)0x7fff001ffae8 = 0x0;
    *(uint8_t*)0x7fff001ffae7 = 0x0;
    *(uint8_t*)0x7fff001ffae6 = 0x0;
    *(uint8_t*)0x7fff001ffae5 = 0x0;
    *(uint8_t*)0x7fff001ffae4 = 0x0;
    *(uint8_t*)0x7fff001ffae3 = 0x0;
    *(uint8_t*)0x7fff001ffae2 = 0x0;
    *(uint8_t*)0x7fff001ffae1 = 0x0;
    *(uint128_t*)0x7fff001ffae0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffaff = 0x0;
    *(uint8_t*)0x7fff001ffafe = 0x0;
    *(uint8_t*)0x7fff001ffafd = 0x0;
    *(uint8_t*)0x7fff001ffafc = 0x0;
    *(uint8_t*)0x7fff001ffafb = 0x0;
    *(uint8_t*)0x7fff001ffafa = 0x0;
    *(uint8_t*)0x7fff001ffaf9 = 0x0;
    *(uint8_t*)0x7fff001ffaf8 = 0x0;
    *(uint8_t*)0x7fff001ffaf7 = 0x0;
    *(uint8_t*)0x7fff001ffaf6 = 0x0;
    *(uint8_t*)0x7fff001ffaf5 = 0x0;
    *(uint8_t*)0x7fff001ffaf4 = 0x0;
    *(uint8_t*)0x7fff001ffaf3 = 0x0;
    *(uint8_t*)0x7fff001ffaf2 = 0x0;
    *(uint8_t*)0x7fff001ffaf1 = 0x0;
    *(uint128_t*)0x7fff001ffaf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffb0f = 0x0;
    *(uint8_t*)0x7fff001ffb0e = 0x0;
    *(uint8_t*)0x7fff001ffb0d = 0x0;
    *(uint8_t*)0x7fff001ffb0c = 0x0;
    *(uint8_t*)0x7fff001ffb0b = 0x0;
    *(uint8_t*)0x7fff001ffb0a = 0x0;
    *(uint8_t*)0x7fff001ffb09 = 0x0;
    *(uint8_t*)0x7fff001ffb08 = 0x0;
    *(uint8_t*)0x7fff001ffb07 = 0x0;
    *(uint8_t*)0x7fff001ffb06 = 0x0;
    *(uint8_t*)0x7fff001ffb05 = 0x0;
    *(uint8_t*)0x7fff001ffb04 = 0x0;
    *(uint8_t*)0x7fff001ffb03 = 0x0;
    *(uint8_t*)0x7fff001ffb02 = 0x0;
    *(uint8_t*)0x7fff001ffb01 = 0x0;
    *(uint128_t*)0x7fff001ffb00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffb1f = 0x0;
    *(uint8_t*)0x7fff001ffb1e = 0x0;
    *(uint8_t*)0x7fff001ffb1d = 0x0;
    *(uint8_t*)0x7fff001ffb1c = 0x0;
    *(uint8_t*)0x7fff001ffb1b = 0x0;
    *(uint8_t*)0x7fff001ffb1a = 0x0;
    *(uint8_t*)0x7fff001ffb19 = 0x0;
    *(uint8_t*)0x7fff001ffb18 = 0x0;
    *(uint8_t*)0x7fff001ffb17 = 0x0;
    *(uint8_t*)0x7fff001ffb16 = 0x0;
    *(uint8_t*)0x7fff001ffb15 = 0x0;
    *(uint8_t*)0x7fff001ffb14 = 0x0;
    *(uint8_t*)0x7fff001ffb13 = 0x0;
    *(uint8_t*)0x7fff001ffb12 = 0x0;
    *(uint8_t*)0x7fff001ffb11 = 0x0;
    *(uint128_t*)0x7fff001ffb10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t201;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffb2f = 0x0;
    *(uint8_t*)0x7fff001ffb2e = 0x0;
    *(uint8_t*)0x7fff001ffb2d = 0x0;
    *(uint8_t*)0x7fff001ffb2c = 0x0;
    *(uint8_t*)0x7fff001ffb2b = 0x0;
    *(uint8_t*)0x7fff001ffb2a = 0x0;
    *(uint8_t*)0x7fff001ffb29 = 0x0;
    *(uint8_t*)0x7fff001ffb28 = 0x0;
    *(uint8_t*)0x7fff001ffb27 = 0x0;
    *(uint8_t*)0x7fff001ffb26 = 0x0;
    *(uint8_t*)0x7fff001ffb25 = 0x0;
    *(uint8_t*)0x7fff001ffb24 = 0x0;
    *(uint8_t*)0x7fff001ffb23 = 0x0;
    *(uint8_t*)0x7fff001ffb22 = 0x0;
    *(uint8_t*)0x7fff001ffb21 = 0x0;
    *(uint128_t*)0x7fff001ffb20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffb3f = 0x0;
    *(uint8_t*)0x7fff001ffb3e = 0x0;
    *(uint8_t*)0x7fff001ffb3d = 0x0;
    *(uint8_t*)0x7fff001ffb3c = 0x0;
    *(uint8_t*)0x7fff001ffb3b = 0x0;
    *(uint8_t*)0x7fff001ffb3a = 0x0;
    *(uint8_t*)0x7fff001ffb39 = 0x0;
    *(uint8_t*)0x7fff001ffb38 = 0x0;
    *(uint8_t*)0x7fff001ffb37 = 0x0;
    *(uint8_t*)0x7fff001ffb36 = 0x0;
    *(uint8_t*)0x7fff001ffb35 = 0x0;
    *(uint8_t*)0x7fff001ffb34 = 0x0;
    *(uint8_t*)0x7fff001ffb33 = 0x0;
    *(uint8_t*)0x7fff001ffb32 = 0x0;
    *(uint8_t*)0x7fff001ffb31 = 0x0;
    *(uint128_t*)0x7fff001ffb30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffb4f = 0x0;
    *(uint8_t*)0x7fff001ffb4e = 0x0;
    *(uint8_t*)0x7fff001ffb4d = 0x0;
    *(uint8_t*)0x7fff001ffb4c = 0x0;
    *(uint8_t*)0x7fff001ffb4b = 0x0;
    *(uint8_t*)0x7fff001ffb4a = 0x0;
    *(uint8_t*)0x7fff001ffb49 = 0x0;
    *(uint8_t*)0x7fff001ffb48 = 0x0;
    *(uint8_t*)0x7fff001ffb47 = 0x0;
    *(uint8_t*)0x7fff001ffb46 = 0x0;
    *(uint8_t*)0x7fff001ffb45 = 0x0;
    *(uint8_t*)0x7fff001ffb44 = 0x0;
    *(uint8_t*)0x7fff001ffb43 = 0x0;
    *(uint8_t*)0x7fff001ffb42 = 0x0;
    *(uint8_t*)0x7fff001ffb41 = 0x0;
    *(uint128_t*)0x7fff001ffb40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffb5f = 0x0;
    *(uint8_t*)0x7fff001ffb5e = 0x0;
    *(uint8_t*)0x7fff001ffb5d = 0x0;
    *(uint8_t*)0x7fff001ffb5c = 0x0;
    *(uint8_t*)0x7fff001ffb5b = 0x0;
    *(uint8_t*)0x7fff001ffb5a = 0x0;
    *(uint8_t*)0x7fff001ffb59 = 0x0;
    *(uint8_t*)0x7fff001ffb58 = 0x0;
    *(uint8_t*)0x7fff001ffb57 = 0x0;
    *(uint8_t*)0x7fff001ffb56 = 0x0;
    *(uint8_t*)0x7fff001ffb55 = 0x0;
    *(uint8_t*)0x7fff001ffb54 = 0x0;
    *(uint8_t*)0x7fff001ffb53 = 0x0;
    *(uint8_t*)0x7fff001ffb52 = 0x0;
    *(uint8_t*)0x7fff001ffb51 = 0x0;
    *(uint128_t*)0x7fff001ffb50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffb6f = 0x0;
    *(uint8_t*)0x7fff001ffb6e = 0x0;
    *(uint8_t*)0x7fff001ffb6d = 0x0;
    *(uint8_t*)0x7fff001ffb6c = 0x0;
    *(uint8_t*)0x7fff001ffb6b = 0x0;
    *(uint8_t*)0x7fff001ffb6a = 0x0;
    *(uint8_t*)0x7fff001ffb69 = 0x0;
    *(uint8_t*)0x7fff001ffb68 = 0x0;
    *(uint8_t*)0x7fff001ffb67 = 0x0;
    *(uint8_t*)0x7fff001ffb66 = 0x0;
    *(uint8_t*)0x7fff001ffb65 = 0x0;
    *(uint8_t*)0x7fff001ffb64 = 0x0;
    *(uint8_t*)0x7fff001ffb63 = 0x0;
    *(uint8_t*)0x7fff001ffb62 = 0x0;
    *(uint8_t*)0x7fff001ffb61 = 0x0;
    *(uint128_t*)0x7fff001ffb60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffb7f = 0x0;
    *(uint8_t*)0x7fff001ffb7e = 0x0;
    *(uint8_t*)0x7fff001ffb7d = 0x0;
    *(uint8_t*)0x7fff001ffb7c = 0x0;
    *(uint8_t*)0x7fff001ffb7b = 0x0;
    *(uint8_t*)0x7fff001ffb7a = 0x0;
    *(uint8_t*)0x7fff001ffb79 = 0x0;
    *(uint8_t*)0x7fff001ffb78 = 0x0;
    *(uint8_t*)0x7fff001ffb77 = 0x0;
    *(uint8_t*)0x7fff001ffb76 = 0x0;
    *(uint8_t*)0x7fff001ffb75 = 0x0;
    *(uint8_t*)0x7fff001ffb74 = 0x0;
    *(uint8_t*)0x7fff001ffb73 = 0x0;
    *(uint8_t*)0x7fff001ffb72 = 0x0;
    *(uint8_t*)0x7fff001ffb71 = 0x0;
    *(uint128_t*)0x7fff001ffb70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffb8f = 0x0;
    *(uint8_t*)0x7fff001ffb8e = 0x0;
    *(uint8_t*)0x7fff001ffb8d = 0x0;
    *(uint8_t*)0x7fff001ffb8c = 0x0;
    *(uint8_t*)0x7fff001ffb8b = 0x0;
    *(uint8_t*)0x7fff001ffb8a = 0x0;
    *(uint8_t*)0x7fff001ffb89 = 0x0;
    *(uint8_t*)0x7fff001ffb88 = 0x0;
    *(uint8_t*)0x7fff001ffb87 = 0x0;
    *(uint8_t*)0x7fff001ffb86 = 0x0;
    *(uint8_t*)0x7fff001ffb85 = 0x0;
    *(uint8_t*)0x7fff001ffb84 = 0x0;
    *(uint8_t*)0x7fff001ffb83 = 0x0;
    *(uint8_t*)0x7fff001ffb82 = 0x0;
    *(uint8_t*)0x7fff001ffb81 = 0x0;
    *(uint128_t*)0x7fff001ffb80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffb9f = 0x0;
    *(uint8_t*)0x7fff001ffb9e = 0x0;
    *(uint8_t*)0x7fff001ffb9d = 0x0;
    *(uint8_t*)0x7fff001ffb9c = 0x0;
    *(uint8_t*)0x7fff001ffb9b = 0x0;
    *(uint8_t*)0x7fff001ffb9a = 0x0;
    *(uint8_t*)0x7fff001ffb99 = 0x0;
    *(uint8_t*)0x7fff001ffb98 = 0x0;
    *(uint8_t*)0x7fff001ffb97 = 0x0;
    *(uint8_t*)0x7fff001ffb96 = 0x0;
    *(uint8_t*)0x7fff001ffb95 = 0x0;
    *(uint8_t*)0x7fff001ffb94 = 0x0;
    *(uint8_t*)0x7fff001ffb93 = 0x0;
    *(uint8_t*)0x7fff001ffb92 = 0x0;
    *(uint8_t*)0x7fff001ffb91 = 0x0;
    *(uint128_t*)0x7fff001ffb90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t202;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffbaf = 0x0;
    *(uint8_t*)0x7fff001ffbae = 0x0;
    *(uint8_t*)0x7fff001ffbad = 0x0;
    *(uint8_t*)0x7fff001ffbac = 0x0;
    *(uint8_t*)0x7fff001ffbab = 0x0;
    *(uint8_t*)0x7fff001ffbaa = 0x0;
    *(uint8_t*)0x7fff001ffba9 = 0x0;
    *(uint8_t*)0x7fff001ffba8 = 0x0;
    *(uint8_t*)0x7fff001ffba7 = 0x0;
    *(uint8_t*)0x7fff001ffba6 = 0x0;
    *(uint8_t*)0x7fff001ffba5 = 0x0;
    *(uint8_t*)0x7fff001ffba4 = 0x0;
    *(uint8_t*)0x7fff001ffba3 = 0x0;
    *(uint8_t*)0x7fff001ffba2 = 0x0;
    *(uint8_t*)0x7fff001ffba1 = 0x0;
    *(uint128_t*)0x7fff001ffba0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffbbf = 0x0;
    *(uint8_t*)0x7fff001ffbbe = 0x0;
    *(uint8_t*)0x7fff001ffbbd = 0x0;
    *(uint8_t*)0x7fff001ffbbc = 0x0;
    *(uint8_t*)0x7fff001ffbbb = 0x0;
    *(uint8_t*)0x7fff001ffbba = 0x0;
    *(uint8_t*)0x7fff001ffbb9 = 0x0;
    *(uint8_t*)0x7fff001ffbb8 = 0x0;
    *(uint8_t*)0x7fff001ffbb7 = 0x0;
    *(uint8_t*)0x7fff001ffbb6 = 0x0;
    *(uint8_t*)0x7fff001ffbb5 = 0x0;
    *(uint8_t*)0x7fff001ffbb4 = 0x0;
    *(uint8_t*)0x7fff001ffbb3 = 0x0;
    *(uint8_t*)0x7fff001ffbb2 = 0x0;
    *(uint8_t*)0x7fff001ffbb1 = 0x0;
    *(uint128_t*)0x7fff001ffbb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffbcf = 0x0;
    *(uint8_t*)0x7fff001ffbce = 0x0;
    *(uint8_t*)0x7fff001ffbcd = 0x0;
    *(uint8_t*)0x7fff001ffbcc = 0x0;
    *(uint8_t*)0x7fff001ffbcb = 0x0;
    *(uint8_t*)0x7fff001ffbca = 0x0;
    *(uint8_t*)0x7fff001ffbc9 = 0x0;
    *(uint8_t*)0x7fff001ffbc8 = 0x0;
    *(uint8_t*)0x7fff001ffbc7 = 0x0;
    *(uint8_t*)0x7fff001ffbc6 = 0x0;
    *(uint8_t*)0x7fff001ffbc5 = 0x0;
    *(uint8_t*)0x7fff001ffbc4 = 0x0;
    *(uint8_t*)0x7fff001ffbc3 = 0x0;
    *(uint8_t*)0x7fff001ffbc2 = 0x0;
    *(uint8_t*)0x7fff001ffbc1 = 0x0;
    *(uint128_t*)0x7fff001ffbc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffbdf = 0x0;
    *(uint8_t*)0x7fff001ffbde = 0x0;
    *(uint8_t*)0x7fff001ffbdd = 0x0;
    *(uint8_t*)0x7fff001ffbdc = 0x0;
    *(uint8_t*)0x7fff001ffbdb = 0x0;
    *(uint8_t*)0x7fff001ffbda = 0x0;
    *(uint8_t*)0x7fff001ffbd9 = 0x0;
    *(uint8_t*)0x7fff001ffbd8 = 0x0;
    *(uint8_t*)0x7fff001ffbd7 = 0x0;
    *(uint8_t*)0x7fff001ffbd6 = 0x0;
    *(uint8_t*)0x7fff001ffbd5 = 0x0;
    *(uint8_t*)0x7fff001ffbd4 = 0x0;
    *(uint8_t*)0x7fff001ffbd3 = 0x0;
    *(uint8_t*)0x7fff001ffbd2 = 0x0;
    *(uint8_t*)0x7fff001ffbd1 = 0x0;
    *(uint128_t*)0x7fff001ffbd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffbef = 0x0;
    *(uint8_t*)0x7fff001ffbee = 0x0;
    *(uint8_t*)0x7fff001ffbed = 0x0;
    *(uint8_t*)0x7fff001ffbec = 0x0;
    *(uint8_t*)0x7fff001ffbeb = 0x0;
    *(uint8_t*)0x7fff001ffbea = 0x0;
    *(uint8_t*)0x7fff001ffbe9 = 0x0;
    *(uint8_t*)0x7fff001ffbe8 = 0x0;
    *(uint8_t*)0x7fff001ffbe7 = 0x0;
    *(uint8_t*)0x7fff001ffbe6 = 0x0;
    *(uint8_t*)0x7fff001ffbe5 = 0x0;
    *(uint8_t*)0x7fff001ffbe4 = 0x0;
    *(uint8_t*)0x7fff001ffbe3 = 0x0;
    *(uint8_t*)0x7fff001ffbe2 = 0x0;
    *(uint8_t*)0x7fff001ffbe1 = 0x0;
    *(uint128_t*)0x7fff001ffbe0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffbff = 0x0;
    *(uint8_t*)0x7fff001ffbfe = 0x0;
    *(uint8_t*)0x7fff001ffbfd = 0x0;
    *(uint8_t*)0x7fff001ffbfc = 0x0;
    *(uint8_t*)0x7fff001ffbfb = 0x0;
    *(uint8_t*)0x7fff001ffbfa = 0x0;
    *(uint8_t*)0x7fff001ffbf9 = 0x0;
    *(uint8_t*)0x7fff001ffbf8 = 0x0;
    *(uint8_t*)0x7fff001ffbf7 = 0x0;
    *(uint8_t*)0x7fff001ffbf6 = 0x0;
    *(uint8_t*)0x7fff001ffbf5 = 0x0;
    *(uint8_t*)0x7fff001ffbf4 = 0x0;
    *(uint8_t*)0x7fff001ffbf3 = 0x0;
    *(uint8_t*)0x7fff001ffbf2 = 0x0;
    *(uint8_t*)0x7fff001ffbf1 = 0x0;
    *(uint128_t*)0x7fff001ffbf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffc0f = 0x0;
    *(uint8_t*)0x7fff001ffc0e = 0x0;
    *(uint8_t*)0x7fff001ffc0d = 0x0;
    *(uint8_t*)0x7fff001ffc0c = 0x0;
    *(uint8_t*)0x7fff001ffc0b = 0x0;
    *(uint8_t*)0x7fff001ffc0a = 0x0;
    *(uint8_t*)0x7fff001ffc09 = 0x0;
    *(uint8_t*)0x7fff001ffc08 = 0x0;
    *(uint8_t*)0x7fff001ffc07 = 0x0;
    *(uint8_t*)0x7fff001ffc06 = 0x0;
    *(uint8_t*)0x7fff001ffc05 = 0x0;
    *(uint8_t*)0x7fff001ffc04 = 0x0;
    *(uint8_t*)0x7fff001ffc03 = 0x0;
    *(uint8_t*)0x7fff001ffc02 = 0x0;
    *(uint8_t*)0x7fff001ffc01 = 0x0;
    *(uint128_t*)0x7fff001ffc00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffc1f = 0x0;
    *(uint8_t*)0x7fff001ffc1e = 0x0;
    *(uint8_t*)0x7fff001ffc1d = 0x0;
    *(uint8_t*)0x7fff001ffc1c = 0x0;
    *(uint8_t*)0x7fff001ffc1b = 0x0;
    *(uint8_t*)0x7fff001ffc1a = 0x0;
    *(uint8_t*)0x7fff001ffc19 = 0x0;
    *(uint8_t*)0x7fff001ffc18 = 0x0;
    *(uint8_t*)0x7fff001ffc17 = 0x0;
    *(uint8_t*)0x7fff001ffc16 = 0x0;
    *(uint8_t*)0x7fff001ffc15 = 0x0;
    *(uint8_t*)0x7fff001ffc14 = 0x0;
    *(uint8_t*)0x7fff001ffc13 = 0x0;
    *(uint8_t*)0x7fff001ffc12 = 0x0;
    *(uint8_t*)0x7fff001ffc11 = 0x0;
    *(uint128_t*)0x7fff001ffc10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t203;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffc2f = 0x0;
    *(uint8_t*)0x7fff001ffc2e = 0x0;
    *(uint8_t*)0x7fff001ffc2d = 0x0;
    *(uint8_t*)0x7fff001ffc2c = 0x0;
    *(uint8_t*)0x7fff001ffc2b = 0x0;
    *(uint8_t*)0x7fff001ffc2a = 0x0;
    *(uint8_t*)0x7fff001ffc29 = 0x0;
    *(uint8_t*)0x7fff001ffc28 = 0x0;
    *(uint8_t*)0x7fff001ffc27 = 0x0;
    *(uint8_t*)0x7fff001ffc26 = 0x0;
    *(uint8_t*)0x7fff001ffc25 = 0x0;
    *(uint8_t*)0x7fff001ffc24 = 0x0;
    *(uint8_t*)0x7fff001ffc23 = 0x0;
    *(uint8_t*)0x7fff001ffc22 = 0x0;
    *(uint8_t*)0x7fff001ffc21 = 0x0;
    *(uint128_t*)0x7fff001ffc20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffc3f = 0x0;
    *(uint8_t*)0x7fff001ffc3e = 0x0;
    *(uint8_t*)0x7fff001ffc3d = 0x0;
    *(uint8_t*)0x7fff001ffc3c = 0x0;
    *(uint8_t*)0x7fff001ffc3b = 0x0;
    *(uint8_t*)0x7fff001ffc3a = 0x0;
    *(uint8_t*)0x7fff001ffc39 = 0x0;
    *(uint8_t*)0x7fff001ffc38 = 0x0;
    *(uint8_t*)0x7fff001ffc37 = 0x0;
    *(uint8_t*)0x7fff001ffc36 = 0x0;
    *(uint8_t*)0x7fff001ffc35 = 0x0;
    *(uint8_t*)0x7fff001ffc34 = 0x0;
    *(uint8_t*)0x7fff001ffc33 = 0x0;
    *(uint8_t*)0x7fff001ffc32 = 0x0;
    *(uint8_t*)0x7fff001ffc31 = 0x0;
    *(uint128_t*)0x7fff001ffc30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffc4f = 0x0;
    *(uint8_t*)0x7fff001ffc4e = 0x0;
    *(uint8_t*)0x7fff001ffc4d = 0x0;
    *(uint8_t*)0x7fff001ffc4c = 0x0;
    *(uint8_t*)0x7fff001ffc4b = 0x0;
    *(uint8_t*)0x7fff001ffc4a = 0x0;
    *(uint8_t*)0x7fff001ffc49 = 0x0;
    *(uint8_t*)0x7fff001ffc48 = 0x0;
    *(uint8_t*)0x7fff001ffc47 = 0x0;
    *(uint8_t*)0x7fff001ffc46 = 0x0;
    *(uint8_t*)0x7fff001ffc45 = 0x0;
    *(uint8_t*)0x7fff001ffc44 = 0x0;
    *(uint8_t*)0x7fff001ffc43 = 0x0;
    *(uint8_t*)0x7fff001ffc42 = 0x0;
    *(uint8_t*)0x7fff001ffc41 = 0x0;
    *(uint128_t*)0x7fff001ffc40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffc5f = 0x0;
    *(uint8_t*)0x7fff001ffc5e = 0x0;
    *(uint8_t*)0x7fff001ffc5d = 0x0;
    *(uint8_t*)0x7fff001ffc5c = 0x0;
    *(uint8_t*)0x7fff001ffc5b = 0x0;
    *(uint8_t*)0x7fff001ffc5a = 0x0;
    *(uint8_t*)0x7fff001ffc59 = 0x0;
    *(uint8_t*)0x7fff001ffc58 = 0x0;
    *(uint8_t*)0x7fff001ffc57 = 0x0;
    *(uint8_t*)0x7fff001ffc56 = 0x0;
    *(uint8_t*)0x7fff001ffc55 = 0x0;
    *(uint8_t*)0x7fff001ffc54 = 0x0;
    *(uint8_t*)0x7fff001ffc53 = 0x0;
    *(uint8_t*)0x7fff001ffc52 = 0x0;
    *(uint8_t*)0x7fff001ffc51 = 0x0;
    *(uint128_t*)0x7fff001ffc50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffc6f = 0x0;
    *(uint8_t*)0x7fff001ffc6e = 0x0;
    *(uint8_t*)0x7fff001ffc6d = 0x0;
    *(uint8_t*)0x7fff001ffc6c = 0x0;
    *(uint8_t*)0x7fff001ffc6b = 0x0;
    *(uint8_t*)0x7fff001ffc6a = 0x0;
    *(uint8_t*)0x7fff001ffc69 = 0x0;
    *(uint8_t*)0x7fff001ffc68 = 0x0;
    *(uint8_t*)0x7fff001ffc67 = 0x0;
    *(uint8_t*)0x7fff001ffc66 = 0x0;
    *(uint8_t*)0x7fff001ffc65 = 0x0;
    *(uint8_t*)0x7fff001ffc64 = 0x0;
    *(uint8_t*)0x7fff001ffc63 = 0x0;
    *(uint8_t*)0x7fff001ffc62 = 0x0;
    *(uint8_t*)0x7fff001ffc61 = 0x0;
    *(uint128_t*)0x7fff001ffc60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffc7f = 0x0;
    *(uint8_t*)0x7fff001ffc7e = 0x0;
    *(uint8_t*)0x7fff001ffc7d = 0x0;
    *(uint8_t*)0x7fff001ffc7c = 0x0;
    *(uint8_t*)0x7fff001ffc7b = 0x0;
    *(uint8_t*)0x7fff001ffc7a = 0x0;
    *(uint8_t*)0x7fff001ffc79 = 0x0;
    *(uint8_t*)0x7fff001ffc78 = 0x0;
    *(uint8_t*)0x7fff001ffc77 = 0x0;
    *(uint8_t*)0x7fff001ffc76 = 0x0;
    *(uint8_t*)0x7fff001ffc75 = 0x0;
    *(uint8_t*)0x7fff001ffc74 = 0x0;
    *(uint8_t*)0x7fff001ffc73 = 0x0;
    *(uint8_t*)0x7fff001ffc72 = 0x0;
    *(uint8_t*)0x7fff001ffc71 = 0x0;
    *(uint128_t*)0x7fff001ffc70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffc8f = 0x0;
    *(uint8_t*)0x7fff001ffc8e = 0x0;
    *(uint8_t*)0x7fff001ffc8d = 0x0;
    *(uint8_t*)0x7fff001ffc8c = 0x0;
    *(uint8_t*)0x7fff001ffc8b = 0x0;
    *(uint8_t*)0x7fff001ffc8a = 0x0;
    *(uint8_t*)0x7fff001ffc89 = 0x0;
    *(uint8_t*)0x7fff001ffc88 = 0x0;
    *(uint8_t*)0x7fff001ffc87 = 0x0;
    *(uint8_t*)0x7fff001ffc86 = 0x0;
    *(uint8_t*)0x7fff001ffc85 = 0x0;
    *(uint8_t*)0x7fff001ffc84 = 0x0;
    *(uint8_t*)0x7fff001ffc83 = 0x0;
    *(uint8_t*)0x7fff001ffc82 = 0x0;
    *(uint8_t*)0x7fff001ffc81 = 0x0;
    *(uint128_t*)0x7fff001ffc80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffc9f = 0x0;
    *(uint8_t*)0x7fff001ffc9e = 0x0;
    *(uint8_t*)0x7fff001ffc9d = 0x0;
    *(uint8_t*)0x7fff001ffc9c = 0x0;
    *(uint8_t*)0x7fff001ffc9b = 0x0;
    *(uint8_t*)0x7fff001ffc9a = 0x0;
    *(uint8_t*)0x7fff001ffc99 = 0x0;
    *(uint8_t*)0x7fff001ffc98 = 0x0;
    *(uint8_t*)0x7fff001ffc97 = 0x0;
    *(uint8_t*)0x7fff001ffc96 = 0x0;
    *(uint8_t*)0x7fff001ffc95 = 0x0;
    *(uint8_t*)0x7fff001ffc94 = 0x0;
    *(uint8_t*)0x7fff001ffc93 = 0x0;
    *(uint8_t*)0x7fff001ffc92 = 0x0;
    *(uint8_t*)0x7fff001ffc91 = 0x0;
    *(uint128_t*)0x7fff001ffc90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t204;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffcaf = 0x0;
    *(uint8_t*)0x7fff001ffcae = 0x0;
    *(uint8_t*)0x7fff001ffcad = 0x0;
    *(uint8_t*)0x7fff001ffcac = 0x0;
    *(uint8_t*)0x7fff001ffcab = 0x0;
    *(uint8_t*)0x7fff001ffcaa = 0x0;
    *(uint8_t*)0x7fff001ffca9 = 0x0;
    *(uint8_t*)0x7fff001ffca8 = 0x0;
    *(uint8_t*)0x7fff001ffca7 = 0x0;
    *(uint8_t*)0x7fff001ffca6 = 0x0;
    *(uint8_t*)0x7fff001ffca5 = 0x0;
    *(uint8_t*)0x7fff001ffca4 = 0x0;
    *(uint8_t*)0x7fff001ffca3 = 0x0;
    *(uint8_t*)0x7fff001ffca2 = 0x0;
    *(uint8_t*)0x7fff001ffca1 = 0x0;
    *(uint128_t*)0x7fff001ffca0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffcbf = 0x0;
    *(uint8_t*)0x7fff001ffcbe = 0x0;
    *(uint8_t*)0x7fff001ffcbd = 0x0;
    *(uint8_t*)0x7fff001ffcbc = 0x0;
    *(uint8_t*)0x7fff001ffcbb = 0x0;
    *(uint8_t*)0x7fff001ffcba = 0x0;
    *(uint8_t*)0x7fff001ffcb9 = 0x0;
    *(uint8_t*)0x7fff001ffcb8 = 0x0;
    *(uint8_t*)0x7fff001ffcb7 = 0x0;
    *(uint8_t*)0x7fff001ffcb6 = 0x0;
    *(uint8_t*)0x7fff001ffcb5 = 0x0;
    *(uint8_t*)0x7fff001ffcb4 = 0x0;
    *(uint8_t*)0x7fff001ffcb3 = 0x0;
    *(uint8_t*)0x7fff001ffcb2 = 0x0;
    *(uint8_t*)0x7fff001ffcb1 = 0x0;
    *(uint128_t*)0x7fff001ffcb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffccf = 0x0;
    *(uint8_t*)0x7fff001ffcce = 0x0;
    *(uint8_t*)0x7fff001ffccd = 0x0;
    *(uint8_t*)0x7fff001ffccc = 0x0;
    *(uint8_t*)0x7fff001ffccb = 0x0;
    *(uint8_t*)0x7fff001ffcca = 0x0;
    *(uint8_t*)0x7fff001ffcc9 = 0x0;
    *(uint8_t*)0x7fff001ffcc8 = 0x0;
    *(uint8_t*)0x7fff001ffcc7 = 0x0;
    *(uint8_t*)0x7fff001ffcc6 = 0x0;
    *(uint8_t*)0x7fff001ffcc5 = 0x0;
    *(uint8_t*)0x7fff001ffcc4 = 0x0;
    *(uint8_t*)0x7fff001ffcc3 = 0x0;
    *(uint8_t*)0x7fff001ffcc2 = 0x0;
    *(uint8_t*)0x7fff001ffcc1 = 0x0;
    *(uint128_t*)0x7fff001ffcc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffcdf = 0x0;
    *(uint8_t*)0x7fff001ffcde = 0x0;
    *(uint8_t*)0x7fff001ffcdd = 0x0;
    *(uint8_t*)0x7fff001ffcdc = 0x0;
    *(uint8_t*)0x7fff001ffcdb = 0x0;
    *(uint8_t*)0x7fff001ffcda = 0x0;
    *(uint8_t*)0x7fff001ffcd9 = 0x0;
    *(uint8_t*)0x7fff001ffcd8 = 0x0;
    *(uint8_t*)0x7fff001ffcd7 = 0x0;
    *(uint8_t*)0x7fff001ffcd6 = 0x0;
    *(uint8_t*)0x7fff001ffcd5 = 0x0;
    *(uint8_t*)0x7fff001ffcd4 = 0x0;
    *(uint8_t*)0x7fff001ffcd3 = 0x0;
    *(uint8_t*)0x7fff001ffcd2 = 0x0;
    *(uint8_t*)0x7fff001ffcd1 = 0x0;
    *(uint128_t*)0x7fff001ffcd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffcef = 0x0;
    *(uint8_t*)0x7fff001ffcee = 0x0;
    *(uint8_t*)0x7fff001ffced = 0x0;
    *(uint8_t*)0x7fff001ffcec = 0x0;
    *(uint8_t*)0x7fff001ffceb = 0x0;
    *(uint8_t*)0x7fff001ffcea = 0x0;
    *(uint8_t*)0x7fff001ffce9 = 0x0;
    *(uint8_t*)0x7fff001ffce8 = 0x0;
    *(uint8_t*)0x7fff001ffce7 = 0x0;
    *(uint8_t*)0x7fff001ffce6 = 0x0;
    *(uint8_t*)0x7fff001ffce5 = 0x0;
    *(uint8_t*)0x7fff001ffce4 = 0x0;
    *(uint8_t*)0x7fff001ffce3 = 0x0;
    *(uint8_t*)0x7fff001ffce2 = 0x0;
    *(uint8_t*)0x7fff001ffce1 = 0x0;
    *(uint128_t*)0x7fff001ffce0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffcff = 0x0;
    *(uint8_t*)0x7fff001ffcfe = 0x0;
    *(uint8_t*)0x7fff001ffcfd = 0x0;
    *(uint8_t*)0x7fff001ffcfc = 0x0;
    *(uint8_t*)0x7fff001ffcfb = 0x0;
    *(uint8_t*)0x7fff001ffcfa = 0x0;
    *(uint8_t*)0x7fff001ffcf9 = 0x0;
    *(uint8_t*)0x7fff001ffcf8 = 0x0;
    *(uint8_t*)0x7fff001ffcf7 = 0x0;
    *(uint8_t*)0x7fff001ffcf6 = 0x0;
    *(uint8_t*)0x7fff001ffcf5 = 0x0;
    *(uint8_t*)0x7fff001ffcf4 = 0x0;
    *(uint8_t*)0x7fff001ffcf3 = 0x0;
    *(uint8_t*)0x7fff001ffcf2 = 0x0;
    *(uint8_t*)0x7fff001ffcf1 = 0x0;
    *(uint128_t*)0x7fff001ffcf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffd0f = 0x0;
    *(uint8_t*)0x7fff001ffd0e = 0x0;
    *(uint8_t*)0x7fff001ffd0d = 0x0;
    *(uint8_t*)0x7fff001ffd0c = 0x0;
    *(uint8_t*)0x7fff001ffd0b = 0x0;
    *(uint8_t*)0x7fff001ffd0a = 0x0;
    *(uint8_t*)0x7fff001ffd09 = 0x0;
    *(uint8_t*)0x7fff001ffd08 = 0x0;
    *(uint8_t*)0x7fff001ffd07 = 0x0;
    *(uint8_t*)0x7fff001ffd06 = 0x0;
    *(uint8_t*)0x7fff001ffd05 = 0x0;
    *(uint8_t*)0x7fff001ffd04 = 0x0;
    *(uint8_t*)0x7fff001ffd03 = 0x0;
    *(uint8_t*)0x7fff001ffd02 = 0x0;
    *(uint8_t*)0x7fff001ffd01 = 0x0;
    *(uint128_t*)0x7fff001ffd00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffd1f = 0x0;
    *(uint8_t*)0x7fff001ffd1e = 0x0;
    *(uint8_t*)0x7fff001ffd1d = 0x0;
    *(uint8_t*)0x7fff001ffd1c = 0x0;
    *(uint8_t*)0x7fff001ffd1b = 0x0;
    *(uint8_t*)0x7fff001ffd1a = 0x0;
    *(uint8_t*)0x7fff001ffd19 = 0x0;
    *(uint8_t*)0x7fff001ffd18 = 0x0;
    *(uint8_t*)0x7fff001ffd17 = 0x0;
    *(uint8_t*)0x7fff001ffd16 = 0x0;
    *(uint8_t*)0x7fff001ffd15 = 0x0;
    *(uint8_t*)0x7fff001ffd14 = 0x0;
    *(uint8_t*)0x7fff001ffd13 = 0x0;
    *(uint8_t*)0x7fff001ffd12 = 0x0;
    *(uint8_t*)0x7fff001ffd11 = 0x0;
    *(uint128_t*)0x7fff001ffd10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t205;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffd2f = 0x0;
    *(uint8_t*)0x7fff001ffd2e = 0x0;
    *(uint8_t*)0x7fff001ffd2d = 0x0;
    *(uint8_t*)0x7fff001ffd2c = 0x0;
    *(uint8_t*)0x7fff001ffd2b = 0x0;
    *(uint8_t*)0x7fff001ffd2a = 0x0;
    *(uint8_t*)0x7fff001ffd29 = 0x0;
    *(uint8_t*)0x7fff001ffd28 = 0x0;
    *(uint8_t*)0x7fff001ffd27 = 0x0;
    *(uint8_t*)0x7fff001ffd26 = 0x0;
    *(uint8_t*)0x7fff001ffd25 = 0x0;
    *(uint8_t*)0x7fff001ffd24 = 0x0;
    *(uint8_t*)0x7fff001ffd23 = 0x0;
    *(uint8_t*)0x7fff001ffd22 = 0x0;
    *(uint8_t*)0x7fff001ffd21 = 0x0;
    *(uint128_t*)0x7fff001ffd20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffd3f = 0x0;
    *(uint8_t*)0x7fff001ffd3e = 0x0;
    *(uint8_t*)0x7fff001ffd3d = 0x0;
    *(uint8_t*)0x7fff001ffd3c = 0x0;
    *(uint8_t*)0x7fff001ffd3b = 0x0;
    *(uint8_t*)0x7fff001ffd3a = 0x0;
    *(uint8_t*)0x7fff001ffd39 = 0x0;
    *(uint8_t*)0x7fff001ffd38 = 0x0;
    *(uint8_t*)0x7fff001ffd37 = 0x0;
    *(uint8_t*)0x7fff001ffd36 = 0x0;
    *(uint8_t*)0x7fff001ffd35 = 0x0;
    *(uint8_t*)0x7fff001ffd34 = 0x0;
    *(uint8_t*)0x7fff001ffd33 = 0x0;
    *(uint8_t*)0x7fff001ffd32 = 0x0;
    *(uint8_t*)0x7fff001ffd31 = 0x0;
    *(uint128_t*)0x7fff001ffd30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffd4f = 0x0;
    *(uint8_t*)0x7fff001ffd4e = 0x0;
    *(uint8_t*)0x7fff001ffd4d = 0x0;
    *(uint8_t*)0x7fff001ffd4c = 0x0;
    *(uint8_t*)0x7fff001ffd4b = 0x0;
    *(uint8_t*)0x7fff001ffd4a = 0x0;
    *(uint8_t*)0x7fff001ffd49 = 0x0;
    *(uint8_t*)0x7fff001ffd48 = 0x0;
    *(uint8_t*)0x7fff001ffd47 = 0x0;
    *(uint8_t*)0x7fff001ffd46 = 0x0;
    *(uint8_t*)0x7fff001ffd45 = 0x0;
    *(uint8_t*)0x7fff001ffd44 = 0x0;
    *(uint8_t*)0x7fff001ffd43 = 0x0;
    *(uint8_t*)0x7fff001ffd42 = 0x0;
    *(uint8_t*)0x7fff001ffd41 = 0x0;
    *(uint128_t*)0x7fff001ffd40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffd5f = 0x0;
    *(uint8_t*)0x7fff001ffd5e = 0x0;
    *(uint8_t*)0x7fff001ffd5d = 0x0;
    *(uint8_t*)0x7fff001ffd5c = 0x0;
    *(uint8_t*)0x7fff001ffd5b = 0x0;
    *(uint8_t*)0x7fff001ffd5a = 0x0;
    *(uint8_t*)0x7fff001ffd59 = 0x0;
    *(uint8_t*)0x7fff001ffd58 = 0x0;
    *(uint8_t*)0x7fff001ffd57 = 0x0;
    *(uint8_t*)0x7fff001ffd56 = 0x0;
    *(uint8_t*)0x7fff001ffd55 = 0x0;
    *(uint8_t*)0x7fff001ffd54 = 0x0;
    *(uint8_t*)0x7fff001ffd53 = 0x0;
    *(uint8_t*)0x7fff001ffd52 = 0x0;
    *(uint8_t*)0x7fff001ffd51 = 0x0;
    *(uint128_t*)0x7fff001ffd50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffd6f = 0x0;
    *(uint8_t*)0x7fff001ffd6e = 0x0;
    *(uint8_t*)0x7fff001ffd6d = 0x0;
    *(uint8_t*)0x7fff001ffd6c = 0x0;
    *(uint8_t*)0x7fff001ffd6b = 0x0;
    *(uint8_t*)0x7fff001ffd6a = 0x0;
    *(uint8_t*)0x7fff001ffd69 = 0x0;
    *(uint8_t*)0x7fff001ffd68 = 0x0;
    *(uint8_t*)0x7fff001ffd67 = 0x0;
    *(uint8_t*)0x7fff001ffd66 = 0x0;
    *(uint8_t*)0x7fff001ffd65 = 0x0;
    *(uint8_t*)0x7fff001ffd64 = 0x0;
    *(uint8_t*)0x7fff001ffd63 = 0x0;
    *(uint8_t*)0x7fff001ffd62 = 0x0;
    *(uint8_t*)0x7fff001ffd61 = 0x0;
    *(uint128_t*)0x7fff001ffd60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffd7f = 0x0;
    *(uint8_t*)0x7fff001ffd7e = 0x0;
    *(uint8_t*)0x7fff001ffd7d = 0x0;
    *(uint8_t*)0x7fff001ffd7c = 0x0;
    *(uint8_t*)0x7fff001ffd7b = 0x0;
    *(uint8_t*)0x7fff001ffd7a = 0x0;
    *(uint8_t*)0x7fff001ffd79 = 0x0;
    *(uint8_t*)0x7fff001ffd78 = 0x0;
    *(uint8_t*)0x7fff001ffd77 = 0x0;
    *(uint8_t*)0x7fff001ffd76 = 0x0;
    *(uint8_t*)0x7fff001ffd75 = 0x0;
    *(uint8_t*)0x7fff001ffd74 = 0x0;
    *(uint8_t*)0x7fff001ffd73 = 0x0;
    *(uint8_t*)0x7fff001ffd72 = 0x0;
    *(uint8_t*)0x7fff001ffd71 = 0x0;
    *(uint128_t*)0x7fff001ffd70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffd8f = 0x0;
    *(uint8_t*)0x7fff001ffd8e = 0x0;
    *(uint8_t*)0x7fff001ffd8d = 0x0;
    *(uint8_t*)0x7fff001ffd8c = 0x0;
    *(uint8_t*)0x7fff001ffd8b = 0x0;
    *(uint8_t*)0x7fff001ffd8a = 0x0;
    *(uint8_t*)0x7fff001ffd89 = 0x0;
    *(uint8_t*)0x7fff001ffd88 = 0x0;
    *(uint8_t*)0x7fff001ffd87 = 0x0;
    *(uint8_t*)0x7fff001ffd86 = 0x0;
    *(uint8_t*)0x7fff001ffd85 = 0x0;
    *(uint8_t*)0x7fff001ffd84 = 0x0;
    *(uint8_t*)0x7fff001ffd83 = 0x0;
    *(uint8_t*)0x7fff001ffd82 = 0x0;
    *(uint8_t*)0x7fff001ffd81 = 0x0;
    *(uint128_t*)0x7fff001ffd80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffd9f = 0x0;
    *(uint8_t*)0x7fff001ffd9e = 0x0;
    *(uint8_t*)0x7fff001ffd9d = 0x0;
    *(uint8_t*)0x7fff001ffd9c = 0x0;
    *(uint8_t*)0x7fff001ffd9b = 0x0;
    *(uint8_t*)0x7fff001ffd9a = 0x0;
    *(uint8_t*)0x7fff001ffd99 = 0x0;
    *(uint8_t*)0x7fff001ffd98 = 0x0;
    *(uint8_t*)0x7fff001ffd97 = 0x0;
    *(uint8_t*)0x7fff001ffd96 = 0x0;
    *(uint8_t*)0x7fff001ffd95 = 0x0;
    *(uint8_t*)0x7fff001ffd94 = 0x0;
    *(uint8_t*)0x7fff001ffd93 = 0x0;
    *(uint8_t*)0x7fff001ffd92 = 0x0;
    *(uint8_t*)0x7fff001ffd91 = 0x0;
    *(uint128_t*)0x7fff001ffd90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t206;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffdaf = 0x0;
    *(uint8_t*)0x7fff001ffdae = 0x0;
    *(uint8_t*)0x7fff001ffdad = 0x0;
    *(uint8_t*)0x7fff001ffdac = 0x0;
    *(uint8_t*)0x7fff001ffdab = 0x0;
    *(uint8_t*)0x7fff001ffdaa = 0x0;
    *(uint8_t*)0x7fff001ffda9 = 0x0;
    *(uint8_t*)0x7fff001ffda8 = 0x0;
    *(uint8_t*)0x7fff001ffda7 = 0x0;
    *(uint8_t*)0x7fff001ffda6 = 0x0;
    *(uint8_t*)0x7fff001ffda5 = 0x0;
    *(uint8_t*)0x7fff001ffda4 = 0x0;
    *(uint8_t*)0x7fff001ffda3 = 0x0;
    *(uint8_t*)0x7fff001ffda2 = 0x0;
    *(uint8_t*)0x7fff001ffda1 = 0x0;
    *(uint128_t*)0x7fff001ffda0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffdbf = 0x0;
    *(uint8_t*)0x7fff001ffdbe = 0x0;
    *(uint8_t*)0x7fff001ffdbd = 0x0;
    *(uint8_t*)0x7fff001ffdbc = 0x0;
    *(uint8_t*)0x7fff001ffdbb = 0x0;
    *(uint8_t*)0x7fff001ffdba = 0x0;
    *(uint8_t*)0x7fff001ffdb9 = 0x0;
    *(uint8_t*)0x7fff001ffdb8 = 0x0;
    *(uint8_t*)0x7fff001ffdb7 = 0x0;
    *(uint8_t*)0x7fff001ffdb6 = 0x0;
    *(uint8_t*)0x7fff001ffdb5 = 0x0;
    *(uint8_t*)0x7fff001ffdb4 = 0x0;
    *(uint8_t*)0x7fff001ffdb3 = 0x0;
    *(uint8_t*)0x7fff001ffdb2 = 0x0;
    *(uint8_t*)0x7fff001ffdb1 = 0x0;
    *(uint128_t*)0x7fff001ffdb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffdcf = 0x0;
    *(uint8_t*)0x7fff001ffdce = 0x0;
    *(uint8_t*)0x7fff001ffdcd = 0x0;
    *(uint8_t*)0x7fff001ffdcc = 0x0;
    *(uint8_t*)0x7fff001ffdcb = 0x0;
    *(uint8_t*)0x7fff001ffdca = 0x0;
    *(uint8_t*)0x7fff001ffdc9 = 0x0;
    *(uint8_t*)0x7fff001ffdc8 = 0x0;
    *(uint8_t*)0x7fff001ffdc7 = 0x0;
    *(uint8_t*)0x7fff001ffdc6 = 0x0;
    *(uint8_t*)0x7fff001ffdc5 = 0x0;
    *(uint8_t*)0x7fff001ffdc4 = 0x0;
    *(uint8_t*)0x7fff001ffdc3 = 0x0;
    *(uint8_t*)0x7fff001ffdc2 = 0x0;
    *(uint8_t*)0x7fff001ffdc1 = 0x0;
    *(uint128_t*)0x7fff001ffdc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffddf = 0x0;
    *(uint8_t*)0x7fff001ffdde = 0x0;
    *(uint8_t*)0x7fff001ffddd = 0x0;
    *(uint8_t*)0x7fff001ffddc = 0x0;
    *(uint8_t*)0x7fff001ffddb = 0x0;
    *(uint8_t*)0x7fff001ffdda = 0x0;
    *(uint8_t*)0x7fff001ffdd9 = 0x0;
    *(uint8_t*)0x7fff001ffdd8 = 0x0;
    *(uint8_t*)0x7fff001ffdd7 = 0x0;
    *(uint8_t*)0x7fff001ffdd6 = 0x0;
    *(uint8_t*)0x7fff001ffdd5 = 0x0;
    *(uint8_t*)0x7fff001ffdd4 = 0x0;
    *(uint8_t*)0x7fff001ffdd3 = 0x0;
    *(uint8_t*)0x7fff001ffdd2 = 0x0;
    *(uint8_t*)0x7fff001ffdd1 = 0x0;
    *(uint128_t*)0x7fff001ffdd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffdef = 0x0;
    *(uint8_t*)0x7fff001ffdee = 0x0;
    *(uint8_t*)0x7fff001ffded = 0x0;
    *(uint8_t*)0x7fff001ffdec = 0x0;
    *(uint8_t*)0x7fff001ffdeb = 0x0;
    *(uint8_t*)0x7fff001ffdea = 0x0;
    *(uint8_t*)0x7fff001ffde9 = 0x0;
    *(uint8_t*)0x7fff001ffde8 = 0x0;
    *(uint8_t*)0x7fff001ffde7 = 0x0;
    *(uint8_t*)0x7fff001ffde6 = 0x0;
    *(uint8_t*)0x7fff001ffde5 = 0x0;
    *(uint8_t*)0x7fff001ffde4 = 0x0;
    *(uint8_t*)0x7fff001ffde3 = 0x0;
    *(uint8_t*)0x7fff001ffde2 = 0x0;
    *(uint8_t*)0x7fff001ffde1 = 0x0;
    *(uint128_t*)0x7fff001ffde0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffdff = 0x0;
    *(uint8_t*)0x7fff001ffdfe = 0x0;
    *(uint8_t*)0x7fff001ffdfd = 0x0;
    *(uint8_t*)0x7fff001ffdfc = 0x0;
    *(uint8_t*)0x7fff001ffdfb = 0x0;
    *(uint8_t*)0x7fff001ffdfa = 0x0;
    *(uint8_t*)0x7fff001ffdf9 = 0x0;
    *(uint8_t*)0x7fff001ffdf8 = 0x0;
    *(uint8_t*)0x7fff001ffdf7 = 0x0;
    *(uint8_t*)0x7fff001ffdf6 = 0x0;
    *(uint8_t*)0x7fff001ffdf5 = 0x0;
    *(uint8_t*)0x7fff001ffdf4 = 0x0;
    *(uint8_t*)0x7fff001ffdf3 = 0x0;
    *(uint8_t*)0x7fff001ffdf2 = 0x0;
    *(uint8_t*)0x7fff001ffdf1 = 0x0;
    *(uint128_t*)0x7fff001ffdf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffe0f = 0x0;
    *(uint8_t*)0x7fff001ffe0e = 0x0;
    *(uint8_t*)0x7fff001ffe0d = 0x0;
    *(uint8_t*)0x7fff001ffe0c = 0x0;
    *(uint8_t*)0x7fff001ffe0b = 0x0;
    *(uint8_t*)0x7fff001ffe0a = 0x0;
    *(uint8_t*)0x7fff001ffe09 = 0x0;
    *(uint8_t*)0x7fff001ffe08 = 0x0;
    *(uint8_t*)0x7fff001ffe07 = 0x0;
    *(uint8_t*)0x7fff001ffe06 = 0x0;
    *(uint8_t*)0x7fff001ffe05 = 0x0;
    *(uint8_t*)0x7fff001ffe04 = 0x0;
    *(uint8_t*)0x7fff001ffe03 = 0x0;
    *(uint8_t*)0x7fff001ffe02 = 0x0;
    *(uint8_t*)0x7fff001ffe01 = 0x0;
    *(uint128_t*)0x7fff001ffe00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffe1f = 0x0;
    *(uint8_t*)0x7fff001ffe1e = 0x0;
    *(uint8_t*)0x7fff001ffe1d = 0x0;
    *(uint8_t*)0x7fff001ffe1c = 0x0;
    *(uint8_t*)0x7fff001ffe1b = 0x0;
    *(uint8_t*)0x7fff001ffe1a = 0x0;
    *(uint8_t*)0x7fff001ffe19 = 0x0;
    *(uint8_t*)0x7fff001ffe18 = 0x0;
    *(uint8_t*)0x7fff001ffe17 = 0x0;
    *(uint8_t*)0x7fff001ffe16 = 0x0;
    *(uint8_t*)0x7fff001ffe15 = 0x0;
    *(uint8_t*)0x7fff001ffe14 = 0x0;
    *(uint8_t*)0x7fff001ffe13 = 0x0;
    *(uint8_t*)0x7fff001ffe12 = 0x0;
    *(uint8_t*)0x7fff001ffe11 = 0x0;
    *(uint128_t*)0x7fff001ffe10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t207;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffe2f = 0x0;
    *(uint8_t*)0x7fff001ffe2e = 0x0;
    *(uint8_t*)0x7fff001ffe2d = 0x0;
    *(uint8_t*)0x7fff001ffe2c = 0x0;
    *(uint8_t*)0x7fff001ffe2b = 0x0;
    *(uint8_t*)0x7fff001ffe2a = 0x0;
    *(uint8_t*)0x7fff001ffe29 = 0x0;
    *(uint8_t*)0x7fff001ffe28 = 0x0;
    *(uint8_t*)0x7fff001ffe27 = 0x0;
    *(uint8_t*)0x7fff001ffe26 = 0x0;
    *(uint8_t*)0x7fff001ffe25 = 0x0;
    *(uint8_t*)0x7fff001ffe24 = 0x0;
    *(uint8_t*)0x7fff001ffe23 = 0x0;
    *(uint8_t*)0x7fff001ffe22 = 0x0;
    *(uint8_t*)0x7fff001ffe21 = 0x0;
    *(uint128_t*)0x7fff001ffe20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffe3f = 0x0;
    *(uint8_t*)0x7fff001ffe3e = 0x0;
    *(uint8_t*)0x7fff001ffe3d = 0x0;
    *(uint8_t*)0x7fff001ffe3c = 0x0;
    *(uint8_t*)0x7fff001ffe3b = 0x0;
    *(uint8_t*)0x7fff001ffe3a = 0x0;
    *(uint8_t*)0x7fff001ffe39 = 0x0;
    *(uint8_t*)0x7fff001ffe38 = 0x0;
    *(uint8_t*)0x7fff001ffe37 = 0x0;
    *(uint8_t*)0x7fff001ffe36 = 0x0;
    *(uint8_t*)0x7fff001ffe35 = 0x0;
    *(uint8_t*)0x7fff001ffe34 = 0x0;
    *(uint8_t*)0x7fff001ffe33 = 0x0;
    *(uint8_t*)0x7fff001ffe32 = 0x0;
    *(uint8_t*)0x7fff001ffe31 = 0x0;
    *(uint128_t*)0x7fff001ffe30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffe4f = 0x0;
    *(uint8_t*)0x7fff001ffe4e = 0x0;
    *(uint8_t*)0x7fff001ffe4d = 0x0;
    *(uint8_t*)0x7fff001ffe4c = 0x0;
    *(uint8_t*)0x7fff001ffe4b = 0x0;
    *(uint8_t*)0x7fff001ffe4a = 0x0;
    *(uint8_t*)0x7fff001ffe49 = 0x0;
    *(uint8_t*)0x7fff001ffe48 = 0x0;
    *(uint8_t*)0x7fff001ffe47 = 0x0;
    *(uint8_t*)0x7fff001ffe46 = 0x0;
    *(uint8_t*)0x7fff001ffe45 = 0x0;
    *(uint8_t*)0x7fff001ffe44 = 0x0;
    *(uint8_t*)0x7fff001ffe43 = 0x0;
    *(uint8_t*)0x7fff001ffe42 = 0x0;
    *(uint8_t*)0x7fff001ffe41 = 0x0;
    *(uint128_t*)0x7fff001ffe40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffe5f = 0x0;
    *(uint8_t*)0x7fff001ffe5e = 0x0;
    *(uint8_t*)0x7fff001ffe5d = 0x0;
    *(uint8_t*)0x7fff001ffe5c = 0x0;
    *(uint8_t*)0x7fff001ffe5b = 0x0;
    *(uint8_t*)0x7fff001ffe5a = 0x0;
    *(uint8_t*)0x7fff001ffe59 = 0x0;
    *(uint8_t*)0x7fff001ffe58 = 0x0;
    *(uint8_t*)0x7fff001ffe57 = 0x0;
    *(uint8_t*)0x7fff001ffe56 = 0x0;
    *(uint8_t*)0x7fff001ffe55 = 0x0;
    *(uint8_t*)0x7fff001ffe54 = 0x0;
    *(uint8_t*)0x7fff001ffe53 = 0x0;
    *(uint8_t*)0x7fff001ffe52 = 0x0;
    *(uint8_t*)0x7fff001ffe51 = 0x0;
    *(uint128_t*)0x7fff001ffe50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffe6f = 0x0;
    *(uint8_t*)0x7fff001ffe6e = 0x0;
    *(uint8_t*)0x7fff001ffe6d = 0x0;
    *(uint8_t*)0x7fff001ffe6c = 0x0;
    *(uint8_t*)0x7fff001ffe6b = 0x0;
    *(uint8_t*)0x7fff001ffe6a = 0x0;
    *(uint8_t*)0x7fff001ffe69 = 0x0;
    *(uint8_t*)0x7fff001ffe68 = 0x0;
    *(uint8_t*)0x7fff001ffe67 = 0x0;
    *(uint8_t*)0x7fff001ffe66 = 0x0;
    *(uint8_t*)0x7fff001ffe65 = 0x0;
    *(uint8_t*)0x7fff001ffe64 = 0x0;
    *(uint8_t*)0x7fff001ffe63 = 0x0;
    *(uint8_t*)0x7fff001ffe62 = 0x0;
    *(uint8_t*)0x7fff001ffe61 = 0x0;
    *(uint128_t*)0x7fff001ffe60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffe7f = 0x0;
    *(uint8_t*)0x7fff001ffe7e = 0x0;
    *(uint8_t*)0x7fff001ffe7d = 0x0;
    *(uint8_t*)0x7fff001ffe7c = 0x0;
    *(uint8_t*)0x7fff001ffe7b = 0x0;
    *(uint8_t*)0x7fff001ffe7a = 0x0;
    *(uint8_t*)0x7fff001ffe79 = 0x0;
    *(uint8_t*)0x7fff001ffe78 = 0x0;
    *(uint8_t*)0x7fff001ffe77 = 0x0;
    *(uint8_t*)0x7fff001ffe76 = 0x0;
    *(uint8_t*)0x7fff001ffe75 = 0x0;
    *(uint8_t*)0x7fff001ffe74 = 0x0;
    *(uint8_t*)0x7fff001ffe73 = 0x0;
    *(uint8_t*)0x7fff001ffe72 = 0x0;
    *(uint8_t*)0x7fff001ffe71 = 0x0;
    *(uint128_t*)0x7fff001ffe70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001ffe8f = 0x0;
    *(uint8_t*)0x7fff001ffe8e = 0x0;
    *(uint8_t*)0x7fff001ffe8d = 0x0;
    *(uint8_t*)0x7fff001ffe8c = 0x0;
    *(uint8_t*)0x7fff001ffe8b = 0x0;
    *(uint8_t*)0x7fff001ffe8a = 0x0;
    *(uint8_t*)0x7fff001ffe89 = 0x0;
    *(uint8_t*)0x7fff001ffe88 = 0x0;
    *(uint8_t*)0x7fff001ffe87 = 0x0;
    *(uint8_t*)0x7fff001ffe86 = 0x0;
    *(uint8_t*)0x7fff001ffe85 = 0x0;
    *(uint8_t*)0x7fff001ffe84 = 0x0;
    *(uint8_t*)0x7fff001ffe83 = 0x0;
    *(uint8_t*)0x7fff001ffe82 = 0x0;
    *(uint8_t*)0x7fff001ffe81 = 0x0;
    *(uint128_t*)0x7fff001ffe80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001ffe9f = 0x0;
    *(uint8_t*)0x7fff001ffe9e = 0x0;
    *(uint8_t*)0x7fff001ffe9d = 0x0;
    *(uint8_t*)0x7fff001ffe9c = 0x0;
    *(uint8_t*)0x7fff001ffe9b = 0x0;
    *(uint8_t*)0x7fff001ffe9a = 0x0;
    *(uint8_t*)0x7fff001ffe99 = 0x0;
    *(uint8_t*)0x7fff001ffe98 = 0x0;
    *(uint8_t*)0x7fff001ffe97 = 0x0;
    *(uint8_t*)0x7fff001ffe96 = 0x0;
    *(uint8_t*)0x7fff001ffe95 = 0x0;
    *(uint8_t*)0x7fff001ffe94 = 0x0;
    *(uint8_t*)0x7fff001ffe93 = 0x0;
    *(uint8_t*)0x7fff001ffe92 = 0x0;
    *(uint8_t*)0x7fff001ffe91 = 0x0;
    *(uint128_t*)0x7fff001ffe90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t208;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001ffeaf = 0x0;
    *(uint8_t*)0x7fff001ffeae = 0x0;
    *(uint8_t*)0x7fff001ffead = 0x0;
    *(uint8_t*)0x7fff001ffeac = 0x0;
    *(uint8_t*)0x7fff001ffeab = 0x0;
    *(uint8_t*)0x7fff001ffeaa = 0x0;
    *(uint8_t*)0x7fff001ffea9 = 0x0;
    *(uint8_t*)0x7fff001ffea8 = 0x0;
    *(uint8_t*)0x7fff001ffea7 = 0x0;
    *(uint8_t*)0x7fff001ffea6 = 0x0;
    *(uint8_t*)0x7fff001ffea5 = 0x0;
    *(uint8_t*)0x7fff001ffea4 = 0x0;
    *(uint8_t*)0x7fff001ffea3 = 0x0;
    *(uint8_t*)0x7fff001ffea2 = 0x0;
    *(uint8_t*)0x7fff001ffea1 = 0x0;
    *(uint128_t*)0x7fff001ffea0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001ffebf = 0x0;
    *(uint8_t*)0x7fff001ffebe = 0x0;
    *(uint8_t*)0x7fff001ffebd = 0x0;
    *(uint8_t*)0x7fff001ffebc = 0x0;
    *(uint8_t*)0x7fff001ffebb = 0x0;
    *(uint8_t*)0x7fff001ffeba = 0x0;
    *(uint8_t*)0x7fff001ffeb9 = 0x0;
    *(uint8_t*)0x7fff001ffeb8 = 0x0;
    *(uint8_t*)0x7fff001ffeb7 = 0x0;
    *(uint8_t*)0x7fff001ffeb6 = 0x0;
    *(uint8_t*)0x7fff001ffeb5 = 0x0;
    *(uint8_t*)0x7fff001ffeb4 = 0x0;
    *(uint8_t*)0x7fff001ffeb3 = 0x0;
    *(uint8_t*)0x7fff001ffeb2 = 0x0;
    *(uint8_t*)0x7fff001ffeb1 = 0x0;
    *(uint128_t*)0x7fff001ffeb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001ffecf = 0x0;
    *(uint8_t*)0x7fff001ffece = 0x0;
    *(uint8_t*)0x7fff001ffecd = 0x0;
    *(uint8_t*)0x7fff001ffecc = 0x0;
    *(uint8_t*)0x7fff001ffecb = 0x0;
    *(uint8_t*)0x7fff001ffeca = 0x0;
    *(uint8_t*)0x7fff001ffec9 = 0x0;
    *(uint8_t*)0x7fff001ffec8 = 0x0;
    *(uint8_t*)0x7fff001ffec7 = 0x0;
    *(uint8_t*)0x7fff001ffec6 = 0x0;
    *(uint8_t*)0x7fff001ffec5 = 0x0;
    *(uint8_t*)0x7fff001ffec4 = 0x0;
    *(uint8_t*)0x7fff001ffec3 = 0x0;
    *(uint8_t*)0x7fff001ffec2 = 0x0;
    *(uint8_t*)0x7fff001ffec1 = 0x0;
    *(uint128_t*)0x7fff001ffec0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001ffedf = 0x0;
    *(uint8_t*)0x7fff001ffede = 0x0;
    *(uint8_t*)0x7fff001ffedd = 0x0;
    *(uint8_t*)0x7fff001ffedc = 0x0;
    *(uint8_t*)0x7fff001ffedb = 0x0;
    *(uint8_t*)0x7fff001ffeda = 0x0;
    *(uint8_t*)0x7fff001ffed9 = 0x0;
    *(uint8_t*)0x7fff001ffed8 = 0x0;
    *(uint8_t*)0x7fff001ffed7 = 0x0;
    *(uint8_t*)0x7fff001ffed6 = 0x0;
    *(uint8_t*)0x7fff001ffed5 = 0x0;
    *(uint8_t*)0x7fff001ffed4 = 0x0;
    *(uint8_t*)0x7fff001ffed3 = 0x0;
    *(uint8_t*)0x7fff001ffed2 = 0x0;
    *(uint8_t*)0x7fff001ffed1 = 0x0;
    *(uint128_t*)0x7fff001ffed0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001ffeef = 0x0;
    *(uint8_t*)0x7fff001ffeee = 0x0;
    *(uint8_t*)0x7fff001ffeed = 0x0;
    *(uint8_t*)0x7fff001ffeec = 0x0;
    *(uint8_t*)0x7fff001ffeeb = 0x0;
    *(uint8_t*)0x7fff001ffeea = 0x0;
    *(uint8_t*)0x7fff001ffee9 = 0x0;
    *(uint8_t*)0x7fff001ffee8 = 0x0;
    *(uint8_t*)0x7fff001ffee7 = 0x0;
    *(uint8_t*)0x7fff001ffee6 = 0x0;
    *(uint8_t*)0x7fff001ffee5 = 0x0;
    *(uint8_t*)0x7fff001ffee4 = 0x0;
    *(uint8_t*)0x7fff001ffee3 = 0x0;
    *(uint8_t*)0x7fff001ffee2 = 0x0;
    *(uint8_t*)0x7fff001ffee1 = 0x0;
    *(uint128_t*)0x7fff001ffee0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001ffeff = 0x0;
    *(uint8_t*)0x7fff001ffefe = 0x0;
    *(uint8_t*)0x7fff001ffefd = 0x0;
    *(uint8_t*)0x7fff001ffefc = 0x0;
    *(uint8_t*)0x7fff001ffefb = 0x0;
    *(uint8_t*)0x7fff001ffefa = 0x0;
    *(uint8_t*)0x7fff001ffef9 = 0x0;
    *(uint8_t*)0x7fff001ffef8 = 0x0;
    *(uint8_t*)0x7fff001ffef7 = 0x0;
    *(uint8_t*)0x7fff001ffef6 = 0x0;
    *(uint8_t*)0x7fff001ffef5 = 0x0;
    *(uint8_t*)0x7fff001ffef4 = 0x0;
    *(uint8_t*)0x7fff001ffef3 = 0x0;
    *(uint8_t*)0x7fff001ffef2 = 0x0;
    *(uint8_t*)0x7fff001ffef1 = 0x0;
    *(uint128_t*)0x7fff001ffef0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fff0f = 0x0;
    *(uint8_t*)0x7fff001fff0e = 0x0;
    *(uint8_t*)0x7fff001fff0d = 0x0;
    *(uint8_t*)0x7fff001fff0c = 0x0;
    *(uint8_t*)0x7fff001fff0b = 0x0;
    *(uint8_t*)0x7fff001fff0a = 0x0;
    *(uint8_t*)0x7fff001fff09 = 0x0;
    *(uint8_t*)0x7fff001fff08 = 0x0;
    *(uint8_t*)0x7fff001fff07 = 0x0;
    *(uint8_t*)0x7fff001fff06 = 0x0;
    *(uint8_t*)0x7fff001fff05 = 0x0;
    *(uint8_t*)0x7fff001fff04 = 0x0;
    *(uint8_t*)0x7fff001fff03 = 0x0;
    *(uint8_t*)0x7fff001fff02 = 0x0;
    *(uint8_t*)0x7fff001fff01 = 0x0;
    *(uint128_t*)0x7fff001fff00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fff1f = 0x0;
    *(uint8_t*)0x7fff001fff1e = 0x0;
    *(uint8_t*)0x7fff001fff1d = 0x0;
    *(uint8_t*)0x7fff001fff1c = 0x0;
    *(uint8_t*)0x7fff001fff1b = 0x0;
    *(uint8_t*)0x7fff001fff1a = 0x0;
    *(uint8_t*)0x7fff001fff19 = 0x0;
    *(uint8_t*)0x7fff001fff18 = 0x0;
    *(uint8_t*)0x7fff001fff17 = 0x0;
    *(uint8_t*)0x7fff001fff16 = 0x0;
    *(uint8_t*)0x7fff001fff15 = 0x0;
    *(uint8_t*)0x7fff001fff14 = 0x0;
    *(uint8_t*)0x7fff001fff13 = 0x0;
    *(uint8_t*)0x7fff001fff12 = 0x0;
    *(uint8_t*)0x7fff001fff11 = 0x0;
    *(uint128_t*)0x7fff001fff10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t209;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fff2f = 0x0;
    *(uint8_t*)0x7fff001fff2e = 0x0;
    *(uint8_t*)0x7fff001fff2d = 0x0;
    *(uint8_t*)0x7fff001fff2c = 0x0;
    *(uint8_t*)0x7fff001fff2b = 0x0;
    *(uint8_t*)0x7fff001fff2a = 0x0;
    *(uint8_t*)0x7fff001fff29 = 0x0;
    *(uint8_t*)0x7fff001fff28 = 0x0;
    *(uint8_t*)0x7fff001fff27 = 0x0;
    *(uint8_t*)0x7fff001fff26 = 0x0;
    *(uint8_t*)0x7fff001fff25 = 0x0;
    *(uint8_t*)0x7fff001fff24 = 0x0;
    *(uint8_t*)0x7fff001fff23 = 0x0;
    *(uint8_t*)0x7fff001fff22 = 0x0;
    *(uint8_t*)0x7fff001fff21 = 0x0;
    *(uint128_t*)0x7fff001fff20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fff3f = 0x0;
    *(uint8_t*)0x7fff001fff3e = 0x0;
    *(uint8_t*)0x7fff001fff3d = 0x0;
    *(uint8_t*)0x7fff001fff3c = 0x0;
    *(uint8_t*)0x7fff001fff3b = 0x0;
    *(uint8_t*)0x7fff001fff3a = 0x0;
    *(uint8_t*)0x7fff001fff39 = 0x0;
    *(uint8_t*)0x7fff001fff38 = 0x0;
    *(uint8_t*)0x7fff001fff37 = 0x0;
    *(uint8_t*)0x7fff001fff36 = 0x0;
    *(uint8_t*)0x7fff001fff35 = 0x0;
    *(uint8_t*)0x7fff001fff34 = 0x0;
    *(uint8_t*)0x7fff001fff33 = 0x0;
    *(uint8_t*)0x7fff001fff32 = 0x0;
    *(uint8_t*)0x7fff001fff31 = 0x0;
    *(uint128_t*)0x7fff001fff30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fff4f = 0x0;
    *(uint8_t*)0x7fff001fff4e = 0x0;
    *(uint8_t*)0x7fff001fff4d = 0x0;
    *(uint8_t*)0x7fff001fff4c = 0x0;
    *(uint8_t*)0x7fff001fff4b = 0x0;
    *(uint8_t*)0x7fff001fff4a = 0x0;
    *(uint8_t*)0x7fff001fff49 = 0x0;
    *(uint8_t*)0x7fff001fff48 = 0x0;
    *(uint8_t*)0x7fff001fff47 = 0x0;
    *(uint8_t*)0x7fff001fff46 = 0x0;
    *(uint8_t*)0x7fff001fff45 = 0x0;
    *(uint8_t*)0x7fff001fff44 = 0x0;
    *(uint8_t*)0x7fff001fff43 = 0x0;
    *(uint8_t*)0x7fff001fff42 = 0x0;
    *(uint8_t*)0x7fff001fff41 = 0x0;
    *(uint128_t*)0x7fff001fff40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fff5f = 0x0;
    *(uint8_t*)0x7fff001fff5e = 0x0;
    *(uint8_t*)0x7fff001fff5d = 0x0;
    *(uint8_t*)0x7fff001fff5c = 0x0;
    *(uint8_t*)0x7fff001fff5b = 0x0;
    *(uint8_t*)0x7fff001fff5a = 0x0;
    *(uint8_t*)0x7fff001fff59 = 0x0;
    *(uint8_t*)0x7fff001fff58 = 0x0;
    *(uint8_t*)0x7fff001fff57 = 0x0;
    *(uint8_t*)0x7fff001fff56 = 0x0;
    *(uint8_t*)0x7fff001fff55 = 0x0;
    *(uint8_t*)0x7fff001fff54 = 0x0;
    *(uint8_t*)0x7fff001fff53 = 0x0;
    *(uint8_t*)0x7fff001fff52 = 0x0;
    *(uint8_t*)0x7fff001fff51 = 0x0;
    *(uint128_t*)0x7fff001fff50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fff6f = 0x0;
    *(uint8_t*)0x7fff001fff6e = 0x0;
    *(uint8_t*)0x7fff001fff6d = 0x0;
    *(uint8_t*)0x7fff001fff6c = 0x0;
    *(uint8_t*)0x7fff001fff6b = 0x0;
    *(uint8_t*)0x7fff001fff6a = 0x0;
    *(uint8_t*)0x7fff001fff69 = 0x0;
    *(uint8_t*)0x7fff001fff68 = 0x0;
    *(uint8_t*)0x7fff001fff67 = 0x0;
    *(uint8_t*)0x7fff001fff66 = 0x0;
    *(uint8_t*)0x7fff001fff65 = 0x0;
    *(uint8_t*)0x7fff001fff64 = 0x0;
    *(uint8_t*)0x7fff001fff63 = 0x0;
    *(uint8_t*)0x7fff001fff62 = 0x0;
    *(uint8_t*)0x7fff001fff61 = 0x0;
    *(uint128_t*)0x7fff001fff60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fff7f = 0x0;
    *(uint8_t*)0x7fff001fff7e = 0x0;
    *(uint8_t*)0x7fff001fff7d = 0x0;
    *(uint8_t*)0x7fff001fff7c = 0x0;
    *(uint8_t*)0x7fff001fff7b = 0x0;
    *(uint8_t*)0x7fff001fff7a = 0x0;
    *(uint8_t*)0x7fff001fff79 = 0x0;
    *(uint8_t*)0x7fff001fff78 = 0x0;
    *(uint8_t*)0x7fff001fff77 = 0x0;
    *(uint8_t*)0x7fff001fff76 = 0x0;
    *(uint8_t*)0x7fff001fff75 = 0x0;
    *(uint8_t*)0x7fff001fff74 = 0x0;
    *(uint8_t*)0x7fff001fff73 = 0x0;
    *(uint8_t*)0x7fff001fff72 = 0x0;
    *(uint8_t*)0x7fff001fff71 = 0x0;
    *(uint128_t*)0x7fff001fff70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff001fff8f = 0x0;
    *(uint8_t*)0x7fff001fff8e = 0x0;
    *(uint8_t*)0x7fff001fff8d = 0x0;
    *(uint8_t*)0x7fff001fff8c = 0x0;
    *(uint8_t*)0x7fff001fff8b = 0x0;
    *(uint8_t*)0x7fff001fff8a = 0x0;
    *(uint8_t*)0x7fff001fff89 = 0x0;
    *(uint8_t*)0x7fff001fff88 = 0x0;
    *(uint8_t*)0x7fff001fff87 = 0x0;
    *(uint8_t*)0x7fff001fff86 = 0x0;
    *(uint8_t*)0x7fff001fff85 = 0x0;
    *(uint8_t*)0x7fff001fff84 = 0x0;
    *(uint8_t*)0x7fff001fff83 = 0x0;
    *(uint8_t*)0x7fff001fff82 = 0x0;
    *(uint8_t*)0x7fff001fff81 = 0x0;
    *(uint128_t*)0x7fff001fff80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff001fff9f = 0x0;
    *(uint8_t*)0x7fff001fff9e = 0x0;
    *(uint8_t*)0x7fff001fff9d = 0x0;
    *(uint8_t*)0x7fff001fff9c = 0x0;
    *(uint8_t*)0x7fff001fff9b = 0x0;
    *(uint8_t*)0x7fff001fff9a = 0x0;
    *(uint8_t*)0x7fff001fff99 = 0x0;
    *(uint8_t*)0x7fff001fff98 = 0x0;
    *(uint8_t*)0x7fff001fff97 = 0x0;
    *(uint8_t*)0x7fff001fff96 = 0x0;
    *(uint8_t*)0x7fff001fff95 = 0x0;
    *(uint8_t*)0x7fff001fff94 = 0x0;
    *(uint8_t*)0x7fff001fff93 = 0x0;
    *(uint8_t*)0x7fff001fff92 = 0x0;
    *(uint8_t*)0x7fff001fff91 = 0x0;
    *(uint128_t*)0x7fff001fff90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t210;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff001fffaf = 0x0;
    *(uint8_t*)0x7fff001fffae = 0x0;
    *(uint8_t*)0x7fff001fffad = 0x0;
    *(uint8_t*)0x7fff001fffac = 0x0;
    *(uint8_t*)0x7fff001fffab = 0x0;
    *(uint8_t*)0x7fff001fffaa = 0x0;
    *(uint8_t*)0x7fff001fffa9 = 0x0;
    *(uint8_t*)0x7fff001fffa8 = 0x0;
    *(uint8_t*)0x7fff001fffa7 = 0x0;
    *(uint8_t*)0x7fff001fffa6 = 0x0;
    *(uint8_t*)0x7fff001fffa5 = 0x0;
    *(uint8_t*)0x7fff001fffa4 = 0x0;
    *(uint8_t*)0x7fff001fffa3 = 0x0;
    *(uint8_t*)0x7fff001fffa2 = 0x0;
    *(uint8_t*)0x7fff001fffa1 = 0x0;
    *(uint128_t*)0x7fff001fffa0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff001fffbf = 0x0;
    *(uint8_t*)0x7fff001fffbe = 0x0;
    *(uint8_t*)0x7fff001fffbd = 0x0;
    *(uint8_t*)0x7fff001fffbc = 0x0;
    *(uint8_t*)0x7fff001fffbb = 0x0;
    *(uint8_t*)0x7fff001fffba = 0x0;
    *(uint8_t*)0x7fff001fffb9 = 0x0;
    *(uint8_t*)0x7fff001fffb8 = 0x0;
    *(uint8_t*)0x7fff001fffb7 = 0x0;
    *(uint8_t*)0x7fff001fffb6 = 0x0;
    *(uint8_t*)0x7fff001fffb5 = 0x0;
    *(uint8_t*)0x7fff001fffb4 = 0x0;
    *(uint8_t*)0x7fff001fffb3 = 0x0;
    *(uint8_t*)0x7fff001fffb2 = 0x0;
    *(uint8_t*)0x7fff001fffb1 = 0x0;
    *(uint128_t*)0x7fff001fffb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff001fffcf = 0x0;
    *(uint8_t*)0x7fff001fffce = 0x0;
    *(uint8_t*)0x7fff001fffcd = 0x0;
    *(uint8_t*)0x7fff001fffcc = 0x0;
    *(uint8_t*)0x7fff001fffcb = 0x0;
    *(uint8_t*)0x7fff001fffca = 0x0;
    *(uint8_t*)0x7fff001fffc9 = 0x0;
    *(uint8_t*)0x7fff001fffc8 = 0x0;
    *(uint8_t*)0x7fff001fffc7 = 0x0;
    *(uint8_t*)0x7fff001fffc6 = 0x0;
    *(uint8_t*)0x7fff001fffc5 = 0x0;
    *(uint8_t*)0x7fff001fffc4 = 0x0;
    *(uint8_t*)0x7fff001fffc3 = 0x0;
    *(uint8_t*)0x7fff001fffc2 = 0x0;
    *(uint8_t*)0x7fff001fffc1 = 0x0;
    *(uint128_t*)0x7fff001fffc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff001fffdf = 0x0;
    *(uint8_t*)0x7fff001fffde = 0x0;
    *(uint8_t*)0x7fff001fffdd = 0x0;
    *(uint8_t*)0x7fff001fffdc = 0x0;
    *(uint8_t*)0x7fff001fffdb = 0x0;
    *(uint8_t*)0x7fff001fffda = 0x0;
    *(uint8_t*)0x7fff001fffd9 = 0x0;
    *(uint8_t*)0x7fff001fffd8 = 0x0;
    *(uint8_t*)0x7fff001fffd7 = 0x0;
    *(uint8_t*)0x7fff001fffd6 = 0x0;
    *(uint8_t*)0x7fff001fffd5 = 0x0;
    *(uint8_t*)0x7fff001fffd4 = 0x0;
    *(uint8_t*)0x7fff001fffd3 = 0x0;
    *(uint8_t*)0x7fff001fffd2 = 0x0;
    *(uint8_t*)0x7fff001fffd1 = 0x0;
    *(uint128_t*)0x7fff001fffd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff001fffef = 0x0;
    *(uint8_t*)0x7fff001fffee = 0x0;
    *(uint8_t*)0x7fff001fffed = 0x0;
    *(uint8_t*)0x7fff001fffec = 0x0;
    *(uint8_t*)0x7fff001fffeb = 0x0;
    *(uint8_t*)0x7fff001fffea = 0x0;
    *(uint8_t*)0x7fff001fffe9 = 0x0;
    *(uint8_t*)0x7fff001fffe8 = 0x0;
    *(uint8_t*)0x7fff001fffe7 = 0x0;
    *(uint8_t*)0x7fff001fffe6 = 0x0;
    *(uint8_t*)0x7fff001fffe5 = 0x0;
    *(uint8_t*)0x7fff001fffe4 = 0x0;
    *(uint8_t*)0x7fff001fffe3 = 0x0;
    *(uint8_t*)0x7fff001fffe2 = 0x0;
    *(uint8_t*)0x7fff001fffe1 = 0x0;
    *(uint128_t*)0x7fff001fffe0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff001fffff = 0x0;
    *(uint8_t*)0x7fff001ffffe = 0x0;
    *(uint8_t*)0x7fff001ffffd = 0x0;
    *(uint8_t*)0x7fff001ffffc = 0x0;
    *(uint8_t*)0x7fff001ffffb = 0x0;
    *(uint8_t*)0x7fff001ffffa = 0x0;
    *(uint8_t*)0x7fff001ffff9 = 0x0;
    *(uint8_t*)0x7fff001ffff8 = 0x0;
    *(uint8_t*)0x7fff001ffff7 = 0x0;
    *(uint8_t*)0x7fff001ffff6 = 0x0;
    *(uint8_t*)0x7fff001ffff5 = 0x0;
    *(uint8_t*)0x7fff001ffff4 = 0x0;
    *(uint8_t*)0x7fff001ffff3 = 0x0;
    *(uint8_t*)0x7fff001ffff2 = 0x0;
    *(uint8_t*)0x7fff001ffff1 = 0x0;
    *(uint128_t*)0x7fff001ffff0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020000f = 0x0;
    *(uint8_t*)0x7fff0020000e = 0x0;
    *(uint8_t*)0x7fff0020000d = 0x0;
    *(uint8_t*)0x7fff0020000c = 0x0;
    *(uint8_t*)0x7fff0020000b = 0x0;
    *(uint8_t*)0x7fff0020000a = 0x0;
    *(uint8_t*)0x7fff00200009 = 0x0;
    *(uint8_t*)0x7fff00200008 = 0x0;
    *(uint8_t*)0x7fff00200007 = 0x0;
    *(uint8_t*)0x7fff00200006 = 0x0;
    *(uint8_t*)0x7fff00200005 = 0x0;
    *(uint8_t*)0x7fff00200004 = 0x0;
    *(uint8_t*)0x7fff00200003 = 0x0;
    *(uint8_t*)0x7fff00200002 = 0x0;
    *(uint8_t*)0x7fff00200001 = 0x0;
    *(uint128_t*)0x7fff00200000 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020001f = 0x0;
    *(uint8_t*)0x7fff0020001e = 0x0;
    *(uint8_t*)0x7fff0020001d = 0x0;
    *(uint8_t*)0x7fff0020001c = 0x0;
    *(uint8_t*)0x7fff0020001b = 0x0;
    *(uint8_t*)0x7fff0020001a = 0x0;
    *(uint8_t*)0x7fff00200019 = 0x0;
    *(uint8_t*)0x7fff00200018 = 0x0;
    *(uint8_t*)0x7fff00200017 = 0x0;
    *(uint8_t*)0x7fff00200016 = 0x0;
    *(uint8_t*)0x7fff00200015 = 0x0;
    *(uint8_t*)0x7fff00200014 = 0x0;
    *(uint8_t*)0x7fff00200013 = 0x0;
    *(uint8_t*)0x7fff00200012 = 0x0;
    *(uint8_t*)0x7fff00200011 = 0x0;
    *(uint128_t*)0x7fff00200010 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t211;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020002f = 0x0;
    *(uint8_t*)0x7fff0020002e = 0x0;
    *(uint8_t*)0x7fff0020002d = 0x0;
    *(uint8_t*)0x7fff0020002c = 0x0;
    *(uint8_t*)0x7fff0020002b = 0x0;
    *(uint8_t*)0x7fff0020002a = 0x0;
    *(uint8_t*)0x7fff00200029 = 0x0;
    *(uint8_t*)0x7fff00200028 = 0x0;
    *(uint8_t*)0x7fff00200027 = 0x0;
    *(uint8_t*)0x7fff00200026 = 0x0;
    *(uint8_t*)0x7fff00200025 = 0x0;
    *(uint8_t*)0x7fff00200024 = 0x0;
    *(uint8_t*)0x7fff00200023 = 0x0;
    *(uint8_t*)0x7fff00200022 = 0x0;
    *(uint8_t*)0x7fff00200021 = 0x0;
    *(uint128_t*)0x7fff00200020 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020003f = 0x0;
    *(uint8_t*)0x7fff0020003e = 0x0;
    *(uint8_t*)0x7fff0020003d = 0x0;
    *(uint8_t*)0x7fff0020003c = 0x0;
    *(uint8_t*)0x7fff0020003b = 0x0;
    *(uint8_t*)0x7fff0020003a = 0x0;
    *(uint8_t*)0x7fff00200039 = 0x0;
    *(uint8_t*)0x7fff00200038 = 0x0;
    *(uint8_t*)0x7fff00200037 = 0x0;
    *(uint8_t*)0x7fff00200036 = 0x0;
    *(uint8_t*)0x7fff00200035 = 0x0;
    *(uint8_t*)0x7fff00200034 = 0x0;
    *(uint8_t*)0x7fff00200033 = 0x0;
    *(uint8_t*)0x7fff00200032 = 0x0;
    *(uint8_t*)0x7fff00200031 = 0x0;
    *(uint128_t*)0x7fff00200030 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020004f = 0x0;
    *(uint8_t*)0x7fff0020004e = 0x0;
    *(uint8_t*)0x7fff0020004d = 0x0;
    *(uint8_t*)0x7fff0020004c = 0x0;
    *(uint8_t*)0x7fff0020004b = 0x0;
    *(uint8_t*)0x7fff0020004a = 0x0;
    *(uint8_t*)0x7fff00200049 = 0x0;
    *(uint8_t*)0x7fff00200048 = 0x0;
    *(uint8_t*)0x7fff00200047 = 0x0;
    *(uint8_t*)0x7fff00200046 = 0x0;
    *(uint8_t*)0x7fff00200045 = 0x0;
    *(uint8_t*)0x7fff00200044 = 0x0;
    *(uint8_t*)0x7fff00200043 = 0x0;
    *(uint8_t*)0x7fff00200042 = 0x0;
    *(uint8_t*)0x7fff00200041 = 0x0;
    *(uint128_t*)0x7fff00200040 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020005f = 0x0;
    *(uint8_t*)0x7fff0020005e = 0x0;
    *(uint8_t*)0x7fff0020005d = 0x0;
    *(uint8_t*)0x7fff0020005c = 0x0;
    *(uint8_t*)0x7fff0020005b = 0x0;
    *(uint8_t*)0x7fff0020005a = 0x0;
    *(uint8_t*)0x7fff00200059 = 0x0;
    *(uint8_t*)0x7fff00200058 = 0x0;
    *(uint8_t*)0x7fff00200057 = 0x0;
    *(uint8_t*)0x7fff00200056 = 0x0;
    *(uint8_t*)0x7fff00200055 = 0x0;
    *(uint8_t*)0x7fff00200054 = 0x0;
    *(uint8_t*)0x7fff00200053 = 0x0;
    *(uint8_t*)0x7fff00200052 = 0x0;
    *(uint8_t*)0x7fff00200051 = 0x0;
    *(uint128_t*)0x7fff00200050 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020006f = 0x0;
    *(uint8_t*)0x7fff0020006e = 0x0;
    *(uint8_t*)0x7fff0020006d = 0x0;
    *(uint8_t*)0x7fff0020006c = 0x0;
    *(uint8_t*)0x7fff0020006b = 0x0;
    *(uint8_t*)0x7fff0020006a = 0x0;
    *(uint8_t*)0x7fff00200069 = 0x0;
    *(uint8_t*)0x7fff00200068 = 0x0;
    *(uint8_t*)0x7fff00200067 = 0x0;
    *(uint8_t*)0x7fff00200066 = 0x0;
    *(uint8_t*)0x7fff00200065 = 0x0;
    *(uint8_t*)0x7fff00200064 = 0x0;
    *(uint8_t*)0x7fff00200063 = 0x0;
    *(uint8_t*)0x7fff00200062 = 0x0;
    *(uint8_t*)0x7fff00200061 = 0x0;
    *(uint128_t*)0x7fff00200060 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020007f = 0x0;
    *(uint8_t*)0x7fff0020007e = 0x0;
    *(uint8_t*)0x7fff0020007d = 0x0;
    *(uint8_t*)0x7fff0020007c = 0x0;
    *(uint8_t*)0x7fff0020007b = 0x0;
    *(uint8_t*)0x7fff0020007a = 0x0;
    *(uint8_t*)0x7fff00200079 = 0x0;
    *(uint8_t*)0x7fff00200078 = 0x0;
    *(uint8_t*)0x7fff00200077 = 0x0;
    *(uint8_t*)0x7fff00200076 = 0x0;
    *(uint8_t*)0x7fff00200075 = 0x0;
    *(uint8_t*)0x7fff00200074 = 0x0;
    *(uint8_t*)0x7fff00200073 = 0x0;
    *(uint8_t*)0x7fff00200072 = 0x0;
    *(uint8_t*)0x7fff00200071 = 0x0;
    *(uint128_t*)0x7fff00200070 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020008f = 0x0;
    *(uint8_t*)0x7fff0020008e = 0x0;
    *(uint8_t*)0x7fff0020008d = 0x0;
    *(uint8_t*)0x7fff0020008c = 0x0;
    *(uint8_t*)0x7fff0020008b = 0x0;
    *(uint8_t*)0x7fff0020008a = 0x0;
    *(uint8_t*)0x7fff00200089 = 0x0;
    *(uint8_t*)0x7fff00200088 = 0x0;
    *(uint8_t*)0x7fff00200087 = 0x0;
    *(uint8_t*)0x7fff00200086 = 0x0;
    *(uint8_t*)0x7fff00200085 = 0x0;
    *(uint8_t*)0x7fff00200084 = 0x0;
    *(uint8_t*)0x7fff00200083 = 0x0;
    *(uint8_t*)0x7fff00200082 = 0x0;
    *(uint8_t*)0x7fff00200081 = 0x0;
    *(uint128_t*)0x7fff00200080 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020009f = 0x0;
    *(uint8_t*)0x7fff0020009e = 0x0;
    *(uint8_t*)0x7fff0020009d = 0x0;
    *(uint8_t*)0x7fff0020009c = 0x0;
    *(uint8_t*)0x7fff0020009b = 0x0;
    *(uint8_t*)0x7fff0020009a = 0x0;
    *(uint8_t*)0x7fff00200099 = 0x0;
    *(uint8_t*)0x7fff00200098 = 0x0;
    *(uint8_t*)0x7fff00200097 = 0x0;
    *(uint8_t*)0x7fff00200096 = 0x0;
    *(uint8_t*)0x7fff00200095 = 0x0;
    *(uint8_t*)0x7fff00200094 = 0x0;
    *(uint8_t*)0x7fff00200093 = 0x0;
    *(uint8_t*)0x7fff00200092 = 0x0;
    *(uint8_t*)0x7fff00200091 = 0x0;
    *(uint128_t*)0x7fff00200090 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t212;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002000af = 0x0;
    *(uint8_t*)0x7fff002000ae = 0x0;
    *(uint8_t*)0x7fff002000ad = 0x0;
    *(uint8_t*)0x7fff002000ac = 0x0;
    *(uint8_t*)0x7fff002000ab = 0x0;
    *(uint8_t*)0x7fff002000aa = 0x0;
    *(uint8_t*)0x7fff002000a9 = 0x0;
    *(uint8_t*)0x7fff002000a8 = 0x0;
    *(uint8_t*)0x7fff002000a7 = 0x0;
    *(uint8_t*)0x7fff002000a6 = 0x0;
    *(uint8_t*)0x7fff002000a5 = 0x0;
    *(uint8_t*)0x7fff002000a4 = 0x0;
    *(uint8_t*)0x7fff002000a3 = 0x0;
    *(uint8_t*)0x7fff002000a2 = 0x0;
    *(uint8_t*)0x7fff002000a1 = 0x0;
    *(uint128_t*)0x7fff002000a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002000bf = 0x0;
    *(uint8_t*)0x7fff002000be = 0x0;
    *(uint8_t*)0x7fff002000bd = 0x0;
    *(uint8_t*)0x7fff002000bc = 0x0;
    *(uint8_t*)0x7fff002000bb = 0x0;
    *(uint8_t*)0x7fff002000ba = 0x0;
    *(uint8_t*)0x7fff002000b9 = 0x0;
    *(uint8_t*)0x7fff002000b8 = 0x0;
    *(uint8_t*)0x7fff002000b7 = 0x0;
    *(uint8_t*)0x7fff002000b6 = 0x0;
    *(uint8_t*)0x7fff002000b5 = 0x0;
    *(uint8_t*)0x7fff002000b4 = 0x0;
    *(uint8_t*)0x7fff002000b3 = 0x0;
    *(uint8_t*)0x7fff002000b2 = 0x0;
    *(uint8_t*)0x7fff002000b1 = 0x0;
    *(uint128_t*)0x7fff002000b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002000cf = 0x0;
    *(uint8_t*)0x7fff002000ce = 0x0;
    *(uint8_t*)0x7fff002000cd = 0x0;
    *(uint8_t*)0x7fff002000cc = 0x0;
    *(uint8_t*)0x7fff002000cb = 0x0;
    *(uint8_t*)0x7fff002000ca = 0x0;
    *(uint8_t*)0x7fff002000c9 = 0x0;
    *(uint8_t*)0x7fff002000c8 = 0x0;
    *(uint8_t*)0x7fff002000c7 = 0x0;
    *(uint8_t*)0x7fff002000c6 = 0x0;
    *(uint8_t*)0x7fff002000c5 = 0x0;
    *(uint8_t*)0x7fff002000c4 = 0x0;
    *(uint8_t*)0x7fff002000c3 = 0x0;
    *(uint8_t*)0x7fff002000c2 = 0x0;
    *(uint8_t*)0x7fff002000c1 = 0x0;
    *(uint128_t*)0x7fff002000c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002000df = 0x0;
    *(uint8_t*)0x7fff002000de = 0x0;
    *(uint8_t*)0x7fff002000dd = 0x0;
    *(uint8_t*)0x7fff002000dc = 0x0;
    *(uint8_t*)0x7fff002000db = 0x0;
    *(uint8_t*)0x7fff002000da = 0x0;
    *(uint8_t*)0x7fff002000d9 = 0x0;
    *(uint8_t*)0x7fff002000d8 = 0x0;
    *(uint8_t*)0x7fff002000d7 = 0x0;
    *(uint8_t*)0x7fff002000d6 = 0x0;
    *(uint8_t*)0x7fff002000d5 = 0x0;
    *(uint8_t*)0x7fff002000d4 = 0x0;
    *(uint8_t*)0x7fff002000d3 = 0x0;
    *(uint8_t*)0x7fff002000d2 = 0x0;
    *(uint8_t*)0x7fff002000d1 = 0x0;
    *(uint128_t*)0x7fff002000d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002000ef = 0x0;
    *(uint8_t*)0x7fff002000ee = 0x0;
    *(uint8_t*)0x7fff002000ed = 0x0;
    *(uint8_t*)0x7fff002000ec = 0x0;
    *(uint8_t*)0x7fff002000eb = 0x0;
    *(uint8_t*)0x7fff002000ea = 0x0;
    *(uint8_t*)0x7fff002000e9 = 0x0;
    *(uint8_t*)0x7fff002000e8 = 0x0;
    *(uint8_t*)0x7fff002000e7 = 0x0;
    *(uint8_t*)0x7fff002000e6 = 0x0;
    *(uint8_t*)0x7fff002000e5 = 0x0;
    *(uint8_t*)0x7fff002000e4 = 0x0;
    *(uint8_t*)0x7fff002000e3 = 0x0;
    *(uint8_t*)0x7fff002000e2 = 0x0;
    *(uint8_t*)0x7fff002000e1 = 0x0;
    *(uint128_t*)0x7fff002000e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002000ff = 0x0;
    *(uint8_t*)0x7fff002000fe = 0x0;
    *(uint8_t*)0x7fff002000fd = 0x0;
    *(uint8_t*)0x7fff002000fc = 0x0;
    *(uint8_t*)0x7fff002000fb = 0x0;
    *(uint8_t*)0x7fff002000fa = 0x0;
    *(uint8_t*)0x7fff002000f9 = 0x0;
    *(uint8_t*)0x7fff002000f8 = 0x0;
    *(uint8_t*)0x7fff002000f7 = 0x0;
    *(uint8_t*)0x7fff002000f6 = 0x0;
    *(uint8_t*)0x7fff002000f5 = 0x0;
    *(uint8_t*)0x7fff002000f4 = 0x0;
    *(uint8_t*)0x7fff002000f3 = 0x0;
    *(uint8_t*)0x7fff002000f2 = 0x0;
    *(uint8_t*)0x7fff002000f1 = 0x0;
    *(uint128_t*)0x7fff002000f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020010f = 0x0;
    *(uint8_t*)0x7fff0020010e = 0x0;
    *(uint8_t*)0x7fff0020010d = 0x0;
    *(uint8_t*)0x7fff0020010c = 0x0;
    *(uint8_t*)0x7fff0020010b = 0x0;
    *(uint8_t*)0x7fff0020010a = 0x0;
    *(uint8_t*)0x7fff00200109 = 0x0;
    *(uint8_t*)0x7fff00200108 = 0x0;
    *(uint8_t*)0x7fff00200107 = 0x0;
    *(uint8_t*)0x7fff00200106 = 0x0;
    *(uint8_t*)0x7fff00200105 = 0x0;
    *(uint8_t*)0x7fff00200104 = 0x0;
    *(uint8_t*)0x7fff00200103 = 0x0;
    *(uint8_t*)0x7fff00200102 = 0x0;
    *(uint8_t*)0x7fff00200101 = 0x0;
    *(uint128_t*)0x7fff00200100 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020011f = 0x0;
    *(uint8_t*)0x7fff0020011e = 0x0;
    *(uint8_t*)0x7fff0020011d = 0x0;
    *(uint8_t*)0x7fff0020011c = 0x0;
    *(uint8_t*)0x7fff0020011b = 0x0;
    *(uint8_t*)0x7fff0020011a = 0x0;
    *(uint8_t*)0x7fff00200119 = 0x0;
    *(uint8_t*)0x7fff00200118 = 0x0;
    *(uint8_t*)0x7fff00200117 = 0x0;
    *(uint8_t*)0x7fff00200116 = 0x0;
    *(uint8_t*)0x7fff00200115 = 0x0;
    *(uint8_t*)0x7fff00200114 = 0x0;
    *(uint8_t*)0x7fff00200113 = 0x0;
    *(uint8_t*)0x7fff00200112 = 0x0;
    *(uint8_t*)0x7fff00200111 = 0x0;
    *(uint128_t*)0x7fff00200110 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t213;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020012f = 0x0;
    *(uint8_t*)0x7fff0020012e = 0x0;
    *(uint8_t*)0x7fff0020012d = 0x0;
    *(uint8_t*)0x7fff0020012c = 0x0;
    *(uint8_t*)0x7fff0020012b = 0x0;
    *(uint8_t*)0x7fff0020012a = 0x0;
    *(uint8_t*)0x7fff00200129 = 0x0;
    *(uint8_t*)0x7fff00200128 = 0x0;
    *(uint8_t*)0x7fff00200127 = 0x0;
    *(uint8_t*)0x7fff00200126 = 0x0;
    *(uint8_t*)0x7fff00200125 = 0x0;
    *(uint8_t*)0x7fff00200124 = 0x0;
    *(uint8_t*)0x7fff00200123 = 0x0;
    *(uint8_t*)0x7fff00200122 = 0x0;
    *(uint8_t*)0x7fff00200121 = 0x0;
    *(uint128_t*)0x7fff00200120 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020013f = 0x0;
    *(uint8_t*)0x7fff0020013e = 0x0;
    *(uint8_t*)0x7fff0020013d = 0x0;
    *(uint8_t*)0x7fff0020013c = 0x0;
    *(uint8_t*)0x7fff0020013b = 0x0;
    *(uint8_t*)0x7fff0020013a = 0x0;
    *(uint8_t*)0x7fff00200139 = 0x0;
    *(uint8_t*)0x7fff00200138 = 0x0;
    *(uint8_t*)0x7fff00200137 = 0x0;
    *(uint8_t*)0x7fff00200136 = 0x0;
    *(uint8_t*)0x7fff00200135 = 0x0;
    *(uint8_t*)0x7fff00200134 = 0x0;
    *(uint8_t*)0x7fff00200133 = 0x0;
    *(uint8_t*)0x7fff00200132 = 0x0;
    *(uint8_t*)0x7fff00200131 = 0x0;
    *(uint128_t*)0x7fff00200130 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020014f = 0x0;
    *(uint8_t*)0x7fff0020014e = 0x0;
    *(uint8_t*)0x7fff0020014d = 0x0;
    *(uint8_t*)0x7fff0020014c = 0x0;
    *(uint8_t*)0x7fff0020014b = 0x0;
    *(uint8_t*)0x7fff0020014a = 0x0;
    *(uint8_t*)0x7fff00200149 = 0x0;
    *(uint8_t*)0x7fff00200148 = 0x0;
    *(uint8_t*)0x7fff00200147 = 0x0;
    *(uint8_t*)0x7fff00200146 = 0x0;
    *(uint8_t*)0x7fff00200145 = 0x0;
    *(uint8_t*)0x7fff00200144 = 0x0;
    *(uint8_t*)0x7fff00200143 = 0x0;
    *(uint8_t*)0x7fff00200142 = 0x0;
    *(uint8_t*)0x7fff00200141 = 0x0;
    *(uint128_t*)0x7fff00200140 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020015f = 0x0;
    *(uint8_t*)0x7fff0020015e = 0x0;
    *(uint8_t*)0x7fff0020015d = 0x0;
    *(uint8_t*)0x7fff0020015c = 0x0;
    *(uint8_t*)0x7fff0020015b = 0x0;
    *(uint8_t*)0x7fff0020015a = 0x0;
    *(uint8_t*)0x7fff00200159 = 0x0;
    *(uint8_t*)0x7fff00200158 = 0x0;
    *(uint8_t*)0x7fff00200157 = 0x0;
    *(uint8_t*)0x7fff00200156 = 0x0;
    *(uint8_t*)0x7fff00200155 = 0x0;
    *(uint8_t*)0x7fff00200154 = 0x0;
    *(uint8_t*)0x7fff00200153 = 0x0;
    *(uint8_t*)0x7fff00200152 = 0x0;
    *(uint8_t*)0x7fff00200151 = 0x0;
    *(uint128_t*)0x7fff00200150 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020016f = 0x0;
    *(uint8_t*)0x7fff0020016e = 0x0;
    *(uint8_t*)0x7fff0020016d = 0x0;
    *(uint8_t*)0x7fff0020016c = 0x0;
    *(uint8_t*)0x7fff0020016b = 0x0;
    *(uint8_t*)0x7fff0020016a = 0x0;
    *(uint8_t*)0x7fff00200169 = 0x0;
    *(uint8_t*)0x7fff00200168 = 0x0;
    *(uint8_t*)0x7fff00200167 = 0x0;
    *(uint8_t*)0x7fff00200166 = 0x0;
    *(uint8_t*)0x7fff00200165 = 0x0;
    *(uint8_t*)0x7fff00200164 = 0x0;
    *(uint8_t*)0x7fff00200163 = 0x0;
    *(uint8_t*)0x7fff00200162 = 0x0;
    *(uint8_t*)0x7fff00200161 = 0x0;
    *(uint128_t*)0x7fff00200160 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020017f = 0x0;
    *(uint8_t*)0x7fff0020017e = 0x0;
    *(uint8_t*)0x7fff0020017d = 0x0;
    *(uint8_t*)0x7fff0020017c = 0x0;
    *(uint8_t*)0x7fff0020017b = 0x0;
    *(uint8_t*)0x7fff0020017a = 0x0;
    *(uint8_t*)0x7fff00200179 = 0x0;
    *(uint8_t*)0x7fff00200178 = 0x0;
    *(uint8_t*)0x7fff00200177 = 0x0;
    *(uint8_t*)0x7fff00200176 = 0x0;
    *(uint8_t*)0x7fff00200175 = 0x0;
    *(uint8_t*)0x7fff00200174 = 0x0;
    *(uint8_t*)0x7fff00200173 = 0x0;
    *(uint8_t*)0x7fff00200172 = 0x0;
    *(uint8_t*)0x7fff00200171 = 0x0;
    *(uint128_t*)0x7fff00200170 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020018f = 0x0;
    *(uint8_t*)0x7fff0020018e = 0x0;
    *(uint8_t*)0x7fff0020018d = 0x0;
    *(uint8_t*)0x7fff0020018c = 0x0;
    *(uint8_t*)0x7fff0020018b = 0x0;
    *(uint8_t*)0x7fff0020018a = 0x0;
    *(uint8_t*)0x7fff00200189 = 0x0;
    *(uint8_t*)0x7fff00200188 = 0x0;
    *(uint8_t*)0x7fff00200187 = 0x0;
    *(uint8_t*)0x7fff00200186 = 0x0;
    *(uint8_t*)0x7fff00200185 = 0x0;
    *(uint8_t*)0x7fff00200184 = 0x0;
    *(uint8_t*)0x7fff00200183 = 0x0;
    *(uint8_t*)0x7fff00200182 = 0x0;
    *(uint8_t*)0x7fff00200181 = 0x0;
    *(uint128_t*)0x7fff00200180 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020019f = 0x0;
    *(uint8_t*)0x7fff0020019e = 0x0;
    *(uint8_t*)0x7fff0020019d = 0x0;
    *(uint8_t*)0x7fff0020019c = 0x0;
    *(uint8_t*)0x7fff0020019b = 0x0;
    *(uint8_t*)0x7fff0020019a = 0x0;
    *(uint8_t*)0x7fff00200199 = 0x0;
    *(uint8_t*)0x7fff00200198 = 0x0;
    *(uint8_t*)0x7fff00200197 = 0x0;
    *(uint8_t*)0x7fff00200196 = 0x0;
    *(uint8_t*)0x7fff00200195 = 0x0;
    *(uint8_t*)0x7fff00200194 = 0x0;
    *(uint8_t*)0x7fff00200193 = 0x0;
    *(uint8_t*)0x7fff00200192 = 0x0;
    *(uint8_t*)0x7fff00200191 = 0x0;
    *(uint128_t*)0x7fff00200190 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t214;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002001af = 0x0;
    *(uint8_t*)0x7fff002001ae = 0x0;
    *(uint8_t*)0x7fff002001ad = 0x0;
    *(uint8_t*)0x7fff002001ac = 0x0;
    *(uint8_t*)0x7fff002001ab = 0x0;
    *(uint8_t*)0x7fff002001aa = 0x0;
    *(uint8_t*)0x7fff002001a9 = 0x0;
    *(uint8_t*)0x7fff002001a8 = 0x0;
    *(uint8_t*)0x7fff002001a7 = 0x0;
    *(uint8_t*)0x7fff002001a6 = 0x0;
    *(uint8_t*)0x7fff002001a5 = 0x0;
    *(uint8_t*)0x7fff002001a4 = 0x0;
    *(uint8_t*)0x7fff002001a3 = 0x0;
    *(uint8_t*)0x7fff002001a2 = 0x0;
    *(uint8_t*)0x7fff002001a1 = 0x0;
    *(uint128_t*)0x7fff002001a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002001bf = 0x0;
    *(uint8_t*)0x7fff002001be = 0x0;
    *(uint8_t*)0x7fff002001bd = 0x0;
    *(uint8_t*)0x7fff002001bc = 0x0;
    *(uint8_t*)0x7fff002001bb = 0x0;
    *(uint8_t*)0x7fff002001ba = 0x0;
    *(uint8_t*)0x7fff002001b9 = 0x0;
    *(uint8_t*)0x7fff002001b8 = 0x0;
    *(uint8_t*)0x7fff002001b7 = 0x0;
    *(uint8_t*)0x7fff002001b6 = 0x0;
    *(uint8_t*)0x7fff002001b5 = 0x0;
    *(uint8_t*)0x7fff002001b4 = 0x0;
    *(uint8_t*)0x7fff002001b3 = 0x0;
    *(uint8_t*)0x7fff002001b2 = 0x0;
    *(uint8_t*)0x7fff002001b1 = 0x0;
    *(uint128_t*)0x7fff002001b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002001cf = 0x0;
    *(uint8_t*)0x7fff002001ce = 0x0;
    *(uint8_t*)0x7fff002001cd = 0x0;
    *(uint8_t*)0x7fff002001cc = 0x0;
    *(uint8_t*)0x7fff002001cb = 0x0;
    *(uint8_t*)0x7fff002001ca = 0x0;
    *(uint8_t*)0x7fff002001c9 = 0x0;
    *(uint8_t*)0x7fff002001c8 = 0x0;
    *(uint8_t*)0x7fff002001c7 = 0x0;
    *(uint8_t*)0x7fff002001c6 = 0x0;
    *(uint8_t*)0x7fff002001c5 = 0x0;
    *(uint8_t*)0x7fff002001c4 = 0x0;
    *(uint8_t*)0x7fff002001c3 = 0x0;
    *(uint8_t*)0x7fff002001c2 = 0x0;
    *(uint8_t*)0x7fff002001c1 = 0x0;
    *(uint128_t*)0x7fff002001c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002001df = 0x0;
    *(uint8_t*)0x7fff002001de = 0x0;
    *(uint8_t*)0x7fff002001dd = 0x0;
    *(uint8_t*)0x7fff002001dc = 0x0;
    *(uint8_t*)0x7fff002001db = 0x0;
    *(uint8_t*)0x7fff002001da = 0x0;
    *(uint8_t*)0x7fff002001d9 = 0x0;
    *(uint8_t*)0x7fff002001d8 = 0x0;
    *(uint8_t*)0x7fff002001d7 = 0x0;
    *(uint8_t*)0x7fff002001d6 = 0x0;
    *(uint8_t*)0x7fff002001d5 = 0x0;
    *(uint8_t*)0x7fff002001d4 = 0x0;
    *(uint8_t*)0x7fff002001d3 = 0x0;
    *(uint8_t*)0x7fff002001d2 = 0x0;
    *(uint8_t*)0x7fff002001d1 = 0x0;
    *(uint128_t*)0x7fff002001d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002001ef = 0x0;
    *(uint8_t*)0x7fff002001ee = 0x0;
    *(uint8_t*)0x7fff002001ed = 0x0;
    *(uint8_t*)0x7fff002001ec = 0x0;
    *(uint8_t*)0x7fff002001eb = 0x0;
    *(uint8_t*)0x7fff002001ea = 0x0;
    *(uint8_t*)0x7fff002001e9 = 0x0;
    *(uint8_t*)0x7fff002001e8 = 0x0;
    *(uint8_t*)0x7fff002001e7 = 0x0;
    *(uint8_t*)0x7fff002001e6 = 0x0;
    *(uint8_t*)0x7fff002001e5 = 0x0;
    *(uint8_t*)0x7fff002001e4 = 0x0;
    *(uint8_t*)0x7fff002001e3 = 0x0;
    *(uint8_t*)0x7fff002001e2 = 0x0;
    *(uint8_t*)0x7fff002001e1 = 0x0;
    *(uint128_t*)0x7fff002001e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002001ff = 0x0;
    *(uint8_t*)0x7fff002001fe = 0x0;
    *(uint8_t*)0x7fff002001fd = 0x0;
    *(uint8_t*)0x7fff002001fc = 0x0;
    *(uint8_t*)0x7fff002001fb = 0x0;
    *(uint8_t*)0x7fff002001fa = 0x0;
    *(uint8_t*)0x7fff002001f9 = 0x0;
    *(uint8_t*)0x7fff002001f8 = 0x0;
    *(uint8_t*)0x7fff002001f7 = 0x0;
    *(uint8_t*)0x7fff002001f6 = 0x0;
    *(uint8_t*)0x7fff002001f5 = 0x0;
    *(uint8_t*)0x7fff002001f4 = 0x0;
    *(uint8_t*)0x7fff002001f3 = 0x0;
    *(uint8_t*)0x7fff002001f2 = 0x0;
    *(uint8_t*)0x7fff002001f1 = 0x0;
    *(uint128_t*)0x7fff002001f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020020f = 0x0;
    *(uint8_t*)0x7fff0020020e = 0x0;
    *(uint8_t*)0x7fff0020020d = 0x0;
    *(uint8_t*)0x7fff0020020c = 0x0;
    *(uint8_t*)0x7fff0020020b = 0x0;
    *(uint8_t*)0x7fff0020020a = 0x0;
    *(uint8_t*)0x7fff00200209 = 0x0;
    *(uint8_t*)0x7fff00200208 = 0x0;
    *(uint8_t*)0x7fff00200207 = 0x0;
    *(uint8_t*)0x7fff00200206 = 0x0;
    *(uint8_t*)0x7fff00200205 = 0x0;
    *(uint8_t*)0x7fff00200204 = 0x0;
    *(uint8_t*)0x7fff00200203 = 0x0;
    *(uint8_t*)0x7fff00200202 = 0x0;
    *(uint8_t*)0x7fff00200201 = 0x0;
    *(uint128_t*)0x7fff00200200 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020021f = 0x0;
    *(uint8_t*)0x7fff0020021e = 0x0;
    *(uint8_t*)0x7fff0020021d = 0x0;
    *(uint8_t*)0x7fff0020021c = 0x0;
    *(uint8_t*)0x7fff0020021b = 0x0;
    *(uint8_t*)0x7fff0020021a = 0x0;
    *(uint8_t*)0x7fff00200219 = 0x0;
    *(uint8_t*)0x7fff00200218 = 0x0;
    *(uint8_t*)0x7fff00200217 = 0x0;
    *(uint8_t*)0x7fff00200216 = 0x0;
    *(uint8_t*)0x7fff00200215 = 0x0;
    *(uint8_t*)0x7fff00200214 = 0x0;
    *(uint8_t*)0x7fff00200213 = 0x0;
    *(uint8_t*)0x7fff00200212 = 0x0;
    *(uint8_t*)0x7fff00200211 = 0x0;
    *(uint128_t*)0x7fff00200210 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t215;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020022f = 0x0;
    *(uint8_t*)0x7fff0020022e = 0x0;
    *(uint8_t*)0x7fff0020022d = 0x0;
    *(uint8_t*)0x7fff0020022c = 0x0;
    *(uint8_t*)0x7fff0020022b = 0x0;
    *(uint8_t*)0x7fff0020022a = 0x0;
    *(uint8_t*)0x7fff00200229 = 0x0;
    *(uint8_t*)0x7fff00200228 = 0x0;
    *(uint8_t*)0x7fff00200227 = 0x0;
    *(uint8_t*)0x7fff00200226 = 0x0;
    *(uint8_t*)0x7fff00200225 = 0x0;
    *(uint8_t*)0x7fff00200224 = 0x0;
    *(uint8_t*)0x7fff00200223 = 0x0;
    *(uint8_t*)0x7fff00200222 = 0x0;
    *(uint8_t*)0x7fff00200221 = 0x0;
    *(uint128_t*)0x7fff00200220 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020023f = 0x0;
    *(uint8_t*)0x7fff0020023e = 0x0;
    *(uint8_t*)0x7fff0020023d = 0x0;
    *(uint8_t*)0x7fff0020023c = 0x0;
    *(uint8_t*)0x7fff0020023b = 0x0;
    *(uint8_t*)0x7fff0020023a = 0x0;
    *(uint8_t*)0x7fff00200239 = 0x0;
    *(uint8_t*)0x7fff00200238 = 0x0;
    *(uint8_t*)0x7fff00200237 = 0x0;
    *(uint8_t*)0x7fff00200236 = 0x0;
    *(uint8_t*)0x7fff00200235 = 0x0;
    *(uint8_t*)0x7fff00200234 = 0x0;
    *(uint8_t*)0x7fff00200233 = 0x0;
    *(uint8_t*)0x7fff00200232 = 0x0;
    *(uint8_t*)0x7fff00200231 = 0x0;
    *(uint128_t*)0x7fff00200230 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020024f = 0x0;
    *(uint8_t*)0x7fff0020024e = 0x0;
    *(uint8_t*)0x7fff0020024d = 0x0;
    *(uint8_t*)0x7fff0020024c = 0x0;
    *(uint8_t*)0x7fff0020024b = 0x0;
    *(uint8_t*)0x7fff0020024a = 0x0;
    *(uint8_t*)0x7fff00200249 = 0x0;
    *(uint8_t*)0x7fff00200248 = 0x0;
    *(uint8_t*)0x7fff00200247 = 0x0;
    *(uint8_t*)0x7fff00200246 = 0x0;
    *(uint8_t*)0x7fff00200245 = 0x0;
    *(uint8_t*)0x7fff00200244 = 0x0;
    *(uint8_t*)0x7fff00200243 = 0x0;
    *(uint8_t*)0x7fff00200242 = 0x0;
    *(uint8_t*)0x7fff00200241 = 0x0;
    *(uint128_t*)0x7fff00200240 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020025f = 0x0;
    *(uint8_t*)0x7fff0020025e = 0x0;
    *(uint8_t*)0x7fff0020025d = 0x0;
    *(uint8_t*)0x7fff0020025c = 0x0;
    *(uint8_t*)0x7fff0020025b = 0x0;
    *(uint8_t*)0x7fff0020025a = 0x0;
    *(uint8_t*)0x7fff00200259 = 0x0;
    *(uint8_t*)0x7fff00200258 = 0x0;
    *(uint8_t*)0x7fff00200257 = 0x0;
    *(uint8_t*)0x7fff00200256 = 0x0;
    *(uint8_t*)0x7fff00200255 = 0x0;
    *(uint8_t*)0x7fff00200254 = 0x0;
    *(uint8_t*)0x7fff00200253 = 0x0;
    *(uint8_t*)0x7fff00200252 = 0x0;
    *(uint8_t*)0x7fff00200251 = 0x0;
    *(uint128_t*)0x7fff00200250 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020026f = 0x0;
    *(uint8_t*)0x7fff0020026e = 0x0;
    *(uint8_t*)0x7fff0020026d = 0x0;
    *(uint8_t*)0x7fff0020026c = 0x0;
    *(uint8_t*)0x7fff0020026b = 0x0;
    *(uint8_t*)0x7fff0020026a = 0x0;
    *(uint8_t*)0x7fff00200269 = 0x0;
    *(uint8_t*)0x7fff00200268 = 0x0;
    *(uint8_t*)0x7fff00200267 = 0x0;
    *(uint8_t*)0x7fff00200266 = 0x0;
    *(uint8_t*)0x7fff00200265 = 0x0;
    *(uint8_t*)0x7fff00200264 = 0x0;
    *(uint8_t*)0x7fff00200263 = 0x0;
    *(uint8_t*)0x7fff00200262 = 0x0;
    *(uint8_t*)0x7fff00200261 = 0x0;
    *(uint128_t*)0x7fff00200260 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020027f = 0x0;
    *(uint8_t*)0x7fff0020027e = 0x0;
    *(uint8_t*)0x7fff0020027d = 0x0;
    *(uint8_t*)0x7fff0020027c = 0x0;
    *(uint8_t*)0x7fff0020027b = 0x0;
    *(uint8_t*)0x7fff0020027a = 0x0;
    *(uint8_t*)0x7fff00200279 = 0x0;
    *(uint8_t*)0x7fff00200278 = 0x0;
    *(uint8_t*)0x7fff00200277 = 0x0;
    *(uint8_t*)0x7fff00200276 = 0x0;
    *(uint8_t*)0x7fff00200275 = 0x0;
    *(uint8_t*)0x7fff00200274 = 0x0;
    *(uint8_t*)0x7fff00200273 = 0x0;
    *(uint8_t*)0x7fff00200272 = 0x0;
    *(uint8_t*)0x7fff00200271 = 0x0;
    *(uint128_t*)0x7fff00200270 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020028f = 0x0;
    *(uint8_t*)0x7fff0020028e = 0x0;
    *(uint8_t*)0x7fff0020028d = 0x0;
    *(uint8_t*)0x7fff0020028c = 0x0;
    *(uint8_t*)0x7fff0020028b = 0x0;
    *(uint8_t*)0x7fff0020028a = 0x0;
    *(uint8_t*)0x7fff00200289 = 0x0;
    *(uint8_t*)0x7fff00200288 = 0x0;
    *(uint8_t*)0x7fff00200287 = 0x0;
    *(uint8_t*)0x7fff00200286 = 0x0;
    *(uint8_t*)0x7fff00200285 = 0x0;
    *(uint8_t*)0x7fff00200284 = 0x0;
    *(uint8_t*)0x7fff00200283 = 0x0;
    *(uint8_t*)0x7fff00200282 = 0x0;
    *(uint8_t*)0x7fff00200281 = 0x0;
    *(uint128_t*)0x7fff00200280 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020029f = 0x0;
    *(uint8_t*)0x7fff0020029e = 0x0;
    *(uint8_t*)0x7fff0020029d = 0x0;
    *(uint8_t*)0x7fff0020029c = 0x0;
    *(uint8_t*)0x7fff0020029b = 0x0;
    *(uint8_t*)0x7fff0020029a = 0x0;
    *(uint8_t*)0x7fff00200299 = 0x0;
    *(uint8_t*)0x7fff00200298 = 0x0;
    *(uint8_t*)0x7fff00200297 = 0x0;
    *(uint8_t*)0x7fff00200296 = 0x0;
    *(uint8_t*)0x7fff00200295 = 0x0;
    *(uint8_t*)0x7fff00200294 = 0x0;
    *(uint8_t*)0x7fff00200293 = 0x0;
    *(uint8_t*)0x7fff00200292 = 0x0;
    *(uint8_t*)0x7fff00200291 = 0x0;
    *(uint128_t*)0x7fff00200290 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t216;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002002af = 0x0;
    *(uint8_t*)0x7fff002002ae = 0x0;
    *(uint8_t*)0x7fff002002ad = 0x0;
    *(uint8_t*)0x7fff002002ac = 0x0;
    *(uint8_t*)0x7fff002002ab = 0x0;
    *(uint8_t*)0x7fff002002aa = 0x0;
    *(uint8_t*)0x7fff002002a9 = 0x0;
    *(uint8_t*)0x7fff002002a8 = 0x0;
    *(uint8_t*)0x7fff002002a7 = 0x0;
    *(uint8_t*)0x7fff002002a6 = 0x0;
    *(uint8_t*)0x7fff002002a5 = 0x0;
    *(uint8_t*)0x7fff002002a4 = 0x0;
    *(uint8_t*)0x7fff002002a3 = 0x0;
    *(uint8_t*)0x7fff002002a2 = 0x0;
    *(uint8_t*)0x7fff002002a1 = 0x0;
    *(uint128_t*)0x7fff002002a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002002bf = 0x0;
    *(uint8_t*)0x7fff002002be = 0x0;
    *(uint8_t*)0x7fff002002bd = 0x0;
    *(uint8_t*)0x7fff002002bc = 0x0;
    *(uint8_t*)0x7fff002002bb = 0x0;
    *(uint8_t*)0x7fff002002ba = 0x0;
    *(uint8_t*)0x7fff002002b9 = 0x0;
    *(uint8_t*)0x7fff002002b8 = 0x0;
    *(uint8_t*)0x7fff002002b7 = 0x0;
    *(uint8_t*)0x7fff002002b6 = 0x0;
    *(uint8_t*)0x7fff002002b5 = 0x0;
    *(uint8_t*)0x7fff002002b4 = 0x0;
    *(uint8_t*)0x7fff002002b3 = 0x0;
    *(uint8_t*)0x7fff002002b2 = 0x0;
    *(uint8_t*)0x7fff002002b1 = 0x0;
    *(uint128_t*)0x7fff002002b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002002cf = 0x0;
    *(uint8_t*)0x7fff002002ce = 0x0;
    *(uint8_t*)0x7fff002002cd = 0x0;
    *(uint8_t*)0x7fff002002cc = 0x0;
    *(uint8_t*)0x7fff002002cb = 0x0;
    *(uint8_t*)0x7fff002002ca = 0x0;
    *(uint8_t*)0x7fff002002c9 = 0x0;
    *(uint8_t*)0x7fff002002c8 = 0x0;
    *(uint8_t*)0x7fff002002c7 = 0x0;
    *(uint8_t*)0x7fff002002c6 = 0x0;
    *(uint8_t*)0x7fff002002c5 = 0x0;
    *(uint8_t*)0x7fff002002c4 = 0x0;
    *(uint8_t*)0x7fff002002c3 = 0x0;
    *(uint8_t*)0x7fff002002c2 = 0x0;
    *(uint8_t*)0x7fff002002c1 = 0x0;
    *(uint128_t*)0x7fff002002c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002002df = 0x0;
    *(uint8_t*)0x7fff002002de = 0x0;
    *(uint8_t*)0x7fff002002dd = 0x0;
    *(uint8_t*)0x7fff002002dc = 0x0;
    *(uint8_t*)0x7fff002002db = 0x0;
    *(uint8_t*)0x7fff002002da = 0x0;
    *(uint8_t*)0x7fff002002d9 = 0x0;
    *(uint8_t*)0x7fff002002d8 = 0x0;
    *(uint8_t*)0x7fff002002d7 = 0x0;
    *(uint8_t*)0x7fff002002d6 = 0x0;
    *(uint8_t*)0x7fff002002d5 = 0x0;
    *(uint8_t*)0x7fff002002d4 = 0x0;
    *(uint8_t*)0x7fff002002d3 = 0x0;
    *(uint8_t*)0x7fff002002d2 = 0x0;
    *(uint8_t*)0x7fff002002d1 = 0x0;
    *(uint128_t*)0x7fff002002d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002002ef = 0x0;
    *(uint8_t*)0x7fff002002ee = 0x0;
    *(uint8_t*)0x7fff002002ed = 0x0;
    *(uint8_t*)0x7fff002002ec = 0x0;
    *(uint8_t*)0x7fff002002eb = 0x0;
    *(uint8_t*)0x7fff002002ea = 0x0;
    *(uint8_t*)0x7fff002002e9 = 0x0;
    *(uint8_t*)0x7fff002002e8 = 0x0;
    *(uint8_t*)0x7fff002002e7 = 0x0;
    *(uint8_t*)0x7fff002002e6 = 0x0;
    *(uint8_t*)0x7fff002002e5 = 0x0;
    *(uint8_t*)0x7fff002002e4 = 0x0;
    *(uint8_t*)0x7fff002002e3 = 0x0;
    *(uint8_t*)0x7fff002002e2 = 0x0;
    *(uint8_t*)0x7fff002002e1 = 0x0;
    *(uint128_t*)0x7fff002002e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002002ff = 0x0;
    *(uint8_t*)0x7fff002002fe = 0x0;
    *(uint8_t*)0x7fff002002fd = 0x0;
    *(uint8_t*)0x7fff002002fc = 0x0;
    *(uint8_t*)0x7fff002002fb = 0x0;
    *(uint8_t*)0x7fff002002fa = 0x0;
    *(uint8_t*)0x7fff002002f9 = 0x0;
    *(uint8_t*)0x7fff002002f8 = 0x0;
    *(uint8_t*)0x7fff002002f7 = 0x0;
    *(uint8_t*)0x7fff002002f6 = 0x0;
    *(uint8_t*)0x7fff002002f5 = 0x0;
    *(uint8_t*)0x7fff002002f4 = 0x0;
    *(uint8_t*)0x7fff002002f3 = 0x0;
    *(uint8_t*)0x7fff002002f2 = 0x0;
    *(uint8_t*)0x7fff002002f1 = 0x0;
    *(uint128_t*)0x7fff002002f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020030f = 0x0;
    *(uint8_t*)0x7fff0020030e = 0x0;
    *(uint8_t*)0x7fff0020030d = 0x0;
    *(uint8_t*)0x7fff0020030c = 0x0;
    *(uint8_t*)0x7fff0020030b = 0x0;
    *(uint8_t*)0x7fff0020030a = 0x0;
    *(uint8_t*)0x7fff00200309 = 0x0;
    *(uint8_t*)0x7fff00200308 = 0x0;
    *(uint8_t*)0x7fff00200307 = 0x0;
    *(uint8_t*)0x7fff00200306 = 0x0;
    *(uint8_t*)0x7fff00200305 = 0x0;
    *(uint8_t*)0x7fff00200304 = 0x0;
    *(uint8_t*)0x7fff00200303 = 0x0;
    *(uint8_t*)0x7fff00200302 = 0x0;
    *(uint8_t*)0x7fff00200301 = 0x0;
    *(uint128_t*)0x7fff00200300 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020031f = 0x0;
    *(uint8_t*)0x7fff0020031e = 0x0;
    *(uint8_t*)0x7fff0020031d = 0x0;
    *(uint8_t*)0x7fff0020031c = 0x0;
    *(uint8_t*)0x7fff0020031b = 0x0;
    *(uint8_t*)0x7fff0020031a = 0x0;
    *(uint8_t*)0x7fff00200319 = 0x0;
    *(uint8_t*)0x7fff00200318 = 0x0;
    *(uint8_t*)0x7fff00200317 = 0x0;
    *(uint8_t*)0x7fff00200316 = 0x0;
    *(uint8_t*)0x7fff00200315 = 0x0;
    *(uint8_t*)0x7fff00200314 = 0x0;
    *(uint8_t*)0x7fff00200313 = 0x0;
    *(uint8_t*)0x7fff00200312 = 0x0;
    *(uint8_t*)0x7fff00200311 = 0x0;
    *(uint128_t*)0x7fff00200310 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t217;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020032f = 0x0;
    *(uint8_t*)0x7fff0020032e = 0x0;
    *(uint8_t*)0x7fff0020032d = 0x0;
    *(uint8_t*)0x7fff0020032c = 0x0;
    *(uint8_t*)0x7fff0020032b = 0x0;
    *(uint8_t*)0x7fff0020032a = 0x0;
    *(uint8_t*)0x7fff00200329 = 0x0;
    *(uint8_t*)0x7fff00200328 = 0x0;
    *(uint8_t*)0x7fff00200327 = 0x0;
    *(uint8_t*)0x7fff00200326 = 0x0;
    *(uint8_t*)0x7fff00200325 = 0x0;
    *(uint8_t*)0x7fff00200324 = 0x0;
    *(uint8_t*)0x7fff00200323 = 0x0;
    *(uint8_t*)0x7fff00200322 = 0x0;
    *(uint8_t*)0x7fff00200321 = 0x0;
    *(uint128_t*)0x7fff00200320 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020033f = 0x0;
    *(uint8_t*)0x7fff0020033e = 0x0;
    *(uint8_t*)0x7fff0020033d = 0x0;
    *(uint8_t*)0x7fff0020033c = 0x0;
    *(uint8_t*)0x7fff0020033b = 0x0;
    *(uint8_t*)0x7fff0020033a = 0x0;
    *(uint8_t*)0x7fff00200339 = 0x0;
    *(uint8_t*)0x7fff00200338 = 0x0;
    *(uint8_t*)0x7fff00200337 = 0x0;
    *(uint8_t*)0x7fff00200336 = 0x0;
    *(uint8_t*)0x7fff00200335 = 0x0;
    *(uint8_t*)0x7fff00200334 = 0x0;
    *(uint8_t*)0x7fff00200333 = 0x0;
    *(uint8_t*)0x7fff00200332 = 0x0;
    *(uint8_t*)0x7fff00200331 = 0x0;
    *(uint128_t*)0x7fff00200330 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020034f = 0x0;
    *(uint8_t*)0x7fff0020034e = 0x0;
    *(uint8_t*)0x7fff0020034d = 0x0;
    *(uint8_t*)0x7fff0020034c = 0x0;
    *(uint8_t*)0x7fff0020034b = 0x0;
    *(uint8_t*)0x7fff0020034a = 0x0;
    *(uint8_t*)0x7fff00200349 = 0x0;
    *(uint8_t*)0x7fff00200348 = 0x0;
    *(uint8_t*)0x7fff00200347 = 0x0;
    *(uint8_t*)0x7fff00200346 = 0x0;
    *(uint8_t*)0x7fff00200345 = 0x0;
    *(uint8_t*)0x7fff00200344 = 0x0;
    *(uint8_t*)0x7fff00200343 = 0x0;
    *(uint8_t*)0x7fff00200342 = 0x0;
    *(uint8_t*)0x7fff00200341 = 0x0;
    *(uint128_t*)0x7fff00200340 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020035f = 0x0;
    *(uint8_t*)0x7fff0020035e = 0x0;
    *(uint8_t*)0x7fff0020035d = 0x0;
    *(uint8_t*)0x7fff0020035c = 0x0;
    *(uint8_t*)0x7fff0020035b = 0x0;
    *(uint8_t*)0x7fff0020035a = 0x0;
    *(uint8_t*)0x7fff00200359 = 0x0;
    *(uint8_t*)0x7fff00200358 = 0x0;
    *(uint8_t*)0x7fff00200357 = 0x0;
    *(uint8_t*)0x7fff00200356 = 0x0;
    *(uint8_t*)0x7fff00200355 = 0x0;
    *(uint8_t*)0x7fff00200354 = 0x0;
    *(uint8_t*)0x7fff00200353 = 0x0;
    *(uint8_t*)0x7fff00200352 = 0x0;
    *(uint8_t*)0x7fff00200351 = 0x0;
    *(uint128_t*)0x7fff00200350 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020036f = 0x0;
    *(uint8_t*)0x7fff0020036e = 0x0;
    *(uint8_t*)0x7fff0020036d = 0x0;
    *(uint8_t*)0x7fff0020036c = 0x0;
    *(uint8_t*)0x7fff0020036b = 0x0;
    *(uint8_t*)0x7fff0020036a = 0x0;
    *(uint8_t*)0x7fff00200369 = 0x0;
    *(uint8_t*)0x7fff00200368 = 0x0;
    *(uint8_t*)0x7fff00200367 = 0x0;
    *(uint8_t*)0x7fff00200366 = 0x0;
    *(uint8_t*)0x7fff00200365 = 0x0;
    *(uint8_t*)0x7fff00200364 = 0x0;
    *(uint8_t*)0x7fff00200363 = 0x0;
    *(uint8_t*)0x7fff00200362 = 0x0;
    *(uint8_t*)0x7fff00200361 = 0x0;
    *(uint128_t*)0x7fff00200360 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020037f = 0x0;
    *(uint8_t*)0x7fff0020037e = 0x0;
    *(uint8_t*)0x7fff0020037d = 0x0;
    *(uint8_t*)0x7fff0020037c = 0x0;
    *(uint8_t*)0x7fff0020037b = 0x0;
    *(uint8_t*)0x7fff0020037a = 0x0;
    *(uint8_t*)0x7fff00200379 = 0x0;
    *(uint8_t*)0x7fff00200378 = 0x0;
    *(uint8_t*)0x7fff00200377 = 0x0;
    *(uint8_t*)0x7fff00200376 = 0x0;
    *(uint8_t*)0x7fff00200375 = 0x0;
    *(uint8_t*)0x7fff00200374 = 0x0;
    *(uint8_t*)0x7fff00200373 = 0x0;
    *(uint8_t*)0x7fff00200372 = 0x0;
    *(uint8_t*)0x7fff00200371 = 0x0;
    *(uint128_t*)0x7fff00200370 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020038f = 0x0;
    *(uint8_t*)0x7fff0020038e = 0x0;
    *(uint8_t*)0x7fff0020038d = 0x0;
    *(uint8_t*)0x7fff0020038c = 0x0;
    *(uint8_t*)0x7fff0020038b = 0x0;
    *(uint8_t*)0x7fff0020038a = 0x0;
    *(uint8_t*)0x7fff00200389 = 0x0;
    *(uint8_t*)0x7fff00200388 = 0x0;
    *(uint8_t*)0x7fff00200387 = 0x0;
    *(uint8_t*)0x7fff00200386 = 0x0;
    *(uint8_t*)0x7fff00200385 = 0x0;
    *(uint8_t*)0x7fff00200384 = 0x0;
    *(uint8_t*)0x7fff00200383 = 0x0;
    *(uint8_t*)0x7fff00200382 = 0x0;
    *(uint8_t*)0x7fff00200381 = 0x0;
    *(uint128_t*)0x7fff00200380 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020039f = 0x0;
    *(uint8_t*)0x7fff0020039e = 0x0;
    *(uint8_t*)0x7fff0020039d = 0x0;
    *(uint8_t*)0x7fff0020039c = 0x0;
    *(uint8_t*)0x7fff0020039b = 0x0;
    *(uint8_t*)0x7fff0020039a = 0x0;
    *(uint8_t*)0x7fff00200399 = 0x0;
    *(uint8_t*)0x7fff00200398 = 0x0;
    *(uint8_t*)0x7fff00200397 = 0x0;
    *(uint8_t*)0x7fff00200396 = 0x0;
    *(uint8_t*)0x7fff00200395 = 0x0;
    *(uint8_t*)0x7fff00200394 = 0x0;
    *(uint8_t*)0x7fff00200393 = 0x0;
    *(uint8_t*)0x7fff00200392 = 0x0;
    *(uint8_t*)0x7fff00200391 = 0x0;
    *(uint128_t*)0x7fff00200390 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t218;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002003af = 0x0;
    *(uint8_t*)0x7fff002003ae = 0x0;
    *(uint8_t*)0x7fff002003ad = 0x0;
    *(uint8_t*)0x7fff002003ac = 0x0;
    *(uint8_t*)0x7fff002003ab = 0x0;
    *(uint8_t*)0x7fff002003aa = 0x0;
    *(uint8_t*)0x7fff002003a9 = 0x0;
    *(uint8_t*)0x7fff002003a8 = 0x0;
    *(uint8_t*)0x7fff002003a7 = 0x0;
    *(uint8_t*)0x7fff002003a6 = 0x0;
    *(uint8_t*)0x7fff002003a5 = 0x0;
    *(uint8_t*)0x7fff002003a4 = 0x0;
    *(uint8_t*)0x7fff002003a3 = 0x0;
    *(uint8_t*)0x7fff002003a2 = 0x0;
    *(uint8_t*)0x7fff002003a1 = 0x0;
    *(uint128_t*)0x7fff002003a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002003bf = 0x0;
    *(uint8_t*)0x7fff002003be = 0x0;
    *(uint8_t*)0x7fff002003bd = 0x0;
    *(uint8_t*)0x7fff002003bc = 0x0;
    *(uint8_t*)0x7fff002003bb = 0x0;
    *(uint8_t*)0x7fff002003ba = 0x0;
    *(uint8_t*)0x7fff002003b9 = 0x0;
    *(uint8_t*)0x7fff002003b8 = 0x0;
    *(uint8_t*)0x7fff002003b7 = 0x0;
    *(uint8_t*)0x7fff002003b6 = 0x0;
    *(uint8_t*)0x7fff002003b5 = 0x0;
    *(uint8_t*)0x7fff002003b4 = 0x0;
    *(uint8_t*)0x7fff002003b3 = 0x0;
    *(uint8_t*)0x7fff002003b2 = 0x0;
    *(uint8_t*)0x7fff002003b1 = 0x0;
    *(uint128_t*)0x7fff002003b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002003cf = 0x0;
    *(uint8_t*)0x7fff002003ce = 0x0;
    *(uint8_t*)0x7fff002003cd = 0x0;
    *(uint8_t*)0x7fff002003cc = 0x0;
    *(uint8_t*)0x7fff002003cb = 0x0;
    *(uint8_t*)0x7fff002003ca = 0x0;
    *(uint8_t*)0x7fff002003c9 = 0x0;
    *(uint8_t*)0x7fff002003c8 = 0x0;
    *(uint8_t*)0x7fff002003c7 = 0x0;
    *(uint8_t*)0x7fff002003c6 = 0x0;
    *(uint8_t*)0x7fff002003c5 = 0x0;
    *(uint8_t*)0x7fff002003c4 = 0x0;
    *(uint8_t*)0x7fff002003c3 = 0x0;
    *(uint8_t*)0x7fff002003c2 = 0x0;
    *(uint8_t*)0x7fff002003c1 = 0x0;
    *(uint128_t*)0x7fff002003c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002003df = 0x0;
    *(uint8_t*)0x7fff002003de = 0x0;
    *(uint8_t*)0x7fff002003dd = 0x0;
    *(uint8_t*)0x7fff002003dc = 0x0;
    *(uint8_t*)0x7fff002003db = 0x0;
    *(uint8_t*)0x7fff002003da = 0x0;
    *(uint8_t*)0x7fff002003d9 = 0x0;
    *(uint8_t*)0x7fff002003d8 = 0x0;
    *(uint8_t*)0x7fff002003d7 = 0x0;
    *(uint8_t*)0x7fff002003d6 = 0x0;
    *(uint8_t*)0x7fff002003d5 = 0x0;
    *(uint8_t*)0x7fff002003d4 = 0x0;
    *(uint8_t*)0x7fff002003d3 = 0x0;
    *(uint8_t*)0x7fff002003d2 = 0x0;
    *(uint8_t*)0x7fff002003d1 = 0x0;
    *(uint128_t*)0x7fff002003d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002003ef = 0x0;
    *(uint8_t*)0x7fff002003ee = 0x0;
    *(uint8_t*)0x7fff002003ed = 0x0;
    *(uint8_t*)0x7fff002003ec = 0x0;
    *(uint8_t*)0x7fff002003eb = 0x0;
    *(uint8_t*)0x7fff002003ea = 0x0;
    *(uint8_t*)0x7fff002003e9 = 0x0;
    *(uint8_t*)0x7fff002003e8 = 0x0;
    *(uint8_t*)0x7fff002003e7 = 0x0;
    *(uint8_t*)0x7fff002003e6 = 0x0;
    *(uint8_t*)0x7fff002003e5 = 0x0;
    *(uint8_t*)0x7fff002003e4 = 0x0;
    *(uint8_t*)0x7fff002003e3 = 0x0;
    *(uint8_t*)0x7fff002003e2 = 0x0;
    *(uint8_t*)0x7fff002003e1 = 0x0;
    *(uint128_t*)0x7fff002003e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002003ff = 0x0;
    *(uint8_t*)0x7fff002003fe = 0x0;
    *(uint8_t*)0x7fff002003fd = 0x0;
    *(uint8_t*)0x7fff002003fc = 0x0;
    *(uint8_t*)0x7fff002003fb = 0x0;
    *(uint8_t*)0x7fff002003fa = 0x0;
    *(uint8_t*)0x7fff002003f9 = 0x0;
    *(uint8_t*)0x7fff002003f8 = 0x0;
    *(uint8_t*)0x7fff002003f7 = 0x0;
    *(uint8_t*)0x7fff002003f6 = 0x0;
    *(uint8_t*)0x7fff002003f5 = 0x0;
    *(uint8_t*)0x7fff002003f4 = 0x0;
    *(uint8_t*)0x7fff002003f3 = 0x0;
    *(uint8_t*)0x7fff002003f2 = 0x0;
    *(uint8_t*)0x7fff002003f1 = 0x0;
    *(uint128_t*)0x7fff002003f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020040f = 0x0;
    *(uint8_t*)0x7fff0020040e = 0x0;
    *(uint8_t*)0x7fff0020040d = 0x0;
    *(uint8_t*)0x7fff0020040c = 0x0;
    *(uint8_t*)0x7fff0020040b = 0x0;
    *(uint8_t*)0x7fff0020040a = 0x0;
    *(uint8_t*)0x7fff00200409 = 0x0;
    *(uint8_t*)0x7fff00200408 = 0x0;
    *(uint8_t*)0x7fff00200407 = 0x0;
    *(uint8_t*)0x7fff00200406 = 0x0;
    *(uint8_t*)0x7fff00200405 = 0x0;
    *(uint8_t*)0x7fff00200404 = 0x0;
    *(uint8_t*)0x7fff00200403 = 0x0;
    *(uint8_t*)0x7fff00200402 = 0x0;
    *(uint8_t*)0x7fff00200401 = 0x0;
    *(uint128_t*)0x7fff00200400 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020041f = 0x0;
    *(uint8_t*)0x7fff0020041e = 0x0;
    *(uint8_t*)0x7fff0020041d = 0x0;
    *(uint8_t*)0x7fff0020041c = 0x0;
    *(uint8_t*)0x7fff0020041b = 0x0;
    *(uint8_t*)0x7fff0020041a = 0x0;
    *(uint8_t*)0x7fff00200419 = 0x0;
    *(uint8_t*)0x7fff00200418 = 0x0;
    *(uint8_t*)0x7fff00200417 = 0x0;
    *(uint8_t*)0x7fff00200416 = 0x0;
    *(uint8_t*)0x7fff00200415 = 0x0;
    *(uint8_t*)0x7fff00200414 = 0x0;
    *(uint8_t*)0x7fff00200413 = 0x0;
    *(uint8_t*)0x7fff00200412 = 0x0;
    *(uint8_t*)0x7fff00200411 = 0x0;
    *(uint128_t*)0x7fff00200410 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t219;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020042f = 0x0;
    *(uint8_t*)0x7fff0020042e = 0x0;
    *(uint8_t*)0x7fff0020042d = 0x0;
    *(uint8_t*)0x7fff0020042c = 0x0;
    *(uint8_t*)0x7fff0020042b = 0x0;
    *(uint8_t*)0x7fff0020042a = 0x0;
    *(uint8_t*)0x7fff00200429 = 0x0;
    *(uint8_t*)0x7fff00200428 = 0x0;
    *(uint8_t*)0x7fff00200427 = 0x0;
    *(uint8_t*)0x7fff00200426 = 0x0;
    *(uint8_t*)0x7fff00200425 = 0x0;
    *(uint8_t*)0x7fff00200424 = 0x0;
    *(uint8_t*)0x7fff00200423 = 0x0;
    *(uint8_t*)0x7fff00200422 = 0x0;
    *(uint8_t*)0x7fff00200421 = 0x0;
    *(uint128_t*)0x7fff00200420 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020043f = 0x0;
    *(uint8_t*)0x7fff0020043e = 0x0;
    *(uint8_t*)0x7fff0020043d = 0x0;
    *(uint8_t*)0x7fff0020043c = 0x0;
    *(uint8_t*)0x7fff0020043b = 0x0;
    *(uint8_t*)0x7fff0020043a = 0x0;
    *(uint8_t*)0x7fff00200439 = 0x0;
    *(uint8_t*)0x7fff00200438 = 0x0;
    *(uint8_t*)0x7fff00200437 = 0x0;
    *(uint8_t*)0x7fff00200436 = 0x0;
    *(uint8_t*)0x7fff00200435 = 0x0;
    *(uint8_t*)0x7fff00200434 = 0x0;
    *(uint8_t*)0x7fff00200433 = 0x0;
    *(uint8_t*)0x7fff00200432 = 0x0;
    *(uint8_t*)0x7fff00200431 = 0x0;
    *(uint128_t*)0x7fff00200430 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020044f = 0x0;
    *(uint8_t*)0x7fff0020044e = 0x0;
    *(uint8_t*)0x7fff0020044d = 0x0;
    *(uint8_t*)0x7fff0020044c = 0x0;
    *(uint8_t*)0x7fff0020044b = 0x0;
    *(uint8_t*)0x7fff0020044a = 0x0;
    *(uint8_t*)0x7fff00200449 = 0x0;
    *(uint8_t*)0x7fff00200448 = 0x0;
    *(uint8_t*)0x7fff00200447 = 0x0;
    *(uint8_t*)0x7fff00200446 = 0x0;
    *(uint8_t*)0x7fff00200445 = 0x0;
    *(uint8_t*)0x7fff00200444 = 0x0;
    *(uint8_t*)0x7fff00200443 = 0x0;
    *(uint8_t*)0x7fff00200442 = 0x0;
    *(uint8_t*)0x7fff00200441 = 0x0;
    *(uint128_t*)0x7fff00200440 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020045f = 0x0;
    *(uint8_t*)0x7fff0020045e = 0x0;
    *(uint8_t*)0x7fff0020045d = 0x0;
    *(uint8_t*)0x7fff0020045c = 0x0;
    *(uint8_t*)0x7fff0020045b = 0x0;
    *(uint8_t*)0x7fff0020045a = 0x0;
    *(uint8_t*)0x7fff00200459 = 0x0;
    *(uint8_t*)0x7fff00200458 = 0x0;
    *(uint8_t*)0x7fff00200457 = 0x0;
    *(uint8_t*)0x7fff00200456 = 0x0;
    *(uint8_t*)0x7fff00200455 = 0x0;
    *(uint8_t*)0x7fff00200454 = 0x0;
    *(uint8_t*)0x7fff00200453 = 0x0;
    *(uint8_t*)0x7fff00200452 = 0x0;
    *(uint8_t*)0x7fff00200451 = 0x0;
    *(uint128_t*)0x7fff00200450 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020046f = 0x0;
    *(uint8_t*)0x7fff0020046e = 0x0;
    *(uint8_t*)0x7fff0020046d = 0x0;
    *(uint8_t*)0x7fff0020046c = 0x0;
    *(uint8_t*)0x7fff0020046b = 0x0;
    *(uint8_t*)0x7fff0020046a = 0x0;
    *(uint8_t*)0x7fff00200469 = 0x0;
    *(uint8_t*)0x7fff00200468 = 0x0;
    *(uint8_t*)0x7fff00200467 = 0x0;
    *(uint8_t*)0x7fff00200466 = 0x0;
    *(uint8_t*)0x7fff00200465 = 0x0;
    *(uint8_t*)0x7fff00200464 = 0x0;
    *(uint8_t*)0x7fff00200463 = 0x0;
    *(uint8_t*)0x7fff00200462 = 0x0;
    *(uint8_t*)0x7fff00200461 = 0x0;
    *(uint128_t*)0x7fff00200460 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020047f = 0x0;
    *(uint8_t*)0x7fff0020047e = 0x0;
    *(uint8_t*)0x7fff0020047d = 0x0;
    *(uint8_t*)0x7fff0020047c = 0x0;
    *(uint8_t*)0x7fff0020047b = 0x0;
    *(uint8_t*)0x7fff0020047a = 0x0;
    *(uint8_t*)0x7fff00200479 = 0x0;
    *(uint8_t*)0x7fff00200478 = 0x0;
    *(uint8_t*)0x7fff00200477 = 0x0;
    *(uint8_t*)0x7fff00200476 = 0x0;
    *(uint8_t*)0x7fff00200475 = 0x0;
    *(uint8_t*)0x7fff00200474 = 0x0;
    *(uint8_t*)0x7fff00200473 = 0x0;
    *(uint8_t*)0x7fff00200472 = 0x0;
    *(uint8_t*)0x7fff00200471 = 0x0;
    *(uint128_t*)0x7fff00200470 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020048f = 0x0;
    *(uint8_t*)0x7fff0020048e = 0x0;
    *(uint8_t*)0x7fff0020048d = 0x0;
    *(uint8_t*)0x7fff0020048c = 0x0;
    *(uint8_t*)0x7fff0020048b = 0x0;
    *(uint8_t*)0x7fff0020048a = 0x0;
    *(uint8_t*)0x7fff00200489 = 0x0;
    *(uint8_t*)0x7fff00200488 = 0x0;
    *(uint8_t*)0x7fff00200487 = 0x0;
    *(uint8_t*)0x7fff00200486 = 0x0;
    *(uint8_t*)0x7fff00200485 = 0x0;
    *(uint8_t*)0x7fff00200484 = 0x0;
    *(uint8_t*)0x7fff00200483 = 0x0;
    *(uint8_t*)0x7fff00200482 = 0x0;
    *(uint8_t*)0x7fff00200481 = 0x0;
    *(uint128_t*)0x7fff00200480 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020049f = 0x0;
    *(uint8_t*)0x7fff0020049e = 0x0;
    *(uint8_t*)0x7fff0020049d = 0x0;
    *(uint8_t*)0x7fff0020049c = 0x0;
    *(uint8_t*)0x7fff0020049b = 0x0;
    *(uint8_t*)0x7fff0020049a = 0x0;
    *(uint8_t*)0x7fff00200499 = 0x0;
    *(uint8_t*)0x7fff00200498 = 0x0;
    *(uint8_t*)0x7fff00200497 = 0x0;
    *(uint8_t*)0x7fff00200496 = 0x0;
    *(uint8_t*)0x7fff00200495 = 0x0;
    *(uint8_t*)0x7fff00200494 = 0x0;
    *(uint8_t*)0x7fff00200493 = 0x0;
    *(uint8_t*)0x7fff00200492 = 0x0;
    *(uint8_t*)0x7fff00200491 = 0x0;
    *(uint128_t*)0x7fff00200490 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t220;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002004af = 0x0;
    *(uint8_t*)0x7fff002004ae = 0x0;
    *(uint8_t*)0x7fff002004ad = 0x0;
    *(uint8_t*)0x7fff002004ac = 0x0;
    *(uint8_t*)0x7fff002004ab = 0x0;
    *(uint8_t*)0x7fff002004aa = 0x0;
    *(uint8_t*)0x7fff002004a9 = 0x0;
    *(uint8_t*)0x7fff002004a8 = 0x0;
    *(uint8_t*)0x7fff002004a7 = 0x0;
    *(uint8_t*)0x7fff002004a6 = 0x0;
    *(uint8_t*)0x7fff002004a5 = 0x0;
    *(uint8_t*)0x7fff002004a4 = 0x0;
    *(uint8_t*)0x7fff002004a3 = 0x0;
    *(uint8_t*)0x7fff002004a2 = 0x0;
    *(uint8_t*)0x7fff002004a1 = 0x0;
    *(uint128_t*)0x7fff002004a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002004bf = 0x0;
    *(uint8_t*)0x7fff002004be = 0x0;
    *(uint8_t*)0x7fff002004bd = 0x0;
    *(uint8_t*)0x7fff002004bc = 0x0;
    *(uint8_t*)0x7fff002004bb = 0x0;
    *(uint8_t*)0x7fff002004ba = 0x0;
    *(uint8_t*)0x7fff002004b9 = 0x0;
    *(uint8_t*)0x7fff002004b8 = 0x0;
    *(uint8_t*)0x7fff002004b7 = 0x0;
    *(uint8_t*)0x7fff002004b6 = 0x0;
    *(uint8_t*)0x7fff002004b5 = 0x0;
    *(uint8_t*)0x7fff002004b4 = 0x0;
    *(uint8_t*)0x7fff002004b3 = 0x0;
    *(uint8_t*)0x7fff002004b2 = 0x0;
    *(uint8_t*)0x7fff002004b1 = 0x0;
    *(uint128_t*)0x7fff002004b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002004cf = 0x0;
    *(uint8_t*)0x7fff002004ce = 0x0;
    *(uint8_t*)0x7fff002004cd = 0x0;
    *(uint8_t*)0x7fff002004cc = 0x0;
    *(uint8_t*)0x7fff002004cb = 0x0;
    *(uint8_t*)0x7fff002004ca = 0x0;
    *(uint8_t*)0x7fff002004c9 = 0x0;
    *(uint8_t*)0x7fff002004c8 = 0x0;
    *(uint8_t*)0x7fff002004c7 = 0x0;
    *(uint8_t*)0x7fff002004c6 = 0x0;
    *(uint8_t*)0x7fff002004c5 = 0x0;
    *(uint8_t*)0x7fff002004c4 = 0x0;
    *(uint8_t*)0x7fff002004c3 = 0x0;
    *(uint8_t*)0x7fff002004c2 = 0x0;
    *(uint8_t*)0x7fff002004c1 = 0x0;
    *(uint128_t*)0x7fff002004c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002004df = 0x0;
    *(uint8_t*)0x7fff002004de = 0x0;
    *(uint8_t*)0x7fff002004dd = 0x0;
    *(uint8_t*)0x7fff002004dc = 0x0;
    *(uint8_t*)0x7fff002004db = 0x0;
    *(uint8_t*)0x7fff002004da = 0x0;
    *(uint8_t*)0x7fff002004d9 = 0x0;
    *(uint8_t*)0x7fff002004d8 = 0x0;
    *(uint8_t*)0x7fff002004d7 = 0x0;
    *(uint8_t*)0x7fff002004d6 = 0x0;
    *(uint8_t*)0x7fff002004d5 = 0x0;
    *(uint8_t*)0x7fff002004d4 = 0x0;
    *(uint8_t*)0x7fff002004d3 = 0x0;
    *(uint8_t*)0x7fff002004d2 = 0x0;
    *(uint8_t*)0x7fff002004d1 = 0x0;
    *(uint128_t*)0x7fff002004d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002004ef = 0x0;
    *(uint8_t*)0x7fff002004ee = 0x0;
    *(uint8_t*)0x7fff002004ed = 0x0;
    *(uint8_t*)0x7fff002004ec = 0x0;
    *(uint8_t*)0x7fff002004eb = 0x0;
    *(uint8_t*)0x7fff002004ea = 0x0;
    *(uint8_t*)0x7fff002004e9 = 0x0;
    *(uint8_t*)0x7fff002004e8 = 0x0;
    *(uint8_t*)0x7fff002004e7 = 0x0;
    *(uint8_t*)0x7fff002004e6 = 0x0;
    *(uint8_t*)0x7fff002004e5 = 0x0;
    *(uint8_t*)0x7fff002004e4 = 0x0;
    *(uint8_t*)0x7fff002004e3 = 0x0;
    *(uint8_t*)0x7fff002004e2 = 0x0;
    *(uint8_t*)0x7fff002004e1 = 0x0;
    *(uint128_t*)0x7fff002004e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002004ff = 0x0;
    *(uint8_t*)0x7fff002004fe = 0x0;
    *(uint8_t*)0x7fff002004fd = 0x0;
    *(uint8_t*)0x7fff002004fc = 0x0;
    *(uint8_t*)0x7fff002004fb = 0x0;
    *(uint8_t*)0x7fff002004fa = 0x0;
    *(uint8_t*)0x7fff002004f9 = 0x0;
    *(uint8_t*)0x7fff002004f8 = 0x0;
    *(uint8_t*)0x7fff002004f7 = 0x0;
    *(uint8_t*)0x7fff002004f6 = 0x0;
    *(uint8_t*)0x7fff002004f5 = 0x0;
    *(uint8_t*)0x7fff002004f4 = 0x0;
    *(uint8_t*)0x7fff002004f3 = 0x0;
    *(uint8_t*)0x7fff002004f2 = 0x0;
    *(uint8_t*)0x7fff002004f1 = 0x0;
    *(uint128_t*)0x7fff002004f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020050f = 0x0;
    *(uint8_t*)0x7fff0020050e = 0x0;
    *(uint8_t*)0x7fff0020050d = 0x0;
    *(uint8_t*)0x7fff0020050c = 0x0;
    *(uint8_t*)0x7fff0020050b = 0x0;
    *(uint8_t*)0x7fff0020050a = 0x0;
    *(uint8_t*)0x7fff00200509 = 0x0;
    *(uint8_t*)0x7fff00200508 = 0x0;
    *(uint8_t*)0x7fff00200507 = 0x0;
    *(uint8_t*)0x7fff00200506 = 0x0;
    *(uint8_t*)0x7fff00200505 = 0x0;
    *(uint8_t*)0x7fff00200504 = 0x0;
    *(uint8_t*)0x7fff00200503 = 0x0;
    *(uint8_t*)0x7fff00200502 = 0x0;
    *(uint8_t*)0x7fff00200501 = 0x0;
    *(uint128_t*)0x7fff00200500 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020051f = 0x0;
    *(uint8_t*)0x7fff0020051e = 0x0;
    *(uint8_t*)0x7fff0020051d = 0x0;
    *(uint8_t*)0x7fff0020051c = 0x0;
    *(uint8_t*)0x7fff0020051b = 0x0;
    *(uint8_t*)0x7fff0020051a = 0x0;
    *(uint8_t*)0x7fff00200519 = 0x0;
    *(uint8_t*)0x7fff00200518 = 0x0;
    *(uint8_t*)0x7fff00200517 = 0x0;
    *(uint8_t*)0x7fff00200516 = 0x0;
    *(uint8_t*)0x7fff00200515 = 0x0;
    *(uint8_t*)0x7fff00200514 = 0x0;
    *(uint8_t*)0x7fff00200513 = 0x0;
    *(uint8_t*)0x7fff00200512 = 0x0;
    *(uint8_t*)0x7fff00200511 = 0x0;
    *(uint128_t*)0x7fff00200510 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t221;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020052f = 0x0;
    *(uint8_t*)0x7fff0020052e = 0x0;
    *(uint8_t*)0x7fff0020052d = 0x0;
    *(uint8_t*)0x7fff0020052c = 0x0;
    *(uint8_t*)0x7fff0020052b = 0x0;
    *(uint8_t*)0x7fff0020052a = 0x0;
    *(uint8_t*)0x7fff00200529 = 0x0;
    *(uint8_t*)0x7fff00200528 = 0x0;
    *(uint8_t*)0x7fff00200527 = 0x0;
    *(uint8_t*)0x7fff00200526 = 0x0;
    *(uint8_t*)0x7fff00200525 = 0x0;
    *(uint8_t*)0x7fff00200524 = 0x0;
    *(uint8_t*)0x7fff00200523 = 0x0;
    *(uint8_t*)0x7fff00200522 = 0x0;
    *(uint8_t*)0x7fff00200521 = 0x0;
    *(uint128_t*)0x7fff00200520 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020053f = 0x0;
    *(uint8_t*)0x7fff0020053e = 0x0;
    *(uint8_t*)0x7fff0020053d = 0x0;
    *(uint8_t*)0x7fff0020053c = 0x0;
    *(uint8_t*)0x7fff0020053b = 0x0;
    *(uint8_t*)0x7fff0020053a = 0x0;
    *(uint8_t*)0x7fff00200539 = 0x0;
    *(uint8_t*)0x7fff00200538 = 0x0;
    *(uint8_t*)0x7fff00200537 = 0x0;
    *(uint8_t*)0x7fff00200536 = 0x0;
    *(uint8_t*)0x7fff00200535 = 0x0;
    *(uint8_t*)0x7fff00200534 = 0x0;
    *(uint8_t*)0x7fff00200533 = 0x0;
    *(uint8_t*)0x7fff00200532 = 0x0;
    *(uint8_t*)0x7fff00200531 = 0x0;
    *(uint128_t*)0x7fff00200530 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020054f = 0x0;
    *(uint8_t*)0x7fff0020054e = 0x0;
    *(uint8_t*)0x7fff0020054d = 0x0;
    *(uint8_t*)0x7fff0020054c = 0x0;
    *(uint8_t*)0x7fff0020054b = 0x0;
    *(uint8_t*)0x7fff0020054a = 0x0;
    *(uint8_t*)0x7fff00200549 = 0x0;
    *(uint8_t*)0x7fff00200548 = 0x0;
    *(uint8_t*)0x7fff00200547 = 0x0;
    *(uint8_t*)0x7fff00200546 = 0x0;
    *(uint8_t*)0x7fff00200545 = 0x0;
    *(uint8_t*)0x7fff00200544 = 0x0;
    *(uint8_t*)0x7fff00200543 = 0x0;
    *(uint8_t*)0x7fff00200542 = 0x0;
    *(uint8_t*)0x7fff00200541 = 0x0;
    *(uint128_t*)0x7fff00200540 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020055f = 0x0;
    *(uint8_t*)0x7fff0020055e = 0x0;
    *(uint8_t*)0x7fff0020055d = 0x0;
    *(uint8_t*)0x7fff0020055c = 0x0;
    *(uint8_t*)0x7fff0020055b = 0x0;
    *(uint8_t*)0x7fff0020055a = 0x0;
    *(uint8_t*)0x7fff00200559 = 0x0;
    *(uint8_t*)0x7fff00200558 = 0x0;
    *(uint8_t*)0x7fff00200557 = 0x0;
    *(uint8_t*)0x7fff00200556 = 0x0;
    *(uint8_t*)0x7fff00200555 = 0x0;
    *(uint8_t*)0x7fff00200554 = 0x0;
    *(uint8_t*)0x7fff00200553 = 0x0;
    *(uint8_t*)0x7fff00200552 = 0x0;
    *(uint8_t*)0x7fff00200551 = 0x0;
    *(uint128_t*)0x7fff00200550 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020056f = 0x0;
    *(uint8_t*)0x7fff0020056e = 0x0;
    *(uint8_t*)0x7fff0020056d = 0x0;
    *(uint8_t*)0x7fff0020056c = 0x0;
    *(uint8_t*)0x7fff0020056b = 0x0;
    *(uint8_t*)0x7fff0020056a = 0x0;
    *(uint8_t*)0x7fff00200569 = 0x0;
    *(uint8_t*)0x7fff00200568 = 0x0;
    *(uint8_t*)0x7fff00200567 = 0x0;
    *(uint8_t*)0x7fff00200566 = 0x0;
    *(uint8_t*)0x7fff00200565 = 0x0;
    *(uint8_t*)0x7fff00200564 = 0x0;
    *(uint8_t*)0x7fff00200563 = 0x0;
    *(uint8_t*)0x7fff00200562 = 0x0;
    *(uint8_t*)0x7fff00200561 = 0x0;
    *(uint128_t*)0x7fff00200560 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020057f = 0x0;
    *(uint8_t*)0x7fff0020057e = 0x0;
    *(uint8_t*)0x7fff0020057d = 0x0;
    *(uint8_t*)0x7fff0020057c = 0x0;
    *(uint8_t*)0x7fff0020057b = 0x0;
    *(uint8_t*)0x7fff0020057a = 0x0;
    *(uint8_t*)0x7fff00200579 = 0x0;
    *(uint8_t*)0x7fff00200578 = 0x0;
    *(uint8_t*)0x7fff00200577 = 0x0;
    *(uint8_t*)0x7fff00200576 = 0x0;
    *(uint8_t*)0x7fff00200575 = 0x0;
    *(uint8_t*)0x7fff00200574 = 0x0;
    *(uint8_t*)0x7fff00200573 = 0x0;
    *(uint8_t*)0x7fff00200572 = 0x0;
    *(uint8_t*)0x7fff00200571 = 0x0;
    *(uint128_t*)0x7fff00200570 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020058f = 0x0;
    *(uint8_t*)0x7fff0020058e = 0x0;
    *(uint8_t*)0x7fff0020058d = 0x0;
    *(uint8_t*)0x7fff0020058c = 0x0;
    *(uint8_t*)0x7fff0020058b = 0x0;
    *(uint8_t*)0x7fff0020058a = 0x0;
    *(uint8_t*)0x7fff00200589 = 0x0;
    *(uint8_t*)0x7fff00200588 = 0x0;
    *(uint8_t*)0x7fff00200587 = 0x0;
    *(uint8_t*)0x7fff00200586 = 0x0;
    *(uint8_t*)0x7fff00200585 = 0x0;
    *(uint8_t*)0x7fff00200584 = 0x0;
    *(uint8_t*)0x7fff00200583 = 0x0;
    *(uint8_t*)0x7fff00200582 = 0x0;
    *(uint8_t*)0x7fff00200581 = 0x0;
    *(uint128_t*)0x7fff00200580 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020059f = 0x0;
    *(uint8_t*)0x7fff0020059e = 0x0;
    *(uint8_t*)0x7fff0020059d = 0x0;
    *(uint8_t*)0x7fff0020059c = 0x0;
    *(uint8_t*)0x7fff0020059b = 0x0;
    *(uint8_t*)0x7fff0020059a = 0x0;
    *(uint8_t*)0x7fff00200599 = 0x0;
    *(uint8_t*)0x7fff00200598 = 0x0;
    *(uint8_t*)0x7fff00200597 = 0x0;
    *(uint8_t*)0x7fff00200596 = 0x0;
    *(uint8_t*)0x7fff00200595 = 0x0;
    *(uint8_t*)0x7fff00200594 = 0x0;
    *(uint8_t*)0x7fff00200593 = 0x0;
    *(uint8_t*)0x7fff00200592 = 0x0;
    *(uint8_t*)0x7fff00200591 = 0x0;
    *(uint128_t*)0x7fff00200590 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t222;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002005af = 0x0;
    *(uint8_t*)0x7fff002005ae = 0x0;
    *(uint8_t*)0x7fff002005ad = 0x0;
    *(uint8_t*)0x7fff002005ac = 0x0;
    *(uint8_t*)0x7fff002005ab = 0x0;
    *(uint8_t*)0x7fff002005aa = 0x0;
    *(uint8_t*)0x7fff002005a9 = 0x0;
    *(uint8_t*)0x7fff002005a8 = 0x0;
    *(uint8_t*)0x7fff002005a7 = 0x0;
    *(uint8_t*)0x7fff002005a6 = 0x0;
    *(uint8_t*)0x7fff002005a5 = 0x0;
    *(uint8_t*)0x7fff002005a4 = 0x0;
    *(uint8_t*)0x7fff002005a3 = 0x0;
    *(uint8_t*)0x7fff002005a2 = 0x0;
    *(uint8_t*)0x7fff002005a1 = 0x0;
    *(uint128_t*)0x7fff002005a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002005bf = 0x0;
    *(uint8_t*)0x7fff002005be = 0x0;
    *(uint8_t*)0x7fff002005bd = 0x0;
    *(uint8_t*)0x7fff002005bc = 0x0;
    *(uint8_t*)0x7fff002005bb = 0x0;
    *(uint8_t*)0x7fff002005ba = 0x0;
    *(uint8_t*)0x7fff002005b9 = 0x0;
    *(uint8_t*)0x7fff002005b8 = 0x0;
    *(uint8_t*)0x7fff002005b7 = 0x0;
    *(uint8_t*)0x7fff002005b6 = 0x0;
    *(uint8_t*)0x7fff002005b5 = 0x0;
    *(uint8_t*)0x7fff002005b4 = 0x0;
    *(uint8_t*)0x7fff002005b3 = 0x0;
    *(uint8_t*)0x7fff002005b2 = 0x0;
    *(uint8_t*)0x7fff002005b1 = 0x0;
    *(uint128_t*)0x7fff002005b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002005cf = 0x0;
    *(uint8_t*)0x7fff002005ce = 0x0;
    *(uint8_t*)0x7fff002005cd = 0x0;
    *(uint8_t*)0x7fff002005cc = 0x0;
    *(uint8_t*)0x7fff002005cb = 0x0;
    *(uint8_t*)0x7fff002005ca = 0x0;
    *(uint8_t*)0x7fff002005c9 = 0x0;
    *(uint8_t*)0x7fff002005c8 = 0x0;
    *(uint8_t*)0x7fff002005c7 = 0x0;
    *(uint8_t*)0x7fff002005c6 = 0x0;
    *(uint8_t*)0x7fff002005c5 = 0x0;
    *(uint8_t*)0x7fff002005c4 = 0x0;
    *(uint8_t*)0x7fff002005c3 = 0x0;
    *(uint8_t*)0x7fff002005c2 = 0x0;
    *(uint8_t*)0x7fff002005c1 = 0x0;
    *(uint128_t*)0x7fff002005c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002005df = 0x0;
    *(uint8_t*)0x7fff002005de = 0x0;
    *(uint8_t*)0x7fff002005dd = 0x0;
    *(uint8_t*)0x7fff002005dc = 0x0;
    *(uint8_t*)0x7fff002005db = 0x0;
    *(uint8_t*)0x7fff002005da = 0x0;
    *(uint8_t*)0x7fff002005d9 = 0x0;
    *(uint8_t*)0x7fff002005d8 = 0x0;
    *(uint8_t*)0x7fff002005d7 = 0x0;
    *(uint8_t*)0x7fff002005d6 = 0x0;
    *(uint8_t*)0x7fff002005d5 = 0x0;
    *(uint8_t*)0x7fff002005d4 = 0x0;
    *(uint8_t*)0x7fff002005d3 = 0x0;
    *(uint8_t*)0x7fff002005d2 = 0x0;
    *(uint8_t*)0x7fff002005d1 = 0x0;
    *(uint128_t*)0x7fff002005d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002005ef = 0x0;
    *(uint8_t*)0x7fff002005ee = 0x0;
    *(uint8_t*)0x7fff002005ed = 0x0;
    *(uint8_t*)0x7fff002005ec = 0x0;
    *(uint8_t*)0x7fff002005eb = 0x0;
    *(uint8_t*)0x7fff002005ea = 0x0;
    *(uint8_t*)0x7fff002005e9 = 0x0;
    *(uint8_t*)0x7fff002005e8 = 0x0;
    *(uint8_t*)0x7fff002005e7 = 0x0;
    *(uint8_t*)0x7fff002005e6 = 0x0;
    *(uint8_t*)0x7fff002005e5 = 0x0;
    *(uint8_t*)0x7fff002005e4 = 0x0;
    *(uint8_t*)0x7fff002005e3 = 0x0;
    *(uint8_t*)0x7fff002005e2 = 0x0;
    *(uint8_t*)0x7fff002005e1 = 0x0;
    *(uint128_t*)0x7fff002005e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002005ff = 0x0;
    *(uint8_t*)0x7fff002005fe = 0x0;
    *(uint8_t*)0x7fff002005fd = 0x0;
    *(uint8_t*)0x7fff002005fc = 0x0;
    *(uint8_t*)0x7fff002005fb = 0x0;
    *(uint8_t*)0x7fff002005fa = 0x0;
    *(uint8_t*)0x7fff002005f9 = 0x0;
    *(uint8_t*)0x7fff002005f8 = 0x0;
    *(uint8_t*)0x7fff002005f7 = 0x0;
    *(uint8_t*)0x7fff002005f6 = 0x0;
    *(uint8_t*)0x7fff002005f5 = 0x0;
    *(uint8_t*)0x7fff002005f4 = 0x0;
    *(uint8_t*)0x7fff002005f3 = 0x0;
    *(uint8_t*)0x7fff002005f2 = 0x0;
    *(uint8_t*)0x7fff002005f1 = 0x0;
    *(uint128_t*)0x7fff002005f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020060f = 0x0;
    *(uint8_t*)0x7fff0020060e = 0x0;
    *(uint8_t*)0x7fff0020060d = 0x0;
    *(uint8_t*)0x7fff0020060c = 0x0;
    *(uint8_t*)0x7fff0020060b = 0x0;
    *(uint8_t*)0x7fff0020060a = 0x0;
    *(uint8_t*)0x7fff00200609 = 0x0;
    *(uint8_t*)0x7fff00200608 = 0x0;
    *(uint8_t*)0x7fff00200607 = 0x0;
    *(uint8_t*)0x7fff00200606 = 0x0;
    *(uint8_t*)0x7fff00200605 = 0x0;
    *(uint8_t*)0x7fff00200604 = 0x0;
    *(uint8_t*)0x7fff00200603 = 0x0;
    *(uint8_t*)0x7fff00200602 = 0x0;
    *(uint8_t*)0x7fff00200601 = 0x0;
    *(uint128_t*)0x7fff00200600 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020061f = 0x0;
    *(uint8_t*)0x7fff0020061e = 0x0;
    *(uint8_t*)0x7fff0020061d = 0x0;
    *(uint8_t*)0x7fff0020061c = 0x0;
    *(uint8_t*)0x7fff0020061b = 0x0;
    *(uint8_t*)0x7fff0020061a = 0x0;
    *(uint8_t*)0x7fff00200619 = 0x0;
    *(uint8_t*)0x7fff00200618 = 0x0;
    *(uint8_t*)0x7fff00200617 = 0x0;
    *(uint8_t*)0x7fff00200616 = 0x0;
    *(uint8_t*)0x7fff00200615 = 0x0;
    *(uint8_t*)0x7fff00200614 = 0x0;
    *(uint8_t*)0x7fff00200613 = 0x0;
    *(uint8_t*)0x7fff00200612 = 0x0;
    *(uint8_t*)0x7fff00200611 = 0x0;
    *(uint128_t*)0x7fff00200610 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t223;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020062f = 0x0;
    *(uint8_t*)0x7fff0020062e = 0x0;
    *(uint8_t*)0x7fff0020062d = 0x0;
    *(uint8_t*)0x7fff0020062c = 0x0;
    *(uint8_t*)0x7fff0020062b = 0x0;
    *(uint8_t*)0x7fff0020062a = 0x0;
    *(uint8_t*)0x7fff00200629 = 0x0;
    *(uint8_t*)0x7fff00200628 = 0x0;
    *(uint8_t*)0x7fff00200627 = 0x0;
    *(uint8_t*)0x7fff00200626 = 0x0;
    *(uint8_t*)0x7fff00200625 = 0x0;
    *(uint8_t*)0x7fff00200624 = 0x0;
    *(uint8_t*)0x7fff00200623 = 0x0;
    *(uint8_t*)0x7fff00200622 = 0x0;
    *(uint8_t*)0x7fff00200621 = 0x0;
    *(uint128_t*)0x7fff00200620 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020063f = 0x0;
    *(uint8_t*)0x7fff0020063e = 0x0;
    *(uint8_t*)0x7fff0020063d = 0x0;
    *(uint8_t*)0x7fff0020063c = 0x0;
    *(uint8_t*)0x7fff0020063b = 0x0;
    *(uint8_t*)0x7fff0020063a = 0x0;
    *(uint8_t*)0x7fff00200639 = 0x0;
    *(uint8_t*)0x7fff00200638 = 0x0;
    *(uint8_t*)0x7fff00200637 = 0x0;
    *(uint8_t*)0x7fff00200636 = 0x0;
    *(uint8_t*)0x7fff00200635 = 0x0;
    *(uint8_t*)0x7fff00200634 = 0x0;
    *(uint8_t*)0x7fff00200633 = 0x0;
    *(uint8_t*)0x7fff00200632 = 0x0;
    *(uint8_t*)0x7fff00200631 = 0x0;
    *(uint128_t*)0x7fff00200630 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020064f = 0x0;
    *(uint8_t*)0x7fff0020064e = 0x0;
    *(uint8_t*)0x7fff0020064d = 0x0;
    *(uint8_t*)0x7fff0020064c = 0x0;
    *(uint8_t*)0x7fff0020064b = 0x0;
    *(uint8_t*)0x7fff0020064a = 0x0;
    *(uint8_t*)0x7fff00200649 = 0x0;
    *(uint8_t*)0x7fff00200648 = 0x0;
    *(uint8_t*)0x7fff00200647 = 0x0;
    *(uint8_t*)0x7fff00200646 = 0x0;
    *(uint8_t*)0x7fff00200645 = 0x0;
    *(uint8_t*)0x7fff00200644 = 0x0;
    *(uint8_t*)0x7fff00200643 = 0x0;
    *(uint8_t*)0x7fff00200642 = 0x0;
    *(uint8_t*)0x7fff00200641 = 0x0;
    *(uint128_t*)0x7fff00200640 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020065f = 0x0;
    *(uint8_t*)0x7fff0020065e = 0x0;
    *(uint8_t*)0x7fff0020065d = 0x0;
    *(uint8_t*)0x7fff0020065c = 0x0;
    *(uint8_t*)0x7fff0020065b = 0x0;
    *(uint8_t*)0x7fff0020065a = 0x0;
    *(uint8_t*)0x7fff00200659 = 0x0;
    *(uint8_t*)0x7fff00200658 = 0x0;
    *(uint8_t*)0x7fff00200657 = 0x0;
    *(uint8_t*)0x7fff00200656 = 0x0;
    *(uint8_t*)0x7fff00200655 = 0x0;
    *(uint8_t*)0x7fff00200654 = 0x0;
    *(uint8_t*)0x7fff00200653 = 0x0;
    *(uint8_t*)0x7fff00200652 = 0x0;
    *(uint8_t*)0x7fff00200651 = 0x0;
    *(uint128_t*)0x7fff00200650 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020066f = 0x0;
    *(uint8_t*)0x7fff0020066e = 0x0;
    *(uint8_t*)0x7fff0020066d = 0x0;
    *(uint8_t*)0x7fff0020066c = 0x0;
    *(uint8_t*)0x7fff0020066b = 0x0;
    *(uint8_t*)0x7fff0020066a = 0x0;
    *(uint8_t*)0x7fff00200669 = 0x0;
    *(uint8_t*)0x7fff00200668 = 0x0;
    *(uint8_t*)0x7fff00200667 = 0x0;
    *(uint8_t*)0x7fff00200666 = 0x0;
    *(uint8_t*)0x7fff00200665 = 0x0;
    *(uint8_t*)0x7fff00200664 = 0x0;
    *(uint8_t*)0x7fff00200663 = 0x0;
    *(uint8_t*)0x7fff00200662 = 0x0;
    *(uint8_t*)0x7fff00200661 = 0x0;
    *(uint128_t*)0x7fff00200660 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020067f = 0x0;
    *(uint8_t*)0x7fff0020067e = 0x0;
    *(uint8_t*)0x7fff0020067d = 0x0;
    *(uint8_t*)0x7fff0020067c = 0x0;
    *(uint8_t*)0x7fff0020067b = 0x0;
    *(uint8_t*)0x7fff0020067a = 0x0;
    *(uint8_t*)0x7fff00200679 = 0x0;
    *(uint8_t*)0x7fff00200678 = 0x0;
    *(uint8_t*)0x7fff00200677 = 0x0;
    *(uint8_t*)0x7fff00200676 = 0x0;
    *(uint8_t*)0x7fff00200675 = 0x0;
    *(uint8_t*)0x7fff00200674 = 0x0;
    *(uint8_t*)0x7fff00200673 = 0x0;
    *(uint8_t*)0x7fff00200672 = 0x0;
    *(uint8_t*)0x7fff00200671 = 0x0;
    *(uint128_t*)0x7fff00200670 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020068f = 0x0;
    *(uint8_t*)0x7fff0020068e = 0x0;
    *(uint8_t*)0x7fff0020068d = 0x0;
    *(uint8_t*)0x7fff0020068c = 0x0;
    *(uint8_t*)0x7fff0020068b = 0x0;
    *(uint8_t*)0x7fff0020068a = 0x0;
    *(uint8_t*)0x7fff00200689 = 0x0;
    *(uint8_t*)0x7fff00200688 = 0x0;
    *(uint8_t*)0x7fff00200687 = 0x0;
    *(uint8_t*)0x7fff00200686 = 0x0;
    *(uint8_t*)0x7fff00200685 = 0x0;
    *(uint8_t*)0x7fff00200684 = 0x0;
    *(uint8_t*)0x7fff00200683 = 0x0;
    *(uint8_t*)0x7fff00200682 = 0x0;
    *(uint8_t*)0x7fff00200681 = 0x0;
    *(uint128_t*)0x7fff00200680 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020069f = 0x0;
    *(uint8_t*)0x7fff0020069e = 0x0;
    *(uint8_t*)0x7fff0020069d = 0x0;
    *(uint8_t*)0x7fff0020069c = 0x0;
    *(uint8_t*)0x7fff0020069b = 0x0;
    *(uint8_t*)0x7fff0020069a = 0x0;
    *(uint8_t*)0x7fff00200699 = 0x0;
    *(uint8_t*)0x7fff00200698 = 0x0;
    *(uint8_t*)0x7fff00200697 = 0x0;
    *(uint8_t*)0x7fff00200696 = 0x0;
    *(uint8_t*)0x7fff00200695 = 0x0;
    *(uint8_t*)0x7fff00200694 = 0x0;
    *(uint8_t*)0x7fff00200693 = 0x0;
    *(uint8_t*)0x7fff00200692 = 0x0;
    *(uint8_t*)0x7fff00200691 = 0x0;
    *(uint128_t*)0x7fff00200690 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t224;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002006af = 0x0;
    *(uint8_t*)0x7fff002006ae = 0x0;
    *(uint8_t*)0x7fff002006ad = 0x0;
    *(uint8_t*)0x7fff002006ac = 0x0;
    *(uint8_t*)0x7fff002006ab = 0x0;
    *(uint8_t*)0x7fff002006aa = 0x0;
    *(uint8_t*)0x7fff002006a9 = 0x0;
    *(uint8_t*)0x7fff002006a8 = 0x0;
    *(uint8_t*)0x7fff002006a7 = 0x0;
    *(uint8_t*)0x7fff002006a6 = 0x0;
    *(uint8_t*)0x7fff002006a5 = 0x0;
    *(uint8_t*)0x7fff002006a4 = 0x0;
    *(uint8_t*)0x7fff002006a3 = 0x0;
    *(uint8_t*)0x7fff002006a2 = 0x0;
    *(uint8_t*)0x7fff002006a1 = 0x0;
    *(uint128_t*)0x7fff002006a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002006bf = 0x0;
    *(uint8_t*)0x7fff002006be = 0x0;
    *(uint8_t*)0x7fff002006bd = 0x0;
    *(uint8_t*)0x7fff002006bc = 0x0;
    *(uint8_t*)0x7fff002006bb = 0x0;
    *(uint8_t*)0x7fff002006ba = 0x0;
    *(uint8_t*)0x7fff002006b9 = 0x0;
    *(uint8_t*)0x7fff002006b8 = 0x0;
    *(uint8_t*)0x7fff002006b7 = 0x0;
    *(uint8_t*)0x7fff002006b6 = 0x0;
    *(uint8_t*)0x7fff002006b5 = 0x0;
    *(uint8_t*)0x7fff002006b4 = 0x0;
    *(uint8_t*)0x7fff002006b3 = 0x0;
    *(uint8_t*)0x7fff002006b2 = 0x0;
    *(uint8_t*)0x7fff002006b1 = 0x0;
    *(uint128_t*)0x7fff002006b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002006cf = 0x0;
    *(uint8_t*)0x7fff002006ce = 0x0;
    *(uint8_t*)0x7fff002006cd = 0x0;
    *(uint8_t*)0x7fff002006cc = 0x0;
    *(uint8_t*)0x7fff002006cb = 0x0;
    *(uint8_t*)0x7fff002006ca = 0x0;
    *(uint8_t*)0x7fff002006c9 = 0x0;
    *(uint8_t*)0x7fff002006c8 = 0x0;
    *(uint8_t*)0x7fff002006c7 = 0x0;
    *(uint8_t*)0x7fff002006c6 = 0x0;
    *(uint8_t*)0x7fff002006c5 = 0x0;
    *(uint8_t*)0x7fff002006c4 = 0x0;
    *(uint8_t*)0x7fff002006c3 = 0x0;
    *(uint8_t*)0x7fff002006c2 = 0x0;
    *(uint8_t*)0x7fff002006c1 = 0x0;
    *(uint128_t*)0x7fff002006c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002006df = 0x0;
    *(uint8_t*)0x7fff002006de = 0x0;
    *(uint8_t*)0x7fff002006dd = 0x0;
    *(uint8_t*)0x7fff002006dc = 0x0;
    *(uint8_t*)0x7fff002006db = 0x0;
    *(uint8_t*)0x7fff002006da = 0x0;
    *(uint8_t*)0x7fff002006d9 = 0x0;
    *(uint8_t*)0x7fff002006d8 = 0x0;
    *(uint8_t*)0x7fff002006d7 = 0x0;
    *(uint8_t*)0x7fff002006d6 = 0x0;
    *(uint8_t*)0x7fff002006d5 = 0x0;
    *(uint8_t*)0x7fff002006d4 = 0x0;
    *(uint8_t*)0x7fff002006d3 = 0x0;
    *(uint8_t*)0x7fff002006d2 = 0x0;
    *(uint8_t*)0x7fff002006d1 = 0x0;
    *(uint128_t*)0x7fff002006d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002006ef = 0x0;
    *(uint8_t*)0x7fff002006ee = 0x0;
    *(uint8_t*)0x7fff002006ed = 0x0;
    *(uint8_t*)0x7fff002006ec = 0x0;
    *(uint8_t*)0x7fff002006eb = 0x0;
    *(uint8_t*)0x7fff002006ea = 0x0;
    *(uint8_t*)0x7fff002006e9 = 0x0;
    *(uint8_t*)0x7fff002006e8 = 0x0;
    *(uint8_t*)0x7fff002006e7 = 0x0;
    *(uint8_t*)0x7fff002006e6 = 0x0;
    *(uint8_t*)0x7fff002006e5 = 0x0;
    *(uint8_t*)0x7fff002006e4 = 0x0;
    *(uint8_t*)0x7fff002006e3 = 0x0;
    *(uint8_t*)0x7fff002006e2 = 0x0;
    *(uint8_t*)0x7fff002006e1 = 0x0;
    *(uint128_t*)0x7fff002006e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002006ff = 0x0;
    *(uint8_t*)0x7fff002006fe = 0x0;
    *(uint8_t*)0x7fff002006fd = 0x0;
    *(uint8_t*)0x7fff002006fc = 0x0;
    *(uint8_t*)0x7fff002006fb = 0x0;
    *(uint8_t*)0x7fff002006fa = 0x0;
    *(uint8_t*)0x7fff002006f9 = 0x0;
    *(uint8_t*)0x7fff002006f8 = 0x0;
    *(uint8_t*)0x7fff002006f7 = 0x0;
    *(uint8_t*)0x7fff002006f6 = 0x0;
    *(uint8_t*)0x7fff002006f5 = 0x0;
    *(uint8_t*)0x7fff002006f4 = 0x0;
    *(uint8_t*)0x7fff002006f3 = 0x0;
    *(uint8_t*)0x7fff002006f2 = 0x0;
    *(uint8_t*)0x7fff002006f1 = 0x0;
    *(uint128_t*)0x7fff002006f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020070f = 0x0;
    *(uint8_t*)0x7fff0020070e = 0x0;
    *(uint8_t*)0x7fff0020070d = 0x0;
    *(uint8_t*)0x7fff0020070c = 0x0;
    *(uint8_t*)0x7fff0020070b = 0x0;
    *(uint8_t*)0x7fff0020070a = 0x0;
    *(uint8_t*)0x7fff00200709 = 0x0;
    *(uint8_t*)0x7fff00200708 = 0x0;
    *(uint8_t*)0x7fff00200707 = 0x0;
    *(uint8_t*)0x7fff00200706 = 0x0;
    *(uint8_t*)0x7fff00200705 = 0x0;
    *(uint8_t*)0x7fff00200704 = 0x0;
    *(uint8_t*)0x7fff00200703 = 0x0;
    *(uint8_t*)0x7fff00200702 = 0x0;
    *(uint8_t*)0x7fff00200701 = 0x0;
    *(uint128_t*)0x7fff00200700 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020071f = 0x0;
    *(uint8_t*)0x7fff0020071e = 0x0;
    *(uint8_t*)0x7fff0020071d = 0x0;
    *(uint8_t*)0x7fff0020071c = 0x0;
    *(uint8_t*)0x7fff0020071b = 0x0;
    *(uint8_t*)0x7fff0020071a = 0x0;
    *(uint8_t*)0x7fff00200719 = 0x0;
    *(uint8_t*)0x7fff00200718 = 0x0;
    *(uint8_t*)0x7fff00200717 = 0x0;
    *(uint8_t*)0x7fff00200716 = 0x0;
    *(uint8_t*)0x7fff00200715 = 0x0;
    *(uint8_t*)0x7fff00200714 = 0x0;
    *(uint8_t*)0x7fff00200713 = 0x0;
    *(uint8_t*)0x7fff00200712 = 0x0;
    *(uint8_t*)0x7fff00200711 = 0x0;
    *(uint128_t*)0x7fff00200710 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t225;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020072f = 0x0;
    *(uint8_t*)0x7fff0020072e = 0x0;
    *(uint8_t*)0x7fff0020072d = 0x0;
    *(uint8_t*)0x7fff0020072c = 0x0;
    *(uint8_t*)0x7fff0020072b = 0x0;
    *(uint8_t*)0x7fff0020072a = 0x0;
    *(uint8_t*)0x7fff00200729 = 0x0;
    *(uint8_t*)0x7fff00200728 = 0x0;
    *(uint8_t*)0x7fff00200727 = 0x0;
    *(uint8_t*)0x7fff00200726 = 0x0;
    *(uint8_t*)0x7fff00200725 = 0x0;
    *(uint8_t*)0x7fff00200724 = 0x0;
    *(uint8_t*)0x7fff00200723 = 0x0;
    *(uint8_t*)0x7fff00200722 = 0x0;
    *(uint8_t*)0x7fff00200721 = 0x0;
    *(uint128_t*)0x7fff00200720 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020073f = 0x0;
    *(uint8_t*)0x7fff0020073e = 0x0;
    *(uint8_t*)0x7fff0020073d = 0x0;
    *(uint8_t*)0x7fff0020073c = 0x0;
    *(uint8_t*)0x7fff0020073b = 0x0;
    *(uint8_t*)0x7fff0020073a = 0x0;
    *(uint8_t*)0x7fff00200739 = 0x0;
    *(uint8_t*)0x7fff00200738 = 0x0;
    *(uint8_t*)0x7fff00200737 = 0x0;
    *(uint8_t*)0x7fff00200736 = 0x0;
    *(uint8_t*)0x7fff00200735 = 0x0;
    *(uint8_t*)0x7fff00200734 = 0x0;
    *(uint8_t*)0x7fff00200733 = 0x0;
    *(uint8_t*)0x7fff00200732 = 0x0;
    *(uint8_t*)0x7fff00200731 = 0x0;
    *(uint128_t*)0x7fff00200730 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020074f = 0x0;
    *(uint8_t*)0x7fff0020074e = 0x0;
    *(uint8_t*)0x7fff0020074d = 0x0;
    *(uint8_t*)0x7fff0020074c = 0x0;
    *(uint8_t*)0x7fff0020074b = 0x0;
    *(uint8_t*)0x7fff0020074a = 0x0;
    *(uint8_t*)0x7fff00200749 = 0x0;
    *(uint8_t*)0x7fff00200748 = 0x0;
    *(uint8_t*)0x7fff00200747 = 0x0;
    *(uint8_t*)0x7fff00200746 = 0x0;
    *(uint8_t*)0x7fff00200745 = 0x0;
    *(uint8_t*)0x7fff00200744 = 0x0;
    *(uint8_t*)0x7fff00200743 = 0x0;
    *(uint8_t*)0x7fff00200742 = 0x0;
    *(uint8_t*)0x7fff00200741 = 0x0;
    *(uint128_t*)0x7fff00200740 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020075f = 0x0;
    *(uint8_t*)0x7fff0020075e = 0x0;
    *(uint8_t*)0x7fff0020075d = 0x0;
    *(uint8_t*)0x7fff0020075c = 0x0;
    *(uint8_t*)0x7fff0020075b = 0x0;
    *(uint8_t*)0x7fff0020075a = 0x0;
    *(uint8_t*)0x7fff00200759 = 0x0;
    *(uint8_t*)0x7fff00200758 = 0x0;
    *(uint8_t*)0x7fff00200757 = 0x0;
    *(uint8_t*)0x7fff00200756 = 0x0;
    *(uint8_t*)0x7fff00200755 = 0x0;
    *(uint8_t*)0x7fff00200754 = 0x0;
    *(uint8_t*)0x7fff00200753 = 0x0;
    *(uint8_t*)0x7fff00200752 = 0x0;
    *(uint8_t*)0x7fff00200751 = 0x0;
    *(uint128_t*)0x7fff00200750 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020076f = 0x0;
    *(uint8_t*)0x7fff0020076e = 0x0;
    *(uint8_t*)0x7fff0020076d = 0x0;
    *(uint8_t*)0x7fff0020076c = 0x0;
    *(uint8_t*)0x7fff0020076b = 0x0;
    *(uint8_t*)0x7fff0020076a = 0x0;
    *(uint8_t*)0x7fff00200769 = 0x0;
    *(uint8_t*)0x7fff00200768 = 0x0;
    *(uint8_t*)0x7fff00200767 = 0x0;
    *(uint8_t*)0x7fff00200766 = 0x0;
    *(uint8_t*)0x7fff00200765 = 0x0;
    *(uint8_t*)0x7fff00200764 = 0x0;
    *(uint8_t*)0x7fff00200763 = 0x0;
    *(uint8_t*)0x7fff00200762 = 0x0;
    *(uint8_t*)0x7fff00200761 = 0x0;
    *(uint128_t*)0x7fff00200760 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020077f = 0x0;
    *(uint8_t*)0x7fff0020077e = 0x0;
    *(uint8_t*)0x7fff0020077d = 0x0;
    *(uint8_t*)0x7fff0020077c = 0x0;
    *(uint8_t*)0x7fff0020077b = 0x0;
    *(uint8_t*)0x7fff0020077a = 0x0;
    *(uint8_t*)0x7fff00200779 = 0x0;
    *(uint8_t*)0x7fff00200778 = 0x0;
    *(uint8_t*)0x7fff00200777 = 0x0;
    *(uint8_t*)0x7fff00200776 = 0x0;
    *(uint8_t*)0x7fff00200775 = 0x0;
    *(uint8_t*)0x7fff00200774 = 0x0;
    *(uint8_t*)0x7fff00200773 = 0x0;
    *(uint8_t*)0x7fff00200772 = 0x0;
    *(uint8_t*)0x7fff00200771 = 0x0;
    *(uint128_t*)0x7fff00200770 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020078f = 0x0;
    *(uint8_t*)0x7fff0020078e = 0x0;
    *(uint8_t*)0x7fff0020078d = 0x0;
    *(uint8_t*)0x7fff0020078c = 0x0;
    *(uint8_t*)0x7fff0020078b = 0x0;
    *(uint8_t*)0x7fff0020078a = 0x0;
    *(uint8_t*)0x7fff00200789 = 0x0;
    *(uint8_t*)0x7fff00200788 = 0x0;
    *(uint8_t*)0x7fff00200787 = 0x0;
    *(uint8_t*)0x7fff00200786 = 0x0;
    *(uint8_t*)0x7fff00200785 = 0x0;
    *(uint8_t*)0x7fff00200784 = 0x0;
    *(uint8_t*)0x7fff00200783 = 0x0;
    *(uint8_t*)0x7fff00200782 = 0x0;
    *(uint8_t*)0x7fff00200781 = 0x0;
    *(uint128_t*)0x7fff00200780 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020079f = 0x0;
    *(uint8_t*)0x7fff0020079e = 0x0;
    *(uint8_t*)0x7fff0020079d = 0x0;
    *(uint8_t*)0x7fff0020079c = 0x0;
    *(uint8_t*)0x7fff0020079b = 0x0;
    *(uint8_t*)0x7fff0020079a = 0x0;
    *(uint8_t*)0x7fff00200799 = 0x0;
    *(uint8_t*)0x7fff00200798 = 0x0;
    *(uint8_t*)0x7fff00200797 = 0x0;
    *(uint8_t*)0x7fff00200796 = 0x0;
    *(uint8_t*)0x7fff00200795 = 0x0;
    *(uint8_t*)0x7fff00200794 = 0x0;
    *(uint8_t*)0x7fff00200793 = 0x0;
    *(uint8_t*)0x7fff00200792 = 0x0;
    *(uint8_t*)0x7fff00200791 = 0x0;
    *(uint128_t*)0x7fff00200790 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t226;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002007af = 0x0;
    *(uint8_t*)0x7fff002007ae = 0x0;
    *(uint8_t*)0x7fff002007ad = 0x0;
    *(uint8_t*)0x7fff002007ac = 0x0;
    *(uint8_t*)0x7fff002007ab = 0x0;
    *(uint8_t*)0x7fff002007aa = 0x0;
    *(uint8_t*)0x7fff002007a9 = 0x0;
    *(uint8_t*)0x7fff002007a8 = 0x0;
    *(uint8_t*)0x7fff002007a7 = 0x0;
    *(uint8_t*)0x7fff002007a6 = 0x0;
    *(uint8_t*)0x7fff002007a5 = 0x0;
    *(uint8_t*)0x7fff002007a4 = 0x0;
    *(uint8_t*)0x7fff002007a3 = 0x0;
    *(uint8_t*)0x7fff002007a2 = 0x0;
    *(uint8_t*)0x7fff002007a1 = 0x0;
    *(uint128_t*)0x7fff002007a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002007bf = 0x0;
    *(uint8_t*)0x7fff002007be = 0x0;
    *(uint8_t*)0x7fff002007bd = 0x0;
    *(uint8_t*)0x7fff002007bc = 0x0;
    *(uint8_t*)0x7fff002007bb = 0x0;
    *(uint8_t*)0x7fff002007ba = 0x0;
    *(uint8_t*)0x7fff002007b9 = 0x0;
    *(uint8_t*)0x7fff002007b8 = 0x0;
    *(uint8_t*)0x7fff002007b7 = 0x0;
    *(uint8_t*)0x7fff002007b6 = 0x0;
    *(uint8_t*)0x7fff002007b5 = 0x0;
    *(uint8_t*)0x7fff002007b4 = 0x0;
    *(uint8_t*)0x7fff002007b3 = 0x0;
    *(uint8_t*)0x7fff002007b2 = 0x0;
    *(uint8_t*)0x7fff002007b1 = 0x0;
    *(uint128_t*)0x7fff002007b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002007cf = 0x0;
    *(uint8_t*)0x7fff002007ce = 0x0;
    *(uint8_t*)0x7fff002007cd = 0x0;
    *(uint8_t*)0x7fff002007cc = 0x0;
    *(uint8_t*)0x7fff002007cb = 0x0;
    *(uint8_t*)0x7fff002007ca = 0x0;
    *(uint8_t*)0x7fff002007c9 = 0x0;
    *(uint8_t*)0x7fff002007c8 = 0x0;
    *(uint8_t*)0x7fff002007c7 = 0x0;
    *(uint8_t*)0x7fff002007c6 = 0x0;
    *(uint8_t*)0x7fff002007c5 = 0x0;
    *(uint8_t*)0x7fff002007c4 = 0x0;
    *(uint8_t*)0x7fff002007c3 = 0x0;
    *(uint8_t*)0x7fff002007c2 = 0x0;
    *(uint8_t*)0x7fff002007c1 = 0x0;
    *(uint128_t*)0x7fff002007c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002007df = 0x0;
    *(uint8_t*)0x7fff002007de = 0x0;
    *(uint8_t*)0x7fff002007dd = 0x0;
    *(uint8_t*)0x7fff002007dc = 0x0;
    *(uint8_t*)0x7fff002007db = 0x0;
    *(uint8_t*)0x7fff002007da = 0x0;
    *(uint8_t*)0x7fff002007d9 = 0x0;
    *(uint8_t*)0x7fff002007d8 = 0x0;
    *(uint8_t*)0x7fff002007d7 = 0x0;
    *(uint8_t*)0x7fff002007d6 = 0x0;
    *(uint8_t*)0x7fff002007d5 = 0x0;
    *(uint8_t*)0x7fff002007d4 = 0x0;
    *(uint8_t*)0x7fff002007d3 = 0x0;
    *(uint8_t*)0x7fff002007d2 = 0x0;
    *(uint8_t*)0x7fff002007d1 = 0x0;
    *(uint128_t*)0x7fff002007d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002007ef = 0x0;
    *(uint8_t*)0x7fff002007ee = 0x0;
    *(uint8_t*)0x7fff002007ed = 0x0;
    *(uint8_t*)0x7fff002007ec = 0x0;
    *(uint8_t*)0x7fff002007eb = 0x0;
    *(uint8_t*)0x7fff002007ea = 0x0;
    *(uint8_t*)0x7fff002007e9 = 0x0;
    *(uint8_t*)0x7fff002007e8 = 0x0;
    *(uint8_t*)0x7fff002007e7 = 0x0;
    *(uint8_t*)0x7fff002007e6 = 0x0;
    *(uint8_t*)0x7fff002007e5 = 0x0;
    *(uint8_t*)0x7fff002007e4 = 0x0;
    *(uint8_t*)0x7fff002007e3 = 0x0;
    *(uint8_t*)0x7fff002007e2 = 0x0;
    *(uint8_t*)0x7fff002007e1 = 0x0;
    *(uint128_t*)0x7fff002007e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002007ff = 0x0;
    *(uint8_t*)0x7fff002007fe = 0x0;
    *(uint8_t*)0x7fff002007fd = 0x0;
    *(uint8_t*)0x7fff002007fc = 0x0;
    *(uint8_t*)0x7fff002007fb = 0x0;
    *(uint8_t*)0x7fff002007fa = 0x0;
    *(uint8_t*)0x7fff002007f9 = 0x0;
    *(uint8_t*)0x7fff002007f8 = 0x0;
    *(uint8_t*)0x7fff002007f7 = 0x0;
    *(uint8_t*)0x7fff002007f6 = 0x0;
    *(uint8_t*)0x7fff002007f5 = 0x0;
    *(uint8_t*)0x7fff002007f4 = 0x0;
    *(uint8_t*)0x7fff002007f3 = 0x0;
    *(uint8_t*)0x7fff002007f2 = 0x0;
    *(uint8_t*)0x7fff002007f1 = 0x0;
    *(uint128_t*)0x7fff002007f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020080f = 0x0;
    *(uint8_t*)0x7fff0020080e = 0x0;
    *(uint8_t*)0x7fff0020080d = 0x0;
    *(uint8_t*)0x7fff0020080c = 0x0;
    *(uint8_t*)0x7fff0020080b = 0x0;
    *(uint8_t*)0x7fff0020080a = 0x0;
    *(uint8_t*)0x7fff00200809 = 0x0;
    *(uint8_t*)0x7fff00200808 = 0x0;
    *(uint8_t*)0x7fff00200807 = 0x0;
    *(uint8_t*)0x7fff00200806 = 0x0;
    *(uint8_t*)0x7fff00200805 = 0x0;
    *(uint8_t*)0x7fff00200804 = 0x0;
    *(uint8_t*)0x7fff00200803 = 0x0;
    *(uint8_t*)0x7fff00200802 = 0x0;
    *(uint8_t*)0x7fff00200801 = 0x0;
    *(uint128_t*)0x7fff00200800 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020081f = 0x0;
    *(uint8_t*)0x7fff0020081e = 0x0;
    *(uint8_t*)0x7fff0020081d = 0x0;
    *(uint8_t*)0x7fff0020081c = 0x0;
    *(uint8_t*)0x7fff0020081b = 0x0;
    *(uint8_t*)0x7fff0020081a = 0x0;
    *(uint8_t*)0x7fff00200819 = 0x0;
    *(uint8_t*)0x7fff00200818 = 0x0;
    *(uint8_t*)0x7fff00200817 = 0x0;
    *(uint8_t*)0x7fff00200816 = 0x0;
    *(uint8_t*)0x7fff00200815 = 0x0;
    *(uint8_t*)0x7fff00200814 = 0x0;
    *(uint8_t*)0x7fff00200813 = 0x0;
    *(uint8_t*)0x7fff00200812 = 0x0;
    *(uint8_t*)0x7fff00200811 = 0x0;
    *(uint128_t*)0x7fff00200810 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t227;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020082f = 0x0;
    *(uint8_t*)0x7fff0020082e = 0x0;
    *(uint8_t*)0x7fff0020082d = 0x0;
    *(uint8_t*)0x7fff0020082c = 0x0;
    *(uint8_t*)0x7fff0020082b = 0x0;
    *(uint8_t*)0x7fff0020082a = 0x0;
    *(uint8_t*)0x7fff00200829 = 0x0;
    *(uint8_t*)0x7fff00200828 = 0x0;
    *(uint8_t*)0x7fff00200827 = 0x0;
    *(uint8_t*)0x7fff00200826 = 0x0;
    *(uint8_t*)0x7fff00200825 = 0x0;
    *(uint8_t*)0x7fff00200824 = 0x0;
    *(uint8_t*)0x7fff00200823 = 0x0;
    *(uint8_t*)0x7fff00200822 = 0x0;
    *(uint8_t*)0x7fff00200821 = 0x0;
    *(uint128_t*)0x7fff00200820 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020083f = 0x0;
    *(uint8_t*)0x7fff0020083e = 0x0;
    *(uint8_t*)0x7fff0020083d = 0x0;
    *(uint8_t*)0x7fff0020083c = 0x0;
    *(uint8_t*)0x7fff0020083b = 0x0;
    *(uint8_t*)0x7fff0020083a = 0x0;
    *(uint8_t*)0x7fff00200839 = 0x0;
    *(uint8_t*)0x7fff00200838 = 0x0;
    *(uint8_t*)0x7fff00200837 = 0x0;
    *(uint8_t*)0x7fff00200836 = 0x0;
    *(uint8_t*)0x7fff00200835 = 0x0;
    *(uint8_t*)0x7fff00200834 = 0x0;
    *(uint8_t*)0x7fff00200833 = 0x0;
    *(uint8_t*)0x7fff00200832 = 0x0;
    *(uint8_t*)0x7fff00200831 = 0x0;
    *(uint128_t*)0x7fff00200830 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020084f = 0x0;
    *(uint8_t*)0x7fff0020084e = 0x0;
    *(uint8_t*)0x7fff0020084d = 0x0;
    *(uint8_t*)0x7fff0020084c = 0x0;
    *(uint8_t*)0x7fff0020084b = 0x0;
    *(uint8_t*)0x7fff0020084a = 0x0;
    *(uint8_t*)0x7fff00200849 = 0x0;
    *(uint8_t*)0x7fff00200848 = 0x0;
    *(uint8_t*)0x7fff00200847 = 0x0;
    *(uint8_t*)0x7fff00200846 = 0x0;
    *(uint8_t*)0x7fff00200845 = 0x0;
    *(uint8_t*)0x7fff00200844 = 0x0;
    *(uint8_t*)0x7fff00200843 = 0x0;
    *(uint8_t*)0x7fff00200842 = 0x0;
    *(uint8_t*)0x7fff00200841 = 0x0;
    *(uint128_t*)0x7fff00200840 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020085f = 0x0;
    *(uint8_t*)0x7fff0020085e = 0x0;
    *(uint8_t*)0x7fff0020085d = 0x0;
    *(uint8_t*)0x7fff0020085c = 0x0;
    *(uint8_t*)0x7fff0020085b = 0x0;
    *(uint8_t*)0x7fff0020085a = 0x0;
    *(uint8_t*)0x7fff00200859 = 0x0;
    *(uint8_t*)0x7fff00200858 = 0x0;
    *(uint8_t*)0x7fff00200857 = 0x0;
    *(uint8_t*)0x7fff00200856 = 0x0;
    *(uint8_t*)0x7fff00200855 = 0x0;
    *(uint8_t*)0x7fff00200854 = 0x0;
    *(uint8_t*)0x7fff00200853 = 0x0;
    *(uint8_t*)0x7fff00200852 = 0x0;
    *(uint8_t*)0x7fff00200851 = 0x0;
    *(uint128_t*)0x7fff00200850 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020086f = 0x0;
    *(uint8_t*)0x7fff0020086e = 0x0;
    *(uint8_t*)0x7fff0020086d = 0x0;
    *(uint8_t*)0x7fff0020086c = 0x0;
    *(uint8_t*)0x7fff0020086b = 0x0;
    *(uint8_t*)0x7fff0020086a = 0x0;
    *(uint8_t*)0x7fff00200869 = 0x0;
    *(uint8_t*)0x7fff00200868 = 0x0;
    *(uint8_t*)0x7fff00200867 = 0x0;
    *(uint8_t*)0x7fff00200866 = 0x0;
    *(uint8_t*)0x7fff00200865 = 0x0;
    *(uint8_t*)0x7fff00200864 = 0x0;
    *(uint8_t*)0x7fff00200863 = 0x0;
    *(uint8_t*)0x7fff00200862 = 0x0;
    *(uint8_t*)0x7fff00200861 = 0x0;
    *(uint128_t*)0x7fff00200860 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020087f = 0x0;
    *(uint8_t*)0x7fff0020087e = 0x0;
    *(uint8_t*)0x7fff0020087d = 0x0;
    *(uint8_t*)0x7fff0020087c = 0x0;
    *(uint8_t*)0x7fff0020087b = 0x0;
    *(uint8_t*)0x7fff0020087a = 0x0;
    *(uint8_t*)0x7fff00200879 = 0x0;
    *(uint8_t*)0x7fff00200878 = 0x0;
    *(uint8_t*)0x7fff00200877 = 0x0;
    *(uint8_t*)0x7fff00200876 = 0x0;
    *(uint8_t*)0x7fff00200875 = 0x0;
    *(uint8_t*)0x7fff00200874 = 0x0;
    *(uint8_t*)0x7fff00200873 = 0x0;
    *(uint8_t*)0x7fff00200872 = 0x0;
    *(uint8_t*)0x7fff00200871 = 0x0;
    *(uint128_t*)0x7fff00200870 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020088f = 0x0;
    *(uint8_t*)0x7fff0020088e = 0x0;
    *(uint8_t*)0x7fff0020088d = 0x0;
    *(uint8_t*)0x7fff0020088c = 0x0;
    *(uint8_t*)0x7fff0020088b = 0x0;
    *(uint8_t*)0x7fff0020088a = 0x0;
    *(uint8_t*)0x7fff00200889 = 0x0;
    *(uint8_t*)0x7fff00200888 = 0x0;
    *(uint8_t*)0x7fff00200887 = 0x0;
    *(uint8_t*)0x7fff00200886 = 0x0;
    *(uint8_t*)0x7fff00200885 = 0x0;
    *(uint8_t*)0x7fff00200884 = 0x0;
    *(uint8_t*)0x7fff00200883 = 0x0;
    *(uint8_t*)0x7fff00200882 = 0x0;
    *(uint8_t*)0x7fff00200881 = 0x0;
    *(uint128_t*)0x7fff00200880 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020089f = 0x0;
    *(uint8_t*)0x7fff0020089e = 0x0;
    *(uint8_t*)0x7fff0020089d = 0x0;
    *(uint8_t*)0x7fff0020089c = 0x0;
    *(uint8_t*)0x7fff0020089b = 0x0;
    *(uint8_t*)0x7fff0020089a = 0x0;
    *(uint8_t*)0x7fff00200899 = 0x0;
    *(uint8_t*)0x7fff00200898 = 0x0;
    *(uint8_t*)0x7fff00200897 = 0x0;
    *(uint8_t*)0x7fff00200896 = 0x0;
    *(uint8_t*)0x7fff00200895 = 0x0;
    *(uint8_t*)0x7fff00200894 = 0x0;
    *(uint8_t*)0x7fff00200893 = 0x0;
    *(uint8_t*)0x7fff00200892 = 0x0;
    *(uint8_t*)0x7fff00200891 = 0x0;
    *(uint128_t*)0x7fff00200890 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t228;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002008af = 0x0;
    *(uint8_t*)0x7fff002008ae = 0x0;
    *(uint8_t*)0x7fff002008ad = 0x0;
    *(uint8_t*)0x7fff002008ac = 0x0;
    *(uint8_t*)0x7fff002008ab = 0x0;
    *(uint8_t*)0x7fff002008aa = 0x0;
    *(uint8_t*)0x7fff002008a9 = 0x0;
    *(uint8_t*)0x7fff002008a8 = 0x0;
    *(uint8_t*)0x7fff002008a7 = 0x0;
    *(uint8_t*)0x7fff002008a6 = 0x0;
    *(uint8_t*)0x7fff002008a5 = 0x0;
    *(uint8_t*)0x7fff002008a4 = 0x0;
    *(uint8_t*)0x7fff002008a3 = 0x0;
    *(uint8_t*)0x7fff002008a2 = 0x0;
    *(uint8_t*)0x7fff002008a1 = 0x0;
    *(uint128_t*)0x7fff002008a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002008bf = 0x0;
    *(uint8_t*)0x7fff002008be = 0x0;
    *(uint8_t*)0x7fff002008bd = 0x0;
    *(uint8_t*)0x7fff002008bc = 0x0;
    *(uint8_t*)0x7fff002008bb = 0x0;
    *(uint8_t*)0x7fff002008ba = 0x0;
    *(uint8_t*)0x7fff002008b9 = 0x0;
    *(uint8_t*)0x7fff002008b8 = 0x0;
    *(uint8_t*)0x7fff002008b7 = 0x0;
    *(uint8_t*)0x7fff002008b6 = 0x0;
    *(uint8_t*)0x7fff002008b5 = 0x0;
    *(uint8_t*)0x7fff002008b4 = 0x0;
    *(uint8_t*)0x7fff002008b3 = 0x0;
    *(uint8_t*)0x7fff002008b2 = 0x0;
    *(uint8_t*)0x7fff002008b1 = 0x0;
    *(uint128_t*)0x7fff002008b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002008cf = 0x0;
    *(uint8_t*)0x7fff002008ce = 0x0;
    *(uint8_t*)0x7fff002008cd = 0x0;
    *(uint8_t*)0x7fff002008cc = 0x0;
    *(uint8_t*)0x7fff002008cb = 0x0;
    *(uint8_t*)0x7fff002008ca = 0x0;
    *(uint8_t*)0x7fff002008c9 = 0x0;
    *(uint8_t*)0x7fff002008c8 = 0x0;
    *(uint8_t*)0x7fff002008c7 = 0x0;
    *(uint8_t*)0x7fff002008c6 = 0x0;
    *(uint8_t*)0x7fff002008c5 = 0x0;
    *(uint8_t*)0x7fff002008c4 = 0x0;
    *(uint8_t*)0x7fff002008c3 = 0x0;
    *(uint8_t*)0x7fff002008c2 = 0x0;
    *(uint8_t*)0x7fff002008c1 = 0x0;
    *(uint128_t*)0x7fff002008c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002008df = 0x0;
    *(uint8_t*)0x7fff002008de = 0x0;
    *(uint8_t*)0x7fff002008dd = 0x0;
    *(uint8_t*)0x7fff002008dc = 0x0;
    *(uint8_t*)0x7fff002008db = 0x0;
    *(uint8_t*)0x7fff002008da = 0x0;
    *(uint8_t*)0x7fff002008d9 = 0x0;
    *(uint8_t*)0x7fff002008d8 = 0x0;
    *(uint8_t*)0x7fff002008d7 = 0x0;
    *(uint8_t*)0x7fff002008d6 = 0x0;
    *(uint8_t*)0x7fff002008d5 = 0x0;
    *(uint8_t*)0x7fff002008d4 = 0x0;
    *(uint8_t*)0x7fff002008d3 = 0x0;
    *(uint8_t*)0x7fff002008d2 = 0x0;
    *(uint8_t*)0x7fff002008d1 = 0x0;
    *(uint128_t*)0x7fff002008d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002008ef = 0x0;
    *(uint8_t*)0x7fff002008ee = 0x0;
    *(uint8_t*)0x7fff002008ed = 0x0;
    *(uint8_t*)0x7fff002008ec = 0x0;
    *(uint8_t*)0x7fff002008eb = 0x0;
    *(uint8_t*)0x7fff002008ea = 0x0;
    *(uint8_t*)0x7fff002008e9 = 0x0;
    *(uint8_t*)0x7fff002008e8 = 0x0;
    *(uint8_t*)0x7fff002008e7 = 0x0;
    *(uint8_t*)0x7fff002008e6 = 0x0;
    *(uint8_t*)0x7fff002008e5 = 0x0;
    *(uint8_t*)0x7fff002008e4 = 0x0;
    *(uint8_t*)0x7fff002008e3 = 0x0;
    *(uint8_t*)0x7fff002008e2 = 0x0;
    *(uint8_t*)0x7fff002008e1 = 0x0;
    *(uint128_t*)0x7fff002008e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002008ff = 0x0;
    *(uint8_t*)0x7fff002008fe = 0x0;
    *(uint8_t*)0x7fff002008fd = 0x0;
    *(uint8_t*)0x7fff002008fc = 0x0;
    *(uint8_t*)0x7fff002008fb = 0x0;
    *(uint8_t*)0x7fff002008fa = 0x0;
    *(uint8_t*)0x7fff002008f9 = 0x0;
    *(uint8_t*)0x7fff002008f8 = 0x0;
    *(uint8_t*)0x7fff002008f7 = 0x0;
    *(uint8_t*)0x7fff002008f6 = 0x0;
    *(uint8_t*)0x7fff002008f5 = 0x0;
    *(uint8_t*)0x7fff002008f4 = 0x0;
    *(uint8_t*)0x7fff002008f3 = 0x0;
    *(uint8_t*)0x7fff002008f2 = 0x0;
    *(uint8_t*)0x7fff002008f1 = 0x0;
    *(uint128_t*)0x7fff002008f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020090f = 0x0;
    *(uint8_t*)0x7fff0020090e = 0x0;
    *(uint8_t*)0x7fff0020090d = 0x0;
    *(uint8_t*)0x7fff0020090c = 0x0;
    *(uint8_t*)0x7fff0020090b = 0x0;
    *(uint8_t*)0x7fff0020090a = 0x0;
    *(uint8_t*)0x7fff00200909 = 0x0;
    *(uint8_t*)0x7fff00200908 = 0x0;
    *(uint8_t*)0x7fff00200907 = 0x0;
    *(uint8_t*)0x7fff00200906 = 0x0;
    *(uint8_t*)0x7fff00200905 = 0x0;
    *(uint8_t*)0x7fff00200904 = 0x0;
    *(uint8_t*)0x7fff00200903 = 0x0;
    *(uint8_t*)0x7fff00200902 = 0x0;
    *(uint8_t*)0x7fff00200901 = 0x0;
    *(uint128_t*)0x7fff00200900 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020091f = 0x0;
    *(uint8_t*)0x7fff0020091e = 0x0;
    *(uint8_t*)0x7fff0020091d = 0x0;
    *(uint8_t*)0x7fff0020091c = 0x0;
    *(uint8_t*)0x7fff0020091b = 0x0;
    *(uint8_t*)0x7fff0020091a = 0x0;
    *(uint8_t*)0x7fff00200919 = 0x0;
    *(uint8_t*)0x7fff00200918 = 0x0;
    *(uint8_t*)0x7fff00200917 = 0x0;
    *(uint8_t*)0x7fff00200916 = 0x0;
    *(uint8_t*)0x7fff00200915 = 0x0;
    *(uint8_t*)0x7fff00200914 = 0x0;
    *(uint8_t*)0x7fff00200913 = 0x0;
    *(uint8_t*)0x7fff00200912 = 0x0;
    *(uint8_t*)0x7fff00200911 = 0x0;
    *(uint128_t*)0x7fff00200910 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t229;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020092f = 0x0;
    *(uint8_t*)0x7fff0020092e = 0x0;
    *(uint8_t*)0x7fff0020092d = 0x0;
    *(uint8_t*)0x7fff0020092c = 0x0;
    *(uint8_t*)0x7fff0020092b = 0x0;
    *(uint8_t*)0x7fff0020092a = 0x0;
    *(uint8_t*)0x7fff00200929 = 0x0;
    *(uint8_t*)0x7fff00200928 = 0x0;
    *(uint8_t*)0x7fff00200927 = 0x0;
    *(uint8_t*)0x7fff00200926 = 0x0;
    *(uint8_t*)0x7fff00200925 = 0x0;
    *(uint8_t*)0x7fff00200924 = 0x0;
    *(uint8_t*)0x7fff00200923 = 0x0;
    *(uint8_t*)0x7fff00200922 = 0x0;
    *(uint8_t*)0x7fff00200921 = 0x0;
    *(uint128_t*)0x7fff00200920 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020093f = 0x0;
    *(uint8_t*)0x7fff0020093e = 0x0;
    *(uint8_t*)0x7fff0020093d = 0x0;
    *(uint8_t*)0x7fff0020093c = 0x0;
    *(uint8_t*)0x7fff0020093b = 0x0;
    *(uint8_t*)0x7fff0020093a = 0x0;
    *(uint8_t*)0x7fff00200939 = 0x0;
    *(uint8_t*)0x7fff00200938 = 0x0;
    *(uint8_t*)0x7fff00200937 = 0x0;
    *(uint8_t*)0x7fff00200936 = 0x0;
    *(uint8_t*)0x7fff00200935 = 0x0;
    *(uint8_t*)0x7fff00200934 = 0x0;
    *(uint8_t*)0x7fff00200933 = 0x0;
    *(uint8_t*)0x7fff00200932 = 0x0;
    *(uint8_t*)0x7fff00200931 = 0x0;
    *(uint128_t*)0x7fff00200930 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020094f = 0x0;
    *(uint8_t*)0x7fff0020094e = 0x0;
    *(uint8_t*)0x7fff0020094d = 0x0;
    *(uint8_t*)0x7fff0020094c = 0x0;
    *(uint8_t*)0x7fff0020094b = 0x0;
    *(uint8_t*)0x7fff0020094a = 0x0;
    *(uint8_t*)0x7fff00200949 = 0x0;
    *(uint8_t*)0x7fff00200948 = 0x0;
    *(uint8_t*)0x7fff00200947 = 0x0;
    *(uint8_t*)0x7fff00200946 = 0x0;
    *(uint8_t*)0x7fff00200945 = 0x0;
    *(uint8_t*)0x7fff00200944 = 0x0;
    *(uint8_t*)0x7fff00200943 = 0x0;
    *(uint8_t*)0x7fff00200942 = 0x0;
    *(uint8_t*)0x7fff00200941 = 0x0;
    *(uint128_t*)0x7fff00200940 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020095f = 0x0;
    *(uint8_t*)0x7fff0020095e = 0x0;
    *(uint8_t*)0x7fff0020095d = 0x0;
    *(uint8_t*)0x7fff0020095c = 0x0;
    *(uint8_t*)0x7fff0020095b = 0x0;
    *(uint8_t*)0x7fff0020095a = 0x0;
    *(uint8_t*)0x7fff00200959 = 0x0;
    *(uint8_t*)0x7fff00200958 = 0x0;
    *(uint8_t*)0x7fff00200957 = 0x0;
    *(uint8_t*)0x7fff00200956 = 0x0;
    *(uint8_t*)0x7fff00200955 = 0x0;
    *(uint8_t*)0x7fff00200954 = 0x0;
    *(uint8_t*)0x7fff00200953 = 0x0;
    *(uint8_t*)0x7fff00200952 = 0x0;
    *(uint8_t*)0x7fff00200951 = 0x0;
    *(uint128_t*)0x7fff00200950 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020096f = 0x0;
    *(uint8_t*)0x7fff0020096e = 0x0;
    *(uint8_t*)0x7fff0020096d = 0x0;
    *(uint8_t*)0x7fff0020096c = 0x0;
    *(uint8_t*)0x7fff0020096b = 0x0;
    *(uint8_t*)0x7fff0020096a = 0x0;
    *(uint8_t*)0x7fff00200969 = 0x0;
    *(uint8_t*)0x7fff00200968 = 0x0;
    *(uint8_t*)0x7fff00200967 = 0x0;
    *(uint8_t*)0x7fff00200966 = 0x0;
    *(uint8_t*)0x7fff00200965 = 0x0;
    *(uint8_t*)0x7fff00200964 = 0x0;
    *(uint8_t*)0x7fff00200963 = 0x0;
    *(uint8_t*)0x7fff00200962 = 0x0;
    *(uint8_t*)0x7fff00200961 = 0x0;
    *(uint128_t*)0x7fff00200960 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020097f = 0x0;
    *(uint8_t*)0x7fff0020097e = 0x0;
    *(uint8_t*)0x7fff0020097d = 0x0;
    *(uint8_t*)0x7fff0020097c = 0x0;
    *(uint8_t*)0x7fff0020097b = 0x0;
    *(uint8_t*)0x7fff0020097a = 0x0;
    *(uint8_t*)0x7fff00200979 = 0x0;
    *(uint8_t*)0x7fff00200978 = 0x0;
    *(uint8_t*)0x7fff00200977 = 0x0;
    *(uint8_t*)0x7fff00200976 = 0x0;
    *(uint8_t*)0x7fff00200975 = 0x0;
    *(uint8_t*)0x7fff00200974 = 0x0;
    *(uint8_t*)0x7fff00200973 = 0x0;
    *(uint8_t*)0x7fff00200972 = 0x0;
    *(uint8_t*)0x7fff00200971 = 0x0;
    *(uint128_t*)0x7fff00200970 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020098f = 0x0;
    *(uint8_t*)0x7fff0020098e = 0x0;
    *(uint8_t*)0x7fff0020098d = 0x0;
    *(uint8_t*)0x7fff0020098c = 0x0;
    *(uint8_t*)0x7fff0020098b = 0x0;
    *(uint8_t*)0x7fff0020098a = 0x0;
    *(uint8_t*)0x7fff00200989 = 0x0;
    *(uint8_t*)0x7fff00200988 = 0x0;
    *(uint8_t*)0x7fff00200987 = 0x0;
    *(uint8_t*)0x7fff00200986 = 0x0;
    *(uint8_t*)0x7fff00200985 = 0x0;
    *(uint8_t*)0x7fff00200984 = 0x0;
    *(uint8_t*)0x7fff00200983 = 0x0;
    *(uint8_t*)0x7fff00200982 = 0x0;
    *(uint8_t*)0x7fff00200981 = 0x0;
    *(uint128_t*)0x7fff00200980 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020099f = 0x0;
    *(uint8_t*)0x7fff0020099e = 0x0;
    *(uint8_t*)0x7fff0020099d = 0x0;
    *(uint8_t*)0x7fff0020099c = 0x0;
    *(uint8_t*)0x7fff0020099b = 0x0;
    *(uint8_t*)0x7fff0020099a = 0x0;
    *(uint8_t*)0x7fff00200999 = 0x0;
    *(uint8_t*)0x7fff00200998 = 0x0;
    *(uint8_t*)0x7fff00200997 = 0x0;
    *(uint8_t*)0x7fff00200996 = 0x0;
    *(uint8_t*)0x7fff00200995 = 0x0;
    *(uint8_t*)0x7fff00200994 = 0x0;
    *(uint8_t*)0x7fff00200993 = 0x0;
    *(uint8_t*)0x7fff00200992 = 0x0;
    *(uint8_t*)0x7fff00200991 = 0x0;
    *(uint128_t*)0x7fff00200990 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t230;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002009af = 0x0;
    *(uint8_t*)0x7fff002009ae = 0x0;
    *(uint8_t*)0x7fff002009ad = 0x0;
    *(uint8_t*)0x7fff002009ac = 0x0;
    *(uint8_t*)0x7fff002009ab = 0x0;
    *(uint8_t*)0x7fff002009aa = 0x0;
    *(uint8_t*)0x7fff002009a9 = 0x0;
    *(uint8_t*)0x7fff002009a8 = 0x0;
    *(uint8_t*)0x7fff002009a7 = 0x0;
    *(uint8_t*)0x7fff002009a6 = 0x0;
    *(uint8_t*)0x7fff002009a5 = 0x0;
    *(uint8_t*)0x7fff002009a4 = 0x0;
    *(uint8_t*)0x7fff002009a3 = 0x0;
    *(uint8_t*)0x7fff002009a2 = 0x0;
    *(uint8_t*)0x7fff002009a1 = 0x0;
    *(uint128_t*)0x7fff002009a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002009bf = 0x0;
    *(uint8_t*)0x7fff002009be = 0x0;
    *(uint8_t*)0x7fff002009bd = 0x0;
    *(uint8_t*)0x7fff002009bc = 0x0;
    *(uint8_t*)0x7fff002009bb = 0x0;
    *(uint8_t*)0x7fff002009ba = 0x0;
    *(uint8_t*)0x7fff002009b9 = 0x0;
    *(uint8_t*)0x7fff002009b8 = 0x0;
    *(uint8_t*)0x7fff002009b7 = 0x0;
    *(uint8_t*)0x7fff002009b6 = 0x0;
    *(uint8_t*)0x7fff002009b5 = 0x0;
    *(uint8_t*)0x7fff002009b4 = 0x0;
    *(uint8_t*)0x7fff002009b3 = 0x0;
    *(uint8_t*)0x7fff002009b2 = 0x0;
    *(uint8_t*)0x7fff002009b1 = 0x0;
    *(uint128_t*)0x7fff002009b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002009cf = 0x0;
    *(uint8_t*)0x7fff002009ce = 0x0;
    *(uint8_t*)0x7fff002009cd = 0x0;
    *(uint8_t*)0x7fff002009cc = 0x0;
    *(uint8_t*)0x7fff002009cb = 0x0;
    *(uint8_t*)0x7fff002009ca = 0x0;
    *(uint8_t*)0x7fff002009c9 = 0x0;
    *(uint8_t*)0x7fff002009c8 = 0x0;
    *(uint8_t*)0x7fff002009c7 = 0x0;
    *(uint8_t*)0x7fff002009c6 = 0x0;
    *(uint8_t*)0x7fff002009c5 = 0x0;
    *(uint8_t*)0x7fff002009c4 = 0x0;
    *(uint8_t*)0x7fff002009c3 = 0x0;
    *(uint8_t*)0x7fff002009c2 = 0x0;
    *(uint8_t*)0x7fff002009c1 = 0x0;
    *(uint128_t*)0x7fff002009c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002009df = 0x0;
    *(uint8_t*)0x7fff002009de = 0x0;
    *(uint8_t*)0x7fff002009dd = 0x0;
    *(uint8_t*)0x7fff002009dc = 0x0;
    *(uint8_t*)0x7fff002009db = 0x0;
    *(uint8_t*)0x7fff002009da = 0x0;
    *(uint8_t*)0x7fff002009d9 = 0x0;
    *(uint8_t*)0x7fff002009d8 = 0x0;
    *(uint8_t*)0x7fff002009d7 = 0x0;
    *(uint8_t*)0x7fff002009d6 = 0x0;
    *(uint8_t*)0x7fff002009d5 = 0x0;
    *(uint8_t*)0x7fff002009d4 = 0x0;
    *(uint8_t*)0x7fff002009d3 = 0x0;
    *(uint8_t*)0x7fff002009d2 = 0x0;
    *(uint8_t*)0x7fff002009d1 = 0x0;
    *(uint128_t*)0x7fff002009d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002009ef = 0x0;
    *(uint8_t*)0x7fff002009ee = 0x0;
    *(uint8_t*)0x7fff002009ed = 0x0;
    *(uint8_t*)0x7fff002009ec = 0x0;
    *(uint8_t*)0x7fff002009eb = 0x0;
    *(uint8_t*)0x7fff002009ea = 0x0;
    *(uint8_t*)0x7fff002009e9 = 0x0;
    *(uint8_t*)0x7fff002009e8 = 0x0;
    *(uint8_t*)0x7fff002009e7 = 0x0;
    *(uint8_t*)0x7fff002009e6 = 0x0;
    *(uint8_t*)0x7fff002009e5 = 0x0;
    *(uint8_t*)0x7fff002009e4 = 0x0;
    *(uint8_t*)0x7fff002009e3 = 0x0;
    *(uint8_t*)0x7fff002009e2 = 0x0;
    *(uint8_t*)0x7fff002009e1 = 0x0;
    *(uint128_t*)0x7fff002009e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002009ff = 0x0;
    *(uint8_t*)0x7fff002009fe = 0x0;
    *(uint8_t*)0x7fff002009fd = 0x0;
    *(uint8_t*)0x7fff002009fc = 0x0;
    *(uint8_t*)0x7fff002009fb = 0x0;
    *(uint8_t*)0x7fff002009fa = 0x0;
    *(uint8_t*)0x7fff002009f9 = 0x0;
    *(uint8_t*)0x7fff002009f8 = 0x0;
    *(uint8_t*)0x7fff002009f7 = 0x0;
    *(uint8_t*)0x7fff002009f6 = 0x0;
    *(uint8_t*)0x7fff002009f5 = 0x0;
    *(uint8_t*)0x7fff002009f4 = 0x0;
    *(uint8_t*)0x7fff002009f3 = 0x0;
    *(uint8_t*)0x7fff002009f2 = 0x0;
    *(uint8_t*)0x7fff002009f1 = 0x0;
    *(uint128_t*)0x7fff002009f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200a0f = 0x0;
    *(uint8_t*)0x7fff00200a0e = 0x0;
    *(uint8_t*)0x7fff00200a0d = 0x0;
    *(uint8_t*)0x7fff00200a0c = 0x0;
    *(uint8_t*)0x7fff00200a0b = 0x0;
    *(uint8_t*)0x7fff00200a0a = 0x0;
    *(uint8_t*)0x7fff00200a09 = 0x0;
    *(uint8_t*)0x7fff00200a08 = 0x0;
    *(uint8_t*)0x7fff00200a07 = 0x0;
    *(uint8_t*)0x7fff00200a06 = 0x0;
    *(uint8_t*)0x7fff00200a05 = 0x0;
    *(uint8_t*)0x7fff00200a04 = 0x0;
    *(uint8_t*)0x7fff00200a03 = 0x0;
    *(uint8_t*)0x7fff00200a02 = 0x0;
    *(uint8_t*)0x7fff00200a01 = 0x0;
    *(uint128_t*)0x7fff00200a00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200a1f = 0x0;
    *(uint8_t*)0x7fff00200a1e = 0x0;
    *(uint8_t*)0x7fff00200a1d = 0x0;
    *(uint8_t*)0x7fff00200a1c = 0x0;
    *(uint8_t*)0x7fff00200a1b = 0x0;
    *(uint8_t*)0x7fff00200a1a = 0x0;
    *(uint8_t*)0x7fff00200a19 = 0x0;
    *(uint8_t*)0x7fff00200a18 = 0x0;
    *(uint8_t*)0x7fff00200a17 = 0x0;
    *(uint8_t*)0x7fff00200a16 = 0x0;
    *(uint8_t*)0x7fff00200a15 = 0x0;
    *(uint8_t*)0x7fff00200a14 = 0x0;
    *(uint8_t*)0x7fff00200a13 = 0x0;
    *(uint8_t*)0x7fff00200a12 = 0x0;
    *(uint8_t*)0x7fff00200a11 = 0x0;
    *(uint128_t*)0x7fff00200a10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t231;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200a2f = 0x0;
    *(uint8_t*)0x7fff00200a2e = 0x0;
    *(uint8_t*)0x7fff00200a2d = 0x0;
    *(uint8_t*)0x7fff00200a2c = 0x0;
    *(uint8_t*)0x7fff00200a2b = 0x0;
    *(uint8_t*)0x7fff00200a2a = 0x0;
    *(uint8_t*)0x7fff00200a29 = 0x0;
    *(uint8_t*)0x7fff00200a28 = 0x0;
    *(uint8_t*)0x7fff00200a27 = 0x0;
    *(uint8_t*)0x7fff00200a26 = 0x0;
    *(uint8_t*)0x7fff00200a25 = 0x0;
    *(uint8_t*)0x7fff00200a24 = 0x0;
    *(uint8_t*)0x7fff00200a23 = 0x0;
    *(uint8_t*)0x7fff00200a22 = 0x0;
    *(uint8_t*)0x7fff00200a21 = 0x0;
    *(uint128_t*)0x7fff00200a20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200a3f = 0x0;
    *(uint8_t*)0x7fff00200a3e = 0x0;
    *(uint8_t*)0x7fff00200a3d = 0x0;
    *(uint8_t*)0x7fff00200a3c = 0x0;
    *(uint8_t*)0x7fff00200a3b = 0x0;
    *(uint8_t*)0x7fff00200a3a = 0x0;
    *(uint8_t*)0x7fff00200a39 = 0x0;
    *(uint8_t*)0x7fff00200a38 = 0x0;
    *(uint8_t*)0x7fff00200a37 = 0x0;
    *(uint8_t*)0x7fff00200a36 = 0x0;
    *(uint8_t*)0x7fff00200a35 = 0x0;
    *(uint8_t*)0x7fff00200a34 = 0x0;
    *(uint8_t*)0x7fff00200a33 = 0x0;
    *(uint8_t*)0x7fff00200a32 = 0x0;
    *(uint8_t*)0x7fff00200a31 = 0x0;
    *(uint128_t*)0x7fff00200a30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200a4f = 0x0;
    *(uint8_t*)0x7fff00200a4e = 0x0;
    *(uint8_t*)0x7fff00200a4d = 0x0;
    *(uint8_t*)0x7fff00200a4c = 0x0;
    *(uint8_t*)0x7fff00200a4b = 0x0;
    *(uint8_t*)0x7fff00200a4a = 0x0;
    *(uint8_t*)0x7fff00200a49 = 0x0;
    *(uint8_t*)0x7fff00200a48 = 0x0;
    *(uint8_t*)0x7fff00200a47 = 0x0;
    *(uint8_t*)0x7fff00200a46 = 0x0;
    *(uint8_t*)0x7fff00200a45 = 0x0;
    *(uint8_t*)0x7fff00200a44 = 0x0;
    *(uint8_t*)0x7fff00200a43 = 0x0;
    *(uint8_t*)0x7fff00200a42 = 0x0;
    *(uint8_t*)0x7fff00200a41 = 0x0;
    *(uint128_t*)0x7fff00200a40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200a5f = 0x0;
    *(uint8_t*)0x7fff00200a5e = 0x0;
    *(uint8_t*)0x7fff00200a5d = 0x0;
    *(uint8_t*)0x7fff00200a5c = 0x0;
    *(uint8_t*)0x7fff00200a5b = 0x0;
    *(uint8_t*)0x7fff00200a5a = 0x0;
    *(uint8_t*)0x7fff00200a59 = 0x0;
    *(uint8_t*)0x7fff00200a58 = 0x0;
    *(uint8_t*)0x7fff00200a57 = 0x0;
    *(uint8_t*)0x7fff00200a56 = 0x0;
    *(uint8_t*)0x7fff00200a55 = 0x0;
    *(uint8_t*)0x7fff00200a54 = 0x0;
    *(uint8_t*)0x7fff00200a53 = 0x0;
    *(uint8_t*)0x7fff00200a52 = 0x0;
    *(uint8_t*)0x7fff00200a51 = 0x0;
    *(uint128_t*)0x7fff00200a50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200a6f = 0x0;
    *(uint8_t*)0x7fff00200a6e = 0x0;
    *(uint8_t*)0x7fff00200a6d = 0x0;
    *(uint8_t*)0x7fff00200a6c = 0x0;
    *(uint8_t*)0x7fff00200a6b = 0x0;
    *(uint8_t*)0x7fff00200a6a = 0x0;
    *(uint8_t*)0x7fff00200a69 = 0x0;
    *(uint8_t*)0x7fff00200a68 = 0x0;
    *(uint8_t*)0x7fff00200a67 = 0x0;
    *(uint8_t*)0x7fff00200a66 = 0x0;
    *(uint8_t*)0x7fff00200a65 = 0x0;
    *(uint8_t*)0x7fff00200a64 = 0x0;
    *(uint8_t*)0x7fff00200a63 = 0x0;
    *(uint8_t*)0x7fff00200a62 = 0x0;
    *(uint8_t*)0x7fff00200a61 = 0x0;
    *(uint128_t*)0x7fff00200a60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200a7f = 0x0;
    *(uint8_t*)0x7fff00200a7e = 0x0;
    *(uint8_t*)0x7fff00200a7d = 0x0;
    *(uint8_t*)0x7fff00200a7c = 0x0;
    *(uint8_t*)0x7fff00200a7b = 0x0;
    *(uint8_t*)0x7fff00200a7a = 0x0;
    *(uint8_t*)0x7fff00200a79 = 0x0;
    *(uint8_t*)0x7fff00200a78 = 0x0;
    *(uint8_t*)0x7fff00200a77 = 0x0;
    *(uint8_t*)0x7fff00200a76 = 0x0;
    *(uint8_t*)0x7fff00200a75 = 0x0;
    *(uint8_t*)0x7fff00200a74 = 0x0;
    *(uint8_t*)0x7fff00200a73 = 0x0;
    *(uint8_t*)0x7fff00200a72 = 0x0;
    *(uint8_t*)0x7fff00200a71 = 0x0;
    *(uint128_t*)0x7fff00200a70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200a8f = 0x0;
    *(uint8_t*)0x7fff00200a8e = 0x0;
    *(uint8_t*)0x7fff00200a8d = 0x0;
    *(uint8_t*)0x7fff00200a8c = 0x0;
    *(uint8_t*)0x7fff00200a8b = 0x0;
    *(uint8_t*)0x7fff00200a8a = 0x0;
    *(uint8_t*)0x7fff00200a89 = 0x0;
    *(uint8_t*)0x7fff00200a88 = 0x0;
    *(uint8_t*)0x7fff00200a87 = 0x0;
    *(uint8_t*)0x7fff00200a86 = 0x0;
    *(uint8_t*)0x7fff00200a85 = 0x0;
    *(uint8_t*)0x7fff00200a84 = 0x0;
    *(uint8_t*)0x7fff00200a83 = 0x0;
    *(uint8_t*)0x7fff00200a82 = 0x0;
    *(uint8_t*)0x7fff00200a81 = 0x0;
    *(uint128_t*)0x7fff00200a80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200a9f = 0x0;
    *(uint8_t*)0x7fff00200a9e = 0x0;
    *(uint8_t*)0x7fff00200a9d = 0x0;
    *(uint8_t*)0x7fff00200a9c = 0x0;
    *(uint8_t*)0x7fff00200a9b = 0x0;
    *(uint8_t*)0x7fff00200a9a = 0x0;
    *(uint8_t*)0x7fff00200a99 = 0x0;
    *(uint8_t*)0x7fff00200a98 = 0x0;
    *(uint8_t*)0x7fff00200a97 = 0x0;
    *(uint8_t*)0x7fff00200a96 = 0x0;
    *(uint8_t*)0x7fff00200a95 = 0x0;
    *(uint8_t*)0x7fff00200a94 = 0x0;
    *(uint8_t*)0x7fff00200a93 = 0x0;
    *(uint8_t*)0x7fff00200a92 = 0x0;
    *(uint8_t*)0x7fff00200a91 = 0x0;
    *(uint128_t*)0x7fff00200a90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t232;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200aaf = 0x0;
    *(uint8_t*)0x7fff00200aae = 0x0;
    *(uint8_t*)0x7fff00200aad = 0x0;
    *(uint8_t*)0x7fff00200aac = 0x0;
    *(uint8_t*)0x7fff00200aab = 0x0;
    *(uint8_t*)0x7fff00200aaa = 0x0;
    *(uint8_t*)0x7fff00200aa9 = 0x0;
    *(uint8_t*)0x7fff00200aa8 = 0x0;
    *(uint8_t*)0x7fff00200aa7 = 0x0;
    *(uint8_t*)0x7fff00200aa6 = 0x0;
    *(uint8_t*)0x7fff00200aa5 = 0x0;
    *(uint8_t*)0x7fff00200aa4 = 0x0;
    *(uint8_t*)0x7fff00200aa3 = 0x0;
    *(uint8_t*)0x7fff00200aa2 = 0x0;
    *(uint8_t*)0x7fff00200aa1 = 0x0;
    *(uint128_t*)0x7fff00200aa0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200abf = 0x0;
    *(uint8_t*)0x7fff00200abe = 0x0;
    *(uint8_t*)0x7fff00200abd = 0x0;
    *(uint8_t*)0x7fff00200abc = 0x0;
    *(uint8_t*)0x7fff00200abb = 0x0;
    *(uint8_t*)0x7fff00200aba = 0x0;
    *(uint8_t*)0x7fff00200ab9 = 0x0;
    *(uint8_t*)0x7fff00200ab8 = 0x0;
    *(uint8_t*)0x7fff00200ab7 = 0x0;
    *(uint8_t*)0x7fff00200ab6 = 0x0;
    *(uint8_t*)0x7fff00200ab5 = 0x0;
    *(uint8_t*)0x7fff00200ab4 = 0x0;
    *(uint8_t*)0x7fff00200ab3 = 0x0;
    *(uint8_t*)0x7fff00200ab2 = 0x0;
    *(uint8_t*)0x7fff00200ab1 = 0x0;
    *(uint128_t*)0x7fff00200ab0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200acf = 0x0;
    *(uint8_t*)0x7fff00200ace = 0x0;
    *(uint8_t*)0x7fff00200acd = 0x0;
    *(uint8_t*)0x7fff00200acc = 0x0;
    *(uint8_t*)0x7fff00200acb = 0x0;
    *(uint8_t*)0x7fff00200aca = 0x0;
    *(uint8_t*)0x7fff00200ac9 = 0x0;
    *(uint8_t*)0x7fff00200ac8 = 0x0;
    *(uint8_t*)0x7fff00200ac7 = 0x0;
    *(uint8_t*)0x7fff00200ac6 = 0x0;
    *(uint8_t*)0x7fff00200ac5 = 0x0;
    *(uint8_t*)0x7fff00200ac4 = 0x0;
    *(uint8_t*)0x7fff00200ac3 = 0x0;
    *(uint8_t*)0x7fff00200ac2 = 0x0;
    *(uint8_t*)0x7fff00200ac1 = 0x0;
    *(uint128_t*)0x7fff00200ac0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200adf = 0x0;
    *(uint8_t*)0x7fff00200ade = 0x0;
    *(uint8_t*)0x7fff00200add = 0x0;
    *(uint8_t*)0x7fff00200adc = 0x0;
    *(uint8_t*)0x7fff00200adb = 0x0;
    *(uint8_t*)0x7fff00200ada = 0x0;
    *(uint8_t*)0x7fff00200ad9 = 0x0;
    *(uint8_t*)0x7fff00200ad8 = 0x0;
    *(uint8_t*)0x7fff00200ad7 = 0x0;
    *(uint8_t*)0x7fff00200ad6 = 0x0;
    *(uint8_t*)0x7fff00200ad5 = 0x0;
    *(uint8_t*)0x7fff00200ad4 = 0x0;
    *(uint8_t*)0x7fff00200ad3 = 0x0;
    *(uint8_t*)0x7fff00200ad2 = 0x0;
    *(uint8_t*)0x7fff00200ad1 = 0x0;
    *(uint128_t*)0x7fff00200ad0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200aef = 0x0;
    *(uint8_t*)0x7fff00200aee = 0x0;
    *(uint8_t*)0x7fff00200aed = 0x0;
    *(uint8_t*)0x7fff00200aec = 0x0;
    *(uint8_t*)0x7fff00200aeb = 0x0;
    *(uint8_t*)0x7fff00200aea = 0x0;
    *(uint8_t*)0x7fff00200ae9 = 0x0;
    *(uint8_t*)0x7fff00200ae8 = 0x0;
    *(uint8_t*)0x7fff00200ae7 = 0x0;
    *(uint8_t*)0x7fff00200ae6 = 0x0;
    *(uint8_t*)0x7fff00200ae5 = 0x0;
    *(uint8_t*)0x7fff00200ae4 = 0x0;
    *(uint8_t*)0x7fff00200ae3 = 0x0;
    *(uint8_t*)0x7fff00200ae2 = 0x0;
    *(uint8_t*)0x7fff00200ae1 = 0x0;
    *(uint128_t*)0x7fff00200ae0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200aff = 0x0;
    *(uint8_t*)0x7fff00200afe = 0x0;
    *(uint8_t*)0x7fff00200afd = 0x0;
    *(uint8_t*)0x7fff00200afc = 0x0;
    *(uint8_t*)0x7fff00200afb = 0x0;
    *(uint8_t*)0x7fff00200afa = 0x0;
    *(uint8_t*)0x7fff00200af9 = 0x0;
    *(uint8_t*)0x7fff00200af8 = 0x0;
    *(uint8_t*)0x7fff00200af7 = 0x0;
    *(uint8_t*)0x7fff00200af6 = 0x0;
    *(uint8_t*)0x7fff00200af5 = 0x0;
    *(uint8_t*)0x7fff00200af4 = 0x0;
    *(uint8_t*)0x7fff00200af3 = 0x0;
    *(uint8_t*)0x7fff00200af2 = 0x0;
    *(uint8_t*)0x7fff00200af1 = 0x0;
    *(uint128_t*)0x7fff00200af0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200b0f = 0x0;
    *(uint8_t*)0x7fff00200b0e = 0x0;
    *(uint8_t*)0x7fff00200b0d = 0x0;
    *(uint8_t*)0x7fff00200b0c = 0x0;
    *(uint8_t*)0x7fff00200b0b = 0x0;
    *(uint8_t*)0x7fff00200b0a = 0x0;
    *(uint8_t*)0x7fff00200b09 = 0x0;
    *(uint8_t*)0x7fff00200b08 = 0x0;
    *(uint8_t*)0x7fff00200b07 = 0x0;
    *(uint8_t*)0x7fff00200b06 = 0x0;
    *(uint8_t*)0x7fff00200b05 = 0x0;
    *(uint8_t*)0x7fff00200b04 = 0x0;
    *(uint8_t*)0x7fff00200b03 = 0x0;
    *(uint8_t*)0x7fff00200b02 = 0x0;
    *(uint8_t*)0x7fff00200b01 = 0x0;
    *(uint128_t*)0x7fff00200b00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200b1f = 0x0;
    *(uint8_t*)0x7fff00200b1e = 0x0;
    *(uint8_t*)0x7fff00200b1d = 0x0;
    *(uint8_t*)0x7fff00200b1c = 0x0;
    *(uint8_t*)0x7fff00200b1b = 0x0;
    *(uint8_t*)0x7fff00200b1a = 0x0;
    *(uint8_t*)0x7fff00200b19 = 0x0;
    *(uint8_t*)0x7fff00200b18 = 0x0;
    *(uint8_t*)0x7fff00200b17 = 0x0;
    *(uint8_t*)0x7fff00200b16 = 0x0;
    *(uint8_t*)0x7fff00200b15 = 0x0;
    *(uint8_t*)0x7fff00200b14 = 0x0;
    *(uint8_t*)0x7fff00200b13 = 0x0;
    *(uint8_t*)0x7fff00200b12 = 0x0;
    *(uint8_t*)0x7fff00200b11 = 0x0;
    *(uint128_t*)0x7fff00200b10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t233;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200b2f = 0x0;
    *(uint8_t*)0x7fff00200b2e = 0x0;
    *(uint8_t*)0x7fff00200b2d = 0x0;
    *(uint8_t*)0x7fff00200b2c = 0x0;
    *(uint8_t*)0x7fff00200b2b = 0x0;
    *(uint8_t*)0x7fff00200b2a = 0x0;
    *(uint8_t*)0x7fff00200b29 = 0x0;
    *(uint8_t*)0x7fff00200b28 = 0x0;
    *(uint8_t*)0x7fff00200b27 = 0x0;
    *(uint8_t*)0x7fff00200b26 = 0x0;
    *(uint8_t*)0x7fff00200b25 = 0x0;
    *(uint8_t*)0x7fff00200b24 = 0x0;
    *(uint8_t*)0x7fff00200b23 = 0x0;
    *(uint8_t*)0x7fff00200b22 = 0x0;
    *(uint8_t*)0x7fff00200b21 = 0x0;
    *(uint128_t*)0x7fff00200b20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200b3f = 0x0;
    *(uint8_t*)0x7fff00200b3e = 0x0;
    *(uint8_t*)0x7fff00200b3d = 0x0;
    *(uint8_t*)0x7fff00200b3c = 0x0;
    *(uint8_t*)0x7fff00200b3b = 0x0;
    *(uint8_t*)0x7fff00200b3a = 0x0;
    *(uint8_t*)0x7fff00200b39 = 0x0;
    *(uint8_t*)0x7fff00200b38 = 0x0;
    *(uint8_t*)0x7fff00200b37 = 0x0;
    *(uint8_t*)0x7fff00200b36 = 0x0;
    *(uint8_t*)0x7fff00200b35 = 0x0;
    *(uint8_t*)0x7fff00200b34 = 0x0;
    *(uint8_t*)0x7fff00200b33 = 0x0;
    *(uint8_t*)0x7fff00200b32 = 0x0;
    *(uint8_t*)0x7fff00200b31 = 0x0;
    *(uint128_t*)0x7fff00200b30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200b4f = 0x0;
    *(uint8_t*)0x7fff00200b4e = 0x0;
    *(uint8_t*)0x7fff00200b4d = 0x0;
    *(uint8_t*)0x7fff00200b4c = 0x0;
    *(uint8_t*)0x7fff00200b4b = 0x0;
    *(uint8_t*)0x7fff00200b4a = 0x0;
    *(uint8_t*)0x7fff00200b49 = 0x0;
    *(uint8_t*)0x7fff00200b48 = 0x0;
    *(uint8_t*)0x7fff00200b47 = 0x0;
    *(uint8_t*)0x7fff00200b46 = 0x0;
    *(uint8_t*)0x7fff00200b45 = 0x0;
    *(uint8_t*)0x7fff00200b44 = 0x0;
    *(uint8_t*)0x7fff00200b43 = 0x0;
    *(uint8_t*)0x7fff00200b42 = 0x0;
    *(uint8_t*)0x7fff00200b41 = 0x0;
    *(uint128_t*)0x7fff00200b40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200b5f = 0x0;
    *(uint8_t*)0x7fff00200b5e = 0x0;
    *(uint8_t*)0x7fff00200b5d = 0x0;
    *(uint8_t*)0x7fff00200b5c = 0x0;
    *(uint8_t*)0x7fff00200b5b = 0x0;
    *(uint8_t*)0x7fff00200b5a = 0x0;
    *(uint8_t*)0x7fff00200b59 = 0x0;
    *(uint8_t*)0x7fff00200b58 = 0x0;
    *(uint8_t*)0x7fff00200b57 = 0x0;
    *(uint8_t*)0x7fff00200b56 = 0x0;
    *(uint8_t*)0x7fff00200b55 = 0x0;
    *(uint8_t*)0x7fff00200b54 = 0x0;
    *(uint8_t*)0x7fff00200b53 = 0x0;
    *(uint8_t*)0x7fff00200b52 = 0x0;
    *(uint8_t*)0x7fff00200b51 = 0x0;
    *(uint128_t*)0x7fff00200b50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200b6f = 0x0;
    *(uint8_t*)0x7fff00200b6e = 0x0;
    *(uint8_t*)0x7fff00200b6d = 0x0;
    *(uint8_t*)0x7fff00200b6c = 0x0;
    *(uint8_t*)0x7fff00200b6b = 0x0;
    *(uint8_t*)0x7fff00200b6a = 0x0;
    *(uint8_t*)0x7fff00200b69 = 0x0;
    *(uint8_t*)0x7fff00200b68 = 0x0;
    *(uint8_t*)0x7fff00200b67 = 0x0;
    *(uint8_t*)0x7fff00200b66 = 0x0;
    *(uint8_t*)0x7fff00200b65 = 0x0;
    *(uint8_t*)0x7fff00200b64 = 0x0;
    *(uint8_t*)0x7fff00200b63 = 0x0;
    *(uint8_t*)0x7fff00200b62 = 0x0;
    *(uint8_t*)0x7fff00200b61 = 0x0;
    *(uint128_t*)0x7fff00200b60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200b7f = 0x0;
    *(uint8_t*)0x7fff00200b7e = 0x0;
    *(uint8_t*)0x7fff00200b7d = 0x0;
    *(uint8_t*)0x7fff00200b7c = 0x0;
    *(uint8_t*)0x7fff00200b7b = 0x0;
    *(uint8_t*)0x7fff00200b7a = 0x0;
    *(uint8_t*)0x7fff00200b79 = 0x0;
    *(uint8_t*)0x7fff00200b78 = 0x0;
    *(uint8_t*)0x7fff00200b77 = 0x0;
    *(uint8_t*)0x7fff00200b76 = 0x0;
    *(uint8_t*)0x7fff00200b75 = 0x0;
    *(uint8_t*)0x7fff00200b74 = 0x0;
    *(uint8_t*)0x7fff00200b73 = 0x0;
    *(uint8_t*)0x7fff00200b72 = 0x0;
    *(uint8_t*)0x7fff00200b71 = 0x0;
    *(uint128_t*)0x7fff00200b70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200b8f = 0x0;
    *(uint8_t*)0x7fff00200b8e = 0x0;
    *(uint8_t*)0x7fff00200b8d = 0x0;
    *(uint8_t*)0x7fff00200b8c = 0x0;
    *(uint8_t*)0x7fff00200b8b = 0x0;
    *(uint8_t*)0x7fff00200b8a = 0x0;
    *(uint8_t*)0x7fff00200b89 = 0x0;
    *(uint8_t*)0x7fff00200b88 = 0x0;
    *(uint8_t*)0x7fff00200b87 = 0x0;
    *(uint8_t*)0x7fff00200b86 = 0x0;
    *(uint8_t*)0x7fff00200b85 = 0x0;
    *(uint8_t*)0x7fff00200b84 = 0x0;
    *(uint8_t*)0x7fff00200b83 = 0x0;
    *(uint8_t*)0x7fff00200b82 = 0x0;
    *(uint8_t*)0x7fff00200b81 = 0x0;
    *(uint128_t*)0x7fff00200b80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200b9f = 0x0;
    *(uint8_t*)0x7fff00200b9e = 0x0;
    *(uint8_t*)0x7fff00200b9d = 0x0;
    *(uint8_t*)0x7fff00200b9c = 0x0;
    *(uint8_t*)0x7fff00200b9b = 0x0;
    *(uint8_t*)0x7fff00200b9a = 0x0;
    *(uint8_t*)0x7fff00200b99 = 0x0;
    *(uint8_t*)0x7fff00200b98 = 0x0;
    *(uint8_t*)0x7fff00200b97 = 0x0;
    *(uint8_t*)0x7fff00200b96 = 0x0;
    *(uint8_t*)0x7fff00200b95 = 0x0;
    *(uint8_t*)0x7fff00200b94 = 0x0;
    *(uint8_t*)0x7fff00200b93 = 0x0;
    *(uint8_t*)0x7fff00200b92 = 0x0;
    *(uint8_t*)0x7fff00200b91 = 0x0;
    *(uint128_t*)0x7fff00200b90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t234;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200baf = 0x0;
    *(uint8_t*)0x7fff00200bae = 0x0;
    *(uint8_t*)0x7fff00200bad = 0x0;
    *(uint8_t*)0x7fff00200bac = 0x0;
    *(uint8_t*)0x7fff00200bab = 0x0;
    *(uint8_t*)0x7fff00200baa = 0x0;
    *(uint8_t*)0x7fff00200ba9 = 0x0;
    *(uint8_t*)0x7fff00200ba8 = 0x0;
    *(uint8_t*)0x7fff00200ba7 = 0x0;
    *(uint8_t*)0x7fff00200ba6 = 0x0;
    *(uint8_t*)0x7fff00200ba5 = 0x0;
    *(uint8_t*)0x7fff00200ba4 = 0x0;
    *(uint8_t*)0x7fff00200ba3 = 0x0;
    *(uint8_t*)0x7fff00200ba2 = 0x0;
    *(uint8_t*)0x7fff00200ba1 = 0x0;
    *(uint128_t*)0x7fff00200ba0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200bbf = 0x0;
    *(uint8_t*)0x7fff00200bbe = 0x0;
    *(uint8_t*)0x7fff00200bbd = 0x0;
    *(uint8_t*)0x7fff00200bbc = 0x0;
    *(uint8_t*)0x7fff00200bbb = 0x0;
    *(uint8_t*)0x7fff00200bba = 0x0;
    *(uint8_t*)0x7fff00200bb9 = 0x0;
    *(uint8_t*)0x7fff00200bb8 = 0x0;
    *(uint8_t*)0x7fff00200bb7 = 0x0;
    *(uint8_t*)0x7fff00200bb6 = 0x0;
    *(uint8_t*)0x7fff00200bb5 = 0x0;
    *(uint8_t*)0x7fff00200bb4 = 0x0;
    *(uint8_t*)0x7fff00200bb3 = 0x0;
    *(uint8_t*)0x7fff00200bb2 = 0x0;
    *(uint8_t*)0x7fff00200bb1 = 0x0;
    *(uint128_t*)0x7fff00200bb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200bcf = 0x0;
    *(uint8_t*)0x7fff00200bce = 0x0;
    *(uint8_t*)0x7fff00200bcd = 0x0;
    *(uint8_t*)0x7fff00200bcc = 0x0;
    *(uint8_t*)0x7fff00200bcb = 0x0;
    *(uint8_t*)0x7fff00200bca = 0x0;
    *(uint8_t*)0x7fff00200bc9 = 0x0;
    *(uint8_t*)0x7fff00200bc8 = 0x0;
    *(uint8_t*)0x7fff00200bc7 = 0x0;
    *(uint8_t*)0x7fff00200bc6 = 0x0;
    *(uint8_t*)0x7fff00200bc5 = 0x0;
    *(uint8_t*)0x7fff00200bc4 = 0x0;
    *(uint8_t*)0x7fff00200bc3 = 0x0;
    *(uint8_t*)0x7fff00200bc2 = 0x0;
    *(uint8_t*)0x7fff00200bc1 = 0x0;
    *(uint128_t*)0x7fff00200bc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200bdf = 0x0;
    *(uint8_t*)0x7fff00200bde = 0x0;
    *(uint8_t*)0x7fff00200bdd = 0x0;
    *(uint8_t*)0x7fff00200bdc = 0x0;
    *(uint8_t*)0x7fff00200bdb = 0x0;
    *(uint8_t*)0x7fff00200bda = 0x0;
    *(uint8_t*)0x7fff00200bd9 = 0x0;
    *(uint8_t*)0x7fff00200bd8 = 0x0;
    *(uint8_t*)0x7fff00200bd7 = 0x0;
    *(uint8_t*)0x7fff00200bd6 = 0x0;
    *(uint8_t*)0x7fff00200bd5 = 0x0;
    *(uint8_t*)0x7fff00200bd4 = 0x0;
    *(uint8_t*)0x7fff00200bd3 = 0x0;
    *(uint8_t*)0x7fff00200bd2 = 0x0;
    *(uint8_t*)0x7fff00200bd1 = 0x0;
    *(uint128_t*)0x7fff00200bd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200bef = 0x0;
    *(uint8_t*)0x7fff00200bee = 0x0;
    *(uint8_t*)0x7fff00200bed = 0x0;
    *(uint8_t*)0x7fff00200bec = 0x0;
    *(uint8_t*)0x7fff00200beb = 0x0;
    *(uint8_t*)0x7fff00200bea = 0x0;
    *(uint8_t*)0x7fff00200be9 = 0x0;
    *(uint8_t*)0x7fff00200be8 = 0x0;
    *(uint8_t*)0x7fff00200be7 = 0x0;
    *(uint8_t*)0x7fff00200be6 = 0x0;
    *(uint8_t*)0x7fff00200be5 = 0x0;
    *(uint8_t*)0x7fff00200be4 = 0x0;
    *(uint8_t*)0x7fff00200be3 = 0x0;
    *(uint8_t*)0x7fff00200be2 = 0x0;
    *(uint8_t*)0x7fff00200be1 = 0x0;
    *(uint128_t*)0x7fff00200be0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200bff = 0x0;
    *(uint8_t*)0x7fff00200bfe = 0x0;
    *(uint8_t*)0x7fff00200bfd = 0x0;
    *(uint8_t*)0x7fff00200bfc = 0x0;
    *(uint8_t*)0x7fff00200bfb = 0x0;
    *(uint8_t*)0x7fff00200bfa = 0x0;
    *(uint8_t*)0x7fff00200bf9 = 0x0;
    *(uint8_t*)0x7fff00200bf8 = 0x0;
    *(uint8_t*)0x7fff00200bf7 = 0x0;
    *(uint8_t*)0x7fff00200bf6 = 0x0;
    *(uint8_t*)0x7fff00200bf5 = 0x0;
    *(uint8_t*)0x7fff00200bf4 = 0x0;
    *(uint8_t*)0x7fff00200bf3 = 0x0;
    *(uint8_t*)0x7fff00200bf2 = 0x0;
    *(uint8_t*)0x7fff00200bf1 = 0x0;
    *(uint128_t*)0x7fff00200bf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200c0f = 0x0;
    *(uint8_t*)0x7fff00200c0e = 0x0;
    *(uint8_t*)0x7fff00200c0d = 0x0;
    *(uint8_t*)0x7fff00200c0c = 0x0;
    *(uint8_t*)0x7fff00200c0b = 0x0;
    *(uint8_t*)0x7fff00200c0a = 0x0;
    *(uint8_t*)0x7fff00200c09 = 0x0;
    *(uint8_t*)0x7fff00200c08 = 0x0;
    *(uint8_t*)0x7fff00200c07 = 0x0;
    *(uint8_t*)0x7fff00200c06 = 0x0;
    *(uint8_t*)0x7fff00200c05 = 0x0;
    *(uint8_t*)0x7fff00200c04 = 0x0;
    *(uint8_t*)0x7fff00200c03 = 0x0;
    *(uint8_t*)0x7fff00200c02 = 0x0;
    *(uint8_t*)0x7fff00200c01 = 0x0;
    *(uint128_t*)0x7fff00200c00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200c1f = 0x0;
    *(uint8_t*)0x7fff00200c1e = 0x0;
    *(uint8_t*)0x7fff00200c1d = 0x0;
    *(uint8_t*)0x7fff00200c1c = 0x0;
    *(uint8_t*)0x7fff00200c1b = 0x0;
    *(uint8_t*)0x7fff00200c1a = 0x0;
    *(uint8_t*)0x7fff00200c19 = 0x0;
    *(uint8_t*)0x7fff00200c18 = 0x0;
    *(uint8_t*)0x7fff00200c17 = 0x0;
    *(uint8_t*)0x7fff00200c16 = 0x0;
    *(uint8_t*)0x7fff00200c15 = 0x0;
    *(uint8_t*)0x7fff00200c14 = 0x0;
    *(uint8_t*)0x7fff00200c13 = 0x0;
    *(uint8_t*)0x7fff00200c12 = 0x0;
    *(uint8_t*)0x7fff00200c11 = 0x0;
    *(uint128_t*)0x7fff00200c10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t235;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200c2f = 0x0;
    *(uint8_t*)0x7fff00200c2e = 0x0;
    *(uint8_t*)0x7fff00200c2d = 0x0;
    *(uint8_t*)0x7fff00200c2c = 0x0;
    *(uint8_t*)0x7fff00200c2b = 0x0;
    *(uint8_t*)0x7fff00200c2a = 0x0;
    *(uint8_t*)0x7fff00200c29 = 0x0;
    *(uint8_t*)0x7fff00200c28 = 0x0;
    *(uint8_t*)0x7fff00200c27 = 0x0;
    *(uint8_t*)0x7fff00200c26 = 0x0;
    *(uint8_t*)0x7fff00200c25 = 0x0;
    *(uint8_t*)0x7fff00200c24 = 0x0;
    *(uint8_t*)0x7fff00200c23 = 0x0;
    *(uint8_t*)0x7fff00200c22 = 0x0;
    *(uint8_t*)0x7fff00200c21 = 0x0;
    *(uint128_t*)0x7fff00200c20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200c3f = 0x0;
    *(uint8_t*)0x7fff00200c3e = 0x0;
    *(uint8_t*)0x7fff00200c3d = 0x0;
    *(uint8_t*)0x7fff00200c3c = 0x0;
    *(uint8_t*)0x7fff00200c3b = 0x0;
    *(uint8_t*)0x7fff00200c3a = 0x0;
    *(uint8_t*)0x7fff00200c39 = 0x0;
    *(uint8_t*)0x7fff00200c38 = 0x0;
    *(uint8_t*)0x7fff00200c37 = 0x0;
    *(uint8_t*)0x7fff00200c36 = 0x0;
    *(uint8_t*)0x7fff00200c35 = 0x0;
    *(uint8_t*)0x7fff00200c34 = 0x0;
    *(uint8_t*)0x7fff00200c33 = 0x0;
    *(uint8_t*)0x7fff00200c32 = 0x0;
    *(uint8_t*)0x7fff00200c31 = 0x0;
    *(uint128_t*)0x7fff00200c30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200c4f = 0x0;
    *(uint8_t*)0x7fff00200c4e = 0x0;
    *(uint8_t*)0x7fff00200c4d = 0x0;
    *(uint8_t*)0x7fff00200c4c = 0x0;
    *(uint8_t*)0x7fff00200c4b = 0x0;
    *(uint8_t*)0x7fff00200c4a = 0x0;
    *(uint8_t*)0x7fff00200c49 = 0x0;
    *(uint8_t*)0x7fff00200c48 = 0x0;
    *(uint8_t*)0x7fff00200c47 = 0x0;
    *(uint8_t*)0x7fff00200c46 = 0x0;
    *(uint8_t*)0x7fff00200c45 = 0x0;
    *(uint8_t*)0x7fff00200c44 = 0x0;
    *(uint8_t*)0x7fff00200c43 = 0x0;
    *(uint8_t*)0x7fff00200c42 = 0x0;
    *(uint8_t*)0x7fff00200c41 = 0x0;
    *(uint128_t*)0x7fff00200c40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200c5f = 0x0;
    *(uint8_t*)0x7fff00200c5e = 0x0;
    *(uint8_t*)0x7fff00200c5d = 0x0;
    *(uint8_t*)0x7fff00200c5c = 0x0;
    *(uint8_t*)0x7fff00200c5b = 0x0;
    *(uint8_t*)0x7fff00200c5a = 0x0;
    *(uint8_t*)0x7fff00200c59 = 0x0;
    *(uint8_t*)0x7fff00200c58 = 0x0;
    *(uint8_t*)0x7fff00200c57 = 0x0;
    *(uint8_t*)0x7fff00200c56 = 0x0;
    *(uint8_t*)0x7fff00200c55 = 0x0;
    *(uint8_t*)0x7fff00200c54 = 0x0;
    *(uint8_t*)0x7fff00200c53 = 0x0;
    *(uint8_t*)0x7fff00200c52 = 0x0;
    *(uint8_t*)0x7fff00200c51 = 0x0;
    *(uint128_t*)0x7fff00200c50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200c6f = 0x0;
    *(uint8_t*)0x7fff00200c6e = 0x0;
    *(uint8_t*)0x7fff00200c6d = 0x0;
    *(uint8_t*)0x7fff00200c6c = 0x0;
    *(uint8_t*)0x7fff00200c6b = 0x0;
    *(uint8_t*)0x7fff00200c6a = 0x0;
    *(uint8_t*)0x7fff00200c69 = 0x0;
    *(uint8_t*)0x7fff00200c68 = 0x0;
    *(uint8_t*)0x7fff00200c67 = 0x0;
    *(uint8_t*)0x7fff00200c66 = 0x0;
    *(uint8_t*)0x7fff00200c65 = 0x0;
    *(uint8_t*)0x7fff00200c64 = 0x0;
    *(uint8_t*)0x7fff00200c63 = 0x0;
    *(uint8_t*)0x7fff00200c62 = 0x0;
    *(uint8_t*)0x7fff00200c61 = 0x0;
    *(uint128_t*)0x7fff00200c60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200c7f = 0x0;
    *(uint8_t*)0x7fff00200c7e = 0x0;
    *(uint8_t*)0x7fff00200c7d = 0x0;
    *(uint8_t*)0x7fff00200c7c = 0x0;
    *(uint8_t*)0x7fff00200c7b = 0x0;
    *(uint8_t*)0x7fff00200c7a = 0x0;
    *(uint8_t*)0x7fff00200c79 = 0x0;
    *(uint8_t*)0x7fff00200c78 = 0x0;
    *(uint8_t*)0x7fff00200c77 = 0x0;
    *(uint8_t*)0x7fff00200c76 = 0x0;
    *(uint8_t*)0x7fff00200c75 = 0x0;
    *(uint8_t*)0x7fff00200c74 = 0x0;
    *(uint8_t*)0x7fff00200c73 = 0x0;
    *(uint8_t*)0x7fff00200c72 = 0x0;
    *(uint8_t*)0x7fff00200c71 = 0x0;
    *(uint128_t*)0x7fff00200c70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200c8f = 0x0;
    *(uint8_t*)0x7fff00200c8e = 0x0;
    *(uint8_t*)0x7fff00200c8d = 0x0;
    *(uint8_t*)0x7fff00200c8c = 0x0;
    *(uint8_t*)0x7fff00200c8b = 0x0;
    *(uint8_t*)0x7fff00200c8a = 0x0;
    *(uint8_t*)0x7fff00200c89 = 0x0;
    *(uint8_t*)0x7fff00200c88 = 0x0;
    *(uint8_t*)0x7fff00200c87 = 0x0;
    *(uint8_t*)0x7fff00200c86 = 0x0;
    *(uint8_t*)0x7fff00200c85 = 0x0;
    *(uint8_t*)0x7fff00200c84 = 0x0;
    *(uint8_t*)0x7fff00200c83 = 0x0;
    *(uint8_t*)0x7fff00200c82 = 0x0;
    *(uint8_t*)0x7fff00200c81 = 0x0;
    *(uint128_t*)0x7fff00200c80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200c9f = 0x0;
    *(uint8_t*)0x7fff00200c9e = 0x0;
    *(uint8_t*)0x7fff00200c9d = 0x0;
    *(uint8_t*)0x7fff00200c9c = 0x0;
    *(uint8_t*)0x7fff00200c9b = 0x0;
    *(uint8_t*)0x7fff00200c9a = 0x0;
    *(uint8_t*)0x7fff00200c99 = 0x0;
    *(uint8_t*)0x7fff00200c98 = 0x0;
    *(uint8_t*)0x7fff00200c97 = 0x0;
    *(uint8_t*)0x7fff00200c96 = 0x0;
    *(uint8_t*)0x7fff00200c95 = 0x0;
    *(uint8_t*)0x7fff00200c94 = 0x0;
    *(uint8_t*)0x7fff00200c93 = 0x0;
    *(uint8_t*)0x7fff00200c92 = 0x0;
    *(uint8_t*)0x7fff00200c91 = 0x0;
    *(uint128_t*)0x7fff00200c90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t236;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200caf = 0x0;
    *(uint8_t*)0x7fff00200cae = 0x0;
    *(uint8_t*)0x7fff00200cad = 0x0;
    *(uint8_t*)0x7fff00200cac = 0x0;
    *(uint8_t*)0x7fff00200cab = 0x0;
    *(uint8_t*)0x7fff00200caa = 0x0;
    *(uint8_t*)0x7fff00200ca9 = 0x0;
    *(uint8_t*)0x7fff00200ca8 = 0x0;
    *(uint8_t*)0x7fff00200ca7 = 0x0;
    *(uint8_t*)0x7fff00200ca6 = 0x0;
    *(uint8_t*)0x7fff00200ca5 = 0x0;
    *(uint8_t*)0x7fff00200ca4 = 0x0;
    *(uint8_t*)0x7fff00200ca3 = 0x0;
    *(uint8_t*)0x7fff00200ca2 = 0x0;
    *(uint8_t*)0x7fff00200ca1 = 0x0;
    *(uint128_t*)0x7fff00200ca0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200cbf = 0x0;
    *(uint8_t*)0x7fff00200cbe = 0x0;
    *(uint8_t*)0x7fff00200cbd = 0x0;
    *(uint8_t*)0x7fff00200cbc = 0x0;
    *(uint8_t*)0x7fff00200cbb = 0x0;
    *(uint8_t*)0x7fff00200cba = 0x0;
    *(uint8_t*)0x7fff00200cb9 = 0x0;
    *(uint8_t*)0x7fff00200cb8 = 0x0;
    *(uint8_t*)0x7fff00200cb7 = 0x0;
    *(uint8_t*)0x7fff00200cb6 = 0x0;
    *(uint8_t*)0x7fff00200cb5 = 0x0;
    *(uint8_t*)0x7fff00200cb4 = 0x0;
    *(uint8_t*)0x7fff00200cb3 = 0x0;
    *(uint8_t*)0x7fff00200cb2 = 0x0;
    *(uint8_t*)0x7fff00200cb1 = 0x0;
    *(uint128_t*)0x7fff00200cb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200ccf = 0x0;
    *(uint8_t*)0x7fff00200cce = 0x0;
    *(uint8_t*)0x7fff00200ccd = 0x0;
    *(uint8_t*)0x7fff00200ccc = 0x0;
    *(uint8_t*)0x7fff00200ccb = 0x0;
    *(uint8_t*)0x7fff00200cca = 0x0;
    *(uint8_t*)0x7fff00200cc9 = 0x0;
    *(uint8_t*)0x7fff00200cc8 = 0x0;
    *(uint8_t*)0x7fff00200cc7 = 0x0;
    *(uint8_t*)0x7fff00200cc6 = 0x0;
    *(uint8_t*)0x7fff00200cc5 = 0x0;
    *(uint8_t*)0x7fff00200cc4 = 0x0;
    *(uint8_t*)0x7fff00200cc3 = 0x0;
    *(uint8_t*)0x7fff00200cc2 = 0x0;
    *(uint8_t*)0x7fff00200cc1 = 0x0;
    *(uint128_t*)0x7fff00200cc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200cdf = 0x0;
    *(uint8_t*)0x7fff00200cde = 0x0;
    *(uint8_t*)0x7fff00200cdd = 0x0;
    *(uint8_t*)0x7fff00200cdc = 0x0;
    *(uint8_t*)0x7fff00200cdb = 0x0;
    *(uint8_t*)0x7fff00200cda = 0x0;
    *(uint8_t*)0x7fff00200cd9 = 0x0;
    *(uint8_t*)0x7fff00200cd8 = 0x0;
    *(uint8_t*)0x7fff00200cd7 = 0x0;
    *(uint8_t*)0x7fff00200cd6 = 0x0;
    *(uint8_t*)0x7fff00200cd5 = 0x0;
    *(uint8_t*)0x7fff00200cd4 = 0x0;
    *(uint8_t*)0x7fff00200cd3 = 0x0;
    *(uint8_t*)0x7fff00200cd2 = 0x0;
    *(uint8_t*)0x7fff00200cd1 = 0x0;
    *(uint128_t*)0x7fff00200cd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200cef = 0x0;
    *(uint8_t*)0x7fff00200cee = 0x0;
    *(uint8_t*)0x7fff00200ced = 0x0;
    *(uint8_t*)0x7fff00200cec = 0x0;
    *(uint8_t*)0x7fff00200ceb = 0x0;
    *(uint8_t*)0x7fff00200cea = 0x0;
    *(uint8_t*)0x7fff00200ce9 = 0x0;
    *(uint8_t*)0x7fff00200ce8 = 0x0;
    *(uint8_t*)0x7fff00200ce7 = 0x0;
    *(uint8_t*)0x7fff00200ce6 = 0x0;
    *(uint8_t*)0x7fff00200ce5 = 0x0;
    *(uint8_t*)0x7fff00200ce4 = 0x0;
    *(uint8_t*)0x7fff00200ce3 = 0x0;
    *(uint8_t*)0x7fff00200ce2 = 0x0;
    *(uint8_t*)0x7fff00200ce1 = 0x0;
    *(uint128_t*)0x7fff00200ce0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200cff = 0x0;
    *(uint8_t*)0x7fff00200cfe = 0x0;
    *(uint8_t*)0x7fff00200cfd = 0x0;
    *(uint8_t*)0x7fff00200cfc = 0x0;
    *(uint8_t*)0x7fff00200cfb = 0x0;
    *(uint8_t*)0x7fff00200cfa = 0x0;
    *(uint8_t*)0x7fff00200cf9 = 0x0;
    *(uint8_t*)0x7fff00200cf8 = 0x0;
    *(uint8_t*)0x7fff00200cf7 = 0x0;
    *(uint8_t*)0x7fff00200cf6 = 0x0;
    *(uint8_t*)0x7fff00200cf5 = 0x0;
    *(uint8_t*)0x7fff00200cf4 = 0x0;
    *(uint8_t*)0x7fff00200cf3 = 0x0;
    *(uint8_t*)0x7fff00200cf2 = 0x0;
    *(uint8_t*)0x7fff00200cf1 = 0x0;
    *(uint128_t*)0x7fff00200cf0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200d0f = 0x0;
    *(uint8_t*)0x7fff00200d0e = 0x0;
    *(uint8_t*)0x7fff00200d0d = 0x0;
    *(uint8_t*)0x7fff00200d0c = 0x0;
    *(uint8_t*)0x7fff00200d0b = 0x0;
    *(uint8_t*)0x7fff00200d0a = 0x0;
    *(uint8_t*)0x7fff00200d09 = 0x0;
    *(uint8_t*)0x7fff00200d08 = 0x0;
    *(uint8_t*)0x7fff00200d07 = 0x0;
    *(uint8_t*)0x7fff00200d06 = 0x0;
    *(uint8_t*)0x7fff00200d05 = 0x0;
    *(uint8_t*)0x7fff00200d04 = 0x0;
    *(uint8_t*)0x7fff00200d03 = 0x0;
    *(uint8_t*)0x7fff00200d02 = 0x0;
    *(uint8_t*)0x7fff00200d01 = 0x0;
    *(uint128_t*)0x7fff00200d00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200d1f = 0x0;
    *(uint8_t*)0x7fff00200d1e = 0x0;
    *(uint8_t*)0x7fff00200d1d = 0x0;
    *(uint8_t*)0x7fff00200d1c = 0x0;
    *(uint8_t*)0x7fff00200d1b = 0x0;
    *(uint8_t*)0x7fff00200d1a = 0x0;
    *(uint8_t*)0x7fff00200d19 = 0x0;
    *(uint8_t*)0x7fff00200d18 = 0x0;
    *(uint8_t*)0x7fff00200d17 = 0x0;
    *(uint8_t*)0x7fff00200d16 = 0x0;
    *(uint8_t*)0x7fff00200d15 = 0x0;
    *(uint8_t*)0x7fff00200d14 = 0x0;
    *(uint8_t*)0x7fff00200d13 = 0x0;
    *(uint8_t*)0x7fff00200d12 = 0x0;
    *(uint8_t*)0x7fff00200d11 = 0x0;
    *(uint128_t*)0x7fff00200d10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t237;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200d2f = 0x0;
    *(uint8_t*)0x7fff00200d2e = 0x0;
    *(uint8_t*)0x7fff00200d2d = 0x0;
    *(uint8_t*)0x7fff00200d2c = 0x0;
    *(uint8_t*)0x7fff00200d2b = 0x0;
    *(uint8_t*)0x7fff00200d2a = 0x0;
    *(uint8_t*)0x7fff00200d29 = 0x0;
    *(uint8_t*)0x7fff00200d28 = 0x0;
    *(uint8_t*)0x7fff00200d27 = 0x0;
    *(uint8_t*)0x7fff00200d26 = 0x0;
    *(uint8_t*)0x7fff00200d25 = 0x0;
    *(uint8_t*)0x7fff00200d24 = 0x0;
    *(uint8_t*)0x7fff00200d23 = 0x0;
    *(uint8_t*)0x7fff00200d22 = 0x0;
    *(uint8_t*)0x7fff00200d21 = 0x0;
    *(uint128_t*)0x7fff00200d20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200d3f = 0x0;
    *(uint8_t*)0x7fff00200d3e = 0x0;
    *(uint8_t*)0x7fff00200d3d = 0x0;
    *(uint8_t*)0x7fff00200d3c = 0x0;
    *(uint8_t*)0x7fff00200d3b = 0x0;
    *(uint8_t*)0x7fff00200d3a = 0x0;
    *(uint8_t*)0x7fff00200d39 = 0x0;
    *(uint8_t*)0x7fff00200d38 = 0x0;
    *(uint8_t*)0x7fff00200d37 = 0x0;
    *(uint8_t*)0x7fff00200d36 = 0x0;
    *(uint8_t*)0x7fff00200d35 = 0x0;
    *(uint8_t*)0x7fff00200d34 = 0x0;
    *(uint8_t*)0x7fff00200d33 = 0x0;
    *(uint8_t*)0x7fff00200d32 = 0x0;
    *(uint8_t*)0x7fff00200d31 = 0x0;
    *(uint128_t*)0x7fff00200d30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200d4f = 0x0;
    *(uint8_t*)0x7fff00200d4e = 0x0;
    *(uint8_t*)0x7fff00200d4d = 0x0;
    *(uint8_t*)0x7fff00200d4c = 0x0;
    *(uint8_t*)0x7fff00200d4b = 0x0;
    *(uint8_t*)0x7fff00200d4a = 0x0;
    *(uint8_t*)0x7fff00200d49 = 0x0;
    *(uint8_t*)0x7fff00200d48 = 0x0;
    *(uint8_t*)0x7fff00200d47 = 0x0;
    *(uint8_t*)0x7fff00200d46 = 0x0;
    *(uint8_t*)0x7fff00200d45 = 0x0;
    *(uint8_t*)0x7fff00200d44 = 0x0;
    *(uint8_t*)0x7fff00200d43 = 0x0;
    *(uint8_t*)0x7fff00200d42 = 0x0;
    *(uint8_t*)0x7fff00200d41 = 0x0;
    *(uint128_t*)0x7fff00200d40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200d5f = 0x0;
    *(uint8_t*)0x7fff00200d5e = 0x0;
    *(uint8_t*)0x7fff00200d5d = 0x0;
    *(uint8_t*)0x7fff00200d5c = 0x0;
    *(uint8_t*)0x7fff00200d5b = 0x0;
    *(uint8_t*)0x7fff00200d5a = 0x0;
    *(uint8_t*)0x7fff00200d59 = 0x0;
    *(uint8_t*)0x7fff00200d58 = 0x0;
    *(uint8_t*)0x7fff00200d57 = 0x0;
    *(uint8_t*)0x7fff00200d56 = 0x0;
    *(uint8_t*)0x7fff00200d55 = 0x0;
    *(uint8_t*)0x7fff00200d54 = 0x0;
    *(uint8_t*)0x7fff00200d53 = 0x0;
    *(uint8_t*)0x7fff00200d52 = 0x0;
    *(uint8_t*)0x7fff00200d51 = 0x0;
    *(uint128_t*)0x7fff00200d50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200d6f = 0x0;
    *(uint8_t*)0x7fff00200d6e = 0x0;
    *(uint8_t*)0x7fff00200d6d = 0x0;
    *(uint8_t*)0x7fff00200d6c = 0x0;
    *(uint8_t*)0x7fff00200d6b = 0x0;
    *(uint8_t*)0x7fff00200d6a = 0x0;
    *(uint8_t*)0x7fff00200d69 = 0x0;
    *(uint8_t*)0x7fff00200d68 = 0x0;
    *(uint8_t*)0x7fff00200d67 = 0x0;
    *(uint8_t*)0x7fff00200d66 = 0x0;
    *(uint8_t*)0x7fff00200d65 = 0x0;
    *(uint8_t*)0x7fff00200d64 = 0x0;
    *(uint8_t*)0x7fff00200d63 = 0x0;
    *(uint8_t*)0x7fff00200d62 = 0x0;
    *(uint8_t*)0x7fff00200d61 = 0x0;
    *(uint128_t*)0x7fff00200d60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200d7f = 0x0;
    *(uint8_t*)0x7fff00200d7e = 0x0;
    *(uint8_t*)0x7fff00200d7d = 0x0;
    *(uint8_t*)0x7fff00200d7c = 0x0;
    *(uint8_t*)0x7fff00200d7b = 0x0;
    *(uint8_t*)0x7fff00200d7a = 0x0;
    *(uint8_t*)0x7fff00200d79 = 0x0;
    *(uint8_t*)0x7fff00200d78 = 0x0;
    *(uint8_t*)0x7fff00200d77 = 0x0;
    *(uint8_t*)0x7fff00200d76 = 0x0;
    *(uint8_t*)0x7fff00200d75 = 0x0;
    *(uint8_t*)0x7fff00200d74 = 0x0;
    *(uint8_t*)0x7fff00200d73 = 0x0;
    *(uint8_t*)0x7fff00200d72 = 0x0;
    *(uint8_t*)0x7fff00200d71 = 0x0;
    *(uint128_t*)0x7fff00200d70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200d8f = 0x0;
    *(uint8_t*)0x7fff00200d8e = 0x0;
    *(uint8_t*)0x7fff00200d8d = 0x0;
    *(uint8_t*)0x7fff00200d8c = 0x0;
    *(uint8_t*)0x7fff00200d8b = 0x0;
    *(uint8_t*)0x7fff00200d8a = 0x0;
    *(uint8_t*)0x7fff00200d89 = 0x0;
    *(uint8_t*)0x7fff00200d88 = 0x0;
    *(uint8_t*)0x7fff00200d87 = 0x0;
    *(uint8_t*)0x7fff00200d86 = 0x0;
    *(uint8_t*)0x7fff00200d85 = 0x0;
    *(uint8_t*)0x7fff00200d84 = 0x0;
    *(uint8_t*)0x7fff00200d83 = 0x0;
    *(uint8_t*)0x7fff00200d82 = 0x0;
    *(uint8_t*)0x7fff00200d81 = 0x0;
    *(uint128_t*)0x7fff00200d80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200d9f = 0x0;
    *(uint8_t*)0x7fff00200d9e = 0x0;
    *(uint8_t*)0x7fff00200d9d = 0x0;
    *(uint8_t*)0x7fff00200d9c = 0x0;
    *(uint8_t*)0x7fff00200d9b = 0x0;
    *(uint8_t*)0x7fff00200d9a = 0x0;
    *(uint8_t*)0x7fff00200d99 = 0x0;
    *(uint8_t*)0x7fff00200d98 = 0x0;
    *(uint8_t*)0x7fff00200d97 = 0x0;
    *(uint8_t*)0x7fff00200d96 = 0x0;
    *(uint8_t*)0x7fff00200d95 = 0x0;
    *(uint8_t*)0x7fff00200d94 = 0x0;
    *(uint8_t*)0x7fff00200d93 = 0x0;
    *(uint8_t*)0x7fff00200d92 = 0x0;
    *(uint8_t*)0x7fff00200d91 = 0x0;
    *(uint128_t*)0x7fff00200d90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t238;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200daf = 0x0;
    *(uint8_t*)0x7fff00200dae = 0x0;
    *(uint8_t*)0x7fff00200dad = 0x0;
    *(uint8_t*)0x7fff00200dac = 0x0;
    *(uint8_t*)0x7fff00200dab = 0x0;
    *(uint8_t*)0x7fff00200daa = 0x0;
    *(uint8_t*)0x7fff00200da9 = 0x0;
    *(uint8_t*)0x7fff00200da8 = 0x0;
    *(uint8_t*)0x7fff00200da7 = 0x0;
    *(uint8_t*)0x7fff00200da6 = 0x0;
    *(uint8_t*)0x7fff00200da5 = 0x0;
    *(uint8_t*)0x7fff00200da4 = 0x0;
    *(uint8_t*)0x7fff00200da3 = 0x0;
    *(uint8_t*)0x7fff00200da2 = 0x0;
    *(uint8_t*)0x7fff00200da1 = 0x0;
    *(uint128_t*)0x7fff00200da0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200dbf = 0x0;
    *(uint8_t*)0x7fff00200dbe = 0x0;
    *(uint8_t*)0x7fff00200dbd = 0x0;
    *(uint8_t*)0x7fff00200dbc = 0x0;
    *(uint8_t*)0x7fff00200dbb = 0x0;
    *(uint8_t*)0x7fff00200dba = 0x0;
    *(uint8_t*)0x7fff00200db9 = 0x0;
    *(uint8_t*)0x7fff00200db8 = 0x0;
    *(uint8_t*)0x7fff00200db7 = 0x0;
    *(uint8_t*)0x7fff00200db6 = 0x0;
    *(uint8_t*)0x7fff00200db5 = 0x0;
    *(uint8_t*)0x7fff00200db4 = 0x0;
    *(uint8_t*)0x7fff00200db3 = 0x0;
    *(uint8_t*)0x7fff00200db2 = 0x0;
    *(uint8_t*)0x7fff00200db1 = 0x0;
    *(uint128_t*)0x7fff00200db0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200dcf = 0x0;
    *(uint8_t*)0x7fff00200dce = 0x0;
    *(uint8_t*)0x7fff00200dcd = 0x0;
    *(uint8_t*)0x7fff00200dcc = 0x0;
    *(uint8_t*)0x7fff00200dcb = 0x0;
    *(uint8_t*)0x7fff00200dca = 0x0;
    *(uint8_t*)0x7fff00200dc9 = 0x0;
    *(uint8_t*)0x7fff00200dc8 = 0x0;
    *(uint8_t*)0x7fff00200dc7 = 0x0;
    *(uint8_t*)0x7fff00200dc6 = 0x0;
    *(uint8_t*)0x7fff00200dc5 = 0x0;
    *(uint8_t*)0x7fff00200dc4 = 0x0;
    *(uint8_t*)0x7fff00200dc3 = 0x0;
    *(uint8_t*)0x7fff00200dc2 = 0x0;
    *(uint8_t*)0x7fff00200dc1 = 0x0;
    *(uint128_t*)0x7fff00200dc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200ddf = 0x0;
    *(uint8_t*)0x7fff00200dde = 0x0;
    *(uint8_t*)0x7fff00200ddd = 0x0;
    *(uint8_t*)0x7fff00200ddc = 0x0;
    *(uint8_t*)0x7fff00200ddb = 0x0;
    *(uint8_t*)0x7fff00200dda = 0x0;
    *(uint8_t*)0x7fff00200dd9 = 0x0;
    *(uint8_t*)0x7fff00200dd8 = 0x0;
    *(uint8_t*)0x7fff00200dd7 = 0x0;
    *(uint8_t*)0x7fff00200dd6 = 0x0;
    *(uint8_t*)0x7fff00200dd5 = 0x0;
    *(uint8_t*)0x7fff00200dd4 = 0x0;
    *(uint8_t*)0x7fff00200dd3 = 0x0;
    *(uint8_t*)0x7fff00200dd2 = 0x0;
    *(uint8_t*)0x7fff00200dd1 = 0x0;
    *(uint128_t*)0x7fff00200dd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200def = 0x0;
    *(uint8_t*)0x7fff00200dee = 0x0;
    *(uint8_t*)0x7fff00200ded = 0x0;
    *(uint8_t*)0x7fff00200dec = 0x0;
    *(uint8_t*)0x7fff00200deb = 0x0;
    *(uint8_t*)0x7fff00200dea = 0x0;
    *(uint8_t*)0x7fff00200de9 = 0x0;
    *(uint8_t*)0x7fff00200de8 = 0x0;
    *(uint8_t*)0x7fff00200de7 = 0x0;
    *(uint8_t*)0x7fff00200de6 = 0x0;
    *(uint8_t*)0x7fff00200de5 = 0x0;
    *(uint8_t*)0x7fff00200de4 = 0x0;
    *(uint8_t*)0x7fff00200de3 = 0x0;
    *(uint8_t*)0x7fff00200de2 = 0x0;
    *(uint8_t*)0x7fff00200de1 = 0x0;
    *(uint128_t*)0x7fff00200de0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200dff = 0x0;
    *(uint8_t*)0x7fff00200dfe = 0x0;
    *(uint8_t*)0x7fff00200dfd = 0x0;
    *(uint8_t*)0x7fff00200dfc = 0x0;
    *(uint8_t*)0x7fff00200dfb = 0x0;
    *(uint8_t*)0x7fff00200dfa = 0x0;
    *(uint8_t*)0x7fff00200df9 = 0x0;
    *(uint8_t*)0x7fff00200df8 = 0x0;
    *(uint8_t*)0x7fff00200df7 = 0x0;
    *(uint8_t*)0x7fff00200df6 = 0x0;
    *(uint8_t*)0x7fff00200df5 = 0x0;
    *(uint8_t*)0x7fff00200df4 = 0x0;
    *(uint8_t*)0x7fff00200df3 = 0x0;
    *(uint8_t*)0x7fff00200df2 = 0x0;
    *(uint8_t*)0x7fff00200df1 = 0x0;
    *(uint128_t*)0x7fff00200df0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200e0f = 0x0;
    *(uint8_t*)0x7fff00200e0e = 0x0;
    *(uint8_t*)0x7fff00200e0d = 0x0;
    *(uint8_t*)0x7fff00200e0c = 0x0;
    *(uint8_t*)0x7fff00200e0b = 0x0;
    *(uint8_t*)0x7fff00200e0a = 0x0;
    *(uint8_t*)0x7fff00200e09 = 0x0;
    *(uint8_t*)0x7fff00200e08 = 0x0;
    *(uint8_t*)0x7fff00200e07 = 0x0;
    *(uint8_t*)0x7fff00200e06 = 0x0;
    *(uint8_t*)0x7fff00200e05 = 0x0;
    *(uint8_t*)0x7fff00200e04 = 0x0;
    *(uint8_t*)0x7fff00200e03 = 0x0;
    *(uint8_t*)0x7fff00200e02 = 0x0;
    *(uint8_t*)0x7fff00200e01 = 0x0;
    *(uint128_t*)0x7fff00200e00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200e1f = 0x0;
    *(uint8_t*)0x7fff00200e1e = 0x0;
    *(uint8_t*)0x7fff00200e1d = 0x0;
    *(uint8_t*)0x7fff00200e1c = 0x0;
    *(uint8_t*)0x7fff00200e1b = 0x0;
    *(uint8_t*)0x7fff00200e1a = 0x0;
    *(uint8_t*)0x7fff00200e19 = 0x0;
    *(uint8_t*)0x7fff00200e18 = 0x0;
    *(uint8_t*)0x7fff00200e17 = 0x0;
    *(uint8_t*)0x7fff00200e16 = 0x0;
    *(uint8_t*)0x7fff00200e15 = 0x0;
    *(uint8_t*)0x7fff00200e14 = 0x0;
    *(uint8_t*)0x7fff00200e13 = 0x0;
    *(uint8_t*)0x7fff00200e12 = 0x0;
    *(uint8_t*)0x7fff00200e11 = 0x0;
    *(uint128_t*)0x7fff00200e10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t239;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200e2f = 0x0;
    *(uint8_t*)0x7fff00200e2e = 0x0;
    *(uint8_t*)0x7fff00200e2d = 0x0;
    *(uint8_t*)0x7fff00200e2c = 0x0;
    *(uint8_t*)0x7fff00200e2b = 0x0;
    *(uint8_t*)0x7fff00200e2a = 0x0;
    *(uint8_t*)0x7fff00200e29 = 0x0;
    *(uint8_t*)0x7fff00200e28 = 0x0;
    *(uint8_t*)0x7fff00200e27 = 0x0;
    *(uint8_t*)0x7fff00200e26 = 0x0;
    *(uint8_t*)0x7fff00200e25 = 0x0;
    *(uint8_t*)0x7fff00200e24 = 0x0;
    *(uint8_t*)0x7fff00200e23 = 0x0;
    *(uint8_t*)0x7fff00200e22 = 0x0;
    *(uint8_t*)0x7fff00200e21 = 0x0;
    *(uint128_t*)0x7fff00200e20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200e3f = 0x0;
    *(uint8_t*)0x7fff00200e3e = 0x0;
    *(uint8_t*)0x7fff00200e3d = 0x0;
    *(uint8_t*)0x7fff00200e3c = 0x0;
    *(uint8_t*)0x7fff00200e3b = 0x0;
    *(uint8_t*)0x7fff00200e3a = 0x0;
    *(uint8_t*)0x7fff00200e39 = 0x0;
    *(uint8_t*)0x7fff00200e38 = 0x0;
    *(uint8_t*)0x7fff00200e37 = 0x0;
    *(uint8_t*)0x7fff00200e36 = 0x0;
    *(uint8_t*)0x7fff00200e35 = 0x0;
    *(uint8_t*)0x7fff00200e34 = 0x0;
    *(uint8_t*)0x7fff00200e33 = 0x0;
    *(uint8_t*)0x7fff00200e32 = 0x0;
    *(uint8_t*)0x7fff00200e31 = 0x0;
    *(uint128_t*)0x7fff00200e30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200e4f = 0x0;
    *(uint8_t*)0x7fff00200e4e = 0x0;
    *(uint8_t*)0x7fff00200e4d = 0x0;
    *(uint8_t*)0x7fff00200e4c = 0x0;
    *(uint8_t*)0x7fff00200e4b = 0x0;
    *(uint8_t*)0x7fff00200e4a = 0x0;
    *(uint8_t*)0x7fff00200e49 = 0x0;
    *(uint8_t*)0x7fff00200e48 = 0x0;
    *(uint8_t*)0x7fff00200e47 = 0x0;
    *(uint8_t*)0x7fff00200e46 = 0x0;
    *(uint8_t*)0x7fff00200e45 = 0x0;
    *(uint8_t*)0x7fff00200e44 = 0x0;
    *(uint8_t*)0x7fff00200e43 = 0x0;
    *(uint8_t*)0x7fff00200e42 = 0x0;
    *(uint8_t*)0x7fff00200e41 = 0x0;
    *(uint128_t*)0x7fff00200e40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200e5f = 0x0;
    *(uint8_t*)0x7fff00200e5e = 0x0;
    *(uint8_t*)0x7fff00200e5d = 0x0;
    *(uint8_t*)0x7fff00200e5c = 0x0;
    *(uint8_t*)0x7fff00200e5b = 0x0;
    *(uint8_t*)0x7fff00200e5a = 0x0;
    *(uint8_t*)0x7fff00200e59 = 0x0;
    *(uint8_t*)0x7fff00200e58 = 0x0;
    *(uint8_t*)0x7fff00200e57 = 0x0;
    *(uint8_t*)0x7fff00200e56 = 0x0;
    *(uint8_t*)0x7fff00200e55 = 0x0;
    *(uint8_t*)0x7fff00200e54 = 0x0;
    *(uint8_t*)0x7fff00200e53 = 0x0;
    *(uint8_t*)0x7fff00200e52 = 0x0;
    *(uint8_t*)0x7fff00200e51 = 0x0;
    *(uint128_t*)0x7fff00200e50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200e6f = 0x0;
    *(uint8_t*)0x7fff00200e6e = 0x0;
    *(uint8_t*)0x7fff00200e6d = 0x0;
    *(uint8_t*)0x7fff00200e6c = 0x0;
    *(uint8_t*)0x7fff00200e6b = 0x0;
    *(uint8_t*)0x7fff00200e6a = 0x0;
    *(uint8_t*)0x7fff00200e69 = 0x0;
    *(uint8_t*)0x7fff00200e68 = 0x0;
    *(uint8_t*)0x7fff00200e67 = 0x0;
    *(uint8_t*)0x7fff00200e66 = 0x0;
    *(uint8_t*)0x7fff00200e65 = 0x0;
    *(uint8_t*)0x7fff00200e64 = 0x0;
    *(uint8_t*)0x7fff00200e63 = 0x0;
    *(uint8_t*)0x7fff00200e62 = 0x0;
    *(uint8_t*)0x7fff00200e61 = 0x0;
    *(uint128_t*)0x7fff00200e60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200e7f = 0x0;
    *(uint8_t*)0x7fff00200e7e = 0x0;
    *(uint8_t*)0x7fff00200e7d = 0x0;
    *(uint8_t*)0x7fff00200e7c = 0x0;
    *(uint8_t*)0x7fff00200e7b = 0x0;
    *(uint8_t*)0x7fff00200e7a = 0x0;
    *(uint8_t*)0x7fff00200e79 = 0x0;
    *(uint8_t*)0x7fff00200e78 = 0x0;
    *(uint8_t*)0x7fff00200e77 = 0x0;
    *(uint8_t*)0x7fff00200e76 = 0x0;
    *(uint8_t*)0x7fff00200e75 = 0x0;
    *(uint8_t*)0x7fff00200e74 = 0x0;
    *(uint8_t*)0x7fff00200e73 = 0x0;
    *(uint8_t*)0x7fff00200e72 = 0x0;
    *(uint8_t*)0x7fff00200e71 = 0x0;
    *(uint128_t*)0x7fff00200e70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200e8f = 0x0;
    *(uint8_t*)0x7fff00200e8e = 0x0;
    *(uint8_t*)0x7fff00200e8d = 0x0;
    *(uint8_t*)0x7fff00200e8c = 0x0;
    *(uint8_t*)0x7fff00200e8b = 0x0;
    *(uint8_t*)0x7fff00200e8a = 0x0;
    *(uint8_t*)0x7fff00200e89 = 0x0;
    *(uint8_t*)0x7fff00200e88 = 0x0;
    *(uint8_t*)0x7fff00200e87 = 0x0;
    *(uint8_t*)0x7fff00200e86 = 0x0;
    *(uint8_t*)0x7fff00200e85 = 0x0;
    *(uint8_t*)0x7fff00200e84 = 0x0;
    *(uint8_t*)0x7fff00200e83 = 0x0;
    *(uint8_t*)0x7fff00200e82 = 0x0;
    *(uint8_t*)0x7fff00200e81 = 0x0;
    *(uint128_t*)0x7fff00200e80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200e9f = 0x0;
    *(uint8_t*)0x7fff00200e9e = 0x0;
    *(uint8_t*)0x7fff00200e9d = 0x0;
    *(uint8_t*)0x7fff00200e9c = 0x0;
    *(uint8_t*)0x7fff00200e9b = 0x0;
    *(uint8_t*)0x7fff00200e9a = 0x0;
    *(uint8_t*)0x7fff00200e99 = 0x0;
    *(uint8_t*)0x7fff00200e98 = 0x0;
    *(uint8_t*)0x7fff00200e97 = 0x0;
    *(uint8_t*)0x7fff00200e96 = 0x0;
    *(uint8_t*)0x7fff00200e95 = 0x0;
    *(uint8_t*)0x7fff00200e94 = 0x0;
    *(uint8_t*)0x7fff00200e93 = 0x0;
    *(uint8_t*)0x7fff00200e92 = 0x0;
    *(uint8_t*)0x7fff00200e91 = 0x0;
    *(uint128_t*)0x7fff00200e90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t240;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200eaf = 0x0;
    *(uint8_t*)0x7fff00200eae = 0x0;
    *(uint8_t*)0x7fff00200ead = 0x0;
    *(uint8_t*)0x7fff00200eac = 0x0;
    *(uint8_t*)0x7fff00200eab = 0x0;
    *(uint8_t*)0x7fff00200eaa = 0x0;
    *(uint8_t*)0x7fff00200ea9 = 0x0;
    *(uint8_t*)0x7fff00200ea8 = 0x0;
    *(uint8_t*)0x7fff00200ea7 = 0x0;
    *(uint8_t*)0x7fff00200ea6 = 0x0;
    *(uint8_t*)0x7fff00200ea5 = 0x0;
    *(uint8_t*)0x7fff00200ea4 = 0x0;
    *(uint8_t*)0x7fff00200ea3 = 0x0;
    *(uint8_t*)0x7fff00200ea2 = 0x0;
    *(uint8_t*)0x7fff00200ea1 = 0x0;
    *(uint128_t*)0x7fff00200ea0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200ebf = 0x0;
    *(uint8_t*)0x7fff00200ebe = 0x0;
    *(uint8_t*)0x7fff00200ebd = 0x0;
    *(uint8_t*)0x7fff00200ebc = 0x0;
    *(uint8_t*)0x7fff00200ebb = 0x0;
    *(uint8_t*)0x7fff00200eba = 0x0;
    *(uint8_t*)0x7fff00200eb9 = 0x0;
    *(uint8_t*)0x7fff00200eb8 = 0x0;
    *(uint8_t*)0x7fff00200eb7 = 0x0;
    *(uint8_t*)0x7fff00200eb6 = 0x0;
    *(uint8_t*)0x7fff00200eb5 = 0x0;
    *(uint8_t*)0x7fff00200eb4 = 0x0;
    *(uint8_t*)0x7fff00200eb3 = 0x0;
    *(uint8_t*)0x7fff00200eb2 = 0x0;
    *(uint8_t*)0x7fff00200eb1 = 0x0;
    *(uint128_t*)0x7fff00200eb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200ecf = 0x0;
    *(uint8_t*)0x7fff00200ece = 0x0;
    *(uint8_t*)0x7fff00200ecd = 0x0;
    *(uint8_t*)0x7fff00200ecc = 0x0;
    *(uint8_t*)0x7fff00200ecb = 0x0;
    *(uint8_t*)0x7fff00200eca = 0x0;
    *(uint8_t*)0x7fff00200ec9 = 0x0;
    *(uint8_t*)0x7fff00200ec8 = 0x0;
    *(uint8_t*)0x7fff00200ec7 = 0x0;
    *(uint8_t*)0x7fff00200ec6 = 0x0;
    *(uint8_t*)0x7fff00200ec5 = 0x0;
    *(uint8_t*)0x7fff00200ec4 = 0x0;
    *(uint8_t*)0x7fff00200ec3 = 0x0;
    *(uint8_t*)0x7fff00200ec2 = 0x0;
    *(uint8_t*)0x7fff00200ec1 = 0x0;
    *(uint128_t*)0x7fff00200ec0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200edf = 0x0;
    *(uint8_t*)0x7fff00200ede = 0x0;
    *(uint8_t*)0x7fff00200edd = 0x0;
    *(uint8_t*)0x7fff00200edc = 0x0;
    *(uint8_t*)0x7fff00200edb = 0x0;
    *(uint8_t*)0x7fff00200eda = 0x0;
    *(uint8_t*)0x7fff00200ed9 = 0x0;
    *(uint8_t*)0x7fff00200ed8 = 0x0;
    *(uint8_t*)0x7fff00200ed7 = 0x0;
    *(uint8_t*)0x7fff00200ed6 = 0x0;
    *(uint8_t*)0x7fff00200ed5 = 0x0;
    *(uint8_t*)0x7fff00200ed4 = 0x0;
    *(uint8_t*)0x7fff00200ed3 = 0x0;
    *(uint8_t*)0x7fff00200ed2 = 0x0;
    *(uint8_t*)0x7fff00200ed1 = 0x0;
    *(uint128_t*)0x7fff00200ed0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200eef = 0x0;
    *(uint8_t*)0x7fff00200eee = 0x0;
    *(uint8_t*)0x7fff00200eed = 0x0;
    *(uint8_t*)0x7fff00200eec = 0x0;
    *(uint8_t*)0x7fff00200eeb = 0x0;
    *(uint8_t*)0x7fff00200eea = 0x0;
    *(uint8_t*)0x7fff00200ee9 = 0x0;
    *(uint8_t*)0x7fff00200ee8 = 0x0;
    *(uint8_t*)0x7fff00200ee7 = 0x0;
    *(uint8_t*)0x7fff00200ee6 = 0x0;
    *(uint8_t*)0x7fff00200ee5 = 0x0;
    *(uint8_t*)0x7fff00200ee4 = 0x0;
    *(uint8_t*)0x7fff00200ee3 = 0x0;
    *(uint8_t*)0x7fff00200ee2 = 0x0;
    *(uint8_t*)0x7fff00200ee1 = 0x0;
    *(uint128_t*)0x7fff00200ee0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200eff = 0x0;
    *(uint8_t*)0x7fff00200efe = 0x0;
    *(uint8_t*)0x7fff00200efd = 0x0;
    *(uint8_t*)0x7fff00200efc = 0x0;
    *(uint8_t*)0x7fff00200efb = 0x0;
    *(uint8_t*)0x7fff00200efa = 0x0;
    *(uint8_t*)0x7fff00200ef9 = 0x0;
    *(uint8_t*)0x7fff00200ef8 = 0x0;
    *(uint8_t*)0x7fff00200ef7 = 0x0;
    *(uint8_t*)0x7fff00200ef6 = 0x0;
    *(uint8_t*)0x7fff00200ef5 = 0x0;
    *(uint8_t*)0x7fff00200ef4 = 0x0;
    *(uint8_t*)0x7fff00200ef3 = 0x0;
    *(uint8_t*)0x7fff00200ef2 = 0x0;
    *(uint8_t*)0x7fff00200ef1 = 0x0;
    *(uint128_t*)0x7fff00200ef0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200f0f = 0x0;
    *(uint8_t*)0x7fff00200f0e = 0x0;
    *(uint8_t*)0x7fff00200f0d = 0x0;
    *(uint8_t*)0x7fff00200f0c = 0x0;
    *(uint8_t*)0x7fff00200f0b = 0x0;
    *(uint8_t*)0x7fff00200f0a = 0x0;
    *(uint8_t*)0x7fff00200f09 = 0x0;
    *(uint8_t*)0x7fff00200f08 = 0x0;
    *(uint8_t*)0x7fff00200f07 = 0x0;
    *(uint8_t*)0x7fff00200f06 = 0x0;
    *(uint8_t*)0x7fff00200f05 = 0x0;
    *(uint8_t*)0x7fff00200f04 = 0x0;
    *(uint8_t*)0x7fff00200f03 = 0x0;
    *(uint8_t*)0x7fff00200f02 = 0x0;
    *(uint8_t*)0x7fff00200f01 = 0x0;
    *(uint128_t*)0x7fff00200f00 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200f1f = 0x0;
    *(uint8_t*)0x7fff00200f1e = 0x0;
    *(uint8_t*)0x7fff00200f1d = 0x0;
    *(uint8_t*)0x7fff00200f1c = 0x0;
    *(uint8_t*)0x7fff00200f1b = 0x0;
    *(uint8_t*)0x7fff00200f1a = 0x0;
    *(uint8_t*)0x7fff00200f19 = 0x0;
    *(uint8_t*)0x7fff00200f18 = 0x0;
    *(uint8_t*)0x7fff00200f17 = 0x0;
    *(uint8_t*)0x7fff00200f16 = 0x0;
    *(uint8_t*)0x7fff00200f15 = 0x0;
    *(uint8_t*)0x7fff00200f14 = 0x0;
    *(uint8_t*)0x7fff00200f13 = 0x0;
    *(uint8_t*)0x7fff00200f12 = 0x0;
    *(uint8_t*)0x7fff00200f11 = 0x0;
    *(uint128_t*)0x7fff00200f10 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t241;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200f2f = 0x0;
    *(uint8_t*)0x7fff00200f2e = 0x0;
    *(uint8_t*)0x7fff00200f2d = 0x0;
    *(uint8_t*)0x7fff00200f2c = 0x0;
    *(uint8_t*)0x7fff00200f2b = 0x0;
    *(uint8_t*)0x7fff00200f2a = 0x0;
    *(uint8_t*)0x7fff00200f29 = 0x0;
    *(uint8_t*)0x7fff00200f28 = 0x0;
    *(uint8_t*)0x7fff00200f27 = 0x0;
    *(uint8_t*)0x7fff00200f26 = 0x0;
    *(uint8_t*)0x7fff00200f25 = 0x0;
    *(uint8_t*)0x7fff00200f24 = 0x0;
    *(uint8_t*)0x7fff00200f23 = 0x0;
    *(uint8_t*)0x7fff00200f22 = 0x0;
    *(uint8_t*)0x7fff00200f21 = 0x0;
    *(uint128_t*)0x7fff00200f20 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200f3f = 0x0;
    *(uint8_t*)0x7fff00200f3e = 0x0;
    *(uint8_t*)0x7fff00200f3d = 0x0;
    *(uint8_t*)0x7fff00200f3c = 0x0;
    *(uint8_t*)0x7fff00200f3b = 0x0;
    *(uint8_t*)0x7fff00200f3a = 0x0;
    *(uint8_t*)0x7fff00200f39 = 0x0;
    *(uint8_t*)0x7fff00200f38 = 0x0;
    *(uint8_t*)0x7fff00200f37 = 0x0;
    *(uint8_t*)0x7fff00200f36 = 0x0;
    *(uint8_t*)0x7fff00200f35 = 0x0;
    *(uint8_t*)0x7fff00200f34 = 0x0;
    *(uint8_t*)0x7fff00200f33 = 0x0;
    *(uint8_t*)0x7fff00200f32 = 0x0;
    *(uint8_t*)0x7fff00200f31 = 0x0;
    *(uint128_t*)0x7fff00200f30 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200f4f = 0x0;
    *(uint8_t*)0x7fff00200f4e = 0x0;
    *(uint8_t*)0x7fff00200f4d = 0x0;
    *(uint8_t*)0x7fff00200f4c = 0x0;
    *(uint8_t*)0x7fff00200f4b = 0x0;
    *(uint8_t*)0x7fff00200f4a = 0x0;
    *(uint8_t*)0x7fff00200f49 = 0x0;
    *(uint8_t*)0x7fff00200f48 = 0x0;
    *(uint8_t*)0x7fff00200f47 = 0x0;
    *(uint8_t*)0x7fff00200f46 = 0x0;
    *(uint8_t*)0x7fff00200f45 = 0x0;
    *(uint8_t*)0x7fff00200f44 = 0x0;
    *(uint8_t*)0x7fff00200f43 = 0x0;
    *(uint8_t*)0x7fff00200f42 = 0x0;
    *(uint8_t*)0x7fff00200f41 = 0x0;
    *(uint128_t*)0x7fff00200f40 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200f5f = 0x0;
    *(uint8_t*)0x7fff00200f5e = 0x0;
    *(uint8_t*)0x7fff00200f5d = 0x0;
    *(uint8_t*)0x7fff00200f5c = 0x0;
    *(uint8_t*)0x7fff00200f5b = 0x0;
    *(uint8_t*)0x7fff00200f5a = 0x0;
    *(uint8_t*)0x7fff00200f59 = 0x0;
    *(uint8_t*)0x7fff00200f58 = 0x0;
    *(uint8_t*)0x7fff00200f57 = 0x0;
    *(uint8_t*)0x7fff00200f56 = 0x0;
    *(uint8_t*)0x7fff00200f55 = 0x0;
    *(uint8_t*)0x7fff00200f54 = 0x0;
    *(uint8_t*)0x7fff00200f53 = 0x0;
    *(uint8_t*)0x7fff00200f52 = 0x0;
    *(uint8_t*)0x7fff00200f51 = 0x0;
    *(uint128_t*)0x7fff00200f50 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200f6f = 0x0;
    *(uint8_t*)0x7fff00200f6e = 0x0;
    *(uint8_t*)0x7fff00200f6d = 0x0;
    *(uint8_t*)0x7fff00200f6c = 0x0;
    *(uint8_t*)0x7fff00200f6b = 0x0;
    *(uint8_t*)0x7fff00200f6a = 0x0;
    *(uint8_t*)0x7fff00200f69 = 0x0;
    *(uint8_t*)0x7fff00200f68 = 0x0;
    *(uint8_t*)0x7fff00200f67 = 0x0;
    *(uint8_t*)0x7fff00200f66 = 0x0;
    *(uint8_t*)0x7fff00200f65 = 0x0;
    *(uint8_t*)0x7fff00200f64 = 0x0;
    *(uint8_t*)0x7fff00200f63 = 0x0;
    *(uint8_t*)0x7fff00200f62 = 0x0;
    *(uint8_t*)0x7fff00200f61 = 0x0;
    *(uint128_t*)0x7fff00200f60 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200f7f = 0x0;
    *(uint8_t*)0x7fff00200f7e = 0x0;
    *(uint8_t*)0x7fff00200f7d = 0x0;
    *(uint8_t*)0x7fff00200f7c = 0x0;
    *(uint8_t*)0x7fff00200f7b = 0x0;
    *(uint8_t*)0x7fff00200f7a = 0x0;
    *(uint8_t*)0x7fff00200f79 = 0x0;
    *(uint8_t*)0x7fff00200f78 = 0x0;
    *(uint8_t*)0x7fff00200f77 = 0x0;
    *(uint8_t*)0x7fff00200f76 = 0x0;
    *(uint8_t*)0x7fff00200f75 = 0x0;
    *(uint8_t*)0x7fff00200f74 = 0x0;
    *(uint8_t*)0x7fff00200f73 = 0x0;
    *(uint8_t*)0x7fff00200f72 = 0x0;
    *(uint8_t*)0x7fff00200f71 = 0x0;
    *(uint128_t*)0x7fff00200f70 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff00200f8f = 0x0;
    *(uint8_t*)0x7fff00200f8e = 0x0;
    *(uint8_t*)0x7fff00200f8d = 0x0;
    *(uint8_t*)0x7fff00200f8c = 0x0;
    *(uint8_t*)0x7fff00200f8b = 0x0;
    *(uint8_t*)0x7fff00200f8a = 0x0;
    *(uint8_t*)0x7fff00200f89 = 0x0;
    *(uint8_t*)0x7fff00200f88 = 0x0;
    *(uint8_t*)0x7fff00200f87 = 0x0;
    *(uint8_t*)0x7fff00200f86 = 0x0;
    *(uint8_t*)0x7fff00200f85 = 0x0;
    *(uint8_t*)0x7fff00200f84 = 0x0;
    *(uint8_t*)0x7fff00200f83 = 0x0;
    *(uint8_t*)0x7fff00200f82 = 0x0;
    *(uint8_t*)0x7fff00200f81 = 0x0;
    *(uint128_t*)0x7fff00200f80 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff00200f9f = 0x0;
    *(uint8_t*)0x7fff00200f9e = 0x0;
    *(uint8_t*)0x7fff00200f9d = 0x0;
    *(uint8_t*)0x7fff00200f9c = 0x0;
    *(uint8_t*)0x7fff00200f9b = 0x0;
    *(uint8_t*)0x7fff00200f9a = 0x0;
    *(uint8_t*)0x7fff00200f99 = 0x0;
    *(uint8_t*)0x7fff00200f98 = 0x0;
    *(uint8_t*)0x7fff00200f97 = 0x0;
    *(uint8_t*)0x7fff00200f96 = 0x0;
    *(uint8_t*)0x7fff00200f95 = 0x0;
    *(uint8_t*)0x7fff00200f94 = 0x0;
    *(uint8_t*)0x7fff00200f93 = 0x0;
    *(uint8_t*)0x7fff00200f92 = 0x0;
    *(uint8_t*)0x7fff00200f91 = 0x0;
    *(uint128_t*)0x7fff00200f90 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t242;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff00200faf = 0x0;
    *(uint8_t*)0x7fff00200fae = 0x0;
    *(uint8_t*)0x7fff00200fad = 0x0;
    *(uint8_t*)0x7fff00200fac = 0x0;
    *(uint8_t*)0x7fff00200fab = 0x0;
    *(uint8_t*)0x7fff00200faa = 0x0;
    *(uint8_t*)0x7fff00200fa9 = 0x0;
    *(uint8_t*)0x7fff00200fa8 = 0x0;
    *(uint8_t*)0x7fff00200fa7 = 0x0;
    *(uint8_t*)0x7fff00200fa6 = 0x0;
    *(uint8_t*)0x7fff00200fa5 = 0x0;
    *(uint8_t*)0x7fff00200fa4 = 0x0;
    *(uint8_t*)0x7fff00200fa3 = 0x0;
    *(uint8_t*)0x7fff00200fa2 = 0x0;
    *(uint8_t*)0x7fff00200fa1 = 0x0;
    *(uint128_t*)0x7fff00200fa0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff00200fbf = 0x0;
    *(uint8_t*)0x7fff00200fbe = 0x0;
    *(uint8_t*)0x7fff00200fbd = 0x0;
    *(uint8_t*)0x7fff00200fbc = 0x0;
    *(uint8_t*)0x7fff00200fbb = 0x0;
    *(uint8_t*)0x7fff00200fba = 0x0;
    *(uint8_t*)0x7fff00200fb9 = 0x0;
    *(uint8_t*)0x7fff00200fb8 = 0x0;
    *(uint8_t*)0x7fff00200fb7 = 0x0;
    *(uint8_t*)0x7fff00200fb6 = 0x0;
    *(uint8_t*)0x7fff00200fb5 = 0x0;
    *(uint8_t*)0x7fff00200fb4 = 0x0;
    *(uint8_t*)0x7fff00200fb3 = 0x0;
    *(uint8_t*)0x7fff00200fb2 = 0x0;
    *(uint8_t*)0x7fff00200fb1 = 0x0;
    *(uint128_t*)0x7fff00200fb0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff00200fcf = 0x0;
    *(uint8_t*)0x7fff00200fce = 0x0;
    *(uint8_t*)0x7fff00200fcd = 0x0;
    *(uint8_t*)0x7fff00200fcc = 0x0;
    *(uint8_t*)0x7fff00200fcb = 0x0;
    *(uint8_t*)0x7fff00200fca = 0x0;
    *(uint8_t*)0x7fff00200fc9 = 0x0;
    *(uint8_t*)0x7fff00200fc8 = 0x0;
    *(uint8_t*)0x7fff00200fc7 = 0x0;
    *(uint8_t*)0x7fff00200fc6 = 0x0;
    *(uint8_t*)0x7fff00200fc5 = 0x0;
    *(uint8_t*)0x7fff00200fc4 = 0x0;
    *(uint8_t*)0x7fff00200fc3 = 0x0;
    *(uint8_t*)0x7fff00200fc2 = 0x0;
    *(uint8_t*)0x7fff00200fc1 = 0x0;
    *(uint128_t*)0x7fff00200fc0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff00200fdf = 0x0;
    *(uint8_t*)0x7fff00200fde = 0x0;
    *(uint8_t*)0x7fff00200fdd = 0x0;
    *(uint8_t*)0x7fff00200fdc = 0x0;
    *(uint8_t*)0x7fff00200fdb = 0x0;
    *(uint8_t*)0x7fff00200fda = 0x0;
    *(uint8_t*)0x7fff00200fd9 = 0x0;
    *(uint8_t*)0x7fff00200fd8 = 0x0;
    *(uint8_t*)0x7fff00200fd7 = 0x0;
    *(uint8_t*)0x7fff00200fd6 = 0x0;
    *(uint8_t*)0x7fff00200fd5 = 0x0;
    *(uint8_t*)0x7fff00200fd4 = 0x0;
    *(uint8_t*)0x7fff00200fd3 = 0x0;
    *(uint8_t*)0x7fff00200fd2 = 0x0;
    *(uint8_t*)0x7fff00200fd1 = 0x0;
    *(uint128_t*)0x7fff00200fd0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff00200fef = 0x0;
    *(uint8_t*)0x7fff00200fee = 0x0;
    *(uint8_t*)0x7fff00200fed = 0x0;
    *(uint8_t*)0x7fff00200fec = 0x0;
    *(uint8_t*)0x7fff00200feb = 0x0;
    *(uint8_t*)0x7fff00200fea = 0x0;
    *(uint8_t*)0x7fff00200fe9 = 0x0;
    *(uint8_t*)0x7fff00200fe8 = 0x0;
    *(uint8_t*)0x7fff00200fe7 = 0x0;
    *(uint8_t*)0x7fff00200fe6 = 0x0;
    *(uint8_t*)0x7fff00200fe5 = 0x0;
    *(uint8_t*)0x7fff00200fe4 = 0x0;
    *(uint8_t*)0x7fff00200fe3 = 0x0;
    *(uint8_t*)0x7fff00200fe2 = 0x0;
    *(uint8_t*)0x7fff00200fe1 = 0x0;
    *(uint128_t*)0x7fff00200fe0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff00200fff = 0x0;
    *(uint8_t*)0x7fff00200ffe = 0x0;
    *(uint8_t*)0x7fff00200ffd = 0x0;
    *(uint8_t*)0x7fff00200ffc = 0x0;
    *(uint8_t*)0x7fff00200ffb = 0x0;
    *(uint8_t*)0x7fff00200ffa = 0x0;
    *(uint8_t*)0x7fff00200ff9 = 0x0;
    *(uint8_t*)0x7fff00200ff8 = 0x0;
    *(uint8_t*)0x7fff00200ff7 = 0x0;
    *(uint8_t*)0x7fff00200ff6 = 0x0;
    *(uint8_t*)0x7fff00200ff5 = 0x0;
    *(uint8_t*)0x7fff00200ff4 = 0x0;
    *(uint8_t*)0x7fff00200ff3 = 0x0;
    *(uint8_t*)0x7fff00200ff2 = 0x0;
    *(uint8_t*)0x7fff00200ff1 = 0x0;
    *(uint128_t*)0x7fff00200ff0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020100f = 0x0;
    *(uint8_t*)0x7fff0020100e = 0x0;
    *(uint8_t*)0x7fff0020100d = 0x0;
    *(uint8_t*)0x7fff0020100c = 0x0;
    *(uint8_t*)0x7fff0020100b = 0x0;
    *(uint8_t*)0x7fff0020100a = 0x0;
    *(uint8_t*)0x7fff00201009 = 0x0;
    *(uint8_t*)0x7fff00201008 = 0x0;
    *(uint8_t*)0x7fff00201007 = 0x0;
    *(uint8_t*)0x7fff00201006 = 0x0;
    *(uint8_t*)0x7fff00201005 = 0x0;
    *(uint8_t*)0x7fff00201004 = 0x0;
    *(uint8_t*)0x7fff00201003 = 0x0;
    *(uint8_t*)0x7fff00201002 = 0x0;
    *(uint8_t*)0x7fff00201001 = 0x0;
    *(uint128_t*)0x7fff00201000 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020101f = 0x0;
    *(uint8_t*)0x7fff0020101e = 0x0;
    *(uint8_t*)0x7fff0020101d = 0x0;
    *(uint8_t*)0x7fff0020101c = 0x0;
    *(uint8_t*)0x7fff0020101b = 0x0;
    *(uint8_t*)0x7fff0020101a = 0x0;
    *(uint8_t*)0x7fff00201019 = 0x0;
    *(uint8_t*)0x7fff00201018 = 0x0;
    *(uint8_t*)0x7fff00201017 = 0x0;
    *(uint8_t*)0x7fff00201016 = 0x0;
    *(uint8_t*)0x7fff00201015 = 0x0;
    *(uint8_t*)0x7fff00201014 = 0x0;
    *(uint8_t*)0x7fff00201013 = 0x0;
    *(uint8_t*)0x7fff00201012 = 0x0;
    *(uint8_t*)0x7fff00201011 = 0x0;
    *(uint128_t*)0x7fff00201010 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t243;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020102f = 0x0;
    *(uint8_t*)0x7fff0020102e = 0x0;
    *(uint8_t*)0x7fff0020102d = 0x0;
    *(uint8_t*)0x7fff0020102c = 0x0;
    *(uint8_t*)0x7fff0020102b = 0x0;
    *(uint8_t*)0x7fff0020102a = 0x0;
    *(uint8_t*)0x7fff00201029 = 0x0;
    *(uint8_t*)0x7fff00201028 = 0x0;
    *(uint8_t*)0x7fff00201027 = 0x0;
    *(uint8_t*)0x7fff00201026 = 0x0;
    *(uint8_t*)0x7fff00201025 = 0x0;
    *(uint8_t*)0x7fff00201024 = 0x0;
    *(uint8_t*)0x7fff00201023 = 0x0;
    *(uint8_t*)0x7fff00201022 = 0x0;
    *(uint8_t*)0x7fff00201021 = 0x0;
    *(uint128_t*)0x7fff00201020 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020103f = 0x0;
    *(uint8_t*)0x7fff0020103e = 0x0;
    *(uint8_t*)0x7fff0020103d = 0x0;
    *(uint8_t*)0x7fff0020103c = 0x0;
    *(uint8_t*)0x7fff0020103b = 0x0;
    *(uint8_t*)0x7fff0020103a = 0x0;
    *(uint8_t*)0x7fff00201039 = 0x0;
    *(uint8_t*)0x7fff00201038 = 0x0;
    *(uint8_t*)0x7fff00201037 = 0x0;
    *(uint8_t*)0x7fff00201036 = 0x0;
    *(uint8_t*)0x7fff00201035 = 0x0;
    *(uint8_t*)0x7fff00201034 = 0x0;
    *(uint8_t*)0x7fff00201033 = 0x0;
    *(uint8_t*)0x7fff00201032 = 0x0;
    *(uint8_t*)0x7fff00201031 = 0x0;
    *(uint128_t*)0x7fff00201030 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020104f = 0x0;
    *(uint8_t*)0x7fff0020104e = 0x0;
    *(uint8_t*)0x7fff0020104d = 0x0;
    *(uint8_t*)0x7fff0020104c = 0x0;
    *(uint8_t*)0x7fff0020104b = 0x0;
    *(uint8_t*)0x7fff0020104a = 0x0;
    *(uint8_t*)0x7fff00201049 = 0x0;
    *(uint8_t*)0x7fff00201048 = 0x0;
    *(uint8_t*)0x7fff00201047 = 0x0;
    *(uint8_t*)0x7fff00201046 = 0x0;
    *(uint8_t*)0x7fff00201045 = 0x0;
    *(uint8_t*)0x7fff00201044 = 0x0;
    *(uint8_t*)0x7fff00201043 = 0x0;
    *(uint8_t*)0x7fff00201042 = 0x0;
    *(uint8_t*)0x7fff00201041 = 0x0;
    *(uint128_t*)0x7fff00201040 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020105f = 0x0;
    *(uint8_t*)0x7fff0020105e = 0x0;
    *(uint8_t*)0x7fff0020105d = 0x0;
    *(uint8_t*)0x7fff0020105c = 0x0;
    *(uint8_t*)0x7fff0020105b = 0x0;
    *(uint8_t*)0x7fff0020105a = 0x0;
    *(uint8_t*)0x7fff00201059 = 0x0;
    *(uint8_t*)0x7fff00201058 = 0x0;
    *(uint8_t*)0x7fff00201057 = 0x0;
    *(uint8_t*)0x7fff00201056 = 0x0;
    *(uint8_t*)0x7fff00201055 = 0x0;
    *(uint8_t*)0x7fff00201054 = 0x0;
    *(uint8_t*)0x7fff00201053 = 0x0;
    *(uint8_t*)0x7fff00201052 = 0x0;
    *(uint8_t*)0x7fff00201051 = 0x0;
    *(uint128_t*)0x7fff00201050 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020106f = 0x0;
    *(uint8_t*)0x7fff0020106e = 0x0;
    *(uint8_t*)0x7fff0020106d = 0x0;
    *(uint8_t*)0x7fff0020106c = 0x0;
    *(uint8_t*)0x7fff0020106b = 0x0;
    *(uint8_t*)0x7fff0020106a = 0x0;
    *(uint8_t*)0x7fff00201069 = 0x0;
    *(uint8_t*)0x7fff00201068 = 0x0;
    *(uint8_t*)0x7fff00201067 = 0x0;
    *(uint8_t*)0x7fff00201066 = 0x0;
    *(uint8_t*)0x7fff00201065 = 0x0;
    *(uint8_t*)0x7fff00201064 = 0x0;
    *(uint8_t*)0x7fff00201063 = 0x0;
    *(uint8_t*)0x7fff00201062 = 0x0;
    *(uint8_t*)0x7fff00201061 = 0x0;
    *(uint128_t*)0x7fff00201060 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020107f = 0x0;
    *(uint8_t*)0x7fff0020107e = 0x0;
    *(uint8_t*)0x7fff0020107d = 0x0;
    *(uint8_t*)0x7fff0020107c = 0x0;
    *(uint8_t*)0x7fff0020107b = 0x0;
    *(uint8_t*)0x7fff0020107a = 0x0;
    *(uint8_t*)0x7fff00201079 = 0x0;
    *(uint8_t*)0x7fff00201078 = 0x0;
    *(uint8_t*)0x7fff00201077 = 0x0;
    *(uint8_t*)0x7fff00201076 = 0x0;
    *(uint8_t*)0x7fff00201075 = 0x0;
    *(uint8_t*)0x7fff00201074 = 0x0;
    *(uint8_t*)0x7fff00201073 = 0x0;
    *(uint8_t*)0x7fff00201072 = 0x0;
    *(uint8_t*)0x7fff00201071 = 0x0;
    *(uint128_t*)0x7fff00201070 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020108f = 0x0;
    *(uint8_t*)0x7fff0020108e = 0x0;
    *(uint8_t*)0x7fff0020108d = 0x0;
    *(uint8_t*)0x7fff0020108c = 0x0;
    *(uint8_t*)0x7fff0020108b = 0x0;
    *(uint8_t*)0x7fff0020108a = 0x0;
    *(uint8_t*)0x7fff00201089 = 0x0;
    *(uint8_t*)0x7fff00201088 = 0x0;
    *(uint8_t*)0x7fff00201087 = 0x0;
    *(uint8_t*)0x7fff00201086 = 0x0;
    *(uint8_t*)0x7fff00201085 = 0x0;
    *(uint8_t*)0x7fff00201084 = 0x0;
    *(uint8_t*)0x7fff00201083 = 0x0;
    *(uint8_t*)0x7fff00201082 = 0x0;
    *(uint8_t*)0x7fff00201081 = 0x0;
    *(uint128_t*)0x7fff00201080 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020109f = 0x0;
    *(uint8_t*)0x7fff0020109e = 0x0;
    *(uint8_t*)0x7fff0020109d = 0x0;
    *(uint8_t*)0x7fff0020109c = 0x0;
    *(uint8_t*)0x7fff0020109b = 0x0;
    *(uint8_t*)0x7fff0020109a = 0x0;
    *(uint8_t*)0x7fff00201099 = 0x0;
    *(uint8_t*)0x7fff00201098 = 0x0;
    *(uint8_t*)0x7fff00201097 = 0x0;
    *(uint8_t*)0x7fff00201096 = 0x0;
    *(uint8_t*)0x7fff00201095 = 0x0;
    *(uint8_t*)0x7fff00201094 = 0x0;
    *(uint8_t*)0x7fff00201093 = 0x0;
    *(uint8_t*)0x7fff00201092 = 0x0;
    *(uint8_t*)0x7fff00201091 = 0x0;
    *(uint128_t*)0x7fff00201090 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t244;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002010af = 0x0;
    *(uint8_t*)0x7fff002010ae = 0x0;
    *(uint8_t*)0x7fff002010ad = 0x0;
    *(uint8_t*)0x7fff002010ac = 0x0;
    *(uint8_t*)0x7fff002010ab = 0x0;
    *(uint8_t*)0x7fff002010aa = 0x0;
    *(uint8_t*)0x7fff002010a9 = 0x0;
    *(uint8_t*)0x7fff002010a8 = 0x0;
    *(uint8_t*)0x7fff002010a7 = 0x0;
    *(uint8_t*)0x7fff002010a6 = 0x0;
    *(uint8_t*)0x7fff002010a5 = 0x0;
    *(uint8_t*)0x7fff002010a4 = 0x0;
    *(uint8_t*)0x7fff002010a3 = 0x0;
    *(uint8_t*)0x7fff002010a2 = 0x0;
    *(uint8_t*)0x7fff002010a1 = 0x0;
    *(uint128_t*)0x7fff002010a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002010bf = 0x0;
    *(uint8_t*)0x7fff002010be = 0x0;
    *(uint8_t*)0x7fff002010bd = 0x0;
    *(uint8_t*)0x7fff002010bc = 0x0;
    *(uint8_t*)0x7fff002010bb = 0x0;
    *(uint8_t*)0x7fff002010ba = 0x0;
    *(uint8_t*)0x7fff002010b9 = 0x0;
    *(uint8_t*)0x7fff002010b8 = 0x0;
    *(uint8_t*)0x7fff002010b7 = 0x0;
    *(uint8_t*)0x7fff002010b6 = 0x0;
    *(uint8_t*)0x7fff002010b5 = 0x0;
    *(uint8_t*)0x7fff002010b4 = 0x0;
    *(uint8_t*)0x7fff002010b3 = 0x0;
    *(uint8_t*)0x7fff002010b2 = 0x0;
    *(uint8_t*)0x7fff002010b1 = 0x0;
    *(uint128_t*)0x7fff002010b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002010cf = 0x0;
    *(uint8_t*)0x7fff002010ce = 0x0;
    *(uint8_t*)0x7fff002010cd = 0x0;
    *(uint8_t*)0x7fff002010cc = 0x0;
    *(uint8_t*)0x7fff002010cb = 0x0;
    *(uint8_t*)0x7fff002010ca = 0x0;
    *(uint8_t*)0x7fff002010c9 = 0x0;
    *(uint8_t*)0x7fff002010c8 = 0x0;
    *(uint8_t*)0x7fff002010c7 = 0x0;
    *(uint8_t*)0x7fff002010c6 = 0x0;
    *(uint8_t*)0x7fff002010c5 = 0x0;
    *(uint8_t*)0x7fff002010c4 = 0x0;
    *(uint8_t*)0x7fff002010c3 = 0x0;
    *(uint8_t*)0x7fff002010c2 = 0x0;
    *(uint8_t*)0x7fff002010c1 = 0x0;
    *(uint128_t*)0x7fff002010c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002010df = 0x0;
    *(uint8_t*)0x7fff002010de = 0x0;
    *(uint8_t*)0x7fff002010dd = 0x0;
    *(uint8_t*)0x7fff002010dc = 0x0;
    *(uint8_t*)0x7fff002010db = 0x0;
    *(uint8_t*)0x7fff002010da = 0x0;
    *(uint8_t*)0x7fff002010d9 = 0x0;
    *(uint8_t*)0x7fff002010d8 = 0x0;
    *(uint8_t*)0x7fff002010d7 = 0x0;
    *(uint8_t*)0x7fff002010d6 = 0x0;
    *(uint8_t*)0x7fff002010d5 = 0x0;
    *(uint8_t*)0x7fff002010d4 = 0x0;
    *(uint8_t*)0x7fff002010d3 = 0x0;
    *(uint8_t*)0x7fff002010d2 = 0x0;
    *(uint8_t*)0x7fff002010d1 = 0x0;
    *(uint128_t*)0x7fff002010d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002010ef = 0x0;
    *(uint8_t*)0x7fff002010ee = 0x0;
    *(uint8_t*)0x7fff002010ed = 0x0;
    *(uint8_t*)0x7fff002010ec = 0x0;
    *(uint8_t*)0x7fff002010eb = 0x0;
    *(uint8_t*)0x7fff002010ea = 0x0;
    *(uint8_t*)0x7fff002010e9 = 0x0;
    *(uint8_t*)0x7fff002010e8 = 0x0;
    *(uint8_t*)0x7fff002010e7 = 0x0;
    *(uint8_t*)0x7fff002010e6 = 0x0;
    *(uint8_t*)0x7fff002010e5 = 0x0;
    *(uint8_t*)0x7fff002010e4 = 0x0;
    *(uint8_t*)0x7fff002010e3 = 0x0;
    *(uint8_t*)0x7fff002010e2 = 0x0;
    *(uint8_t*)0x7fff002010e1 = 0x0;
    *(uint128_t*)0x7fff002010e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002010ff = 0x0;
    *(uint8_t*)0x7fff002010fe = 0x0;
    *(uint8_t*)0x7fff002010fd = 0x0;
    *(uint8_t*)0x7fff002010fc = 0x0;
    *(uint8_t*)0x7fff002010fb = 0x0;
    *(uint8_t*)0x7fff002010fa = 0x0;
    *(uint8_t*)0x7fff002010f9 = 0x0;
    *(uint8_t*)0x7fff002010f8 = 0x0;
    *(uint8_t*)0x7fff002010f7 = 0x0;
    *(uint8_t*)0x7fff002010f6 = 0x0;
    *(uint8_t*)0x7fff002010f5 = 0x0;
    *(uint8_t*)0x7fff002010f4 = 0x0;
    *(uint8_t*)0x7fff002010f3 = 0x0;
    *(uint8_t*)0x7fff002010f2 = 0x0;
    *(uint8_t*)0x7fff002010f1 = 0x0;
    *(uint128_t*)0x7fff002010f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020110f = 0x0;
    *(uint8_t*)0x7fff0020110e = 0x0;
    *(uint8_t*)0x7fff0020110d = 0x0;
    *(uint8_t*)0x7fff0020110c = 0x0;
    *(uint8_t*)0x7fff0020110b = 0x0;
    *(uint8_t*)0x7fff0020110a = 0x0;
    *(uint8_t*)0x7fff00201109 = 0x0;
    *(uint8_t*)0x7fff00201108 = 0x0;
    *(uint8_t*)0x7fff00201107 = 0x0;
    *(uint8_t*)0x7fff00201106 = 0x0;
    *(uint8_t*)0x7fff00201105 = 0x0;
    *(uint8_t*)0x7fff00201104 = 0x0;
    *(uint8_t*)0x7fff00201103 = 0x0;
    *(uint8_t*)0x7fff00201102 = 0x0;
    *(uint8_t*)0x7fff00201101 = 0x0;
    *(uint128_t*)0x7fff00201100 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020111f = 0x0;
    *(uint8_t*)0x7fff0020111e = 0x0;
    *(uint8_t*)0x7fff0020111d = 0x0;
    *(uint8_t*)0x7fff0020111c = 0x0;
    *(uint8_t*)0x7fff0020111b = 0x0;
    *(uint8_t*)0x7fff0020111a = 0x0;
    *(uint8_t*)0x7fff00201119 = 0x0;
    *(uint8_t*)0x7fff00201118 = 0x0;
    *(uint8_t*)0x7fff00201117 = 0x0;
    *(uint8_t*)0x7fff00201116 = 0x0;
    *(uint8_t*)0x7fff00201115 = 0x0;
    *(uint8_t*)0x7fff00201114 = 0x0;
    *(uint8_t*)0x7fff00201113 = 0x0;
    *(uint8_t*)0x7fff00201112 = 0x0;
    *(uint8_t*)0x7fff00201111 = 0x0;
    *(uint128_t*)0x7fff00201110 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t245;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020112f = 0x0;
    *(uint8_t*)0x7fff0020112e = 0x0;
    *(uint8_t*)0x7fff0020112d = 0x0;
    *(uint8_t*)0x7fff0020112c = 0x0;
    *(uint8_t*)0x7fff0020112b = 0x0;
    *(uint8_t*)0x7fff0020112a = 0x0;
    *(uint8_t*)0x7fff00201129 = 0x0;
    *(uint8_t*)0x7fff00201128 = 0x0;
    *(uint8_t*)0x7fff00201127 = 0x0;
    *(uint8_t*)0x7fff00201126 = 0x0;
    *(uint8_t*)0x7fff00201125 = 0x0;
    *(uint8_t*)0x7fff00201124 = 0x0;
    *(uint8_t*)0x7fff00201123 = 0x0;
    *(uint8_t*)0x7fff00201122 = 0x0;
    *(uint8_t*)0x7fff00201121 = 0x0;
    *(uint128_t*)0x7fff00201120 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020113f = 0x0;
    *(uint8_t*)0x7fff0020113e = 0x0;
    *(uint8_t*)0x7fff0020113d = 0x0;
    *(uint8_t*)0x7fff0020113c = 0x0;
    *(uint8_t*)0x7fff0020113b = 0x0;
    *(uint8_t*)0x7fff0020113a = 0x0;
    *(uint8_t*)0x7fff00201139 = 0x0;
    *(uint8_t*)0x7fff00201138 = 0x0;
    *(uint8_t*)0x7fff00201137 = 0x0;
    *(uint8_t*)0x7fff00201136 = 0x0;
    *(uint8_t*)0x7fff00201135 = 0x0;
    *(uint8_t*)0x7fff00201134 = 0x0;
    *(uint8_t*)0x7fff00201133 = 0x0;
    *(uint8_t*)0x7fff00201132 = 0x0;
    *(uint8_t*)0x7fff00201131 = 0x0;
    *(uint128_t*)0x7fff00201130 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020114f = 0x0;
    *(uint8_t*)0x7fff0020114e = 0x0;
    *(uint8_t*)0x7fff0020114d = 0x0;
    *(uint8_t*)0x7fff0020114c = 0x0;
    *(uint8_t*)0x7fff0020114b = 0x0;
    *(uint8_t*)0x7fff0020114a = 0x0;
    *(uint8_t*)0x7fff00201149 = 0x0;
    *(uint8_t*)0x7fff00201148 = 0x0;
    *(uint8_t*)0x7fff00201147 = 0x0;
    *(uint8_t*)0x7fff00201146 = 0x0;
    *(uint8_t*)0x7fff00201145 = 0x0;
    *(uint8_t*)0x7fff00201144 = 0x0;
    *(uint8_t*)0x7fff00201143 = 0x0;
    *(uint8_t*)0x7fff00201142 = 0x0;
    *(uint8_t*)0x7fff00201141 = 0x0;
    *(uint128_t*)0x7fff00201140 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020115f = 0x0;
    *(uint8_t*)0x7fff0020115e = 0x0;
    *(uint8_t*)0x7fff0020115d = 0x0;
    *(uint8_t*)0x7fff0020115c = 0x0;
    *(uint8_t*)0x7fff0020115b = 0x0;
    *(uint8_t*)0x7fff0020115a = 0x0;
    *(uint8_t*)0x7fff00201159 = 0x0;
    *(uint8_t*)0x7fff00201158 = 0x0;
    *(uint8_t*)0x7fff00201157 = 0x0;
    *(uint8_t*)0x7fff00201156 = 0x0;
    *(uint8_t*)0x7fff00201155 = 0x0;
    *(uint8_t*)0x7fff00201154 = 0x0;
    *(uint8_t*)0x7fff00201153 = 0x0;
    *(uint8_t*)0x7fff00201152 = 0x0;
    *(uint8_t*)0x7fff00201151 = 0x0;
    *(uint128_t*)0x7fff00201150 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020116f = 0x0;
    *(uint8_t*)0x7fff0020116e = 0x0;
    *(uint8_t*)0x7fff0020116d = 0x0;
    *(uint8_t*)0x7fff0020116c = 0x0;
    *(uint8_t*)0x7fff0020116b = 0x0;
    *(uint8_t*)0x7fff0020116a = 0x0;
    *(uint8_t*)0x7fff00201169 = 0x0;
    *(uint8_t*)0x7fff00201168 = 0x0;
    *(uint8_t*)0x7fff00201167 = 0x0;
    *(uint8_t*)0x7fff00201166 = 0x0;
    *(uint8_t*)0x7fff00201165 = 0x0;
    *(uint8_t*)0x7fff00201164 = 0x0;
    *(uint8_t*)0x7fff00201163 = 0x0;
    *(uint8_t*)0x7fff00201162 = 0x0;
    *(uint8_t*)0x7fff00201161 = 0x0;
    *(uint128_t*)0x7fff00201160 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020117f = 0x0;
    *(uint8_t*)0x7fff0020117e = 0x0;
    *(uint8_t*)0x7fff0020117d = 0x0;
    *(uint8_t*)0x7fff0020117c = 0x0;
    *(uint8_t*)0x7fff0020117b = 0x0;
    *(uint8_t*)0x7fff0020117a = 0x0;
    *(uint8_t*)0x7fff00201179 = 0x0;
    *(uint8_t*)0x7fff00201178 = 0x0;
    *(uint8_t*)0x7fff00201177 = 0x0;
    *(uint8_t*)0x7fff00201176 = 0x0;
    *(uint8_t*)0x7fff00201175 = 0x0;
    *(uint8_t*)0x7fff00201174 = 0x0;
    *(uint8_t*)0x7fff00201173 = 0x0;
    *(uint8_t*)0x7fff00201172 = 0x0;
    *(uint8_t*)0x7fff00201171 = 0x0;
    *(uint128_t*)0x7fff00201170 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020118f = 0x0;
    *(uint8_t*)0x7fff0020118e = 0x0;
    *(uint8_t*)0x7fff0020118d = 0x0;
    *(uint8_t*)0x7fff0020118c = 0x0;
    *(uint8_t*)0x7fff0020118b = 0x0;
    *(uint8_t*)0x7fff0020118a = 0x0;
    *(uint8_t*)0x7fff00201189 = 0x0;
    *(uint8_t*)0x7fff00201188 = 0x0;
    *(uint8_t*)0x7fff00201187 = 0x0;
    *(uint8_t*)0x7fff00201186 = 0x0;
    *(uint8_t*)0x7fff00201185 = 0x0;
    *(uint8_t*)0x7fff00201184 = 0x0;
    *(uint8_t*)0x7fff00201183 = 0x0;
    *(uint8_t*)0x7fff00201182 = 0x0;
    *(uint8_t*)0x7fff00201181 = 0x0;
    *(uint128_t*)0x7fff00201180 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020119f = 0x0;
    *(uint8_t*)0x7fff0020119e = 0x0;
    *(uint8_t*)0x7fff0020119d = 0x0;
    *(uint8_t*)0x7fff0020119c = 0x0;
    *(uint8_t*)0x7fff0020119b = 0x0;
    *(uint8_t*)0x7fff0020119a = 0x0;
    *(uint8_t*)0x7fff00201199 = 0x0;
    *(uint8_t*)0x7fff00201198 = 0x0;
    *(uint8_t*)0x7fff00201197 = 0x0;
    *(uint8_t*)0x7fff00201196 = 0x0;
    *(uint8_t*)0x7fff00201195 = 0x0;
    *(uint8_t*)0x7fff00201194 = 0x0;
    *(uint8_t*)0x7fff00201193 = 0x0;
    *(uint8_t*)0x7fff00201192 = 0x0;
    *(uint8_t*)0x7fff00201191 = 0x0;
    *(uint128_t*)0x7fff00201190 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t246;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002011af = 0x0;
    *(uint8_t*)0x7fff002011ae = 0x0;
    *(uint8_t*)0x7fff002011ad = 0x0;
    *(uint8_t*)0x7fff002011ac = 0x0;
    *(uint8_t*)0x7fff002011ab = 0x0;
    *(uint8_t*)0x7fff002011aa = 0x0;
    *(uint8_t*)0x7fff002011a9 = 0x0;
    *(uint8_t*)0x7fff002011a8 = 0x0;
    *(uint8_t*)0x7fff002011a7 = 0x0;
    *(uint8_t*)0x7fff002011a6 = 0x0;
    *(uint8_t*)0x7fff002011a5 = 0x0;
    *(uint8_t*)0x7fff002011a4 = 0x0;
    *(uint8_t*)0x7fff002011a3 = 0x0;
    *(uint8_t*)0x7fff002011a2 = 0x0;
    *(uint8_t*)0x7fff002011a1 = 0x0;
    *(uint128_t*)0x7fff002011a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002011bf = 0x0;
    *(uint8_t*)0x7fff002011be = 0x0;
    *(uint8_t*)0x7fff002011bd = 0x0;
    *(uint8_t*)0x7fff002011bc = 0x0;
    *(uint8_t*)0x7fff002011bb = 0x0;
    *(uint8_t*)0x7fff002011ba = 0x0;
    *(uint8_t*)0x7fff002011b9 = 0x0;
    *(uint8_t*)0x7fff002011b8 = 0x0;
    *(uint8_t*)0x7fff002011b7 = 0x0;
    *(uint8_t*)0x7fff002011b6 = 0x0;
    *(uint8_t*)0x7fff002011b5 = 0x0;
    *(uint8_t*)0x7fff002011b4 = 0x0;
    *(uint8_t*)0x7fff002011b3 = 0x0;
    *(uint8_t*)0x7fff002011b2 = 0x0;
    *(uint8_t*)0x7fff002011b1 = 0x0;
    *(uint128_t*)0x7fff002011b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002011cf = 0x0;
    *(uint8_t*)0x7fff002011ce = 0x0;
    *(uint8_t*)0x7fff002011cd = 0x0;
    *(uint8_t*)0x7fff002011cc = 0x0;
    *(uint8_t*)0x7fff002011cb = 0x0;
    *(uint8_t*)0x7fff002011ca = 0x0;
    *(uint8_t*)0x7fff002011c9 = 0x0;
    *(uint8_t*)0x7fff002011c8 = 0x0;
    *(uint8_t*)0x7fff002011c7 = 0x0;
    *(uint8_t*)0x7fff002011c6 = 0x0;
    *(uint8_t*)0x7fff002011c5 = 0x0;
    *(uint8_t*)0x7fff002011c4 = 0x0;
    *(uint8_t*)0x7fff002011c3 = 0x0;
    *(uint8_t*)0x7fff002011c2 = 0x0;
    *(uint8_t*)0x7fff002011c1 = 0x0;
    *(uint128_t*)0x7fff002011c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002011df = 0x0;
    *(uint8_t*)0x7fff002011de = 0x0;
    *(uint8_t*)0x7fff002011dd = 0x0;
    *(uint8_t*)0x7fff002011dc = 0x0;
    *(uint8_t*)0x7fff002011db = 0x0;
    *(uint8_t*)0x7fff002011da = 0x0;
    *(uint8_t*)0x7fff002011d9 = 0x0;
    *(uint8_t*)0x7fff002011d8 = 0x0;
    *(uint8_t*)0x7fff002011d7 = 0x0;
    *(uint8_t*)0x7fff002011d6 = 0x0;
    *(uint8_t*)0x7fff002011d5 = 0x0;
    *(uint8_t*)0x7fff002011d4 = 0x0;
    *(uint8_t*)0x7fff002011d3 = 0x0;
    *(uint8_t*)0x7fff002011d2 = 0x0;
    *(uint8_t*)0x7fff002011d1 = 0x0;
    *(uint128_t*)0x7fff002011d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002011ef = 0x0;
    *(uint8_t*)0x7fff002011ee = 0x0;
    *(uint8_t*)0x7fff002011ed = 0x0;
    *(uint8_t*)0x7fff002011ec = 0x0;
    *(uint8_t*)0x7fff002011eb = 0x0;
    *(uint8_t*)0x7fff002011ea = 0x0;
    *(uint8_t*)0x7fff002011e9 = 0x0;
    *(uint8_t*)0x7fff002011e8 = 0x0;
    *(uint8_t*)0x7fff002011e7 = 0x0;
    *(uint8_t*)0x7fff002011e6 = 0x0;
    *(uint8_t*)0x7fff002011e5 = 0x0;
    *(uint8_t*)0x7fff002011e4 = 0x0;
    *(uint8_t*)0x7fff002011e3 = 0x0;
    *(uint8_t*)0x7fff002011e2 = 0x0;
    *(uint8_t*)0x7fff002011e1 = 0x0;
    *(uint128_t*)0x7fff002011e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002011ff = 0x0;
    *(uint8_t*)0x7fff002011fe = 0x0;
    *(uint8_t*)0x7fff002011fd = 0x0;
    *(uint8_t*)0x7fff002011fc = 0x0;
    *(uint8_t*)0x7fff002011fb = 0x0;
    *(uint8_t*)0x7fff002011fa = 0x0;
    *(uint8_t*)0x7fff002011f9 = 0x0;
    *(uint8_t*)0x7fff002011f8 = 0x0;
    *(uint8_t*)0x7fff002011f7 = 0x0;
    *(uint8_t*)0x7fff002011f6 = 0x0;
    *(uint8_t*)0x7fff002011f5 = 0x0;
    *(uint8_t*)0x7fff002011f4 = 0x0;
    *(uint8_t*)0x7fff002011f3 = 0x0;
    *(uint8_t*)0x7fff002011f2 = 0x0;
    *(uint8_t*)0x7fff002011f1 = 0x0;
    *(uint128_t*)0x7fff002011f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020120f = 0x0;
    *(uint8_t*)0x7fff0020120e = 0x0;
    *(uint8_t*)0x7fff0020120d = 0x0;
    *(uint8_t*)0x7fff0020120c = 0x0;
    *(uint8_t*)0x7fff0020120b = 0x0;
    *(uint8_t*)0x7fff0020120a = 0x0;
    *(uint8_t*)0x7fff00201209 = 0x0;
    *(uint8_t*)0x7fff00201208 = 0x0;
    *(uint8_t*)0x7fff00201207 = 0x0;
    *(uint8_t*)0x7fff00201206 = 0x0;
    *(uint8_t*)0x7fff00201205 = 0x0;
    *(uint8_t*)0x7fff00201204 = 0x0;
    *(uint8_t*)0x7fff00201203 = 0x0;
    *(uint8_t*)0x7fff00201202 = 0x0;
    *(uint8_t*)0x7fff00201201 = 0x0;
    *(uint128_t*)0x7fff00201200 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020121f = 0x0;
    *(uint8_t*)0x7fff0020121e = 0x0;
    *(uint8_t*)0x7fff0020121d = 0x0;
    *(uint8_t*)0x7fff0020121c = 0x0;
    *(uint8_t*)0x7fff0020121b = 0x0;
    *(uint8_t*)0x7fff0020121a = 0x0;
    *(uint8_t*)0x7fff00201219 = 0x0;
    *(uint8_t*)0x7fff00201218 = 0x0;
    *(uint8_t*)0x7fff00201217 = 0x0;
    *(uint8_t*)0x7fff00201216 = 0x0;
    *(uint8_t*)0x7fff00201215 = 0x0;
    *(uint8_t*)0x7fff00201214 = 0x0;
    *(uint8_t*)0x7fff00201213 = 0x0;
    *(uint8_t*)0x7fff00201212 = 0x0;
    *(uint8_t*)0x7fff00201211 = 0x0;
    *(uint128_t*)0x7fff00201210 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t247;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020122f = 0x0;
    *(uint8_t*)0x7fff0020122e = 0x0;
    *(uint8_t*)0x7fff0020122d = 0x0;
    *(uint8_t*)0x7fff0020122c = 0x0;
    *(uint8_t*)0x7fff0020122b = 0x0;
    *(uint8_t*)0x7fff0020122a = 0x0;
    *(uint8_t*)0x7fff00201229 = 0x0;
    *(uint8_t*)0x7fff00201228 = 0x0;
    *(uint8_t*)0x7fff00201227 = 0x0;
    *(uint8_t*)0x7fff00201226 = 0x0;
    *(uint8_t*)0x7fff00201225 = 0x0;
    *(uint8_t*)0x7fff00201224 = 0x0;
    *(uint8_t*)0x7fff00201223 = 0x0;
    *(uint8_t*)0x7fff00201222 = 0x0;
    *(uint8_t*)0x7fff00201221 = 0x0;
    *(uint128_t*)0x7fff00201220 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020123f = 0x0;
    *(uint8_t*)0x7fff0020123e = 0x0;
    *(uint8_t*)0x7fff0020123d = 0x0;
    *(uint8_t*)0x7fff0020123c = 0x0;
    *(uint8_t*)0x7fff0020123b = 0x0;
    *(uint8_t*)0x7fff0020123a = 0x0;
    *(uint8_t*)0x7fff00201239 = 0x0;
    *(uint8_t*)0x7fff00201238 = 0x0;
    *(uint8_t*)0x7fff00201237 = 0x0;
    *(uint8_t*)0x7fff00201236 = 0x0;
    *(uint8_t*)0x7fff00201235 = 0x0;
    *(uint8_t*)0x7fff00201234 = 0x0;
    *(uint8_t*)0x7fff00201233 = 0x0;
    *(uint8_t*)0x7fff00201232 = 0x0;
    *(uint8_t*)0x7fff00201231 = 0x0;
    *(uint128_t*)0x7fff00201230 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020124f = 0x0;
    *(uint8_t*)0x7fff0020124e = 0x0;
    *(uint8_t*)0x7fff0020124d = 0x0;
    *(uint8_t*)0x7fff0020124c = 0x0;
    *(uint8_t*)0x7fff0020124b = 0x0;
    *(uint8_t*)0x7fff0020124a = 0x0;
    *(uint8_t*)0x7fff00201249 = 0x0;
    *(uint8_t*)0x7fff00201248 = 0x0;
    *(uint8_t*)0x7fff00201247 = 0x0;
    *(uint8_t*)0x7fff00201246 = 0x0;
    *(uint8_t*)0x7fff00201245 = 0x0;
    *(uint8_t*)0x7fff00201244 = 0x0;
    *(uint8_t*)0x7fff00201243 = 0x0;
    *(uint8_t*)0x7fff00201242 = 0x0;
    *(uint8_t*)0x7fff00201241 = 0x0;
    *(uint128_t*)0x7fff00201240 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020125f = 0x0;
    *(uint8_t*)0x7fff0020125e = 0x0;
    *(uint8_t*)0x7fff0020125d = 0x0;
    *(uint8_t*)0x7fff0020125c = 0x0;
    *(uint8_t*)0x7fff0020125b = 0x0;
    *(uint8_t*)0x7fff0020125a = 0x0;
    *(uint8_t*)0x7fff00201259 = 0x0;
    *(uint8_t*)0x7fff00201258 = 0x0;
    *(uint8_t*)0x7fff00201257 = 0x0;
    *(uint8_t*)0x7fff00201256 = 0x0;
    *(uint8_t*)0x7fff00201255 = 0x0;
    *(uint8_t*)0x7fff00201254 = 0x0;
    *(uint8_t*)0x7fff00201253 = 0x0;
    *(uint8_t*)0x7fff00201252 = 0x0;
    *(uint8_t*)0x7fff00201251 = 0x0;
    *(uint128_t*)0x7fff00201250 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020126f = 0x0;
    *(uint8_t*)0x7fff0020126e = 0x0;
    *(uint8_t*)0x7fff0020126d = 0x0;
    *(uint8_t*)0x7fff0020126c = 0x0;
    *(uint8_t*)0x7fff0020126b = 0x0;
    *(uint8_t*)0x7fff0020126a = 0x0;
    *(uint8_t*)0x7fff00201269 = 0x0;
    *(uint8_t*)0x7fff00201268 = 0x0;
    *(uint8_t*)0x7fff00201267 = 0x0;
    *(uint8_t*)0x7fff00201266 = 0x0;
    *(uint8_t*)0x7fff00201265 = 0x0;
    *(uint8_t*)0x7fff00201264 = 0x0;
    *(uint8_t*)0x7fff00201263 = 0x0;
    *(uint8_t*)0x7fff00201262 = 0x0;
    *(uint8_t*)0x7fff00201261 = 0x0;
    *(uint128_t*)0x7fff00201260 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020127f = 0x0;
    *(uint8_t*)0x7fff0020127e = 0x0;
    *(uint8_t*)0x7fff0020127d = 0x0;
    *(uint8_t*)0x7fff0020127c = 0x0;
    *(uint8_t*)0x7fff0020127b = 0x0;
    *(uint8_t*)0x7fff0020127a = 0x0;
    *(uint8_t*)0x7fff00201279 = 0x0;
    *(uint8_t*)0x7fff00201278 = 0x0;
    *(uint8_t*)0x7fff00201277 = 0x0;
    *(uint8_t*)0x7fff00201276 = 0x0;
    *(uint8_t*)0x7fff00201275 = 0x0;
    *(uint8_t*)0x7fff00201274 = 0x0;
    *(uint8_t*)0x7fff00201273 = 0x0;
    *(uint8_t*)0x7fff00201272 = 0x0;
    *(uint8_t*)0x7fff00201271 = 0x0;
    *(uint128_t*)0x7fff00201270 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020128f = 0x0;
    *(uint8_t*)0x7fff0020128e = 0x0;
    *(uint8_t*)0x7fff0020128d = 0x0;
    *(uint8_t*)0x7fff0020128c = 0x0;
    *(uint8_t*)0x7fff0020128b = 0x0;
    *(uint8_t*)0x7fff0020128a = 0x0;
    *(uint8_t*)0x7fff00201289 = 0x0;
    *(uint8_t*)0x7fff00201288 = 0x0;
    *(uint8_t*)0x7fff00201287 = 0x0;
    *(uint8_t*)0x7fff00201286 = 0x0;
    *(uint8_t*)0x7fff00201285 = 0x0;
    *(uint8_t*)0x7fff00201284 = 0x0;
    *(uint8_t*)0x7fff00201283 = 0x0;
    *(uint8_t*)0x7fff00201282 = 0x0;
    *(uint8_t*)0x7fff00201281 = 0x0;
    *(uint128_t*)0x7fff00201280 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020129f = 0x0;
    *(uint8_t*)0x7fff0020129e = 0x0;
    *(uint8_t*)0x7fff0020129d = 0x0;
    *(uint8_t*)0x7fff0020129c = 0x0;
    *(uint8_t*)0x7fff0020129b = 0x0;
    *(uint8_t*)0x7fff0020129a = 0x0;
    *(uint8_t*)0x7fff00201299 = 0x0;
    *(uint8_t*)0x7fff00201298 = 0x0;
    *(uint8_t*)0x7fff00201297 = 0x0;
    *(uint8_t*)0x7fff00201296 = 0x0;
    *(uint8_t*)0x7fff00201295 = 0x0;
    *(uint8_t*)0x7fff00201294 = 0x0;
    *(uint8_t*)0x7fff00201293 = 0x0;
    *(uint8_t*)0x7fff00201292 = 0x0;
    *(uint8_t*)0x7fff00201291 = 0x0;
    *(uint128_t*)0x7fff00201290 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t248;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002012af = 0x0;
    *(uint8_t*)0x7fff002012ae = 0x0;
    *(uint8_t*)0x7fff002012ad = 0x0;
    *(uint8_t*)0x7fff002012ac = 0x0;
    *(uint8_t*)0x7fff002012ab = 0x0;
    *(uint8_t*)0x7fff002012aa = 0x0;
    *(uint8_t*)0x7fff002012a9 = 0x0;
    *(uint8_t*)0x7fff002012a8 = 0x0;
    *(uint8_t*)0x7fff002012a7 = 0x0;
    *(uint8_t*)0x7fff002012a6 = 0x0;
    *(uint8_t*)0x7fff002012a5 = 0x0;
    *(uint8_t*)0x7fff002012a4 = 0x0;
    *(uint8_t*)0x7fff002012a3 = 0x0;
    *(uint8_t*)0x7fff002012a2 = 0x0;
    *(uint8_t*)0x7fff002012a1 = 0x0;
    *(uint128_t*)0x7fff002012a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002012bf = 0x0;
    *(uint8_t*)0x7fff002012be = 0x0;
    *(uint8_t*)0x7fff002012bd = 0x0;
    *(uint8_t*)0x7fff002012bc = 0x0;
    *(uint8_t*)0x7fff002012bb = 0x0;
    *(uint8_t*)0x7fff002012ba = 0x0;
    *(uint8_t*)0x7fff002012b9 = 0x0;
    *(uint8_t*)0x7fff002012b8 = 0x0;
    *(uint8_t*)0x7fff002012b7 = 0x0;
    *(uint8_t*)0x7fff002012b6 = 0x0;
    *(uint8_t*)0x7fff002012b5 = 0x0;
    *(uint8_t*)0x7fff002012b4 = 0x0;
    *(uint8_t*)0x7fff002012b3 = 0x0;
    *(uint8_t*)0x7fff002012b2 = 0x0;
    *(uint8_t*)0x7fff002012b1 = 0x0;
    *(uint128_t*)0x7fff002012b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002012cf = 0x0;
    *(uint8_t*)0x7fff002012ce = 0x0;
    *(uint8_t*)0x7fff002012cd = 0x0;
    *(uint8_t*)0x7fff002012cc = 0x0;
    *(uint8_t*)0x7fff002012cb = 0x0;
    *(uint8_t*)0x7fff002012ca = 0x0;
    *(uint8_t*)0x7fff002012c9 = 0x0;
    *(uint8_t*)0x7fff002012c8 = 0x0;
    *(uint8_t*)0x7fff002012c7 = 0x0;
    *(uint8_t*)0x7fff002012c6 = 0x0;
    *(uint8_t*)0x7fff002012c5 = 0x0;
    *(uint8_t*)0x7fff002012c4 = 0x0;
    *(uint8_t*)0x7fff002012c3 = 0x0;
    *(uint8_t*)0x7fff002012c2 = 0x0;
    *(uint8_t*)0x7fff002012c1 = 0x0;
    *(uint128_t*)0x7fff002012c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002012df = 0x0;
    *(uint8_t*)0x7fff002012de = 0x0;
    *(uint8_t*)0x7fff002012dd = 0x0;
    *(uint8_t*)0x7fff002012dc = 0x0;
    *(uint8_t*)0x7fff002012db = 0x0;
    *(uint8_t*)0x7fff002012da = 0x0;
    *(uint8_t*)0x7fff002012d9 = 0x0;
    *(uint8_t*)0x7fff002012d8 = 0x0;
    *(uint8_t*)0x7fff002012d7 = 0x0;
    *(uint8_t*)0x7fff002012d6 = 0x0;
    *(uint8_t*)0x7fff002012d5 = 0x0;
    *(uint8_t*)0x7fff002012d4 = 0x0;
    *(uint8_t*)0x7fff002012d3 = 0x0;
    *(uint8_t*)0x7fff002012d2 = 0x0;
    *(uint8_t*)0x7fff002012d1 = 0x0;
    *(uint128_t*)0x7fff002012d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002012ef = 0x0;
    *(uint8_t*)0x7fff002012ee = 0x0;
    *(uint8_t*)0x7fff002012ed = 0x0;
    *(uint8_t*)0x7fff002012ec = 0x0;
    *(uint8_t*)0x7fff002012eb = 0x0;
    *(uint8_t*)0x7fff002012ea = 0x0;
    *(uint8_t*)0x7fff002012e9 = 0x0;
    *(uint8_t*)0x7fff002012e8 = 0x0;
    *(uint8_t*)0x7fff002012e7 = 0x0;
    *(uint8_t*)0x7fff002012e6 = 0x0;
    *(uint8_t*)0x7fff002012e5 = 0x0;
    *(uint8_t*)0x7fff002012e4 = 0x0;
    *(uint8_t*)0x7fff002012e3 = 0x0;
    *(uint8_t*)0x7fff002012e2 = 0x0;
    *(uint8_t*)0x7fff002012e1 = 0x0;
    *(uint128_t*)0x7fff002012e0 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff002012ff = 0x0;
    *(uint8_t*)0x7fff002012fe = 0x0;
    *(uint8_t*)0x7fff002012fd = 0x0;
    *(uint8_t*)0x7fff002012fc = 0x0;
    *(uint8_t*)0x7fff002012fb = 0x0;
    *(uint8_t*)0x7fff002012fa = 0x0;
    *(uint8_t*)0x7fff002012f9 = 0x0;
    *(uint8_t*)0x7fff002012f8 = 0x0;
    *(uint8_t*)0x7fff002012f7 = 0x0;
    *(uint8_t*)0x7fff002012f6 = 0x0;
    *(uint8_t*)0x7fff002012f5 = 0x0;
    *(uint8_t*)0x7fff002012f4 = 0x0;
    *(uint8_t*)0x7fff002012f3 = 0x0;
    *(uint8_t*)0x7fff002012f2 = 0x0;
    *(uint8_t*)0x7fff002012f1 = 0x0;
    *(uint128_t*)0x7fff002012f0 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020130f = 0x0;
    *(uint8_t*)0x7fff0020130e = 0x0;
    *(uint8_t*)0x7fff0020130d = 0x0;
    *(uint8_t*)0x7fff0020130c = 0x0;
    *(uint8_t*)0x7fff0020130b = 0x0;
    *(uint8_t*)0x7fff0020130a = 0x0;
    *(uint8_t*)0x7fff00201309 = 0x0;
    *(uint8_t*)0x7fff00201308 = 0x0;
    *(uint8_t*)0x7fff00201307 = 0x0;
    *(uint8_t*)0x7fff00201306 = 0x0;
    *(uint8_t*)0x7fff00201305 = 0x0;
    *(uint8_t*)0x7fff00201304 = 0x0;
    *(uint8_t*)0x7fff00201303 = 0x0;
    *(uint8_t*)0x7fff00201302 = 0x0;
    *(uint8_t*)0x7fff00201301 = 0x0;
    *(uint128_t*)0x7fff00201300 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020131f = 0x0;
    *(uint8_t*)0x7fff0020131e = 0x0;
    *(uint8_t*)0x7fff0020131d = 0x0;
    *(uint8_t*)0x7fff0020131c = 0x0;
    *(uint8_t*)0x7fff0020131b = 0x0;
    *(uint8_t*)0x7fff0020131a = 0x0;
    *(uint8_t*)0x7fff00201319 = 0x0;
    *(uint8_t*)0x7fff00201318 = 0x0;
    *(uint8_t*)0x7fff00201317 = 0x0;
    *(uint8_t*)0x7fff00201316 = 0x0;
    *(uint8_t*)0x7fff00201315 = 0x0;
    *(uint8_t*)0x7fff00201314 = 0x0;
    *(uint8_t*)0x7fff00201313 = 0x0;
    *(uint8_t*)0x7fff00201312 = 0x0;
    *(uint8_t*)0x7fff00201311 = 0x0;
    *(uint128_t*)0x7fff00201310 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t249;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff0020132f = 0x0;
    *(uint8_t*)0x7fff0020132e = 0x0;
    *(uint8_t*)0x7fff0020132d = 0x0;
    *(uint8_t*)0x7fff0020132c = 0x0;
    *(uint8_t*)0x7fff0020132b = 0x0;
    *(uint8_t*)0x7fff0020132a = 0x0;
    *(uint8_t*)0x7fff00201329 = 0x0;
    *(uint8_t*)0x7fff00201328 = 0x0;
    *(uint8_t*)0x7fff00201327 = 0x0;
    *(uint8_t*)0x7fff00201326 = 0x0;
    *(uint8_t*)0x7fff00201325 = 0x0;
    *(uint8_t*)0x7fff00201324 = 0x0;
    *(uint8_t*)0x7fff00201323 = 0x0;
    *(uint8_t*)0x7fff00201322 = 0x0;
    *(uint8_t*)0x7fff00201321 = 0x0;
    *(uint128_t*)0x7fff00201320 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff0020133f = 0x0;
    *(uint8_t*)0x7fff0020133e = 0x0;
    *(uint8_t*)0x7fff0020133d = 0x0;
    *(uint8_t*)0x7fff0020133c = 0x0;
    *(uint8_t*)0x7fff0020133b = 0x0;
    *(uint8_t*)0x7fff0020133a = 0x0;
    *(uint8_t*)0x7fff00201339 = 0x0;
    *(uint8_t*)0x7fff00201338 = 0x0;
    *(uint8_t*)0x7fff00201337 = 0x0;
    *(uint8_t*)0x7fff00201336 = 0x0;
    *(uint8_t*)0x7fff00201335 = 0x0;
    *(uint8_t*)0x7fff00201334 = 0x0;
    *(uint8_t*)0x7fff00201333 = 0x0;
    *(uint8_t*)0x7fff00201332 = 0x0;
    *(uint8_t*)0x7fff00201331 = 0x0;
    *(uint128_t*)0x7fff00201330 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff0020134f = 0x0;
    *(uint8_t*)0x7fff0020134e = 0x0;
    *(uint8_t*)0x7fff0020134d = 0x0;
    *(uint8_t*)0x7fff0020134c = 0x0;
    *(uint8_t*)0x7fff0020134b = 0x0;
    *(uint8_t*)0x7fff0020134a = 0x0;
    *(uint8_t*)0x7fff00201349 = 0x0;
    *(uint8_t*)0x7fff00201348 = 0x0;
    *(uint8_t*)0x7fff00201347 = 0x0;
    *(uint8_t*)0x7fff00201346 = 0x0;
    *(uint8_t*)0x7fff00201345 = 0x0;
    *(uint8_t*)0x7fff00201344 = 0x0;
    *(uint8_t*)0x7fff00201343 = 0x0;
    *(uint8_t*)0x7fff00201342 = 0x0;
    *(uint8_t*)0x7fff00201341 = 0x0;
    *(uint128_t*)0x7fff00201340 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff0020135f = 0x0;
    *(uint8_t*)0x7fff0020135e = 0x0;
    *(uint8_t*)0x7fff0020135d = 0x0;
    *(uint8_t*)0x7fff0020135c = 0x0;
    *(uint8_t*)0x7fff0020135b = 0x0;
    *(uint8_t*)0x7fff0020135a = 0x0;
    *(uint8_t*)0x7fff00201359 = 0x0;
    *(uint8_t*)0x7fff00201358 = 0x0;
    *(uint8_t*)0x7fff00201357 = 0x0;
    *(uint8_t*)0x7fff00201356 = 0x0;
    *(uint8_t*)0x7fff00201355 = 0x0;
    *(uint8_t*)0x7fff00201354 = 0x0;
    *(uint8_t*)0x7fff00201353 = 0x0;
    *(uint8_t*)0x7fff00201352 = 0x0;
    *(uint8_t*)0x7fff00201351 = 0x0;
    *(uint128_t*)0x7fff00201350 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff0020136f = 0x0;
    *(uint8_t*)0x7fff0020136e = 0x0;
    *(uint8_t*)0x7fff0020136d = 0x0;
    *(uint8_t*)0x7fff0020136c = 0x0;
    *(uint8_t*)0x7fff0020136b = 0x0;
    *(uint8_t*)0x7fff0020136a = 0x0;
    *(uint8_t*)0x7fff00201369 = 0x0;
    *(uint8_t*)0x7fff00201368 = 0x0;
    *(uint8_t*)0x7fff00201367 = 0x0;
    *(uint8_t*)0x7fff00201366 = 0x0;
    *(uint8_t*)0x7fff00201365 = 0x0;
    *(uint8_t*)0x7fff00201364 = 0x0;
    *(uint8_t*)0x7fff00201363 = 0x0;
    *(uint8_t*)0x7fff00201362 = 0x0;
    *(uint8_t*)0x7fff00201361 = 0x0;
    *(uint128_t*)0x7fff00201360 = 0x0;

    // 0x1802928d8: movdqa xmmword ptr [rcx + 0x50], xmm0
    *(uint8_t*)0x7fff0020137f = 0x0;
    *(uint8_t*)0x7fff0020137e = 0x0;
    *(uint8_t*)0x7fff0020137d = 0x0;
    *(uint8_t*)0x7fff0020137c = 0x0;
    *(uint8_t*)0x7fff0020137b = 0x0;
    *(uint8_t*)0x7fff0020137a = 0x0;
    *(uint8_t*)0x7fff00201379 = 0x0;
    *(uint8_t*)0x7fff00201378 = 0x0;
    *(uint8_t*)0x7fff00201377 = 0x0;
    *(uint8_t*)0x7fff00201376 = 0x0;
    *(uint8_t*)0x7fff00201375 = 0x0;
    *(uint8_t*)0x7fff00201374 = 0x0;
    *(uint8_t*)0x7fff00201373 = 0x0;
    *(uint8_t*)0x7fff00201372 = 0x0;
    *(uint8_t*)0x7fff00201371 = 0x0;
    *(uint128_t*)0x7fff00201370 = 0x0;

    // 0x1802928dd: movdqa xmmword ptr [rcx + 0x60], xmm0
    *(uint8_t*)0x7fff0020138f = 0x0;
    *(uint8_t*)0x7fff0020138e = 0x0;
    *(uint8_t*)0x7fff0020138d = 0x0;
    *(uint8_t*)0x7fff0020138c = 0x0;
    *(uint8_t*)0x7fff0020138b = 0x0;
    *(uint8_t*)0x7fff0020138a = 0x0;
    *(uint8_t*)0x7fff00201389 = 0x0;
    *(uint8_t*)0x7fff00201388 = 0x0;
    *(uint8_t*)0x7fff00201387 = 0x0;
    *(uint8_t*)0x7fff00201386 = 0x0;
    *(uint8_t*)0x7fff00201385 = 0x0;
    *(uint8_t*)0x7fff00201384 = 0x0;
    *(uint8_t*)0x7fff00201383 = 0x0;
    *(uint8_t*)0x7fff00201382 = 0x0;
    *(uint8_t*)0x7fff00201381 = 0x0;
    *(uint128_t*)0x7fff00201380 = 0x0;

    // 0x1802928e2: movdqa xmmword ptr [rcx + 0x70], xmm0
    *(uint8_t*)0x7fff0020139f = 0x0;
    *(uint8_t*)0x7fff0020139e = 0x0;
    *(uint8_t*)0x7fff0020139d = 0x0;
    *(uint8_t*)0x7fff0020139c = 0x0;
    *(uint8_t*)0x7fff0020139b = 0x0;
    *(uint8_t*)0x7fff0020139a = 0x0;
    *(uint8_t*)0x7fff00201399 = 0x0;
    *(uint8_t*)0x7fff00201398 = 0x0;
    *(uint8_t*)0x7fff00201397 = 0x0;
    *(uint8_t*)0x7fff00201396 = 0x0;
    *(uint8_t*)0x7fff00201395 = 0x0;
    *(uint8_t*)0x7fff00201394 = 0x0;
    *(uint8_t*)0x7fff00201393 = 0x0;
    *(uint8_t*)0x7fff00201392 = 0x0;
    *(uint8_t*)0x7fff00201391 = 0x0;
    *(uint128_t*)0x7fff00201390 = 0x0;

    // 0x1802928f5: cmp r8, 0x80
    *(bytes<0>*)<sym> = t661;

    // 0x1802928c0: movdqa xmmword ptr [rcx], xmm0
    *(uint8_t*)0x7fff002013af = 0x0;
    *(uint8_t*)0x7fff002013ae = 0x0;
    *(uint8_t*)0x7fff002013ad = 0x0;
    *(uint8_t*)0x7fff002013ac = 0x0;
    *(uint8_t*)0x7fff002013ab = 0x0;
    *(uint8_t*)0x7fff002013aa = 0x0;
    *(uint8_t*)0x7fff002013a9 = 0x0;
    *(uint8_t*)0x7fff002013a8 = 0x0;
    *(uint8_t*)0x7fff002013a7 = 0x0;
    *(uint8_t*)0x7fff002013a6 = 0x0;
    *(uint8_t*)0x7fff002013a5 = 0x0;
    *(uint8_t*)0x7fff002013a4 = 0x0;
    *(uint8_t*)0x7fff002013a3 = 0x0;
    *(uint8_t*)0x7fff002013a2 = 0x0;
    *(uint8_t*)0x7fff002013a1 = 0x0;
    *(uint128_t*)0x7fff002013a0 = 0x0;

    // 0x1802928c4: movdqa xmmword ptr [rcx + 0x10], xmm0
    *(uint8_t*)0x7fff002013bf = 0x0;
    *(uint8_t*)0x7fff002013be = 0x0;
    *(uint8_t*)0x7fff002013bd = 0x0;
    *(uint8_t*)0x7fff002013bc = 0x0;
    *(uint8_t*)0x7fff002013bb = 0x0;
    *(uint8_t*)0x7fff002013ba = 0x0;
    *(uint8_t*)0x7fff002013b9 = 0x0;
    *(uint8_t*)0x7fff002013b8 = 0x0;
    *(uint8_t*)0x7fff002013b7 = 0x0;
    *(uint8_t*)0x7fff002013b6 = 0x0;
    *(uint8_t*)0x7fff002013b5 = 0x0;
    *(uint8_t*)0x7fff002013b4 = 0x0;
    *(uint8_t*)0x7fff002013b3 = 0x0;
    *(uint8_t*)0x7fff002013b2 = 0x0;
    *(uint8_t*)0x7fff002013b1 = 0x0;
    *(uint128_t*)0x7fff002013b0 = 0x0;

    // 0x1802928c9: movdqa xmmword ptr [rcx + 0x20], xmm0
    *(uint8_t*)0x7fff002013cf = 0x0;
    *(uint8_t*)0x7fff002013ce = 0x0;
    *(uint8_t*)0x7fff002013cd = 0x0;
    *(uint8_t*)0x7fff002013cc = 0x0;
    *(uint8_t*)0x7fff002013cb = 0x0;
    *(uint8_t*)0x7fff002013ca = 0x0;
    *(uint8_t*)0x7fff002013c9 = 0x0;
    *(uint8_t*)0x7fff002013c8 = 0x0;
    *(uint8_t*)0x7fff002013c7 = 0x0;
    *(uint8_t*)0x7fff002013c6 = 0x0;
    *(uint8_t*)0x7fff002013c5 = 0x0;
    *(uint8_t*)0x7fff002013c4 = 0x0;
    *(uint8_t*)0x7fff002013c3 = 0x0;
    *(uint8_t*)0x7fff002013c2 = 0x0;
    *(uint8_t*)0x7fff002013c1 = 0x0;
    *(uint128_t*)0x7fff002013c0 = 0x0;

    // 0x1802928ce: movdqa xmmword ptr [rcx + 0x30], xmm0
    *(uint8_t*)0x7fff002013df = 0x0;
    *(uint8_t*)0x7fff002013de = 0x0;
    *(uint8_t*)0x7fff002013dd = 0x0;
    *(uint8_t*)0x7fff002013dc = 0x0;
    *(uint8_t*)0x7fff002013db = 0x0;
    *(uint8_t*)0x7fff002013da = 0x0;
    *(uint8_t*)0x7fff002013d9 = 0x0;
    *(uint8_t*)0x7fff002013d8 = 0x0;
    *(uint8_t*)0x7fff002013d7 = 0x0;
    *(uint8_t*)0x7fff002013d6 = 0x0;
    *(uint8_t*)0x7fff002013d5 = 0x0;
    *(uint8_t*)0x7fff002013d4 = 0x0;
    *(uint8_t*)0x7fff002013d3 = 0x0;
    *(uint8_t*)0x7fff002013d2 = 0x0;
    *(uint8_t*)0x7fff002013d1 = 0x0;
    *(uint128_t*)0x7fff002013d0 = 0x0;

    // 0x1802928d3: movdqa xmmword ptr [rcx + 0x40], xmm0
    *(uint8_t*)0x7fff002013ef = 0x0;
    *(uint8_t*)0x7fff002013ee = 0x0;
    *(uint8_t*)0x7fff002013ed = 0x0;
    *(uint8_t*)0x7fff002013ec = 0x0;
    *(uint8_t*)0x7fff002013eb = 0x0;
    *(uint8_t*)0x7fff002013ea = 0x0;
    *(uint8_t*)0x7fff002013e9 = 0x0;
    *(uint8_t*)0x7fff002013e8 = 0x0;
    *(uint8_t*)0x7fff002013e7 = 0x0;
    *(uint8_t*)0x7fff002013e6 = 0x0;
    *(uint8_t*)0x7fff002013e5 = 0x0;
    *(uint8_t*)0x7fff002013e4 = 0x0;
    *(uint8_t*)0x7fff002013e3 = 0x0;
    *(uint8_t*)0x7fff002013e2 = 0x0;
    *(uint8_t*)0x7fff002013e1 = 0x0;
    *(uint128_t*)0x7fff002013e0 = 0x0;
```
