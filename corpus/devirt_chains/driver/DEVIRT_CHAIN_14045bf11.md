# Devirtualized pseudocode — chain driver_14045bf11

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045bf11` |
| seed | `0x46553172d88f72db` |
| insns_emulated | `2118` |
| expected_insns | `1987` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1912 |
| raw mem_writes | 1773 |
| stmts after lifting | 3685 |
| constant-only writes before fold | 2534 |
| constant-only writes after fold  | 2534 |
| byte-stores coalesced | 192 |
| stmts killed by DCE | 1859 |
| CSE duplicate RHS avoided | 16 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v5779 - v5781)
    t2 = (v5852 + v5781)
    t3 = (v6385 * v6393)
    t4 = (v6557 + v6393)
    t5 = (v6559 + v6468)
    t6 = zext<?>(v6615)
    t7 = (v6567 >> 0x20)
    t8 = zext<?>(v6854)
    t9 = (v8129 & v8127)
   t10 = (0x30 + v8110)
   t11 = (v8138 & v8127)
   t12 = (v8147 >> 0x25)
   t13 = zext<?>(v8164)
   t14 = zext<?>(v8167)
   t15 = (v8168 << 0x25)
   t16 = (v8176 | v8140)
   t17 = concat(extract<63:8>(v8140), 0x0)
   t18 = (v8247 - v8183)
   t19 = (v8289 * v8112)
   t20 = (v8306 >> 0x25)
   t21 = (v8291 + 0x14)
   t22 = (v8315 & v8127)
   t23 = zext<?>(v8338)
   t24 = (v8339 << 0x25)
   t25 = (v8347 | v8323)
   t26 = (v8361 - v8354)
   t27 = (v8110 + 0x38)
   t28 = (v8386 & v8127)
   t29 = zext<?>(v8409)
   t30 = (v8410 << 0x25)
   t31 = (v8418 | v8394)
   t32 = (v8573 - v8425)
   t33 = (v10238 ^ v10234)
   t34 = (v10240 * v10234)
   t35 = (v10251 >> 0x3c)
   t36 = (v10277 >> 0x20)
   t37 = zext<?>(v10288)
   t38 = (v10281 >> (zext<64>(extract<7:0>(v10253)) & 0x3f))
   t39 = (v10310 ^ v10308)
   t40 = (v10312 * v10308)
   t41 = (v10323 >> 0x3c)
   t42 = (v10332 >> 0x20)
   t43 = zext<?>(v10343)
   t44 = (v10336 >> (zext<64>(extract<7:0>(v10325)) & 0x3f))
   t45 = (v10291 ^ v10247)
   t46 = (v10353 * v10234)
   t47 = (v10346 ^ v10319)
   t48 = (v10364 * v10308)
   t49 = (v10360 ^ v10371)
   t50 = (v10384 ^ v10382)
   t51 = (v10386 * v10382)
   t52 = (v10397 >> 0x3c)
   t53 = (v10406 >> 0x20)
   t54 = zext<?>(v10417)
   t55 = (v10410 >> (zext<64>(extract<7:0>(v10399)) & 0x3f))
   t56 = (v10427 ^ v10375)
   t57 = (v10420 ^ v10393)
   t58 = (v10436 * v10382)
   t59 = (v10443 ^ v10371)
   t60 = (v10454 ^ v10447)
   t61 = concat(extract<63:8>(v10447), 0x1)
   t62 = (v10463 | v10429)
   t63 = concat(extract<63:8>(v10319), ((v10538 == 1) ? 0x1 : 0x0))
   t64 = (v10555 ^ v10553)
   t65 = (v10557 * v10553)
   t66 = (v10568 >> 0x3c)
   t67 = (v10577 >> 0x20)
   t68 = zext<?>(v10588)
   t69 = (v10581 >> (zext<64>(extract<7:0>(v10570)) & 0x3f))
   t70 = (v10591 ^ v10564)
   t71 = (v10598 * v10553)
   t72 = concat(extract<63:8>(v10319), (((v10538 == 1) ? 0x1 : 0x0) & 0x1))
   t73 = (v10605 ^ v10371)
   t74 = (v10623 ^ v10616)
   t75 = concat(0x0, ((v10637 == 1) ? 0x1 : 0x0))
   t76 = (v10656 ^ v10654)
   t77 = (v10658 * v10654)
   t78 = (v10669 >> 0x3c)
   t79 = (v10678 >> 0x20)
   t80 = zext<?>(v10689)
   t81 = (v10682 >> (zext<64>(extract<7:0>(v10671)) & 0x3f))
   t82 = zext<?>(v10700)
   t83 = zext<?>(v10703)
   t84 = (v10692 ^ v10665)
   t85 = (v10724 * v10654)
   t86 = (v10731 ^ v10371)
   t87 = (v10753 - v10501)
   t88 = (v10755 - v10520)
   t89 = (v10784 + v10776)
   t90 = (v10786 * v10711)
   t91 = concat(extract<63:8>(v10711), 0x0)
   t92 = zext<?>(v11018)
   t93 = concat(extract<63:8>(v11019), 0x0)
   t94 = (v11028 + v11012)
   t95 = (v11030 + v10763)
   t96 = (v11046 - v11038)
   t97 = (v11264 - v11012)
   t98 = (v11288 + v11280)
   t99 = (v11038 + v9077)
  t100 = (v11314 + v11306)
  t101 = (v11386 * v11445)
  t102 = (v11475 - v11351)
  t103 = (v11485 + v11477)
  t104 = (v11487 * v11445)
  t105 = (v11497 + v11505)
  t106 = (v11524 | v10533)
  t107 = concat(0x7b567b3d614329, ((v11531 == 0) ? 0x1 : 0x0))
  t108 = concat(0x7b567b3d614329, (((v11531 == 0) ? 0x1 : 0x0) & 0x5a))
  t109 = zext<?>(v11550)
  t110 = (v11562 * v11553)
  t111 = (v11566 + v8613)
  t112 = (v11639 * v11445)
  t113 = (v11900 * v8112)
  t114 = (v11902 * v11553)
  t115 = (v11906 + v8291)
  t116 = (v11920 * v11445)
  t117 = (v12208 + v10735)
  t118 = (v12216 - v12236)
  t119 = (v12256 + v12248)
  t120 = (v12258 * v12266)
  t121 = (v12268 + v12240)
  t122 = (v12178 - v12272)
  t123 = (v12586 * v12266)
  t124 = (v12576 - v12594)
  t125 = (v12606 + v12598)
  t126 = (v12626 + v12620)
  t127 = (v12662 + v12594)
  t128 = (v12694 + v12686)
  t129 = (v12696 + v12051)
  t130 = (v12880 * v12878)
  t131 = (v12886 >> 0x20)
  t132 = (v12895 >> 0x3c)
  t133 = (v12888 >> (zext<64>(extract<7:0>(v12897)) & 0x3f))
  t134 = (v12904 ^ v12882)
  t135 = (v12913 * v12878)
  t136 = (v12920 ^ v12874)
  t137 = (v12876 << 0x30)
  t138 = (v12931 | v12770)
  t139 = (v12945 * v12924)
  t140 = -(v12947)
  t141 = (v12963 * v12924)
  t142 = (v12969 ^ v12874)
  t143 = (v12971 ^ v12965)
  t144 = (v12985 * v12924)
  t145 = (v12991 - v12987)
  t146 = (v13057 * v13055)
  t147 = (v13063 >> 0x20)
  t148 = (v13072 >> 0x3c)
  t149 = (v13065 >> (zext<64>(extract<7:0>(v13074)) & 0x3f))
  t150 = (v13081 ^ v13059)
  t151 = (v13088 * v13055)
  t152 = (v13095 ^ v13053)
  t153 = (v13106 * v13099)
  t154 = (v13112 ^ v13108)
  t155 = (v13121 * v13099)
  t156 = (v13127 ^ v13123)
  t157 = (v13136 * v13099)
  t158 = (v13142 ^ v13138)
  t159 = (v13161 * v13051)
  t160 = extract<127:64>((zext<?>(v13161) * zext<?>(v13051)))
  t161 = extract<63:0>(bvudiv(concat(v13164, v13163), 0x0))
  t162 = extract<63:0>(bvurem(concat(v13164, v13163), 0x0))
  t163 = extract<63:56>(v2048)
  t164 = extract<55:48>(v2048)
  t165 = extract<47:40>(v2048)
  t166 = extract<39:32>(v2048)
  t167 = extract<31:24>(v2048)
  t168 = extract<23:16>(v2048)
  t169 = extract<15:8>(v2048)
  t170 = extract<63:56>(v2050)
  t171 = extract<55:48>(v2050)
  t172 = extract<47:40>(v2050)
  t173 = extract<39:32>(v2050)
  t174 = extract<31:24>(v2050)
  t175 = extract<23:16>(v2050)
  t176 = extract<15:8>(v2050)
  t177 = extract<63:56>(v2054)
  t178 = extract<55:48>(v2054)
  t179 = extract<47:40>(v2054)
  t180 = extract<39:32>(v2054)
  t181 = extract<31:24>(v2054)
  t182 = extract<23:16>(v2054)
  t183 = extract<15:8>(v2054)
  t184 = extract<63:56>(v2058)
  t185 = extract<55:48>(v2058)
  t186 = extract<47:40>(v2058)
  t187 = extract<39:32>(v2058)
  t188 = extract<31:24>(v2058)
  t189 = extract<23:16>(v2058)
  t190 = extract<15:8>(v2058)
  t191 = extract<63:56>(v2056)
  t192 = extract<55:48>(v2056)
  t193 = extract<47:40>(v2056)
  t194 = extract<39:32>(v2056)
  t195 = extract<31:24>(v2056)
  t196 = extract<23:16>(v2056)
  t197 = extract<15:8>(v2056)
  t198 = extract<63:56>(v2051)
  t199 = extract<55:48>(v2051)
  t200 = extract<47:40>(v2051)
  t201 = extract<39:32>(v2051)
  t202 = extract<31:24>(v2051)
  t203 = extract<23:16>(v2051)
  t204 = extract<15:8>(v2051)
  t205 = extract<63:56>(v2053)
  t206 = extract<55:48>(v2053)
  t207 = extract<47:40>(v2053)
  t208 = extract<39:32>(v2053)
  t209 = extract<31:24>(v2053)
  t210 = extract<23:16>(v2053)
  t211 = extract<15:8>(v2053)
  t212 = extract<63:56>(v2055)
  t213 = extract<55:48>(v2055)
  t214 = extract<47:40>(v2055)
  t215 = extract<39:32>(v2055)
  t216 = extract<31:24>(v2055)
  t217 = extract<23:16>(v2055)
  t218 = extract<15:8>(v2055)
  t219 = extract<63:56>(v2057)
  t220 = extract<55:48>(v2057)
  t221 = extract<47:40>(v2057)
  t222 = extract<39:32>(v2057)
  t223 = extract<31:24>(v2057)
  t224 = extract<23:16>(v2057)
  t225 = extract<15:8>(v2057)
  t226 = extract<63:56>(v2403)
  t227 = extract<55:48>(v2403)
  t228 = extract<47:40>(v2403)
  t229 = extract<39:32>(v2403)
  t230 = extract<31:24>(v2403)
  t231 = extract<23:16>(v2403)
  t232 = extract<15:8>(v2403)
  t233 = extract<63:56>(v2059)
  t234 = extract<55:48>(v2059)
  t235 = extract<47:40>(v2059)
  t236 = extract<39:32>(v2059)
  t237 = extract<31:24>(v2059)
  t238 = extract<23:16>(v2059)
  t239 = extract<15:8>(v2059)
  t240 = extract<63:56>(v2049)
  t241 = extract<55:48>(v2049)
  t242 = extract<47:40>(v2049)
  t243 = extract<39:32>(v2049)
  t244 = extract<31:24>(v2049)
  t245 = extract<23:16>(v2049)
  t246 = extract<15:8>(v2049)
  t247 = extract<63:56>(v5884)
  t248 = extract<55:48>(v5884)
  t249 = extract<47:40>(v5884)
  t250 = extract<39:32>(v5884)
  t251 = extract<31:24>(v5884)
  t252 = extract<23:16>(v5884)
  t253 = extract<15:8>(v5884)
  t254 = extract<63:56>(v5921)
  t255 = extract<55:48>(v5921)
  t256 = extract<47:40>(v5921)
  t257 = extract<39:32>(v5921)
  t258 = extract<31:24>(v5921)
  t259 = extract<23:16>(v5921)
  t260 = extract<15:8>(v5921)
  t261 = extract<63:56>(v6395)
  t262 = extract<55:48>(v6395)
  t263 = extract<47:40>(v6395)
  t264 = extract<39:32>(v6395)
  t265 = extract<31:24>(v6395)
  t266 = extract<23:16>(v6395)
  t267 = extract<15:8>(v6395)
  t268 = (0xf2629272 + extract<31:0>(v6567))
  t269 = (extract<31:0>(v6847) + 0x8ea5d303)
  t270 = extract<63:56>(v8083)
  t271 = extract<55:48>(v8083)
  t272 = extract<47:40>(v8083)
  t273 = extract<39:32>(v8083)
  t274 = extract<31:24>(v8083)
  t275 = extract<23:16>(v8083)
  t276 = extract<15:8>(v8083)
  t277 = extract<63:56>(v8112)
  t278 = extract<55:48>(v8112)
  t279 = extract<47:40>(v8112)
  t280 = extract<39:32>(v8112)
  t281 = extract<31:24>(v8112)
  t282 = extract<23:16>(v8112)
  t283 = extract<15:8>(v8112)
  t284 = (v8140 - v8131)
  t285 = extract<31:0>(v8149)
  t286 = (v8164 + zext<?>(v8158))
  t287 = extract<63:56>(v8291)
  t288 = extract<55:48>(v8291)
  t289 = extract<47:40>(v8291)
  t290 = extract<39:32>(v8291)
  t291 = extract<31:24>(v8291)
  t292 = extract<23:16>(v8291)
  t293 = extract<15:8>(v8291)
  t294 = (v8323 - 0x14)
  t295 = (extract<31:0>(v8308) + zext<?>(v8332))
  t296 = (v8394 - 0x38)
  t297 = (extract<31:0>(v8149) + zext<?>(v8403))
  t298 = extract<63:56>(v9090)
  t299 = extract<55:48>(v9090)
  t300 = extract<47:40>(v9090)
  t301 = extract<39:32>(v9090)
  t302 = extract<31:24>(v9090)
  t303 = extract<23:16>(v9090)
  t304 = extract<15:8>(v9090)
  t305 = extract<63:56>(v9103)
  t306 = extract<55:48>(v9103)
  t307 = extract<47:40>(v9103)
  t308 = extract<39:32>(v9103)
  t309 = extract<31:24>(v9103)
  t310 = extract<23:16>(v9103)
  t311 = extract<15:8>(v9103)
  t312 = extract<63:56>(v9116)
  t313 = extract<55:48>(v9116)
  t314 = extract<47:40>(v9116)
  t315 = extract<39:32>(v9116)
  t316 = extract<31:24>(v9116)
  t317 = extract<23:16>(v9116)
  t318 = extract<15:8>(v9116)
  t319 = extract<63:56>(v9142)
  t320 = extract<55:48>(v9142)
  t321 = extract<47:40>(v9142)
  t322 = extract<39:32>(v9142)
  t323 = extract<31:24>(v9142)
  t324 = extract<23:16>(v9142)
  t325 = extract<15:8>(v9142)
  t326 = extract<31:0>(v10253)
  t327 = extract<31:0>(v10325)
  t328 = extract<31:0>(v10399)
  t329 = extract<63:56>(v10533)
  t330 = extract<55:48>(v10533)
  t331 = extract<47:40>(v10533)
  t332 = extract<39:32>(v10533)
  t333 = extract<31:24>(v10533)
  t334 = extract<23:16>(v10533)
  t335 = extract<15:8>(v10533)
  t336 = extract<31:0>(v10570)
  t337 = extract<63:56>(v10632)
  t338 = extract<55:48>(v10632)
  t339 = extract<47:40>(v10632)
  t340 = extract<39:32>(v10632)
  t341 = extract<31:24>(v10632)
  t342 = extract<23:16>(v10632)
  t343 = extract<15:8>(v10632)
  t344 = extract<31:0>(v10671)
  t345 = (((v10538 == 1) ? 0x1 : 0x0) & 0x1)
  t346 = zext<?>(v10699)
  t347 = (extract<31:0>(v10652) & v10700)
  t348 = extract<63:56>(v10704)
  t349 = extract<55:48>(v10704)
  t350 = extract<47:40>(v10704)
  t351 = extract<39:32>(v10704)
  t352 = extract<31:24>(v10703)
  t353 = extract<23:16>(v10703)
  t354 = extract<15:8>(v10703)
  t355 = extract<63:56>(v10735)
  t356 = extract<55:48>(v10735)
  t357 = extract<47:40>(v10735)
  t358 = extract<39:32>(v10735)
  t359 = extract<31:24>(v10735)
  t360 = extract<23:16>(v10735)
  t361 = extract<15:8>(v10735)
  t362 = extract<31:0>(v11016)
  t363 = extract<63:56>(v11328)
  t364 = extract<55:48>(v11328)
  t365 = extract<47:40>(v11328)
  t366 = extract<39:32>(v11328)
  t367 = extract<31:24>(v11328)
  t368 = extract<23:16>(v11328)
  t369 = extract<15:8>(v11328)
  t370 = extract<63:56>(v11456)
  t371 = extract<55:48>(v11456)
  t372 = extract<47:40>(v11456)
  t373 = extract<39:32>(v11456)
  t374 = extract<31:24>(v11456)
  t375 = extract<23:16>(v11456)
  t376 = extract<15:8>(v11456)
  t377 = (((v11531 == 0) ? 0x1 : 0x0) & 0x5a)
  t378 = zext<?>(v11549)
  t379 = extract<63:56>(v11651)
  t380 = extract<55:48>(v11651)
  t381 = extract<47:40>(v11651)
  t382 = extract<39:32>(v11651)
  t383 = extract<31:24>(v11651)
  t384 = extract<23:16>(v11651)
  t385 = extract<15:8>(v11651)
  t386 = extract<63:56>(v12051)
  t387 = extract<55:48>(v12051)
  t388 = extract<47:40>(v12051)
  t389 = extract<39:32>(v12051)
  t390 = extract<31:24>(v12051)
  t391 = extract<23:16>(v12051)
  t392 = extract<15:8>(v12051)
  t393 = extract<63:56>(v12064)
  t394 = extract<55:48>(v12064)
  t395 = extract<47:40>(v12064)
  t396 = extract<39:32>(v12064)
  t397 = extract<31:24>(v12064)
  t398 = extract<23:16>(v12064)
  t399 = extract<15:8>(v12064)
  t400 = extract<63:56>(v11509)
  t401 = extract<55:48>(v11509)
  t402 = extract<47:40>(v11509)
  t403 = extract<39:32>(v11509)
  t404 = extract<31:24>(v11509)
  t405 = extract<23:16>(v11509)
  t406 = extract<15:8>(v11509)
  t407 = extract<63:56>(v11570)
  t408 = extract<55:48>(v11570)
  t409 = extract<47:40>(v11570)
  t410 = extract<39:32>(v11570)
  t411 = extract<31:24>(v11570)
  t412 = extract<23:16>(v11570)
  t413 = extract<15:8>(v11570)
  t414 = extract<63:56>(v12099)
  t415 = extract<55:48>(v12099)
  t416 = extract<47:40>(v12099)
  t417 = extract<39:32>(v12099)
  t418 = extract<31:24>(v12099)
  t419 = extract<23:16>(v12099)
  t420 = extract<15:8>(v12099)
  t421 = extract<63:56>(v11910)
  t422 = extract<55:48>(v11910)
  t423 = extract<47:40>(v11910)
  t424 = extract<39:32>(v11910)
  t425 = extract<31:24>(v11910)
  t426 = extract<23:16>(v11910)
  t427 = extract<15:8>(v11910)
  t428 = extract<63:56>(v11932)
  t429 = extract<55:48>(v11932)
  t430 = extract<47:40>(v11932)
  t431 = extract<39:32>(v11932)
  t432 = extract<31:24>(v11932)
  t433 = extract<23:16>(v11932)
  t434 = extract<15:8>(v11932)
  t435 = extract<63:56>(v12294)
  t436 = extract<55:48>(v12294)
  t437 = extract<47:40>(v12294)
  t438 = extract<31:24>(v12294)
  t439 = extract<23:16>(v12294)
  t440 = extract<15:8>(v12294)
  t441 = extract<63:56>(v12752)
  t442 = extract<55:48>(v12752)
  t443 = extract<47:40>(v12752)
  t444 = extract<39:32>(v12752)
  t445 = extract<31:24>(v12752)
  t446 = extract<23:16>(v12752)
  t447 = extract<15:8>(v12752)
  t448 = extract<63:56>(v12760)
  t449 = extract<55:48>(v12760)
  t450 = extract<47:40>(v12760)
  t451 = extract<31:24>(v12760)
  t452 = extract<23:16>(v12760)
  t453 = extract<15:8>(v12760)
  t454 = extract<63:56>(v12792)
  t455 = extract<55:48>(v12792)
  t456 = extract<47:40>(v12792)
  t457 = extract<31:24>(v12792)
  t458 = extract<23:16>(v12792)
  t459 = extract<15:8>(v12792)
  t460 = extract<63:56>(v12790)
  t461 = extract<55:48>(v12790)
  t462 = extract<47:40>(v12790)
  t463 = extract<31:24>(v12790)
  t464 = extract<23:16>(v12790)
  t465 = extract<15:8>(v12790)
  t466 = extract<63:56>(v12874)
  t467 = extract<55:48>(v12874)
  t468 = extract<47:40>(v12874)
  t469 = extract<39:32>(v12874)
  t470 = extract<31:24>(v12874)
  t471 = extract<23:16>(v12874)
  t472 = extract<15:8>(v12874)
  t473 = extract<63:56>(v12911)
  t474 = extract<55:48>(v12911)
  t475 = extract<47:40>(v12911)
  t476 = extract<39:32>(v12911)
  t477 = extract<31:24>(v12911)
  t478 = extract<23:16>(v12911)
  t479 = extract<15:8>(v12911)
  t480 = extract<63:56>(v12924)
  t481 = extract<55:48>(v12924)
  t482 = extract<47:40>(v12924)
  t483 = extract<39:32>(v12924)
  t484 = extract<31:24>(v12924)
  t485 = extract<23:16>(v12924)
  t486 = extract<15:8>(v12924)
  t487 = (v13129 & v13114)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c1fad7: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140d8ed5e: mov rbp, qword ptr [r12 + 0xf0]
    rbp = v2406;

    // 0x140d8ed66: mov r15, qword ptr [r12 + 0x1ac]
    r15 = v2764;

    // 0x140d8ed6e: mov r14, r12
    r14 = v2673;

    // 0x140d8ed80: mov r8, rbp
    r8 = v2823;

    // 0x140d8ed83: xor r8, rdi
    r8 = v2840;

    // 0x140d8ed8a: mov rdx, r8
    rdx = v2851;

    // 0x140d8ed98: mov r11, r8
    r11 = v2851;

    // 0x140d8edaf: mov r10, rbp
    r10 = v2823;

    // 0x140d8edb2: xor r10, r9
    r10 = v2901;

    // 0x140d8edb9: mov rdx, r10
    rdx = v2912;

    // 0x140d8edc0: mov rsi, r10
    rsi = v2912;

    // 0x140d8eded: mov r9, rbp
    r9 = v2823;

    // 0x140d8edf0: xor r9, r8
    r9 = v2985;

    // 0x140d8edf7: mov rdx, r9
    rdx = v2996;

    // 0x140d8edfe: mov r10, r9
    r10 = v2996;

    // 0x140d8ee3e: mov r9, rbp
    r9 = v2823;

    // 0x140d8ee41: xor r9, r8
    r9 = v3076;

    // 0x140d8ee48: mov rdx, r9
    rdx = v3087;

    // 0x140d8ee4f: mov r10, r9
    r10 = v3087;

    // 0x140d8ee5c: mov rdi, qword ptr [r14 + 0x1a4]
    rdi = v2749;

    // 0x140d8ee8b: mov r9, rbp
    r9 = v2823;

    // 0x140d8ee8e: xor r9, r8
    r9 = v3166;

    // 0x140d8ee95: mov rdx, r9
    rdx = v3177;

    // 0x140d8ee9c: mov r10, r9
    r10 = v3177;

    // 0x140d8ef0b: mov r8, rdi
    r8 = v3120;

    // 0x140d8ef15: mov rdx, r8
    rdx = v3324;

    // 0x140d8ef1f: mov r11, r15
    r11 = v2825;

    // 0x140d8ef2b: mov r9, r8
    r9 = v3324;

    // 0x140d8ef49: mov rsi, rdi
    rsi = v3120;

    // 0x140d8ef53: mov rdx, rsi
    rdx = v3409;

    // 0x140d8ef5a: mov r10, rsi
    r10 = v3409;

    // 0x140d8ef67: mov rcx, r11
    rcx = v3339;

    // 0x140d8ef82: sub r15, r12
    r15 = v3469;

    // 0x140d8efbd: mov r10, rdi
    r10 = v3120;

    // 0x140d8efc7: mov rdx, r10
    rdx = v3553;

    // 0x140d8efce: mov r14, r10
    r14 = v3553;

    // 0x140d8f023: mov r10, rdi
    r10 = v3120;

    // 0x140d8f02d: mov rdx, r10
    rdx = v3688;

    // 0x140d8f034: mov r14, r10
    r14 = v3688;

    // 0x140d8f072: mov rbx, rdx
    rbx = v3782;

    // 0x140d8f086: mov rdx, rdi
    rdx = v3800;

    // 0x140d8f08d: mov r11, rdi
    r11 = v3800;

    // 0x140d8f097: shr r11, cl
    r11 = v3817;

    // 0x140d8f09c: mov rsi, rbx
    rsi = v3833;

    // 0x140d8f0b9: add r15, r12
    r15 = v3260;

    // 0x140d8f0bc: mov rcx, r11
    rcx = v3864;

    // 0x140d8f0bf: sub rcx, r15
    rcx = v3890;

    // 0x140d8f0d9: mov rdi, rbp
    rdi = v2823;

    // 0x140d8f0dc: xor rdi, r9
    rdi = v3910;

    // 0x140d8f0e3: mov rdx, rdi
    rdx = v3921;

    // 0x140d8f0ea: mov r8, rdi
    r8 = v3921;

    // 0x140d8f104: mov rbx, rbp
    rbx = v2823;

    // 0x140d8f107: xor rbx, r10
    rbx = v3961;

    // 0x140d8f10e: mov rdx, rbx
    rdx = v3972;

    // 0x140d8f115: mov rdi, rbx
    rdi = v3972;

    // 0x140d8f156: mov r9, rbp
    r9 = v2823;

    // 0x140d8f159: xor r9, r8
    r9 = v4059;

    // 0x140d8f160: mov rdx, r9
    rdx = v4070;

    // 0x140d8f167: mov r10, r9
    r10 = v4070;

    // 0x140d8f1a4: mov r9, rbp
    r9 = v2823;

    // 0x140d8f1a7: xor r9, r8
    r9 = v4156;

    // 0x140d8f1ae: mov rdx, r9
    rdx = v4167;

    // 0x140d8f1b5: mov r10, r9
    r10 = v4167;

    // 0x140d8f1ef: mov r9, rbp
    r9 = v2823;

    // 0x140d8f1f2: xor r9, r8
    r9 = v4246;

    // 0x140d8f1f9: mov rdx, r9
    rdx = v4257;

    // 0x140d8f200: mov rsi, r9
    rsi = v4257;

    // 0x140d8f215: mov rcx, rax
    rcx = v4299;

    // 0x140d8f232: add r11, r15
    r11 = v3882;

    // 0x140d8f235: mov rax, rsi
    rax = v4330;

    // 0x140d8f238: sub rax, r11
    rax = v4356;

    // 0x140d8f25d: mov r15, qword ptr [rsp + 0x18]
    r15 = v2825;

    // 0x140d8f27e: sub rsi, r12
    rsi = v4425;

    // 0x140d8f290: mov rax, qword ptr [rsp + 0x30]
    rax = v2673;

    // 0x140d8f2bd: mov r14, rax
    r14 = v4454;

    // 0x140d8f349: mov r10, rdi
    r10 = v4755;

    // 0x140d8f353: mov rdx, r10
    rdx = v4773;

    // 0x140d8f361: mov r14, r10
    r14 = v4773;

    // 0x140d8f378: mov r15, rdi
    r15 = v4755;

    // 0x140d8f382: mov rdx, r15
    rdx = v4834;

    // 0x140d8f389: mov r9, r15
    r9 = v4834;

    // 0x140d8f3c3: mov r10, rdi
    r10 = v4755;

    // 0x140d8f3cd: mov rdx, r10
    rdx = v4926;

    // 0x140d8f3d4: mov r14, r10
    r14 = v4926;

    // 0x140d8f409: mov r14, rdi
    r14 = v4755;

    // 0x140d8f413: mov rdx, r14
    rdx = v5007;

    // 0x140d8f41a: mov r15, r14
    r15 = v5007;

    // 0x140d8f456: mov r15, rcx
    r15 = v5095;

    // 0x140d8f46a: mov rdx, rdi
    rdx = v5113;

    // 0x140d8f471: mov r10, rdi
    r10 = v5113;

    // 0x140d8f490: mov rcx, r10
    rcx = v5157;

    // 0x140d8f493: sub rcx, r12
    rcx = v5175;

    // 0x140d8f496: sub rcx, rsi
    rcx = v5177;

    // 0x140d8f499: mov r12, rsi
    r12 = v4448;

    // 0x140d8f4b3: mov r13, qword ptr [rsp + 0x90]
    r13 = v3120;

    // 0x140d8f4bb: mov r9, r13
    r9 = v5207;

    // 0x140d8f4c5: mov rdx, r9
    rdx = v5218;

    // 0x140d8f4cc: mov rsi, r9
    rsi = v5218;

    // 0x140d8f4ea: mov r9, r13
    r9 = v5207;

    // 0x140d8f4f4: mov rdx, r9
    rdx = v5273;

    // 0x140d8f4fb: mov r10, r9
    r10 = v5273;

    // 0x140d8f538: mov r9, r13
    r9 = v5207;

    // 0x140d8f542: mov rdx, r9
    rdx = v5367;

    // 0x140d8f549: mov r10, r9
    r10 = v5367;

    // 0x140d8f586: mov r9, r13
    r9 = v5207;

    // 0x140d8f590: mov rdx, r9
    rdx = v5464;

    // 0x140d8f597: mov r10, r9
    r10 = v5464;

    // 0x140d8f5ce: mov r10, rcx
    r10 = v5545;

    // 0x140d8f5db: mov r9, r13
    r9 = v5207;

    // 0x140d8f5e5: mov rdx, r9
    rdx = v5565;

    // 0x140d8f5ec: mov rbx, r9
    rbx = v5565;

    // 0x140d8f603: mov rdx, qword ptr [rsp + 0x30]
    rdx = v2673;

    // 0x140d8f608: mov rcx, qword ptr [rdx]
    rcx = v2710;

    // 0x140d8f623: sub rbx, r11
    rbx = v5609;

    // 0x140d8f626: mov rsi, qword ptr [rsp + 0x28]
    rsi = v4376;

    // 0x140d8f62b: sub rbx, rsi
    rbx = v5649;

    // 0x140d8f62e: mov r8, r12
    r8 = v5193;

    // 0x140d8f631: sub rbx, r12
    rbx = v5659;

    // 0x140d8f634: sub rbx, rdi
    rbx = v5669;

    // 0x140d8f644: add r11, rcx
    r11 = v5618;

    // 0x140d8f647: mov r12, rcx
    r12 = v5618;

    // 0x140d8f652: add r11, rsi
    r11 = v5695;

    // 0x140d8f655: add r11, r8
    r11 = v5716;

    // 0x140d8f658: add r11, rdi
    r11 = v5724;

    // 0x140d8f66c: add rcx, rax
    rcx = v5742;

    // 0x140d8f66f: mov r11, rcx
    r11 = v5754;

    // 0x140d8f67a: mov rax, qword ptr [rsp + 0x18]
    rax = v2825;

    // 0x140d8f681: mov rcx, qword ptr [rdx + 0x30]
    rcx = v2050;

    // 0x140d8f685: mov rdi, qword ptr [rsp + 0x88]
    rdi = v4454;

    // 0x140d8f68d: sub rcx, rdi
    rcx = t1;

    // 0x140d8f696: mov rsi, qword ptr [rsp + 0x10]
    rsi = v3281;

    // 0x140d8f69b: mov r9, qword ptr [rsp + 0xd0]
    r9 = v4299;

    // 0x140d8f6a3: or rsi, r9
    rsi = v5800;

    // 0x140d8f6a6: mov r8, qword ptr [rsp + 0xc8]
    r8 = v4435;

    // 0x140d8f6ae: or rax, r8
    rax = v5811;

    // 0x140d8f6b1: mov r14, qword ptr [rsp + 0xe0]
    r14 = v3833;

    // 0x140d8f6b9: or rax, r14
    rax = v5820;

    // 0x140d8f6bc: or rax, rsi
    rax = v5804;

    // 0x140d8f6bf: or rax, r10
    rax = v5829;

    // 0x140d8f6c2: mov rbx, r10
    rbx = v5552;

    // 0x140d8f6c5: or rax, r15
    rax = v5836;

    // 0x140d8f6c8: imul rax, rcx
    rax = v5783;

    // 0x140d8f6cc: mov rcx, rdx
    rcx = v5616;

    // 0x140d8f6cf: mov rdx, qword ptr [rdx + 0xa8]
    rdx = v2315;

    // 0x140d8f6de: mov rdx, qword ptr [rcx + 0xc0]
    rdx = v2390;

    // 0x140d8f6ea: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x140d8f6f9: mov rdx, qword ptr [rcx + 0x19c]
    rdx = v2736;

    // 0x140d8f708: add rax, rdi
    rax = t2;

    // 0x140d8f70f: mov rax, qword ptr [rsp + 0x48]
    rax = v3642;

    // 0x140d8f719: mov rdi, qword ptr [rsp + 0x20]
    rdi = v3518;

    // 0x140d8f73c: mov rsi, qword ptr [rsp + 0x38]
    rsi = v2823;

    // 0x140d8f741: lea rdx, [rax + rsi]
    rdx = v5967;

    // 0x140d8f749: add rsi, rax
    rsi = v5967;

    // 0x140d8f74c: imul rdi, rdx
    rdi = v5975;

    // 0x140d8f75c: mov rax, r8
    rax = v5811;

    // 0x140d8f75f: mov rdi, rsi
    rdi = v6012;

    // 0x140d8f76c: mov rcx, qword ptr [rsp + 0xf8]
    rcx = v3242;

    // 0x140d8f782: add r11, r10
    r11 = v6028;

    // 0x140d8f785: mov r8, qword ptr [rsp + 0xe8]
    r8 = v3444;

    // 0x140d8f796: sub r10, r11
    r10 = v6024;

    // 0x140d8f7a3: lea r11, [r10 + r13]
    r11 = v6063;

    // 0x140d8f7b0: sub r10, r11
    r10 = v6055;

    // 0x140d8f7bd: add r11, r10
    r11 = v6090;

    // 0x140d8f7c9: sub r10, r11
    r10 = v6082;

    // 0x140d8f7cc: lea r11, [r10 + r13]
    r11 = v6063;

    // 0x140d8f7dc: or rax, r8
    rax = v6038;

    // 0x140d8f7df: or rax, r9
    rax = v5802;

    // 0x140d8f820: or rcx, r14
    rcx = v5820;

    // 0x140d8f823: or rcx, rax
    rcx = v6147;

    // 0x140d8f82e: or rcx, rbx
    rcx = v5843;

    // 0x140d8f831: mov r14, r15
    r14 = v5102;

    // 0x140d8f839: or rcx, r15
    rcx = v5102;

    // 0x140d8f854: add r15, rax
    r15 = v6265;

    // 0x140d8f857: mov r11, qword ptr [rsp + 0x98]
    r11 = v5858;

    // 0x140d8f863: mov rsi, qword ptr [rsp + 0x30]
    rsi = v2673;

    // 0x140d8f86f: mov rax, qword ptr [rsp + 0x10]
    rax = v5897;

    // 0x140d8f882: add rdi, qword ptr [rsp + 0x20]
    rdi = v5989;

    // 0x140d8f891: add rax, rdx
    rax = v6326;

    // 0x140d8f894: add rdx, rdi
    rdx = v6302;

    // 0x140d8f89e: add rdx, rax
    rdx = v6330;

    // 0x140d8f8c0: add rcx, rax
    rcx = v6383;

    // 0x140d8f8c3: mov r14, qword ptr [rsp + 0xa0]
    r14 = v5884;

    // 0x140d8f8cb: imul rcx, r14
    rcx = t3;

    // 0x140d8f8ed: mov rcx, qword ptr [rsp + 0x18]
    rcx = v2825;

    // 0x140d8f960: add rax, r14
    rax = t4;

    // 0x140d8f963: add rax, rsi
    rax = t5;

    // 0x140d8f974: mov rcx, qword ptr [rsp + 0x88]
    rcx = v4454;

    // 0x140d8f981: add r8d, eax
    r8 = t6;

    // 0x140d8f984: sub r8d, esi
    r8 = t6;

    // 0x140d8f99a: sub r8d, edx
    r8 = t6;

    // 0x140d8f9a0: sub r8d, ecx
    r8 = t6;

    // 0x140d8f9cd: sub r8d, ecx
    r8 = t6;

    // 0x140d8f9d5: mov rbx, qword ptr [rsp + 0x78]
    rbx = v5102;

    // 0x140d8f9f7: mov r8, qword ptr [rsp + 0x30]
    r8 = v2673;

    // 0x140d8fa14: shr rax, 0x20
    rax = t7;

    // 0x140d8fa18: add eax, ebp
    rax = t8;

    // 0x140d8fa1a: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5897;

    // 0x140d8fa23: sub eax, edi
    rax = t8;

    // 0x140d8fa41: sub eax, esi
    rax = t8;

    // 0x140d8fa45: sub eax, ecx
    rax = t8;

    // 0x140d8fa52: sub eax, ecx
    rax = t8;

    // 0x140d8fa5c: mov r9, rbx
    r9 = v6760;

    // 0x140d8fa71: mov rbp, r8
    rbp = v6803;

    // 0x140d8fa85: mov rbx, qword ptr [rsp + 0x28]
    rbx = v5871;

    // 0x140d8fab0: mov rax, qword ptr [rsp + 0x10]
    rax = v5897;

    // 0x140d8fad2: mov rax, qword ptr [rsp + 0x80]
    rax = v5618;

    // 0x140d8fb08: mov rax, r9
    rax = v7000;

    // 0x140d8fb2c: mov rbx, rbp
    rbx = v7032;

    // 0x140d8fb57: mov r9, qword ptr [rsp + 0x90]
    r9 = v3120;

    // 0x140d8fbaa: mov r15, rbx
    r15 = v7275;

    // 0x140d8fbc6: mov r13, qword ptr [rsp + 0x80]
    r13 = v5618;

    // 0x140d8fbef: mov rdx, r9
    rdx = v7331;

    // 0x140d8fbfb: mov r11, rdx
    r11 = v7553;

    // 0x140d8fc12: mov rbp, qword ptr [rsp + 0xb8]
    rbp = v5630;

    // 0x140d8fca3: mov r9, rbp
    r9 = v7583;

    // 0x140d8fcfa: mov rdx, qword ptr [rsp + 0xb0]
    rdx = v6125;

    // 0x140d8fd02: sub r10, rdx
    r10 = v6115;

    // 0x140d8fd0f: add rax, r10
    rax = v7963;

    // 0x140d8fd18: sub r10, rax
    r10 = v7955;

    // 0x140d8fd25: add r10, rsi
    r10 = v7985;

    // 0x140d8fd31: add r12, qword ptr [rsp + 0x28]
    r12 = v5871;

    // 0x140d8fd36: add r12, qword ptr [rsp + 0x48]
    r12 = v7999;

    // 0x140d8fd3b: add r12, qword ptr [rsp + 0x40]
    r12 = v8007;

    // 0x140d8fd40: add r12, qword ptr [rsp + 0x38]
    r12 = v8015;

    // 0x140d8fd45: add r12, rdx
    r12 = v8023;

    // 0x140d8fd48: add r12, rax
    r12 = v8031;

    // 0x140d8fd4b: add r12, r10
    r12 = v8039;

    // 0x140d8fd63: mov r12, r15
    r12 = v7482;

    // 0x140d8fd6d: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v8088;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v6395;

    // 0x1418a23a5: mov rax, rcx
    rax = v8110;

    // 0x1418a23a8: and rax, r10
    rax = t9;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t10;

    // 0x1418a23af: and rdx, r10
    rdx = t11;

    // 0x1418a23b2: mov r13, rcx
    r13 = v8110;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t12;

    // 0x1418a23bc: mov esi, r13d
    rsi = t13;

    // 0x1418a23bf: adc esi, 0
    rsi = t14;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t15;

    // 0x1418a23c6: or rsi, rdx
    rsi = t16;

    // 0x1418a23d6: seta dl
    rdx = t17;

    // 0x1418a240c: mov rdx, r9
    rdx = v8245;

    // 0x1418a240f: sub rdx, rsi
    rdx = t18;

    // 0x1418a2433: imul rdx, rdi
    rdx = t19;

    // 0x1418a243e: mov r11, rdx
    r11 = v8291;

    // 0x1418a2441: shr r11, 0x25
    r11 = t20;

    // 0x1418a2445: add rdx, 0x14
    rdx = t21;

    // 0x1418a2449: and rdx, r10
    rdx = t22;

    // 0x1418a2450: adc r11d, 0
    r11 = t23;

    // 0x1418a2454: shl r11, 0x25
    r11 = t24;

    // 0x1418a2458: or r11, rdx
    r11 = t25;

    // 0x1418a245b: mov rdx, r9
    rdx = v8245;

    // 0x1418a245e: sub rdx, r11
    rdx = t26;

    // 0x1418a2469: add rcx, 0x38
    rcx = t27;

    // 0x1418a246d: and rcx, r10
    rcx = t28;

    // 0x1418a2474: adc r13d, 0
    r13 = t29;

    // 0x1418a2478: shl r13, 0x25
    r13 = t30;

    // 0x1418a247c: or r13, rcx
    r13 = t31;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v8245;

    // 0x1418a249a: mov rdx, rcx
    rdx = v8445;

    // 0x1418a24b4: add r14, r8
    r14 = v8477;

    // 0x1418a24e9: add r8, rdx
    r8 = v8535;

    // 0x1418a24f3: mov rcx, r9
    rcx = v8245;

    // 0x1418a24f6: sub rcx, r13
    rcx = t32;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v6277;

    // 0x1418a2525: mov rdx, r8
    rdx = v8613;

    // 0x1418a2574: mov rdi, rax
    rdi = v8732;

    // 0x1418a258d: mov r12, r14
    r12 = v8742;

    // 0x1418a2597: mov rdx, r12
    rdx = v8766;

    // 0x1418a25a5: mov r15, r12
    r15 = v8766;

    // 0x1418a25c6: mov rdx, r14
    rdx = v8742;

    // 0x1418a25d0: mov r8, rdx
    r8 = v8846;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v8846;

    // 0x1418a25fd: mov r8, r14
    r8 = v8742;

    // 0x1418a2607: mov rdx, r8
    rdx = v8912;

    // 0x1418a260e: mov r9, r8
    r9 = v8912;

    // 0x1418a2663: mov rdx, r14
    rdx = v8742;

    // 0x1418a266d: mov r8, rdx
    r8 = v9042;

    // 0x1418a2674: mov r9, rdx
    r9 = v9042;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8073;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5762;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v2048;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v5921;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v6358;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v2049;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8257;

    // 0x1418a2714: mov rdx, r14
    rdx = v9242;

    // 0x1418a271b: mov r8, r14
    r8 = v9242;

    // 0x1418a275d: mov rsi, r10
    rsi = v9168;

    // 0x1418a2760: mov r15, r10
    r15 = v9168;

    // 0x1418a276a: mov rdx, r15
    rdx = v9351;

    // 0x1418a2771: mov r10, r15
    r10 = v9351;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8371;

    // 0x1418a2797: mov r8, rsi
    r8 = v9340;

    // 0x1418a279a: mov r12, rsi
    r12 = v9340;

    // 0x1418a27a4: mov rdx, r8
    rdx = v9412;

    // 0x1418a27ab: mov rsi, r8
    rsi = v9412;

    // 0x1418a27d3: mov r8, r12
    r8 = v9403;

    // 0x1418a27dd: mov rdx, r8
    rdx = v9485;

    // 0x1418a27e4: mov r9, r8
    r9 = v9485;

    // 0x1418a27fe: mov r14, rcx
    r14 = v9520;

    // 0x1418a2835: mov r8, r12
    r8 = v9403;

    // 0x1418a283f: mov rdx, r8
    rdx = v9598;

    // 0x1418a2846: mov r9, r8
    r9 = v9598;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v8976;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v8125;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v8583;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v9129;

    // 0x1418a28b9: mov r8, r10
    r8 = v9752;

    // 0x1418a28bc: xor r8, rsi
    r8 = v9750;

    // 0x1418a28c3: mov rdx, r8
    rdx = v9763;

    // 0x1418a28d1: mov rdi, r8
    rdi = v9763;

    // 0x1418a28ef: mov r9, r10
    r9 = v9752;

    // 0x1418a28f2: xor r9, r8
    r9 = v9824;

    // 0x1418a28f9: mov rdx, r9
    rdx = v9835;

    // 0x1418a2900: mov rsi, r9
    rsi = v9835;

    // 0x1418a292e: mov r8, r10
    r8 = v9752;

    // 0x1418a2931: mov r11, r10
    r11 = v9752;

    // 0x1418a2934: xor r8, rdi
    r8 = v9895;

    // 0x1418a293b: mov rdx, r8
    rdx = v9908;

    // 0x1418a2942: mov r10, r8
    r10 = v9908;

    // 0x1418a297c: mov r13, r14
    r13 = v9712;

    // 0x1418a297f: sub rdi, r14
    rdi = v9990;

    // 0x1418a2982: imul rdi, rdx
    rdi = v9994;

    // 0x1418a2997: mov r10, r11
    r10 = v9899;

    // 0x1418a299a: mov r14, r11
    r14 = v9899;

    // 0x1418a299d: xor r10, r9
    r10 = v10015;

    // 0x1418a29a4: mov rdx, r10
    rdx = v10028;

    // 0x1418a29ab: mov r11, r10
    r11 = v10028;

    // 0x1418a29d7: mov r10, rdx
    r10 = v10103;

    // 0x1418a29e7: mov r9, r14
    r9 = v10019;

    // 0x1418a29ea: xor r9, r8
    r9 = v10109;

    // 0x1418a29f1: mov rdx, r9
    rdx = v10120;

    // 0x1418a29f8: mov r11, r9
    r11 = v10120;

    // 0x1418a2a1d: add rdi, r13
    rdi = v10002;

    // 0x1418a2a20: mov rax, r11
    rax = v10182;

    // 0x1418a2a37: mov r10, rcx
    r10 = v10228;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v9103;

    // 0x1418a2a48: mov r9, r14
    r9 = v10236;

    // 0x1418a2a4b: xor r9, r8
    r9 = t33;

    // 0x1418a2a4e: imul r9, r8
    r9 = t34;

    // 0x1418a2a52: mov rdx, r9
    rdx = v10247;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t35;

    // 0x1418a2a60: mov rsi, r9
    rsi = v10247;

    // 0x1418a2a65: shr rsi, cl
    rsi = t36;

    // 0x1418a2a68: mov ecx, edx
    rcx = t37;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t38;

    // 0x1418a2a6d: add r10, rdi
    r10 = v10200;

    // 0x1418a2a70: mov r11, r10
    r11 = v10298;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v10236;

    // 0x1418a2a80: xor rbx, r10
    rbx = t39;

    // 0x1418a2a83: imul rbx, r10
    rbx = t40;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v10319;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t41;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v10319;

    // 0x1418a2a93: shr rdi, cl
    rdi = t42;

    // 0x1418a2a96: mov ecx, edx
    rcx = t43;

    // 0x1418a2a98: shr rdi, cl
    rdi = t44;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t45;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t46;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t47;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t48;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t49;

    // 0x1418a2ab6: mov r9, r14
    r9 = v10236;

    // 0x1418a2ab9: xor r9, r8
    r9 = t50;

    // 0x1418a2abc: imul r9, r8
    r9 = t51;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v10393;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t52;

    // 0x1418a2ac7: mov r10, r9
    r10 = v10393;

    // 0x1418a2acc: shr r10, cl
    r10 = t53;

    // 0x1418a2acf: mov ecx, edx
    rcx = t54;

    // 0x1418a2ad1: shr r10, cl
    r10 = t55;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t56;

    // 0x1418a2ae1: xor r10, r9
    r10 = t57;

    // 0x1418a2ae4: imul r10, r8
    r10 = t58;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t59;

    // 0x1418a2af5: xor rdx, r10
    rdx = t60;

    // 0x1418a2af8: mov r8, rdx
    r8 = v10456;

    // 0x1418a2afb: mov rsi, r15
    rsi = v9725;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t61;

    // 0x1418a2b1c: mov r15, r11
    r15 = v10306;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v10493;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v10516;

    // 0x1418a2b31: or r8, rcx
    r8 = t62;

    // 0x1418a2b3b: sete bl
    rbx = t63;

    // 0x1418a2b48: mov r8, r14
    r8 = v10236;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t64;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t65;

    // 0x1418a2b52: mov rdx, r8
    rdx = v10564;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t66;

    // 0x1418a2b59: mov r9, r8
    r9 = v10564;

    // 0x1418a2b5e: shr r9, cl
    r9 = t67;

    // 0x1418a2b61: mov ecx, edx
    rcx = t68;

    // 0x1418a2b63: shr r9, cl
    r9 = t69;

    // 0x1418a2b66: xor r9, r8
    r9 = t70;

    // 0x1418a2b69: imul r9, rsi
    r9 = t71;

    // 0x1418a2b6d: and bl, r10b
    rbx = t72;

    // 0x1418a2b70: xor r9, rdi
    r9 = t73;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t74;

    // 0x1418a2b89: sete cl
    rcx = t75;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v10650;

    // 0x1418a2b99: mov r8, r14
    r8 = v10236;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t76;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t77;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v10665;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t78;

    // 0x1418a2baa: mov r11, r8
    r11 = v10665;

    // 0x1418a2baf: shr r11, cl
    r11 = t79;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t80;

    // 0x1418a2bb4: shr r11, cl
    r11 = t81;

    // 0x1418a2bb7: movzx eax, bl
    rax = t82;

    // 0x1418a2bba: and r9d, eax
    r9 = t83;

    // 0x1418a2bbd: mov r10, r9
    r10 = v10704;

    // 0x1418a2bc4: xor r11, r8
    r11 = t84;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t85;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t86;

    // 0x1418a2bd5: mov rax, r11
    rax = v10735;

    // 0x1418a2bd8: sub rax, r15
    rax = t87;

    // 0x1418a2bdb: mov r14, r15
    r14 = v10501;

    // 0x1418a2be2: sub rax, r13
    rax = t88;

    // 0x1418a2bef: add r13, rax
    r13 = t89;

    // 0x1418a2bfc: mov r11, r12
    r11 = v9403;

    // 0x1418a2bff: mov r8, r12
    r8 = v9403;

    // 0x1418a2c09: mov rdx, r8
    rdx = v10807;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v8125;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v10807;

    // 0x1418a2c39: mov r8, r12
    r8 = v9403;

    // 0x1418a2c43: mov rdx, r8
    rdx = v10881;

    // 0x1418a2c4a: mov r9, r8
    r9 = v10881;

    // 0x1418a2c78: mov rdi, r12
    rdi = v9403;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v10952;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v10952;

    // 0x1418a2cad: imul r13, r10
    r13 = t90;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t91;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t92;

    // 0x1418a2cb8: and dl, r15b
    rdx = t93;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v10516;

    // 0x1418a2cbf: add rsi, r13
    rsi = t94;

    // 0x1418a2cc2: add rsi, r14
    rsi = t95;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t96;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v11102;

    // 0x1418a2d02: mov r15, r12
    r15 = v11102;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8485;

    // 0x1418a2d56: mov r8, r11
    r8 = v11194;

    // 0x1418a2d5d: mov r12, r11
    r12 = v11194;

    // 0x1418a2d7b: mov rax, r12
    rax = v11247;

    // 0x1418a2d86: sub rax, r13
    rax = t97;

    // 0x1418a2d89: sub rax, rdi
    rax = v11272;

    // 0x1418a2d96: add rcx, rax
    rcx = t98;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t99;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v11298;

    // 0x1418a2daa: add rax, rsi
    rax = t100;

    // 0x1418a2db1: add rax, rcx
    rax = v11316;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v8125;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v11181;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v9090;

    // 0x1418a2ddb: sub rax, rsi
    rax = v11384;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v11056;

    // 0x1418a2e00: or r9, r14
    r9 = v11229;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v10704;

    // 0x1418a2e07: imul rax, r9
    rax = t101;

    // 0x1418a2e0b: add rax, rsi
    rax = v11452;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v9103;

    // 0x1418a2e16: sub rax, rdx
    rax = t102;

    // 0x1418a2e23: add rsi, rax
    rsi = t103;

    // 0x1418a2e33: imul rsi, r9
    rsi = t104;

    // 0x1418a2e37: add r13, rsi
    r13 = t105;

    // 0x1418a2e3a: or r14, r8
    r14 = v11405;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v10632;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t106;

    // 0x1418a2e4b: setne bl
    rbx = t107;

    // 0x1418a2e4e: or bl, dil
    rbx = t107;

    // 0x1418a2e51: and bl, r10b
    rbx = t108;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t109;

    // 0x1418a2e58: or r8, r14
    r8 = v11551;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t110;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t111;

    // 0x1418a2e78: mov rsi, r15
    rsi = v11181;

    // 0x1418a2e9d: or r15, rsi
    r15 = v11623;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v9116;

    // 0x1418a2ea4: sub rax, r15
    rax = v11637;

    // 0x1418a2ea7: imul rax, r9
    rax = t112;

    // 0x1418a2eab: add rax, r15
    rax = v11647;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v9403;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v9129;

    // 0x1418a2ed9: add r15, r14
    r15 = v11674;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v9651;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v8554;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v9574;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9213;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = v11729;

    // 0x1418a2f22: or rcx, rax
    rcx = v11736;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v9977;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v11750;

    // 0x1418a2f31: or rcx, rax
    rcx = v11743;

    // 0x1418a2f34: mov rax, r15
    rax = v11686;

    // 0x1418a2f37: imul rcx, r15
    rcx = v11686;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v9386;

    // 0x1418a2f45: add rbx, r14
    rbx = v11783;

    // 0x1418a2f50: sub rax, rbx
    rax = v11805;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v10704;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v11821;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v9155;

    // 0x1418a2f6a: add rsi, r14
    rsi = v11836;

    // 0x1418a2f70: sub rsi, rbx
    rsi = v11840;

    // 0x1418a2f73: add rcx, rbx
    rcx = v11801;

    // 0x1418a2f76: sub rsi, rax
    rsi = v11856;

    // 0x1418a2f79: add rcx, rax
    rcx = v11830;

    // 0x1418a2f81: add rcx, rsi
    rcx = v11888;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t113;

    // 0x1418a2f96: imul rsi, r8
    rsi = t114;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t115;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v9142;

    // 0x1418a2fa8: sub rax, rdi
    rax = v11918;

    // 0x1418a2fab: imul rax, r9
    rax = t116;

    // 0x1418a2faf: add rax, rdi
    rax = v11928;

    // 0x1418a2fc3: mov r9, r10
    r9 = v11834;

    // 0x1418a2fc6: mov r15, r10
    r15 = v11834;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v8669;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v8695;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v8816;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v8073;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v11328;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v11456;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11651;

    // 0x1418a3069: mov rdx, rcx
    rdx = v12178;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v9692;

    // 0x1418a307a: add rdx, rsi
    rdx = v12171;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v9077;

    // 0x1418a3081: mov rsi, r8
    rsi = v12204;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t117;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v11752;

    // 0x1418a309f: imul rdi, r9
    rdi = v12226;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t118;

    // 0x1418a30b3: add rdi, rsi
    rdi = t119;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v10704;

    // 0x1418a30ba: imul rdi, rax
    rdi = t120;

    // 0x1418a30be: add rdi, rdx
    rdi = t121;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t122;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v11229;

    // 0x1418a30cc: add rcx, rdi
    rcx = v12272;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v8441;

    // 0x1418a30e1: mov rdi, r8
    rdi = v12204;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v12319;

    // 0x1418a30f8: add rsi, rcx
    rsi = v12315;

    // 0x1418a3108: imul rcx, r9
    rcx = v12345;

    // 0x1418a3123: add rsi, rdx
    rsi = v12375;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8956;

    // 0x1418a3155: imul rsi, r9
    rsi = v12430;

    // 0x1418a317d: add rdx, rdi
    rdx = v12470;

    // 0x1418a319d: add rcx, rdx
    rcx = v12408;

    // 0x1418a31bf: add rdx, rcx
    rdx = v12540;

    // 0x1418a31c2: imul rdx, r9
    rdx = v12542;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v12564;

    // 0x1418a31eb: imul rdi, rax
    rdi = t123;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t124;

    // 0x1418a31fc: add r8, rcx
    r8 = t125;

    // 0x1418a3212: sub rcx, r8
    rcx = v12598;

    // 0x1418a3215: add rcx, r9
    rcx = t126;

    // 0x1418a321c: add r10, rbx
    r10 = v12313;

    // 0x1418a3225: add r10, rdi
    r10 = t127;

    // 0x1418a3228: add r10, r8
    r10 = v12670;

    // 0x1418a322b: add r10, rcx
    r10 = v12678;

    // 0x1418a3238: add rcx, r10
    rcx = t128;

    // 0x1418a323b: add rcx, r14
    rcx = t129;

    // 0x1418a323e: mov r12, r11
    r12 = v12049;

    // 0x1418a3248: pop rbp
    rbp = v8083;

    // 0x1403a06c4: mov rsp, r12
    rsp = v12712;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12064;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11509;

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
    r9 = v12099;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11892;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11910;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11932;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12746;

    // 0x14014ff7b: mov rax, rcx
    rax = v12740;

    // 0x14014ff88: mov r10, rsi
    r10 = v12874;

    // 0x14014ff8b: imul r10, r8
    r10 = t130;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12882;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t131;

    // 0x14014ff96: mov rcx, r10
    rcx = v12882;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t132;

    // 0x14014ff9d: shr rbx, cl
    rbx = t133;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12796;

    // 0x14014ffa3: xor rbx, r10
    rbx = t134;

    // 0x14014ffa6: imul rbx, r8
    rbx = t135;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t136;

    // 0x14014ffad: shl rax, 0x30
    rax = t137;

    // 0x14014ffb1: or rax, r9
    rax = t138;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t139;

    // 0x14014ffc9: neg rcx
    rcx = t140;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t141;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t142;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t143;

    // 0x14014fff8: imul rdx, rbx
    rdx = t144;

    // 0x140150003: sub r9, rdx
    r9 = t145;

    // 0x140150006: mov rdx, rax
    rdx = v12938;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v13001;

    // 0x140097d94: mov rax, rcx
    rax = v12978;

    // 0x140097da1: mov r10, rcx
    r10 = v12978;

    // 0x140097da4: imul r10, rdx
    r10 = t146;

    // 0x140097da8: mov rsi, r10
    rsi = v13059;

    // 0x140097dab: shr rsi, 0x20
    rsi = t147;

    // 0x140097daf: mov rcx, r10
    rcx = v13059;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t148;

    // 0x140097db6: shr rsi, cl
    rsi = t149;

    // 0x140097db9: xor rsi, r10
    rsi = t150;

    // 0x140097dbc: imul rsi, rdx
    rsi = t151;

    // 0x140097dc0: xor rsi, rax
    rsi = t152;

    // 0x140097dcd: imul rax, rsi
    rax = t153;

    // 0x140097ddb: xor rcx, rax
    rcx = t154;

    // 0x140097de8: imul rax, rsi
    rax = t155;

    // 0x140097df6: xor r11, rax
    r11 = t156;

    // 0x140097e03: imul rax, rsi
    rax = t157;

    // 0x140097e11: xor rsi, rax
    rsi = t158;

    // 0x140097e14: mov r10, rcx
    r10 = v13114;

    // 0x140097e1c: mov rax, r10
    rax = v13151;

    // 0x140097e1f: mul r9
    rax = t159;
    rdx = t160;

    // 0x140097e22: div r8
    rax = t161;
    rdx = t162;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t163;
    *(uint8_t*)0x7fff001fee4e = t164;
    *(uint8_t*)0x7fff001fee4d = t165;
    *(uint8_t*)0x7fff001fee4c = t166;
    *(uint8_t*)0x7fff001fee4b = t167;
    *(uint8_t*)0x7fff001fee4a = t168;
    *(uint8_t*)0x7fff001fee49 = t169;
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
    *(uint8_t*)0x7fff001fee77 = t170;
    *(uint8_t*)0x7fff001fee76 = t171;
    *(uint8_t*)0x7fff001fee75 = t172;
    *(uint8_t*)0x7fff001fee74 = t173;
    *(uint8_t*)0x7fff001fee73 = t174;
    *(uint8_t*)0x7fff001fee72 = t175;
    *(uint8_t*)0x7fff001fee71 = t176;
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
    *(uint8_t*)0x7fff001fee97 = t177;
    *(uint8_t*)0x7fff001fee96 = t178;
    *(uint8_t*)0x7fff001fee95 = t179;
    *(uint8_t*)0x7fff001fee94 = t180;
    *(uint8_t*)0x7fff001fee93 = t181;
    *(uint8_t*)0x7fff001fee92 = t182;
    *(uint8_t*)0x7fff001fee91 = t183;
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
    *(uint8_t*)0x7fff001feecf = t184;
    *(uint8_t*)0x7fff001feece = t185;
    *(uint8_t*)0x7fff001feecd = t186;
    *(uint8_t*)0x7fff001feecc = t187;
    *(uint8_t*)0x7fff001feecb = t188;
    *(uint8_t*)0x7fff001feeca = t189;
    *(uint8_t*)0x7fff001feec9 = t190;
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
    *(uint8_t*)0x7fff001fee27 = t191;
    *(uint8_t*)0x7fff001fee26 = t192;
    *(uint8_t*)0x7fff001fee25 = t193;
    *(uint8_t*)0x7fff001fee24 = t194;
    *(uint8_t*)0x7fff001fee23 = t195;
    *(uint8_t*)0x7fff001fee22 = t196;
    *(uint8_t*)0x7fff001fee21 = t197;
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
    *(uint8_t*)0x7fff001fef2f = t198;
    *(uint8_t*)0x7fff001fef2e = t199;
    *(uint8_t*)0x7fff001fef2d = t200;
    *(uint8_t*)0x7fff001fef2c = t201;
    *(uint8_t*)0x7fff001fef2b = t202;
    *(uint8_t*)0x7fff001fef2a = t203;
    *(uint8_t*)0x7fff001fef29 = t204;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t205;
    *(uint8_t*)0x7fff001fef3e = t206;
    *(uint8_t*)0x7fff001fef3d = t207;
    *(uint8_t*)0x7fff001fef3c = t208;
    *(uint8_t*)0x7fff001fef3b = t209;
    *(uint8_t*)0x7fff001fef3a = t210;
    *(uint8_t*)0x7fff001fef39 = t211;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t212;
    *(uint8_t*)0x7fff001fef46 = t213;
    *(uint8_t*)0x7fff001fef45 = t214;
    *(uint8_t*)0x7fff001fef44 = t215;
    *(uint8_t*)0x7fff001fef43 = t216;
    *(uint8_t*)0x7fff001fef42 = t217;
    *(uint8_t*)0x7fff001fef41 = t218;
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
    *(uint8_t*)0x7fff001fef67 = t219;
    *(uint8_t*)0x7fff001fef66 = t220;
    *(uint8_t*)0x7fff001fef65 = t221;
    *(uint8_t*)0x7fff001fef64 = t222;
    *(uint8_t*)0x7fff001fef63 = t223;
    *(uint8_t*)0x7fff001fef62 = t224;
    *(uint8_t*)0x7fff001fef61 = t225;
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
    *(uint8_t*)0x7fff001fef97 = t226;
    *(uint8_t*)0x7fff001fef96 = t227;
    *(uint8_t*)0x7fff001fef95 = t228;
    *(uint8_t*)0x7fff001fef94 = t229;
    *(uint8_t*)0x7fff001fef93 = t230;
    *(uint8_t*)0x7fff001fef92 = t231;
    *(uint8_t*)0x7fff001fef91 = t232;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t233;
    *(uint8_t*)0x7fff001fef9e = t234;
    *(uint8_t*)0x7fff001fef9d = t235;
    *(uint8_t*)0x7fff001fef9c = t236;
    *(uint8_t*)0x7fff001fef9b = t237;
    *(uint8_t*)0x7fff001fef9a = t238;
    *(uint8_t*)0x7fff001fef99 = t239;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t240;
    *(uint8_t*)0x7fff001fefb6 = t241;
    *(uint8_t*)0x7fff001fefb5 = t242;
    *(uint8_t*)0x7fff001fefb4 = t243;
    *(uint8_t*)0x7fff001fefb3 = t244;
    *(uint8_t*)0x7fff001fefb2 = t245;
    *(uint8_t*)0x7fff001fefb1 = t246;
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

    // 0x14045bf28: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c1fae8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c1fb02: mov qword ptr [r12 + 0x19c], rdx
    *(uint64_t*)0x7fff001fefdc = v2736;

    // 0x141c1fb14: mov qword ptr [r12 + 0x1a4], rdx
    *(uint64_t*)0x7fff001fefe4 = v2749;

    // 0x141c1fb29: mov qword ptr [r12 + 0x1ac], rdx
    *(uint64_t*)0x7fff001fefec = v2764;

    // 0x140d8ed56: push rbp
    *(uint8_t*)0x7fff001fee37 = t219;
    *(uint8_t*)0x7fff001fee36 = t220;
    *(uint8_t*)0x7fff001fee35 = t221;
    *(uint8_t*)0x7fff001fee34 = t222;
    *(uint8_t*)0x7fff001fee33 = t223;
    *(uint8_t*)0x7fff001fee32 = t224;
    *(uint8_t*)0x7fff001fee31 = t225;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140d8ed71: mov qword ptr [rsp + 0x30], r12
    *(uint64_t*)0x7fff001fed58 = v2673;

    // 0x140d8edde: mov qword ptr [rsp + 0x50], r11
    *(uint64_t*)0x7fff001fed78 = v2967;

    // 0x140d8ee2e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x76a6156b59b84ca1;

    // 0x140d8ee79: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x34852459eca4a8b7;

    // 0x140d8eebd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x9807f3334cf521ab;

    // 0x140d8eeca: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fee20 = v3242;

    // 0x140d8eee2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe2b9a4902ac05859;

    // 0x140d8eee8: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fed38 = v3281;

    // 0x140d8eefa: cmp r15, rax
    *(bytes<0>*)<sym> = 0xe2b9a4902ac0585a;

    // 0x140d8ef22: mov qword ptr [rsp + 0x18], r15
    *(uint64_t*)0x7fff001fed40 = v2825;

    // 0x140d8ef6d: mov qword ptr [rsp + 0xe8], rcx
    *(uint64_t*)0x7fff001fee10 = v3444;

    // 0x140d8ef9e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x44ade19210299a8b;

    // 0x140d8efa5: mov qword ptr [rsp + 0x20], rsi
    *(uint64_t*)0x7fff001fed48 = v3518;

    // 0x140d8efaf: mov dword ptr [rsp + 0x74], edx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x140d8efe5: mov dword ptr [rsp + 0x6c], r13d
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x140d8effc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xee4566060c62114d;

    // 0x140d8f003: mov qword ptr [rsp + 0x48], r8
    *(uint64_t*)0x7fff001fed70 = v3642;

    // 0x140d8f01b: mov qword ptr [rsp + 0x90], rdi
    *(uint64_t*)0x7fff001fedb8 = v3120;

    // 0x140d8f057: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x9a720c16058417a1;

    // 0x140d8f05d: mov qword ptr [rsp + 0x40], rdx
    *(uint64_t*)0x7fff001fed68 = v3756;

    // 0x140d8f06a: mov dword ptr [rsp + 0x70], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x140d8f09f: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fee08 = v3833;

    // 0x140d8f0b1: mov qword ptr [rsp + 0x100], r11
    *(uint8_t*)0x7fff001fee2d = 0xb;
    *(uint8_t*)0x7fff001fee2c = 0x1;
    *(uint8_t*)0x7fff001fee2b = 0x25;
    *(uint8_t*)0x7fff001fee2a = 0x46;
    *(uint8_t*)0x7fff001fee29 = 0x47;
    *(uint64_t*)0x7fff001fee28 = v3864;

    // 0x140d8f140: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2234dc8f3b484061;

    // 0x140d8f18d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfd4efc384285ee8d;

    // 0x140d8f196: mov dword ptr [rsp + 0x64], edx
    *(uint32_t*)0x7fff001fed8c = 0x0;

    // 0x140d8f1d8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xdceb2f3cf2c4038c;

    // 0x140d8f1e1: mov dword ptr [rsp + 0x68], edx
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x140d8f218: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fedf8 = v4299;

    // 0x140d8f22a: mov qword ptr [rsp + 0xf0], rsi
    *(uint64_t*)0x7fff001fee18 = v4330;

    // 0x140d8f24c: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fed50 = v4376;

    // 0x140d8f262: cmp r15, rax
    *(bytes<0>*)<sym> = 0xc5eabe285f01c1f6;

    // 0x140d8f284: mov qword ptr [rsp + 0xc8], rax
    *(uint64_t*)0x7fff001fedf0 = v4435;

    // 0x140d8f2b2: mov qword ptr [rsp + 0x38], rbp
    *(uint64_t*)0x7fff001fed60 = v2823;

    // 0x140d8f2c0: mov qword ptr [rsp + 0x88], rax
    *(uint64_t*)0x7fff001fedb0 = v4454;

    // 0x140d8f2cd: cmp di, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d8f2d6: test edi, edi
    *(bytes<0>*)<sym> = 0x3222;

    // 0x140d8f303: cmp dx, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d8f30b: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140d8f31c: test edx, edx
    *(bytes<0>*)<sym> = 0x8c1;

    // 0x140d8f3b3: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xe5db4d8dc031a29b;

    // 0x140d8f3f8: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x890b5c3fae87c1c6;

    // 0x140d8f431: mov dword ptr [rsp + 0x5c], r13d
    *(uint32_t*)0x7fff001fed84 = 0x0;

    // 0x140d8f446: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x48cc21567ceb0de5;

    // 0x140d8f488: mov qword ptr [rsp + 0xd8], r10
    *(uint64_t*)0x7fff001fee00 = v5157;

    // 0x140d8f522: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b2c46d0dc0f8505;

    // 0x140d8f52a: mov dword ptr [rsp + 0x60], edx
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x140d8f56f: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5d1a5d40c45f472c;

    // 0x140d8f5b8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x6bf21ba387759617;

    // 0x140d8f5c3: mov dword ptr [rsp + 0x58], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x140d8f61b: mov qword ptr [rsp + 0xb8], rsi
    *(uint64_t*)0x7fff001fede0 = v5630;

    // 0x140d8f64a: mov qword ptr [rsp + 0x80], rcx
    *(uint64_t*)0x7fff001feda8 = v5618;

    // 0x140d8f672: mov qword ptr [rsp + 0xc0], rcx
    *(uint64_t*)0x7fff001fede8 = v5754;

    // 0x140d8f6d6: mov qword ptr [rsp + 0x98], rdx
    *(uint64_t*)0x7fff001fedc0 = v5858;

    // 0x140d8f6e5: mov qword ptr [rsp + 0x28], rdx
    *(uint64_t*)0x7fff001fed50 = v5871;

    // 0x140d8f6f1: mov qword ptr [rsp + 0xa0], rdx
    *(uint8_t*)0x7fff001fedcf = t247;
    *(uint8_t*)0x7fff001fedce = t248;
    *(uint8_t*)0x7fff001fedcd = t249;
    *(uint8_t*)0x7fff001fedcc = t250;
    *(uint8_t*)0x7fff001fedcb = t251;
    *(uint8_t*)0x7fff001fedca = t252;
    *(uint8_t*)0x7fff001fedc9 = t253;
    *(uint64_t*)0x7fff001fedc8 = v5884;

    // 0x140d8f700: mov qword ptr [rsp + 0x10], rdx
    *(uint64_t*)0x7fff001fed38 = v5897;

    // 0x140d8f705: mov qword ptr [rcx], r11
    *(uint64_t*)0x7fff001fee40 = v5762;

    // 0x140d8f70b: mov qword ptr [rcx + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t254;
    *(uint8_t*)0x7fff001fee76 = t255;
    *(uint8_t*)0x7fff001fee75 = t256;
    *(uint8_t*)0x7fff001fee74 = t257;
    *(uint8_t*)0x7fff001fee73 = t258;
    *(uint8_t*)0x7fff001fee72 = t259;
    *(uint8_t*)0x7fff001fee71 = t260;
    *(uint64_t*)0x7fff001fee70 = v5921;

    // 0x140d8f750: mov qword ptr [rsp + 0x20], rdi
    *(uint64_t*)0x7fff001fed48 = v5989;

    // 0x140d8f791: mov qword ptr [rsp + 0x48], r11
    *(uint64_t*)0x7fff001fed70 = v6040;

    // 0x140d8f7ab: mov qword ptr [rsp + 0x40], r11
    *(uint64_t*)0x7fff001fed68 = v6067;

    // 0x140d8f7c4: mov qword ptr [rsp + 0x38], r11
    *(uint64_t*)0x7fff001fed60 = v6100;

    // 0x140d8f7d4: mov qword ptr [rsp + 0xb0], r11
    *(uint64_t*)0x7fff001fedd8 = v6125;

    // 0x140d8f826: mov qword ptr [rsp + 0xa8], rbx
    *(uint64_t*)0x7fff001fedd0 = v5843;

    // 0x140d8f834: mov qword ptr [rsp + 0x78], r15
    *(uint64_t*)0x7fff001feda0 = v5102;

    // 0x140d8f868: mov qword ptr [rsi + 0xa8], r15
    *(uint64_t*)0x7fff001feee8 = v6277;

    // 0x140d8f8a1: mov qword ptr [rsi + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v6358;

    // 0x140d8f8cf: mov qword ptr [rsi + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t261;
    *(uint8_t*)0x7fff001fef66 = t262;
    *(uint8_t*)0x7fff001fef65 = t263;
    *(uint8_t*)0x7fff001fef64 = t264;
    *(uint8_t*)0x7fff001fef63 = t265;
    *(uint8_t*)0x7fff001fef62 = t266;
    *(uint8_t*)0x7fff001fef61 = t267;
    *(uint64_t*)0x7fff001fef60 = v6395;

    // 0x140d8f929: mov qword ptr [rsp + 0x50], rax
    *(uint64_t*)0x7fff001fed78 = v6477;

    // 0x140d8f93d: mov dword ptr [rsp + 0x20], r15d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x140d8f952: mov dword ptr [rsp + 8], ebx
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x140d8f981: add r8d, eax
    *(bytes<0>*)<sym> = t268;

    // 0x140d8f9e8: mov dword ptr [rsp + 4], r15d
    *(uint32_t*)0x7fff001fed2c = 0x0;

    // 0x140d8f9fc: mov dword ptr [r8 + 0x198], ecx
    *(uint32_t*)0x7fff001fefd8 = 0xd9d6d8e;

    // 0x140d8fa18: add eax, ebp
    *(bytes<0>*)<sym> = t269;

    // 0x140d8fa2f: mov dword ptr [rsp + 0xc], r11d
    *(uint32_t*)0x7fff001fed34 = 0x0;

    // 0x140d8fa74: mov dword ptr [r8 + 0x19c], eax
    *(uint32_t*)0x7fff001fefdc = 0x715a2cfd;

    // 0x140d8fadd: mov qword ptr [rsp + 0x10], rax
    *(uint64_t*)0x7fff001fed38 = v7156;

    // 0x140d8fb2f: mov dword ptr [rbp + 0x1a0], esi
    *(uint32_t*)0x7fff001fefe0 = 0xd4c608da;

    // 0x140d8fb77: mov dword ptr [rsp + 0x18], r14d
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x140d8fba4: mov dword ptr [rbx + 0x1a4], ecx
    *(uint32_t*)0x7fff001fefe4 = 0xad21aa29;

    // 0x140d8fc4f: mov dword ptr [r15 + 0x1a8], esi
    *(uint32_t*)0x7fff001fefe8 = 0x271403a6;

    // 0x140d8fcc9: mov dword ptr [r15 + 0x1ac], eax
    *(uint32_t*)0x7fff001fefec = 0x780092d0;

    // 0x140d8fce8: mov dword ptr [r15 + 0x1b0], edi
    *(uint32_t*)0x7fff001feff0 = 0x5212045b;

    // 0x140d8fcf3: mov dword ptr [r15 + 0x1b4], eax
    *(uint32_t*)0x7fff001feff4 = 0xd1a92ccd;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t270;
    *(uint8_t*)0x7fff001fee36 = t271;
    *(uint8_t*)0x7fff001fee35 = t272;
    *(uint8_t*)0x7fff001fee34 = t273;
    *(uint8_t*)0x7fff001fee33 = t274;
    *(uint8_t*)0x7fff001fee32 = t275;
    *(uint8_t*)0x7fff001fee31 = t276;
    *(uint64_t*)0x7fff001fee30 = v8083;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t277;
    *(uint8_t*)0x7fff001fece6 = t278;
    *(uint8_t*)0x7fff001fece5 = t279;
    *(uint8_t*)0x7fff001fece4 = t280;
    *(uint8_t*)0x7fff001fece3 = t281;
    *(uint8_t*)0x7fff001fece2 = t282;
    *(uint8_t*)0x7fff001fece1 = t283;
    *(uint64_t*)0x7fff001fece0 = v8112;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t284;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t285;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t286;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v8257;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t287;
    *(uint8_t*)0x7fff001fecee = t288;
    *(uint8_t*)0x7fff001feced = t289;
    *(uint8_t*)0x7fff001fecec = t290;
    *(uint8_t*)0x7fff001feceb = t291;
    *(uint8_t*)0x7fff001fecea = t292;
    *(uint8_t*)0x7fff001fece9 = t293;
    *(uint64_t*)0x7fff001fece8 = v8291;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t294;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t295;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8371;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t296;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t297;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v8485;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v8441;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v8554;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8583;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x59;
    *(uint8_t*)0x7fff001fed2e = 0xe6;
    *(uint8_t*)0x7fff001fed2d = 0x4b;
    *(uint8_t*)0x7fff001fed2c = 0xad;
    *(uint8_t*)0x7fff001fed2b = 0xc2;
    *(uint8_t*)0x7fff001fed2a = 0xf3;
    *(uint8_t*)0x7fff001fed29 = 0x70;
    *(uint64_t*)0x7fff001fed28 = v8598;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xf0;
    *(uint64_t*)0x7fff001fed20 = v8613;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x1f001ff000;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x7f;
    *(uint8_t*)0x7fff001fed04 = 0xff;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x1f;
    *(uint8_t*)0x7fff001fed01 = 0xf0;
    *(uint64_t*)0x7fff001fed00 = v8669;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8695;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v8125;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v8073;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v8816;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0xe0;
    *(uint8_t*)0x7fff001fecfe = 0xed;
    *(uint8_t*)0x7fff001fecfd = 0x24;
    *(uint8_t*)0x7fff001fecfc = 0x73;
    *(uint8_t*)0x7fff001fecfb = 0x9e;
    *(uint8_t*)0x7fff001fecfa = 0xd;
    *(uint8_t*)0x7fff001fecf9 = 0xa6;
    *(uint64_t*)0x7fff001fecf8 = v8956;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8976;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v9018;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x76;
    *(uint8_t*)0x7fff001fedbe = 0xcf;
    *(uint8_t*)0x7fff001fedbd = 0xd1;
    *(uint8_t*)0x7fff001fedbc = 0x55;
    *(uint8_t*)0x7fff001fedbb = 0x94;
    *(uint8_t*)0x7fff001fedba = 0xb5;
    *(uint8_t*)0x7fff001fedb9 = 0xef;
    *(uint64_t*)0x7fff001fedb8 = v9077;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t298;
    *(uint8_t*)0x7fff001fede6 = t299;
    *(uint8_t*)0x7fff001fede5 = t300;
    *(uint8_t*)0x7fff001fede4 = t301;
    *(uint8_t*)0x7fff001fede3 = t302;
    *(uint8_t*)0x7fff001fede2 = t303;
    *(uint8_t*)0x7fff001fede1 = t304;
    *(uint64_t*)0x7fff001fede0 = v9090;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t305;
    *(uint8_t*)0x7fff001fedd6 = t306;
    *(uint8_t*)0x7fff001fedd5 = t307;
    *(uint8_t*)0x7fff001fedd4 = t308;
    *(uint8_t*)0x7fff001fedd3 = t309;
    *(uint8_t*)0x7fff001fedd2 = t310;
    *(uint8_t*)0x7fff001fedd1 = t311;
    *(uint64_t*)0x7fff001fedd0 = v9103;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t312;
    *(uint8_t*)0x7fff001fedde = t313;
    *(uint8_t*)0x7fff001feddd = t314;
    *(uint8_t*)0x7fff001feddc = t315;
    *(uint8_t*)0x7fff001feddb = t316;
    *(uint8_t*)0x7fff001fedda = t317;
    *(uint8_t*)0x7fff001fedd9 = t318;
    *(uint64_t*)0x7fff001fedd8 = v9116;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v9129;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t319;
    *(uint8_t*)0x7fff001fed36 = t320;
    *(uint8_t*)0x7fff001fed35 = t321;
    *(uint8_t*)0x7fff001fed34 = t322;
    *(uint8_t*)0x7fff001fed33 = t323;
    *(uint8_t*)0x7fff001fed32 = t324;
    *(uint8_t*)0x7fff001fed31 = t325;
    *(uint64_t*)0x7fff001fed30 = v9142;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = 0x71;
    *(uint8_t*)0x7fff001fed3e = 0x5a;
    *(uint8_t*)0x7fff001fed3d = 0x2c;
    *(uint8_t*)0x7fff001fed3c = 0xfd;
    *(uint8_t*)0x7fff001fed3b = 0xd;
    *(uint8_t*)0x7fff001fed3a = 0x9d;
    *(uint8_t*)0x7fff001fed39 = 0x6d;
    *(uint64_t*)0x7fff001fed38 = v9155;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9213;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v9309;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9386;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0x7;
    *(uint8_t*)0x7fff001fed86 = 0xa4;
    *(uint8_t*)0x7fff001fed85 = 0x2e;
    *(uint8_t*)0x7fff001fed84 = 0x7b;
    *(uint8_t*)0x7fff001fed83 = 0xc;
    *(uint8_t*)0x7fff001fed82 = 0xec;
    *(uint8_t*)0x7fff001fed81 = 0x8c;
    *(uint64_t*)0x7fff001fed80 = v9520;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9574;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x7;
    *(uint8_t*)0x7fff001fed8e = 0x22;
    *(uint8_t*)0x7fff001fed8d = 0x18;
    *(uint8_t*)0x7fff001fed8c = 0x3a;
    *(uint8_t*)0x7fff001fed8b = 0x3a;
    *(uint8_t*)0x7fff001fed8a = 0x28;
    *(uint8_t*)0x7fff001fed89 = 0xc3;
    *(uint64_t*)0x7fff001fed88 = v9651;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9692;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v9386;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v9977;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10153;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v10182;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t326;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t327;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t328;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10503;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v10516;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t329;
    *(uint8_t*)0x7fff001fed9e = t330;
    *(uint8_t*)0x7fff001fed9d = t331;
    *(uint8_t*)0x7fff001fed9c = t332;
    *(uint8_t*)0x7fff001fed9b = t333;
    *(uint8_t*)0x7fff001fed9a = t334;
    *(uint8_t*)0x7fff001fed99 = t335;
    *(uint64_t*)0x7fff001fed98 = v10533;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t336;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t337;
    *(uint8_t*)0x7fff001feda6 = t338;
    *(uint8_t*)0x7fff001feda5 = t339;
    *(uint8_t*)0x7fff001feda4 = t340;
    *(uint8_t*)0x7fff001feda3 = t341;
    *(uint8_t*)0x7fff001feda2 = t342;
    *(uint8_t*)0x7fff001feda1 = t343;
    *(uint64_t*)0x7fff001feda0 = v10632;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t344;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t345;
    *(bytes<0>*)<sym> = t346;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t347;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t348;
    *(uint8_t*)0x7fff001fee1e = t349;
    *(uint8_t*)0x7fff001fee1d = t350;
    *(uint8_t*)0x7fff001fee1c = t351;
    *(uint8_t*)0x7fff001fee1b = t352;
    *(uint8_t*)0x7fff001fee1a = t353;
    *(uint8_t*)0x7fff001fee19 = t354;
    *(uint64_t*)0x7fff001fee18 = v10704;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t355;
    *(uint8_t*)0x7fff001fed96 = t356;
    *(uint8_t*)0x7fff001fed95 = t357;
    *(uint8_t*)0x7fff001fed94 = t358;
    *(uint8_t*)0x7fff001fed93 = t359;
    *(uint8_t*)0x7fff001fed92 = t360;
    *(uint8_t*)0x7fff001fed91 = t361;
    *(uint64_t*)0x7fff001fed90 = v10735;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = 0x9c;
    *(uint8_t*)0x7fff001fedb6 = 0x37;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0xcd;
    *(uint8_t*)0x7fff001fedb3 = 0x1d;
    *(uint8_t*)0x7fff001fedb2 = 0xc5;
    *(uint8_t*)0x7fff001fedb1 = 0xea;
    *(uint64_t*)0x7fff001fedb0 = v10501;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t362;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v11056;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0xad;
    *(uint8_t*)0x7fff001fedae = 0x21;
    *(uint8_t*)0x7fff001fedad = 0xaa;
    *(uint8_t*)0x7fff001fedac = 0x29;
    *(uint8_t*)0x7fff001fedab = 0xd4;
    *(uint8_t*)0x7fff001fedaa = 0xc6;
    *(uint8_t*)0x7fff001feda9 = 0x8;
    *(uint64_t*)0x7fff001feda8 = v9403;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaa6420be6e9d222a;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t363;
    *(uint8_t*)0x7fff001fee0e = t364;
    *(uint8_t*)0x7fff001fee0d = t365;
    *(uint8_t*)0x7fff001fee0c = t366;
    *(uint8_t*)0x7fff001fee0b = t367;
    *(uint8_t*)0x7fff001fee0a = t368;
    *(uint8_t*)0x7fff001fee09 = t369;
    *(uint64_t*)0x7fff001fee08 = v11328;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11229;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t370;
    *(uint8_t*)0x7fff001fede6 = t371;
    *(uint8_t*)0x7fff001fede5 = t372;
    *(uint8_t*)0x7fff001fede4 = t373;
    *(uint8_t*)0x7fff001fede3 = t374;
    *(uint8_t*)0x7fff001fede2 = t375;
    *(uint8_t*)0x7fff001fede1 = t376;
    *(uint64_t*)0x7fff001fede0 = v11456;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t377;
    *(bytes<0>*)<sym> = t378;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t379;
    *(uint8_t*)0x7fff001fedde = t380;
    *(uint8_t*)0x7fff001feddd = t381;
    *(uint8_t*)0x7fff001feddc = t382;
    *(uint8_t*)0x7fff001feddb = t383;
    *(uint8_t*)0x7fff001fedda = t384;
    *(uint8_t*)0x7fff001fedd9 = t385;
    *(uint64_t*)0x7fff001fedd8 = v11651;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11752;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = 0x10;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v12000;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t386;
    *(uint8_t*)0x7fff001fee46 = t387;
    *(uint8_t*)0x7fff001fee45 = t388;
    *(uint8_t*)0x7fff001fee44 = t389;
    *(uint8_t*)0x7fff001fee43 = t390;
    *(uint8_t*)0x7fff001fee42 = t391;
    *(uint8_t*)0x7fff001fee41 = t392;
    *(uint64_t*)0x7fff001fee40 = v12051;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t393;
    *(uint8_t*)0x7fff001fee4e = t394;
    *(uint8_t*)0x7fff001fee4d = t395;
    *(uint8_t*)0x7fff001fee4c = t396;
    *(uint8_t*)0x7fff001fee4b = t397;
    *(uint8_t*)0x7fff001fee4a = t398;
    *(uint8_t*)0x7fff001fee49 = t399;
    *(uint64_t*)0x7fff001fee48 = v12064;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t400;
    *(uint8_t*)0x7fff001fee76 = t401;
    *(uint8_t*)0x7fff001fee75 = t402;
    *(uint8_t*)0x7fff001fee74 = t403;
    *(uint8_t*)0x7fff001fee73 = t404;
    *(uint8_t*)0x7fff001fee72 = t405;
    *(uint8_t*)0x7fff001fee71 = t406;
    *(uint64_t*)0x7fff001fee70 = v11509;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t407;
    *(uint8_t*)0x7fff001feeee = t408;
    *(uint8_t*)0x7fff001feeed = t409;
    *(uint8_t*)0x7fff001feeec = t410;
    *(uint8_t*)0x7fff001feeeb = t411;
    *(uint8_t*)0x7fff001feeea = t412;
    *(uint8_t*)0x7fff001feee9 = t413;
    *(uint64_t*)0x7fff001feee8 = v11570;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t414;
    *(uint8_t*)0x7fff001fef2e = t415;
    *(uint8_t*)0x7fff001fef2d = t416;
    *(uint8_t*)0x7fff001fef2c = t417;
    *(uint8_t*)0x7fff001fef2b = t418;
    *(uint8_t*)0x7fff001fef2a = t419;
    *(uint8_t*)0x7fff001fef29 = t420;
    *(uint64_t*)0x7fff001fef28 = v12099;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11892;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t421;
    *(uint8_t*)0x7fff001fef66 = t422;
    *(uint8_t*)0x7fff001fef65 = t423;
    *(uint8_t*)0x7fff001fef64 = t424;
    *(uint8_t*)0x7fff001fef63 = t425;
    *(uint8_t*)0x7fff001fef62 = t426;
    *(uint8_t*)0x7fff001fef61 = t427;
    *(uint64_t*)0x7fff001fef60 = v11910;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t428;
    *(uint8_t*)0x7fff001fefb6 = t429;
    *(uint8_t*)0x7fff001fefb5 = t430;
    *(uint8_t*)0x7fff001fefb4 = t431;
    *(uint8_t*)0x7fff001fefb3 = t432;
    *(uint8_t*)0x7fff001fefb2 = t433;
    *(uint8_t*)0x7fff001fefb1 = t434;
    *(uint64_t*)0x7fff001fefb0 = v11932;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t435;
    *(uint8_t*)0x7fff001fefde = t436;
    *(uint8_t*)0x7fff001fefdd = t437;
    *(uint8_t*)0x7fff001fefdb = t438;
    *(uint8_t*)0x7fff001fefda = t439;
    *(uint8_t*)0x7fff001fefd9 = t440;
    *(uint64_t*)0x7fff001fefd8 = v12294;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint64_t*)0x7fff001fefe0 = v12387;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v12482;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint64_t*)0x7fff001feff0 = v12515;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t441;
    *(uint8_t*)0x7fff001feff6 = t442;
    *(uint8_t*)0x7fff001feff5 = t443;
    *(uint8_t*)0x7fff001feff4 = t444;
    *(uint8_t*)0x7fff001feff3 = t445;
    *(uint8_t*)0x7fff001feff2 = t446;
    *(uint8_t*)0x7fff001feff1 = t447;
    *(uint64_t*)0x7fff001feff0 = v12752;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t448;
    *(uint8_t*)0x7fff001fefee = t449;
    *(uint8_t*)0x7fff001fefed = t450;
    *(uint8_t*)0x7fff001fefeb = t451;
    *(uint8_t*)0x7fff001fefea = t452;
    *(uint8_t*)0x7fff001fefe9 = t453;
    *(uint64_t*)0x7fff001fefe8 = v12760;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t454;
    *(uint8_t*)0x7fff001fefe6 = t455;
    *(uint8_t*)0x7fff001fefe5 = t456;
    *(uint8_t*)0x7fff001fefe3 = t457;
    *(uint8_t*)0x7fff001fefe2 = t458;
    *(uint8_t*)0x7fff001fefe1 = t459;
    *(uint64_t*)0x7fff001fefe0 = v12792;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t460;
    *(uint8_t*)0x7fff001fefde = t461;
    *(uint8_t*)0x7fff001fefdd = t462;
    *(uint8_t*)0x7fff001fefdb = t463;
    *(uint8_t*)0x7fff001fefda = t464;
    *(uint8_t*)0x7fff001fefd9 = t465;
    *(uint64_t*)0x7fff001fefd8 = v12790;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t466;
    *(uint8_t*)0x7fff001fefa6 = t467;
    *(uint8_t*)0x7fff001fefa5 = t468;
    *(uint8_t*)0x7fff001fefa4 = t469;
    *(uint8_t*)0x7fff001fefa3 = t470;
    *(uint8_t*)0x7fff001fefa2 = t471;
    *(uint8_t*)0x7fff001fefa1 = t472;
    *(uint64_t*)0x7fff001fefa0 = v12874;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t473;
    *(uint8_t*)0x7fff001fef9e = t474;
    *(uint8_t*)0x7fff001fef9d = t475;
    *(uint8_t*)0x7fff001fef9c = t476;
    *(uint8_t*)0x7fff001fef9b = t477;
    *(uint8_t*)0x7fff001fef9a = t478;
    *(uint8_t*)0x7fff001fef99 = t479;
    *(uint64_t*)0x7fff001fef98 = v12911;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t480;
    *(uint8_t*)0x7fff001fef96 = t481;
    *(uint8_t*)0x7fff001fef95 = t482;
    *(uint8_t*)0x7fff001fef94 = t483;
    *(uint8_t*)0x7fff001fef93 = t484;
    *(uint8_t*)0x7fff001fef92 = t485;
    *(uint8_t*)0x7fff001fef91 = t486;
    *(uint64_t*)0x7fff001fef90 = v12924;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t487;
```
