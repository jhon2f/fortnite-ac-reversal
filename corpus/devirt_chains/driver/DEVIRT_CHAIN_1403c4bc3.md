# Devirtualized pseudocode — chain driver_1403c4bc3

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c4bc3` |
| seed | `0xb921b27772029d48` |
| insns_emulated | `4000` |
| expected_insns | `6460` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1414b36bc` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3572 |
| raw mem_writes | 4367 |
| stmts after lifting | 7939 |
| constant-only writes before fold | 5258 |
| constant-only writes after fold  | 5258 |
| byte-stores coalesced | 454 |
| stmts killed by DCE | 4423 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x80005
   r13 = 0x3333115eb2b3c147
   rsp = 0x7fff001fec50
   rip = 0x1414b36c0
```

## CSE common sub-expressions

```
    t1 = (v5934 - v5909)
    t2 = (v5867 - v5932)
    t3 = (v7585 * v3292)
    t4 = (v7593 ^ v7591)
    t5 = (v7595 * v7591)
    t6 = (v7606 >> 0x3c)
    t7 = (v7615 >> 0x20)
    t8 = (v7617 >> (zext<64>(extract<7:0>(v7608)) & 0x3f))
    t9 = (v7633 ^ v7631)
   t10 = (v7635 * v7631)
   t11 = (v7646 >> 0x3c)
   t12 = (v7655 >> 0x20)
   t13 = (v7657 >> (zext<64>(extract<7:0>(v7648)) & 0x3f))
   t14 = (v7624 ^ v7602)
   t15 = (v7671 * v7591)
   t16 = (v7664 ^ v7642)
   t17 = (v7682 * v7631)
   t18 = (v7689 ^ v7678)
   t19 = (v7700 ^ v7693)
   t20 = (v7711 ^ v7709)
   t21 = (v7713 * v7709)
   t22 = (v7724 >> 0x3c)
   t23 = (v7733 >> 0x20)
   t24 = (v7735 >> (zext<64>(extract<7:0>(v7726)) & 0x3f))
   t25 = (v7742 ^ v7720)
   t26 = (v7749 * v7709)
   t27 = (v7756 ^ v7678)
   t28 = (v7767 ^ v7760)
   t29 = (v7778 ^ v7776)
   t30 = (v7780 * v7776)
   t31 = (v7791 >> 0x3c)
   t32 = (v7800 >> 0x20)
   t33 = (v7802 >> (zext<64>(extract<7:0>(v7793)) & 0x3f))
   t34 = (v7769 | v7702)
   t35 = (v7809 ^ v7787)
   t36 = (v7823 * v7776)
   t37 = (v7830 ^ v7678)
   t38 = (v7841 ^ v7834)
   t39 = (v7843 | v7816)
   t40 = concat(0x0, ((v7912 == 1) ? 0x1 : 0x0))
   t41 = (v7587 ^ v7916)
   t42 = (v7918 * v7916)
   t43 = (v7929 >> 0x3c)
   t44 = (v7938 >> 0x20)
   t45 = (v7940 >> (zext<64>(extract<7:0>(v7931)) & 0x3f))
   t46 = (v7947 ^ v7925)
   t47 = (v7986 * v7916)
   t48 = (v7993 ^ v7678)
   t49 = (v8033 + v8025)
   t50 = (v8323 & v8319)
   t51 = (v8325 + v8325)
   t52 = (v8319 + v8321)
   t53 = (v8340 - v8332)
   t54 = (v8360 & v8358)
   t55 = (v8348 & v8358)
   t56 = (v8350 & v8358)
   t57 = (v8383 >> 0x29)
   t58 = (v8392 >> 0x28)
   t59 = zext<?>(v8401)
   t60 = concat(0x0, (((~(v8418) & ~(v8422)) == 1) ? 0x1 : 0x0))
   t61 = zext<?>(v8426)
   t62 = zext<?>(v8442)
   t63 = zext<?>(v8451)
   t64 = zext<?>(v8460)
   t65 = (v8461 << 0x29)
   t66 = (v8469 | v8376)
   t67 = (v8483 - v8476)
   t68 = (v8493 + v8476)
   t69 = (v8523 - v8515)
   t70 = (v8539 - v8515)
   t71 = (v8640 - v8633)
   t72 = (v8642 + v8650)
   t73 = (v8776 * v8778)
   t74 = (v8321 - v8476)
   t75 = (v8852 + v8476)
   t76 = (v8875 - v8868)
   t77 = (v8877 + v8885)
   t78 = (v9644 - v9646)
   t79 = (v9648 + v9656)
   t80 = (v9775 - v9757)
   t81 = (v9793 + v9785)
   t82 = (v11400 + v11475)
   t83 = (v11402 + v11475)
   t84 = (v14954 ^ v14950)
   t85 = (v14956 * v14950)
   t86 = (v14967 >> 0x3c)
   t87 = (v14976 >> 0x20)
   t88 = (v14978 >> (zext<64>(extract<7:0>(v14969)) & 0x3f))
   t89 = (v14994 ^ v14992)
   t90 = (v14996 * v14992)
   t91 = (v15007 >> 0x3c)
   t92 = (v15016 >> 0x20)
   t93 = (v15018 >> (zext<64>(extract<7:0>(v15009)) & 0x3f))
   t94 = (v14985 ^ v14963)
   t95 = (v15032 * v14950)
   t96 = (v15025 ^ v15003)
   t97 = (v15043 * v14992)
   t98 = (v15050 ^ v15039)
   t99 = concat(0x0, ((v15134 == 1) ? 0x1 : 0x0))
  t100 = (v15144 ^ v15142)
  t101 = (v15146 * v15142)
  t102 = (v15157 >> 0x3c)
  t103 = (v15166 >> 0x20)
  t104 = (v15168 >> (zext<64>(extract<7:0>(v15159)) & 0x3f))
  t105 = (v15175 ^ v15153)
  t106 = (v15182 * v15142)
  t107 = (v15189 ^ v15039)
  t108 = concat(0x0, ((v15215 == 1) ? 0x1 : 0x0))
  t109 = zext<?>(v15219)
  t110 = (v15231 ^ v15229)
  t111 = (v15233 * v15229)
  t112 = (v15244 >> 0x3c)
  t113 = (v15253 >> 0x20)
  t114 = (v15255 >> (zext<64>(extract<7:0>(v15246)) & 0x3f))
  t115 = (v15262 ^ v15240)
  t116 = (v15269 * v15229)
  t117 = concat(extract<63:8>(v15280), (((v15215 == 1) ? 0x1 : 0x0) & ((v15134 == 1) ? 0x1 : 0x0)))
  t118 = (v15276 ^ v15039)
  t119 = concat(0x0, ((v15311 == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v15315)
  t121 = (v14952 ^ v15325)
  t122 = (v15327 * v15325)
  t123 = (v15338 >> 0x3c)
  t124 = (v15347 >> 0x20)
  t125 = (v15349 >> (zext<64>(extract<7:0>(v15340)) & 0x3f))
  t126 = (v15356 ^ v15334)
  t127 = (v15382 * v15325)
  t128 = (v15389 ^ v15039)
  t129 = (v15408 + v15400)
  t130 = zext<?>(v15419)
  t131 = zext<?>(v15422)
  t132 = (v15410 * v15423)
  t133 = (v15579 - v15445)
  t134 = (v15924 - v15445)
  t135 = (v15926 - v15589)
  t136 = (v15942 + v15934)
  t137 = (v15978 - v15976)
  t138 = (v15980 - v15445)
  t139 = (v16454 - v15445)
  t140 = (v16456 - v15589)
  t141 = (v16472 - v16124)
  t142 = (v16528 + v16480)
  t143 = (v16549 - v15445)
  t144 = (v16556 - v15589)
  t145 = (v16572 - v16124)
  t146 = (v16622 + v16614)
  t147 = (v15445 + v11132)
  t148 = (v16632 + v15976)
  t149 = (v16640 + v16124)
  t150 = (v16664 + v16656)
  t151 = zext<?>(v16739)
  t152 = zext<?>(v16742)
  t153 = (v16743 + v16743)
  t154 = (v16737 + v16758)
  t155 = (v16760 - v16750)
  t156 = (v16781 | v15561)
  t157 = (v16783 | v11771)
  t158 = (v16801 | v16719)
  t159 = (v16815 * v16817)
  t160 = (v16823 + v16825)
  t161 = (v16827 - v16819)
  t162 = (v16817 - v16819)
  t163 = (v16849 - v16845)
  t164 = (v16762 & v16869)
  t165 = (v16880 >> 0x21)
  t166 = (v16878 >> 0x20)
  t167 = zext<?>(v16896)
  t168 = zext<?>(v16912)
  t169 = (v16764 & v16869)
  t170 = zext<?>(v16936)
  t171 = zext<?>(v16945)
  t172 = (v16946 << 0x21)
  t173 = (v16954 | v16921)
  t174 = (v16997 + v16961)
  t175 = (v16999 - v16819)
  t176 = (v17007 - v16845)
  t177 = (v16819 + v16978)
  t178 = (v17023 + v16845)
  t179 = (v16808 * v17092)
  t180 = (v17073 + v17100)
  t181 = (v17106 - v17113)
  t182 = (v17129 + v17121)
  t183 = (v17113 + v17141)
  t184 = (v17092 - v17141)
  t185 = (v17153 - v17100)
  t186 = (v17169 - v17145)
  t187 = (v17201 + v17193)
  t188 = (v17260 | v16774)
  t189 = (v17283 * v17248)
  t190 = (v17313 & 0xffffffffffffff00)
  t191 = (v17322 | v17315)
  t192 = (v17333 * v17324)
  t193 = (v17335 - v17311)
  t194 = (v17331 * v17311)
  t195 = (v17353 - v17349)
  t196 = (v17339 + v17369)
  t197 = -(v17369)
  t198 = (v17426 + v17385)
  t199 = (v16961 - v17438)
  t200 = (v17565 * v17557)
  t201 = (v17578 * v17576)
  t202 = (v17580 + v17559)
  t203 = (v17572 * v17553)
  t204 = (v17625 + v17592)
  t205 = (v17615 + v17592)
  t206 = (v17592 - v17641)
  t207 = (v17653 + v17602)
  t208 = (v17584 + v17641)
  t209 = (v17645 - v17641)
  t210 = (v17707 + v17699)
  t211 = (v17267 | v17731)
  t212 = (v17733 | v17740)
  t213 = (v17751 * v11729)
  t214 = (v17758 + v16978)
  t215 = (v17290 + v14209)
  t216 = concat(extract<63:8>(v17723), 0x1)
  t217 = (v17958 * v17960)
  t218 = (v17960 + v17966)
  t219 = (v17968 + v17950)
  t220 = (v17962 + v17950)
  t221 = (v17742 * v17976)
  t222 = (v17984 - v17992)
  t223 = (v17996 + v17966)
  t224 = (v17976 - v17992)
  t225 = (v18014 + v17992)
  t226 = zext<?>(v18161)
  t227 = concat(extract<63:8>(v18162), (((v15311 == 1) ? 0x1 : 0x0) & ((v15134 == 1) ? 0x1 : 0x0)))
  t228 = zext<?>(v18172)
  t229 = zext<?>(v18175)
  t230 = zext<?>(v18178)
  t231 = zext<?>(v18186)
  t232 = (v18205 | v17731)
  t233 = (v18267 | v17740)
  t234 = (v18115 * v18288)
  t235 = (v18299 * v18107)
  t236 = extract<127:64>((zext<?>(v18299) * 0x6fd683b223b71726))
  t237 = (v18302 + v18295)
  t238 = (v18301 + v12081)
  t239 = (v18306 + zext<?>(v18316))
  t240 = (v18427 * v18411)
  t241 = (v18403 + v18429)
  t242 = (v18419 - v18429)
  t243 = (v18411 - v18429)
  t244 = (v18433 + v18459)
  t245 = (v18449 - v18459)
  t246 = (v18629 * v15423)
  t247 = -(v18637)
  t248 = (v18656 + v18648)
  t249 = (v18648 - v18666)
  t250 = (v18678 + v18670)
  t251 = (v18670 - v18688)
  t252 = (v18700 + v18692)
  t253 = (v18722 + v18714)
  t254 = (v18736 + v18637)
  t255 = (v18744 + v18666)
  t256 = (v18752 + v18688)
  t257 = (v18776 + v16698)
  t258 = (v18792 + v18784)
  t259 = zext<?>(v18882)
  t260 = zext<?>(v18989)
  t261 = (v21451 + v21432)
  t262 = (v21472 + v21432)
  t263 = zext<?>(v21961)
  t264 = (v21977 | v21962)
  t265 = (v21993 ^ v21991)
  t266 = (v21995 * v21991)
  t267 = (v22006 >> 0x3c)
  t268 = (v22015 >> 0x20)
  t269 = (v22017 >> (zext<64>(extract<7:0>(v22008)) & 0x3f))
  t270 = (v22024 ^ v22002)
  t271 = (v22031 * v21991)
  t272 = (v22044 ^ v22042)
  t273 = (v22046 * v22042)
  t274 = (v22057 >> 0x3c)
  t275 = (v22066 >> 0x20)
  t276 = (v22068 >> (zext<64>(extract<7:0>(v22059)) & 0x3f))
  t277 = (v22075 ^ v22053)
  t278 = (v22082 * v22042)
  t279 = (v22038 ^ v22093)
  t280 = (v22197 ^ v22188)
  t281 = concat(0x0, ((v22211 == 1) ? 0x1 : 0x0))
  t282 = (v22228 ^ v22226)
  t283 = (v22230 * v22226)
  t284 = (v22241 >> 0x3c)
  t285 = (v22250 >> 0x20)
  t286 = (v22252 >> (zext<64>(extract<7:0>(v22243)) & 0x3f))
  t287 = (v22259 ^ v22237)
  t288 = (v22266 * v22226)
  t289 = (v22273 ^ v22195)
  t290 = (v22295 ^ v22277)
  t291 = (v22306 ^ v22304)
  t292 = (v22308 * v22304)
  t293 = (v22319 >> 0x3c)
  t294 = (v22328 >> 0x20)
  t295 = (v22330 >> (zext<64>(extract<7:0>(v22321)) & 0x3f))
  t296 = (v22337 ^ v22315)
  t297 = (v22344 * v22304)
  t298 = (v22351 ^ v22195)
  t299 = (v22362 ^ v22355)
  t300 = (v22364 | v22297)
  t301 = (v22206 | v22371)
  t302 = concat(0x0, ((v22401 == 0) ? 0x1 : 0x0))
  t303 = (v22405 * v22403)
  t304 = (v22434 - v22407)
  t305 = (v22450 + v22407)
  t306 = zext<?>(v22483)
  t307 = (v22840 * v22403)
  t308 = (v22822 - v22842)
  t309 = (v22854 + v22846)
  t310 = (v22874 - v22842)
  t311 = (v22804 + v22842)
  t312 = zext<?>(v22941)
  t313 = zext<?>(v22950)
  t314 = (v23356 ^ v23352)
  t315 = (v23358 * v23352)
  t316 = (v23369 >> 0x3c)
  t317 = (v23378 >> 0x20)
  t318 = (v23380 >> (zext<64>(extract<7:0>(v23371)) & 0x3f))
  t319 = (v23387 ^ v23365)
  t320 = (v23403 ^ v23401)
  t321 = (v23405 * v23401)
  t322 = (v23416 >> 0x3c)
  t323 = (v23425 >> 0x20)
  t324 = (v23427 >> (zext<64>(extract<7:0>(v23418)) & 0x3f))
  t325 = (v23394 * v23352)
  t326 = (v23434 ^ v23412)
  t327 = (v23445 * v23401)
  t328 = (v23441 ^ v23452)
  t329 = (v23465 ^ v23463)
  t330 = (v23467 * v23463)
  t331 = (v23478 >> 0x3c)
  t332 = (v23487 >> 0x20)
  t333 = (v23489 >> (zext<64>(extract<7:0>(v23480)) & 0x3f))
  t334 = (v23503 ^ v23456)
  t335 = (v23496 ^ v23474)
  t336 = (v23512 * v23463)
  t337 = (v23519 ^ v23452)
  t338 = (v23530 ^ v23523)
  t339 = (v23532 | v23505)
  t340 = concat(0x0, ((v23555 == 1) ? 0x1 : 0x0))
  t341 = (v23561 ^ v23559)
  t342 = (v23565 * v23559)
  t343 = (v23576 >> 0x3c)
  t344 = (v23585 >> 0x20)
  t345 = (v23587 >> (zext<64>(extract<7:0>(v23578)) & 0x3f))
  t346 = (v23594 ^ v23572)
  t347 = (v23601 * v23559)
  t348 = (v23608 ^ v23452)
  t349 = concat(0x0, ((v23627 == 1) ? 0x1 : 0x0))
  t350 = zext<?>(v23633)
  t351 = (v23764 * v23745)
  t352 = (v23794 - v23779)
  t353 = (v23693 + v23796)
  t354 = (v21984 ^ v23891)
  t355 = (v23893 * v23891)
  t356 = (v23904 >> 0x3c)
  t357 = (v23913 >> 0x20)
  t358 = (v23915 >> (zext<64>(extract<7:0>(v23906)) & 0x3f))
  t359 = (v23922 ^ v23900)
  t360 = (v23929 * v23891)
  t361 = (v23936 ^ v22195)
  t362 = (v23947 + v23940)
  t363 = concat(0x0, ((v23970 == 1) ? 0x1 : 0x0))
  t364 = zext<?>(v23976)
  t365 = (v23977 * v23949)
  t366 = (v23992 ^ v23990)
  t367 = (v23994 * v23990)
  t368 = (v24005 >> 0x3c)
  t369 = (v24014 >> 0x20)
  t370 = (v24016 >> (zext<64>(extract<7:0>(v24007)) & 0x3f))
  t371 = (v24023 ^ v24001)
  t372 = (v24030 * v23990)
  t373 = (v24037 ^ v23452)
  t374 = (v24059 - v23988)
  t375 = (v24069 + v24061)
  t376 = (v24071 * v23766)
  t377 = (v24079 + v23988)
  t378 = (v24149 - v24083)
  t379 = (v24142 - v24083)
  t380 = (v24179 + v24171)
  t381 = (v24208 - v24083)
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
  t466 = extract<63:56>(v3253)
  t467 = extract<55:48>(v3253)
  t468 = extract<47:40>(v3253)
  t469 = extract<39:32>(v3253)
  t470 = extract<31:24>(v3253)
  t471 = extract<23:16>(v3253)
  t472 = extract<15:8>(v3253)
  t473 = extract<63:56>(v3266)
  t474 = extract<55:48>(v3266)
  t475 = extract<47:40>(v3266)
  t476 = extract<39:32>(v3266)
  t477 = extract<31:24>(v3266)
  t478 = extract<23:16>(v3266)
  t479 = extract<15:8>(v3266)
  t480 = extract<63:56>(v3292)
  t481 = extract<55:48>(v3292)
  t482 = extract<47:40>(v3292)
  t483 = extract<39:32>(v3292)
  t484 = extract<31:24>(v3292)
  t485 = extract<23:16>(v3292)
  t486 = extract<15:8>(v3292)
  t487 = extract<63:56>(v3305)
  t488 = extract<55:48>(v3305)
  t489 = extract<47:40>(v3305)
  t490 = extract<39:32>(v3305)
  t491 = extract<31:24>(v3305)
  t492 = extract<23:16>(v3305)
  t493 = extract<15:8>(v3305)
  t494 = extract<63:56>(v3331)
  t495 = extract<55:48>(v3331)
  t496 = extract<47:40>(v3331)
  t497 = extract<39:32>(v3331)
  t498 = extract<31:24>(v3331)
  t499 = extract<23:16>(v3331)
  t500 = extract<15:8>(v3331)
  t501 = extract<63:56>(v3344)
  t502 = extract<55:48>(v3344)
  t503 = extract<47:40>(v3344)
  t504 = extract<39:32>(v3344)
  t505 = extract<31:24>(v3344)
  t506 = extract<23:16>(v3344)
  t507 = extract<15:8>(v3344)
  t508 = extract<63:56>(v3357)
  t509 = extract<55:48>(v3357)
  t510 = extract<47:40>(v3357)
  t511 = extract<39:32>(v3357)
  t512 = extract<31:24>(v3357)
  t513 = extract<23:16>(v3357)
  t514 = extract<15:8>(v3357)
  t515 = extract<63:56>(v3381)
  t516 = extract<55:48>(v3381)
  t517 = extract<47:40>(v3381)
  t518 = extract<39:32>(v3381)
  t519 = extract<31:24>(v3381)
  t520 = extract<23:16>(v3381)
  t521 = extract<15:8>(v3381)
  t522 = extract<63:56>(v5471)
  t523 = extract<55:48>(v5471)
  t524 = extract<47:40>(v5471)
  t525 = extract<39:32>(v5471)
  t526 = extract<31:24>(v5471)
  t527 = extract<23:16>(v5471)
  t528 = extract<15:8>(v5471)
  t529 = extract<63:56>(v5936)
  t530 = extract<55:48>(v5936)
  t531 = extract<47:40>(v5936)
  t532 = extract<39:32>(v5936)
  t533 = extract<31:24>(v5936)
  t534 = extract<23:16>(v5936)
  t535 = extract<15:8>(v5936)
  t536 = extract<63:56>(v7997)
  t537 = extract<55:48>(v7997)
  t538 = extract<47:40>(v7997)
  t539 = extract<39:32>(v7997)
  t540 = extract<31:24>(v7997)
  t541 = extract<23:16>(v7997)
  t542 = extract<15:8>(v7997)
  t543 = (extract<31:0>(v8394) & 0xd8f88)
  t544 = (v8376 - v8369)
  t545 = (extract<31:0>(v8424) | v8401)
  t546 = (v8369 - v8362)
  t547 = (extract<31:0>(v8385) + zext<?>(v8436))
  t548 = (v8442 - v8426)
  t549 = (v8451 + 0x6c7c4)
  t550 = extract<63:56>(v8601)
  t551 = extract<55:48>(v8601)
  t552 = extract<47:40>(v8601)
  t553 = extract<39:32>(v8601)
  t554 = extract<31:24>(v8601)
  t555 = extract<23:16>(v8601)
  t556 = extract<15:8>(v8601)
  t557 = extract<63:56>(v8788)
  t558 = extract<55:48>(v8788)
  t559 = extract<47:40>(v8788)
  t560 = extract<39:32>(v8788)
  t561 = extract<31:24>(v8788)
  t562 = extract<23:16>(v8788)
  t563 = extract<15:8>(v8788)
  t564 = extract<63:56>(v8856)
  t565 = extract<55:48>(v8856)
  t566 = extract<47:40>(v8856)
  t567 = extract<39:32>(v8856)
  t568 = extract<31:24>(v8856)
  t569 = extract<23:16>(v8856)
  t570 = extract<15:8>(v8856)
  t571 = extract<63:56>(v10124)
  t572 = extract<55:48>(v10124)
  t573 = extract<47:40>(v10124)
  t574 = extract<39:32>(v10124)
  t575 = extract<31:24>(v10124)
  t576 = extract<23:16>(v10124)
  t577 = extract<15:8>(v10124)
  t578 = extract<63:56>(v10100)
  t579 = extract<55:48>(v10100)
  t580 = extract<47:40>(v10100)
  t581 = extract<39:32>(v10100)
  t582 = extract<31:24>(v10100)
  t583 = extract<23:16>(v10100)
  t584 = extract<15:8>(v10100)
  t585 = extract<63:56>(v10108)
  t586 = extract<55:48>(v10108)
  t587 = extract<47:40>(v10108)
  t588 = extract<39:32>(v10108)
  t589 = extract<31:24>(v10108)
  t590 = extract<23:16>(v10108)
  t591 = extract<15:8>(v10108)
  t592 = extract<63:56>(v10140)
  t593 = extract<55:48>(v10140)
  t594 = extract<47:40>(v10140)
  t595 = extract<39:32>(v10140)
  t596 = extract<31:24>(v10140)
  t597 = extract<23:16>(v10140)
  t598 = extract<15:8>(v10140)
  t599 = extract<63:56>(v10138)
  t600 = extract<55:48>(v10138)
  t601 = extract<47:40>(v10138)
  t602 = extract<39:32>(v10138)
  t603 = extract<31:24>(v10138)
  t604 = extract<23:16>(v10138)
  t605 = extract<15:8>(v10138)
  t606 = extract<63:56>(v10242)
  t607 = extract<55:48>(v10242)
  t608 = extract<47:40>(v10242)
  t609 = extract<39:32>(v10242)
  t610 = extract<31:24>(v10242)
  t611 = extract<23:16>(v10242)
  t612 = extract<15:8>(v10242)
  t613 = extract<63:56>(v10238)
  t614 = extract<55:48>(v10238)
  t615 = extract<47:40>(v10238)
  t616 = extract<39:32>(v10238)
  t617 = extract<31:24>(v10238)
  t618 = extract<23:16>(v10238)
  t619 = extract<15:8>(v10238)
  t620 = extract<63:56>(v10130)
  t621 = extract<55:48>(v10130)
  t622 = extract<47:40>(v10130)
  t623 = extract<39:32>(v10130)
  t624 = extract<31:24>(v10130)
  t625 = extract<23:16>(v10130)
  t626 = extract<15:8>(v10130)
  t627 = extract<63:56>(v10088)
  t628 = extract<55:48>(v10088)
  t629 = extract<47:40>(v10088)
  t630 = extract<39:32>(v10088)
  t631 = extract<31:24>(v10088)
  t632 = extract<23:16>(v10088)
  t633 = extract<15:8>(v10088)
  t634 = extract<63:56>(v10392)
  t635 = extract<55:48>(v10392)
  t636 = extract<47:40>(v10392)
  t637 = extract<39:32>(v10392)
  t638 = extract<31:24>(v10392)
  t639 = extract<23:16>(v10392)
  t640 = extract<15:8>(v10392)
  t641 = extract<63:56>(v10389)
  t642 = extract<55:48>(v10389)
  t643 = extract<47:40>(v10389)
  t644 = extract<39:32>(v10389)
  t645 = extract<31:24>(v10389)
  t646 = extract<23:16>(v10389)
  t647 = extract<15:8>(v10389)
  t648 = extract<63:56>(v10383)
  t649 = extract<55:48>(v10383)
  t650 = extract<47:40>(v10383)
  t651 = extract<39:32>(v10383)
  t652 = extract<31:24>(v10383)
  t653 = extract<23:16>(v10383)
  t654 = extract<15:8>(v10383)
  t655 = extract<63:56>(v10122)
  t656 = extract<55:48>(v10122)
  t657 = extract<47:40>(v10122)
  t658 = extract<39:32>(v10122)
  t659 = extract<31:24>(v10122)
  t660 = extract<23:16>(v10122)
  t661 = extract<15:8>(v10122)
  t662 = extract<63:56>(v10395)
  t663 = extract<55:48>(v10395)
  t664 = extract<47:40>(v10395)
  t665 = extract<39:32>(v10395)
  t666 = extract<31:24>(v10395)
  t667 = extract<23:16>(v10395)
  t668 = extract<15:8>(v10395)
  t669 = extract<63:56>(v10353)
  t670 = extract<55:48>(v10353)
  t671 = extract<47:40>(v10353)
  t672 = extract<39:32>(v10353)
  t673 = extract<31:24>(v10353)
  t674 = extract<23:16>(v10353)
  t675 = extract<15:8>(v10353)
  t676 = extract<63:56>(v10743)
  t677 = extract<55:48>(v10743)
  t678 = extract<47:40>(v10743)
  t679 = extract<39:32>(v10743)
  t680 = extract<31:24>(v10743)
  t681 = extract<23:16>(v10743)
  t682 = extract<15:8>(v10743)
  t683 = extract<63:56>(v10386)
  t684 = extract<55:48>(v10386)
  t685 = extract<47:40>(v10386)
  t686 = extract<39:32>(v10386)
  t687 = extract<31:24>(v10386)
  t688 = extract<23:16>(v10386)
  t689 = extract<15:8>(v10386)
  t690 = extract<63:56>(v11171)
  t691 = extract<55:48>(v11171)
  t692 = extract<47:40>(v11171)
  t693 = extract<39:32>(v11171)
  t694 = extract<31:24>(v11171)
  t695 = extract<23:16>(v11171)
  t696 = extract<15:8>(v11171)
  t697 = extract<63:56>(v11246)
  t698 = extract<55:48>(v11246)
  t699 = extract<47:40>(v11246)
  t700 = extract<39:32>(v11246)
  t701 = extract<31:24>(v11246)
  t702 = extract<23:16>(v11246)
  t703 = extract<15:8>(v11246)
  t704 = extract<63:56>(v11335)
  t705 = extract<55:48>(v11335)
  t706 = extract<47:40>(v11335)
  t707 = extract<39:32>(v11335)
  t708 = extract<31:24>(v11335)
  t709 = extract<23:16>(v11335)
  t710 = extract<15:8>(v11335)
  t711 = extract<63:56>(v11348)
  t712 = extract<55:48>(v11348)
  t713 = extract<47:40>(v11348)
  t714 = extract<39:32>(v11348)
  t715 = extract<31:24>(v11348)
  t716 = extract<23:16>(v11348)
  t717 = extract<15:8>(v11348)
  t718 = extract<63:56>(v11710)
  t719 = extract<55:48>(v11710)
  t720 = extract<47:40>(v11710)
  t721 = extract<39:32>(v11710)
  t722 = extract<31:24>(v11710)
  t723 = extract<23:16>(v11710)
  t724 = extract<15:8>(v11710)
  t725 = extract<63:56>(v11729)
  t726 = extract<55:48>(v11729)
  t727 = extract<47:40>(v11729)
  t728 = extract<39:32>(v11729)
  t729 = extract<31:24>(v11729)
  t730 = extract<23:16>(v11729)
  t731 = extract<15:8>(v11729)
  t732 = extract<63:56>(v13991)
  t733 = extract<55:48>(v13991)
  t734 = extract<47:40>(v13991)
  t735 = extract<39:32>(v13991)
  t736 = extract<31:24>(v13991)
  t737 = extract<23:16>(v13991)
  t738 = extract<15:8>(v13991)
  t739 = (v15119 - v15126)
  t740 = (v15193 - v15200)
  t741 = extract<31:0>(v15217)
  t742 = (v15289 - v15296)
  t743 = extract<31:0>(v15313)
  t744 = ((v15311 == 1) ? 0x1 : 0x0)
  t745 = (((v15215 == 1) ? 0x1 : 0x0) & ((v15134 == 1) ? 0x1 : 0x0))
  t746 = zext<?>(v15418)
  t747 = (v15419 & v15315)
  t748 = extract<63:56>(v15423)
  t749 = extract<55:48>(v15423)
  t750 = extract<47:40>(v15423)
  t751 = extract<39:32>(v15423)
  t752 = extract<31:24>(v15422)
  t753 = extract<23:16>(v15422)
  t754 = extract<15:8>(v15422)
  t755 = extract<63:56>(v16698)
  t756 = extract<55:48>(v16698)
  t757 = extract<47:40>(v16698)
  t758 = extract<39:32>(v16698)
  t759 = extract<31:24>(v16698)
  t760 = extract<23:16>(v16698)
  t761 = extract<15:8>(v16698)
  t762 = extract<31:0>(v16737)
  t763 = (v16739 & 0x1346c551)
  t764 = extract<63:56>(v16783)
  t765 = extract<55:48>(v16783)
  t766 = extract<47:40>(v16783)
  t767 = extract<39:32>(v16783)
  t768 = extract<31:24>(v16783)
  t769 = extract<23:16>(v16783)
  t770 = extract<15:8>(v16783)
  t771 = (extract<31:0>(v16889) & 0xd8f8881)
  t772 = (v16871 - v16758)
  t773 = (extract<31:0>(v16882) + zext<?>(v16906))
  t774 = (v16871 - v16921)
  t775 = (v16912 - (v16896 + zext<?>(v16930)))
  t776 = (v16936 + 0x6c7c440)
  t777 = extract<63:56>(v17217)
  t778 = extract<55:48>(v17217)
  t779 = extract<47:40>(v17217)
  t780 = extract<39:32>(v17217)
  t781 = extract<31:24>(v17217)
  t782 = extract<23:16>(v17217)
  t783 = extract<15:8>(v17217)
  t784 = extract<63:56>(v17796)
  t785 = extract<55:48>(v17796)
  t786 = extract<47:40>(v17796)
  t787 = extract<39:32>(v17796)
  t788 = extract<31:24>(v17796)
  t789 = extract<23:16>(v17796)
  t790 = extract<15:8>(v17796)
  t791 = extract<63:56>(v17061)
  t792 = extract<55:48>(v17061)
  t793 = extract<47:40>(v17061)
  t794 = extract<39:32>(v17061)
  t795 = extract<31:24>(v17061)
  t796 = extract<23:16>(v17061)
  t797 = extract<15:8>(v17061)
  t798 = extract<63:56>(v17820)
  t799 = extract<55:48>(v17820)
  t800 = extract<47:40>(v17820)
  t801 = extract<39:32>(v17820)
  t802 = extract<31:24>(v17820)
  t803 = extract<23:16>(v17820)
  t804 = extract<15:8>(v17820)
  t805 = extract<63:56>(v17779)
  t806 = extract<55:48>(v17779)
  t807 = extract<47:40>(v17779)
  t808 = extract<39:32>(v17779)
  t809 = extract<31:24>(v17779)
  t810 = extract<23:16>(v17779)
  t811 = extract<15:8>(v17779)
  t812 = extract<63:56>(v17430)
  t813 = extract<55:48>(v17430)
  t814 = extract<47:40>(v17430)
  t815 = extract<39:32>(v17430)
  t816 = extract<31:24>(v17430)
  t817 = extract<23:16>(v17430)
  t818 = extract<15:8>(v17430)
  t819 = extract<63:56>(v17454)
  t820 = extract<55:48>(v17454)
  t821 = extract<47:40>(v17454)
  t822 = extract<39:32>(v17454)
  t823 = extract<31:24>(v17454)
  t824 = extract<23:16>(v17454)
  t825 = extract<15:8>(v17454)
  t826 = extract<63:56>(v17723)
  t827 = extract<55:48>(v17723)
  t828 = extract<47:40>(v17723)
  t829 = extract<39:32>(v17723)
  t830 = extract<31:24>(v17723)
  t831 = extract<23:16>(v17723)
  t832 = extract<15:8>(v17723)
  t833 = extract<63:56>(v17762)
  t834 = extract<55:48>(v17762)
  t835 = extract<47:40>(v17762)
  t836 = extract<39:32>(v17762)
  t837 = extract<31:24>(v17762)
  t838 = extract<23:16>(v17762)
  t839 = extract<15:8>(v17762)
  t840 = extract<63:56>(v17933)
  t841 = extract<55:48>(v17933)
  t842 = extract<47:40>(v17933)
  t843 = extract<39:32>(v17933)
  t844 = extract<31:24>(v17933)
  t845 = extract<23:16>(v17933)
  t846 = extract<15:8>(v17933)
  t847 = extract<63:56>(v18064)
  t848 = extract<55:48>(v18064)
  t849 = extract<47:40>(v18064)
  t850 = extract<39:32>(v18064)
  t851 = extract<31:24>(v18064)
  t852 = extract<23:16>(v18064)
  t853 = extract<15:8>(v18064)
  t854 = (((v15311 == 1) ? 0x1 : 0x0) & ((v15134 == 1) ? 0x1 : 0x0))
  t855 = zext<?>(v18171)
  t856 = (v18175 & v18172)
  t857 = (v18178 | 0x1)
  t858 = extract<63:56>(v18322)
  t859 = extract<55:48>(v18322)
  t860 = extract<47:40>(v18322)
  t861 = extract<39:32>(v18322)
  t862 = extract<31:24>(v18322)
  t863 = extract<23:16>(v18322)
  t864 = extract<15:8>(v18322)
  t865 = extract<63:56>(v18314)
  t866 = extract<55:48>(v18314)
  t867 = extract<47:40>(v18314)
  t868 = extract<39:32>(v18314)
  t869 = extract<31:24>(v18314)
  t870 = extract<23:16>(v18314)
  t871 = extract<15:8>(v18314)
  t872 = extract<63:56>(v18483)
  t873 = extract<55:48>(v18483)
  t874 = extract<47:40>(v18483)
  t875 = extract<39:32>(v18483)
  t876 = extract<31:24>(v18483)
  t877 = extract<23:16>(v18483)
  t878 = extract<15:8>(v18483)
  t879 = concat(v18331, v18332, v18333, v18334, v18335, v18336, v18337, v18338, v18342, v18343, v18344, v18345, v18346, v18347, v18348, v18349)
  t880 = extract<63:56>(v18864)
  t881 = extract<55:48>(v18864)
  t882 = extract<47:40>(v18864)
  t883 = extract<39:32>(v18864)
  t884 = extract<31:24>(v18864)
  t885 = extract<23:16>(v18864)
  t886 = extract<15:8>(v18864)
  t887 = extract<63:56>(v18840)
  t888 = extract<55:48>(v18840)
  t889 = extract<47:40>(v18840)
  t890 = extract<39:32>(v18840)
  t891 = extract<31:24>(v18840)
  t892 = extract<23:16>(v18840)
  t893 = extract<15:8>(v18840)
  t894 = extract<63:56>(v18848)
  t895 = extract<55:48>(v18848)
  t896 = extract<47:40>(v18848)
  t897 = extract<39:32>(v18848)
  t898 = extract<31:24>(v18848)
  t899 = extract<23:16>(v18848)
  t900 = extract<15:8>(v18848)
  t901 = extract<63:56>(v18880)
  t902 = extract<55:48>(v18880)
  t903 = extract<47:40>(v18880)
  t904 = extract<39:32>(v18880)
  t905 = extract<31:24>(v18880)
  t906 = extract<23:16>(v18880)
  t907 = extract<15:8>(v18880)
  t908 = extract<63:56>(v18878)
  t909 = extract<55:48>(v18878)
  t910 = extract<47:40>(v18878)
  t911 = extract<39:32>(v18878)
  t912 = extract<31:24>(v18878)
  t913 = extract<23:16>(v18878)
  t914 = extract<15:8>(v18878)
  t915 = extract<31:0>(v18834)
  t916 = extract<63:56>(v18977)
  t917 = extract<55:48>(v18977)
  t918 = extract<47:40>(v18977)
  t919 = extract<39:32>(v18977)
  t920 = extract<31:24>(v18977)
  t921 = extract<23:16>(v18977)
  t922 = extract<15:8>(v18977)
  t923 = extract<63:56>(v18983)
  t924 = extract<55:48>(v18983)
  t925 = extract<47:40>(v18983)
  t926 = extract<39:32>(v18983)
  t927 = extract<31:24>(v18983)
  t928 = extract<23:16>(v18983)
  t929 = extract<15:8>(v18983)
  t930 = extract<63:56>(v18979)
  t931 = extract<55:48>(v18979)
  t932 = extract<47:40>(v18979)
  t933 = extract<39:32>(v18979)
  t934 = extract<31:24>(v18979)
  t935 = extract<23:16>(v18979)
  t936 = extract<15:8>(v18979)
  t937 = extract<63:56>(v18870)
  t938 = extract<55:48>(v18870)
  t939 = extract<47:40>(v18870)
  t940 = extract<39:32>(v18870)
  t941 = extract<31:24>(v18870)
  t942 = extract<23:16>(v18870)
  t943 = extract<15:8>(v18870)
  t944 = extract<63:56>(v18828)
  t945 = extract<55:48>(v18828)
  t946 = extract<47:40>(v18828)
  t947 = extract<39:32>(v18828)
  t948 = extract<31:24>(v18828)
  t949 = extract<23:16>(v18828)
  t950 = extract<15:8>(v18828)
  t951 = extract<63:56>(v18838)
  t952 = extract<55:48>(v18838)
  t953 = extract<47:40>(v18838)
  t954 = extract<39:32>(v18838)
  t955 = extract<31:24>(v18838)
  t956 = extract<23:16>(v18838)
  t957 = extract<15:8>(v18838)
  t958 = extract<63:56>(v19134)
  t959 = extract<55:48>(v19134)
  t960 = extract<47:40>(v19134)
  t961 = extract<39:32>(v19134)
  t962 = extract<31:24>(v19134)
  t963 = extract<23:16>(v19134)
  t964 = extract<15:8>(v19134)
  t965 = extract<63:56>(v19131)
  t966 = extract<55:48>(v19131)
  t967 = extract<47:40>(v19131)
  t968 = extract<39:32>(v19131)
  t969 = extract<31:24>(v19131)
  t970 = extract<23:16>(v19131)
  t971 = extract<15:8>(v19131)
  t972 = extract<63:56>(v19125)
  t973 = extract<55:48>(v19125)
  t974 = extract<47:40>(v19125)
  t975 = extract<39:32>(v19125)
  t976 = extract<31:24>(v19125)
  t977 = extract<23:16>(v19125)
  t978 = extract<15:8>(v19125)
  t979 = extract<63:56>(v18862)
  t980 = extract<55:48>(v18862)
  t981 = extract<47:40>(v18862)
  t982 = extract<39:32>(v18862)
  t983 = extract<31:24>(v18862)
  t984 = extract<23:16>(v18862)
  t985 = extract<15:8>(v18862)
  t986 = extract<63:56>(v19137)
  t987 = extract<55:48>(v19137)
  t988 = extract<47:40>(v19137)
  t989 = extract<39:32>(v19137)
  t990 = extract<31:24>(v19137)
  t991 = extract<23:16>(v19137)
  t992 = extract<15:8>(v19137)
  t993 = extract<63:56>(v19095)
  t994 = extract<55:48>(v19095)
  t995 = extract<47:40>(v19095)
  t996 = extract<39:32>(v19095)
  t997 = extract<31:24>(v19095)
  t998 = extract<23:16>(v19095)
  t999 = extract<15:8>(v19095)
  t1000 = extract<63:56>(v19485)
  t1001 = extract<55:48>(v19485)
  t1002 = extract<47:40>(v19485)
  t1003 = extract<39:32>(v19485)
  t1004 = extract<31:24>(v19485)
  t1005 = extract<23:16>(v19485)
  t1006 = extract<15:8>(v19485)
  t1007 = extract<63:56>(v19128)
  t1008 = extract<55:48>(v19128)
  t1009 = extract<47:40>(v19128)
  t1010 = extract<39:32>(v19128)
  t1011 = extract<31:24>(v19128)
  t1012 = extract<23:16>(v19128)
  t1013 = extract<15:8>(v19128)
  t1014 = extract<63:56>(v18990)
  t1015 = extract<55:48>(v18990)
  t1016 = extract<47:40>(v18990)
  t1017 = extract<39:32>(v18990)
  t1018 = extract<31:24>(v18834)
  t1019 = extract<23:16>(v18834)
  t1020 = extract<15:8>(v18834)
  t1021 = extract<63:56>(v21453)
  t1022 = extract<55:48>(v21453)
  t1023 = extract<47:40>(v21453)
  t1024 = extract<39:32>(v21453)
  t1025 = extract<31:24>(v21453)
  t1026 = extract<23:16>(v21453)
  t1027 = extract<15:8>(v21453)
  t1028 = extract<63:56>(v21474)
  t1029 = extract<55:48>(v21474)
  t1030 = extract<47:40>(v21474)
  t1031 = extract<39:32>(v21474)
  t1032 = extract<31:24>(v21474)
  t1033 = extract<23:16>(v21474)
  t1034 = extract<15:8>(v21474)
  t1035 = extract<63:56>(v21538)
  t1036 = extract<55:48>(v21538)
  t1037 = extract<47:40>(v21538)
  t1038 = extract<39:32>(v21538)
  t1039 = extract<31:24>(v21538)
  t1040 = extract<23:16>(v21538)
  t1041 = extract<15:8>(v21538)
  t1042 = extract<63:56>(v21862)
  t1043 = extract<55:48>(v21862)
  t1044 = extract<47:40>(v21862)
  t1045 = extract<39:32>(v21862)
  t1046 = extract<31:24>(v21862)
  t1047 = extract<23:16>(v21862)
  t1048 = extract<15:8>(v21862)
  t1049 = extract<63:56>(v21875)
  t1050 = extract<55:48>(v21875)
  t1051 = extract<47:40>(v21875)
  t1052 = extract<39:32>(v21875)
  t1053 = extract<31:24>(v21875)
  t1054 = extract<23:16>(v21875)
  t1055 = extract<15:8>(v21875)
  t1056 = extract<63:56>(v21914)
  t1057 = extract<55:48>(v21914)
  t1058 = extract<47:40>(v21914)
  t1059 = extract<39:32>(v21914)
  t1060 = extract<31:24>(v21914)
  t1061 = extract<23:16>(v21914)
  t1062 = extract<15:8>(v21914)
  t1063 = extract<63:56>(v21927)
  t1064 = extract<55:48>(v21927)
  t1065 = extract<47:40>(v21927)
  t1066 = extract<39:32>(v21927)
  t1067 = extract<31:24>(v21927)
  t1068 = extract<23:16>(v21927)
  t1069 = extract<15:8>(v21927)
  t1070 = extract<31:0>(v11348)
  t1071 = extract<63:56>(v22095)
  t1072 = extract<55:48>(v22095)
  t1073 = extract<47:40>(v22095)
  t1074 = extract<39:32>(v22095)
  t1075 = extract<31:24>(v22095)
  t1076 = extract<23:16>(v22095)
  t1077 = extract<15:8>(v22095)
  t1078 = extract<63:56>(v22110)
  t1079 = extract<55:48>(v22110)
  t1080 = extract<47:40>(v22110)
  t1081 = extract<39:32>(v22110)
  t1082 = extract<63:56>(v22195)
  t1083 = extract<55:48>(v22195)
  t1084 = extract<47:40>(v22195)
  t1085 = extract<39:32>(v22195)
  t1086 = extract<31:24>(v22195)
  t1087 = extract<23:16>(v22195)
  t1088 = extract<15:8>(v22195)
  t1089 = extract<63:56>(v22371)
  t1090 = extract<55:48>(v22371)
  t1091 = extract<47:40>(v22371)
  t1092 = extract<39:32>(v22371)
  t1093 = extract<31:24>(v22371)
  t1094 = extract<23:16>(v22371)
  t1095 = extract<15:8>(v22371)
  t1096 = extract<15:0>(v11348)
  t1097 = zext<?>(v22482)
  t1098 = extract<63:56>(v22484)
  t1099 = extract<55:48>(v22484)
  t1100 = extract<47:40>(v22484)
  t1101 = extract<39:32>(v22484)
  t1102 = extract<31:24>(v22483)
  t1103 = extract<23:16>(v22483)
  t1104 = (0x7b8ae96d - v22483)
  t1105 = (v22941 + 0x5643)
  t1106 = (v23612 - v23619)
  t1107 = (extract<31:0>(v23631) & extract<31:0>(v23557))
  t1108 = extract<63:56>(v23641)
  t1109 = extract<55:48>(v23641)
  t1110 = extract<47:40>(v23641)
  t1111 = extract<39:32>(v23641)
  t1112 = extract<31:24>(v23633)
  t1113 = extract<23:16>(v23633)
  t1114 = extract<15:8>(v23633)
  t1115 = extract<63:56>(v23779)
  t1116 = extract<55:48>(v23779)
  t1117 = extract<47:40>(v23779)
  t1118 = extract<39:32>(v23779)
  t1119 = extract<31:24>(v23779)
  t1120 = extract<23:16>(v23779)
  t1121 = extract<15:8>(v23779)
  t1122 = (extract<31:0>(v23974) & extract<31:0>(v23972))
  t1123 = extract<63:56>(v24041)
  t1124 = extract<55:48>(v24041)
  t1125 = extract<47:40>(v24041)
  t1126 = extract<39:32>(v24041)
  t1127 = extract<31:24>(v24041)
  t1128 = extract<23:16>(v24041)
  t1129 = extract<15:8>(v24041)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14019fc51: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141ae11a0: mov rbp, rsp
    rbp = v2770;

    // 0x141ae11aa: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141ae11b2: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x141ae11ba: mov r13, qword ptr [r12 + 0x198]
    r13 = v2731;

    // 0x141ae11d6: mov rax, rbx
    rax = v2792;

    // 0x141ae11f2: mov r15, rsi
    r15 = v2794;

    // 0x141ae1206: mov r8, rdx
    r8 = v2848;

    // 0x141ae1209: xor r8, rdi
    r8 = v2863;

    // 0x141ae1210: mov rcx, r8
    rcx = v2874;

    // 0x141ae1217: mov rsi, r8
    rsi = v2874;

    // 0x141ae122b: mov r10, rdx
    r10 = v2848;

    // 0x141ae122e: xor r10, r9
    r10 = v2903;

    // 0x141ae1235: mov rcx, r10
    rcx = v2914;

    // 0x141ae123c: mov r11, r10
    r11 = v2914;

    // 0x141ae126e: mov r9, rdx
    r9 = v2848;

    // 0x141ae1271: xor r9, rdi
    r9 = v2981;

    // 0x141ae1278: mov rcx, r9
    rcx = v2992;

    // 0x141ae127f: mov r10, r9
    r10 = v2992;

    // 0x141ae128c: mov rcx, r14
    rcx = v2807;

    // 0x141ae12af: or rcx, r8
    rcx = v2974;

    // 0x141ae12c0: xor rdx, r8
    rdx = v3085;

    // 0x141ae12c7: mov rcx, rdx
    rcx = v3094;

    // 0x141ae12ce: mov r9, rdx
    r9 = v3094;

    // 0x141ae12db: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x141ae1301: imul rdx, rax
    rdx = v2840;

    // 0x141ae1317: mov rsi, rcx
    rsi = v3201;

    // 0x141ae1333: mov r9, r14
    r9 = v2807;

    // 0x141ae133a: mov rdx, qword ptr [r12 + 8]
    rdx = v2048;

    // 0x141ae1346: mov rdx, qword ptr [r12 + 0x30]
    rdx = v2050;

    // 0x141ae135e: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x141ae1367: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x141ae1376: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x141ae1385: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v2051;

    // 0x141ae1394: mov rdx, qword ptr [r12 + 0x100]
    rdx = v2055;

    // 0x141ae13a3: mov rdx, qword ptr [r12 + 0x120]
    rdx = v2057;

    // 0x141ae13b6: mov rdx, qword ptr [r12 + 0x170]
    rdx = v2049;

    // 0x141ae13c8: mov r14, r15
    r14 = v2850;

    // 0x141ae13cf: or r14, rax
    r14 = v3394;

    // 0x141ae13dc: mov rdx, r14
    rdx = v3405;

    // 0x141ae13df: xor rdx, rax
    rdx = v3412;

    // 0x141ae13e6: mov rcx, rdx
    rcx = v3423;

    // 0x141ae13ed: mov rsi, rdx
    rsi = v3423;

    // 0x141ae1401: mov r8, r14
    r8 = v3405;

    // 0x141ae1404: xor r8, rdi
    r8 = v3452;

    // 0x141ae140b: mov rcx, r8
    rcx = v3463;

    // 0x141ae1412: mov r11, r8
    r11 = v3463;

    // 0x141ae1437: mov rcx, r9
    rcx = v3247;

    // 0x141ae143d: mov r15, rcx
    r15 = v3525;

    // 0x141ae1475: mov rdi, r14
    rdi = v3405;

    // 0x141ae1478: xor rdi, rsi
    rdi = v3581;

    // 0x141ae147f: mov rcx, rdi
    rcx = v3592;

    // 0x141ae1486: mov r8, rdi
    r8 = v3592;

    // 0x141ae148d: shr r8, cl
    r8 = v3607;

    // 0x141ae14c9: mov rdi, r14
    rdi = v3405;

    // 0x141ae14cc: xor rdi, rsi
    rdi = v3678;

    // 0x141ae14d3: mov rcx, rdi
    rcx = v3700;

    // 0x141ae14da: mov r8, rdi
    r8 = v3700;

    // 0x141ae14f9: or r9, r10
    r9 = v3676;

    // 0x141ae152b: imul rcx, r9
    rcx = v3845;

    // 0x141ae1540: mov rdi, rsi
    rdi = v3864;

    // 0x141ae1550: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3201;

    // 0x141ae1558: add rax, rdx
    rax = v3909;

    // 0x141ae158b: imul rdx, r9
    rdx = v3965;

    // 0x141ae159f: add rax, rcx
    rax = v3995;

    // 0x141ae1645: mov rax, r9
    rax = v4017;

    // 0x141ae1648: xor rax, r8
    rax = v4254;

    // 0x141ae164f: mov rcx, rax
    rcx = v4265;

    // 0x141ae1656: mov rdx, rax
    rdx = v4265;

    // 0x141ae1674: mov rsi, r9
    rsi = v4017;

    // 0x141ae1677: xor rsi, rax
    rsi = v4312;

    // 0x141ae167e: mov rcx, rsi
    rcx = v4323;

    // 0x141ae1685: mov r8, rsi
    r8 = v4323;

    // 0x141ae16b0: mov rdi, r9
    rdi = v4017;

    // 0x141ae16b3: xor rdi, rax
    rdi = v4379;

    // 0x141ae16ba: mov rcx, rdi
    rcx = v4390;

    // 0x141ae16c1: mov r8, rdi
    r8 = v4390;

    // 0x141ae16ec: xor r9, rdi
    r9 = v4446;

    // 0x141ae16f3: mov rcx, r9
    rcx = v4455;

    // 0x141ae16fa: mov r8, r9
    r8 = v4455;

    // 0x141ae1701: shr r8, cl
    r8 = v4470;

    // 0x141ae1733: mov r8, qword ptr [rbp - 0x48]
    r8 = v4118;

    // 0x141ae17d2: mov r8, r11
    r8 = v4836;

    // 0x141ae17dc: mov rcx, r8
    rcx = v4854;

    // 0x141ae17e3: mov rdx, r8
    rdx = v4854;

    // 0x141ae17fa: mov r10, r11
    r10 = v4836;

    // 0x141ae1804: mov rcx, r10
    rcx = v4901;

    // 0x141ae180b: mov r8, r10
    r8 = v4901;

    // 0x141ae182d: mov r9, r11
    r9 = v4836;

    // 0x141ae1837: mov rcx, r9
    rcx = v4963;

    // 0x141ae183e: mov r10, r9
    r10 = v4963;

    // 0x141ae186c: or rsi, rcx
    rsi = v4994;

    // 0x141ae1880: mov rcx, r11
    rcx = v5044;

    // 0x141ae1887: mov r9, r11
    r9 = v5044;

    // 0x141ae18a8: or rcx, rsi
    rcx = v5028;

    // 0x141ae18c6: mov rcx, rax
    rcx = v5146;

    // 0x141ae18c9: mov r9, qword ptr [rbp - 0x80]
    r9 = v3827;

    // 0x141ae18cd: or rcx, r9
    rcx = v5150;

    // 0x141ae18d0: mov rdx, qword ptr [rbp - 0x40]
    rdx = v3533;

    // 0x141ae18d4: mov rsi, qword ptr [rbp - 0x78]
    rsi = v4030;

    // 0x141ae18db: imul rcx, rdx
    rcx = v5163;

    // 0x141ae18e6: mov r10, qword ptr [rbp - 0x10]
    r10 = v3201;

    // 0x141ae18f2: add rcx, rsi
    rcx = v5197;

    // 0x141ae18ff: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x141ae1935: mov r8, qword ptr [rbp - 0x68]
    r8 = v2811;

    // 0x141ae194b: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3796;

    // 0x141ae1959: mov r11, qword ptr [rbp - 0x18]
    r11 = v3663;

    // 0x141ae196b: or r11, r9
    r11 = v5150;

    // 0x141ae196e: imul rcx, r11
    rcx = v5276;

    // 0x141ae1972: mov r14, qword ptr [rbp - 8]
    r14 = v3218;

    // 0x141ae1976: mov rdx, r14
    rdx = v5351;

    // 0x141ae19cc: imul rdx, r11
    rdx = v5437;

    // 0x141ae19d0: mov rcx, r14
    rcx = v5351;

    // 0x141ae19dd: mov rdi, qword ptr [rbp - 0x28]
    rdi = v3357;

    // 0x141ae1a02: imul rdx, r11
    rdx = v5503;

    // 0x141ae1a06: mov rcx, r14
    rcx = v5351;

    // 0x141ae1a13: mov r12, r10
    r12 = v5191;

    // 0x141ae1a53: mov rdi, rbx
    rdi = v5579;

    // 0x141ae1a56: xor rdi, rsi
    rdi = v5583;

    // 0x141ae1a5d: mov rcx, rdi
    rcx = v5594;

    // 0x141ae1a64: mov rax, rdi
    rax = v5594;

    // 0x141ae1a6b: shr rax, cl
    rax = v5609;

    // 0x141ae1a78: mov r9, rbx
    r9 = v5579;

    // 0x141ae1a7b: xor r9, r8
    r9 = v5623;

    // 0x141ae1a82: mov rcx, r9
    rcx = v5634;

    // 0x141ae1a89: mov r10, r9
    r10 = v5634;

    // 0x141ae1abb: mov r8, rbx
    r8 = v5579;

    // 0x141ae1abe: xor r8, rdi
    r8 = v5701;

    // 0x141ae1ac5: mov rcx, r8
    rcx = v5712;

    // 0x141ae1acc: mov r9, r8
    r9 = v5712;

    // 0x141ae1af7: mov r9, rbx
    r9 = v5579;

    // 0x141ae1afa: xor r9, r8
    r9 = v5768;

    // 0x141ae1b01: mov rcx, r9
    rcx = v5779;

    // 0x141ae1b08: mov r10, r9
    r10 = v5779;

    // 0x141ae1b12: or rdi, rsi
    rdi = v5694;

    // 0x141ae1b30: imul rdx, r11
    rdx = v5569;

    // 0x141ae1b34: mov rax, r14
    rax = v5351;

    // 0x141ae1b3a: mov rcx, r15
    rcx = v5363;

    // 0x141ae1b5e: mov r9, rax
    r9 = v5909;

    // 0x141ae1b6b: mov r9, qword ptr [rbp - 0x88]
    r9 = v3344;

    // 0x141ae1b72: mov r10, r9
    r10 = v5932;

    // 0x141ae1b75: sub r10, rax
    r10 = t1;

    // 0x141ae1b7c: sub rcx, r9
    rcx = t2;

    // 0x141ae1b7f: or r8, rdi
    r8 = v5808;

    // 0x141ae1b86: mov r15, rbx
    r15 = v5579;

    // 0x141ae1b8d: mov r8, rbx
    r8 = v5579;

    // 0x141ae1bca: mov rax, qword ptr [rbp - 0x98]
    rax = v3279;

    // 0x141ae1bd1: mov r9, rax
    r9 = v6064;

    // 0x141ae1be6: mov r15, rax
    r15 = v6064;

    // 0x141ae1bed: mov r14, rax
    r14 = v6064;

    // 0x141ae1c05: mov r12, qword ptr [rbp - 0x40]
    r12 = v3533;

    // 0x141ae1c0d: mov rax, qword ptr [rbp - 8]
    rax = v5877;

    // 0x141ae1c63: add rcx, qword ptr [rbp - 0x20]
    rcx = v5936;

    // 0x141ae1c71: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2796;

    // 0x141ae1c78: mov rax, r12
    rax = v6155;

    // 0x141ae1e21: mov r8, rbx
    r8 = v6435;

    // 0x141ae1e24: xor r8, rdi
    r8 = v6442;

    // 0x141ae1e2b: mov rcx, r8
    rcx = v6453;

    // 0x141ae1e32: mov rax, r8
    rax = v6453;

    // 0x141ae1e46: mov r11, rbx
    r11 = v6435;

    // 0x141ae1e49: xor r11, r9
    r11 = v6482;

    // 0x141ae1e50: mov rcx, r11
    rcx = v6493;

    // 0x141ae1e57: mov rdx, r11
    rdx = v6493;

    // 0x141ae1e9e: mov r8, rbx
    r8 = v6435;

    // 0x141ae1ea1: xor r8, rax
    r8 = v6590;

    // 0x141ae1ea8: mov rcx, r8
    rcx = v6612;

    // 0x141ae1eaf: mov r9, r8
    r9 = v6612;

    // 0x141ae1ef4: xor rbx, r8
    rbx = v6705;

    // 0x141ae1efb: mov rcx, rbx
    rcx = v6714;

    // 0x141ae1f02: mov r11, rbx
    r11 = v6714;

    // 0x141ae1f35: or rax, rdi
    rax = v6588;

    // 0x141ae1f38: or rax, r8
    rax = v6794;

    // 0x141ae1f3b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2792;

    // 0x141ae1f3f: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v5913;

    // 0x141ae1f59: or rax, r15
    rax = v6311;

    // 0x141ae1f60: add rbx, r14
    rbx = v6832;

    // 0x141ae1f63: mov r8, qword ptr [rbp - 0x58]
    r8 = v4060;

    // 0x141ae1f7e: mov r9, qword ptr [rbp - 0x30]
    r9 = v2796;

    // 0x141ae1f99: mov rax, qword ptr [rbp - 0xc0]
    rax = v3030;

    // 0x141ae1fa9: imul r8, qword ptr [rbp - 0x68]
    r8 = v6906;

    // 0x141ae1fc9: add rax, rdi
    rax = v6963;

    // 0x141ae1fcf: mov rsi, rax
    rsi = v6973;

    // 0x141ae2010: mov r9, rcx
    r9 = v7029;

    // 0x141ae2013: mov r10, qword ptr [rbp - 0x10]
    r10 = v3201;

    // 0x141ae2025: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3405;

    // 0x141ae202c: xor rdx, rax
    rdx = v7045;

    // 0x141ae2033: mov rcx, rdx
    rcx = v7056;

    // 0x141ae203a: mov r8, rdx
    r8 = v7056;

    // 0x141ae2044: add r9, rdi
    r9 = v7037;

    // 0x141ae2055: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3510;

    // 0x141ae206e: sub rdx, r13
    rdx = v7117;

    // 0x141ae207b: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x141ae2082: mov r8, rcx
    r8 = v7148;

    // 0x141ae2085: mov r9, rcx
    r9 = v7148;

    // 0x141ae2088: xor r8, rax
    r8 = v7146;

    // 0x141ae208f: mov rcx, r8
    rcx = v7161;

    // 0x141ae2096: mov rdi, r8
    rdi = v7161;

    // 0x141ae20ad: mov r12, rcx
    r12 = v7192;

    // 0x141ae20c1: mov rdx, r9
    rdx = v7152;

    // 0x141ae20c4: xor r9, r8
    r9 = v7213;

    // 0x141ae20cb: mov rcx, r9
    rcx = v7224;

    // 0x141ae20d2: mov rax, r9
    rax = v7224;

    // 0x141ae20f0: mov r9, rdx
    r9 = v7215;

    // 0x141ae20f3: xor r9, r8
    r9 = v7271;

    // 0x141ae20fa: mov rcx, r9
    rcx = v7282;

    // 0x141ae2101: mov r11, r9
    r11 = v7282;

    // 0x141ae215a: mov r9, rdx
    r9 = v7215;

    // 0x141ae215d: xor r9, r8
    r9 = v7397;

    // 0x141ae2164: mov rcx, r9
    rcx = v7408;

    // 0x141ae216b: mov r11, r9
    r11 = v7408;

    // 0x141ae219c: mov r9, rdx
    r9 = v7215;

    // 0x141ae219f: xor r9, r8
    r9 = v7474;

    // 0x141ae21a6: mov rcx, r9
    rcx = v7485;

    // 0x141ae21ad: mov rdx, r9
    rdx = v7485;

    // 0x141ae21d2: mov rax, rdx
    rax = v7543;

    // 0x141ae21d5: sub rax, r9
    rax = v7563;

    // 0x141ae21f3: imul rdx, qword ptr [rbp - 0x60]
    rdx = t3;

    // 0x141ae2202: mov rdi, rdx
    rdi = v7587;

    // 0x141ae2205: xor rdi, rax
    rdi = t4;

    // 0x141ae2208: imul rdi, rax
    rdi = t5;

    // 0x141ae220c: mov rcx, rdi
    rcx = v7602;

    // 0x141ae220f: shr rcx, 0x3c
    rcx = t6;

    // 0x141ae2213: mov r11, rdi
    r11 = v7602;

    // 0x141ae2216: shr r11, 0x20
    r11 = t7;

    // 0x141ae221a: shr r11, cl
    r11 = t8;

    // 0x141ae2227: mov r15, rdx
    r15 = v7587;

    // 0x141ae222a: xor r15, r14
    r15 = t9;

    // 0x141ae222d: imul r15, r14
    r15 = t10;

    // 0x141ae2231: mov rcx, r15
    rcx = v7642;

    // 0x141ae2234: shr rcx, 0x3c
    rcx = t11;

    // 0x141ae2238: mov r12, r15
    r12 = v7642;

    // 0x141ae223b: shr r12, 0x20
    r12 = t12;

    // 0x141ae223f: shr r12, cl
    r12 = t13;

    // 0x141ae2242: xor r11, rdi
    r11 = t14;

    // 0x141ae2245: imul r11, rax
    r11 = t15;

    // 0x141ae2249: xor r12, r15
    r12 = t16;

    // 0x141ae224c: imul r12, r14
    r12 = t17;

    // 0x141ae2250: xor r12, r11
    r12 = t18;

    // 0x141ae225d: xor rax, r12
    rax = t19;

    // 0x141ae226a: mov r14, rdx
    r14 = v7587;

    // 0x141ae226d: xor r14, rdi
    r14 = t20;

    // 0x141ae2270: imul r14, rdi
    r14 = t21;

    // 0x141ae2274: mov rcx, r14
    rcx = v7720;

    // 0x141ae2277: shr rcx, 0x3c
    rcx = t22;

    // 0x141ae227b: mov r15, r14
    r15 = v7720;

    // 0x141ae227e: shr r15, 0x20
    r15 = t23;

    // 0x141ae2282: shr r15, cl
    r15 = t24;

    // 0x141ae2285: xor r15, r14
    r15 = t25;

    // 0x141ae2288: imul r15, rdi
    r15 = t26;

    // 0x141ae228c: xor r15, r11
    r15 = t27;

    // 0x141ae2299: xor r12, r15
    r12 = t28;

    // 0x141ae22a6: mov r14, rdx
    r14 = v7587;

    // 0x141ae22a9: xor r14, rdi
    r14 = t29;

    // 0x141ae22ac: imul r14, rdi
    r14 = t30;

    // 0x141ae22b0: mov rcx, r14
    rcx = v7787;

    // 0x141ae22b3: shr rcx, 0x3c
    rcx = t31;

    // 0x141ae22b7: mov r15, r14
    r15 = v7787;

    // 0x141ae22ba: shr r15, 0x20
    r15 = t32;

    // 0x141ae22be: shr r15, cl
    r15 = t33;

    // 0x141ae22c1: or r12, rax
    r12 = t34;

    // 0x141ae22c4: xor r15, r14
    r15 = t35;

    // 0x141ae22c7: imul r15, rdi
    r15 = t36;

    // 0x141ae22cb: xor r15, r11
    r15 = t37;

    // 0x141ae22d8: xor rcx, r15
    rcx = t38;

    // 0x141ae22df: mov rax, qword ptr [rbp - 0x30]
    rax = v2796;

    // 0x141ae22ec: add r9, r8
    r9 = v7850;

    // 0x141ae22f9: sub rax, r9
    rax = v7884;

    // 0x141ae22fc: mov rdi, rax
    rdi = v7886;

    // 0x141ae2305: or rcx, r12
    rcx = t39;

    // 0x141ae2308: sete sil
    rsi = t40;

    // 0x141ae2316: xor rdx, r12
    rdx = t41;

    // 0x141ae2319: imul rdx, r12
    rdx = t42;

    // 0x141ae231d: mov rcx, rdx
    rcx = v7925;

    // 0x141ae2320: shr rcx, 0x3c
    rcx = t43;

    // 0x141ae2324: mov r14, rdx
    r14 = v7925;

    // 0x141ae2327: shr r14, 0x20
    r14 = t44;

    // 0x141ae232b: shr r14, cl
    r14 = t45;

    // 0x141ae2340: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6936;

    // 0x141ae2344: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v7085;

    // 0x141ae234b: mov r15, qword ptr [rbp - 0x70]
    r15 = v7351;

    // 0x141ae2353: xor r14, rdx
    r14 = t46;

    // 0x141ae2356: imul r14, r12
    r14 = t47;

    // 0x141ae235a: xor r14, r11
    r14 = t48;

    // 0x141ae235d: add r9, rdi
    r9 = v7896;

    // 0x141ae2364: mov rcx, r14
    rcx = v7997;

    // 0x141ae2367: sub rcx, r9
    rcx = v8023;

    // 0x141ae2374: add r11, rcx
    r11 = t49;

    // 0x141ae2377: mov rbx, qword ptr [rbp - 8]
    rbx = v6575;

    // 0x141ae2395: mov r14, qword ptr [rbp - 0x20]
    r14 = v6435;

    // 0x141ae2399: xor r14, rdx
    r14 = v8061;

    // 0x141ae23a0: mov rcx, r14
    rcx = v8072;

    // 0x141ae23a7: mov r15, r14
    r15 = v8072;

    // 0x141ae23b4: mov r12, rbx
    r12 = v8101;

    // 0x141ae23d6: mov rdx, r10
    rdx = v7039;

    // 0x141ae23e6: sub r9, r11
    r9 = v8173;

    // 0x141ae23e9: add rcx, r9
    rcx = v8141;

    // 0x141ae23ec: mov rbx, qword ptr [rbp - 0x28]
    rbx = v6311;

    // 0x141ae23f2: add r13, qword ptr [rbp - 0xe8]
    r13 = v3130;

    // 0x141ae23f9: add r13, qword ptr [rbp - 0xb0]
    r13 = v8206;

    // 0x141ae2400: add r13, r8
    r13 = v8214;

    // 0x141ae2403: sub rax, rdi
    rax = v7886;

    // 0x141ae2406: add r13, rdi
    r13 = v8222;

    // 0x141ae2409: sub rax, r11
    rax = v8230;

    // 0x141ae240c: add r13, r11
    r13 = v8238;

    // 0x141ae2413: sub rax, rcx
    rax = v8246;

    // 0x141ae2416: add r13, rcx
    r13 = v8254;

    // 0x141ae2426: mov r12, qword ptr [rbp - 0x18]
    r12 = v5304;

    // 0x141ae242e: mov r15, rbx
    r15 = v8199;

    // 0x141ae2431: add rcx, rax
    rcx = v8284;

    // 0x141ae2442: mov r14, qword ptr [rbp - 0x138]
    r14 = v3305;

    // 0x141ae2449: mov rdx, r14
    rdx = v8321;

    // 0x141ae244c: and rdx, rax
    rdx = t50;

    // 0x141ae244f: add rdx, rdx
    rdx = t51;

    // 0x141ae2452: add rax, r14
    rax = t52;

    // 0x141ae2455: mov rdi, rax
    rdi = v8340;

    // 0x141ae2458: sub rax, rdx
    rax = t53;

    // 0x141ae2465: mov r8, r14
    r8 = v8321;

    // 0x141ae2468: and r8, rdx
    r8 = t54;

    // 0x141ae246b: and rdi, rdx
    rdi = t55;

    // 0x141ae246e: and rax, rdx
    rax = t56;

    // 0x141ae2471: mov rdx, r14
    rdx = v8321;

    // 0x141ae2474: shr rdx, 0x29
    rdx = t57;

    // 0x141ae2478: mov r9, r14
    r9 = v8321;

    // 0x141ae247b: shr r9, 0x28
    r9 = t58;

    // 0x141ae247f: and r9d, 0xd8f88
    r9 = t59;

    // 0x141ae248c: seta r11b
    r11 = t60;

    // 0x141ae2490: or r11d, r9d
    r11 = t61;

    // 0x141ae2496: adc edx, 0
    rdx = t62;

    // 0x141ae2499: sub edx, r11d
    rdx = t63;

    // 0x141ae249c: add edx, 0x6c7c4
    rdx = t64;

    // 0x141ae24a2: shl rdx, 0x29
    rdx = t65;

    // 0x141ae24a6: or rdx, rax
    rdx = t66;

    // 0x141ae24a9: mov r8, qword ptr [rbp - 0x60]
    r8 = v3292;

    // 0x141ae24ad: sub r8, rdx
    r8 = t67;

    // 0x141ae24b0: imul r8, qword ptr [rbp - 0x68]
    r8 = v8485;

    // 0x141ae24b5: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7514;

    // 0x141ae24b9: mov rbx, qword ptr [rbp - 0x58]
    rbx = v7858;

    // 0x141ae24bd: or rdi, rbx
    rdi = v8499;

    // 0x141ae24c0: or rdi, rsi
    rdi = v8151;

    // 0x141ae24c3: add r8, rdx
    r8 = t68;

    // 0x141ae24c6: mov r9, qword ptr [rbp - 0x128]
    r9 = v3253;

    // 0x141ae24cd: sub r9, r8
    r9 = t69;

    // 0x141ae24d0: mov r10, rdi
    r10 = v8508;

    // 0x141ae24d7: mov r11, qword ptr [rbp - 0x88]
    r11 = v3344;

    // 0x141ae24de: sub r11, r8
    r11 = t70;

    // 0x141ae24e1: sub r11, r10
    r11 = v8541;

    // 0x141ae24e4: sub r9, r10
    r9 = v8525;

    // 0x141ae24e7: add r10, r8
    r10 = v8515;

    // 0x141ae24ea: mov rcx, qword ptr [rbp - 8]
    rcx = v8101;

    // 0x141ae24f2: sub r9, r11
    r9 = v8557;

    // 0x141ae24f5: add r10, r11
    r10 = v8565;

    // 0x141ae24fc: mov rsi, r15
    rsi = v8298;

    // 0x141ae24ff: add r10, r9
    r10 = v8587;

    // 0x141ae2521: mov r13, qword ptr [rbp - 0x30]
    r13 = v2796;

    // 0x141ae2528: mov r15, qword ptr [rbp - 0x130]
    r15 = v3266;

    // 0x141ae252f: sub r15, r8
    r15 = t71;

    // 0x141ae253c: add r15, r9
    r15 = t72;

    // 0x141ae253f: or r12, rdi
    r12 = v8508;

    // 0x141ae2542: mov r11, r12
    r11 = v8660;

    // 0x141ae2549: add r8, r11
    r8 = v8633;

    // 0x141ae254c: mov rax, qword ptr [rbp - 0x100]
    rax = v7956;

    // 0x141ae2559: sub r15, r11
    r15 = v8652;

    // 0x141ae255c: mov r11, rcx
    r11 = v8573;

    // 0x141ae2563: sub r15, rax
    r15 = v8699;

    // 0x141ae2566: add rax, r8
    rax = v8673;

    // 0x141ae2576: mov r9, rsi
    r9 = v8599;

    // 0x141ae257d: add r8, r15
    r8 = v8731;

    // 0x141ae2580: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8151;

    // 0x141ae2584: or rsi, rbx
    rsi = v8499;

    // 0x141ae2587: or rsi, rcx
    rsi = v8573;

    // 0x141ae258a: or rsi, r9
    rsi = v8739;

    // 0x141ae2597: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3292;

    // 0x141ae259b: imul rbx, rcx
    rbx = t73;

    // 0x141ae25a3: add rbx, rcx
    rbx = v8778;

    // 0x141ae25a6: or rdi, qword ptr [rbp - 0x118]
    rdi = v3579;

    // 0x141ae25ad: mov r15, qword ptr [rbp - 0x120]
    r15 = v3676;

    // 0x141ae25be: or r15, r9
    r15 = v8812;

    // 0x141ae25c1: mov rcx, r9
    rcx = v8739;

    // 0x141ae25c4: or r15, r11
    r15 = v8819;

    // 0x141ae25c7: mov rsi, r11
    rsi = v8707;

    // 0x141ae25ca: or r15, qword ptr [rbp - 0x50]
    r15 = v8828;

    // 0x141ae25ce: sub r14, rdx
    r14 = t74;

    // 0x141ae25d1: imul r15, r14
    r15 = v8844;

    // 0x141ae25d5: add r15, rdx
    r15 = t75;

    // 0x141ae25e2: mov r14, r13
    r14 = v8631;

    // 0x141ae25e8: mov r9, qword ptr [rbp - 0x140]
    r9 = v3331;

    // 0x141ae25ef: sub r9, rdx
    r9 = t76;

    // 0x141ae25fc: add r9, r13
    r9 = t77;

    // 0x141ae2607: mov r11, qword ptr [rbp - 0x98]
    r11 = v3279;

    // 0x141ae2611: sub r11, r12
    r11 = v8912;

    // 0x141ae2617: sub r9, r12
    r9 = v8887;

    // 0x141ae261a: add r12, rdx
    r12 = v8868;

    // 0x141ae2621: sub r9, r11
    r9 = v8936;

    // 0x141ae2624: add r12, r11
    r12 = v8944;

    // 0x141ae263c: add rdx, r9
    rdx = v8974;

    // 0x141ae264c: mov rsi, qword ptr [rbp - 0x90]
    rsi = v5379;

    // 0x141ae2663: mov r13, qword ptr [rbp - 0xe0]
    r13 = v2673;

    // 0x141ae266a: mov rax, qword ptr [rbp - 0x10]
    rax = v8300;

    // 0x141ae267a: mov rax, rcx
    rax = v9007;

    // 0x141ae2684: imul rdi, qword ptr [rbp - 0x68]
    rdi = v9026;

    // 0x141ae268d: mov rax, rdi
    rax = v9092;

    // 0x141ae269e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2794;

    // 0x141ae26d2: mov rdi, qword ptr [rbp - 0x78]
    rdi = v6381;

    // 0x141ae2828: mov r15, qword ptr [rbp - 0x48]
    r15 = v5579;

    // 0x141ae282c: mov r14, qword ptr [rbp - 0x20]
    r14 = v6435;

    // 0x141ae2830: mov r12, qword ptr [rbp - 8]
    r12 = v8101;

    // 0x141ae2842: mov rcx, r9
    rcx = v9200;

    // 0x141ae284c: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9073;

    // 0x141ae2854: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9109;

    // 0x141ae285b: mov r10, rsi
    r10 = v9271;

    // 0x141ae285e: sub r10, r9
    r10 = v9279;

    // 0x141ae2861: add r10, rax
    r10 = v9240;

    // 0x141ae2869: mov rax, r10
    rax = v9297;

    // 0x141ae2873: add r11, r15
    r11 = v9190;

    // 0x141ae287c: sub r11, r9
    r11 = v9338;

    // 0x141ae287f: sub r11, r10
    r11 = v9346;

    // 0x141ae2891: mov r8, r14
    r8 = v9234;

    // 0x141ae2894: xor r8, rax
    r8 = v9366;

    // 0x141ae289b: mov rcx, r8
    rcx = v9377;

    // 0x141ae28a2: mov rdx, r8
    rdx = v9377;

    // 0x141ae28b6: xor r14, r9
    r14 = v9406;

    // 0x141ae28bd: mov rcx, r14
    rcx = v9415;

    // 0x141ae28c4: mov rbx, r14
    rbx = v9415;

    // 0x141ae2a34: mov r9, qword ptr [rbp - 0x18]
    r9 = v8660;

    // 0x141ae2a42: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v2794;

    // 0x141ae2a57: add rcx, rax
    rcx = v9469;

    // 0x141ae2a62: mov rax, qword ptr [rbp - 0x80]
    rax = v9246;

    // 0x141ae2a66: add rsi, rax
    rsi = v9495;

    // 0x141ae2a69: add rcx, rax
    rcx = v9495;

    // 0x141ae2a6c: mov rax, qword ptr [rbp - 0x50]
    rax = v9303;

    // 0x141ae2a70: add rsi, rax
    rsi = v9513;

    // 0x141ae2a73: add rcx, rax
    rcx = v9513;

    // 0x141ae2a76: mov rdx, qword ptr [rbp - 0x98]
    rdx = v9007;

    // 0x141ae2a84: add rdx, qword ptr [rbp - 0x60]
    rdx = v9533;

    // 0x141ae2a88: add rdx, r10
    rdx = v9541;

    // 0x141ae2a8b: sub rsi, r11
    rsi = v9515;

    // 0x141ae2a8e: sub rcx, r11
    rcx = v9523;

    // 0x141ae2a91: add rdx, r11
    rdx = v9549;

    // 0x141ae2a94: add rsi, r8
    rsi = v9452;

    // 0x141ae2a9b: sub rcx, rsi
    rcx = v9565;

    // 0x141ae2a9e: add rdx, rsi
    rdx = v9573;

    // 0x141ae2aae: mov r10, qword ptr [rbp - 0x28]
    r10 = v8826;

    // 0x141ae2ab6: add rax, rcx
    rax = v9621;

    // 0x141ae2ac0: mov rcx, qword ptr [rbp - 0x148]
    rcx = v3381;

    // 0x141ae2ac7: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5379;

    // 0x141ae2ace: sub rcx, rdx
    rcx = t78;

    // 0x141ae2adb: add rcx, rax
    rcx = t79;

    // 0x141ae2ae2: add rdx, r9
    rdx = v9646;

    // 0x141ae2aeb: sub rcx, r9
    rcx = v9658;

    // 0x141ae2aff: sub rcx, r8
    rcx = v9694;

    // 0x141ae2b02: add rdx, r8
    rdx = v9712;

    // 0x141ae2b09: add rdx, rcx
    rdx = v9732;

    // 0x141ae2b1d: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v7543;

    // 0x141ae2b27: mov rcx, rax
    rcx = v9759;

    // 0x141ae2b2a: mov r8, qword ptr [rbp - 0x58]
    r8 = v7858;

    // 0x141ae2b32: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7997;

    // 0x141ae2b36: sub rsi, rdi
    rsi = t80;

    // 0x141ae2b39: sub rsi, rcx
    rsi = v9777;

    // 0x141ae2b46: add rdx, rsi
    rdx = t81;

    // 0x141ae2b49: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v3130;

    // 0x141ae2b53: sub rax, rcx
    rax = v9759;

    // 0x141ae2b56: add rsi, rcx
    rsi = v9805;

    // 0x141ae2b59: mov r9, qword ptr [rbp - 0x38]
    r9 = v8151;

    // 0x141ae2b61: sub rax, rdx
    rax = v9813;

    // 0x141ae2b68: add rsi, rdx
    rsi = v9821;

    // 0x141ae2b78: add rcx, rax
    rcx = v9857;

    // 0x141ae2b8c: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5340;

    // 0x141ae2b90: imul rcx, rdx
    rcx = v9884;

    // 0x141ae2b9e: imul rax, rdx
    rax = v9892;

    // 0x141ae2bb4: sub rax, rdx
    rax = v9894;

    // 0x141ae2bc9: sub rax, rdi
    rax = v9912;

    // 0x141ae2bdd: sub rax, r8
    rax = v9928;

    // 0x141ae2bf1: sub rax, r9
    rax = v9950;

    // 0x141ae2bfb: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v3318;

    // 0x141ae2c05: add rsi, rdx
    rsi = v9994;

    // 0x141ae2c08: add rsi, rdi
    rsi = v10002;

    // 0x141ae2c0b: add rsi, r8
    rsi = v10010;

    // 0x141ae2c0e: add rsi, r9
    rsi = v10018;

    // 0x141ae2c11: add rsi, rax
    rsi = v10026;

    // 0x141ae2c25: mov r12, r13
    r12 = v9034;

    // 0x141ae2c2f: pop rbp
    rbp = v2057;

    // 0x1404098b4: mov rsp, r12
    rsp = v10060;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v8601;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v8745;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8788;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8856;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v8997;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v9625;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v9736;

    // 0x14000115e: mov r14, rdx
    r14 = v10144;

    // 0x140001161: mov rdi, rcx
    rdi = v10088;

    // 0x140001164: mov r15, qword ptr [rsp + 0x88]
    r15 = v5399;

    // 0x14000116c: mov rsi, qword ptr [rsp + 0x80]
    rsi = v5471;

    // 0x140001174: mov rbx, qword ptr [rsp + 0x78]
    rbx = v5399;

    // 0x14000113c: pop rbx
    rbx = v10244;

    // 0x14000113d: pop rbp
    rbp = v10130;

    // 0x14000113e: pop rdi
    rdi = v10238;

    // 0x14000113f: pop rsi
    rsi = v10242;

    // 0x140001140: pop r14
    r14 = v10236;

    // 0x1400011a3: pop rbx
    rbx = v10138;

    // 0x1400011a4: pop rdi
    rdi = v10140;

    // 0x1400011a5: pop rsi
    rsi = v10108;

    // 0x1400011a6: pop r14
    r14 = v10100;

    // 0x1400011a8: pop r15
    r15 = v10124;

    // 0x14038d0ae: pop rax
    rax = v10340;

    // 0x14038d0c9: pop rax
    rax = v10621;

    // 0x14038d18b: pop rbx
    rbx = v10383;

    // 0x14038d18c: pop rax
    rax = v10668;

    // 0x140045d42: mov rax, qword ptr [r12]
    rax = v11017;

    // 0x1414d99a4: mov rbp, rsp
    rbp = v11110;

    // 0x1414d99ae: mov rax, qword ptr [r12]
    rax = v11050;

    // 0x1414d99b9: mov rax, qword ptr [r12 + 0x30]
    rax = v10250;

    // 0x1414d99c5: mov rax, qword ptr [r12 + 0x48]
    rax = v10098;

    // 0x1414d99d1: mov rax, qword ptr [r12 + 0x50]
    rax = v10392;

    // 0x1414d99da: mov r10, qword ptr [r12 + 0x198]
    r10 = v11071;

    // 0x1414d9a03: mov r8, qword ptr [r12 + 0xc0]
    r8 = v10730;

    // 0x1414d9a15: mov rax, rcx
    rax = v11218;

    // 0x1414d9a28: mov rax, qword ptr [r12 + 0x88]
    rax = v10389;

    // 0x1414d9a37: imul rsi, r15
    rsi = v11238;

    // 0x1414d9a55: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v10655;

    // 0x1414d9a5d: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v10246;

    // 0x1414d9a6c: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v10746;

    // 0x1414d9a7b: mov rsi, qword ptr [r12 + 0x120]
    rsi = v10353;

    // 0x1414d9a8a: mov rsi, qword ptr [r12 + 0x158]
    rsi = v10386;

    // 0x1414d9ab7: mov rsi, qword ptr [r12 + 0x170]
    rsi = v10248;

    // 0x1414d9ac6: mov rbx, qword ptr [r12 + 8]
    rbx = v10088;

    // 0x1414d9acb: mov r11, qword ptr [r12 + 0x100]
    r11 = v10395;

    // 0x1414d9ae0: mov rdx, rdi
    rdx = v11307;

    // 0x1414d9b35: imul rsi, r15
    rsi = v11502;

    // 0x1414d9b54: mov rsi, rdi
    rsi = v11307;

    // 0x1414d9b78: mov r9, rcx
    r9 = v11532;

    // 0x1414d9b7b: mov r13, rcx
    r13 = v11532;

    // 0x1414d9b85: mov rcx, r9
    rcx = v11587;

    // 0x1414d9b93: mov r12, r9
    r12 = v11587;

    // 0x1414d9bbb: mov r8, r13
    r8 = v11578;

    // 0x1414d9bc5: mov rcx, r8
    rcx = v11659;

    // 0x1414d9bcc: mov r9, r8
    r9 = v11659;

    // 0x1414d9be4: add rbx, r14
    rbx = t82;

    // 0x1414d9bee: add r11, r14
    r11 = t83;

    // 0x1414d9c1e: mov r9, r13
    r9 = v11578;

    // 0x1414d9c2c: mov rcx, r9
    rcx = v11806;

    // 0x1414d9c33: mov r11, r9
    r11 = v11806;

    // 0x1414d9c75: mov r9, r13
    r9 = v11578;

    // 0x1414d9c7f: mov rcx, r9
    rcx = v11920;

    // 0x1414d9c86: mov r11, r9
    r11 = v11920;

    // 0x1414d9cc3: mov r11, rcx
    r11 = v12001;

    // 0x1414d9ccd: mov r12, rdx
    r12 = v11534;

    // 0x1414d9cd3: mov rcx, rdi
    rcx = v12018;

    // 0x1414d9cd6: mov rbx, rdi
    rbx = v12018;

    // 0x1414d9cd9: sub rcx, rsi
    rcx = v12026;

    // 0x1414d9cdc: add rsi, rdx
    rsi = v11534;

    // 0x1414d9cdf: mov rdx, r15
    rdx = v11212;

    // 0x1414d9ce2: imul rcx, r15
    rcx = v12030;

    // 0x1414d9d3b: mov r15, qword ptr [rbp - 0x20]
    r15 = v11538;

    // 0x1414d9d53: mov rcx, rbx
    rcx = v12028;

    // 0x1414d9d56: sub rcx, rsi
    rcx = v12177;

    // 0x1414d9d59: add rsi, r12
    rsi = v12016;

    // 0x1414d9d5c: imul rcx, rdx
    rcx = v12179;

    // 0x1414d9d86: mov rcx, rbx
    rcx = v12028;

    // 0x1414d9d89: sub rcx, rsi
    rcx = v12249;

    // 0x1414d9d8c: add rsi, r12
    rsi = v12016;

    // 0x1414d9d8f: imul rcx, rdx
    rcx = v12251;

    // 0x1414d9db9: mov rcx, rbx
    rcx = v12028;

    // 0x1414d9dbc: sub rcx, rsi
    rcx = v12321;

    // 0x1414d9dbf: add rsi, r12
    rsi = v12016;

    // 0x1414d9dc2: imul rcx, rdx
    rcx = v12323;

    // 0x1414d9dfe: mov rsi, rbx
    rsi = v12028;

    // 0x1414d9e05: sub rsi, rcx
    rsi = v12426;

    // 0x1414d9e08: add rcx, r12
    rcx = v12016;

    // 0x1414d9e0f: imul rsi, rdx
    rsi = v12439;

    // 0x1414d9e39: mov rcx, rbx
    rcx = v12028;

    // 0x1414d9e3c: sub rcx, rsi
    rcx = v12520;

    // 0x1414d9e3f: add rsi, r12
    rsi = v12016;

    // 0x1414d9e42: imul rcx, rdx
    rcx = v12522;

    // 0x1414d9e6c: mov r8, rcx
    r8 = v12580;

    // 0x1414d9e8c: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v11322;

    // 0x1414d9e9f: mov r11, rsi
    r11 = v12613;

    // 0x1414d9ea9: mov rcx, r11
    rcx = v12626;

    // 0x1414d9eb0: mov rdi, r11
    rdi = v12626;

    // 0x1414d9ec4: mov r15, rsi
    r15 = v12613;

    // 0x1414d9ece: mov rcx, r15
    rcx = v12666;

    // 0x1414d9ed5: mov r13, r15
    r13 = v12666;

    // 0x1414d9f07: mov r11, rsi
    r11 = v12613;

    // 0x1414d9f11: mov rcx, r11
    rcx = v12744;

    // 0x1414d9f18: mov r15, r11
    r15 = v12744;

    // 0x1414d9f39: mov r9, r12
    r9 = v12016;

    // 0x1414d9f61: mov rcx, rsi
    rcx = v12837;

    // 0x1414d9f68: mov r15, rsi
    r15 = v12837;

    // 0x1414d9f95: add rcx, r9
    rcx = v12804;

    // 0x1414d9fa5: mov rdi, r12
    rdi = v12016;

    // 0x1414d9fa8: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v11307;

    // 0x1414d9fc6: imul rcx, r8
    rcx = v12914;

    // 0x1414d9fce: mov r15, r13
    r15 = v12802;

    // 0x1414d9fd8: mov rcx, rbx
    rcx = v12611;

    // 0x1414d9fdf: or rcx, rdi
    rcx = v12993;

    // 0x1414d9fec: mov r11, rcx
    r11 = v13000;

    // 0x1414d9fef: mov rbx, rcx
    rbx = v13000;

    // 0x1414d9ff9: mov rcx, r11
    rcx = v13020;

    // 0x1414da000: mov r9, r11
    r9 = v13020;

    // 0x1414da017: mov r14, rbx
    r14 = v13011;

    // 0x1414da01a: mov r13, rbx
    r13 = v13011;

    // 0x1414da024: mov rcx, r14
    rcx = v13069;

    // 0x1414da02b: mov rbx, r14
    rbx = v13069;

    // 0x1414da062: mov r11, r13
    r11 = v13060;

    // 0x1414da073: mov rcx, r11
    rcx = v13167;

    // 0x1414da07a: mov r14, r11
    r14 = v13167;

    // 0x1414da0b1: mov r14, r13
    r14 = v13060;

    // 0x1414da0bb: mov rcx, r14
    rcx = v13261;

    // 0x1414da0c2: mov r13, r14
    r13 = v13261;

    // 0x1414da0fa: mov r11, r15
    r11 = v12978;

    // 0x1414da103: mov r15, rdx
    r15 = v13358;

    // 0x1414da113: imul rsi, rdi
    rsi = v12964;

    // 0x1414da11a: mov rcx, qword ptr [rbp - 0x108]
    rcx = v11158;

    // 0x1414da121: mov rsi, rcx
    rsi = v13398;

    // 0x1414da127: mov rdx, r12
    rdx = v12016;

    // 0x1414da12a: mov rax, r12
    rax = v12016;

    // 0x1414da130: imul rax, rdi
    rax = v13414;

    // 0x1414da137: mov r12, r8
    r12 = v12582;

    // 0x1414da13a: imul r9, r8
    r9 = v13390;

    // 0x1414da142: mov r13, r11
    r13 = v13356;

    // 0x1414da155: imul rax, r8
    rax = v13426;

    // 0x1414da18d: mov r9, rdx
    r9 = v13410;

    // 0x1414da190: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v11214;

    // 0x1414da1aa: mov r9, rdx
    r9 = v13547;

    // 0x1414da1ad: mov r14, rdx
    r14 = v13547;

    // 0x1414da1c3: imul r11, rdi
    r11 = v13567;

    // 0x1414da1ca: imul rax, r8
    rax = v13609;

    // 0x1414da1d2: mov rdx, r13
    rdx = v13442;

    // 0x1414da1e2: mov r8, qword ptr [rbp - 0x10]
    r8 = v12935;

    // 0x1414da1e6: mov rax, r8
    rax = v13636;

    // 0x1414da217: imul rax, rsi
    rax = v13650;

    // 0x1414da24c: imul rsi, r12
    rsi = v13723;

    // 0x1414da254: mov r11, rdx
    r11 = v13625;

    // 0x1414da264: mov rdi, r8
    rdi = v13636;

    // 0x1414da29c: add rdi, rax
    rdi = v13825;

    // 0x1414da29f: imul rdi, r12
    rdi = v13860;

    // 0x1414da2d5: mov rcx, r8
    rcx = v13636;

    // 0x1414da2d8: mov rdi, r8
    rdi = v13636;

    // 0x1414da2ff: mov r8, rdx
    r8 = v13849;

    // 0x1414da306: add rdi, r9
    rdi = v13954;

    // 0x1414da309: imul rdi, r12
    rdi = v13979;

    // 0x1414da30d: mov rdx, qword ptr [rbp - 0x120]
    rdx = v11335;

    // 0x1414da325: mov rdx, qword ptr [rbp - 0x20]
    rdx = v11538;

    // 0x1414da346: mov r9, rcx
    r9 = v13922;

    // 0x1414da359: mov r15, qword ptr [rbp - 0x70]
    r15 = v12012;

    // 0x1414da361: mov r14, qword ptr [rbp - 0x18]
    r14 = v12028;

    // 0x1414da365: mov r9, r14
    r9 = v14068;

    // 0x1414da368: sub r9, rsi
    r9 = v14070;

    // 0x1414da36e: sub rdi, rsi
    rdi = v14080;

    // 0x1414da378: add rsi, rcx
    rsi = v14096;

    // 0x1414da37b: mov rbx, qword ptr [rbp - 0x40]
    rbx = v12046;

    // 0x1414da37f: imul r9, rbx
    r9 = v14072;

    // 0x1414da39a: add r9, r11
    r9 = v14130;

    // 0x1414da3c8: imul r9, r12
    r9 = v14142;

    // 0x1414da3cc: imul rdi, r12
    rdi = v14180;

    // 0x1414da3f8: mov r8, rdx
    r8 = v14013;

    // 0x1414da40f: mov r12, r14
    r12 = v14068;

    // 0x1414da412: mov rax, r14
    rax = v14068;

    // 0x1414da415: sub rax, rsi
    rax = v14282;

    // 0x1414da41f: add rsi, rdx
    rsi = v14292;

    // 0x1414da422: mov rcx, rbx
    rcx = v14106;

    // 0x1414da425: imul rax, rbx
    rax = v14284;

    // 0x1414da43e: mov rbx, r8
    rbx = v14256;

    // 0x1414da452: mov r8, r15
    r8 = v14062;

    // 0x1414da455: mov rax, r14
    rax = v14068;

    // 0x1414da458: sub rax, rsi
    rax = v14362;

    // 0x1414da45b: add rsi, rdx
    rsi = v14292;

    // 0x1414da45e: imul rax, rcx
    rax = v14364;

    // 0x1414da4ae: mov rax, qword ptr [rbp - 0x10]
    rax = v12935;

    // 0x1414da4d6: mov r11, qword ptr [rbp - 0x38]
    r11 = v13849;

    // 0x1414da4de: add rax, rdi
    rax = v14496;

    // 0x1414da502: mov r15, qword ptr [rbp - 0xc8]
    r15 = v11214;

    // 0x1414da509: mov rsi, r15
    rsi = v14556;

    // 0x1414da523: sub rsi, rcx
    rsi = v14577;

    // 0x1414da53a: mov rbx, r12
    rbx = v14280;

    // 0x1414da53d: sub rbx, r9
    rbx = v14619;

    // 0x1414da540: add r9, rdx
    r9 = v14292;

    // 0x1414da547: sub r12, r14
    r12 = v14280;

    // 0x1414da54a: mov r8, r12
    r8 = v14641;

    // 0x1414da54d: add r14, rdx
    r14 = v14292;

    // 0x1414da554: lea rax, [rcx + rdx]
    rax = v14292;

    // 0x1414da558: sub r13, rcx
    r13 = v14607;

    // 0x1414da55b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v12046;

    // 0x1414da55f: imul rdi, rdx
    rdi = v14599;

    // 0x1414da57d: mov rax, qword ptr [rbp - 0x98]
    rax = v13650;

    // 0x1414da588: add r13, rax
    r13 = v14715;

    // 0x1414da5bc: imul rdi, rdx
    rdi = v14784;

    // 0x1414da5f3: mov r15, qword ptr [rbp - 0xb8]
    r15 = v13434;

    // 0x1414da5fa: imul r11, r15
    r11 = v14823;

    // 0x1414da60f: mov rax, qword ptr [rbp - 0x68]
    rax = v11578;

    // 0x1414da61a: mov rcx, rax
    rcx = v14893;

    // 0x1414da621: mov r11, rax
    r11 = v14893;

    // 0x1414da64d: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v11348;

    // 0x1414da654: mov r11, rsi
    r11 = v14952;

    // 0x1414da657: xor r11, r10
    r11 = t84;

    // 0x1414da65a: imul r11, r10
    r11 = t85;

    // 0x1414da65e: mov rcx, r11
    rcx = v14963;

    // 0x1414da661: shr rcx, 0x3c
    rcx = t86;

    // 0x1414da665: mov r14, r11
    r14 = v14963;

    // 0x1414da668: shr r14, 0x20
    r14 = t87;

    // 0x1414da66c: shr r14, cl
    r14 = t88;

    // 0x1414da679: mov rdx, rsi
    rdx = v14952;

    // 0x1414da67c: xor rdx, r12
    rdx = t89;

    // 0x1414da67f: imul rdx, r12
    rdx = t90;

    // 0x1414da683: mov rcx, rdx
    rcx = v15003;

    // 0x1414da686: shr rcx, 0x3c
    rcx = t91;

    // 0x1414da68a: mov rax, rdx
    rax = v15003;

    // 0x1414da68d: shr rax, 0x20
    rax = t92;

    // 0x1414da691: shr rax, cl
    rax = t93;

    // 0x1414da694: xor r14, r11
    r14 = t94;

    // 0x1414da697: imul r14, r10
    r14 = t95;

    // 0x1414da69b: xor rax, rdx
    rax = t96;

    // 0x1414da69e: imul rax, r12
    rax = t97;

    // 0x1414da6a2: mov rcx, qword ptr [rbp - 0x40]
    rcx = v12046;

    // 0x1414da6a6: imul rbx, rcx
    rbx = v14621;

    // 0x1414da6aa: imul r8, rcx
    r8 = v14649;

    // 0x1414da6b2: mov rdx, qword ptr [rbp - 0x10]
    rdx = v14510;

    // 0x1414da6b6: imul rdx, r15
    rdx = v15075;

    // 0x1414da6be: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11184;

    // 0x1414da6d3: imul r13, r15
    r13 = v14729;

    // 0x1414da6dc: xor rax, r14
    rax = t98;

    // 0x1414da6ec: sete r15b
    r15 = t99;

    // 0x1414da701: mov rdx, rsi
    rdx = v14952;

    // 0x1414da704: xor rdx, rax
    rdx = t100;

    // 0x1414da707: imul rdx, rax
    rdx = t101;

    // 0x1414da70b: mov rcx, rdx
    rcx = v15153;

    // 0x1414da70e: shr rcx, 0x3c
    rcx = t102;

    // 0x1414da712: mov r11, rdx
    r11 = v15153;

    // 0x1414da715: shr r11, 0x20
    r11 = t103;

    // 0x1414da719: shr r11, cl
    r11 = t104;

    // 0x1414da71c: xor r11, rdx
    r11 = t105;

    // 0x1414da71f: imul r11, rax
    r11 = t106;

    // 0x1414da723: xor r11, r14
    r11 = t107;

    // 0x1414da735: sete cl
    rcx = t108;

    // 0x1414da738: mov eax, ecx
    rax = t109;

    // 0x1414da74a: mov rdx, rsi
    rdx = v14952;

    // 0x1414da74d: xor rdx, r11
    rdx = t110;

    // 0x1414da750: imul rdx, r11
    rdx = t111;

    // 0x1414da754: mov rcx, rdx
    rcx = v15240;

    // 0x1414da757: shr rcx, 0x3c
    rcx = t112;

    // 0x1414da75b: mov r12, rdx
    r12 = v15240;

    // 0x1414da75e: shr r12, 0x20
    r12 = t113;

    // 0x1414da762: shr r12, cl
    r12 = t114;

    // 0x1414da765: xor r12, rdx
    r12 = t115;

    // 0x1414da768: imul r12, r11
    r12 = t116;

    // 0x1414da76c: mov r11d, eax
    r11 = t109;

    // 0x1414da76f: and r11b, r15b
    r11 = t117;

    // 0x1414da772: xor r12, r14
    r12 = t118;

    // 0x1414da784: sete cl
    rcx = t119;

    // 0x1414da787: mov r15d, ecx
    r15 = t120;

    // 0x1414da79a: xor rsi, rax
    rsi = t121;

    // 0x1414da79d: imul rsi, rax
    rsi = t122;

    // 0x1414da7a1: mov rcx, rsi
    rcx = v15334;

    // 0x1414da7a4: shr rcx, 0x3c
    rcx = t123;

    // 0x1414da7a8: mov rdx, rsi
    rdx = v15334;

    // 0x1414da7ab: shr rdx, 0x20
    rdx = t124;

    // 0x1414da7af: shr rdx, cl
    rdx = t125;

    // 0x1414da7b8: xor rdx, rsi
    rdx = t126;

    // 0x1414da7bb: imul rdx, rax
    rdx = t127;

    // 0x1414da7bf: xor rdx, r14
    rdx = t128;

    // 0x1414da7c2: sub rdx, rdi
    rdx = v15393;

    // 0x1414da7cf: add r12, rdx
    r12 = t129;

    // 0x1414da7d2: movzx eax, r11b
    rax = t130;

    // 0x1414da7d6: and eax, r15d
    rax = t131;

    // 0x1414da7dd: imul r12, rax
    r12 = t132;

    // 0x1414da7e1: add r12, rdi
    r12 = v15441;

    // 0x1414da7ee: mov r11, qword ptr [rbp - 0xc0]
    r11 = v11322;

    // 0x1414da7f5: mov rsi, r11
    rsi = v15455;

    // 0x1414da7ff: mov rcx, rsi
    rcx = v15466;

    // 0x1414da806: mov rax, rsi
    rax = v15466;

    // 0x1414da81d: mov r8, r11
    r8 = v15455;

    // 0x1414da827: mov rcx, r8
    rcx = v15513;

    // 0x1414da82e: mov r9, r8
    r9 = v15513;

    // 0x1414da843: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11184;

    // 0x1414da847: mov rdi, qword ptr [rbp - 0x40]
    rdi = v12046;

    // 0x1414da85b: sub r14, r12
    r14 = t133;

    // 0x1414da85e: imul r14, rcx
    r14 = v15581;

    // 0x1414da882: mov rsi, r11
    rsi = v15455;

    // 0x1414da88c: mov rcx, rsi
    rcx = v15627;

    // 0x1414da893: mov r8, rsi
    r8 = v15627;

    // 0x1414da89d: mov rcx, qword ptr [rbp - 0x80]
    rcx = v14651;

    // 0x1414da8a1: mov r9, qword ptr [rbp - 0x18]
    r9 = v15060;

    // 0x1414da8c7: mov r9, rdx
    r9 = v15714;

    // 0x1414da8d8: mov rsi, r11
    rsi = v15455;

    // 0x1414da8e2: mov rcx, rsi
    rcx = v15740;

    // 0x1414da8e9: mov r8, rsi
    r8 = v15740;

    // 0x1414da8fa: mov r15, qword ptr [rbp - 0x10]
    r15 = v15077;

    // 0x1414da902: mov rcx, qword ptr [rbp - 0x88]
    rcx = v14686;

    // 0x1414da909: mov r10, qword ptr [rbp - 0x78]
    r10 = v14863;

    // 0x1414da94d: mov rcx, r11
    rcx = v15866;

    // 0x1414da954: mov r8, r11
    r8 = v15866;

    // 0x1414da96f: mov rax, r8
    rax = v15906;

    // 0x1414da972: sub rax, r12
    rax = t134;

    // 0x1414da975: sub rax, r14
    rax = t135;

    // 0x1414da982: add r8, rax
    r8 = t136;

    // 0x1414da992: lea rax, [r14 + r8]
    rax = v15589;

    // 0x1414da9a0: sub rdi, rax
    rdi = t137;

    // 0x1414da9a3: sub rdi, r12
    rdi = t138;

    // 0x1414da9b0: mov r11, qword ptr [rbp - 0xa0]
    r11 = v12976;

    // 0x1414da9b7: mov r9, r11
    r9 = v15998;

    // 0x1414da9ba: xor r9, rsi
    r9 = v15996;

    // 0x1414da9c1: mov rcx, r9
    rcx = v16009;

    // 0x1414da9c8: mov rdx, r9
    rdx = v16009;

    // 0x1414da9df: mov r10, r11
    r10 = v15998;

    // 0x1414da9e2: xor r10, r9
    r10 = v16045;

    // 0x1414da9e9: mov rcx, r10
    rcx = v16056;

    // 0x1414da9f0: mov rbx, r10
    rbx = v16056;

    // 0x1414daa05: mov rcx, qword ptr [rbp - 0x30]
    rcx = v11184;

    // 0x1414daa09: mov r13, qword ptr [rbp - 0xb8]
    r13 = v13434;

    // 0x1414daa1a: imul rdi, rcx
    rdi = v15988;

    // 0x1414daa4c: mov r9, r11
    r9 = v15998;

    // 0x1414daa4f: xor r9, rsi
    r9 = v16173;

    // 0x1414daa56: mov rcx, r9
    rcx = v16184;

    // 0x1414daa5d: mov r10, r9
    r10 = v16184;

    // 0x1414daa8a: mov r15, rcx
    r15 = v16258;

    // 0x1414daa9e: mov r9, r11
    r9 = v15998;

    // 0x1414daaa1: xor r9, rsi
    r9 = v16273;

    // 0x1414daaa8: mov rcx, r9
    rcx = v16284;

    // 0x1414daaaf: mov r10, r9
    r10 = v16284;

    // 0x1414daaf6: mov r10, r11
    r10 = v15998;

    // 0x1414daaf9: xor r10, r9
    r10 = v16385;

    // 0x1414dab00: mov rcx, r10
    rcx = v16396;

    // 0x1414dab07: mov r11, r10
    r11 = v16396;

    // 0x1414dab22: mov rdx, r11
    rdx = v16436;

    // 0x1414dab25: sub rdx, r12
    rdx = t139;

    // 0x1414dab28: sub rdx, r14
    rdx = t140;

    // 0x1414dab2b: sub rdx, r8
    rdx = v16464;

    // 0x1414dab2e: sub rdx, rdi
    rdx = t141;

    // 0x1414dab3b: mov r11, qword ptr [rbp - 0x170]
    r11 = v13060;

    // 0x1414dab49: mov rcx, r11
    rcx = v16499;

    // 0x1414dab50: mov r9, r11
    r9 = v16499;

    // 0x1414dab64: add rcx, rdx
    rcx = t142;

    // 0x1414dab72: sub r9, r12
    r9 = t143;

    // 0x1414dab75: sub r9, r14
    r9 = t144;

    // 0x1414dab78: sub r9, r8
    r9 = v16564;

    // 0x1414dab85: mov rbx, rdx
    rbx = v16582;

    // 0x1414dab8c: sub r9, rdi
    r9 = t145;

    // 0x1414dab8f: sub r9, rcx
    r9 = v16606;

    // 0x1414dab9c: add rdx, r9
    rdx = t146;

    // 0x1414dab9f: add r12, qword ptr [rbp - 0x128]
    r12 = t147;

    // 0x1414daba6: add r12, rax
    r12 = t148;

    // 0x1414daba9: add r12, rdi
    r12 = t149;

    // 0x1414dabac: add r12, rcx
    r12 = v16648;

    // 0x1414dabb9: add rcx, r12
    rcx = t150;

    // 0x1414dabbc: mov rax, qword ptr [rbp - 0x38]
    rax = v13849;

    // 0x1414dabcb: add rcx, rdx
    rcx = v16666;

    // 0x1414dabd2: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v11984;

    // 0x1414dabe4: mov r11, qword ptr [rbp - 0x110]
    r11 = v11246;

    // 0x1414dabeb: mov eax, r11d
    rax = t151;

    // 0x1414dabee: and eax, 0x1346c551
    rax = t152;

    // 0x1414dabf3: add rax, rax
    rax = t153;

    // 0x1414dac00: lea rsi, [r11 + r8]
    rsi = t154;

    // 0x1414dac04: mov rdi, rsi
    rdi = v16760;

    // 0x1414dac07: sub rsi, rax
    rsi = t155;

    // 0x1414dac0a: mov rax, qword ptr [rbp - 0x68]
    rax = v15423;

    // 0x1414dac0e: or rax, qword ptr [rbp - 0x18]
    rax = v16772;

    // 0x1414dac12: mov rcx, rax
    rcx = v16774;

    // 0x1414dac15: or rcx, qword ptr [rbp - 0x20]
    rcx = t156;

    // 0x1414dac1d: or rcx, qword ptr [rbp - 0x118]
    rcx = t157;

    // 0x1414dac24: or rcx, rdx
    rcx = t158;

    // 0x1414dac27: mov r15, rcx
    r15 = v16808;

    // 0x1414dac2a: mov r10, qword ptr [rbp - 0x180]
    r10 = v11710;

    // 0x1414dac31: imul r15, r10
    r15 = t159;

    // 0x1414dac35: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11171;

    // 0x1414dac39: mov r13, qword ptr [rbp - 0x188]
    r13 = v11475;

    // 0x1414dac40: add rdx, r13
    rdx = t160;

    // 0x1414dac43: sub rdx, r15
    rdx = t161;

    // 0x1414dac46: mov r12, qword ptr [rbp - 0x58]
    r12 = v16111;

    // 0x1414dac4a: imul rdx, r12
    rdx = v16835;

    // 0x1414dac4e: sub r10, r15
    r10 = t162;

    // 0x1414dac51: sub r10, rdx
    r10 = t163;

    // 0x1414dac62: and rdi, r9
    rdi = t164;

    // 0x1414dac65: mov rbx, r11
    rbx = v16737;

    // 0x1414dac68: mov r14, r11
    r14 = v16737;

    // 0x1414dac6b: shr r14, 0x21
    r14 = t165;

    // 0x1414dac6f: shr rbx, 0x20
    rbx = t166;

    // 0x1414dac73: and ebx, 0xd8f8881
    rbx = t167;

    // 0x1414dac7c: adc r14d, 0
    r14 = t168;

    // 0x1414dac80: and rsi, r9
    rsi = t169;

    // 0x1414dac86: sbb r14d, ebx
    r14 = t170;

    // 0x1414dac89: add r14d, 0x6c7c440
    r14 = t171;

    // 0x1414dac90: shl r14, 0x21
    r14 = t172;

    // 0x1414dac94: or r14, rsi
    r14 = t173;

    // 0x1414dacb6: mov rsi, r13
    rsi = v16825;

    // 0x1414dacb9: add rsi, r14
    rsi = t174;

    // 0x1414dacbc: sub rsi, r15
    rsi = t175;

    // 0x1414dacbf: sub rsi, rdx
    rsi = t176;

    // 0x1414dacc2: add r15, rdi
    r15 = t177;

    // 0x1414dacc5: add r15, rdx
    r15 = t178;

    // 0x1414dacc8: sub rsi, r10
    rsi = v17015;

    // 0x1414daccb: add r15, r10
    r15 = v17031;

    // 0x1414dacce: mov r9, qword ptr [rbp - 0x38]
    r9 = v16676;

    // 0x1414dacd6: add r15, rsi
    r15 = v17047;

    // 0x1414dace3: mov r13, qword ptr [rbp - 0x30]
    r13 = v11184;

    // 0x1414dacea: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v11145;

    // 0x1414dad01: imul rcx, rdx
    rcx = t179;

    // 0x1414dad12: add rsi, rcx
    rsi = t180;

    // 0x1414dad15: sub rdi, rsi
    rdi = t181;

    // 0x1414dad22: add r8, rdi
    r8 = t182;

    // 0x1414dad25: mov rbx, r12
    rbx = v16843;

    // 0x1414dad28: imul r8, r12
    r8 = v17131;

    // 0x1414dad2c: add rsi, r8
    rsi = t183;

    // 0x1414dad2f: sub rdx, r8
    rdx = t184;

    // 0x1414dad32: sub rdx, rcx
    rdx = t185;

    // 0x1414dad3f: sub rcx, rsi
    rcx = t186;

    // 0x1414dad42: mov r8, qword ptr [rbp - 0x50]
    r8 = v16582;

    // 0x1414dad4a: sub rdx, rcx
    rdx = v17161;

    // 0x1414dad4d: add rcx, rsi
    rcx = v17145;

    // 0x1414dad5a: add rsi, rcx
    rsi = t187;

    // 0x1414dad61: mov r12, r9
    r12 = v17055;

    // 0x1414dad64: add rsi, rdx
    rsi = v17203;

    // 0x1414dad6e: mov rdx, qword ptr [rbp - 0x108]
    rdx = v11158;

    // 0x1414dad89: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15561;

    // 0x1414dad8d: mov r9, rsi
    r9 = v17256;

    // 0x1414dad90: or r9, rbx
    r9 = v17258;

    // 0x1414dad93: or r9, rax
    r9 = t188;

    // 0x1414dad96: mov r10, r9
    r10 = v17267;

    // 0x1414dad99: or r10, r8
    r10 = v17274;

    // 0x1414dad9c: or r10, r12
    r10 = v17276;

    // 0x1414dad9f: imul r10, rcx
    r10 = t189;

    // 0x1414dadaa: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11171;

    // 0x1414dadae: mov rcx, rdx
    rcx = v17311;

    // 0x1414dadb1: and rcx, 0xffffffffffffff00
    rcx = t190;

    // 0x1414dadbb: or rax, rcx
    rax = t191;

    // 0x1414dadcc: imul rcx, rax
    rcx = t192;

    // 0x1414dadd0: mov rax, rdx
    rax = v17311;

    // 0x1414dadd3: sub rcx, rdx
    rcx = t193;

    // 0x1414dadd6: imul rcx, rsi
    rcx = v17341;

    // 0x1414dadda: imul rdi, rdx
    rdi = t194;

    // 0x1414dadde: sub rdi, rcx
    rdi = t195;

    // 0x1414dade6: add rdi, rcx
    rdi = v17349;

    // 0x1414dade9: add rax, rdi
    rax = t196;

    // 0x1414dadec: mov rcx, rax
    rcx = v17377;

    // 0x1414dadef: mov rsi, r12
    rsi = v17215;

    // 0x1414dadf2: mov rax, r12
    rax = v17215;

    // 0x1414dadf5: or rax, r8
    rax = v17179;

    // 0x1414dadfc: mov r12, rbx
    r12 = v17139;

    // 0x1414dadff: or rax, rbx
    rax = v17139;

    // 0x1414dae02: neg rdi
    rdi = t197;

    // 0x1414dae05: imul rdi, rax
    rdi = v17418;

    // 0x1414dae09: add rdi, rcx
    rdi = t198;

    // 0x1414dae0c: mov rax, qword ptr [rbp - 0x110]
    rax = v11246;

    // 0x1414dae13: sub r14, rax
    r14 = t199;

    // 0x1414dae1a: mov rbx, rsi
    rbx = v17387;

    // 0x1414dae1d: add r14, rax
    r14 = v17438;

    // 0x1414dae2d: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v11309;

    // 0x1414dae44: imul rcx, r12
    rcx = v17483;

    // 0x1414dae5c: add rsi, rdx
    rsi = v17495;

    // 0x1414dae5f: add rdx, rcx
    rdx = v17491;

    // 0x1414dae69: add rdx, rsi
    rdx = v17517;

    // 0x1414dae7a: mov r8, qword ptr [rbp - 0xc0]
    r8 = v11322;

    // 0x1414dae85: mov rax, qword ptr [rbp - 0x70]
    rax = v12012;

    // 0x1414dae89: or rax, qword ptr [rbp - 0x60]
    rax = v16783;

    // 0x1414dae8d: imul rax, r8
    rax = t200;

    // 0x1414dae9b: mov rcx, rax
    rcx = v17572;

    // 0x1414dae9e: imul rcx, r11
    rcx = t201;

    // 0x1414daea2: add rcx, rsi
    rcx = t202;

    // 0x1414daea5: imul rax, rbx
    rax = t203;

    // 0x1414daec5: mov rbx, qword ptr [rbp - 0x100]
    rbx = v13883;

    // 0x1414daecc: add rsi, rbx
    rsi = v17598;

    // 0x1414daecf: add rsi, rax
    rsi = t204;

    // 0x1414daed2: imul rsi, r12
    rsi = v17633;

    // 0x1414daed6: add r11, rax
    r11 = t205;

    // 0x1414daed9: sub rax, rsi
    rax = t206;

    // 0x1414daedc: add rax, r8
    rax = t207;

    // 0x1414daedf: add rcx, rsi
    rcx = t208;

    // 0x1414daee2: sub r11, rsi
    r11 = t209;

    // 0x1414daee5: mov rbx, qword ptr [rbp - 0x50]
    rbx = v16582;

    // 0x1414daeed: add rcx, rax
    rcx = v17669;

    // 0x1414daef0: sub r11, rax
    r11 = v17677;

    // 0x1414daefd: add rax, r11
    rax = t210;

    // 0x1414daf00: mov r8, qword ptr [rbp - 0x38]
    r8 = v16676;

    // 0x1414daf08: add rax, rcx
    rax = v17691;

    // 0x1414daf0b: mov r11, qword ptr [rbp - 0x118]
    r11 = v11771;

    // 0x1414daf12: or r9, r11
    r9 = t211;

    // 0x1414daf15: mov r13, qword ptr [rbp - 0xd0]
    r13 = v16719;

    // 0x1414daf1c: or r9, r13
    r9 = t212;

    // 0x1414daf1f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v17391;

    // 0x1414daf23: or rcx, r9
    rcx = v17742;

    // 0x1414daf26: imul rcx, qword ptr [rbp - 0x1a8]
    rcx = t213;

    // 0x1414daf2e: add rcx, qword ptr [rbp - 0xa8]
    rcx = t214;

    // 0x1414daf35: mov rsi, qword ptr [rbp - 0x148]
    rsi = v16356;

    // 0x1414daf43: add r10, qword ptr [rbp - 0xf8]
    r10 = t215;

    // 0x1414daf51: mov r12, qword ptr [rbp - 0x1b8]
    r12 = v11013;

    // 0x1414daf58: mov rsi, qword ptr [rbp - 0x10]
    rsi = v16698;

    // 0x1414daf65: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v17217;

    // 0x1414daf9b: setne al
    rax = t216;

    // 0x1414daf9e: or al, byte ptr [rbp - 2]
    rax = t216;

    // 0x1414dafa4: or rax, r8
    rax = v17908;

    // 0x1414dafb1: imul rcx, rax
    rcx = v17917;

    // 0x1414dafc2: imul rax, qword ptr [rbp - 0x120]
    rax = v11335;

    // 0x1414dafd2: mov rsi, qword ptr [rbp - 0x1d0]
    rsi = v11426;

    // 0x1414dafea: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v11348;

    // 0x1414daff1: imul rax, rdx
    rax = t217;

    // 0x1414dafff: add rdx, rcx
    rdx = t218;

    // 0x1414db002: add rdx, rsi
    rdx = t219;

    // 0x1414db005: add rax, rsi
    rax = t220;

    // 0x1414db008: imul r9, rdx
    r9 = t221;

    // 0x1414db00c: sub rax, r9
    rax = t222;

    // 0x1414db00f: add rax, rcx
    rax = t223;

    // 0x1414db012: mov rcx, qword ptr [rbp - 0x198]
    rcx = v12384;

    // 0x1414db020: sub rdx, r9
    rdx = t224;

    // 0x1414db023: add rcx, r9
    rcx = t225;

    // 0x1414db02a: sub rdx, rax
    rdx = v18022;

    // 0x1414db02d: add rcx, rax
    rcx = v18030;

    // 0x1414db034: mov r14, r8
    r14 = v17717;

    // 0x1414db037: add rcx, rdx
    rcx = v18050;

    // 0x1414db042: mov rdx, qword ptr [rbp - 0x1d8]
    rdx = v11374;

    // 0x1414db05a: mov rsi, qword ptr [rbp - 0x1e0]
    rsi = v11361;

    // 0x1414db07a: mov rax, qword ptr [rbp - 0x40]
    rax = v12046;

    // 0x1414db083: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v13434;

    // 0x1414db093: mov edx, dword ptr [rbp - 0xe4]
    rdx = t226;

    // 0x1414db099: and dl, byte ptr [rbp - 0x90]
    rdx = t227;

    // 0x1414db09f: movzx edx, dl
    rdx = t228;

    // 0x1414db0a2: mov r9d, dword ptr [rbp - 0x98]
    r9 = t229;

    // 0x1414db0a9: and r9d, edx
    r9 = t230;

    // 0x1414db0ac: or r9d, eax
    r9 = t231;

    // 0x1414db0b3: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15714;

    // 0x1414db0b9: or edx, r9d
    rdx = t231;

    // 0x1414db0bc: mov r9, qword ptr [rbp - 0x160]
    r9 = v16258;

    // 0x1414db0ca: mov rax, rdi
    rax = v18143;

    // 0x1414db0ea: or rdx, r11
    rdx = t232;

    // 0x1414db0ed: or rdx, r13
    rdx = t233;

    // 0x1414db0f0: or rdx, r9
    rdx = v18274;

    // 0x1414db0f3: or rdx, rax
    rdx = v18281;

    // 0x1414db0f6: imul rsi, rdx
    rsi = t234;

    // 0x1414db0fa: mov rax, rdx
    rax = v18288;

    // 0x1414db0fd: mul rcx
    rax = t235;
    rdx = t236;

    // 0x1414db100: add rdx, rsi
    rdx = t237;

    // 0x1414db103: add rax, qword ptr [rbp - 0x1c0]
    rax = t238;

    // 0x1414db10a: adc rdx, qword ptr [rbp - 0x1c8]
    rdx = t239;

    // 0x1414db12b: mov rsi, qword ptr [rbp - 0x1e8]
    rsi = v11387;

    // 0x1414db140: mov rdx, rsi
    rdx = v18354;

    // 0x1414db14e: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v14209;

    // 0x1414db158: add rdx, qword ptr [rbp - 0x100]
    rdx = v18364;

    // 0x1414db15f: mov rdi, qword ptr [rbp - 0x70]
    rdi = v12012;

    // 0x1414db167: add rax, rsi
    rax = v18356;

    // 0x1414db16a: sub rcx, rsi
    rcx = v18375;

    // 0x1414db16d: sub rdx, rsi
    rdx = v18389;

    // 0x1414db170: mov rsi, qword ptr [rbp - 0x60]
    rsi = v16783;

    // 0x1414db174: imul rsi, rcx
    rsi = t240;

    // 0x1414db178: add rax, rsi
    rax = t241;

    // 0x1414db17b: sub rdx, rsi
    rdx = t242;

    // 0x1414db17e: sub rcx, rsi
    rcx = t243;

    // 0x1414db181: mov r9, qword ptr [rbp - 0x58]
    r9 = v16111;

    // 0x1414db185: imul rdx, r9
    rdx = v18441;

    // 0x1414db189: add rax, rdx
    rax = t244;

    // 0x1414db18c: sub rcx, rdx
    rcx = t245;

    // 0x1414db194: add rcx, rax
    rcx = v18463;

    // 0x1414db1a9: mov rsi, qword ptr [rbp - 0x20]
    rsi = v15561;

    // 0x1414db1ad: imul rax, rsi
    rax = v18502;

    // 0x1414db1c5: mov r8, qword ptr [rbp - 0x18]
    r8 = v15954;

    // 0x1414db1cd: sub rax, rcx
    rax = v18506;

    // 0x1414db1ee: imul rax, rsi
    rax = v18560;

    // 0x1414db1f9: add rax, rcx
    rax = v18566;

    // 0x1414db20d: add rcx, rdx
    rcx = v18584;

    // 0x1414db23e: add rcx, rdx
    rcx = v18627;

    // 0x1414db241: imul rcx, qword ptr [rbp - 0x68]
    rcx = t246;

    // 0x1414db246: or r8, rsi
    r8 = v18504;

    // 0x1414db249: sub rdx, rcx
    rdx = t247;

    // 0x1414db256: add rsi, rdx
    rsi = t248;

    // 0x1414db259: imul rsi, r8
    rsi = v18658;

    // 0x1414db25d: sub rdx, rsi
    rdx = t249;

    // 0x1414db26a: add rdi, rdx
    rdi = t250;

    // 0x1414db26d: imul rdi, r9
    rdi = v18680;

    // 0x1414db271: sub rdx, rdi
    rdx = t251;

    // 0x1414db27e: add r8, rdx
    r8 = t252;

    // 0x1414db285: sub rdx, r8
    rdx = v18692;

    // 0x1414db292: add r9, rdx
    r9 = t253;

    // 0x1414db299: add rax, qword ptr [rbp - 0xc8]
    rax = v11214;

    // 0x1414db2a0: add rax, rcx
    rax = t254;

    // 0x1414db2a3: add rax, rsi
    rax = t255;

    // 0x1414db2a6: add rax, rdi
    rax = t256;

    // 0x1414db2a9: add rax, r8
    rax = v18760;

    // 0x1414db2ac: add rax, r9
    rax = v18768;

    // 0x1414db2af: add rax, qword ptr [rbp - 0x10]
    rax = t257;

    // 0x1414db2bd: add rcx, rax
    rcx = t258;

    // 0x1414db2c7: pop rbp
    rbp = v10353;

    // 0x14041c655: mov rsp, r12
    rsp = v17794;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v17061;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17820;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17779;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v17430;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v17454;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v17545;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v17723;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v10122;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v17762;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v10126;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v17933;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v10132;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v10743;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v18064;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t259;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18483;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14000115e: mov r14, rdx
    r14 = v18885;

    // 0x140001161: mov rdi, rcx
    rdi = v18828;

    // 0x140001164: mov r15, qword ptr [rsp + 0x88]
    r15 = v13883;

    // 0x14000116c: mov rsi, qword ptr [rsp + 0x80]
    rsi = v13991;

    // 0x140001174: mov rbx, qword ptr [rsp + 0x78]
    rbx = v14228;

    // 0x14000117e: mov edx, r8d
    rdx = t260;

    // 0x14000113c: pop rbx
    rbx = v18985;

    // 0x14000113d: pop rbp
    rbp = v18870;

    // 0x14000113e: pop rdi
    rdi = v18979;

    // 0x14000113f: pop rsi
    rsi = v18983;

    // 0x140001140: pop r14
    r14 = v18977;

    // 0x1400011a3: pop rbx
    rbx = v18878;

    // 0x1400011a4: pop rdi
    rdi = v18880;

    // 0x1400011a5: pop rsi
    rsi = v18848;

    // 0x1400011a6: pop r14
    r14 = v18840;

    // 0x1400011a8: pop r15
    r15 = v18864;

    // 0x14038d0ae: pop rax
    rax = v19082;

    // 0x14038d0c9: pop rax
    rax = v19363;

    // 0x14038d18b: pop rbx
    rbx = v19125;

    // 0x14038d18c: pop rax
    rax = v19410;

    // 0x140083517: mov rax, qword ptr [r12]
    rax = v19759;

    // 0x1414b27d3: mov rbp, rsp
    rbp = v19852;

    // 0x1414b27d6: sub rsp, 0x1e0
    rsp = 0x7fff001fec50;

    // 0x1414b27dd: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v19397;

    // 0x1414b27e9: mov r11, qword ptr [r12 + 0xf0]
    r11 = v19488;

    // 0x1414b27f1: mov rbx, qword ptr [r12 + 0x198]
    rbx = v19813;

    // 0x1414b282a: mov r9, rdx
    r9 = v19920;

    // 0x1414b2834: mov rcx, r9
    rcx = v19933;

    // 0x1414b283b: mov rsi, r9
    rsi = v19933;

    // 0x1414b2859: mov r8, rdx
    r8 = v19920;

    // 0x1414b2863: mov rcx, r8
    rcx = v19992;

    // 0x1414b286a: mov r9, r8
    r9 = v19992;

    // 0x1414b2895: mov r9, rdx
    r9 = v19920;

    // 0x1414b289f: mov rcx, r9
    rcx = v20059;

    // 0x1414b28a6: mov r10, r9
    r10 = v20059;

    // 0x1414b28e1: mov rcx, rdx
    rcx = v20140;

    // 0x1414b28e8: mov r9, rdx
    r9 = v20140;

    // 0x1414b2917: mov rdx, rcx
    rdx = v20208;

    // 0x1414b2956: sub rax, rdx
    rax = v20282;

    // 0x1414b2981: mov r14, r11
    r14 = v19887;

    // 0x1414b2984: mov rdi, r11
    rdi = v19887;

    // 0x1414b298e: mov rcx, rdi
    rcx = v20356;

    // 0x1414b2995: mov rsi, rdi
    rsi = v20356;

    // 0x1414b29ac: mov r8, r11
    r8 = v19887;

    // 0x1414b29b6: mov rcx, r8
    rcx = v20403;

    // 0x1414b29bd: mov rdx, r8
    rdx = v20403;

    // 0x1414b29dc: mov rax, r11
    rax = v19887;

    // 0x1414b29e6: mov rcx, rax
    rcx = v20458;

    // 0x1414b29ed: mov rdi, rax
    rdi = v20458;

    // 0x1414b29f4: shr rdi, cl
    rdi = v20473;

    // 0x1414b2a04: mov r10, r14
    r10 = v20345;

    // 0x1414b2a0e: mov rcx, r10
    rcx = v20505;

    // 0x1414b2a15: mov r8, r10
    r8 = v20505;

    // 0x1414b2a3e: mov rax, rcx
    rax = v20547;

    // 0x1414b2a41: mov rbx, rcx
    rbx = v20547;

    // 0x1414b2a4b: mov rcx, rax
    rcx = v20564;

    // 0x1414b2a52: mov r10, rax
    r10 = v20564;

    // 0x1414b2a67: mov r11, r10
    r11 = v20604;

    // 0x1414b2a74: mov r9, rbx
    r9 = v20555;

    // 0x1414b2a7e: mov rcx, r9
    rcx = v20621;

    // 0x1414b2a85: mov r10, r9
    r10 = v20621;

    // 0x1414b2b31: mov r9, rbx
    r9 = v20555;

    // 0x1414b2b3b: mov rdi, rbx
    rdi = v20555;

    // 0x1414b2b45: mov rcx, rdi
    rcx = v20891;

    // 0x1414b2b4c: mov r8, rdi
    r8 = v20891;

    // 0x1414b2b82: mov rcx, r9
    rcx = v20967;

    // 0x1414b2b89: mov rdi, r9
    rdi = v20967;

    // 0x1414b2ba7: mov r9, r14
    r9 = v20345;

    // 0x1414b2bb1: mov rcx, r9
    rcx = v21025;

    // 0x1414b2bb8: mov rsi, r9
    rsi = v21025;

    // 0x1414b2be0: mov r8, r14
    r8 = v20345;

    // 0x1414b2be3: mov r11, r14
    r11 = v20345;

    // 0x1414b2bed: mov rcx, r8
    rcx = v21087;

    // 0x1414b2bf4: mov r9, r8
    r9 = v21087;

    // 0x1414b2c05: mov rax, qword ptr [rbp - 0x68]
    rax = v19889;

    // 0x1414b2c3a: mov r8, r11
    r8 = v21078;

    // 0x1414b2c48: mov rcx, r8
    rcx = v21199;

    // 0x1414b2c4f: mov r9, r8
    r9 = v21199;

    // 0x1414b2c8c: mov r8, r11
    r8 = v21078;

    // 0x1414b2c96: mov rcx, r8
    rcx = v21298;

    // 0x1414b2c9d: mov r9, r8
    r9 = v21298;

    // 0x1414b2ce8: mov rdx, qword ptr [rbp - 0x48]
    rdx = v19874;

    // 0x1414b2d0a: mov rcx, qword ptr [r12 + 8]
    rcx = v18828;

    // 0x1414b2d0f: add rcx, rdx
    rcx = t261;

    // 0x1414b2d16: mov rcx, qword ptr [r12 + 0x48]
    rcx = v18838;

    // 0x1414b2d1b: add rcx, rdx
    rcx = t262;

    // 0x1414b2d32: mov rdi, rax
    rdi = v21127;

    // 0x1414b2d50: mov rdx, qword ptr [r12 + 0x120]
    rdx = v19095;

    // 0x1414b2d58: add rdx, rcx
    rdx = v21536;

    // 0x1414b2d6a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v20330;

    // 0x1414b2d7a: mov r13, rdi
    r13 = v21502;

    // 0x1414b2da6: or rcx, rax
    rcx = v21666;

    // 0x1414b2db3: mov rax, rcx
    rax = v21679;

    // 0x1414b2db6: mul rdx
    rax = v21686;

    // 0x1414b2db9: mov r8, rax
    r8 = v21690;

    // 0x1414b2dbc: mov rdi, rdx
    rdi = v21691;

    // 0x1414b2dc9: imul rax, rcx
    rax = v21699;

    // 0x1414b2dcd: add rdi, rax
    rdi = v21701;

    // 0x1414b2dda: imul r9, rcx
    r9 = v21713;

    // 0x1414b2de8: mov rax, rcx
    rax = v21679;

    // 0x1414b2deb: mul rdx
    rax = v21719;

    // 0x1414b2dee: mov r11, rax
    r11 = v21723;

    // 0x1414b2df1: add rdx, r9
    rdx = v21715;

    // 0x1414b2e29: mov r15, rax
    r15 = v21782;

    // 0x1414b2e4e: mov rax, qword ptr [rbp - 0x38]
    rax = v20208;

    // 0x1414b2e52: add rax, rbx
    rax = v21824;

    // 0x1414b2e55: mov rcx, qword ptr [r12]
    rcx = v19792;

    // 0x1414b2e60: mov rcx, qword ptr [r12 + 0x30]
    rcx = v18992;

    // 0x1414b2e69: mov rcx, qword ptr [r12 + 0x50]
    rcx = v19134;

    // 0x1414b2e75: mov rcx, qword ptr [r12 + 0x88]
    rcx = v19131;

    // 0x1414b2e81: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v19472;

    // 0x1414b2e90: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v18987;

    // 0x1414b2e9f: mov rcx, qword ptr [r12 + 0x158]
    rcx = v19128;

    // 0x1414b2eae: mov rcx, qword ptr [r12 + 0x160]
    rcx = v18314;

    // 0x1414b2ecc: mov r9, qword ptr [r12 + 0x168]
    r9 = v18322;

    // 0x1414b2ed4: mov r8, qword ptr [r12 + 0x170]
    r8 = v18990;

    // 0x1414b2ee4: mov rcx, qword ptr [rbp - 0x58]
    rcx = v20298;

    // 0x1414b2ee8: mov eax, dword ptr [rcx + rax]
    rax = t263;

    // 0x1414b2ef2: mov r12, qword ptr [rbp - 0x30]
    r12 = v21078;

    // 0x1414b2efa: or r12, rax
    r12 = t264;

    // 0x1414b2f07: mov rdx, r12
    rdx = v21984;

    // 0x1414b2f0a: xor rdx, rax
    rdx = t265;

    // 0x1414b2f0d: imul rdx, rax
    rdx = t266;

    // 0x1414b2f11: mov rcx, rdx
    rcx = v22002;

    // 0x1414b2f14: shr rcx, 0x3c
    rcx = t267;

    // 0x1414b2f18: mov r10, rdx
    r10 = v22002;

    // 0x1414b2f1b: shr r10, 0x20
    r10 = t268;

    // 0x1414b2f1f: shr r10, cl
    r10 = t269;

    // 0x1414b2f22: xor r10, rdx
    r10 = t270;

    // 0x1414b2f25: imul r10, rax
    r10 = t271;

    // 0x1414b2f33: mov rsi, r12
    rsi = v21984;

    // 0x1414b2f36: xor rsi, rdx
    rsi = t272;

    // 0x1414b2f39: imul rsi, rdx
    rsi = t273;

    // 0x1414b2f3d: mov rcx, rsi
    rcx = v22053;

    // 0x1414b2f40: shr rcx, 0x3c
    rcx = t274;

    // 0x1414b2f44: mov rax, rsi
    rax = v22053;

    // 0x1414b2f47: shr rax, 0x20
    rax = t275;

    // 0x1414b2f4b: shr rax, cl
    rax = t276;

    // 0x1414b2f4e: xor rax, rsi
    rax = t277;

    // 0x1414b2f51: imul rax, rdx
    rax = t278;

    // 0x1414b2f55: mov rcx, rax
    rcx = v22089;

    // 0x1414b2f58: imul r9, r15
    r9 = v21953;

    // 0x1414b2f63: add r8, qword ptr [rbp - 0xd8]
    r8 = v21955;

    // 0x1414b2f89: mov rdx, rbx
    rdx = v21824;

    // 0x1414b2f8c: mov rax, qword ptr [rbp - 0x48]
    rax = v19874;

    // 0x1414b2f93: mov r11, rdx
    r11 = v22157;

    // 0x1414b2faa: xor r10, rcx
    r10 = t279;

    // 0x1414b2fad: mov rdx, rcx
    rdx = v22093;

    // 0x1414b2fbc: xor rdi, r10
    rdi = t280;

    // 0x1414b2fbf: sete cl
    rcx = t281;

    // 0x1414b2fd3: mov rbx, r12
    rbx = v21984;

    // 0x1414b2fd6: xor rbx, r10
    rbx = t282;

    // 0x1414b2fd9: imul rbx, r10
    rbx = t283;

    // 0x1414b2fdd: mov rcx, rbx
    rcx = v22237;

    // 0x1414b2fe0: shr rcx, 0x3c
    rcx = t284;

    // 0x1414b2fe4: mov r14, rbx
    r14 = v22237;

    // 0x1414b2fe7: shr r14, 0x20
    r14 = t285;

    // 0x1414b2feb: shr r14, cl
    r14 = t286;

    // 0x1414b2fee: xor r14, rbx
    r14 = t287;

    // 0x1414b2ff1: imul r14, r10
    r14 = t288;

    // 0x1414b2ff5: xor r14, rdx
    r14 = t289;

    // 0x1414b3009: xor r10, r14
    r10 = t290;

    // 0x1414b3016: mov r9, r12
    r9 = v21984;

    // 0x1414b3019: xor r9, rbx
    r9 = t291;

    // 0x1414b301c: imul r9, rbx
    r9 = t292;

    // 0x1414b3020: mov rcx, r9
    rcx = v22315;

    // 0x1414b3023: shr rcx, 0x3c
    rcx = t293;

    // 0x1414b3027: mov r14, r9
    r14 = v22315;

    // 0x1414b302a: shr r14, 0x20
    r14 = t294;

    // 0x1414b302e: shr r14, cl
    r14 = t295;

    // 0x1414b3031: xor r14, r9
    r14 = t296;

    // 0x1414b3034: imul r14, rbx
    r14 = t297;

    // 0x1414b3038: xor r14, rdx
    r14 = t298;

    // 0x1414b3045: xor rdx, r14
    rdx = t299;

    // 0x1414b3048: or rdx, r10
    rdx = t300;

    // 0x1414b3055: or rdi, rdx
    rdi = t301;

    // 0x1414b3058: setne r14b
    r14 = t302;

    // 0x1414b3060: imul rdi, r14
    rdi = t303;

    // 0x1414b3072: mov r10, rax
    r10 = v22155;

    // 0x1414b307b: sub r8, rdi
    r8 = t304;

    // 0x1414b3081: add rsi, rdi
    rsi = t305;

    // 0x1414b3084: mov r15, qword ptr [rbp - 0x90]
    r15 = v20267;

    // 0x1414b308f: add rsi, r8
    rsi = v22458;

    // 0x1414b309c: movzx eax, word ptr [rdi + rsi]
    rax = t306;

    // 0x1414b30ae: mov rax, r13
    rax = v21595;

    // 0x1414b30cf: mov rdi, rcx
    rdi = v22426;

    // 0x1414b30f9: mov rdx, qword ptr [rbp - 0x28]
    rdx = v20330;

    // 0x1414b3105: imul r8, rsi
    r8 = v22550;

    // 0x1414b3128: mov r8, rcx
    r8 = v22426;

    // 0x1414b313b: imul r9, rsi
    r9 = v22649;

    // 0x1414b317e: imul r8, rsi
    r8 = v22722;

    // 0x1414b31cb: mov r11, qword ptr [rbp - 0xd0]
    r11 = v21888;

    // 0x1414b31d5: mov r8, r10
    r8 = v22424;

    // 0x1414b31ec: imul rdi, r14
    rdi = t307;

    // 0x1414b31f0: sub r8, rdi
    r8 = t308;

    // 0x1414b31fd: add r9, r8
    r9 = t309;

    // 0x1414b320d: sub rsi, rdi
    rsi = t310;

    // 0x1414b3210: add rcx, rdi
    rcx = t311;

    // 0x1414b3217: sub rsi, r9
    rsi = v22882;

    // 0x1414b321a: add rcx, r9
    rcx = v22890;

    // 0x1414b3221: add rcx, rsi
    rcx = v22910;

    // 0x1414b322c: mov rdx, qword ptr [rbp - 0x58]
    rdx = v22484;

    // 0x1414b3230: sub esi, edx
    rsi = t312;

    // 0x1414b3232: add esi, 0x5643
    rsi = t313;

    // 0x1414b323c: mov r13, r15
    r13 = v22466;

    // 0x1414b323f: add esi, edx
    rsi = t306;

    // 0x1414b3259: mov r8, rax
    r8 = v22499;

    // 0x1414b327c: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v22157;

    // 0x1414b32b5: mov r10, r11
    r10 = v22802;

    // 0x1414b32da: add r15, r9
    r15 = v23110;

    // 0x1414b32fb: sub rsi, rdi
    rsi = v23027;

    // 0x1414b330f: add rdx, rcx
    rdx = v23175;

    // 0x1414b3312: add r14, rdi
    r14 = v23035;

    // 0x1414b3315: mov r10, qword ptr [rbp - 0x28]
    r10 = v20330;

    // 0x1414b331d: add r14, rdx
    r14 = v23195;

    // 0x1414b3365: sub rdx, rsi
    rdx = v23277;

    // 0x1414b3378: add rcx, rsi
    rcx = v23303;

    // 0x1414b338c: add rdx, rdi
    rdx = v23321;

    // 0x1414b33a0: mov rax, qword ptr [rbp - 0x58]
    rax = v22484;

    // 0x1414b33a4: mov rdi, rax
    rdi = v23354;

    // 0x1414b33a7: xor rdi, rsi
    rdi = t314;

    // 0x1414b33aa: imul rdi, rsi
    rdi = t315;

    // 0x1414b33ae: mov rcx, rdi
    rcx = v23365;

    // 0x1414b33b1: shr rcx, 0x3c
    rcx = t316;

    // 0x1414b33b5: mov rdx, rdi
    rdx = v23365;

    // 0x1414b33b8: shr rdx, 0x20
    rdx = t317;

    // 0x1414b33bc: shr rdx, cl
    rdx = t318;

    // 0x1414b33bf: xor rdx, rdi
    rdx = t319;

    // 0x1414b33cc: mov r9, rax
    r9 = v23354;

    // 0x1414b33cf: xor r9, rdi
    r9 = t320;

    // 0x1414b33d2: imul r9, rdi
    r9 = t321;

    // 0x1414b33d6: mov rcx, r9
    rcx = v23412;

    // 0x1414b33d9: shr rcx, 0x3c
    rcx = t322;

    // 0x1414b33dd: mov r14, r9
    r14 = v23412;

    // 0x1414b33e0: shr r14, 0x20
    r14 = t323;

    // 0x1414b33e4: shr r14, cl
    r14 = t324;

    // 0x1414b33e7: imul rdx, rsi
    rdx = t325;

    // 0x1414b33eb: xor r14, r9
    r14 = t326;

    // 0x1414b33ee: imul r14, rdi
    r14 = t327;

    // 0x1414b33f2: xor rdx, r14
    rdx = t328;

    // 0x1414b33ff: mov rdi, rax
    rdi = v23354;

    // 0x1414b3402: xor rdi, rsi
    rdi = t329;

    // 0x1414b3405: imul rdi, rsi
    rdi = t330;

    // 0x1414b3409: mov rcx, rdi
    rcx = v23474;

    // 0x1414b340c: shr rcx, 0x3c
    rcx = t331;

    // 0x1414b3410: mov r9, rdi
    r9 = v23474;

    // 0x1414b3413: shr r9, 0x20
    r9 = t332;

    // 0x1414b3417: shr r9, cl
    r9 = t333;

    // 0x1414b3424: xor rcx, rdx
    rcx = t334;

    // 0x1414b3427: xor r9, rdi
    r9 = t335;

    // 0x1414b342a: imul r9, rsi
    r9 = t336;

    // 0x1414b342e: xor r9, r14
    r9 = t337;

    // 0x1414b343b: xor rsi, r9
    rsi = t338;

    // 0x1414b3444: or rsi, rcx
    rsi = t339;

    // 0x1414b3447: sete dl
    rdx = t340;

    // 0x1414b3454: mov rdi, rax
    rdi = v23354;

    // 0x1414b3457: mov r11, rax
    r11 = v23354;

    // 0x1414b345a: xor rdi, rsi
    rdi = t341;

    // 0x1414b345d: imul rdi, rsi
    rdi = t342;

    // 0x1414b3461: mov rcx, rdi
    rcx = v23572;

    // 0x1414b3464: shr rcx, 0x3c
    rcx = t343;

    // 0x1414b3468: mov r9, rdi
    r9 = v23572;

    // 0x1414b346b: shr r9, 0x20
    r9 = t344;

    // 0x1414b346f: shr r9, cl
    r9 = t345;

    // 0x1414b3472: xor r9, rdi
    r9 = t346;

    // 0x1414b3475: imul r9, rsi
    r9 = t347;

    // 0x1414b3479: xor r9, r14
    r9 = t348;

    // 0x1414b348e: sete al
    rax = t349;

    // 0x1414b3491: and eax, edx
    rax = t350;

    // 0x1414b3493: mov rdi, rax
    rdi = v23634;

    // 0x1414b3499: mov rdx, r13
    rdx = v22963;

    // 0x1414b34ae: mov rdx, qword ptr [rbp - 0x80]
    rdx = v20716;

    // 0x1414b34e2: mov rbx, r8
    rbx = v22982;

    // 0x1414b34e5: mov r13, r9
    r13 = v23703;

    // 0x1414b34eb: mov rcx, qword ptr [rbp - 0x60]
    rcx = v21849;

    // 0x1414b3503: mov r8, rdi
    r8 = v23641;

    // 0x1414b3506: mov r9, rdi
    r9 = v23641;

    // 0x1414b350d: imul r8, rcx
    r8 = t351;

    // 0x1414b3518: mov rcx, r13
    rcx = v23725;

    // 0x1414b351b: sub rcx, r8
    rcx = t352;

    // 0x1414b351e: add rsi, rcx
    rsi = t353;

    // 0x1414b3521: mov rcx, rdx
    rcx = v23675;

    // 0x1414b3524: mov rdi, rdx
    rdi = v23675;

    // 0x1414b352b: or rcx, rax
    rcx = v23647;

    // 0x1414b3532: mov r10, rax
    r10 = v23647;

    // 0x1414b3544: sub r13, rsi
    r13 = v23725;

    // 0x1414b354e: add r13, qword ptr [r15 + rax]
    r13 = 0x3333115eb2b3c147;

    // 0x1414b355c: xor r12, rdx
    r12 = t354;

    // 0x1414b355f: imul r12, rdx
    r12 = t355;

    // 0x1414b3563: mov rcx, r12
    rcx = v23900;

    // 0x1414b3566: shr rcx, 0x3c
    rcx = t356;

    // 0x1414b356a: mov rsi, r12
    rsi = v23900;

    // 0x1414b356d: shr rsi, 0x20
    rsi = t357;

    // 0x1414b3571: shr rsi, cl
    rsi = t358;

    // 0x1414b3574: xor rsi, r12
    rsi = t359;

    // 0x1414b3577: imul rsi, rdx
    rsi = t360;

    // 0x1414b357b: xor rsi, qword ptr [rbp - 0x110]
    rsi = t361;

    // 0x1414b358c: add rax, rsi
    rax = t362;

    // 0x1414b3599: sete cl
    rcx = t363;

    // 0x1414b359c: mov rdx, qword ptr [rbp - 0x118]
    rdx = v22213;

    // 0x1414b35a3: and edx, ecx
    rdx = t364;

    // 0x1414b35a5: imul rdx, rax
    rdx = t365;

    // 0x1414b35a9: mov r8, rdx
    r8 = v23984;

    // 0x1414b35b6: mov rdx, r11
    rdx = v23563;

    // 0x1414b35b9: xor rdx, rax
    rdx = t366;

    // 0x1414b35bc: imul rdx, rax
    rdx = t367;

    // 0x1414b35c0: mov rcx, rdx
    rcx = v24001;

    // 0x1414b35c3: shr rcx, 0x3c
    rcx = t368;

    // 0x1414b35c7: mov rsi, rdx
    rsi = v24001;

    // 0x1414b35ca: shr rsi, 0x20
    rsi = t369;

    // 0x1414b35ce: shr rsi, cl
    rsi = t370;

    // 0x1414b35d1: xor rsi, rdx
    rsi = t371;

    // 0x1414b35d4: imul rsi, rax
    rsi = t372;

    // 0x1414b35d8: xor rsi, r14
    rsi = t373;

    // 0x1414b35e2: mov rcx, rsi
    rcx = v24041;

    // 0x1414b35e5: sub rcx, r8
    rcx = t374;

    // 0x1414b35f2: add rdx, rcx
    rdx = t375;

    // 0x1414b35f5: imul rdx, r9
    rdx = t376;

    // 0x1414b35f9: add rdx, r8
    rdx = t377;

    // 0x1414b3606: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v20555;

    // 0x1414b3614: mov rcx, rsi
    rcx = v24102;

    // 0x1414b361b: mov r8, rsi
    r8 = v24102;

    // 0x1414b363a: sub r9, rdx
    r9 = t378;

    // 0x1414b363d: imul r9, r10
    r9 = 0x0;

    // 0x1414b3641: sub r8, rdx
    r8 = t379;

    // 0x1414b3644: sub r8, r9
    r8 = v24163;

    // 0x1414b3651: add r11, r8
    r11 = t380;

    // 0x1414b3654: imul r11, rdi
    r11 = 0x0;

    // 0x1414b366a: sub r15, rax
    r15 = v24206;

    // 0x1414b366d: sub r15, rdx
    r15 = t381;

    // 0x1414b367a: mov r12, qword ptr [rbp - 0x30]
    r12 = v21078;

    // 0x1414b367e: mov r8, r12
    r8 = v24226;

    // 0x1414b3684: imul r8, rax
    r8 = 0xbde2bb4591ab522a;

    // 0x1414b3688: mov rcx, r8
    rcx = v24237;

    // 0x1414b368f: mov rsi, r8
    rsi = v24237;

    // 0x1414b36a0: xor rsi, qword ptr [rbp - 0xb0]
    rsi = 0xcf50ee2bdd305676;

    // 0x1414b36b0: mov r14, rbx
    r14 = v23721;

    // 0x1414b36b3: mov rax, qword ptr [rbp - 0x28]
    rax = v20330;

    // 0x1414b36b9: movzx ecx, cl
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t382;
    *(uint8_t*)0x7fff001fee4e = t383;
    *(uint8_t*)0x7fff001fee4d = t384;
    *(uint8_t*)0x7fff001fee4c = t385;
    *(uint8_t*)0x7fff001fee4b = t386;
    *(uint8_t*)0x7fff001fee4a = t387;
    *(uint8_t*)0x7fff001fee49 = t388;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t389;
    *(uint8_t*)0x7fff001fee76 = t390;
    *(uint8_t*)0x7fff001fee75 = t391;
    *(uint8_t*)0x7fff001fee74 = t392;
    *(uint8_t*)0x7fff001fee73 = t393;
    *(uint8_t*)0x7fff001fee72 = t394;
    *(uint8_t*)0x7fff001fee71 = t395;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t396;
    *(uint8_t*)0x7fff001fee96 = t397;
    *(uint8_t*)0x7fff001fee95 = t398;
    *(uint8_t*)0x7fff001fee94 = t399;
    *(uint8_t*)0x7fff001fee93 = t400;
    *(uint8_t*)0x7fff001fee92 = t401;
    *(uint8_t*)0x7fff001fee91 = t402;
    *(uint64_t*)0x7fff001fee90 = v2054;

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
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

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
    *(uint64_t*)0x7fff001fef00 = v2390;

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

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t438;
    *(uint8_t*)0x7fff001fef66 = t439;
    *(uint8_t*)0x7fff001fef65 = t440;
    *(uint8_t*)0x7fff001fef64 = t441;
    *(uint8_t*)0x7fff001fef63 = t442;
    *(uint8_t*)0x7fff001fef62 = t443;
    *(uint8_t*)0x7fff001fef61 = t444;
    *(uint64_t*)0x7fff001fef60 = v2057;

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

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t459;
    *(uint8_t*)0x7fff001fefb6 = t460;
    *(uint8_t*)0x7fff001fefb5 = t461;
    *(uint8_t*)0x7fff001fefb4 = t462;
    *(uint8_t*)0x7fff001fefb3 = t463;
    *(uint8_t*)0x7fff001fefb2 = t464;
    *(uint8_t*)0x7fff001fefb1 = t465;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403c4bda: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14019fc62: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14019fc73: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141ae119f: push rbp
    *(uint8_t*)0x7fff001fee37 = t438;
    *(uint8_t*)0x7fff001fee36 = t439;
    *(uint8_t*)0x7fff001fee35 = t440;
    *(uint8_t*)0x7fff001fee34 = t441;
    *(uint8_t*)0x7fff001fee33 = t442;
    *(uint8_t*)0x7fff001fee32 = t443;
    *(uint8_t*)0x7fff001fee31 = t444;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141ae11dc: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v2811;

    // 0x141ae11f5: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v2794;

    // 0x141ae1292: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v3030;

    // 0x141ae12df: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v3130;

    // 0x141ae12f9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae1311: cmp r13, rax
    *(bytes<0>*)<sym> = 0x87050ea14d5e24ce;

    // 0x141ae131a: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3201;

    // 0x141ae1328: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v3218;

    // 0x141ae133f: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t466;
    *(uint8_t*)0x7fff001fed0e = t467;
    *(uint8_t*)0x7fff001fed0d = t468;
    *(uint8_t*)0x7fff001fed0c = t469;
    *(uint8_t*)0x7fff001fed0b = t470;
    *(uint8_t*)0x7fff001fed0a = t471;
    *(uint8_t*)0x7fff001fed09 = t472;
    *(uint64_t*)0x7fff001fed08 = v3253;

    // 0x141ae134b: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t473;
    *(uint8_t*)0x7fff001fed06 = t474;
    *(uint8_t*)0x7fff001fed05 = t475;
    *(uint8_t*)0x7fff001fed04 = t476;
    *(uint8_t*)0x7fff001fed03 = t477;
    *(uint8_t*)0x7fff001fed02 = t478;
    *(uint8_t*)0x7fff001fed01 = t479;
    *(uint64_t*)0x7fff001fed00 = v3266;

    // 0x141ae1357: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3279;

    // 0x141ae1363: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = t480;
    *(uint8_t*)0x7fff001fedd6 = t481;
    *(uint8_t*)0x7fff001fedd5 = t482;
    *(uint8_t*)0x7fff001fedd4 = t483;
    *(uint8_t*)0x7fff001fedd3 = t484;
    *(uint8_t*)0x7fff001fedd2 = t485;
    *(uint8_t*)0x7fff001fedd1 = t486;
    *(uint64_t*)0x7fff001fedd0 = v3292;

    // 0x141ae136f: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t487;
    *(uint8_t*)0x7fff001fecfe = t488;
    *(uint8_t*)0x7fff001fecfd = t489;
    *(uint8_t*)0x7fff001fecfc = t490;
    *(uint8_t*)0x7fff001fecfb = t491;
    *(uint8_t*)0x7fff001fecfa = t492;
    *(uint8_t*)0x7fff001fecf9 = t493;
    *(uint64_t*)0x7fff001fecf8 = v3305;

    // 0x141ae137e: mov qword ptr [rbp - 0xc8], rdx
    *(uint64_t*)0x7fff001fed68 = v3318;

    // 0x141ae138d: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t494;
    *(uint8_t*)0x7fff001fecf6 = t495;
    *(uint8_t*)0x7fff001fecf5 = t496;
    *(uint8_t*)0x7fff001fecf4 = t497;
    *(uint8_t*)0x7fff001fecf3 = t498;
    *(uint8_t*)0x7fff001fecf2 = t499;
    *(uint8_t*)0x7fff001fecf1 = t500;
    *(uint64_t*)0x7fff001fecf0 = v3331;

    // 0x141ae139c: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t501;
    *(uint8_t*)0x7fff001fedae = t502;
    *(uint8_t*)0x7fff001fedad = t503;
    *(uint8_t*)0x7fff001fedac = t504;
    *(uint8_t*)0x7fff001fedab = t505;
    *(uint8_t*)0x7fff001fedaa = t506;
    *(uint8_t*)0x7fff001feda9 = t507;
    *(uint64_t*)0x7fff001feda8 = v3344;

    // 0x141ae13ab: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t508;
    *(uint8_t*)0x7fff001fee0e = t509;
    *(uint8_t*)0x7fff001fee0d = t510;
    *(uint8_t*)0x7fff001fee0c = t511;
    *(uint8_t*)0x7fff001fee0b = t512;
    *(uint8_t*)0x7fff001fee0a = t513;
    *(uint8_t*)0x7fff001fee09 = t514;
    *(uint64_t*)0x7fff001fee08 = v3357;

    // 0x141ae13af: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x141ae13be: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t515;
    *(uint8_t*)0x7fff001fecee = t516;
    *(uint8_t*)0x7fff001feced = t517;
    *(uint8_t*)0x7fff001fecec = t518;
    *(uint8_t*)0x7fff001feceb = t519;
    *(uint8_t*)0x7fff001fecea = t520;
    *(uint8_t*)0x7fff001fece9 = t521;
    *(uint64_t*)0x7fff001fece8 = v3381;

    // 0x141ae1460: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v3561;

    // 0x141ae14a9: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9695db179d4b0593;

    // 0x141ae14b0: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3663;

    // 0x141ae14c2: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3405;

    // 0x141ae14eb: mov qword ptr [rbp - 0x120], r9
    *(uint64_t*)0x7fff001fed10 = v3676;

    // 0x141ae14f2: mov qword ptr [rbp - 0x118], r10
    *(uint64_t*)0x7fff001fed18 = v3579;

    // 0x141ae14fc: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3510;

    // 0x141ae1512: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v3796;

    // 0x141ae1519: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3814;

    // 0x141ae1523: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3533;

    // 0x141ae152f: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v3827;

    // 0x141ae1543: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3864;

    // 0x141ae1573: mov qword ptr [rbp - 0x30], r13
    *(uint64_t*)0x7fff001fee00 = v2796;

    // 0x141ae15ca: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4030;

    // 0x141ae15ce: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v2792;

    // 0x141ae15d5: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4060;

    // 0x141ae15fb: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4118;

    // 0x141ae1616: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141ae1620: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x2;

    // 0x141ae1744: cmp r11d, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141ae174a: cmp r13d, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141ae1755: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae176e: cmp esi, ecx
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141ae1796: cmp r10d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae179e: cmp edx, 1
    *(bytes<0>*)<sym> = 0xfffffffe;

    // 0x141ae17a8: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae18bb: mov dword ptr [rbp - 0xd4], r14d
    *(uint32_t*)0x7fff001fed5c = 0x0;

    // 0x141ae1924: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fed40 = v5234;

    // 0x141ae1960: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v5304;

    // 0x141ae1967: mov qword ptr [rbp - 0x50], r11
    *(uint64_t*)0x7fff001fede0 = v5322;

    // 0x141ae19a1: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v5379;

    // 0x141ae19ab: mov qword ptr [rdx + rcx], rax
    *(uint64_t*)0x7fff001ff038 = v5399;

    // 0x141ae19e1: mov qword ptr [rcx + rdx], rdi
    *(uint8_t*)0x7fff001ff037 = t522;
    *(uint8_t*)0x7fff001ff036 = t523;
    *(uint8_t*)0x7fff001ff035 = t524;
    *(uint8_t*)0x7fff001ff034 = t525;
    *(uint8_t*)0x7fff001ff033 = t526;
    *(uint8_t*)0x7fff001ff032 = t527;
    *(uint8_t*)0x7fff001ff031 = t528;
    *(uint64_t*)0x7fff001ff030 = v5471;

    // 0x141ae1a16: mov qword ptr [rcx + rdx], rax
    *(uint64_t*)0x7fff001ff028 = v5399;

    // 0x141ae1b2c: mov qword ptr [rbp - 0x68], r11
    *(uint64_t*)0x7fff001fedc8 = v5340;

    // 0x141ae1b44: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5877;

    // 0x141ae1b64: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v5913;

    // 0x141ae1b78: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t529;
    *(uint8_t*)0x7fff001fee16 = t530;
    *(uint8_t*)0x7fff001fee15 = t531;
    *(uint8_t*)0x7fff001fee14 = t532;
    *(uint8_t*)0x7fff001fee13 = t533;
    *(uint8_t*)0x7fff001fee12 = t534;
    *(uint8_t*)0x7fff001fee11 = t535;
    *(uint64_t*)0x7fff001fee10 = v5936;

    // 0x141ae1bb2: test r9d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae1c02: cmp r12d, eax
    *(bytes<0>*)<sym> = 0xfffffc00;

    // 0x141ae1c1d: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0xfffd0000;

    // 0x141ae1c23: test r14d, 0x1fffffff
    *(bytes<0>*)<sym> = 0x30000;

    // 0x141ae1cb5: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae1cb8: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5579;

    // 0x141ae1cbc: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v6311;

    // 0x141ae1cc0: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v6381;

    // 0x141ae1cc4: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v6367;

    // 0x141ae1e81: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae1e88: mov qword ptr [rbp - 8], r8
    *(uint64_t*)0x7fff001fee28 = v6575;

    // 0x141ae1e9a: mov qword ptr [rbp - 0x20], rbx
    *(uint64_t*)0x7fff001fee10 = v6435;

    // 0x141ae1ec3: mov qword ptr [rbp - 0x108], rdx
    *(uint64_t*)0x7fff001fed28 = v6540;

    // 0x141ae1ed9: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae1ee0: mov dword ptr [rbp - 0xd0], r8d
    *(uint32_t*)0x7fff001fed60 = 0x1;

    // 0x141ae1f25: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae1f2b: mov dword ptr [rbp - 0xcc], edx
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x141ae1fb8: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6936;

    // 0x141ae2047: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v7085;

    // 0x141ae2137: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v7351;

    // 0x141ae2140: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v7366;

    // 0x141ae218b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xb066287bf69d2cbe;

    // 0x141ae21b9: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v7514;

    // 0x141ae21cb: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v7543;

    // 0x141ae22e8: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7858;

    // 0x141ae2339: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v7956;

    // 0x141ae234f: mov qword ptr [r15 + rcx], rbx
    *(uint64_t*)0x7fff001ff008 = v7971;

    // 0x141ae2360: mov qword ptr [rbp - 0x70], r14
    *(uint8_t*)0x7fff001fedc7 = t536;
    *(uint8_t*)0x7fff001fedc6 = t537;
    *(uint8_t*)0x7fff001fedc5 = t538;
    *(uint8_t*)0x7fff001fedc4 = t539;
    *(uint8_t*)0x7fff001fedc3 = t540;
    *(uint8_t*)0x7fff001fedc2 = t541;
    *(uint8_t*)0x7fff001fedc1 = t542;
    *(uint64_t*)0x7fff001fedc0 = v7997;

    // 0x141ae23b7: mov qword ptr [rbp - 8], rbx
    *(uint64_t*)0x7fff001fee28 = v8101;

    // 0x141ae23df: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v8151;

    // 0x141ae2434: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8300;

    // 0x141ae247f: and r9d, 0xd8f88
    *(bytes<0>*)<sym> = t543;

    // 0x141ae2489: cmp rax, rdi
    *(bytes<0>*)<sym> = t544;

    // 0x141ae2490: or r11d, r9d
    *(bytes<0>*)<sym> = t545;

    // 0x141ae2493: cmp rdi, r8
    *(bytes<0>*)<sym> = t546;

    // 0x141ae2496: adc edx, 0
    *(bytes<0>*)<sym> = t547;

    // 0x141ae2499: sub edx, r11d
    *(bytes<0>*)<sym> = t548;

    // 0x141ae249c: add edx, 0x6c7c4
    *(bytes<0>*)<sym> = t549;

    // 0x141ae25ff: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v8660;

    // 0x141ae2634: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v8826;

    // 0x141ae266e: mov qword ptr [r13], rax
    *(uint64_t*)0x7fff001fee40 = v9036;

    // 0x141ae2672: mov qword ptr [r13 + 8], r10
    *(uint8_t*)0x7fff001fee4f = t550;
    *(uint8_t*)0x7fff001fee4e = t551;
    *(uint8_t*)0x7fff001fee4d = t552;
    *(uint8_t*)0x7fff001fee4c = t553;
    *(uint8_t*)0x7fff001fee4b = t554;
    *(uint8_t*)0x7fff001fee4a = t555;
    *(uint8_t*)0x7fff001fee49 = t556;
    *(uint64_t*)0x7fff001fee48 = v8601;

    // 0x141ae2676: mov qword ptr [r13 + 0x30], r8
    *(uint64_t*)0x7fff001fee70 = v8745;

    // 0x141ae2680: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9073;

    // 0x141ae2689: mov qword ptr [r13 + 0x50], rbx
    *(uint8_t*)0x7fff001fee97 = t557;
    *(uint8_t*)0x7fff001fee96 = t558;
    *(uint8_t*)0x7fff001fee95 = t559;
    *(uint8_t*)0x7fff001fee94 = t560;
    *(uint8_t*)0x7fff001fee93 = t561;
    *(uint8_t*)0x7fff001fee92 = t562;
    *(uint8_t*)0x7fff001fee91 = t563;
    *(uint64_t*)0x7fff001fee90 = v8788;

    // 0x141ae2693: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v9109;

    // 0x141ae2697: mov qword ptr [r13 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t564;
    *(uint8_t*)0x7fff001feece = t565;
    *(uint8_t*)0x7fff001feecd = t566;
    *(uint8_t*)0x7fff001feecc = t567;
    *(uint8_t*)0x7fff001feecb = t568;
    *(uint8_t*)0x7fff001feeca = t569;
    *(uint8_t*)0x7fff001feec9 = t570;
    *(uint64_t*)0x7fff001feec8 = v8856;

    // 0x141ae26a5: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v9007;

    // 0x141ae26af: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v9092;

    // 0x141ae26b9: mov qword ptr [r13 + 0xe8], rdx
    *(uint64_t*)0x7fff001fef28 = v8997;

    // 0x141ae26d6: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae26d9: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v9200;

    // 0x141ae2848: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v9246;

    // 0x141ae286f: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9303;

    // 0x141ae28ce: test rdi, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141ae2ab9: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v9625;

    // 0x141ae2b0c: mov qword ptr [r13 + 0x170], rdx
    *(uint64_t*)0x7fff001fefb0 = v9736;

    // 0x141ae2b7b: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9865;

    // 0x140001150: push r15
    *(uint8_t*)0x7fff001feff7 = t571;
    *(uint8_t*)0x7fff001feff6 = t572;
    *(uint8_t*)0x7fff001feff5 = t573;
    *(uint8_t*)0x7fff001feff4 = t574;
    *(uint8_t*)0x7fff001feff3 = t575;
    *(uint8_t*)0x7fff001feff2 = t576;
    *(uint8_t*)0x7fff001feff1 = t577;
    *(uint64_t*)0x7fff001feff0 = v10124;

    // 0x140001152: push r14
    *(uint8_t*)0x7fff001fefef = t578;
    *(uint8_t*)0x7fff001fefee = t579;
    *(uint8_t*)0x7fff001fefed = t580;
    *(uint8_t*)0x7fff001fefec = t581;
    *(uint8_t*)0x7fff001fefeb = t582;
    *(uint8_t*)0x7fff001fefea = t583;
    *(uint8_t*)0x7fff001fefe9 = t584;
    *(uint64_t*)0x7fff001fefe8 = v10100;

    // 0x140001154: push rsi
    *(uint8_t*)0x7fff001fefe7 = t585;
    *(uint8_t*)0x7fff001fefe6 = t586;
    *(uint8_t*)0x7fff001fefe5 = t587;
    *(uint8_t*)0x7fff001fefe4 = t588;
    *(uint8_t*)0x7fff001fefe3 = t589;
    *(uint8_t*)0x7fff001fefe2 = t590;
    *(uint8_t*)0x7fff001fefe1 = t591;
    *(uint64_t*)0x7fff001fefe0 = v10108;

    // 0x140001155: push rdi
    *(uint8_t*)0x7fff001fefdf = t592;
    *(uint8_t*)0x7fff001fefde = t593;
    *(uint8_t*)0x7fff001fefdd = t594;
    *(uint8_t*)0x7fff001fefdc = t595;
    *(uint8_t*)0x7fff001fefdb = t596;
    *(uint8_t*)0x7fff001fefda = t597;
    *(uint8_t*)0x7fff001fefd9 = t598;
    *(uint64_t*)0x7fff001fefd8 = v10140;

    // 0x140001156: push rbx
    *(uint8_t*)0x7fff001fefd7 = t599;
    *(uint8_t*)0x7fff001fefd6 = t600;
    *(uint8_t*)0x7fff001fefd5 = t601;
    *(uint8_t*)0x7fff001fefd4 = t602;
    *(uint8_t*)0x7fff001fefd3 = t603;
    *(uint8_t*)0x7fff001fefd2 = t604;
    *(uint8_t*)0x7fff001fefd1 = t605;
    *(uint64_t*)0x7fff001fefd0 = v10138;

    // 0x1400010a0: push r14
    *(uint64_t*)0x7fff001fefa0 = v10236;

    // 0x1400010a2: push rsi
    *(uint8_t*)0x7fff001fef9f = t606;
    *(uint8_t*)0x7fff001fef9e = t607;
    *(uint8_t*)0x7fff001fef9d = t608;
    *(uint8_t*)0x7fff001fef9c = t609;
    *(uint8_t*)0x7fff001fef9b = t610;
    *(uint8_t*)0x7fff001fef9a = t611;
    *(uint8_t*)0x7fff001fef99 = t612;
    *(uint64_t*)0x7fff001fef98 = v10242;

    // 0x1400010a3: push rdi
    *(uint8_t*)0x7fff001fef97 = t613;
    *(uint8_t*)0x7fff001fef96 = t614;
    *(uint8_t*)0x7fff001fef95 = t615;
    *(uint8_t*)0x7fff001fef94 = t616;
    *(uint8_t*)0x7fff001fef93 = t617;
    *(uint8_t*)0x7fff001fef92 = t618;
    *(uint8_t*)0x7fff001fef91 = t619;
    *(uint64_t*)0x7fff001fef90 = v10238;

    // 0x1400010a4: push rbp
    *(uint8_t*)0x7fff001fef8f = t620;
    *(uint8_t*)0x7fff001fef8e = t621;
    *(uint8_t*)0x7fff001fef8d = t622;
    *(uint8_t*)0x7fff001fef8c = t623;
    *(uint8_t*)0x7fff001fef8b = t624;
    *(uint8_t*)0x7fff001fef8a = t625;
    *(uint8_t*)0x7fff001fef89 = t626;
    *(uint64_t*)0x7fff001fef88 = v10130;

    // 0x1400010a5: push rbx
    *(uint64_t*)0x7fff001fef80 = v10244;

    // 0x1400010aa: test rcx, rcx
    *(bytes<0>*)<sym> = v10088;

    // 0x140001189: test eax, eax
    *(bytes<0>*)<sym> = 0x80005;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t627;
    *(uint8_t*)0x7fff001fee4e = t628;
    *(uint8_t*)0x7fff001fee4d = t629;
    *(uint8_t*)0x7fff001fee4c = t630;
    *(uint8_t*)0x7fff001fee4b = t631;
    *(uint8_t*)0x7fff001fee4a = t632;
    *(uint8_t*)0x7fff001fee49 = t633;
    *(uint64_t*)0x7fff001fee48 = v10088;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint64_t*)0x7fff001fee70 = v10250;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee88 = v10098;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t634;
    *(uint8_t*)0x7fff001fee96 = t635;
    *(uint8_t*)0x7fff001fee95 = t636;
    *(uint8_t*)0x7fff001fee94 = t637;
    *(uint8_t*)0x7fff001fee93 = t638;
    *(uint8_t*)0x7fff001fee92 = t639;
    *(uint8_t*)0x7fff001fee91 = t640;
    *(uint64_t*)0x7fff001fee90 = v10392;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t641;
    *(uint8_t*)0x7fff001feece = t642;
    *(uint8_t*)0x7fff001feecd = t643;
    *(uint8_t*)0x7fff001feecc = t644;
    *(uint8_t*)0x7fff001feecb = t645;
    *(uint8_t*)0x7fff001feeca = t646;
    *(uint8_t*)0x7fff001feec9 = t647;
    *(uint64_t*)0x7fff001feec8 = v10389;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v10340;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v10607;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v10621;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v10655;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v10668;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v10383;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v10730;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint64_t*)0x7fff001fef28 = v10246;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v10746;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t655;
    *(uint8_t*)0x7fff001fef3e = t656;
    *(uint8_t*)0x7fff001fef3d = t657;
    *(uint8_t*)0x7fff001fef3c = t658;
    *(uint8_t*)0x7fff001fef3b = t659;
    *(uint8_t*)0x7fff001fef3a = t660;
    *(uint8_t*)0x7fff001fef39 = t661;
    *(uint64_t*)0x7fff001fef38 = v10122;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t662;
    *(uint8_t*)0x7fff001fef46 = t663;
    *(uint8_t*)0x7fff001fef45 = t664;
    *(uint8_t*)0x7fff001fef44 = t665;
    *(uint8_t*)0x7fff001fef43 = t666;
    *(uint8_t*)0x7fff001fef42 = t667;
    *(uint8_t*)0x7fff001fef41 = t668;
    *(uint64_t*)0x7fff001fef40 = v10395;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = v10126;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t669;
    *(uint8_t*)0x7fff001fef66 = t670;
    *(uint8_t*)0x7fff001fef65 = t671;
    *(uint8_t*)0x7fff001fef64 = t672;
    *(uint8_t*)0x7fff001fef63 = t673;
    *(uint8_t*)0x7fff001fef62 = t674;
    *(uint8_t*)0x7fff001fef61 = t675;
    *(uint64_t*)0x7fff001fef60 = v10353;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = v10132;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t676;
    *(uint8_t*)0x7fff001fef96 = t677;
    *(uint8_t*)0x7fff001fef95 = t678;
    *(uint8_t*)0x7fff001fef94 = t679;
    *(uint8_t*)0x7fff001fef93 = t680;
    *(uint8_t*)0x7fff001fef92 = t681;
    *(uint8_t*)0x7fff001fef91 = t682;
    *(uint64_t*)0x7fff001fef90 = v10743;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t683;
    *(uint8_t*)0x7fff001fef9e = t684;
    *(uint8_t*)0x7fff001fef9d = t685;
    *(uint8_t*)0x7fff001fef9c = t686;
    *(uint8_t*)0x7fff001fef9b = t687;
    *(uint8_t*)0x7fff001fef9a = t688;
    *(uint8_t*)0x7fff001fef99 = t689;
    *(uint64_t*)0x7fff001fef98 = v10386;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefb0 = v10248;

    // 0x1404098df: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v11017;

    // 0x140045d53: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v11050;

    // 0x140045d64: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v11071;

    // 0x1414d99a3: push rbp
    *(uint8_t*)0x7fff001fee37 = t669;
    *(uint8_t*)0x7fff001fee36 = t670;
    *(uint8_t*)0x7fff001fee35 = t671;
    *(uint8_t*)0x7fff001fee34 = t672;
    *(uint8_t*)0x7fff001fee33 = t673;
    *(uint8_t*)0x7fff001fee32 = t674;
    *(uint8_t*)0x7fff001fee31 = t675;
    *(uint64_t*)0x7fff001fee30 = v10353;

    // 0x1414d99b2: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v11132;

    // 0x1414d99be: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v11145;

    // 0x1414d99ca: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v11158;

    // 0x1414d99d6: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t690;
    *(uint8_t*)0x7fff001fee0e = t691;
    *(uint8_t*)0x7fff001fee0d = t692;
    *(uint8_t*)0x7fff001fee0c = t693;
    *(uint8_t*)0x7fff001fee0b = t694;
    *(uint8_t*)0x7fff001fee0a = t695;
    *(uint8_t*)0x7fff001fee09 = t696;
    *(uint64_t*)0x7fff001fee08 = v11171;

    // 0x1414d99fc: cmp r10, rax
    *(bytes<0>*)<sym> = 0xdcb79bfd7d5de90c;

    // 0x1414d9a30: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t697;
    *(uint8_t*)0x7fff001fed26 = t698;
    *(uint8_t*)0x7fff001fed25 = t699;
    *(uint8_t*)0x7fff001fed24 = t700;
    *(uint8_t*)0x7fff001fed23 = t701;
    *(uint8_t*)0x7fff001fed22 = t702;
    *(uint8_t*)0x7fff001fed21 = t703;
    *(uint64_t*)0x7fff001fed20 = v11246;

    // 0x1414d9a3e: mov qword ptr [rbp - 0xc8], r8
    *(uint64_t*)0x7fff001fed68 = v11214;

    // 0x1414d9a65: mov qword ptr [rbp - 0x1b0], rsi
    *(uint64_t*)0x7fff001fec80 = v11309;

    // 0x1414d9a74: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v11322;

    // 0x1414d9a83: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = t704;
    *(uint8_t*)0x7fff001fed16 = t705;
    *(uint8_t*)0x7fff001fed15 = t706;
    *(uint8_t*)0x7fff001fed14 = t707;
    *(uint8_t*)0x7fff001fed13 = t708;
    *(uint8_t*)0x7fff001fed12 = t709;
    *(uint8_t*)0x7fff001fed11 = t710;
    *(uint64_t*)0x7fff001fed10 = v11335;

    // 0x1414d9a92: mov qword ptr [rbp - 0xf0], rsi
    *(uint8_t*)0x7fff001fed47 = t711;
    *(uint8_t*)0x7fff001fed46 = t712;
    *(uint8_t*)0x7fff001fed45 = t713;
    *(uint8_t*)0x7fff001fed44 = t714;
    *(uint8_t*)0x7fff001fed43 = t715;
    *(uint8_t*)0x7fff001fed42 = t716;
    *(uint8_t*)0x7fff001fed41 = t717;
    *(uint64_t*)0x7fff001fed40 = v11348;

    // 0x1414d9aa1: mov qword ptr [rbp - 0x1e0], rsi
    *(uint64_t*)0x7fff001fec50 = v11361;

    // 0x1414d9ab0: mov qword ptr [rbp - 0x1d8], rsi
    *(uint64_t*)0x7fff001fec58 = v11374;

    // 0x1414d9abf: mov qword ptr [rbp - 0x1e8], rsi
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint64_t*)0x7fff001fec48 = v11387;

    // 0x1414d9ae3: mov qword ptr [rbp - 0xd8], rdi
    *(uint64_t*)0x7fff001fed58 = v11307;

    // 0x1414d9aed: mov qword ptr [rbp - 0x1d0], rdx
    *(uint64_t*)0x7fff001fec60 = v11426;

    // 0x1414d9b01: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v11447;

    // 0x1414d9b5a: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v11538;

    // 0x1414d9b8c: mov qword ptr [rbp - 0x1b8], r12
    *(uint64_t*)0x7fff001fec78 = v11013;

    // 0x1414d9bdd: mov qword ptr [rbp - 0x188], r14
    *(uint64_t*)0x7fff001feca8 = v11475;

    // 0x1414d9be7: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t718;
    *(uint8_t*)0x7fff001fecb6 = t719;
    *(uint8_t*)0x7fff001fecb5 = t720;
    *(uint8_t*)0x7fff001fecb4 = t721;
    *(uint8_t*)0x7fff001fecb3 = t722;
    *(uint8_t*)0x7fff001fecb2 = t723;
    *(uint8_t*)0x7fff001fecb1 = t724;
    *(uint64_t*)0x7fff001fecb0 = v11710;

    // 0x1414d9bf1: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = t725;
    *(uint8_t*)0x7fff001fec8e = t726;
    *(uint8_t*)0x7fff001fec8d = t727;
    *(uint8_t*)0x7fff001fec8c = t728;
    *(uint8_t*)0x7fff001fec8b = t729;
    *(uint8_t*)0x7fff001fec8a = t730;
    *(uint8_t*)0x7fff001fec89 = t731;
    *(uint64_t*)0x7fff001fec88 = v11729;

    // 0x1414d9c0d: mov qword ptr [rbp - 0x118], rcx
    *(uint64_t*)0x7fff001fed18 = v11771;

    // 0x1414d9c21: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v11578;

    // 0x1414d9c47: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v11644;

    // 0x1414d9c5e: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v11880;

    // 0x1414d9ca7: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6221c6729570ab63;

    // 0x1414d9cae: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v11984;

    // 0x1414d9cf3: mov qword ptr [rbp - 0x1a0], r9
    *(uint64_t*)0x7fff001fec90 = v12054;

    // 0x1414d9d09: mov qword ptr [rbp - 0x1c0], r8
    *(uint64_t*)0x7fff001fec70 = v12081;

    // 0x1414d9d14: mov qword ptr [rbp - 0x1c8], rdi
    *(uint64_t*)0x7fff001fec68 = v12100;

    // 0x1414d9dd8: mov qword ptr [rbp - 0x190], rsi
    *(uint64_t*)0x7fff001feca0 = v12364;

    // 0x1414d9dec: mov qword ptr [rbp - 0x198], rcx
    *(uint64_t*)0x7fff001fec98 = v12384;

    // 0x1414d9dfa: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v12012;

    // 0x1414d9e01: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v12028;

    // 0x1414d9e0b: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v12046;

    // 0x1414d9e46: mov dword ptr [rcx + rsi], eax
    *(uint32_t*)0x7fff001fecf0 = 0x253b6b2a;

    // 0x1414d9e53: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5813a817a279bca3;

    // 0x1414d9e66: cmp r10, rax
    *(bytes<0>*)<sym> = 0x5813a817a279bca4;

    // 0x1414d9f88: cmp r15, rsi
    *(bytes<0>*)<sym> = 0x72d654854b5302fe;

    // 0x1414d9fb2: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v12935;

    // 0x1414d9fd1: mov qword ptr [rbp - 0xa0], rdi
    *(uint64_t*)0x7fff001fed90 = v12976;

    // 0x1414da055: mov dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1414da065: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v13060;

    // 0x1414da08e: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v13109;

    // 0x1414da0a4: mov dword ptr [rbp - 0x44], ecx
    *(uint32_t*)0x7fff001fedec = 0x0;

    // 0x1414da0eb: mov dword ptr [rbp - 0xe8], ebx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x1414da163: cmp sil, r11b
    *(bytes<0>*)<sym> = 0xff;

    // 0x1414da16e: cmp r11b, r9b
    *(bytes<0>*)<sym> = 0x1;

    // 0x1414da1f9: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v13650;

    // 0x1414da204: mov qword ptr [rbp - 0x178], rcx
    *(uint64_t*)0x7fff001fecb8 = v13669;

    // 0x1414da250: mov qword ptr [rsi + rdx], rdi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x1;
    *(uint8_t*)0x7fff001fec33 = 0x40;
    *(uint8_t*)0x7fff001fec32 = 0x6;
    *(uint8_t*)0x7fff001fec31 = 0x58;
    *(uint64_t*)0x7fff001fec30 = v13750;

    // 0x1414da27a: mov qword ptr [rbp - 0x90], r15
    *(uint64_t*)0x7fff001feda0 = v13374;

    // 0x1414da2bd: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v13883;

    // 0x1414da2c4: mov qword ptr [rdi + r11], rcx
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint64_t*)0x7fff001ff038 = v13883;

    // 0x1414da302: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v13849;

    // 0x1414da314: mov qword ptr [rdi + r11], rdx
    *(uint8_t*)0x7fff001ff037 = t732;
    *(uint8_t*)0x7fff001ff036 = t733;
    *(uint8_t*)0x7fff001ff035 = t734;
    *(uint8_t*)0x7fff001ff034 = t735;
    *(uint8_t*)0x7fff001ff033 = t736;
    *(uint8_t*)0x7fff001ff032 = t737;
    *(uint8_t*)0x7fff001ff031 = t738;
    *(uint64_t*)0x7fff001ff030 = v13991;

    // 0x1414da3ad: mov qword ptr [rbp - 0x168], rcx
    *(uint64_t*)0x7fff001fecc8 = v14152;

    // 0x1414da3c1: mov qword ptr [rbp - 0xb8], r12
    *(uint64_t*)0x7fff001fed78 = v13434;

    // 0x1414da3dd: mov qword ptr [rbp - 0xf8], rax
    *(uint64_t*)0x7fff001fed38 = v14209;

    // 0x1414da3e7: mov qword ptr [r9 + rsi], rdi
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v14228;

    // 0x1414da4e1: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v14510;

    // 0x1414da550: mov qword ptr [rbp - 0x80], r14
    *(uint64_t*)0x7fff001fedb0 = v14651;

    // 0x1414da566: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v14686;

    // 0x1414da5a5: mov qword ptr [rbp - 0x30], r10
    *(uint64_t*)0x7fff001fee00 = v11184;

    // 0x1414da601: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v14863;

    // 0x1414da6ae: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v15060;

    // 0x1414da6ba: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v15077;

    // 0x1414da6e9: cmp rax, rcx
    *(bytes<0>*)<sym> = t739;

    // 0x1414da732: cmp r11, rax
    *(bytes<0>*)<sym> = t740;

    // 0x1414da738: mov eax, ecx
    *(bytes<0>*)<sym> = t741;

    // 0x1414da73a: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = t741;

    // 0x1414da781: cmp r12, rax
    *(bytes<0>*)<sym> = t742;

    // 0x1414da787: mov r15d, ecx
    *(bytes<0>*)<sym> = t743;

    // 0x1414da78a: mov dword ptr [rbp - 0xe4], ecx
    *(uint8_t*)0x7fff001fed4c = t744;
    *(uint32_t*)0x7fff001fed4c = t743;

    // 0x1414da7d2: movzx eax, r11b
    *(bytes<0>*)<sym> = t745;
    *(bytes<0>*)<sym> = t746;

    // 0x1414da7d6: and eax, r15d
    *(bytes<0>*)<sym> = t747;

    // 0x1414da7d9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t748;
    *(uint8_t*)0x7fff001fedce = t749;
    *(uint8_t*)0x7fff001fedcd = t750;
    *(uint8_t*)0x7fff001fedcc = t751;
    *(uint8_t*)0x7fff001fedcb = t752;
    *(uint8_t*)0x7fff001fedca = t753;
    *(uint8_t*)0x7fff001fedc9 = t754;
    *(uint64_t*)0x7fff001fedc8 = v15423;

    // 0x1414da84d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v15561;

    // 0x1414da86f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xd20d7698b48a4ff2;

    // 0x1414da8a5: movdqu xmmword ptr [r9 + rcx], xmm0
    *(uint128_t*)0x7fff001fecf0 = 0x90297c4ddc48e8da;

    // 0x1414da8c1: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x5780ee556a79b9a0;

    // 0x1414da8ca: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v15714;

    // 0x1414da8fe: mov dword ptr [r15 + rcx], r10d
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x1;
    *(uint32_t*)0x7fff001ff020 = 0x1;

    // 0x1414da90d: mov qword ptr [r13 + rcx], r10
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x11;
    *(uint64_t*)0x7fff001ff008 = v15782;

    // 0x1414da930: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x748f1161c02d8331;

    // 0x1414da939: mov dword ptr [rbp - 0x78], esi
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1414da968: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0xe2;
    *(uint8_t*)0x7fff001fedae = 0x6b;
    *(uint8_t*)0x7fff001fedad = 0x8c;
    *(uint8_t*)0x7fff001fedac = 0x2f;
    *(uint64_t*)0x7fff001feda8 = v15906;

    // 0x1414da98a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v15954;

    // 0x1414daa16: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v16111;

    // 0x1414daa30: mov qword ptr [rbp - 0x158], rsi
    *(uint64_t*)0x7fff001fecd8 = v16144;

    // 0x1414daa3c: mov dword ptr [rbp - 0xe0], ecx
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x1414daa80: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v16240;

    // 0x1414daa8d: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v16258;

    // 0x1414daada: mov qword ptr [rbp - 0x148], r9
    *(uint64_t*)0x7fff001fece8 = v16356;

    // 0x1414daae6: mov dword ptr [rbp - 0xdc], ecx
    *(uint32_t*)0x7fff001fed54 = 0x0;

    // 0x1414dab1b: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v16436;

    // 0x1414dab88: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v16582;

    // 0x1414dabc3: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v16676;

    // 0x1414dabce: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t755;
    *(uint8_t*)0x7fff001fee26 = t756;
    *(uint8_t*)0x7fff001fee25 = t757;
    *(uint8_t*)0x7fff001fee24 = t758;
    *(uint8_t*)0x7fff001fee23 = t759;
    *(uint8_t*)0x7fff001fee22 = t760;
    *(uint8_t*)0x7fff001fee21 = t761;
    *(uint64_t*)0x7fff001fee20 = v16698;

    // 0x1414dabdd: mov qword ptr [rbp - 0xd0], rdx
    *(uint64_t*)0x7fff001fed60 = v16719;

    // 0x1414dabeb: mov eax, r11d
    *(bytes<0>*)<sym> = t762;

    // 0x1414dabee: and eax, 0x1346c551
    *(bytes<0>*)<sym> = t763;

    // 0x1414dac19: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t764;
    *(uint8_t*)0x7fff001fedd6 = t765;
    *(uint8_t*)0x7fff001fedd5 = t766;
    *(uint8_t*)0x7fff001fedd4 = t767;
    *(uint8_t*)0x7fff001fedd3 = t768;
    *(uint8_t*)0x7fff001fedd2 = t769;
    *(uint8_t*)0x7fff001fedd1 = t770;
    *(uint64_t*)0x7fff001fedd0 = v16783;

    // 0x1414dac73: and ebx, 0xd8f8881
    *(bytes<0>*)<sym> = t771;

    // 0x1414dac79: cmp rdi, r8
    *(bytes<0>*)<sym> = t772;

    // 0x1414dac7c: adc r14d, 0
    *(bytes<0>*)<sym> = t773;

    // 0x1414dac83: cmp rdi, rsi
    *(bytes<0>*)<sym> = t774;

    // 0x1414dac86: sbb r14d, ebx
    *(bytes<0>*)<sym> = t775;

    // 0x1414dac89: add r14d, 0x6c7c440
    *(bytes<0>*)<sym> = t776;

    // 0x1414dacaf: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v16978;

    // 0x1414dad67: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t777;
    *(uint8_t*)0x7fff001fed86 = t778;
    *(uint8_t*)0x7fff001fed85 = t779;
    *(uint8_t*)0x7fff001fed84 = t780;
    *(uint8_t*)0x7fff001fed83 = t781;
    *(uint8_t*)0x7fff001fed82 = t782;
    *(uint8_t*)0x7fff001fed81 = t783;
    *(uint64_t*)0x7fff001fed80 = v17217;

    // 0x1414dadf8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v17391;

    // 0x1414daf5c: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t784;
    *(uint8_t*)0x7fff001fee46 = t785;
    *(uint8_t*)0x7fff001fee45 = t786;
    *(uint8_t*)0x7fff001fee44 = t787;
    *(uint8_t*)0x7fff001fee43 = t788;
    *(uint8_t*)0x7fff001fee42 = t789;
    *(uint8_t*)0x7fff001fee41 = t790;
    *(uint64_t*)0x7fff001fee40 = v17796;

    // 0x1414daf60: mov qword ptr [r12 + 8], r15
    *(uint8_t*)0x7fff001fee4f = t791;
    *(uint8_t*)0x7fff001fee4e = t792;
    *(uint8_t*)0x7fff001fee4d = t793;
    *(uint8_t*)0x7fff001fee4c = t794;
    *(uint8_t*)0x7fff001fee4b = t795;
    *(uint8_t*)0x7fff001fee4a = t796;
    *(uint8_t*)0x7fff001fee49 = t797;
    *(uint64_t*)0x7fff001fee48 = v17061;

    // 0x1414daf6c: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t798;
    *(uint8_t*)0x7fff001fee76 = t799;
    *(uint8_t*)0x7fff001fee75 = t800;
    *(uint8_t*)0x7fff001fee74 = t801;
    *(uint8_t*)0x7fff001fee73 = t802;
    *(uint8_t*)0x7fff001fee72 = t803;
    *(uint8_t*)0x7fff001fee71 = t804;
    *(uint64_t*)0x7fff001fee70 = v17820;

    // 0x1414daf71: mov qword ptr [r12 + 0x48], r10
    *(uint8_t*)0x7fff001fee8f = t805;
    *(uint8_t*)0x7fff001fee8e = t806;
    *(uint8_t*)0x7fff001fee8d = t807;
    *(uint8_t*)0x7fff001fee8c = t808;
    *(uint8_t*)0x7fff001fee8b = t809;
    *(uint8_t*)0x7fff001fee8a = t810;
    *(uint8_t*)0x7fff001fee89 = t811;
    *(uint64_t*)0x7fff001fee88 = v17779;

    // 0x1414daf76: mov qword ptr [r12 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t812;
    *(uint8_t*)0x7fff001fee96 = t813;
    *(uint8_t*)0x7fff001fee95 = t814;
    *(uint8_t*)0x7fff001fee94 = t815;
    *(uint8_t*)0x7fff001fee93 = t816;
    *(uint8_t*)0x7fff001fee92 = t817;
    *(uint8_t*)0x7fff001fee91 = t818;
    *(uint64_t*)0x7fff001fee90 = v17430;

    // 0x1414daf7b: mov qword ptr [r12 + 0x88], r14
    *(uint8_t*)0x7fff001feecf = t819;
    *(uint8_t*)0x7fff001feece = t820;
    *(uint8_t*)0x7fff001feecd = t821;
    *(uint8_t*)0x7fff001feecc = t822;
    *(uint8_t*)0x7fff001feecb = t823;
    *(uint8_t*)0x7fff001feeca = t824;
    *(uint8_t*)0x7fff001feec9 = t825;
    *(uint64_t*)0x7fff001feec8 = v17454;

    // 0x1414daf83: mov qword ptr [r12 + 0xe8], rdx
    *(uint64_t*)0x7fff001fef28 = v17545;

    // 0x1414daf8b: mov qword ptr [r12 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t826;
    *(uint8_t*)0x7fff001fef36 = t827;
    *(uint8_t*)0x7fff001fef35 = t828;
    *(uint8_t*)0x7fff001fef34 = t829;
    *(uint8_t*)0x7fff001fef33 = t830;
    *(uint8_t*)0x7fff001fef32 = t831;
    *(uint8_t*)0x7fff001fef31 = t832;
    *(uint64_t*)0x7fff001fef30 = v17723;

    // 0x1414daf93: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t833;
    *(uint8_t*)0x7fff001fef46 = t834;
    *(uint8_t*)0x7fff001fef45 = t835;
    *(uint8_t*)0x7fff001fef44 = t836;
    *(uint8_t*)0x7fff001fef43 = t837;
    *(uint8_t*)0x7fff001fef42 = t838;
    *(uint8_t*)0x7fff001fef41 = t839;
    *(uint64_t*)0x7fff001fef40 = v17762;

    // 0x1414dafca: mov qword ptr [r12 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t840;
    *(uint8_t*)0x7fff001fef66 = t841;
    *(uint8_t*)0x7fff001fef65 = t842;
    *(uint8_t*)0x7fff001fef64 = t843;
    *(uint8_t*)0x7fff001fef63 = t844;
    *(uint8_t*)0x7fff001fef62 = t845;
    *(uint8_t*)0x7fff001fef61 = t846;
    *(uint64_t*)0x7fff001fef60 = v17933;

    // 0x1414db03a: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t847;
    *(uint8_t*)0x7fff001fef9e = t848;
    *(uint8_t*)0x7fff001fef9d = t849;
    *(uint8_t*)0x7fff001fef9c = t850;
    *(uint8_t*)0x7fff001fef9b = t851;
    *(uint8_t*)0x7fff001fef9a = t852;
    *(uint8_t*)0x7fff001fef99 = t853;
    *(uint64_t*)0x7fff001fef98 = v18064;

    // 0x1414db093: mov edx, dword ptr [rbp - 0xe4]
    *(bytes<0>*)<sym> = t743;

    // 0x1414db09f: movzx edx, dl
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x1414db0a2: mov r9d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t741;

    // 0x1414db0a9: and r9d, edx
    *(bytes<0>*)<sym> = t856;

    // 0x1414db0ac: or r9d, eax
    *(bytes<0>*)<sym> = t857;

    // 0x1414db111: mov qword ptr [r12 + 0x168], rdx
    *(uint8_t*)0x7fff001fefaf = t858;
    *(uint8_t*)0x7fff001fefae = t859;
    *(uint8_t*)0x7fff001fefad = t860;
    *(uint8_t*)0x7fff001fefac = t861;
    *(uint8_t*)0x7fff001fefab = t862;
    *(uint8_t*)0x7fff001fefaa = t863;
    *(uint8_t*)0x7fff001fefa9 = t864;
    *(uint64_t*)0x7fff001fefa8 = v18322;

    // 0x1414db119: mov qword ptr [r12 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t865;
    *(uint8_t*)0x7fff001fefa6 = t866;
    *(uint8_t*)0x7fff001fefa5 = t867;
    *(uint8_t*)0x7fff001fefa4 = t868;
    *(uint8_t*)0x7fff001fefa3 = t869;
    *(uint8_t*)0x7fff001fefa2 = t870;
    *(uint8_t*)0x7fff001fefa1 = t871;
    *(uint64_t*)0x7fff001fefa0 = v18314;

    // 0x1414db197: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t872;
    *(uint8_t*)0x7fff001fefb6 = t873;
    *(uint8_t*)0x7fff001fefb5 = t874;
    *(uint8_t*)0x7fff001fefb4 = t875;
    *(uint8_t*)0x7fff001fefb3 = t876;
    *(uint8_t*)0x7fff001fefb2 = t877;
    *(uint8_t*)0x7fff001fefb1 = t878;
    *(uint64_t*)0x7fff001fefb0 = v18483;

    // 0x1414db210: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v18596;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t879;

    // 0x14041c665: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x41;
    *(uint8_t*)0x7fff001feff9 = 0xc6;
    *(uint64_t*)0x7fff001feff8 = 0x14041c669;

    // 0x140001150: push r15
    *(uint8_t*)0x7fff001feff7 = t880;
    *(uint8_t*)0x7fff001feff6 = t881;
    *(uint8_t*)0x7fff001feff5 = t882;
    *(uint8_t*)0x7fff001feff4 = t883;
    *(uint8_t*)0x7fff001feff3 = t884;
    *(uint8_t*)0x7fff001feff2 = t885;
    *(uint8_t*)0x7fff001feff1 = t886;
    *(uint64_t*)0x7fff001feff0 = v18864;

    // 0x140001152: push r14
    *(uint8_t*)0x7fff001fefef = t887;
    *(uint8_t*)0x7fff001fefee = t888;
    *(uint8_t*)0x7fff001fefed = t889;
    *(uint8_t*)0x7fff001fefec = t890;
    *(uint8_t*)0x7fff001fefeb = t891;
    *(uint8_t*)0x7fff001fefea = t892;
    *(uint8_t*)0x7fff001fefe9 = t893;
    *(uint64_t*)0x7fff001fefe8 = v18840;

    // 0x140001154: push rsi
    *(uint8_t*)0x7fff001fefe7 = t894;
    *(uint8_t*)0x7fff001fefe6 = t895;
    *(uint8_t*)0x7fff001fefe5 = t896;
    *(uint8_t*)0x7fff001fefe4 = t897;
    *(uint8_t*)0x7fff001fefe3 = t898;
    *(uint8_t*)0x7fff001fefe2 = t899;
    *(uint8_t*)0x7fff001fefe1 = t900;
    *(uint64_t*)0x7fff001fefe0 = v18848;

    // 0x140001155: push rdi
    *(uint8_t*)0x7fff001fefdf = t901;
    *(uint8_t*)0x7fff001fefde = t902;
    *(uint8_t*)0x7fff001fefdd = t903;
    *(uint8_t*)0x7fff001fefdc = t904;
    *(uint8_t*)0x7fff001fefdb = t905;
    *(uint8_t*)0x7fff001fefda = t906;
    *(uint8_t*)0x7fff001fefd9 = t907;
    *(uint64_t*)0x7fff001fefd8 = v18880;

    // 0x140001156: push rbx
    *(uint8_t*)0x7fff001fefd7 = t908;
    *(uint8_t*)0x7fff001fefd6 = t909;
    *(uint8_t*)0x7fff001fefd5 = t910;
    *(uint8_t*)0x7fff001fefd4 = t911;
    *(uint8_t*)0x7fff001fefd3 = t912;
    *(uint8_t*)0x7fff001fefd2 = t913;
    *(uint8_t*)0x7fff001fefd1 = t914;
    *(uint64_t*)0x7fff001fefd0 = v18878;

    // 0x14000117e: mov edx, r8d
    *(bytes<0>*)<sym> = t915;

    // 0x140001184: call 0x1400010a0
    *(uint64_t*)0x7fff001fefa8 = 0x140001189;

    // 0x1400010a0: push r14
    *(uint8_t*)0x7fff001fefa7 = t916;
    *(uint8_t*)0x7fff001fefa6 = t917;
    *(uint8_t*)0x7fff001fefa5 = t918;
    *(uint8_t*)0x7fff001fefa4 = t919;
    *(uint8_t*)0x7fff001fefa3 = t920;
    *(uint8_t*)0x7fff001fefa2 = t921;
    *(uint8_t*)0x7fff001fefa1 = t922;
    *(uint64_t*)0x7fff001fefa0 = v18977;

    // 0x1400010a2: push rsi
    *(uint8_t*)0x7fff001fef9f = t923;
    *(uint8_t*)0x7fff001fef9e = t924;
    *(uint8_t*)0x7fff001fef9d = t925;
    *(uint8_t*)0x7fff001fef9c = t926;
    *(uint8_t*)0x7fff001fef9b = t927;
    *(uint8_t*)0x7fff001fef9a = t928;
    *(uint8_t*)0x7fff001fef99 = t929;
    *(uint64_t*)0x7fff001fef98 = v18983;

    // 0x1400010a3: push rdi
    *(uint8_t*)0x7fff001fef97 = t930;
    *(uint8_t*)0x7fff001fef96 = t931;
    *(uint8_t*)0x7fff001fef95 = t932;
    *(uint8_t*)0x7fff001fef94 = t933;
    *(uint8_t*)0x7fff001fef93 = t934;
    *(uint8_t*)0x7fff001fef92 = t935;
    *(uint8_t*)0x7fff001fef91 = t936;
    *(uint64_t*)0x7fff001fef90 = v18979;

    // 0x1400010a4: push rbp
    *(uint8_t*)0x7fff001fef8f = t937;
    *(uint8_t*)0x7fff001fef8e = t938;
    *(uint8_t*)0x7fff001fef8d = t939;
    *(uint8_t*)0x7fff001fef8c = t940;
    *(uint8_t*)0x7fff001fef8b = t941;
    *(uint8_t*)0x7fff001fef8a = t942;
    *(uint8_t*)0x7fff001fef89 = t943;
    *(uint64_t*)0x7fff001fef88 = v18870;

    // 0x1400010a5: push rbx
    *(uint64_t*)0x7fff001fef80 = v18985;

    // 0x1400010aa: test rcx, rcx
    *(bytes<0>*)<sym> = v18828;

    // 0x140001189: test eax, eax
    *(bytes<0>*)<sym> = 0x80005;

    // 0x14041c671: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x41;
    *(uint8_t*)0x7fff001fee39 = 0xc6;
    *(uint64_t*)0x7fff001fee38 = 0x14041c676;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t944;
    *(uint8_t*)0x7fff001fee4e = t945;
    *(uint8_t*)0x7fff001fee4d = t946;
    *(uint8_t*)0x7fff001fee4c = t947;
    *(uint8_t*)0x7fff001fee4b = t948;
    *(uint8_t*)0x7fff001fee4a = t949;
    *(uint8_t*)0x7fff001fee49 = t950;
    *(uint64_t*)0x7fff001fee48 = v18828;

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
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x1;
    *(uint64_t*)0x7fff001fee70 = v18992;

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
    *(uint8_t*)0x7fff001fee8f = t951;
    *(uint8_t*)0x7fff001fee8e = t952;
    *(uint8_t*)0x7fff001fee8d = t953;
    *(uint8_t*)0x7fff001fee8c = t954;
    *(uint8_t*)0x7fff001fee8b = t955;
    *(uint8_t*)0x7fff001fee8a = t956;
    *(uint8_t*)0x7fff001fee89 = t957;
    *(uint64_t*)0x7fff001fee88 = v18838;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t958;
    *(uint8_t*)0x7fff001fee96 = t959;
    *(uint8_t*)0x7fff001fee95 = t960;
    *(uint8_t*)0x7fff001fee94 = t961;
    *(uint8_t*)0x7fff001fee93 = t962;
    *(uint8_t*)0x7fff001fee92 = t963;
    *(uint8_t*)0x7fff001fee91 = t964;
    *(uint64_t*)0x7fff001fee90 = v19134;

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
    *(uint8_t*)0x7fff001feecf = t965;
    *(uint8_t*)0x7fff001feece = t966;
    *(uint8_t*)0x7fff001feecd = t967;
    *(uint8_t*)0x7fff001feecc = t968;
    *(uint8_t*)0x7fff001feecb = t969;
    *(uint8_t*)0x7fff001feeca = t970;
    *(uint8_t*)0x7fff001feec9 = t971;
    *(uint64_t*)0x7fff001feec8 = v19131;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v19082;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v19349;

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
    *(uint64_t*)0x7fff001fee30 = v19363;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v19397;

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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x8;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19410;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t972;
    *(uint8_t*)0x7fff001fee26 = t973;
    *(uint8_t*)0x7fff001fee25 = t974;
    *(uint8_t*)0x7fff001fee24 = t975;
    *(uint8_t*)0x7fff001fee23 = t976;
    *(uint8_t*)0x7fff001fee22 = t977;
    *(uint8_t*)0x7fff001fee21 = t978;
    *(uint64_t*)0x7fff001fee20 = v19125;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v19472;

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
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v18987;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x8;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19488;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t979;
    *(uint8_t*)0x7fff001fef3e = t980;
    *(uint8_t*)0x7fff001fef3d = t981;
    *(uint8_t*)0x7fff001fef3c = t982;
    *(uint8_t*)0x7fff001fef3b = t983;
    *(uint8_t*)0x7fff001fef3a = t984;
    *(uint8_t*)0x7fff001fef39 = t985;
    *(uint64_t*)0x7fff001fef38 = v18862;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t986;
    *(uint8_t*)0x7fff001fef46 = t987;
    *(uint8_t*)0x7fff001fef45 = t988;
    *(uint8_t*)0x7fff001fef44 = t989;
    *(uint8_t*)0x7fff001fef43 = t990;
    *(uint8_t*)0x7fff001fef42 = t991;
    *(uint8_t*)0x7fff001fef41 = t992;
    *(uint64_t*)0x7fff001fef40 = v19137;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v18866;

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
    *(uint8_t*)0x7fff001fef67 = t993;
    *(uint8_t*)0x7fff001fef66 = t994;
    *(uint8_t*)0x7fff001fef65 = t995;
    *(uint8_t*)0x7fff001fef64 = t996;
    *(uint8_t*)0x7fff001fef63 = t997;
    *(uint8_t*)0x7fff001fef62 = t998;
    *(uint8_t*)0x7fff001fef61 = t999;
    *(uint64_t*)0x7fff001fef60 = v19095;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v18872;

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
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t1000;
    *(uint8_t*)0x7fff001fef96 = t1001;
    *(uint8_t*)0x7fff001fef95 = t1002;
    *(uint8_t*)0x7fff001fef94 = t1003;
    *(uint8_t*)0x7fff001fef93 = t1004;
    *(uint8_t*)0x7fff001fef92 = t1005;
    *(uint8_t*)0x7fff001fef91 = t1006;
    *(uint64_t*)0x7fff001fef90 = v19485;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1007;
    *(uint8_t*)0x7fff001fef9e = t1008;
    *(uint8_t*)0x7fff001fef9d = t1009;
    *(uint8_t*)0x7fff001fef9c = t1010;
    *(uint8_t*)0x7fff001fef9b = t1011;
    *(uint8_t*)0x7fff001fef9a = t1012;
    *(uint8_t*)0x7fff001fef99 = t1013;
    *(uint64_t*)0x7fff001fef98 = v19128;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = v18331;
    *(uint8_t*)0x7fff001fefae = v18332;
    *(uint8_t*)0x7fff001fefad = v18333;
    *(uint8_t*)0x7fff001fefac = v18334;
    *(uint8_t*)0x7fff001fefab = v18335;
    *(uint8_t*)0x7fff001fefaa = v18336;
    *(uint8_t*)0x7fff001fefa9 = v18337;
    *(uint8_t*)0x7fff001fefa7 = v18342;
    *(uint8_t*)0x7fff001fefa6 = v18343;
    *(uint8_t*)0x7fff001fefa5 = v18344;
    *(uint8_t*)0x7fff001fefa4 = v18345;
    *(uint8_t*)0x7fff001fefa3 = v18346;
    *(uint8_t*)0x7fff001fefa2 = v18347;
    *(uint8_t*)0x7fff001fefa1 = v18348;
    *(uint128_t*)0x7fff001fefa0 = v18882;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t1014;
    *(uint8_t*)0x7fff001fefb6 = t1015;
    *(uint8_t*)0x7fff001fefb5 = t1016;
    *(uint8_t*)0x7fff001fefb4 = t1017;
    *(uint8_t*)0x7fff001fefb3 = t1018;
    *(uint8_t*)0x7fff001fefb2 = t1019;
    *(uint8_t*)0x7fff001fefb1 = t1020;
    *(uint64_t*)0x7fff001fefb0 = v18990;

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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14041c680: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v19759;

    // 0x140083528: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x74;
    *(uint8_t*)0x7fff001fee46 = 0xfd;
    *(uint8_t*)0x7fff001fee45 = 0xc;
    *(uint8_t*)0x7fff001fee44 = 0x4;
    *(uint8_t*)0x7fff001fee43 = 0x9d;
    *(uint8_t*)0x7fff001fee42 = 0x33;
    *(uint8_t*)0x7fff001fee41 = 0xc6;
    *(uint64_t*)0x7fff001fee40 = v19792;

    // 0x140083539: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x55;
    *(uint8_t*)0x7fff001fefde = 0xb5;
    *(uint8_t*)0x7fff001fefdd = 0x64;
    *(uint8_t*)0x7fff001fefdc = 0x48;
    *(uint8_t*)0x7fff001fefdb = 0x7b;
    *(uint8_t*)0x7fff001fefda = 0x8a;
    *(uint8_t*)0x7fff001fefd9 = 0xd2;
    *(uint64_t*)0x7fff001fefd8 = v19813;

    // 0x1414b27d2: push rbp
    *(uint8_t*)0x7fff001fee37 = t993;
    *(uint8_t*)0x7fff001fee36 = t994;
    *(uint8_t*)0x7fff001fee35 = t995;
    *(uint8_t*)0x7fff001fee34 = t996;
    *(uint8_t*)0x7fff001fee33 = t997;
    *(uint8_t*)0x7fff001fee32 = t998;
    *(uint8_t*)0x7fff001fee31 = t999;
    *(uint64_t*)0x7fff001fee30 = v19095;

    // 0x1414b27e5: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v19874;

    // 0x1414b2906: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x5b37845d2ca3d89c;

    // 0x1414b291a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v20208;

    // 0x1414b2928: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf62cf0aa081e8ccd;

    // 0x1414b293b: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xf62cf0aa081e8cce;

    // 0x1414b293e: mov qword ptr [rbp - 0x68], rbx
    *(uint8_t*)0x7fff001fedcf = 0x55;
    *(uint8_t*)0x7fff001fedce = 0xb5;
    *(uint8_t*)0x7fff001fedcd = 0x64;
    *(uint8_t*)0x7fff001fedcc = 0x48;
    *(uint8_t*)0x7fff001fedcb = 0x7b;
    *(uint8_t*)0x7fff001fedca = 0x8a;
    *(uint8_t*)0x7fff001fedc9 = 0xd2;
    *(uint64_t*)0x7fff001fedc8 = v19889;

    // 0x1414b2945: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v20267;

    // 0x1414b295d: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v20298;

    // 0x1414b296d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x6cb6de300bf5d1b8;

    // 0x1414b2973: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v20330;

    // 0x1414b2a96: mov qword ptr [rbp - 0xb0], rdx
    *(uint64_t*)0x7fff001fed80 = v20443;

    // 0x1414b2abb: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v20716;

    // 0x1414b2ace: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x41bf9b063579a25;

    // 0x1414b2ad5: mov qword ptr [rbp - 0x1d0], r9
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v20753;

    // 0x1414b2adf: mov dword ptr [rbp - 0x20], edx
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1414b2af1: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x7db8e87a1f07556c;

    // 0x1414b2af8: mov qword ptr [rbp - 0x1c0], r8
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v20799;

    // 0x1414b2b02: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x1414b2b13: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x3a89bad63ead95ca;

    // 0x1414b2b1a: mov qword ptr [rbp - 0x1c8], rdi
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v20845;

    // 0x1414b2b24: mov dword ptr [rbp - 0x50], edx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1414b2b34: mov qword ptr [rbp - 0xe0], rbx
    *(uint8_t*)0x7fff001fed57 = 0xd9;
    *(uint8_t*)0x7fff001fed56 = 0x8d;
    *(uint8_t*)0x7fff001fed55 = 0x44;
    *(uint8_t*)0x7fff001fed54 = 0x39;
    *(uint8_t*)0x7fff001fed53 = 0x48;
    *(uint8_t*)0x7fff001fed52 = 0x2f;
    *(uint8_t*)0x7fff001fed51 = 0x1e;
    *(uint64_t*)0x7fff001fed50 = v20555;

    // 0x1414b2b5d: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v20608;

    // 0x1414b2c0e: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0xf6;

    // 0x1414b2c20: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xc5ef7ab3a1df1297;

    // 0x1414b2c2a: mov dword ptr [rbp - 0xc4], edi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1414b2c3d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x8;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21078;

    // 0x1414b2c63: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = 0x2f;
    *(uint8_t*)0x7fff001fecf6 = 0xf2;
    *(uint8_t*)0x7fff001fecf5 = 0xb7;
    *(uint8_t*)0x7fff001fecf4 = 0x8c;
    *(uint8_t*)0x7fff001fecf3 = 0xc4;
    *(uint8_t*)0x7fff001fecf2 = 0x3f;
    *(uint8_t*)0x7fff001fecf1 = 0x37;
    *(uint64_t*)0x7fff001fecf0 = v21070;

    // 0x1414b2c77: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x481b269d5f2d41d5;

    // 0x1414b2c7e: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21274;

    // 0x1414b2cbd: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x408c72c15b1d91ef;

    // 0x1414b2cc4: mov dword ptr [rbp - 0xc8], esi
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1414b2ccd: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v21371;

    // 0x1414b2ce1: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x5d;
    *(uint8_t*)0x7fff001fecee = 0x25;
    *(uint8_t*)0x7fff001feced = 0xc7;
    *(uint8_t*)0x7fff001fecec = 0xf2;
    *(uint8_t*)0x7fff001feceb = 0x27;
    *(uint8_t*)0x7fff001fecea = 0xf6;
    *(uint8_t*)0x7fff001fece9 = 0xec;
    *(uint64_t*)0x7fff001fece8 = v21391;

    // 0x1414b2cef: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x5d;
    *(uint8_t*)0x7fff001fed7e = 0x26;
    *(uint8_t*)0x7fff001fed7d = 0x47;
    *(uint8_t*)0x7fff001fed7c = 0xf1;
    *(uint8_t*)0x7fff001fed7b = 0x28;
    *(uint8_t*)0x7fff001fed7a = 0x16;
    *(uint8_t*)0x7fff001fed79 = 0xdc;
    *(uint64_t*)0x7fff001fed78 = v21411;

    // 0x1414b2d03: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = 0xff;
    *(uint8_t*)0x7fff001fed8e = 0xff;
    *(uint8_t*)0x7fff001fed8d = 0x80;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0xff;
    *(uint8_t*)0x7fff001fed8a = 0xe0;
    *(uint8_t*)0x7fff001fed89 = 0x5;
    *(uint64_t*)0x7fff001fed88 = v21432;

    // 0x1414b2d12: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1021;
    *(uint8_t*)0x7fff001fedc6 = t1022;
    *(uint8_t*)0x7fff001fedc5 = t1023;
    *(uint8_t*)0x7fff001fedc4 = t1024;
    *(uint8_t*)0x7fff001fedc3 = t1025;
    *(uint8_t*)0x7fff001fedc2 = t1026;
    *(uint8_t*)0x7fff001fedc1 = t1027;
    *(uint64_t*)0x7fff001fedc0 = v21453;

    // 0x1414b2d1e: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t1028;
    *(uint8_t*)0x7fff001fed76 = t1029;
    *(uint8_t*)0x7fff001fed75 = t1030;
    *(uint8_t*)0x7fff001fed74 = t1031;
    *(uint8_t*)0x7fff001fed73 = t1032;
    *(uint8_t*)0x7fff001fed72 = t1033;
    *(uint8_t*)0x7fff001fed71 = t1034;
    *(uint64_t*)0x7fff001fed70 = v21474;

    // 0x1414b2d35: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0xe1;
    *(uint8_t*)0x7fff001fecb6 = 0x4e;
    *(uint8_t*)0x7fff001fecb5 = 0x6b;
    *(uint8_t*)0x7fff001fecb4 = 0x72;
    *(uint8_t*)0x7fff001fecb3 = 0x54;
    *(uint8_t*)0x7fff001fecb2 = 0x3c;
    *(uint8_t*)0x7fff001fecb1 = 0xcc;
    *(uint64_t*)0x7fff001fecb0 = v21495;

    // 0x1414b2d49: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v21517;

    // 0x1414b2d5b: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t1035;
    *(uint8_t*)0x7fff001fecbe = t1036;
    *(uint8_t*)0x7fff001fecbd = t1037;
    *(uint8_t*)0x7fff001fecbc = t1038;
    *(uint8_t*)0x7fff001fecbb = t1039;
    *(uint8_t*)0x7fff001fecba = t1040;
    *(uint8_t*)0x7fff001fecb9 = t1041;
    *(uint64_t*)0x7fff001fecb8 = v21538;

    // 0x1414b2d9f: mov qword ptr [rbp - 0x1b0], rax
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v21666;

    // 0x1414b2e01: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21740;

    // 0x1414b2e15: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x0;
    *(uint8_t*)0x7fff001fec54 = 0x0;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x0;
    *(uint8_t*)0x7fff001fec51 = 0x0;
    *(uint64_t*)0x7fff001fec50 = v21761;

    // 0x1414b2e2c: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v21782;

    // 0x1414b2e40: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v21805;

    // 0x1414b2e59: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x74;
    *(uint8_t*)0x7fff001fed4e = 0xfd;
    *(uint8_t*)0x7fff001fed4d = 0xc;
    *(uint8_t*)0x7fff001fed4c = 0x4;
    *(uint8_t*)0x7fff001fed4b = 0x9d;
    *(uint8_t*)0x7fff001fed4a = 0x33;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v21836;

    // 0x1414b2e65: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v21849;

    // 0x1414b2e6e: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t1042;
    *(uint8_t*)0x7fff001fece6 = t1043;
    *(uint8_t*)0x7fff001fece5 = t1044;
    *(uint8_t*)0x7fff001fece4 = t1045;
    *(uint8_t*)0x7fff001fece3 = t1046;
    *(uint8_t*)0x7fff001fece2 = t1047;
    *(uint8_t*)0x7fff001fece1 = t1048;
    *(uint64_t*)0x7fff001fece0 = v21862;

    // 0x1414b2e7d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t1049;
    *(uint8_t*)0x7fff001fedfe = t1050;
    *(uint8_t*)0x7fff001fedfd = t1051;
    *(uint8_t*)0x7fff001fedfc = t1052;
    *(uint8_t*)0x7fff001fedfb = t1053;
    *(uint8_t*)0x7fff001fedfa = t1054;
    *(uint8_t*)0x7fff001fedf9 = t1055;
    *(uint64_t*)0x7fff001fedf8 = v21875;

    // 0x1414b2e89: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v21888;

    // 0x1414b2e98: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v21901;

    // 0x1414b2ea7: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t1056;
    *(uint8_t*)0x7fff001fecae = t1057;
    *(uint8_t*)0x7fff001fecad = t1058;
    *(uint8_t*)0x7fff001fecac = t1059;
    *(uint8_t*)0x7fff001fecab = t1060;
    *(uint8_t*)0x7fff001fecaa = t1061;
    *(uint8_t*)0x7fff001feca9 = t1062;
    *(uint64_t*)0x7fff001feca8 = v21914;

    // 0x1414b2eb6: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = t1063;
    *(uint8_t*)0x7fff001feca6 = t1064;
    *(uint8_t*)0x7fff001feca5 = t1065;
    *(uint8_t*)0x7fff001feca4 = t1066;
    *(uint8_t*)0x7fff001feca3 = t1067;
    *(uint8_t*)0x7fff001feca2 = t1068;
    *(uint8_t*)0x7fff001feca1 = t1069;
    *(uint64_t*)0x7fff001feca0 = v21927;

    // 0x1414b2ec5: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v21940;

    // 0x1414b2ee8: mov eax, dword ptr [rcx + rax]
    *(bytes<0>*)<sym> = t1070;

    // 0x1414b2eeb: mov qword ptr [rbp - 0x168], r12
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x7f;
    *(uint8_t*)0x7fff001feccc = 0xff;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x1f;
    *(uint8_t*)0x7fff001fecc9 = 0xee;
    *(uint64_t*)0x7fff001fecc8 = v19755;

    // 0x1414b2f5c: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = t1071;
    *(uint8_t*)0x7fff001fecc6 = t1072;
    *(uint8_t*)0x7fff001fecc5 = t1073;
    *(uint8_t*)0x7fff001fecc4 = t1074;
    *(uint8_t*)0x7fff001fecc3 = t1075;
    *(uint8_t*)0x7fff001fecc2 = t1076;
    *(uint8_t*)0x7fff001fecc1 = t1077;
    *(uint64_t*)0x7fff001fecc0 = v22095;

    // 0x1414b2f6a: mov qword ptr [rbp - 0x1a0], r8
    *(uint8_t*)0x7fff001fec97 = t1078;
    *(uint8_t*)0x7fff001fec96 = t1079;
    *(uint8_t*)0x7fff001fec95 = t1080;
    *(uint8_t*)0x7fff001fec94 = t1081;
    *(uint8_t*)0x7fff001fec93 = t1018;
    *(uint8_t*)0x7fff001fec92 = t1019;
    *(uint8_t*)0x7fff001fec91 = t1020;
    *(uint64_t*)0x7fff001fec90 = v22110;

    // 0x1414b2f75: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v22129;

    // 0x1414b2f96: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v22157;

    // 0x1414b2fc2: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22213;

    // 0x1414b2ff8: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t1082;
    *(uint8_t*)0x7fff001fed26 = t1083;
    *(uint8_t*)0x7fff001fed25 = t1084;
    *(uint8_t*)0x7fff001fed24 = t1085;
    *(uint8_t*)0x7fff001fed23 = t1086;
    *(uint8_t*)0x7fff001fed22 = t1087;
    *(uint8_t*)0x7fff001fed21 = t1088;
    *(uint64_t*)0x7fff001fed20 = v22195;

    // 0x1414b304b: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t1089;
    *(uint8_t*)0x7fff001fed2e = t1090;
    *(uint8_t*)0x7fff001fed2d = t1091;
    *(uint8_t*)0x7fff001fed2c = t1092;
    *(uint8_t*)0x7fff001fed2b = t1093;
    *(uint8_t*)0x7fff001fed2a = t1094;
    *(uint8_t*)0x7fff001fed29 = t1095;
    *(uint64_t*)0x7fff001fed28 = v22371;

    // 0x1414b3064: mov qword ptr [rbp - 0x130], r14
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v22403;

    // 0x1414b309c: movzx eax, word ptr [rdi + rsi]
    *(bytes<0>*)<sym> = t1096;
    *(bytes<0>*)<sym> = t1097;

    // 0x1414b30a0: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t1098;
    *(uint8_t*)0x7fff001fedde = t1099;
    *(uint8_t*)0x7fff001feddd = t1100;
    *(uint8_t*)0x7fff001feddc = t1101;
    *(uint8_t*)0x7fff001feddb = t1102;
    *(uint8_t*)0x7fff001fedda = t1103;
    *(uint8_t*)0x7fff001fedd9 = t717;
    *(uint64_t*)0x7fff001fedd8 = v22484;

    // 0x1414b30c1: cmp r13, rdi
    *(bytes<0>*)<sym> = 0x6cb6de300bf5d1b7;

    // 0x1414b30c8: mov qword ptr [rbp - 0x138], r8
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22525;

    // 0x1414b30f2: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x12;
    *(uint8_t*)0x7fff001fed0e = 0xc9;
    *(uint8_t*)0x7fff001fed0d = 0xde;
    *(uint8_t*)0x7fff001fed0c = 0x85;
    *(uint8_t*)0x7fff001fed0b = 0x17;
    *(uint8_t*)0x7fff001fed0a = 0x60;
    *(uint8_t*)0x7fff001fed09 = 0xb1;
    *(uint64_t*)0x7fff001fed08 = v22568;

    // 0x1414b315d: mov dword ptr [r8 + rdi], ebx
    *(uint8_t*)0x7fff001fedab = 0x16;
    *(uint8_t*)0x7fff001fedaa = 0xc3;
    *(uint32_t*)0x7fff001feda8 = 0x16c340c0;

    // 0x1414b31a0: mov word ptr [rsi + rdi], cx
    *(uint8_t*)0x7fff001feda9 = 0xbf;
    *(uint16_t*)0x7fff001feda8 = 0xbf60;

    // 0x1414b3230: sub esi, edx
    *(bytes<0>*)<sym> = t1104;

    // 0x1414b3232: add esi, 0x5643
    *(bytes<0>*)<sym> = t1105;

    // 0x1414b324b: mov word ptr [rdi + rcx], si
    *(uint8_t*)0x7fff001fed41 = t717;
    *(uint16_t*)0x7fff001fed40 = v22482;

    // 0x1414b32d6: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v23081;

    // 0x1414b3320: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = 0xc7;
    *(uint8_t*)0x7fff001fed96 = 0xdd;
    *(uint8_t*)0x7fff001fed95 = 0x8a;
    *(uint8_t*)0x7fff001fed94 = 0x47;
    *(uint8_t*)0x7fff001fed93 = 0x6d;
    *(uint8_t*)0x7fff001fed92 = 0xb9;
    *(uint8_t*)0x7fff001fed91 = 0xda;
    *(uint64_t*)0x7fff001fed90 = v23209;

    // 0x1414b338f: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x27;
    *(uint8_t*)0x7fff001fed11 = 0xc2;
    *(uint64_t*)0x7fff001fed10 = v23333;

    // 0x1414b3486: cmp r9, rcx
    *(bytes<0>*)<sym> = t1106;

    // 0x1414b3491: and eax, edx
    *(bytes<0>*)<sym> = t1107;

    // 0x1414b349e: cmp qword ptr [rbp - 0x98], 0
    *(bytes<0>*)<sym> = v21371;

    // 0x1414b34db: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0xaf;
    *(uint8_t*)0x7fff001feda6 = 0x38;
    *(uint8_t*)0x7fff001feda5 = 0x7a;
    *(uint8_t*)0x7fff001feda4 = 0xd0;
    *(uint8_t*)0x7fff001feda3 = 0x64;
    *(uint8_t*)0x7fff001feda2 = 0xf;
    *(uint8_t*)0x7fff001feda1 = 0xfe;
    *(uint64_t*)0x7fff001feda0 = v23703;

    // 0x1414b34ff: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v23745;

    // 0x1414b3509: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fee17 = t1108;
    *(uint8_t*)0x7fff001fee16 = t1109;
    *(uint8_t*)0x7fff001fee15 = t1110;
    *(uint8_t*)0x7fff001fee14 = t1111;
    *(uint8_t*)0x7fff001fee13 = t1112;
    *(uint8_t*)0x7fff001fee12 = t1113;
    *(uint8_t*)0x7fff001fee11 = t1114;
    *(uint64_t*)0x7fff001fee10 = v23641;

    // 0x1414b3511: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t1115;
    *(uint8_t*)0x7fff001fed3e = t1116;
    *(uint8_t*)0x7fff001fed3d = t1117;
    *(uint8_t*)0x7fff001fed3c = t1118;
    *(uint8_t*)0x7fff001fed3b = t1119;
    *(uint8_t*)0x7fff001fed3a = t1120;
    *(uint8_t*)0x7fff001fed39 = t1121;
    *(uint64_t*)0x7fff001fed38 = v23779;

    // 0x1414b3527: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v23675;

    // 0x1414b352e: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v23827;

    // 0x1414b3535: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v23647;

    // 0x1414b353d: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23858;

    // 0x1414b3591: cmp qword ptr [rbp - 0x108], 0
    *(bytes<0>*)<sym> = v22371;

    // 0x1414b35a3: and edx, ecx
    *(bytes<0>*)<sym> = t1122;

    // 0x1414b35db: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t1123;
    *(uint8_t*)0x7fff001fed9e = t1124;
    *(uint8_t*)0x7fff001fed9d = t1125;
    *(uint8_t*)0x7fff001fed9c = t1126;
    *(uint8_t*)0x7fff001fed9b = t1127;
    *(uint8_t*)0x7fff001fed9a = t1128;
    *(uint8_t*)0x7fff001fed99 = t1129;
    *(uint64_t*)0x7fff001fed98 = v24041;

    // 0x1414b365c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v24193;

    // 0x1414b36a7: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0xcf;
    *(uint8_t*)0x7fff001fed86 = 0x50;
    *(uint8_t*)0x7fff001fed85 = 0xee;
    *(uint8_t*)0x7fff001fed84 = 0x2b;
    *(uint8_t*)0x7fff001fed83 = 0xdd;
    *(uint8_t*)0x7fff001fed82 = 0x30;
    *(uint8_t*)0x7fff001fed81 = 0x56;
    *(uint64_t*)0x7fff001fed80 = v24277;

    // 0x1414b36bc: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v24308;
```
