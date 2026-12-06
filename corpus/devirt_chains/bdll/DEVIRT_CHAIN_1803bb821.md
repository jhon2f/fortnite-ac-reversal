# Devirtualized pseudocode — chain bdll_1803bb821

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803bb821` |
| seed | `0x69583fa3c27d19fe` |
| insns_emulated | `2841` |
| expected_insns | `2780` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1804018af` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2499 |
| raw mem_writes | 2886 |
| stmts after lifting | 5385 |
| constant-only writes before fold | 3426 |
| constant-only writes after fold  | 3426 |
| byte-stores coalesced | 282 |
| stmts killed by DCE | 1924 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001ff350
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4224 - v2792)
    t2 = (v4243 - v4154)
    t3 = (v4251 + v4193)
    t4 = zext<?>(v4362)
    t5 = zext<?>(v4365)
    t6 = zext<?>(v4373)
    t7 = zext<?>(v4382)
    t8 = (v4390 >> 0x16)
    t9 = zext<?>(v4399)
   t10 = zext<?>(v4402)
   t11 = zext<?>(v4418)
   t12 = (v4419 << 0x16)
   t13 = (v4383 | v4429)
   t14 = zext<?>(v4443)
   t15 = (v4360 >> 0x2c)
   t16 = zext<?>(v4526)
   t17 = (v4527 << 0x2c)
   t18 = (v4436 & v4546)
   t19 = (v4548 | v4539)
   t20 = (v4564 + v4555)
   t21 = (v4572 - v4325)
   t22 = (v4580 + v4588)
   t23 = (v4658 - v4555)
   t24 = (v5285 - v4555)
   t25 = (v5281 + v4555)
   t26 = (v5287 - v5281)
   t27 = (v5363 - v5371)
   t28 = (v5373 - v5324)
   t29 = (v5381 + v5343)
   t30 = (v6565 ^ v6561)
   t31 = (v6567 * v6561)
   t32 = (v6578 >> 0x3c)
   t33 = (v6587 >> 0x20)
   t34 = (v6589 >> (zext<64>(extract<7:0>(v6580)) & 0x3f))
   t35 = (v6596 ^ v6574)
   t36 = (v6612 ^ v6610)
   t37 = (v6614 * v6610)
   t38 = (v6625 >> 0x3c)
   t39 = (v6634 >> 0x20)
   t40 = (v6636 >> (zext<64>(extract<7:0>(v6627)) & 0x3f))
   t41 = (v6603 * v6561)
   t42 = (v6643 ^ v6621)
   t43 = (v6654 * v6610)
   t44 = (v6650 ^ v6661)
   t45 = (v6674 ^ v6672)
   t46 = (v6676 * v6672)
   t47 = (v6687 >> 0x3c)
   t48 = (v6696 >> 0x20)
   t49 = (v6698 >> (zext<64>(extract<7:0>(v6689)) & 0x3f))
   t50 = (v6712 ^ v6665)
   t51 = (v6705 ^ v6683)
   t52 = (v6721 * v6672)
   t53 = (v6728 ^ v6661)
   t54 = (v6739 ^ v6732)
   t55 = (v6741 | v6714)
   t56 = (v6563 ^ v6755)
   t57 = (v6757 * v6755)
   t58 = (v6768 >> 0x3c)
   t59 = (v6777 >> 0x20)
   t60 = (v6779 >> (zext<64>(extract<7:0>(v6770)) & 0x3f))
   t61 = (v6786 ^ v6764)
   t62 = (v6793 * v6755)
   t63 = (v6800 ^ v6661)
   t64 = (v6811 ^ v6804)
   t65 = (v6813 | v6748)
   t66 = concat(extract<63:8>(v6820), ((v6825 == 0) ? 0x1 : 0x0))
   t67 = (v8196 >> 0x2c)
   t68 = zext<?>(v8207)
   t69 = zext<?>(v8210)
   t70 = zext<?>(v8218)
   t71 = zext<?>(v8227)
   t72 = (v8236 - v8194)
   t73 = (v8228 << 0x2c)
   t74 = (v8259 & v8194)
   t75 = (v8261 - v8268)
   t76 = (v8281 + v8252)
   t77 = zext<?>(v8350)
   t78 = zext<?>(v8358)
   t79 = zext<?>(v8361)
   t80 = zext<?>(v8370)
   t81 = zext<?>(v8373)
   t82 = (v8500 * v8346)
   t83 = (v8160 ^ v8532)
   t84 = (v8186 ^ v8532)
   t85 = -(v8374)
   t86 = (v8614 + v8595)
   t87 = (v8868 - v8870)
   t88 = (v8903 >> 0x3)
   t89 = (v8905 - v8912)
   t90 = (v8552 - v8912)
   t91 = (v9043 - v8901)
   t92 = (v9482 - v9374)
   t93 = (v9492 + v9484)
   t94 = (v9515 + v9509)
   t95 = (v9971 - v9973)
   t96 = -(v10005)
   t97 = zext<?>(v10413)
   t98 = zext<?>(v10744)
   t99 = zext<?>(v10805)
  t100 = zext<?>(v10866)
  t101 = zext<?>(v10897)
  t102 = zext<?>(v11018)
  t103 = concat(v10425, v10426, v10427, v10428, v10429, v10430, v10431, v10432)
  t104 = (v11432 - v11245)
  t105 = (v11450 & v11446)
  t106 = (v11459 >> 0x29)
  t107 = (0x5c + v11258)
  t108 = (v11468 & v11446)
  t109 = zext<?>(v11485)
  t110 = zext<?>(v11488)
  t111 = (v11489 << 0x29)
  t112 = (v11506 ^ v11504)
  t113 = (v11508 * v11504)
  t114 = (v11519 >> 0x3c)
  t115 = (v11528 >> 0x20)
  t116 = (v11530 >> (zext<64>(extract<7:0>(v11521)) & 0x3f))
  t117 = (v11497 | v11470)
  t118 = (v11537 ^ v11515)
  t119 = (v11551 * v11504)
  t120 = (v11564 ^ v11562)
  t121 = (v11566 * v11562)
  t122 = (v11577 >> 0x3c)
  t123 = (v11586 >> 0x20)
  t124 = (v11588 >> (zext<64>(extract<7:0>(v11579)) & 0x3f))
  t125 = (v11595 ^ v11573)
  t126 = (v11602 * v11562)
  t127 = (v11613 - v11544)
  t128 = (v11609 ^ v11558)
  t129 = concat(0x0, ((v11638 == 1) ? 0x1 : 0x0))
  t130 = (v11648 ^ v11646)
  t131 = (v11650 * v11646)
  t132 = (v11661 >> 0x3c)
  t133 = (v11670 >> 0x20)
  t134 = (v11672 >> (zext<64>(extract<7:0>(v11663)) & 0x3f))
  t135 = (v11679 ^ v11657)
  t136 = (v11686 * v11646)
  t137 = (v11693 ^ v11558)
  t138 = concat(0x0, ((v11730 == 1) ? 0x1 : 0x0))
  t139 = (v11749 ^ v11747)
  t140 = (v11751 * v11747)
  t141 = (v11762 >> 0x3c)
  t142 = (v11771 >> 0x20)
  t143 = (v11773 >> (zext<64>(extract<7:0>(v11764)) & 0x3f))
  t144 = (v11780 ^ v11758)
  t145 = (v11787 * v11747)
  t146 = zext<?>(v11798)
  t147 = concat(extract<63:8>(v11799), (((v11730 == 1) ? 0x1 : 0x0) & ((v11638 == 1) ? 0x1 : 0x0)))
  t148 = (v11794 ^ v11558)
  t149 = concat(0x0, ((v11823 == 1) ? 0x1 : 0x0))
  t150 = zext<?>(v11837)
  t151 = zext<?>(v11840)
  t152 = (v11615 * v11841)
  t153 = (v11856 - v11544)
  t154 = (v11544 + v11848)
  t155 = (v11858 - v11848)
  t156 = (0x50 + v11448)
  t157 = (v12197 & v12199)
  t158 = zext<?>(v12216)
  t159 = zext<?>(v12219)
  t160 = (v12220 << 0x29)
  t161 = (v12228 | v12201)
  t162 = (v12244 - v12235)
  t163 = (v12246 * v11852)
  t164 = (v12258 - v12235)
  t165 = (v12235 + v12254)
  t166 = (v12260 - v12254)
  t167 = (0x40 + v11448)
  t168 = (v12307 & v12199)
  t169 = zext<?>(v12324)
  t170 = zext<?>(v12327)
  t171 = (v12328 << 0x29)
  t172 = (v12336 | v12309)
  t173 = (v12350 - v12343)
  t174 = (v12352 * v11852)
  t175 = (v12364 - v12343)
  t176 = (v12343 + v12360)
  t177 = (v12366 - v12360)
  t178 = (0x30 + v11448)
  t179 = (v12413 & v12199)
  t180 = zext<?>(v12430)
  t181 = zext<?>(v12433)
  t182 = (v12434 << 0x29)
  t183 = (v12442 | v12415)
  t184 = (v12456 - v12449)
  t185 = (v12458 * v11852)
  t186 = (v12470 - v12449)
  t187 = (v12449 + v12466)
  t188 = (v12472 - v12466)
  t189 = (0x20 + v11448)
  t190 = (v12500 & v12199)
  t191 = zext<?>(v12517)
  t192 = zext<?>(v12520)
  t193 = (v12521 << 0x29)
  t194 = (v12548 | v12502)
  t195 = (v12562 - v12555)
  t196 = (v12564 * v11852)
  t197 = (v12576 - v12555)
  t198 = (v12572 + v12555)
  t199 = (v12578 - v12572)
  t200 = (0x10 + v11448)
  t201 = (v12596 & v12199)
  t202 = zext<?>(v12617)
  t203 = (v12618 << 0x29)
  t204 = (v12645 | v12598)
  t205 = (v12670 - v12652)
  t206 = (v12672 * v11852)
  t207 = (v12686 - v12652)
  t208 = (v12688 - v12682)
  t209 = (v12708 - v11448)
  t210 = (v12710 * v12680)
  t211 = (v12746 - v11448)
  t212 = (v12748 - v12718)
  t213 = (v12857 * v12733)
  t214 = (v12899 + v12907)
  t215 = (v12682 + v13180)
  t216 = concat(extract<63:8>(v13180), 0x0)
  t217 = (v12718 + v12756)
  t218 = (v14672 ^ v14670)
  t219 = (v14674 * v14670)
  t220 = (v14685 >> 0x3c)
  t221 = (v14694 >> 0x20)
  t222 = (v14696 >> (zext<64>(extract<7:0>(v14687)) & 0x3f))
  t223 = (v14703 ^ v14681)
  t224 = (v14710 * v14670)
  t225 = (v14717 ^ v11558)
  t226 = (v14773 - v14662)
  t227 = (v14802 + v14794)
  t228 = (v15758 - v15765)
  t229 = (v15775 + v15767)
  t230 = (v15713 - v15791)
  t231 = (v15993 - v15853)
  t232 = (v16040 - v15853)
  t233 = (v16105 + v16090)
  t234 = (v16169 - v16162)
  t235 = (v16162 + v16179)
  t236 = (v16187 - v16194)
  t237 = (v16210 + v16202)
  t238 = (v16183 - v16226)
  t239 = -(v16254)
  t240 = (v16403 - v16426)
  t241 = (v16441 + v16434)
  t242 = (v16554 & 0xffffffffffffff00)
  t243 = -(v16662)
  t244 = (v16672 + v16662)
  t245 = (v17119 - v17113)
  t246 = (v16762 - v17149)
  t247 = zext<?>(v17371)
  t248 = concat(extract<63:8>(v17372), (((v11823 == 1) ? 0x1 : 0x0) & ((v11638 == 1) ? 0x1 : 0x0)))
  t249 = (v17519 + v14721)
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
  t334 = extract<63:56>(v2988)
  t335 = extract<55:48>(v2988)
  t336 = extract<47:40>(v2988)
  t337 = extract<39:32>(v2988)
  t338 = extract<31:24>(v2988)
  t339 = extract<23:16>(v2988)
  t340 = extract<15:8>(v2988)
  t341 = extract<63:56>(v3001)
  t342 = extract<55:48>(v3001)
  t343 = extract<47:40>(v3001)
  t344 = extract<39:32>(v3001)
  t345 = extract<31:24>(v3001)
  t346 = extract<23:16>(v3001)
  t347 = extract<15:8>(v3001)
  t348 = extract<63:56>(v3027)
  t349 = extract<55:48>(v3027)
  t350 = extract<47:40>(v3027)
  t351 = extract<39:32>(v3027)
  t352 = extract<31:24>(v3027)
  t353 = extract<23:16>(v3027)
  t354 = extract<15:8>(v3027)
  t355 = extract<63:56>(v3040)
  t356 = extract<55:48>(v3040)
  t357 = extract<47:40>(v3040)
  t358 = extract<39:32>(v3040)
  t359 = extract<31:24>(v3040)
  t360 = extract<23:16>(v3040)
  t361 = extract<15:8>(v3040)
  t362 = extract<63:56>(v3053)
  t363 = extract<55:48>(v3053)
  t364 = extract<47:40>(v3053)
  t365 = extract<39:32>(v3053)
  t366 = extract<31:24>(v3053)
  t367 = extract<23:16>(v3053)
  t368 = extract<15:8>(v3053)
  t369 = extract<63:56>(v3066)
  t370 = extract<55:48>(v3066)
  t371 = extract<47:40>(v3066)
  t372 = extract<39:32>(v3066)
  t373 = extract<31:24>(v3066)
  t374 = extract<23:16>(v3066)
  t375 = extract<15:8>(v3066)
  t376 = extract<63:56>(v3079)
  t377 = extract<55:48>(v3079)
  t378 = extract<47:40>(v3079)
  t379 = extract<39:32>(v3079)
  t380 = extract<31:24>(v3079)
  t381 = extract<23:16>(v3079)
  t382 = extract<15:8>(v3079)
  t383 = extract<63:56>(v3105)
  t384 = extract<55:48>(v3105)
  t385 = extract<47:40>(v3105)
  t386 = extract<39:32>(v3105)
  t387 = extract<31:24>(v3105)
  t388 = extract<23:16>(v3105)
  t389 = extract<15:8>(v3105)
  t390 = extract<63:56>(v3118)
  t391 = extract<55:48>(v3118)
  t392 = extract<47:40>(v3118)
  t393 = extract<39:32>(v3118)
  t394 = extract<31:24>(v3118)
  t395 = extract<23:16>(v3118)
  t396 = extract<15:8>(v3118)
  t397 = extract<63:56>(v3144)
  t398 = extract<55:48>(v3144)
  t399 = extract<47:40>(v3144)
  t400 = extract<39:32>(v3144)
  t401 = extract<31:24>(v3144)
  t402 = extract<23:16>(v3144)
  t403 = extract<15:8>(v3144)
  t404 = extract<63:56>(v3606)
  t405 = extract<55:48>(v3606)
  t406 = extract<47:40>(v3606)
  t407 = extract<39:32>(v3606)
  t408 = extract<31:24>(v3606)
  t409 = extract<23:16>(v3606)
  t410 = extract<15:8>(v3606)
  t411 = extract<31:0>(v4360)
  t412 = (v4362 & 0x3fffff)
  t413 = (extract<31:0>(v4220) + 0x8)
  t414 = (v4373 & 0x3fffff)
  t415 = extract<31:0>(v4392)
  t416 = (v4399 & 0x3fffff)
  t417 = (v4382 - v4365)
  t418 = (extract<31:0>(v4392) + zext<?>(v4412))
  t419 = (v4418 & 0x3fffff)
  t420 = (v4443 - v4402)
  t421 = (extract<31:0>(v4451) + zext<?>(v4460))
  t422 = extract<31:0>(v8198)
  t423 = (v8207 | 0x1ffff)
  t424 = (extract<31:0>(v8198) - v8210)
  t425 = (v8218 + 0x1ffff)
  t426 = extract<63:56>(v8268)
  t427 = extract<55:48>(v8268)
  t428 = extract<47:40>(v8268)
  t429 = extract<39:32>(v8268)
  t430 = extract<31:24>(v8268)
  t431 = extract<23:16>(v8268)
  t432 = extract<15:8>(v8268)
  t433 = extract<63:56>(v8289)
  t434 = extract<55:48>(v8289)
  t435 = extract<47:40>(v8289)
  t436 = extract<39:32>(v8289)
  t437 = extract<31:24>(v8289)
  t438 = extract<23:16>(v8289)
  t439 = extract<15:8>(v8289)
  t440 = (extract<31:0>(v8348) & extract<31:0>(v8346))
  t441 = extract<31:0>(v8346)
  t442 = (v8358 & 0xffffff00)
  t443 = extract<7:0>(v8350)
  t444 = zext<?>(v8369)
  t445 = (v8370 | v8361)
  t446 = extract<63:56>(v8374)
  t447 = extract<55:48>(v8374)
  t448 = extract<47:40>(v8374)
  t449 = extract<39:32>(v8374)
  t450 = extract<31:24>(v8373)
  t451 = extract<23:16>(v8373)
  t452 = extract<15:8>(v8373)
  t453 = extract<63:56>(v8502)
  t454 = extract<55:48>(v8502)
  t455 = extract<47:40>(v8502)
  t456 = extract<39:32>(v8502)
  t457 = extract<31:24>(v8502)
  t458 = extract<23:16>(v8502)
  t459 = extract<15:8>(v8502)
  t460 = extract<63:56>(v8534)
  t461 = extract<55:48>(v8534)
  t462 = extract<47:40>(v8534)
  t463 = extract<39:32>(v8534)
  t464 = extract<31:24>(v8534)
  t465 = extract<23:16>(v8534)
  t466 = extract<15:8>(v8534)
  t467 = extract<63:56>(v8559)
  t468 = extract<55:48>(v8559)
  t469 = extract<47:40>(v8559)
  t470 = extract<39:32>(v8559)
  t471 = extract<31:24>(v8559)
  t472 = extract<23:16>(v8559)
  t473 = extract<15:8>(v8559)
  t474 = extract<63:56>(v8595)
  t475 = extract<55:48>(v8595)
  t476 = extract<47:40>(v8595)
  t477 = extract<39:32>(v8595)
  t478 = extract<31:24>(v8595)
  t479 = extract<23:16>(v8595)
  t480 = extract<15:8>(v8595)
  t481 = extract<63:56>(v8641)
  t482 = extract<55:48>(v8641)
  t483 = extract<47:40>(v8641)
  t484 = extract<39:32>(v8641)
  t485 = extract<31:24>(v8641)
  t486 = extract<23:16>(v8641)
  t487 = extract<15:8>(v8641)
  t488 = extract<63:56>(v8912)
  t489 = extract<55:48>(v8912)
  t490 = extract<47:40>(v8912)
  t491 = extract<39:32>(v8912)
  t492 = extract<31:24>(v8912)
  t493 = extract<23:16>(v8912)
  t494 = extract<15:8>(v8912)
  t495 = extract<63:56>(v9523)
  t496 = extract<55:48>(v9523)
  t497 = extract<47:40>(v9523)
  t498 = extract<39:32>(v9523)
  t499 = extract<31:24>(v9523)
  t500 = extract<23:16>(v9523)
  t501 = extract<15:8>(v9523)
  t502 = extract<63:56>(v9568)
  t503 = extract<55:48>(v9568)
  t504 = extract<47:40>(v9568)
  t505 = extract<39:32>(v9568)
  t506 = extract<31:24>(v9568)
  t507 = extract<23:16>(v9568)
  t508 = extract<15:8>(v9568)
  t509 = extract<63:56>(v9613)
  t510 = extract<55:48>(v9613)
  t511 = extract<47:40>(v9613)
  t512 = extract<39:32>(v9613)
  t513 = extract<31:24>(v9613)
  t514 = extract<23:16>(v9613)
  t515 = extract<15:8>(v9613)
  t516 = extract<63:56>(v10057)
  t517 = extract<55:48>(v10057)
  t518 = extract<47:40>(v10057)
  t519 = extract<39:32>(v10057)
  t520 = concat(v10156, v10157, v10158, v10159, v10160, v10161, v10162, v10163, v10066, v10067, v10068, v10069, v10070, v10071, v10072, v10073)
  t521 = concat(v2415, v2416, v2417, v2418, v2419, v2420, v2421, v2422, v2401, v2402, v2403, v2404, v2405, v2406, v2407, v2408)
  t522 = concat(v2365, v2366, v2367, v2368, v2369, v2370, v2371, v2372, v2346, v2347, v2348, v2349, v2350, v2351, v2352, v2353)
  t523 = concat(v2316, v2317, v2318, v2319, v2320, v2321, v2322, v2323, v9622, v9623, v9624, v9625, v9626, v9627, v9628, v9629)
  t524 = concat(v9577, v9578, v9579, v9580, v9581, v9582, v9583, v9584, v2275, v2276, v2277, v2278, v2279, v2280, v2281, v2282)
  t525 = concat(v9534, v9535, v9536, v9537, v9538, v9539, v9540, v9541, v2146, v2147, v2148, v2149, v2150, v2151, v2152, v2153)
  t526 = extract<63:56>(v10323)
  t527 = extract<55:48>(v10323)
  t528 = extract<47:40>(v10323)
  t529 = extract<39:32>(v10323)
  t530 = extract<31:24>(v10323)
  t531 = extract<23:16>(v10323)
  t532 = extract<15:8>(v10323)
  t533 = extract<63:56>(v11245)
  t534 = extract<55:48>(v11245)
  t535 = extract<47:40>(v11245)
  t536 = extract<39:32>(v11245)
  t537 = extract<31:24>(v11245)
  t538 = extract<23:16>(v11245)
  t539 = extract<15:8>(v11245)
  t540 = (v11470 - 0x5c)
  t541 = extract<31:0>(v11461)
  t542 = (v11485 + zext<?>(v11479))
  t543 = (v11623 - v11630)
  t544 = ((v11638 == 1) ? 0x1 : 0x0)
  t545 = extract<63:56>(v11558)
  t546 = extract<55:48>(v11558)
  t547 = extract<47:40>(v11558)
  t548 = extract<39:32>(v11558)
  t549 = extract<31:24>(v11558)
  t550 = extract<23:16>(v11558)
  t551 = extract<15:8>(v11558)
  t552 = (v11697 - v11715)
  t553 = extract<31:0>(v11734)
  t554 = (v11808 - v11815)
  t555 = ((v11823 == 1) ? 0x1 : 0x0)
  t556 = extract<31:0>(v11827)
  t557 = (((v11730 == 1) ? 0x1 : 0x0) & ((v11638 == 1) ? 0x1 : 0x0))
  t558 = zext<?>(v11836)
  t559 = (v11837 & extract<31:0>(v11827))
  t560 = extract<63:56>(v11921)
  t561 = extract<55:48>(v11921)
  t562 = extract<47:40>(v11921)
  t563 = extract<39:32>(v11921)
  t564 = extract<31:24>(v11921)
  t565 = extract<23:16>(v11921)
  t566 = extract<15:8>(v11921)
  t567 = extract<63:56>(v11934)
  t568 = extract<55:48>(v11934)
  t569 = extract<47:40>(v11934)
  t570 = extract<39:32>(v11934)
  t571 = extract<31:24>(v11934)
  t572 = extract<23:16>(v11934)
  t573 = extract<15:8>(v11934)
  t574 = (v12201 - v11452)
  t575 = (v12216 + zext<?>(v12210))
  t576 = (v12309 - 0x40)
  t577 = (v12324 + zext<?>(v12318))
  t578 = (v12415 - 0x30)
  t579 = (v12430 + zext<?>(v12424))
  t580 = (v12502 - 0x20)
  t581 = (v12517 + zext<?>(v12511))
  t582 = (v12598 - v11452)
  t583 = (extract<31:0>(v11461) + zext<?>(v12611))
  t584 = extract<63:56>(v12652)
  t585 = extract<55:48>(v12652)
  t586 = extract<47:40>(v12652)
  t587 = extract<39:32>(v12652)
  t588 = extract<31:24>(v12652)
  t589 = extract<23:16>(v12652)
  t590 = extract<15:8>(v12652)
  t591 = extract<63:56>(v12718)
  t592 = extract<55:48>(v12718)
  t593 = extract<47:40>(v12718)
  t594 = extract<39:32>(v12718)
  t595 = extract<31:24>(v12718)
  t596 = extract<23:16>(v12718)
  t597 = extract<15:8>(v12718)
  t598 = extract<63:56>(v12680)
  t599 = extract<55:48>(v12680)
  t600 = extract<47:40>(v12680)
  t601 = extract<39:32>(v12680)
  t602 = extract<31:24>(v11840)
  t603 = extract<23:16>(v11840)
  t604 = extract<15:8>(v11840)
  t605 = extract<63:56>((v12718 + v12756))
  t606 = extract<55:48>((v12718 + v12756))
  t607 = extract<47:40>((v12718 + v12756))
  t608 = extract<39:32>((v12718 + v12756))
  t609 = extract<31:24>((v12718 + v12756))
  t610 = extract<23:16>((v12718 + v12756))
  t611 = extract<15:8>((v12718 + v12756))
  t612 = extract<63:56>(v14721)
  t613 = extract<55:48>(v14721)
  t614 = extract<47:40>(v14721)
  t615 = extract<39:32>(v14721)
  t616 = extract<31:24>(v14721)
  t617 = extract<23:16>(v14721)
  t618 = extract<15:8>(v14721)
  t619 = extract<63:56>(v16133)
  t620 = extract<55:48>(v16133)
  t621 = extract<47:40>(v16133)
  t622 = extract<39:32>(v16133)
  t623 = extract<31:24>(v16133)
  t624 = extract<23:16>(v16133)
  t625 = extract<15:8>(v16133)
  t626 = extract<63:56>(v16463)
  t627 = extract<55:48>(v16463)
  t628 = extract<47:40>(v16463)
  t629 = extract<39:32>(v16463)
  t630 = extract<31:24>(v16463)
  t631 = extract<23:16>(v16463)
  t632 = extract<15:8>(v16463)
  t633 = extract<63:56>(v16695)
  t634 = extract<55:48>(v16695)
  t635 = extract<47:40>(v16695)
  t636 = extract<39:32>(v16695)
  t637 = extract<31:24>(v16695)
  t638 = extract<23:16>(v16695)
  t639 = extract<15:8>(v16695)
  t640 = extract<63:56>(v17527)
  t641 = extract<55:48>(v17527)
  t642 = extract<47:40>(v17527)
  t643 = extract<39:32>(v17527)
  t644 = extract<31:24>(v17527)
  t645 = extract<23:16>(v17527)
  t646 = extract<15:8>(v17527)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180857ed2: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x181657fbd: mov rbp, rsp
    rbp = v2770;

    // 0x181657fc7: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2398;

    // 0x181657fcf: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x181657fe4: mov rdx, rbx
    rdx = v2792;

    // 0x181657ff8: mov rdx, r9
    rdx = v2828;

    // 0x18165801e: mov r8, rsi
    r8 = v2873;

    // 0x18165803c: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x18165805e: or rsi, r8
    rsi = v2948;

    // 0x181658061: imul rcx, rsi
    rcx = v2848;

    // 0x18165806b: mov r14, qword ptr [r12 + 8]
    r14 = v2059;

    // 0x181658077: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x181658083: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x18165808f: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x18165809b: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x1816580a7: mov rdx, qword ptr [r12 + 0xa0]
    rdx = v2055;

    // 0x1816580b3: mov r11, qword ptr [r12 + 0xb8]
    r11 = v2054;

    // 0x1816580c2: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2247;

    // 0x1816580dd: mov r15, qword ptr [r12 + 0x120]
    r15 = v2058;

    // 0x1816580ec: mov r8, qword ptr [r12 + 0x138]
    r8 = v2053;

    // 0x1816580fb: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x181658107: mov r13, qword ptr [r12 + 0x178]
    r13 = v2057;

    // 0x181658131: mov rcx, r9
    rcx = v2828;

    // 0x181658144: imul rdx, rsi
    rdx = v3191;

    // 0x181658169: mov rcx, r9
    rcx = v2828;

    // 0x18165817c: imul rdx, rsi
    rdx = v3253;

    // 0x1816581a1: mov rcx, r9
    rcx = v2828;

    // 0x1816581b4: imul rdx, rsi
    rdx = v3315;

    // 0x1816581d9: mov rcx, r9
    rcx = v2828;

    // 0x1816581ec: imul rdx, rsi
    rdx = v3377;

    // 0x181658211: mov rcx, r9
    rcx = v2828;

    // 0x181658224: imul rdx, rsi
    rdx = v3439;

    // 0x181658249: mov rcx, r9
    rcx = v2828;

    // 0x18165825c: imul rdx, rsi
    rdx = v3501;

    // 0x181658281: mov rcx, r9
    rcx = v2828;

    // 0x181658294: imul rdx, rsi
    rdx = v3563;

    // 0x181658298: mov r8, rsi
    r8 = v2961;

    // 0x1816582af: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3079;

    // 0x1816582c4: mov rax, r9
    rax = v2828;

    // 0x1816582f4: imul rdx, r8
    rdx = v3640;

    // 0x181658337: mov r14, rdi
    r14 = v2794;

    // 0x18165833e: mov rsi, r9
    rsi = v2828;

    // 0x18165835e: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3014;

    // 0x18165836b: mov rsi, rdx
    rsi = v3756;

    // 0x181658375: sub rdi, rsi
    rdi = v3797;

    // 0x181658385: sub rdx, rsi
    rdx = v3756;

    // 0x18165838b: add rax, rsi
    rax = v3831;

    // 0x18165838e: mov rdi, qword ptr [rbp - 8]
    rdi = v2905;

    // 0x181658396: sub rdx, r11
    rdx = v3823;

    // 0x181658399: add rax, r11
    rax = v3839;

    // 0x1816583a1: add rax, rdx
    rax = v3861;

    // 0x1816583d2: add rcx, rsi
    rcx = v3918;

    // 0x1816583ed: mov rdi, r14
    rdi = v3740;

    // 0x1816583f3: mov rax, r9
    rax = v2828;

    // 0x18165840d: add r10, rcx
    r10 = v3978;

    // 0x18165841d: mov rax, r9
    rax = v2828;

    // 0x181658437: add r14, rcx
    r14 = v4027;

    // 0x18165844e: mov rax, r9
    rax = v2828;

    // 0x181658468: add r12, rcx
    r12 = v4087;

    // 0x181658478: mov rax, r9
    rax = v2828;

    // 0x181658492: add r13, rcx
    r13 = v4136;

    // 0x1816584a6: mov rax, r9
    rax = v2828;

    // 0x1816584bd: mov rsi, rax
    rsi = v4195;

    // 0x1816584c8: mov r15, qword ptr [rbp - 0xa8]
    r15 = v3001;

    // 0x1816584cf: mov r11, r15
    r11 = v4220;

    // 0x1816584d2: sub r11, rsi
    r11 = v4222;

    // 0x1816584d9: sub r11, rbx
    r11 = t1;

    // 0x1816584dc: sub r11, rdx
    r11 = t2;

    // 0x1816584df: add r11, rcx
    r11 = t3;

    // 0x1816584e2: sub rax, rsi
    rax = v4195;

    // 0x1816584e8: add rdx, rsi
    rdx = v4275;

    // 0x1816584f0: sub rax, r11
    rax = v4267;

    // 0x1816584f3: add rdx, r11
    rdx = v4283;

    // 0x1816584fb: add rdx, rax
    rdx = v4303;

    // 0x18165850b: mov rsi, r9
    rsi = v2828;

    // 0x18165851e: mov r9, rsi
    r9 = v4344;

    // 0x18165852b: mov r8, r15
    r8 = v4220;

    // 0x18165852e: mov edi, r8d
    rdi = t4;

    // 0x181658531: and edi, r11d
    rdi = t5;

    // 0x181658534: add r15d, 8
    r15 = t6;

    // 0x181658538: and r15d, r11d
    r15 = t7;

    // 0x18165853b: mov rax, r8
    rax = v4360;

    // 0x18165853e: shr rax, 0x16
    rax = t8;

    // 0x181658542: mov ebx, eax
    rbx = t9;

    // 0x181658544: and ebx, r11d
    rbx = t10;

    // 0x18165854a: adc eax, 0
    rax = t11;

    // 0x18165854d: mov edi, eax
    rdi = t11;

    // 0x18165854f: shl rax, 0x16
    rax = t12;

    // 0x181658553: or r15, rax
    r15 = t13;

    // 0x181658556: and edi, r11d
    rdi = t14;

    // 0x181658559: shr r8, 0x2c
    r8 = t15;

    // 0x1816585b3: adc r8d, 0
    r8 = t16;

    // 0x1816585c5: shl r8, 0x2c
    r8 = t17;

    // 0x1816585d3: and r15, r10
    r15 = t18;

    // 0x1816585d6: or r15, r8
    r15 = t19;

    // 0x1816585d9: mov rax, qword ptr [rbp - 0x30]
    rax = v2807;

    // 0x1816585dd: sub rax, r9
    rax = v4562;

    // 0x1816585e0: add rax, r15
    rax = t20;

    // 0x1816585e3: sub rax, rcx
    rax = t21;

    // 0x1816585f0: add rax, rdi
    rax = t22;

    // 0x1816585f3: sub rsi, r9
    rsi = v4344;

    // 0x1816585fa: add rcx, r9
    rcx = v4606;

    // 0x181658602: sub rsi, rax
    rsi = v4598;

    // 0x181658605: add rcx, rax
    rcx = v4614;

    // 0x18165860d: add rcx, rsi
    rcx = v4634;

    // 0x181658625: sub r14, r15
    r14 = t23;

    // 0x181658628: mov rax, rdx
    rax = v4537;

    // 0x18165863b: mov rsi, rax
    rsi = v4668;

    // 0x18165863e: mov r9, rax
    r9 = v4668;

    // 0x181658645: mov rcx, rdi
    rcx = v4656;

    // 0x181658673: or r12, rdx
    r12 = v4796;

    // 0x181658679: mov rdx, r9
    rdx = v4706;

    // 0x1816586d0: or r12, rsi
    r12 = v4977;

    // 0x1816586dd: mov rsi, r12
    rsi = v4991;

    // 0x1816586e0: xor rsi, rdx
    rsi = v4998;

    // 0x1816586e7: mov rcx, rsi
    rcx = v5009;

    // 0x1816586ee: mov rax, rsi
    rax = v5009;

    // 0x181658709: mov rsi, r12
    rsi = v4991;

    // 0x18165870c: xor rsi, rdx
    rsi = v5049;

    // 0x181658713: mov rcx, rsi
    rcx = v5060;

    // 0x18165871a: mov rdi, rsi
    rdi = v5060;

    // 0x181658745: mov rdi, r12
    rdi = v4991;

    // 0x181658748: xor rdi, rdx
    rdi = v5116;

    // 0x18165874f: mov rcx, rdi
    rcx = v5127;

    // 0x181658756: mov r8, rdi
    r8 = v5127;

    // 0x181658779: or rcx, rsi
    rcx = v5109;

    // 0x181658789: xor r12, rsi
    r12 = v5199;

    // 0x181658790: mov rcx, r12
    rcx = v5208;

    // 0x181658797: mov rdi, r12
    rdi = v5208;

    // 0x1816587bf: imul rcx, r14
    rcx = v4660;

    // 0x1816587ca: sub rdx, r15
    rdx = t24;

    // 0x1816587cd: lea rax, [rcx + r15]
    rax = t25;

    // 0x1816587d1: sub rdx, rcx
    rdx = t26;

    // 0x1816587d4: imul rdx, qword ptr [rbp - 0x18]
    rdx = v5297;

    // 0x1816587e7: mov r8, qword ptr [rbp - 0x40]
    r8 = v3945;

    // 0x1816587ee: mov r13, qword ptr [rbp - 0x68]
    r13 = v2828;

    // 0x1816587f2: mov rcx, r13
    rcx = v5331;

    // 0x181658805: mov rsi, rcx
    rsi = v5345;

    // 0x181658808: mov r10, qword ptr [rbp - 0x20]
    r10 = v3742;

    // 0x181658810: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3040;

    // 0x181658814: sub rdi, rsi
    rdi = v5361;

    // 0x181658817: mov r12, qword ptr [rbp - 0x28]
    r12 = v2792;

    // 0x18165881b: sub rdi, r12
    rdi = t27;

    // 0x18165881e: sub rdi, rax
    rdi = t28;

    // 0x181658821: add rdi, rdx
    rdi = t29;

    // 0x181658824: sub rcx, rsi
    rcx = v5345;

    // 0x18165882a: add rax, rsi
    rax = v5405;

    // 0x18165882d: mov rsi, qword ptr [rbp - 8]
    rsi = v2905;

    // 0x181658835: sub rcx, rdi
    rcx = v5397;

    // 0x181658838: add rax, rdi
    rax = v5413;

    // 0x18165883b: mov r14, qword ptr [rbp - 0x10]
    r14 = v2873;

    // 0x181658843: add rax, rcx
    rax = v5435;

    // 0x181658861: mov rcx, r13
    rcx = v5331;

    // 0x181658874: mov rdx, rcx
    rdx = v5482;

    // 0x181658888: mov r8, r9
    r8 = v5459;

    // 0x18165888b: mov r10, r9
    r10 = v5459;

    // 0x1816588ac: or rdi, r8
    rdi = v5507;

    // 0x1816588af: mov r8, r10
    r8 = v5516;

    // 0x1816588ca: mov r9, qword ptr [rbp - 0x30]
    r9 = v2807;

    // 0x1816588ce: sub r9, rdx
    r9 = v5616;

    // 0x1816588de: add r9, r8
    r9 = v5642;

    // 0x1816588e1: sub rcx, rdx
    rcx = v5482;

    // 0x1816588e7: add rax, rdx
    rax = v5673;

    // 0x1816588ea: mov rdx, rsi
    rdx = v5421;

    // 0x1816588f1: sub rcx, r9
    rcx = v5665;

    // 0x1816588f4: add rax, r9
    rax = v5681;

    // 0x1816588fb: add rax, rcx
    rax = v5703;

    // 0x181658916: mov rdi, qword ptr [rbp - 0x48]
    rdi = v3131;

    // 0x18165891e: add rax, r13
    rax = v5331;

    // 0x18165892b: mov r15, qword ptr [rbp - 0x40]
    r15 = v3945;

    // 0x18165894a: imul rcx, rax
    rcx = v5764;

    // 0x18165895f: add rsi, rax
    rsi = v5787;

    // 0x181658962: mov r8, rax
    r8 = v5797;

    // 0x181658976: mov rsi, r10
    rsi = v5725;

    // 0x181658979: xor rsi, rax
    rsi = v5830;

    // 0x181658980: mov rcx, rsi
    rcx = v5841;

    // 0x181658987: mov rdx, rsi
    rdx = v5841;

    // 0x18165899b: mov r9, r10
    r9 = v5725;

    // 0x18165899e: mov r11, r10
    r11 = v5725;

    // 0x1816589a1: xor r9, rdi
    r9 = v5870;

    // 0x1816589a8: mov rcx, r9
    rcx = v5883;

    // 0x1816589af: mov r10, r9
    r10 = v5883;

    // 0x1816589e1: mov rsi, r11
    rsi = v5874;

    // 0x1816589e4: xor rsi, rax
    rsi = v5951;

    // 0x1816589eb: mov rcx, rsi
    rcx = v5962;

    // 0x1816589f2: mov r9, rsi
    r9 = v5962;

    // 0x181658a1d: mov r9, r11
    r9 = v5874;

    // 0x181658a24: xor r9, rax
    r9 = v6018;

    // 0x181658a2b: mov rcx, r9
    rcx = v6040;

    // 0x181658a32: mov r10, r9
    r10 = v6040;

    // 0x181658a6f: mov r9, r11
    r9 = v5874;

    // 0x181658a72: xor r9, rsi
    r9 = v6133;

    // 0x181658a79: mov rcx, r9
    rcx = v6144;

    // 0x181658a80: mov r10, r9
    r10 = v6144;

    // 0x181658ab9: mov rsi, r8
    rsi = v5809;

    // 0x181658abc: mov r11, r8
    r11 = v5809;

    // 0x181658abf: xor r11, rdi
    r11 = v6221;

    // 0x181658ac6: mov rcx, r11
    rcx = v6234;

    // 0x181658acd: mov rdx, r11
    rdx = v6234;

    // 0x181658ae1: mov r10, r8
    r10 = v5809;

    // 0x181658ae4: xor r10, r9
    r10 = v6263;

    // 0x181658aeb: mov rcx, r10
    rcx = v6274;

    // 0x181658af2: mov rbx, r10
    rbx = v6274;

    // 0x181658b0d: mov r13, qword ptr [rbp - 0x20]
    r13 = v3742;

    // 0x181658b25: sub r8, r12
    r8 = v6347;

    // 0x181658b56: mov r9, rsi
    r9 = v6223;

    // 0x181658b59: xor r9, rdi
    r9 = v6403;

    // 0x181658b60: mov rcx, r9
    rcx = v6414;

    // 0x181658b67: mov r10, r9
    r10 = v6414;

    // 0x181658b95: mov r10, rsi
    r10 = v6223;

    // 0x181658b9f: xor r10, r9
    r10 = v6473;

    // 0x181658ba6: mov rcx, r10
    rcx = v6495;

    // 0x181658bad: mov r11, r10
    r11 = v6495;

    // 0x181658bde: mov rax, qword ptr [rbp - 0xc0]
    rax = v2988;

    // 0x181658be5: mov r9, rax
    r9 = v6563;

    // 0x181658be8: xor r9, r15
    r9 = t30;

    // 0x181658beb: imul r9, r15
    r9 = t31;

    // 0x181658bef: mov rcx, r9
    rcx = v6574;

    // 0x181658bf2: shr rcx, 0x3c
    rcx = t32;

    // 0x181658bf6: mov r14, r9
    r14 = v6574;

    // 0x181658bf9: shr r14, 0x20
    r14 = t33;

    // 0x181658bfd: shr r14, cl
    r14 = t34;

    // 0x181658c00: xor r14, r9
    r14 = t35;

    // 0x181658c0d: mov r10, rax
    r10 = v6563;

    // 0x181658c10: xor r10, r9
    r10 = t36;

    // 0x181658c13: imul r10, r9
    r10 = t37;

    // 0x181658c17: mov rcx, r10
    rcx = v6621;

    // 0x181658c1a: shr rcx, 0x3c
    rcx = t38;

    // 0x181658c1e: mov r11, r10
    r11 = v6621;

    // 0x181658c21: shr r11, 0x20
    r11 = t39;

    // 0x181658c25: shr r11, cl
    r11 = t40;

    // 0x181658c28: imul r14, r15
    r14 = t41;

    // 0x181658c2c: xor r11, r10
    r11 = t42;

    // 0x181658c2f: imul r11, r9
    r11 = t43;

    // 0x181658c33: xor r14, r11
    r14 = t44;

    // 0x181658c40: mov r10, rax
    r10 = v6563;

    // 0x181658c43: xor r10, r9
    r10 = t45;

    // 0x181658c46: imul r10, r9
    r10 = t46;

    // 0x181658c4a: mov rcx, r10
    rcx = v6683;

    // 0x181658c4d: shr rcx, 0x3c
    rcx = t47;

    // 0x181658c51: mov r15, r10
    r15 = v6683;

    // 0x181658c54: shr r15, 0x20
    r15 = t48;

    // 0x181658c58: shr r15, cl
    r15 = t49;

    // 0x181658c65: xor rcx, r14
    rcx = t50;

    // 0x181658c68: xor r15, r10
    r15 = t51;

    // 0x181658c6b: imul r15, r9
    r15 = t52;

    // 0x181658c6f: xor r15, r11
    r15 = t53;

    // 0x181658c7c: xor r9, r15
    r9 = t54;

    // 0x181658c7f: or r9, rcx
    r9 = t55;

    // 0x181658c8c: xor rax, r10
    rax = t56;

    // 0x181658c8f: imul rax, r10
    rax = t57;

    // 0x181658c93: mov rcx, rax
    rcx = v6764;

    // 0x181658c96: shr rcx, 0x3c
    rcx = t58;

    // 0x181658c9a: mov r15, rax
    r15 = v6764;

    // 0x181658c9d: shr r15, 0x20
    r15 = t59;

    // 0x181658ca1: shr r15, cl
    r15 = t60;

    // 0x181658ca4: xor r15, rax
    r15 = t61;

    // 0x181658ca7: imul r15, r10
    r15 = t62;

    // 0x181658cab: xor r15, r11
    r15 = t63;

    // 0x181658cb8: xor rcx, r15
    rcx = t64;

    // 0x181658cbb: or rcx, r9
    rcx = t65;

    // 0x181658cbe: setne cl
    rcx = t66;

    // 0x181658cc1: mov rax, r13
    rax = v6327;

    // 0x181658cce: mov rax, rdi
    rax = v6559;

    // 0x181658ce1: xor rsi, rdi
    rsi = v6874;

    // 0x181658ce8: mov rcx, rsi
    rcx = v6883;

    // 0x181658cef: mov r10, rsi
    r10 = v6883;

    // 0x181658cf6: shr r10, cl
    r10 = v6898;

    // 0x181658d03: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2918;

    // 0x181658d07: add rcx, r12
    rcx = v6930;

    // 0x181658d0e: add r12, r8
    r12 = v6367;

    // 0x181658d11: sub r10, r12
    r10 = v6923;

    // 0x181658d2b: mov r13, qword ptr [rbp - 0x18]
    r13 = v5874;

    // 0x181658d2f: mov r11, r13
    r11 = v6979;

    // 0x181658d32: xor r11, rdi
    r11 = v6977;

    // 0x181658d39: mov rcx, r11
    rcx = v6990;

    // 0x181658d40: mov r10, r11
    r10 = v6990;

    // 0x181658d54: mov rbx, r13
    rbx = v6979;

    // 0x181658d57: mov r14, r13
    r14 = v6979;

    // 0x181658d5a: xor rbx, r9
    rbx = v7019;

    // 0x181658d61: mov rcx, rbx
    rcx = v7032;

    // 0x181658d68: mov rdx, rbx
    rdx = v7032;

    // 0x181658d9a: mov r10, r13
    r10 = v6979;

    // 0x181658d9d: xor r10, r9
    r10 = v7099;

    // 0x181658da4: mov rcx, r10
    rcx = v7110;

    // 0x181658dab: mov r11, r10
    r11 = v7110;

    // 0x181658dd4: mov r8, qword ptr [rbp - 0x40]
    r8 = v3945;

    // 0x181658ddb: mov rax, qword ptr [rbp - 8]
    rax = v2905;

    // 0x181658de1: add r12, rsi
    r12 = v7166;

    // 0x181658dee: sub r13, r12
    r13 = v7202;

    // 0x181658e0e: mov r9, r14
    r9 = v7023;

    // 0x181658e11: xor r9, rdi
    r9 = v7245;

    // 0x181658e18: mov rcx, r9
    rcx = v7256;

    // 0x181658e1f: mov r10, r9
    r10 = v7256;

    // 0x181658e5e: mov r9, r14
    r9 = v7023;

    // 0x181658e61: xor r9, rdi
    r9 = v7337;

    // 0x181658e68: mov rcx, r9
    rcx = v7348;

    // 0x181658e6f: mov r14, r9
    r14 = v7348;

    // 0x181658e83: mov rcx, r14
    rcx = v7388;

    // 0x181658e86: sub rcx, r12
    rcx = v7395;

    // 0x181658e89: sub rcx, r13
    rcx = v7397;

    // 0x181658ea3: mov r10, qword ptr [rbp - 0x48]
    r10 = v3131;

    // 0x181658ea7: mov r9, r10
    r9 = v7425;

    // 0x181658eaa: xor r9, rdx
    r9 = v7423;

    // 0x181658eb1: mov rcx, r9
    rcx = v7436;

    // 0x181658eb8: mov rdi, r9
    rdi = v7436;

    // 0x181658edf: sub r15, r12
    r15 = v7493;

    // 0x181658ee2: sub r15, rax
    r15 = v7495;

    // 0x181658ef6: mov r11, r10
    r11 = v7425;

    // 0x181658ef9: mov rsi, r10
    rsi = v7425;

    // 0x181658efc: xor r11, r9
    r11 = v7522;

    // 0x181658f03: mov rcx, r11
    rcx = v7535;

    // 0x181658f0a: mov rdx, r11
    rdx = v7535;

    // 0x181658f35: mov r9, r10
    r9 = v7425;

    // 0x181658f38: xor r9, rdi
    r9 = v7591;

    // 0x181658f3f: mov rcx, r9
    rcx = v7602;

    // 0x181658f46: mov rbx, r9
    rbx = v7602;

    // 0x181658f6a: mov r10, qword ptr [rbp - 0x10]
    r10 = v2873;

    // 0x181658f8f: mov r9, rsi
    r9 = v7526;

    // 0x181658f92: xor r9, rdi
    r9 = v7695;

    // 0x181658f99: mov rcx, r9
    rcx = v7706;

    // 0x181658fa0: mov r11, r9
    r11 = v7706;

    // 0x181658fb4: mov rax, qword ptr [rbp - 0x58]
    rax = v5811;

    // 0x181658ff5: xor rsi, rax
    rsi = v7804;

    // 0x181658ffc: mov rcx, rsi
    rcx = v7813;

    // 0x181659003: mov r9, rsi
    r9 = v7813;

    // 0x181659021: mov r10, qword ptr [rbp - 0x40]
    r10 = v3945;

    // 0x18165902c: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2918;

    // 0x181659030: mov rax, rcx
    rax = v7882;

    // 0x18165904a: sub r9, r12
    r9 = v7853;

    // 0x18165904d: sub r9, r13
    r9 = v7923;

    // 0x181659050: sub r9, qword ptr [rbp - 0x88]
    r9 = v7931;

    // 0x181659057: sub r9, r15
    r9 = v7939;

    // 0x181659067: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6367;

    // 0x18165906b: add rdx, qword ptr [rbp - 0x70]
    rdx = v6932;

    // 0x18165906f: add rdx, qword ptr [rbp - 0x20]
    rdx = v7967;

    // 0x181659073: add rdx, qword ptr [rbp - 8]
    rdx = v7975;

    // 0x181659077: add rdx, r15
    rdx = v7983;

    // 0x18165908c: add rdx, rcx
    rdx = v8005;

    // 0x18165909d: mov r8, qword ptr [rbp - 0x90]
    r8 = v6223;

    // 0x1816590a4: mov rsi, r8
    rsi = v8034;

    // 0x1816590a7: xor rsi, rdx
    rsi = v8032;

    // 0x1816590ae: mov rcx, rsi
    rcx = v8045;

    // 0x1816590b5: mov rdi, rsi
    rdi = v8045;

    // 0x1816590cc: xor r8, rsi
    r8 = v8081;

    // 0x1816590d3: mov rcx, r8
    rcx = v8090;

    // 0x1816590da: mov r9, r8
    r9 = v8090;

    // 0x18165910c: mov r13, rdx
    r13 = v8152;

    // 0x181659120: mov r12, r10
    r12 = v7862;

    // 0x181659133: mov rdx, qword ptr [rbp - 0x78]
    rdx = v3040;

    // 0x181659137: mov rcx, rdx
    rcx = v8194;

    // 0x18165913a: shr rcx, 0x2c
    rcx = t67;

    // 0x181659143: mov edi, ecx
    rdi = t68;

    // 0x181659145: or edi, esi
    rdi = t69;

    // 0x181659147: sub ecx, edi
    rcx = t70;

    // 0x181659149: add ecx, esi
    rcx = t71;

    // 0x18165914b: mov r11, qword ptr [rbp - 0x50]
    r11 = v3079;

    // 0x18165914f: sub r11, rdx
    r11 = t72;

    // 0x181659152: mov r10, qword ptr [rbp - 0x68]
    r10 = v6856;

    // 0x18165915a: shl rcx, 0x2c
    rcx = t73;

    // 0x181659168: and rsi, rdx
    rsi = t74;

    // 0x18165916b: lea rdi, [rdx + r11]
    rdi = v8194;

    // 0x181659176: sub rsi, rdi
    rsi = t75;

    // 0x181659179: add rsi, rcx
    rsi = t76;

    // 0x1816591a5: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3144;

    // 0x1816591ac: mov rsi, qword ptr [rbp - 0x60]
    rsi = v3053;

    // 0x1816591b0: and esi, edx
    rsi = t77;

    // 0x1816591b2: mov ecx, edx
    rcx = t78;

    // 0x1816591b4: and ecx, 0xffffff00
    rcx = t79;

    // 0x1816591ba: movzx r8d, sil
    r8 = t80;

    // 0x1816591be: or r8d, ecx
    r8 = t81;

    // 0x1816591c8: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5874;

    // 0x1816591cc: sub rax, rsi
    rax = v7884;

    // 0x1816591dc: mov rdi, qword ptr [rbp - 0x98]
    rdi = v6329;

    // 0x1816591ee: add rsi, rcx
    rsi = v8414;

    // 0x1816591f1: sub rax, rcx
    rax = v8394;

    // 0x181659204: mov r9, qword ptr [rbp - 0xb8]
    r9 = v7319;

    // 0x18165920f: add rcx, rsi
    rcx = v8429;

    // 0x18165921b: mov rsi, rbx
    rsi = v8003;

    // 0x18165922b: imul rax, rdx
    rax = t82;

    // 0x181659236: mov r14, rdx
    r14 = v8346;

    // 0x181659239: mov rax, r10
    rax = v8246;

    // 0x18165923c: mov rdx, rdi
    rdx = v8412;

    // 0x18165923f: or rax, rdi
    rax = v8412;

    // 0x181659242: mov rbx, rax
    rbx = v8523;

    // 0x181659245: mov rax, qword ptr [rbp - 0xb0]
    rax = v3105;

    // 0x18165924c: xor r13, rax
    r13 = t83;

    // 0x181659256: xor r15, rax
    r15 = t84;

    // 0x181659259: sub rax, qword ptr [rbp - 0xd0]
    rax = v8532;

    // 0x181659272: mov rax, qword ptr [rbp - 0x48]
    rax = v3131;

    // 0x181659276: sub rax, r8
    rax = t85;

    // 0x181659287: add rdi, rax
    rdi = t86;

    // 0x18165928a: mov rax, rdx
    rax = v8521;

    // 0x181659298: sub r14, qword ptr [rbp - 0xd8]
    r14 = v8517;

    // 0x1816592d8: add rdx, rax
    rdx = v8707;

    // 0x1816592e6: mov rsi, r10
    rsi = v8246;

    // 0x1816592e9: sub rax, rdx
    rax = v8703;

    // 0x1816592f6: add rcx, rax
    rcx = v8742;

    // 0x1816592f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7212;

    // 0x181659308: sub rax, rcx
    rax = v8734;

    // 0x181659315: add rcx, rax
    rcx = v8777;

    // 0x181659318: mov rdi, r9
    rdi = v8463;

    // 0x181659326: sub rax, rcx
    rax = v8769;

    // 0x181659333: add rcx, rax
    rcx = v8812;

    // 0x181659336: mov r10, qword ptr [rbp - 0x170]
    r10 = v7669;

    // 0x181659348: sub rax, rcx
    rax = v8804;

    // 0x181659355: add rcx, rax
    rcx = v8847;

    // 0x18165935c: mov r9, r13
    r9 = v8534;

    // 0x18165935f: mov rax, qword ptr [rbp - 0xe8]
    rax = v3027;

    // 0x181659366: sub r9, rax
    r9 = t87;

    // 0x181659376: mov r8, qword ptr [rbp - 0x78]
    r8 = v3040;

    // 0x18165937a: mov rsi, r8
    rsi = v8901;

    // 0x18165937d: shr rsi, cl
    rsi = t88;

    // 0x181659380: lea r14, [rax + r9]
    r14 = v8870;

    // 0x18165938b: sub rsi, r14
    rsi = t89;

    // 0x18165938e: mov rax, rdx
    rax = v8752;

    // 0x181659395: add r9, rsi
    r9 = v8935;

    // 0x18165939b: mov rcx, rdi
    rcx = v8787;

    // 0x18165939e: mov rdx, rdi
    rdx = v8787;

    // 0x1816593ac: sub r15, r14
    r15 = t90;

    // 0x1816593af: sub r15, rsi
    r15 = v8974;

    // 0x1816593b2: sub r15, rdx
    r15 = v8982;

    // 0x1816593b9: sub r9, rdx
    r9 = v8947;

    // 0x1816593bc: sub r9, r15
    r9 = v9002;

    // 0x1816593bf: mov r13, qword ptr [rbp - 0x58]
    r13 = v7786;

    // 0x1816593c7: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8289;

    // 0x1816593d3: mov r14, qword ptr [rbp - 0x20]
    r14 = v8327;

    // 0x1816593d7: mov r12, r14
    r12 = v9041;

    // 0x1816593da: sub r12, r8
    r12 = t91;

    // 0x1816593dd: sub r12, rdx
    r12 = v9045;

    // 0x1816593e0: sub r12, r11
    r12 = v9053;

    // 0x1816593ea: mov rax, rcx
    rax = v8955;

    // 0x1816593ed: mov r8, rcx
    r8 = v8955;

    // 0x1816593fb: sub r12, rax
    r12 = v9061;

    // 0x181659402: mov rdx, r10
    rdx = v8822;

    // 0x181659405: sub rdi, rax
    rdi = v9071;

    // 0x181659408: sub rdi, r12
    rdi = v9112;

    // 0x18165940f: mov r11, r13
    r11 = v9018;

    // 0x181659412: mov rax, qword ptr [rbp - 0x50]
    rax = v3079;

    // 0x181659416: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4468;

    // 0x18165941d: sub rax, rcx
    rax = v9134;

    // 0x181659420: mov r10, rbx
    r10 = v8530;

    // 0x18165942a: mov r13, rbx
    r13 = v8530;

    // 0x18165942d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7212;

    // 0x181659431: or r13, rbx
    r13 = v9161;

    // 0x181659434: or r13, r8
    r13 = v9081;

    // 0x18165943b: sub r14, rcx
    r14 = v9041;

    // 0x18165943e: sub r14, r13
    r14 = v9181;

    // 0x181659449: sub rax, r13
    rax = v9138;

    // 0x18165944c: sub rax, r14
    rax = v9212;

    // 0x181659461: sub r14, qword ptr [rbp - 0x60]
    r14 = v9243;

    // 0x181659469: mov rax, qword ptr [rbp - 0x10]
    rax = v7904;

    // 0x181659475: mov rax, qword ptr [rbp - 8]
    rax = v8849;

    // 0x181659481: or r11, rdx
    r11 = v9110;

    // 0x181659484: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2988;

    // 0x18165948b: mov r8, qword ptr [rbp - 0x190]
    r8 = v4498;

    // 0x181659492: sub rdx, r8
    rdx = v9298;

    // 0x181659495: mov rcx, rdx
    rcx = v9302;

    // 0x18165949c: mov rax, qword ptr [rbp - 0xa8]
    rax = v3001;

    // 0x1816594a3: sub rax, r8
    rax = v9316;

    // 0x1816594a6: add r8, rcx
    r8 = v9312;

    // 0x1816594a9: sub rax, rcx
    rax = v9318;

    // 0x1816594ac: sub rdx, rcx
    rdx = v9302;

    // 0x1816594b3: add r8, rax
    r8 = v9350;

    // 0x1816594b6: sub rdx, rax
    rdx = v9342;

    // 0x1816594c3: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3945;

    // 0x1816594d2: or rcx, qword ptr [rbp - 0x1a8]
    rcx = v2948;

    // 0x1816594d9: or rcx, r11
    rcx = v9392;

    // 0x1816594dc: mov rax, qword ptr [rbp - 0x18]
    rax = v8521;

    // 0x1816594e0: or rax, rbx
    rax = v9161;

    // 0x1816594e3: or rax, r11
    rax = v9291;

    // 0x1816594ea: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7319;

    // 0x1816594f1: or r11, rbx
    r11 = v9433;

    // 0x1816594f8: add rdx, r8
    rdx = v9354;

    // 0x1816594fb: mov r8, qword ptr [rbp - 0x198]
    r8 = v2673;

    // 0x181659502: mov rax, qword ptr [rbp - 0x30]
    rax = v8013;

    // 0x18165950d: mov rdx, r8
    rdx = v9454;

    // 0x181659510: mov rax, qword ptr [rbp - 0xa8]
    rax = v3001;

    // 0x181659517: sub rax, r10
    rax = t92;

    // 0x181659524: add r8, rax
    r8 = t93;

    // 0x181659527: or rcx, rbx
    rcx = v9399;

    // 0x18165952a: imul rcx, r8
    rcx = v9494;

    // 0x18165953b: add r8, rcx
    r8 = t94;

    // 0x18165953e: mov rcx, rdx
    rcx = v9480;

    // 0x181659545: add rsi, qword ptr [rbp - 0x110]
    rsi = v8912;

    // 0x18165954c: add rsi, qword ptr [rbp - 0x108]
    rsi = v9544;

    // 0x181659553: add rsi, r15
    rsi = v9552;

    // 0x181659556: add rsi, r9
    rsi = v9560;

    // 0x18165955d: mov rax, qword ptr [rbp - 0x38]
    rax = v9026;

    // 0x181659561: add rax, qword ptr [rbp - 0x148]
    rax = v8268;

    // 0x181659568: add rax, qword ptr [rbp - 0x100]
    rax = v9589;

    // 0x18165956f: add rax, r12
    rax = v9597;

    // 0x181659572: add rax, rdi
    rax = v9605;

    // 0x18165957c: mov rdi, qword ptr [rbp - 0x18]
    rdi = v9415;

    // 0x181659580: mov r8, qword ptr [rbp - 0x68]
    r8 = v6856;

    // 0x181659584: or rdi, r8
    rdi = v9634;

    // 0x181659587: or rdi, rbx
    rdi = v9433;

    // 0x18165958a: mov rax, qword ptr [rbp - 0x1a0]
    rax = v3066;

    // 0x181659591: mov rdx, qword ptr [rbp - 0x178]
    rdx = v5459;

    // 0x181659598: sub rax, rdx
    rax = v9650;

    // 0x18165959f: add rax, rdx
    rax = v9652;

    // 0x1816595a9: mov rax, qword ptr [rbp - 0xc8]
    rax = v4468;

    // 0x1816595b0: add rax, r13
    rax = v9177;

    // 0x1816595b3: add rax, qword ptr [rbp - 0x20]
    rax = v9197;

    // 0x1816595b7: mov rdx, qword ptr [rbp - 0x50]
    rdx = v9228;

    // 0x1816595bb: add rdx, rax
    rdx = v9695;

    // 0x1816595c5: mov r12, rcx
    r12 = v9531;

    // 0x1816595c8: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v3092;

    // 0x1816595cf: mov rax, qword ptr [rbp - 0x180]
    rax = v4706;

    // 0x1816595d6: sub rdx, rax
    rdx = v9726;

    // 0x1816595d9: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v8530;

    // 0x1816595e4: mov rcx, qword ptr [rbp - 0x78]
    rcx = v3040;

    // 0x1816595e8: sub rcx, rax
    rcx = v9744;

    // 0x1816595eb: add rax, rsi
    rax = v9740;

    // 0x1816595ee: sub rcx, rsi
    rcx = v9746;

    // 0x1816595f1: sub rdx, rsi
    rdx = v9730;

    // 0x1816595f4: mov r9, qword ptr [rbp - 0x28]
    r9 = v7212;

    // 0x1816595fc: add rax, rcx
    rax = v9780;

    // 0x1816595ff: sub rdx, rcx
    rdx = v9770;

    // 0x181659606: add rdx, rax
    rdx = v9784;

    // 0x181659611: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v4513;

    // 0x181659618: mov rsi, qword ptr [rbp - 0x120]
    rsi = v8578;

    // 0x18165961f: add rcx, rsi
    rcx = v9825;

    // 0x181659622: mov r10, qword ptr [rbp - 0x118]
    r10 = v8534;

    // 0x181659629: sub r10, rcx
    r10 = v9835;

    // 0x181659630: mov rax, qword ptr [rbp - 0xe8]
    rax = v3027;

    // 0x181659637: sub rax, rcx
    rax = v9849;

    // 0x18165963a: add rcx, r10
    rcx = v9845;

    // 0x18165963d: sub rax, r10
    rax = v9851;

    // 0x181659640: add r10, rsi
    r10 = v9825;

    // 0x181659643: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8559;

    // 0x18165964a: sub rsi, r10
    rsi = v9883;

    // 0x181659651: add rcx, rax
    rcx = v9893;

    // 0x181659654: sub rsi, rax
    rsi = v9885;

    // 0x18165965b: add rsi, rcx
    rsi = v9897;

    // 0x181659666: mov rax, qword ptr [rbp - 0x1b0]
    rax = v3118;

    // 0x18165966d: mov rcx, qword ptr [rbp - 0x188]
    rcx = v4656;

    // 0x181659674: sub rax, rcx
    rax = v9936;

    // 0x18165967b: add rax, rcx
    rax = v9938;

    // 0x181659686: mov rcx, qword ptr [rbp - 0x140]
    rcx = v8152;

    // 0x18165968d: mov rsi, qword ptr [rbp - 0x130]
    rsi = v8374;

    // 0x181659694: sub rcx, rsi
    rcx = t95;

    // 0x181659697: mov rax, qword ptr [rbp - 0x128]
    rax = v8626;

    // 0x18165969e: sub rcx, rax
    rcx = v9975;

    // 0x1816596a5: add rcx, rax
    rcx = v9983;

    // 0x1816596a8: add rsi, rcx
    rsi = v9973;

    // 0x1816596ab: mov rax, qword ptr [rbp - 0x48]
    rax = v8595;

    // 0x1816596af: sub rax, rcx
    rax = v10013;

    // 0x1816596b2: mov rcx, qword ptr [rbp - 0x90]
    rcx = v8392;

    // 0x1816596b9: sub rcx, rsi
    rcx = t96;

    // 0x1816596c0: add rsi, rcx
    rsi = v10005;

    // 0x1816596c3: sub rax, rcx
    rax = v10015;

    // 0x1816596ca: add rax, rsi
    rax = v10037;

    // 0x1816596d5: mov rax, qword ptr [rbp - 0xd8]
    rax = v4483;

    // 0x1816596dc: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8502;

    // 0x1816596e3: sub rsi, rax
    rsi = v10078;

    // 0x1816596e6: mov rdi, qword ptr [rbp - 0x150]
    rdi = v8660;

    // 0x1816596ed: sub rsi, rdi
    rsi = v10080;

    // 0x1816596f4: or r11, r9
    r11 = v9778;

    // 0x1816596f7: add rax, rdi
    rax = v10088;

    // 0x1816596fa: mov rcx, qword ptr [rbp - 0x160]
    rcx = v8641;

    // 0x181659701: sub rcx, rdi
    rcx = v10117;

    // 0x181659704: add rax, rsi
    rax = v10098;

    // 0x181659707: sub rcx, rsi
    rcx = v10119;

    // 0x18165970e: add rcx, rax
    rcx = v10127;

    // 0x181659719: add r14, qword ptr [rbp - 0x60]
    r14 = v8469;

    // 0x181659733: add rax, qword ptr [rbp - 0x10]
    rax = v10187;

    // 0x181659749: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v3014;

    // 0x18165975f: mov rax, qword ptr [rbp - 0xa0]
    rax = v8675;

    // 0x181659766: add rax, rcx
    rax = v10216;

    // 0x181659769: add rax, qword ptr [rbp - 0x98]
    rax = v10247;

    // 0x181659770: add rax, qword ptr [rbp - 0x168]
    rax = v10255;

    // 0x181659777: add rax, qword ptr [rbp - 0x158]
    rax = v10263;

    // 0x18165977e: add rax, qword ptr [rbp - 0x138]
    rax = v10271;

    // 0x181659785: add rax, qword ptr [rbp - 8]
    rax = v10279;

    // 0x181659789: mov rcx, rax
    rcx = v10287;

    // 0x1816597a4: pop rbp
    rbp = v2057;

    // 0x180390c37: mov rax, qword ptr [r12 + 0x1a0]
    rax = v10195;

    // 0x180390c3f: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v10226;

    // 0x180390c4e: mov rsp, r12
    rsp = v9724;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t97;
    zmm0 = t98;
    zmm0 = t99;
    zmm0 = t100;
    zmm0 = t101;
    zmm0 = t102;

    // 0x180390c85: mov r12, rsp
    r12 = v11131;

    // 0x180b1757d: mov rbp, rsp
    rbp = v11223;

    // 0x180b17587: mov r8, qword ptr [r12 + 0xa0]
    r8 = v2055;

    // 0x180b17593: mov rdi, qword ptr [r12 + 0x170]
    rdi = t103;

    // 0x180b1759b: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v11184;

    // 0x180b17636: sub rsi, r8
    rsi = t104;

    // 0x180b17639: imul rsi, rcx
    rsi = v11434;

    // 0x180b17647: mov rdx, rdi
    rdx = v11258;

    // 0x180b1764a: mov r13, rdi
    r13 = v11258;

    // 0x180b1764d: and r13, rax
    r13 = t105;

    // 0x180b17650: mov rbx, rdi
    rbx = v11258;

    // 0x180b17653: shr rbx, 0x29
    rbx = t106;

    // 0x180b17657: lea r8, [rdi + 0x5c]
    r8 = t107;

    // 0x180b1765b: and r8, rax
    r8 = t108;

    // 0x180b17662: mov edi, ebx
    rdi = t109;

    // 0x180b17664: adc edi, 0
    rdi = t110;

    // 0x180b17667: shl rdi, 0x29
    rdi = t111;

    // 0x180b17675: mov r10, rdx
    r10 = v11448;

    // 0x180b17678: xor r10, r9
    r10 = t112;

    // 0x180b1767b: imul r10, r9
    r10 = t113;

    // 0x180b1767f: mov rcx, r10
    rcx = v11515;

    // 0x180b17682: shr rcx, 0x3c
    rcx = t114;

    // 0x180b17686: mov rax, r10
    rax = v11515;

    // 0x180b17689: shr rax, 0x20
    rax = t115;

    // 0x180b1768d: shr rax, cl
    rax = t116;

    // 0x180b17690: or rdi, r8
    rdi = t117;

    // 0x180b17693: xor rax, r10
    rax = t118;

    // 0x180b17696: imul rax, r9
    rax = t119;

    // 0x180b176a4: mov r9, rdx
    r9 = v11448;

    // 0x180b176a7: xor r9, r8
    r9 = t120;

    // 0x180b176aa: imul r9, r8
    r9 = t121;

    // 0x180b176ae: mov rcx, r9
    rcx = v11573;

    // 0x180b176b1: shr rcx, 0x3c
    rcx = t122;

    // 0x180b176b5: mov r10, r9
    r10 = v11573;

    // 0x180b176b8: shr r10, 0x20
    r10 = t123;

    // 0x180b176bc: shr r10, cl
    r10 = t124;

    // 0x180b176bf: xor r10, r9
    r10 = t125;

    // 0x180b176c2: imul r10, r8
    r10 = t126;

    // 0x180b176cd: sub r8, rdi
    r8 = t127;

    // 0x180b176d0: xor r10, rax
    r10 = t128;

    // 0x180b176e0: sete r14b
    r14 = t129;

    // 0x180b176f2: mov r10, rdx
    r10 = v11448;

    // 0x180b176f5: xor r10, r9
    r10 = t130;

    // 0x180b176f8: imul r10, r9
    r10 = t131;

    // 0x180b176fc: mov rcx, r10
    rcx = v11657;

    // 0x180b176ff: shr rcx, 0x3c
    rcx = t132;

    // 0x180b17703: mov r11, r10
    r11 = v11657;

    // 0x180b17706: shr r11, 0x20
    r11 = t133;

    // 0x180b1770a: shr r11, cl
    r11 = t134;

    // 0x180b1770d: xor r11, r10
    r11 = t135;

    // 0x180b17710: imul r11, r9
    r11 = t136;

    // 0x180b17714: xor r11, rax
    r11 = t137;

    // 0x180b1772b: sete r9b
    r9 = t138;

    // 0x180b1772f: mov r15, r9
    r15 = v11732;

    // 0x180b17743: mov r10, rdx
    r10 = v11448;

    // 0x180b17746: xor r10, r9
    r10 = t139;

    // 0x180b17749: imul r10, r9
    r10 = t140;

    // 0x180b1774d: mov rcx, r10
    rcx = v11758;

    // 0x180b17750: shr rcx, 0x3c
    rcx = t141;

    // 0x180b17754: mov r11, r10
    r11 = v11758;

    // 0x180b17757: shr r11, 0x20
    r11 = t142;

    // 0x180b1775b: shr r11, cl
    r11 = t143;

    // 0x180b1775e: xor r11, r10
    r11 = t144;

    // 0x180b17761: imul r11, r9
    r11 = t145;

    // 0x180b17765: mov ecx, r15d
    rcx = t146;

    // 0x180b17768: and cl, r14b
    rcx = t147;

    // 0x180b1776b: xor r11, rax
    r11 = t148;

    // 0x180b17781: sete r9b
    r9 = t149;

    // 0x180b1778c: movzx ecx, cl
    rcx = t150;

    // 0x180b1778f: and ecx, r9d
    rcx = t151;

    // 0x180b17792: imul r8, rcx
    r8 = t152;

    // 0x180b17796: mov r14, rcx
    r14 = v11841;

    // 0x180b177a0: mov r9, r11
    r9 = v11854;

    // 0x180b177a3: sub r9, rdi
    r9 = t153;

    // 0x180b177a6: add rdi, r8
    rdi = t154;

    // 0x180b177a9: sub r9, r8
    r9 = t155;

    // 0x180b177ac: mov rcx, qword ptr [r12]
    rcx = v11163;

    // 0x180b177cc: mov rcx, qword ptr [r12 + 0x78]
    rcx = v9568;

    // 0x180b177d8: mov rcx, qword ptr [r12 + 0x80]
    rcx = v9613;

    // 0x180b1787d: mov rax, qword ptr [rbp - 0x78]
    rax = v11245;

    // 0x180b17889: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11364;

    // 0x180b17890: or rcx, qword ptr [rbp - 0x38]
    rcx = v12092;

    // 0x180b17894: imul r9, rcx
    r9 = v11874;

    // 0x180b178e2: lea rsi, [rdx + 0x50]
    rsi = t156;

    // 0x180b178f0: and rsi, r10
    rsi = t157;

    // 0x180b178f6: mov edi, ebx
    rdi = t158;

    // 0x180b178f8: adc edi, 0
    rdi = t159;

    // 0x180b178fb: shl rdi, 0x29
    rdi = t160;

    // 0x180b178ff: or rdi, rsi
    rdi = t161;

    // 0x180b17909: mov rsi, r15
    rsi = v12242;

    // 0x180b1790c: sub rsi, rdi
    rsi = t162;

    // 0x180b1790f: imul rsi, r14
    rsi = t163;

    // 0x180b17913: mov r8, r11
    r8 = v11854;

    // 0x180b17916: sub r8, rdi
    r8 = t164;

    // 0x180b17919: add rdi, rsi
    rdi = t165;

    // 0x180b1791c: sub r8, rsi
    r8 = t166;

    // 0x180b1791f: imul r8, rcx
    r8 = v12276;

    // 0x180b17929: lea rsi, [rdx + 0x40]
    rsi = t167;

    // 0x180b1792d: and rsi, r10
    rsi = t168;

    // 0x180b17934: mov edi, ebx
    rdi = t169;

    // 0x180b17936: adc edi, 0
    rdi = t170;

    // 0x180b17939: shl rdi, 0x29
    rdi = t171;

    // 0x180b1793d: or rdi, rsi
    rdi = t172;

    // 0x180b17940: mov rsi, r15
    rsi = v12242;

    // 0x180b17943: sub rsi, rdi
    rsi = t173;

    // 0x180b17946: imul rsi, r14
    rsi = t174;

    // 0x180b1794a: mov r8, r11
    r8 = v11854;

    // 0x180b1794d: sub r8, rdi
    r8 = t175;

    // 0x180b17950: add rdi, rsi
    rdi = t176;

    // 0x180b17953: sub r8, rsi
    r8 = t177;

    // 0x180b17956: imul r8, rcx
    r8 = v12382;

    // 0x180b17960: lea rsi, [rdx + 0x30]
    rsi = t178;

    // 0x180b17964: and rsi, r10
    rsi = t179;

    // 0x180b1796b: mov edi, ebx
    rdi = t180;

    // 0x180b1796d: adc edi, 0
    rdi = t181;

    // 0x180b17970: shl rdi, 0x29
    rdi = t182;

    // 0x180b17974: or rdi, rsi
    rdi = t183;

    // 0x180b17977: mov rsi, r15
    rsi = v12242;

    // 0x180b1797a: sub rsi, rdi
    rsi = t184;

    // 0x180b1797d: imul rsi, r14
    rsi = t185;

    // 0x180b17981: mov r8, r11
    r8 = v11854;

    // 0x180b17984: sub r8, rdi
    r8 = t186;

    // 0x180b17987: add rdi, rsi
    rdi = t187;

    // 0x180b1798a: sub r8, rsi
    r8 = t188;

    // 0x180b1798d: imul r8, rcx
    r8 = v12488;

    // 0x180b17991: lea rsi, [rdx + 0x20]
    rsi = t189;

    // 0x180b17995: and rsi, r10
    rsi = t190;

    // 0x180b1799c: mov r9d, ebx
    r9 = t191;

    // 0x180b1799f: adc r9d, 0
    r9 = t192;

    // 0x180b179a9: shl r9, 0x29
    r9 = t193;

    // 0x180b179ad: or r9, rsi
    r9 = t194;

    // 0x180b179b0: mov rsi, r15
    rsi = v12242;

    // 0x180b179b3: sub rsi, r9
    rsi = t195;

    // 0x180b179b6: imul rsi, r14
    rsi = t196;

    // 0x180b179ba: mov rdi, r11
    rdi = v11854;

    // 0x180b179bd: sub rdi, r9
    rdi = t197;

    // 0x180b179c0: lea r8, [rsi + r9]
    r8 = t198;

    // 0x180b179c4: sub rdi, rsi
    rdi = t199;

    // 0x180b179c7: lea rsi, [rdx + 0x10]
    rsi = t200;

    // 0x180b179cb: and rsi, r10
    rsi = t201;

    // 0x180b179ce: imul rdi, rcx
    rdi = v12588;

    // 0x180b179d5: adc ebx, 0
    rbx = t202;

    // 0x180b179de: shl rbx, 0x29
    rbx = t203;

    // 0x180b179e2: or rbx, rsi
    rbx = t204;

    // 0x180b179e9: mov r13, r15
    r13 = v12242;

    // 0x180b179ec: sub r13, rbx
    r13 = t205;

    // 0x180b179ef: mov rsi, r14
    rsi = v11852;

    // 0x180b179f2: imul r13, r14
    r13 = t206;

    // 0x180b179f6: mov r14, r11
    r14 = v11854;

    // 0x180b179f9: sub r14, rbx
    r14 = t207;

    // 0x180b179fc: sub r14, r13
    r14 = t208;

    // 0x180b179ff: imul r14, rcx
    r14 = v12696;

    // 0x180b17a03: mov r8, r15
    r8 = v12242;

    // 0x180b17a06: sub r8, rdx
    r8 = t209;

    // 0x180b17a09: imul r8, rsi
    r8 = t210;

    // 0x180b17a11: mov r9, rsi
    r9 = v12680;

    // 0x180b17a18: mov r15, r11
    r15 = v11854;

    // 0x180b17a1b: sub r15, rdx
    r15 = t211;

    // 0x180b17a1e: mov r10, rdx
    r10 = v11448;

    // 0x180b17a25: sub r15, r8
    r15 = t212;

    // 0x180b17a28: imul r15, rcx
    r15 = v12769;

    // 0x180b17a36: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11260;

    // 0x180b17a3d: add rax, qword ptr [rbp - 0xd0]
    rax = v12785;

    // 0x180b17a61: mov r8, qword ptr [rbp - 0xe0]
    r8 = v11960;

    // 0x180b17a86: mov rsi, r8
    rsi = v12827;

    // 0x180b17a8f: mov r8, qword ptr [rbp - 0x18]
    r8 = v11419;

    // 0x180b17a93: imul r8, rcx
    r8 = v12810;

    // 0x180b17aa7: imul rdi, r9
    rdi = t213;

    // 0x180b17aab: add rdx, rdi
    rdx = t214;

    // 0x180b17ab9: sub rcx, rdx
    rcx = v12919;

    // 0x180b17abc: add r8, rdx
    r8 = v12927;

    // 0x180b17ac4: add r8, rcx
    r8 = v12947;

    // 0x180b17acb: mov rdx, qword ptr [rbp - 0x28]
    rdx = v12079;

    // 0x180b17acf: mov rcx, rdx
    rcx = v12978;

    // 0x180b17ae0: mov r9, rdx
    r9 = v12978;

    // 0x180b17ae6: mov rbx, rcx
    rbx = v12982;

    // 0x180b17b29: mov rdi, rax
    rdi = v13083;

    // 0x180b17b2c: mov rcx, rdx
    rcx = v13084;

    // 0x180b17b2f: mov r10, rdx
    r10 = v13084;

    // 0x180b17b3e: mov rsi, r8
    rsi = v13101;

    // 0x180b17b45: mov rax, r9
    rax = v12993;

    // 0x180b17b4b: mov r12, r8
    r12 = v13101;

    // 0x180b17b56: add r8, rax
    r8 = v13116;

    // 0x180b17b66: mov rax, r9
    rax = v13155;

    // 0x180b17b69: sbb rax, rdx
    rax = v13170;

    // 0x180b17b6c: mov rax, qword ptr [rbp - 0x58]
    rax = v12652;

    // 0x180b17b70: lea rdx, [r13 + rax]
    rdx = t215;

    // 0x180b17b75: setb al
    rax = t216;

    // 0x180b17b81: add rdi, r8
    rdi = v13137;

    // 0x180b17b9b: add rsi, qword ptr [rbp - 0x50]
    rsi = v13055;

    // 0x180b17b9f: add rsi, r11
    rsi = v13020;

    // 0x180b17ba2: add rsi, rdx
    rsi = v13237;

    // 0x180b17ba5: add rsi, r10
    rsi = v13094;

    // 0x180b17bae: mov rdx, rcx
    rdx = v13273;

    // 0x180b17bb1: sbb rdx, r9
    rdx = v13288;

    // 0x180b17bb4: mov rdx, qword ptr [rbp - 0x20]
    rdx = t217;

    // 0x180b17bd6: mov r15, qword ptr [rbp - 0x10]
    r15 = v11260;

    // 0x180b17c05: or rax, rcx
    rax = v13386;

    // 0x180b17c08: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11448;

    // 0x180b17c0c: sub rdx, rax
    rdx = v13430;

    // 0x180b17c14: add rdx, rax
    rdx = v13423;

    // 0x180b17c24: mov rcx, qword ptr [rbp - 0x90]
    rcx = v11986;

    // 0x180b17c4f: mov r14, qword ptr [rbp - 0x28]
    r14 = v12079;

    // 0x180b17c53: mov r8, r14
    r8 = v13493;

    // 0x180b17c56: xor r8, rsi
    r8 = v13491;

    // 0x180b17c5d: mov rcx, r8
    rcx = v13504;

    // 0x180b17c64: mov rdi, r8
    rdi = v13504;

    // 0x180b17c7b: mov r10, r14
    r10 = v13493;

    // 0x180b17c7e: xor r10, r9
    r10 = v13540;

    // 0x180b17c85: mov rcx, r10
    rcx = v13551;

    // 0x180b17c8c: mov r8, r10
    r8 = v13551;

    // 0x180b17cae: mov r10, r14
    r10 = v13493;

    // 0x180b17cb1: xor r10, r9
    r10 = v13602;

    // 0x180b17cb8: mov rcx, r10
    rcx = v13613;

    // 0x180b17cbf: mov r11, r10
    r11 = v13613;

    // 0x180b17cf7: mov r10, r14
    r10 = v13493;

    // 0x180b17cfa: xor r10, r9
    r10 = v13679;

    // 0x180b17d01: mov rcx, r10
    rcx = v13690;

    // 0x180b17d08: mov r11, r10
    r11 = v13690;

    // 0x180b17d40: mov r10, r14
    r10 = v13493;

    // 0x180b17d43: xor r10, r8
    r10 = v13766;

    // 0x180b17d4a: mov rcx, r10
    rcx = v13777;

    // 0x180b17d51: mov r9, r10
    r9 = v13777;

    // 0x180b17d7c: mov r14, rcx
    r14 = v13838;

    // 0x180b17d8d: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v12012;

    // 0x180b17d94: mov r9, rbx
    r9 = v13860;

    // 0x180b17d97: xor r9, rdi
    r9 = v13858;

    // 0x180b17d9e: mov rcx, r9
    rcx = v13871;

    // 0x180b17da5: mov r8, r9
    r8 = v13871;

    // 0x180b17dac: shr r8, cl
    r8 = v13886;

    // 0x180b17dbc: mov r11, rbx
    r11 = v13860;

    // 0x180b17dbf: xor r11, r10
    r11 = v13907;

    // 0x180b17dc6: mov rcx, r11
    rcx = v13918;

    // 0x180b17dcd: mov r9, r11
    r9 = v13918;

    // 0x180b17def: mov r10, rbx
    r10 = v13860;

    // 0x180b17df2: mov r13, rbx
    r13 = v13860;

    // 0x180b17df5: xor r10, rdi
    r10 = v13969;

    // 0x180b17dfc: mov rcx, r10
    rcx = v13982;

    // 0x180b17e03: mov r11, r10
    r11 = v13982;

    // 0x180b17e1a: mov r9, rcx
    r9 = v14013;

    // 0x180b17e49: mov r14, qword ptr [rbp - 0x18]
    r14 = v11419;

    // 0x180b17e5e: sub rdi, rsi
    rdi = v14097;

    // 0x180b17e61: imul rdi, rcx
    rdi = v14099;

    // 0x180b17e65: mov rcx, r9
    rcx = v14020;

    // 0x180b17e78: mov r10, r13
    r10 = v13973;

    // 0x180b17e7b: xor r10, r9
    r10 = v14122;

    // 0x180b17e82: mov rcx, r10
    rcx = v14133;

    // 0x180b17e89: mov r11, r10
    r11 = v14133;

    // 0x180b17eb9: mov rbx, rcx
    rbx = v14214;

    // 0x180b17ec6: mov r11, r13
    r11 = v13973;

    // 0x180b17ec9: xor r11, r10
    r11 = v14218;

    // 0x180b17ed0: mov rcx, r11
    rcx = v14229;

    // 0x180b17ed7: mov r9, r11
    r9 = v14229;

    // 0x180b17ef5: add rdi, rsi
    rdi = v14107;

    // 0x180b17f05: mov r13, qword ptr [rbp - 0x40]
    r13 = v11895;

    // 0x180b17f09: mov r11, r13
    r11 = v14314;

    // 0x180b17f0c: xor r11, r8
    r11 = v14312;

    // 0x180b17f13: mov rcx, r11
    rcx = v14325;

    // 0x180b17f1a: mov r10, r11
    r10 = v14325;

    // 0x180b17f42: mov r11, r13
    r11 = v14314;

    // 0x180b17f45: xor r11, r9
    r11 = v14375;

    // 0x180b17f4c: mov rcx, r11
    rcx = v14386;

    // 0x180b17f53: mov r8, r11
    r8 = v14386;

    // 0x180b17f8a: mov r11, r13
    r11 = v14314;

    // 0x180b17f8d: xor r11, r10
    r11 = v14462;

    // 0x180b17f94: mov rcx, r11
    rcx = v14473;

    // 0x180b17f9b: mov rbx, r11
    rbx = v14473;

    // 0x180b17fa2: shr rbx, cl
    rbx = v14488;

    // 0x180b17faf: mov r14, qword ptr [rbp - 0x60]
    r14 = v12959;

    // 0x180b17fe1: mov r11, r13
    r11 = v14314;

    // 0x180b17fe4: xor r11, r10
    r11 = v14564;

    // 0x180b17feb: mov rcx, r11
    rcx = v14575;

    // 0x180b17ff2: mov rbx, r11
    rbx = v14575;

    // 0x180b18030: add r15, rdi
    r15 = v14296;

    // 0x180b1803d: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11448;

    // 0x180b18041: xor rdx, rax
    rdx = t218;

    // 0x180b18044: imul rdx, rax
    rdx = t219;

    // 0x180b18048: mov rcx, rdx
    rcx = v14681;

    // 0x180b1804b: shr rcx, 0x3c
    rcx = t220;

    // 0x180b1804f: mov rdi, rdx
    rdi = v14681;

    // 0x180b18052: shr rdi, 0x20
    rdi = t221;

    // 0x180b18056: shr rdi, cl
    rdi = t222;

    // 0x180b18059: xor rdi, rdx
    rdi = t223;

    // 0x180b1805c: imul rdi, rax
    rdi = t224;

    // 0x180b18060: xor rdi, qword ptr [rbp - 0x48]
    rdi = t225;

    // 0x180b1806b: mov r14, qword ptr [rbp - 0x70]
    r14 = v11334;

    // 0x180b1808a: mov rcx, rdi
    rcx = v14721;

    // 0x180b1808d: sub rcx, r15
    rcx = t226;

    // 0x180b18094: sub rcx, rsi
    rcx = v14775;

    // 0x180b180a1: add rdi, rcx
    rdi = t227;

    // 0x180b180ae: mov r9, r13
    r9 = v14314;

    // 0x180b180b1: xor r9, r8
    r9 = v14812;

    // 0x180b180b8: mov rcx, r9
    rcx = v14823;

    // 0x180b180bf: mov rdx, r9
    rdx = v14823;

    // 0x180b180d3: mov r11, r13
    r11 = v14314;

    // 0x180b180d6: xor r11, r10
    r11 = v14852;

    // 0x180b180dd: mov rcx, r11
    rcx = v14863;

    // 0x180b180e4: mov rbx, r11
    rbx = v14863;

    // 0x180b1810c: mov rbx, rcx
    rbx = v14923;

    // 0x180b18120: mov r9, r13
    r9 = v14314;

    // 0x180b18123: xor r9, r8
    r9 = v14943;

    // 0x180b1812a: mov rcx, r9
    rcx = v14954;

    // 0x180b18131: mov r10, r9
    r10 = v14954;

    // 0x180b18142: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12680;

    // 0x180b18177: mov r8, r13
    r8 = v14314;

    // 0x180b1817a: xor r8, r10
    r8 = v15054;

    // 0x180b18181: mov rcx, r8
    rcx = v15065;

    // 0x180b18188: mov r11, r8
    r11 = v15065;

    // 0x180b181ce: mov r9, r12
    r9 = v14658;

    // 0x180b181d1: xor r9, rdx
    r9 = v15164;

    // 0x180b181d8: mov rcx, r9
    rcx = v15175;

    // 0x180b181df: mov rbx, r9
    rbx = v15175;

    // 0x180b181fa: mov r9, r12
    r9 = v14658;

    // 0x180b181fd: mov r14, r12
    r14 = v14658;

    // 0x180b18200: xor r9, rdx
    r9 = v15215;

    // 0x180b18207: mov rcx, r9
    rcx = v15228;

    // 0x180b1820e: mov r11, r9
    r11 = v15228;

    // 0x180b1821f: mov r8, qword ptr [rbp - 0x38]
    r8 = v11394;

    // 0x180b18231: add rdx, r15
    rdx = v14662;

    // 0x180b18267: mov rbx, r14
    rbx = v15219;

    // 0x180b1826a: mov rax, r14
    rax = v15219;

    // 0x180b1826d: xor rbx, r10
    rbx = v15337;

    // 0x180b18274: mov rcx, rbx
    rcx = v15350;

    // 0x180b1827b: mov r14, rbx
    r14 = v15350;

    // 0x180b182a3: mov r13, r10
    r13 = v15414;

    // 0x180b182b7: mov rbx, rax
    rbx = v15341;

    // 0x180b182c1: xor rbx, r10
    rbx = v15429;

    // 0x180b182c8: mov rcx, rbx
    rcx = v15451;

    // 0x180b182cf: mov r15, rbx
    r15 = v15451;

    // 0x180b1830e: xor rax, r10
    rax = v15540;

    // 0x180b18315: mov rcx, rax
    rcx = v15549;

    // 0x180b1831c: mov r12, rax
    r12 = v15549;

    // 0x180b18334: sub r12, rsi
    r12 = v15596;

    // 0x180b18337: sub r12, rdi
    r12 = v15604;

    // 0x180b1833a: sub r12, r9
    r12 = v15612;

    // 0x180b18351: add rdx, r9
    rdx = v15638;

    // 0x180b1836b: mov r13, rdx
    r13 = v15666;

    // 0x180b18375: add rcx, rax
    rcx = v15656;

    // 0x180b1837c: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11947;

    // 0x180b18383: mov rdi, qword ptr [rbp - 0x88]
    rdi = v11921;

    // 0x180b1838a: sub rdi, rdx
    rdi = v15711;

    // 0x180b1838d: mov rax, qword ptr [rbp - 0x28]
    rax = v13838;

    // 0x180b18391: or rax, qword ptr [rbp - 0x20]
    rax = v14079;

    // 0x180b1839c: or rax, qword ptr [rbp - 0x58]
    rax = v15723;

    // 0x180b183a0: mov rcx, rax
    rcx = v15741;

    // 0x180b183a3: imul rcx, rdi
    rcx = v15713;

    // 0x180b183b1: mov r8, qword ptr [rbp - 0x10]
    r8 = v11260;

    // 0x180b183b8: lea r9, [rdx + rcx]
    r9 = v15750;

    // 0x180b183bc: sub rsi, r9
    rsi = t228;

    // 0x180b183c9: add rdx, rsi
    rdx = t229;

    // 0x180b183cc: mov r15, qword ptr [rbp - 0xb8]
    r15 = v14741;

    // 0x180b183d7: add rcx, rdx
    rcx = v15750;

    // 0x180b183da: sub rdi, rcx
    rdi = t230;

    // 0x180b183f7: mov r12, rsi
    r12 = v15818;

    // 0x180b18401: add rdx, r9
    rdx = v15765;

    // 0x180b18404: mov r8, qword ptr [rbp - 0x30]
    r8 = v14996;

    // 0x180b1840c: add rdx, rdi
    rdx = v15839;

    // 0x180b18419: mov r14, qword ptr [rbp - 0xb0]
    r14 = v15341;

    // 0x180b18420: mov rsi, r14
    rsi = v15863;

    // 0x180b18423: xor rsi, r9
    rsi = v15861;

    // 0x180b1842a: mov rcx, rsi
    rcx = v15874;

    // 0x180b18431: mov r10, rsi
    r10 = v15874;

    // 0x180b18448: xor r14, r11
    r14 = v15910;

    // 0x180b1844f: mov rcx, r14
    rcx = v15919;

    // 0x180b18456: mov rbx, r14
    rbx = v15919;

    // 0x180b18488: mov r14, r12
    r14 = v15826;

    // 0x180b1848b: mov r10, qword ptr [rbp - 0xd8]
    r10 = v11999;

    // 0x180b18492: xor r14, r10
    r14 = v15989;

    // 0x180b1849c: sub r14, rdx
    r14 = t231;

    // 0x180b1849f: mov r9, qword ptr [rbp - 0x40]
    r9 = v15272;

    // 0x180b184a7: mov rsi, qword ptr [rbp - 0x90]
    rsi = v11986;

    // 0x180b184ae: mov r11, rsi
    r11 = v16025;

    // 0x180b184be: lea r12, [rcx + rsi]
    r12 = v15981;

    // 0x180b184c5: mov rdi, rsi
    rdi = v16025;

    // 0x180b184dd: sub r12, rdx
    r12 = t232;

    // 0x180b184e0: sub r12, r14
    r12 = v16097;

    // 0x180b184e3: add r12, rcx
    r12 = t233;

    // 0x180b184e6: add r14, rdx
    r14 = v15853;

    // 0x180b184ed: add r14, r12
    r14 = v16121;

    // 0x180b184fa: mov rdx, qword ptr [rbp - 0x10]
    rdx = v11260;

    // 0x180b1850e: xor r11, r10
    r11 = v16154;

    // 0x180b18511: mov rcx, qword ptr [rbp - 0x170]
    rcx = v11934;

    // 0x180b18518: sub rcx, r11
    rcx = t234;

    // 0x180b1851b: imul rax, rcx
    rax = v16171;

    // 0x180b1851f: mov rsi, rcx
    rsi = v16171;

    // 0x180b1852f: add r11, rax
    r11 = t235;

    // 0x180b18532: sub rcx, r11
    rcx = t236;

    // 0x180b1853f: add rdx, rcx
    rdx = t237;

    // 0x180b18542: mov r13, r15
    r13 = v15785;

    // 0x180b18549: add rax, rdx
    rax = v16179;

    // 0x180b1854c: sub rsi, rax
    rsi = t238;

    // 0x180b1854f: add rdx, r11
    rdx = v16194;

    // 0x180b18556: add rdx, rsi
    rdx = v16242;

    // 0x180b18573: mov rax, r12
    rax = v16273;

    // 0x180b18579: add rax, rax
    rax = v16283;

    // 0x180b1857c: lea rdi, [r12 + r10]
    rdi = v16273;

    // 0x180b18580: mov r11, rdi
    r11 = v16298;

    // 0x180b18583: sub rdi, rax
    rdi = v16298;

    // 0x180b18586: mov rcx, r10
    rcx = v15991;

    // 0x180b18589: mov r15, r10
    r15 = v15991;

    // 0x180b18590: mov rsi, r12
    rsi = v16273;

    // 0x180b18593: mov rax, r12
    rax = v16273;

    // 0x180b1859d: mov r8, qword ptr [rbp - 0xd0]
    r8 = v11973;

    // 0x180b185a4: sub r8, rdx
    r8 = t239;

    // 0x180b185ab: mov r10, r9
    r10 = v16019;

    // 0x180b185be: mov r12, r15
    r12 = v16312;

    // 0x180b185d7: add r8, rdx
    r8 = v16254;

    // 0x180b185de: sub rdi, r8
    rdi = t240;

    // 0x180b185e1: add rdi, rax
    rdi = t241;

    // 0x180b185e4: mov r15, qword ptr [rbp - 0x108]
    r15 = v15666;

    // 0x180b185ef: add rdi, r8
    rdi = v16426;

    // 0x180b185f2: mov rsi, qword ptr [rbp - 0x140]
    rsi = v14196;

    // 0x180b18600: mov rax, qword ptr [rbp - 0x10]
    rax = v11260;

    // 0x180b18606: mov r11, qword ptr [rbp - 0x78]
    r11 = v11245;

    // 0x180b1860a: mov rcx, r11
    rcx = v16484;

    // 0x180b1860d: mov rdx, qword ptr [rbp - 0x178]
    rdx = v12064;

    // 0x180b18614: sub rcx, rdx
    rcx = v16486;

    // 0x180b18617: mov r8, qword ptr [rbp - 0x30]
    r8 = v14996;

    // 0x180b1861b: mov r9, r8
    r9 = v16498;

    // 0x180b1861e: or r9, r13
    r9 = v16220;

    // 0x180b1863d: or rax, r9
    rax = v16502;

    // 0x180b18644: mov rsi, r11
    rsi = v16484;

    // 0x180b18647: and rsi, 0xffffffffffffff00
    rsi = t242;

    // 0x180b1864e: sub rsi, rdx
    rsi = v16556;

    // 0x180b18651: add rsi, qword ptr [rbp - 0xb0]
    rsi = v16563;

    // 0x180b1865c: sub rsi, rax
    rsi = v16571;

    // 0x180b1865f: mov rax, r15
    rax = v16457;

    // 0x180b18662: or rax, r10
    rax = v16353;

    // 0x180b18669: add rsi, rcx
    rsi = v16579;

    // 0x180b18670: mov rcx, qword ptr [rbp - 0x50]
    rcx = v14551;

    // 0x180b1867d: or rcx, qword ptr [rbp - 0x98]
    rcx = v11364;

    // 0x180b18684: or rcx, r8
    rcx = v16639;

    // 0x180b18687: or rcx, rax
    rcx = v16646;

    // 0x180b1868a: mov rax, qword ptr [rbp - 0xc8]
    rax = v11947;

    // 0x180b18691: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11448;

    // 0x180b18695: sub rax, rdx
    rax = t243;

    // 0x180b18698: imul rcx, rax
    rcx = v16664;

    // 0x180b186b6: add rcx, rdx
    rcx = t244;

    // 0x180b186b9: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v11960;

    // 0x180b186c0: mov rax, rdx
    rax = v16703;

    // 0x180b186ec: mov rax, r11
    rax = v16762;

    // 0x180b186ef: mov r13, qword ptr [rbp - 0x90]
    r13 = v11986;

    // 0x180b186f6: sub rax, r13
    rax = v16769;

    // 0x180b186f9: mov r8, r15
    r8 = v16457;

    // 0x180b18700: add rax, r13
    rax = v16771;

    // 0x180b18703: mov rsi, qword ptr [rbp - 0x110]
    rsi = v15993;

    // 0x180b1870a: mov r10, qword ptr [rbp - 0xd8]
    r10 = v11999;

    // 0x180b18716: mov r15, qword ptr [rbp - 0x120]
    r15 = v15114;

    // 0x180b18724: mov r12, qword ptr [rbp - 0x168]
    r12 = v11140;

    // 0x180b1872b: mov r15, qword ptr [rbp - 0x48]
    r15 = v15690;

    // 0x180b18740: mov rdi, qword ptr [rbp - 0x78]
    rdi = v16602;

    // 0x180b1875f: mov rax, qword ptr [rbp - 0x130]
    rax = v15041;

    // 0x180b18768: or rax, qword ptr [rbp - 0x1b8]
    rax = v11290;

    // 0x180b1876f: or rax, r8
    rax = v16906;

    // 0x180b18772: mov r14, r8
    r14 = v16781;

    // 0x180b18775: imul rax, r10
    rax = v16799;

    // 0x180b1879e: mov rax, rcx
    rax = v16956;

    // 0x180b187ae: mov r8, r13
    r8 = v16771;

    // 0x180b187b1: lea rsi, [rcx + r13]
    rsi = v16956;

    // 0x180b187b8: mov r13, rdx
    r13 = v16966;

    // 0x180b187c2: mov rdi, qword ptr [rbp - 0x80]
    rdi = v16049;

    // 0x180b187cc: mov rax, qword ptr [rbp - 0xc0]
    rax = v12012;

    // 0x180b187d3: sub rsi, rax
    rsi = v16979;

    // 0x180b187dd: add rsi, rax
    rsi = v17020;

    // 0x180b187e8: mov r10, qword ptr [rbp - 0x58]
    r10 = v14260;

    // 0x180b187ec: or r9, r10
    r9 = v17061;

    // 0x180b187ef: or r9, qword ptr [rbp - 0x88]
    r9 = v15723;

    // 0x180b187f6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v11260;

    // 0x180b18800: mov rax, qword ptr [rbp - 0x160]
    rax = v13329;

    // 0x180b1880a: mov rcx, qword ptr [rbp - 0x68]
    rcx = v11448;

    // 0x180b1880e: sub rcx, rax
    rcx = v17103;

    // 0x180b18811: imul rcx, r9
    rcx = v17105;

    // 0x180b18815: mov rdx, qword ptr [rbp - 0x118]
    rdx = v15818;

    // 0x180b1881c: sub rdx, rax
    rdx = v17117;

    // 0x180b1881f: add rax, rcx
    rax = v17113;

    // 0x180b18822: sub rdx, rcx
    rdx = t245;

    // 0x180b18825: mov r15, qword ptr [rbp - 0x40]
    r15 = v15272;

    // 0x180b1882d: add rdx, rax
    rdx = v17127;

    // 0x180b18830: sub r11, rdx
    r11 = t246;

    // 0x180b18837: add r11, rdx
    r11 = v17149;

    // 0x180b1885c: mov rax, rcx
    rax = v17199;

    // 0x180b18862: mov rdx, r8
    rdx = v16975;

    // 0x180b18865: add rdx, rcx
    rdx = v17199;

    // 0x180b18878: mov rax, qword ptr [rbp - 0x188]
    rax = v12025;

    // 0x180b1887f: sub rdx, rax
    rdx = v17226;

    // 0x180b18889: add rdx, rax
    rdx = v17263;

    // 0x180b1888c: mov rsi, qword ptr [rbp - 0x190]
    rsi = v12051;

    // 0x180b188a4: mov rdi, qword ptr [rbp - 0x198]
    rdi = v12038;

    // 0x180b188cf: mov r8, qword ptr [rbp - 0x50]
    r8 = v14551;

    // 0x180b188d6: or r8, qword ptr [rbp - 0x98]
    r8 = v11364;

    // 0x180b188dd: mov edx, dword ptr [rbp - 0xa4]
    rdx = t247;

    // 0x180b188e3: and dl, byte ptr [rbp - 3]
    rdx = t248;

    // 0x180b188e6: mov rax, qword ptr [rbp - 0x70]
    rax = v11334;

    // 0x180b188ef: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v11732;

    // 0x180b18901: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11394;

    // 0x180b1890a: mov r9, qword ptr [rbp - 0x138]
    r9 = v15414;

    // 0x180b1891f: or rax, r8
    rax = v17364;

    // 0x180b18922: or rax, rsi
    rax = v17441;

    // 0x180b18925: or rax, r9
    rax = v17448;

    // 0x180b1892c: mul rcx
    rax = v17317;

    // 0x180b1892f: add rdx, rdi
    rdx = v17462;

    // 0x180b18961: add rax, qword ptr [rbp - 0x158]
    rax = t249;

    // 0x180b1897a: mov rax, qword ptr [rbp - 0x28]
    rax = v13838;

    // 0x180b18982: add rcx, qword ptr [rbp - 0x1c0]
    rcx = v11908;

    // 0x180b18989: mov rsi, r10
    rsi = v17061;

    // 0x180b1898c: or rsi, qword ptr [rbp - 0x20]
    rsi = v14079;

    // 0x180b189a8: add rax, rdx
    rax = v17577;

    // 0x180b189ab: imul rax, rsi
    rax = v17579;

    // 0x180b189c7: sub rdx, rsi
    rdx = v17591;

    // 0x180b189dc: sub rdx, rdi
    rdx = v17613;

    // 0x180b189f0: sub rdx, r8
    rdx = v17635;

    // 0x180b18a07: add rax, rsi
    rax = v17679;

    // 0x180b18a0a: add rax, rdi
    rax = v17687;

    // 0x180b18a0d: add rax, r8
    rax = v17695;

    // 0x180b18a10: add rax, r9
    rax = v17703;

    // 0x180b18a2b: pop rbp
    rbp = v10323;

    // 0x18040189f: mov rsp, r12
    rsp = v16823;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = 0x0;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v9523;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v16133;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16463;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16860;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v16695;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = 0x0;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v16787;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16926;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v17042;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v17169;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v17285;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = 0x0;

    // 0x1804018af: ret
    rsp = 0x7fff001ff350;

    // 0x1803bb829: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3b;
    *(uint8_t*)0x7fff001fee39 = 0xb8;
    *(uint64_t*)0x7fff001fee38 = 0x1803bb82e;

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
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803bb838: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180857ee3: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180857ef4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x181657fbc: push rbp
    *(uint8_t*)0x7fff001fee37 = t327;
    *(uint8_t*)0x7fff001fee36 = t328;
    *(uint8_t*)0x7fff001fee35 = t329;
    *(uint8_t*)0x7fff001fee34 = t330;
    *(uint8_t*)0x7fff001fee33 = t331;
    *(uint8_t*)0x7fff001fee32 = t332;
    *(uint8_t*)0x7fff001fee31 = t333;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x181657fea: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v2807;

    // 0x181658017: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x5dc01e81e1a6ef82;

    // 0x181658021: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2873;

    // 0x181658031: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x819b08d877253e8e;

    // 0x181658038: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2905;

    // 0x181658040: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v2918;

    // 0x181658050: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0x819b08d877253e8d;

    // 0x181658057: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v2948;

    // 0x181658070: mov qword ptr [rbp - 0xc0], r14
    *(uint8_t*)0x7fff001fed77 = t334;
    *(uint8_t*)0x7fff001fed76 = t335;
    *(uint8_t*)0x7fff001fed75 = t336;
    *(uint8_t*)0x7fff001fed74 = t337;
    *(uint8_t*)0x7fff001fed73 = t338;
    *(uint8_t*)0x7fff001fed72 = t339;
    *(uint8_t*)0x7fff001fed71 = t340;
    *(uint64_t*)0x7fff001fed70 = v2988;

    // 0x18165807c: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t341;
    *(uint8_t*)0x7fff001fed8e = t342;
    *(uint8_t*)0x7fff001fed8d = t343;
    *(uint8_t*)0x7fff001fed8c = t344;
    *(uint8_t*)0x7fff001fed8b = t345;
    *(uint8_t*)0x7fff001fed8a = t346;
    *(uint8_t*)0x7fff001fed89 = t347;
    *(uint64_t*)0x7fff001fed88 = v3001;

    // 0x181658088: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v3014;

    // 0x181658094: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t348;
    *(uint8_t*)0x7fff001fed4e = t349;
    *(uint8_t*)0x7fff001fed4d = t350;
    *(uint8_t*)0x7fff001fed4c = t351;
    *(uint8_t*)0x7fff001fed4b = t352;
    *(uint8_t*)0x7fff001fed4a = t353;
    *(uint8_t*)0x7fff001fed49 = t354;
    *(uint64_t*)0x7fff001fed48 = v3027;

    // 0x1816580a3: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t355;
    *(uint8_t*)0x7fff001fedbe = t356;
    *(uint8_t*)0x7fff001fedbd = t357;
    *(uint8_t*)0x7fff001fedbc = t358;
    *(uint8_t*)0x7fff001fedbb = t359;
    *(uint8_t*)0x7fff001fedba = t360;
    *(uint8_t*)0x7fff001fedb9 = t361;
    *(uint64_t*)0x7fff001fedb8 = v3040;

    // 0x1816580af: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t362;
    *(uint8_t*)0x7fff001fedd6 = t363;
    *(uint8_t*)0x7fff001fedd5 = t364;
    *(uint8_t*)0x7fff001fedd4 = t365;
    *(uint8_t*)0x7fff001fedd3 = t366;
    *(uint8_t*)0x7fff001fedd2 = t367;
    *(uint8_t*)0x7fff001fedd1 = t368;
    *(uint64_t*)0x7fff001fedd0 = v3053;

    // 0x1816580bb: mov qword ptr [rbp - 0x1a0], r11
    *(uint8_t*)0x7fff001fec97 = t369;
    *(uint8_t*)0x7fff001fec96 = t370;
    *(uint8_t*)0x7fff001fec95 = t371;
    *(uint8_t*)0x7fff001fec94 = t372;
    *(uint8_t*)0x7fff001fec93 = t373;
    *(uint8_t*)0x7fff001fec92 = t374;
    *(uint8_t*)0x7fff001fec91 = t375;
    *(uint64_t*)0x7fff001fec90 = v3066;

    // 0x1816580ca: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t376;
    *(uint8_t*)0x7fff001fede6 = t377;
    *(uint8_t*)0x7fff001fede5 = t378;
    *(uint8_t*)0x7fff001fede4 = t379;
    *(uint8_t*)0x7fff001fede3 = t380;
    *(uint8_t*)0x7fff001fede2 = t381;
    *(uint8_t*)0x7fff001fede1 = t382;
    *(uint64_t*)0x7fff001fede0 = v3079;

    // 0x1816580d6: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x60;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x4;
    *(uint64_t*)0x7fff001fed40 = v3092;

    // 0x1816580e5: mov qword ptr [rbp - 0xb0], r15
    *(uint8_t*)0x7fff001fed87 = t383;
    *(uint8_t*)0x7fff001fed86 = t384;
    *(uint8_t*)0x7fff001fed85 = t385;
    *(uint8_t*)0x7fff001fed84 = t386;
    *(uint8_t*)0x7fff001fed83 = t387;
    *(uint8_t*)0x7fff001fed82 = t388;
    *(uint8_t*)0x7fff001fed81 = t389;
    *(uint64_t*)0x7fff001fed80 = v3105;

    // 0x1816580f4: mov qword ptr [rbp - 0x1b0], r8
    *(uint8_t*)0x7fff001fec87 = t390;
    *(uint8_t*)0x7fff001fec86 = t391;
    *(uint8_t*)0x7fff001fec85 = t392;
    *(uint8_t*)0x7fff001fec84 = t393;
    *(uint8_t*)0x7fff001fec83 = t394;
    *(uint8_t*)0x7fff001fec82 = t395;
    *(uint8_t*)0x7fff001fec81 = t396;
    *(uint64_t*)0x7fff001fec80 = v3118;

    // 0x181658103: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v3131;

    // 0x18165810f: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = t397;
    *(uint8_t*)0x7fff001fed96 = t398;
    *(uint8_t*)0x7fff001fed95 = t399;
    *(uint8_t*)0x7fff001fed94 = t400;
    *(uint8_t*)0x7fff001fed93 = t401;
    *(uint8_t*)0x7fff001fed92 = t402;
    *(uint8_t*)0x7fff001fed91 = t403;
    *(uint64_t*)0x7fff001fed90 = v3144;

    // 0x181658120: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec7f = t362;
    *(uint8_t*)0x7fff001fec7e = t363;
    *(uint8_t*)0x7fff001fec7d = t364;
    *(uint8_t*)0x7fff001fec7c = t365;
    *(uint8_t*)0x7fff001fec7b = t366;
    *(uint8_t*)0x7fff001fec7a = t367;
    *(uint8_t*)0x7fff001fec79 = t368;
    *(uint64_t*)0x7fff001fec78 = v3053;

    // 0x181658158: mov qword ptr [rcx + rax], r11
    *(uint8_t*)0x7fff001fec7f = t369;
    *(uint8_t*)0x7fff001fec7e = t370;
    *(uint8_t*)0x7fff001fec7d = t371;
    *(uint8_t*)0x7fff001fec7c = t372;
    *(uint8_t*)0x7fff001fec7b = t373;
    *(uint8_t*)0x7fff001fec7a = t374;
    *(uint8_t*)0x7fff001fec79 = t375;
    *(uint64_t*)0x7fff001fec78 = v3066;

    // 0x181658190: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fec7f = t390;
    *(uint8_t*)0x7fff001fec7e = t391;
    *(uint8_t*)0x7fff001fec7d = t392;
    *(uint8_t*)0x7fff001fec7c = t393;
    *(uint8_t*)0x7fff001fec7b = t394;
    *(uint8_t*)0x7fff001fec7a = t395;
    *(uint8_t*)0x7fff001fec79 = t396;
    *(uint64_t*)0x7fff001fec78 = v3118;

    // 0x1816581c8: mov qword ptr [rcx + rax], r10
    *(uint64_t*)0x7fff001fec78 = v3092;

    // 0x181658200: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fec7f = t383;
    *(uint8_t*)0x7fff001fec7e = t384;
    *(uint8_t*)0x7fff001fec7d = t385;
    *(uint8_t*)0x7fff001fec7c = t386;
    *(uint8_t*)0x7fff001fec7b = t387;
    *(uint8_t*)0x7fff001fec7a = t388;
    *(uint8_t*)0x7fff001fec79 = t389;
    *(uint64_t*)0x7fff001fec78 = v3105;

    // 0x181658238: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fec7f = t334;
    *(uint8_t*)0x7fff001fec7e = t335;
    *(uint8_t*)0x7fff001fec7d = t336;
    *(uint8_t*)0x7fff001fec7c = t337;
    *(uint8_t*)0x7fff001fec7b = t338;
    *(uint8_t*)0x7fff001fec7a = t339;
    *(uint8_t*)0x7fff001fec79 = t340;
    *(uint64_t*)0x7fff001fec78 = v2988;

    // 0x181658270: mov qword ptr [rcx + rax], r13
    *(uint8_t*)0x7fff001fec7f = t397;
    *(uint8_t*)0x7fff001fec7e = t398;
    *(uint8_t*)0x7fff001fec7d = t399;
    *(uint8_t*)0x7fff001fec7c = t400;
    *(uint8_t*)0x7fff001fec7b = t401;
    *(uint8_t*)0x7fff001fec7a = t402;
    *(uint8_t*)0x7fff001fec79 = t403;
    *(uint64_t*)0x7fff001fec78 = v3144;

    // 0x18165829b: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2961;

    // 0x1816582b3: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fec7f = t404;
    *(uint8_t*)0x7fff001fec7e = t405;
    *(uint8_t*)0x7fff001fec7d = t406;
    *(uint8_t*)0x7fff001fec7c = t407;
    *(uint8_t*)0x7fff001fec7b = t408;
    *(uint8_t*)0x7fff001fec7a = t409;
    *(uint8_t*)0x7fff001fec79 = t410;
    *(uint64_t*)0x7fff001fec78 = v3606;

    // 0x181658305: mov qword ptr [rax + rdx], rsi
    *(uint64_t*)0x7fff001fec78 = v3659;

    // 0x181658320: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xdd2323442ef2e36b;

    // 0x181658334: cmp rdi, rdx
    *(bytes<0>*)<sym> = 0xdd2323442ef2e36c;

    // 0x1816583df: mov qword ptr [rdx + rax], rcx
    *(uint64_t*)0x7fff001ff090 = v3922;

    // 0x18165843a: mov qword ptr [rbp - 0x198], r12
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x7f;
    *(uint8_t*)0x7fff001fec9c = 0xff;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x1f;
    *(uint8_t*)0x7fff001fec99 = 0xee;
    *(uint64_t*)0x7fff001fec98 = v2673;

    // 0x1816584a2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x38;
    *(uint8_t*)0x7fff001fedf6 = 0x4d;
    *(uint8_t*)0x7fff001fedf5 = 0xe4;
    *(uint8_t*)0x7fff001fedf4 = 0xdb;
    *(uint8_t*)0x7fff001fedf3 = 0xb3;
    *(uint8_t*)0x7fff001fedf2 = 0x39;
    *(uint8_t*)0x7fff001fedf1 = 0xe3;
    *(uint64_t*)0x7fff001fedf0 = v3945;

    // 0x1816584a9: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v2828;

    // 0x1816584c4: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3742;

    // 0x1816584d5: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v2792;

    // 0x18165852e: mov edi, r8d
    *(bytes<0>*)<sym> = t411;

    // 0x181658531: and edi, r11d
    *(bytes<0>*)<sym> = t412;

    // 0x181658534: add r15d, 8
    *(bytes<0>*)<sym> = t413;

    // 0x181658538: and r15d, r11d
    *(bytes<0>*)<sym> = t414;

    // 0x181658542: mov ebx, eax
    *(bytes<0>*)<sym> = t415;

    // 0x181658544: and ebx, r11d
    *(bytes<0>*)<sym> = t416;

    // 0x181658547: cmp r15d, edi
    *(bytes<0>*)<sym> = t417;

    // 0x18165854a: adc eax, 0
    *(bytes<0>*)<sym> = t418;

    // 0x181658556: and edi, r11d
    *(bytes<0>*)<sym> = t419;

    // 0x18165855d: cmp edi, ebx
    *(bytes<0>*)<sym> = t420;

    // 0x18165856d: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v4468;

    // 0x181658582: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4483;

    // 0x181658597: mov qword ptr [rbp - 0x190], rdi
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v4498;

    // 0x1816585ac: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v4513;

    // 0x1816585b3: adc r8d, 0
    *(bytes<0>*)<sym> = t421;

    // 0x181658648: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v4656;

    // 0x181658655: test edx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165865d: cmp edx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18165867c: mov qword ptr [rbp - 0x180], r9
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v4706;

    // 0x18165868e: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816586a4: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816586b2: test ecx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816587b7: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816587d9: mov qword ptr [rdx + rax], r9
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v4706;

    // 0x18165888e: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v5459;

    // 0x18165889f: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x78;

    // 0x1816588b6: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x181658968: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v5811;

    // 0x181658a20: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5874;

    // 0x181658aa1: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xc5113c98276e2bab;

    // 0x181658b14: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v6329;

    // 0x181658b34: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6367;

    // 0x181658b45: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9016fa345b4f6a22;

    // 0x181658b85: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9f8d28089e642b75;

    // 0x181658b98: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v6223;

    // 0x181658bcd: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x239898db9a18d4c8;

    // 0x181658cd3: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6856;

    // 0x181658d0a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x9d;
    *(uint8_t*)0x7fff001fedc6 = 0x1a;
    *(uint8_t*)0x7fff001fedc5 = 0x32;
    *(uint8_t*)0x7fff001fedc4 = 0x3a;
    *(uint8_t*)0x7fff001fedc3 = 0x97;
    *(uint8_t*)0x7fff001fedc2 = 0x54;
    *(uint8_t*)0x7fff001fedc1 = 0xba;
    *(uint64_t*)0x7fff001fedc0 = v6932;

    // 0x181658dd0: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7166;

    // 0x181658df4: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7212;

    // 0x181658e3d: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x90df81724d78802c;

    // 0x181658e4d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v7319;

    // 0x181658ec6: mov qword ptr [rbp - 0x88], rsi
    *(uint64_t*)0x7fff001feda8 = v7465;

    // 0x181658ed1: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v7480;

    // 0x181658f74: mov qword ptr [rbp - 0x170], rax
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v7669;

    // 0x181658fd7: cmp r11, rax
    *(bytes<0>*)<sym> = 0x1acf5ce5a0c8758d;

    // 0x181658fe7: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v7786;

    // 0x181659028: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x64;
    *(uint8_t*)0x7fff001fedb6 = 0x58;
    *(uint8_t*)0x7fff001fedb5 = 0x18;
    *(uint8_t*)0x7fff001fedb4 = 0x63;
    *(uint8_t*)0x7fff001fedb3 = 0x8d;
    *(uint8_t*)0x7fff001fedb2 = 0xb9;
    *(uint8_t*)0x7fff001fedb1 = 0x23;
    *(uint64_t*)0x7fff001fedb0 = v7864;

    // 0x181659046: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7904;

    // 0x18165908f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xc7;
    *(uint8_t*)0x7fff001fee06 = 0x5f;
    *(uint8_t*)0x7fff001fee05 = 0x98;
    *(uint8_t*)0x7fff001fee04 = 0x67;
    *(uint8_t*)0x7fff001fee03 = 0xeb;
    *(uint8_t*)0x7fff001fee02 = 0x29;
    *(uint8_t*)0x7fff001fee01 = 0xae;
    *(uint64_t*)0x7fff001fee00 = v8013;

    // 0x18165910f: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xca;
    *(uint8_t*)0x7fff001fecf6 = 0x44;
    *(uint8_t*)0x7fff001fecf5 = 0xaa;
    *(uint8_t*)0x7fff001fecf4 = 0x60;
    *(uint8_t*)0x7fff001fecf3 = 0xfc;
    *(uint8_t*)0x7fff001fecf2 = 0x4;
    *(uint8_t*)0x7fff001fecf1 = 0x1c;
    *(uint64_t*)0x7fff001fecf0 = v8152;

    // 0x181659143: mov edi, ecx
    *(bytes<0>*)<sym> = t422;

    // 0x181659145: or edi, esi
    *(bytes<0>*)<sym> = t423;

    // 0x181659147: sub ecx, edi
    *(bytes<0>*)<sym> = t424;

    // 0x181659149: add ecx, esi
    *(bytes<0>*)<sym> = t425;

    // 0x18165916f: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t426;
    *(uint8_t*)0x7fff001fecee = t427;
    *(uint8_t*)0x7fff001feced = t428;
    *(uint8_t*)0x7fff001fecec = t429;
    *(uint8_t*)0x7fff001feceb = t430;
    *(uint8_t*)0x7fff001fecea = t431;
    *(uint8_t*)0x7fff001fece9 = t432;
    *(uint64_t*)0x7fff001fece8 = v8268;

    // 0x18165917c: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t433;
    *(uint8_t*)0x7fff001fedfe = t434;
    *(uint8_t*)0x7fff001fedfd = t435;
    *(uint8_t*)0x7fff001fedfc = t436;
    *(uint8_t*)0x7fff001fedfb = t437;
    *(uint8_t*)0x7fff001fedfa = t438;
    *(uint8_t*)0x7fff001fedf9 = t439;
    *(uint64_t*)0x7fff001fedf8 = v8289;

    // 0x1816591a1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8327;

    // 0x1816591b0: and esi, edx
    *(bytes<0>*)<sym> = t440;

    // 0x1816591b2: mov ecx, edx
    *(bytes<0>*)<sym> = t441;

    // 0x1816591b4: and ecx, 0xffffff00
    *(bytes<0>*)<sym> = t442;

    // 0x1816591ba: movzx r8d, sil
    *(bytes<0>*)<sym> = t443;
    *(bytes<0>*)<sym> = t444;

    // 0x1816591be: or r8d, ecx
    *(bytes<0>*)<sym> = t445;

    // 0x1816591c1: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t446;
    *(uint8_t*)0x7fff001fed06 = t447;
    *(uint8_t*)0x7fff001fed05 = t448;
    *(uint8_t*)0x7fff001fed04 = t449;
    *(uint8_t*)0x7fff001fed03 = t450;
    *(uint8_t*)0x7fff001fed02 = t451;
    *(uint8_t*)0x7fff001fed01 = t452;
    *(uint64_t*)0x7fff001fed00 = v8374;

    // 0x1816591e7: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v8392;

    // 0x181659212: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v8469;

    // 0x18165922f: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t453;
    *(uint8_t*)0x7fff001fedae = t454;
    *(uint8_t*)0x7fff001fedad = t455;
    *(uint8_t*)0x7fff001fedac = t456;
    *(uint8_t*)0x7fff001fedab = t457;
    *(uint8_t*)0x7fff001fedaa = t458;
    *(uint8_t*)0x7fff001feda9 = t459;
    *(uint64_t*)0x7fff001feda8 = v8502;

    // 0x18165924f: mov qword ptr [rbp - 0x118], r13
    *(uint8_t*)0x7fff001fed1f = t460;
    *(uint8_t*)0x7fff001fed1e = t461;
    *(uint8_t*)0x7fff001fed1d = t462;
    *(uint8_t*)0x7fff001fed1c = t463;
    *(uint8_t*)0x7fff001fed1b = t464;
    *(uint8_t*)0x7fff001fed1a = t465;
    *(uint8_t*)0x7fff001fed19 = t466;
    *(uint64_t*)0x7fff001fed18 = v8534;

    // 0x181659260: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t467;
    *(uint8_t*)0x7fff001fed86 = t468;
    *(uint8_t*)0x7fff001fed85 = t469;
    *(uint8_t*)0x7fff001fed84 = t470;
    *(uint8_t*)0x7fff001fed83 = t471;
    *(uint8_t*)0x7fff001fed82 = t472;
    *(uint8_t*)0x7fff001fed81 = t473;
    *(uint64_t*)0x7fff001fed80 = v8559;

    // 0x18165926b: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v8578;

    // 0x181659279: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t474;
    *(uint8_t*)0x7fff001fedee = t475;
    *(uint8_t*)0x7fff001feded = t476;
    *(uint8_t*)0x7fff001fedec = t477;
    *(uint8_t*)0x7fff001fedeb = t478;
    *(uint8_t*)0x7fff001fedea = t479;
    *(uint8_t*)0x7fff001fede9 = t480;
    *(uint64_t*)0x7fff001fede8 = v8595;

    // 0x181659291: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8626;

    // 0x18165929f: mov qword ptr [rbp - 0x160], r14
    *(uint8_t*)0x7fff001fecd7 = t481;
    *(uint8_t*)0x7fff001fecd6 = t482;
    *(uint8_t*)0x7fff001fecd5 = t483;
    *(uint8_t*)0x7fff001fecd4 = t484;
    *(uint8_t*)0x7fff001fecd3 = t485;
    *(uint8_t*)0x7fff001fecd2 = t486;
    *(uint8_t*)0x7fff001fecd1 = t487;
    *(uint64_t*)0x7fff001fecd0 = v8641;

    // 0x1816592aa: mov qword ptr [rbp - 0x150], r14
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v8660;

    // 0x1816592b5: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8675;

    // 0x1816592bc: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v8521;

    // 0x1816592df: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8717;

    // 0x181659301: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v8754;

    // 0x18165931f: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v8789;

    // 0x181659341: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8824;

    // 0x181659358: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v8849;

    // 0x181659384: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001fed27 = t488;
    *(uint8_t*)0x7fff001fed26 = t489;
    *(uint8_t*)0x7fff001fed25 = t490;
    *(uint8_t*)0x7fff001fed24 = t491;
    *(uint8_t*)0x7fff001fed23 = t492;
    *(uint8_t*)0x7fff001fed22 = t493;
    *(uint8_t*)0x7fff001fed21 = t494;
    *(uint64_t*)0x7fff001fed20 = v8912;

    // 0x1816593a5: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8959;

    // 0x1816593cf: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9026;

    // 0x1816593f4: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v9083;

    // 0x181659423: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8530;

    // 0x181659445: mov qword ptr [rbp - 0x20], r14
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9197;

    // 0x181659453: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v9228;

    // 0x181659471: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9259;

    // 0x18165947d: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v9276;

    // 0x1816594e6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9415;

    // 0x181659506: mov qword ptr [r8], rax
    *(uint8_t*)0x7fff001fee47 = 0xc7;
    *(uint8_t*)0x7fff001fee46 = 0x5f;
    *(uint8_t*)0x7fff001fee45 = 0x98;
    *(uint8_t*)0x7fff001fee44 = 0x67;
    *(uint8_t*)0x7fff001fee43 = 0xeb;
    *(uint8_t*)0x7fff001fee42 = 0x29;
    *(uint8_t*)0x7fff001fee41 = 0xae;
    *(uint64_t*)0x7fff001fee40 = v9456;

    // 0x181659509: mov qword ptr [r8 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9446;

    // 0x181659541: mov qword ptr [rdx + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t495;
    *(uint8_t*)0x7fff001fee7e = t496;
    *(uint8_t*)0x7fff001fee7d = t497;
    *(uint8_t*)0x7fff001fee7c = t498;
    *(uint8_t*)0x7fff001fee7b = t499;
    *(uint8_t*)0x7fff001fee7a = t500;
    *(uint8_t*)0x7fff001fee79 = t501;
    *(uint64_t*)0x7fff001fee78 = v9523;

    // 0x181659559: mov qword ptr [rdx + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t502;
    *(uint8_t*)0x7fff001feebe = t503;
    *(uint8_t*)0x7fff001feebd = t504;
    *(uint8_t*)0x7fff001feebc = t505;
    *(uint8_t*)0x7fff001feebb = t506;
    *(uint8_t*)0x7fff001feeba = t507;
    *(uint8_t*)0x7fff001feeb9 = t508;
    *(uint64_t*)0x7fff001feeb8 = v9568;

    // 0x181659575: mov qword ptr [rdx + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t509;
    *(uint8_t*)0x7fff001feec6 = t510;
    *(uint8_t*)0x7fff001feec5 = t511;
    *(uint8_t*)0x7fff001feec4 = t512;
    *(uint8_t*)0x7fff001feec3 = t513;
    *(uint8_t*)0x7fff001feec2 = t514;
    *(uint8_t*)0x7fff001feec1 = t515;
    *(uint64_t*)0x7fff001feec0 = v9613;

    // 0x1816595a2: mov qword ptr [rcx + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint64_t*)0x7fff001feef8 = v9666;

    // 0x1816595be: mov qword ptr [rcx + 0xf0], rdx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v9705;

    // 0x181659609: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v9804;

    // 0x18165965e: mov qword ptr [r12 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint64_t*)0x7fff001fef60 = v9917;

    // 0x18165967e: mov qword ptr [r12 + 0x138], rax
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint64_t*)0x7fff001fef78 = v9952;

    // 0x1816596cd: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t516;
    *(uint8_t*)0x7fff001fefb6 = t517;
    *(uint8_t*)0x7fff001fefb5 = t518;
    *(uint8_t*)0x7fff001fefb4 = t519;
    *(uint8_t*)0x7fff001fefb3 = t450;
    *(uint8_t*)0x7fff001fefb2 = t451;
    *(uint8_t*)0x7fff001fefb1 = t452;
    *(uint64_t*)0x7fff001fefb0 = v10057;

    // 0x181659711: mov qword ptr [r12 + 0x178], rcx
    *(uint64_t*)0x7fff001fefb8 = v10147;

    // 0x18165971d: mov qword ptr [r12 + 0x198], r14
    *(uint64_t*)0x7fff001fefd8 = v10166;

    // 0x181659737: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v10195;

    // 0x181659757: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v10226;

    // 0x180390c55: test rax, rax
    *(bytes<0>*)<sym> = v10327;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff31f = 0x0;
    *(uint8_t*)0x7fff001ff31e = 0x0;
    *(uint8_t*)0x7fff001ff31d = 0x0;
    *(uint8_t*)0x7fff001ff31c = 0x0;
    *(uint8_t*)0x7fff001ff31b = 0x0;
    *(uint8_t*)0x7fff001ff31a = 0x0;
    *(uint8_t*)0x7fff001ff319 = 0x0;
    *(uint128_t*)0x7fff001ff318 = 0x0;
    *(uint128_t*)0x7fff001ff308 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t520;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff307 = v10156;
    *(uint8_t*)0x7fff001ff306 = v10157;
    *(uint8_t*)0x7fff001ff305 = v10158;
    *(uint8_t*)0x7fff001ff304 = v10159;
    *(uint8_t*)0x7fff001ff303 = v10160;
    *(uint8_t*)0x7fff001ff302 = v10161;
    *(uint8_t*)0x7fff001ff301 = v10162;
    *(uint8_t*)0x7fff001ff2ff = v10066;
    *(uint8_t*)0x7fff001ff2fe = v10067;
    *(uint8_t*)0x7fff001ff2fd = v10068;
    *(uint8_t*)0x7fff001ff2fc = v10069;
    *(uint8_t*)0x7fff001ff2fb = v10070;
    *(uint8_t*)0x7fff001ff2fa = v10071;
    *(uint8_t*)0x7fff001ff2f9 = v10072;
    *(uint128_t*)0x7fff001ff2f8 = v10413;
    *(uint8_t*)0x7fff001ff2f7 = 0x0;
    *(uint8_t*)0x7fff001ff2f6 = 0x0;
    *(uint8_t*)0x7fff001ff2f5 = 0x0;
    *(uint8_t*)0x7fff001ff2f4 = 0x0;
    *(uint8_t*)0x7fff001ff2f3 = 0x0;
    *(uint8_t*)0x7fff001ff2f2 = 0x0;
    *(uint8_t*)0x7fff001ff2f1 = 0x0;
    *(uint8_t*)0x7fff001ff2f0 = 0x0;
    *(uint8_t*)0x7fff001ff2ef = 0x0;
    *(uint8_t*)0x7fff001ff2ee = 0x0;
    *(uint8_t*)0x7fff001ff2ed = 0x0;
    *(uint8_t*)0x7fff001ff2ec = 0x0;
    *(uint8_t*)0x7fff001ff2eb = 0x0;
    *(uint8_t*)0x7fff001ff2ea = 0x0;
    *(uint8_t*)0x7fff001ff2e9 = 0x0;
    *(uint128_t*)0x7fff001ff2e8 = 0x0;
    *(uint8_t*)0x7fff001ff2e7 = 0x0;
    *(uint8_t*)0x7fff001ff2e6 = 0x0;
    *(uint8_t*)0x7fff001ff2e5 = 0x0;
    *(uint8_t*)0x7fff001ff2e4 = 0x0;
    *(uint8_t*)0x7fff001ff2e3 = 0x0;
    *(uint8_t*)0x7fff001ff2e2 = 0x0;
    *(uint8_t*)0x7fff001ff2e1 = 0x0;
    *(uint8_t*)0x7fff001ff2e0 = 0x0;
    *(uint8_t*)0x7fff001ff2df = 0x0;
    *(uint8_t*)0x7fff001ff2de = 0x0;
    *(uint8_t*)0x7fff001ff2dd = 0x0;
    *(uint8_t*)0x7fff001ff2dc = 0x0;
    *(uint8_t*)0x7fff001ff2db = 0x0;
    *(uint8_t*)0x7fff001ff2da = 0x0;
    *(uint8_t*)0x7fff001ff2d9 = 0x0;
    *(uint128_t*)0x7fff001ff2d8 = 0x0;
    *(uint8_t*)0x7fff001ff2d7 = 0x0;
    *(uint8_t*)0x7fff001ff2d6 = 0x0;
    *(uint8_t*)0x7fff001ff2d5 = 0x0;
    *(uint8_t*)0x7fff001ff2d4 = 0x0;
    *(uint8_t*)0x7fff001ff2d3 = 0x0;
    *(uint8_t*)0x7fff001ff2d2 = 0x0;
    *(uint8_t*)0x7fff001ff2d1 = 0x0;
    *(uint8_t*)0x7fff001ff2d0 = 0x0;
    *(uint8_t*)0x7fff001ff2cf = 0x0;
    *(uint8_t*)0x7fff001ff2ce = 0x0;
    *(uint8_t*)0x7fff001ff2cd = 0x0;
    *(uint8_t*)0x7fff001ff2cc = 0x0;
    *(uint8_t*)0x7fff001ff2cb = 0x0;
    *(uint8_t*)0x7fff001ff2ca = 0x0;
    *(uint8_t*)0x7fff001ff2c9 = 0x0;
    *(uint128_t*)0x7fff001ff2c8 = 0x0;
    *(uint8_t*)0x7fff001ff2bf = 0x0;
    *(uint8_t*)0x7fff001ff2be = 0x0;
    *(uint8_t*)0x7fff001ff2bd = 0x0;
    *(uint8_t*)0x7fff001ff2bc = 0x0;
    *(uint8_t*)0x7fff001ff2bb = 0x0;
    *(uint8_t*)0x7fff001ff2ba = 0x0;
    *(uint8_t*)0x7fff001ff2b9 = 0x0;
    *(uint128_t*)0x7fff001ff2b8 = 0x0;
    *(uint8_t*)0x7fff001ff2b7 = 0x0;
    *(uint8_t*)0x7fff001ff2b6 = 0x0;
    *(uint8_t*)0x7fff001ff2b5 = 0x0;
    *(uint8_t*)0x7fff001ff2b4 = 0x0;
    *(uint8_t*)0x7fff001ff2b3 = 0x0;
    *(uint8_t*)0x7fff001ff2b2 = 0x0;
    *(uint8_t*)0x7fff001ff2b1 = 0x0;
    *(uint8_t*)0x7fff001ff2b0 = 0x0;
    *(uint128_t*)0x7fff001ff2a8 = 0x0;
    *(uint8_t*)0x7fff001ff2a7 = 0x0;
    *(uint8_t*)0x7fff001ff2a6 = 0x0;
    *(uint8_t*)0x7fff001ff2a5 = 0x0;
    *(uint8_t*)0x7fff001ff2a4 = 0x0;
    *(uint8_t*)0x7fff001ff2a3 = 0x0;
    *(uint8_t*)0x7fff001ff2a2 = 0x0;
    *(uint8_t*)0x7fff001ff2a1 = 0x0;
    *(uint8_t*)0x7fff001ff2a0 = 0x0;
    *(uint8_t*)0x7fff001ff29f = 0x0;
    *(uint8_t*)0x7fff001ff29e = 0x0;
    *(uint8_t*)0x7fff001ff29d = 0x0;
    *(uint8_t*)0x7fff001ff29c = 0x0;
    *(uint8_t*)0x7fff001ff29b = 0x0;
    *(uint8_t*)0x7fff001ff29a = 0x0;
    *(uint8_t*)0x7fff001ff299 = 0x0;
    *(uint128_t*)0x7fff001ff298 = 0x0;
    *(uint8_t*)0x7fff001ff297 = 0x0;
    *(uint8_t*)0x7fff001ff296 = 0x0;
    *(uint8_t*)0x7fff001ff295 = 0x0;
    *(uint8_t*)0x7fff001ff294 = 0x0;
    *(uint8_t*)0x7fff001ff293 = 0x0;
    *(uint8_t*)0x7fff001ff292 = 0x0;
    *(uint8_t*)0x7fff001ff291 = 0x0;
    *(uint8_t*)0x7fff001ff290 = 0x0;
    *(uint8_t*)0x7fff001ff28f = 0x0;
    *(uint8_t*)0x7fff001ff28e = 0x0;
    *(uint8_t*)0x7fff001ff28d = 0x0;
    *(uint8_t*)0x7fff001ff28c = 0x0;
    *(uint8_t*)0x7fff001ff28b = 0x0;
    *(uint8_t*)0x7fff001ff28a = 0x0;
    *(uint8_t*)0x7fff001ff289 = 0x0;
    *(uint128_t*)0x7fff001ff288 = 0x0;
    *(uint8_t*)0x7fff001ff27f = 0x0;
    *(uint8_t*)0x7fff001ff27e = 0x0;
    *(uint8_t*)0x7fff001ff27d = 0x0;
    *(uint8_t*)0x7fff001ff27c = 0x0;
    *(uint8_t*)0x7fff001ff27b = 0x0;
    *(uint8_t*)0x7fff001ff27a = 0x0;
    *(uint8_t*)0x7fff001ff279 = 0x0;
    *(uint128_t*)0x7fff001ff278 = 0x0;
    *(uint8_t*)0x7fff001ff277 = 0x0;
    *(uint8_t*)0x7fff001ff276 = 0x0;
    *(uint8_t*)0x7fff001ff275 = 0x0;
    *(uint8_t*)0x7fff001ff274 = 0x0;
    *(uint8_t*)0x7fff001ff273 = 0x0;
    *(uint8_t*)0x7fff001ff272 = 0x0;
    *(uint8_t*)0x7fff001ff271 = 0x0;
    *(uint8_t*)0x7fff001ff270 = 0x0;
    *(uint8_t*)0x7fff001ff26f = 0x0;
    *(uint8_t*)0x7fff001ff26e = 0x0;
    *(uint8_t*)0x7fff001ff26d = 0x0;
    *(uint8_t*)0x7fff001ff26c = 0x0;
    *(uint8_t*)0x7fff001ff26b = 0x0;
    *(uint8_t*)0x7fff001ff26a = 0x0;
    *(uint8_t*)0x7fff001ff269 = 0x0;
    *(uint128_t*)0x7fff001ff268 = 0x0;
    *(uint8_t*)0x7fff001ff267 = 0x0;
    *(uint8_t*)0x7fff001ff266 = 0x0;
    *(uint8_t*)0x7fff001ff265 = 0x0;
    *(uint8_t*)0x7fff001ff264 = 0x0;
    *(uint8_t*)0x7fff001ff263 = 0x0;
    *(uint8_t*)0x7fff001ff262 = 0x0;
    *(uint8_t*)0x7fff001ff261 = 0x0;
    *(uint8_t*)0x7fff001ff260 = 0x0;
    *(uint8_t*)0x7fff001ff25f = 0x0;
    *(uint8_t*)0x7fff001ff25e = 0x0;
    *(uint8_t*)0x7fff001ff25d = 0x0;
    *(uint8_t*)0x7fff001ff25c = 0x0;
    *(uint8_t*)0x7fff001ff25b = 0x0;
    *(uint8_t*)0x7fff001ff25a = 0x0;
    *(uint8_t*)0x7fff001ff259 = 0x0;
    *(uint128_t*)0x7fff001ff258 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t521;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff257 = v2415;
    *(uint8_t*)0x7fff001ff256 = v2416;
    *(uint8_t*)0x7fff001ff255 = v2417;
    *(uint8_t*)0x7fff001ff254 = v2418;
    *(uint8_t*)0x7fff001ff253 = v2419;
    *(uint8_t*)0x7fff001ff252 = v2420;
    *(uint8_t*)0x7fff001ff251 = v2421;
    *(uint8_t*)0x7fff001ff250 = v2422;
    *(uint8_t*)0x7fff001ff24f = v2401;
    *(uint8_t*)0x7fff001ff24e = v2402;
    *(uint8_t*)0x7fff001ff24d = v2403;
    *(uint8_t*)0x7fff001ff24c = v2404;
    *(uint8_t*)0x7fff001ff24b = v2405;
    *(uint8_t*)0x7fff001ff24a = v2406;
    *(uint8_t*)0x7fff001ff249 = v2407;
    *(uint128_t*)0x7fff001ff248 = v10744;
    *(uint8_t*)0x7fff001ff23f = 0x0;
    *(uint8_t*)0x7fff001ff23e = 0x0;
    *(uint8_t*)0x7fff001ff23d = 0x0;
    *(uint8_t*)0x7fff001ff23c = 0x0;
    *(uint8_t*)0x7fff001ff23b = 0x0;
    *(uint8_t*)0x7fff001ff23a = 0x0;
    *(uint8_t*)0x7fff001ff239 = 0x0;
    *(uint128_t*)0x7fff001ff238 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t522;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff237 = v2365;
    *(uint8_t*)0x7fff001ff236 = v2366;
    *(uint8_t*)0x7fff001ff235 = v2367;
    *(uint8_t*)0x7fff001ff234 = v2368;
    *(uint8_t*)0x7fff001ff233 = v2369;
    *(uint8_t*)0x7fff001ff232 = v2370;
    *(uint8_t*)0x7fff001ff231 = v2371;
    *(uint8_t*)0x7fff001ff230 = v2372;
    *(uint8_t*)0x7fff001ff22f = v2346;
    *(uint8_t*)0x7fff001ff22e = v2347;
    *(uint8_t*)0x7fff001ff22d = v2348;
    *(uint8_t*)0x7fff001ff22c = v2349;
    *(uint8_t*)0x7fff001ff22b = v2350;
    *(uint8_t*)0x7fff001ff22a = v2351;
    *(uint8_t*)0x7fff001ff229 = v2352;
    *(uint128_t*)0x7fff001ff228 = v10805;
    *(uint8_t*)0x7fff001ff227 = 0x0;
    *(uint8_t*)0x7fff001ff226 = 0x0;
    *(uint8_t*)0x7fff001ff225 = 0x0;
    *(uint8_t*)0x7fff001ff224 = 0x0;
    *(uint8_t*)0x7fff001ff223 = 0x0;
    *(uint8_t*)0x7fff001ff222 = 0x0;
    *(uint8_t*)0x7fff001ff221 = 0x0;
    *(uint8_t*)0x7fff001ff220 = 0x0;
    *(uint8_t*)0x7fff001ff21f = 0x0;
    *(uint8_t*)0x7fff001ff21e = 0x0;
    *(uint8_t*)0x7fff001ff21d = 0x0;
    *(uint8_t*)0x7fff001ff21c = 0x0;
    *(uint8_t*)0x7fff001ff21b = 0x0;
    *(uint8_t*)0x7fff001ff21a = 0x0;
    *(uint8_t*)0x7fff001ff219 = 0x0;
    *(uint128_t*)0x7fff001ff218 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t523;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff217 = v2316;
    *(uint8_t*)0x7fff001ff216 = v2317;
    *(uint8_t*)0x7fff001ff215 = v2318;
    *(uint8_t*)0x7fff001ff214 = v2319;
    *(uint8_t*)0x7fff001ff213 = v2320;
    *(uint8_t*)0x7fff001ff212 = v2321;
    *(uint8_t*)0x7fff001ff211 = v2322;
    *(uint8_t*)0x7fff001ff210 = v2323;
    *(uint8_t*)0x7fff001ff20f = v9622;
    *(uint8_t*)0x7fff001ff20e = v9623;
    *(uint8_t*)0x7fff001ff20d = v9624;
    *(uint8_t*)0x7fff001ff20c = v9625;
    *(uint8_t*)0x7fff001ff20b = v9626;
    *(uint8_t*)0x7fff001ff20a = v9627;
    *(uint8_t*)0x7fff001ff209 = v9628;
    *(uint128_t*)0x7fff001ff208 = v10866;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t524;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff207 = v9577;
    *(uint8_t*)0x7fff001ff206 = v9578;
    *(uint8_t*)0x7fff001ff205 = v9579;
    *(uint8_t*)0x7fff001ff204 = v9580;
    *(uint8_t*)0x7fff001ff203 = v9581;
    *(uint8_t*)0x7fff001ff202 = v9582;
    *(uint8_t*)0x7fff001ff201 = v9583;
    *(uint8_t*)0x7fff001ff1ff = v2275;
    *(uint8_t*)0x7fff001ff1fe = v2276;
    *(uint8_t*)0x7fff001ff1fd = v2277;
    *(uint8_t*)0x7fff001ff1fc = v2278;
    *(uint8_t*)0x7fff001ff1fb = v2279;
    *(uint8_t*)0x7fff001ff1fa = v2280;
    *(uint8_t*)0x7fff001ff1f9 = v2281;
    *(uint128_t*)0x7fff001ff1f8 = v10897;
    *(uint8_t*)0x7fff001ff1f7 = 0x0;
    *(uint8_t*)0x7fff001ff1f6 = 0x0;
    *(uint8_t*)0x7fff001ff1f5 = 0x0;
    *(uint8_t*)0x7fff001ff1f4 = 0x0;
    *(uint8_t*)0x7fff001ff1f3 = 0x0;
    *(uint8_t*)0x7fff001ff1f2 = 0x0;
    *(uint8_t*)0x7fff001ff1f1 = 0x0;
    *(uint8_t*)0x7fff001ff1f0 = 0x0;
    *(uint8_t*)0x7fff001ff1ef = 0x0;
    *(uint8_t*)0x7fff001ff1ee = 0x0;
    *(uint8_t*)0x7fff001ff1ed = 0x0;
    *(uint8_t*)0x7fff001ff1ec = 0x0;
    *(uint8_t*)0x7fff001ff1eb = 0x0;
    *(uint8_t*)0x7fff001ff1ea = 0x0;
    *(uint8_t*)0x7fff001ff1e9 = 0x0;
    *(uint128_t*)0x7fff001ff1e8 = 0x0;
    *(uint8_t*)0x7fff001ff1e7 = 0x0;
    *(uint8_t*)0x7fff001ff1e6 = 0x0;
    *(uint8_t*)0x7fff001ff1e5 = 0x0;
    *(uint8_t*)0x7fff001ff1e4 = 0x0;
    *(uint8_t*)0x7fff001ff1e3 = 0x0;
    *(uint8_t*)0x7fff001ff1e2 = 0x0;
    *(uint8_t*)0x7fff001ff1e1 = 0x0;
    *(uint8_t*)0x7fff001ff1e0 = 0x0;
    *(uint8_t*)0x7fff001ff1df = 0x0;
    *(uint8_t*)0x7fff001ff1de = 0x0;
    *(uint8_t*)0x7fff001ff1dd = 0x0;
    *(uint8_t*)0x7fff001ff1dc = 0x1;
    *(uint8_t*)0x7fff001ff1db = 0x7f;
    *(uint8_t*)0x7fff001ff1da = 0xff;
    *(uint8_t*)0x7fff001ff1d9 = 0xb6;
    *(uint128_t*)0x7fff001ff1d8 = 0x17fffb669;
    *(uint8_t*)0x7fff001ff1d7 = 0x0;
    *(uint8_t*)0x7fff001ff1d6 = 0x0;
    *(uint8_t*)0x7fff001ff1d5 = 0x0;
    *(uint8_t*)0x7fff001ff1d4 = 0x0;
    *(uint8_t*)0x7fff001ff1d3 = 0x0;
    *(uint8_t*)0x7fff001ff1d2 = 0x0;
    *(uint8_t*)0x7fff001ff1d1 = 0x0;
    *(uint8_t*)0x7fff001ff1d0 = 0x0;
    *(uint8_t*)0x7fff001ff1cf = 0x0;
    *(uint8_t*)0x7fff001ff1ce = 0x0;
    *(uint8_t*)0x7fff001ff1cd = 0x0;
    *(uint8_t*)0x7fff001ff1cc = 0x0;
    *(uint8_t*)0x7fff001ff1cb = 0x0;
    *(uint8_t*)0x7fff001ff1ca = 0x0;
    *(uint8_t*)0x7fff001ff1c9 = 0x0;
    *(uint128_t*)0x7fff001ff1c8 = 0x0;

    // 0x180390c5e: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t525;

    // 0x180390c63: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff1c7 = v9534;
    *(uint8_t*)0x7fff001ff1c6 = v9535;
    *(uint8_t*)0x7fff001ff1c5 = v9536;
    *(uint8_t*)0x7fff001ff1c4 = v9537;
    *(uint8_t*)0x7fff001ff1c3 = v9538;
    *(uint8_t*)0x7fff001ff1c2 = v9539;
    *(uint8_t*)0x7fff001ff1c1 = v9540;
    *(uint8_t*)0x7fff001ff1c0 = v9541;
    *(uint8_t*)0x7fff001ff1bf = v2146;
    *(uint8_t*)0x7fff001ff1be = v2147;
    *(uint8_t*)0x7fff001ff1bd = v2148;
    *(uint8_t*)0x7fff001ff1bc = v2149;
    *(uint8_t*)0x7fff001ff1bb = v2150;
    *(uint8_t*)0x7fff001ff1ba = v2151;
    *(uint8_t*)0x7fff001ff1b9 = v2152;
    *(uint128_t*)0x7fff001ff1b8 = v11018;
    *(uint8_t*)0x7fff001ff1b7 = 0x0;
    *(uint8_t*)0x7fff001ff1b6 = 0x0;
    *(uint8_t*)0x7fff001ff1b5 = 0x0;
    *(uint8_t*)0x7fff001ff1b4 = 0x0;
    *(uint8_t*)0x7fff001ff1b3 = 0x0;
    *(uint8_t*)0x7fff001ff1b2 = 0x0;
    *(uint8_t*)0x7fff001ff1b1 = 0x0;
    *(uint8_t*)0x7fff001ff1b0 = 0x0;
    *(uint8_t*)0x7fff001ff1af = 0x0;
    *(uint8_t*)0x7fff001ff1ae = 0x0;
    *(uint8_t*)0x7fff001ff1ad = 0x0;
    *(uint8_t*)0x7fff001ff1ac = 0x0;
    *(uint8_t*)0x7fff001ff1ab = 0x0;
    *(uint8_t*)0x7fff001ff1aa = 0x0;
    *(uint8_t*)0x7fff001ff1a9 = 0x0;
    *(uint128_t*)0x7fff001ff1a8 = 0x0;
    *(uint8_t*)0x7fff001ff1a7 = 0x0;
    *(uint8_t*)0x7fff001ff1a6 = 0x0;
    *(uint8_t*)0x7fff001ff1a5 = 0x0;
    *(uint8_t*)0x7fff001ff1a4 = 0x0;
    *(uint8_t*)0x7fff001ff1a3 = 0x0;
    *(uint8_t*)0x7fff001ff1a2 = 0x0;
    *(uint8_t*)0x7fff001ff1a1 = 0x0;
    *(uint8_t*)0x7fff001ff1a0 = 0x0;
    *(uint8_t*)0x7fff001ff19f = 0x0;
    *(uint8_t*)0x7fff001ff19e = 0x0;
    *(uint8_t*)0x7fff001ff19d = 0x0;
    *(uint8_t*)0x7fff001ff19c = 0x0;
    *(uint8_t*)0x7fff001ff19b = 0x0;
    *(uint8_t*)0x7fff001ff19a = 0x0;
    *(uint8_t*)0x7fff001ff199 = 0x0;
    *(uint128_t*)0x7fff001ff198 = 0x2;
    *(uint8_t*)0x7fff001ff197 = 0x0;
    *(uint8_t*)0x7fff001ff196 = 0x0;
    *(uint8_t*)0x7fff001ff195 = 0x0;
    *(uint8_t*)0x7fff001ff194 = 0x0;
    *(uint8_t*)0x7fff001ff193 = 0x0;
    *(uint8_t*)0x7fff001ff192 = 0x0;
    *(uint8_t*)0x7fff001ff191 = 0x0;
    *(uint8_t*)0x7fff001ff190 = 0x0;
    *(uint128_t*)0x7fff001ff188 = 0xc75f9867eb29ae28;

    // 0x18145d9b6: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001ff188 = v11163;

    // 0x18145d9c7: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff32f = 0x83;
    *(uint8_t*)0x7fff001ff32e = 0x85;
    *(uint8_t*)0x7fff001ff32d = 0xcd;
    *(uint8_t*)0x7fff001ff32c = 0x8b;
    *(uint8_t*)0x7fff001ff32b = 0xfc;
    *(uint8_t*)0x7fff001ff32a = 0x59;
    *(uint8_t*)0x7fff001ff329 = 0x4e;
    *(uint64_t*)0x7fff001ff328 = v11184;

    // 0x180b1757c: push rbp
    *(uint8_t*)0x7fff001ff177 = t526;
    *(uint8_t*)0x7fff001ff176 = t527;
    *(uint8_t*)0x7fff001ff175 = t528;
    *(uint8_t*)0x7fff001ff174 = t529;
    *(uint8_t*)0x7fff001ff173 = t530;
    *(uint8_t*)0x7fff001ff172 = t531;
    *(uint8_t*)0x7fff001ff171 = t532;
    *(uint64_t*)0x7fff001ff170 = v10323;

    // 0x180b1758f: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001ff0ff = t533;
    *(uint8_t*)0x7fff001ff0fe = t534;
    *(uint8_t*)0x7fff001ff0fd = t535;
    *(uint8_t*)0x7fff001ff0fc = t536;
    *(uint8_t*)0x7fff001ff0fb = t537;
    *(uint8_t*)0x7fff001ff0fa = t538;
    *(uint8_t*)0x7fff001ff0f9 = t539;
    *(uint64_t*)0x7fff001ff0f8 = v11245;

    // 0x180b175a3: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001ff167 = 0x83;
    *(uint8_t*)0x7fff001ff166 = 0x85;
    *(uint8_t*)0x7fff001ff165 = 0xcd;
    *(uint8_t*)0x7fff001ff164 = 0x8b;
    *(uint8_t*)0x7fff001ff163 = 0xfc;
    *(uint8_t*)0x7fff001ff162 = 0x59;
    *(uint8_t*)0x7fff001ff161 = 0x4e;
    *(uint64_t*)0x7fff001ff160 = v11260;

    // 0x180b175b3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe291224d62d4411d;

    // 0x180b175b9: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v11290;

    // 0x180b175ca: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfdc568aaf084bdd;

    // 0x180b175cd: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001ff16e = 0x0;

    // 0x180b175dd: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfaddd69b72325c46;

    // 0x180b175e3: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001ff107 = 0x0;
    *(uint8_t*)0x7fff001ff106 = 0x0;
    *(uint8_t*)0x7fff001ff105 = 0x0;
    *(uint8_t*)0x7fff001ff104 = 0x0;
    *(uint8_t*)0x7fff001ff103 = 0x0;
    *(uint8_t*)0x7fff001ff102 = 0x0;
    *(uint8_t*)0x7fff001ff101 = 0x0;
    *(uint64_t*)0x7fff001ff100 = v11334;

    // 0x180b175f3: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfaddd69b72325c45;

    // 0x180b175f9: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001ff0df = 0x0;
    *(uint8_t*)0x7fff001ff0de = 0x0;
    *(uint8_t*)0x7fff001ff0dd = 0x0;
    *(uint8_t*)0x7fff001ff0dc = 0x0;
    *(uint8_t*)0x7fff001ff0db = 0x0;
    *(uint8_t*)0x7fff001ff0da = 0x0;
    *(uint8_t*)0x7fff001ff0d9 = 0x0;
    *(uint64_t*)0x7fff001ff0d8 = v11364;

    // 0x180b1760c: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe291224d62d4411e;

    // 0x180b17612: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001ff13f = 0x0;
    *(uint8_t*)0x7fff001ff13e = 0x0;
    *(uint8_t*)0x7fff001ff13d = 0x0;
    *(uint8_t*)0x7fff001ff13c = 0x0;
    *(uint8_t*)0x7fff001ff13b = 0x0;
    *(uint8_t*)0x7fff001ff13a = 0x0;
    *(uint8_t*)0x7fff001ff139 = 0x0;
    *(uint64_t*)0x7fff001ff138 = v11394;

    // 0x180b17620: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xfdc568aaf084bde;

    // 0x180b1762b: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001ff15f = 0x0;
    *(uint8_t*)0x7fff001ff15e = 0x0;
    *(uint8_t*)0x7fff001ff15d = 0x0;
    *(uint8_t*)0x7fff001ff15c = 0x0;
    *(uint64_t*)0x7fff001ff158 = v11419;

    // 0x180b1765e: cmp r8, 0x5c
    *(bytes<0>*)<sym> = t540;

    // 0x180b17662: mov edi, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x180b17664: adc edi, 0
    *(bytes<0>*)<sym> = t542;

    // 0x180b176dd: cmp r10, rcx
    *(bytes<0>*)<sym> = t543;

    // 0x180b176e4: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001ff16d = t544;
    *(uint8_t*)0x7fff001ff16d = t544;

    // 0x180b17717: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001ff12f = t545;
    *(uint8_t*)0x7fff001ff12e = t546;
    *(uint8_t*)0x7fff001ff12d = t547;
    *(uint8_t*)0x7fff001ff12c = t548;
    *(uint8_t*)0x7fff001ff12b = t549;
    *(uint8_t*)0x7fff001ff12a = t550;
    *(uint8_t*)0x7fff001ff129 = t551;
    *(uint64_t*)0x7fff001ff128 = v11558;

    // 0x180b17728: cmp r11, rcx
    *(bytes<0>*)<sym> = t552;

    // 0x180b17732: mov qword ptr [rbp - 0x1b0], r9
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v11732;

    // 0x180b17765: mov ecx, r15d
    *(bytes<0>*)<sym> = t553;

    // 0x180b17778: cmp r11, r9
    *(bytes<0>*)<sym> = t554;

    // 0x180b17785: mov dword ptr [rbp - 0xa4], r9d
    *(uint8_t*)0x7fff001ff0cf = 0x0;
    *(uint8_t*)0x7fff001ff0ce = 0x0;
    *(uint8_t*)0x7fff001ff0cd = 0x0;
    *(uint8_t*)0x7fff001ff0cc = t555;
    *(uint32_t*)0x7fff001ff0cc = t556;

    // 0x180b1778c: movzx ecx, cl
    *(bytes<0>*)<sym> = t557;
    *(bytes<0>*)<sym> = t558;

    // 0x180b1778f: and ecx, r9d
    *(bytes<0>*)<sym> = t559;

    // 0x180b177b0: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001ff08f = 0x88;
    *(uint8_t*)0x7fff001ff08e = 0x65;
    *(uint8_t*)0x7fff001ff08d = 0x6b;
    *(uint8_t*)0x7fff001ff08c = 0x80;
    *(uint8_t*)0x7fff001ff08b = 0xb3;
    *(uint8_t*)0x7fff001ff08a = 0xfc;
    *(uint8_t*)0x7fff001ff089 = 0xbe;
    *(uint64_t*)0x7fff001ff088 = v11882;

    // 0x180b177bc: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001ff130 = v11895;

    // 0x180b177c5: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x1;
    *(uint8_t*)0x7fff001fefb3 = 0x7f;
    *(uint8_t*)0x7fff001fefb2 = 0xff;
    *(uint8_t*)0x7fff001fefb1 = 0xb6;
    *(uint64_t*)0x7fff001fefb0 = v11908;

    // 0x180b177d1: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001ff0ef = t560;
    *(uint8_t*)0x7fff001ff0ee = t561;
    *(uint8_t*)0x7fff001ff0ed = t562;
    *(uint8_t*)0x7fff001ff0ec = t563;
    *(uint8_t*)0x7fff001ff0eb = t564;
    *(uint8_t*)0x7fff001ff0ea = t565;
    *(uint8_t*)0x7fff001ff0e9 = t566;
    *(uint64_t*)0x7fff001ff0e8 = v11921;

    // 0x180b177e0: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001ff007 = t567;
    *(uint8_t*)0x7fff001ff006 = t568;
    *(uint8_t*)0x7fff001ff005 = t569;
    *(uint8_t*)0x7fff001ff004 = t570;
    *(uint8_t*)0x7fff001ff003 = t571;
    *(uint8_t*)0x7fff001ff002 = t572;
    *(uint8_t*)0x7fff001ff001 = t573;
    *(uint64_t*)0x7fff001ff000 = v11934;

    // 0x180b177ef: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001ff0af = 0x0;
    *(uint8_t*)0x7fff001ff0ae = 0x0;
    *(uint8_t*)0x7fff001ff0ad = 0x0;
    *(uint8_t*)0x7fff001ff0ac = 0x0;
    *(uint8_t*)0x7fff001ff0ab = 0x0;
    *(uint8_t*)0x7fff001ff0aa = 0x0;
    *(uint8_t*)0x7fff001ff0a9 = 0x0;
    *(uint64_t*)0x7fff001ff0a8 = v11947;

    // 0x180b177fe: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001ff097 = 0x0;
    *(uint8_t*)0x7fff001ff096 = 0x0;
    *(uint8_t*)0x7fff001ff095 = 0x7f;
    *(uint8_t*)0x7fff001ff094 = 0xff;
    *(uint8_t*)0x7fff001ff093 = 0x0;
    *(uint8_t*)0x7fff001ff092 = 0x1f;
    *(uint8_t*)0x7fff001ff091 = 0xf0;
    *(uint64_t*)0x7fff001ff090 = v11960;

    // 0x180b1780d: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001ff0a7 = 0x0;
    *(uint8_t*)0x7fff001ff0a6 = 0x0;
    *(uint8_t*)0x7fff001ff0a5 = 0x0;
    *(uint8_t*)0x7fff001ff0a4 = 0x0;
    *(uint8_t*)0x7fff001ff0a3 = 0x0;
    *(uint8_t*)0x7fff001ff0a2 = 0x0;
    *(uint8_t*)0x7fff001ff0a1 = 0x0;
    *(uint64_t*)0x7fff001ff0a0 = v11973;

    // 0x180b1781c: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001ff0e7 = 0x0;
    *(uint8_t*)0x7fff001ff0e6 = 0x0;
    *(uint8_t*)0x7fff001ff0e5 = 0x0;
    *(uint8_t*)0x7fff001ff0e4 = 0x0;
    *(uint8_t*)0x7fff001ff0e3 = 0x0;
    *(uint8_t*)0x7fff001ff0e2 = 0x0;
    *(uint8_t*)0x7fff001ff0e1 = 0x0;
    *(uint64_t*)0x7fff001ff0e0 = v11986;

    // 0x180b1782b: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001ff09f = 0x0;
    *(uint8_t*)0x7fff001ff09e = 0x0;
    *(uint8_t*)0x7fff001ff09d = 0x0;
    *(uint8_t*)0x7fff001ff09c = 0x0;
    *(uint8_t*)0x7fff001ff09b = 0x0;
    *(uint8_t*)0x7fff001ff09a = 0x0;
    *(uint8_t*)0x7fff001ff099 = 0x0;
    *(uint64_t*)0x7fff001ff098 = v11999;

    // 0x180b1783a: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001ff0b7 = 0x0;
    *(uint8_t*)0x7fff001ff0b6 = 0x0;
    *(uint8_t*)0x7fff001ff0b5 = 0x0;
    *(uint8_t*)0x7fff001ff0b4 = 0x0;
    *(uint8_t*)0x7fff001ff0b3 = 0x0;
    *(uint8_t*)0x7fff001ff0b2 = 0x0;
    *(uint8_t*)0x7fff001ff0b1 = 0x0;
    *(uint64_t*)0x7fff001ff0b0 = v12012;

    // 0x180b17849: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint64_t*)0x7fff001fefe8 = v12025;

    // 0x180b17858: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint64_t*)0x7fff001fefd8 = v12038;

    // 0x180b17867: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint64_t*)0x7fff001fefe0 = v12051;

    // 0x180b17876: mov qword ptr [rbp - 0x178], rcx
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint64_t*)0x7fff001feff8 = v12064;

    // 0x180b17885: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001ff148 = v12079;

    // 0x180b178a6: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001feff7 = 0x6;
    *(uint8_t*)0x7fff001feff6 = 0xa0;
    *(uint8_t*)0x7fff001feff5 = 0xab;
    *(uint8_t*)0x7fff001feff4 = 0x30;
    *(uint8_t*)0x7fff001feff3 = 0x65;
    *(uint8_t*)0x7fff001feff2 = 0xc5;
    *(uint8_t*)0x7fff001feff1 = 0x99;
    *(uint64_t*)0x7fff001feff0 = v12107;

    // 0x180b178bc: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fefd7 = 0xe8;
    *(uint8_t*)0x7fff001fefd6 = 0xfc;
    *(uint8_t*)0x7fff001fefd5 = 0x78;
    *(uint8_t*)0x7fff001fefd4 = 0x38;
    *(uint8_t*)0x7fff001fefd3 = 0xdf;
    *(uint8_t*)0x7fff001fefd2 = 0xb5;
    *(uint8_t*)0x7fff001fefd1 = 0x7b;
    *(uint64_t*)0x7fff001fefd0 = v12134;

    // 0x180b178c7: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fefcf = 0xff;
    *(uint8_t*)0x7fff001fefce = 0xff;
    *(uint8_t*)0x7fff001fefcd = 0xff;
    *(uint8_t*)0x7fff001fefcc = 0xff;
    *(uint8_t*)0x7fff001fefcb = 0xff;
    *(uint8_t*)0x7fff001fefca = 0xff;
    *(uint8_t*)0x7fff001fefc9 = 0xff;
    *(uint64_t*)0x7fff001fefc8 = v12153;

    // 0x180b178f3: cmp rsi, r13
    *(bytes<0>*)<sym> = t574;

    // 0x180b178f6: mov edi, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x180b178f8: adc edi, 0
    *(bytes<0>*)<sym> = t575;

    // 0x180b17930: cmp rsi, 0x40
    *(bytes<0>*)<sym> = t576;

    // 0x180b17934: mov edi, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x180b17936: adc edi, 0
    *(bytes<0>*)<sym> = t577;

    // 0x180b17967: cmp rsi, 0x30
    *(bytes<0>*)<sym> = t578;

    // 0x180b1796b: mov edi, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x180b1796d: adc edi, 0
    *(bytes<0>*)<sym> = t579;

    // 0x180b17998: cmp rsi, 0x20
    *(bytes<0>*)<sym> = t580;

    // 0x180b1799c: mov r9d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x180b1799f: adc r9d, 0
    *(bytes<0>*)<sym> = t581;

    // 0x180b179d2: cmp rsi, r13
    *(bytes<0>*)<sym> = t582;

    // 0x180b179d5: adc ebx, 0
    *(bytes<0>*)<sym> = t583;

    // 0x180b179e5: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001ff11f = t584;
    *(uint8_t*)0x7fff001ff11e = t585;
    *(uint8_t*)0x7fff001ff11d = t586;
    *(uint8_t*)0x7fff001ff11c = t587;
    *(uint8_t*)0x7fff001ff11b = t588;
    *(uint8_t*)0x7fff001ff11a = t589;
    *(uint8_t*)0x7fff001ff119 = t590;
    *(uint64_t*)0x7fff001ff118 = v12652;

    // 0x180b17a0d: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001ff157 = t591;
    *(uint8_t*)0x7fff001ff156 = t592;
    *(uint8_t*)0x7fff001ff155 = t593;
    *(uint8_t*)0x7fff001ff154 = t594;
    *(uint8_t*)0x7fff001ff153 = t595;
    *(uint8_t*)0x7fff001ff152 = t596;
    *(uint8_t*)0x7fff001ff151 = t597;
    *(uint64_t*)0x7fff001ff150 = v12718;

    // 0x180b17a14: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001ff147 = t598;
    *(uint8_t*)0x7fff001ff146 = t599;
    *(uint8_t*)0x7fff001ff145 = t600;
    *(uint8_t*)0x7fff001ff144 = t601;
    *(uint8_t*)0x7fff001ff143 = t602;
    *(uint8_t*)0x7fff001ff142 = t603;
    *(uint8_t*)0x7fff001ff141 = t604;
    *(uint64_t*)0x7fff001ff140 = v12680;

    // 0x180b17a21: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001ff10f = v10425;
    *(uint8_t*)0x7fff001ff10e = v10426;
    *(uint8_t*)0x7fff001ff10d = v10427;
    *(uint8_t*)0x7fff001ff10c = v10428;
    *(uint8_t*)0x7fff001ff10b = v10429;
    *(uint8_t*)0x7fff001ff10a = v10430;
    *(uint8_t*)0x7fff001ff109 = v10431;
    *(uint64_t*)0x7fff001ff108 = v11448;

    // 0x180b17ac7: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001ff117 = 0x23;
    *(uint8_t*)0x7fff001ff116 = 0x6c;
    *(uint8_t*)0x7fff001ff115 = 0xb1;
    *(uint8_t*)0x7fff001ff114 = 0x4e;
    *(uint8_t*)0x7fff001ff113 = 0x7;
    *(uint8_t*)0x7fff001ff112 = 0x4f;
    *(uint8_t*)0x7fff001ff111 = 0xf5;
    *(uint64_t*)0x7fff001ff110 = v12959;

    // 0x180b17b02: add qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001ff157 = t605;
    *(uint8_t*)0x7fff001ff156 = t606;
    *(uint8_t*)0x7fff001ff155 = t607;
    *(uint8_t*)0x7fff001ff154 = t608;
    *(uint8_t*)0x7fff001ff153 = t609;
    *(uint8_t*)0x7fff001ff152 = t610;
    *(uint8_t*)0x7fff001ff151 = t611;
    *(uint64_t*)0x7fff001ff150 = t217;

    // 0x180b17b15: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001ff120 = v13055;

    // 0x180b17b19: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x7f;
    *(uint8_t*)0x7fff001ff00c = 0xff;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x1f;
    *(uint8_t*)0x7fff001ff009 = 0xf1;
    *(uint64_t*)0x7fff001ff008 = v11140;

    // 0x180b17b63: cmp r8, rax
    *(bytes<0>*)<sym> = v13137;

    // 0x180b17bab: cmp rdi, r8
    *(bytes<0>*)<sym> = v13200;

    // 0x180b17bb8: movdqu xmmword ptr [r15 + rdx], xmm0
    *(uint8_t*)0x7fff001ff07f = 0xff;
    *(uint8_t*)0x7fff001ff07e = 0xff;
    *(uint8_t*)0x7fff001ff07d = 0xff;
    *(uint8_t*)0x7fff001ff07c = 0xff;
    *(uint8_t*)0x7fff001ff07b = 0xff;
    *(uint8_t*)0x7fff001ff07a = 0xff;
    *(uint8_t*)0x7fff001ff079 = 0xff;
    *(uint8_t*)0x7fff001ff078 = 0xff;
    *(uint128_t*)0x7fff001ff070 = 0xffffffffffffffffe8fc7838dfb57b7e;

    // 0x180b17bc8: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint64_t*)0x7fff001ff010 = v13329;

    // 0x180b17bfb: cmp rcx, rsi
    *(bytes<0>*)<sym> = v13386;

    // 0x180b17d6f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x711af0c7a837876a;

    // 0x180b17d7f: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001ff14f = 0x0;
    *(uint8_t*)0x7fff001ff14e = 0x0;
    *(uint8_t*)0x7fff001ff14d = 0x0;
    *(uint8_t*)0x7fff001ff14c = 0x0;
    *(uint8_t*)0x7fff001ff14b = 0x0;
    *(uint8_t*)0x7fff001ff14a = 0x0;
    *(uint8_t*)0x7fff001ff149 = 0x0;
    *(uint64_t*)0x7fff001ff148 = v13838;

    // 0x180b17e1d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001ff027 = 0x39;
    *(uint8_t*)0x7fff001ff026 = 0xaa;
    *(uint8_t*)0x7fff001ff025 = 0xee;
    *(uint8_t*)0x7fff001ff024 = 0xc;
    *(uint8_t*)0x7fff001ff023 = 0x4d;
    *(uint8_t*)0x7fff001ff022 = 0x8f;
    *(uint8_t*)0x7fff001ff021 = 0xd1;
    *(uint64_t*)0x7fff001ff020 = v14013;

    // 0x180b17e3b: mov qword ptr [rbp - 0x148], r10
    *(uint8_t*)0x7fff001ff02f = 0xcf;
    *(uint8_t*)0x7fff001ff02e = 0x2b;
    *(uint8_t*)0x7fff001ff02d = 0xaa;
    *(uint8_t*)0x7fff001ff02c = 0x16;
    *(uint8_t*)0x7fff001ff02b = 0x36;
    *(uint8_t*)0x7fff001ff02a = 0x77;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v14053;

    // 0x180b17e50: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001ff157 = 0x0;
    *(uint8_t*)0x7fff001ff156 = 0x0;
    *(uint8_t*)0x7fff001ff155 = 0x0;
    *(uint8_t*)0x7fff001ff154 = 0x0;
    *(uint8_t*)0x7fff001ff153 = 0x0;
    *(uint8_t*)0x7fff001ff152 = 0x0;
    *(uint8_t*)0x7fff001ff151 = 0x0;
    *(uint64_t*)0x7fff001ff150 = v14079;

    // 0x180b17eaf: mov qword ptr [rbp - 0x140], r9
    *(uint8_t*)0x7fff001ff037 = 0x65;
    *(uint8_t*)0x7fff001ff036 = 0xd1;
    *(uint8_t*)0x7fff001ff035 = 0x49;
    *(uint8_t*)0x7fff001ff034 = 0x3a;
    *(uint8_t*)0x7fff001ff033 = 0x22;
    *(uint8_t*)0x7fff001ff032 = 0xdd;
    *(uint8_t*)0x7fff001ff031 = 0x9f;
    *(uint64_t*)0x7fff001ff030 = v14196;

    // 0x180b17ee7: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001ff11f = 0x0;
    *(uint8_t*)0x7fff001ff11e = 0x0;
    *(uint8_t*)0x7fff001ff11d = 0x0;
    *(uint8_t*)0x7fff001ff11c = 0x0;
    *(uint8_t*)0x7fff001ff11b = 0x0;
    *(uint8_t*)0x7fff001ff11a = 0x0;
    *(uint8_t*)0x7fff001ff119 = 0x0;
    *(uint64_t*)0x7fff001ff118 = v14260;

    // 0x180b17f7d: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001ff15b = 0x0;
    *(uint8_t*)0x7fff001ff15a = 0x0;
    *(uint8_t*)0x7fff001ff159 = 0x0;
    *(uint32_t*)0x7fff001ff158 = 0x0;

    // 0x180b17fb3: mov qword ptr [rcx + r14], rdx
    *(uint8_t*)0x7fff001ff077 = 0x0;
    *(uint8_t*)0x7fff001ff076 = 0x0;
    *(uint8_t*)0x7fff001ff075 = 0x0;
    *(uint8_t*)0x7fff001ff074 = 0x0;
    *(uint8_t*)0x7fff001ff073 = 0x0;
    *(uint8_t*)0x7fff001ff072 = 0x0;
    *(uint8_t*)0x7fff001ff071 = 0x0;
    *(uint64_t*)0x7fff001ff070 = v13444;

    // 0x180b17fd3: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001ff127 = 0x0;
    *(uint8_t*)0x7fff001ff126 = 0x0;
    *(uint8_t*)0x7fff001ff125 = 0x0;
    *(uint8_t*)0x7fff001ff124 = 0x0;
    *(uint8_t*)0x7fff001ff123 = 0x0;
    *(uint8_t*)0x7fff001ff122 = 0x0;
    *(uint8_t*)0x7fff001ff121 = 0x0;
    *(uint64_t*)0x7fff001ff120 = v14551;

    // 0x180b18064: mov qword ptr [rbp - 0x158], rdi
    *(uint8_t*)0x7fff001ff01f = t612;
    *(uint8_t*)0x7fff001ff01e = t613;
    *(uint8_t*)0x7fff001ff01d = t614;
    *(uint8_t*)0x7fff001ff01c = t615;
    *(uint8_t*)0x7fff001ff01b = t616;
    *(uint8_t*)0x7fff001ff01a = t617;
    *(uint8_t*)0x7fff001ff019 = t618;
    *(uint64_t*)0x7fff001ff018 = v14721;

    // 0x180b18072: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001ff0bf = 0x0;
    *(uint8_t*)0x7fff001ff0be = 0x0;
    *(uint8_t*)0x7fff001ff0bd = 0x0;
    *(uint8_t*)0x7fff001ff0bc = 0x0;
    *(uint8_t*)0x7fff001ff0bb = 0x0;
    *(uint8_t*)0x7fff001ff0ba = 0x0;
    *(uint8_t*)0x7fff001ff0b9 = 0x0;
    *(uint64_t*)0x7fff001ff0b8 = v14741;

    // 0x180b18090: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001ff0f0 = v14662;

    // 0x180b1810f: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001ff04f = 0x5a;
    *(uint8_t*)0x7fff001ff04e = 0x96;
    *(uint8_t*)0x7fff001ff04d = 0xa8;
    *(uint8_t*)0x7fff001ff04c = 0x51;
    *(uint8_t*)0x7fff001ff04b = 0xc4;
    *(uint8_t*)0x7fff001ff04a = 0xe3;
    *(uint8_t*)0x7fff001ff049 = 0xc4;
    *(uint64_t*)0x7fff001ff048 = v14923;

    // 0x180b18149: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001ff147 = 0x0;
    *(uint8_t*)0x7fff001ff146 = 0x0;
    *(uint8_t*)0x7fff001ff145 = 0x0;
    *(uint8_t*)0x7fff001ff144 = 0x0;
    *(uint8_t*)0x7fff001ff143 = 0x0;
    *(uint8_t*)0x7fff001ff142 = 0x0;
    *(uint8_t*)0x7fff001ff141 = 0x0;
    *(uint64_t*)0x7fff001ff140 = v14996;

    // 0x180b18166: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v15041;

    // 0x180b181a9: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001ff057 = 0x48;
    *(uint8_t*)0x7fff001ff056 = 0x3;
    *(uint8_t*)0x7fff001ff055 = 0x6d;
    *(uint8_t*)0x7fff001ff054 = 0xdf;
    *(uint8_t*)0x7fff001ff053 = 0xef;
    *(uint8_t*)0x7fff001ff052 = 0x4b;
    *(uint8_t*)0x7fff001ff051 = 0xb3;
    *(uint64_t*)0x7fff001ff050 = v15114;

    // 0x180b181be: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001ff0d3 = 0x0;
    *(uint8_t*)0x7fff001ff0d2 = 0x0;
    *(uint8_t*)0x7fff001ff0d1 = 0x0;
    *(uint8_t*)0x7fff001ff0d0 = 0x1;
    *(uint32_t*)0x7fff001ff0d0 = 0x1;

    // 0x180b18229: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001ff137 = 0x0;
    *(uint8_t*)0x7fff001ff136 = 0x0;
    *(uint8_t*)0x7fff001ff135 = 0x0;
    *(uint8_t*)0x7fff001ff134 = 0x0;
    *(uint8_t*)0x7fff001ff133 = 0x0;
    *(uint8_t*)0x7fff001ff132 = 0x0;
    *(uint8_t*)0x7fff001ff131 = 0x0;
    *(uint64_t*)0x7fff001ff130 = v15272;

    // 0x180b18252: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x4a794f358e503835;

    // 0x180b18259: mov byte ptr [rbp - 1], r12b
    *(uint8_t*)0x7fff001ff16f = 0x0;

    // 0x180b1829c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x489f6beba5e30191;

    // 0x180b182a6: mov qword ptr [rbp - 0x138], r10
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v15414;

    // 0x180b182ba: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001ff0c7 = 0x0;
    *(uint8_t*)0x7fff001ff0c6 = 0x0;
    *(uint8_t*)0x7fff001ff0c5 = 0x0;
    *(uint8_t*)0x7fff001ff0c4 = 0x0;
    *(uint8_t*)0x7fff001ff0c3 = 0x0;
    *(uint8_t*)0x7fff001ff0c2 = 0x0;
    *(uint8_t*)0x7fff001ff0c1 = 0x0;
    *(uint64_t*)0x7fff001ff0c0 = v15341;

    // 0x180b182f8: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x5e61fb8631a282cd;

    // 0x180b182fe: mov dword ptr [rbp - 0x9c], ebx
    *(uint8_t*)0x7fff001ff0d7 = 0x0;
    *(uint8_t*)0x7fff001ff0d6 = 0x0;
    *(uint8_t*)0x7fff001ff0d5 = 0x0;
    *(uint8_t*)0x7fff001ff0d4 = 0x0;
    *(uint32_t*)0x7fff001ff0d4 = 0x0;

    // 0x180b1836e: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001ff06f = 0x0;
    *(uint8_t*)0x7fff001ff06e = 0x0;
    *(uint8_t*)0x7fff001ff06d = 0x0;
    *(uint8_t*)0x7fff001ff06c = 0x0;
    *(uint8_t*)0x7fff001ff06b = 0x0;
    *(uint8_t*)0x7fff001ff06a = 0x0;
    *(uint8_t*)0x7fff001ff069 = 0x0;
    *(uint64_t*)0x7fff001ff068 = v15666;

    // 0x180b18378: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001ff12f = 0x33;
    *(uint8_t*)0x7fff001ff12e = 0x4c;
    *(uint8_t*)0x7fff001ff12d = 0x5c;
    *(uint8_t*)0x7fff001ff12c = 0xb4;
    *(uint8_t*)0x7fff001ff12b = 0x75;
    *(uint8_t*)0x7fff001ff12a = 0x65;
    *(uint8_t*)0x7fff001ff129 = 0xc;
    *(uint64_t*)0x7fff001ff128 = v15690;

    // 0x180b18395: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0x0;
    *(uint8_t*)0x7fff001ff0ed = 0x0;
    *(uint8_t*)0x7fff001ff0ec = 0x0;
    *(uint8_t*)0x7fff001ff0eb = 0x0;
    *(uint8_t*)0x7fff001ff0ea = 0x0;
    *(uint8_t*)0x7fff001ff0e9 = 0x0;
    *(uint64_t*)0x7fff001ff0e8 = v15723;

    // 0x180b183fa: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001ff05f = 0xbb;
    *(uint8_t*)0x7fff001ff05e = 0xbb;
    *(uint8_t*)0x7fff001ff05d = 0x64;
    *(uint8_t*)0x7fff001ff05c = 0x6d;
    *(uint8_t*)0x7fff001ff05b = 0x1b;
    *(uint8_t*)0x7fff001ff05a = 0x5;
    *(uint8_t*)0x7fff001ff059 = 0xd8;
    *(uint64_t*)0x7fff001ff058 = v15818;

    // 0x180b18495: mov qword ptr [rbp - 0x110], r14
    *(uint8_t*)0x7fff001ff067 = 0xbb;
    *(uint8_t*)0x7fff001ff066 = 0xbb;
    *(uint8_t*)0x7fff001ff065 = 0x64;
    *(uint8_t*)0x7fff001ff064 = 0x6d;
    *(uint8_t*)0x7fff001ff063 = 0x1b;
    *(uint8_t*)0x7fff001ff062 = 0x5;
    *(uint8_t*)0x7fff001ff061 = 0xd8;
    *(uint64_t*)0x7fff001ff060 = v15993;

    // 0x180b184cc: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001ff0f7 = 0x0;
    *(uint8_t*)0x7fff001ff0f6 = 0x0;
    *(uint8_t*)0x7fff001ff0f5 = 0x0;
    *(uint8_t*)0x7fff001ff0f4 = 0x0;
    *(uint8_t*)0x7fff001ff0f3 = 0x0;
    *(uint8_t*)0x7fff001ff0f2 = 0x0;
    *(uint8_t*)0x7fff001ff0f1 = 0x0;
    *(uint64_t*)0x7fff001ff0f0 = v16049;

    // 0x180b184d4: cmp r12, r11
    *(bytes<0>*)<sym> = v16040;

    // 0x180b185c9: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b185d2: cmp r11, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b1866c: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001ff0ff = 0x0;
    *(uint8_t*)0x7fff001ff0fe = 0x0;
    *(uint8_t*)0x7fff001ff0fd = 0x0;
    *(uint8_t*)0x7fff001ff0fc = 0x0;
    *(uint8_t*)0x7fff001ff0fb = 0x0;
    *(uint8_t*)0x7fff001ff0fa = 0x0;
    *(uint8_t*)0x7fff001ff0f9 = 0x0;
    *(uint64_t*)0x7fff001ff0f8 = v16602;

    // 0x180b186df: cmp r12, rax
    *(bytes<0>*)<sym> = 0xfffffff9bab12a9d;

    // 0x180b1872f: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001ff18f = 0x33;
    *(uint8_t*)0x7fff001ff18e = 0x4c;
    *(uint8_t*)0x7fff001ff18d = 0x5c;
    *(uint8_t*)0x7fff001ff18c = 0xb4;
    *(uint8_t*)0x7fff001ff18b = 0x75;
    *(uint8_t*)0x7fff001ff18a = 0x65;
    *(uint8_t*)0x7fff001ff189 = 0xc;
    *(uint64_t*)0x7fff001ff188 = v16825;

    // 0x180b18733: mov qword ptr [r12 + 0x78], r14
    *(uint8_t*)0x7fff001ff207 = t619;
    *(uint8_t*)0x7fff001ff206 = t620;
    *(uint8_t*)0x7fff001ff205 = t621;
    *(uint8_t*)0x7fff001ff204 = t622;
    *(uint8_t*)0x7fff001ff203 = t623;
    *(uint8_t*)0x7fff001ff202 = t624;
    *(uint8_t*)0x7fff001ff201 = t625;
    *(uint64_t*)0x7fff001ff200 = v16133;

    // 0x180b18738: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001ff20f = t626;
    *(uint8_t*)0x7fff001ff20e = t627;
    *(uint8_t*)0x7fff001ff20d = t628;
    *(uint8_t*)0x7fff001ff20c = t629;
    *(uint8_t*)0x7fff001ff20b = t630;
    *(uint8_t*)0x7fff001ff20a = t631;
    *(uint8_t*)0x7fff001ff209 = t632;
    *(uint64_t*)0x7fff001ff208 = v16463;

    // 0x180b18744: mov qword ptr [r12 + 0xa0], rdi
    *(uint8_t*)0x7fff001ff22f = 0x0;
    *(uint8_t*)0x7fff001ff22e = 0x0;
    *(uint8_t*)0x7fff001ff22d = 0x0;
    *(uint8_t*)0x7fff001ff22c = 0x0;
    *(uint8_t*)0x7fff001ff22b = 0x0;
    *(uint8_t*)0x7fff001ff22a = 0x0;
    *(uint8_t*)0x7fff001ff229 = 0x0;
    *(uint64_t*)0x7fff001ff228 = v16860;

    // 0x180b1874c: mov qword ptr [r12 + 0xb8], rcx
    *(uint8_t*)0x7fff001ff247 = t633;
    *(uint8_t*)0x7fff001ff246 = t634;
    *(uint8_t*)0x7fff001ff245 = t635;
    *(uint8_t*)0x7fff001ff244 = t636;
    *(uint8_t*)0x7fff001ff243 = t637;
    *(uint8_t*)0x7fff001ff242 = t638;
    *(uint8_t*)0x7fff001ff241 = t639;
    *(uint64_t*)0x7fff001ff240 = v16695;

    // 0x180b18754: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001ff287 = 0x0;
    *(uint8_t*)0x7fff001ff286 = 0x0;
    *(uint8_t*)0x7fff001ff285 = 0x0;
    *(uint8_t*)0x7fff001ff284 = 0x0;
    *(uint8_t*)0x7fff001ff283 = 0x0;
    *(uint8_t*)0x7fff001ff282 = 0x0;
    *(uint8_t*)0x7fff001ff281 = 0x0;
    *(uint64_t*)0x7fff001ff280 = v16787;

    // 0x180b1877c: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001ff2af = 0x0;
    *(uint8_t*)0x7fff001ff2ae = 0x0;
    *(uint8_t*)0x7fff001ff2ad = 0x0;
    *(uint8_t*)0x7fff001ff2ac = 0x0;
    *(uint8_t*)0x7fff001ff2ab = 0x0;
    *(uint8_t*)0x7fff001ff2aa = 0x0;
    *(uint8_t*)0x7fff001ff2a9 = 0x0;
    *(uint64_t*)0x7fff001ff2a8 = v16926;

    // 0x180b187bf: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b187e0: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001ff2c7 = 0x0;
    *(uint8_t*)0x7fff001ff2c6 = 0x0;
    *(uint8_t*)0x7fff001ff2c5 = 0x0;
    *(uint8_t*)0x7fff001ff2c4 = 0x0;
    *(uint8_t*)0x7fff001ff2c3 = 0x0;
    *(uint8_t*)0x7fff001ff2c2 = 0x0;
    *(uint8_t*)0x7fff001ff2c1 = 0x0;
    *(uint64_t*)0x7fff001ff2c0 = v17042;

    // 0x180b1883a: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001ff2ff = v10425;
    *(uint8_t*)0x7fff001ff2fe = v10426;
    *(uint8_t*)0x7fff001ff2fd = v10427;
    *(uint8_t*)0x7fff001ff2fc = v10428;
    *(uint8_t*)0x7fff001ff2fb = v10429;
    *(uint8_t*)0x7fff001ff2fa = v10430;
    *(uint8_t*)0x7fff001ff2f9 = v10431;
    *(uint64_t*)0x7fff001ff2f8 = v17169;

    // 0x180b1886f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180b188be: mov qword ptr [r12 + 0x178], rdx
    *(uint8_t*)0x7fff001ff307 = 0x0;
    *(uint8_t*)0x7fff001ff306 = 0x0;
    *(uint8_t*)0x7fff001ff305 = 0x0;
    *(uint8_t*)0x7fff001ff304 = 0x0;
    *(uint8_t*)0x7fff001ff303 = 0x0;
    *(uint8_t*)0x7fff001ff302 = 0x0;
    *(uint8_t*)0x7fff001ff301 = 0x0;
    *(uint64_t*)0x7fff001ff300 = v17285;

    // 0x180b188dd: mov edx, dword ptr [rbp - 0xa4]
    *(bytes<0>*)<sym> = t556;

    // 0x180b18940: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001ff30f = 0x0;
    *(uint8_t*)0x7fff001ff30e = 0x0;
    *(uint8_t*)0x7fff001ff30d = 0x0;
    *(uint8_t*)0x7fff001ff30c = 0x0;
    *(uint8_t*)0x7fff001ff30b = 0x0;
    *(uint8_t*)0x7fff001ff30a = 0x0;
    *(uint8_t*)0x7fff001ff309 = 0x0;
    *(uint64_t*)0x7fff001ff308 = v17479;

    // 0x180b18948: mov qword ptr [r12 + 0x188], rdx
    *(uint8_t*)0x7fff001ff317 = 0x0;
    *(uint8_t*)0x7fff001ff316 = 0x0;
    *(uint8_t*)0x7fff001ff315 = 0x0;
    *(uint8_t*)0x7fff001ff314 = 0x0;
    *(uint8_t*)0x7fff001ff313 = 0x0;
    *(uint8_t*)0x7fff001ff312 = 0x0;
    *(uint8_t*)0x7fff001ff311 = 0x0;
    *(uint64_t*)0x7fff001ff310 = v17487;

    // 0x180b18968: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001ff327 = t640;
    *(uint8_t*)0x7fff001ff326 = t641;
    *(uint8_t*)0x7fff001ff325 = t642;
    *(uint8_t*)0x7fff001ff324 = t643;
    *(uint8_t*)0x7fff001ff323 = t644;
    *(uint8_t*)0x7fff001ff322 = t645;
    *(uint8_t*)0x7fff001ff321 = t646;
    *(uint64_t*)0x7fff001ff320 = v17527;

    // 0x1804018a2: call 0x180390039
    *(uint8_t*)0x7fff001ff187 = 0x0;
    *(uint8_t*)0x7fff001ff186 = 0x0;
    *(uint8_t*)0x7fff001ff185 = 0x0;
    *(uint8_t*)0x7fff001ff184 = 0x1;
    *(uint8_t*)0x7fff001ff183 = 0x80;
    *(uint8_t*)0x7fff001ff182 = 0x40;
    *(uint8_t*)0x7fff001ff181 = 0x18;
    *(uint64_t*)0x7fff001ff180 = 0x1804018a7;
```
