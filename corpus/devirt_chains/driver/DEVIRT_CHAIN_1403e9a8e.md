# Devirtualized pseudocode — chain driver_1403e9a8e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403e9a8e` |
| seed | `0x7c1a1afc857b805d` |
| insns_emulated | `4000` |
| expected_insns | `1884` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xe62` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1930 |
| raw mem_writes | 5519 |
| stmts after lifting | 7449 |
| constant-only writes before fold | 6056 |
| constant-only writes after fold  | 6056 |
| byte-stores coalesced | 188 |
| stmts killed by DCE | 5327 |
| CSE duplicate RHS avoided | 22 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xe64
```

## CSE common sub-expressions

```
    t1 = (v2855 - v2831)
    t2 = (v2865 - v2837)
    t3 = (v2875 + v2867)
    t4 = (v2857 - v2912)
    t5 = (v2940 + v2932)
    t6 = (v2837 + v2831)
    t7 = (v4904 & 0xffffffffffff0000)
    t8 = (v4913 | v4906)
    t9 = (v4982 * v4915)
   t10 = (v5086 * v4915)
   t11 = (v5072 + v5100)
   t12 = -(v5100)
   t13 = (v5120 * v4915)
   t14 = (v4915 * v5064)
   t15 = (v5126 + v2805)
   t16 = (v5122 + v5112)
   t17 = (v5130 + v5112)
   t18 = (v5514 - v5516)
   t19 = (v5526 + v5518)
   t20 = concat(extract<63:8>(v5518), 0x0)
   t21 = (v5607 * v5603)
   t22 = (v5627 + v5609)
   t23 = (v5647 + v5645)
   t24 = (v5671 * v5605)
   t25 = (v5677 * v5605)
   t26 = (v5683 * v5605)
   t27 = (v6785 + v6506)
   t28 = (v6800 - v6792)
   t29 = (v6810 + v6802)
   t30 = (v6842 + v6792)
   t31 = (v9384 * v6415)
   t32 = (v9392 ^ v9390)
   t33 = (v9396 * v9390)
   t34 = (v9407 >> 0x3c)
   t35 = (v9416 >> 0x20)
   t36 = (v9418 >> (zext<64>(extract<7:0>(v9409)) & 0x3f))
   t37 = (v9425 ^ v9403)
   t38 = (v9455 * v9390)
   t39 = (v9468 ^ v9466)
   t40 = (v9470 * v9466)
   t41 = (v9481 >> 0x3c)
   t42 = (v9490 >> 0x20)
   t43 = (v9492 >> (zext<64>(extract<7:0>(v9483)) & 0x3f))
   t44 = (v9508 ^ v9506)
   t45 = (v9510 * v9506)
   t46 = (v9521 >> 0x3c)
   t47 = (v9530 >> 0x20)
   t48 = (v9532 >> (zext<64>(extract<7:0>(v9523)) & 0x3f))
   t49 = (v9499 ^ v9477)
   t50 = (v9546 * v9466)
   t51 = (v9539 ^ v9517)
   t52 = (v9557 * v9506)
   t53 = (v9553 ^ v9462)
   t54 = (v9586 + v9568)
   t55 = (v9564 ^ v9462)
   t56 = (v9603 ^ v9596)
   t57 = concat(0x0, ((v9617 == 0) ? 0x1 : 0x0))
   t58 = (v9645 ^ v9632)
   t59 = (v9647 * v9632)
   t60 = (v9658 >> 0x3c)
   t61 = (v9667 >> 0x20)
   t62 = (v9669 >> (zext<64>(extract<7:0>(v9660)) & 0x3f))
   t63 = (v9676 ^ v9654)
   t64 = (v9694 * v9632)
   t65 = (v9701 ^ v9462)
   t66 = (v9712 ^ v9705)
   t67 = concat(0x0, ((v9726 == 0) ? 0x1 : 0x0))
   t68 = (v9721 | v9612)
   t69 = concat(0x0, ((v9753 == 1) ? 0x1 : 0x0))
   t70 = (v9759 ^ v9757)
   t71 = (v9761 * v9757)
   t72 = (v9772 >> 0x3c)
   t73 = (v9781 >> 0x20)
   t74 = (v9783 >> (zext<64>(extract<7:0>(v9774)) & 0x3f))
   t75 = (v9790 ^ v9768)
   t76 = (v9814 * v9757)
   t77 = (v9821 ^ v9462)
   t78 = concat(0x0, ((v9847 == 0) ? 0x1 : 0x0))
   t79 = concat(0x0, ((v9847 == 1) ? 0x1 : 0x0))
   t80 = zext<?>(v9866)
   t81 = (v9588 * v9874)
   t82 = (v10091 - v10074)
   t83 = (v10114 + v10074)
   t84 = (v10307 - v10314)
   t85 = (v10330 + v10322)
   t86 = (v10482 - v10344)
   t87 = (v10899 - v10344)
   t88 = (v10932 ^ v10928)
   t89 = (v10934 * v10928)
   t90 = (v10945 >> 0x3c)
   t91 = (v10954 >> 0x20)
   t92 = (v10956 >> (zext<64>(extract<7:0>(v10947)) & 0x3f))
   t93 = (v10970 + v10920)
   t94 = (v10963 ^ v10941)
   t95 = (v10980 * v10928)
   t96 = (v10993 ^ v10991)
   t97 = (v10997 * v10991)
   t98 = (v11008 >> 0x3c)
   t99 = (v11017 >> 0x20)
  t100 = (v11019 >> (zext<64>(extract<7:0>(v11010)) & 0x3f))
  t101 = (v11026 ^ v11004)
  t102 = (v11033 * v10991)
  t103 = (v11069 - v11061)
  t104 = (v11040 ^ v10987)
  t105 = concat(0x0, ((v11118 == 1) ? 0x1 : 0x0))
  t106 = zext<?>(v11122)
  t107 = (v11136 ^ v11132)
  t108 = (v11138 * v11132)
  t109 = (v11149 >> 0x3c)
  t110 = (v11158 >> 0x20)
  t111 = (v11160 >> (zext<64>(extract<7:0>(v11151)) & 0x3f))
  t112 = (v11167 ^ v11145)
  t113 = (v11189 * v11132)
  t114 = (v11196 ^ v10987)
  t115 = concat(0x0, ((v11222 == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v11226)
  t117 = (v11238 ^ v11236)
  t118 = (v11240 * v11236)
  t119 = (v11251 >> 0x3c)
  t120 = (v11260 >> 0x20)
  t121 = (v11262 >> (zext<64>(extract<7:0>(v11253)) & 0x3f))
  t122 = (v11269 ^ v11247)
  t123 = (v11293 * v11236)
  t124 = (v11300 ^ v10987)
  t125 = concat(0x0, ((v11319 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v11334)
  t127 = (v11428 ^ v11445)
  t128 = (v11447 * v11445)
  t129 = (v11458 >> 0x3c)
  t130 = (v11467 >> 0x20)
  t131 = (v11469 >> (zext<64>(extract<7:0>(v11460)) & 0x3f))
  t132 = (v11476 ^ v11454)
  t133 = (v11483 * v11445)
  t134 = (v11490 ^ v10987)
  t135 = (v11512 - v10344)
  t136 = (v11546 + v11538)
  t137 = (v11061 + v6183)
  t138 = (v11572 + v11564)
  t139 = (v11628 * v11630)
  t140 = -(v11636)
  t141 = (v11636 + v11656)
  t142 = (v11656 + v11632)
  t143 = (v11620 - v11668)
  t144 = (v11686 - v11729)
  t145 = (v11798 - v11796)
  t146 = (v11800 * v11630)
  t147 = (v11812 - v11796)
  t148 = (v11814 - v11808)
  t149 = (v11808 + v11796)
  t150 = (v11830 + v11834)
  t151 = (v11861 | v9728)
  t152 = (v11870 | v11863)
  t153 = (v11892 * v11796)
  t154 = (v11872 | v11373)
  t155 = (v11927 * v11796)
  t156 = (v11938 * v11934)
  t157 = (v11940 + v11894)
  t158 = (v11952 * v11796)
  t159 = (v11934 * v11890)
  t160 = (v11958 + v11954)
  t161 = (v11999 * v11995)
  t162 = (v12001 + v11993)
  t163 = (v12013 * v11993)
  t164 = (v12019 * v11995)
  t165 = (v12015 + v12021)
  t166 = (v12186 - v12179)
  t167 = (v12196 + v12188)
  t168 = concat(extract<63:8>(v11630), 0xfa)
  t169 = zext<?>(v12242)
  t170 = concat(extract<63:8>(v12243), 0xfb)
  t171 = (v12292 + v12286)
  t172 = (v12317 - v12310)
  t173 = (v12327 + v12319)
  t174 = (v12339 + v12374)
  t175 = (v11984 | v11872)
  t176 = (v12433 * v12435)
  t177 = (v12424 * v12435)
  t178 = (v12447 * v12445)
  t179 = (v12449 + v12437)
  t180 = (v12441 * v12431)
  t181 = (v12465 * v12435)
  t182 = (v12467 + v12461)
  t183 = (v12505 * v12445)
  t184 = (v12511 * v12435)
  t185 = (v12518 + v12501)
  t186 = (v12507 + v12491)
  t187 = (v12522 + v12491)
  t188 = (v12560 + v12552)
  t189 = concat(extract<63:8>(v12552), 0x0)
  t190 = concat(extract<63:8>(v12612), 0x1)
  t191 = concat(extract<63:8>(v12612), 0x0)
  t192 = (v12817 * v6532)
  t193 = (v12859 * v12861)
  t194 = (v12867 & v12863)
  t195 = (v12876 | v12869)
  t196 = (v12863 - v12878)
  t197 = (v12885 * v9867)
  t198 = (v12893 + v12878)
  t199 = (v12861 - v12897)
  t200 = (v12897 + v12928)
  t201 = (v12920 - v12928)
  t202 = (v12916 - v12932)
  t203 = zext<?>(v13064)
  t204 = zext<?>(v13067)
  t205 = zext<?>(v13084)
  t206 = (v13103 + v11494)
  t207 = zext<?>(v13171)
  t208 = (v13245 + v9568)
  t209 = zext<?>(v13268)
  t210 = zext<?>(v13281)
  t211 = zext<?>(v13297)
  t212 = zext<?>(v13317)
  t213 = (v13111 >> 0x20)
  t214 = zext<?>(v13345)
  t215 = (v13253 >> 0x20)
  t216 = (v13413 * v13415)
  t217 = (v13421 * v13415)
  t218 = (v13427 + v13423)
  t219 = (v13423 - v13437)
  t220 = (v13449 + v13441)
  t221 = (v13471 + v13463)
  t222 = (v13493 + v13485)
  t223 = (v13515 + v13507)
  t224 = (v13417 + v6361)
  t225 = (v13529 + v13437)
  t226 = (v13577 + v13569)
  t227 = (v13579 + v11597)
  t228 = extract<63:56>(v2048)
  t229 = extract<55:48>(v2048)
  t230 = extract<47:40>(v2048)
  t231 = extract<39:32>(v2048)
  t232 = extract<31:24>(v2048)
  t233 = extract<23:16>(v2048)
  t234 = extract<15:8>(v2048)
  t235 = extract<63:56>(v2050)
  t236 = extract<55:48>(v2050)
  t237 = extract<47:40>(v2050)
  t238 = extract<39:32>(v2050)
  t239 = extract<31:24>(v2050)
  t240 = extract<23:16>(v2050)
  t241 = extract<15:8>(v2050)
  t242 = extract<63:56>(v2054)
  t243 = extract<55:48>(v2054)
  t244 = extract<47:40>(v2054)
  t245 = extract<39:32>(v2054)
  t246 = extract<31:24>(v2054)
  t247 = extract<23:16>(v2054)
  t248 = extract<15:8>(v2054)
  t249 = extract<63:56>(v2058)
  t250 = extract<55:48>(v2058)
  t251 = extract<47:40>(v2058)
  t252 = extract<39:32>(v2058)
  t253 = extract<31:24>(v2058)
  t254 = extract<23:16>(v2058)
  t255 = extract<15:8>(v2058)
  t256 = extract<63:56>(v2056)
  t257 = extract<55:48>(v2056)
  t258 = extract<47:40>(v2056)
  t259 = extract<39:32>(v2056)
  t260 = extract<31:24>(v2056)
  t261 = extract<23:16>(v2056)
  t262 = extract<15:8>(v2056)
  t263 = extract<63:56>(v2051)
  t264 = extract<55:48>(v2051)
  t265 = extract<47:40>(v2051)
  t266 = extract<39:32>(v2051)
  t267 = extract<31:24>(v2051)
  t268 = extract<23:16>(v2051)
  t269 = extract<15:8>(v2051)
  t270 = extract<63:56>(v2053)
  t271 = extract<55:48>(v2053)
  t272 = extract<47:40>(v2053)
  t273 = extract<39:32>(v2053)
  t274 = extract<31:24>(v2053)
  t275 = extract<23:16>(v2053)
  t276 = extract<15:8>(v2053)
  t277 = extract<63:56>(v2055)
  t278 = extract<55:48>(v2055)
  t279 = extract<47:40>(v2055)
  t280 = extract<39:32>(v2055)
  t281 = extract<31:24>(v2055)
  t282 = extract<23:16>(v2055)
  t283 = extract<15:8>(v2055)
  t284 = extract<63:56>(v2057)
  t285 = extract<55:48>(v2057)
  t286 = extract<47:40>(v2057)
  t287 = extract<39:32>(v2057)
  t288 = extract<31:24>(v2057)
  t289 = extract<23:16>(v2057)
  t290 = extract<15:8>(v2057)
  t291 = extract<63:56>(v2403)
  t292 = extract<55:48>(v2403)
  t293 = extract<47:40>(v2403)
  t294 = extract<39:32>(v2403)
  t295 = extract<31:24>(v2403)
  t296 = extract<23:16>(v2403)
  t297 = extract<15:8>(v2403)
  t298 = extract<63:56>(v2059)
  t299 = extract<55:48>(v2059)
  t300 = extract<47:40>(v2059)
  t301 = extract<39:32>(v2059)
  t302 = extract<31:24>(v2059)
  t303 = extract<23:16>(v2059)
  t304 = extract<15:8>(v2059)
  t305 = extract<63:56>(v2049)
  t306 = extract<55:48>(v2049)
  t307 = extract<47:40>(v2049)
  t308 = extract<39:32>(v2049)
  t309 = extract<31:24>(v2049)
  t310 = extract<23:16>(v2049)
  t311 = extract<15:8>(v2049)
  t312 = extract<63:56>(v2805)
  t313 = extract<55:48>(v2805)
  t314 = extract<47:40>(v2805)
  t315 = extract<39:32>(v2805)
  t316 = extract<31:24>(v2805)
  t317 = extract<23:16>(v2805)
  t318 = extract<15:8>(v2805)
  t319 = extract<63:56>(v3014)
  t320 = extract<55:48>(v3014)
  t321 = extract<47:40>(v3014)
  t322 = extract<39:32>(v3014)
  t323 = extract<31:24>(v3014)
  t324 = extract<23:16>(v3014)
  t325 = extract<15:8>(v3014)
  t326 = extract<63:56>(v3035)
  t327 = extract<55:48>(v3035)
  t328 = extract<47:40>(v3035)
  t329 = extract<39:32>(v3035)
  t330 = extract<31:24>(v3035)
  t331 = extract<23:16>(v3035)
  t332 = extract<15:8>(v3035)
  t333 = extract<63:56>(v5196)
  t334 = extract<55:48>(v5196)
  t335 = extract<47:40>(v5196)
  t336 = extract<39:32>(v5196)
  t337 = extract<31:24>(v5196)
  t338 = extract<23:16>(v5196)
  t339 = extract<15:8>(v5196)
  t340 = extract<63:56>(v5557)
  t341 = extract<55:48>(v5557)
  t342 = extract<47:40>(v5557)
  t343 = extract<39:32>(v5557)
  t344 = extract<31:24>(v5557)
  t345 = extract<23:16>(v5557)
  t346 = extract<15:8>(v5557)
  t347 = extract<63:56>(v5776)
  t348 = extract<55:48>(v5776)
  t349 = extract<47:40>(v5776)
  t350 = extract<39:32>(v5776)
  t351 = extract<31:24>(v5776)
  t352 = extract<23:16>(v5776)
  t353 = extract<15:8>(v5776)
  t354 = extract<63:56>(v6156)
  t355 = extract<55:48>(v6156)
  t356 = extract<47:40>(v6156)
  t357 = extract<39:32>(v6156)
  t358 = extract<31:24>(v6156)
  t359 = extract<23:16>(v6156)
  t360 = extract<15:8>(v6156)
  t361 = extract<63:56>(v6196)
  t362 = extract<55:48>(v6196)
  t363 = extract<47:40>(v6196)
  t364 = extract<39:32>(v6196)
  t365 = extract<31:24>(v6196)
  t366 = extract<23:16>(v6196)
  t367 = extract<15:8>(v6196)
  t368 = extract<63:56>(v6415)
  t369 = extract<55:48>(v6415)
  t370 = extract<47:40>(v6415)
  t371 = extract<39:32>(v6415)
  t372 = extract<31:24>(v6415)
  t373 = extract<23:16>(v6415)
  t374 = extract<15:8>(v6415)
  t375 = extract<63:56>(v6441)
  t376 = extract<55:48>(v6441)
  t377 = extract<47:40>(v6441)
  t378 = extract<39:32>(v6441)
  t379 = extract<31:24>(v6441)
  t380 = extract<23:16>(v6441)
  t381 = extract<15:8>(v6441)
  t382 = extract<63:56>(v6454)
  t383 = extract<55:48>(v6454)
  t384 = extract<47:40>(v6454)
  t385 = extract<39:32>(v6454)
  t386 = extract<31:24>(v6454)
  t387 = extract<23:16>(v6454)
  t388 = extract<15:8>(v6454)
  t389 = extract<63:56>(v6467)
  t390 = extract<55:48>(v6467)
  t391 = extract<47:40>(v6467)
  t392 = extract<39:32>(v6467)
  t393 = extract<31:24>(v6467)
  t394 = extract<23:16>(v6467)
  t395 = extract<15:8>(v6467)
  t396 = extract<63:56>(v6493)
  t397 = extract<55:48>(v6493)
  t398 = extract<47:40>(v6493)
  t399 = extract<39:32>(v6493)
  t400 = extract<31:24>(v6493)
  t401 = extract<23:16>(v6493)
  t402 = extract<15:8>(v6493)
  t403 = extract<63:56>(v6506)
  t404 = extract<55:48>(v6506)
  t405 = extract<47:40>(v6506)
  t406 = extract<39:32>(v6506)
  t407 = extract<31:24>(v6506)
  t408 = extract<23:16>(v6506)
  t409 = extract<15:8>(v6506)
  t410 = extract<63:56>(v6519)
  t411 = extract<55:48>(v6519)
  t412 = extract<47:40>(v6519)
  t413 = extract<39:32>(v6519)
  t414 = extract<31:24>(v6519)
  t415 = extract<23:16>(v6519)
  t416 = extract<15:8>(v6519)
  t417 = extract<63:56>(v6532)
  t418 = extract<55:48>(v6532)
  t419 = extract<47:40>(v6532)
  t420 = extract<39:32>(v6532)
  t421 = extract<31:24>(v6532)
  t422 = extract<23:16>(v6532)
  t423 = extract<15:8>(v6532)
  t424 = extract<63:56>(v6545)
  t425 = extract<55:48>(v6545)
  t426 = extract<47:40>(v6545)
  t427 = extract<39:32>(v6545)
  t428 = extract<31:24>(v6545)
  t429 = extract<23:16>(v6545)
  t430 = extract<15:8>(v6545)
  t431 = extract<63:56>(v6846)
  t432 = extract<55:48>(v6846)
  t433 = extract<47:40>(v6846)
  t434 = extract<39:32>(v6846)
  t435 = extract<31:24>(v6846)
  t436 = extract<23:16>(v6846)
  t437 = extract<15:8>(v6846)
  t438 = extract<63:56>(v9568)
  t439 = extract<55:48>(v9568)
  t440 = extract<47:40>(v9568)
  t441 = extract<39:32>(v9568)
  t442 = extract<31:24>(v9568)
  t443 = extract<23:16>(v9568)
  t444 = extract<15:8>(v9568)
  t445 = extract<63:56>(v9394)
  t446 = extract<55:48>(v9394)
  t447 = extract<47:40>(v9394)
  t448 = extract<39:32>(v9394)
  t449 = extract<31:24>(v9394)
  t450 = extract<23:16>(v9394)
  t451 = extract<15:8>(v9394)
  t452 = (v9825 - v9832)
  t453 = (extract<31:0>(v9864) & extract<31:0>(v9755))
  t454 = extract<63:56>(v9867)
  t455 = extract<55:48>(v9867)
  t456 = extract<47:40>(v9867)
  t457 = extract<39:32>(v9867)
  t458 = extract<31:24>(v9866)
  t459 = extract<23:16>(v9866)
  t460 = extract<15:8>(v9866)
  t461 = (v11096 - v11103)
  t462 = extract<31:0>(v11120)
  t463 = (v11200 - v11207)
  t464 = extract<31:0>(v11224)
  t465 = (v11304 - v11311)
  t466 = extract<31:0>(v11323)
  t467 = (v11226 & v11122)
  t468 = extract<63:56>(v11430)
  t469 = extract<55:48>(v11430)
  t470 = extract<47:40>(v11430)
  t471 = extract<39:32>(v11430)
  t472 = extract<31:24>(v11430)
  t473 = extract<23:16>(v11430)
  t474 = extract<15:8>(v11430)
  t475 = extract<63:56>(v11494)
  t476 = extract<55:48>(v11494)
  t477 = extract<47:40>(v11494)
  t478 = extract<39:32>(v11494)
  t479 = extract<31:24>(v11494)
  t480 = extract<23:16>(v11494)
  t481 = extract<15:8>(v11494)
  t482 = extract<63:56>(v11597)
  t483 = extract<55:48>(v11597)
  t484 = extract<47:40>(v11597)
  t485 = extract<39:32>(v11597)
  t486 = extract<31:24>(v11597)
  t487 = extract<23:16>(v11597)
  t488 = extract<15:8>(v11597)
  t489 = extract<63:56>(v11777)
  t490 = extract<55:48>(v11777)
  t491 = extract<47:40>(v11777)
  t492 = extract<39:32>(v11777)
  t493 = extract<31:24>(v11777)
  t494 = extract<23:16>(v11777)
  t495 = extract<15:8>(v11777)
  t496 = extract<63:56>(v11842)
  t497 = extract<55:48>(v11842)
  t498 = extract<47:40>(v11842)
  t499 = extract<39:32>(v11842)
  t500 = extract<31:24>(v11842)
  t501 = extract<23:16>(v11842)
  t502 = extract<15:8>(v11842)
  t503 = extract<63:56>(v11872)
  t504 = extract<55:48>(v11872)
  t505 = extract<47:40>(v11872)
  t506 = extract<39:32>(v11872)
  t507 = extract<31:24>(v11872)
  t508 = extract<23:16>(v11872)
  t509 = extract<15:8>(v11872)
  t510 = extract<31:0>(v12240)
  t511 = extract<63:56>(v12642)
  t512 = extract<55:48>(v12642)
  t513 = extract<47:40>(v12642)
  t514 = extract<39:32>(v12642)
  t515 = extract<31:24>(v12642)
  t516 = extract<23:16>(v12642)
  t517 = extract<15:8>(v12642)
  t518 = extract<63:56>(v12655)
  t519 = extract<55:48>(v12655)
  t520 = extract<47:40>(v12655)
  t521 = extract<39:32>(v12655)
  t522 = extract<31:24>(v12655)
  t523 = extract<23:16>(v12655)
  t524 = extract<15:8>(v12655)
  t525 = extract<63:56>(v12668)
  t526 = extract<55:48>(v12668)
  t527 = extract<47:40>(v12668)
  t528 = extract<39:32>(v12668)
  t529 = extract<31:24>(v12668)
  t530 = extract<23:16>(v12668)
  t531 = extract<15:8>(v12668)
  t532 = extract<63:56>(v11974)
  t533 = extract<55:48>(v11974)
  t534 = extract<47:40>(v11974)
  t535 = extract<39:32>(v11974)
  t536 = extract<31:24>(v11974)
  t537 = extract<23:16>(v11974)
  t538 = extract<15:8>(v11974)
  t539 = extract<63:56>(v12066)
  t540 = extract<55:48>(v12066)
  t541 = extract<47:40>(v12066)
  t542 = extract<39:32>(v12066)
  t543 = extract<31:24>(v12066)
  t544 = extract<23:16>(v12066)
  t545 = extract<15:8>(v12066)
  t546 = extract<63:56>(v12716)
  t547 = extract<55:48>(v12716)
  t548 = extract<47:40>(v12716)
  t549 = extract<39:32>(v12716)
  t550 = extract<31:24>(v12716)
  t551 = extract<23:16>(v12716)
  t552 = extract<15:8>(v12716)
  t553 = extract<63:56>(v12300)
  t554 = extract<55:48>(v12300)
  t555 = extract<47:40>(v12300)
  t556 = extract<39:32>(v12300)
  t557 = extract<31:24>(v12300)
  t558 = extract<23:16>(v12300)
  t559 = extract<15:8>(v12300)
  t560 = extract<63:56>(v12378)
  t561 = extract<55:48>(v12378)
  t562 = extract<47:40>(v12378)
  t563 = extract<39:32>(v12378)
  t564 = extract<31:24>(v12378)
  t565 = extract<23:16>(v12378)
  t566 = extract<15:8>(v12378)
  t567 = extract<63:56>(v12612)
  t568 = extract<55:48>(v12612)
  t569 = extract<47:40>(v12612)
  t570 = extract<39:32>(v12612)
  t571 = extract<31:24>(v12612)
  t572 = extract<23:16>(v12612)
  t573 = extract<15:8>(v12612)
  t574 = extract<63:56>(v12825)
  t575 = extract<55:48>(v12825)
  t576 = extract<47:40>(v12825)
  t577 = extract<39:32>(v12825)
  t578 = extract<31:24>(v12825)
  t579 = extract<23:16>(v12825)
  t580 = extract<15:8>(v12825)
  t581 = extract<63:56>(v12982)
  t582 = extract<55:48>(v12982)
  t583 = extract<47:40>(v12982)
  t584 = extract<39:32>(v12982)
  t585 = extract<31:24>(v12982)
  t586 = extract<23:16>(v12982)
  t587 = extract<15:8>(v12982)
  t588 = (v13064 & extract<31:0>(v11120))
  t589 = (0x91a35876 + extract<31:0>(v13111))
  t590 = (0x36dca81b - extract<31:0>(v13253))
  t591 = extract<31:0>(v13253)
  t592 = (0x92668cd1 - v13281)
  t593 = (0x3de4cc94 - v13281)
  t594 = (extract<31:0>(v13338) - v13281)
  t595 = extract<31:24>(v13253)
  t596 = extract<23:16>(v13253)
  t597 = extract<15:8>(v13253)
  t598 = extract<7:0>(v13253)
  t599 = extract<31:24>(v13399)
  t600 = extract<23:16>(v13399)
  t601 = extract<15:8>(v13399)
  t602 = extract<7:0>(v13399)
  t603 = extract<31:0>(v13399)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x142916cc6: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142542efb: mov rbp, rsp
    rbp = v2770;

    // 0x142542f05: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142542f0d: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142542f19: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x142542f25: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x142542f2d: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x142542f47: mov r8, rdx
    r8 = v2846;

    // 0x142542f4e: sub rsi, rcx
    rsi = t1;

    // 0x142542f51: mov rdi, rsi
    rdi = v2857;

    // 0x142542f54: sub rdi, rax
    rdi = t2;

    // 0x142542f61: add rdx, rdi
    rdx = t3;

    // 0x142542f68: mov r10, r8
    r10 = v2853;

    // 0x142542f8c: mov rbx, r9
    rbx = v2833;

    // 0x142542f93: sub rsi, rdi
    rsi = t4;

    // 0x142542fa0: add r9, rsi
    r9 = t5;

    // 0x142542fa3: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142542fb6: mov r14, r10
    r14 = v2889;

    // 0x142542fc0: add rdi, r9
    rdi = v2980;

    // 0x142542fc3: sub rdi, rdx
    rdi = v2988;

    // 0x142542fd3: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x142542fe2: add rax, rcx
    rax = t6;

    // 0x142542fe5: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x142542ff8: mov r9, r8
    r9 = v2908;

    // 0x142542ffb: add rax, rdx
    rax = v3027;

    // 0x142542ffe: add rax, rsi
    rax = v3054;

    // 0x142543019: mov rsi, rcx
    rsi = v3072;

    // 0x14254301c: mov r15, rcx
    r15 = v3072;

    // 0x14254301f: xor rsi, rax
    rsi = v3074;

    // 0x142543026: mov rcx, rsi
    rcx = v3087;

    // 0x14254302d: mov rdx, rsi
    rdx = v3087;

    // 0x142543044: mov r10, r15
    r10 = v3078;

    // 0x142543047: xor r10, rdi
    r10 = v3123;

    // 0x14254304e: mov rcx, r10
    rcx = v3134;

    // 0x142543055: mov rsi, r10
    rsi = v3134;

    // 0x142543077: mov r10, r15
    r10 = v3078;

    // 0x14254307a: xor r10, rdi
    r10 = v3185;

    // 0x142543081: mov rcx, r10
    rcx = v3196;

    // 0x142543088: mov r11, r10
    r11 = v3196;

    // 0x1425430c0: mov r10, r15
    r10 = v3078;

    // 0x1425430c3: xor r10, rsi
    r10 = v3262;

    // 0x1425430ca: mov rcx, r10
    rcx = v3273;

    // 0x1425430d1: mov r11, r10
    r11 = v3273;

    // 0x142543105: mov r10, r15
    r10 = v3078;

    // 0x142543108: xor r10, rdi
    r10 = v3345;

    // 0x14254310f: mov rcx, r10
    rcx = v3356;

    // 0x142543116: mov r11, r10
    r11 = v3356;

    // 0x142543141: mov r8, rcx
    r8 = v3417;

    // 0x142543155: mov rdx, r15
    rdx = v3078;

    // 0x142543158: xor rdx, rdi
    rdx = v3437;

    // 0x14254315f: mov rcx, rdx
    rcx = v3448;

    // 0x142543166: mov rsi, rdx
    rsi = v3448;

    // 0x14254317d: mov r11, r15
    r11 = v3078;

    // 0x142543180: xor r11, r10
    r11 = v3484;

    // 0x142543187: mov rcx, r11
    rcx = v3495;

    // 0x14254318e: mov rdx, r11
    rdx = v3495;

    // 0x1425431c5: mov r10, r15
    r10 = v3078;

    // 0x1425431c8: xor r10, rsi
    r10 = v3563;

    // 0x1425431cf: mov rcx, r10
    rcx = v3574;

    // 0x1425431d6: mov r11, r10
    r11 = v3574;

    // 0x1425431fd: or rcx, rdi
    rcx = v3552;

    // 0x14254320e: mov r10, r15
    r10 = v3078;

    // 0x142543211: xor r10, rdi
    r10 = v3650;

    // 0x142543218: mov rcx, r10
    rcx = v3661;

    // 0x14254321f: mov r11, r10
    r11 = v3661;

    // 0x14254324e: mov r8, rcx
    r8 = v3726;

    // 0x14254325f: mov rdi, r15
    rdi = v3078;

    // 0x142543262: xor rdi, rsi
    rdi = v3746;

    // 0x142543269: mov rcx, rdi
    rcx = v3757;

    // 0x142543270: mov r10, rdi
    r10 = v3757;

    // 0x14254328b: mov rcx, r10
    rcx = v3797;

    // 0x14254328e: sub rcx, rax
    rcx = v3815;

    // 0x14254329e: imul r13, r8
    r13 = v3827;

    // 0x1425432ac: mov rdi, r15
    rdi = v3078;

    // 0x1425432af: xor rdi, rsi
    rdi = v3839;

    // 0x1425432b6: mov rcx, rdi
    rcx = v3850;

    // 0x1425432bd: mov r10, rdi
    r10 = v3850;

    // 0x1425432c4: shr r10, cl
    r10 = v3865;

    // 0x1425432c7: add r13, rax
    r13 = v3835;

    // 0x1425432db: mov rsi, r15
    rsi = v3078;

    // 0x1425432de: xor rsi, rax
    rsi = v3898;

    // 0x1425432e5: mov rcx, rsi
    rcx = v3909;

    // 0x1425432ec: mov rdi, rsi
    rdi = v3909;

    // 0x142543317: mov rsi, r15
    rsi = v3078;

    // 0x14254331a: xor rsi, rax
    rsi = v3965;

    // 0x142543321: mov rcx, rsi
    rcx = v3976;

    // 0x142543328: mov rdi, rsi
    rdi = v3976;

    // 0x142543367: lea rdi, [rsi + r13]
    rdi = v3879;

    // 0x14254337c: or rcx, r11
    rcx = v3958;

    // 0x14254338c: mov r14, r15
    r14 = v3078;

    // 0x14254338f: mov rdx, r15
    rdx = v3078;

    // 0x142543396: xor r14, r11
    r14 = v4102;

    // 0x14254339d: mov rcx, r14
    rcx = v4126;

    // 0x1425433a4: mov r15, r14
    r15 = v4126;

    // 0x1425433ab: shr r15, cl
    r15 = v4141;

    // 0x1425433e6: mov rbx, rdx
    rbx = v4106;

    // 0x1425433e9: xor rbx, r11
    rbx = v4214;

    // 0x1425433f0: mov rcx, rbx
    rcx = v4225;

    // 0x1425433f7: mov rax, rbx
    rax = v4225;

    // 0x142543412: mov r11, rax
    r11 = v4265;

    // 0x142543418: sub r11, rsi
    r11 = v4285;

    // 0x14254341b: sub r11, r8
    r11 = v4293;

    // 0x142543428: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2818;

    // 0x14254342c: mov r15, rdx
    r15 = v4311;

    // 0x14254342f: xor r15, r14
    r15 = v4309;

    // 0x142543436: mov rcx, r15
    rcx = v4322;

    // 0x14254343d: mov rbx, r15
    rbx = v4322;

    // 0x142543465: mov r15, rdx
    r15 = v4311;

    // 0x142543468: xor r15, r14
    r15 = v4372;

    // 0x14254346f: mov rcx, r15
    rcx = v4383;

    // 0x142543476: mov r11, r15
    r11 = v4383;

    // 0x1425434a1: mov r15, rdx
    r15 = v4311;

    // 0x1425434a4: xor r15, rbx
    r15 = v4439;

    // 0x1425434ab: mov rcx, r15
    rcx = v4450;

    // 0x1425434b6: mov r12, r15
    r12 = v4450;

    // 0x1425434eb: mov r15, rdx
    r15 = v4311;

    // 0x1425434ee: xor r15, r14
    r15 = v4530;

    // 0x1425434f5: mov rcx, r15
    rcx = v4541;

    // 0x1425434fc: mov r12, r15
    r12 = v4541;

    // 0x14254350d: mov r9, qword ptr [rbp - 0x18]
    r9 = v3052;

    // 0x142543533: xor rdx, r14
    rdx = v4616;

    // 0x14254353a: mov rcx, rdx
    rcx = v4625;

    // 0x142543541: mov r12, rdx
    r12 = v4625;

    // 0x14254355d: sub r12, rsi
    r12 = v4681;

    // 0x142543560: sub r12, r8
    r12 = v4689;

    // 0x142543563: sub r12, r10
    r12 = v4697;

    // 0x142543573: add r10, r8
    r10 = v4089;

    // 0x14254357a: mov r11, rax
    r11 = v4656;

    // 0x142543581: lea rdx, [r10 + rdi]
    rdx = v4077;

    // 0x142543585: add rdx, rcx
    rdx = v4748;

    // 0x142543599: add rdi, r10
    rdi = v4768;

    // 0x14254359c: add rdi, rcx
    rdi = v4776;

    // 0x1425435ac: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2889;

    // 0x1425435bf: add rcx, rsi
    rcx = v4794;

    // 0x1425435d0: mov rax, qword ptr [rbp - 0x28]
    rax = v2833;

    // 0x1425435f6: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2805;

    // 0x1425435fa: and rcx, 0xffffffffffff0000
    rcx = t7;

    // 0x142543604: or rsi, rcx
    rsi = t8;

    // 0x142543607: mov rax, qword ptr [rbp - 0x10]
    rax = v2818;

    // 0x14254360b: mov r15, rax
    r15 = v4922;

    // 0x142543615: add r15, qword ptr [rbp - 0x20]
    r15 = v3078;

    // 0x14254363f: mov rcx, r15
    rcx = v4933;

    // 0x14254364a: add rax, rcx
    rax = v4957;

    // 0x14254365b: imul r13, rsi
    r13 = t9;

    // 0x14254365f: or r11, qword ptr [rbp - 0x48]
    r11 = v4059;

    // 0x142543663: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3417;

    // 0x142543672: mov r12, r11
    r12 = v4988;

    // 0x142543675: or r11, rdx
    r11 = v4802;

    // 0x142543678: mov r10, qword ptr [rbp - 0x40]
    r10 = v3726;

    // 0x14254367c: or r11, r10
    r11 = v5021;

    // 0x14254367f: or r11, rcx
    r11 = v5023;

    // 0x1425436b8: add rdx, r13
    rdx = v4984;

    // 0x1425436d3: imul rax, rsi
    rax = t10;

    // 0x1425436d7: add rax, rcx
    rax = v5088;

    // 0x1425436da: imul rax, r10
    rax = v5092;

    // 0x1425436de: add rdx, rax
    rdx = t11;

    // 0x1425436e1: sub rcx, rax
    rcx = t12;

    // 0x1425436ee: imul rax, rsi
    rax = t13;

    // 0x1425436f2: imul rsi, r14
    rsi = t14;

    // 0x1425436f6: add rsi, qword ptr [rbp - 0x58]
    rsi = t15;

    // 0x1425436fa: add rax, rcx
    rax = t16;

    // 0x1425436fd: add rsi, rcx
    rsi = t17;

    // 0x142543700: mov r14, qword ptr [rbp - 0x30]
    r14 = v2889;

    // 0x142543708: add rdx, rax
    rdx = v5104;

    // 0x14254370b: sub rsi, rax
    rsi = v5146;

    // 0x14254370e: or r12, qword ptr [rbp - 0x38]
    r12 = v4811;

    // 0x142543712: mov r13, qword ptr [rbp - 0x78]
    r13 = v4196;

    // 0x142543716: or r12, r13
    r12 = v5183;

    // 0x14254371d: add rsi, rdx
    rsi = v5160;

    // 0x142543720: mov r12, qword ptr [rbp - 0x80]
    r12 = v2673;

    // 0x142543724: mov rax, qword ptr [rbp - 0x18]
    rax = v4828;

    // 0x142543742: mov rax, qword ptr [rbp - 0x20]
    rax = v4997;

    // 0x142543746: sub rcx, rax
    rcx = v5232;

    // 0x14254374d: add rcx, rax
    rcx = v5236;

    // 0x142543781: add rax, rcx
    rax = v5250;

    // 0x142543784: sub rbx, rcx
    rbx = v4943;

    // 0x142543787: sub rdx, rcx
    rdx = v5266;

    // 0x14254378a: sub rsi, rcx
    rsi = v5272;

    // 0x14254378d: sub r8, rcx
    r8 = v5283;

    // 0x142543790: sub r9, rcx
    r9 = v4949;

    // 0x142543793: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4957;

    // 0x142543797: add rbx, rcx
    rbx = v5335;

    // 0x14254379a: add r9, rcx
    r9 = v5335;

    // 0x14254379d: mov rcx, r14
    rcx = v5154;

    // 0x1425437a4: add rax, rbx
    rax = v5355;

    // 0x1425437a7: sub rdx, rbx
    rdx = v5303;

    // 0x1425437aa: sub rsi, rbx
    rsi = v5311;

    // 0x1425437ad: sub r8, rbx
    r8 = v5319;

    // 0x1425437b0: sub r9, rbx
    r9 = v5345;

    // 0x1425437b3: mov r10, qword ptr [rbp - 0x48]
    r10 = v4059;

    // 0x1425437bb: add rax, rdx
    rax = v5401;

    // 0x1425437be: sub rsi, rdx
    rsi = v5375;

    // 0x1425437c1: sub r8, rdx
    r8 = v5383;

    // 0x1425437c4: sub r9, rdx
    r9 = v5391;

    // 0x1425437c7: mov r14, r13
    r14 = v5183;

    // 0x1425437ce: add rax, rsi
    rax = v5439;

    // 0x1425437d1: sub r8, rsi
    r8 = v5421;

    // 0x1425437d4: sub r9, rsi
    r9 = v5429;

    // 0x1425437d7: mov r15, qword ptr [rbp - 0x60]
    r15 = v4656;

    // 0x1425437df: add rax, r8
    rax = v5469;

    // 0x1425437e2: sub r9, r8
    r9 = v5459;

    // 0x1425437e5: mov r13, qword ptr [rbp - 0x38]
    r13 = v4811;

    // 0x1425437ed: add r9, rax
    r9 = v5473;

    // 0x1425437f8: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3014;

    // 0x1425437ff: mov rsi, qword ptr [rbp - 0x70]
    rsi = v4851;

    // 0x142543803: sub rdx, rsi
    rdx = t18;

    // 0x142543810: add rax, rdx
    rax = t19;

    // 0x142543813: or r11, r14
    r11 = v5030;

    // 0x142543816: imul r11, rax
    r11 = v5528;

    // 0x142543827: add r11, rax
    r11 = v5543;

    // 0x142543838: mov dl, byte ptr [rbp - 2]
    rdx = t20;

    // 0x14254383b: or dl, cl
    rdx = t20;

    // 0x14254383d: mov r9, rcx
    r9 = v5353;

    // 0x14254384c: mov r8, qword ptr [rbp - 0xa8]
    r8 = v3035;

    // 0x142543853: mov rdx, r8
    rdx = v5605;

    // 0x142543856: imul rdx, rcx
    rdx = t21;

    // 0x14254385a: add rax, rdx
    rax = v5609;

    // 0x142543864: mov rax, qword ptr [rbp - 0x68]
    rax = v4871;

    // 0x142543868: add rax, rdx
    rax = t22;

    // 0x14254386b: sub rax, rsi
    rax = v5629;

    // 0x14254386e: mov rdx, rax
    rdx = v5637;

    // 0x14254387b: add rax, rdx
    rax = t23;

    // 0x14254387e: mov r11, r10
    r11 = v5399;

    // 0x142543885: add rax, rsi
    rax = v5623;

    // 0x142543892: imul rdx, r8
    rdx = t24;

    // 0x1425438a0: imul rsi, r8
    rsi = t25;

    // 0x1425438a7: imul rcx, r8
    rcx = t26;

    // 0x1425438ab: add rdx, rax
    rdx = v5673;

    // 0x1425438ae: sub rsi, rax
    rsi = v5679;

    // 0x1425438b1: sub rcx, rax
    rcx = v5690;

    // 0x1425438b4: mov rax, rsi
    rax = v5702;

    // 0x1425438bb: add rdx, rax
    rdx = v5694;

    // 0x1425438be: sub rcx, rax
    rcx = v5710;

    // 0x1425438c1: sub rsi, rax
    rsi = v5702;

    // 0x1425438c8: mov rbx, r15
    rbx = v5467;

    // 0x1425438cb: add rdx, rcx
    rdx = v5724;

    // 0x1425438ce: sub rsi, rcx
    rsi = v5740;

    // 0x1425438d1: mov r15, r13
    r15 = v5489;

    // 0x1425438d8: add rsi, rdx
    rsi = v5754;

    // 0x1425438f4: mov r10, qword ptr [rbp - 0x40]
    r10 = v3726;

    // 0x1425438f8: imul rax, r10
    rax = v5797;

    // 0x14254390d: add rcx, rax
    rcx = v5807;

    // 0x142543921: lea rdx, [rcx + rax]
    rdx = v5825;

    // 0x142543925: mov r8, qword ptr [rbp - 0x88]
    r8 = v4265;

    // 0x142543943: sub rdx, rsi
    rdx = v5873;

    // 0x142543957: add rcx, rax
    rcx = v5899;

    // 0x14254395a: add rcx, rsi
    rcx = v5907;

    // 0x14254396e: add rax, r8
    rax = v5925;

    // 0x142543979: mov r13, qword ptr [rbp - 0x10]
    r13 = v5039;

    // 0x14254397d: add r13, qword ptr [rbp - 0xb0]
    r13 = v2950;

    // 0x14254398e: add rax, rdi
    rax = v5966;

    // 0x142543991: imul rax, r10
    rax = v5968;

    // 0x1425439a9: sub rdi, rcx
    rdi = v5980;

    // 0x1425439bd: sub rdi, rdx
    rdi = v6002;

    // 0x1425439d2: sub rdi, r8
    rdi = v6024;

    // 0x1425439e6: sub rdi, r9
    rdi = v6040;

    // 0x1425439f3: add rax, rcx
    rax = v6082;

    // 0x1425439f6: add rax, rdx
    rax = v6090;

    // 0x1425439f9: add rax, r8
    rax = v6098;

    // 0x1425439fc: add rax, r9
    rax = v6106;

    // 0x1425439ff: add rax, rdi
    rax = v6114;

    // 0x142543a1a: pop rbp
    rbp = v2057;

    // 0x142b66395: mov rbp, rsp
    rbp = v6161;

    // 0x142b6639f: mov rax, qword ptr [r12]
    rax = v5206;

    // 0x142b663aa: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142b663b6: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x142b663be: mov r14, qword ptr [r12 + 0x198]
    r14 = v5937;

    // 0x142b663da: mov rax, rsi
    rax = v6222;

    // 0x142b663dd: mov r10, rsi
    r10 = v6222;

    // 0x142b663e3: mov rdx, rax
    rdx = v6228;

    // 0x142b66458: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x142b6646a: add rcx, rdx
    rcx = v6374;

    // 0x142b6647b: add rdx, qword ptr [r12 + 0x128]
    rdx = v6392;

    // 0x142b6648a: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x142b6649f: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x142b664ab: mov rdx, qword ptr [r12 + 0x88]
    rdx = v5196;

    // 0x142b664ba: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x142b664c6: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v5495;

    // 0x142b664d5: mov rdx, qword ptr [r12 + 0xf8]
    rdx = v2053;

    // 0x142b664e4: mov r9, qword ptr [r12 + 0x120]
    r9 = v2057;

    // 0x142b664f3: mov rdx, qword ptr [r12 + 0x150]
    rdx = v5557;

    // 0x142b66502: mov rdx, qword ptr [r12 + 0x158]
    rdx = v5776;

    // 0x142b66511: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x142b6655c: imul rcx, r11
    rcx = v6601;

    // 0x142b6659b: mov rdi, rsi
    rdi = v6674;

    // 0x142b665b5: mov rsi, r8
    rsi = v6209;

    // 0x142b665c9: sub rsi, rdx
    rsi = v6714;

    // 0x142b665e3: add rcx, rdx
    rcx = v6740;

    // 0x142b665ea: add rcx, rax
    rcx = v6759;

    // 0x142b66608: add rax, r9
    rax = t27;

    // 0x142b6660b: mov rcx, r10
    rcx = v6226;

    // 0x142b6660e: sub rcx, rax
    rcx = t28;

    // 0x142b6661b: add rsi, rcx
    rsi = t29;

    // 0x142b6662d: imul rsi, rcx
    rsi = v6812;

    // 0x142b66631: add rsi, rax
    rsi = t30;

    // 0x142b66676: mov r15, r11
    r15 = v6930;

    // 0x142b6668d: mov r10, rdx
    r10 = v6781;

    // 0x142b666b6: mov r8, rdx
    r8 = v6781;

    // 0x142b666cc: mov rax, rdx
    rax = v6781;

    // 0x142b66719: mov r11, r10
    r11 = v6976;

    // 0x142b66720: mov r14, r11
    r14 = v7210;

    // 0x142b66727: mov r11, r10
    r11 = v6976;

    // 0x142b667d3: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7085;

    // 0x142b667fa: mov rax, qword ptr [rbp - 0x10]
    rax = v7049;

    // 0x142b668a2: or r13, rax
    r13 = v7808;

    // 0x142b668b6: mov r10, qword ptr [rbp - 0x40]
    r10 = v6211;

    // 0x142b668d1: mov r15, qword ptr [rbp - 0xe0]
    r15 = v6930;

    // 0x142b668db: mov r8, qword ptr [rbp - 0x88]
    r8 = v6676;

    // 0x142b668f3: mov rax, qword ptr [rbp - 0x20]
    rax = v7232;

    // 0x142b668fe: mov r13, qword ptr [rbp - 0xd8]
    r13 = v7545;

    // 0x142b66941: mov r13, qword ptr [rbp - 0x28]
    r13 = v7210;

    // 0x142b6698b: mov r10, r15
    r10 = v7868;

    // 0x142b6699c: mov r15, r8
    r15 = v7878;

    // 0x142b669a4: mov rdx, qword ptr [rbp - 0x38]
    rdx = v6976;

    // 0x142b669c8: mov r12, qword ptr [rbp - 0x18]
    r12 = v7085;

    // 0x142b669e4: mov r11, qword ptr [rbp - 0x10]
    r11 = v7049;

    // 0x142b66a14: mov r8, qword ptr [rbp - 0x20]
    r8 = v7232;

    // 0x142b66a73: mov r13, qword ptr [rbp - 0x40]
    r13 = v6211;

    // 0x142b66a9a: mov r10, qword ptr [rbp - 0x38]
    r10 = v6976;

    // 0x142b66afc: mov r14, r8
    r14 = v8628;

    // 0x142b66b72: or r9, rax
    r9 = v8843;

    // 0x142b66b86: mov r8, r13
    r8 = v8441;

    // 0x142b66ba9: mov r12, qword ptr [rbp - 0x30]
    r12 = v6308;

    // 0x142b66bad: imul r10, r12
    r10 = v8898;

    // 0x142b66bde: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6691;

    // 0x142b66beb: mov r9, qword ptr [rbp - 0x100]
    r9 = v6289;

    // 0x142b66bf6: sub rdi, rsi
    rdi = v8966;

    // 0x142b66c0d: add r10, rsi
    r10 = v8998;

    // 0x142b66c14: mov r13, r15
    r13 = v8135;

    // 0x142b66c17: add r10, rax
    r10 = v9006;

    // 0x142b66c52: mov rax, qword ptr [rbp - 0x128]
    rax = v6480;

    // 0x142b66c5c: add rax, rsi
    rax = v9058;

    // 0x142b66c6d: mov r15, r14
    r15 = v9119;

    // 0x142b66c70: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8572;

    // 0x142b66c7f: mov rdx, rcx
    rdx = v9140;

    // 0x142b66c82: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6976;

    // 0x142b66c86: lea r14, [rsi + rcx]
    r14 = v9058;

    // 0x142b66c8a: imul r14, r12
    r14 = v9151;

    // 0x142b66c98: mov r9, r8
    r9 = v8870;

    // 0x142b66ca1: mov rbx, qword ptr [rbp - 0x20]
    rbx = v7232;

    // 0x142b66caf: mov r8, qword ptr [rbp - 0x18]
    r8 = v8531;

    // 0x142b66cd3: mov r8, qword ptr [rbp - 0x28]
    r8 = v7210;

    // 0x142b66d00: sub rsi, rax
    rsi = v9314;

    // 0x142b66d03: add r14, rax
    r14 = v9322;

    // 0x142b66d1a: mov r8, rax
    r8 = v9366;

    // 0x142b66d1d: add rsi, r15
    rsi = v9346;

    // 0x142b66d2a: imul rcx, qword ptr [rbp - 0x90]
    rcx = t31;

    // 0x142b66d3c: mov rdi, rcx
    rdi = v9386;

    // 0x142b66d3f: mov r10, rcx
    r10 = v9386;

    // 0x142b66d42: xor rdi, rax
    rdi = t32;

    // 0x142b66d45: imul rdi, rax
    rdi = t33;

    // 0x142b66d49: mov rcx, rdi
    rcx = v9403;

    // 0x142b66d4c: shr rcx, 0x3c
    rcx = t34;

    // 0x142b66d50: mov rdx, rdi
    rdx = v9403;

    // 0x142b66d53: shr rdx, 0x20
    rdx = t35;

    // 0x142b66d57: shr rdx, cl
    rdx = t36;

    // 0x142b66d5e: add r8, rsi
    r8 = v9432;

    // 0x142b66d68: xor rdx, rdi
    rdx = t37;

    // 0x142b66d6b: imul rdx, rax
    rdx = t38;

    // 0x142b66d79: mov rsi, r10
    rsi = v9394;

    // 0x142b66d7c: xor rsi, rax
    rsi = t39;

    // 0x142b66d7f: imul rsi, rax
    rsi = t40;

    // 0x142b66d83: mov rcx, rsi
    rcx = v9477;

    // 0x142b66d86: shr rcx, 0x3c
    rcx = t41;

    // 0x142b66d8a: mov r15, rsi
    r15 = v9477;

    // 0x142b66d8d: shr r15, 0x20
    r15 = t42;

    // 0x142b66d91: shr r15, cl
    r15 = t43;

    // 0x142b66d9e: mov rbx, r10
    rbx = v9394;

    // 0x142b66da1: xor rbx, rdi
    rbx = t44;

    // 0x142b66da4: imul rbx, rdi
    rbx = t45;

    // 0x142b66da8: mov rcx, rbx
    rcx = v9517;

    // 0x142b66dab: shr rcx, 0x3c
    rcx = t46;

    // 0x142b66daf: mov r14, rbx
    r14 = v9517;

    // 0x142b66db2: shr r14, 0x20
    r14 = t47;

    // 0x142b66db6: shr r14, cl
    r14 = t48;

    // 0x142b66db9: xor r15, rsi
    r15 = t49;

    // 0x142b66dbc: imul r15, rax
    r15 = t50;

    // 0x142b66dc0: xor r14, rbx
    r14 = t51;

    // 0x142b66dc3: imul r14, rdi
    r14 = t52;

    // 0x142b66dc7: xor r15, rdx
    r15 = t53;

    // 0x142b66ddb: add rax, r15
    rax = t54;

    // 0x142b66dde: xor r14, rdx
    r14 = t55;

    // 0x142b66ded: xor rdi, r14
    rdi = t56;

    // 0x142b66df0: setne cl
    rcx = t57;

    // 0x142b66e0b: mov rbx, r10
    rbx = v9394;

    // 0x142b66e0e: xor rbx, rsi
    rbx = t58;

    // 0x142b66e11: imul rbx, rsi
    rbx = t59;

    // 0x142b66e15: mov rcx, rbx
    rcx = v9654;

    // 0x142b66e18: shr rcx, 0x3c
    rcx = t60;

    // 0x142b66e1c: mov r14, rbx
    r14 = v9654;

    // 0x142b66e1f: shr r14, 0x20
    r14 = t61;

    // 0x142b66e23: shr r14, cl
    r14 = t62;

    // 0x142b66e30: mov r8, qword ptr [rbp - 0x78]
    r8 = v6846;

    // 0x142b66e40: xor r14, rbx
    r14 = t63;

    // 0x142b66e43: imul r14, rsi
    r14 = t64;

    // 0x142b66e47: xor r14, rdx
    r14 = t65;

    // 0x142b66e56: xor rcx, r14
    rcx = t66;

    // 0x142b66e59: setne sil
    rsi = t67;

    // 0x142b66e66: or rcx, rdi
    rcx = t68;

    // 0x142b66e69: sete sil
    rsi = t69;

    // 0x142b66e77: mov rbx, r10
    rbx = v9394;

    // 0x142b66e7a: xor rbx, rdi
    rbx = t70;

    // 0x142b66e7d: imul rbx, rdi
    rbx = t71;

    // 0x142b66e81: mov rcx, rbx
    rcx = v9768;

    // 0x142b66e84: shr rcx, 0x3c
    rcx = t72;

    // 0x142b66e88: mov r14, rbx
    r14 = v9768;

    // 0x142b66e8b: shr r14, 0x20
    r14 = t73;

    // 0x142b66e8f: shr r14, cl
    r14 = t74;

    // 0x142b66e99: mov r8, qword ptr [rbp - 0x70]
    r8 = v6959;

    // 0x142b66e9d: mov r11, qword ptr [rbp - 0xe8]
    r11 = v7387;

    // 0x142b66ea8: xor r14, rbx
    r14 = t75;

    // 0x142b66eab: imul r14, rdi
    r14 = t76;

    // 0x142b66eaf: xor r14, rdx
    r14 = t77;

    // 0x142b66ec1: setne dl
    rdx = t78;

    // 0x142b66ecd: sete cl
    rcx = t79;

    // 0x142b66ed0: and ecx, esi
    rcx = t80;

    // 0x142b66ed2: mov r8, rcx
    r8 = v9867;

    // 0x142b66ee3: mov r15, qword ptr [rbp - 0x80]
    r15 = v6560;

    // 0x142b66ee7: mov rdx, r15
    rdx = v9889;

    // 0x142b66eea: xor rdx, rdi
    rdx = v9887;

    // 0x142b66ef1: mov rcx, rdx
    rcx = v9900;

    // 0x142b66ef8: mov rsi, rdx
    rsi = v9900;

    // 0x142b66f0f: mov r14, r15
    r14 = v9889;

    // 0x142b66f12: xor r14, rbx
    r14 = v9936;

    // 0x142b66f19: mov rcx, r14
    rcx = v9947;

    // 0x142b66f20: mov rdx, r14
    rdx = v9947;

    // 0x142b66f42: mov rbx, r15
    rbx = v9889;

    // 0x142b66f45: xor rbx, rdi
    rbx = v9998;

    // 0x142b66f4c: mov rcx, rbx
    rcx = v10009;

    // 0x142b66f53: mov r14, rbx
    r14 = v10009;

    // 0x142b66f81: imul rax, r8
    rax = t81;

    // 0x142b66f85: mov r8, qword ptr [rbp - 0x30]
    r8 = v6308;

    // 0x142b66f8c: mov r10, r9
    r10 = v9171;

    // 0x142b66f9c: sub rsi, rax
    rsi = t82;

    // 0x142b66fa6: imul rsi, rdi
    rsi = v10093;

    // 0x142b66fc1: mov r9, r15
    r9 = v9889;

    // 0x142b66fc4: mov r14, r15
    r14 = v9889;

    // 0x142b66fc7: xor r14, rdi
    r14 = v10138;

    // 0x142b66fce: mov rcx, r14
    rcx = v10151;

    // 0x142b66fd5: mov r15, r14
    r15 = v10151;

    // 0x142b67005: mov r8, rcx
    r8 = v10232;

    // 0x142b67012: mov r14, r9
    r14 = v10140;

    // 0x142b67015: xor r14, rdi
    r14 = v10236;

    // 0x142b6701c: mov rcx, r14
    rcx = v10247;

    // 0x142b67023: mov r15, r14
    r15 = v10247;

    // 0x142b6702a: shr r15, cl
    r15 = v10262;

    // 0x142b67041: add rsi, rax
    rsi = t83;

    // 0x142b67044: sub r15, rsi
    r15 = t84;

    // 0x142b67051: add rdi, r15
    rdi = t85;

    // 0x142b67058: add rdi, rsi
    rdi = v10314;

    // 0x142b67065: mov r15, qword ptr [rbp - 0x60]
    r15 = v6428;

    // 0x142b67069: mov rax, r15
    rax = v10354;

    // 0x142b67073: mov rcx, rax
    rcx = v10365;

    // 0x142b6707a: mov rdx, rax
    rdx = v10365;

    // 0x142b67091: mov r14, r15
    r14 = v10354;

    // 0x142b6709b: mov rcx, r14
    rcx = v10412;

    // 0x142b670a2: mov rax, r14
    rax = v10412;

    // 0x142b670b7: mov rsi, r10
    rsi = v10082;

    // 0x142b670c4: mov r14, qword ptr [rbp - 0x100]
    r14 = v6289;

    // 0x142b670d8: sub rsi, rdi
    rsi = t86;

    // 0x142b670e6: mov r10, rsi
    r10 = v10505;

    // 0x142b67118: mov rsi, r15
    rsi = v10354;

    // 0x142b67122: mov rcx, rsi
    rcx = v10567;

    // 0x142b67129: mov rbx, rsi
    rbx = v10567;

    // 0x142b67133: mov rcx, qword ptr [rbp - 0x120]
    rcx = v7815;

    // 0x142b67141: mov r9, qword ptr [rbp - 0x58]
    r9 = v7432;

    // 0x142b6717f: mov rsi, r15
    rsi = v10354;

    // 0x142b67189: mov rcx, rsi
    rcx = v10680;

    // 0x142b67190: mov rbx, rsi
    rbx = v10680;

    // 0x142b6719a: mov rcx, r8
    rcx = v10598;

    // 0x142b6719d: mov r8, qword ptr [rbp - 0x68]
    r8 = v7880;

    // 0x142b671a1: mov r13, qword ptr [rbp - 0xc8]
    r13 = v8073;

    // 0x142b671ac: mov r8, qword ptr [rbp - 0xc0]
    r8 = v8120;

    // 0x142b671b3: mov r12, qword ptr [rbp - 0xa8]
    r12 = v8421;

    // 0x142b671be: mov r12, rcx
    r12 = v10709;

    // 0x142b671f6: mov r9, rcx
    r9 = v10801;

    // 0x142b67203: mov r11, r15
    r11 = v10354;

    // 0x142b6720d: mov rcx, r11
    rcx = v10821;

    // 0x142b67214: mov r8, r11
    r8 = v10821;

    // 0x142b67239: mov rax, r8
    rax = v10881;

    // 0x142b6723c: sub rax, rdi
    rax = t87;

    // 0x142b67246: sub rax, r10
    rax = v10901;

    // 0x142b67253: mov r14, qword ptr [rbp - 0x50]
    r14 = v6467;

    // 0x142b67257: mov rbx, r14
    rbx = v10930;

    // 0x142b6725a: xor rbx, rsi
    rbx = t88;

    // 0x142b6725d: imul rbx, rsi
    rbx = t89;

    // 0x142b67261: mov rcx, rbx
    rcx = v10941;

    // 0x142b67264: shr rcx, 0x3c
    rcx = t90;

    // 0x142b67268: mov rdx, rbx
    rdx = v10941;

    // 0x142b6726b: shr rdx, 0x20
    rdx = t91;

    // 0x142b6726f: shr rdx, cl
    rdx = t92;

    // 0x142b6727c: add r11, rax
    r11 = t93;

    // 0x142b6727f: xor rdx, rbx
    rdx = t94;

    // 0x142b67282: imul rdx, rsi
    rdx = t95;

    // 0x142b67290: mov rsi, r14
    rsi = v10930;

    // 0x142b67293: mov r15, r14
    r15 = v10930;

    // 0x142b67296: xor rsi, rax
    rsi = t96;

    // 0x142b67299: imul rsi, rax
    rsi = t97;

    // 0x142b6729d: mov rcx, rsi
    rcx = v11004;

    // 0x142b672a0: shr rcx, 0x3c
    rcx = t98;

    // 0x142b672a4: mov rbx, rsi
    rbx = v11004;

    // 0x142b672a7: shr rbx, 0x20
    rbx = t99;

    // 0x142b672ab: shr rbx, cl
    rbx = t100;

    // 0x142b672ae: xor rbx, rsi
    rbx = t101;

    // 0x142b672b1: imul rbx, rax
    rbx = t102;

    // 0x142b672b9: mov r14, qword ptr [rbp - 0x88]
    r14 = v6676;

    // 0x142b672ca: add rsi, rdi
    rsi = v10344;

    // 0x142b672d7: sub r8, rsi
    r8 = t103;

    // 0x142b672e5: xor rbx, rdx
    rbx = t104;

    // 0x142b672f7: sete cl
    rcx = t105;

    // 0x142b672fa: mov r13d, ecx
    r13 = t106;

    // 0x142b6730d: mov r10, r15
    r10 = v10995;

    // 0x142b67310: mov rbx, r15
    rbx = v10995;

    // 0x142b67313: xor rbx, rax
    rbx = t107;

    // 0x142b67316: imul rbx, rax
    rbx = t108;

    // 0x142b6731a: mov rcx, rbx
    rcx = v11145;

    // 0x142b6731d: shr rcx, 0x3c
    rcx = t109;

    // 0x142b67321: mov r15, rbx
    r15 = v11145;

    // 0x142b67324: shr r15, 0x20
    r15 = t110;

    // 0x142b67328: shr r15, cl
    r15 = t111;

    // 0x142b6732b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v8468;

    // 0x142b67332: mov r9, qword ptr [rbp - 0xb8]
    r9 = v8850;

    // 0x142b6733d: xor r15, rbx
    r15 = t112;

    // 0x142b67340: imul r15, rax
    r15 = t113;

    // 0x142b67344: xor r15, rdx
    r15 = t114;

    // 0x142b67356: sete cl
    rcx = t115;

    // 0x142b67359: mov r15d, ecx
    r15 = t116;

    // 0x142b6736c: mov r9, r10
    r9 = v11134;

    // 0x142b6736f: xor r9, rax
    r9 = t117;

    // 0x142b67372: imul r9, rax
    r9 = t118;

    // 0x142b67376: mov rcx, r9
    rcx = v11247;

    // 0x142b67379: shr rcx, 0x3c
    rcx = t119;

    // 0x142b6737d: mov rbx, r9
    rbx = v11247;

    // 0x142b67380: shr rbx, 0x20
    rbx = t120;

    // 0x142b67384: shr rbx, cl
    rbx = t121;

    // 0x142b67391: mov r12, qword ptr [rbp - 0xb0]
    r12 = v9020;

    // 0x142b67398: mov r10, qword ptr [rbp - 0xa0]
    r10 = v9436;

    // 0x142b673a3: xor rbx, r9
    rbx = t122;

    // 0x142b673a6: imul rbx, rax
    rbx = t123;

    // 0x142b673aa: xor rbx, rdx
    rbx = t124;

    // 0x142b673bf: sete cl
    rcx = t125;

    // 0x142b673c8: mov eax, r15d
    rax = t116;

    // 0x142b673cb: and eax, r13d
    rax = t126;

    // 0x142b673d3: mov r9, rcx
    r9 = v11349;

    // 0x142b673d6: mov r13, rcx
    r13 = v11349;

    // 0x142b673d9: mov r12, qword ptr [rbp - 0x58]
    r12 = v11079;

    // 0x142b673dd: or r13, r12
    r13 = v11360;

    // 0x142b673e0: mov r14, qword ptr [rbp - 0x70]
    r14 = v10101;

    // 0x142b673e4: mov rax, r14
    rax = v11369;

    // 0x142b673e7: or rax, qword ptr [rbp - 0x30]
    rax = v11371;

    // 0x142b673ef: or rax, qword ptr [rbp - 0x28]
    rax = v11373;

    // 0x142b673f3: or rax, r13
    rax = v11391;

    // 0x142b673f6: or rax, qword ptr [rbp - 0x20]
    rax = v11398;

    // 0x142b67404: imul rcx, rax
    rcx = v11412;

    // 0x142b67415: mov rbx, qword ptr [rbp - 0x50]
    rbx = v6467;

    // 0x142b67419: imul r10, rbx
    r10 = v11428;

    // 0x142b6742e: xor rbx, r15
    rbx = t127;

    // 0x142b67431: imul rbx, r15
    rbx = t128;

    // 0x142b67435: mov rcx, rbx
    rcx = v11454;

    // 0x142b67438: shr rcx, 0x3c
    rcx = t129;

    // 0x142b6743c: mov r10, rbx
    r10 = v11454;

    // 0x142b6743f: shr r10, 0x20
    r10 = t130;

    // 0x142b67443: shr r10, cl
    r10 = t131;

    // 0x142b67446: xor r10, rbx
    r10 = t132;

    // 0x142b67449: imul r10, r15
    r10 = t133;

    // 0x142b6744d: xor r10, rdx
    r10 = t134;

    // 0x142b67457: mov rcx, r10
    rcx = v11494;

    // 0x142b6745a: sub rcx, rdi
    rcx = t135;

    // 0x142b6745d: sub rcx, qword ptr [rbp - 0x140]
    rcx = v11514;

    // 0x142b67464: sub rcx, r11
    rcx = v11522;

    // 0x142b67467: sub rcx, r8
    rcx = v11530;

    // 0x142b67474: add rdx, rcx
    rdx = t136;

    // 0x142b67477: add rsi, qword ptr [rbp - 0x130]
    rsi = t137;

    // 0x142b6747e: add rsi, r8
    rsi = v11556;

    // 0x142b6748b: add rcx, rsi
    rcx = t138;

    // 0x142b67496: add rcx, rdx
    rcx = v11574;

    // 0x142b6749d: mov rsi, qword ptr [rbp - 0x108]
    rsi = v6196;

    // 0x142b674a4: mov rdi, qword ptr [rbp - 0x38]
    rdi = v6976;

    // 0x142b674a8: sub rsi, rdi
    rsi = v11616;

    // 0x142b674ab: mov rcx, rsi
    rcx = v11620;

    // 0x142b674ae: mov r8, qword ptr [rbp - 0x10]
    r8 = v9867;

    // 0x142b674b2: imul rcx, r8
    rcx = t139;

    // 0x142b674b6: add rdi, rcx
    rdi = v11632;

    // 0x142b674b9: mov rdx, qword ptr [rbp - 0x80]
    rdx = v6560;

    // 0x142b674bd: sub rdx, rdi
    rdx = t140;

    // 0x142b674c0: mov r11, r14
    r11 = v11369;

    // 0x142b674c3: imul rdx, r14
    rdx = v11646;

    // 0x142b674c7: add rdi, rdx
    rdi = t141;

    // 0x142b674ca: add rdx, rcx
    rdx = t142;

    // 0x142b674cd: sub rsi, rdx
    rsi = t143;

    // 0x142b674df: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10852;

    // 0x142b674e3: mov r10, rbx
    r10 = v11690;

    // 0x142b674e6: mov r15, qword ptr [rbp - 0x30]
    r15 = v10492;

    // 0x142b674ea: or r10, r15
    r10 = v11694;

    // 0x142b674f1: mov r14, qword ptr [rbp - 0x20]
    r14 = v10278;

    // 0x142b674f5: mov rdx, r14
    rdx = v11714;

    // 0x142b674f8: or rdx, r10
    rdx = v11696;

    // 0x142b674ff: add rdi, rdx
    rdi = v11660;

    // 0x142b67502: sub rsi, rdx
    rsi = v11676;

    // 0x142b67505: sub rcx, rdi
    rcx = t144;

    // 0x142b6750c: add rdi, rcx
    rdi = v11729;

    // 0x142b6750f: sub rsi, rcx
    rsi = v11737;

    // 0x142b67516: add rsi, rdi
    rsi = v11757;

    // 0x142b67520: mov rdx, qword ptr [rbp - 0x180]
    rdx = v6441;

    // 0x142b67527: mov rsi, qword ptr [rbp - 0x150]
    rsi = v9394;

    // 0x142b6752e: sub rsi, rdx
    rsi = t145;

    // 0x142b67531: imul rsi, r8
    rsi = t146;

    // 0x142b67535: mov rcx, qword ptr [rbp - 0x90]
    rcx = v6415;

    // 0x142b6753c: sub rcx, rdx
    rcx = t147;

    // 0x142b6753f: sub rcx, rsi
    rcx = t148;

    // 0x142b67542: imul rcx, rax
    rcx = v11822;

    // 0x142b67546: add rsi, rdx
    rsi = t149;

    // 0x142b67549: add rcx, rsi
    rcx = t150;

    // 0x142b67553: mov rax, qword ptr [rbp - 0x170]
    rax = v9619;

    // 0x142b6755a: or rax, qword ptr [rbp - 0x168]
    rax = t151;

    // 0x142b67561: mov r9, qword ptr [rbp - 0x18]
    r9 = v9849;

    // 0x142b67565: or r9, rax
    r9 = t152;

    // 0x142b6757a: imul rcx, rdx
    rcx = t153;

    // 0x142b6757e: mov r10, r14
    r10 = v11714;

    // 0x142b67581: or r10, rbx
    r10 = v11690;

    // 0x142b67588: mov r12, rbx
    r12 = v11690;

    // 0x142b6758b: or r9, qword ptr [rbp - 0x68]
    r9 = t154;

    // 0x142b6758f: or r9, r10
    r9 = v11920;

    // 0x142b67592: imul r9, rdx
    r9 = t155;

    // 0x142b675a0: imul rsi, r9
    rsi = t156;

    // 0x142b675a4: add rsi, rcx
    rsi = t157;

    // 0x142b675b1: imul rcx, rdx
    rcx = t158;

    // 0x142b675b5: imul r9, rax
    r9 = t159;

    // 0x142b675b9: add r9, rcx
    r9 = t160;

    // 0x142b675c0: add r9, rsi
    r9 = v11944;

    // 0x142b675c3: mov rbx, r14
    rbx = v11714;

    // 0x142b675c6: or rbx, r11
    rbx = v11654;

    // 0x142b675c9: mov rax, rbx
    rax = v11984;

    // 0x142b675cc: mov rdx, qword ptr [rbp - 0x188]
    rdx = v6454;

    // 0x142b675d3: imul rax, rdx
    rax = v11993;

    // 0x142b675e1: imul rcx, rax
    rcx = t161;

    // 0x142b675e5: add rcx, rdx
    rcx = t162;

    // 0x142b675f2: imul rsi, rdx
    rsi = t163;

    // 0x142b67600: imul r11, rax
    r11 = t164;

    // 0x142b67604: add rsi, r11
    rsi = t165;

    // 0x142b6760b: add rcx, rsi
    rcx = v12005;

    // 0x142b6760e: sub r11, rsi
    r11 = v12021;

    // 0x142b67611: mov r14, r13
    r14 = v11362;

    // 0x142b67614: or r14, r12
    r14 = v11918;

    // 0x142b6761b: add r11, rcx
    r11 = v12037;

    // 0x142b67628: mov rdx, qword ptr [rbp - 0x128]
    rdx = v6480;

    // 0x142b67633: mov rsi, r8
    rsi = v11630;

    // 0x142b67648: add rax, rcx
    rax = v12078;

    // 0x142b67675: add rsi, rcx
    rsi = v12104;

    // 0x142b67678: add r12, rcx
    r12 = v12104;

    // 0x142b6767f: add rax, rsi
    rax = v12136;

    // 0x142b67682: sub r12, rsi
    r12 = v12128;

    // 0x142b67685: or r14, r15
    r14 = v11694;

    // 0x142b6768c: add r12, rax
    r12 = v12140;

    // 0x142b67699: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6211;

    // 0x142b676a0: mov rdx, qword ptr [rbp - 0x198]
    rdx = v6493;

    // 0x142b676a7: sub rdx, rax
    rdx = t166;

    // 0x142b676b4: add rcx, rdx
    rcx = t167;

    // 0x142b676b7: mov r10, qword ptr [rbp - 0x148]
    r10 = v10763;

    // 0x142b676c5: mov rdx, qword ptr [rbp - 0x98]
    rdx = v6691;

    // 0x142b676d0: add rdx, qword ptr [rbp - 0x110]
    rdx = v6209;

    // 0x142b676de: mov r8b, byte ptr [rbp - 0x78]
    r8 = t168;

    // 0x142b676e2: mov esi, r8d
    rsi = t169;

    // 0x142b676e8: or sil, dl
    rsi = t170;

    // 0x142b67700: or r15, r13
    r15 = v12277;

    // 0x142b67703: imul r15, rcx
    r15 = v12198;

    // 0x142b67714: add r10, r15
    r10 = t171;

    // 0x142b67724: mov rdx, qword ptr [rbp - 0x190]
    rdx = v6506;

    // 0x142b6772b: sub rdx, rax
    rdx = t172;

    // 0x142b67738: add rcx, rdx
    rcx = t173;

    // 0x142b67754: mov r8, qword ptr [rbp - 0x60]
    r8 = v11356;

    // 0x142b67758: or rax, r8
    rax = v12358;

    // 0x142b6775b: imul rcx, rax
    rcx = v12329;

    // 0x142b6775f: add rdi, rcx
    rdi = t174;

    // 0x142b67773: imul rcx, rax
    rcx = v12388;

    // 0x142b67799: or rbx, qword ptr [rbp - 0x18]
    rbx = t175;

    // 0x142b677ab: mov rsi, qword ptr [rbp - 0x1a8]
    rsi = v6519;

    // 0x142b677b2: imul rax, rsi
    rax = t176;

    // 0x142b677b6: imul rbx, rsi
    rbx = t177;

    // 0x142b677c4: mov r13, rbx
    r13 = v12441;

    // 0x142b677c7: imul r13, rcx
    r13 = t178;

    // 0x142b677cb: add r13, rax
    r13 = t179;

    // 0x142b677ce: imul rbx, rdx
    rbx = t180;

    // 0x142b677dc: imul rax, rsi
    rax = t181;

    // 0x142b677e0: add rax, rbx
    rax = t182;

    // 0x142b677e8: add r13, rax
    r13 = v12453;

    // 0x142b677eb: sub rbx, rax
    rbx = v12461;

    // 0x142b67800: mov rax, rsi
    rax = v12435;

    // 0x142b67803: imul rax, rcx
    rax = t183;

    // 0x142b6780a: imul rcx, rsi
    rcx = t184;

    // 0x142b6780e: add rcx, rdx
    rcx = t185;

    // 0x142b67811: add rax, rbx
    rax = t186;

    // 0x142b67814: add rcx, rbx
    rcx = t187;

    // 0x142b67817: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10852;

    // 0x142b6781f: sub rcx, rsi
    rcx = v12538;

    // 0x142b6782c: add rdx, rcx
    rdx = t188;

    // 0x142b6782f: add r13, rsi
    r13 = v12483;

    // 0x142b67832: sub rax, rsi
    rax = v12530;

    // 0x142b67835: mov rbx, qword ptr [rbp - 0x58]
    rbx = v11079;

    // 0x142b6783d: add r13, rdx
    r13 = v12570;

    // 0x142b67840: sub rax, rdx
    rax = v12578;

    // 0x142b67847: add rax, r13
    rax = v12592;

    // 0x142b6784a: mov cl, byte ptr [rbp - 3]
    rcx = t189;

    // 0x142b67854: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10214;

    // 0x142b67862: mov r13, qword ptr [rbp - 0x178]
    r13 = v5204;

    // 0x142b67869: mov r8, qword ptr [rbp - 0x50]
    r8 = v11597;

    // 0x142b67871: mov r8, qword ptr [rbp - 0x108]
    r8 = v11777;

    // 0x142b6787c: mov r8, qword ptr [rbp - 0x90]
    r8 = v11842;

    // 0x142b67892: mov r8, qword ptr [rbp - 0x98]
    r8 = v12221;

    // 0x142b678a0: mov r8, qword ptr [rbp - 0xa0]
    r8 = v11430;

    // 0x142b678d1: setne al
    rax = t190;

    // 0x142b678d4: or al, cl
    rax = t190;

    // 0x142b678d6: and al, sil
    rax = t191;

    // 0x142b678dc: or rax, r14
    rax = v12156;

    // 0x142b678f7: add rax, rcx
    rax = v12815;

    // 0x142b678fa: imul rax, qword ptr [rbp - 0x1b0]
    rax = t192;

    // 0x142b67909: mov r11, qword ptr [rbp - 0x40]
    r11 = v6211;

    // 0x142b67920: mov rdx, qword ptr [rbp - 0x1b8]
    rdx = v6545;

    // 0x142b67927: imul rax, rdx
    rax = t193;

    // 0x142b67932: and rsi, rax
    rsi = t194;

    // 0x142b67938: or rcx, rsi
    rcx = t195;

    // 0x142b6793b: sub rax, rcx
    rax = t196;

    // 0x142b6793e: imul rax, qword ptr [rbp - 0x10]
    rax = t197;

    // 0x142b67943: add rax, rcx
    rax = t198;

    // 0x142b67946: mov rsi, qword ptr [rbp - 0x80]
    rsi = v11900;

    // 0x142b6794a: or rsi, qword ptr [rbp - 0x68]
    rsi = v11373;

    // 0x142b67960: sub rdx, rax
    rdx = t199;

    // 0x142b67963: imul rsi, rdx
    rsi = v12920;

    // 0x142b67967: add rax, rsi
    rax = t200;

    // 0x142b6796a: sub rdx, rsi
    rdx = t201;

    // 0x142b6796d: sub rcx, rax
    rcx = t202;

    // 0x142b67974: add rax, rcx
    rax = v12932;

    // 0x142b67977: sub rdx, rcx
    rdx = v12940;

    // 0x142b6797a: mov rcx, rdx
    rcx = v12968;

    // 0x142b67982: add rcx, rax
    rcx = v12960;

    // 0x142b67996: mov r14, qword ptr [rbp - 0x130]
    r14 = v6183;

    // 0x142b679ba: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6289;

    // 0x142b679d0: mov edx, dword ptr [rbp - 0xb8]
    rdx = t203;

    // 0x142b679d6: and edx, dword ptr [rbp - 0xa8]
    rdx = t204;

    // 0x142b679dc: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6676;

    // 0x142b679e6: mov r12d, dword ptr [rbp - 0xd0]
    r12 = t205;

    // 0x142b67a00: add rsi, qword ptr [rbp - 0xb0]
    rsi = t206;

    // 0x142b67a3e: add ecx, esi
    rcx = t207;

    // 0x142b67a40: sub ecx, r10d
    rcx = t207;

    // 0x142b67a4a: sub ecx, ebx
    rcx = t207;

    // 0x142b67a70: add r10, qword ptr [rbp - 0xf8]
    r10 = t208;

    // 0x142b67a7b: sub r8d, r10d
    r8 = t209;

    // 0x142b67a82: add r8d, r10d
    r8 = t210;

    // 0x142b67a89: sub eax, r8d
    rax = t211;

    // 0x142b67a94: sub r9d, r8d
    r9 = t212;

    // 0x142b67a97: sub r9d, eax
    r9 = t212;

    // 0x142b67a9e: shr rsi, 0x20
    rsi = t213;

    // 0x142b67aa2: sub esi, r8d
    rsi = t214;

    // 0x142b67aa5: lea ecx, [r8 + rax]
    rcx = t210;

    // 0x142b67aa9: sub esi, eax
    rsi = t214;

    // 0x142b67aab: add ecx, r9d
    rcx = t210;

    // 0x142b67aae: sub esi, r9d
    rsi = t214;

    // 0x142b67ab5: add esi, ecx
    rsi = t210;

    // 0x142b67abe: shr r10, 0x20
    r10 = t215;

    // 0x142b67ad3: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9867;

    // 0x142b67ad7: imul rax, rcx
    rax = t216;

    // 0x142b67ae5: imul rdx, rcx
    rdx = t217;

    // 0x142b67af3: add rcx, rdx
    rcx = t218;

    // 0x142b67af6: imul rcx, qword ptr [rbp - 0x70]
    rcx = v13429;

    // 0x142b67afb: sub rdx, rcx
    rdx = t219;

    // 0x142b67b08: add rsi, rdx
    rsi = t220;

    // 0x142b67b10: sub rdx, rsi
    rdx = v13441;

    // 0x142b67b1d: add rdi, rdx
    rdi = t221;

    // 0x142b67b25: sub rdx, rdi
    rdx = v13463;

    // 0x142b67b32: add r8, rdx
    r8 = t222;

    // 0x142b67b3a: sub rdx, r8
    rdx = v13485;

    // 0x142b67b47: add r9, rdx
    r9 = t223;

    // 0x142b67b4f: add rax, qword ptr [rbp - 0x118]
    rax = t224;

    // 0x142b67b56: add rax, rcx
    rax = t225;

    // 0x142b67b59: add rax, rsi
    rax = v13537;

    // 0x142b67b5c: add rax, rdi
    rax = v13545;

    // 0x142b67b5f: add rax, r8
    rax = v13553;

    // 0x142b67b62: add rax, r9
    rax = v13561;

    // 0x142b67b6f: add rcx, rax
    rcx = t226;

    // 0x142b67b72: add rcx, qword ptr [rbp - 0x50]
    rcx = t227;

    // 0x142b67b76: mov r12, r13
    r12 = v12640;

    // 0x142b67b80: pop rbp
    rbp = v6156;

    // 0x1403f3674: mov rsp, r12
    rsp = v13595;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12655;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12668;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v11974;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12066;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12716;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12167;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v12300;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12378;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v12416;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12612;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v12825;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12982;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403f3684: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t228;
    *(uint8_t*)0x7fff001fee4e = t229;
    *(uint8_t*)0x7fff001fee4d = t230;
    *(uint8_t*)0x7fff001fee4c = t231;
    *(uint8_t*)0x7fff001fee4b = t232;
    *(uint8_t*)0x7fff001fee4a = t233;
    *(uint8_t*)0x7fff001fee49 = t234;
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
    *(uint8_t*)0x7fff001fee77 = t235;
    *(uint8_t*)0x7fff001fee76 = t236;
    *(uint8_t*)0x7fff001fee75 = t237;
    *(uint8_t*)0x7fff001fee74 = t238;
    *(uint8_t*)0x7fff001fee73 = t239;
    *(uint8_t*)0x7fff001fee72 = t240;
    *(uint8_t*)0x7fff001fee71 = t241;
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
    *(uint8_t*)0x7fff001fee97 = t242;
    *(uint8_t*)0x7fff001fee96 = t243;
    *(uint8_t*)0x7fff001fee95 = t244;
    *(uint8_t*)0x7fff001fee94 = t245;
    *(uint8_t*)0x7fff001fee93 = t246;
    *(uint8_t*)0x7fff001fee92 = t247;
    *(uint8_t*)0x7fff001fee91 = t248;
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
    *(uint8_t*)0x7fff001feecf = t249;
    *(uint8_t*)0x7fff001feece = t250;
    *(uint8_t*)0x7fff001feecd = t251;
    *(uint8_t*)0x7fff001feecc = t252;
    *(uint8_t*)0x7fff001feecb = t253;
    *(uint8_t*)0x7fff001feeca = t254;
    *(uint8_t*)0x7fff001feec9 = t255;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t256;
    *(uint8_t*)0x7fff001fee26 = t257;
    *(uint8_t*)0x7fff001fee25 = t258;
    *(uint8_t*)0x7fff001fee24 = t259;
    *(uint8_t*)0x7fff001fee23 = t260;
    *(uint8_t*)0x7fff001fee22 = t261;
    *(uint8_t*)0x7fff001fee21 = t262;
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
    *(uint8_t*)0x7fff001fef2f = t263;
    *(uint8_t*)0x7fff001fef2e = t264;
    *(uint8_t*)0x7fff001fef2d = t265;
    *(uint8_t*)0x7fff001fef2c = t266;
    *(uint8_t*)0x7fff001fef2b = t267;
    *(uint8_t*)0x7fff001fef2a = t268;
    *(uint8_t*)0x7fff001fef29 = t269;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t270;
    *(uint8_t*)0x7fff001fef3e = t271;
    *(uint8_t*)0x7fff001fef3d = t272;
    *(uint8_t*)0x7fff001fef3c = t273;
    *(uint8_t*)0x7fff001fef3b = t274;
    *(uint8_t*)0x7fff001fef3a = t275;
    *(uint8_t*)0x7fff001fef39 = t276;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t277;
    *(uint8_t*)0x7fff001fef46 = t278;
    *(uint8_t*)0x7fff001fef45 = t279;
    *(uint8_t*)0x7fff001fef44 = t280;
    *(uint8_t*)0x7fff001fef43 = t281;
    *(uint8_t*)0x7fff001fef42 = t282;
    *(uint8_t*)0x7fff001fef41 = t283;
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
    *(uint8_t*)0x7fff001fef67 = t284;
    *(uint8_t*)0x7fff001fef66 = t285;
    *(uint8_t*)0x7fff001fef65 = t286;
    *(uint8_t*)0x7fff001fef64 = t287;
    *(uint8_t*)0x7fff001fef63 = t288;
    *(uint8_t*)0x7fff001fef62 = t289;
    *(uint8_t*)0x7fff001fef61 = t290;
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
    *(uint8_t*)0x7fff001fef97 = t291;
    *(uint8_t*)0x7fff001fef96 = t292;
    *(uint8_t*)0x7fff001fef95 = t293;
    *(uint8_t*)0x7fff001fef94 = t294;
    *(uint8_t*)0x7fff001fef93 = t295;
    *(uint8_t*)0x7fff001fef92 = t296;
    *(uint8_t*)0x7fff001fef91 = t297;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t298;
    *(uint8_t*)0x7fff001fef9e = t299;
    *(uint8_t*)0x7fff001fef9d = t300;
    *(uint8_t*)0x7fff001fef9c = t301;
    *(uint8_t*)0x7fff001fef9b = t302;
    *(uint8_t*)0x7fff001fef9a = t303;
    *(uint8_t*)0x7fff001fef99 = t304;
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
    *(uint8_t*)0x7fff001fefb7 = t305;
    *(uint8_t*)0x7fff001fefb6 = t306;
    *(uint8_t*)0x7fff001fefb5 = t307;
    *(uint8_t*)0x7fff001fefb4 = t308;
    *(uint8_t*)0x7fff001fefb3 = t309;
    *(uint8_t*)0x7fff001fefb2 = t310;
    *(uint8_t*)0x7fff001fefb1 = t311;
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

    // 0x1403e9aa5: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x142916cd7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x142916ce8: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142542efa: push rbp
    *(uint8_t*)0x7fff001fee37 = t284;
    *(uint8_t*)0x7fff001fee36 = t285;
    *(uint8_t*)0x7fff001fee35 = t286;
    *(uint8_t*)0x7fff001fee34 = t287;
    *(uint8_t*)0x7fff001fee33 = t288;
    *(uint8_t*)0x7fff001fee32 = t289;
    *(uint8_t*)0x7fff001fee31 = t290;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142542f09: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x142542f15: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t312;
    *(uint8_t*)0x7fff001fedde = t313;
    *(uint8_t*)0x7fff001feddd = t314;
    *(uint8_t*)0x7fff001feddc = t315;
    *(uint8_t*)0x7fff001feddb = t316;
    *(uint8_t*)0x7fff001fedda = t317;
    *(uint8_t*)0x7fff001fedd9 = t318;
    *(uint64_t*)0x7fff001fedd8 = v2805;

    // 0x142542f21: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2818;

    // 0x142542f78: cmp r9, rdi
    *(bytes<0>*)<sym> = 0xba6460f50d5282dc;

    // 0x142542f8f: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v2833;

    // 0x142542fab: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v2950;

    // 0x142542fb9: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v2889;

    // 0x142542fdb: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t319;
    *(uint8_t*)0x7fff001fed96 = t320;
    *(uint8_t*)0x7fff001fed95 = t321;
    *(uint8_t*)0x7fff001fed94 = t322;
    *(uint8_t*)0x7fff001fed93 = t323;
    *(uint8_t*)0x7fff001fed92 = t324;
    *(uint8_t*)0x7fff001fed91 = t325;
    *(uint64_t*)0x7fff001fed90 = v3014;

    // 0x142542fed: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t326;
    *(uint8_t*)0x7fff001fed8e = t327;
    *(uint8_t*)0x7fff001fed8d = t328;
    *(uint8_t*)0x7fff001fed8c = t329;
    *(uint8_t*)0x7fff001fed8b = t330;
    *(uint8_t*)0x7fff001fed8a = t331;
    *(uint8_t*)0x7fff001fed89 = t332;
    *(uint64_t*)0x7fff001fed88 = v3035;

    // 0x142543134: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x95cc39669d2e1ee2;

    // 0x142543144: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3417;

    // 0x14254323d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142543251: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3726;

    // 0x142543284: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3797;

    // 0x14254335c: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3052;

    // 0x142543363: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4059;

    // 0x142543392: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3078;

    // 0x1425433c5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425433d8: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v4196;

    // 0x14254340b: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4265;

    // 0x1425434b2: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x142543523: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xc3601a50eca9c072;

    // 0x14254357d: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4656;

    // 0x1425435b7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4811;

    // 0x1425435c2: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4828;

    // 0x1425435d7: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4851;

    // 0x1425435e8: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4871;

    // 0x142543646: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v4957;

    // 0x14254366e: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v4997;

    // 0x142543690: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v5039;

    // 0x142543728: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v5206;

    // 0x14254372c: mov qword ptr [r12 + 0x88], rsi
    *(uint8_t*)0x7fff001feecf = t333;
    *(uint8_t*)0x7fff001feece = t334;
    *(uint8_t*)0x7fff001feecd = t335;
    *(uint8_t*)0x7fff001feecc = t336;
    *(uint8_t*)0x7fff001feecb = t337;
    *(uint8_t*)0x7fff001feeca = t338;
    *(uint8_t*)0x7fff001feec9 = t339;
    *(uint64_t*)0x7fff001feec8 = v5196;

    // 0x1425437f0: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v5495;

    // 0x14254382a: mov qword ptr [r12 + 0x150], r11
    *(uint8_t*)0x7fff001fef97 = t340;
    *(uint8_t*)0x7fff001fef96 = t341;
    *(uint8_t*)0x7fff001fef95 = t342;
    *(uint8_t*)0x7fff001fef94 = t343;
    *(uint8_t*)0x7fff001fef93 = t344;
    *(uint8_t*)0x7fff001fef92 = t345;
    *(uint8_t*)0x7fff001fef91 = t346;
    *(uint64_t*)0x7fff001fef90 = v5557;

    // 0x1425438db: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t347;
    *(uint8_t*)0x7fff001fef9e = t348;
    *(uint8_t*)0x7fff001fef9d = t349;
    *(uint8_t*)0x7fff001fef9c = t350;
    *(uint8_t*)0x7fff001fef9b = t351;
    *(uint8_t*)0x7fff001fef9a = t352;
    *(uint8_t*)0x7fff001fef99 = t353;
    *(uint64_t*)0x7fff001fef98 = v5776;

    // 0x142543971: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v5937;

    // 0x142b66394: push rbp
    *(uint8_t*)0x7fff001fee37 = t354;
    *(uint8_t*)0x7fff001fee36 = t355;
    *(uint8_t*)0x7fff001fee35 = t356;
    *(uint8_t*)0x7fff001fee34 = t357;
    *(uint8_t*)0x7fff001fee33 = t358;
    *(uint8_t*)0x7fff001fee32 = t359;
    *(uint8_t*)0x7fff001fee31 = t360;
    *(uint64_t*)0x7fff001fee30 = v6156;

    // 0x142b663a3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xc0;
    *(uint8_t*)0x7fff001fed06 = 0x27;
    *(uint8_t*)0x7fff001fed05 = 0xa1;
    *(uint8_t*)0x7fff001fed04 = 0xd;
    *(uint8_t*)0x7fff001fed03 = 0xd8;
    *(uint8_t*)0x7fff001fed02 = 0xd2;
    *(uint8_t*)0x7fff001fed01 = 0x47;
    *(uint64_t*)0x7fff001fed00 = v6183;

    // 0x142b663af: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t361;
    *(uint8_t*)0x7fff001fed2e = t362;
    *(uint8_t*)0x7fff001fed2d = t363;
    *(uint8_t*)0x7fff001fed2c = t364;
    *(uint8_t*)0x7fff001fed2b = t365;
    *(uint8_t*)0x7fff001fed2a = t366;
    *(uint8_t*)0x7fff001fed29 = t367;
    *(uint64_t*)0x7fff001fed28 = v6196;

    // 0x142b66400: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfd5a9837c70810e3;

    // 0x142b66406: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x142b66415: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xfd5a9837c70810e4;

    // 0x142b66429: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x29dacf2ba463a0ee;

    // 0x142b66430: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v6308;

    // 0x142b6643e: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x29dacf2ba463a0ed;

    // 0x142b66444: mov byte ptr [rbp - 3], dl
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x142b6644a: mov qword ptr [rbp - 0x100], rdi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6289;

    // 0x142b66460: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x40;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x3d;
    *(uint64_t*)0x7fff001fed18 = v6361;

    // 0x142b66483: mov qword ptr [rbp - 0x1a0], rdx
    *(uint8_t*)0x7fff001fec97 = 0xc7;
    *(uint8_t*)0x7fff001fec96 = 0xaa;
    *(uint8_t*)0x7fff001fec95 = 0x2c;
    *(uint8_t*)0x7fff001fec94 = 0x92;
    *(uint8_t*)0x7fff001fec93 = 0xdc;
    *(uint8_t*)0x7fff001fec92 = 0xf4;
    *(uint8_t*)0x7fff001fec91 = 0x6a;
    *(uint64_t*)0x7fff001fec90 = v6396;

    // 0x142b6648f: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t368;
    *(uint8_t*)0x7fff001feda6 = t369;
    *(uint8_t*)0x7fff001feda5 = t370;
    *(uint8_t*)0x7fff001feda4 = t371;
    *(uint8_t*)0x7fff001feda3 = t372;
    *(uint8_t*)0x7fff001feda2 = t373;
    *(uint8_t*)0x7fff001feda1 = t374;
    *(uint64_t*)0x7fff001feda0 = v6415;

    // 0x142b6649b: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6428;

    // 0x142b664a4: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = t375;
    *(uint8_t*)0x7fff001fecb6 = t376;
    *(uint8_t*)0x7fff001fecb5 = t377;
    *(uint8_t*)0x7fff001fecb4 = t378;
    *(uint8_t*)0x7fff001fecb3 = t379;
    *(uint8_t*)0x7fff001fecb2 = t380;
    *(uint8_t*)0x7fff001fecb1 = t381;
    *(uint64_t*)0x7fff001fecb0 = v6441;

    // 0x142b664b3: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t382;
    *(uint8_t*)0x7fff001fecae = t383;
    *(uint8_t*)0x7fff001fecad = t384;
    *(uint8_t*)0x7fff001fecac = t385;
    *(uint8_t*)0x7fff001fecab = t386;
    *(uint8_t*)0x7fff001fecaa = t387;
    *(uint8_t*)0x7fff001feca9 = t388;
    *(uint64_t*)0x7fff001feca8 = v6454;

    // 0x142b664c2: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = t389;
    *(uint8_t*)0x7fff001fede6 = t390;
    *(uint8_t*)0x7fff001fede5 = t391;
    *(uint8_t*)0x7fff001fede4 = t392;
    *(uint8_t*)0x7fff001fede3 = t393;
    *(uint8_t*)0x7fff001fede2 = t394;
    *(uint8_t*)0x7fff001fede1 = t395;
    *(uint64_t*)0x7fff001fede0 = v6467;

    // 0x142b664ce: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v6480;

    // 0x142b664dd: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec9f = t396;
    *(uint8_t*)0x7fff001fec9e = t397;
    *(uint8_t*)0x7fff001fec9d = t398;
    *(uint8_t*)0x7fff001fec9c = t399;
    *(uint8_t*)0x7fff001fec9b = t400;
    *(uint8_t*)0x7fff001fec9a = t401;
    *(uint8_t*)0x7fff001fec99 = t402;
    *(uint64_t*)0x7fff001fec98 = v6493;

    // 0x142b664ec: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t403;
    *(uint8_t*)0x7fff001feca6 = t404;
    *(uint8_t*)0x7fff001feca5 = t405;
    *(uint8_t*)0x7fff001feca4 = t406;
    *(uint8_t*)0x7fff001feca3 = t407;
    *(uint8_t*)0x7fff001feca2 = t408;
    *(uint8_t*)0x7fff001feca1 = t409;
    *(uint64_t*)0x7fff001feca0 = v6506;

    // 0x142b664fb: mov qword ptr [rbp - 0x1a8], rdx
    *(uint8_t*)0x7fff001fec8f = t410;
    *(uint8_t*)0x7fff001fec8e = t411;
    *(uint8_t*)0x7fff001fec8d = t412;
    *(uint8_t*)0x7fff001fec8c = t413;
    *(uint8_t*)0x7fff001fec8b = t414;
    *(uint8_t*)0x7fff001fec8a = t415;
    *(uint8_t*)0x7fff001fec89 = t416;
    *(uint64_t*)0x7fff001fec88 = v6519;

    // 0x142b6650a: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t417;
    *(uint8_t*)0x7fff001fec86 = t418;
    *(uint8_t*)0x7fff001fec85 = t419;
    *(uint8_t*)0x7fff001fec84 = t420;
    *(uint8_t*)0x7fff001fec83 = t421;
    *(uint8_t*)0x7fff001fec82 = t422;
    *(uint8_t*)0x7fff001fec81 = t423;
    *(uint64_t*)0x7fff001fec80 = v6532;

    // 0x142b66519: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t424;
    *(uint8_t*)0x7fff001fec7e = t425;
    *(uint8_t*)0x7fff001fec7d = t426;
    *(uint8_t*)0x7fff001fec7c = t427;
    *(uint8_t*)0x7fff001fec7b = t428;
    *(uint8_t*)0x7fff001fec7a = t429;
    *(uint8_t*)0x7fff001fec79 = t430;
    *(uint64_t*)0x7fff001fec78 = v6545;

    // 0x142b6652e: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6560;

    // 0x142b66581: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe261923a954d9825;

    // 0x142b66584: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x142b66594: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe261923a954d9826;

    // 0x142b665bc: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v6691;

    // 0x142b665dc: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v6209;

    // 0x142b66623: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6676;

    // 0x142b66634: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t431;
    *(uint8_t*)0x7fff001fedbe = t432;
    *(uint8_t*)0x7fff001fedbd = t433;
    *(uint8_t*)0x7fff001fedbc = t434;
    *(uint8_t*)0x7fff001fedbb = t435;
    *(uint8_t*)0x7fff001fedba = t436;
    *(uint8_t*)0x7fff001fedb9 = t437;
    *(uint64_t*)0x7fff001fedb8 = v6846;

    // 0x142b66642: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x5a;
    *(uint8_t*)0x7fff001fedf6 = 0x42;
    *(uint8_t*)0x7fff001fedf5 = 0xac;
    *(uint8_t*)0x7fff001fedf4 = 0xb0;
    *(uint8_t*)0x7fff001fedf3 = 0x7c;
    *(uint8_t*)0x7fff001fedf2 = 0xbb;
    *(uint8_t*)0x7fff001fedf1 = 0xf;
    *(uint64_t*)0x7fff001fedf0 = v6211;

    // 0x142b66663: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x83452b8b;

    // 0x142b66679: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0xf4;
    *(uint8_t*)0x7fff001fed56 = 0x23;
    *(uint8_t*)0x7fff001fed55 = 0x32;
    *(uint8_t*)0x7fff001fed54 = 0x73;
    *(uint64_t*)0x7fff001fed50 = v6930;

    // 0x142b66684: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6959;

    // 0x142b666c0: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v7049;

    // 0x142b666c6: mov dword ptr [rbp - 0xf8], eax
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x142b666d3: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v7085;

    // 0x142b666e1: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b666e8: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66723: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v7210;

    // 0x142b6672e: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v7232;

    // 0x142b66736: cmp esi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6673d: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66752: test edx, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6675d: cmp edi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66785: mov qword ptr [rbp - 0xe8], rbx
    *(uint64_t*)0x7fff001fed48 = v7387;

    // 0x142b667b2: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v7432;

    // 0x142b667e5: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v6976;

    // 0x142b667f4: cmp edx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66802: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v7545;

    // 0x142b6680c: mov qword ptr [rbp - 0x178], r12
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x7f;
    *(uint8_t*)0x7fff001fecbc = 0xff;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x1f;
    *(uint8_t*)0x7fff001fecb9 = 0xee;
    *(uint64_t*)0x7fff001fecb8 = v5204;

    // 0x142b66816: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6685a: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b66871: cmp edx, esi
    *(bytes<0>*)<sym> = 0xf13ab490;

    // 0x142b6687a: test ecx, 0x1ffffff1
    *(bytes<0>*)<sym> = 0x113ab490;

    // 0x142b66887: cmp esi, r14d
    *(bytes<0>*)<sym> = 0x10;

    // 0x142b668a5: mov qword ptr [rbp - 0x120], r13
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x81;
    *(uint8_t*)0x7fff001fed12 = 0x75;
    *(uint8_t*)0x7fff001fed11 = 0x78;
    *(uint64_t*)0x7fff001fed10 = v7815;

    // 0x142b668e6: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7880;

    // 0x142b6690b: cmp edx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66911: test r13d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66928: test r11d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66936: cmp r14d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b6696a: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x7;
    *(uint8_t*)0x7fff001fed6d = 0xe;
    *(uint8_t*)0x7fff001fed6c = 0xc5;
    *(uint64_t*)0x7fff001fed68 = v8073;

    // 0x142b66995: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v8120;

    // 0x142b669d7: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b669de: cmp r14d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66a1c: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66a22: test esi, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66a32: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66a62: mov qword ptr [rbp - 0xa8], r14
    *(uint8_t*)0x7fff001fed8f = 0x14;
    *(uint8_t*)0x7fff001fed8e = 0x46;
    *(uint8_t*)0x7fff001fed8d = 0xd5;
    *(uint8_t*)0x7fff001fed8c = 0xed;
    *(uint64_t*)0x7fff001fed88 = v8421;

    // 0x142b66a8e: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v8468;

    // 0x142b66aba: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v8531;

    // 0x142b66ac3: cmp edi, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xfd93632;

    // 0x142b66aca: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v8572;

    // 0x142b66ad7: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66af6: mov dword ptr [rbp - 0x48], edi
    *(uint32_t*)0x7fff001fede8 = 0x1bc22759;

    // 0x142b66b2b: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x1;

    // 0x142b66b41: test edi, 0x1ffe0001
    *(bytes<0>*)<sym> = 0x43c0000;

    // 0x142b66b4d: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xe43c0000;

    // 0x142b66b56: cmp eax, r12d
    *(bytes<0>*)<sym> = 0x20000;

    // 0x142b66b75: mov qword ptr [rbp - 0xb8], r9
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x4;
    *(uint8_t*)0x7fff001fed7c = 0xeb;
    *(uint64_t*)0x7fff001fed78 = v8850;

    // 0x142b66c1a: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v9020;

    // 0x142b66ca8: cmp dword ptr [rbp - 0x48], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66cb9: test r8d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142b66ccd: cmp edx, dword ptr [rbp - 0xf8]
    *(bytes<0>*)<sym> = 0x1bc22759;

    // 0x142b66d09: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x7;
    *(uint8_t*)0x7fff001fedeb = 0xde;
    *(uint8_t*)0x7fff001fedea = 0x11;
    *(uint8_t*)0x7fff001fede9 = 0x3a;
    *(uint64_t*)0x7fff001fede8 = v9346;

    // 0x142b66d61: mov qword ptr [rbp - 0xa0], r8
    *(uint64_t*)0x7fff001fed90 = v9436;

    // 0x142b66dca: mov qword ptr [rbp - 0xf8], r15
    *(uint8_t*)0x7fff001fed3f = t438;
    *(uint8_t*)0x7fff001fed3e = t439;
    *(uint8_t*)0x7fff001fed3d = t440;
    *(uint8_t*)0x7fff001fed3c = t441;
    *(uint8_t*)0x7fff001fed3b = t442;
    *(uint8_t*)0x7fff001fed3a = t443;
    *(uint8_t*)0x7fff001fed39 = t444;
    *(uint64_t*)0x7fff001fed38 = v9568;

    // 0x142b66df3: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v9619;

    // 0x142b66e04: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = t445;
    *(uint8_t*)0x7fff001fece6 = t446;
    *(uint8_t*)0x7fff001fece5 = t447;
    *(uint8_t*)0x7fff001fece4 = t448;
    *(uint8_t*)0x7fff001fece3 = t449;
    *(uint8_t*)0x7fff001fece2 = t450;
    *(uint8_t*)0x7fff001fece1 = t451;
    *(uint64_t*)0x7fff001fece0 = v9394;

    // 0x142b66e3b: mov word ptr [rcx + r8], r11w
    *(uint16_t*)0x7fff001fecf8 = 0x2b8b;

    // 0x142b66e5d: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v9728;

    // 0x142b66ea4: mov qword ptr [r8 + rcx], r11
    *(uint64_t*)0x7fff001fecf8 = v9801;

    // 0x142b66ebe: cmp r14, rcx
    *(bytes<0>*)<sym> = t452;

    // 0x142b66ec4: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v9849;

    // 0x142b66ed0: and ecx, esi
    *(bytes<0>*)<sym> = t453;

    // 0x142b66ed5: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t454;
    *(uint8_t*)0x7fff001fee26 = t455;
    *(uint8_t*)0x7fff001fee25 = t456;
    *(uint8_t*)0x7fff001fee24 = t457;
    *(uint8_t*)0x7fff001fee23 = t458;
    *(uint8_t*)0x7fff001fee22 = t459;
    *(uint8_t*)0x7fff001fee21 = t460;
    *(uint64_t*)0x7fff001fee20 = v9867;

    // 0x142b66fa2: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10101;

    // 0x142b66fad: mov qword ptr [rbp - 0xf0], r11
    *(uint8_t*)0x7fff001fed47 = 0x51;
    *(uint8_t*)0x7fff001fed46 = 0x7f;
    *(uint8_t*)0x7fff001fed45 = 0xd4;
    *(uint8_t*)0x7fff001fed44 = 0xdf;
    *(uint8_t*)0x7fff001fed43 = 0xa3;
    *(uint8_t*)0x7fff001fed42 = 0x5e;
    *(uint8_t*)0x7fff001fed41 = 0xbf;
    *(uint64_t*)0x7fff001fed40 = v10118;

    // 0x142b66ffb: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x27;
    *(uint8_t*)0x7fff001fed4e = 0x6;
    *(uint8_t*)0x7fff001fed4d = 0x37;
    *(uint8_t*)0x7fff001fed4c = 0xe4;
    *(uint8_t*)0x7fff001fed4b = 0x57;
    *(uint8_t*)0x7fff001fed4a = 0x3e;
    *(uint8_t*)0x7fff001fed49 = 0x5b;
    *(uint64_t*)0x7fff001fed48 = v10214;

    // 0x142b67033: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10278;

    // 0x142b670de: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10492;

    // 0x142b670fb: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x2e;
    *(uint8_t*)0x7fff001fecd6 = 0x1a;
    *(uint8_t*)0x7fff001fecd5 = 0xe7;
    *(uint8_t*)0x7fff001fecd4 = 0xc3;
    *(uint8_t*)0x7fff001fecd3 = 0xdd;
    *(uint8_t*)0x7fff001fecd2 = 0xa2;
    *(uint8_t*)0x7fff001fecd1 = 0xe1;
    *(uint64_t*)0x7fff001fecd0 = v10527;

    // 0x142b67108: mov dword ptr [rbp - 0xd8], ecx
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint32_t*)0x7fff001fed58 = 0x0;

    // 0x142b67145: mov qword ptr [r9 + r8], rcx
    *(uint64_t*)0x7fff001fecf8 = v10596;

    // 0x142b67162: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = 0xb5;
    *(uint8_t*)0x7fff001fecde = 0x51;
    *(uint8_t*)0x7fff001fecdd = 0x98;
    *(uint8_t*)0x7fff001fecdc = 0xca;
    *(uint8_t*)0x7fff001fecdb = 0x4f;
    *(uint8_t*)0x7fff001fecda = 0xc1;
    *(uint8_t*)0x7fff001fecd9 = 0x12;
    *(uint64_t*)0x7fff001fecd8 = v10640;

    // 0x142b6716f: mov dword ptr [rbp - 0xe0], ecx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x142b671a8: mov qword ptr [r8 + rcx], r13
    *(uint64_t*)0x7fff001fecf8 = v10713;

    // 0x142b671ba: mov qword ptr [r8 + rcx], r12
    *(uint64_t*)0x7fff001fecf8 = v10728;

    // 0x142b671d8: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0xb1;
    *(uint8_t*)0x7fff001fecee = 0x24;
    *(uint8_t*)0x7fff001feced = 0xc;
    *(uint8_t*)0x7fff001fecec = 0x3a;
    *(uint8_t*)0x7fff001feceb = 0x85;
    *(uint8_t*)0x7fff001fecea = 0x72;
    *(uint8_t*)0x7fff001fece9 = 0xc6;
    *(uint64_t*)0x7fff001fece8 = v10763;

    // 0x142b671e7: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x142b67224: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10852;

    // 0x142b67232: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x78;
    *(uint8_t*)0x7fff001fed76 = 0x2a;
    *(uint8_t*)0x7fff001fed75 = 0xe;
    *(uint8_t*)0x7fff001fed74 = 0xe3;
    *(uint8_t*)0x7fff001fed73 = 0xb0;
    *(uint8_t*)0x7fff001fed72 = 0xcc;
    *(uint8_t*)0x7fff001fed71 = 0xc3;
    *(uint64_t*)0x7fff001fed70 = v10881;

    // 0x142b6723f: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v10509;

    // 0x142b672dd: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11079;

    // 0x142b672f4: cmp rbx, rax
    *(bytes<0>*)<sym> = t461;

    // 0x142b672fa: mov r13d, ecx
    *(bytes<0>*)<sym> = t462;

    // 0x142b672fd: mov dword ptr [rbp - 0xa8], ecx
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint32_t*)0x7fff001fed88 = t462;

    // 0x142b67339: mov qword ptr [rcx + r12], r9
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x4;
    *(uint8_t*)0x7fff001fecfc = 0xeb;
    *(uint8_t*)0x7fff001fecfb = 0x2f;
    *(uint8_t*)0x7fff001fecfa = 0xd9;
    *(uint8_t*)0x7fff001fecf9 = 0x36;
    *(uint64_t*)0x7fff001fecf8 = v11176;

    // 0x142b67353: cmp r15, rax
    *(bytes<0>*)<sym> = t463;

    // 0x142b67359: mov r15d, ecx
    *(bytes<0>*)<sym> = t464;

    // 0x142b6735c: mov dword ptr [rbp - 0xd0], ecx
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint32_t*)0x7fff001fed60 = t464;

    // 0x142b6739f: mov qword ptr [rcx + r12], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v11280;

    // 0x142b673b7: cmp rbx, rax
    *(bytes<0>*)<sym> = t465;

    // 0x142b673c2: mov dword ptr [rbp - 0xb8], ecx
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = t466;

    // 0x142b673cb: and eax, r13d
    *(bytes<0>*)<sym> = t467;

    // 0x142b673eb: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11373;

    // 0x142b6741d: mov qword ptr [rbp - 0xa0], r10
    *(uint8_t*)0x7fff001fed97 = t468;
    *(uint8_t*)0x7fff001fed96 = t469;
    *(uint8_t*)0x7fff001fed95 = t470;
    *(uint8_t*)0x7fff001fed94 = t471;
    *(uint8_t*)0x7fff001fed93 = t472;
    *(uint8_t*)0x7fff001fed92 = t473;
    *(uint8_t*)0x7fff001fed91 = t474;
    *(uint64_t*)0x7fff001fed90 = v11430;

    // 0x142b67450: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = t475;
    *(uint8_t*)0x7fff001fed86 = t476;
    *(uint8_t*)0x7fff001fed85 = t477;
    *(uint8_t*)0x7fff001fed84 = t478;
    *(uint8_t*)0x7fff001fed83 = t479;
    *(uint8_t*)0x7fff001fed82 = t480;
    *(uint8_t*)0x7fff001fed81 = t481;
    *(uint64_t*)0x7fff001fed80 = v11494;

    // 0x142b6748e: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v11356;

    // 0x142b67499: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t482;
    *(uint8_t*)0x7fff001fede6 = t483;
    *(uint8_t*)0x7fff001fede5 = t484;
    *(uint8_t*)0x7fff001fede4 = t485;
    *(uint8_t*)0x7fff001fede3 = t486;
    *(uint8_t*)0x7fff001fede2 = t487;
    *(uint8_t*)0x7fff001fede1 = t488;
    *(uint64_t*)0x7fff001fede0 = v11597;

    // 0x142b674ed: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11696;

    // 0x142b67519: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t489;
    *(uint8_t*)0x7fff001fed2e = t490;
    *(uint8_t*)0x7fff001fed2d = t491;
    *(uint8_t*)0x7fff001fed2c = t492;
    *(uint8_t*)0x7fff001fed2b = t493;
    *(uint8_t*)0x7fff001fed2a = t494;
    *(uint8_t*)0x7fff001fed29 = t495;
    *(uint64_t*)0x7fff001fed28 = v11777;

    // 0x142b6754c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t496;
    *(uint8_t*)0x7fff001feda6 = t497;
    *(uint8_t*)0x7fff001feda5 = t498;
    *(uint8_t*)0x7fff001feda4 = t499;
    *(uint8_t*)0x7fff001feda3 = t500;
    *(uint8_t*)0x7fff001feda2 = t501;
    *(uint8_t*)0x7fff001feda1 = t502;
    *(uint64_t*)0x7fff001feda0 = v11842;

    // 0x142b67568: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t503;
    *(uint8_t*)0x7fff001fee1e = t504;
    *(uint8_t*)0x7fff001fee1d = t505;
    *(uint8_t*)0x7fff001fee1c = t506;
    *(uint8_t*)0x7fff001fee1b = t507;
    *(uint8_t*)0x7fff001fee1a = t508;
    *(uint8_t*)0x7fff001fee19 = t509;
    *(uint64_t*)0x7fff001fee18 = v11872;

    // 0x142b67584: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11900;

    // 0x142b676d7: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x7f;
    *(uint8_t*)0x7fff001fed9c = 0xff;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x1f;
    *(uint8_t*)0x7fff001fed99 = 0xf0;
    *(uint64_t*)0x7fff001fed98 = v12221;

    // 0x142b676e2: mov esi, r8d
    *(bytes<0>*)<sym> = t510;

    // 0x142b6786d: mov qword ptr [r13], r8
    *(uint8_t*)0x7fff001fee47 = t511;
    *(uint8_t*)0x7fff001fee46 = t512;
    *(uint8_t*)0x7fff001fee45 = t513;
    *(uint8_t*)0x7fff001fee44 = t514;
    *(uint8_t*)0x7fff001fee43 = t515;
    *(uint8_t*)0x7fff001fee42 = t516;
    *(uint8_t*)0x7fff001fee41 = t517;
    *(uint64_t*)0x7fff001fee40 = v12642;

    // 0x142b67878: mov qword ptr [r13 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t518;
    *(uint8_t*)0x7fff001fee4e = t519;
    *(uint8_t*)0x7fff001fee4d = t520;
    *(uint8_t*)0x7fff001fee4c = t521;
    *(uint8_t*)0x7fff001fee4b = t522;
    *(uint8_t*)0x7fff001fee4a = t523;
    *(uint8_t*)0x7fff001fee49 = t524;
    *(uint64_t*)0x7fff001fee48 = v12655;

    // 0x142b67883: mov qword ptr [r13 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t525;
    *(uint8_t*)0x7fff001fee76 = t526;
    *(uint8_t*)0x7fff001fee75 = t527;
    *(uint8_t*)0x7fff001fee74 = t528;
    *(uint8_t*)0x7fff001fee73 = t529;
    *(uint8_t*)0x7fff001fee72 = t530;
    *(uint8_t*)0x7fff001fee71 = t531;
    *(uint64_t*)0x7fff001fee70 = v12668;

    // 0x142b67887: mov qword ptr [r13 + 0x50], r9
    *(uint8_t*)0x7fff001fee97 = t532;
    *(uint8_t*)0x7fff001fee96 = t533;
    *(uint8_t*)0x7fff001fee95 = t534;
    *(uint8_t*)0x7fff001fee94 = t535;
    *(uint8_t*)0x7fff001fee93 = t536;
    *(uint8_t*)0x7fff001fee92 = t537;
    *(uint8_t*)0x7fff001fee91 = t538;
    *(uint64_t*)0x7fff001fee90 = v11974;

    // 0x142b6788b: mov qword ptr [r13 + 0x88], r11
    *(uint8_t*)0x7fff001feecf = t539;
    *(uint8_t*)0x7fff001feece = t540;
    *(uint8_t*)0x7fff001feecd = t541;
    *(uint8_t*)0x7fff001feecc = t542;
    *(uint8_t*)0x7fff001feecb = t543;
    *(uint8_t*)0x7fff001feeca = t544;
    *(uint8_t*)0x7fff001feec9 = t545;
    *(uint64_t*)0x7fff001feec8 = v12066;

    // 0x142b67899: mov qword ptr [r13 + 0xa8], r8
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12703;

    // 0x142b678a7: mov qword ptr [r13 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t546;
    *(uint8_t*)0x7fff001fef2e = t547;
    *(uint8_t*)0x7fff001fef2d = t548;
    *(uint8_t*)0x7fff001fef2c = t549;
    *(uint8_t*)0x7fff001fef2b = t550;
    *(uint8_t*)0x7fff001fef2a = t551;
    *(uint8_t*)0x7fff001fef29 = t552;
    *(uint64_t*)0x7fff001fef28 = v12716;

    // 0x142b678ae: mov qword ptr [r13 + 0xf0], r12
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12167;

    // 0x142b678b5: mov qword ptr [r13 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t553;
    *(uint8_t*)0x7fff001fef3e = t554;
    *(uint8_t*)0x7fff001fef3d = t555;
    *(uint8_t*)0x7fff001fef3c = t556;
    *(uint8_t*)0x7fff001fef3b = t557;
    *(uint8_t*)0x7fff001fef3a = t558;
    *(uint8_t*)0x7fff001fef39 = t559;
    *(uint64_t*)0x7fff001fef38 = v12300;

    // 0x142b678bc: mov qword ptr [r13 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t560;
    *(uint8_t*)0x7fff001fef66 = t561;
    *(uint8_t*)0x7fff001fef65 = t562;
    *(uint8_t*)0x7fff001fef64 = t563;
    *(uint8_t*)0x7fff001fef63 = t564;
    *(uint8_t*)0x7fff001fef62 = t565;
    *(uint8_t*)0x7fff001fef61 = t566;
    *(uint64_t*)0x7fff001fef60 = v12378;

    // 0x142b678c3: mov qword ptr [r13 + 0x128], r15
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v12416;

    // 0x142b678ca: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t567;
    *(uint8_t*)0x7fff001fef96 = t568;
    *(uint8_t*)0x7fff001fef95 = t569;
    *(uint8_t*)0x7fff001fef94 = t570;
    *(uint8_t*)0x7fff001fef93 = t571;
    *(uint8_t*)0x7fff001fef92 = t572;
    *(uint8_t*)0x7fff001fef91 = t573;
    *(uint64_t*)0x7fff001fef90 = v12612;

    // 0x142b67902: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t574;
    *(uint8_t*)0x7fff001fef9e = t575;
    *(uint8_t*)0x7fff001fef9d = t576;
    *(uint8_t*)0x7fff001fef9c = t577;
    *(uint8_t*)0x7fff001fef9b = t578;
    *(uint8_t*)0x7fff001fef9a = t579;
    *(uint8_t*)0x7fff001fef99 = t580;
    *(uint64_t*)0x7fff001fef98 = v12825;

    // 0x142b67985: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t581;
    *(uint8_t*)0x7fff001fefb6 = t582;
    *(uint8_t*)0x7fff001fefb5 = t583;
    *(uint8_t*)0x7fff001fefb4 = t584;
    *(uint8_t*)0x7fff001fefb3 = t585;
    *(uint8_t*)0x7fff001fefb2 = t586;
    *(uint8_t*)0x7fff001fefb1 = t587;
    *(uint64_t*)0x7fff001fefb0 = v12982;

    // 0x142b679d0: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t466;

    // 0x142b679d6: and edx, dword ptr [rbp - 0xa8]
    *(bytes<0>*)<sym> = t588;

    // 0x142b679e6: mov r12d, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t464;

    // 0x142b67a3e: add ecx, esi
    *(bytes<0>*)<sym> = t589;

    // 0x142b67a5c: mov dword ptr [r13 + 0x198], ecx
    *(uint8_t*)0x7fff001fefdb = 0x6e;
    *(uint8_t*)0x7fff001fefda = 0x5c;
    *(uint8_t*)0x7fff001fefd9 = 0xa7;
    *(uint32_t*)0x7fff001fefd8 = 0x6e5ca78a;

    // 0x142b67a7b: sub r8d, r10d
    *(bytes<0>*)<sym> = t590;

    // 0x142b67a82: add r8d, r10d
    *(bytes<0>*)<sym> = t591;

    // 0x142b67a89: sub eax, r8d
    *(bytes<0>*)<sym> = t592;

    // 0x142b67a94: sub r9d, r8d
    *(bytes<0>*)<sym> = t593;

    // 0x142b67aa2: sub esi, r8d
    *(bytes<0>*)<sym> = t594;

    // 0x142b67ab7: mov dword ptr [r13 + 0x19c], esi
    *(uint8_t*)0x7fff001fefdf = t595;
    *(uint8_t*)0x7fff001fefde = t596;
    *(uint8_t*)0x7fff001fefdd = t597;
    *(uint8_t*)0x7fff001fefdc = t598;
    *(uint32_t*)0x7fff001fefdc = v13281;

    // 0x142b67ac2: mov dword ptr [r13 + 0x1a0], r10d
    *(uint8_t*)0x7fff001fefe3 = t599;
    *(uint8_t*)0x7fff001fefe2 = t600;
    *(uint8_t*)0x7fff001fefe1 = t601;
    *(uint8_t*)0x7fff001fefe0 = t602;
    *(uint32_t*)0x7fff001fefe0 = t603;

    // 0x1403f3677: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x36;
    *(uint64_t*)0x7fff001fee38 = 0x1403f367c;

    // 0x1403f3684: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3f;
    *(uint8_t*)0x7fff001feff9 = 0x36;
    *(uint64_t*)0x7fff001feff8 = 0x1403f3688;

    // 0xe62: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
