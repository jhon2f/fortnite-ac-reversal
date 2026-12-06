# Devirtualized pseudocode — chain bdll_1803edddd

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803edddd` |
| seed | `0x351b92f673fcc3bc` |
| insns_emulated | `4000` |
| expected_insns | `2648` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x246ad67ca4f24f48` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2489 |
| raw mem_writes | 4682 |
| stmts after lifting | 4795 |
| constant-only writes before fold | 3137 |
| constant-only writes after fold  | 3137 |
| byte-stores coalesced | 225 |
| stmts killed by DCE | 2317 |
| CSE duplicate RHS avoided | 61 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 1.68 |

## Final register state (meta.final_regs)

```
   rax = 0x610cf6aae75c0a2
   rcx = 0x2235c6c9054ff913
   rdx = 0x0
   r12 = 0x246ad67ca4f245b0
   r13 = 0xe94519700a2f03d3
   rsp = 0x7fff001fef78
   rip = 0x246ad67ca4f24f4a
```

## CSE common sub-expressions

```
    t1 = (v3408 + v2054)
    t2 = zext<?>(v3493)
    t3 = (v4330 - v4297)
    t4 = (v5019 & v5021)
    t5 = (0x18 + v5017)
    t6 = (v5030 & v5021)
    t7 = (v5065 >> 0x29)
    t8 = zext<?>(v5082)
    t9 = (v5083 << 0x29)
   t10 = (v5091 | v5032)
   t11 = (v5105 - v5098)
   t12 = (v5712 + v5098)
   t13 = (v5720 - v5048)
   t14 = (v5736 + v5730)
   t15 = (v10592 + v10596)
   t16 = (v10660 + v10586)
   t17 = (v10681 - v10683)
   t18 = (v10751 * v10683)
   t19 = (v10801 - v10596)
   t20 = (v10811 + v10596)
   t21 = (v10834 + v3412)
   t22 = (v10854 + v10862)
   t23 = (v11110 * v11102)
   t24 = (v11577 + v3522)
   t25 = (v11589 + v11571)
   t26 = (v11887 + v3561)
   t27 = (v11899 + v11881)
   t28 = (v13744 ^ v13742)
   t29 = (v13746 * v13742)
   t30 = (v13757 >> 0x3c)
   t31 = (v13766 >> 0x20)
   t32 = (v13768 >> (zext<64>(extract<7:0>(v13759)) & 0x3f))
   t33 = (v13775 ^ v13753)
   t34 = (v13791 ^ v13789)
   t35 = (v13793 * v13789)
   t36 = (v13804 >> 0x3c)
   t37 = (v13813 >> 0x20)
   t38 = (v13815 >> (zext<64>(extract<7:0>(v13806)) & 0x3f))
   t39 = (v13782 * v13742)
   t40 = (v13822 ^ v13800)
   t41 = (v13833 * v13789)
   t42 = (v13829 ^ v13840)
   t43 = (v13853 ^ v13851)
   t44 = (v13855 * v13851)
   t45 = (v13866 >> 0x3c)
   t46 = (v13875 >> 0x20)
   t47 = (v13877 >> (zext<64>(extract<7:0>(v13868)) & 0x3f))
   t48 = (v13891 ^ v13844)
   t49 = (v13884 ^ v13862)
   t50 = (v13900 * v13851)
   t51 = (v13907 ^ v13840)
   t52 = (v13918 ^ v13911)
   t53 = (v13920 | v13893)
   t54 = concat(0x0, ((v13974 == 1) ? 0x1 : 0x0))
   t55 = (v13980 ^ v13978)
   t56 = (v13982 * v13978)
   t57 = (v13993 >> 0x3c)
   t58 = (v14002 >> 0x20)
   t59 = (v14004 >> (zext<64>(extract<7:0>(v13995)) & 0x3f))
   t60 = concat(0x0, (((v13974 == 1) ? 0x1 : 0x0) & 0x1))
   t61 = (v14011 ^ v13989)
   t62 = (v14025 * v13978)
   t63 = (v14032 ^ v13840)
   t64 = concat(0x0, ((v14058 == 1) ? 0x1 : 0x0))
   t65 = (v12693 ^ v14062)
   t66 = (v14064 * v14062)
   t67 = (v14075 >> 0x3c)
   t68 = (v14084 >> 0x20)
   t69 = (v14086 >> (zext<64>(extract<7:0>(v14077)) & 0x3f))
   t70 = zext<?>(v14101)
   t71 = zext<?>(v14104)
   t72 = (v14093 ^ v14071)
   t73 = (v14125 * v14062)
   t74 = (v14132 ^ v13840)
   t75 = (v14136 - v14143)
   t76 = (v14159 + v14151)
   t77 = (v14161 * v14112)
   t78 = (v14211 + v14143)
   t79 = (v14379 - v14215)
   t80 = (v14572 - v14215)
   t81 = (v14590 + v14582)
   t82 = (v14604 ^ v14600)
   t83 = (v14606 * v14600)
   t84 = (v14617 >> 0x3c)
   t85 = (v14626 >> 0x20)
   t86 = (v14628 >> (zext<64>(extract<7:0>(v14619)) & 0x3f))
   t87 = (v14644 ^ v14642)
   t88 = (v14646 * v14642)
   t89 = (v14657 >> 0x3c)
   t90 = (v14666 >> 0x20)
   t91 = (v14668 >> (zext<64>(extract<7:0>(v14659)) & 0x3f))
   t92 = (v14635 ^ v14613)
   t93 = (v14682 * v14600)
   t94 = (v14675 ^ v14653)
   t95 = (v14693 * v14642)
   t96 = (v14689 ^ v14700)
   t97 = (v14711 ^ v14704)
   t98 = (v14722 ^ v14720)
   t99 = (v14724 * v14720)
  t100 = (v14735 >> 0x3c)
  t101 = (v14744 >> 0x20)
  t102 = (v14746 >> (zext<64>(extract<7:0>(v14737)) & 0x3f))
  t103 = (v14753 ^ v14731)
  t104 = (v14760 * v14720)
  t105 = (v14767 ^ v14700)
  t106 = (v14778 ^ v14771)
  t107 = (v14789 ^ v14787)
  t108 = (v14791 * v14787)
  t109 = (v14802 >> 0x3c)
  t110 = (v14811 >> 0x20)
  t111 = (v14813 >> (zext<64>(extract<7:0>(v14804)) & 0x3f))
  t112 = (v14780 | v14713)
  t113 = (v14820 ^ v14798)
  t114 = (v14834 * v14787)
  t115 = (v14841 ^ v14700)
  t116 = (v14852 ^ v14845)
  t117 = (v14897 - v14889)
  t118 = (v14854 | v14827)
  t119 = concat(0x0, ((v14936 == 1) ? 0x1 : 0x0))
  t120 = (v14602 ^ v14942)
  t121 = (v14944 * v14942)
  t122 = (v14955 >> 0x3c)
  t123 = (v14964 >> 0x20)
  t124 = (v14966 >> (zext<64>(extract<7:0>(v14957)) & 0x3f))
  t125 = (v14973 ^ v14951)
  t126 = (v14987 * v14942)
  t127 = (v14994 ^ v14700)
  t128 = (v14998 - v14215)
  t129 = (v15037 + v15029)
  t130 = (v14889 + v12490)
  t131 = (v15063 + v15055)
  t132 = (v15109 - v15107)
  t133 = (v15132 | v15157)
  t134 = (v15111 * v15177)
  t135 = (v15195 + v15107)
  t136 = (v15157 | v15130)
  t137 = zext<?>(v15263)
  t138 = zext<?>(v15268)
  t139 = zext<?>(v15278)
  t140 = zext<?>(v15281)
  t141 = zext<?>(v15289)
  t142 = zext<?>(v15298)
  t143 = zext<?>(v15307)
  t144 = zext<?>(v15315)
  t145 = zext<?>(v15324)
  t146 = zext<?>(v15333)
  t147 = zext<?>(v15342)
  t148 = (v15350 >> 0x18)
  t149 = zext<?>(v15359)
  t150 = zext<?>(v15362)
  t151 = (v15372 >> 0x17)
  t152 = zext<?>(v15381)
  t153 = concat(0x0, (((~(v15398) & ~(v15402)) == 1) ? 0x1 : 0x0))
  t154 = zext<?>(v15414)
  t155 = zext<?>(v15425)
  t156 = zext<?>(v15434)
  t157 = (v15435 << 0x18)
  t158 = (v15343 | v15445)
  t159 = zext<?>(v15459)
  t160 = zext<?>(v15467)
  t161 = (v15475 >> 0x30)
  t162 = (v15261 >> 0x2f)
  t163 = zext<?>(v15491)
  t164 = concat(0x0, (((~(v15508) & ~(v15512)) == 1) ? 0x1 : 0x0))
  t165 = zext<?>(v15533)
  t166 = zext<?>(v15541)
  t167 = concat(0x0, ((v15562 == 1) ? 0x1 : 0x0))
  t168 = zext<?>(v15566)
  t169 = zext<?>(v15574)
  t170 = zext<?>(v15582)
  t171 = concat(extract<63:16>(v15477), (extract<15:0>(v15477) + zext<?>(v15593)))
  t172 = zext<?>(v15635)
  t173 = (v15452 & v15644)
  t174 = zext<?>(v15653)
  t175 = (v15654 << 0x30)
  t176 = (v15671 + v15662)
  t177 = (v15707 * v15729)
  t178 = (v15717 - v15731)
  t179 = (v15798 * v15794)
  t180 = (v15846 * v15729)
  t181 = (v15729 | v13503)
  t182 = (v15892 | v15776)
  t183 = (v15899 * v15804)
  t184 = (v15910 * v15796)
  t185 = (v15916 * v15796)
  t186 = (v15929 * v15927)
  t187 = (v15912 + v15906)
  t188 = (v15923 - v15906)
  t189 = (v15931 - v15906)
  t190 = (v16049 * v15177)
  t191 = (v16082 + v15854)
  t192 = (v16090 - v15854)
  t193 = (v15166 | v13503)
  t194 = (v16412 | v15776)
  t195 = (v16426 * v16419)
  t196 = (v16432 + v16428)
  t197 = (v16590 * v14105)
  t198 = (v16580 - v16598)
  t199 = (v16610 + v16602)
  t200 = (v16632 + v16624)
  t201 = (v16654 + v16646)
  t202 = (v16676 + v16668)
  t203 = (v16698 + v16598)
  t204 = (v16746 + v16738)
  t205 = (v16748 + v15088)
  t206 = (v16987 * v16974)
  t207 = (v16993 >> 0x20)
  t208 = (v17002 >> 0x3c)
  t209 = (v17011 >> (zext<64>(extract<7:0>(v17004)) & 0x3f))
  t210 = (v17013 ^ v16989)
  t211 = (v17031 * v16974)
  t212 = (v16995 >> (zext<64>(extract<7:0>(v17004)) & 0x3f))
  t213 = (v17038 ^ v17049)
  t214 = (v17042 ^ v16989)
  t215 = (v17058 * v16974)
  t216 = (v17065 ^ v17049)
  t217 = (v17076 * v17069)
  t218 = (v17082 ^ v17049)
  t219 = (v17084 ^ v17078)
  t220 = (v17098 * v17069)
  t221 = (v17104 ^ v17049)
  t222 = (v17106 ^ v17100)
  t223 = (v17131 * v17069)
  t224 = (v17137 ^ v17133)
  t225 = (v17146 * v17051)
  t226 = (v17152 - v17148)
  t227 = (v17162 * v17051)
  t228 = (v17168 - v17164)
  t229 = (v17178 - v17164)
  t230 = (v17188 * v17051)
  t231 = (v17194 - v17190)
  t232 = extract<63:56>(v2059)
  t233 = extract<55:48>(v2059)
  t234 = extract<47:40>(v2059)
  t235 = extract<39:32>(v2059)
  t236 = extract<31:24>(v2059)
  t237 = extract<23:16>(v2059)
  t238 = extract<15:8>(v2059)
  t239 = extract<63:56>(v2050)
  t240 = extract<55:48>(v2050)
  t241 = extract<47:40>(v2050)
  t242 = extract<39:32>(v2050)
  t243 = extract<31:24>(v2050)
  t244 = extract<23:16>(v2050)
  t245 = extract<15:8>(v2050)
  t246 = extract<63:56>(v2056)
  t247 = extract<55:48>(v2056)
  t248 = extract<47:40>(v2056)
  t249 = extract<39:32>(v2056)
  t250 = extract<31:24>(v2056)
  t251 = extract<23:16>(v2056)
  t252 = extract<15:8>(v2056)
  t253 = extract<63:56>(v2048)
  t254 = extract<55:48>(v2048)
  t255 = extract<47:40>(v2048)
  t256 = extract<39:32>(v2048)
  t257 = extract<31:24>(v2048)
  t258 = extract<23:16>(v2048)
  t259 = extract<15:8>(v2048)
  t260 = extract<63:56>(v2049)
  t261 = extract<55:48>(v2049)
  t262 = extract<47:40>(v2049)
  t263 = extract<39:32>(v2049)
  t264 = extract<31:24>(v2049)
  t265 = extract<23:16>(v2049)
  t266 = extract<15:8>(v2049)
  t267 = extract<63:56>(v2055)
  t268 = extract<55:48>(v2055)
  t269 = extract<47:40>(v2055)
  t270 = extract<39:32>(v2055)
  t271 = extract<31:24>(v2055)
  t272 = extract<23:16>(v2055)
  t273 = extract<15:8>(v2055)
  t274 = extract<63:56>(v2054)
  t275 = extract<55:48>(v2054)
  t276 = extract<47:40>(v2054)
  t277 = extract<39:32>(v2054)
  t278 = extract<31:24>(v2054)
  t279 = extract<23:16>(v2054)
  t280 = extract<15:8>(v2054)
  t281 = extract<63:56>(v2051)
  t282 = extract<55:48>(v2051)
  t283 = extract<47:40>(v2051)
  t284 = extract<39:32>(v2051)
  t285 = extract<31:24>(v2051)
  t286 = extract<23:16>(v2051)
  t287 = extract<15:8>(v2051)
  t288 = extract<63:56>(v2247)
  t289 = extract<55:48>(v2247)
  t290 = extract<47:40>(v2247)
  t291 = extract<39:32>(v2247)
  t292 = extract<31:24>(v2247)
  t293 = extract<23:16>(v2247)
  t294 = extract<15:8>(v2247)
  t295 = extract<63:56>(v2058)
  t296 = extract<55:48>(v2058)
  t297 = extract<47:40>(v2058)
  t298 = extract<39:32>(v2058)
  t299 = extract<31:24>(v2058)
  t300 = extract<23:16>(v2058)
  t301 = extract<15:8>(v2058)
  t302 = extract<63:56>(v2053)
  t303 = extract<55:48>(v2053)
  t304 = extract<47:40>(v2053)
  t305 = extract<39:32>(v2053)
  t306 = extract<31:24>(v2053)
  t307 = extract<23:16>(v2053)
  t308 = extract<15:8>(v2053)
  t309 = extract<63:56>(v2057)
  t310 = extract<55:48>(v2057)
  t311 = extract<47:40>(v2057)
  t312 = extract<39:32>(v2057)
  t313 = extract<31:24>(v2057)
  t314 = extract<23:16>(v2057)
  t315 = extract<15:8>(v2057)
  t316 = extract<63:56>(v3412)
  t317 = extract<55:48>(v3412)
  t318 = extract<47:40>(v3412)
  t319 = extract<39:32>(v3412)
  t320 = extract<31:24>(v3412)
  t321 = extract<23:16>(v3412)
  t322 = extract<15:8>(v3412)
  t323 = extract<63:56>(v3452)
  t324 = extract<55:48>(v3452)
  t325 = extract<47:40>(v3452)
  t326 = extract<39:32>(v3452)
  t327 = extract<31:24>(v3452)
  t328 = extract<23:16>(v3452)
  t329 = extract<15:8>(v3452)
  t330 = extract<63:56>(v3465)
  t331 = extract<55:48>(v3465)
  t332 = extract<47:40>(v3465)
  t333 = extract<39:32>(v3465)
  t334 = extract<31:24>(v3465)
  t335 = extract<23:16>(v3465)
  t336 = extract<15:8>(v3465)
  t337 = extract<63:56>(v3480)
  t338 = extract<55:48>(v3480)
  t339 = extract<47:40>(v3480)
  t340 = extract<39:32>(v3480)
  t341 = extract<31:24>(v3480)
  t342 = extract<23:16>(v3480)
  t343 = extract<15:8>(v3480)
  t344 = extract<31:0>(v2247)
  t345 = extract<63:56>(v3509)
  t346 = extract<55:48>(v3509)
  t347 = extract<47:40>(v3509)
  t348 = extract<39:32>(v3509)
  t349 = extract<31:24>(v3509)
  t350 = extract<23:16>(v3509)
  t351 = extract<15:8>(v3509)
  t352 = extract<63:56>(v3522)
  t353 = extract<55:48>(v3522)
  t354 = extract<47:40>(v3522)
  t355 = extract<39:32>(v3522)
  t356 = extract<31:24>(v3522)
  t357 = extract<23:16>(v3522)
  t358 = extract<15:8>(v3522)
  t359 = extract<63:56>(v3561)
  t360 = extract<55:48>(v3561)
  t361 = extract<47:40>(v3561)
  t362 = extract<39:32>(v3561)
  t363 = extract<31:24>(v3561)
  t364 = extract<23:16>(v3561)
  t365 = extract<15:8>(v3561)
  t366 = (v5032 - v5023)
  t367 = (extract<31:0>(v5067) + zext<?>(v5076))
  t368 = extract<63:56>(v10815)
  t369 = extract<55:48>(v10815)
  t370 = extract<47:40>(v10815)
  t371 = extract<39:32>(v10815)
  t372 = extract<31:24>(v10815)
  t373 = extract<23:16>(v10815)
  t374 = extract<15:8>(v10815)
  t375 = extract<63:56>(v10866)
  t376 = extract<55:48>(v10866)
  t377 = extract<47:40>(v10866)
  t378 = extract<39:32>(v10866)
  t379 = extract<31:24>(v10866)
  t380 = extract<23:16>(v10866)
  t381 = extract<15:8>(v10866)
  t382 = extract<63:56>(v10664)
  t383 = extract<55:48>(v10664)
  t384 = extract<47:40>(v10664)
  t385 = extract<39:32>(v10664)
  t386 = extract<31:24>(v10664)
  t387 = extract<23:16>(v10664)
  t388 = extract<15:8>(v10664)
  t389 = extract<63:56>(v10777)
  t390 = extract<55:48>(v10777)
  t391 = extract<47:40>(v10777)
  t392 = extract<39:32>(v10777)
  t393 = extract<31:24>(v10777)
  t394 = extract<23:16>(v10777)
  t395 = extract<15:8>(v10777)
  t396 = extract<63:56>(v11472)
  t397 = extract<55:48>(v11472)
  t398 = extract<47:40>(v11472)
  t399 = extract<39:32>(v11472)
  t400 = extract<31:24>(v11472)
  t401 = extract<23:16>(v11472)
  t402 = extract<15:8>(v11472)
  t403 = extract<63:56>(v11485)
  t404 = extract<55:48>(v11485)
  t405 = extract<47:40>(v11485)
  t406 = extract<39:32>(v11485)
  t407 = extract<31:24>(v11485)
  t408 = extract<23:16>(v11485)
  t409 = extract<15:8>(v11485)
  t410 = extract<63:56>(v11593)
  t411 = extract<55:48>(v11593)
  t412 = extract<47:40>(v11593)
  t413 = extract<39:32>(v11593)
  t414 = extract<31:24>(v11593)
  t415 = extract<23:16>(v11593)
  t416 = extract<15:8>(v11593)
  t417 = extract<63:56>(v11903)
  t418 = extract<55:48>(v11903)
  t419 = extract<47:40>(v11903)
  t420 = extract<39:32>(v11903)
  t421 = extract<31:24>(v11903)
  t422 = extract<23:16>(v11903)
  t423 = extract<15:8>(v11903)
  t424 = extract<63:56>(v12463)
  t425 = extract<55:48>(v12463)
  t426 = extract<47:40>(v12463)
  t427 = extract<39:32>(v12463)
  t428 = extract<31:24>(v12463)
  t429 = extract<23:16>(v12463)
  t430 = extract<15:8>(v12463)
  t431 = extract<63:56>(v12503)
  t432 = extract<55:48>(v12503)
  t433 = extract<47:40>(v12503)
  t434 = extract<39:32>(v12503)
  t435 = extract<31:24>(v12503)
  t436 = extract<23:16>(v12503)
  t437 = extract<15:8>(v12503)
  t438 = extract<63:56>(v12516)
  t439 = extract<55:48>(v12516)
  t440 = extract<47:40>(v12516)
  t441 = extract<39:32>(v12516)
  t442 = extract<31:24>(v12516)
  t443 = extract<23:16>(v12516)
  t444 = extract<15:8>(v12516)
  t445 = extract<63:56>(v12610)
  t446 = extract<55:48>(v12610)
  t447 = extract<47:40>(v12610)
  t448 = extract<39:32>(v12610)
  t449 = extract<31:24>(v12610)
  t450 = extract<23:16>(v12610)
  t451 = extract<15:8>(v12610)
  t452 = extract<63:56>(v12667)
  t453 = extract<55:48>(v12667)
  t454 = extract<47:40>(v12667)
  t455 = extract<39:32>(v12667)
  t456 = extract<31:24>(v12667)
  t457 = extract<23:16>(v12667)
  t458 = extract<15:8>(v12667)
  t459 = extract<63:56>(v12680)
  t460 = extract<55:48>(v12680)
  t461 = extract<47:40>(v12680)
  t462 = extract<39:32>(v12680)
  t463 = extract<31:24>(v12680)
  t464 = extract<23:16>(v12680)
  t465 = extract<15:8>(v12680)
  t466 = extract<63:56>(v12708)
  t467 = extract<55:48>(v12708)
  t468 = extract<47:40>(v12708)
  t469 = extract<39:32>(v12708)
  t470 = extract<31:24>(v12708)
  t471 = extract<23:16>(v12708)
  t472 = extract<15:8>(v12708)
  t473 = (v14036 - v14043)
  t474 = (((v13974 == 1) ? 0x1 : 0x0) & 0x1)
  t475 = zext<?>(v14100)
  t476 = (extract<31:0>(v14060) & v14101)
  t477 = extract<63:56>(v14105)
  t478 = extract<55:48>(v14105)
  t479 = extract<47:40>(v14105)
  t480 = extract<39:32>(v14105)
  t481 = extract<31:24>(v14104)
  t482 = extract<23:16>(v14104)
  t483 = extract<15:8>(v14104)
  t484 = extract<63:56>(v15088)
  t485 = extract<55:48>(v15088)
  t486 = extract<47:40>(v15088)
  t487 = extract<39:32>(v15088)
  t488 = extract<31:24>(v15088)
  t489 = extract<23:16>(v15088)
  t490 = extract<15:8>(v15088)
  t491 = extract<63:56>(v15177)
  t492 = extract<55:48>(v15177)
  t493 = extract<47:40>(v15177)
  t494 = extract<39:32>(v15177)
  t495 = extract<31:24>(v15177)
  t496 = extract<23:16>(v15177)
  t497 = extract<15:8>(v15177)
  t498 = extract<63:56>(v15199)
  t499 = extract<55:48>(v15199)
  t500 = extract<47:40>(v15199)
  t501 = extract<39:32>(v15199)
  t502 = extract<31:24>(v15199)
  t503 = extract<23:16>(v15199)
  t504 = extract<15:8>(v15199)
  t505 = extract<63:56>(v15220)
  t506 = extract<55:48>(v15220)
  t507 = extract<47:40>(v15220)
  t508 = extract<39:32>(v15220)
  t509 = extract<31:24>(v15220)
  t510 = extract<23:16>(v15220)
  t511 = extract<15:8>(v15220)
  t512 = extract<63:56>(v15243)
  t513 = extract<55:48>(v15243)
  t514 = extract<47:40>(v15243)
  t515 = extract<39:32>(v15243)
  t516 = extract<31:24>(v15243)
  t517 = extract<23:16>(v15243)
  t518 = extract<15:8>(v15243)
  t519 = extract<31:0>(v15261)
  t520 = (v15263 & 0xffffff)
  t521 = (v15278 & 0x4ff913)
  t522 = (v15281 + v15281)
  t523 = (0x4ff913 + extract<31:0>(v15261))
  t524 = (v15298 & 0xffffff)
  t525 = -(v15289)
  t526 = (v15315 + extract<31:0>(v15261))
  t527 = (v15324 + 0x4ff913)
  t528 = (v15333 & 0xffffff)
  t529 = extract<31:0>(v15352)
  t530 = (v15359 & 0xffffff)
  t531 = (extract<31:0>(v15374) & 0xff8d920a)
  t532 = (v15342 - v15307)
  t533 = (v15307 - v15268)
  t534 = ((extract<31:0>(v15352) + 0xffc6c905) + zext<?>(v15408))
  t535 = (v15414 - v15381)
  t536 = (v15425 - extract<31:0>(v15404))
  t537 = (v15434 & 0xffffff)
  t538 = (v15414 & 0xffffff)
  t539 = (extract<31:0>(v15484) & 0x446b)
  t540 = (v15459 - v15467)
  t541 = (v15381 | extract<31:0>(v15404))
  t542 = -(v15533)
  t543 = (v15541 & 0xffffff)
  t544 = (extract<31:0>(v15564) & extract<31:0>(v15404))
  t545 = (v15566 | extract<31:0>(v15514))
  t546 = (v15574 + v15491)
  t547 = (v15467 - v15362)
  t548 = extract<63:56>(v15601)
  t549 = extract<55:48>(v15601)
  t550 = extract<47:40>(v15601)
  t551 = extract<39:32>(v15601)
  t552 = extract<31:24>(v15601)
  t553 = extract<23:16>(v15601)
  t554 = extract<15:8>(v15601)
  t555 = extract<63:56>(v15614)
  t556 = extract<55:48>(v15614)
  t557 = extract<47:40>(v15614)
  t558 = extract<39:32>(v15614)
  t559 = extract<31:24>(v15614)
  t560 = extract<23:16>(v15614)
  t561 = extract<15:8>(v15614)
  t562 = (extract<31:0>(v15627) - v15582)
  t563 = (v15635 + 0x2235)
  t564 = extract<63:56>(v15755)
  t565 = extract<55:48>(v15755)
  t566 = extract<47:40>(v15755)
  t567 = extract<39:32>(v15755)
  t568 = extract<31:24>(v15755)
  t569 = extract<23:16>(v15755)
  t570 = extract<15:8>(v15755)
  t571 = extract<63:56>(v16026)
  t572 = extract<55:48>(v16026)
  t573 = extract<47:40>(v16026)
  t574 = extract<39:32>(v16026)
  t575 = extract<31:24>(v16026)
  t576 = extract<23:16>(v16026)
  t577 = extract<15:8>(v16026)
  t578 = extract<63:56>(v16061)
  t579 = extract<55:48>(v16061)
  t580 = extract<47:40>(v16061)
  t581 = extract<39:32>(v16061)
  t582 = extract<31:24>(v16061)
  t583 = extract<23:16>(v16061)
  t584 = extract<15:8>(v16061)
  t585 = extract<63:56>(v16118)
  t586 = extract<55:48>(v16118)
  t587 = extract<47:40>(v16118)
  t588 = extract<39:32>(v16118)
  t589 = extract<31:24>(v16118)
  t590 = extract<23:16>(v16118)
  t591 = extract<15:8>(v16118)
  t592 = extract<63:56>(v16814)
  t593 = extract<55:48>(v16814)
  t594 = extract<47:40>(v16814)
  t595 = extract<39:32>(v16814)
  t596 = extract<31:24>(v16814)
  t597 = extract<23:16>(v16814)
  t598 = extract<15:8>(v16814)
  t599 = extract<63:56>(v16818)
  t600 = extract<55:48>(v16818)
  t601 = extract<47:40>(v16818)
  t602 = extract<39:32>(v16818)
  t603 = extract<31:24>(v16818)
  t604 = extract<23:16>(v16818)
  t605 = extract<15:8>(v16818)
  t606 = extract<63:56>(v16838)
  t607 = extract<55:48>(v16838)
  t608 = extract<47:40>(v16838)
  t609 = extract<39:32>(v16838)
  t610 = extract<31:24>(v16838)
  t611 = extract<23:16>(v16838)
  t612 = extract<15:8>(v16838)
  t613 = extract<63:56>(v16834)
  t614 = extract<55:48>(v16834)
  t615 = extract<47:40>(v16834)
  t616 = extract<39:32>(v16834)
  t617 = extract<31:24>(v16834)
  t618 = extract<23:16>(v16834)
  t619 = extract<15:8>(v16834)
  t620 = extract<63:56>(v16792)
  t621 = extract<55:48>(v16792)
  t622 = extract<47:40>(v16792)
  t623 = extract<39:32>(v16792)
  t624 = extract<31:24>(v16792)
  t625 = extract<23:16>(v16792)
  t626 = extract<15:8>(v16792)
  t627 = extract<63:56>(v16848)
  t628 = extract<55:48>(v16848)
  t629 = extract<47:40>(v16848)
  t630 = extract<39:32>(v16848)
  t631 = extract<31:24>(v16848)
  t632 = extract<23:16>(v16848)
  t633 = extract<15:8>(v16848)
  t634 = extract<63:56>(v16826)
  t635 = extract<55:48>(v16826)
  t636 = extract<47:40>(v16826)
  t637 = extract<39:32>(v16826)
  t638 = extract<31:24>(v16826)
  t639 = extract<23:16>(v16826)
  t640 = extract<15:8>(v16826)
  t641 = extract<63:56>(v16806)
  t642 = extract<55:48>(v16806)
  t643 = extract<47:40>(v16806)
  t644 = extract<39:32>(v16806)
  t645 = extract<31:24>(v16806)
  t646 = extract<23:16>(v16806)
  t647 = extract<15:8>(v16806)
  t648 = extract<63:56>(v17113)
  t649 = extract<55:48>(v17113)
  t650 = extract<47:40>(v17113)
  t651 = extract<39:32>(v17113)
  t652 = extract<31:24>(v17113)
  t653 = extract<23:16>(v17113)
  t654 = extract<15:8>(v17113)
  t655 = extract<7:0>(v17051)
  t656 = (0x2 * extract<7:0>(v17051))
  t657 = (0x3 * extract<7:0>(v17051))
  t658 = (0x4 * extract<7:0>(v17051))
  t659 = (0x5 * extract<7:0>(v17051))
  t660 = (0x6 * extract<7:0>(v17051))
  t661 = (0x7 * extract<7:0>(v17051))
  t662 = (0x8 * extract<7:0>(v17051))
  t663 = (0x9 * extract<7:0>(v17051))
  t664 = (0xa * extract<7:0>(v17051))
  t665 = (0xb * extract<7:0>(v17051))
  t666 = (0xc * extract<7:0>(v17051))
  t667 = (0xd * extract<7:0>(v17051))
  t668 = (0xe * extract<7:0>(v17051))
  t669 = (0xf * extract<7:0>(v17051))
  t670 = (0x10 * extract<7:0>(v17051))
  t671 = (0x11 * extract<7:0>(v17051))
  t672 = (0x12 * extract<7:0>(v17051))
  t673 = (0x13 * extract<7:0>(v17051))
  t674 = (0x14 * extract<7:0>(v17051))
  t675 = (0x15 * extract<7:0>(v17051))
  t676 = (0x16 * extract<7:0>(v17051))
  t677 = (0x17 * extract<7:0>(v17051))
  t678 = (0x18 * extract<7:0>(v17051))
  t679 = (0x19 * extract<7:0>(v17051))
  t680 = (0x1a * extract<7:0>(v17051))
  t681 = (0x1b * extract<7:0>(v17051))
  t682 = (0x1c * extract<7:0>(v17051))
  t683 = (0x1d * extract<7:0>(v17051))
  t684 = (0x1e * extract<7:0>(v17051))
  t685 = (0x1f * extract<7:0>(v17051))
  t686 = (0x20 * extract<7:0>(v17051))
  t687 = (0x21 * extract<7:0>(v17051))
  t688 = (0x22 * extract<7:0>(v17051))
  t689 = (0x23 * extract<7:0>(v17051))
  t690 = (0x24 * extract<7:0>(v17051))
  t691 = (0x25 * extract<7:0>(v17051))
  t692 = (0x26 * extract<7:0>(v17051))
  t693 = (0x27 * extract<7:0>(v17051))
  t694 = (0x28 * extract<7:0>(v17051))
  t695 = (0x29 * extract<7:0>(v17051))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181017d7f: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807b67fa: mov rbp, rsp
    rbp = v2783;

    // 0x1807b6804: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1807b680c: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1807b681b: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v2744;

    // 0x1807b683a: mov r13, rcx
    r13 = v2833;

    // 0x1807b6858: mov r8, rax
    r8 = v2856;

    // 0x1807b685b: xor r8, rdi
    r8 = v2858;

    // 0x1807b6862: mov rcx, r8
    rcx = v2869;

    // 0x1807b6869: mov rsi, r8
    rsi = v2869;

    // 0x1807b6887: mov r8, rax
    r8 = v2856;

    // 0x1807b688a: mov r11, rax
    r11 = v2856;

    // 0x1807b688d: xor r8, rdi
    r8 = v2917;

    // 0x1807b6894: mov rcx, r8
    rcx = v2930;

    // 0x1807b689b: mov rax, r8
    rax = v2930;

    // 0x1807b68af: mov r10, rax
    r10 = v2966;

    // 0x1807b68db: mov rdi, r11
    rdi = v2921;

    // 0x1807b68de: mov r14, r11
    r14 = v2921;

    // 0x1807b68e8: xor rdi, rsi
    rdi = v3015;

    // 0x1807b68ef: mov rcx, rdi
    rcx = v3039;

    // 0x1807b68f6: mov r8, rdi
    r8 = v3039;

    // 0x1807b6941: mov rdi, r14
    rdi = v3019;

    // 0x1807b6944: xor rdi, rsi
    rdi = v3145;

    // 0x1807b694b: mov rcx, rdi
    rcx = v3156;

    // 0x1807b6952: mov r8, rdi
    r8 = v3156;

    // 0x1807b6998: mov r8, r15
    r8 = v2898;

    // 0x1807b69a7: mov rsi, rax
    rsi = v3255;

    // 0x1807b69aa: imul rsi, rcx
    rsi = v3275;

    // 0x1807b69d8: mov r14, rbx
    r14 = v2820;

    // 0x1807b69e9: mov r10, r9
    r10 = v2805;

    // 0x1807b69f2: mov rdi, rcx
    rdi = v3357;

    // 0x1807b6a00: mov rcx, rbx
    rcx = v3378;

    // 0x1807b6a0a: mov r11, rcx
    r11 = v3382;

    // 0x1807b6a22: add rcx, qword ptr [r12 + 0xb8]
    rcx = t1;

    // 0x1807b6a34: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1807b6a3f: mov rcx, qword ptr [r12 + 8]
    rcx = v2059;

    // 0x1807b6a4b: mov rcx, qword ptr [r12 + 0x38]
    rcx = v2050;

    // 0x1807b6a57: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x1807b6a5c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1807b6a68: mov ecx, dword ptr [r12 + 0xf0]
    rcx = t2;

    // 0x1807b6a7f: mov rdi, qword ptr [r12 + 0x120]
    rdi = v2058;

    // 0x1807b6a8e: mov r9, qword ptr [r12 + 0x138]
    r9 = v2053;

    // 0x1807b6abb: mov rdi, qword ptr [r12 + 0x178]
    rdi = v2057;

    // 0x1807b6ad9: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2729;

    // 0x1807b6b06: mov r9, qword ptr [rbp - 0x10]
    r9 = v2833;

    // 0x1807b6b0e: imul rdi, rax
    rdi = v3632;

    // 0x1807b6b22: add rdx, rsi
    rdx = v3662;

    // 0x1807b6b51: imul rdi, rax
    rdi = v3714;

    // 0x1807b6b65: add rdx, rsi
    rdx = v3744;

    // 0x1807b6bbd: imul rsi, rax
    rsi = v3829;

    // 0x1807b6c00: imul rdi, rax
    rdi = v3914;

    // 0x1807b6c17: add rdx, rsi
    rdx = v3958;

    // 0x1807b6c46: imul rsi, rax
    rsi = v4010;

    // 0x1807b6c5a: add rcx, rdx
    rcx = v4040;

    // 0x1807b6c67: mov r13, qword ptr [rdx + rcx]
    r13 = v3802;

    // 0x1807b6c8d: mov r8, r9
    r8 = v3630;

    // 0x1807b6c90: imul rsi, rax
    rsi = v4094;

    // 0x1807b6cb3: add rcx, rdx
    rcx = v4159;

    // 0x1807b6cc0: mov r9, qword ptr [rdx + rcx]
    r9 = v3802;

    // 0x1807b6ce2: imul rsi, rax
    rsi = v4202;

    // 0x1807b6cf6: add rdi, rdx
    rdi = v4232;

    // 0x1807b6cf9: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v3587;

    // 0x1807b6d00: mov r8, rbx
    r8 = v4252;

    // 0x1807b6d39: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v3561;

    // 0x1807b6d40: sub rbx, rax
    rbx = t3;

    // 0x1807b6d4d: mov r10, r13
    r10 = v4062;

    // 0x1807b6d64: mov r8, r13
    r8 = v4062;

    // 0x1807b6d7e: mov r15, r9
    r15 = v4181;

    // 0x1807b6dc0: or rsi, r8
    rsi = v4509;

    // 0x1807b6e1c: or rsi, r13
    rsi = v4662;

    // 0x1807b6e29: mov rdx, rsi
    rdx = v4678;

    // 0x1807b6e2c: mov r8, rsi
    r8 = v4678;

    // 0x1807b6e2f: xor rdx, rax
    rdx = v4685;

    // 0x1807b6e36: mov rcx, rdx
    rcx = v4698;

    // 0x1807b6e3d: mov rsi, rdx
    rsi = v4698;

    // 0x1807b6e58: mov rdx, r8
    rdx = v4689;

    // 0x1807b6e5b: xor rdx, rax
    rdx = v4738;

    // 0x1807b6e62: mov rcx, rdx
    rcx = v4749;

    // 0x1807b6e69: mov rdi, rdx
    rdi = v4749;

    // 0x1807b6e7d: mov r9, rsi
    r9 = v4734;

    // 0x1807b6e97: mov rsi, r8
    rsi = v4689;

    // 0x1807b6e9e: mov rdi, r8
    rdi = v4689;

    // 0x1807b6ea1: xor rdi, rdx
    rdi = v4807;

    // 0x1807b6ea8: mov rcx, rdi
    rcx = v4831;

    // 0x1807b6eaf: mov r8, rdi
    r8 = v4831;

    // 0x1807b6eda: or rcx, rax
    rcx = v4800;

    // 0x1807b6eeb: mov rdx, rsi
    rdx = v4809;

    // 0x1807b6eee: xor rdx, rax
    rdx = v4914;

    // 0x1807b6ef5: mov rcx, rdx
    rcx = v4925;

    // 0x1807b6efc: mov rdi, rdx
    rdi = v4925;

    // 0x1807b6f33: mov rsi, rdx
    rsi = v4997;

    // 0x1807b6f3d: mov r8, qword ptr [rbp - 0xf0]
    r8 = v3561;

    // 0x1807b6f44: mov rax, r8
    rax = v5017;

    // 0x1807b6f51: and rax, r9
    rax = t4;

    // 0x1807b6f54: lea rdx, [r8 + 0x18]
    rdx = t5;

    // 0x1807b6f58: and rdx, r9
    rdx = t6;

    // 0x1807b6f62: mov r15, qword ptr [rbp - 0x40]
    r15 = v3275;

    // 0x1807b6f66: imul r15, rsi
    r15 = v5046;

    // 0x1807b6f6a: mov r14, rsi
    r14 = v5039;

    // 0x1807b6f71: mov rsi, r8
    rsi = v5017;

    // 0x1807b6f74: shr rsi, 0x29
    rsi = t7;

    // 0x1807b6f7b: adc esi, 0
    rsi = t8;

    // 0x1807b6f7e: shl rsi, 0x29
    rsi = t9;

    // 0x1807b6f82: or rsi, rdx
    rsi = t10;

    // 0x1807b6f8c: sub r11, rsi
    r11 = t11;

    // 0x1807b7032: mov rdi, r10
    rdi = v5386;

    // 0x1807b7035: xor rdi, rax
    rdi = v5393;

    // 0x1807b703c: mov rcx, rdi
    rcx = v5404;

    // 0x1807b7043: mov rdx, rdi
    rdx = v5404;

    // 0x1807b705e: mov rdi, r10
    rdi = v5386;

    // 0x1807b7061: xor rdi, rax
    rdi = v5444;

    // 0x1807b7068: mov rcx, rdi
    rcx = v5455;

    // 0x1807b706f: mov r8, rdi
    r8 = v5455;

    // 0x1807b7083: mov r9, r8
    r9 = v5491;

    // 0x1807b709d: mov rdi, r10
    rdi = v5386;

    // 0x1807b70a7: xor rdi, rdx
    rdi = v5513;

    // 0x1807b70ae: mov rcx, rdi
    rcx = v5535;

    // 0x1807b70b5: mov r8, rdi
    r8 = v5535;

    // 0x1807b70df: or rcx, rax
    rcx = v5506;

    // 0x1807b70ef: mov rdi, r10
    rdi = v5386;

    // 0x1807b70f2: xor rdi, rax
    rdi = v5618;

    // 0x1807b70f9: mov rcx, rdi
    rcx = v5629;

    // 0x1807b7100: mov r8, rdi
    r8 = v5629;

    // 0x1807b712f: mov r13, qword ptr [rbp - 0x50]
    r13 = v3347;

    // 0x1807b7133: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2898;

    // 0x1807b713a: add rcx, rsi
    rcx = t12;

    // 0x1807b713d: mov rdx, r11
    rdx = v5107;

    // 0x1807b7140: imul rdx, rax
    rdx = v5728;

    // 0x1807b7144: mov rax, r15
    rax = v5048;

    // 0x1807b7147: sub rcx, r15
    rcx = t13;

    // 0x1807b714a: add rcx, rdx
    rcx = t14;

    // 0x1807b7151: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3343;

    // 0x1807b7159: mov r8, qword ptr [rcx + rax]
    r8 = v4181;

    // 0x1807b7178: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2833;

    // 0x1807b717f: imul rcx, r14
    rcx = v5789;

    // 0x1807b7194: add rdi, rax
    rdi = v5825;

    // 0x1807b71c3: mov rcx, r8
    rcx = v5766;

    // 0x1807b71cc: mov r9, rcx
    r9 = v5920;

    // 0x1807b71dd: mov rcx, r8
    rcx = v5766;

    // 0x1807b72b5: or r14, r15
    r14 = v6303;

    // 0x1807b72c9: mov r10, qword ptr [rbp - 0x20]
    r10 = v3341;

    // 0x1807b72dd: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2833;

    // 0x1807b72e4: mov r11, qword ptr [rbp - 0x28]
    r11 = v5039;

    // 0x1807b72e8: imul rcx, r11
    rcx = v6351;

    // 0x1807b72ec: mov r14, qword ptr [rbp - 0x18]
    r14 = v3392;

    // 0x1807b72fc: mov r13, qword ptr [rbp - 0x68]
    r13 = v3343;

    // 0x1807b7304: add rbx, rax
    rbx = v6391;

    // 0x1807b7322: mov r9, r8
    r9 = v5766;

    // 0x1807b733e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v6024;

    // 0x1807b73b1: mov rdi, rdx
    rdi = v6670;

    // 0x1807b73ce: mov r10, qword ptr [rbp - 0x10]
    r10 = v2833;

    // 0x1807b73d6: imul rdx, r11
    rdx = v6700;

    // 0x1807b73e0: mov r12, qword ptr [rbp - 0x50]
    r12 = v3347;

    // 0x1807b73f8: add rsi, rax
    rsi = v6732;

    // 0x1807b7407: mov rsi, qword ptr [rbp - 0x60]
    rsi = v5766;

    // 0x1807b7428: mov r13, qword ptr [rbp - 0x38]
    r13 = v5960;

    // 0x1807b7444: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5920;

    // 0x1807b7470: mov rbx, qword ptr [rbp - 0x30]
    rbx = v6486;

    // 0x1807b74fd: imul rcx, qword ptr [rbp - 0x28]
    rcx = v7144;

    // 0x1807b750e: mov r10, qword ptr [rbp - 0x68]
    r10 = v3343;

    // 0x1807b7516: add rdx, rax
    rdx = v7174;

    // 0x1807b7525: mov r14, qword ptr [rbp - 0x60]
    r14 = v5766;

    // 0x1807b7562: mov r12, qword ptr [rbp - 0x70]
    r12 = v5920;

    // 0x1807b7592: mov r13, qword ptr [rbp - 0x30]
    r13 = v6486;

    // 0x1807b75d0: mov r15, qword ptr [rbp - 0x80]
    r15 = v6468;

    // 0x1807b7615: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2833;

    // 0x1807b7620: mov r9, qword ptr [rbp - 0x28]
    r9 = v5039;

    // 0x1807b7624: imul rcx, r9
    rcx = v7558;

    // 0x1807b7636: add rdx, rax
    rdx = v7596;

    // 0x1807b766a: mov rax, qword ptr [rbp - 0x38]
    rax = v5960;

    // 0x1807b768f: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v5837;

    // 0x1807b7696: mov r10, qword ptr [rbp - 0x98]
    r10 = v6310;

    // 0x1807b770c: mov r13, r15
    r13 = v7477;

    // 0x1807b773c: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3341;

    // 0x1807b7743: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2833;

    // 0x1807b7747: mov rcx, rdi
    rcx = v7998;

    // 0x1807b775a: imul rax, r9
    rax = v8012;

    // 0x1807b7785: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5766;

    // 0x1807b7789: mov r8, rdi
    r8 = v8053;

    // 0x1807b7793: mov rcx, r8
    rcx = v8064;

    // 0x1807b779a: mov r9, r8
    r9 = v8064;

    // 0x1807b77ae: mov r14, rdi
    r14 = v8053;

    // 0x1807b77b8: mov rcx, r14
    rcx = v8104;

    // 0x1807b77bf: mov r15, r14
    r15 = v8104;

    // 0x1807b77f1: mov r11, rdi
    r11 = v8053;

    // 0x1807b77fb: mov rcx, r11
    rcx = v8182;

    // 0x1807b7802: mov r14, r11
    r14 = v8182;

    // 0x1807b7809: shr r14, cl
    r14 = v8197;

    // 0x1807b7813: mov r15, r9
    r15 = v8140;

    // 0x1807b784b: mov r8, rdi
    r8 = v8053;

    // 0x1807b7855: mov rcx, r8
    rcx = v8287;

    // 0x1807b785c: mov r11, r8
    r11 = v8287;

    // 0x1807b7870: mov r14, qword ptr [rbp - 0xb8]
    r14 = v6405;

    // 0x1807b7877: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v6740;

    // 0x1807b78b0: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5690;

    // 0x1807b78b6: imul rcx, r12
    rcx = v8043;

    // 0x1807b78d0: mov r14, qword ptr [rbp - 0x50]
    r14 = v3347;

    // 0x1807b78da: mov r15, qword ptr [rbp - 0x68]
    r15 = v3343;

    // 0x1807b78e2: add r10, rsi
    r10 = v8449;

    // 0x1807b7912: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5960;

    // 0x1807b7928: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5920;

    // 0x1807b7945: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6486;

    // 0x1807b79a5: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3341;

    // 0x1807b79d1: add rcx, rax
    rcx = v8766;

    // 0x1807b79e5: mov rax, qword ptr [rbp - 0x108]
    rax = v4062;

    // 0x1807b79ec: mov rdi, rax
    rdi = v8857;

    // 0x1807b79f6: mov rcx, rdi
    rcx = v8868;

    // 0x1807b79fd: mov rdx, rdi
    rdx = v8868;

    // 0x1807b7a11: mov r9, rax
    r9 = v8857;

    // 0x1807b7a14: mov r10, rax
    r10 = v8857;

    // 0x1807b7a1e: mov rcx, r9
    rcx = v8910;

    // 0x1807b7a25: mov rax, r9
    rax = v8910;

    // 0x1807b7a57: mov rsi, r10
    rsi = v8901;

    // 0x1807b7a61: mov rcx, rsi
    rcx = v8989;

    // 0x1807b7a68: mov rdi, rsi
    rdi = v8989;

    // 0x1807b7a93: mov rdi, r10
    rdi = v8901;

    // 0x1807b7a9d: mov rcx, rdi
    rcx = v9056;

    // 0x1807b7aa4: mov r8, rdi
    r8 = v9056;

    // 0x1807b7ad7: mov rdi, r10
    rdi = v8901;

    // 0x1807b7ae1: mov rcx, rdi
    rcx = v9139;

    // 0x1807b7ae8: mov r8, rdi
    r8 = v9139;

    // 0x1807b7b13: mov rsi, rax
    rsi = v9200;

    // 0x1807b7b24: mov rdx, qword ptr [rbp - 0x78]
    rdx = v4689;

    // 0x1807b7b28: xor rdx, rax
    rdx = v9220;

    // 0x1807b7b2f: mov rcx, rdx
    rcx = v9231;

    // 0x1807b7b36: mov rdi, rdx
    rdi = v9231;

    // 0x1807b7b59: mov rax, rdi
    rax = v9271;

    // 0x1807b7b5c: sub rax, r9
    rax = v9293;

    // 0x1807b7b7a: mov rdx, qword ptr [rbp - 0x110]
    rdx = v2921;

    // 0x1807b7b81: xor rdx, rax
    rdx = v9324;

    // 0x1807b7b88: mov rcx, rdx
    rcx = v9335;

    // 0x1807b7b8f: mov rsi, rdx
    rsi = v9335;

    // 0x1807b7bab: imul rdi, qword ptr [rbp - 0xe8]
    rdi = v9316;

    // 0x1807b7bba: lea r14, [r9 + rdi]
    r14 = v9393;

    // 0x1807b7bbe: mov rax, rsi
    rax = v9375;

    // 0x1807b7bdb: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3587;

    // 0x1807b7be2: mov rdx, rsi
    rdx = v9432;

    // 0x1807b7bec: mov rcx, rdx
    rcx = v9443;

    // 0x1807b7bf3: mov r9, rdx
    r9 = v9443;

    // 0x1807b7c07: mov r11, rsi
    r11 = v9432;

    // 0x1807b7c11: mov rcx, r11
    rcx = v9483;

    // 0x1807b7c18: mov rdi, r11
    rdi = v9483;

    // 0x1807b7c30: imul r13, qword ptr [rbp - 0x88]
    r13 = v9422;

    // 0x1807b7c3a: mov r8, r15
    r8 = v8457;

    // 0x1807b7c7e: mov r10, rsi
    r10 = v9432;

    // 0x1807b7c88: mov rcx, r10
    rcx = v9629;

    // 0x1807b7c8f: mov r11, r10
    r11 = v9629;

    // 0x1807b7cc8: mov rax, rsi
    rax = v9432;

    // 0x1807b7cd2: mov rcx, rax
    rcx = v9716;

    // 0x1807b7cd9: mov r15, rax
    r15 = v9716;

    // 0x1807b7d0f: mov r9, rax
    r9 = v9794;

    // 0x1807b7d1c: mov r10, rsi
    r10 = v9432;

    // 0x1807b7d26: mov rcx, r10
    rcx = v9814;

    // 0x1807b7d2d: mov rsi, r10
    rsi = v9814;

    // 0x1807b7d4f: mov rdx, rsi
    rdx = v9872;

    // 0x1807b7d55: sub rdx, rbx
    rdx = v9892;

    // 0x1807b7d62: mov r11, qword ptr [rbp - 0x60]
    r11 = v5766;

    // 0x1807b7d66: mov r10, r11
    r10 = v9910;

    // 0x1807b7d70: mov rcx, r10
    rcx = v9921;

    // 0x1807b7d77: mov rsi, r10
    rsi = v9921;

    // 0x1807b7da7: mov rdx, rsi
    rdx = v9971;

    // 0x1807b7dad: sub rdx, rbx
    rdx = v9995;

    // 0x1807b7db0: sub rdx, rax
    rdx = v10003;

    // 0x1807b7dbd: mov r9, qword ptr [rbp - 0x188]
    r9 = v5386;

    // 0x1807b7dc4: xor r9, rdi
    r9 = v10019;

    // 0x1807b7dcb: mov rcx, r9
    rcx = v10030;

    // 0x1807b7dd2: mov r15, r9
    r15 = v10030;

    // 0x1807b7df7: mov rdx, r15
    rdx = v10080;

    // 0x1807b7dfd: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8374;

    // 0x1807b7e0c: sub rdx, rbx
    rdx = v10089;

    // 0x1807b7e0f: sub rdx, rax
    rdx = v10121;

    // 0x1807b7e12: sub rdx, rcx
    rdx = v10129;

    // 0x1807b7e22: mov r14, qword ptr [rbp - 0x10]
    r14 = v9289;

    // 0x1807b7e26: add r14, qword ptr [rbp - 0x118]
    r14 = v3439;

    // 0x1807b7e37: add r14, rbx
    r14 = v10173;

    // 0x1807b7e3a: add r14, rax
    r14 = v10181;

    // 0x1807b7e3d: add r14, rcx
    r14 = v10189;

    // 0x1807b7e40: mov rax, qword ptr [rbp - 0x40]
    rax = v5690;

    // 0x1807b7e5c: add r14, rdi
    r14 = v10231;

    // 0x1807b7e63: mov rdx, r11
    rdx = v9910;

    // 0x1807b7e89: mov r14, r11
    r14 = v9910;

    // 0x1807b7e94: mov rax, qword ptr [rbp - 0x38]
    rax = v5960;

    // 0x1807b7eaa: mov rax, qword ptr [rbp - 0x70]
    rax = v5920;

    // 0x1807b7ebd: mov r8, qword ptr [rbp - 0xc8]
    r8 = v6762;

    // 0x1807b7ec4: mov r9, qword ptr [rbp - 0xa8]
    r9 = v7107;

    // 0x1807b7ee1: mov rdi, qword ptr [rbp - 0x30]
    rdi = v6486;

    // 0x1807b7f0b: mov r9, qword ptr [rbp - 0xb0]
    r9 = v7188;

    // 0x1807b7f12: mov r10, qword ptr [rbp - 0x178]
    r10 = v7519;

    // 0x1807b7f25: mov rax, qword ptr [rbp - 0x80]
    rax = v6468;

    // 0x1807b7f36: mov rdi, qword ptr [rbp - 0x170]
    rdi = v7608;

    // 0x1807b7f3d: mov r8, qword ptr [rbp - 0x158]
    r8 = v7969;

    // 0x1807b7f7f: mov r12, qword ptr [rbp - 0x198]
    r12 = v3452;

    // 0x1807b7f86: add r11, r12
    r11 = t15;

    // 0x1807b7f89: mov r9, qword ptr [rbp - 0x18]
    r9 = v10099;

    // 0x1807b7f8d: mov rcx, r9
    rcx = v10606;

    // 0x1807b7f90: or rcx, qword ptr [rbp - 0x78]
    rcx = v9843;

    // 0x1807b7f94: mov r13, rcx
    r13 = v10610;

    // 0x1807b7f97: mov rdi, qword ptr [rbp - 0x58]
    rdi = v9542;

    // 0x1807b7f9b: or r13, rdi
    r13 = v10619;

    // 0x1807b7f9e: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3255;

    // 0x1807b7fa5: or rbx, qword ptr [rbp - 0x28]
    rbx = v10628;

    // 0x1807b7fb0: mov r8, qword ptr [rbp - 0x40]
    r8 = v10207;

    // 0x1807b7fb4: or rbx, r8
    rbx = v10637;

    // 0x1807b7fb7: or rbx, r13
    rbx = v10646;

    // 0x1807b7fba: imul r11, rbx
    r11 = v10598;

    // 0x1807b7fbe: add r11, rax
    r11 = t16;

    // 0x1807b7fc1: mov rax, qword ptr [rbp - 0x130]
    rax = v9685;

    // 0x1807b7fcf: mov rdx, r14
    rdx = v10306;

    // 0x1807b7fd2: mov r10, qword ptr [rbp - 0x1a8]
    r10 = v3465;

    // 0x1807b7fd9: sub rdx, r10
    rdx = t17;

    // 0x1807b7fe3: mov rax, qword ptr [rbp - 0x20]
    rax = v3341;

    // 0x1807b7ff5: mov rax, qword ptr [rbp - 0xd8]
    rax = v3311;

    // 0x1807b7ffc: or r14, rax
    r14 = v10715;

    // 0x1807b8018: imul r9, r10
    r9 = t18;

    // 0x1807b801c: sub r9, rax
    r9 = v10753;

    // 0x1807b8023: add r9, rax
    r9 = v10747;

    // 0x1807b8026: add r9, r10
    r9 = v10683;

    // 0x1807b8029: or r14, r8
    r14 = v10717;

    // 0x1807b802c: mov rdi, r8
    rdi = v10644;

    // 0x1807b802f: or r14, rcx
    r14 = v10785;

    // 0x1807b8032: mov rax, qword ptr [rbp - 0xf8]
    rax = v3480;

    // 0x1807b8039: sub rax, r12
    rax = t19;

    // 0x1807b803c: imul rax, r14
    rax = v10803;

    // 0x1807b8040: add rax, r12
    rax = t20;

    // 0x1807b8054: add rax, qword ptr [rbp - 0x1b8]
    rax = t21;

    // 0x1807b8065: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3347;

    // 0x1807b807a: imul rax, rbx
    rax = v10836;

    // 0x1807b807e: add rsi, rax
    rsi = t22;

    // 0x1807b80c5: imul rax, rbx
    rax = v10901;

    // 0x1807b80d6: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2921;

    // 0x1807b80dd: mov r12, rsi
    r12 = v10939;

    // 0x1807b80e0: xor r12, r8
    r12 = v10937;

    // 0x1807b80e7: mov rcx, r12
    rcx = v10950;

    // 0x1807b80ee: mov rdx, r12
    rdx = v10950;

    // 0x1807b8105: xor rsi, r12
    rsi = v10986;

    // 0x1807b810c: mov rcx, rsi
    rcx = v10995;

    // 0x1807b8113: mov rax, rsi
    rax = v10995;

    // 0x1807b8161: mov rax, qword ptr [rbp - 0x1d8]
    rax = v2996;

    // 0x1807b8168: or rax, qword ptr [rbp - 0x1d0]
    rax = v3121;

    // 0x1807b816f: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3229;

    // 0x1807b8176: or rsi, rax
    rsi = v11079;

    // 0x1807b8179: or rsi, r13
    rsi = v10621;

    // 0x1807b817c: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v3509;

    // 0x1807b8183: lea rax, [rdx + r8]
    rax = v11102;

    // 0x1807b8195: imul rax, r8
    rax = t23;

    // 0x1807b8199: add rax, rdx
    rax = v11112;

    // 0x1807b819c: sub rax, rsi
    rax = v11116;

    // 0x1807b819f: add rsi, rcx
    rsi = v11057;

    // 0x1807b81b3: add r13, rax
    r13 = v11150;

    // 0x1807b81bb: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5766;

    // 0x1807b81da: mov r12, qword ptr [rbp - 0x38]
    r12 = v5960;

    // 0x1807b81f0: mov rdx, qword ptr [rbp - 0x70]
    rdx = v5920;

    // 0x1807b8204: mov r8, qword ptr [rbp - 0x180]
    r8 = v8463;

    // 0x1807b820b: mov rsi, qword ptr [rbp - 0x160]
    rsi = v8836;

    // 0x1807b8218: mov r8, rdx
    r8 = v11267;

    // 0x1807b8233: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6486;

    // 0x1807b8245: mov rdx, r12
    rdx = v11233;

    // 0x1807b824c: mov r12, rdx
    r12 = v11379;

    // 0x1807b8265: mov r12, qword ptr [rbp - 0x1a0]
    r12 = v2673;

    // 0x1807b826c: mov rax, qword ptr [rbp - 0x10]
    rax = v10239;

    // 0x1807b827e: mov rax, qword ptr [rbp - 0xf8]
    rax = v10815;

    // 0x1807b828a: mov rax, qword ptr [rbp - 0xd8]
    rax = v10866;

    // 0x1807b82a9: mov rax, qword ptr [rbp - 0x80]
    rax = v6468;

    // 0x1807b82e7: add rsi, qword ptr [rbp - 0x1e0]
    rsi = t24;

    // 0x1807b82ee: imul rsi, rbx
    rsi = v11581;

    // 0x1807b82f2: add rsi, rax
    rsi = t25;

    // 0x1807b8303: mov rax, qword ptr [rbp - 0x1e8]
    rax = v3548;

    // 0x1807b8317: mov r11, qword ptr [rbp - 0x1f0]
    r11 = v3535;

    // 0x1807b8331: mov rax, qword ptr [rbp - 0x68]
    rax = v3343;

    // 0x1807b8341: mov r9, rax
    r9 = v11659;

    // 0x1807b8358: mov r13, qword ptr [rbp - 0x78]
    r13 = v9843;

    // 0x1807b8367: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4997;

    // 0x1807b8371: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10207;

    // 0x1807b8381: add rdx, r11
    rdx = v11738;

    // 0x1807b8384: add rax, rcx
    rax = v11603;

    // 0x1807b8387: adc rdx, r8
    rdx = v11620;

    // 0x1807b83bc: mov rax, qword ptr [rbp - 0x208]
    rax = v2807;

    // 0x1807b83ce: mov rcx, rax
    rcx = v11834;

    // 0x1807b83de: imul rax, r14
    rax = v11846;

    // 0x1807b83fb: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4062;

    // 0x1807b8414: add rcx, qword ptr [rbp - 0xf0]
    rcx = t26;

    // 0x1807b841b: imul rcx, rbx
    rcx = v11891;

    // 0x1807b841f: add rcx, rax
    rcx = t27;

    // 0x1807b8434: mov rcx, qword ptr [rbp - 0x1f8]
    rcx = v3574;

    // 0x1807b8443: mov rbx, rdi
    rbx = v11722;

    // 0x1807b8446: add rax, rcx
    rax = v11924;

    // 0x1807b845b: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3439;

    // 0x1807b8465: imul rax, r10
    rax = v11959;

    // 0x1807b8469: mov rcx, qword ptr [rbp - 0x168]
    rcx = v9375;

    // 0x1807b8480: mov r8, qword ptr [rbp - 0x88]
    r8 = v3255;

    // 0x1807b8487: imul rdx, r8
    rdx = v11983;

    // 0x1807b8492: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v3587;

    // 0x1807b84ad: mov rsi, qword ptr [rbp - 0x90]
    rsi = v9971;

    // 0x1807b84b7: sub rsi, rax
    rsi = v12033;

    // 0x1807b84ba: mov r11, rsi
    r11 = v12041;

    // 0x1807b84cd: mov r11, qword ptr [rbp - 0x18]
    r11 = v10099;

    // 0x1807b84d5: sub r15, rax
    r15 = v12061;

    // 0x1807b84d8: sub r15, rsi
    r15 = v12075;

    // 0x1807b84e8: add rax, rcx
    rax = v12005;

    // 0x1807b84eb: add rax, rsi
    rax = v12101;

    // 0x1807b84ff: add rcx, rdx
    rcx = v12119;

    // 0x1807b852c: add rcx, rax
    rcx = v12172;

    // 0x1807b856f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9200;

    // 0x1807b858f: add rcx, rdx
    rcx = v12249;

    // 0x1807b8592: imul rcx, r10
    rcx = v12251;

    // 0x1807b85a6: imul rsi, r8
    rsi = v12273;

    // 0x1807b85bf: sub rdx, rdi
    rdx = v12285;

    // 0x1807b85da: sub rdx, r8
    rdx = v12307;

    // 0x1807b85ee: sub rdx, r9
    rdx = v12337;

    // 0x1807b8602: add rax, qword ptr [rbp - 0x200]
    rax = v3478;

    // 0x1807b860f: add rax, rdi
    rax = v12397;

    // 0x1807b8612: add rax, r8
    rax = v12405;

    // 0x1807b8615: add rax, r9
    rax = v12413;

    // 0x1807b8618: add rax, r10
    rax = v12421;

    // 0x1807b8633: pop rbp
    rbp = v2057;

    // 0x1806f7936: mov rbp, rsp
    rbp = v12468;

    // 0x1806f7940: mov rax, qword ptr [r12]
    rax = v11437;

    // 0x1806f794b: mov rax, qword ptr [r12 + 8]
    rax = v10664;

    // 0x1806f7954: mov rax, qword ptr [r12 + 0x38]
    rax = v10777;

    // 0x1806f795d: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1806f7969: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2398;

    // 0x1806f7971: mov rcx, r12
    rcx = v11435;

    // 0x1806f7974: mov r12, qword ptr [r12 + 0x198]
    r12 = v12131;

    // 0x1806f799c: mov r11, rsi
    r11 = v12574;

    // 0x1806f79a6: mov r9, r10
    r9 = v12578;

    // 0x1806f79ac: mov rsi, r9
    rsi = v12582;

    // 0x1806f79bf: mov rdx, qword ptr [rcx + 0x78]
    rdx = v11472;

    // 0x1806f79c7: imul r8, r11
    r8 = v12602;

    // 0x1806f79cb: mov rsi, r11
    rsi = v12576;

    // 0x1806f79dc: mov rdx, qword ptr [rcx + 0x80]
    rdx = v2049;

    // 0x1806f79ea: mov rdx, qword ptr [rcx + 0xa0]
    rdx = v2055;

    // 0x1806f79f8: mov r15, qword ptr [rcx + 0xb8]
    r15 = v11485;

    // 0x1806f79ff: mov rdx, qword ptr [rcx + 0x120]
    rdx = v11154;

    // 0x1806f7a0d: mov rdx, qword ptr [rcx + 0x138]
    rdx = v11593;

    // 0x1806f7a1b: mov rdx, qword ptr [rcx + 0x170]
    rdx = v11858;

    // 0x1806f7a26: mov rdx, qword ptr [rcx + 0x190]
    rdx = v11936;

    // 0x1806f7a3e: mov rax, qword ptr [r8 + rax]
    rax = v4062;

    // 0x1806f7a70: imul r11, rsi
    r11 = v12790;

    // 0x1806f7a98: mov r14, r9
    r14 = v12582;

    // 0x1806f7ab8: add rax, r13
    rax = v12869;

    // 0x1806f7ae6: mov r11, rcx
    r11 = v12891;

    // 0x1806f7b04: or r13, r11
    r13 = v12915;

    // 0x1806f7b2d: mov r11, rax
    r11 = v13024;

    // 0x1806f7b3d: add r11, rcx
    r11 = v13042;

    // 0x1806f7b43: mov r13, qword ptr [rbp - 0x18]
    r13 = v12576;

    // 0x1806f7b47: imul r11, r13
    r11 = v13059;

    // 0x1806f7b64: mov rsi, rdx
    rsi = v13110;

    // 0x1806f7b7a: sub rcx, rax
    rcx = v13131;

    // 0x1806f7b8d: add r11, rax
    r11 = v13157;

    // 0x1806f7b98: add r11, rdx
    r11 = v13165;

    // 0x1806f7bd3: imul rdx, rcx
    rdx = v13227;

    // 0x1806f7bf8: mov r9, r11
    r9 = v13198;

    // 0x1806f7bfb: xor r9, rdi
    r9 = v13276;

    // 0x1806f7c02: mov rcx, r9
    rcx = v13287;

    // 0x1806f7c09: mov rdx, r9
    rdx = v13287;

    // 0x1806f7c38: mov r9, r11
    r9 = v13198;

    // 0x1806f7c3b: xor r9, rax
    r9 = v13348;

    // 0x1806f7c42: mov rcx, r9
    rcx = v13359;

    // 0x1806f7c49: mov rbx, r9
    rbx = v13359;

    // 0x1806f7c5d: mov r10, r11
    r10 = v13198;

    // 0x1806f7c60: mov r14, r11
    r14 = v13198;

    // 0x1806f7c63: xor r10, rdi
    r10 = v13388;

    // 0x1806f7c6a: mov rcx, r10
    rcx = v13401;

    // 0x1806f7c71: mov r11, r10
    r11 = v13401;

    // 0x1806f7cc6: mov r10, r14
    r10 = v13392;

    // 0x1806f7ccd: xor r10, rdi
    r10 = v13516;

    // 0x1806f7cd4: mov rcx, r10
    rcx = v13538;

    // 0x1806f7cdb: mov r11, r10
    r11 = v13538;

    // 0x1806f7d1b: mov r9, r14
    r9 = v13392;

    // 0x1806f7d1e: xor r9, rdi
    r9 = v13630;

    // 0x1806f7d25: mov rcx, r9
    rcx = v13641;

    // 0x1806f7d2c: mov r10, r9
    r10 = v13641;

    // 0x1806f7d60: mov rsi, rcx
    rsi = v13722;

    // 0x1806f7d71: mov rdx, r15
    rdx = v12693;

    // 0x1806f7d74: xor rdx, r11
    rdx = t28;

    // 0x1806f7d77: imul rdx, r11
    rdx = t29;

    // 0x1806f7d7b: mov rcx, rdx
    rcx = v13753;

    // 0x1806f7d7e: shr rcx, 0x3c
    rcx = t30;

    // 0x1806f7d82: mov r9, rdx
    r9 = v13753;

    // 0x1806f7d85: shr r9, 0x20
    r9 = t31;

    // 0x1806f7d89: shr r9, cl
    r9 = t32;

    // 0x1806f7d8c: xor r9, rdx
    r9 = t33;

    // 0x1806f7d99: mov r10, r15
    r10 = v12693;

    // 0x1806f7d9c: xor r10, rdi
    r10 = t34;

    // 0x1806f7d9f: imul r10, rdi
    r10 = t35;

    // 0x1806f7da3: mov rcx, r10
    rcx = v13800;

    // 0x1806f7da6: shr rcx, 0x3c
    rcx = t36;

    // 0x1806f7daa: mov rdx, r10
    rdx = v13800;

    // 0x1806f7dad: shr rdx, 0x20
    rdx = t37;

    // 0x1806f7db1: shr rdx, cl
    rdx = t38;

    // 0x1806f7db4: imul r9, r11
    r9 = t39;

    // 0x1806f7db8: xor rdx, r10
    rdx = t40;

    // 0x1806f7dbb: imul rdx, rdi
    rdx = t41;

    // 0x1806f7dbf: xor r9, rdx
    r9 = t42;

    // 0x1806f7dcc: mov r10, r15
    r10 = v12693;

    // 0x1806f7dcf: xor r10, rdi
    r10 = t43;

    // 0x1806f7dd2: imul r10, rdi
    r10 = t44;

    // 0x1806f7dd6: mov rcx, r10
    rcx = v13862;

    // 0x1806f7dd9: shr rcx, 0x3c
    rcx = t45;

    // 0x1806f7ddd: mov r11, r10
    r11 = v13862;

    // 0x1806f7de0: shr r11, 0x20
    r11 = t46;

    // 0x1806f7de4: shr r11, cl
    r11 = t47;

    // 0x1806f7df1: xor rcx, r9
    rcx = t48;

    // 0x1806f7df4: xor r11, r10
    r11 = t49;

    // 0x1806f7df7: imul r11, rdi
    r11 = t50;

    // 0x1806f7dfb: xor r11, rdx
    r11 = t51;

    // 0x1806f7e08: xor rdi, r11
    rdi = t52;

    // 0x1806f7e0f: mov r14, r13
    r14 = v13075;

    // 0x1806f7e22: sub r9, rax
    r9 = v13942;

    // 0x1806f7e2c: imul r9, rsi
    r9 = v13944;

    // 0x1806f7e30: or rdi, rcx
    rdi = t53;

    // 0x1806f7e33: sete bl
    rbx = t54;

    // 0x1806f7e40: mov r10, r15
    r10 = v12693;

    // 0x1806f7e43: xor r10, rdi
    r10 = t55;

    // 0x1806f7e46: imul r10, rdi
    r10 = t56;

    // 0x1806f7e4a: mov rcx, r10
    rcx = v13989;

    // 0x1806f7e4d: shr rcx, 0x3c
    rcx = t57;

    // 0x1806f7e51: mov r11, r10
    r11 = v13989;

    // 0x1806f7e54: shr r11, 0x20
    r11 = t58;

    // 0x1806f7e58: shr r11, cl
    r11 = t59;

    // 0x1806f7e5b: and bl, r14b
    rbx = t60;

    // 0x1806f7e5e: xor r11, r10
    r11 = t61;

    // 0x1806f7e61: imul r11, rdi
    r11 = t62;

    // 0x1806f7e65: xor r11, rdx
    r11 = t63;

    // 0x1806f7e77: sete sil
    rsi = t64;

    // 0x1806f7e85: xor r15, rdi
    r15 = t65;

    // 0x1806f7e88: imul r15, rdi
    r15 = t66;

    // 0x1806f7e8c: mov rcx, r15
    rcx = v14071;

    // 0x1806f7e8f: shr rcx, 0x3c
    rcx = t67;

    // 0x1806f7e93: mov r10, r15
    r10 = v14071;

    // 0x1806f7e96: shr r10, 0x20
    r10 = t68;

    // 0x1806f7e9a: shr r10, cl
    r10 = t69;

    // 0x1806f7e9d: movzx ecx, bl
    rcx = t70;

    // 0x1806f7ea0: and esi, ecx
    rsi = t71;

    // 0x1806f7ea2: mov r11, rsi
    r11 = v14105;

    // 0x1806f7ea9: xor r10, r15
    r10 = t72;

    // 0x1806f7eac: imul r10, rdi
    r10 = t73;

    // 0x1806f7eb0: xor r10, rdx
    r10 = t74;

    // 0x1806f7eb3: add r9, rax
    r9 = v13965;

    // 0x1806f7eb6: sub r10, r9
    r10 = t75;

    // 0x1806f7ec3: add rsi, r10
    rsi = t76;

    // 0x1806f7ed0: mov r10, qword ptr [rbp - 0x68]
    r10 = v12721;

    // 0x1806f7ed4: mov rdi, r10
    rdi = v14171;

    // 0x1806f7ed7: xor rdi, rdx
    rdi = v14169;

    // 0x1806f7ede: mov rcx, rdi
    rcx = v14182;

    // 0x1806f7ee5: mov rax, rdi
    rax = v14182;

    // 0x1806f7eef: imul rsi, r11
    rsi = t77;

    // 0x1806f7ef3: add rsi, r9
    rsi = t78;

    // 0x1806f7f07: mov r9, r10
    r9 = v14171;

    // 0x1806f7f0a: mov r11, r10
    r11 = v14171;

    // 0x1806f7f0d: xor r9, rdi
    r9 = v14234;

    // 0x1806f7f14: mov rcx, r9
    rcx = v14247;

    // 0x1806f7f1b: mov rdx, r9
    rdx = v14247;

    // 0x1806f7f39: mov r9, r10
    r9 = v14171;

    // 0x1806f7f3c: xor r9, rdi
    r9 = v14294;

    // 0x1806f7f43: mov rcx, r9
    rcx = v14305;

    // 0x1806f7f4a: mov r10, r9
    r10 = v14305;

    // 0x1806f7f88: sub r10, rsi
    r10 = t79;

    // 0x1806f7fa9: mov r8, r11
    r8 = v14238;

    // 0x1806f7fac: xor r8, rdi
    r8 = v14422;

    // 0x1806f7fb3: mov rcx, r8
    rcx = v14433;

    // 0x1806f7fba: mov r9, r8
    r9 = v14433;

    // 0x1806f7ff5: mov rdi, r11
    rdi = v14238;

    // 0x1806f7ff8: xor rdi, rdx
    rdi = v14503;

    // 0x1806f7fff: mov rcx, rdi
    rcx = v14514;

    // 0x1806f8006: mov r8, rdi
    r8 = v14514;

    // 0x1806f8021: mov rax, r8
    rax = v14554;

    // 0x1806f8024: sub rax, rsi
    rax = t80;

    // 0x1806f8027: sub rax, r10
    rax = v14574;

    // 0x1806f8034: add rdx, rax
    rdx = t81;

    // 0x1806f8041: mov r11, qword ptr [rbp - 8]
    r11 = v12503;

    // 0x1806f8045: mov rbx, r11
    rbx = v14602;

    // 0x1806f8048: xor rbx, r8
    rbx = t82;

    // 0x1806f804b: imul rbx, r8
    rbx = t83;

    // 0x1806f804f: mov rcx, rbx
    rcx = v14613;

    // 0x1806f8052: shr rcx, 0x3c
    rcx = t84;

    // 0x1806f8056: mov r9, rbx
    r9 = v14613;

    // 0x1806f8059: shr r9, 0x20
    r9 = t85;

    // 0x1806f805d: shr r9, cl
    r9 = t86;

    // 0x1806f806a: mov r14, r11
    r14 = v14602;

    // 0x1806f806d: xor r14, rdi
    r14 = t87;

    // 0x1806f8070: imul r14, rdi
    r14 = t88;

    // 0x1806f8074: mov rcx, r14
    rcx = v14653;

    // 0x1806f8077: shr rcx, 0x3c
    rcx = t89;

    // 0x1806f807b: mov rax, r14
    rax = v14653;

    // 0x1806f807e: shr rax, 0x20
    rax = t90;

    // 0x1806f8082: shr rax, cl
    rax = t91;

    // 0x1806f8085: xor r9, rbx
    r9 = t92;

    // 0x1806f8088: imul r9, r8
    r9 = t93;

    // 0x1806f808c: xor rax, r14
    rax = t94;

    // 0x1806f808f: imul rax, rdi
    rax = t95;

    // 0x1806f8093: xor r9, rax
    r9 = t96;

    // 0x1806f80a0: xor r8, r9
    r8 = t97;

    // 0x1806f80ad: mov r9, r11
    r9 = v14602;

    // 0x1806f80b0: xor r9, rdi
    r9 = t98;

    // 0x1806f80b3: imul r9, rdi
    r9 = t99;

    // 0x1806f80b7: mov rcx, r9
    rcx = v14731;

    // 0x1806f80ba: shr rcx, 0x3c
    rcx = t100;

    // 0x1806f80be: mov r14, r9
    r14 = v14731;

    // 0x1806f80c1: shr r14, 0x20
    r14 = t101;

    // 0x1806f80c5: shr r14, cl
    r14 = t102;

    // 0x1806f80c8: xor r14, r9
    r14 = t103;

    // 0x1806f80cb: imul r14, rdi
    r14 = t104;

    // 0x1806f80cf: xor r14, rax
    r14 = t105;

    // 0x1806f80dc: xor rbx, r14
    rbx = t106;

    // 0x1806f80e9: mov r9, r11
    r9 = v14602;

    // 0x1806f80ec: xor r9, rdi
    r9 = t107;

    // 0x1806f80ef: imul r9, rdi
    r9 = t108;

    // 0x1806f80f3: mov rcx, r9
    rcx = v14798;

    // 0x1806f80f6: shr rcx, 0x3c
    rcx = t109;

    // 0x1806f80fa: mov r14, r9
    r14 = v14798;

    // 0x1806f80fd: shr r14, 0x20
    r14 = t110;

    // 0x1806f8101: shr r14, cl
    r14 = t111;

    // 0x1806f8104: or rbx, r8
    rbx = t112;

    // 0x1806f8107: xor r14, r9
    r14 = t113;

    // 0x1806f810a: imul r14, rdi
    r14 = t114;

    // 0x1806f810e: xor r14, rax
    r14 = t115;

    // 0x1806f811b: xor rcx, r14
    rcx = t116;

    // 0x1806f8129: mov r14, qword ptr [rbp - 0x10]
    r14 = v13112;

    // 0x1806f8138: add r8, rsi
    r8 = v14215;

    // 0x1806f8145: sub r9, r8
    r9 = t117;

    // 0x1806f814c: mov r12, rdi
    r12 = v14885;

    // 0x1806f8155: or rcx, rbx
    rcx = t118;

    // 0x1806f8158: sete dil
    rdi = t119;

    // 0x1806f815c: mov r15, rdi
    r15 = v14938;

    // 0x1806f8169: xor r11, rdi
    r11 = t120;

    // 0x1806f816c: imul r11, rdi
    r11 = t121;

    // 0x1806f8170: mov rcx, r11
    rcx = v14951;

    // 0x1806f8173: shr rcx, 0x3c
    rcx = t122;

    // 0x1806f8177: mov rbx, r11
    rbx = v14951;

    // 0x1806f817a: shr rbx, 0x20
    rbx = t123;

    // 0x1806f817e: shr rbx, cl
    rbx = t124;

    // 0x1806f8184: xor rbx, r11
    rbx = t125;

    // 0x1806f8187: imul rbx, rdi
    rbx = t126;

    // 0x1806f818b: xor rbx, rax
    rbx = t127;

    // 0x1806f818e: sub rbx, rsi
    rbx = t128;

    // 0x1806f8191: sub rbx, r10
    rbx = v15005;

    // 0x1806f8194: sub rbx, rdx
    rbx = v15013;

    // 0x1806f8197: sub rbx, r9
    rbx = v15021;

    // 0x1806f81a4: add rax, rbx
    rax = t129;

    // 0x1806f81a7: add r8, qword ptr [rbp - 0x98]
    r8 = t130;

    // 0x1806f81ae: add r8, r9
    r8 = v15047;

    // 0x1806f81bb: add rcx, r8
    rcx = t131;

    // 0x1806f81c6: add rcx, rax
    rcx = v15065;

    // 0x1806f81cd: mov rdi, qword ptr [rbp - 0x30]
    rdi = v12749;

    // 0x1806f81d1: mov rax, qword ptr [rbp - 0x40]
    rax = v12516;

    // 0x1806f81d5: sub rax, rdi
    rax = t132;

    // 0x1806f81d8: mov r11, qword ptr [rbp - 0x18]
    r11 = v14389;

    // 0x1806f81dc: or r11, r12
    r11 = v14911;

    // 0x1806f81df: mov r12, r11
    r12 = v15121;

    // 0x1806f81e2: mov rcx, qword ptr [rbp - 0x58]
    rcx = v13952;

    // 0x1806f81e6: or r12, rcx
    r12 = v15130;

    // 0x1806f81e9: or r13, r15
    r13 = v14980;

    // 0x1806f81f0: mov rdx, qword ptr [rbp - 0x60]
    rdx = v14105;

    // 0x1806f81f4: or r12, rdx
    r12 = t133;

    // 0x1806f81f7: or r12, r13
    r12 = v15159;

    // 0x1806f81fa: mov rsi, r12
    rsi = v15166;

    // 0x1806f81fd: mov r10, qword ptr [rbp - 0x20]
    r10 = v13722;

    // 0x1806f8201: or rsi, r10
    rsi = v15173;

    // 0x1806f820b: imul rax, rsi
    rax = t134;

    // 0x1806f820f: add rax, rdi
    rax = t135;

    // 0x1806f8216: mov rax, qword ptr [rbp - 0x38]
    rax = v12610;

    // 0x1806f821a: sub rax, qword ptr [rbp - 0x78]
    rax = v15218;

    // 0x1806f8226: or rdx, rcx
    rdx = t136;

    // 0x1806f8230: mov r9, qword ptr [rbp - 0xd8]
    r9 = v12708;

    // 0x1806f8237: mov r13d, r9d
    r13 = t137;

    // 0x1806f823f: and r13d, edx
    r13 = t138;

    // 0x1806f8247: mov ecx, r9d
    rcx = t139;

    // 0x1806f824a: and ecx, eax
    rcx = t140;

    // 0x1806f824c: add ecx, ecx
    rcx = t141;

    // 0x1806f824e: add eax, r9d
    rax = t142;

    // 0x1806f8251: and eax, edx
    rax = t143;

    // 0x1806f8253: neg ecx
    rcx = t144;

    // 0x1806f8255: add ecx, r9d
    rcx = t145;

    // 0x1806f8258: add ecx, 0x4ff913
    rcx = t146;

    // 0x1806f825e: and ecx, edx
    rcx = t147;

    // 0x1806f8260: mov rsi, r9
    rsi = v15261;

    // 0x1806f8263: shr rsi, 0x18
    rsi = t148;

    // 0x1806f8267: mov r8d, esi
    r8 = t149;

    // 0x1806f826a: and r8d, edx
    r8 = t150;

    // 0x1806f8273: mov rbx, r9
    rbx = v15261;

    // 0x1806f8276: shr rbx, 0x17
    rbx = t151;

    // 0x1806f827a: and ebx, 0xff8d920a
    rbx = t152;

    // 0x1806f8284: seta dil
    rdi = t153;

    // 0x1806f828b: adc esi, 0xffc6c905
    rsi = t154;

    // 0x1806f8291: mov eax, esi
    rax = t154;

    // 0x1806f8293: sub eax, ebx
    rax = t155;

    // 0x1806f8295: sub eax, edi
    rax = t156;

    // 0x1806f8297: mov edx, eax
    rdx = t156;

    // 0x1806f8299: shl rax, 0x18
    rax = t157;

    // 0x1806f829d: or rcx, rax
    rcx = t158;

    // 0x1806f82a0: and edx, r15d
    rdx = t159;

    // 0x1806f82a3: and esi, r15d
    rsi = t160;

    // 0x1806f82a6: mov r13, r9
    r13 = v15261;

    // 0x1806f82a9: shr r13, 0x30
    r13 = t161;

    // 0x1806f82ad: shr r9, 0x2f
    r9 = t162;

    // 0x1806f82b1: and r9d, 0x446b
    r9 = t163;

    // 0x1806f82bc: seta al
    rax = t164;

    // 0x1806f82c9: mov r15, qword ptr [rbp - 0xd0]
    r15 = v13248;

    // 0x1806f82d0: mov r14, qword ptr [rbp - 0xc8]
    r14 = v13318;

    // 0x1806f82db: or ebx, edi
    rbx = t165;

    // 0x1806f82dd: neg ebx
    rbx = t166;

    // 0x1806f82e7: sete dl
    rdx = t167;

    // 0x1806f82ea: and edx, edi
    rdx = t168;

    // 0x1806f82ec: or edx, eax
    rdx = t169;

    // 0x1806f82ee: add edx, r9d
    rdx = t170;

    // 0x1806f82f4: mov r8, qword ptr [rbp - 0x80]
    r8 = v12544;

    // 0x1806f82f8: mov rsi, qword ptr [rbp - 0x10]
    rsi = v15088;

    // 0x1806f82ff: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15199;

    // 0x1806f8307: adc r13w, 0
    r13 = t171;

    // 0x1806f830c: sub r13d, edx
    r13 = t172;

    // 0x1806f8319: and rcx, rax
    rcx = t173;

    // 0x1806f831c: add r13d, 0x2235
    r13 = t174;

    // 0x1806f8323: shl r13, 0x30
    r13 = t175;

    // 0x1806f8327: mov rdx, qword ptr [rbp - 0x78]
    rdx = v12891;

    // 0x1806f832b: sub rcx, rdx
    rcx = v15646;

    // 0x1806f832e: add rcx, r13
    rcx = t176;

    // 0x1806f8331: mov rdi, qword ptr [rbp - 8]
    rdi = v15139;

    // 0x1806f8335: or rdi, r11
    rdi = v15121;

    // 0x1806f833c: sub rcx, r10
    rcx = v15679;

    // 0x1806f833f: mov rsi, qword ptr [rbp - 0x38]
    rsi = v15220;

    // 0x1806f8343: sub rsi, r10
    rsi = v15715;

    // 0x1806f834a: mov r10, rdx
    r10 = v15669;

    // 0x1806f834d: mov r14, qword ptr [rbp - 0xa0]
    r14 = v15243;

    // 0x1806f8354: imul rcx, r14
    rcx = t177;

    // 0x1806f8358: add rax, rcx
    rax = v15731;

    // 0x1806f835b: sub rsi, rcx
    rsi = t178;

    // 0x1806f8362: add rsi, rax
    rsi = v15735;

    // 0x1806f8369: mov r11, qword ptr [rbp - 0x28]
    r11 = v13705;

    // 0x1806f8382: mov r9, qword ptr [rbp - 0xe8]
    r9 = v12667;

    // 0x1806f8389: mov rcx, r9
    rcx = v15796;

    // 0x1806f838c: imul rcx, rdx
    rcx = t179;

    // 0x1806f8390: add rcx, qword ptr [rbp - 0x70]
    rcx = v15800;

    // 0x1806f839e: mov rax, qword ptr [rbp - 0xf0]
    rax = v12695;

    // 0x1806f83a9: mov rsi, qword ptr [rbp - 0x30]
    rsi = v12749;

    // 0x1806f83b0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v13722;

    // 0x1806f83b4: mov r8, rdi
    r8 = v15830;

    // 0x1806f83be: sub r13, r8
    r13 = v15838;

    // 0x1806f83c1: imul r13, r14
    r13 = t180;

    // 0x1806f83c5: mov r15, qword ptr [rbp - 0x68]
    r15 = v12721;

    // 0x1806f83db: mov rsi, rbx
    rsi = v15866;

    // 0x1806f83de: sub rsi, r15
    rsi = v15870;

    // 0x1806f83e1: add rsi, r10
    rsi = v15727;

    // 0x1806f83e8: or r14, qword ptr [rbp - 0x88]
    r14 = t181;

    // 0x1806f83ef: or r14, r11
    r14 = t182;

    // 0x1806f83f2: imul r14, rcx
    r14 = t183;

    // 0x1806f8400: imul rcx, r9
    rcx = t184;

    // 0x1806f8407: imul rdx, r9
    rdx = t185;

    // 0x1806f840b: mov r11, r9
    r11 = v15796;

    // 0x1806f8418: imul r9, r11
    r9 = t186;

    // 0x1806f841c: add rcx, r14
    rcx = t187;

    // 0x1806f841f: sub rdx, r14
    rdx = t188;

    // 0x1806f8422: sub r9, r14
    r9 = t189;

    // 0x1806f8425: mov r11, rdx
    r11 = v15943;

    // 0x1806f8428: mov r14, qword ptr [rbp - 0x18]
    r14 = v14389;

    // 0x1806f8430: add rcx, r11
    rcx = v15935;

    // 0x1806f8433: sub r9, r11
    r9 = v15951;

    // 0x1806f8436: sub rdx, r11
    rdx = v15943;

    // 0x1806f8439: mov r11, qword ptr [rbp - 0xa8]
    r11 = v14496;

    // 0x1806f8444: add rcx, r9
    rcx = v15967;

    // 0x1806f8447: sub rdx, r9
    rdx = v15983;

    // 0x1806f844a: mov r9, qword ptr [rbp - 0x50]
    r9 = v14980;

    // 0x1806f844e: or r9, qword ptr [rbp - 0x48]
    r9 = v14885;

    // 0x1806f8456: add rdx, rcx
    rdx = v15997;

    // 0x1806f8459: mov r9, qword ptr [rbp - 0x80]
    r9 = v12544;

    // 0x1806f8464: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v12680;

    // 0x1806f846b: sub rcx, r10
    rcx = v16047;

    // 0x1806f846e: imul rcx, qword ptr [rbp - 0xb0]
    rcx = t190;

    // 0x1806f8476: add rcx, r10
    rcx = v16057;

    // 0x1806f8480: mov rcx, qword ptr [rbp - 0x30]
    rcx = v12749;

    // 0x1806f8484: add rcx, r8
    rcx = v16080;

    // 0x1806f8487: sub rax, r8
    rax = v15822;

    // 0x1806f848a: add rcx, r13
    rcx = t191;

    // 0x1806f848d: sub rax, r13
    rax = t192;

    // 0x1806f8495: add rax, rcx
    rax = v16098;

    // 0x1806f849f: mov r13, r9
    r13 = v16034;

    // 0x1806f84b0: sub rbx, rsi
    rbx = v15866;

    // 0x1806f84b3: mov rdx, rbx
    rdx = v16145;

    // 0x1806f84ba: mov r10, r14
    r10 = v15961;

    // 0x1806f84cb: add rax, rbx
    rax = v16145;

    // 0x1806f84ce: sub rax, rdx
    rax = v16167;

    // 0x1806f84d5: mov r14, r11
    r14 = v15991;

    // 0x1806f84e1: mov r9, rdi
    r9 = v16189;

    // 0x1806f84e4: or r9, r8
    r9 = v16191;

    // 0x1806f84ea: add r9, rdi
    r9 = v16202;

    // 0x1806f84f4: add rdi, r8
    rdi = v16191;

    // 0x1806f8519: add rdi, r11
    rdi = v16276;

    // 0x1806f851c: mov r8, rbx
    r8 = v16145;

    // 0x1806f851f: sub r8, r15
    r8 = v16291;

    // 0x1806f8522: add r8, rdi
    r8 = v16283;

    // 0x1806f8525: sub r8, rdx
    r8 = v16301;

    // 0x1806f8528: sub r8, rax
    r8 = v16309;

    // 0x1806f852b: add rax, rdx
    rax = v16155;

    // 0x1806f852e: add rcx, r15
    rcx = v15858;

    // 0x1806f8531: add rcx, rsi
    rcx = v15888;

    // 0x1806f8534: sub rbx, rax
    rbx = v16145;

    // 0x1806f8537: add rcx, rax
    rcx = v16325;

    // 0x1806f853a: mov r15, qword ptr [rbp - 0x48]
    r15 = v14885;

    // 0x1806f8542: sub rbx, r8
    rbx = v16349;

    // 0x1806f8545: add rcx, r8
    rcx = v16367;

    // 0x1806f8548: mov r11, qword ptr [rbp - 0x50]
    r11 = v14980;

    // 0x1806f8550: add rcx, rbx
    rcx = v16389;

    // 0x1806f855a: or r12, qword ptr [rbp - 0x88]
    r12 = t193;

    // 0x1806f8561: or r12, qword ptr [rbp - 0x28]
    r12 = t194;

    // 0x1806f856f: imul rax, r12
    rax = t195;

    // 0x1806f857d: add rcx, rax
    rcx = t196;

    // 0x1806f8599: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v13452;

    // 0x1806f85a7: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v14554;

    // 0x1806f85b1: sub rcx, rax
    rcx = v16475;

    // 0x1806f85b4: mov rsi, rcx
    rsi = v16483;

    // 0x1806f85cb: add rdx, rax
    rdx = v16503;

    // 0x1806f85df: add rax, rcx
    rax = v16521;

    // 0x1806f85f3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v13722;

    // 0x1806f8613: add rcx, rdx
    rcx = v16566;

    // 0x1806f8616: imul rcx, qword ptr [rbp - 0x58]
    rcx = v16568;

    // 0x1806f862b: imul rsi, qword ptr [rbp - 0x60]
    rsi = t197;

    // 0x1806f8630: sub rdx, rsi
    rdx = t198;

    // 0x1806f863d: add rdi, rdx
    rdi = t199;

    // 0x1806f8644: sub rdx, rdi
    rdx = v16602;

    // 0x1806f8651: add r8, rdx
    r8 = t200;

    // 0x1806f8658: sub rdx, r8
    rdx = v16624;

    // 0x1806f8665: add r9, rdx
    r9 = t201;

    // 0x1806f866c: sub rdx, r9
    rdx = v16646;

    // 0x1806f8679: add r10, rdx
    r10 = t202;

    // 0x1806f8680: add rax, qword ptr [rbp - 0x90]
    rax = v12529;

    // 0x1806f868a: add rax, rsi
    rax = t203;

    // 0x1806f868d: add rax, rdi
    rax = v16706;

    // 0x1806f8690: add rax, r8
    rax = v16714;

    // 0x1806f8693: add rax, r9
    rax = v16722;

    // 0x1806f8696: add rax, r10
    rax = v16730;

    // 0x1806f86a3: add rcx, rax
    rcx = t204;

    // 0x1806f86a6: add rcx, qword ptr [rbp - 0x10]
    rcx = t205;

    // 0x1806f86aa: mov r12, r13
    r12 = v16137;

    // 0x1806f86b4: pop rbp
    rbp = v12463;

    // 0x1803d1a3d: mov rsp, r12
    rsp = v16764;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v10664;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v15614;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v15755;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v16026;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v16061;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v11485;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10929;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v16118;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v11593;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v16393;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v11903;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v16442;

    // 0x18004bf23: mov r10, rcx
    r10 = v16806;

    // 0x18004bf26: imul r10, r9
    r10 = t206;

    // 0x18004bf2a: mov r8, r10
    r8 = v16989;

    // 0x18004bf2d: shr r8, 0x20
    r8 = t207;

    // 0x18004bf31: mov rcx, r10
    rcx = v16989;

    // 0x18004bf34: shr rcx, 0x3c
    rcx = t208;

    // 0x18004bf38: mov rax, r8
    rax = v16995;

    // 0x18004bf3b: shr rax, cl
    rax = t209;

    // 0x18004bf48: mov rdi, rdx
    rdi = v16808;

    // 0x18004bf4b: xor rax, r10
    rax = t210;

    // 0x18004bf4e: imul rax, r9
    rax = t211;

    // 0x18004bf52: shr r8, cl
    r8 = t212;

    // 0x18004bf55: mov rdx, qword ptr [rsp + 0x28]
    rdx = v16806;

    // 0x18004bf5a: xor rax, rdx
    rax = t213;

    // 0x18004bf5d: xor r8, r10
    r8 = t214;

    // 0x18004bf60: imul r8, r9
    r8 = t215;

    // 0x18004bf64: xor r8, rdx
    r8 = t216;

    // 0x18004bf71: imul rcx, r8
    rcx = t217;

    // 0x18004bf7f: xor rbx, rdx
    rbx = t218;

    // 0x18004bf82: xor rbx, rcx
    rbx = t219;

    // 0x18004bf8f: imul rcx, r8
    rcx = t220;

    // 0x18004bf9d: xor r9, rdx
    r9 = t221;

    // 0x18004bfa0: xor r9, rcx
    r9 = t222;

    // 0x18004bfb2: imul rcx, r8
    rcx = t223;

    // 0x18004bfc0: xor r15, rcx
    r15 = t224;

    // 0x18004bfcd: imul rcx, rax
    rcx = t225;

    // 0x18004bfd8: sub r12, rcx
    r12 = t226;

    // 0x18004bfe5: imul rcx, rax
    rcx = t227;

    // 0x18004bff0: sub r13, rcx
    r13 = t228;

    // 0x18004bffa: sub rbp, rcx
    rbp = t229;

    // 0x18004c007: imul rcx, rax
    rcx = t230;

    // 0x18004c012: sub rsi, rcx
    rsi = t231;

    // 0x18004c015: mov rdx, qword ptr [rdi + 0x10]
    rdx = 0x0;

    // 0x18004c019: mov rcx, qword ptr [rsp + 0x28]
    rcx = v16806;

    // 0x18004c01e: call r12
    rsp = 0x7fff001fef78;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t232;
    *(uint8_t*)0x7fff001fee4e = t233;
    *(uint8_t*)0x7fff001fee4d = t234;
    *(uint8_t*)0x7fff001fee4c = t235;
    *(uint8_t*)0x7fff001fee4b = t236;
    *(uint8_t*)0x7fff001fee4a = t237;
    *(uint8_t*)0x7fff001fee49 = t238;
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
    *(uint8_t*)0x7fff001fee7f = t239;
    *(uint8_t*)0x7fff001fee7e = t240;
    *(uint8_t*)0x7fff001fee7d = t241;
    *(uint8_t*)0x7fff001fee7c = t242;
    *(uint8_t*)0x7fff001fee7b = t243;
    *(uint8_t*)0x7fff001fee7a = t244;
    *(uint8_t*)0x7fff001fee79 = t245;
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
    *(uint8_t*)0x7fff001fee27 = t246;
    *(uint8_t*)0x7fff001fee26 = t247;
    *(uint8_t*)0x7fff001fee25 = t248;
    *(uint8_t*)0x7fff001fee24 = t249;
    *(uint8_t*)0x7fff001fee23 = t250;
    *(uint8_t*)0x7fff001fee22 = t251;
    *(uint8_t*)0x7fff001fee21 = t252;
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
    *(uint8_t*)0x7fff001feebf = t253;
    *(uint8_t*)0x7fff001feebe = t254;
    *(uint8_t*)0x7fff001feebd = t255;
    *(uint8_t*)0x7fff001feebc = t256;
    *(uint8_t*)0x7fff001feebb = t257;
    *(uint8_t*)0x7fff001feeba = t258;
    *(uint8_t*)0x7fff001feeb9 = t259;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t260;
    *(uint8_t*)0x7fff001feec6 = t261;
    *(uint8_t*)0x7fff001feec5 = t262;
    *(uint8_t*)0x7fff001feec4 = t263;
    *(uint8_t*)0x7fff001feec3 = t264;
    *(uint8_t*)0x7fff001feec2 = t265;
    *(uint8_t*)0x7fff001feec1 = t266;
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
    *(uint8_t*)0x7fff001feee7 = t267;
    *(uint8_t*)0x7fff001feee6 = t268;
    *(uint8_t*)0x7fff001feee5 = t269;
    *(uint8_t*)0x7fff001feee4 = t270;
    *(uint8_t*)0x7fff001feee3 = t271;
    *(uint8_t*)0x7fff001feee2 = t272;
    *(uint8_t*)0x7fff001feee1 = t273;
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
    *(uint8_t*)0x7fff001feeff = t274;
    *(uint8_t*)0x7fff001feefe = t275;
    *(uint8_t*)0x7fff001feefd = t276;
    *(uint8_t*)0x7fff001feefc = t277;
    *(uint8_t*)0x7fff001feefb = t278;
    *(uint8_t*)0x7fff001feefa = t279;
    *(uint8_t*)0x7fff001feef9 = t280;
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
    *(uint8_t*)0x7fff001fef0f = t281;
    *(uint8_t*)0x7fff001fef0e = t282;
    *(uint8_t*)0x7fff001fef0d = t283;
    *(uint8_t*)0x7fff001fef0c = t284;
    *(uint8_t*)0x7fff001fef0b = t285;
    *(uint8_t*)0x7fff001fef0a = t286;
    *(uint8_t*)0x7fff001fef09 = t287;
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
    *(uint8_t*)0x7fff001fef37 = t288;
    *(uint8_t*)0x7fff001fef36 = t289;
    *(uint8_t*)0x7fff001fef35 = t290;
    *(uint8_t*)0x7fff001fef34 = t291;
    *(uint8_t*)0x7fff001fef33 = t292;
    *(uint8_t*)0x7fff001fef32 = t293;
    *(uint8_t*)0x7fff001fef31 = t294;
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
    *(uint8_t*)0x7fff001fef67 = t295;
    *(uint8_t*)0x7fff001fef66 = t296;
    *(uint8_t*)0x7fff001fef65 = t297;
    *(uint8_t*)0x7fff001fef64 = t298;
    *(uint8_t*)0x7fff001fef63 = t299;
    *(uint8_t*)0x7fff001fef62 = t300;
    *(uint8_t*)0x7fff001fef61 = t301;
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
    *(uint8_t*)0x7fff001fef7f = t302;
    *(uint8_t*)0x7fff001fef7e = t303;
    *(uint8_t*)0x7fff001fef7d = t304;
    *(uint8_t*)0x7fff001fef7c = t305;
    *(uint8_t*)0x7fff001fef7b = t306;
    *(uint8_t*)0x7fff001fef7a = t307;
    *(uint8_t*)0x7fff001fef79 = t308;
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
    *(uint8_t*)0x7fff001fefbf = t309;
    *(uint8_t*)0x7fff001fefbe = t310;
    *(uint8_t*)0x7fff001fefbd = t311;
    *(uint8_t*)0x7fff001fefbc = t312;
    *(uint8_t*)0x7fff001fefbb = t313;
    *(uint8_t*)0x7fff001fefba = t314;
    *(uint8_t*)0x7fff001fefb9 = t315;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803eddf4: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181017d90: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181017d9e: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x181017db3: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x1807b67f9: push rbp
    *(uint8_t*)0x7fff001fee37 = t309;
    *(uint8_t*)0x7fff001fee36 = t310;
    *(uint8_t*)0x7fff001fee35 = t311;
    *(uint8_t*)0x7fff001fee34 = t312;
    *(uint8_t*)0x7fff001fee33 = t313;
    *(uint8_t*)0x7fff001fee32 = t314;
    *(uint8_t*)0x7fff001fee31 = t315;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807b6814: mov qword ptr [rbp - 0x208], rax
    *(uint8_t*)0x7fff001fec2f = 0x0;
    *(uint8_t*)0x7fff001fec2e = 0x0;
    *(uint8_t*)0x7fff001fec2d = 0x0;
    *(uint8_t*)0x7fff001fec2c = 0x0;
    *(uint8_t*)0x7fff001fec2b = 0x0;
    *(uint8_t*)0x7fff001fec2a = 0x0;
    *(uint8_t*)0x7fff001fec29 = 0x0;
    *(uint64_t*)0x7fff001fec28 = v2807;

    // 0x1807b683d: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v2833;

    // 0x1807b68be: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b68c4: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v2996;

    // 0x1807b68e1: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v2921;

    // 0x1807b690a: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v2977;

    // 0x1807b691c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b6923: mov qword ptr [rbp - 0x1d0], rdi
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v3121;

    // 0x1807b6931: mov dword ptr [rbp - 0x100], esi
    *(uint32_t*)0x7fff001fed30 = 0x1;

    // 0x1807b6977: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b697d: mov qword ptr [rbp - 0x1c8], rax
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3229;

    // 0x1807b698d: mov dword ptr [rbp - 0xfc], esi
    *(uint32_t*)0x7fff001fed34 = 0x1;

    // 0x1807b699b: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v2898;

    // 0x1807b69a3: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v3275;

    // 0x1807b69ba: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd95f6a3daf2cdcc3;

    // 0x1807b69c1: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v3311;

    // 0x1807b69d5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xd95f6a3daf2cdcc4;

    // 0x1807b69f5: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3357;

    // 0x1807b6a2a: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = t316;
    *(uint8_t*)0x7fff001fec7e = t317;
    *(uint8_t*)0x7fff001fec7d = t318;
    *(uint8_t*)0x7fff001fec7c = t319;
    *(uint8_t*)0x7fff001fec7b = t320;
    *(uint8_t*)0x7fff001fec7a = t321;
    *(uint8_t*)0x7fff001fec79 = t322;
    *(uint64_t*)0x7fff001fec78 = v3412;

    // 0x1807b6a38: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x96;
    *(uint8_t*)0x7fff001fed1e = 0xb1;
    *(uint8_t*)0x7fff001fed1d = 0x77;
    *(uint8_t*)0x7fff001fed1c = 0x8d;
    *(uint8_t*)0x7fff001fed1b = 0xfd;
    *(uint8_t*)0x7fff001fed1a = 0xf2;
    *(uint8_t*)0x7fff001fed19 = 0xf1;
    *(uint64_t*)0x7fff001fed18 = v3439;

    // 0x1807b6a44: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = t323;
    *(uint8_t*)0x7fff001fec9e = t324;
    *(uint8_t*)0x7fff001fec9d = t325;
    *(uint8_t*)0x7fff001fec9c = t326;
    *(uint8_t*)0x7fff001fec9b = t327;
    *(uint8_t*)0x7fff001fec9a = t328;
    *(uint8_t*)0x7fff001fec99 = t329;
    *(uint64_t*)0x7fff001fec98 = v3452;

    // 0x1807b6a50: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t330;
    *(uint8_t*)0x7fff001fec8e = t331;
    *(uint8_t*)0x7fff001fec8d = t332;
    *(uint8_t*)0x7fff001fec8c = t333;
    *(uint8_t*)0x7fff001fec8b = t334;
    *(uint8_t*)0x7fff001fec8a = t335;
    *(uint8_t*)0x7fff001fec89 = t336;
    *(uint64_t*)0x7fff001fec88 = v3465;

    // 0x1807b6a61: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t337;
    *(uint8_t*)0x7fff001fed3e = t338;
    *(uint8_t*)0x7fff001fed3d = t339;
    *(uint8_t*)0x7fff001fed3c = t340;
    *(uint8_t*)0x7fff001fed3b = t341;
    *(uint8_t*)0x7fff001fed3a = t342;
    *(uint8_t*)0x7fff001fed39 = t343;
    *(uint64_t*)0x7fff001fed38 = v3480;

    // 0x1807b6a68: mov ecx, dword ptr [r12 + 0xf0]
    *(bytes<0>*)<sym> = t344;

    // 0x1807b6a78: mov qword ptr [rbp - 0x1b0], r13
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x60;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x4;
    *(uint64_t*)0x7fff001fec80 = v3496;

    // 0x1807b6a87: mov qword ptr [rbp - 0x1c0], rdi
    *(uint8_t*)0x7fff001fec77 = t345;
    *(uint8_t*)0x7fff001fec76 = t346;
    *(uint8_t*)0x7fff001fec75 = t347;
    *(uint8_t*)0x7fff001fec74 = t348;
    *(uint8_t*)0x7fff001fec73 = t349;
    *(uint8_t*)0x7fff001fec72 = t350;
    *(uint8_t*)0x7fff001fec71 = t351;
    *(uint64_t*)0x7fff001fec70 = v3509;

    // 0x1807b6a96: mov qword ptr [rbp - 0x1e0], r9
    *(uint8_t*)0x7fff001fec57 = t352;
    *(uint8_t*)0x7fff001fec56 = t353;
    *(uint8_t*)0x7fff001fec55 = t354;
    *(uint8_t*)0x7fff001fec54 = t355;
    *(uint8_t*)0x7fff001fec53 = t356;
    *(uint8_t*)0x7fff001fec52 = t357;
    *(uint8_t*)0x7fff001fec51 = t358;
    *(uint64_t*)0x7fff001fec50 = v3522;

    // 0x1807b6aa5: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v3535;

    // 0x1807b6ab4: mov qword ptr [rbp - 0x1e8], rdi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v3548;

    // 0x1807b6ac3: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t359;
    *(uint8_t*)0x7fff001fed46 = t360;
    *(uint8_t*)0x7fff001fed45 = t361;
    *(uint8_t*)0x7fff001fed44 = t362;
    *(uint8_t*)0x7fff001fed43 = t363;
    *(uint8_t*)0x7fff001fed42 = t364;
    *(uint8_t*)0x7fff001fed41 = t365;
    *(uint64_t*)0x7fff001fed40 = v3561;

    // 0x1807b6ad2: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v3574;

    // 0x1807b6ae1: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v3587;

    // 0x1807b6ae8: mov qword ptr [rdx + rsi], r9
    *(uint8_t*)0x7fff001fed17 = t352;
    *(uint8_t*)0x7fff001fed16 = t353;
    *(uint8_t*)0x7fff001fed15 = t354;
    *(uint8_t*)0x7fff001fed14 = t355;
    *(uint8_t*)0x7fff001fed13 = t356;
    *(uint8_t*)0x7fff001fed12 = t357;
    *(uint8_t*)0x7fff001fed11 = t358;
    *(uint64_t*)0x7fff001fed10 = v3522;

    // 0x1807b6b2f: mov qword ptr [rsi + rdx], r13
    *(uint64_t*)0x7fff001fed10 = v3496;

    // 0x1807b6b72: mov dword ptr [rsi + rdx], ecx
    *(uint8_t*)0x7fff001fed13 = t292;
    *(uint8_t*)0x7fff001fed12 = t293;
    *(uint8_t*)0x7fff001fed11 = t294;
    *(uint32_t*)0x7fff001fed10 = v3493;

    // 0x1807b6bce: mov qword ptr [rdx + rsi], rdi
    *(uint64_t*)0x7fff001fed10 = v3821;

    // 0x1807b6be9: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x7f;
    *(uint8_t*)0x7fff001fec32 = 0xff;
    *(uint8_t*)0x7fff001fec31 = 0xb6;
    *(uint64_t*)0x7fff001fec30 = v3478;

    // 0x1807b6c24: mov qword ptr [rsi + rdx], rcx
    *(uint64_t*)0x7fff001fed10 = v3802;

    // 0x1807b6c78: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v3341;

    // 0x1807b6c94: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3255;

    // 0x1807b6c9e: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3392;

    // 0x1807b6ca8: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v3347;

    // 0x1807b6d18: cmp r11, 0x48
    *(bytes<0>*)<sym> = 0x1769a2632ae;

    // 0x1807b6d31: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3343;

    // 0x1807b6d67: mov qword ptr [rbp - 0x108], r13
    *(uint64_t*)0x7fff001fed28 = v4062;

    // 0x1807b6d87: cmp eax, esi
    *(bytes<0>*)<sym> = 0x1ff3f8;

    // 0x1807b6d96: mov qword ptr [rax + rdi], r9
    *(uint64_t*)0x7fff001fed10 = v4181;

    // 0x1807b6d9c: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x200c08;

    // 0x1807b6da9: mov qword ptr [rbp - 0x1a0], r12
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x7f;
    *(uint8_t*)0x7fff001fec94 = 0xff;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x1f;
    *(uint8_t*)0x7fff001fec91 = 0xee;
    *(uint64_t*)0x7fff001fec90 = v2673;

    // 0x1807b6dd3: cmp r13d, ecx
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x1807b6ddc: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x400;

    // 0x1807b6df1: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ff;

    // 0x1807b6e9a: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v4689;

    // 0x1807b6ec3: mov qword ptr [rbp - 0xd0], r9
    *(uint64_t*)0x7fff001fed60 = v4796;

    // 0x1807b6f1c: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b6f36: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v4997;

    // 0x1807b6f6d: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v5039;

    // 0x1807b6f78: cmp rdx, rax
    *(bytes<0>*)<sym> = t366;

    // 0x1807b6f7b: adc esi, 0
    *(bytes<0>*)<sym> = t367;

    // 0x1807b6fb3: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b6fbb: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b6fe1: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b6ff8: cmp r9w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b7002: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b70a0: mov qword ptr [rbp - 0x188], r10
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v5386;

    // 0x1807b70c9: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = 0x2e;
    *(uint8_t*)0x7fff001feca6 = 0xbb;
    *(uint8_t*)0x7fff001feca5 = 0x36;
    *(uint8_t*)0x7fff001feca4 = 0x4d;
    *(uint8_t*)0x7fff001feca3 = 0x65;
    *(uint8_t*)0x7fff001feca2 = 0x64;
    *(uint8_t*)0x7fff001feca1 = 0x68;
    *(uint64_t*)0x7fff001feca0 = v5502;

    // 0x1807b711e: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807b712b: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5690;

    // 0x1807b7197: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v5837;

    // 0x1807b71a8: mov dword ptr [rbp - 0x44], eax
    *(uint32_t*)0x7fff001fedec = 0x1ff3f8;

    // 0x1807b71cf: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v5920;

    // 0x1807b71da: mov dword ptr [rbp - 0x48], edx
    *(uint32_t*)0x7fff001fede8 = 0x3ffc00;

    // 0x1807b71e4: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5960;

    // 0x1807b71f8: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1ff3f8;

    // 0x1807b71fd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v6011;

    // 0x1807b7208: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v6024;

    // 0x1807b7214: cmp esi, edx
    *(bytes<0>*)<sym> = 0xffebde60;

    // 0x1807b7233: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x1c7e32;

    // 0x1807b7269: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x1;

    // 0x1807b727d: cmp r15d, ebx
    *(bytes<0>*)<sym> = 0xffe38000;

    // 0x1807b728b: test eax, 0x3ff801
    *(bytes<0>*)<sym> = 0x238000;

    // 0x1807b729a: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x800;

    // 0x1807b72b8: mov qword ptr [rbp - 0x98], r14
    *(uint64_t*)0x7fff001fed98 = v6310;

    // 0x1807b7307: mov qword ptr [rbp - 0xb8], rbx
    *(uint64_t*)0x7fff001fed78 = v6405;

    // 0x1807b731e: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v5766;

    // 0x1807b7329: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v6468;

    // 0x1807b7331: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v6486;

    // 0x1807b735a: cmp esi, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1807b7362: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x1807b7384: cmp dword ptr [rbp - 0xa8], esi
    *(bytes<0>*)<sym> = 0xfff90000;

    // 0x1807b73ed: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v6740;

    // 0x1807b73fb: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v6762;

    // 0x1807b7437: cmp edx, eax
    *(bytes<0>*)<sym> = 0x1ff3f8;

    // 0x1807b743f: cmp edi, edx
    *(bytes<0>*)<sym> = 0xffc17c60;

    // 0x1807b747d: test r8d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x1807b748d: cmp edx, r11d
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1807b749e: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x10a800;

    // 0x1807b74ad: cmp r9d, edx
    *(bytes<0>*)<sym> = 0xffd0a800;

    // 0x1807b74d7: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v7107;

    // 0x1807b7519: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v7188;

    // 0x1807b7555: cmp esi, ecx
    *(bytes<0>*)<sym> = 0x1ff3f8;

    // 0x1807b755c: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffcf1b30;

    // 0x1807b75a3: cmp esi, edi
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x1807b75ab: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc00;

    // 0x1807b75c6: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x34e800;

    // 0x1807b75f3: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = 0x3e;
    *(uint8_t*)0x7fff001fecbe = 0xb1;
    *(uint8_t*)0x7fff001fecbd = 0x2e;
    *(uint8_t*)0x7fff001fecbc = 0x9c;
    *(uint8_t*)0x7fff001fecbb = 0x5f;
    *(uint8_t*)0x7fff001fecba = 0x87;
    *(uint8_t*)0x7fff001fecb9 = 0x8d;
    *(uint64_t*)0x7fff001fecb8 = v7519;

    // 0x1807b7639: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x15;
    *(uint8_t*)0x7fff001fecc6 = 0xa0;
    *(uint8_t*)0x7fff001fecc5 = 0xfe;
    *(uint8_t*)0x7fff001fecc4 = 0x7;
    *(uint8_t*)0x7fff001fecc3 = 0x8d;
    *(uint8_t*)0x7fff001fecc2 = 0x65;
    *(uint8_t*)0x7fff001fecc1 = 0x75;
    *(uint64_t*)0x7fff001fecc0 = v7608;

    // 0x1807b7678: cmp edi, esi
    *(bytes<0>*)<sym> = 0xffdff3f8;

    // 0x1807b767f: cmp r8d, edi
    *(bytes<0>*)<sym> = 0x3f9920;

    // 0x1807b769d: mov qword ptr [rsi + rdi], r10
    *(uint64_t*)0x7fff001fed10 = v7731;

    // 0x1807b76d4: cmp ebx, esi
    *(bytes<0>*)<sym> = 0xfffffc01;

    // 0x1807b76dc: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x3ffc01;

    // 0x1807b76ee: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0xffc24fff;

    // 0x1807b76fa: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x24fff;

    // 0x1807b772b: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0xe6;
    *(uint8_t*)0x7fff001fecde = 0x61;
    *(uint8_t*)0x7fff001fecdd = 0x80;
    *(uint8_t*)0x7fff001fecdc = 0x49;
    *(uint8_t*)0x7fff001fecdb = 0xd;
    *(uint8_t*)0x7fff001fecda = 0xff;
    *(uint8_t*)0x7fff001fecd9 = 0xc8;
    *(uint64_t*)0x7fff001fecd8 = v7969;

    // 0x1807b7816: mov qword ptr [rbp - 0x90], r9
    *(uint64_t*)0x7fff001feda0 = v8140;

    // 0x1807b783a: mov dword ptr [rbp - 0xc0], r8d
    *(uint32_t*)0x7fff001fed70 = 0x0;

    // 0x1807b787e: mov qword ptr [rcx + r14], rbx
    *(uint64_t*)0x7fff001fed10 = v8320;

    // 0x1807b7896: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xa84430e9d8a6840a;

    // 0x1807b78a1: mov dword ptr [rbp - 0xb8], ecx
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x1807b78ac: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v8374;

    // 0x1807b78e5: mov qword ptr [rbp - 0x180], r10
    *(uint8_t*)0x7fff001fecb7 = 0x92;
    *(uint8_t*)0x7fff001fecb6 = 0x8a;
    *(uint8_t*)0x7fff001fecb5 = 0x66;
    *(uint8_t*)0x7fff001fecb4 = 0xe8;
    *(uint8_t*)0x7fff001fecb3 = 0xc1;
    *(uint8_t*)0x7fff001fecb2 = 0x8a;
    *(uint8_t*)0x7fff001fecb1 = 0x8f;
    *(uint64_t*)0x7fff001fecb0 = v8463;

    // 0x1807b7920: cmp eax, edx
    *(bytes<0>*)<sym> = 0x2898f0;

    // 0x1807b7925: cmp edx, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0xffebb78d;

    // 0x1807b7954: cmp r8d, edx
    *(bytes<0>*)<sym> = 0x2967ff;

    // 0x1807b7962: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x2967ff;

    // 0x1807b7975: cmp edx, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xffcb4ed8;

    // 0x1807b79ac: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v8777;

    // 0x1807b79c3: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v8805;

    // 0x1807b79d4: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xcf;
    *(uint8_t*)0x7fff001fecd6 = 0xa;
    *(uint8_t*)0x7fff001fecd5 = 0x8d;
    *(uint8_t*)0x7fff001fecd4 = 0x2c;
    *(uint8_t*)0x7fff001fecd3 = 0xb5;
    *(uint8_t*)0x7fff001fecd2 = 0xf4;
    *(uint8_t*)0x7fff001fecd1 = 0x44;
    *(uint64_t*)0x7fff001fecd0 = v8836;

    // 0x1807b7b06: cmp r8, rax
    *(bytes<0>*)<sym> = 0xdf7f0657df7e410f;

    // 0x1807b7b16: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9200;

    // 0x1807b7b4e: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v9271;

    // 0x1807b7b5f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v9289;

    // 0x1807b7ba4: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xd;
    *(uint8_t*)0x7fff001fecce = 0x3;
    *(uint8_t*)0x7fff001feccd = 0xe5;
    *(uint8_t*)0x7fff001feccc = 0xd6;
    *(uint8_t*)0x7fff001feccb = 0x94;
    *(uint8_t*)0x7fff001fecca = 0x9;
    *(uint8_t*)0x7fff001fecc9 = 0x7a;
    *(uint64_t*)0x7fff001fecc8 = v9375;

    // 0x1807b7bb3: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = 0x33;
    *(uint8_t*)0x7fff001fecfe = 0xb2;
    *(uint8_t*)0x7fff001fecfd = 0x3e;
    *(uint8_t*)0x7fff001fecfc = 0x3c;
    *(uint8_t*)0x7fff001fecfb = 0xa5;
    *(uint8_t*)0x7fff001fecfa = 0x8;
    *(uint8_t*)0x7fff001fecf9 = 0x65;
    *(uint64_t*)0x7fff001fecf8 = v9393;

    // 0x1807b7c40: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9542;

    // 0x1807b7c6a: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = 0xd2;
    *(uint8_t*)0x7fff001fecee = 0xd7;
    *(uint8_t*)0x7fff001feced = 0x7;
    *(uint8_t*)0x7fff001fecec = 0x2c;
    *(uint8_t*)0x7fff001feceb = 0xa2;
    *(uint8_t*)0x7fff001fecea = 0x30;
    *(uint8_t*)0x7fff001fece9 = 0x8e;
    *(uint64_t*)0x7fff001fece8 = v9598;

    // 0x1807b7cb3: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0xea;
    *(uint8_t*)0x7fff001fed06 = 0xf;
    *(uint8_t*)0x7fff001fed05 = 0x64;
    *(uint8_t*)0x7fff001fed04 = 0xaf;
    *(uint8_t*)0x7fff001fed03 = 0x64;
    *(uint8_t*)0x7fff001fed02 = 0xb;
    *(uint8_t*)0x7fff001fed01 = 0x13;
    *(uint64_t*)0x7fff001fed00 = v9685;

    // 0x1807b7cfd: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x19;
    *(uint8_t*)0x7fff001fecf6 = 0xbc;
    *(uint8_t*)0x7fff001fecf5 = 0x6d;
    *(uint8_t*)0x7fff001fecf4 = 0x27;
    *(uint8_t*)0x7fff001fecf3 = 0xf2;
    *(uint8_t*)0x7fff001fecf2 = 0x28;
    *(uint8_t*)0x7fff001fecf1 = 0xe;
    *(uint64_t*)0x7fff001fecf0 = v9772;

    // 0x1807b7d3a: mov qword ptr [rbp - 0x78], r9
    *(uint64_t*)0x7fff001fedb8 = v9843;

    // 0x1807b7d48: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0x9b;
    *(uint8_t*)0x7fff001fece6 = 0x45;
    *(uint8_t*)0x7fff001fece5 = 0x7e;
    *(uint8_t*)0x7fff001fece4 = 0xba;
    *(uint8_t*)0x7fff001fece3 = 0x24;
    *(uint8_t*)0x7fff001fece2 = 0xbd;
    *(uint8_t*)0x7fff001fece1 = 0xd1;
    *(uint64_t*)0x7fff001fece0 = v9872;

    // 0x1807b7d9c: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v9971;

    // 0x1807b7e04: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v10099;

    // 0x1807b7e47: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v10207;

    // 0x1807b7e5f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v10239;

    // 0x1807b7ea2: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x3d5e10;

    // 0x1807b7ea7: cmp edi, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0xffe158fc;

    // 0x1807b7ecb: mov qword ptr [rdi + r8], r9
    *(uint64_t*)0x7fff001fed10 = v10367;

    // 0x1807b7efc: cmp ebx, eax
    *(bytes<0>*)<sym> = 0xfffea7ff;

    // 0x1807b7f19: mov qword ptr [rsi + r9], r10
    *(uint64_t*)0x7fff001fed10 = v10482;

    // 0x1807b7f22: cmp eax, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xffe0ac27;

    // 0x1807b7f44: mov qword ptr [rsi + rdi], r8
    *(uint64_t*)0x7fff001fed10 = v10532;

    // 0x1807b8043: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t368;
    *(uint8_t*)0x7fff001fed3e = t369;
    *(uint8_t*)0x7fff001fed3d = t370;
    *(uint8_t*)0x7fff001fed3c = t371;
    *(uint8_t*)0x7fff001fed3b = t372;
    *(uint8_t*)0x7fff001fed3a = t373;
    *(uint8_t*)0x7fff001fed39 = t374;
    *(uint64_t*)0x7fff001fed38 = v10815;

    // 0x1807b8081: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t375;
    *(uint8_t*)0x7fff001fed5e = t376;
    *(uint8_t*)0x7fff001fed5d = t377;
    *(uint8_t*)0x7fff001fed5c = t378;
    *(uint8_t*)0x7fff001fed5b = t379;
    *(uint8_t*)0x7fff001fed5a = t380;
    *(uint8_t*)0x7fff001fed59 = t381;
    *(uint64_t*)0x7fff001fed58 = v10866;

    // 0x1807b81e7: cmp ecx, eax
    *(bytes<0>*)<sym> = 0xffdfbf10;

    // 0x1807b81ed: cmp eax, dword ptr [rbp - 0x44]
    *(bytes<0>*)<sym> = 0x102c79;

    // 0x1807b8212: mov qword ptr [rax + r8], rsi
    *(uint8_t*)0x7fff001fed17 = 0xcf;
    *(uint8_t*)0x7fff001fed16 = 0xa;
    *(uint8_t*)0x7fff001fed15 = 0x8d;
    *(uint8_t*)0x7fff001fed14 = 0x2c;
    *(uint8_t*)0x7fff001fed13 = 0xb5;
    *(uint8_t*)0x7fff001fed12 = 0xf4;
    *(uint8_t*)0x7fff001fed11 = 0x44;
    *(uint64_t*)0x7fff001fed10 = v11279;

    // 0x1807b823f: cmp edx, r8d
    *(bytes<0>*)<sym> = 0xffc21000;

    // 0x1807b8251: test r12d, 0x3fffff
    *(bytes<0>*)<sym> = 0x21000;

    // 0x1807b8261: cmp r8d, dword ptr [rbp - 0x48]
    *(bytes<0>*)<sym> = 0xfffefa65;

    // 0x1807b8270: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11437;

    // 0x1807b8274: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
    *(uint64_t*)0x7fff001fee48 = v10664;

    // 0x1807b8279: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t389;
    *(uint8_t*)0x7fff001fee7e = t390;
    *(uint8_t*)0x7fff001fee7d = t391;
    *(uint8_t*)0x7fff001fee7c = t392;
    *(uint8_t*)0x7fff001fee7b = t393;
    *(uint8_t*)0x7fff001fee7a = t394;
    *(uint8_t*)0x7fff001fee79 = t395;
    *(uint64_t*)0x7fff001fee78 = v10777;

    // 0x1807b8285: mov qword ptr [r12 + 0x78], rax
    *(uint8_t*)0x7fff001feebf = t396;
    *(uint8_t*)0x7fff001feebe = t397;
    *(uint8_t*)0x7fff001feebd = t398;
    *(uint8_t*)0x7fff001feebc = t399;
    *(uint8_t*)0x7fff001feebb = t400;
    *(uint8_t*)0x7fff001feeba = t401;
    *(uint8_t*)0x7fff001feeb9 = t402;
    *(uint64_t*)0x7fff001feeb8 = v11472;

    // 0x1807b8291: mov qword ptr [r12 + 0xb8], rax
    *(uint8_t*)0x7fff001feeff = t403;
    *(uint8_t*)0x7fff001feefe = t404;
    *(uint8_t*)0x7fff001feefd = t405;
    *(uint8_t*)0x7fff001feefc = t406;
    *(uint8_t*)0x7fff001feefb = t407;
    *(uint8_t*)0x7fff001feefa = t408;
    *(uint8_t*)0x7fff001feef9 = t409;
    *(uint64_t*)0x7fff001feef8 = v11485;

    // 0x1807b8299: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = v10929;

    // 0x1807b82a1: mov qword ptr [r12 + 0x120], r13
    *(uint64_t*)0x7fff001fef60 = v11154;

    // 0x1807b838a: mov qword ptr [r12 + 0x138], rsi
    *(uint8_t*)0x7fff001fef7f = t410;
    *(uint8_t*)0x7fff001fef7e = t411;
    *(uint8_t*)0x7fff001fef7d = t412;
    *(uint8_t*)0x7fff001fef7c = t413;
    *(uint8_t*)0x7fff001fef7b = t414;
    *(uint8_t*)0x7fff001fef7a = t415;
    *(uint8_t*)0x7fff001fef79 = t416;
    *(uint64_t*)0x7fff001fef78 = v11593;

    // 0x1807b83ac: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11794;

    // 0x1807b83b4: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint64_t*)0x7fff001fef90 = v11784;

    // 0x1807b83e9: mov qword ptr [r12 + 0x170], rax
    *(uint64_t*)0x7fff001fefb0 = v11858;

    // 0x1807b8422: mov qword ptr [r12 + 0x178], rcx
    *(uint8_t*)0x7fff001fefbf = t417;
    *(uint8_t*)0x7fff001fefbe = t418;
    *(uint8_t*)0x7fff001fefbd = t419;
    *(uint8_t*)0x7fff001fefbc = t420;
    *(uint8_t*)0x7fff001fefbb = t421;
    *(uint8_t*)0x7fff001fefba = t422;
    *(uint8_t*)0x7fff001fefb9 = t423;
    *(uint64_t*)0x7fff001fefb8 = v11903;

    // 0x1807b8449: mov qword ptr [r12 + 0x190], rax
    *(uint64_t*)0x7fff001fefd0 = v11936;

    // 0x1807b8502: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v12131;

    // 0x1807b852f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v12174;

    // 0x1807b8541: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12193;

    // 0x1807b855d: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v12216;

    // 0x1806f7935: push rbp
    *(uint8_t*)0x7fff001fee37 = t424;
    *(uint8_t*)0x7fff001fee36 = t425;
    *(uint8_t*)0x7fff001fee35 = t426;
    *(uint8_t*)0x7fff001fee34 = t427;
    *(uint8_t*)0x7fff001fee33 = t428;
    *(uint8_t*)0x7fff001fee32 = t429;
    *(uint8_t*)0x7fff001fee31 = t430;
    *(uint64_t*)0x7fff001fee30 = v12463;

    // 0x1806f7944: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0xe0;
    *(uint8_t*)0x7fff001fed9e = 0xc8;
    *(uint8_t*)0x7fff001fed9d = 0xb6;
    *(uint8_t*)0x7fff001fed9c = 0x6c;
    *(uint8_t*)0x7fff001fed9b = 0x78;
    *(uint8_t*)0x7fff001fed9a = 0xcd;
    *(uint8_t*)0x7fff001fed99 = 0xde;
    *(uint64_t*)0x7fff001fed98 = v12490;

    // 0x1806f7950: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t431;
    *(uint8_t*)0x7fff001fee2e = t432;
    *(uint8_t*)0x7fff001fee2d = t433;
    *(uint8_t*)0x7fff001fee2c = t434;
    *(uint8_t*)0x7fff001fee2b = t435;
    *(uint8_t*)0x7fff001fee2a = t436;
    *(uint8_t*)0x7fff001fee29 = t437;
    *(uint64_t*)0x7fff001fee28 = v12503;

    // 0x1806f7959: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t438;
    *(uint8_t*)0x7fff001fedf6 = t439;
    *(uint8_t*)0x7fff001fedf5 = t440;
    *(uint8_t*)0x7fff001fedf4 = t441;
    *(uint8_t*)0x7fff001fedf3 = t442;
    *(uint8_t*)0x7fff001fedf2 = t443;
    *(uint8_t*)0x7fff001fedf1 = t444;
    *(uint64_t*)0x7fff001fedf0 = v12516;

    // 0x1806f7962: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x1;
    *(uint8_t*)0x7fff001feda3 = 0x7f;
    *(uint8_t*)0x7fff001feda2 = 0xff;
    *(uint8_t*)0x7fff001feda1 = 0xb6;
    *(uint64_t*)0x7fff001feda0 = v12529;

    // 0x1806f7995: cmp r12, rdx
    *(bytes<0>*)<sym> = 0xde6652c613bb72c;

    // 0x1806f79c3: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = t445;
    *(uint8_t*)0x7fff001fedfe = t446;
    *(uint8_t*)0x7fff001fedfd = t447;
    *(uint8_t*)0x7fff001fedfc = t448;
    *(uint8_t*)0x7fff001fedfb = t449;
    *(uint8_t*)0x7fff001fedfa = t450;
    *(uint8_t*)0x7fff001fedf9 = t451;
    *(uint64_t*)0x7fff001fedf8 = v12610;

    // 0x1806f79ce: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v12576;

    // 0x1806f79d8: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x7f;
    *(uint8_t*)0x7fff001fedb4 = 0xff;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x1f;
    *(uint8_t*)0x7fff001fedb1 = 0xee;
    *(uint64_t*)0x7fff001fedb0 = v12544;

    // 0x1806f79e3: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t452;
    *(uint8_t*)0x7fff001fed4e = t453;
    *(uint8_t*)0x7fff001fed4d = t454;
    *(uint8_t*)0x7fff001fed4c = t455;
    *(uint8_t*)0x7fff001fed4b = t456;
    *(uint8_t*)0x7fff001fed4a = t457;
    *(uint8_t*)0x7fff001fed49 = t458;
    *(uint64_t*)0x7fff001fed48 = v12667;

    // 0x1806f79f1: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t459;
    *(uint8_t*)0x7fff001fed3e = t460;
    *(uint8_t*)0x7fff001fed3d = t461;
    *(uint8_t*)0x7fff001fed3c = t462;
    *(uint8_t*)0x7fff001fed3b = t463;
    *(uint8_t*)0x7fff001fed3a = t464;
    *(uint8_t*)0x7fff001fed39 = t465;
    *(uint64_t*)0x7fff001fed38 = v12680;

    // 0x1806f7a06: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v12695;

    // 0x1806f7a14: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = t466;
    *(uint8_t*)0x7fff001fed5e = t467;
    *(uint8_t*)0x7fff001fed5d = t468;
    *(uint8_t*)0x7fff001fed5c = t469;
    *(uint8_t*)0x7fff001fed5b = t470;
    *(uint8_t*)0x7fff001fed5a = t471;
    *(uint8_t*)0x7fff001fed59 = t472;
    *(uint64_t*)0x7fff001fed58 = v12708;

    // 0x1806f7a22: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v12721;

    // 0x1806f7a2d: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v12734;

    // 0x1806f7a42: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x7f;
    *(uint8_t*)0x7fff001fee04 = 0xff;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x1f;
    *(uint8_t*)0x7fff001fee01 = 0xf3;
    *(uint64_t*)0x7fff001fee00 = v12749;

    // 0x1806f7a7e: cmp r12, r8
    *(bytes<0>*)<sym> = 0xc147770b05e29b7f;

    // 0x1806f7a91: cmp r12, r14
    *(bytes<0>*)<sym> = 0xc147770b05e29b80;

    // 0x1806f7ae9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v12891;

    // 0x1806f7af6: cmp r13d, eax
    *(bytes<0>*)<sym> = 0x8;

    // 0x1806f7b0d: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f7b5e: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x8f22e07594a8c894;

    // 0x1806f7b90: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v13112;

    // 0x1806f7bda: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x9d;
    *(uint8_t*)0x7fff001fed66 = 0xee;
    *(uint8_t*)0x7fff001fed65 = 0x7d;
    *(uint8_t*)0x7fff001fed64 = 0x2c;
    *(uint8_t*)0x7fff001fed63 = 0xe0;
    *(uint8_t*)0x7fff001fed62 = 0xad;
    *(uint8_t*)0x7fff001fed61 = 0x52;
    *(uint64_t*)0x7fff001fed60 = v13248;

    // 0x1806f7c20: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x9a;
    *(uint8_t*)0x7fff001fed6e = 0x5f;
    *(uint8_t*)0x7fff001fed6d = 0x34;
    *(uint8_t*)0x7fff001fed6c = 0x6d;
    *(uint8_t*)0x7fff001fed6b = 0x6;
    *(uint8_t*)0x7fff001fed6a = 0x43;
    *(uint8_t*)0x7fff001fed69 = 0xd6;
    *(uint64_t*)0x7fff001fed68 = v13318;

    // 0x1806f7c8c: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0x98;
    *(uint8_t*)0x7fff001fed56 = 0x12;
    *(uint8_t*)0x7fff001fed55 = 0xb6;
    *(uint8_t*)0x7fff001fed54 = 0x42;
    *(uint8_t*)0x7fff001fed53 = 0xa;
    *(uint8_t*)0x7fff001fed52 = 0x20;
    *(uint8_t*)0x7fff001fed51 = 0x5;
    *(uint64_t*)0x7fff001fed50 = v13452;

    // 0x1806f7cb5: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v13503;

    // 0x1806f7cc9: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v13392;

    // 0x1806f7d02: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v13601;

    // 0x1806f7d4c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x33bf2094106a0b58;

    // 0x1806f7d52: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v13705;

    // 0x1806f7d63: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v13722;

    // 0x1806f7e28: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v13952;

    // 0x1806f7e74: cmp r11, rcx
    *(bytes<0>*)<sym> = t473;

    // 0x1806f7e9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t474;
    *(bytes<0>*)<sym> = t475;

    // 0x1806f7ea0: and esi, ecx
    *(bytes<0>*)<sym> = t476;

    // 0x1806f7ea5: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t477;
    *(uint8_t*)0x7fff001fedd6 = t478;
    *(uint8_t*)0x7fff001fedd5 = t479;
    *(uint8_t*)0x7fff001fedd4 = t480;
    *(uint8_t*)0x7fff001fedd3 = t481;
    *(uint8_t*)0x7fff001fedd2 = t482;
    *(uint8_t*)0x7fff001fedd1 = t483;
    *(uint64_t*)0x7fff001fedd0 = v14105;

    // 0x1806f7f8e: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v14389;

    // 0x1806f7fd8: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xce739a459eb3b107;

    // 0x1806f801a: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = 0x74;
    *(uint8_t*)0x7fff001fed7e = 0xe1;
    *(uint8_t*)0x7fff001fed7d = 0x49;
    *(uint8_t*)0x7fff001fed7c = 0x4e;
    *(uint8_t*)0x7fff001fed7b = 0x3a;
    *(uint8_t*)0x7fff001fed7a = 0x3a;
    *(uint8_t*)0x7fff001fed79 = 0x3b;
    *(uint64_t*)0x7fff001fed78 = v14554;

    // 0x1806f8122: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v14496;

    // 0x1806f814f: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v14885;

    // 0x1806f81be: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v14980;

    // 0x1806f81c9: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t484;
    *(uint8_t*)0x7fff001fee26 = t485;
    *(uint8_t*)0x7fff001fee25 = t486;
    *(uint8_t*)0x7fff001fee24 = t487;
    *(uint8_t*)0x7fff001fee23 = t488;
    *(uint8_t*)0x7fff001fee22 = t489;
    *(uint8_t*)0x7fff001fee21 = t490;
    *(uint64_t*)0x7fff001fee20 = v15088;

    // 0x1806f81ec: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v15139;

    // 0x1806f8204: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t491;
    *(uint8_t*)0x7fff001fed86 = t492;
    *(uint8_t*)0x7fff001fed85 = t493;
    *(uint8_t*)0x7fff001fed84 = t494;
    *(uint8_t*)0x7fff001fed83 = t495;
    *(uint8_t*)0x7fff001fed82 = t496;
    *(uint8_t*)0x7fff001fed81 = t497;
    *(uint64_t*)0x7fff001fed80 = v15177;

    // 0x1806f8212: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t498;
    *(uint8_t*)0x7fff001fedf6 = t499;
    *(uint8_t*)0x7fff001fedf5 = t500;
    *(uint8_t*)0x7fff001fedf4 = t501;
    *(uint8_t*)0x7fff001fedf3 = t502;
    *(uint8_t*)0x7fff001fedf2 = t503;
    *(uint8_t*)0x7fff001fedf1 = t504;
    *(uint64_t*)0x7fff001fedf0 = v15199;

    // 0x1806f821e: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t505;
    *(uint8_t*)0x7fff001fedfe = t506;
    *(uint8_t*)0x7fff001fedfd = t507;
    *(uint8_t*)0x7fff001fedfc = t508;
    *(uint8_t*)0x7fff001fedfb = t509;
    *(uint8_t*)0x7fff001fedfa = t510;
    *(uint8_t*)0x7fff001fedf9 = t511;
    *(uint64_t*)0x7fff001fedf8 = v15220;

    // 0x1806f8229: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = t512;
    *(uint8_t*)0x7fff001fed96 = t513;
    *(uint8_t*)0x7fff001fed95 = t514;
    *(uint8_t*)0x7fff001fed94 = t515;
    *(uint8_t*)0x7fff001fed93 = t516;
    *(uint8_t*)0x7fff001fed92 = t517;
    *(uint8_t*)0x7fff001fed91 = t518;
    *(uint64_t*)0x7fff001fed90 = v15243;

    // 0x1806f8237: mov r13d, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1806f823f: and r13d, edx
    *(bytes<0>*)<sym> = t520;

    // 0x1806f8247: mov ecx, r9d
    *(bytes<0>*)<sym> = t519;

    // 0x1806f824a: and ecx, eax
    *(bytes<0>*)<sym> = t521;

    // 0x1806f824c: add ecx, ecx
    *(bytes<0>*)<sym> = t522;

    // 0x1806f824e: add eax, r9d
    *(bytes<0>*)<sym> = t523;

    // 0x1806f8251: and eax, edx
    *(bytes<0>*)<sym> = t524;

    // 0x1806f8253: neg ecx
    *(bytes<0>*)<sym> = t525;

    // 0x1806f8255: add ecx, r9d
    *(bytes<0>*)<sym> = t526;

    // 0x1806f8258: add ecx, 0x4ff913
    *(bytes<0>*)<sym> = t527;

    // 0x1806f825e: and ecx, edx
    *(bytes<0>*)<sym> = t528;

    // 0x1806f8267: mov r8d, esi
    *(bytes<0>*)<sym> = t529;

    // 0x1806f826a: and r8d, edx
    *(bytes<0>*)<sym> = t530;

    // 0x1806f827a: and ebx, 0xff8d920a
    *(bytes<0>*)<sym> = t531;

    // 0x1806f8282: cmp ecx, eax
    *(bytes<0>*)<sym> = t532;

    // 0x1806f8288: cmp eax, r13d
    *(bytes<0>*)<sym> = t533;

    // 0x1806f828b: adc esi, 0xffc6c905
    *(bytes<0>*)<sym> = t534;

    // 0x1806f8293: sub eax, ebx
    *(bytes<0>*)<sym> = t535;

    // 0x1806f8295: sub eax, edi
    *(bytes<0>*)<sym> = t536;

    // 0x1806f82a0: and edx, r15d
    *(bytes<0>*)<sym> = t537;

    // 0x1806f82a3: and esi, r15d
    *(bytes<0>*)<sym> = t538;

    // 0x1806f82b1: and r9d, 0x446b
    *(bytes<0>*)<sym> = t539;

    // 0x1806f82ba: cmp edx, esi
    *(bytes<0>*)<sym> = t540;

    // 0x1806f82d7: mov qword ptr [rdx + r15], r14
    *(uint8_t*)0x7fff001fed2f = 0x9a;
    *(uint8_t*)0x7fff001fed2e = 0x5f;
    *(uint8_t*)0x7fff001fed2d = 0x34;
    *(uint8_t*)0x7fff001fed2c = 0x6d;
    *(uint8_t*)0x7fff001fed2b = 0x6;
    *(uint8_t*)0x7fff001fed2a = 0x43;
    *(uint8_t*)0x7fff001fed29 = 0xd6;
    *(uint64_t*)0x7fff001fed28 = v15520;

    // 0x1806f82db: or ebx, edi
    *(bytes<0>*)<sym> = t541;

    // 0x1806f82dd: neg ebx
    *(bytes<0>*)<sym> = t542;

    // 0x1806f82e1: test ebx, 0xffffff
    *(bytes<0>*)<sym> = t543;

    // 0x1806f82ea: and edx, edi
    *(bytes<0>*)<sym> = t544;

    // 0x1806f82ec: or edx, eax
    *(bytes<0>*)<sym> = t545;

    // 0x1806f82ee: add edx, r9d
    *(bytes<0>*)<sym> = t546;

    // 0x1806f82f1: cmp esi, r8d
    *(bytes<0>*)<sym> = t547;

    // 0x1806f82fc: mov qword ptr [r8], rsi
    *(uint8_t*)0x7fff001fee47 = t548;
    *(uint8_t*)0x7fff001fee46 = t549;
    *(uint8_t*)0x7fff001fee45 = t550;
    *(uint8_t*)0x7fff001fee44 = t551;
    *(uint8_t*)0x7fff001fee43 = t552;
    *(uint8_t*)0x7fff001fee42 = t553;
    *(uint8_t*)0x7fff001fee41 = t554;
    *(uint64_t*)0x7fff001fee40 = v15601;

    // 0x1806f8303: mov qword ptr [r8 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t555;
    *(uint8_t*)0x7fff001fee7e = t556;
    *(uint8_t*)0x7fff001fee7d = t557;
    *(uint8_t*)0x7fff001fee7c = t558;
    *(uint8_t*)0x7fff001fee7b = t559;
    *(uint8_t*)0x7fff001fee7a = t560;
    *(uint8_t*)0x7fff001fee79 = t561;
    *(uint64_t*)0x7fff001fee78 = v15614;

    // 0x1806f830c: sub r13d, edx
    *(bytes<0>*)<sym> = t562;

    // 0x1806f831c: add r13d, 0x2235
    *(bytes<0>*)<sym> = t563;

    // 0x1806f8338: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v15689;

    // 0x1806f8365: mov qword ptr [r8 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t564;
    *(uint8_t*)0x7fff001feebe = t565;
    *(uint8_t*)0x7fff001feebd = t566;
    *(uint8_t*)0x7fff001feebc = t567;
    *(uint8_t*)0x7fff001feebb = t568;
    *(uint8_t*)0x7fff001feeba = t569;
    *(uint8_t*)0x7fff001feeb9 = t570;
    *(uint64_t*)0x7fff001feeb8 = v15755;

    // 0x1806f8374: mov qword ptr [rbp - 0x28], r11
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v15776;

    // 0x1806f845d: mov qword ptr [r9 + 0x80], rdx
    *(uint8_t*)0x7fff001feec7 = t571;
    *(uint8_t*)0x7fff001feec6 = t572;
    *(uint8_t*)0x7fff001feec5 = t573;
    *(uint8_t*)0x7fff001feec4 = t574;
    *(uint8_t*)0x7fff001feec3 = t575;
    *(uint8_t*)0x7fff001feec2 = t576;
    *(uint8_t*)0x7fff001feec1 = t577;
    *(uint64_t*)0x7fff001feec0 = v16026;

    // 0x1806f8479: mov qword ptr [r9 + 0xa0], rcx
    *(uint8_t*)0x7fff001feee7 = t578;
    *(uint8_t*)0x7fff001feee6 = t579;
    *(uint8_t*)0x7fff001feee5 = t580;
    *(uint8_t*)0x7fff001feee4 = t581;
    *(uint8_t*)0x7fff001feee3 = t582;
    *(uint8_t*)0x7fff001feee2 = t583;
    *(uint8_t*)0x7fff001feee1 = t584;
    *(uint64_t*)0x7fff001feee0 = v16061;

    // 0x1806f8498: mov qword ptr [r9 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t585;
    *(uint8_t*)0x7fff001fef66 = t586;
    *(uint8_t*)0x7fff001fef65 = t587;
    *(uint8_t*)0x7fff001fef64 = t588;
    *(uint8_t*)0x7fff001fef63 = t589;
    *(uint8_t*)0x7fff001fef62 = t590;
    *(uint8_t*)0x7fff001fef61 = t591;
    *(uint64_t*)0x7fff001fef60 = v16118;

    // 0x1806f84fa: cmp rdi, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1806f8501: cmp rdi, r9
    *(bytes<0>*)<sym> = v16226;

    // 0x1806f8553: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v16393;

    // 0x1806f8588: mov qword ptr [r13 + 0x190], rcx
    *(uint64_t*)0x7fff001fefd0 = v16442;

    // 0x1806f85e2: mov qword ptr [r13 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v16533;

    // 0x1803d1a40: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x1a;
    *(uint64_t*)0x7fff001fee38 = 0x1803d1a45;

    // 0x1803d1a4d: call 0x18004bf04
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x1a;
    *(uint64_t*)0x7fff001feff8 = 0x1803d1a52;

    // 0x18004bf04: push r15
    *(uint8_t*)0x7fff001feff7 = t592;
    *(uint8_t*)0x7fff001feff6 = t593;
    *(uint8_t*)0x7fff001feff5 = t594;
    *(uint8_t*)0x7fff001feff4 = t595;
    *(uint8_t*)0x7fff001feff3 = t596;
    *(uint8_t*)0x7fff001feff2 = t597;
    *(uint8_t*)0x7fff001feff1 = t598;
    *(uint64_t*)0x7fff001feff0 = v16814;

    // 0x18004bf06: push r14
    *(uint8_t*)0x7fff001fefef = t599;
    *(uint8_t*)0x7fff001fefee = t600;
    *(uint8_t*)0x7fff001fefed = t601;
    *(uint8_t*)0x7fff001fefec = t602;
    *(uint8_t*)0x7fff001fefeb = t603;
    *(uint8_t*)0x7fff001fefea = t604;
    *(uint8_t*)0x7fff001fefe9 = t605;
    *(uint64_t*)0x7fff001fefe8 = v16818;

    // 0x18004bf08: push r13
    *(uint8_t*)0x7fff001fefe7 = t606;
    *(uint8_t*)0x7fff001fefe6 = t607;
    *(uint8_t*)0x7fff001fefe5 = t608;
    *(uint8_t*)0x7fff001fefe4 = t609;
    *(uint8_t*)0x7fff001fefe3 = t610;
    *(uint8_t*)0x7fff001fefe2 = t611;
    *(uint8_t*)0x7fff001fefe1 = t612;
    *(uint64_t*)0x7fff001fefe0 = v16838;

    // 0x18004bf0a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v16828;

    // 0x18004bf0c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t613;
    *(uint8_t*)0x7fff001fefd6 = t614;
    *(uint8_t*)0x7fff001fefd5 = t615;
    *(uint8_t*)0x7fff001fefd4 = t616;
    *(uint8_t*)0x7fff001fefd3 = t617;
    *(uint8_t*)0x7fff001fefd2 = t618;
    *(uint8_t*)0x7fff001fefd1 = t619;
    *(uint64_t*)0x7fff001fefd0 = v16834;

    // 0x18004bf0d: push rdi
    *(uint8_t*)0x7fff001fefcf = t620;
    *(uint8_t*)0x7fff001fefce = t621;
    *(uint8_t*)0x7fff001fefcd = t622;
    *(uint8_t*)0x7fff001fefcc = t623;
    *(uint8_t*)0x7fff001fefcb = t624;
    *(uint8_t*)0x7fff001fefca = t625;
    *(uint8_t*)0x7fff001fefc9 = t626;
    *(uint64_t*)0x7fff001fefc8 = v16792;

    // 0x18004bf0e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t627;
    *(uint8_t*)0x7fff001fefc6 = t628;
    *(uint8_t*)0x7fff001fefc5 = t629;
    *(uint8_t*)0x7fff001fefc4 = t630;
    *(uint8_t*)0x7fff001fefc3 = t631;
    *(uint8_t*)0x7fff001fefc2 = t632;
    *(uint8_t*)0x7fff001fefc1 = t633;
    *(uint64_t*)0x7fff001fefc0 = v16848;

    // 0x18004bf0f: push rbx
    *(uint8_t*)0x7fff001fefbf = t634;
    *(uint8_t*)0x7fff001fefbe = t635;
    *(uint8_t*)0x7fff001fefbd = t636;
    *(uint8_t*)0x7fff001fefbc = t637;
    *(uint8_t*)0x7fff001fefbb = t638;
    *(uint8_t*)0x7fff001fefba = t639;
    *(uint8_t*)0x7fff001fefb9 = t640;
    *(uint64_t*)0x7fff001fefb8 = v16826;

    // 0x18004bf1e: mov qword ptr [rsp + 0x28], rcx
    *(uint8_t*)0x7fff001fefaf = t641;
    *(uint8_t*)0x7fff001fefae = t642;
    *(uint8_t*)0x7fff001fefad = t643;
    *(uint8_t*)0x7fff001fefac = t644;
    *(uint8_t*)0x7fff001fefab = t645;
    *(uint8_t*)0x7fff001fefaa = t646;
    *(uint8_t*)0x7fff001fefa9 = t647;
    *(uint64_t*)0x7fff001fefa8 = v16806;

    // 0x18004bf3e: cmp byte ptr [rdx + 0x19], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x18004bfa3: mov qword ptr [rsp + 0x30], r9
    *(uint8_t*)0x7fff001fefb7 = t648;
    *(uint8_t*)0x7fff001fefb6 = t649;
    *(uint8_t*)0x7fff001fefb5 = t650;
    *(uint8_t*)0x7fff001fefb4 = t651;
    *(uint8_t*)0x7fff001fefb3 = t652;
    *(uint8_t*)0x7fff001fefb2 = t653;
    *(uint8_t*)0x7fff001fefb1 = t654;
    *(uint64_t*)0x7fff001fefb0 = v17113;

    // 0x18004c01e: call r12
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x80;
    *(uint8_t*)0x7fff001fef7a = 0x4;
    *(uint8_t*)0x7fff001fef79 = 0xc0;
    *(uint64_t*)0x7fff001fef78 = 0x18004c021;

    // 0x246ad67ca4f245b0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t655;
    *(uint8_t*)0x610cf6aae75c0a2 = t655;

    // 0x246ad67ca4f245b2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t656;
    *(uint8_t*)0x610cf6aae75c0a2 = t656;

    // 0x246ad67ca4f245b4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t657;
    *(uint8_t*)0x610cf6aae75c0a2 = t657;

    // 0x246ad67ca4f245b6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t658;
    *(uint8_t*)0x610cf6aae75c0a2 = t658;

    // 0x246ad67ca4f245b8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t659;
    *(uint8_t*)0x610cf6aae75c0a2 = t659;

    // 0x246ad67ca4f245ba: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t660;
    *(uint8_t*)0x610cf6aae75c0a2 = t660;

    // 0x246ad67ca4f245bc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t661;
    *(uint8_t*)0x610cf6aae75c0a2 = t661;

    // 0x246ad67ca4f245be: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t662;
    *(uint8_t*)0x610cf6aae75c0a2 = t662;

    // 0x246ad67ca4f245c0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t663;
    *(uint8_t*)0x610cf6aae75c0a2 = t663;

    // 0x246ad67ca4f245c2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t664;
    *(uint8_t*)0x610cf6aae75c0a2 = t664;

    // 0x246ad67ca4f245c4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t665;
    *(uint8_t*)0x610cf6aae75c0a2 = t665;

    // 0x246ad67ca4f245c6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t666;
    *(uint8_t*)0x610cf6aae75c0a2 = t666;

    // 0x246ad67ca4f245c8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t667;
    *(uint8_t*)0x610cf6aae75c0a2 = t667;

    // 0x246ad67ca4f245ca: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t668;
    *(uint8_t*)0x610cf6aae75c0a2 = t668;

    // 0x246ad67ca4f245cc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t669;
    *(uint8_t*)0x610cf6aae75c0a2 = t669;

    // 0x246ad67ca4f245ce: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t670;
    *(uint8_t*)0x610cf6aae75c0a2 = t670;

    // 0x246ad67ca4f245d0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t671;
    *(uint8_t*)0x610cf6aae75c0a2 = t671;

    // 0x246ad67ca4f245d2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t672;
    *(uint8_t*)0x610cf6aae75c0a2 = t672;

    // 0x246ad67ca4f245d4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t673;
    *(uint8_t*)0x610cf6aae75c0a2 = t673;

    // 0x246ad67ca4f245d6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t674;
    *(uint8_t*)0x610cf6aae75c0a2 = t674;

    // 0x246ad67ca4f245d8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t675;
    *(uint8_t*)0x610cf6aae75c0a2 = t675;

    // 0x246ad67ca4f245da: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t676;
    *(uint8_t*)0x610cf6aae75c0a2 = t676;

    // 0x246ad67ca4f245dc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t677;
    *(uint8_t*)0x610cf6aae75c0a2 = t677;

    // 0x246ad67ca4f245de: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t678;
    *(uint8_t*)0x610cf6aae75c0a2 = t678;

    // 0x246ad67ca4f245e0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t679;
    *(uint8_t*)0x610cf6aae75c0a2 = t679;

    // 0x246ad67ca4f245e2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t680;
    *(uint8_t*)0x610cf6aae75c0a2 = t680;

    // 0x246ad67ca4f245e4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t681;
    *(uint8_t*)0x610cf6aae75c0a2 = t681;

    // 0x246ad67ca4f245e6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t682;
    *(uint8_t*)0x610cf6aae75c0a2 = t682;

    // 0x246ad67ca4f245e8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t683;
    *(uint8_t*)0x610cf6aae75c0a2 = t683;

    // 0x246ad67ca4f245ea: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t684;
    *(uint8_t*)0x610cf6aae75c0a2 = t684;

    // 0x246ad67ca4f245ec: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t685;
    *(uint8_t*)0x610cf6aae75c0a2 = t685;

    // 0x246ad67ca4f245ee: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t686;
    *(uint8_t*)0x610cf6aae75c0a2 = t686;

    // 0x246ad67ca4f245f0: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t687;
    *(uint8_t*)0x610cf6aae75c0a2 = t687;

    // 0x246ad67ca4f245f2: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t688;
    *(uint8_t*)0x610cf6aae75c0a2 = t688;

    // 0x246ad67ca4f245f4: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t689;
    *(uint8_t*)0x610cf6aae75c0a2 = t689;

    // 0x246ad67ca4f245f6: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t690;
    *(uint8_t*)0x610cf6aae75c0a2 = t690;

    // 0x246ad67ca4f245f8: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t691;
    *(uint8_t*)0x610cf6aae75c0a2 = t691;

    // 0x246ad67ca4f245fa: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t692;
    *(uint8_t*)0x610cf6aae75c0a2 = t692;

    // 0x246ad67ca4f245fc: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t693;
    *(uint8_t*)0x610cf6aae75c0a2 = t693;

    // 0x246ad67ca4f245fe: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t694;
    *(uint8_t*)0x610cf6aae75c0a2 = t694;

    // 0x246ad67ca4f24600: add byte ptr [rax], al
    *(uint8_t*)0x610cf6aae75c0a2 = t695;
    *(uint8_t*)0x610cf6aae75c0a2 = t695;
```
