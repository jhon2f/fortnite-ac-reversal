# Devirtualized pseudocode — chain driver_1403c9122

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403c9122` |
| seed | `0x88f90afffce5d00c` |
| insns_emulated | `2366` |
| expected_insns | `2247` |
| halt_reason | `cpu_fault=3 (disasm='int 0x29' va=0x14004eb97)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14004eb97` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2091 |
| raw mem_writes | 2376 |
| stmts after lifting | 4467 |
| constant-only writes before fold | 2542 |
| constant-only writes after fold  | 2542 |
| byte-stores coalesced | 247 |
| stmts killed by DCE | 1837 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.13 |

## Final register state (meta.final_regs)

```
   rax = 0x12c7b74f87aaab24
   rcx = 0xbcdeb37
   rdx = 0xd97da07805c1bc0a
   r12 = 0x52eb297b67d0ef69
   r13 = 0x99d0fd47cec2a81
   rsp = 0x7fff001fef80
   rip = 0x14004eb97
```

## CSE common sub-expressions

```
    t1 = (v3122 - v3148)
    t2 = (v3239 * v3224)
    t3 = (v3245 + v3241)
    t4 = (v3163 + v3257)
    t5 = (v5420 ^ v5416)
    t6 = (v5422 * v5416)
    t7 = (v5433 >> 0x3c)
    t8 = (v5442 >> 0x20)
    t9 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t10 = (v5451 ^ v5429)
   t11 = (v5467 ^ v5465)
   t12 = (v5469 * v5465)
   t13 = (v5480 >> 0x3c)
   t14 = (v5489 >> 0x20)
   t15 = (v5491 >> (zext<64>(extract<7:0>(v5482)) & 0x3f))
   t16 = (v5458 * v5416)
   t17 = (v5498 ^ v5476)
   t18 = (v5509 * v5465)
   t19 = (v5516 ^ v5505)
   t20 = (v5529 ^ v5527)
   t21 = (v5531 * v5527)
   t22 = (v5542 >> 0x3c)
   t23 = (v5551 >> 0x20)
   t24 = (v5553 >> (zext<64>(extract<7:0>(v5544)) & 0x3f))
   t25 = (v5567 ^ v5520)
   t26 = (v5560 ^ v5538)
   t27 = (v5576 * v5527)
   t28 = (v5583 ^ v5505)
   t29 = (v5594 ^ v5587)
   t30 = (v5596 | v5569)
   t31 = concat(extract<63:8>(v5644), ((v5649 == 1) ? 0x1 : 0x0))
   t32 = concat(extract<63:8>(v5644), 0x0)
   t33 = (v5662 ^ v5660)
   t34 = (v5664 * v5660)
   t35 = (v5675 >> 0x3c)
   t36 = (v5684 >> 0x20)
   t37 = (v5686 >> (zext<64>(extract<7:0>(v5677)) & 0x3f))
   t38 = (v5693 ^ v5671)
   t39 = (v5700 * v5660)
   t40 = (v5707 ^ v5505)
   t41 = concat(0x0, ((v5733 == 1) ? 0x1 : 0x0))
   t42 = (v5418 ^ v5739)
   t43 = (v5741 * v5739)
   t44 = (v5752 >> 0x3c)
   t45 = (v5761 >> 0x20)
   t46 = (v5763 >> (zext<64>(extract<7:0>(v5754)) & 0x3f))
   t47 = (v5770 ^ v5748)
   t48 = (v5786 * v5739)
   t49 = (v5793 ^ v5505)
   t50 = (v5127 + v5797)
   t51 = (v5815 - v5158)
   t52 = (v5847 + v5839)
   t53 = (v5961 - v5954)
   t54 = (v5971 + v5963)
   t55 = concat(extract<63:8>(v5963), 0x1)
   t56 = concat(extract<63:8>(v5963), 0xc1)
   t57 = (v6014 + v6008)
   t58 = (v6569 - v6571)
   t59 = (v6581 + v6571)
   t60 = (v6604 - v6606)
   t61 = (v6616 + v6606)
   t62 = (v6786 - v6788)
   t63 = (v6798 + v6788)
   t64 = (v6952 - v6954)
   t65 = (v6964 + v6954)
   t66 = (v6987 - v6989)
   t67 = (v6999 + v6989)
   t68 = (v7022 + v3122)
   t69 = (v7032 * (v3224 + v6120))
   t70 = (v7042 - v7038)
   t71 = (v7024 - v7038)
   t72 = (v7034 + v7038)
   t73 = (v7141 + v5797)
   t74 = (v7193 - v7161)
   t75 = (v7239 + v7231)
   t76 = (v7598 - v7537)
   t77 = (v8294 - v8287)
   t78 = (v8304 + v8296)
   t79 = (v8287 + v8253)
   t80 = (v8318 + v8314)
   t81 = (v8397 - v8390)
   t82 = (v8407 + v8399)
   t83 = (v8390 + v8253)
   t84 = (v8432 + v8417)
   t85 = (v7600 - v8474)
   t86 = (v8489 + v8481)
   t87 = (v8474 + v8253)
   t88 = (v8545 + v8499)
   t89 = (v8678 * v8663)
   t90 = (v8680 - v8661)
   t91 = (v8251 + v8695)
   t92 = (v9202 * v7537)
   t93 = (v9221 & v9219)
   t94 = (0x1c + v9204)
   t95 = (v9230 & v9219)
   t96 = (v9204 >> 0x24)
   t97 = zext<?>(v9254)
   t98 = zext<?>(v9257)
   t99 = (v9258 << 0x24)
  t100 = (v9232 - v9105)
  t101 = (v9275 + v9266)
  t102 = (0x20 + v9673)
  t103 = (v9675 & v9677)
  t104 = zext<?>(v9694)
  t105 = (v9695 << 0x24)
  t106 = (v9679 - v9703)
  t107 = (v9719 + v9712)
  t108 = zext<?>(v9754)
  t109 = zext<?>(v9761)
  t110 = zext<?>(v9769)
  t111 = zext<?>(v9774)
  t112 = zext<?>(v9783)
  t113 = zext<?>(v9801)
  t114 = zext<?>(v9809)
  t115 = zext<?>(v9837)
  t116 = zext<?>(v9845)
  t117 = zext<?>(v9856)
  t118 = concat(0x0, (((~(v9873) & ~(v9877)) == 1) ? 0x1 : 0x0))
  t119 = concat(0x0, (((~(v9890) & ~(v9894)) == 1) ? 0x1 : 0x0))
  t120 = zext<?>(v9898)
  t121 = zext<?>(v9909)
  t122 = zext<?>(v9917)
  t123 = zext<?>(v9926)
  t124 = zext<?>(v9935)
  t125 = zext<?>(v9943)
  t126 = zext<?>(v9951)
  t127 = zext<?>(v9966)
  t128 = zext<?>(v9974)
  t129 = concat(extract<63:8>(v9810), (((~(v9984) & ~(v9988)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v9992)
  t131 = concat(0x9, ((v10006 == 1) ? 0x1 : 0x0))
  t132 = concat(0x0, ((((~(v9873) & ~(v9877)) == 1) ? 0x1 : 0x0) & ((v10006 == 1) ? 0x1 : 0x0)))
  t133 = concat(0x0, (((((~(v9873) & ~(v9877)) == 1) ? 0x1 : 0x0) & ((v10006 == 1) ? 0x1 : 0x0)) | (((~(v9984) & ~(v9988)) == 1) ? 0x1 : 0x0)))
  t134 = concat(extract<63:8>(v9810), (((~(v10026) & ~(v10030)) == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v10034)
  t136 = zext<?>(v10043)
  t137 = concat(extract<63:8>(v10044), ((v10057 == 1) ? 0x1 : 0x0))
  t138 = concat(0x0, ((((~(v9890) & ~(v9894)) == 1) ? 0x1 : 0x0) & ((v10057 == 1) ? 0x1 : 0x0)))
  t139 = concat(0x0, (((((~(v9890) & ~(v9894)) == 1) ? 0x1 : 0x0) & ((v10057 == 1) ? 0x1 : 0x0)) | (((~(v10026) & ~(v10030)) == 1) ? 0x1 : 0x0)))
  t140 = concat(0x0, ((((((~(v9890) & ~(v9894)) == 1) ? 0x1 : 0x0) & ((v10057 == 1) ? 0x1 : 0x0)) | (((~(v10026) & ~(v10030)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9974)))
  t141 = concat(extract<63:8>(v9967), (extract<7:0>(v9966) + 0x30))
  t142 = concat(extract<63:8>(v9967), ((extract<7:0>(v9966) + 0x30) + (((((~(v9873) & ~(v9877)) == 1) ? 0x1 : 0x0) & ((v10006 == 1) ? 0x1 : 0x0)) | (((~(v9984) & ~(v9988)) == 1) ? 0x1 : 0x0))))
  t143 = concat(extract<63:8>(v9967), (((extract<7:0>(v9966) + 0x30) + (((((~(v9873) & ~(v9877)) == 1) ? 0x1 : 0x0) & ((v10006 == 1) ? 0x1 : 0x0)) | (((~(v9984) & ~(v9988)) == 1) ? 0x1 : 0x0))) - ((((((~(v9890) & ~(v9894)) == 1) ? 0x1 : 0x0) & ((v10057 == 1) ? 0x1 : 0x0)) | (((~(v10026) & ~(v10030)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9974))))
  t144 = zext<?>(v10107)
  t145 = zext<?>(v10116)
  t146 = zext<?>(v10119)
  t147 = zext<?>(v10127)
  t148 = (v10180 - v10172)
  t149 = (v10182 - v10192)
  t150 = (v10194 + v10156)
  t151 = (v10276 - v10212)
  t152 = (v10292 + v10284)
  t153 = (v10336 - v10212)
  t154 = (v10348 - v10344)
  t155 = (v10364 + v10356)
  t156 = (v10374 + v10212)
  t157 = (v10382 + v10344)
  t158 = (v10795 ^ v10791)
  t159 = (v10797 * v10791)
  t160 = (v10808 >> 0x3c)
  t161 = (v10817 >> 0x20)
  t162 = (v10819 >> (zext<64>(extract<7:0>(v10810)) & 0x3f))
  t163 = (v10826 ^ v10804)
  t164 = (v10845 * v10791)
  t165 = (v10858 ^ v10856)
  t166 = (v10860 * v10856)
  t167 = (v10871 >> 0x3c)
  t168 = (v10880 >> 0x20)
  t169 = (v10882 >> (zext<64>(extract<7:0>(v10873)) & 0x3f))
  t170 = (v10889 ^ v10867)
  t171 = (v10896 * v10856)
  t172 = (v10903 ^ v10852)
  t173 = (v10916 ^ v10914)
  t174 = (v10918 * v10914)
  t175 = (v10929 >> 0x3c)
  t176 = (v10938 >> 0x20)
  t177 = (v10940 >> (zext<64>(extract<7:0>(v10931)) & 0x3f))
  t178 = (v10954 ^ v10907)
  t179 = (v10947 ^ v10925)
  t180 = (v10963 * v10914)
  t181 = (v10970 ^ v10852)
  t182 = (v10981 ^ v10974)
  t183 = (v10983 | v10956)
  t184 = (v10999 ^ v10997)
  t185 = (v11001 * v10997)
  t186 = (v11012 >> 0x3c)
  t187 = (v11021 >> 0x20)
  t188 = (v11023 >> (zext<64>(extract<7:0>(v11014)) & 0x3f))
  t189 = (v11030 ^ v11008)
  t190 = (v11037 * v10997)
  t191 = (v11044 ^ v10852)
  t192 = (v11055 ^ v11048)
  t193 = (v11057 | v10990)
  t194 = concat(0x0, ((v11123 == 1) ? 0x1 : 0x0))
  t195 = (v11129 ^ v11127)
  t196 = (v11131 * v11127)
  t197 = (v11142 >> 0x3c)
  t198 = (v11151 >> 0x20)
  t199 = (v11153 >> (zext<64>(extract<7:0>(v11144)) & 0x3f))
  t200 = (v11160 ^ v11138)
  t201 = (v11167 * v11127)
  t202 = (v11174 ^ v10852)
  t203 = (v11196 - v10837)
  t204 = (v11198 - v11107)
  t205 = (v11218 ^ v11214)
  t206 = (v11220 * v11214)
  t207 = (v11231 >> 0x3c)
  t208 = (v11240 >> 0x20)
  t209 = (v11242 >> (zext<64>(extract<7:0>(v11233)) & 0x3f))
  t210 = (v11256 + v11206)
  t211 = (v11249 ^ v11227)
  t212 = (v11266 * v11214)
  t213 = (v11279 ^ v11277)
  t214 = (v11281 * v11277)
  t215 = (v11292 >> 0x3c)
  t216 = (v11301 >> 0x20)
  t217 = (v11303 >> (zext<64>(extract<7:0>(v11294)) & 0x3f))
  t218 = (v11310 ^ v11288)
  t219 = (v11317 * v11277)
  t220 = zext<?>(v11328)
  t221 = (v11258 * v11329)
  t222 = (v11107 + v11347)
  t223 = (v11362 + v10837)
  t224 = (v11372 - v11364)
  t225 = (v11324 ^ v11273)
  t226 = (v11216 ^ v11420)
  t227 = (v11424 * v11420)
  t228 = (v11435 >> 0x3c)
  t229 = (v11444 >> 0x20)
  t230 = (v11446 >> (zext<64>(extract<7:0>(v11437)) & 0x3f))
  t231 = (v11453 ^ v11431)
  t232 = (v11460 * v11420)
  t233 = (v11467 ^ v11273)
  t234 = concat(extract<63:8>(v11329), ((v11486 == 1) ? 0x1 : 0x0))
  t235 = (v11496 ^ v11494)
  t236 = (v11498 * v11494)
  t237 = (v11509 >> 0x3c)
  t238 = (v11518 >> 0x20)
  t239 = (v11520 >> (zext<64>(extract<7:0>(v11511)) & 0x3f))
  t240 = (v11527 ^ v11505)
  t241 = (v11545 * v11494)
  t242 = (v11552 ^ v11273)
  t243 = concat(extract<63:8>(v11556), ((v11571 == 1) ? 0x1 : 0x0))
  t244 = (v11581 ^ v11579)
  t245 = (v11583 * v11579)
  t246 = (v11594 >> 0x3c)
  t247 = (v11603 >> 0x20)
  t248 = (v11605 >> (zext<64>(extract<7:0>(v11596)) & 0x3f))
  t249 = (v11612 ^ v11590)
  t250 = (v11619 * v11579)
  t251 = (v11626 ^ v11273)
  t252 = (v11630 - v10837)
  t253 = (v11637 - v11107)
  t254 = (v11645 - v11347)
  t255 = (v11669 + v11661)
  t256 = (v11364 + v8056)
  t257 = (v11695 + v11687)
  t258 = concat(extract<63:8>(v11329), (((v11486 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)))
  t259 = concat(extract<63:8>(v11329), ((((v11486 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)) & ((v11571 == 1) ? 0x1 : 0x0)))
  t260 = zext<?>(v11720)
  t261 = (v11766 * v8238)
  t262 = (v11772 | v11774)
  t263 = (v11768 + v11774)
  t264 = (v11783 - v11776)
  t265 = zext<?>(v11797)
  t266 = (v11798 + v11787)
  t267 = zext<?>(v11813)
  t268 = (v11811 - v11814)
  t269 = (v11860 * v11856)
  t270 = (v11862 + v11852)
  t271 = (v11866 + v11874)
  t272 = (v11890 & v11888)
  t273 = (v11785 & v11888)
  t274 = (v11795 & v11888)
  t275 = (v11821 & v11888)
  t276 = (v11920 >> 0x26)
  t277 = (v11768 >> 0x26)
  t278 = zext<?>(v11936)
  t279 = zext<?>(v11939)
  t280 = concat(0x0, (((~(v11956) & ~(v11960)) == 1) ? 0x1 : 0x0))
  t281 = concat(0x0, (((~(v11973) & ~(v11977)) == 1) ? 0x1 : 0x0))
  t282 = (v11823 & v11888)
  t283 = zext<?>(v11996)
  t284 = zext<?>(v12005)
  t285 = zext<?>(v12022)
  t286 = zext<?>(v12048)
  t287 = (v12049 << 0x26)
  t288 = (v12057 + v11981)
  t289 = (v11852 - v11884)
  t290 = (v12080 + v12072)
  t291 = (v12064 + v12082)
  t292 = (v12082 + v11858)
  t293 = (v12104 - v12098)
  t294 = (v12129 + v12072)
  t295 = (v12137 - v12098)
  t296 = (v12161 + v12153)
  t297 = (v12171 + v12072)
  t298 = (v12175 - v12098)
  t299 = (v12195 - v12183)
  t300 = (v12211 + v12203)
  t301 = (v12221 * v12102)
  t302 = (v12227 * v8147)
  t303 = zext<?>(v12233)
  t304 = (v12234 + v12082)
  t305 = (v12223 + v12082)
  t306 = (v11884 + v11835)
  t307 = (v12236 - v12098)
  t308 = (v12244 - v12098)
  t309 = (v12252 + v12098)
  t310 = (v12284 - v12183)
  t311 = (v12292 - v12183)
  t312 = (v12300 + v12183)
  t313 = (v12213 * v11329)
  t314 = (v12308 - v12332)
  t315 = (v12316 - v12332)
  t316 = (v12324 + v12332)
  t317 = (v12380 + v12372)
  t318 = (v12424 * v12420)
  t319 = (v12443 * v12437)
  t320 = (v12445 + v12426)
  t321 = (v12461 & v12457)
  t322 = (v12463 + v12463)
  t323 = (v12459 + v12457)
  t324 = (v12478 - v12470)
  t325 = (v12480 & v12490)
  t326 = (v12482 & v12490)
  t327 = (v12441 * v12422)
  t328 = (v12510 >> 0x2a)
  t329 = (v12519 >> 0x29)
  t330 = zext<?>(v12528)
  t331 = concat(0x0, (((~(v12545) & ~(v12549)) == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v12553)
  t333 = zext<?>(v12595)
  t334 = zext<?>(v12604)
  t335 = zext<?>(v12613)
  t336 = (v12614 << 0x2a)
  t337 = (v12622 | v12499)
  t338 = (v12636 * v12437)
  t339 = (v12663 * v12422)
  t340 = (v12506 + v12638)
  t341 = (v12420 * v12629)
  t342 = (v12677 + v12669)
  t343 = (v12655 ^ v12459)
  t344 = (v12689 + v12669)
  t345 = (v12669 + v12629)
  t346 = (v12449 + v12714)
  t347 = (v12681 - v12714)
  t348 = (v12696 - v12714)
  t349 = (v12638 - v12714)
  t350 = (v12742 + v12665)
  t351 = (v12726 * v12758)
  t352 = (v12718 + v12760)
  t353 = (v12734 - v12760)
  t354 = (v12750 - v12760)
  t355 = (v12880 | v12758)
  t356 = (v12903 * v12841)
  t357 = (v12935 * v12933)
  t358 = (v13006 - v13008)
  t359 = (v13031 | v12758)
  t360 = (v13045 * v13010)
  t361 = (v13052 + v13008)
  t362 = (v13066 - v13056)
  t363 = (v13081 + v13073)
  t364 = (v12229 - v13056)
  t365 = (v13243 * v12758)
  t366 = (v13265 - v13261)
  t367 = (v13273 + v13160)
  t368 = (v13305 + v13261)
  t369 = (v13397 - v13399)
  t370 = (v13027 | v12758)
  t371 = (v13430 * v13401)
  t372 = (v13437 + v13399)
  t373 = (v13467 - v12629)
  t374 = (v13469 * v13465)
  t375 = (v13477 + v12629)
  t376 = concat(0xa5995ee6b578b1, ((v11571 == 1) ? 0x1 : 0x0))
  t377 = concat(0xa5995ee6b578b1, (((v11571 == 1) ? 0x1 : 0x0) & ((v11486 == 1) ? 0x1 : 0x0)))
  t378 = concat(0xa5995ee6b578b1, ((((v11571 == 1) ? 0x1 : 0x0) & ((v11486 == 1) ? 0x1 : 0x0)) & ((v11414 == 1) ? 0x1 : 0x0)))
  t379 = zext<?>(v13962)
  t380 = zext<?>(v13967)
  t381 = (v14157 * v14159)
  t382 = (v14277 - v14243)
  t383 = (v14295 + v14287)
  t384 = (v14297 * v13982)
  t385 = (v14381 * v13982)
  t386 = (v14393 | v14367)
  t387 = (v14395 * v8714)
  t388 = (v14406 + v8695)
  t389 = (v14408 - v14402)
  t390 = (v14428 * v14430)
  t391 = (v14436 - v14402)
  t392 = (v14438 + v14432)
  t393 = (v14466 + v14430)
  t394 = (v14468 + v14402)
  t395 = (v14533 + v14341)
  t396 = (v14373 - v14389)
  t397 = (v14599 + v14591)
  t398 = (v14637 + v14389)
  t399 = (v14661 + v14653)
  t400 = (v14663 + v11745)
  t401 = (v14711 * v14897)
  t402 = (v14903 >> 0x20)
  t403 = (v14912 >> 0x3c)
  t404 = (v14905 >> (zext<64>(extract<7:0>(v14914)) & 0x3f))
  t405 = (v14921 ^ v14899)
  t406 = (v14928 * v14897)
  t407 = (v14935 ^ v14887)
  t408 = (v14893 * v14976)
  t409 = (v14895 ^ v14887)
  t410 = (v14982 ^ v14978)
  t411 = (v14996 * v14976)
  t412 = (v15002 ^ v14998)
  t413 = (v15022 * v14976)
  t414 = (v15028 ^ v14887)
  t415 = (v15030 ^ v15024)
  t416 = (v14891 * v14976)
  t417 = (v15048 - v15044)
  t418 = (v15058 * v14976)
  t419 = (v15066 - v15060)
  t420 = (v15076 - v15064)
  t421 = zext<?>(v15095)
  t422 = zext<?>(v15100)
  t423 = extract<63:56>(v2048)
  t424 = extract<55:48>(v2048)
  t425 = extract<47:40>(v2048)
  t426 = extract<39:32>(v2048)
  t427 = extract<31:24>(v2048)
  t428 = extract<23:16>(v2048)
  t429 = extract<15:8>(v2048)
  t430 = extract<63:56>(v2050)
  t431 = extract<55:48>(v2050)
  t432 = extract<47:40>(v2050)
  t433 = extract<39:32>(v2050)
  t434 = extract<31:24>(v2050)
  t435 = extract<23:16>(v2050)
  t436 = extract<15:8>(v2050)
  t437 = extract<63:56>(v2054)
  t438 = extract<55:48>(v2054)
  t439 = extract<47:40>(v2054)
  t440 = extract<39:32>(v2054)
  t441 = extract<31:24>(v2054)
  t442 = extract<23:16>(v2054)
  t443 = extract<15:8>(v2054)
  t444 = extract<63:56>(v2058)
  t445 = extract<55:48>(v2058)
  t446 = extract<47:40>(v2058)
  t447 = extract<39:32>(v2058)
  t448 = extract<31:24>(v2058)
  t449 = extract<23:16>(v2058)
  t450 = extract<15:8>(v2058)
  t451 = extract<63:56>(v2056)
  t452 = extract<55:48>(v2056)
  t453 = extract<47:40>(v2056)
  t454 = extract<39:32>(v2056)
  t455 = extract<31:24>(v2056)
  t456 = extract<23:16>(v2056)
  t457 = extract<15:8>(v2056)
  t458 = extract<63:56>(v2051)
  t459 = extract<55:48>(v2051)
  t460 = extract<47:40>(v2051)
  t461 = extract<39:32>(v2051)
  t462 = extract<31:24>(v2051)
  t463 = extract<23:16>(v2051)
  t464 = extract<15:8>(v2051)
  t465 = extract<63:56>(v2053)
  t466 = extract<55:48>(v2053)
  t467 = extract<47:40>(v2053)
  t468 = extract<39:32>(v2053)
  t469 = extract<31:24>(v2053)
  t470 = extract<23:16>(v2053)
  t471 = extract<15:8>(v2053)
  t472 = extract<63:56>(v2055)
  t473 = extract<55:48>(v2055)
  t474 = extract<47:40>(v2055)
  t475 = extract<39:32>(v2055)
  t476 = extract<31:24>(v2055)
  t477 = extract<23:16>(v2055)
  t478 = extract<15:8>(v2055)
  t479 = extract<63:56>(v2057)
  t480 = extract<55:48>(v2057)
  t481 = extract<47:40>(v2057)
  t482 = extract<39:32>(v2057)
  t483 = extract<31:24>(v2057)
  t484 = extract<23:16>(v2057)
  t485 = extract<15:8>(v2057)
  t486 = extract<63:56>(v2403)
  t487 = extract<55:48>(v2403)
  t488 = extract<47:40>(v2403)
  t489 = extract<39:32>(v2403)
  t490 = extract<31:24>(v2403)
  t491 = extract<23:16>(v2403)
  t492 = extract<15:8>(v2403)
  t493 = extract<63:56>(v2059)
  t494 = extract<55:48>(v2059)
  t495 = extract<47:40>(v2059)
  t496 = extract<39:32>(v2059)
  t497 = extract<31:24>(v2059)
  t498 = extract<23:16>(v2059)
  t499 = extract<15:8>(v2059)
  t500 = extract<63:56>(v2049)
  t501 = extract<55:48>(v2049)
  t502 = extract<47:40>(v2049)
  t503 = extract<39:32>(v2049)
  t504 = extract<31:24>(v2049)
  t505 = extract<23:16>(v2049)
  t506 = extract<15:8>(v2049)
  t507 = extract<63:56>(v3005)
  t508 = extract<55:48>(v3005)
  t509 = extract<47:40>(v3005)
  t510 = extract<39:32>(v3005)
  t511 = extract<31:24>(v3005)
  t512 = extract<23:16>(v3005)
  t513 = extract<15:8>(v3005)
  t514 = extract<63:56>(v3031)
  t515 = extract<55:48>(v3031)
  t516 = extract<47:40>(v3031)
  t517 = extract<39:32>(v3031)
  t518 = extract<31:24>(v3031)
  t519 = extract<23:16>(v3031)
  t520 = extract<15:8>(v3031)
  t521 = extract<63:56>(v3044)
  t522 = extract<55:48>(v3044)
  t523 = extract<47:40>(v3044)
  t524 = extract<39:32>(v3044)
  t525 = extract<31:24>(v3044)
  t526 = extract<23:16>(v3044)
  t527 = extract<15:8>(v3044)
  t528 = extract<63:56>(v3070)
  t529 = extract<55:48>(v3070)
  t530 = extract<47:40>(v3070)
  t531 = extract<39:32>(v3070)
  t532 = extract<31:24>(v3070)
  t533 = extract<23:16>(v3070)
  t534 = extract<15:8>(v3070)
  t535 = extract<63:56>(v3096)
  t536 = extract<55:48>(v3096)
  t537 = extract<47:40>(v3096)
  t538 = extract<39:32>(v3096)
  t539 = extract<31:24>(v3096)
  t540 = extract<23:16>(v3096)
  t541 = extract<15:8>(v3096)
  t542 = extract<63:56>(v3109)
  t543 = extract<55:48>(v3109)
  t544 = extract<47:40>(v3109)
  t545 = extract<39:32>(v3109)
  t546 = extract<31:24>(v3109)
  t547 = extract<23:16>(v3109)
  t548 = extract<15:8>(v3109)
  t549 = extract<63:56>(v3122)
  t550 = extract<55:48>(v3122)
  t551 = extract<47:40>(v3122)
  t552 = extract<39:32>(v3122)
  t553 = extract<31:24>(v3122)
  t554 = extract<23:16>(v3122)
  t555 = extract<15:8>(v3122)
  t556 = extract<63:56>(v3224)
  t557 = extract<55:48>(v3224)
  t558 = extract<47:40>(v3224)
  t559 = extract<39:32>(v3224)
  t560 = extract<31:24>(v3224)
  t561 = extract<23:16>(v3224)
  t562 = extract<15:8>(v3224)
  t563 = extract<63:56>(v3249)
  t564 = extract<55:48>(v3249)
  t565 = extract<47:40>(v3249)
  t566 = extract<39:32>(v3249)
  t567 = extract<31:24>(v3249)
  t568 = extract<23:16>(v3249)
  t569 = extract<15:8>(v3249)
  t570 = extract<63:56>(v3669)
  t571 = extract<55:48>(v3669)
  t572 = extract<47:40>(v3669)
  t573 = extract<39:32>(v3669)
  t574 = extract<31:24>(v3669)
  t575 = extract<23:16>(v3669)
  t576 = extract<15:8>(v3669)
  t577 = (v5711 - v5718)
  t578 = extract<63:56>(v5797)
  t579 = extract<55:48>(v5797)
  t580 = extract<47:40>(v5797)
  t581 = extract<39:32>(v5797)
  t582 = extract<31:24>(v5797)
  t583 = extract<23:16>(v5797)
  t584 = extract<15:8>(v5797)
  t585 = extract<63:56>(v6022)
  t586 = extract<55:48>(v6022)
  t587 = extract<47:40>(v6022)
  t588 = extract<39:32>(v6022)
  t589 = extract<31:24>(v6022)
  t590 = extract<23:16>(v6022)
  t591 = extract<15:8>(v6022)
  t592 = extract<63:56>((v3224 + v6120))
  t593 = extract<55:48>((v3224 + v6120))
  t594 = extract<47:40>((v3224 + v6120))
  t595 = extract<39:32>((v3224 + v6120))
  t596 = extract<31:24>((v3224 + v6120))
  t597 = extract<23:16>((v3224 + v6120))
  t598 = extract<15:8>((v3224 + v6120))
  t599 = (v3224 + v6120)
  t600 = extract<63:56>(v6585)
  t601 = extract<55:48>(v6585)
  t602 = extract<47:40>(v6585)
  t603 = extract<39:32>(v6585)
  t604 = extract<31:24>(v6585)
  t605 = extract<23:16>(v6585)
  t606 = extract<15:8>(v6585)
  t607 = extract<63:56>(v6620)
  t608 = extract<55:48>(v6620)
  t609 = extract<47:40>(v6620)
  t610 = extract<39:32>(v6620)
  t611 = extract<31:24>(v6620)
  t612 = extract<23:16>(v6620)
  t613 = extract<15:8>(v6620)
  t614 = extract<63:56>(v6802)
  t615 = extract<55:48>(v6802)
  t616 = extract<47:40>(v6802)
  t617 = extract<39:32>(v6802)
  t618 = extract<31:24>(v6802)
  t619 = extract<23:16>(v6802)
  t620 = extract<15:8>(v6802)
  t621 = extract<63:56>(v6968)
  t622 = extract<55:48>(v6968)
  t623 = extract<47:40>(v6968)
  t624 = extract<39:32>(v6968)
  t625 = extract<31:24>(v6968)
  t626 = extract<23:16>(v6968)
  t627 = extract<15:8>(v6968)
  t628 = extract<63:56>(v7003)
  t629 = extract<55:48>(v7003)
  t630 = extract<47:40>(v7003)
  t631 = extract<39:32>(v7003)
  t632 = extract<31:24>(v7003)
  t633 = extract<23:16>(v7003)
  t634 = extract<15:8>(v7003)
  t635 = extract<63:56>(v7092)
  t636 = extract<55:48>(v7092)
  t637 = extract<47:40>(v7092)
  t638 = extract<39:32>(v7092)
  t639 = extract<31:24>(v7092)
  t640 = extract<23:16>(v7092)
  t641 = extract<15:8>(v7092)
  t642 = extract<63:56>(v7510)
  t643 = extract<55:48>(v7510)
  t644 = extract<47:40>(v7510)
  t645 = extract<39:32>(v7510)
  t646 = extract<31:24>(v7510)
  t647 = extract<23:16>(v7510)
  t648 = extract<15:8>(v7510)
  t649 = extract<63:56>(v7537)
  t650 = extract<55:48>(v7537)
  t651 = extract<47:40>(v7537)
  t652 = extract<39:32>(v7537)
  t653 = extract<31:24>(v7537)
  t654 = extract<23:16>(v7537)
  t655 = extract<15:8>(v7537)
  t656 = extract<63:56>(v7610)
  t657 = extract<55:48>(v7610)
  t658 = extract<47:40>(v7610)
  t659 = extract<39:32>(v7610)
  t660 = extract<31:24>(v7610)
  t661 = extract<23:16>(v7610)
  t662 = extract<15:8>(v7610)
  t663 = extract<63:56>(v8069)
  t664 = extract<55:48>(v8069)
  t665 = extract<47:40>(v8069)
  t666 = extract<39:32>(v8069)
  t667 = extract<31:24>(v8069)
  t668 = extract<23:16>(v8069)
  t669 = extract<15:8>(v8069)
  t670 = extract<63:56>(v8082)
  t671 = extract<55:48>(v8082)
  t672 = extract<47:40>(v8082)
  t673 = extract<39:32>(v8082)
  t674 = extract<31:24>(v8082)
  t675 = extract<23:16>(v8082)
  t676 = extract<15:8>(v8082)
  t677 = extract<63:56>(v8108)
  t678 = extract<55:48>(v8108)
  t679 = extract<47:40>(v8108)
  t680 = extract<39:32>(v8108)
  t681 = extract<31:24>(v8108)
  t682 = extract<23:16>(v8108)
  t683 = extract<15:8>(v8108)
  t684 = extract<63:56>(v8147)
  t685 = extract<55:48>(v8147)
  t686 = extract<47:40>(v8147)
  t687 = extract<39:32>(v8147)
  t688 = extract<31:24>(v8147)
  t689 = extract<23:16>(v8147)
  t690 = extract<15:8>(v8147)
  t691 = extract<63:56>(v8186)
  t692 = extract<55:48>(v8186)
  t693 = extract<47:40>(v8186)
  t694 = extract<39:32>(v8186)
  t695 = extract<31:24>(v8186)
  t696 = extract<23:16>(v8186)
  t697 = extract<15:8>(v8186)
  t698 = extract<63:56>(v8199)
  t699 = extract<55:48>(v8199)
  t700 = extract<47:40>(v8199)
  t701 = extract<39:32>(v8199)
  t702 = extract<31:24>(v8199)
  t703 = extract<23:16>(v8199)
  t704 = extract<15:8>(v8199)
  t705 = extract<63:56>(v8238)
  t706 = extract<55:48>(v8238)
  t707 = extract<47:40>(v8238)
  t708 = extract<39:32>(v8238)
  t709 = extract<31:24>(v8238)
  t710 = extract<23:16>(v8238)
  t711 = extract<15:8>(v8238)
  t712 = extract<63:56>(v8663)
  t713 = extract<55:48>(v8663)
  t714 = extract<47:40>(v8663)
  t715 = extract<39:32>(v8663)
  t716 = extract<31:24>(v8663)
  t717 = extract<23:16>(v8663)
  t718 = extract<15:8>(v8663)
  t719 = extract<63:56>(v8680)
  t720 = extract<55:48>(v8680)
  t721 = extract<47:40>(v8680)
  t722 = extract<39:32>(v8680)
  t723 = extract<31:24>(v8680)
  t724 = extract<23:16>(v8680)
  t725 = extract<15:8>(v8680)
  t726 = extract<63:56>(v8695)
  t727 = extract<55:48>(v8695)
  t728 = extract<47:40>(v8695)
  t729 = extract<39:32>(v8695)
  t730 = extract<31:24>(v8695)
  t731 = extract<23:16>(v8695)
  t732 = extract<15:8>(v8695)
  t733 = extract<63:56>(v8714)
  t734 = extract<55:48>(v8714)
  t735 = extract<47:40>(v8714)
  t736 = extract<39:32>(v8714)
  t737 = extract<31:24>(v8714)
  t738 = extract<23:16>(v8714)
  t739 = extract<15:8>(v8714)
  t740 = extract<63:56>(v9204)
  t741 = extract<55:48>(v9204)
  t742 = extract<47:40>(v9204)
  t743 = extract<39:32>(v9204)
  t744 = extract<31:24>(v9204)
  t745 = extract<23:16>(v9204)
  t746 = extract<15:8>(v9204)
  t747 = (v9232 - v9223)
  t748 = extract<31:0>(v9239)
  t749 = (v9254 + zext<?>(v9248))
  t750 = (v9679 - 0x20)
  t751 = (extract<31:0>(v9239) + zext<?>(v9688))
  t752 = (extract<31:0>(v8082) * 0x94ce9fa1)
  t753 = (0xc138b1f8 & v9754)
  t754 = extract<31:0>((v9752 + v9755))
  t755 = (v9769 - v9761)
  t756 = (v9774 - v9761)
  t757 = (v9769 & 0x1fff)
  t758 = (v9783 & 0x1fff)
  t759 = (v9754 >> 0xd)
  t760 = (0x609c5 + v9837)
  t761 = (v9761 >> 0xc)
  t762 = (0x11f8 - extract<15:0>(v9801))
  t763 = (extract<15:0>(v9809) - extract<15:0>(v9801))
  t764 = (v9845 + extract<31:0>(v9879))
  t765 = (v9898 & 0x1fff)
  t766 = (v9898 - v9856)
  t767 = (v9917 - extract<31:0>(v9896))
  t768 = (0x1fff & v9926)
  t769 = (v9926 << 0xd)
  t770 = (v9943 | v9809)
  t771 = (v9754 >> 0x1a)
  t772 = (v9761 >> 0x19)
  t773 = (0x9c5 - extract<15:0>(v9909))
  t774 = (v9837 + extract<31:0>(v9879))
  t775 = (v9992 & 0x1fff)
  t776 = (extract<15:0>(v9935) - extract<15:0>(v9909))
  t777 = (v9856 + extract<31:0>(v9896))
  t778 = -(v10034)
  t779 = (v10043 & 0x1fff)
  t780 = (v9951 & 0x3ffffff)
  t781 = (((extract<7:0>(v9966) + 0x30) + (((((~(v9873) & ~(v9877)) == 1) ? 0x1 : 0x0) & ((v10006 == 1) ? 0x1 : 0x0)) | (((~(v9984) & ~(v9988)) == 1) ? 0x1 : 0x0))) - ((((((~(v9890) & ~(v9894)) == 1) ? 0x1 : 0x0) & ((v10057 == 1) ? 0x1 : 0x0)) | (((~(v10026) & ~(v10030)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v9974)))
  t782 = zext<?>(v10115)
  t783 = (v10116 << 0x1a)
  t784 = (v10107 | v10119)
  t785 = extract<63:56>(v10402)
  t786 = extract<55:48>(v10402)
  t787 = extract<47:40>(v10402)
  t788 = extract<39:32>(v10402)
  t789 = extract<31:24>(v10402)
  t790 = extract<23:16>(v10402)
  t791 = extract<15:8>(v10402)
  t792 = extract<63:56>(v11178)
  t793 = extract<55:48>(v11178)
  t794 = extract<47:40>(v11178)
  t795 = extract<39:32>(v11178)
  t796 = extract<31:24>(v11178)
  t797 = extract<23:16>(v11178)
  t798 = extract<15:8>(v11178)
  t799 = (extract<31:0>(v11125) & 0x1)
  t800 = extract<63:56>(v11329)
  t801 = extract<55:48>(v11329)
  t802 = extract<47:40>(v11329)
  t803 = extract<39:32>(v11329)
  t804 = extract<31:24>(v11328)
  t805 = extract<23:16>(v11328)
  t806 = extract<15:8>(v11328)
  t807 = (v11399 - v11406)
  t808 = ((v11414 == 1) ? 0x1 : 0x0)
  t809 = (v11471 - v11478)
  t810 = ((v11486 == 1) ? 0x1 : 0x0)
  t811 = extract<31:24>(v10127)
  t812 = extract<23:16>(v10127)
  t813 = extract<15:8>(v10127)
  t814 = (v11556 - v11563)
  t815 = ((v11571 == 1) ? 0x1 : 0x0)
  t816 = ((((v11486 == 1) ? 0x1 : 0x0) & ((v11414 == 1) ? 0x1 : 0x0)) & ((v11571 == 1) ? 0x1 : 0x0))
  t817 = zext<?>(v11719)
  t818 = extract<63:56>(v11745)
  t819 = extract<55:48>(v11745)
  t820 = extract<47:40>(v11745)
  t821 = extract<39:32>(v11745)
  t822 = extract<31:24>(v11745)
  t823 = extract<23:16>(v11745)
  t824 = extract<15:8>(v11745)
  t825 = extract<31:0>((0x1 + v11768))
  t826 = extract<63:56>(v11798)
  t827 = extract<55:48>(v11798)
  t828 = extract<47:40>(v11798)
  t829 = extract<39:32>(v11798)
  t830 = extract<31:24>((0x1 + v11768))
  t831 = extract<23:16>((0x1 + v11768))
  t832 = extract<15:8>((0x1 + v11768))
  t833 = (extract<31:0>(v11787) & v11797)
  t834 = extract<31:0>(v11929)
  t835 = (v11936 | extract<31:0>(v11922))
  t836 = (v11892 - v11899)
  t837 = (v11906 - v11899)
  t838 = (v11913 - v11981)
  t839 = ((extract<31:0>(v11979) + v11939) + zext<?>(v11990))
  t840 = (extract<31:0>(v11929) + extract<31:0>(v11922))
  t841 = (v11913 - v11906)
  t842 = ((v12005 + extract<31:0>(v11962)) + zext<?>(v12016))
  t843 = (v12022 - v11996)
  t844 = extract<31:0>(v12229)
  t845 = (extract<31:0>(v12521) & 0x297594)
  t846 = (v12499 - v12492)
  t847 = (extract<31:0>(v12551) | v12528)
  t848 = (v12492 - v12457)
  t849 = extract<63:56>(v12571)
  t850 = extract<55:48>(v12571)
  t851 = extract<47:40>(v12571)
  t852 = extract<39:32>(v12571)
  t853 = extract<31:24>(v12571)
  t854 = extract<23:16>(v12571)
  t855 = extract<15:8>(v12571)
  t856 = extract<63:56>(v12394)
  t857 = extract<55:48>(v12394)
  t858 = extract<47:40>(v12394)
  t859 = extract<39:32>(v12394)
  t860 = extract<31:24>(v12394)
  t861 = extract<23:16>(v12394)
  t862 = extract<15:8>(v12394)
  t863 = (extract<31:0>(v12512) + zext<?>(v12563))
  t864 = (v12595 - v12553)
  t865 = (v12604 + 0x14baca)
  t866 = extract<63:56>(v12816)
  t867 = extract<55:48>(v12816)
  t868 = extract<47:40>(v12816)
  t869 = extract<39:32>(v12816)
  t870 = extract<31:24>(v12816)
  t871 = extract<23:16>(v12816)
  t872 = extract<15:8>(v12816)
  t873 = extract<63:56>(v12914)
  t874 = extract<55:48>(v12914)
  t875 = extract<47:40>(v12914)
  t876 = extract<39:32>(v12914)
  t877 = extract<31:24>(v12914)
  t878 = extract<23:16>(v12914)
  t879 = extract<15:8>(v12914)
  t880 = extract<63:56>(v12945)
  t881 = extract<55:48>(v12945)
  t882 = extract<47:40>(v12945)
  t883 = extract<39:32>(v12945)
  t884 = extract<31:24>(v12945)
  t885 = extract<23:16>(v12945)
  t886 = extract<15:8>(v12945)
  t887 = extract<63:56>(v13123)
  t888 = extract<55:48>(v13123)
  t889 = extract<47:40>(v13123)
  t890 = extract<39:32>(v13123)
  t891 = extract<31:24>(v13123)
  t892 = extract<23:16>(v13123)
  t893 = extract<15:8>(v13123)
  t894 = extract<63:56>(v13327)
  t895 = extract<55:48>(v13327)
  t896 = extract<47:40>(v13327)
  t897 = extract<39:32>(v13327)
  t898 = extract<31:24>(v13327)
  t899 = extract<23:16>(v13327)
  t900 = extract<15:8>(v13327)
  t901 = extract<63:56>(v13481)
  t902 = extract<55:48>(v13481)
  t903 = extract<47:40>(v13481)
  t904 = extract<39:32>(v13481)
  t905 = extract<31:24>(v13481)
  t906 = extract<23:16>(v13481)
  t907 = extract<15:8>(v13481)
  t908 = ((((v11571 == 1) ? 0x1 : 0x0) & ((v11486 == 1) ? 0x1 : 0x0)) & ((v11414 == 1) ? 0x1 : 0x0))
  t909 = zext<?>(v13961)
  t910 = (v13962 | 0x7666eb5b)
  t911 = extract<63:56>(v13441)
  t912 = extract<55:48>(v13441)
  t913 = extract<47:40>(v13441)
  t914 = extract<39:32>(v13441)
  t915 = extract<31:24>(v13441)
  t916 = extract<23:16>(v13441)
  t917 = extract<15:8>(v13441)
  t918 = extract<63:56>(v14106)
  t919 = extract<55:48>(v14106)
  t920 = extract<47:40>(v14106)
  t921 = extract<39:32>(v14106)
  t922 = extract<31:24>(v14106)
  t923 = extract<23:16>(v14106)
  t924 = extract<15:8>(v14106)
  t925 = extract<63:56>(v14161)
  t926 = extract<55:48>(v14161)
  t927 = extract<47:40>(v14161)
  t928 = extract<39:32>(v14161)
  t929 = extract<31:24>(v14161)
  t930 = extract<23:16>(v14161)
  t931 = extract<15:8>(v14161)
  t932 = extract<63:56>(v14492)
  t933 = extract<55:48>(v14492)
  t934 = extract<47:40>(v14492)
  t935 = extract<39:32>(v14492)
  t936 = extract<31:24>(v14492)
  t937 = extract<23:16>(v14492)
  t938 = extract<15:8>(v14492)
  t939 = extract<63:56>(v14541)
  t940 = extract<55:48>(v14541)
  t941 = extract<47:40>(v14541)
  t942 = extract<39:32>(v14541)
  t943 = extract<31:24>(v14541)
  t944 = extract<23:16>(v14541)
  t945 = extract<15:8>(v14541)
  t946 = extract<63:56>(v14741)
  t947 = extract<55:48>(v14741)
  t948 = extract<47:40>(v14741)
  t949 = extract<39:32>(v14741)
  t950 = extract<31:24>(v14741)
  t951 = extract<23:16>(v14741)
  t952 = extract<15:8>(v14741)
  t953 = extract<63:56>(v14717)
  t954 = extract<55:48>(v14717)
  t955 = extract<47:40>(v14717)
  t956 = extract<39:32>(v14717)
  t957 = extract<31:24>(v14717)
  t958 = extract<23:16>(v14717)
  t959 = extract<15:8>(v14717)
  t960 = extract<63:56>(v14739)
  t961 = extract<55:48>(v14739)
  t962 = extract<47:40>(v14739)
  t963 = extract<39:32>(v14739)
  t964 = extract<31:24>(v14739)
  t965 = extract<23:16>(v14739)
  t966 = extract<15:8>(v14739)
  t967 = extract<63:56>(v14715)
  t968 = extract<55:48>(v14715)
  t969 = extract<47:40>(v14715)
  t970 = extract<39:32>(v14715)
  t971 = extract<31:24>(v14715)
  t972 = extract<23:16>(v14715)
  t973 = extract<15:8>(v14715)
  t974 = extract<63:56>(v14725)
  t975 = extract<55:48>(v14725)
  t976 = extract<47:40>(v14725)
  t977 = extract<39:32>(v14725)
  t978 = extract<31:24>(v14725)
  t979 = extract<23:16>(v14725)
  t980 = extract<15:8>(v14725)
  t981 = extract<63:56>(v14757)
  t982 = extract<55:48>(v14757)
  t983 = extract<47:40>(v14757)
  t984 = extract<39:32>(v14757)
  t985 = extract<31:24>(v14757)
  t986 = extract<23:16>(v14757)
  t987 = extract<15:8>(v14757)
  t988 = extract<63:56>(v14747)
  t989 = extract<55:48>(v14747)
  t990 = extract<47:40>(v14747)
  t991 = extract<39:32>(v14747)
  t992 = extract<31:24>(v14747)
  t993 = extract<23:16>(v14747)
  t994 = extract<15:8>(v14747)
  t995 = extract<63:56>(v14755)
  t996 = extract<55:48>(v14755)
  t997 = extract<47:40>(v14755)
  t998 = extract<39:32>(v14755)
  t999 = extract<31:24>(v14755)
  t1000 = extract<23:16>(v14755)
  t1001 = extract<15:8>(v14755)
  t1002 = extract<63:56>(v14939)
  t1003 = extract<55:48>(v14939)
  t1004 = extract<47:40>(v14939)
  t1005 = extract<39:32>(v14939)
  t1006 = extract<31:24>(v14939)
  t1007 = extract<23:16>(v14939)
  t1008 = extract<15:8>(v14939)
  t1009 = -(v14889)
  t1010 = extract<63:56>(v15004)
  t1011 = extract<55:48>(v15004)
  t1012 = extract<47:40>(v15004)
  t1013 = extract<39:32>(v15004)
  t1014 = extract<31:24>(v15004)
  t1015 = extract<23:16>(v15004)
  t1016 = extract<15:8>(v15004)
  t1017 = (extract<31:0>(v14939) * 0x725ec43e)
  t1018 = (v15095 ^ 0x6e38c555)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141a15e59: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1424a0b19: mov rbp, rsp
    rbp = v2809;

    // 0x1424a0b23: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x1424a0b2b: mov rdi, qword ptr [r12 + 0x1b0]
    rdi = v2770;

    // 0x1424a0b62: mov rax, rdi
    rax = v2833;

    // 0x1424a0b99: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0bac: imul r8, r13
    r8 = v2918;

    // 0x1424a0bd0: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1424a0be6: add r11, qword ptr [r12 + 0x108]
    r11 = v2969;

    // 0x1424a0bf5: mov r8, qword ptr [r12]
    r8 = v2710;

    // 0x1424a0c00: mov r8, qword ptr [r12 + 8]
    r8 = v2048;

    // 0x1424a0c12: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1424a0c1e: mov r8, qword ptr [r12 + 0x88]
    r8 = v2058;

    // 0x1424a0c2d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1424a0c39: mov r8, qword ptr [r12 + 0xf8]
    r8 = v2053;

    // 0x1424a0c57: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1424a0c66: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1424a0c75: mov r11, qword ptr [r12 + 0x170]
    r11 = v2049;

    // 0x1424a0c84: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2729;

    // 0x1424a0c90: mov r15, qword ptr [r12 + 0x1a0]
    r15 = v2742;

    // 0x1424a0c98: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v2755;

    // 0x1424a0ca4: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1424a0cc4: mov rsi, r15
    rsi = v3148;

    // 0x1424a0ccb: sub r11, r15
    r11 = t1;

    // 0x1424a0cce: imul r11, rbx
    r11 = v3216;

    // 0x1424a0ce7: imul r8, r11
    r8 = t2;

    // 0x1424a0ceb: add r8, rsi
    r8 = t3;

    // 0x1424a0cee: mov r11, r8
    r11 = v3249;

    // 0x1424a0d05: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0d18: imul r8, r13
    r8 = v3291;

    // 0x1424a0d2c: mov rsi, qword ptr [rdi + rsi]
    rsi = v2957;

    // 0x1424a0d44: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0d57: imul r8, r13
    r8 = v3355;

    // 0x1424a0d6b: mov rsi, qword ptr [rdi + rsi]
    rsi = v2957;

    // 0x1424a0d83: mov rdi, rdx
    rdi = v2904;

    // 0x1424a0d96: imul r8, r13
    r8 = v3419;

    // 0x1424a0daa: mov r8, qword ptr [rdi + rsi]
    r8 = v2957;

    // 0x1424a0dbb: mov rsi, rdx
    rsi = v2904;

    // 0x1424a0dce: imul rdi, r13
    rdi = v3472;

    // 0x1424a0de9: mov rsi, rdx
    rsi = v2904;

    // 0x1424a0dfc: imul rdi, r13
    rdi = v3532;

    // 0x1424a0e17: mov rsi, rdx
    rsi = v2904;

    // 0x1424a0e2a: imul rdi, r13
    rdi = v3592;

    // 0x1424a0e5c: add rcx, r11
    rcx = t4;

    // 0x1424a0e66: imul rsi, r13
    rsi = v3661;

    // 0x1424a0ec4: add r15, rcx
    r15 = v3795;

    // 0x1424a0ed1: mov rsi, rax
    rsi = v2871;

    // 0x1424a0ede: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v2831;

    // 0x1424a0f2a: mov rdi, r8
    rdi = v3449;

    // 0x1424a0f34: mov rcx, rdi
    rcx = v3916;

    // 0x1424a0f3b: mov rdx, rdi
    rdx = v3916;

    // 0x1424a0f42: shr rdx, cl
    rdx = v3931;

    // 0x1424a0f52: mov r11, r8
    r11 = v3449;

    // 0x1424a0f5c: mov rcx, r11
    rcx = v3963;

    // 0x1424a0f63: mov rdi, r11
    rdi = v3963;

    // 0x1424a0f85: mov r11, r8
    r11 = v3449;

    // 0x1424a0f8f: mov rcx, r11
    rcx = v4025;

    // 0x1424a0f96: mov r14, r11
    r14 = v4025;

    // 0x1424a0fce: mov r10, r8
    r10 = v3449;

    // 0x1424a0fdf: mov rcx, r10
    rcx = v4113;

    // 0x1424a0fe6: mov r14, r10
    r14 = v4113;

    // 0x1424a1007: mov r9, qword ptr [rbp - 0x20]
    r9 = v3018;

    // 0x1424a103c: mov r14, r8
    r14 = v3449;

    // 0x1424a1046: mov rcx, r14
    rcx = v4249;

    // 0x1424a1054: mov r12, r14
    r12 = v4249;

    // 0x1424a1083: mov r8, rcx
    r8 = v4328;

    // 0x1424a1090: mov rsi, qword ptr [rbp - 0x28]
    rsi = v3135;

    // 0x1424a1094: mov r11, rsi
    r11 = v4336;

    // 0x1424a109e: mov rcx, r11
    rcx = v4347;

    // 0x1424a10a5: mov rdx, r11
    rdx = v4347;

    // 0x1424a10b9: mov r12, rsi
    r12 = v4336;

    // 0x1424a10bc: mov rbx, rsi
    rbx = v4336;

    // 0x1424a10c6: mov rcx, r12
    rcx = v4389;

    // 0x1424a10cd: mov rsi, r12
    rsi = v4389;

    // 0x1424a10ff: mov r11, rbx
    r11 = v4380;

    // 0x1424a1109: mov rcx, r11
    rcx = v4467;

    // 0x1424a1110: mov r14, r11
    r14 = v4467;

    // 0x1424a1131: mov r9, qword ptr [rbp - 0xa0]
    r9 = v2871;

    // 0x1424a1145: mov rdx, r8
    rdx = v4332;

    // 0x1424a1152: mov r10, r8
    r10 = v4558;

    // 0x1424a1166: sub r8, rdx
    r8 = v4579;

    // 0x1424a1170: imul r8, rax
    r8 = v4589;

    // 0x1424a1185: mov r14, rbx
    r14 = v4380;

    // 0x1424a118f: mov rcx, r14
    rcx = v4621;

    // 0x1424a1196: mov r12, r14
    r12 = v4621;

    // 0x1424a11bf: mov rdx, rax
    rdx = v4692;

    // 0x1424a11d0: mov r11, rbx
    r11 = v4380;

    // 0x1424a11da: mov rcx, r11
    rcx = v4709;

    // 0x1424a11e1: mov r14, r11
    r14 = v4709;

    // 0x1424a11eb: mov rcx, rdx
    rcx = v4694;

    // 0x1424a1208: mov rdx, r10
    rdx = v4566;

    // 0x1424a1222: mov rbx, rax
    rbx = v4815;

    // 0x1424a1239: mov rdi, r9
    rdi = v4523;

    // 0x1424a124d: mov r14, qword ptr [rbp - 0x10]
    r14 = v3057;

    // 0x1424a1251: mov r12, r14
    r12 = v4855;

    // 0x1424a1254: xor r12, rsi
    r12 = v4853;

    // 0x1424a125b: mov rcx, r12
    rcx = v4866;

    // 0x1424a1262: mov r11, r12
    r11 = v4866;

    // 0x1424a1279: mov rax, r14
    rax = v4855;

    // 0x1424a127c: xor rax, r13
    rax = v4902;

    // 0x1424a1283: mov rcx, rax
    rcx = v4913;

    // 0x1424a128a: mov r12, rax
    r12 = v4913;

    // 0x1424a12ac: mov rsi, r14
    rsi = v4855;

    // 0x1424a12af: xor rsi, rax
    rsi = v4964;

    // 0x1424a12b6: mov rcx, rsi
    rcx = v4975;

    // 0x1424a12bd: mov r13, rsi
    r13 = v4975;

    // 0x1424a12f8: mov rsi, r14
    rsi = v4855;

    // 0x1424a12fb: mov r9, r14
    r9 = v4855;

    // 0x1424a12fe: xor rsi, rax
    rsi = v5047;

    // 0x1424a1305: mov rcx, rsi
    rcx = v5060;

    // 0x1424a130c: mov r13, rsi
    r13 = v5060;

    // 0x1424a132f: mov r14, rdi
    r14 = v4841;

    // 0x1424a1335: sub rdx, rbx
    rdx = v4789;

    // 0x1424a134f: imul rdi, rcx
    rdi = v5137;

    // 0x1424a1363: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3492;

    // 0x1424a1367: mov rax, qword ptr [rax + rcx]
    rax = v2957;

    // 0x1424a137c: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3552;

    // 0x1424a1380: mov rax, qword ptr [rax + rcx]
    rax = v2957;

    // 0x1424a1395: mov rcx, qword ptr [rbp - 0x50]
    rcx = v3623;

    // 0x1424a1399: mov rax, qword ptr [rax + rcx]
    rax = v2957;

    // 0x1424a13ab: mov rax, qword ptr [rax + r15]
    rax = v2957;

    // 0x1424a13bd: mov rcx, qword ptr [rbp - 0x30]
    rcx = v4192;

    // 0x1424a13d3: xor r9, rax
    r9 = v5259;

    // 0x1424a13da: mov rcx, r9
    rcx = v5268;

    // 0x1424a13e1: mov r15, r9
    r15 = v5268;

    // 0x1424a13eb: mov rcx, qword ptr [rbp - 0x40]
    rcx = v3886;

    // 0x1424a13ef: mov rsi, qword ptr [rbp - 0x38]
    rsi = v4207;

    // 0x1424a1424: lea rax, [rdi + r11]
    rax = v5158;

    // 0x1424a142f: mov rcx, rdx
    rcx = v5127;

    // 0x1424a144c: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3109;

    // 0x1424a1453: mov r15, rsi
    r15 = v5418;

    // 0x1424a1456: xor r15, rbx
    r15 = t5;

    // 0x1424a1459: imul r15, rbx
    r15 = t6;

    // 0x1424a145d: mov rcx, r15
    rcx = v5429;

    // 0x1424a1460: shr rcx, 0x3c
    rcx = t7;

    // 0x1424a1464: mov r9, r15
    r9 = v5429;

    // 0x1424a1467: shr r9, 0x20
    r9 = t8;

    // 0x1424a146b: shr r9, cl
    r9 = t9;

    // 0x1424a146e: xor r9, r15
    r9 = t10;

    // 0x1424a147b: mov r13, rsi
    r13 = v5418;

    // 0x1424a147e: xor r13, r12
    r13 = t11;

    // 0x1424a1481: imul r13, r12
    r13 = t12;

    // 0x1424a1485: mov rcx, r13
    rcx = v5476;

    // 0x1424a1488: shr rcx, 0x3c
    rcx = t13;

    // 0x1424a148c: mov r15, r13
    r15 = v5476;

    // 0x1424a148f: shr r15, 0x20
    r15 = t14;

    // 0x1424a1493: shr r15, cl
    r15 = t15;

    // 0x1424a1496: imul r9, rbx
    r9 = t16;

    // 0x1424a149a: xor r15, r13
    r15 = t17;

    // 0x1424a149d: imul r15, r12
    r15 = t18;

    // 0x1424a14a1: xor r15, r9
    r15 = t19;

    // 0x1424a14ae: mov r12, rsi
    r12 = v5418;

    // 0x1424a14b1: xor r12, rbx
    r12 = t20;

    // 0x1424a14b4: imul r12, rbx
    r12 = t21;

    // 0x1424a14b8: mov rcx, r12
    rcx = v5538;

    // 0x1424a14bb: shr rcx, 0x3c
    rcx = t22;

    // 0x1424a14bf: mov r13, r12
    r13 = v5538;

    // 0x1424a14c2: shr r13, 0x20
    r13 = t23;

    // 0x1424a14c6: shr r13, cl
    r13 = t24;

    // 0x1424a14d3: xor rcx, r15
    rcx = t25;

    // 0x1424a14d6: xor r13, r12
    r13 = t26;

    // 0x1424a14d9: imul r13, rbx
    r13 = t27;

    // 0x1424a14dd: xor r13, r9
    r13 = t28;

    // 0x1424a14ea: xor rbx, r13
    rbx = t29;

    // 0x1424a14f8: mov r12, qword ptr [rbp - 0x48]
    r12 = v3723;

    // 0x1424a150b: or rbx, rcx
    rbx = t30;

    // 0x1424a150e: sete bl
    rbx = t31;

    // 0x1424a1511: and bl, r12b
    rbx = t32;

    // 0x1424a151e: mov r12, rsi
    r12 = v5418;

    // 0x1424a1521: xor r12, r15
    r12 = t33;

    // 0x1424a1524: imul r12, r15
    r12 = t34;

    // 0x1424a1528: mov rcx, r12
    rcx = v5671;

    // 0x1424a152b: shr rcx, 0x3c
    rcx = t35;

    // 0x1424a152f: mov r13, r12
    r13 = v5671;

    // 0x1424a1532: shr r13, 0x20
    r13 = t36;

    // 0x1424a1536: shr r13, cl
    r13 = t37;

    // 0x1424a1539: xor r13, r12
    r13 = t38;

    // 0x1424a153c: imul r13, r15
    r13 = t39;

    // 0x1424a1540: xor r13, r9
    r13 = t40;

    // 0x1424a1552: sete al
    rax = t41;

    // 0x1424a1555: mov r13, rax
    r13 = v5735;

    // 0x1424a1562: xor rsi, r15
    rsi = t42;

    // 0x1424a1565: imul rsi, r15
    rsi = t43;

    // 0x1424a1569: mov rcx, rsi
    rcx = v5748;

    // 0x1424a156c: shr rcx, 0x3c
    rcx = t44;

    // 0x1424a1570: mov rax, rsi
    rax = v5748;

    // 0x1424a1573: shr rax, 0x20
    rax = t45;

    // 0x1424a1577: shr rax, cl
    rax = t46;

    // 0x1424a1580: xor rax, rsi
    rax = t47;

    // 0x1424a1583: imul rax, r15
    rax = t48;

    // 0x1424a1587: xor rax, r9
    rax = t49;

    // 0x1424a158e: add rdx, rax
    rdx = t50;

    // 0x1424a1591: sub rdx, rdi
    rdx = t51;

    // 0x1424a1594: sub rdx, r11
    rdx = v5823;

    // 0x1424a1597: sub rdx, r10
    rdx = v5831;

    // 0x1424a15a4: add rcx, rdx
    rcx = t52;

    // 0x1424a15a7: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v2992;

    // 0x1424a15ae: mov r12, qword ptr [rbp - 0xf8]
    r12 = v4332;

    // 0x1424a15b5: lea rax, [r12 + rsi]
    rax = v5857;

    // 0x1424a15c0: add r8, qword ptr [rbp - 0xe8]
    r8 = v5874;

    // 0x1424a15ce: add r8, r10
    r8 = v5890;

    // 0x1424a15e9: add rax, rcx
    rax = v5908;

    // 0x1424a15ec: mov rdi, rax
    rdi = v5931;

    // 0x1424a1600: mov rdx, qword ptr [rbp - 0x68]
    rdx = v3005;

    // 0x1424a1604: sub rdx, rax
    rdx = t53;

    // 0x1424a1611: add rcx, rdx
    rcx = t54;

    // 0x1424a1614: mov dl, byte ptr [rbp - 0x60]
    rdx = t55;

    // 0x1424a161b: or dl, r8b
    rdx = t56;

    // 0x1424a1624: or rdx, r13
    rdx = v5994;

    // 0x1424a1627: imul rdx, rcx
    rdx = v5973;

    // 0x1424a1638: add rcx, rdx
    rcx = t57;

    // 0x1424a163b: mov rax, qword ptr [rbp - 0xa8]
    rax = v2673;

    // 0x1424a1653: mov rax, qword ptr [rbp - 0x10]
    rax = v3057;

    // 0x1424a1669: mov r15, rax
    r15 = v6056;

    // 0x1424a1677: mov r10, qword ptr [rbp - 0x28]
    r10 = v3135;

    // 0x1424a167e: imul rax, qword ptr [rbp - 0x70]
    rax = v6094;

    // 0x1424a1694: mov rax, qword ptr [rbp - 0x78]
    rax = v3148;

    // 0x1424a16bd: mov r13, qword ptr [rbp - 0x128]
    r13 = v4527;

    // 0x1424a16c4: imul rdx, r13
    rdx = v6161;

    // 0x1424a16e3: mov rax, qword ptr [rbp - 0xd0]
    rax = v2965;

    // 0x1424a16ed: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4558;

    // 0x1424a1704: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3150;

    // 0x1424a170b: sub rcx, r12
    rcx = v6255;

    // 0x1424a170e: imul rdx, r13
    rdx = v6245;

    // 0x1424a1740: mov r8, qword ptr [rbp - 0xb0]
    r8 = v5145;

    // 0x1424a174c: mov r12, qword ptr [rbp - 0x20]
    r12 = v3018;

    // 0x1424a1750: mov r14, qword ptr [rbp - 0x100]
    r14 = v5180;

    // 0x1424a175a: mov rsi, qword ptr [rbp - 0x90]
    rsi = v4740;

    // 0x1424a1761: mov rcx, rsi
    rcx = v6346;

    // 0x1424a1764: or rcx, qword ptr [rbp - 0x18]
    rcx = v5312;

    // 0x1424a176e: or rdx, rcx
    rdx = v6359;

    // 0x1424a1771: mov rax, rcx
    rax = v6350;

    // 0x1424a1774: or rax, r8
    rax = v6323;

    // 0x1424a1777: add r11, r15
    r11 = v6077;

    // 0x1424a178c: mov r11, qword ptr [rbp - 0x108]
    r11 = v5229;

    // 0x1424a1796: imul r8, r13
    r8 = v6409;

    // 0x1424a17a0: mov rcx, rsi
    rcx = v6346;

    // 0x1424a17ab: mov rsi, qword ptr [rbp - 0x10]
    rsi = v6204;

    // 0x1424a17ca: or rcx, r13
    rcx = v6169;

    // 0x1424a17d4: mov rsi, qword ptr [rbp - 0x30]
    rsi = v5627;

    // 0x1424a17d8: or r13, rsi
    r13 = v6169;

    // 0x1424a17db: mov r10, qword ptr [rbp - 0xf0]
    r10 = v5779;

    // 0x1424a17e2: or r13, r10
    r13 = v6521;

    // 0x1424a17e8: imul r12, r13
    r12 = v6338;

    // 0x1424a17ef: mov r9, qword ptr [rbp - 0xa8]
    r9 = v2673;

    // 0x1424a17fa: mov r12, qword ptr [rbp - 0x158]
    r12 = v3031;

    // 0x1424a1801: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5214;

    // 0x1424a1805: sub r12, rcx
    r12 = t58;

    // 0x1424a1808: imul r12, r13
    r12 = v6573;

    // 0x1424a180c: add r12, rcx
    r12 = t59;

    // 0x1424a1813: mov r12, qword ptr [rbp - 0x168]
    r12 = v3044;

    // 0x1424a181a: mov rcx, qword ptr [rbp - 0x130]
    rcx = v3449;

    // 0x1424a1821: sub r12, rcx
    r12 = t60;

    // 0x1424a1824: imul r12, r13
    r12 = v6608;

    // 0x1424a1828: add r12, rcx
    r12 = t61;

    // 0x1424a1847: imul r12, r13
    r12 = v6648;

    // 0x1424a1859: mov r12, r9
    r12 = v6556;

    // 0x1424a185c: add r15, r11
    r15 = v6407;

    // 0x1424a185f: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6058;

    // 0x1424a1863: mov r9, qword ptr [rbp - 0x78]
    r9 = v6390;

    // 0x1424a1867: add rcx, r9
    rcx = v6687;

    // 0x1424a186a: sub rbx, r9
    rbx = v6088;

    // 0x1424a186d: sub r15, r9
    r15 = v6677;

    // 0x1424a1874: add rcx, rax
    rcx = v6713;

    // 0x1424a1877: sub r15, rax
    r15 = v6705;

    // 0x1424a187a: sub rbx, rax
    rbx = v6697;

    // 0x1424a187d: mov r11, rsi
    r11 = v6519;

    // 0x1424a1884: add rcx, r15
    rcx = v6743;

    // 0x1424a1887: sub rbx, r15
    rbx = v6733;

    // 0x1424a188e: add rbx, rcx
    rbx = v6747;

    // 0x1424a1899: mov rax, qword ptr [rbp - 0x170]
    rax = v3070;

    // 0x1424a18a0: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5197;

    // 0x1424a18a7: sub rax, rcx
    rax = t62;

    // 0x1424a18aa: imul rax, r13
    rax = v6790;

    // 0x1424a18ae: add rax, rcx
    rax = t63;

    // 0x1424a18d4: mov r14, qword ptr [rbp - 0xd0]
    r14 = v2965;

    // 0x1424a18ec: mov rsi, r11
    rsi = v6741;

    // 0x1424a18ef: mov rbx, r11
    rbx = v6741;

    // 0x1424a18f2: or rsi, r10
    rsi = v6528;

    // 0x1424a18f5: or rsi, rdx
    rsi = v6366;

    // 0x1424a18f8: imul rax, rsi
    rax = v6823;

    // 0x1424a1918: mov r11, qword ptr [rbp - 0x188]
    r11 = v3083;

    // 0x1424a192f: imul rdi, rsi
    rdi = v6911;

    // 0x1424a194b: mov rax, qword ptr [rbp - 0x190]
    rax = v3096;

    // 0x1424a1952: mov rsi, qword ptr [rbp - 0x160]
    rsi = v3321;

    // 0x1424a1959: sub rax, rsi
    rax = t64;

    // 0x1424a195c: imul rax, r13
    rax = v6956;

    // 0x1424a1960: add rax, rsi
    rax = t65;

    // 0x1424a196b: mov rax, qword ptr [rbp - 0xb8]
    rax = v3109;

    // 0x1424a1972: mov rsi, qword ptr [rbp - 0x150]
    rsi = v3385;

    // 0x1424a1979: sub rax, rsi
    rax = t66;

    // 0x1424a197c: imul rax, r13
    rax = v6991;

    // 0x1424a1980: add rax, rsi
    rax = t67;

    // 0x1424a198b: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3249;

    // 0x1424a1992: add rdi, qword ptr [rbp - 0x178]
    rdi = t68;

    // 0x1424a19a3: imul rax, qword ptr [rbp - 0xd8]
    rax = t69;

    // 0x1424a19ab: imul rdx, rdi
    rdx = v7024;

    // 0x1424a19af: mov rsi, qword ptr [rbp - 0x148]
    rsi = v3669;

    // 0x1424a19b6: sub rsi, rdx
    rsi = t70;

    // 0x1424a19b9: sub rdi, rdx
    rdi = t71;

    // 0x1424a19bc: add rax, rdx
    rax = t72;

    // 0x1424a19c3: sub rdi, rsi
    rdi = v7052;

    // 0x1424a19c6: add rax, rsi
    rax = v7060;

    // 0x1424a19cd: add rax, rdi
    rax = v7080;

    // 0x1424a19e2: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v2992;

    // 0x1424a19ef: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6439;

    // 0x1424a19f3: add r8, rcx
    r8 = v6421;

    // 0x1424a19f6: sub rdx, rcx
    rdx = v7123;

    // 0x1424a1a06: mov r11, qword ptr [rbp - 0xb0]
    r11 = v5145;

    // 0x1424a1a0d: imul rsi, r11
    rsi = v7151;

    // 0x1424a1a11: mov rcx, qword ptr [rbp - 0x58]
    rcx = v5341;

    // 0x1424a1a28: add rdx, qword ptr [rbp - 0x38]
    rdx = t73;

    // 0x1424a1a2f: sub rdx, rsi
    rdx = t74;

    // 0x1424a1a32: mov r9, qword ptr [rbp - 0x18]
    r9 = v5312;

    // 0x1424a1a3a: add r8, rdi
    r8 = v7201;

    // 0x1424a1a3d: sub rdx, rdi
    rdx = v7209;

    // 0x1424a1a4a: add rsi, rdx
    rsi = t75;

    // 0x1424a1a51: add rsi, r8
    rsi = v7223;

    // 0x1424a1a5c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v6171;

    // 0x1424a1a71: add rcx, qword ptr [rbp - 0x10]
    rcx = v7284;

    // 0x1424a1a7d: mov rcx, qword ptr [rbp - 0x40]
    rcx = v5861;

    // 0x1424a1a88: mov rdx, rcx
    rdx = v7321;

    // 0x1424a1a98: add rcx, qword ptr [rbp - 0x88]
    rcx = v7333;

    // 0x1424a1aa7: add rax, qword ptr [rbp - 0x20]
    rax = v7115;

    // 0x1424a1abd: mov r8, qword ptr [rbp - 0x90]
    r8 = v6501;

    // 0x1424a1ac4: imul rax, r8
    rax = v7379;

    // 0x1424a1ac8: mov rsi, r9
    rsi = v7217;

    // 0x1424a1acb: or rsi, r11
    rsi = v7159;

    // 0x1424a1ad8: imul r8, rcx
    r8 = v7396;

    // 0x1424a1aea: imul rdx, rsi
    rdx = v7404;

    // 0x1424a1b02: sub r8, rsi
    r8 = v7410;

    // 0x1424a1b12: add rax, rsi
    rax = v7460;

    // 0x1424a1b15: add rax, r8
    rax = v7468;

    // 0x1424a1b30: pop rbp
    rbp = v2057;

    // 0x141b6645e: mov rbp, rsp
    rbp = v7515;

    // 0x141b66468: mov rdx, qword ptr [r12 + 0x50]
    rdx = v6585;

    // 0x141b66471: mov r8, qword ptr [r12 + 0xf0]
    r8 = v6767;

    // 0x141b66480: mov r11, qword ptr [r12 + 0x198]
    r11 = v7253;

    // 0x141b664b4: sub r9, rdx
    r9 = t76;

    // 0x141b664b7: mov rax, r13
    rax = v7596;

    // 0x141b664ba: imul rax, r9
    rax = v7600;

    // 0x141b6650f: mov rdi, rcx
    rdi = v7694;

    // 0x141b66512: mov r15, rcx
    r15 = v7694;

    // 0x141b66515: xor rdi, rsi
    rdi = v7698;

    // 0x141b6651c: mov rcx, rdi
    rcx = v7711;

    // 0x141b66523: mov rbx, rdi
    rbx = v7711;

    // 0x141b6653e: mov rdi, r15
    rdi = v7702;

    // 0x141b66541: xor rdi, rsi
    rdi = v7751;

    // 0x141b66548: mov rcx, rdi
    rcx = v7762;

    // 0x141b6654f: mov r8, rdi
    r8 = v7762;

    // 0x141b66590: mov rdi, r15
    rdi = v7702;

    // 0x141b66593: mov r10, r15
    r10 = v7702;

    // 0x141b6659a: xor rdi, rsi
    rdi = v7859;

    // 0x141b665a1: mov rcx, rdi
    rcx = v7883;

    // 0x141b665a8: mov r8, rdi
    r8 = v7883;

    // 0x141b665df: mov rdi, r10
    rdi = v7863;

    // 0x141b665e2: xor rdi, rsi
    rdi = v7957;

    // 0x141b665e9: mov rcx, rdi
    rcx = v7968;

    // 0x141b665f0: mov r8, rdi
    r8 = v7968;

    // 0x141b66607: mov rdi, r13
    rdi = v7596;

    // 0x141b6662d: mov rcx, qword ptr [r12]
    rcx = v5939;

    // 0x141b66638: mov rcx, qword ptr [r12 + 8]
    rcx = v6022;

    // 0x141b66644: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x141b6664d: mov rcx, qword ptr [r12 + 0x48]
    rcx = v6548;

    // 0x141b66659: mov rax, qword ptr [r12 + 0x88]
    rax = v6620;

    // 0x141b66665: mov rax, qword ptr [r12 + 0xa8]
    rax = v6656;

    // 0x141b66671: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x141b66680: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x141b6668f: mov rcx, qword ptr [r12 + 0x108]
    rcx = v6871;

    // 0x141b6669e: mov rcx, qword ptr [r12 + 0x128]
    rcx = v6933;

    // 0x141b666ad: mov rcx, qword ptr [r12 + 0x150]
    rcx = v6968;

    // 0x141b666bc: mov rcx, qword ptr [r12 + 0x158]
    rcx = v7003;

    // 0x141b666e9: mov rax, qword ptr [r12 + 0x170]
    rax = v7092;

    // 0x141b666f8: mov rbx, qword ptr [r12 + 0x100]
    rbx = v2055;

    // 0x141b66700: mov r13, qword ptr [rbp - 0x58]
    r13 = v7537;

    // 0x141b66704: mov rax, qword ptr [rbp - 0x18]
    rax = v7610;

    // 0x141b66722: mov rdx, r9
    rdx = v7600;

    // 0x141b66725: sub rdx, rcx
    rdx = t77;

    // 0x141b66732: add rsi, rdx
    rsi = t78;

    // 0x141b66735: imul rsi, rdi
    rsi = v8306;

    // 0x141b66739: add rcx, r13
    rcx = t79;

    // 0x141b6673c: add rcx, rsi
    rcx = t80;

    // 0x141b66782: mov rdx, r9
    rdx = v7600;

    // 0x141b66785: sub rdx, rcx
    rdx = t81;

    // 0x141b66792: add rsi, rdx
    rsi = t82;

    // 0x141b66795: imul rsi, rdi
    rsi = v8409;

    // 0x141b667a0: add rcx, r13
    rcx = t83;

    // 0x141b667a3: add rcx, rsi
    rcx = t84;

    // 0x141b667d3: sub r9, rdx
    r9 = t85;

    // 0x141b667e0: add rsi, r9
    rsi = t86;

    // 0x141b667e3: imul rsi, rdi
    rsi = v8491;

    // 0x141b667f1: mov r14, qword ptr [rbp - 0x90]
    r14 = v7550;

    // 0x141b667f8: mov r8, r14
    r8 = v8505;

    // 0x141b667fb: xor r8, rax
    r8 = v8503;

    // 0x141b66802: mov rcx, r8
    rcx = v8516;

    // 0x141b66809: mov rdi, r8
    rdi = v8516;

    // 0x141b66813: add rdx, r13
    rdx = t87;

    // 0x141b66816: add rdx, rsi
    rdx = t88;

    // 0x141b6682a: mov rsi, r14
    rsi = v8505;

    // 0x141b6682d: xor rsi, rax
    rsi = v8572;

    // 0x141b66834: mov rcx, rsi
    rcx = v8583;

    // 0x141b6683b: mov r8, rsi
    r8 = v8583;

    // 0x141b66857: or rax, qword ptr [rbp - 0x60]
    rax = v7804;

    // 0x141b66862: mov r10, qword ptr [rbp - 0xc0]
    r10 = v8238;

    // 0x141b66869: imul rax, r10
    rax = v8661;

    // 0x141b6687e: imul rcx, rax
    rcx = t89;

    // 0x141b66889: sub rcx, r10
    rcx = t90;

    // 0x141b66893: add rbx, rcx
    rbx = t91;

    // 0x141b66906: mov r9, r14
    r9 = v8505;

    // 0x141b66909: xor r9, r8
    r9 = v8844;

    // 0x141b66910: mov rcx, r9
    rcx = v8855;

    // 0x141b66917: mov r10, r9
    r10 = v8855;

    // 0x141b6695c: mov r10, rdx
    r10 = v8956;

    // 0x141b66970: mov r8, r14
    r8 = v8505;

    // 0x141b66973: xor r8, rdx
    r8 = v8971;

    // 0x141b6697a: mov rcx, r8
    rcx = v8982;

    // 0x141b66981: mov r9, r8
    r9 = v8982;

    // 0x141b669d1: imul rcx, rdx
    rcx = v9099;

    // 0x141b669df: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8121;

    // 0x141b669ef: imul rsi, qword ptr [rbp - 0xb0]
    rsi = v9125;

    // 0x141b66a1c: mov rdx, rcx
    rdx = v9185;

    // 0x141b66a31: imul r13, qword ptr [rbp - 0x58]
    r13 = t92;

    // 0x141b66a47: mov rax, r13
    rax = v9204;

    // 0x141b66a4a: and rax, rsi
    rax = t93;

    // 0x141b66a4d: lea r10, [r13 + 0x1c]
    r10 = t94;

    // 0x141b66a51: and r10, rsi
    r10 = t95;

    // 0x141b66a54: shr r13, 0x24
    r13 = t96;

    // 0x141b66a5b: mov eax, r13d
    rax = t97;

    // 0x141b66a5e: adc eax, 0
    rax = t98;

    // 0x141b66a61: shl rax, 0x24
    rax = t99;

    // 0x141b66a65: mov rcx, rdi
    rcx = v9105;

    // 0x141b66a68: sub r10, rdi
    r10 = t100;

    // 0x141b66a6b: add r10, rax
    r10 = t101;

    // 0x141b66af6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v9297;

    // 0x141b66b53: mov rax, qword ptr [rbp - 0xa8]
    rax = v9204;

    // 0x141b66b5a: lea rcx, [rax + 0x20]
    rcx = t102;

    // 0x141b66b68: and rcx, rax
    rcx = t103;

    // 0x141b66b6f: adc r13d, 0
    r13 = t104;

    // 0x141b66b7e: shl r13, 0x24
    r13 = t105;

    // 0x141b66b82: sub rcx, rax
    rcx = t106;

    // 0x141b66b85: add rcx, r13
    rcx = t107;

    // 0x141b66b88: mov r13, qword ptr [rbp - 0x80]
    r13 = v9185;

    // 0x141b66b97: imul eax, dword ptr [rbp - 0x20], 0x94ce9fa1
    rax = t108;

    // 0x141b66ba0: and esi, eax
    rsi = t109;

    // 0x141b66ba2: lea edx, [rcx + rax]
    rdx = t110;

    // 0x141b66ba5: mov r12d, edx
    r12 = t110;

    // 0x141b66ba8: sub edx, esi
    rdx = t111;

    // 0x141b66baa: sub edx, esi
    rdx = t112;

    // 0x141b66bb2: and r12d, r15d
    r12 = t113;

    // 0x141b66bb5: and edx, r15d
    rdx = t114;

    // 0x141b66bc3: mov r11d, eax
    r11 = t108;

    // 0x141b66bc6: shr r11d, 0xd
    r11 = t115;

    // 0x141b66bca: add edi, r11d
    rdi = t116;

    // 0x141b66bcd: mov r9d, esi
    r9 = t109;

    // 0x141b66bd0: shr r9d, 0xc
    r9 = t117;

    // 0x141b66bda: seta bl
    rbx = t118;

    // 0x141b66be4: seta r8b
    r8 = t119;

    // 0x141b66be8: add edi, ebx
    rdi = t120;

    // 0x141b66bea: mov r12d, edi
    r12 = t120;

    // 0x141b66bed: and r12d, r15d
    r12 = t121;

    // 0x141b66bf0: sub edi, r9d
    rdi = t122;

    // 0x141b66bf3: sub edi, r8d
    rdi = t123;

    // 0x141b66bf6: and r15d, edi
    r15 = t124;

    // 0x141b66bf9: shl edi, 0xd
    rdi = t125;

    // 0x141b66bfc: or edi, edx
    rdi = t126;

    // 0x141b66c01: shr eax, 0x1a
    rax = t127;

    // 0x141b66c04: shr esi, 0x19
    rsi = t128;

    // 0x141b66c0b: seta dl
    rdx = t129;

    // 0x141b66c0e: add r11d, ebx
    r11 = t130;

    // 0x141b66c18: sete r10b
    r10 = t131;

    // 0x141b66c1c: and bl, r10b
    rbx = t132;

    // 0x141b66c1f: or bl, dl
    rbx = t133;

    // 0x141b66c25: seta dl
    rdx = t134;

    // 0x141b66c28: add r9d, r8d
    r9 = t135;

    // 0x141b66c2b: neg r9d
    r9 = t136;

    // 0x141b66c35: sete r9b
    r9 = t137;

    // 0x141b66c39: and r8b, r9b
    r8 = t138;

    // 0x141b66c3c: or r8b, dl
    r8 = t139;

    // 0x141b66c3f: add r8b, sil
    r8 = t140;

    // 0x141b66c42: add al, cl
    rax = t141;

    // 0x141b66c44: add al, bl
    rax = t142;

    // 0x141b66c46: sub al, r8b
    rax = t143;

    // 0x141b66c49: and edi, r14d
    rdi = t144;

    // 0x141b66c4c: movzx eax, al
    rax = t145;

    // 0x141b66c4f: shl eax, 0x1a
    rax = t146;

    // 0x141b66c52: or edi, eax
    rdi = t147;

    // 0x141b66c5e: mov r12, qword ptr [rbp - 0x30]
    r12 = v7563;

    // 0x141b66c65: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8772;

    // 0x141b66c7c: mov r9, qword ptr [rbp - 0x78]
    r9 = v9081;

    // 0x141b66c80: imul rdx, r9
    rdx = v10158;

    // 0x141b66c87: mov rax, qword ptr [rbp - 0x58]
    rax = v7537;

    // 0x141b66c8b: sub rax, rdx
    rax = t148;

    // 0x141b66c8e: mov r14, rdx
    r14 = v10172;

    // 0x141b66c91: mov r11, qword ptr [rbp - 0x10]
    r11 = v8121;

    // 0x141b66c95: sub rax, r11
    rax = t149;

    // 0x141b66c98: add rax, rcx
    rax = t150;

    // 0x141b66c9b: mov r8, qword ptr [rbp - 0xb0]
    r8 = v8017;

    // 0x141b66ca2: imul rax, r8
    rax = v10202;

    // 0x141b66cd1: mov r10, rdx
    r10 = v10263;

    // 0x141b66ce4: sub rdx, rax
    rdx = t151;

    // 0x141b66cf1: add rcx, rdx
    rcx = t152;

    // 0x141b66d1c: imul rcx, r10
    rcx = v10294;

    // 0x141b66d20: sub rsi, rax
    rsi = t153;

    // 0x141b66d23: sub rsi, rcx
    rsi = t154;

    // 0x141b66d30: add rdx, rsi
    rdx = t155;

    // 0x141b66d36: add r14, rax
    r14 = t156;

    // 0x141b66d39: add r14, rcx
    r14 = t157;

    // 0x141b66d40: add r14, rdx
    r14 = v10390;

    // 0x141b66d4a: mov r14, qword ptr [rbp - 0x40]
    r14 = v7702;

    // 0x141b66d4e: mov rax, r14
    rax = v10421;

    // 0x141b66d51: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8336;

    // 0x141b66d6f: mov r15, rax
    r15 = v10437;

    // 0x141b66d72: imul r15, r8
    r15 = v10456;

    // 0x141b66d83: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8134;

    // 0x141b66db0: imul rdx, r10
    rdx = v10499;

    // 0x141b66db4: mov rbx, r10
    rbx = v10265;

    // 0x141b66dd1: add r15, rdx
    r15 = v10524;

    // 0x141b66dd8: add r15, rcx
    r15 = v10564;

    // 0x141b66dec: mov rdx, qword ptr [rbp - 0x90]
    rdx = v7550;

    // 0x141b66df3: xor rdx, rax
    rdx = v10595;

    // 0x141b66dfa: mov rcx, rdx
    rcx = v10606;

    // 0x141b66e01: mov rsi, rdx
    rsi = v10606;

    // 0x141b66e0e: mov r8, rsi
    r8 = v10635;

    // 0x141b66e1b: mov r10, r14
    r10 = v10421;

    // 0x141b66e1e: xor r10, rdx
    r10 = v10644;

    // 0x141b66e25: mov rcx, r10
    rcx = v10655;

    // 0x141b66e2c: mov rsi, r10
    rsi = v10655;

    // 0x141b66e64: imul rax, r9
    rax = v10737;

    // 0x141b66e75: imul rdx, qword ptr [rbp - 0x60]
    rdx = v10751;

    // 0x141b66e7d: mov rax, rsi
    rax = v10717;

    // 0x141b66e9a: mov r15, qword ptr [rbp - 0x28]
    r15 = v8108;

    // 0x141b66e9e: mov r9, r15
    r9 = v10793;

    // 0x141b66ea1: xor r9, rsi
    r9 = t158;

    // 0x141b66ea4: imul r9, rsi
    r9 = t159;

    // 0x141b66ea8: mov rcx, r9
    rcx = v10804;

    // 0x141b66eab: shr rcx, 0x3c
    rcx = t160;

    // 0x141b66eaf: mov rax, r9
    rax = v10804;

    // 0x141b66eb2: shr rax, 0x20
    rax = t161;

    // 0x141b66eb6: shr rax, cl
    rax = t162;

    // 0x141b66ebe: add r14, rdx
    r14 = v10763;

    // 0x141b66ec1: xor rax, r9
    rax = t163;

    // 0x141b66ec4: imul rax, rsi
    rax = t164;

    // 0x141b66ed2: mov r9, r15
    r9 = v10793;

    // 0x141b66ed5: xor r9, rsi
    r9 = t165;

    // 0x141b66ed8: imul r9, rsi
    r9 = t166;

    // 0x141b66edc: mov rcx, r9
    rcx = v10867;

    // 0x141b66edf: shr rcx, 0x3c
    rcx = t167;

    // 0x141b66ee3: mov rdx, r9
    rdx = v10867;

    // 0x141b66ee6: shr rdx, 0x20
    rdx = t168;

    // 0x141b66eea: shr rdx, cl
    rdx = t169;

    // 0x141b66eed: xor rdx, r9
    rdx = t170;

    // 0x141b66ef0: imul rdx, rsi
    rdx = t171;

    // 0x141b66ef4: xor rdx, rax
    rdx = t172;

    // 0x141b66f01: mov r9, r15
    r9 = v10793;

    // 0x141b66f04: xor r9, rsi
    r9 = t173;

    // 0x141b66f07: imul r9, rsi
    r9 = t174;

    // 0x141b66f0b: mov rcx, r9
    rcx = v10925;

    // 0x141b66f0e: shr rcx, 0x3c
    rcx = t175;

    // 0x141b66f12: mov r10, r9
    r10 = v10925;

    // 0x141b66f15: shr r10, 0x20
    r10 = t176;

    // 0x141b66f19: shr r10, cl
    r10 = t177;

    // 0x141b66f26: xor rcx, rdx
    rcx = t178;

    // 0x141b66f29: xor r10, r9
    r10 = t179;

    // 0x141b66f2c: imul r10, rsi
    r10 = t180;

    // 0x141b66f30: xor r10, rax
    r10 = t181;

    // 0x141b66f3d: xor rdx, r10
    rdx = t182;

    // 0x141b66f40: or rdx, rcx
    rdx = t183;

    // 0x141b66f4d: mov r9, r15
    r9 = v10793;

    // 0x141b66f50: xor r9, rsi
    r9 = t184;

    // 0x141b66f53: imul r9, rsi
    r9 = t185;

    // 0x141b66f57: mov rcx, r9
    rcx = v11008;

    // 0x141b66f5a: shr rcx, 0x3c
    rcx = t186;

    // 0x141b66f5e: mov r10, r9
    r10 = v11008;

    // 0x141b66f61: shr r10, 0x20
    r10 = t187;

    // 0x141b66f65: shr r10, cl
    r10 = t188;

    // 0x141b66f68: xor r10, r9
    r10 = t189;

    // 0x141b66f6b: imul r10, rsi
    r10 = t190;

    // 0x141b66f6f: xor r10, rax
    r10 = t191;

    // 0x141b66f7c: xor rcx, r10
    rcx = t192;

    // 0x141b66fa0: imul r10, rsi
    r10 = v11086;

    // 0x141b66fa7: or rcx, rdx
    rcx = t193;

    // 0x141b66faa: sete r8b
    r8 = t194;

    // 0x141b66fb8: mov r9, r15
    r9 = v10793;

    // 0x141b66fbb: xor r9, rdx
    r9 = t195;

    // 0x141b66fbe: imul r9, rdx
    r9 = t196;

    // 0x141b66fc2: mov rcx, r9
    rcx = v11138;

    // 0x141b66fc5: shr rcx, 0x3c
    rcx = t197;

    // 0x141b66fc9: mov rsi, r9
    rsi = v11138;

    // 0x141b66fcc: shr rsi, 0x20
    rsi = t198;

    // 0x141b66fd0: shr rsi, cl
    rsi = t199;

    // 0x141b66fd3: xor rsi, r9
    rsi = t200;

    // 0x141b66fd6: imul rsi, rdx
    rsi = t201;

    // 0x141b66fda: xor rsi, rax
    rsi = t202;

    // 0x141b66fe4: mov rax, rsi
    rax = v11178;

    // 0x141b66fe7: sub rax, r14
    rax = t203;

    // 0x141b66fea: sub rax, r10
    rax = t204;

    // 0x141b66ff7: mov r11, qword ptr [rbp - 0xa8]
    r11 = v9204;

    // 0x141b66ffe: mov r9, r11
    r9 = v11216;

    // 0x141b67001: xor r9, rdx
    r9 = t205;

    // 0x141b67004: imul r9, rdx
    r9 = t206;

    // 0x141b67008: mov rcx, r9
    rcx = v11227;

    // 0x141b6700b: shr rcx, 0x3c
    rcx = t207;

    // 0x141b6700f: mov r13, r9
    r13 = v11227;

    // 0x141b67012: shr r13, 0x20
    r13 = t208;

    // 0x141b67016: shr r13, cl
    r13 = t209;

    // 0x141b67023: add rsi, rax
    rsi = t210;

    // 0x141b67026: xor r13, r9
    r13 = t211;

    // 0x141b67029: imul r13, rdx
    r13 = t212;

    // 0x141b67037: mov rdx, r11
    rdx = v11216;

    // 0x141b6703a: xor rdx, rax
    rdx = t213;

    // 0x141b6703d: imul rdx, rax
    rdx = t214;

    // 0x141b67041: mov rcx, rdx
    rcx = v11288;

    // 0x141b67044: shr rcx, 0x3c
    rcx = t215;

    // 0x141b67048: mov r9, rdx
    r9 = v11288;

    // 0x141b6704b: shr r9, 0x20
    r9 = t216;

    // 0x141b6704f: shr r9, cl
    r9 = t217;

    // 0x141b67052: xor r9, rdx
    r9 = t218;

    // 0x141b67055: imul r9, rax
    r9 = t219;

    // 0x141b67059: and r8d, ebx
    r8 = t220;

    // 0x141b67060: imul rsi, r8
    rsi = t221;

    // 0x141b67064: mov rax, qword ptr [rbp - 0x80]
    rax = v9185;

    // 0x141b6706d: lea rax, [r10 + rsi]
    rax = t222;

    // 0x141b67071: add rax, r14
    rax = t223;

    // 0x141b6707e: sub rdx, rax
    rdx = t224;

    // 0x141b6708c: xor r9, r13
    r9 = t225;

    // 0x141b670aa: mov rbx, r11
    rbx = v11216;

    // 0x141b670ad: xor r11, r9
    r11 = t226;

    // 0x141b670b0: imul r11, r9
    r11 = t227;

    // 0x141b670b4: mov rcx, r11
    rcx = v11431;

    // 0x141b670b7: shr rcx, 0x3c
    rcx = t228;

    // 0x141b670bb: mov r15, r11
    r15 = v11431;

    // 0x141b670be: shr r15, 0x20
    r15 = t229;

    // 0x141b670c2: shr r15, cl
    r15 = t230;

    // 0x141b670c5: xor r15, r11
    r15 = t231;

    // 0x141b670c8: imul r15, r9
    r15 = t232;

    // 0x141b670cc: xor r15, r13
    r15 = t233;

    // 0x141b670dc: sete r8b
    r8 = t234;

    // 0x141b670ee: mov r11, rbx
    r11 = v11422;

    // 0x141b670f1: xor r11, r9
    r11 = t235;

    // 0x141b670f4: imul r11, r9
    r11 = t236;

    // 0x141b670f8: mov rcx, r11
    rcx = v11505;

    // 0x141b670fb: shr rcx, 0x3c
    rcx = t237;

    // 0x141b670ff: mov r15, r11
    r15 = v11505;

    // 0x141b67102: shr r15, 0x20
    r15 = t238;

    // 0x141b67106: shr r15, cl
    r15 = t239;

    // 0x141b67109: mov rcx, qword ptr [rbp - 0x70]
    rcx = v9737;

    // 0x141b67118: xor r15, r11
    r15 = t240;

    // 0x141b6711b: imul r15, r9
    r15 = t241;

    // 0x141b6711f: xor r15, r13
    r15 = t242;

    // 0x141b6712f: sete r15b
    r15 = t243;

    // 0x141b67141: mov r9, rbx
    r9 = v11422;

    // 0x141b67144: xor r9, rdi
    r9 = t244;

    // 0x141b67147: imul r9, rdi
    r9 = t245;

    // 0x141b6714b: mov rcx, r9
    rcx = v11590;

    // 0x141b6714e: shr rcx, 0x3c
    rcx = t246;

    // 0x141b67152: mov r11, r9
    r11 = v11590;

    // 0x141b67155: shr r11, 0x20
    r11 = t247;

    // 0x141b67159: shr r11, cl
    r11 = t248;

    // 0x141b6715c: xor r11, r9
    r11 = t249;

    // 0x141b6715f: imul r11, rdi
    r11 = t250;

    // 0x141b67163: xor r11, r13
    r11 = t251;

    // 0x141b67166: sub r11, r14
    r11 = t252;

    // 0x141b67169: sub r11, r10
    r11 = t253;

    // 0x141b6716c: sub r11, rsi
    r11 = t254;

    // 0x141b6716f: sub r11, rdx
    r11 = v11653;

    // 0x141b6717c: add rcx, r11
    rcx = t255;

    // 0x141b6717f: add rax, qword ptr [rbp - 0xc8]
    rax = t256;

    // 0x141b67186: add rax, rdx
    rax = v11679;

    // 0x141b67193: add rdx, rax
    rdx = t257;

    // 0x141b67196: and r8b, byte ptr [rbp - 1]
    r8 = t258;

    // 0x141b6719a: and r8b, r15b
    r8 = t259;

    // 0x141b6719d: movzx eax, r8b
    rax = t260;

    // 0x141b671ac: add rdx, rcx
    rdx = v11697;

    // 0x141b671c1: imul rdx, qword ptr [rbp - 0xc0]
    rdx = t261;

    // 0x141b671c9: mov rax, rdx
    rax = v11768;

    // 0x141b671cc: mov rsi, qword ptr [rbp - 0x20]
    rsi = v8082;

    // 0x141b671d0: or rax, rsi
    rax = t262;

    // 0x141b671d3: lea rcx, [rdx + rsi]
    rcx = t263;

    // 0x141b671d7: mov r11, rcx
    r11 = v11783;

    // 0x141b671da: sub rcx, rax
    rcx = t264;

    // 0x141b671dd: mov r14, rcx
    r14 = v11787;

    // 0x141b671e0: lea eax, [rdx + 1]
    rax = t265;

    // 0x141b671ea: lea r9, [rax + rcx]
    r9 = t266;

    // 0x141b671ee: and ecx, eax
    rcx = t267;

    // 0x141b671f0: mov r15, r9
    r15 = v11811;

    // 0x141b671f3: sub r9, rcx
    r9 = t268;

    // 0x141b67200: mov rax, qword ptr [rbp - 0x88]
    rax = v8134;

    // 0x141b6722a: mov rbx, qword ptr [rbp - 0x168]
    rbx = v8069;

    // 0x141b67231: mov r8, rbx
    r8 = v11858;

    // 0x141b67234: imul r8, rcx
    r8 = t269;

    // 0x141b67238: add r8, r10
    r8 = t270;

    // 0x141b67245: add r8, rax
    r8 = t271;

    // 0x141b67248: imul r8, qword ptr [rbp - 0x78]
    r8 = v11876;

    // 0x141b67257: mov r13, rdx
    r13 = v11768;

    // 0x141b6725a: and r13, r12
    r13 = t272;

    // 0x141b6725d: and r11, r12
    r11 = t273;

    // 0x141b67260: and r14, r12
    r14 = t274;

    // 0x141b67263: and r15, r12
    r15 = t275;

    // 0x141b67266: mov rax, rsi
    rax = v11774;

    // 0x141b67269: shr rax, 0x26
    rax = t276;

    // 0x141b6726d: shr rdx, 0x26
    rdx = t277;

    // 0x141b67271: mov esi, edx
    rsi = t278;

    // 0x141b67273: or esi, eax
    rsi = t279;

    // 0x141b6727a: seta dil
    rdi = t280;

    // 0x141b67284: seta r13b
    r13 = t281;

    // 0x141b67288: and r9, r12
    r9 = t282;

    // 0x141b6728e: adc r13d, esi
    r13 = t283;

    // 0x141b67291: add edx, eax
    rdx = t284;

    // 0x141b67296: adc edx, edi
    rdx = t285;

    // 0x141b672a2: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10402;

    // 0x141b672a9: mov rdi, qword ptr [rbp - 0x128]
    rdi = v10576;

    // 0x141b672b4: sub edx, r13d
    rdx = t286;

    // 0x141b672b7: shl rdx, 0x26
    rdx = t287;

    // 0x141b672bb: add rdx, r9
    rdx = t288;

    // 0x141b672be: sub r10, r8
    r10 = t289;

    // 0x141b672cb: add r15, r10
    r15 = t290;

    // 0x141b672ce: add rdx, r15
    rdx = t291;

    // 0x141b672d1: imul rdx, qword ptr [rbp - 0x60]
    rdx = v12090;

    // 0x141b672d6: mov rdi, rbx
    rdi = v11858;

    // 0x141b672d9: lea r11, [r15 + rbx]
    r11 = t292;

    // 0x141b672dd: sub r11, rdx
    r11 = t293;

    // 0x141b672f3: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8121;

    // 0x141b672fa: add rax, r10
    rax = t294;

    // 0x141b672fd: sub rax, rdx
    rax = t295;

    // 0x141b67300: sub rax, r11
    rax = v12145;

    // 0x141b6730d: add r9, rax
    r9 = t296;

    // 0x141b67314: add rcx, r10
    rcx = t297;

    // 0x141b67317: imul r9, qword ptr [rbp - 0x48]
    r9 = v12163;

    // 0x141b6731c: sub rcx, rdx
    rcx = t298;

    // 0x141b6731f: sub rcx, r11
    rcx = v12187;

    // 0x141b67322: sub rcx, r9
    rcx = t299;

    // 0x141b6732f: add rsi, rcx
    rsi = t300;

    // 0x141b6733c: imul rbx, rdi
    rbx = t301;

    // 0x141b6734a: imul rcx, qword ptr [rbp - 0xf0]
    rcx = t302;

    // 0x141b67352: mov r14d, ecx
    r14 = t303;

    // 0x141b67355: add r14, r15
    r14 = t304;

    // 0x141b67358: add rbx, r15
    rbx = t305;

    // 0x141b6735b: add r8, qword ptr [rbp - 0x118]
    r8 = t306;

    // 0x141b67362: sub r14, rdx
    r14 = t307;

    // 0x141b67365: sub rbx, rdx
    rbx = t308;

    // 0x141b67368: add r8, rdx
    r8 = t309;

    // 0x141b6736b: sub r14, r11
    r14 = v12260;

    // 0x141b6736e: sub rbx, r11
    rbx = v12268;

    // 0x141b67371: add r8, r11
    r8 = v12276;

    // 0x141b67374: sub r14, r9
    r14 = t310;

    // 0x141b67377: sub rbx, r9
    rbx = t311;

    // 0x141b6737a: add r8, r9
    r8 = t312;

    // 0x141b6737d: imul rsi, qword ptr [rbp - 0x38]
    rsi = t313;

    // 0x141b67382: sub r14, rsi
    r14 = t314;

    // 0x141b67385: sub rbx, rsi
    rbx = t315;

    // 0x141b67388: add r8, rsi
    r8 = t316;

    // 0x141b67390: sub rbx, r14
    rbx = v12344;

    // 0x141b67393: add r8, r14
    r8 = v12352;

    // 0x141b673a0: add r9, r8
    r9 = t317;

    // 0x141b673a8: add r9, rbx
    r9 = v12382;

    // 0x141b673ab: mov rax, qword ptr [rbp - 0x160]
    rax = v8943;

    // 0x141b673b2: or rax, qword ptr [rbp - 0x170]
    rax = v8825;

    // 0x141b673b9: mov r15, qword ptr [rbp - 0x158]
    r15 = v9055;

    // 0x141b673c0: or r15, rax
    r15 = v12404;

    // 0x141b673cd: mov r13, qword ptr [rbp - 0x20]
    r13 = v8082;

    // 0x141b673d1: mov rdx, r13
    rdx = v12422;

    // 0x141b673d4: imul rdx, r8
    rdx = t318;

    // 0x141b673d8: or r15, qword ptr [rbp - 0xe0]
    r15 = v8643;

    // 0x141b673df: imul r15, r13
    r15 = v12422;

    // 0x141b673f1: imul rsi, r15
    rsi = t319;

    // 0x141b673f5: add rsi, rdx
    rsi = t320;

    // 0x141b67402: mov r12, qword ptr [rbp - 0x98]
    r12 = v8199;

    // 0x141b67409: mov rdx, r12
    rdx = v12459;

    // 0x141b6740c: and rdx, r11
    rdx = t321;

    // 0x141b6740f: add rdx, rdx
    rdx = t322;

    // 0x141b67412: lea r10, [r12 + r11]
    r10 = t323;

    // 0x141b67416: mov rbx, r10
    rbx = v12478;

    // 0x141b67419: sub r10, rdx
    r10 = t324;

    // 0x141b67426: and rbx, rdx
    rbx = t325;

    // 0x141b67429: and r10, rdx
    r10 = t326;

    // 0x141b6742c: imul rax, r13
    rax = t327;

    // 0x141b67430: mov rdx, r12
    rdx = v12459;

    // 0x141b67433: shr rdx, 0x2a
    rdx = t328;

    // 0x141b67437: mov rdi, r12
    rdi = v12459;

    // 0x141b6743a: shr rdi, 0x29
    rdi = t329;

    // 0x141b6743e: and edi, 0x297594
    rdi = t330;

    // 0x141b6744a: seta r14b
    r14 = t331;

    // 0x141b6744e: or r14d, edi
    r14 = t332;

    // 0x141b67454: mov rdi, qword ptr [rbp - 0x50]
    rdi = v6675;

    // 0x141b67458: mov r11, qword ptr [rbp - 0x70]
    r11 = v11745;

    // 0x141b67463: adc edx, 0
    rdx = t333;

    // 0x141b67466: sub edx, r14d
    rdx = t334;

    // 0x141b67469: add edx, 0x14baca
    rdx = t335;

    // 0x141b6746f: shl rdx, 0x2a
    rdx = t336;

    // 0x141b67473: or rdx, r10
    rdx = t337;

    // 0x141b6747a: imul r9, r15
    r9 = t338;

    // 0x141b67488: mov rbx, qword ptr [rbp - 0x30]
    rbx = v7563;

    // 0x141b674a6: imul rdi, r13
    rdi = t339;

    // 0x141b674aa: add rax, r9
    rax = t340;

    // 0x141b674ad: imul r8, rdx
    r8 = t341;

    // 0x141b674b1: add r8, rax
    r8 = t342;

    // 0x141b674b4: xor r10, r12
    r10 = t343;

    // 0x141b674b7: add r10, rax
    r10 = t344;

    // 0x141b674ba: add rax, rdx
    rax = t345;

    // 0x141b674bd: mov r11, qword ptr [rbp - 0x48]
    r11 = v11094;

    // 0x141b674c1: imul rax, r11
    rax = v12704;

    // 0x141b674c5: add rsi, rax
    rsi = t346;

    // 0x141b674c8: sub r8, rax
    r8 = t347;

    // 0x141b674cb: sub r10, rax
    r10 = t348;

    // 0x141b674ce: sub r9, rax
    r9 = t349;

    // 0x141b674d1: add r9, rdi
    r9 = t350;

    // 0x141b674d4: mov r12, qword ptr [rbp - 0x38]
    r12 = v11329;

    // 0x141b674d8: imul r8, r12
    r8 = t351;

    // 0x141b674dc: add rsi, r8
    rsi = t352;

    // 0x141b674df: sub r10, r8
    r10 = t353;

    // 0x141b674e2: sub r9, r8
    r9 = t354;

    // 0x141b674e5: mov r13, qword ptr [rbp - 0x40]
    r13 = v11382;

    // 0x141b674ed: add rsi, r10
    rsi = v12764;

    // 0x141b674f0: sub r9, r10
    r9 = v12780;

    // 0x141b674f3: mov r10, qword ptr [rbp - 0x28]
    r10 = v11723;

    // 0x141b674fb: add r9, rsi
    r9 = v12794;

    // 0x141b674fe: mov r14, qword ptr [rbp - 0x50]
    r14 = v6675;

    // 0x141b67506: mov r8, qword ptr [rbp - 0x90]
    r8 = v7550;

    // 0x141b6750d: mov rdi, qword ptr [rbp - 0x190]
    rdi = v8095;

    // 0x141b67514: sub rdi, r8
    rdi = v12839;

    // 0x141b67517: mov r9, r10
    r9 = v12810;

    // 0x141b6751a: or r9, r13
    r9 = v12788;

    // 0x141b67521: mov rax, r11
    rax = v12712;

    // 0x141b67528: mov r10, qword ptr [rbp - 0x78]
    r10 = v9081;

    // 0x141b6752f: or rax, r12
    rax = t355;

    // 0x141b67532: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8625;

    // 0x141b67536: or rax, rsi
    rax = v12887;

    // 0x141b67539: or rax, r9
    rax = v12896;

    // 0x141b6753c: imul rax, rdi
    rax = t356;

    // 0x141b67540: add rax, r8
    rax = v12910;

    // 0x141b67547: mov r8, qword ptr [rbp - 0x58]
    r8 = v7537;

    // 0x141b67555: imul rax, r8
    rax = t357;

    // 0x141b6755d: add rax, r8
    rax = v12933;

    // 0x141b67564: mov rax, qword ptr [rbp - 0x138]
    rax = v10313;

    // 0x141b6756f: add rax, qword ptr [rbp - 0x10]
    rax = v8121;

    // 0x141b6757a: mov r9, r14
    r9 = v12824;

    // 0x141b67580: mov r8, r11
    r8 = v12712;

    // 0x141b67586: mov r11, rbx
    r11 = v12644;

    // 0x141b6758b: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v8147;

    // 0x141b67592: mov r14, qword ptr [rbp - 0x120]
    r14 = v11798;

    // 0x141b67599: sub rdi, r14
    rdi = t358;

    // 0x141b675a6: mov rax, rbx
    rax = v13020;

    // 0x141b675a9: or rax, r15
    rax = v13027;

    // 0x141b675ac: or rax, r12
    rax = t359;

    // 0x141b675af: or rax, rsi
    rax = v13038;

    // 0x141b675b2: imul rax, rdi
    rax = t360;

    // 0x141b675b6: add rax, r14
    rax = t361;

    // 0x141b675c6: sub rsi, rax
    rsi = t362;

    // 0x141b675d3: add rdi, rsi
    rdi = t363;

    // 0x141b675da: sub rcx, rax
    rcx = t364;

    // 0x141b675dd: add rax, rdi
    rax = v13056;

    // 0x141b675e0: sub rcx, rdi
    rcx = v13095;

    // 0x141b675e8: add rcx, rax
    rcx = v13103;

    // 0x141b675fc: mov r13, qword ptr [rbp - 0x90]
    r13 = v7550;

    // 0x141b67607: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v8336;

    // 0x141b6761e: imul rax, r10
    rax = v13162;

    // 0x141b67622: mov rsi, qword ptr [rbp - 0x140]
    rsi = v10437;

    // 0x141b67644: add rdi, rsi
    rdi = v13197;

    // 0x141b67647: mov r11, rsi
    r11 = v13184;

    // 0x141b6765a: imul rsi, r8
    rsi = v13225;

    // 0x141b67662: mov r10, rdi
    r10 = v13205;

    // 0x141b67672: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v9297;

    // 0x141b6767c: imul rdi, r12
    rdi = t365;

    // 0x141b67683: sub rcx, rdi
    rcx = t366;

    // 0x141b67686: add rcx, r14
    rcx = t367;

    // 0x141b67690: add rax, r11
    rax = v13213;

    // 0x141b67693: add rax, rsi
    rax = v13233;

    // 0x141b67696: add rax, rdi
    rax = t368;

    // 0x141b67699: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12851;

    // 0x141b676a1: add rax, rcx
    rax = v13313;

    // 0x141b676b5: mov rax, qword ptr [rbp - 0x198]
    rax = v8160;

    // 0x141b676c4: add r11, rax
    r11 = v13348;

    // 0x141b676d1: mov rax, qword ptr [rbp - 0x1a0]
    rax = v8173;

    // 0x141b676e0: add rcx, rax
    rcx = v13368;

    // 0x141b676e7: mov rax, qword ptr [rbp - 0x1a8]
    rax = v8186;

    // 0x141b676ee: mov rdi, qword ptr [rbp - 0x58]
    rdi = v7537;

    // 0x141b676f2: sub rax, rdi
    rax = t369;

    // 0x141b676f5: or rbx, rsi
    rbx = v13321;

    // 0x141b676f8: or r15, r12
    r15 = t370;

    // 0x141b676fb: or r15, qword ptr [rbp - 0x18]
    r15 = v13416;

    // 0x141b676ff: or r15, rbx
    r15 = v13423;

    // 0x141b67702: imul r15, rax
    r15 = t371;

    // 0x141b67706: add r15, rdi
    r15 = t372;

    // 0x141b67709: mov rax, qword ptr [rbp - 0x150]
    rax = v10233;

    // 0x141b67710: or rax, r12
    rax = v12758;

    // 0x141b67713: or rax, rbx
    rax = v13451;

    // 0x141b67716: mov rcx, rax
    rcx = v13458;

    // 0x141b67719: mov rax, qword ptr [rbp - 0x98]
    rax = v8199;

    // 0x141b67720: sub rax, rdx
    rax = t373;

    // 0x141b67723: imul rax, rcx
    rax = t374;

    // 0x141b67727: add rax, rdx
    rax = t375;

    // 0x141b6773d: mov r14, qword ptr [rbp - 0x188]
    r14 = v8956;

    // 0x141b67751: mov rsi, r13
    rsi = v13144;

    // 0x141b67754: xor rsi, rax
    rsi = v13520;

    // 0x141b6775b: mov rcx, rsi
    rcx = v13531;

    // 0x141b67762: mov rdx, rsi
    rdx = v13531;

    // 0x141b67779: xor r13, rsi
    r13 = v13567;

    // 0x141b67780: mov rcx, r13
    rcx = v13576;

    // 0x141b67787: mov rdi, r13
    rdi = v13576;

    // 0x141b677b6: mov rax, rcx
    rax = v13629;

    // 0x141b677de: mov r10, qword ptr [rbp - 0x1e0]
    r10 = v7627;

    // 0x141b67813: imul r9, r14
    r9 = v13695;

    // 0x141b67817: mov rax, qword ptr [rbp - 0xb0]
    rax = v8017;

    // 0x141b6782f: mov r8, qword ptr [rbp - 0x1c0]
    r8 = v7846;

    // 0x141b67845: mov r12, rbx
    r12 = v13713;

    // 0x141b67848: mov rdx, r13
    rdx = v13683;

    // 0x141b6784b: adc r12, r13
    r12 = v13683;

    // 0x141b6784e: mov rax, qword ptr [rbp - 0x1b0]
    rax = v8225;

    // 0x141b67855: mov rdi, rax
    rdi = v13793;

    // 0x141b6785b: mov r13, r10
    r13 = v13773;

    // 0x141b6785e: mov r14, qword ptr [rbp - 0x1b8]
    r14 = v8212;

    // 0x141b67865: mov rcx, r14
    rcx = v13807;

    // 0x141b6787b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v6675;

    // 0x141b67886: mov r11, rax
    r11 = v13793;

    // 0x141b6789a: add rdx, rsi
    rdx = v13859;

    // 0x141b678a1: add r14, rdx
    r14 = v13863;

    // 0x141b678a4: mov rdx, rcx
    rdx = v13829;

    // 0x141b678b5: sub rax, r8
    rax = v13893;

    // 0x141b678b8: sbb r14, rdx
    r14 = v13901;

    // 0x141b678d5: mov sil, byte ptr [rbp - 2]
    rsi = t376;

    // 0x141b678d9: and sil, byte ptr [rbp - 3]
    rsi = t377;

    // 0x141b678dd: and sil, byte ptr [rbp - 1]
    rsi = t378;

    // 0x141b678e1: movzx esi, sil
    rsi = t379;

    // 0x141b678e5: mov r10, qword ptr [rbp - 0x30]
    r10 = v7563;

    // 0x141b678e9: or esi, r10d
    rsi = t380;

    // 0x141b678ef: mov r12, qword ptr [rbp - 0x38]
    r12 = v11329;

    // 0x141b678fb: sub rdi, r8
    rdi = v13821;

    // 0x141b678fe: sbb rcx, rdx
    rcx = v13829;

    // 0x141b67901: sub rdi, rax
    rdi = v13992;

    // 0x141b67904: sbb rcx, r14
    rcx = v14000;

    // 0x141b6791d: mov rsi, qword ptr [rbp - 0x50]
    rsi = v6675;

    // 0x141b67921: mov r11, qword ptr [rbp - 0x10]
    r11 = v13378;

    // 0x141b6792c: add r9, r8
    r9 = v13889;

    // 0x141b67939: add r9, rax
    r9 = v13988;

    // 0x141b6793f: mov rax, qword ptr [rbp - 0x98]
    rax = v13481;

    // 0x141b6794d: add r9, rdi
    r9 = v14028;

    // 0x141b67961: mov rax, qword ptr [rbp - 0xb8]
    rax = v8663;

    // 0x141b67972: imul rax, rcx
    rax = t381;

    // 0x141b6799b: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8134;

    // 0x141b679ac: mov r8, qword ptr [rbp - 0x78]
    r8 = v9081;

    // 0x141b679b0: imul rcx, r8
    rcx = v14178;

    // 0x141b679c4: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7804;

    // 0x141b679c8: imul rax, rdi
    rax = v14229;

    // 0x141b679cf: mov rcx, qword ptr [rbp - 0x180]
    rcx = v10717;

    // 0x141b679e6: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8625;

    // 0x141b679ee: mov rcx, qword ptr [rbp - 0x148]
    rcx = v11178;

    // 0x141b679f5: sub rcx, rax
    rcx = t382;

    // 0x141b679f8: sub rcx, r10
    rcx = v14279;

    // 0x141b67a05: add r13, rcx
    r13 = t383;

    // 0x141b67a12: imul r9, r8
    r9 = v14305;

    // 0x141b67a23: imul rsi, rdi
    rsi = v14313;

    // 0x141b67a3c: imul r13, r12
    r13 = t384;

    // 0x141b67a40: imul r8, rdi
    r8 = v14333;

    // 0x141b67a44: sub r9, r15
    r9 = v14325;

    // 0x141b67a54: mov rcx, qword ptr [rbp - 0x48]
    rcx = v11094;

    // 0x141b67a58: imul r11, rcx
    r11 = v14359;

    // 0x141b67a62: imul rdi, r12
    rdi = t385;

    // 0x141b67a66: mov rbx, r12
    rbx = v13982;

    // 0x141b67a69: or rbx, rcx
    rbx = t386;

    // 0x141b67a6c: imul rbx, qword ptr [rbp - 0x1c8]
    rbx = t387;

    // 0x141b67a74: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v9204;

    // 0x141b67a7b: add rdx, qword ptr [rbp - 0x1d0]
    rdx = t388;

    // 0x141b67a82: sub rdx, rbx
    rdx = t389;

    // 0x141b67a94: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8238;

    // 0x141b67a9b: imul r14, rcx
    r14 = t390;

    // 0x141b67a9f: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v8680;

    // 0x141b67aa6: sub r12, rbx
    r12 = t391;

    // 0x141b67aa9: add r12, r14
    r12 = t392;

    // 0x141b67aac: sub r12, rdx
    r12 = v14446;

    // 0x141b67ab4: mov r14, qword ptr [rbp - 0xb8]
    r14 = v14161;

    // 0x141b67abb: add r14, rcx
    r14 = t393;

    // 0x141b67abe: add r14, rbx
    r14 = t394;

    // 0x141b67ac1: add r14, rdx
    r14 = v14476;

    // 0x141b67ac4: add r14, r12
    r14 = v14484;

    // 0x141b67ac7: mov r12, qword ptr [rbp - 0x50]
    r12 = v6675;

    // 0x141b67ad3: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v8056;

    // 0x141b67add: add rax, r10
    rax = v14515;

    // 0x141b67aed: add rcx, r13
    rcx = t395;

    // 0x141b67af8: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8134;

    // 0x141b67b17: sub r9, rdi
    r9 = t396;

    // 0x141b67b24: add rax, r9
    rax = t397;

    // 0x141b67b32: add r8, r15
    r8 = v14621;

    // 0x141b67b38: add r8, rdi
    r8 = t398;

    // 0x141b67b3b: add r8, rax
    r8 = v14645;

    // 0x141b67b48: add rax, r8
    rax = t399;

    // 0x141b67b4b: add rax, qword ptr [rbp - 0x70]
    rax = t400;

    // 0x141b67b56: pop rbp
    rbp = v7510;

    // 0x1403db464: mov rsp, r12
    rsp = v14500;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12394;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12816;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12914;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12945;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6620;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13123;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13327;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6802;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v13358;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v14050;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13441;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14106;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14492;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14004ea1b: sub rsp, 0x38
    rsp = 0x7fff001fef80;

    // 0x14004ea1f: mov r12, r8
    r12 = v14711;

    // 0x14004ea22: mov rsi, rcx
    rsi = v14705;

    // 0x14004ea4d: imul r8, rax
    r8 = t401;

    // 0x14004ea51: mov rbx, r8
    rbx = v14899;

    // 0x14004ea54: shr rbx, 0x20
    rbx = t402;

    // 0x14004ea58: mov rcx, r8
    rcx = v14899;

    // 0x14004ea5b: shr rcx, 0x3c
    rcx = t403;

    // 0x14004ea5f: shr rbx, cl
    rbx = t404;

    // 0x14004ea62: xor rbx, r8
    rbx = t405;

    // 0x14004ea65: imul rbx, rax
    rbx = t406;

    // 0x14004ea69: xor rbx, r12
    rbx = t407;

    // 0x14004ea9a: mov rbx, qword ptr [rsi]
    rbx = 0x0;

    // 0x14004eaa6: mov rcx, qword ptr [rsp + 0x28]
    rcx = v14939;

    // 0x14004eaab: imul r14, rcx
    r14 = t408;

    // 0x14004eaaf: xor rdi, r12
    rdi = t409;

    // 0x14004eab2: xor rdi, r14
    rdi = t410;

    // 0x14004eabf: imul rax, rcx
    rax = t411;

    // 0x14004eacd: xor rdx, rax
    rdx = t412;

    // 0x14004eadf: imul rax, rcx
    rax = t413;

    // 0x14004eaed: xor r15, r12
    r15 = t414;

    // 0x14004eaf0: xor r15, rax
    r15 = t415;

    // 0x14004eaf3: imul r13, rcx
    r13 = t416;

    // 0x14004eafe: sub rbp, r13
    rbp = t417;

    // 0x14004eb0b: imul rax, rcx
    rax = t418;

    // 0x14004eb0f: mov rcx, r13
    rcx = v15044;

    // 0x14004eb19: sub r13, rax
    r13 = t419;

    // 0x14004eb23: sub r14, rcx
    r14 = t420;

    // 0x14004eb89: imul ecx, dword ptr [rsp + 0x28], 0x725ec43e
    rcx = t421;

    // 0x14004eb91: xor ecx, 0x6e38c555
    rcx = t422;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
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
    *(uint8_t*)0x7fff001fee77 = t430;
    *(uint8_t*)0x7fff001fee76 = t431;
    *(uint8_t*)0x7fff001fee75 = t432;
    *(uint8_t*)0x7fff001fee74 = t433;
    *(uint8_t*)0x7fff001fee73 = t434;
    *(uint8_t*)0x7fff001fee72 = t435;
    *(uint8_t*)0x7fff001fee71 = t436;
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
    *(uint8_t*)0x7fff001fee97 = t437;
    *(uint8_t*)0x7fff001fee96 = t438;
    *(uint8_t*)0x7fff001fee95 = t439;
    *(uint8_t*)0x7fff001fee94 = t440;
    *(uint8_t*)0x7fff001fee93 = t441;
    *(uint8_t*)0x7fff001fee92 = t442;
    *(uint8_t*)0x7fff001fee91 = t443;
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
    *(uint8_t*)0x7fff001feecf = t444;
    *(uint8_t*)0x7fff001feece = t445;
    *(uint8_t*)0x7fff001feecd = t446;
    *(uint8_t*)0x7fff001feecc = t447;
    *(uint8_t*)0x7fff001feecb = t448;
    *(uint8_t*)0x7fff001feeca = t449;
    *(uint8_t*)0x7fff001feec9 = t450;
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
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t451;
    *(uint8_t*)0x7fff001fee26 = t452;
    *(uint8_t*)0x7fff001fee25 = t453;
    *(uint8_t*)0x7fff001fee24 = t454;
    *(uint8_t*)0x7fff001fee23 = t455;
    *(uint8_t*)0x7fff001fee22 = t456;
    *(uint8_t*)0x7fff001fee21 = t457;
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
    *(uint8_t*)0x7fff001fef2f = t458;
    *(uint8_t*)0x7fff001fef2e = t459;
    *(uint8_t*)0x7fff001fef2d = t460;
    *(uint8_t*)0x7fff001fef2c = t461;
    *(uint8_t*)0x7fff001fef2b = t462;
    *(uint8_t*)0x7fff001fef2a = t463;
    *(uint8_t*)0x7fff001fef29 = t464;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t465;
    *(uint8_t*)0x7fff001fef3e = t466;
    *(uint8_t*)0x7fff001fef3d = t467;
    *(uint8_t*)0x7fff001fef3c = t468;
    *(uint8_t*)0x7fff001fef3b = t469;
    *(uint8_t*)0x7fff001fef3a = t470;
    *(uint8_t*)0x7fff001fef39 = t471;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t472;
    *(uint8_t*)0x7fff001fef46 = t473;
    *(uint8_t*)0x7fff001fef45 = t474;
    *(uint8_t*)0x7fff001fef44 = t475;
    *(uint8_t*)0x7fff001fef43 = t476;
    *(uint8_t*)0x7fff001fef42 = t477;
    *(uint8_t*)0x7fff001fef41 = t478;
    *(uint64_t*)0x7fff001fef40 = v2055;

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
    *(uint8_t*)0x7fff001fef67 = t479;
    *(uint8_t*)0x7fff001fef66 = t480;
    *(uint8_t*)0x7fff001fef65 = t481;
    *(uint8_t*)0x7fff001fef64 = t482;
    *(uint8_t*)0x7fff001fef63 = t483;
    *(uint8_t*)0x7fff001fef62 = t484;
    *(uint8_t*)0x7fff001fef61 = t485;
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
    *(uint8_t*)0x7fff001fef97 = t486;
    *(uint8_t*)0x7fff001fef96 = t487;
    *(uint8_t*)0x7fff001fef95 = t488;
    *(uint8_t*)0x7fff001fef94 = t489;
    *(uint8_t*)0x7fff001fef93 = t490;
    *(uint8_t*)0x7fff001fef92 = t491;
    *(uint8_t*)0x7fff001fef91 = t492;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t493;
    *(uint8_t*)0x7fff001fef9e = t494;
    *(uint8_t*)0x7fff001fef9d = t495;
    *(uint8_t*)0x7fff001fef9c = t496;
    *(uint8_t*)0x7fff001fef9b = t497;
    *(uint8_t*)0x7fff001fef9a = t498;
    *(uint8_t*)0x7fff001fef99 = t499;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t500;
    *(uint8_t*)0x7fff001fefb6 = t501;
    *(uint8_t*)0x7fff001fefb5 = t502;
    *(uint8_t*)0x7fff001fefb4 = t503;
    *(uint8_t*)0x7fff001fefb3 = t504;
    *(uint8_t*)0x7fff001fefb2 = t505;
    *(uint8_t*)0x7fff001fefb1 = t506;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403c9139: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141a15e6a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141a15e78: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141a15e8a: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141a15e9c: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141a15eb1: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x1424a0b18: push rbp
    *(uint8_t*)0x7fff001fee37 = t479;
    *(uint8_t*)0x7fff001fee36 = t480;
    *(uint8_t*)0x7fff001fee35 = t481;
    *(uint8_t*)0x7fff001fee34 = t482;
    *(uint8_t*)0x7fff001fee33 = t483;
    *(uint8_t*)0x7fff001fee32 = t484;
    *(uint8_t*)0x7fff001fee31 = t485;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1424a0b41: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v2831;

    // 0x1424a0b5f: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x3e64a418ddacc567;

    // 0x1424a0b79: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x3e64a418ddacc568;

    // 0x1424a0bee: mov qword ptr [rbp - 0x180], r11
    *(uint64_t*)0x7fff001fecb0 = v2973;

    // 0x1424a0bf9: mov qword ptr [rbp - 0xc0], r8
    *(uint64_t*)0x7fff001fed70 = v2992;

    // 0x1424a0c05: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t507;
    *(uint8_t*)0x7fff001fedce = t508;
    *(uint8_t*)0x7fff001fedcd = t509;
    *(uint8_t*)0x7fff001fedcc = t510;
    *(uint8_t*)0x7fff001fedcb = t511;
    *(uint8_t*)0x7fff001fedca = t512;
    *(uint8_t*)0x7fff001fedc9 = t513;
    *(uint64_t*)0x7fff001fedc8 = v3005;

    // 0x1424a0c0e: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v3018;

    // 0x1424a0c17: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t514;
    *(uint8_t*)0x7fff001fecde = t515;
    *(uint8_t*)0x7fff001fecdd = t516;
    *(uint8_t*)0x7fff001fecdc = t517;
    *(uint8_t*)0x7fff001fecdb = t518;
    *(uint8_t*)0x7fff001fecda = t519;
    *(uint8_t*)0x7fff001fecd9 = t520;
    *(uint64_t*)0x7fff001fecd8 = v3031;

    // 0x1424a0c26: mov qword ptr [rbp - 0x168], r8
    *(uint8_t*)0x7fff001feccf = t521;
    *(uint8_t*)0x7fff001fecce = t522;
    *(uint8_t*)0x7fff001feccd = t523;
    *(uint8_t*)0x7fff001feccc = t524;
    *(uint8_t*)0x7fff001feccb = t525;
    *(uint8_t*)0x7fff001fecca = t526;
    *(uint8_t*)0x7fff001fecc9 = t527;
    *(uint64_t*)0x7fff001fecc8 = v3044;

    // 0x1424a0c35: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3057;

    // 0x1424a0c41: mov qword ptr [rbp - 0x170], r8
    *(uint8_t*)0x7fff001fecc7 = t528;
    *(uint8_t*)0x7fff001fecc6 = t529;
    *(uint8_t*)0x7fff001fecc5 = t530;
    *(uint8_t*)0x7fff001fecc4 = t531;
    *(uint8_t*)0x7fff001fecc3 = t532;
    *(uint8_t*)0x7fff001fecc2 = t533;
    *(uint8_t*)0x7fff001fecc1 = t534;
    *(uint64_t*)0x7fff001fecc0 = v3070;

    // 0x1424a0c50: mov qword ptr [rbp - 0x188], r8
    *(uint64_t*)0x7fff001feca8 = v3083;

    // 0x1424a0c5f: mov qword ptr [rbp - 0x190], r8
    *(uint8_t*)0x7fff001feca7 = t535;
    *(uint8_t*)0x7fff001feca6 = t536;
    *(uint8_t*)0x7fff001feca5 = t537;
    *(uint8_t*)0x7fff001feca4 = t538;
    *(uint8_t*)0x7fff001feca3 = t539;
    *(uint8_t*)0x7fff001feca2 = t540;
    *(uint8_t*)0x7fff001feca1 = t541;
    *(uint64_t*)0x7fff001feca0 = v3096;

    // 0x1424a0c6e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t542;
    *(uint8_t*)0x7fff001fed7e = t543;
    *(uint8_t*)0x7fff001fed7d = t544;
    *(uint8_t*)0x7fff001fed7c = t545;
    *(uint8_t*)0x7fff001fed7b = t546;
    *(uint8_t*)0x7fff001fed7a = t547;
    *(uint8_t*)0x7fff001fed79 = t548;
    *(uint64_t*)0x7fff001fed78 = v3109;

    // 0x1424a0c7d: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t549;
    *(uint8_t*)0x7fff001fecbe = t550;
    *(uint8_t*)0x7fff001fecbd = t551;
    *(uint8_t*)0x7fff001fecbc = t552;
    *(uint8_t*)0x7fff001fecbb = t553;
    *(uint8_t*)0x7fff001fecba = t554;
    *(uint8_t*)0x7fff001fecb9 = t555;
    *(uint64_t*)0x7fff001fecb8 = v3122;

    // 0x1424a0c8c: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3135;

    // 0x1424a0ca0: mov qword ptr [rbp - 0x80], rbx
    *(uint64_t*)0x7fff001fedb0 = v3150;

    // 0x1424a0cb6: mov qword ptr [r8 + rsi], rdi
    *(uint64_t*)0x7fff001fed98 = v2957;

    // 0x1424a0cc0: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3185;

    // 0x1424a0cc7: mov qword ptr [rbp - 0x78], r15
    *(uint64_t*)0x7fff001fedb8 = v3148;

    // 0x1424a0cd2: mov qword ptr [rbp - 0xd8], r11
    *(uint8_t*)0x7fff001fed5f = t556;
    *(uint8_t*)0x7fff001fed5e = t557;
    *(uint8_t*)0x7fff001fed5d = t558;
    *(uint8_t*)0x7fff001fed5c = t559;
    *(uint8_t*)0x7fff001fed5b = t560;
    *(uint8_t*)0x7fff001fed5a = t561;
    *(uint8_t*)0x7fff001fed59 = t562;
    *(uint64_t*)0x7fff001fed58 = v3224;

    // 0x1424a0cf1: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t563;
    *(uint8_t*)0x7fff001fecf6 = t564;
    *(uint8_t*)0x7fff001fecf5 = t565;
    *(uint8_t*)0x7fff001fecf4 = t566;
    *(uint8_t*)0x7fff001fecf3 = t567;
    *(uint8_t*)0x7fff001fecf2 = t568;
    *(uint8_t*)0x7fff001fecf1 = t569;
    *(uint64_t*)0x7fff001fecf0 = v3249;

    // 0x1424a0d30: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v3321;

    // 0x1424a0d6f: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v3385;

    // 0x1424a0dd8: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v3492;

    // 0x1424a0e06: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v3552;

    // 0x1424a0e31: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v2837;

    // 0x1424a0e3b: mov qword ptr [rbp - 0x50], rbx
    *(uint64_t*)0x7fff001fede0 = v3623;

    // 0x1424a0e5f: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t570;
    *(uint8_t*)0x7fff001fecee = t571;
    *(uint8_t*)0x7fff001feced = t572;
    *(uint8_t*)0x7fff001fecec = t573;
    *(uint8_t*)0x7fff001feceb = t574;
    *(uint8_t*)0x7fff001fecea = t575;
    *(uint8_t*)0x7fff001fece9 = t576;
    *(uint64_t*)0x7fff001fece8 = v3669;

    // 0x1424a0e74: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xf099d5a77f4f3b8d;

    // 0x1424a0e87: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xf099d5a77f4f3b8e;

    // 0x1424a0e9a: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed63 = 0x40;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x3d;
    *(uint64_t*)0x7fff001fed60 = v2965;

    // 0x1424a0ed4: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2871;

    // 0x1424a0f1c: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v3886;

    // 0x1424a0fd1: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v3449;

    // 0x1424a1015: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v3723;

    // 0x1424a101d: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4192;

    // 0x1424a1025: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v4207;

    // 0x1424a104d: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v2673;

    // 0x1424a1072: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x15c40c7d5fbb62e0;

    // 0x1424a113e: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v4527;

    // 0x1424a1148: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed38 = v4332;

    // 0x1424a1155: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v4558;

    // 0x1424a11b9: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x4256c78ed3e283c;

    // 0x1424a11f0: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4740;

    // 0x1424a1201: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v4769;

    // 0x1424a1225: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v4815;

    // 0x1424a123c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x1058e03de4e2bcf8;

    // 0x1424a1348: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5145;

    // 0x1424a136b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x7c;
    *(uint8_t*)0x7fff001fed36 = 0xea;
    *(uint8_t*)0x7fff001fed35 = 0x20;
    *(uint8_t*)0x7fff001fed34 = 0x7;
    *(uint8_t*)0x7fff001fed33 = 0x31;
    *(uint8_t*)0x7fff001fed32 = 0x7b;
    *(uint8_t*)0x7fff001fed31 = 0xa3;
    *(uint64_t*)0x7fff001fed30 = v5180;

    // 0x1424a1384: mov qword ptr [rbp - 0x110], rax
    *(uint64_t*)0x7fff001fed20 = v5197;

    // 0x1424a139d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5214;

    // 0x1424a13af: mov qword ptr [rbp - 0x108], rax
    *(uint64_t*)0x7fff001fed28 = v5229;

    // 0x1424a13c1: mov qword ptr [rcx + rbx], rax
    *(uint64_t*)0x7fff001fed98 = v5229;

    // 0x1424a13f3: mov qword ptr [rsi + rbx], rcx
    *(uint64_t*)0x7fff001fed98 = v5297;

    // 0x1424a13fa: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v5312;

    // 0x1424a1408: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v5341;

    // 0x1424a1428: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v5383;

    // 0x1424a1503: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v5627;

    // 0x1424a154f: cmp r13, rcx
    *(bytes<0>*)<sym> = t577;

    // 0x1424a158a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t578;
    *(uint8_t*)0x7fff001fedfe = t579;
    *(uint8_t*)0x7fff001fedfd = t580;
    *(uint8_t*)0x7fff001fedfc = t581;
    *(uint8_t*)0x7fff001fedfb = t582;
    *(uint8_t*)0x7fff001fedfa = t583;
    *(uint8_t*)0x7fff001fedf9 = t584;
    *(uint64_t*)0x7fff001fedf8 = v5797;

    // 0x1424a15b9: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v5861;

    // 0x1424a15de: mov qword ptr [rbp - 0xf0], r13
    *(uint64_t*)0x7fff001fed40 = v5779;

    // 0x1424a15ef: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5931;

    // 0x1424a1642: mov qword ptr [rax], rdi
    *(uint64_t*)0x7fff001fee40 = v5939;

    // 0x1424a1645: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t585;
    *(uint8_t*)0x7fff001fee4e = t586;
    *(uint8_t*)0x7fff001fee4d = t587;
    *(uint8_t*)0x7fff001fee4c = t588;
    *(uint8_t*)0x7fff001fee4b = t589;
    *(uint8_t*)0x7fff001fee4a = t590;
    *(uint8_t*)0x7fff001fee49 = t591;
    *(uint64_t*)0x7fff001fee48 = v6022;

    // 0x1424a165b: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v6058;

    // 0x1424a1698: add qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t592;
    *(uint8_t*)0x7fff001fed5e = t593;
    *(uint8_t*)0x7fff001fed5d = t594;
    *(uint8_t*)0x7fff001fed5c = t595;
    *(uint8_t*)0x7fff001fed5b = t596;
    *(uint8_t*)0x7fff001fed5a = t597;
    *(uint8_t*)0x7fff001fed59 = t598;
    *(uint64_t*)0x7fff001fed58 = t599;

    // 0x1424a16ac: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v6141;

    // 0x1424a16c8: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v6171;

    // 0x1424a16df: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6204;

    // 0x1424a1712: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v6271;

    // 0x1424a177e: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v6390;

    // 0x1424a17a7: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6439;

    // 0x1424a17b3: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v6456;

    // 0x1424a17bb: mov qword ptr [rbp - 0x88], r9
    *(uint64_t*)0x7fff001feda8 = v6471;

    // 0x1424a17c6: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v6486;

    // 0x1424a17cd: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v6501;

    // 0x1424a17f6: mov qword ptr [r9 + 0x48], r12
    *(uint64_t*)0x7fff001fee88 = v6548;

    // 0x1424a180f: mov qword ptr [r9 + 0x50], r12
    *(uint8_t*)0x7fff001fee97 = t600;
    *(uint8_t*)0x7fff001fee96 = t601;
    *(uint8_t*)0x7fff001fee95 = t602;
    *(uint8_t*)0x7fff001fee94 = t603;
    *(uint8_t*)0x7fff001fee93 = t604;
    *(uint8_t*)0x7fff001fee92 = t605;
    *(uint8_t*)0x7fff001fee91 = t606;
    *(uint64_t*)0x7fff001fee90 = v6585;

    // 0x1424a182b: mov qword ptr [r9 + 0x88], r12
    *(uint8_t*)0x7fff001feecf = t607;
    *(uint8_t*)0x7fff001feece = t608;
    *(uint8_t*)0x7fff001feecd = t609;
    *(uint8_t*)0x7fff001feecc = t610;
    *(uint8_t*)0x7fff001feecb = t611;
    *(uint8_t*)0x7fff001feeca = t612;
    *(uint8_t*)0x7fff001feec9 = t613;
    *(uint64_t*)0x7fff001feec8 = v6620;

    // 0x1424a1852: mov qword ptr [r9 + 0xa8], r12
    *(uint64_t*)0x7fff001feee8 = v6656;

    // 0x1424a1891: mov qword ptr [r12 + 0xf0], rbx
    *(uint64_t*)0x7fff001fef30 = v6767;

    // 0x1424a18b1: mov qword ptr [r12 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = t614;
    *(uint8_t*)0x7fff001fef3e = t615;
    *(uint8_t*)0x7fff001fef3d = t616;
    *(uint8_t*)0x7fff001fef3c = t617;
    *(uint8_t*)0x7fff001fef3b = t618;
    *(uint8_t*)0x7fff001fef3a = t619;
    *(uint8_t*)0x7fff001fef39 = t620;
    *(uint64_t*)0x7fff001fef38 = v6802;

    // 0x1424a18ff: mov qword ptr [r12 + 0x108], rdi
    *(uint64_t*)0x7fff001fef48 = v6871;

    // 0x1424a1943: mov qword ptr [r12 + 0x128], rsi
    *(uint64_t*)0x7fff001fef68 = v6933;

    // 0x1424a1963: mov qword ptr [r12 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t621;
    *(uint8_t*)0x7fff001fef96 = t622;
    *(uint8_t*)0x7fff001fef95 = t623;
    *(uint8_t*)0x7fff001fef94 = t624;
    *(uint8_t*)0x7fff001fef93 = t625;
    *(uint8_t*)0x7fff001fef92 = t626;
    *(uint8_t*)0x7fff001fef91 = t627;
    *(uint64_t*)0x7fff001fef90 = v6968;

    // 0x1424a1983: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t628;
    *(uint8_t*)0x7fff001fef9e = t629;
    *(uint8_t*)0x7fff001fef9d = t630;
    *(uint8_t*)0x7fff001fef9c = t631;
    *(uint8_t*)0x7fff001fef9b = t632;
    *(uint8_t*)0x7fff001fef9a = t633;
    *(uint8_t*)0x7fff001fef99 = t634;
    *(uint64_t*)0x7fff001fef98 = v7003;

    // 0x1424a19d0: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t635;
    *(uint8_t*)0x7fff001fefb6 = t636;
    *(uint8_t*)0x7fff001fefb5 = t637;
    *(uint8_t*)0x7fff001fefb4 = t638;
    *(uint8_t*)0x7fff001fefb3 = t639;
    *(uint8_t*)0x7fff001fefb2 = t640;
    *(uint8_t*)0x7fff001fefb1 = t641;
    *(uint64_t*)0x7fff001fefb0 = v7092;

    // 0x1424a1a54: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v7253;

    // 0x1424a1a75: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7292;

    // 0x1424a1a9f: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7341;

    // 0x1424a1aab: mov qword ptr [r12 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v7360;

    // 0x141b6645d: push rbp
    *(uint8_t*)0x7fff001fee37 = t642;
    *(uint8_t*)0x7fff001fee36 = t643;
    *(uint8_t*)0x7fff001fee35 = t644;
    *(uint8_t*)0x7fff001fee34 = t645;
    *(uint8_t*)0x7fff001fee33 = t646;
    *(uint8_t*)0x7fff001fee32 = t647;
    *(uint8_t*)0x7fff001fee31 = t648;
    *(uint64_t*)0x7fff001fee30 = v7510;

    // 0x141b6646d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t649;
    *(uint8_t*)0x7fff001fedde = t650;
    *(uint8_t*)0x7fff001feddd = t651;
    *(uint8_t*)0x7fff001feddc = t652;
    *(uint8_t*)0x7fff001feddb = t653;
    *(uint8_t*)0x7fff001fedda = t654;
    *(uint8_t*)0x7fff001fedd9 = t655;
    *(uint64_t*)0x7fff001fedd8 = v7537;

    // 0x141b66479: mov qword ptr [rbp - 0x90], r8
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v7550;

    // 0x141b66492: cmp r11, rax
    *(bytes<0>*)<sym> = 0x56d687d32f1fa463;

    // 0x141b66495: setb byte ptr [rbp - 5]
    *(uint8_t*)0x7fff001fee2b = 0x0;

    // 0x141b664a6: cmp r11, rax
    *(bytes<0>*)<sym> = 0x56d687d32f1fa464;

    // 0x141b664be: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t656;
    *(uint8_t*)0x7fff001fee1e = t657;
    *(uint8_t*)0x7fff001fee1d = t658;
    *(uint8_t*)0x7fff001fee1c = t659;
    *(uint8_t*)0x7fff001fee1b = t660;
    *(uint8_t*)0x7fff001fee1a = t661;
    *(uint8_t*)0x7fff001fee19 = t662;
    *(uint64_t*)0x7fff001fee18 = v7610;

    // 0x141b664cf: mov qword ptr [rbp - 0x1e0], rdi
    *(uint8_t*)0x7fff001fec57 = 0x39;
    *(uint8_t*)0x7fff001fec56 = 0xe;
    *(uint8_t*)0x7fff001fec55 = 0x46;
    *(uint8_t*)0x7fff001fec54 = 0xe2;
    *(uint8_t*)0x7fff001fec53 = 0xf;
    *(uint8_t*)0x7fff001fec52 = 0x3f;
    *(uint8_t*)0x7fff001fec51 = 0x6;
    *(uint64_t*)0x7fff001fec50 = v7627;

    // 0x141b664e5: mov qword ptr [rbp - 0x1e8], r14
    *(uint8_t*)0x7fff001fec4f = 0xd9;
    *(uint8_t*)0x7fff001fec4e = 0xb4;
    *(uint8_t*)0x7fff001fec4d = 0x92;
    *(uint8_t*)0x7fff001fec4c = 0xd8;
    *(uint8_t*)0x7fff001fec4b = 0xcd;
    *(uint8_t*)0x7fff001fec4a = 0x48;
    *(uint8_t*)0x7fff001fec49 = 0x3d;
    *(uint64_t*)0x7fff001fec48 = v7654;

    // 0x141b664f0: mov qword ptr [rbp - 0x1f0], rdx
    *(uint8_t*)0x7fff001fec47 = 0xff;
    *(uint8_t*)0x7fff001fec46 = 0xff;
    *(uint8_t*)0x7fff001fec45 = 0xff;
    *(uint8_t*)0x7fff001fec44 = 0xff;
    *(uint8_t*)0x7fff001fec43 = 0xff;
    *(uint8_t*)0x7fff001fec42 = 0xff;
    *(uint8_t*)0x7fff001fec41 = 0xff;
    *(uint64_t*)0x7fff001fec40 = v7673;

    // 0x141b66566: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7804;

    // 0x141b66579: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xca3f7992cd5c654;

    // 0x141b6657f: mov qword ptr [rbp - 0x1c0], rax
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v7846;

    // 0x141b66596: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v7702;

    // 0x141b665bc: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v7747;

    // 0x141b665ca: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2698c729b30af472;

    // 0x141b665d1: mov byte ptr [rbp - 6], r15b
    *(uint8_t*)0x7fff001fee2a = 0x0;

    // 0x141b6661c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x74c1828696ec4c9b;

    // 0x141b66631: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x6c;
    *(uint8_t*)0x7fff001fed6e = 0x1;
    *(uint8_t*)0x7fff001fed6d = 0xe9;
    *(uint8_t*)0x7fff001fed6c = 0xf8;
    *(uint8_t*)0x7fff001fed6b = 0xf5;
    *(uint8_t*)0x7fff001fed6a = 0x53;
    *(uint8_t*)0x7fff001fed69 = 0xfb;
    *(uint64_t*)0x7fff001fed68 = v8056;

    // 0x141b6663d: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = t663;
    *(uint8_t*)0x7fff001fecce = t664;
    *(uint8_t*)0x7fff001feccd = t665;
    *(uint8_t*)0x7fff001feccc = t666;
    *(uint8_t*)0x7fff001feccb = t667;
    *(uint8_t*)0x7fff001fecca = t668;
    *(uint8_t*)0x7fff001fecc9 = t669;
    *(uint64_t*)0x7fff001fecc8 = v8069;

    // 0x141b66649: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = t670;
    *(uint8_t*)0x7fff001fee16 = t671;
    *(uint8_t*)0x7fff001fee15 = t672;
    *(uint8_t*)0x7fff001fee14 = t673;
    *(uint8_t*)0x7fff001fee13 = t674;
    *(uint8_t*)0x7fff001fee12 = t675;
    *(uint8_t*)0x7fff001fee11 = t676;
    *(uint64_t*)0x7fff001fee10 = v8082;

    // 0x141b66652: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x60;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x4;
    *(uint64_t*)0x7fff001feca0 = v8095;

    // 0x141b66661: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t677;
    *(uint8_t*)0x7fff001fee0e = t678;
    *(uint8_t*)0x7fff001fee0d = t679;
    *(uint8_t*)0x7fff001fee0c = t680;
    *(uint8_t*)0x7fff001fee0b = t681;
    *(uint8_t*)0x7fff001fee0a = t682;
    *(uint8_t*)0x7fff001fee09 = t683;
    *(uint64_t*)0x7fff001fee08 = v8108;

    // 0x141b6666d: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8121;

    // 0x141b66679: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8134;

    // 0x141b66688: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t684;
    *(uint8_t*)0x7fff001fed46 = t685;
    *(uint8_t*)0x7fff001fed45 = t686;
    *(uint8_t*)0x7fff001fed44 = t687;
    *(uint8_t*)0x7fff001fed43 = t688;
    *(uint8_t*)0x7fff001fed42 = t689;
    *(uint8_t*)0x7fff001fed41 = t690;
    *(uint64_t*)0x7fff001fed40 = v8147;

    // 0x141b66697: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v8160;

    // 0x141b666a6: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v8173;

    // 0x141b666b5: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = t691;
    *(uint8_t*)0x7fff001fec8e = t692;
    *(uint8_t*)0x7fff001fec8d = t693;
    *(uint8_t*)0x7fff001fec8c = t694;
    *(uint8_t*)0x7fff001fec8b = t695;
    *(uint8_t*)0x7fff001fec8a = t696;
    *(uint8_t*)0x7fff001fec89 = t697;
    *(uint64_t*)0x7fff001fec88 = v8186;

    // 0x141b666c4: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t698;
    *(uint8_t*)0x7fff001fed9e = t699;
    *(uint8_t*)0x7fff001fed9d = t700;
    *(uint8_t*)0x7fff001fed9c = t701;
    *(uint8_t*)0x7fff001fed9b = t702;
    *(uint8_t*)0x7fff001fed9a = t703;
    *(uint8_t*)0x7fff001fed99 = t704;
    *(uint64_t*)0x7fff001fed98 = v8199;

    // 0x141b666d3: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x0;
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint64_t*)0x7fff001fec78 = v8212;

    // 0x141b666e2: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8225;

    // 0x141b666f1: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t705;
    *(uint8_t*)0x7fff001fed76 = t706;
    *(uint8_t*)0x7fff001fed75 = t707;
    *(uint8_t*)0x7fff001fed74 = t708;
    *(uint8_t*)0x7fff001fed73 = t709;
    *(uint8_t*)0x7fff001fed72 = t710;
    *(uint8_t*)0x7fff001fed71 = t711;
    *(uint64_t*)0x7fff001fed70 = v8238;

    // 0x141b66708: movdqu xmmword ptr [rax + r13], xmm0
    *(uint8_t*)0x7fff001fed2f = 0xff;
    *(uint8_t*)0x7fff001fed2e = 0xff;
    *(uint8_t*)0x7fff001fed2d = 0xff;
    *(uint8_t*)0x7fff001fed2c = 0xff;
    *(uint8_t*)0x7fff001fed2b = 0xff;
    *(uint8_t*)0x7fff001fed2a = 0xff;
    *(uint8_t*)0x7fff001fed29 = 0xff;
    *(uint128_t*)0x7fff001fed20 = 0xffffffffffffffffd9b492d8cd483df8;

    // 0x141b66712: mov dword ptr [rbp - 0x64], esi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x141b6674c: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x99;
    *(uint8_t*)0x7fff001fed5e = 0xf9;
    *(uint8_t*)0x7fff001fed5d = 0xf9;
    *(uint8_t*)0x7fff001fed5c = 0x42;
    *(uint8_t*)0x7fff001fed5b = 0x39;
    *(uint8_t*)0x7fff001fed5a = 0x11;
    *(uint8_t*)0x7fff001fed59 = 0x4c;
    *(uint64_t*)0x7fff001fed58 = v8336;

    // 0x141b66760: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x9a;
    *(uint8_t*)0x7fff001fed3e = 0x4b;
    *(uint8_t*)0x7fff001fed3d = 0xed;
    *(uint8_t*)0x7fff001fed3c = 0x98;
    *(uint8_t*)0x7fff001fed3b = 0xc1;
    *(uint8_t*)0x7fff001fed3a = 0x38;
    *(uint8_t*)0x7fff001fed39 = 0xc9;
    *(uint64_t*)0x7fff001fed38 = v8356;

    // 0x141b66771: mov qword ptr [rdx + rcx], rsi
    *(uint8_t*)0x7fff001fed27 = 0x9a;
    *(uint8_t*)0x7fff001fed26 = 0x4b;
    *(uint8_t*)0x7fff001fed25 = 0xed;
    *(uint8_t*)0x7fff001fed24 = 0x98;
    *(uint64_t*)0x7fff001fed20 = v8356;

    // 0x141b66799: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8017;

    // 0x141b66853: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v8625;

    // 0x141b6685b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8643;

    // 0x141b6686d: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t712;
    *(uint8_t*)0x7fff001fed7e = t713;
    *(uint8_t*)0x7fff001fed7d = t714;
    *(uint8_t*)0x7fff001fed7c = t715;
    *(uint8_t*)0x7fff001fed7b = t716;
    *(uint8_t*)0x7fff001fed7a = t717;
    *(uint8_t*)0x7fff001fed79 = t718;
    *(uint64_t*)0x7fff001fed78 = v8663;

    // 0x141b66882: mov qword ptr [rbp - 0x1d8], rcx
    *(uint8_t*)0x7fff001fec5f = t719;
    *(uint8_t*)0x7fff001fec5e = t720;
    *(uint8_t*)0x7fff001fec5d = t721;
    *(uint8_t*)0x7fff001fec5c = t722;
    *(uint8_t*)0x7fff001fec5b = t723;
    *(uint8_t*)0x7fff001fec5a = t724;
    *(uint8_t*)0x7fff001fec59 = t725;
    *(uint64_t*)0x7fff001fec58 = v8680;

    // 0x141b6688c: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = t726;
    *(uint8_t*)0x7fff001fec66 = t727;
    *(uint8_t*)0x7fff001fec65 = t728;
    *(uint8_t*)0x7fff001fec64 = t729;
    *(uint8_t*)0x7fff001fec63 = t730;
    *(uint8_t*)0x7fff001fec62 = t731;
    *(uint8_t*)0x7fff001fec61 = t732;
    *(uint64_t*)0x7fff001fec60 = v8695;

    // 0x141b66896: mov qword ptr [rbp - 0x1c8], rbx
    *(uint8_t*)0x7fff001fec6f = t733;
    *(uint8_t*)0x7fff001fec6e = t734;
    *(uint8_t*)0x7fff001fec6d = t735;
    *(uint8_t*)0x7fff001fec6c = t736;
    *(uint8_t*)0x7fff001fec6b = t737;
    *(uint8_t*)0x7fff001fec6a = t738;
    *(uint8_t*)0x7fff001fec69 = t739;
    *(uint64_t*)0x7fff001fec68 = v8714;

    // 0x141b6689d: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x73;
    *(uint8_t*)0x7fff001fee06 = 0x92;
    *(uint8_t*)0x7fff001fee05 = 0x21;
    *(uint8_t*)0x7fff001fee04 = 0x5;
    *(uint8_t*)0x7fff001fee03 = 0x76;
    *(uint8_t*)0x7fff001fee02 = 0x66;
    *(uint8_t*)0x7fff001fee01 = 0xeb;
    *(uint64_t*)0x7fff001fee00 = v7563;

    // 0x141b668c2: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v8772;

    // 0x141b668e6: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b668ed: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v8825;

    // 0x141b668f8: mov byte ptr [rbp - 4], r11b
    *(uint8_t*)0x7fff001fee2c = 0x1;

    // 0x141b66935: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v8568;

    // 0x141b6694b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b66952: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v8943;

    // 0x141b6695f: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v8956;

    // 0x141b669a8: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b669af: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v9055;

    // 0x141b669be: mov dword ptr [rbp - 0xcc], ebx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x1;
    *(uint32_t*)0x7fff001fed64 = 0x1;

    // 0x141b669c9: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9081;

    // 0x141b66a04: mov word ptr [rcx + rax], r15w
    *(uint16_t*)0x7fff001fed20 = 0xb1f8;

    // 0x141b66a15: cmp qword ptr [rbp - 0x30], rax
    *(bytes<0>*)<sym> = 0xdb2867ffba73e4aa;

    // 0x141b66a1f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v9185;

    // 0x141b66a36: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t740;
    *(uint8_t*)0x7fff001fed8e = t741;
    *(uint8_t*)0x7fff001fed8d = t742;
    *(uint8_t*)0x7fff001fed8c = t743;
    *(uint8_t*)0x7fff001fed8b = t744;
    *(uint8_t*)0x7fff001fed8a = t745;
    *(uint8_t*)0x7fff001fed89 = t746;
    *(uint64_t*)0x7fff001fed88 = v9204;

    // 0x141b66a58: cmp r10, rax
    *(bytes<0>*)<sym> = t747;

    // 0x141b66a5b: mov eax, r13d
    *(bytes<0>*)<sym> = t748;

    // 0x141b66a5e: adc eax, 0
    *(bytes<0>*)<sym> = t749;

    // 0x141b66a80: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v9297;

    // 0x141b66a87: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v6675;

    // 0x141b66acc: cmp ax, bx
    *(bytes<0>*)<sym> = 0xee08;

    // 0x141b66ad5: cmp dx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b66b04: cmp di, bx
    *(bytes<0>*)<sym> = 0xf63b;

    // 0x141b66b0e: test r8d, 0x1fff
    *(bytes<0>*)<sym> = 0x9c5;

    // 0x141b66b1f: cmp r9w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b66b2a: test ecx, 0x1fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141b66b6b: cmp rcx, 0x20
    *(bytes<0>*)<sym> = t750;

    // 0x141b66b6f: adc r13d, 0
    *(bytes<0>*)<sym> = t751;

    // 0x141b66b90: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9737;

    // 0x141b66b97: imul eax, dword ptr [rbp - 0x20], 0x94ce9fa1
    *(bytes<0>*)<sym> = t752;

    // 0x141b66ba0: and esi, eax
    *(bytes<0>*)<sym> = t753;

    // 0x141b66ba2: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t754;

    // 0x141b66ba8: sub edx, esi
    *(bytes<0>*)<sym> = t755;

    // 0x141b66baa: sub edx, esi
    *(bytes<0>*)<sym> = t756;

    // 0x141b66bb2: and r12d, r15d
    *(bytes<0>*)<sym> = t757;

    // 0x141b66bb5: and edx, r15d
    *(bytes<0>*)<sym> = t758;

    // 0x141b66bc6: shr r11d, 0xd
    *(bytes<0>*)<sym> = t759;

    // 0x141b66bca: add edi, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x141b66bd0: shr r9d, 0xc
    *(bytes<0>*)<sym> = t761;

    // 0x141b66bd6: cmp r8w, r12w
    *(bytes<0>*)<sym> = t762;

    // 0x141b66be0: cmp dx, r12w
    *(bytes<0>*)<sym> = t763;

    // 0x141b66be8: add edi, ebx
    *(bytes<0>*)<sym> = t764;

    // 0x141b66bed: and r12d, r15d
    *(bytes<0>*)<sym> = t765;

    // 0x141b66bf0: sub edi, r9d
    *(bytes<0>*)<sym> = t766;

    // 0x141b66bf3: sub edi, r8d
    *(bytes<0>*)<sym> = t767;

    // 0x141b66bf6: and r15d, edi
    *(bytes<0>*)<sym> = t768;

    // 0x141b66bf9: shl edi, 0xd
    *(bytes<0>*)<sym> = t769;

    // 0x141b66bfc: or edi, edx
    *(bytes<0>*)<sym> = t770;

    // 0x141b66c01: shr eax, 0x1a
    *(bytes<0>*)<sym> = t771;

    // 0x141b66c04: shr esi, 0x19
    *(bytes<0>*)<sym> = t772;

    // 0x141b66c07: cmp r10w, r12w
    *(bytes<0>*)<sym> = t773;

    // 0x141b66c0e: add r11d, ebx
    *(bytes<0>*)<sym> = t774;

    // 0x141b66c11: test r11d, 0x1fff
    *(bytes<0>*)<sym> = t775;

    // 0x141b66c21: cmp r15w, r12w
    *(bytes<0>*)<sym> = t776;

    // 0x141b66c28: add r9d, r8d
    *(bytes<0>*)<sym> = t777;

    // 0x141b66c2b: neg r9d
    *(bytes<0>*)<sym> = t778;

    // 0x141b66c2e: test r9d, 0x1fff
    *(bytes<0>*)<sym> = t779;

    // 0x141b66c49: and edi, r14d
    *(bytes<0>*)<sym> = t780;

    // 0x141b66c4c: movzx eax, al
    *(bytes<0>*)<sym> = t781;
    *(bytes<0>*)<sym> = t782;

    // 0x141b66c4f: shl eax, 0x1a
    *(bytes<0>*)<sym> = t783;

    // 0x141b66c52: or edi, eax
    *(bytes<0>*)<sym> = t784;

    // 0x141b66cb2: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2b3716e395f89c9b;

    // 0x141b66cb8: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v10233;

    // 0x141b66ccb: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x2b3716e395f89c9c;

    // 0x141b66d0f: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xa2;
    *(uint8_t*)0x7fff001fecfe = 0x55;
    *(uint8_t*)0x7fff001fecfd = 0x6c;
    *(uint8_t*)0x7fff001fecfc = 0x6d;
    *(uint8_t*)0x7fff001fecfb = 0x80;
    *(uint8_t*)0x7fff001fecfa = 0x4a;
    *(uint8_t*)0x7fff001fecf9 = 0x80;
    *(uint64_t*)0x7fff001fecf8 = v10313;

    // 0x141b66d43: mov qword ptr [rbp - 0xa0], r14
    *(uint8_t*)0x7fff001fed97 = t785;
    *(uint8_t*)0x7fff001fed96 = t786;
    *(uint8_t*)0x7fff001fed95 = t787;
    *(uint8_t*)0x7fff001fed94 = t788;
    *(uint8_t*)0x7fff001fed93 = t789;
    *(uint8_t*)0x7fff001fed92 = t790;
    *(uint8_t*)0x7fff001fed91 = t791;
    *(uint64_t*)0x7fff001fed90 = v10402;

    // 0x141b66d68: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x65;
    *(uint8_t*)0x7fff001fecf6 = 0xb4;
    *(uint8_t*)0x7fff001fecf5 = 0x12;
    *(uint8_t*)0x7fff001fecf4 = 0x67;
    *(uint8_t*)0x7fff001fecf3 = 0x3e;
    *(uint8_t*)0x7fff001fecf2 = 0xc7;
    *(uint8_t*)0x7fff001fecf1 = 0x36;
    *(uint64_t*)0x7fff001fecf0 = v10437;

    // 0x141b66ddb: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x1;
    *(uint8_t*)0x7fff001fed0b = 0x40;
    *(uint8_t*)0x7fff001fed0a = 0x4;
    *(uint8_t*)0x7fff001fed09 = 0xea;
    *(uint64_t*)0x7fff001fed08 = v10576;

    // 0x141b66e3e: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fecbf = 0x26;
    *(uint8_t*)0x7fff001fecbe = 0x74;
    *(uint8_t*)0x7fff001fecbd = 0x4e;
    *(uint8_t*)0x7fff001fecbc = 0x41;
    *(uint8_t*)0x7fff001fecbb = 0x1a;
    *(uint8_t*)0x7fff001fecba = 0xaa;
    *(uint8_t*)0x7fff001fecb9 = 0xf8;
    *(uint64_t*)0x7fff001fecb8 = v10688;

    // 0x141b66e50: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = 0xf3;
    *(uint8_t*)0x7fff001fecb6 = 0xd8;
    *(uint8_t*)0x7fff001fecb5 = 0x12;
    *(uint8_t*)0x7fff001fecb4 = 0xd2;
    *(uint8_t*)0x7fff001fecb3 = 0xf1;
    *(uint8_t*)0x7fff001fecb2 = 0xa0;
    *(uint8_t*)0x7fff001fecb1 = 0x2d;
    *(uint64_t*)0x7fff001fecb0 = v10717;

    // 0x141b66f81: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v10528;

    // 0x141b66f9c: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11094;

    // 0x141b66fdd: mov qword ptr [rbp - 0x148], rsi
    *(uint8_t*)0x7fff001fecef = t792;
    *(uint8_t*)0x7fff001fecee = t793;
    *(uint8_t*)0x7fff001feced = t794;
    *(uint8_t*)0x7fff001fecec = t795;
    *(uint8_t*)0x7fff001feceb = t796;
    *(uint8_t*)0x7fff001fecea = t797;
    *(uint8_t*)0x7fff001fece9 = t798;
    *(uint64_t*)0x7fff001fece8 = v11178;

    // 0x141b67059: and r8d, ebx
    *(bytes<0>*)<sym> = t799;

    // 0x141b6705c: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = t800;
    *(uint8_t*)0x7fff001fedfe = t801;
    *(uint8_t*)0x7fff001fedfd = t802;
    *(uint8_t*)0x7fff001fedfc = t803;
    *(uint8_t*)0x7fff001fedfb = t804;
    *(uint8_t*)0x7fff001fedfa = t805;
    *(uint8_t*)0x7fff001fedf9 = t806;
    *(uint64_t*)0x7fff001fedf8 = v11329;

    // 0x141b67084: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11382;

    // 0x141b67099: cmp r9, rcx
    *(bytes<0>*)<sym> = t807;

    // 0x141b6709c: sete byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t808;
    *(uint8_t*)0x7fff001fee2f = t808;

    // 0x141b670d9: cmp r15, rcx
    *(bytes<0>*)<sym> = t809;

    // 0x141b670e0: mov byte ptr [rbp - 3], r8b
    *(uint8_t*)0x7fff001fee2d = t810;
    *(uint8_t*)0x7fff001fee2d = t810;

    // 0x141b67114: mov dword ptr [rcx + r12], edi
    *(uint8_t*)0x7fff001fed23 = t811;
    *(uint8_t*)0x7fff001fed22 = t812;
    *(uint8_t*)0x7fff001fed21 = t813;
    *(uint32_t*)0x7fff001fed20 = v10127;

    // 0x141b6712c: cmp r15, rcx
    *(bytes<0>*)<sym> = t814;

    // 0x141b67133: mov byte ptr [rbp - 2], r15b
    *(uint8_t*)0x7fff001fee2e = t815;
    *(uint8_t*)0x7fff001fee2e = t815;

    // 0x141b6719d: movzx eax, r8b
    *(bytes<0>*)<sym> = t816;
    *(bytes<0>*)<sym> = t817;

    // 0x141b671a4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11723;

    // 0x141b671af: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = t818;
    *(uint8_t*)0x7fff001fedc6 = t819;
    *(uint8_t*)0x7fff001fedc5 = t820;
    *(uint8_t*)0x7fff001fedc4 = t821;
    *(uint8_t*)0x7fff001fedc3 = t822;
    *(uint8_t*)0x7fff001fedc2 = t823;
    *(uint8_t*)0x7fff001fedc1 = t824;
    *(uint64_t*)0x7fff001fedc0 = v11745;

    // 0x141b671e0: lea eax, [rdx + 1]
    *(bytes<0>*)<sym> = t825;

    // 0x141b671e3: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t826;
    *(uint8_t*)0x7fff001fed16 = t827;
    *(uint8_t*)0x7fff001fed15 = t828;
    *(uint8_t*)0x7fff001fed14 = t829;
    *(uint8_t*)0x7fff001fed13 = t830;
    *(uint8_t*)0x7fff001fed12 = t831;
    *(uint8_t*)0x7fff001fed11 = t832;
    *(uint64_t*)0x7fff001fed10 = v11798;

    // 0x141b671ee: and ecx, eax
    *(bytes<0>*)<sym> = t833;

    // 0x141b6720b: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x28;
    *(uint8_t*)0x7fff001fed1e = 0xa7;
    *(uint8_t*)0x7fff001fed1d = 0xf4;
    *(uint8_t*)0x7fff001fed1c = 0xb0;
    *(uint8_t*)0x7fff001fed1b = 0x8b;
    *(uint8_t*)0x7fff001fed1a = 0xd9;
    *(uint8_t*)0x7fff001fed19 = 0x22;
    *(uint64_t*)0x7fff001fed18 = v11835;

    // 0x141b67271: mov esi, edx
    *(bytes<0>*)<sym> = t834;

    // 0x141b67273: or esi, eax
    *(bytes<0>*)<sym> = t835;

    // 0x141b67277: cmp r13, r11
    *(bytes<0>*)<sym> = t836;

    // 0x141b67281: cmp r14, r11
    *(bytes<0>*)<sym> = t837;

    // 0x141b6728b: cmp r15, r9
    *(bytes<0>*)<sym> = t838;

    // 0x141b6728e: adc r13d, esi
    *(bytes<0>*)<sym> = t839;

    // 0x141b67291: add edx, eax
    *(bytes<0>*)<sym> = t840;

    // 0x141b67293: cmp r15, r14
    *(bytes<0>*)<sym> = t841;

    // 0x141b67296: adc edx, edi
    *(bytes<0>*)<sym> = t842;

    // 0x141b672b0: mov qword ptr [rax + rsi], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x4;
    *(uint8_t*)0x7fff001ff009 = 0xea;
    *(uint64_t*)0x7fff001ff008 = v12035;

    // 0x141b672b4: sub edx, r13d
    *(bytes<0>*)<sym> = t843;

    // 0x141b67352: mov r14d, ecx
    *(bytes<0>*)<sym> = t844;

    // 0x141b6743e: and edi, 0x297594
    *(bytes<0>*)<sym> = t845;

    // 0x141b67447: cmp r10, rbx
    *(bytes<0>*)<sym> = t846;

    // 0x141b6744e: or r14d, edi
    *(bytes<0>*)<sym> = t847;

    // 0x141b67451: cmp rbx, r11
    *(bytes<0>*)<sym> = t848;

    // 0x141b6745c: mov qword ptr [rdi], r11
    *(uint8_t*)0x7fff001fee47 = t849;
    *(uint8_t*)0x7fff001fee46 = t850;
    *(uint8_t*)0x7fff001fee45 = t851;
    *(uint8_t*)0x7fff001fee44 = t852;
    *(uint8_t*)0x7fff001fee43 = t853;
    *(uint8_t*)0x7fff001fee42 = t854;
    *(uint8_t*)0x7fff001fee41 = t855;
    *(uint64_t*)0x7fff001fee40 = v12571;

    // 0x141b6745f: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fee4f = t856;
    *(uint8_t*)0x7fff001fee4e = t857;
    *(uint8_t*)0x7fff001fee4d = t858;
    *(uint8_t*)0x7fff001fee4c = t859;
    *(uint8_t*)0x7fff001fee4b = t860;
    *(uint8_t*)0x7fff001fee4a = t861;
    *(uint8_t*)0x7fff001fee49 = t862;
    *(uint64_t*)0x7fff001fee48 = v12394;

    // 0x141b67463: adc edx, 0
    *(bytes<0>*)<sym> = t863;

    // 0x141b67466: sub edx, r14d
    *(bytes<0>*)<sym> = t864;

    // 0x141b67469: add edx, 0x14baca
    *(bytes<0>*)<sym> = t865;

    // 0x141b67502: mov qword ptr [r14 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t866;
    *(uint8_t*)0x7fff001fee76 = t867;
    *(uint8_t*)0x7fff001fee75 = t868;
    *(uint8_t*)0x7fff001fee74 = t869;
    *(uint8_t*)0x7fff001fee73 = t870;
    *(uint8_t*)0x7fff001fee72 = t871;
    *(uint8_t*)0x7fff001fee71 = t872;
    *(uint64_t*)0x7fff001fee70 = v12816;

    // 0x141b6751d: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12851;

    // 0x141b67543: mov qword ptr [r14 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t873;
    *(uint8_t*)0x7fff001fee8e = t874;
    *(uint8_t*)0x7fff001fee8d = t875;
    *(uint8_t*)0x7fff001fee8c = t876;
    *(uint8_t*)0x7fff001fee8b = t877;
    *(uint8_t*)0x7fff001fee8a = t878;
    *(uint8_t*)0x7fff001fee89 = t879;
    *(uint64_t*)0x7fff001fee88 = v12914;

    // 0x141b67560: mov qword ptr [r14 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t880;
    *(uint8_t*)0x7fff001fee96 = t881;
    *(uint8_t*)0x7fff001fee95 = t882;
    *(uint8_t*)0x7fff001fee94 = t883;
    *(uint8_t*)0x7fff001fee93 = t884;
    *(uint8_t*)0x7fff001fee92 = t885;
    *(uint8_t*)0x7fff001fee91 = t886;
    *(uint64_t*)0x7fff001fee90 = v12945;

    // 0x141b67573: mov qword ptr [r14 + 0xa8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v12970;

    // 0x141b675eb: mov qword ptr [r9 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t887;
    *(uint8_t*)0x7fff001fef2e = t888;
    *(uint8_t*)0x7fff001fef2d = t889;
    *(uint8_t*)0x7fff001fef2c = t890;
    *(uint8_t*)0x7fff001fef2b = t891;
    *(uint8_t*)0x7fff001fef2a = t892;
    *(uint8_t*)0x7fff001fef29 = t893;
    *(uint64_t*)0x7fff001fef28 = v13123;

    // 0x141b676a4: mov qword ptr [r9 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t894;
    *(uint8_t*)0x7fff001fef36 = t895;
    *(uint8_t*)0x7fff001fef35 = t896;
    *(uint8_t*)0x7fff001fef34 = t897;
    *(uint8_t*)0x7fff001fef33 = t898;
    *(uint8_t*)0x7fff001fef32 = t899;
    *(uint8_t*)0x7fff001fef31 = t900;
    *(uint64_t*)0x7fff001fef30 = v13327;

    // 0x141b676e3: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v13378;

    // 0x141b6772a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t901;
    *(uint8_t*)0x7fff001fed9e = t902;
    *(uint8_t*)0x7fff001fed9d = t903;
    *(uint8_t*)0x7fff001fed9c = t904;
    *(uint8_t*)0x7fff001fed9b = t905;
    *(uint8_t*)0x7fff001fed9a = t906;
    *(uint8_t*)0x7fff001fed99 = t907;
    *(uint64_t*)0x7fff001fed98 = v13481;

    // 0x141b6787f: mov qword ptr [rdx + 0x108], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v13358;

    // 0x141b678e1: movzx esi, sil
    *(bytes<0>*)<sym> = t908;
    *(bytes<0>*)<sym> = t909;

    // 0x141b678e9: or esi, r10d
    *(bytes<0>*)<sym> = t910;

    // 0x141b67925: mov qword ptr [rsi + 0x128], r11
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v14050;

    // 0x141b67932: mov qword ptr [rsi + 0x150], r15
    *(uint8_t*)0x7fff001fef97 = t911;
    *(uint8_t*)0x7fff001fef96 = t912;
    *(uint8_t*)0x7fff001fef95 = t913;
    *(uint8_t*)0x7fff001fef94 = t914;
    *(uint8_t*)0x7fff001fef93 = t915;
    *(uint8_t*)0x7fff001fef92 = t916;
    *(uint8_t*)0x7fff001fef91 = t917;
    *(uint64_t*)0x7fff001fef90 = v13441;

    // 0x141b67946: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t918;
    *(uint8_t*)0x7fff001fef9e = t919;
    *(uint8_t*)0x7fff001fef9d = t920;
    *(uint8_t*)0x7fff001fef9c = t921;
    *(uint8_t*)0x7fff001fef9b = t922;
    *(uint8_t*)0x7fff001fef9a = t923;
    *(uint8_t*)0x7fff001fef99 = t924;
    *(uint64_t*)0x7fff001fef98 = v14106;

    // 0x141b67953: mov qword ptr [rsi + 0x168], rbx
    *(uint64_t*)0x7fff001fefa8 = v14127;

    // 0x141b6795a: mov qword ptr [rsi + 0x160], r9
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint64_t*)0x7fff001fefa0 = v14119;

    // 0x141b67976: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t925;
    *(uint8_t*)0x7fff001fed7e = t926;
    *(uint8_t*)0x7fff001fed7d = t927;
    *(uint8_t*)0x7fff001fed7c = t928;
    *(uint8_t*)0x7fff001fed7b = t929;
    *(uint8_t*)0x7fff001fed7a = t930;
    *(uint8_t*)0x7fff001fed79 = t931;
    *(uint64_t*)0x7fff001fed78 = v14161;

    // 0x141b67acb: mov qword ptr [r12 + 0x170], r14
    *(uint8_t*)0x7fff001fefb7 = t932;
    *(uint8_t*)0x7fff001fefb6 = t933;
    *(uint8_t*)0x7fff001fefb5 = t934;
    *(uint8_t*)0x7fff001fefb4 = t935;
    *(uint8_t*)0x7fff001fefb3 = t936;
    *(uint8_t*)0x7fff001fefb2 = t937;
    *(uint8_t*)0x7fff001fefb1 = t938;
    *(uint64_t*)0x7fff001fefb0 = v14492;

    // 0x141b67af0: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t939;
    *(uint8_t*)0x7fff001fefde = t940;
    *(uint8_t*)0x7fff001fefdd = t941;
    *(uint8_t*)0x7fff001fefdc = t942;
    *(uint8_t*)0x7fff001fefdb = t943;
    *(uint8_t*)0x7fff001fefda = t944;
    *(uint8_t*)0x7fff001fefd9 = t945;
    *(uint64_t*)0x7fff001fefd8 = v14541;

    // 0x141b67b0f: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v14572;

    // 0x1403db467: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xb4;
    *(uint64_t*)0x7fff001fee38 = 0x1403db46c;

    // 0x1403db474: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xb4;
    *(uint64_t*)0x7fff001feff8 = 0x1403db478;

    // 0x14004ea0f: push r15
    *(uint8_t*)0x7fff001feff7 = t946;
    *(uint8_t*)0x7fff001feff6 = t947;
    *(uint8_t*)0x7fff001feff5 = t948;
    *(uint8_t*)0x7fff001feff4 = t949;
    *(uint8_t*)0x7fff001feff3 = t950;
    *(uint8_t*)0x7fff001feff2 = t951;
    *(uint8_t*)0x7fff001feff1 = t952;
    *(uint64_t*)0x7fff001feff0 = v14741;

    // 0x14004ea11: push r14
    *(uint8_t*)0x7fff001fefef = t953;
    *(uint8_t*)0x7fff001fefee = t954;
    *(uint8_t*)0x7fff001fefed = t955;
    *(uint8_t*)0x7fff001fefec = t956;
    *(uint8_t*)0x7fff001fefeb = t957;
    *(uint8_t*)0x7fff001fefea = t958;
    *(uint8_t*)0x7fff001fefe9 = t959;
    *(uint64_t*)0x7fff001fefe8 = v14717;

    // 0x14004ea13: push r13
    *(uint8_t*)0x7fff001fefe7 = t960;
    *(uint8_t*)0x7fff001fefe6 = t961;
    *(uint8_t*)0x7fff001fefe5 = t962;
    *(uint8_t*)0x7fff001fefe4 = t963;
    *(uint8_t*)0x7fff001fefe3 = t964;
    *(uint8_t*)0x7fff001fefe2 = t965;
    *(uint8_t*)0x7fff001fefe1 = t966;
    *(uint64_t*)0x7fff001fefe0 = v14739;

    // 0x14004ea15: push r12
    *(uint8_t*)0x7fff001fefdf = t967;
    *(uint8_t*)0x7fff001fefde = t968;
    *(uint8_t*)0x7fff001fefdd = t969;
    *(uint8_t*)0x7fff001fefdc = t970;
    *(uint8_t*)0x7fff001fefdb = t971;
    *(uint8_t*)0x7fff001fefda = t972;
    *(uint8_t*)0x7fff001fefd9 = t973;
    *(uint64_t*)0x7fff001fefd8 = v14715;

    // 0x14004ea17: push rsi
    *(uint8_t*)0x7fff001fefd7 = t974;
    *(uint8_t*)0x7fff001fefd6 = t975;
    *(uint8_t*)0x7fff001fefd5 = t976;
    *(uint8_t*)0x7fff001fefd4 = t977;
    *(uint8_t*)0x7fff001fefd3 = t978;
    *(uint8_t*)0x7fff001fefd2 = t979;
    *(uint8_t*)0x7fff001fefd1 = t980;
    *(uint64_t*)0x7fff001fefd0 = v14725;

    // 0x14004ea18: push rdi
    *(uint8_t*)0x7fff001fefcf = t981;
    *(uint8_t*)0x7fff001fefce = t982;
    *(uint8_t*)0x7fff001fefcd = t983;
    *(uint8_t*)0x7fff001fefcc = t984;
    *(uint8_t*)0x7fff001fefcb = t985;
    *(uint8_t*)0x7fff001fefca = t986;
    *(uint8_t*)0x7fff001fefc9 = t987;
    *(uint64_t*)0x7fff001fefc8 = v14757;

    // 0x14004ea19: push rbp
    *(uint8_t*)0x7fff001fefc7 = t988;
    *(uint8_t*)0x7fff001fefc6 = t989;
    *(uint8_t*)0x7fff001fefc5 = t990;
    *(uint8_t*)0x7fff001fefc4 = t991;
    *(uint8_t*)0x7fff001fefc3 = t992;
    *(uint8_t*)0x7fff001fefc2 = t993;
    *(uint8_t*)0x7fff001fefc1 = t994;
    *(uint64_t*)0x7fff001fefc0 = v14747;

    // 0x14004ea1a: push rbx
    *(uint8_t*)0x7fff001fefbf = t995;
    *(uint8_t*)0x7fff001fefbe = t996;
    *(uint8_t*)0x7fff001fefbd = t997;
    *(uint8_t*)0x7fff001fefbc = t998;
    *(uint8_t*)0x7fff001fefbb = t999;
    *(uint8_t*)0x7fff001fefba = t1000;
    *(uint8_t*)0x7fff001fefb9 = t1001;
    *(uint64_t*)0x7fff001fefb8 = v14755;

    // 0x14004ea6c: test rdx, rdx
    *(bytes<0>*)<sym> = v14761;

    // 0x14004ea95: mov qword ptr [rsp + 0x28], rbx
    *(uint8_t*)0x7fff001fefaf = t1002;
    *(uint8_t*)0x7fff001fefae = t1003;
    *(uint8_t*)0x7fff001fefad = t1004;
    *(uint8_t*)0x7fff001fefac = t1005;
    *(uint8_t*)0x7fff001fefab = t1006;
    *(uint8_t*)0x7fff001fefaa = t1007;
    *(uint8_t*)0x7fff001fefa9 = t1008;
    *(uint64_t*)0x7fff001fefa8 = v14939;

    // 0x14004ea9d: cmp rbx, rsi
    *(bytes<0>*)<sym> = t1009;

    // 0x14004ead0: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fefb7 = t1010;
    *(uint8_t*)0x7fff001fefb6 = t1011;
    *(uint8_t*)0x7fff001fefb5 = t1012;
    *(uint8_t*)0x7fff001fefb4 = t1013;
    *(uint8_t*)0x7fff001fefb3 = t1014;
    *(uint8_t*)0x7fff001fefb2 = t1015;
    *(uint8_t*)0x7fff001fefb1 = t1016;
    *(uint64_t*)0x7fff001fefb0 = v15004;

    // 0x14004eb26: cmp qword ptr [rbx + 8], rsi
    *(bytes<0>*)<sym> = t1009;

    // 0x14004eb89: imul ecx, dword ptr [rsp + 0x28], 0x725ec43e
    *(bytes<0>*)<sym> = t1017;

    // 0x14004eb91: xor ecx, 0x6e38c555
    *(bytes<0>*)<sym> = t1018;
```
