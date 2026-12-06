# Devirtualized pseudocode — chain driver_140456366

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140456366` |
| seed | `0x904e7afd5fe3446a` |
| insns_emulated | `4000` |
| expected_insns | `1919` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac14642704877f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1846 |
| raw mem_writes | 5805 |
| stmts after lifting | 3805 |
| constant-only writes before fold | 2215 |
| constant-only writes after fold  | 2215 |
| byte-stores coalesced | 194 |
| stmts killed by DCE | 1594 |
| CSE duplicate RHS avoided | 53 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.77 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048781
```

## CSE common sub-expressions

```
    t1 = concat(extract<63:8>(v2403), 0x1)
    t2 = (v3552 + v3091)
    t3 = (v2818 - v3559)
    t4 = (v3575 + v3567)
    t5 = (v3594 + v3559)
    t6 = (v5330 ^ v5326)
    t7 = (v5332 * v5326)
    t8 = (v5343 >> 0x3c)
    t9 = (v5352 >> 0x20)
   t10 = (v5354 >> (zext<64>(extract<7:0>(v5345)) & 0x3f))
   t11 = (v5361 ^ v5339)
   t12 = (v5377 ^ v5375)
   t13 = (v5379 * v5375)
   t14 = (v5390 >> 0x3c)
   t15 = (v5399 >> 0x20)
   t16 = (v5401 >> (zext<64>(extract<7:0>(v5392)) & 0x3f))
   t17 = (v5368 * v5326)
   t18 = (v5408 ^ v5386)
   t19 = (v5419 * v5375)
   t20 = (v5415 ^ v5426)
   t21 = (v5439 ^ v5437)
   t22 = (v5441 * v5437)
   t23 = (v5452 >> 0x3c)
   t24 = (v5461 >> 0x20)
   t25 = (v5463 >> (zext<64>(extract<7:0>(v5454)) & 0x3f))
   t26 = (v5477 ^ v5430)
   t27 = (v5470 ^ v5448)
   t28 = (v5486 * v5437)
   t29 = (v5493 ^ v5426)
   t30 = (v5504 ^ v5497)
   t31 = (v5506 | v5479)
   t32 = (v5522 ^ v5520)
   t33 = (v5524 * v5520)
   t34 = (v5535 >> 0x3c)
   t35 = (v5544 >> 0x20)
   t36 = (v5546 >> (zext<64>(extract<7:0>(v5537)) & 0x3f))
   t37 = (v5553 ^ v5531)
   t38 = (v5560 * v5520)
   t39 = (v5567 ^ v5426)
   t40 = (v5578 ^ v5571)
   t41 = (v5580 | v5513)
   t42 = concat(0x0, ((v5654 == 1) ? 0x1 : 0x0))
   t43 = (v5328 ^ v5667)
   t44 = (v5669 * v5667)
   t45 = (v5680 >> 0x3c)
   t46 = (v5689 >> 0x20)
   t47 = (v5691 >> (zext<64>(extract<7:0>(v5682)) & 0x3f))
   t48 = (v5698 ^ v5676)
   t49 = (v5705 * v5667)
   t50 = (v5712 ^ v5426)
   t51 = (v5757 + v5749)
   t52 = (v5820 - v5822)
   t53 = (v5856 * v5822)
   t54 = concat(extract<63:8>(v5915), 0x1)
   t55 = (v6042 - v6044)
   t56 = (v6054 + v6044)
   t57 = (v6077 - v6079)
   t58 = (v6089 + v6079)
   t59 = (v6112 * v6114)
   t60 = (v6281 * v3065)
   t61 = (v6304 - v6306)
   t62 = (v6316 + v6306)
   t63 = (v6341 - v6343)
   t64 = (v6353 + v6343)
   t65 = (v6378 * v6380)
   t66 = (v6390 * v6386)
   t67 = (v6392 + v6382)
   t68 = (v6404 * v6380)
   t69 = (v6386 * v6376)
   t70 = (v6410 + v6406)
   t71 = (v6565 + v6339)
   t72 = (v6584 & v6573)
   t73 = (v6339 >> 0x25)
   t74 = zext<?>(v6653)
   t75 = (v6654 << 0x25)
   t76 = (v6586 + v6671)
   t77 = (v6679 + v6662)
   t78 = (v5716 + v6721)
   t79 = (v6787 + v6779)
   t80 = (v7724 * v7572)
   t81 = (v7741 * v7572)
   t82 = (v9627 ^ v9623)
   t83 = (v9629 * v9623)
   t84 = (v9640 >> 0x3c)
   t85 = (v9649 >> 0x20)
   t86 = (v9651 >> (zext<64>(extract<7:0>(v9642)) & 0x3f))
   t87 = (v9667 ^ v9665)
   t88 = (v9671 * v9665)
   t89 = (v9682 >> 0x3c)
   t90 = (v9691 >> 0x20)
   t91 = (v9693 >> (zext<64>(extract<7:0>(v9684)) & 0x3f))
   t92 = (v9658 ^ v9636)
   t93 = (v9707 * v9623)
   t94 = (v9700 ^ v9678)
   t95 = (v9718 * v9665)
   t96 = (v9714 ^ v9725)
   t97 = (v9736 ^ v9729)
   t98 = (v9747 ^ v9745)
   t99 = (v9749 * v9745)
  t100 = (v9760 >> 0x3c)
  t101 = (v9769 >> 0x20)
  t102 = (v9771 >> (zext<64>(extract<7:0>(v9762)) & 0x3f))
  t103 = (v9778 ^ v9756)
  t104 = (v9785 * v9745)
  t105 = (v9792 ^ v9725)
  t106 = (v9803 ^ v9796)
  t107 = (v9805 | v9738)
  t108 = concat(0x0, ((v9859 == 1) ? 0x1 : 0x0))
  t109 = (v9865 ^ v9863)
  t110 = (v9867 * v9863)
  t111 = (v9878 >> 0x3c)
  t112 = (v9887 >> 0x20)
  t113 = (v9889 >> (zext<64>(extract<7:0>(v9880)) & 0x3f))
  t114 = (v9896 ^ v9874)
  t115 = (v9918 * v9863)
  t116 = concat(0x0, (0x1 & ((v9859 == 1) ? 0x1 : 0x0)))
  t117 = (v9925 ^ v9725)
  t118 = concat(0x0, ((v9953 == 1) ? 0x1 : 0x0))
  t119 = zext<?>(v9960)
  t120 = zext<?>(v9963)
  t121 = (v9986 ^ v9984)
  t122 = (v9988 * v9984)
  t123 = (v9999 >> 0x3c)
  t124 = (v10008 >> 0x20)
  t125 = (v10010 >> (zext<64>(extract<7:0>(v10001)) & 0x3f))
  t126 = (v10017 ^ v9995)
  t127 = (v10024 * v9984)
  t128 = (v10031 ^ v9725)
  t129 = (v10061 - v10053)
  t130 = (v10071 + v10063)
  t131 = (v10073 * v9971)
  t132 = (v10081 + v10053)
  t133 = (v10399 - v10127)
  t134 = (v10538 - v10127)
  t135 = (v10540 - v10422)
  t136 = (v10560 ^ v10556)
  t137 = (v10562 * v10556)
  t138 = (v10573 >> 0x3c)
  t139 = (v10582 >> 0x20)
  t140 = (v10584 >> (zext<64>(extract<7:0>(v10575)) & 0x3f))
  t141 = (v10598 + v10548)
  t142 = (v10591 ^ v10569)
  t143 = (v10608 * v10556)
  t144 = (v10621 ^ v10619)
  t145 = (v10623 * v10619)
  t146 = (v10634 >> 0x3c)
  t147 = (v10643 >> 0x20)
  t148 = (v10645 >> (zext<64>(extract<7:0>(v10636)) & 0x3f))
  t149 = (v10652 ^ v10630)
  t150 = (v10659 * v10619)
  t151 = (v10666 ^ v10615)
  t152 = (v10677 ^ v10670)
  t153 = (v10688 ^ v10686)
  t154 = (v10690 * v10686)
  t155 = (v10701 >> 0x3c)
  t156 = (v10710 >> 0x20)
  t157 = (v10712 >> (zext<64>(extract<7:0>(v10703)) & 0x3f))
  t158 = (v10719 ^ v10697)
  t159 = (v10726 * v10686)
  t160 = (v10733 ^ v10615)
  t161 = (v10746 ^ v10744)
  t162 = (v10748 * v10744)
  t163 = (v10759 >> 0x3c)
  t164 = (v10768 >> 0x20)
  t165 = (v10770 >> (zext<64>(extract<7:0>(v10761)) & 0x3f))
  t166 = (v10784 ^ v10737)
  t167 = (v10786 | v10679)
  t168 = (v10777 ^ v10755)
  t169 = (v10800 * v10744)
  t170 = (v10807 ^ v10615)
  t171 = (v10818 ^ v10811)
  t172 = (v10853 + v10127)
  t173 = (v10863 - v10855)
  t174 = (v10820 | v10793)
  t175 = concat(0x0, ((v10902 == 1) ? 0x1 : 0x0))
  t176 = (v10558 ^ v10906)
  t177 = (v10908 * v10906)
  t178 = (v10919 >> 0x3c)
  t179 = (v10928 >> 0x20)
  t180 = (v10930 >> (zext<64>(extract<7:0>(v10921)) & 0x3f))
  t181 = (v10937 ^ v10915)
  t182 = (v10951 * v10906)
  t183 = (v10958 ^ v10615)
  t184 = (v10969 - v10127)
  t185 = (v10971 - v10422)
  t186 = (v11003 + v10995)
  t187 = (v10855 + v7340)
  t188 = (v11029 + v11021)
  t189 = (v11077 - v11079)
  t190 = (v11081 + v11068)
  t191 = (v11097 + v11089)
  t192 = (v11107 | v9822)
  t193 = (v11099 * v11109)
  t194 = -(v11079)
  t195 = (v11122 - v11116)
  t196 = (v11140 + v11116)
  t197 = (v11079 + v11144)
  t198 = -(v11144)
  t199 = (v11231 - v11075)
  t200 = (v11233 - v11224)
  t201 = (v11249 + v11241)
  t202 = (v11429 * v11431)
  t203 = (v11420 | v11109)
  t204 = (v11444 * v11431)
  t205 = (v11452 * v11450)
  t206 = (v11454 + v11433)
  t207 = (v11446 * v11427)
  t208 = (v11489 * v11431)
  t209 = (v11431 * v11450)
  t210 = (v11491 + v11466)
  t211 = (v11481 + v11499)
  t212 = (v11466 - v11515)
  t213 = (v11519 + v11495)
  t214 = (v11537 + v11499)
  t215 = (v11544 - v11515)
  t216 = (v11576 + v11568)
  t217 = (v11515 + v11458)
  t218 = (v11674 * v11109)
  t219 = -(v11682)
  t220 = (v11706 - v11682)
  t221 = (v11714 + v11756)
  t222 = (v11738 - v11756)
  t223 = (v11746 - v11756)
  t224 = concat(extract<63:8>(v11881), 0x1)
  t225 = (v11979 * v11981)
  t226 = (v11437 * v11981)
  t227 = (v11993 * v11991)
  t228 = (v11995 + v11983)
  t229 = (v11987 * v11977)
  t230 = (v12011 * v11981)
  t231 = (v11981 * v11991)
  t232 = (v12013 + v7574)
  t233 = (v12023 + v12007)
  t234 = (v12031 + v12007)
  t235 = (v12061 - v12047)
  t236 = (v12063 + v12017)
  t237 = (v11999 + v12047)
  t238 = (v12053 - v12047)
  t239 = (v12200 * v12208)
  t240 = (v12190 + v12210)
  t241 = (v12216 - v12210)
  t242 = (v12240 - v12224)
  t243 = (v12264 + v12262)
  t244 = (v12282 + v12274)
  t245 = (v12319 + v10035)
  t246 = (v12327 * v12208)
  t247 = (v12174 - v12345)
  t248 = (v12337 + v12359)
  t249 = (v10962 + v12375)
  t250 = (v12377 + v12359)
  t251 = (v12405 + v12397)
  t252 = (v12423 + v12415)
  t253 = (v12524 * v12208)
  t254 = (v12514 - v12526)
  t255 = (v12538 + v12530)
  t256 = (v12530 - v12548)
  t257 = (v12522 + v12552)
  t258 = (v12580 + v12572)
  t259 = (v12602 + v12594)
  t260 = (v12624 + v12526)
  t261 = (v12632 + v12548)
  t262 = (v12672 + v12664)
  t263 = (v12674 + v11045)
  t264 = (v12925 * v12923)
  t265 = (v12931 >> 0x20)
  t266 = (v12940 >> 0x3c)
  t267 = (v12933 >> (zext<64>(extract<7:0>(v12942)) & 0x3f))
  t268 = (v12949 ^ v12927)
  t269 = (v12956 * v12923)
  t270 = (v12963 ^ v12917)
  t271 = (v12974 * v12967)
  t272 = (v12980 ^ v12976)
  t273 = (v12982 * v12915)
  t274 = (v12993 * v12967)
  t275 = -(v12995)
  t276 = (v13011 * v12967)
  t277 = -(v13013)
  t278 = (v13029 * v12967)
  t279 = (v13035 ^ v12917)
  t280 = (v13037 ^ v13031)
  t281 = (v12919 * v12967)
  t282 = (v13071 - v13067)
  t283 = extract<63:56>(v2048)
  t284 = extract<55:48>(v2048)
  t285 = extract<47:40>(v2048)
  t286 = extract<39:32>(v2048)
  t287 = extract<31:24>(v2048)
  t288 = extract<23:16>(v2048)
  t289 = extract<15:8>(v2048)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2054)
  t298 = extract<55:48>(v2054)
  t299 = extract<47:40>(v2054)
  t300 = extract<39:32>(v2054)
  t301 = extract<31:24>(v2054)
  t302 = extract<23:16>(v2054)
  t303 = extract<15:8>(v2054)
  t304 = extract<63:56>(v2058)
  t305 = extract<55:48>(v2058)
  t306 = extract<47:40>(v2058)
  t307 = extract<39:32>(v2058)
  t308 = extract<31:24>(v2058)
  t309 = extract<23:16>(v2058)
  t310 = extract<15:8>(v2058)
  t311 = extract<63:56>(v2056)
  t312 = extract<55:48>(v2056)
  t313 = extract<47:40>(v2056)
  t314 = extract<39:32>(v2056)
  t315 = extract<31:24>(v2056)
  t316 = extract<23:16>(v2056)
  t317 = extract<15:8>(v2056)
  t318 = extract<63:56>(v2051)
  t319 = extract<55:48>(v2051)
  t320 = extract<47:40>(v2051)
  t321 = extract<39:32>(v2051)
  t322 = extract<31:24>(v2051)
  t323 = extract<23:16>(v2051)
  t324 = extract<15:8>(v2051)
  t325 = extract<63:56>(v2053)
  t326 = extract<55:48>(v2053)
  t327 = extract<47:40>(v2053)
  t328 = extract<39:32>(v2053)
  t329 = extract<31:24>(v2053)
  t330 = extract<23:16>(v2053)
  t331 = extract<15:8>(v2053)
  t332 = extract<63:56>(v2055)
  t333 = extract<55:48>(v2055)
  t334 = extract<47:40>(v2055)
  t335 = extract<39:32>(v2055)
  t336 = extract<31:24>(v2055)
  t337 = extract<23:16>(v2055)
  t338 = extract<15:8>(v2055)
  t339 = extract<63:56>(v2057)
  t340 = extract<55:48>(v2057)
  t341 = extract<47:40>(v2057)
  t342 = extract<39:32>(v2057)
  t343 = extract<31:24>(v2057)
  t344 = extract<23:16>(v2057)
  t345 = extract<15:8>(v2057)
  t346 = extract<63:56>(v2403)
  t347 = extract<55:48>(v2403)
  t348 = extract<47:40>(v2403)
  t349 = extract<39:32>(v2403)
  t350 = extract<31:24>(v2403)
  t351 = extract<23:16>(v2403)
  t352 = extract<15:8>(v2403)
  t353 = extract<63:56>(v2059)
  t354 = extract<55:48>(v2059)
  t355 = extract<47:40>(v2059)
  t356 = extract<39:32>(v2059)
  t357 = extract<31:24>(v2059)
  t358 = extract<23:16>(v2059)
  t359 = extract<15:8>(v2059)
  t360 = extract<63:56>(v2049)
  t361 = extract<55:48>(v2049)
  t362 = extract<47:40>(v2049)
  t363 = extract<39:32>(v2049)
  t364 = extract<31:24>(v2049)
  t365 = extract<23:16>(v2049)
  t366 = extract<15:8>(v2049)
  t367 = extract<63:56>(v2974)
  t368 = extract<55:48>(v2974)
  t369 = extract<47:40>(v2974)
  t370 = extract<39:32>(v2974)
  t371 = extract<31:24>(v2974)
  t372 = extract<23:16>(v2974)
  t373 = extract<15:8>(v2974)
  t374 = extract<63:56>(v3000)
  t375 = extract<55:48>(v3000)
  t376 = extract<47:40>(v3000)
  t377 = extract<39:32>(v3000)
  t378 = extract<31:24>(v3000)
  t379 = extract<23:16>(v3000)
  t380 = extract<15:8>(v3000)
  t381 = extract<63:56>(v3013)
  t382 = extract<55:48>(v3013)
  t383 = extract<47:40>(v3013)
  t384 = extract<39:32>(v3013)
  t385 = extract<31:24>(v3013)
  t386 = extract<23:16>(v3013)
  t387 = extract<15:8>(v3013)
  t388 = extract<63:56>(v3039)
  t389 = extract<55:48>(v3039)
  t390 = extract<47:40>(v3039)
  t391 = extract<39:32>(v3039)
  t392 = extract<31:24>(v3039)
  t393 = extract<23:16>(v3039)
  t394 = extract<15:8>(v3039)
  t395 = extract<63:56>(v3065)
  t396 = extract<55:48>(v3065)
  t397 = extract<47:40>(v3065)
  t398 = extract<39:32>(v3065)
  t399 = extract<31:24>(v3065)
  t400 = extract<23:16>(v3065)
  t401 = extract<15:8>(v3065)
  t402 = extract<63:56>(v3078)
  t403 = extract<55:48>(v3078)
  t404 = extract<47:40>(v3078)
  t405 = extract<39:32>(v3078)
  t406 = extract<31:24>(v3078)
  t407 = extract<23:16>(v3078)
  t408 = extract<15:8>(v3078)
  t409 = extract<63:56>(v3091)
  t410 = extract<55:48>(v3091)
  t411 = extract<47:40>(v3091)
  t412 = extract<39:32>(v3091)
  t413 = extract<31:24>(v3091)
  t414 = extract<23:16>(v3091)
  t415 = extract<15:8>(v3091)
  t416 = extract<63:56>(v3104)
  t417 = extract<55:48>(v3104)
  t418 = extract<47:40>(v3104)
  t419 = extract<39:32>(v3104)
  t420 = extract<31:24>(v3104)
  t421 = extract<23:16>(v3104)
  t422 = extract<15:8>(v3104)
  t423 = extract<63:56>(v5915)
  t424 = extract<55:48>(v5915)
  t425 = extract<47:40>(v5915)
  t426 = extract<39:32>(v5915)
  t427 = extract<31:24>(v5915)
  t428 = extract<23:16>(v5915)
  t429 = extract<15:8>(v5915)
  t430 = extract<63:56>(v6058)
  t431 = extract<55:48>(v6058)
  t432 = extract<47:40>(v6058)
  t433 = extract<39:32>(v6058)
  t434 = extract<31:24>(v6058)
  t435 = extract<23:16>(v6058)
  t436 = extract<15:8>(v6058)
  t437 = extract<63:56>(v6093)
  t438 = extract<55:48>(v6093)
  t439 = extract<47:40>(v6093)
  t440 = extract<39:32>(v6093)
  t441 = extract<31:24>(v6093)
  t442 = extract<23:16>(v6093)
  t443 = extract<15:8>(v6093)
  t444 = extract<63:56>(v6124)
  t445 = extract<55:48>(v6124)
  t446 = extract<47:40>(v6124)
  t447 = extract<39:32>(v6124)
  t448 = extract<31:24>(v6124)
  t449 = extract<23:16>(v6124)
  t450 = extract<15:8>(v6124)
  t451 = extract<63:56>(v6289)
  t452 = extract<55:48>(v6289)
  t453 = extract<47:40>(v6289)
  t454 = extract<39:32>(v6289)
  t455 = extract<31:24>(v6289)
  t456 = extract<23:16>(v6289)
  t457 = extract<15:8>(v6289)
  t458 = extract<63:56>(v6320)
  t459 = extract<55:48>(v6320)
  t460 = extract<47:40>(v6320)
  t461 = extract<39:32>(v6320)
  t462 = extract<31:24>(v6320)
  t463 = extract<23:16>(v6320)
  t464 = extract<15:8>(v6320)
  t465 = extract<63:56>(v6357)
  t466 = extract<55:48>(v6357)
  t467 = extract<47:40>(v6357)
  t468 = extract<39:32>(v6357)
  t469 = extract<31:24>(v6357)
  t470 = extract<23:16>(v6357)
  t471 = extract<15:8>(v6357)
  t472 = extract<63:56>(v6426)
  t473 = extract<55:48>(v6426)
  t474 = extract<47:40>(v6426)
  t475 = extract<39:32>(v6426)
  t476 = extract<31:24>(v6426)
  t477 = extract<23:16>(v6426)
  t478 = extract<15:8>(v6426)
  t479 = (v6586 - v6577)
  t480 = ((0x5b52442 + extract<31:0>(v6631)) + zext<?>(v6647))
  t481 = extract<63:56>(v7313)
  t482 = extract<55:48>(v7313)
  t483 = extract<47:40>(v7313)
  t484 = extract<39:32>(v7313)
  t485 = extract<31:24>(v7313)
  t486 = extract<23:16>(v7313)
  t487 = extract<15:8>(v7313)
  t488 = extract<63:56>(v7353)
  t489 = extract<55:48>(v7353)
  t490 = extract<47:40>(v7353)
  t491 = extract<39:32>(v7353)
  t492 = extract<31:24>(v7353)
  t493 = extract<23:16>(v7353)
  t494 = extract<15:8>(v7353)
  t495 = extract<63:56>(v7366)
  t496 = extract<55:48>(v7366)
  t497 = extract<47:40>(v7366)
  t498 = extract<39:32>(v7366)
  t499 = extract<31:24>(v7366)
  t500 = extract<23:16>(v7366)
  t501 = extract<15:8>(v7366)
  t502 = extract<63:56>(v7531)
  t503 = extract<55:48>(v7531)
  t504 = extract<47:40>(v7531)
  t505 = extract<39:32>(v7531)
  t506 = extract<31:24>(v7531)
  t507 = extract<23:16>(v7531)
  t508 = extract<15:8>(v7531)
  t509 = extract<63:56>(v7546)
  t510 = extract<55:48>(v7546)
  t511 = extract<47:40>(v7546)
  t512 = extract<39:32>(v7546)
  t513 = extract<31:24>(v7546)
  t514 = extract<23:16>(v7546)
  t515 = extract<15:8>(v7546)
  t516 = extract<63:56>(v7574)
  t517 = extract<55:48>(v7574)
  t518 = extract<47:40>(v7574)
  t519 = extract<39:32>(v7574)
  t520 = extract<31:24>(v7574)
  t521 = extract<23:16>(v7574)
  t522 = extract<15:8>(v7574)
  t523 = extract<63:56>(v7587)
  t524 = extract<55:48>(v7587)
  t525 = extract<47:40>(v7587)
  t526 = extract<39:32>(v7587)
  t527 = extract<31:24>(v7587)
  t528 = extract<23:16>(v7587)
  t529 = extract<15:8>(v7587)
  t530 = extract<63:56>(v7726)
  t531 = extract<55:48>(v7726)
  t532 = extract<47:40>(v7726)
  t533 = extract<39:32>(v7726)
  t534 = extract<31:24>(v7726)
  t535 = extract<23:16>(v7726)
  t536 = extract<15:8>(v7726)
  t537 = extract<63:56>(v7743)
  t538 = extract<55:48>(v7743)
  t539 = extract<47:40>(v7743)
  t540 = extract<39:32>(v7743)
  t541 = extract<31:24>(v7743)
  t542 = extract<23:16>(v7743)
  t543 = extract<15:8>(v7743)
  t544 = extract<63:56>(v8144)
  t545 = extract<55:48>(v8144)
  t546 = extract<47:40>(v8144)
  t547 = extract<39:32>(v8144)
  t548 = extract<31:24>(v8144)
  t549 = extract<23:16>(v8144)
  t550 = extract<15:8>(v8144)
  t551 = extract<63:56>(v8980)
  t552 = extract<55:48>(v8980)
  t553 = extract<47:40>(v8980)
  t554 = extract<39:32>(v8980)
  t555 = extract<31:24>(v8980)
  t556 = extract<23:16>(v8980)
  t557 = extract<15:8>(v8980)
  t558 = (v9938 - v9945)
  t559 = (0x1 & ((v9859 == 1) ? 0x1 : 0x0))
  t560 = zext<?>(v9959)
  t561 = (extract<31:0>(v9957) & v9960)
  t562 = extract<63:56>(v9964)
  t563 = extract<55:48>(v9964)
  t564 = extract<47:40>(v9964)
  t565 = extract<39:32>(v9964)
  t566 = extract<31:24>(v9963)
  t567 = extract<23:16>(v9963)
  t568 = extract<15:8>(v9963)
  t569 = extract<63:56>(v10035)
  t570 = extract<55:48>(v10035)
  t571 = extract<47:40>(v10035)
  t572 = extract<39:32>(v10035)
  t573 = extract<31:24>(v10035)
  t574 = extract<23:16>(v10035)
  t575 = extract<15:8>(v10035)
  t576 = extract<63:56>(v11045)
  t577 = extract<55:48>(v11045)
  t578 = extract<47:40>(v11045)
  t579 = extract<39:32>(v11045)
  t580 = extract<31:24>(v11045)
  t581 = extract<23:16>(v11045)
  t582 = extract<15:8>(v11045)
  t583 = extract<63:56>(v11203)
  t584 = extract<55:48>(v11203)
  t585 = extract<47:40>(v11203)
  t586 = extract<39:32>(v11203)
  t587 = extract<31:24>(v11203)
  t588 = extract<23:16>(v11203)
  t589 = extract<15:8>(v11203)
  t590 = extract<63:56>(v11868)
  t591 = extract<55:48>(v11868)
  t592 = extract<47:40>(v11868)
  t593 = extract<39:32>(v11868)
  t594 = extract<31:24>(v11868)
  t595 = extract<23:16>(v11868)
  t596 = extract<15:8>(v11868)
  t597 = extract<63:56>(v11881)
  t598 = extract<55:48>(v11881)
  t599 = extract<47:40>(v11881)
  t600 = extract<39:32>(v11881)
  t601 = extract<31:24>(v11881)
  t602 = extract<23:16>(v11881)
  t603 = extract<15:8>(v11881)
  t604 = extract<63:56>(v11634)
  t605 = extract<55:48>(v11634)
  t606 = extract<47:40>(v11634)
  t607 = extract<39:32>(v11634)
  t608 = extract<31:24>(v11634)
  t609 = extract<23:16>(v11634)
  t610 = extract<15:8>(v11634)
  t611 = extract<63:56>(v11842)
  t612 = extract<55:48>(v11842)
  t613 = extract<47:40>(v11842)
  t614 = extract<39:32>(v11842)
  t615 = extract<31:24>(v11842)
  t616 = extract<23:16>(v11842)
  t617 = extract<15:8>(v11842)
  t618 = extract<63:56>(v11958)
  t619 = extract<55:48>(v11958)
  t620 = extract<47:40>(v11958)
  t621 = extract<39:32>(v11958)
  t622 = extract<31:24>(v11958)
  t623 = extract<23:16>(v11958)
  t624 = extract<15:8>(v11958)
  t625 = extract<63:56>(v12153)
  t626 = extract<55:48>(v12153)
  t627 = extract<47:40>(v12153)
  t628 = extract<39:32>(v12153)
  t629 = extract<31:24>(v12153)
  t630 = extract<23:16>(v12153)
  t631 = extract<15:8>(v12153)
  t632 = extract<63:56>(v12298)
  t633 = extract<55:48>(v12298)
  t634 = extract<47:40>(v12298)
  t635 = extract<39:32>(v12298)
  t636 = extract<31:24>(v12298)
  t637 = extract<23:16>(v12298)
  t638 = extract<15:8>(v12298)
  t639 = extract<63:56>(v12437)
  t640 = extract<55:48>(v12437)
  t641 = extract<47:40>(v12437)
  t642 = extract<39:32>(v12437)
  t643 = extract<31:24>(v12437)
  t644 = extract<23:16>(v12437)
  t645 = extract<15:8>(v12437)
  t646 = extract<63:56>(v12752)
  t647 = extract<55:48>(v12752)
  t648 = extract<47:40>(v12752)
  t649 = extract<39:32>(v12752)
  t650 = extract<31:24>(v12752)
  t651 = extract<23:16>(v12752)
  t652 = extract<15:8>(v12752)
  t653 = extract<63:56>(v12728)
  t654 = extract<55:48>(v12728)
  t655 = extract<47:40>(v12728)
  t656 = extract<39:32>(v12728)
  t657 = extract<31:24>(v12728)
  t658 = extract<23:16>(v12728)
  t659 = extract<15:8>(v12728)
  t660 = extract<63:56>(v12750)
  t661 = extract<55:48>(v12750)
  t662 = extract<47:40>(v12750)
  t663 = extract<39:32>(v12750)
  t664 = extract<31:24>(v12750)
  t665 = extract<23:16>(v12750)
  t666 = extract<15:8>(v12750)
  t667 = extract<63:56>(v12736)
  t668 = extract<55:48>(v12736)
  t669 = extract<47:40>(v12736)
  t670 = extract<39:32>(v12736)
  t671 = extract<31:24>(v12736)
  t672 = extract<23:16>(v12736)
  t673 = extract<15:8>(v12736)
  t674 = extract<63:56>(v12768)
  t675 = extract<55:48>(v12768)
  t676 = extract<47:40>(v12768)
  t677 = extract<39:32>(v12768)
  t678 = extract<31:24>(v12768)
  t679 = extract<23:16>(v12768)
  t680 = extract<15:8>(v12768)
  t681 = extract<63:56>(v12758)
  t682 = extract<55:48>(v12758)
  t683 = extract<47:40>(v12758)
  t684 = extract<39:32>(v12758)
  t685 = extract<31:24>(v12758)
  t686 = extract<23:16>(v12758)
  t687 = extract<15:8>(v12758)
  t688 = extract<63:56>(v12766)
  t689 = extract<55:48>(v12766)
  t690 = extract<47:40>(v12766)
  t691 = extract<39:32>(v12766)
  t692 = extract<31:24>(v12766)
  t693 = extract<23:16>(v12766)
  t694 = extract<15:8>(v12766)
  t695 = extract<63:56>(v12772)
  t696 = extract<55:48>(v12772)
  t697 = extract<47:40>(v12772)
  t698 = extract<39:32>(v12772)
  t699 = extract<31:24>(v12772)
  t700 = extract<23:16>(v12772)
  t701 = extract<15:8>(v12772)
  t702 = extract<7:0>(v13073)
  t703 = (0x2 * extract<7:0>(v13073))
  t704 = (0x3 * extract<7:0>(v13073))
  t705 = (0x4 * extract<7:0>(v13073))
  t706 = (0x5 * extract<7:0>(v13073))
  t707 = (0x6 * extract<7:0>(v13073))
  t708 = (0x7 * extract<7:0>(v13073))
  t709 = (0x8 * extract<7:0>(v13073))
  t710 = (0x9 * extract<7:0>(v13073))
  t711 = (0xa * extract<7:0>(v13073))
  t712 = (0xb * extract<7:0>(v13073))
  t713 = (0xc * extract<7:0>(v13073))
  t714 = (0xd * extract<7:0>(v13073))
  t715 = (0xe * extract<7:0>(v13073))
  t716 = (0xf * extract<7:0>(v13073))
  t717 = (0x10 * extract<7:0>(v13073))
  t718 = (0x11 * extract<7:0>(v13073))
  t719 = (0x12 * extract<7:0>(v13073))
  t720 = (0x13 * extract<7:0>(v13073))
  t721 = (0x14 * extract<7:0>(v13073))
  t722 = (0x15 * extract<7:0>(v13073))
  t723 = (0x16 * extract<7:0>(v13073))
  t724 = (0x17 * extract<7:0>(v13073))
  t725 = (0x18 * extract<7:0>(v13073))
  t726 = (0x19 * extract<7:0>(v13073))
  t727 = (0x1a * extract<7:0>(v13073))
  t728 = (0x1b * extract<7:0>(v13073))
  t729 = (0x1c * extract<7:0>(v13073))
  t730 = (0x1d * extract<7:0>(v13073))
  t731 = (0x1e * extract<7:0>(v13073))
  t732 = (0x1f * extract<7:0>(v13073))
  t733 = (0x20 * extract<7:0>(v13073))
  t734 = (0x21 * extract<7:0>(v13073))
  t735 = (0x22 * extract<7:0>(v13073))
  t736 = (0x23 * extract<7:0>(v13073))
  t737 = (0x24 * extract<7:0>(v13073))
  t738 = (0x25 * extract<7:0>(v13073))
  t739 = (0x26 * extract<7:0>(v13073))
  t740 = (0x27 * extract<7:0>(v13073))
  t741 = (0x28 * extract<7:0>(v13073))
  t742 = (0x29 * extract<7:0>(v13073))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141748b71: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1428bea85: mov rbp, rsp
    rbp = v2770;

    // 0x1428bea8f: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1428bea97: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1428bea9f: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1428beabb: mov rax, rcx
    rax = v2818;

    // 0x1428beac1: mov rdi, rax
    rdi = v2822;

    // 0x1428beb11: setb bl
    rbx = t1;

    // 0x1428beb17: or bl, r10b
    rbx = t1;

    // 0x1428beb1e: imul r8, r9
    r8 = v2842;

    // 0x1428beb42: mov rdi, qword ptr [r12 + 8]
    rdi = v2048;

    // 0x1428beb57: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2054;

    // 0x1428beb63: mov rdi, qword ptr [r12 + 0x88]
    rdi = v2058;

    // 0x1428beb6f: mov r15, qword ptr [r12 + 0xc0]
    r15 = v2390;

    // 0x1428beb7e: mov rdi, qword ptr [r12 + 0xe8]
    rdi = v2051;

    // 0x1428beb8d: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1428beb9c: mov rdi, qword ptr [r12 + 0x100]
    rdi = v2055;

    // 0x1428bebab: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1428bebba: mov r13, qword ptr [r12 + 0x158]
    r13 = v2059;

    // 0x1428bebc9: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1428bebf3: mov rdi, rax
    rdi = v2822;

    // 0x1428bec06: imul r8, r9
    r8 = v3151;

    // 0x1428bec21: mov r8, rax
    r8 = v2822;

    // 0x1428bec34: imul r10, r9
    r10 = v3211;

    // 0x1428bec4f: mov r10, rax
    r10 = v2822;

    // 0x1428bec62: imul r11, r9
    r11 = v3271;

    // 0x1428bec79: mov r10, rax
    r10 = v2822;

    // 0x1428bec8c: imul rbx, r9
    rbx = v3320;

    // 0x1428becb3: imul r10, r9
    r10 = v3367;

    // 0x1428bece0: mov rsi, rax
    rsi = v3424;

    // 0x1428becf4: mov rax, r14
    rax = v2807;

    // 0x1428becf7: mov r14, r15
    r14 = v3026;

    // 0x1428bed28: sub rdx, r10
    rdx = v3506;

    // 0x1428bed38: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2897;

    // 0x1428bed40: add r15, r10
    r15 = v3514;

    // 0x1428bed50: add rdx, r13
    rdx = t2;

    // 0x1428bed53: sub rcx, rdx
    rcx = t3;

    // 0x1428bed60: add r10, rcx
    r10 = t4;

    // 0x1428bed6a: imul r10, rcx
    r10 = v3577;

    // 0x1428bed7f: mov rax, qword ptr [rbp - 0x48]
    rax = v2987;

    // 0x1428bed83: mov r12, rax
    r12 = v3611;

    // 0x1428bed8d: mov rcx, r12
    rcx = v3622;

    // 0x1428bed94: mov r9, r12
    r9 = v3622;

    // 0x1428bed9e: add r10, rdx
    r10 = t5;

    // 0x1428bedb2: mov r14, rax
    r14 = v3611;

    // 0x1428bedb5: mov rdx, rax
    rdx = v3611;

    // 0x1428bedbf: mov rcx, r14
    rcx = v3683;

    // 0x1428bedc6: mov rax, r14
    rax = v3683;

    // 0x1428beddd: mov r13, rdx
    r13 = v3674;

    // 0x1428bede7: mov rcx, r13
    rcx = v3730;

    // 0x1428bedee: mov r14, r13
    r14 = v3730;

    // 0x1428bee10: mov r12, rdx
    r12 = v3674;

    // 0x1428bee1a: mov rcx, r12
    rcx = v3792;

    // 0x1428bee21: mov r13, r12
    r13 = v3792;

    // 0x1428bee4f: lea r13, [r15 + rbp]
    r13 = v2782;

    // 0x1428bee98: mov rcx, rdx
    rcx = v3943;

    // 0x1428bee9f: mov rax, rdx
    rax = v3943;

    // 0x1428beecc: mov rcx, qword ptr [rbp - 0x30]
    rcx = v3171;

    // 0x1428beed0: mov rax, qword ptr [rax + rcx]
    rax = v2966;

    // 0x1428beee5: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3231;

    // 0x1428beee9: mov rax, qword ptr [rax + rcx]
    rax = v2966;

    // 0x1428beefe: mov rax, qword ptr [rax + r8]
    rax = v2966;

    // 0x1428bef13: mov rax, qword ptr [rax + r11]
    rax = v2966;

    // 0x1428bef28: mov rax, qword ptr [rax + rbx]
    rax = v2966;

    // 0x1428bef30: mov rax, qword ptr [r15 + r13]
    rax = v2966;

    // 0x1428bef4a: mov rdi, rdx
    rdi = v4103;

    // 0x1428bef57: mov rdx, r10
    rdx = v4101;

    // 0x1428bef61: mov rcx, rdx
    rcx = v4118;

    // 0x1428bef68: mov rsi, rdx
    rsi = v4118;

    // 0x1428bef75: mov r11, rdi
    r11 = v4147;

    // 0x1428bef90: mov rdx, r10
    rdx = v4101;

    // 0x1428bef9a: mov rcx, rdx
    rcx = v4189;

    // 0x1428befa1: mov rdi, rdx
    rdi = v4189;

    // 0x1428befbf: mov rdx, r10
    rdx = v4101;

    // 0x1428befc9: mov rcx, rdx
    rcx = v4247;

    // 0x1428befd0: mov r9, rdx
    r9 = v4247;

    // 0x1428bf00b: mov rdx, r10
    rdx = v4101;

    // 0x1428bf015: mov rcx, rdx
    rcx = v4330;

    // 0x1428bf01c: mov rdi, rdx
    rdi = v4330;

    // 0x1428bf03d: mov r13, qword ptr [rbp - 0x38]
    r13 = v3899;

    // 0x1428bf045: mov r15, qword ptr [rbp - 0x40]
    r15 = v3448;

    // 0x1428bf04c: mov r12, qword ptr [rbp - 0x20]
    r12 = v3424;

    // 0x1428bf064: sub rdi, r13
    rdi = v4416;

    // 0x1428bf07b: mov r8, r10
    r8 = v4101;

    // 0x1428bf07e: mov rdx, r10
    rdx = v4101;

    // 0x1428bf088: mov rcx, rdx
    rcx = v4452;

    // 0x1428bf08f: mov r10, rdx
    r10 = v4452;

    // 0x1428bf0aa: mov rdx, r8
    rdx = v4441;

    // 0x1428bf0ad: mov r14, r8
    r14 = v4441;

    // 0x1428bf0b7: mov rcx, rdx
    rcx = v4505;

    // 0x1428bf0be: mov r8, rdx
    r8 = v4505;

    // 0x1428bf0e9: mov rdx, r14
    rdx = v4496;

    // 0x1428bf0f3: mov rcx, rdx
    rcx = v4572;

    // 0x1428bf0fa: mov r10, rdx
    r10 = v4572;

    // 0x1428bf118: mov rdx, r14
    rdx = v4496;

    // 0x1428bf11b: mov r11, r14
    r11 = v4496;

    // 0x1428bf12c: mov rcx, rdx
    rcx = v4643;

    // 0x1428bf133: mov r14, rdx
    r14 = v4643;

    // 0x1428bf164: mov r8, r12
    r8 = v4396;

    // 0x1428bf180: mov r8, r11
    r8 = v4623;

    // 0x1428bf18a: mov rcx, r8
    rcx = v4753;

    // 0x1428bf191: mov r10, r8
    r10 = v4753;

    // 0x1428bf1b0: add rdi, r13
    rdi = v4388;

    // 0x1428bf1b3: mov rax, r10
    rax = v4811;

    // 0x1428bf1b6: sub rax, rdi
    rax = v4837;

    // 0x1428bf1ca: add r11, rdi
    r11 = v4829;

    // 0x1428bf1d7: mov r9, qword ptr [rbp - 0x28]
    r9 = v4073;

    // 0x1428bf1db: mov rsi, r9
    rsi = v4871;

    // 0x1428bf1e5: mov rcx, rsi
    rcx = v4882;

    // 0x1428bf1ec: mov rax, rsi
    rax = v4882;

    // 0x1428bf203: mov r8, r9
    r8 = v4871;

    // 0x1428bf20d: mov rcx, r8
    rcx = v4929;

    // 0x1428bf214: mov rsi, r8
    rsi = v4929;

    // 0x1428bf236: mov rdi, r9
    rdi = v4871;

    // 0x1428bf240: mov rcx, rdi
    rcx = v4991;

    // 0x1428bf247: mov r8, rdi
    r8 = v4991;

    // 0x1428bf24e: shr r8, cl
    r8 = v5006;

    // 0x1428bf25e: mov rsi, rcx
    rsi = v5022;

    // 0x1428bf280: mov r12, r15
    r12 = v4392;

    // 0x1428bf286: mov r8, qword ptr [rbp - 0x10]
    r8 = v2897;

    // 0x1428bf297: sub r14, r11
    r14 = v5093;

    // 0x1428bf2a1: mov rcx, rsi
    rcx = v5029;

    // 0x1428bf2b4: mov rdi, r9
    rdi = v4871;

    // 0x1428bf2be: mov rcx, rdi
    rcx = v5131;

    // 0x1428bf2c5: mov r10, rdi
    r10 = v5131;

    // 0x1428bf309: mov rsi, r9
    rsi = v4871;

    // 0x1428bf313: mov rcx, rsi
    rcx = v5240;

    // 0x1428bf31a: mov rdi, rsi
    rdi = v5240;

    // 0x1428bf335: mov rax, rdi
    rax = v5280;

    // 0x1428bf338: sub rax, r11
    rax = v5298;

    // 0x1428bf33b: sub rax, r14
    rax = v5300;

    // 0x1428bf355: mov r8, qword ptr [rbp - 0x50]
    r8 = v3013;

    // 0x1428bf359: mov rdx, r8
    rdx = v5328;

    // 0x1428bf35c: xor rdx, rdi
    rdx = t6;

    // 0x1428bf35f: imul rdx, rdi
    rdx = t7;

    // 0x1428bf363: mov rcx, rdx
    rcx = v5339;

    // 0x1428bf366: shr rcx, 0x3c
    rcx = t8;

    // 0x1428bf36a: mov rax, rdx
    rax = v5339;

    // 0x1428bf36d: shr rax, 0x20
    rax = t9;

    // 0x1428bf371: shr rax, cl
    rax = t10;

    // 0x1428bf374: xor rax, rdx
    rax = t11;

    // 0x1428bf381: mov r13, r8
    r13 = v5328;

    // 0x1428bf384: xor r13, r10
    r13 = t12;

    // 0x1428bf387: imul r13, r10
    r13 = t13;

    // 0x1428bf38b: mov rcx, r13
    rcx = v5386;

    // 0x1428bf38e: shr rcx, 0x3c
    rcx = t14;

    // 0x1428bf392: mov rdx, r13
    rdx = v5386;

    // 0x1428bf395: shr rdx, 0x20
    rdx = t15;

    // 0x1428bf399: shr rdx, cl
    rdx = t16;

    // 0x1428bf39c: imul rax, rdi
    rax = t17;

    // 0x1428bf3a0: xor rdx, r13
    rdx = t18;

    // 0x1428bf3a3: imul rdx, r10
    rdx = t19;

    // 0x1428bf3a7: xor rax, rdx
    rax = t20;

    // 0x1428bf3b4: mov r10, r8
    r10 = v5328;

    // 0x1428bf3b7: xor r10, rdi
    r10 = t21;

    // 0x1428bf3ba: imul r10, rdi
    r10 = t22;

    // 0x1428bf3be: mov rcx, r10
    rcx = v5448;

    // 0x1428bf3c1: shr rcx, 0x3c
    rcx = t23;

    // 0x1428bf3c5: mov r13, r10
    r13 = v5448;

    // 0x1428bf3c8: shr r13, 0x20
    r13 = t24;

    // 0x1428bf3cc: shr r13, cl
    r13 = t25;

    // 0x1428bf3d9: xor rcx, rax
    rcx = t26;

    // 0x1428bf3dc: xor r13, r10
    r13 = t27;

    // 0x1428bf3df: imul r13, rdi
    r13 = t28;

    // 0x1428bf3e3: xor r13, rdx
    r13 = t29;

    // 0x1428bf3f0: xor rdi, r13
    rdi = t30;

    // 0x1428bf3f3: or rdi, rcx
    rdi = t31;

    // 0x1428bf400: mov r10, r8
    r10 = v5328;

    // 0x1428bf403: xor r10, rax
    r10 = t32;

    // 0x1428bf406: imul r10, rax
    r10 = t33;

    // 0x1428bf40a: mov rcx, r10
    rcx = v5531;

    // 0x1428bf40d: shr rcx, 0x3c
    rcx = t34;

    // 0x1428bf411: mov r13, r10
    r13 = v5531;

    // 0x1428bf414: shr r13, 0x20
    r13 = t35;

    // 0x1428bf418: shr r13, cl
    r13 = t36;

    // 0x1428bf41b: xor r13, r10
    r13 = t37;

    // 0x1428bf41e: imul r13, rax
    r13 = t38;

    // 0x1428bf422: xor r13, rdx
    r13 = t39;

    // 0x1428bf42f: xor rcx, r13
    rcx = t40;

    // 0x1428bf432: mov r15, qword ptr [rbp - 0x10]
    r15 = v5211;

    // 0x1428bf43d: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2867;

    // 0x1428bf448: add rax, r11
    rax = v4861;

    // 0x1428bf455: sub r13, rax
    r13 = v5614;

    // 0x1428bf46b: or rcx, rdi
    rcx = t41;

    // 0x1428bf474: sete r12b
    r12 = t42;

    // 0x1428bf485: xor r8, rsi
    r8 = t43;

    // 0x1428bf488: imul r8, rsi
    r8 = t44;

    // 0x1428bf48c: mov rcx, r8
    rcx = v5676;

    // 0x1428bf48f: shr rcx, 0x3c
    rcx = t45;

    // 0x1428bf493: mov r10, r8
    r10 = v5676;

    // 0x1428bf496: shr r10, 0x20
    r10 = t46;

    // 0x1428bf49a: shr r10, cl
    r10 = t47;

    // 0x1428bf49d: xor r10, r8
    r10 = t48;

    // 0x1428bf4a0: imul r10, rsi
    r10 = t49;

    // 0x1428bf4a4: xor r10, rdx
    r10 = t50;

    // 0x1428bf4a7: mov rcx, r10
    rcx = v5716;

    // 0x1428bf4aa: sub rcx, r11
    rcx = v5723;

    // 0x1428bf4ad: sub rcx, r14
    rcx = v5725;

    // 0x1428bf4b0: sub rcx, r9
    rcx = v5733;

    // 0x1428bf4b3: sub rcx, r13
    rcx = v5741;

    // 0x1428bf4c0: add rdx, rcx
    rdx = t51;

    // 0x1428bf4c3: add rax, qword ptr [rbp - 0x58]
    rax = v2792;

    // 0x1428bf4c7: add rax, r13
    rax = v5767;

    // 0x1428bf4d7: mov rsi, r12
    rsi = v5660;

    // 0x1428bf4de: add rcx, rdx
    rcx = v5785;

    // 0x1428bf4e1: mov r11, rcx
    r11 = v5799;

    // 0x1428bf4eb: mov rax, qword ptr [rbp - 0x30]
    rax = v4086;

    // 0x1428bf4ef: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v2974;

    // 0x1428bf4f6: sub rax, rdx
    rax = t52;

    // 0x1428bf4f9: mov r12, qword ptr [rbp - 0x60]
    r12 = v4782;

    // 0x1428bf501: or r15, rbx
    r15 = v5103;

    // 0x1428bf512: imul rcx, rdx
    rcx = t53;

    // 0x1428bf516: sub rcx, rax
    rcx = v5858;

    // 0x1428bf51d: add rcx, rax
    rcx = v5834;

    // 0x1428bf520: add rdx, rcx
    rdx = v5822;

    // 0x1428bf523: mov r14, rsi
    r14 = v5793;

    // 0x1428bf526: mov r15, rsi
    r15 = v5793;

    // 0x1428bf529: mov r9, qword ptr [rbp - 0x20]
    r9 = v5632;

    // 0x1428bf52d: or r14, r9
    r14 = v5894;

    // 0x1428bf537: add rcx, rdx
    rcx = v5882;

    // 0x1428bf53a: mov rsi, qword ptr [rbp - 0x68]
    rsi = v5187;

    // 0x1428bf542: mov rax, qword ptr [rbp - 0x40]
    rax = v3448;

    // 0x1428bf54a: mov rdi, qword ptr [rbp - 0x48]
    rdi = v2987;

    // 0x1428bf54e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4058;

    // 0x1428bf561: mov r13, qword ptr [rbp - 0xd0]
    r13 = v2673;

    // 0x1428bf570: setne cl
    rcx = t54;

    // 0x1428bf573: or cl, al
    rcx = t54;

    // 0x1428bf575: and cl, dl
    rcx = t54;

    // 0x1428bf57a: mov rsi, rcx
    rsi = v6006;

    // 0x1428bf57d: or rsi, r14
    rsi = v6008;

    // 0x1428bf580: mov rax, rdi
    rax = v5942;

    // 0x1428bf583: imul rax, rsi
    rax = v6017;

    // 0x1428bf58e: mov rax, qword ptr [rbp - 0xf0]
    rax = v3000;

    // 0x1428bf595: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4073;

    // 0x1428bf599: sub rax, rdx
    rax = t55;

    // 0x1428bf59c: imul rax, rsi
    rax = v6046;

    // 0x1428bf5a0: add rax, rdx
    rax = t56;

    // 0x1428bf5a7: mov rax, qword ptr [rbp - 0x50]
    rax = v3013;

    // 0x1428bf5ab: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4043;

    // 0x1428bf5b2: sub rax, rdx
    rax = t57;

    // 0x1428bf5b5: imul rax, rsi
    rax = v6081;

    // 0x1428bf5b9: add rax, rdx
    rax = t58;

    // 0x1428bf5cd: mov rax, qword ptr [rbp - 0xf8]
    rax = v3039;

    // 0x1428bf5d4: imul rdx, rax
    rdx = t59;

    // 0x1428bf5dc: add rdx, rax
    rdx = v6114;

    // 0x1428bf5f4: mov rax, qword ptr [rbp - 0x100]
    rax = v3052;

    // 0x1428bf5ff: or rcx, r9
    rcx = v6006;

    // 0x1428bf602: mov r8, rcx
    r8 = v6153;

    // 0x1428bf617: add r11, rdi
    r11 = v6149;

    // 0x1428bf62c: add r8, rdi
    r8 = v6182;

    // 0x1428bf62f: mov r9, r15
    r9 = v5892;

    // 0x1428bf63a: add r8, r11
    r8 = v6172;

    // 0x1428bf644: mov r11, qword ptr [rbp - 0xa8]
    r11 = v4147;

    // 0x1428bf64b: or rbx, r11
    rbx = v6234;

    // 0x1428bf64e: mov r15, qword ptr [rbp - 0xa0]
    r15 = v4398;

    // 0x1428bf655: or rbx, r15
    rbx = v6243;

    // 0x1428bf658: or rbx, r14
    rbx = v5896;

    // 0x1428bf65b: or rbx, qword ptr [rbp - 0x10]
    rbx = v5211;

    // 0x1428bf65f: or rbx, r12
    rbx = v5832;

    // 0x1428bf67a: add rdx, rax
    rdx = v6279;

    // 0x1428bf67d: imul rdx, qword ptr [rbp - 0x108]
    rdx = t60;

    // 0x1428bf68c: mov rax, qword ptr [rbp - 0x110]
    rax = v3078;

    // 0x1428bf693: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v4011;

    // 0x1428bf69a: sub rax, rdx
    rax = t61;

    // 0x1428bf69d: imul rax, rsi
    rax = v6308;

    // 0x1428bf6a1: add rax, rdx
    rax = t62;

    // 0x1428bf6ab: mov r8, qword ptr [rbp - 0xd8]
    r8 = v3091;

    // 0x1428bf6b2: mov rax, r8
    rax = v6339;

    // 0x1428bf6b5: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v4028;

    // 0x1428bf6bc: sub rax, rdx
    rax = t63;

    // 0x1428bf6bf: imul rax, rsi
    rax = v6345;

    // 0x1428bf6c3: add rax, rdx
    rax = t64;

    // 0x1428bf6db: mov rdi, qword ptr [rbp - 0x118]
    rdi = v3104;

    // 0x1428bf6e2: imul rdx, rdi
    rdx = t65;

    // 0x1428bf6e6: imul rcx, rdi
    rcx = v6380;

    // 0x1428bf6f4: imul rsi, rcx
    rsi = t66;

    // 0x1428bf6f8: add rsi, rdx
    rsi = t67;

    // 0x1428bf705: imul rdx, rdi
    rdx = t68;

    // 0x1428bf709: imul rcx, rax
    rcx = t69;

    // 0x1428bf70d: add rcx, rdx
    rcx = t70;

    // 0x1428bf714: add rcx, rsi
    rcx = v6396;

    // 0x1428bf728: mov r9, qword ptr [rbp - 0x90]
    r9 = v4496;

    // 0x1428bf72f: mov rsi, r9
    rsi = v6447;

    // 0x1428bf739: mov rcx, rsi
    rcx = v6458;

    // 0x1428bf740: mov rdx, rsi
    rdx = v6458;

    // 0x1428bf75e: mov rcx, r9
    rcx = v6503;

    // 0x1428bf765: mov rdi, r9
    rdi = v6503;

    // 0x1428bf7a1: mov rdi, r9
    rdi = v6565;

    // 0x1428bf7a7: lea rsi, [r9 + r8]
    rsi = t71;

    // 0x1428bf7ab: and rsi, rax
    rsi = t72;

    // 0x1428bf7b8: mov rbx, r11
    rbx = v6234;

    // 0x1428bf7d7: add rax, rdx
    rax = v6607;

    // 0x1428bf7da: mov r14, r15
    r14 = v6243;

    // 0x1428bf7e1: sub rdx, rax
    rdx = v6603;

    // 0x1428bf7e4: shr r8, 0x25
    r8 = t73;

    // 0x1428bf7ef: adc r9d, r8d
    r9 = t74;

    // 0x1428bf7f2: shl r9, 0x25
    r9 = t75;

    // 0x1428bf800: add r8, rdx
    r8 = v6669;

    // 0x1428bf803: add rsi, r8
    rsi = t76;

    // 0x1428bf806: add rsi, r9
    rsi = t77;

    // 0x1428bf811: sub r8, rsi
    r8 = v6695;

    // 0x1428bf814: mov r15, qword ptr [rbp - 0x70]
    r15 = v5838;

    // 0x1428bf81c: mov r11, qword ptr [rbp - 0x58]
    r11 = v2792;

    // 0x1428bf820: add r10, r11
    r10 = t78;

    // 0x1428bf823: add r10, rdx
    r10 = v6723;

    // 0x1428bf82a: sub rdx, rdi
    rdx = v6623;

    // 0x1428bf837: add r9, rdx
    r9 = v6749;

    // 0x1428bf83a: sub r10, rsi
    r10 = v6731;

    // 0x1428bf83d: sub r10, r8
    r10 = v6759;

    // 0x1428bf845: sub r10, r9
    r10 = v6767;

    // 0x1428bf852: add rdx, r10
    rdx = t79;

    // 0x1428bf855: add rax, rcx
    rax = v6597;

    // 0x1428bf858: add rax, rdi
    rax = v6739;

    // 0x1428bf85b: add rax, r9
    rax = v6775;

    // 0x1428bf868: add rcx, rax
    rcx = v6821;

    // 0x1428bf870: add rcx, rdx
    rcx = v6823;

    // 0x1428bf899: sub rax, rcx
    rax = v6868;

    // 0x1428bf8a0: add rax, rcx
    rax = v6864;

    // 0x1428bf8a3: mov r9, qword ptr [rbp - 0x120]
    r9 = v3026;

    // 0x1428bf8aa: mov rdx, r9
    rdx = v6890;

    // 0x1428bf8ad: sub rdx, rax
    rdx = v6892;

    // 0x1428bf8cf: mov rsi, rax
    rsi = v6882;

    // 0x1428bf8d5: mov rdi, rsi
    rdi = v6931;

    // 0x1428bf8e2: sub rdi, rcx
    rdi = v6949;

    // 0x1428bf8f6: sub rsi, rcx
    rsi = v6931;

    // 0x1428bf8f9: sub rsi, rdx
    rsi = v6983;

    // 0x1428bf906: add rdi, rsi
    rdi = v6999;

    // 0x1428bf909: add rax, r11
    rax = v6721;

    // 0x1428bf90c: mov rsi, r11
    rsi = v6721;

    // 0x1428bf90f: add rax, rcx
    rax = v7009;

    // 0x1428bf912: add rax, rdx
    rax = v7019;

    // 0x1428bf922: mov r11, qword ptr [rbp - 0x20]
    r11 = v5632;

    // 0x1428bf92a: add rcx, rdi
    rcx = v7037;

    // 0x1428bf94a: mov rdx, rsi
    rdx = v7017;

    // 0x1428bf95d: add rcx, rax
    rcx = v7096;

    // 0x1428bf967: mov rax, rbx
    rax = v6595;

    // 0x1428bf982: add rcx, rbx
    rcx = v7131;

    // 0x1428bf989: sub rbx, rcx
    rbx = v7127;

    // 0x1428bf996: add rdx, rbx
    rdx = v7153;

    // 0x1428bf99d: sub rbx, rdx
    rbx = v7145;

    // 0x1428bf9aa: add rsi, rbx
    rsi = v7175;

    // 0x1428bf9bf: sub rbx, rsi
    rbx = v7167;

    // 0x1428bf9c2: add rdi, rbx
    rdi = v7189;

    // 0x1428bf9c9: sub rbx, rdi
    rbx = v7195;

    // 0x1428bf9d6: add r8, rbx
    r8 = v7223;

    // 0x1428bf9de: add rax, r9
    rax = v6890;

    // 0x1428bf9e1: add rax, rcx
    rax = v7237;

    // 0x1428bf9e4: add rax, rdx
    rax = v7245;

    // 0x1428bf9e7: add rax, rsi
    rax = v7253;

    // 0x1428bf9ea: add rax, rdi
    rax = v7261;

    // 0x1428bf9ed: add rax, r8
    rax = v7269;

    // 0x1428bfa04: mov r12, r13
    r12 = v5966;

    // 0x1428bfa0e: pop rbp
    rbp = v2057;

    // 0x14134c035: mov rbp, rsp
    rbp = v7318;

    // 0x14134c03f: mov rax, qword ptr [r12]
    rax = v5807;

    // 0x14134c04a: mov rax, qword ptr [r12 + 8]
    rax = v5915;

    // 0x14134c056: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x14134c062: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v7051;

    // 0x14134c09f: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x14134c0c4: mov rdx, r11
    rdx = v7453;

    // 0x14134c0e1: mov rcx, qword ptr [r12 + 0x48]
    rcx = v6023;

    // 0x14134c0ed: mov rdx, rdi
    rdx = v7428;

    // 0x14134c0f7: add rax, rsi
    rax = v7502;

    // 0x14134c0fa: mov rcx, qword ptr [r12 + 0x88]
    rcx = v6093;

    // 0x14134c106: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x14134c10e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v6124;

    // 0x14134c11d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6215;

    // 0x14134c12c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v6289;

    // 0x14134c134: mov rsi, qword ptr [r12 + 0x158]
    rsi = v6357;

    // 0x14134c143: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6426;

    // 0x14134c152: mov rsi, qword ptr [r12 + 0x198]
    rsi = v6835;

    // 0x14134c196: imul rsi, r10
    rsi = v7655;

    // 0x14134c1cc: imul rax, rcx
    rax = t80;

    // 0x14134c1e1: imul rax, rcx
    rax = t81;

    // 0x14134c1e5: mov rcx, rax
    rcx = v7743;

    // 0x14134c20c: imul rsi, r10
    rsi = v7779;

    // 0x14134c2a0: imul r15, r10
    r15 = v7934;

    // 0x14134c2fa: imul r14, r10
    r14 = v8046;

    // 0x14134c322: mov rax, qword ptr [rbp - 0x18]
    rax = v7705;

    // 0x14134c339: mov rax, r13
    rax = v7407;

    // 0x14134c33c: add rcx, qword ptr [rbp - 0xd8]
    rcx = v7726;

    // 0x14134c352: mov r10, qword ptr [rbp - 0xb8]
    r10 = v7867;

    // 0x14134c363: mov r13, r11
    r13 = v7453;

    // 0x14134c36a: mov r11, rax
    r11 = v8142;

    // 0x14134c36d: mov rax, qword ptr [rbp - 0x20]
    rax = v7829;

    // 0x14134c379: add rsi, r8
    rsi = v8020;

    // 0x14134c37c: lea rax, [r8 + r10]
    rax = v8182;

    // 0x14134c384: mov r8, qword ptr [rbp - 0xd0]
    r8 = v7896;

    // 0x14134c38b: add rax, r8
    rax = v8252;

    // 0x14134c3ab: add rsi, r8
    rsi = v8252;

    // 0x14134c400: mov rsi, rcx
    rsi = v8452;

    // 0x14134c424: imul rcx, rsi
    rcx = v8486;

    // 0x14134c45f: mov rdi, r13
    rdi = v8200;

    // 0x14134c468: imul rsi, qword ptr [rbp - 0x10]
    rsi = v8536;

    // 0x14134c489: mov r15, qword ptr [rbp - 0xc8]
    r15 = v7559;

    // 0x14134c490: mov r10, r15
    r10 = v8622;

    // 0x14134c496: mov rax, r15
    rax = v8622;

    // 0x14134c4a7: mov r9, r11
    r9 = v8649;

    // 0x14134c4b5: add r9, r12
    r9 = v8662;

    // 0x14134c4bf: mov r8, rdi
    r8 = v8674;

    // 0x14134c4c6: add r8, r9
    r8 = v8666;

    // 0x14134c4de: add rsi, r8
    rsi = v8711;

    // 0x14134c4ea: add rbx, rbx
    rbx = v8723;

    // 0x14134c4ed: mov r8, rsi
    r8 = v8713;

    // 0x14134c4f0: sub r8, rbx
    r8 = v8738;

    // 0x14134c4fd: mov rdx, rsi
    rdx = v8713;

    // 0x14134c506: mov r13, qword ptr [rbp - 0x30]
    r13 = v8219;

    // 0x14134c537: mov rax, r15
    rax = v8622;

    // 0x14134c549: mov rdi, rcx
    rdi = v8704;

    // 0x14134c57f: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8112;

    // 0x14134c583: mov rsi, qword ptr [rbp - 0x88]
    rsi = v8144;

    // 0x14134c5a7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v7379;

    // 0x14134c5be: mov rax, qword ptr [rbp - 0xa8]
    rax = v7428;

    // 0x14134c5e2: imul rcx, qword ptr [rbp - 0x10]
    rcx = v9065;

    // 0x14134c605: mov rsi, r15
    rsi = v8622;

    // 0x14134c608: xor rsi, rdx
    rsi = v9114;

    // 0x14134c60f: mov rcx, rsi
    rcx = v9125;

    // 0x14134c616: mov rdi, rsi
    rdi = v9125;

    // 0x14134c624: add r14, rax
    r14 = v9112;

    // 0x14134c62e: mov r10, rdi
    r10 = v9173;

    // 0x14134c63b: mov rsi, r15
    rsi = v8622;

    // 0x14134c63e: xor rsi, rax
    rsi = v9179;

    // 0x14134c645: mov rcx, rsi
    rcx = v9190;

    // 0x14134c64c: mov rdx, rsi
    rdx = v9190;

    // 0x14134c660: mov r8, r15
    r8 = v8622;

    // 0x14134c663: xor r8, rdi
    r8 = v9219;

    // 0x14134c66a: mov rcx, r8
    rcx = v9230;

    // 0x14134c671: mov r9, r8
    r9 = v9230;

    // 0x14134c6c6: mov r8, r15
    r8 = v8622;

    // 0x14134c6c9: xor r8, rsi
    r8 = v9345;

    // 0x14134c6d0: mov rcx, r8
    rcx = v9356;

    // 0x14134c6d7: mov r9, r8
    r9 = v9356;

    // 0x14134c6e5: mov r10, qword ptr [rbp - 0x20]
    r10 = v8223;

    // 0x14134c6e9: mov rbx, qword ptr [rbp - 0xf8]
    rbx = v8254;

    // 0x14134c6f4: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8273;

    // 0x14134c6f8: mov r10, qword ptr [rbp - 0xf0]
    r10 = v8292;

    // 0x14134c6ff: mov rbx, qword ptr [rbp - 0xe8]
    rbx = v8311;

    // 0x14134c73e: xor r15, rdi
    r15 = v9482;

    // 0x14134c745: mov rcx, r15
    rcx = v9491;

    // 0x14134c74c: mov r9, r15
    r9 = v9491;

    // 0x14134c756: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8377;

    // 0x14134c75a: mov r10, qword ptr [rbp - 0x100]
    r10 = v8420;

    // 0x14134c76a: mov r10, qword ptr [rbp - 0x60]
    r10 = v8330;

    // 0x14134c76e: mov r11, qword ptr [rbp - 0x50]
    r11 = v8349;

    // 0x14134c7a0: mov rbx, rcx
    rbx = v9603;

    // 0x14134c7b1: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7574;

    // 0x14134c7b8: mov r8, rdx
    r8 = v9625;

    // 0x14134c7bb: xor r8, rdi
    r8 = t82;

    // 0x14134c7be: imul r8, rdi
    r8 = t83;

    // 0x14134c7c2: mov rcx, r8
    rcx = v9636;

    // 0x14134c7c5: shr rcx, 0x3c
    rcx = t84;

    // 0x14134c7c9: mov rsi, r8
    rsi = v9636;

    // 0x14134c7cc: shr rsi, 0x20
    rsi = t85;

    // 0x14134c7d0: shr rsi, cl
    rsi = t86;

    // 0x14134c7dd: mov r10, rdx
    r10 = v9625;

    // 0x14134c7e0: mov r11, rdx
    r11 = v9625;

    // 0x14134c7e3: xor r10, r9
    r10 = t87;

    // 0x14134c7e6: imul r10, r9
    r10 = t88;

    // 0x14134c7ea: mov rcx, r10
    rcx = v9678;

    // 0x14134c7ed: shr rcx, 0x3c
    rcx = t89;

    // 0x14134c7f1: mov rdx, r10
    rdx = v9678;

    // 0x14134c7f4: shr rdx, 0x20
    rdx = t90;

    // 0x14134c7f8: shr rdx, cl
    rdx = t91;

    // 0x14134c7fb: xor rsi, r8
    rsi = t92;

    // 0x14134c7fe: imul rsi, rdi
    rsi = t93;

    // 0x14134c802: xor rdx, r10
    rdx = t94;

    // 0x14134c805: imul rdx, r9
    rdx = t95;

    // 0x14134c809: xor rsi, rdx
    rsi = t96;

    // 0x14134c816: xor rdi, rsi
    rdi = t97;

    // 0x14134c823: mov r8, r11
    r8 = v9669;

    // 0x14134c826: xor r8, rsi
    r8 = t98;

    // 0x14134c829: imul r8, rsi
    r8 = t99;

    // 0x14134c82d: mov rcx, r8
    rcx = v9756;

    // 0x14134c830: shr rcx, 0x3c
    rcx = t100;

    // 0x14134c834: mov r9, r8
    r9 = v9756;

    // 0x14134c837: shr r9, 0x20
    r9 = t101;

    // 0x14134c83b: shr r9, cl
    r9 = t102;

    // 0x14134c83e: xor r9, r8
    r9 = t103;

    // 0x14134c841: imul r9, rsi
    r9 = t104;

    // 0x14134c845: xor r9, rdx
    r9 = t105;

    // 0x14134c852: xor rcx, r9
    rcx = t106;

    // 0x14134c859: mov r15, r12
    r15 = v9025;

    // 0x14134c85f: mov r12, qword ptr [rbp - 0x78]
    r12 = v8452;

    // 0x14134c874: sub r9, rax
    r9 = v9840;

    // 0x14134c877: imul r9, rsi
    r9 = v9842;

    // 0x14134c87b: or rcx, rdi
    rcx = t107;

    // 0x14134c87e: sete bl
    rbx = t108;

    // 0x14134c88b: mov rdi, r11
    rdi = v9669;

    // 0x14134c88e: xor rdi, rsi
    rdi = t109;

    // 0x14134c891: imul rdi, rsi
    rdi = t110;

    // 0x14134c895: mov rcx, rdi
    rcx = v9874;

    // 0x14134c898: shr rcx, 0x3c
    rcx = t111;

    // 0x14134c89c: mov r8, rdi
    r8 = v9874;

    // 0x14134c89f: shr r8, 0x20
    r8 = t112;

    // 0x14134c8a3: shr r8, cl
    r8 = t113;

    // 0x14134c8a6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8583;

    // 0x14134c8aa: mov r10, qword ptr [rbp - 0x58]
    r10 = v8768;

    // 0x14134c8b2: xor r8, rdi
    r8 = t114;

    // 0x14134c8b5: imul r8, rsi
    r8 = t115;

    // 0x14134c8b9: mov rdi, r12
    rdi = v9820;

    // 0x14134c8bc: and dil, bl
    rdi = t116;

    // 0x14134c8bf: xor r8, rdx
    r8 = t117;

    // 0x14134c8d4: sete sil
    rsi = t118;

    // 0x14134c8d8: movzx ecx, dil
    rcx = t119;

    // 0x14134c8dc: and esi, ecx
    rsi = t120;

    // 0x14134c8de: mov r10, rsi
    r10 = v9964;

    // 0x14134c8ef: mov rdi, r11
    rdi = v9669;

    // 0x14134c8f2: xor rdi, rsi
    rdi = t121;

    // 0x14134c8f5: imul rdi, rsi
    rdi = t122;

    // 0x14134c8f9: mov rcx, rdi
    rcx = v9995;

    // 0x14134c8fc: shr rcx, 0x3c
    rcx = t123;

    // 0x14134c900: mov r8, rdi
    r8 = v9995;

    // 0x14134c903: shr r8, 0x20
    r8 = t124;

    // 0x14134c907: shr r8, cl
    r8 = t125;

    // 0x14134c90a: xor r8, rdi
    r8 = t126;

    // 0x14134c90d: imul r8, rsi
    r8 = t127;

    // 0x14134c911: xor r8, rdx
    r8 = t128;

    // 0x14134c918: add r9, rax
    r9 = v9850;

    // 0x14134c91b: mov rax, r8
    rax = v10035;

    // 0x14134c91e: sub rax, r9
    rax = t129;

    // 0x14134c92b: add r14, rax
    r14 = t130;

    // 0x14134c92e: imul r14, r10
    r14 = t131;

    // 0x14134c93c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v7489;

    // 0x14134c940: mov rsi, rdi
    rsi = v10087;

    // 0x14134c94a: mov rcx, rsi
    rcx = v10098;

    // 0x14134c951: mov rax, rsi
    rax = v10098;

    // 0x14134c95b: add r14, r9
    r14 = t132;

    // 0x14134c96f: mov rsi, rdi
    rsi = v10087;

    // 0x14134c972: mov r9, rdi
    r9 = v10087;

    // 0x14134c97c: mov rcx, rsi
    rcx = v10159;

    // 0x14134c983: mov rdi, rsi
    rdi = v10159;

    // 0x14134c9a4: mov r10, rcx
    r10 = v10208;

    // 0x14134c9b5: mov rdi, r9
    rdi = v10150;

    // 0x14134c9bf: mov rcx, rdi
    rcx = v10239;

    // 0x14134c9c6: mov rdx, rdi
    rdx = v10239;

    // 0x14134c9e4: mov rdi, r9
    rdi = v10150;

    // 0x14134c9ee: mov rcx, rdi
    rcx = v10297;

    // 0x14134c9f5: mov r8, rdi
    r8 = v10297;

    // 0x14134c9fc: shr r8, cl
    r8 = v10312;

    // 0x14134ca0c: mov rdx, rcx
    rdx = v10328;

    // 0x14134ca2a: mov rdi, rcx
    rdi = v10368;

    // 0x14134ca31: mov rsi, qword ptr [rbp - 0x10]
    rsi = v7426;

    // 0x14134ca44: sub r13, r14
    r13 = t133;

    // 0x14134ca4e: imul r13, rcx
    r13 = v10401;

    // 0x14134ca52: mov rcx, rdx
    rcx = v10335;

    // 0x14134ca6c: mov rdi, r9
    rdi = v10150;

    // 0x14134ca76: mov rcx, rdi
    rcx = v10462;

    // 0x14134ca7d: mov r8, rdi
    r8 = v10462;

    // 0x14134ca9c: mov rsi, r8
    rsi = v10520;

    // 0x14134ca9f: sub rsi, r14
    rsi = t134;

    // 0x14134caa2: sub rsi, r13
    rsi = t135;

    // 0x14134caaf: mov r9, qword ptr [rbp - 0x80]
    r9 = v7531;

    // 0x14134cab3: mov r10, r9
    r10 = v10558;

    // 0x14134cab6: xor r10, r8
    r10 = t136;

    // 0x14134cab9: imul r10, r8
    r10 = t137;

    // 0x14134cabd: mov rcx, r10
    rcx = v10569;

    // 0x14134cac0: shr rcx, 0x3c
    rcx = t138;

    // 0x14134cac4: mov rdx, r10
    rdx = v10569;

    // 0x14134cac7: shr rdx, 0x20
    rdx = t139;

    // 0x14134cacb: shr rdx, cl
    rdx = t140;

    // 0x14134cad8: add r11, rsi
    r11 = t141;

    // 0x14134cadb: xor rdx, r10
    rdx = t142;

    // 0x14134cade: imul rdx, r8
    rdx = t143;

    // 0x14134caec: mov r8, r9
    r8 = v10558;

    // 0x14134caef: xor r8, rsi
    r8 = t144;

    // 0x14134caf2: imul r8, rsi
    r8 = t145;

    // 0x14134caf6: mov rcx, r8
    rcx = v10630;

    // 0x14134caf9: shr rcx, 0x3c
    rcx = t146;

    // 0x14134cafd: mov r10, r8
    r10 = v10630;

    // 0x14134cb00: shr r10, 0x20
    r10 = t147;

    // 0x14134cb04: shr r10, cl
    r10 = t148;

    // 0x14134cb07: xor r10, r8
    r10 = t149;

    // 0x14134cb0a: imul r10, rsi
    r10 = t150;

    // 0x14134cb0e: xor r10, rdx
    r10 = t151;

    // 0x14134cb1b: xor rsi, r10
    rsi = t152;

    // 0x14134cb28: mov rbx, r9
    rbx = v10558;

    // 0x14134cb2b: xor rbx, r10
    rbx = t153;

    // 0x14134cb2e: imul rbx, r10
    rbx = t154;

    // 0x14134cb32: mov rcx, rbx
    rcx = v10697;

    // 0x14134cb35: shr rcx, 0x3c
    rcx = t155;

    // 0x14134cb39: mov r8, rbx
    r8 = v10697;

    // 0x14134cb3c: shr r8, 0x20
    r8 = t156;

    // 0x14134cb40: shr r8, cl
    r8 = t157;

    // 0x14134cb43: xor r8, rbx
    r8 = t158;

    // 0x14134cb46: imul r8, r10
    r8 = t159;

    // 0x14134cb4a: xor r8, rdx
    r8 = t160;

    // 0x14134cb57: mov rbx, r9
    rbx = v10558;

    // 0x14134cb5a: xor rbx, r10
    rbx = t161;

    // 0x14134cb5d: imul rbx, r10
    rbx = t162;

    // 0x14134cb61: mov rcx, rbx
    rcx = v10755;

    // 0x14134cb64: shr rcx, 0x3c
    rcx = t163;

    // 0x14134cb68: mov r15, rbx
    r15 = v10755;

    // 0x14134cb6b: shr r15, 0x20
    r15 = t164;

    // 0x14134cb6f: shr r15, cl
    r15 = t165;

    // 0x14134cb7c: xor rcx, r8
    rcx = t166;

    // 0x14134cb7f: or rcx, rsi
    rcx = t167;

    // 0x14134cb82: xor r15, rbx
    r15 = t168;

    // 0x14134cb85: imul r15, r10
    r15 = t169;

    // 0x14134cb89: xor r15, rdx
    r15 = t170;

    // 0x14134cb96: xor rbx, r15
    rbx = t171;

    // 0x14134cb9d: mov rax, qword ptr [rbp - 0xa0]
    rax = v7379;

    // 0x14134cbad: mov rax, qword ptr [rbp - 0x30]
    rax = v8219;

    // 0x14134cbb4: lea r8, [r11 + r13]
    r8 = v10422;

    // 0x14134cbb8: add r8, r14
    r8 = t172;

    // 0x14134cbc5: sub r10, r8
    r10 = t173;

    // 0x14134cbd6: or rbx, rcx
    rbx = t174;

    // 0x14134cbd9: sete dil
    rdi = t175;

    // 0x14134cbe7: xor r9, rbx
    r9 = t176;

    // 0x14134cbea: imul r9, rbx
    r9 = t177;

    // 0x14134cbee: mov rcx, r9
    rcx = v10915;

    // 0x14134cbf1: shr rcx, 0x3c
    rcx = t178;

    // 0x14134cbf5: mov r15, r9
    r15 = v10915;

    // 0x14134cbf8: shr r15, 0x20
    r15 = t179;

    // 0x14134cbfc: shr r15, cl
    r15 = t180;

    // 0x14134cc01: xor r15, r9
    r15 = t181;

    // 0x14134cc04: imul r15, rbx
    r15 = t182;

    // 0x14134cc08: xor r15, rdx
    r15 = t183;

    // 0x14134cc0b: mov rcx, r15
    rcx = v10962;

    // 0x14134cc0e: sub rcx, r14
    rcx = t184;

    // 0x14134cc11: sub rcx, r13
    rcx = t185;

    // 0x14134cc14: sub rcx, r11
    rcx = v10979;

    // 0x14134cc17: sub rcx, r10
    rcx = v10987;

    // 0x14134cc24: add rax, rcx
    rax = t186;

    // 0x14134cc27: add r8, qword ptr [rbp - 0xe0]
    r8 = t187;

    // 0x14134cc2e: add r8, r10
    r8 = v11013;

    // 0x14134cc3b: add rcx, r8
    rcx = t188;

    // 0x14134cc3e: mov rdx, rdi
    rdx = v10944;

    // 0x14134cc45: add rcx, rax
    rcx = v11031;

    // 0x14134cc56: mov r11, qword ptr [rbp - 0xa0]
    r11 = v7379;

    // 0x14134cc60: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7428;

    // 0x14134cc67: mov rcx, rsi
    rcx = v11075;

    // 0x14134cc6a: mov r8, qword ptr [rbp - 0x90]
    r8 = v7353;

    // 0x14134cc71: sub rcx, r8
    rcx = t189;

    // 0x14134cc74: add rcx, rax
    rcx = t190;

    // 0x14134cc81: add rax, rcx
    rax = t191;

    // 0x14134cc84: mov r13, qword ptr [rbp - 0x38]
    r13 = v9964;

    // 0x14134cc88: or r13, qword ptr [rbp - 0x20]
    r13 = t192;

    // 0x14134cc8c: imul rax, r13
    rax = t193;

    // 0x14134cc90: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v7615;

    // 0x14134cc97: sub rcx, r8
    rcx = t194;

    // 0x14134cc9a: sub rcx, rax
    rcx = t195;

    // 0x14134cc9d: mov r14, qword ptr [rbp - 0x28]
    r14 = v10409;

    // 0x14134cca1: imul rcx, r14
    rcx = v11130;

    // 0x14134cca5: add rcx, rax
    rcx = t196;

    // 0x14134cca8: add r8, rcx
    r8 = t197;

    // 0x14134ccab: mov rax, rdi
    rax = v10944;

    // 0x14134ccae: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10873;

    // 0x14134ccb2: or rax, rdi
    rax = v11162;

    // 0x14134ccbc: mov r9, qword ptr [rbp - 0x10]
    r9 = v10491;

    // 0x14134ccc0: or rax, r9
    rax = v11182;

    // 0x14134ccc3: neg rcx
    rcx = t198;

    // 0x14134ccca: add rcx, r8
    rcx = v11152;

    // 0x14134cce1: mov rcx, qword ptr [rbp - 0x98]
    rcx = v7366;

    // 0x14134cce8: sub rcx, rsi
    rcx = t199;

    // 0x14134cceb: sub rcx, rax
    rcx = t200;

    // 0x14134ccf8: add r8, rcx
    r8 = t201;

    // 0x14134cd0d: or rcx, r9
    rcx = v11182;

    // 0x14134cd24: sub r10, rcx
    r10 = v11306;

    // 0x14134cd34: sub r8, rcx
    r8 = v11251;

    // 0x14134cd3a: add rax, rcx
    rax = v11340;

    // 0x14134cd41: sub r8, rbx
    r8 = v11332;

    // 0x14134cd44: add rax, rbx
    rax = v11348;

    // 0x14134cd5c: add rsi, r8
    rsi = v11378;

    // 0x14134cd5f: mov rax, qword ptr [rbp - 0x70]
    rax = v9453;

    // 0x14134cd67: mov r9, qword ptr [rbp - 0x108]
    r9 = v9332;

    // 0x14134cd7f: mov rax, qword ptr [rbp - 0x128]
    rax = v7546;

    // 0x14134cd86: imul r10, rax
    r10 = t202;

    // 0x14134cd8a: or r9, r13
    r9 = t203;

    // 0x14134cd8d: mov r12, r9
    r12 = v11437;

    // 0x14134cd90: imul r12, rax
    r12 = t204;

    // 0x14134cd9e: mov r8, r12
    r8 = v11446;

    // 0x14134cda1: imul r8, rbx
    r8 = t205;

    // 0x14134cda5: add r8, r10
    r8 = t206;

    // 0x14134cda8: imul r12, rcx
    r12 = t207;

    // 0x14134cdca: imul r10, rax
    r10 = t208;

    // 0x14134cdce: imul rax, rbx
    rax = t209;

    // 0x14134cdd2: add r10, r12
    r10 = t210;

    // 0x14134cdd5: add rcx, r10
    rcx = t211;

    // 0x14134cdd8: imul rcx, r14
    rcx = v11507;

    // 0x14134cddc: sub r12, rcx
    r12 = t212;

    // 0x14134cddf: add r12, rax
    r12 = t213;

    // 0x14134cdef: add rbx, r10
    rbx = t214;

    // 0x14134cdf2: mov r10, r12
    r10 = v11527;

    // 0x14134cdf5: mov r14, qword ptr [rbp - 0x10]
    r14 = v10491;

    // 0x14134cdfd: sub rbx, rcx
    rbx = t215;

    // 0x14134ce00: sub rbx, r10
    rbx = v11560;

    // 0x14134ce0d: add rax, rbx
    rax = t216;

    // 0x14134ce10: add rcx, r8
    rcx = t217;

    // 0x14134ce13: sub r12, r10
    r12 = v11527;

    // 0x14134ce16: add rcx, r10
    rcx = v11586;

    // 0x14134ce1d: sub r12, rax
    r12 = v11594;

    // 0x14134ce20: add rcx, rax
    rcx = v11602;

    // 0x14134ce27: add rcx, r12
    rcx = v11622;

    // 0x14134ce2a: mov rax, qword ptr [rbp - 0x18]
    rax = v9603;

    // 0x14134ce2e: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7559;

    // 0x14134ce55: mov rbx, r8
    rbx = v11658;

    // 0x14134ce58: sub rbx, rdi
    rbx = v11662;

    // 0x14134ce5b: mov r11, qword ptr [rbp - 0x110]
    r11 = v9016;

    // 0x14134ce62: add r11, rbx
    r11 = v11672;

    // 0x14134ce65: imul r11, r13
    r11 = t218;

    // 0x14134ce69: add r10, rdi
    r10 = v11644;

    // 0x14134ce6c: mov r13, qword ptr [rbp - 0xd0]
    r13 = v7896;

    // 0x14134ce73: mov rdx, r13
    rdx = v11694;

    // 0x14134ce76: sub rdx, rdi
    rdx = v11696;

    // 0x14134ce79: add rbx, qword ptr [rbp - 0xb8]
    rbx = v8182;

    // 0x14134ce80: add r10, r11
    r10 = v11682;

    // 0x14134ce83: add rdx, r8
    rdx = v11658;

    // 0x14134ce86: sub rdx, r11
    rdx = t219;

    // 0x14134ce89: sub r8, r11
    r8 = t219;

    // 0x14134ce8c: sub rbx, r11
    rbx = t220;

    // 0x14134ce8f: mov r11, qword ptr [rbp - 0x28]
    r11 = v10409;

    // 0x14134ce93: imul rdx, r11
    rdx = v11730;

    // 0x14134ce97: add r10, rdx
    r10 = t221;

    // 0x14134ce9a: sub r8, rdx
    r8 = t222;

    // 0x14134ce9d: sub rbx, rdx
    rbx = t223;

    // 0x14134cea0: mov rax, r8
    rax = v11768;

    // 0x14134cea7: add r10, rax
    r10 = v11760;

    // 0x14134ceaa: sub rbx, rax
    rbx = v11776;

    // 0x14134cead: sub r8, rax
    r8 = v11768;

    // 0x14134ceb0: mov r14, qword ptr [rbp - 0x40]
    r14 = v10873;

    // 0x14134ceb8: add r10, rbx
    r10 = v11790;

    // 0x14134cebb: sub r8, rbx
    r8 = v11806;

    // 0x14134cebe: mov rdi, qword ptr [rbp - 0x80]
    rdi = v11039;

    // 0x14134cec6: add r8, r10
    r8 = v11820;

    // 0x14134cec9: mov rax, qword ptr [rbp - 0x48]
    rax = v10368;

    // 0x14134ced5: mov r12, qword ptr [rbp - 0x118]
    r12 = v7303;

    // 0x14134cedc: mov rax, qword ptr [rbp - 0x30]
    rax = v11045;

    // 0x14134cee4: mov rax, qword ptr [rbp - 0xb0]
    rax = v11203;

    // 0x14134cf05: setne al
    rax = t224;

    // 0x14134cf08: or al, byte ptr [rbp - 1]
    rax = t224;

    // 0x14134cf0b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v11266;

    // 0x14134cf17: or rax, qword ptr [rbp - 0x90]
    rax = v11164;

    // 0x14134cf26: add rax, qword ptr [rbp - 0xd8]
    rax = v7726;

    // 0x14134cf43: mov r8, qword ptr [rbp - 0x130]
    r8 = v7587;

    // 0x14134cf4a: imul rdx, r8
    rdx = t225;

    // 0x14134cf4e: imul r9, r8
    r9 = t226;

    // 0x14134cf5c: mov rax, r9
    rax = v11987;

    // 0x14134cf5f: imul rax, rsi
    rax = t227;

    // 0x14134cf63: add rax, rdx
    rax = t228;

    // 0x14134cf66: imul r9, rcx
    r9 = t229;

    // 0x14134cf6e: imul rcx, r8
    rcx = t230;

    // 0x14134cf72: imul r8, rsi
    r8 = t231;

    // 0x14134cf76: mov rsi, r13
    rsi = v11694;

    // 0x14134cf79: add rsi, rcx
    rsi = v12013;

    // 0x14134cf7c: add rcx, qword ptr [rbp - 0xc0]
    rcx = t232;

    // 0x14134cf83: add rsi, r9
    rsi = t233;

    // 0x14134cf86: imul rsi, r11
    rsi = v12039;

    // 0x14134cf8a: mov rbx, r11
    rbx = v11754;

    // 0x14134cf8d: add rcx, r9
    rcx = t234;

    // 0x14134cf90: mov rdx, r9
    rdx = v12007;

    // 0x14134cf93: sub rdx, rsi
    rdx = t235;

    // 0x14134cf96: add rdx, r8
    rdx = t236;

    // 0x14134cf99: add rax, rsi
    rax = t237;

    // 0x14134cf9c: sub rcx, rsi
    rcx = t238;

    // 0x14134cf9f: mov rsi, rdx
    rsi = v12071;

    // 0x14134cfa2: mov r13, qword ptr [rbp - 0x10]
    r13 = v10491;

    // 0x14134cfaa: add rax, rsi
    rax = v12079;

    // 0x14134cfad: sub rcx, rsi
    rcx = v12087;

    // 0x14134cfb0: sub rdx, rsi
    rdx = v12071;

    // 0x14134cfb7: mov r11, r14
    r11 = v11814;

    // 0x14134cfba: add rax, rcx
    rax = v12103;

    // 0x14134cfbd: sub rdx, rcx
    rdx = v12119;

    // 0x14134cfc4: add rdx, rax
    rdx = v12133;

    // 0x14134cfd9: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7340;

    // 0x14134cfe3: mov r9, qword ptr [rbp - 0x18]
    r9 = v9603;

    // 0x14134cfeb: add rax, rsi
    rax = v12174;

    // 0x14134cffb: mov r10, qword ptr [rbp - 0x38]
    r10 = v9964;

    // 0x14134cfff: imul rcx, r10
    rcx = t239;

    // 0x14134d003: mov rdx, qword ptr [rbp - 0x138]
    rdx = v7600;

    // 0x14134d00d: add rax, rcx
    rax = t240;

    // 0x14134d010: sub rdx, rcx
    rdx = t241;

    // 0x14134d01d: sub rcx, rax
    rcx = t242;

    // 0x14134d024: sub rdx, rcx
    rdx = v12232;

    // 0x14134d027: mov r8, rdx
    r8 = v12254;

    // 0x14134d034: add rdx, r8
    rdx = t243;

    // 0x14134d037: add rcx, rax
    rcx = v12224;

    // 0x14134d044: add rax, rcx
    rax = t244;

    // 0x14134d04b: mov r14, rdi
    r14 = v11836;

    // 0x14134d04e: add rax, rdx
    rax = v12284;

    // 0x14134d066: add rax, qword ptr [rbp - 0x78]
    rax = t245;

    // 0x14134d078: imul rax, r10
    rax = t246;

    // 0x14134d089: sub rsi, rax
    rsi = t247;

    // 0x14134d08c: add rcx, rsi
    rcx = t248;

    // 0x14134d08f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7428;

    // 0x14134d096: add r15, rdi
    r15 = t249;

    // 0x14134d099: add r15, rsi
    r15 = t250;

    // 0x14134d0a0: sub r15, rcx
    r15 = v12385;

    // 0x14134d0ad: add rsi, r15
    rsi = t251;

    // 0x14134d0b0: add rcx, rax
    rcx = v12345;

    // 0x14134d0bd: add rax, rcx
    rax = t252;

    // 0x14134d0c4: add rax, rsi
    rax = v12425;

    // 0x14134d116: add rcx, r8
    rcx = v12500;

    // 0x14134d119: imul rcx, qword ptr [rbp - 0x20]
    rcx = v12502;

    // 0x14134d12f: imul r9, r10
    r9 = t253;

    // 0x14134d133: sub r8, r9
    r8 = t254;

    // 0x14134d140: add r10, r8
    r10 = t255;

    // 0x14134d143: imul r10, rbx
    r10 = v12540;

    // 0x14134d147: sub r8, r10
    r8 = t256;

    // 0x14134d14a: add rdx, r8
    rdx = t257;

    // 0x14134d151: sub r8, rdx
    r8 = v12552;

    // 0x14134d15e: add rsi, r8
    rsi = t258;

    // 0x14134d165: sub r8, rsi
    r8 = v12572;

    // 0x14134d172: add r11, r8
    r11 = t259;

    // 0x14134d179: add rax, rdi
    rax = v12375;

    // 0x14134d17f: add rax, r9
    rax = t260;

    // 0x14134d182: add rax, r10
    rax = t261;

    // 0x14134d185: add rax, rdx
    rax = v12640;

    // 0x14134d188: add rax, rsi
    rax = v12648;

    // 0x14134d18b: add rax, r11
    rax = v12656;

    // 0x14134d198: add rcx, rax
    rcx = t262;

    // 0x14134d19b: add rcx, qword ptr [rbp - 0x30]
    rcx = t263;

    // 0x14134d1a6: pop rbp
    rbp = v7313;

    // 0x14043661b: mov rsp, r12
    rsp = v11866;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11881;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11401;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v6023;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v6058;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v6093;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v11634;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11842;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11958;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6320;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v6357;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12153;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v12746;

    // 0x1401c07ec: mov rsi, r8
    rsi = v12722;

    // 0x1401c07f4: mov r15, rcx
    r15 = v12716;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8980;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v12917;

    // 0x1401c0827: imul r8, rdx
    r8 = t264;

    // 0x1401c082b: mov r13, r8
    r13 = v12927;

    // 0x1401c082e: shr r13, 0x20
    r13 = t265;

    // 0x1401c0832: mov rcx, r8
    rcx = v12927;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t266;

    // 0x1401c0839: shr r13, cl
    r13 = t267;

    // 0x1401c083c: xor r13, r8
    r13 = t268;

    // 0x1401c083f: imul r13, rdx
    r13 = t269;

    // 0x1401c0843: xor r13, rbx
    r13 = t270;

    // 0x1401c0850: imul rcx, r13
    rcx = t271;

    // 0x1401c085e: xor r14, rcx
    r14 = t272;

    // 0x1401c0861: imul r14, rax
    r14 = t273;

    // 0x1401c086f: imul rax, r13
    rax = t274;

    // 0x1401c087a: neg rax
    rax = t275;

    // 0x1401c088b: imul rax, r13
    rax = t276;

    // 0x1401c0896: neg rax
    rax = t277;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t278;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t279;

    // 0x1401c08b8: xor rbp, rax
    rbp = t280;

    // 0x1401c08bb: mov r9, rcx
    r9 = v13009;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t281;

    // 0x1401c08d0: sub rax, r12
    rax = t282;

    // 0x1401c08d3: mov r8, rbp
    r8 = v13044;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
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
    *(uint8_t*)0x7fff001fee77 = t290;
    *(uint8_t*)0x7fff001fee76 = t291;
    *(uint8_t*)0x7fff001fee75 = t292;
    *(uint8_t*)0x7fff001fee74 = t293;
    *(uint8_t*)0x7fff001fee73 = t294;
    *(uint8_t*)0x7fff001fee72 = t295;
    *(uint8_t*)0x7fff001fee71 = t296;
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
    *(uint8_t*)0x7fff001fee97 = t297;
    *(uint8_t*)0x7fff001fee96 = t298;
    *(uint8_t*)0x7fff001fee95 = t299;
    *(uint8_t*)0x7fff001fee94 = t300;
    *(uint8_t*)0x7fff001fee93 = t301;
    *(uint8_t*)0x7fff001fee92 = t302;
    *(uint8_t*)0x7fff001fee91 = t303;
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
    *(uint8_t*)0x7fff001feecf = t304;
    *(uint8_t*)0x7fff001feece = t305;
    *(uint8_t*)0x7fff001feecd = t306;
    *(uint8_t*)0x7fff001feecc = t307;
    *(uint8_t*)0x7fff001feecb = t308;
    *(uint8_t*)0x7fff001feeca = t309;
    *(uint8_t*)0x7fff001feec9 = t310;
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
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t311;
    *(uint8_t*)0x7fff001fee26 = t312;
    *(uint8_t*)0x7fff001fee25 = t313;
    *(uint8_t*)0x7fff001fee24 = t314;
    *(uint8_t*)0x7fff001fee23 = t315;
    *(uint8_t*)0x7fff001fee22 = t316;
    *(uint8_t*)0x7fff001fee21 = t317;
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
    *(uint8_t*)0x7fff001fef2f = t318;
    *(uint8_t*)0x7fff001fef2e = t319;
    *(uint8_t*)0x7fff001fef2d = t320;
    *(uint8_t*)0x7fff001fef2c = t321;
    *(uint8_t*)0x7fff001fef2b = t322;
    *(uint8_t*)0x7fff001fef2a = t323;
    *(uint8_t*)0x7fff001fef29 = t324;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t325;
    *(uint8_t*)0x7fff001fef3e = t326;
    *(uint8_t*)0x7fff001fef3d = t327;
    *(uint8_t*)0x7fff001fef3c = t328;
    *(uint8_t*)0x7fff001fef3b = t329;
    *(uint8_t*)0x7fff001fef3a = t330;
    *(uint8_t*)0x7fff001fef39 = t331;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t332;
    *(uint8_t*)0x7fff001fef46 = t333;
    *(uint8_t*)0x7fff001fef45 = t334;
    *(uint8_t*)0x7fff001fef44 = t335;
    *(uint8_t*)0x7fff001fef43 = t336;
    *(uint8_t*)0x7fff001fef42 = t337;
    *(uint8_t*)0x7fff001fef41 = t338;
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
    *(uint8_t*)0x7fff001fef67 = t339;
    *(uint8_t*)0x7fff001fef66 = t340;
    *(uint8_t*)0x7fff001fef65 = t341;
    *(uint8_t*)0x7fff001fef64 = t342;
    *(uint8_t*)0x7fff001fef63 = t343;
    *(uint8_t*)0x7fff001fef62 = t344;
    *(uint8_t*)0x7fff001fef61 = t345;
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
    *(uint8_t*)0x7fff001fef97 = t346;
    *(uint8_t*)0x7fff001fef96 = t347;
    *(uint8_t*)0x7fff001fef95 = t348;
    *(uint8_t*)0x7fff001fef94 = t349;
    *(uint8_t*)0x7fff001fef93 = t350;
    *(uint8_t*)0x7fff001fef92 = t351;
    *(uint8_t*)0x7fff001fef91 = t352;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t353;
    *(uint8_t*)0x7fff001fef9e = t354;
    *(uint8_t*)0x7fff001fef9d = t355;
    *(uint8_t*)0x7fff001fef9c = t356;
    *(uint8_t*)0x7fff001fef9b = t357;
    *(uint8_t*)0x7fff001fef9a = t358;
    *(uint8_t*)0x7fff001fef99 = t359;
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
    *(uint8_t*)0x7fff001fefb7 = t360;
    *(uint8_t*)0x7fff001fefb6 = t361;
    *(uint8_t*)0x7fff001fefb5 = t362;
    *(uint8_t*)0x7fff001fefb4 = t363;
    *(uint8_t*)0x7fff001fefb3 = t364;
    *(uint8_t*)0x7fff001fefb2 = t365;
    *(uint8_t*)0x7fff001fefb1 = t366;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045637d: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141748b82: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141748b93: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1428bea84: push rbp
    *(uint8_t*)0x7fff001fee37 = t339;
    *(uint8_t*)0x7fff001fee36 = t340;
    *(uint8_t*)0x7fff001fee35 = t341;
    *(uint8_t*)0x7fff001fee34 = t342;
    *(uint8_t*)0x7fff001fee33 = t343;
    *(uint8_t*)0x7fff001fee32 = t344;
    *(uint8_t*)0x7fff001fee31 = t345;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1428bea93: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v2792;

    // 0x1428beae1: cmp r14, rdi
    *(bytes<0>*)<sym> = 0x697288cc36af730c;

    // 0x1428beae8: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v2867;

    // 0x1428beaf9: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xb41dd4cfd2da6a20;

    // 0x1428beb00: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v2897;

    // 0x1428beb0e: cmp r14, rdi
    *(bytes<0>*)<sym> = 0xb41dd4cfd2da6a1f;

    // 0x1428beb47: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t367;
    *(uint8_t*)0x7fff001fed56 = t368;
    *(uint8_t*)0x7fff001fed55 = t369;
    *(uint8_t*)0x7fff001fed54 = t370;
    *(uint8_t*)0x7fff001fed53 = t371;
    *(uint8_t*)0x7fff001fed52 = t372;
    *(uint8_t*)0x7fff001fed51 = t373;
    *(uint64_t*)0x7fff001fed50 = v2974;

    // 0x1428beb53: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v2987;

    // 0x1428beb5c: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t374;
    *(uint8_t*)0x7fff001fed46 = t375;
    *(uint8_t*)0x7fff001fed45 = t376;
    *(uint8_t*)0x7fff001fed44 = t377;
    *(uint8_t*)0x7fff001fed43 = t378;
    *(uint8_t*)0x7fff001fed42 = t379;
    *(uint8_t*)0x7fff001fed41 = t380;
    *(uint64_t*)0x7fff001fed40 = v3000;

    // 0x1428beb6b: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t381;
    *(uint8_t*)0x7fff001fede6 = t382;
    *(uint8_t*)0x7fff001fede5 = t383;
    *(uint8_t*)0x7fff001fede4 = t384;
    *(uint8_t*)0x7fff001fede3 = t385;
    *(uint8_t*)0x7fff001fede2 = t386;
    *(uint8_t*)0x7fff001fede1 = t387;
    *(uint64_t*)0x7fff001fede0 = v3013;

    // 0x1428beb77: mov qword ptr [rbp - 0x120], r15
    *(uint64_t*)0x7fff001fed10 = v3026;

    // 0x1428beb86: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t388;
    *(uint8_t*)0x7fff001fed3e = t389;
    *(uint8_t*)0x7fff001fed3d = t390;
    *(uint8_t*)0x7fff001fed3c = t391;
    *(uint8_t*)0x7fff001fed3b = t392;
    *(uint8_t*)0x7fff001fed3a = t393;
    *(uint8_t*)0x7fff001fed39 = t394;
    *(uint64_t*)0x7fff001fed38 = v3039;

    // 0x1428beb95: mov qword ptr [rbp - 0x100], rdi
    *(uint64_t*)0x7fff001fed30 = v3052;

    // 0x1428beba4: mov qword ptr [rbp - 0x108], rdi
    *(uint8_t*)0x7fff001fed2f = t395;
    *(uint8_t*)0x7fff001fed2e = t396;
    *(uint8_t*)0x7fff001fed2d = t397;
    *(uint8_t*)0x7fff001fed2c = t398;
    *(uint8_t*)0x7fff001fed2b = t399;
    *(uint8_t*)0x7fff001fed2a = t400;
    *(uint8_t*)0x7fff001fed29 = t401;
    *(uint64_t*)0x7fff001fed28 = v3065;

    // 0x1428bebb3: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t402;
    *(uint8_t*)0x7fff001fed26 = t403;
    *(uint8_t*)0x7fff001fed25 = t404;
    *(uint8_t*)0x7fff001fed24 = t405;
    *(uint8_t*)0x7fff001fed23 = t406;
    *(uint8_t*)0x7fff001fed22 = t407;
    *(uint8_t*)0x7fff001fed21 = t408;
    *(uint64_t*)0x7fff001fed20 = v3078;

    // 0x1428bebc2: mov qword ptr [rbp - 0xd8], r13
    *(uint8_t*)0x7fff001fed5f = t409;
    *(uint8_t*)0x7fff001fed5e = t410;
    *(uint8_t*)0x7fff001fed5d = t411;
    *(uint8_t*)0x7fff001fed5c = t412;
    *(uint8_t*)0x7fff001fed5b = t413;
    *(uint8_t*)0x7fff001fed5a = t414;
    *(uint8_t*)0x7fff001fed59 = t415;
    *(uint64_t*)0x7fff001fed58 = v3091;

    // 0x1428bebd1: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t416;
    *(uint8_t*)0x7fff001fed1e = t417;
    *(uint8_t*)0x7fff001fed1d = t418;
    *(uint8_t*)0x7fff001fed1c = t419;
    *(uint8_t*)0x7fff001fed1b = t420;
    *(uint8_t*)0x7fff001fed1a = t421;
    *(uint8_t*)0x7fff001fed19 = t422;
    *(uint64_t*)0x7fff001fed18 = v3104;

    // 0x1428bebe2: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed08 = v2966;

    // 0x1428bec10: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3171;

    // 0x1428bec3e: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3231;

    // 0x1428becc7: cmp r14, rax
    *(bytes<0>*)<sym> = 0xedbb1916e7630593;

    // 0x1428becda: cmp r14, r10
    *(bytes<0>*)<sym> = 0xedbb1916e7630594;

    // 0x1428bece3: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v3424;

    // 0x1428bed1a: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3448;

    // 0x1428bed78: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v2673;

    // 0x1428bee65: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v3879;

    // 0x1428bee79: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3899;

    // 0x1428beebf: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x5fc7437af0fe8651;

    // 0x1428beed4: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4011;

    // 0x1428beeed: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4028;

    // 0x1428bef02: mov qword ptr [rbp - 0xb8], rax
    *(uint64_t*)0x7fff001fed78 = v4043;

    // 0x1428bef17: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v4058;

    // 0x1428bef2c: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4073;

    // 0x1428bef34: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v4086;

    // 0x1428bef78: mov qword ptr [rbp - 0xa8], rdi
    *(uint64_t*)0x7fff001fed88 = v4147;

    // 0x1428bf053: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v4398;

    // 0x1428bf11e: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4496;

    // 0x1428bf19e: mov qword ptr [rbp - 0x60], r9
    *(uint64_t*)0x7fff001fedd0 = v4782;

    // 0x1428bf1ac: mov qword ptr [rbp - 0x38], r10
    *(uint64_t*)0x7fff001fedf8 = v4811;

    // 0x1428bf261: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v5022;

    // 0x1428bf27c: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5062;

    // 0x1428bf2e9: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v5187;

    // 0x1428bf2fb: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v5211;

    // 0x1428bf32e: mov qword ptr [rbp - 0x98], rdi
    *(uint64_t*)0x7fff001fed98 = v5280;

    // 0x1428bf463: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5632;

    // 0x1428bf4e4: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v5799;

    // 0x1428bf504: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v5838;

    // 0x1428bf568: mov qword ptr [r13], r11
    *(uint64_t*)0x7fff001fee40 = v5807;

    // 0x1428bf56c: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t423;
    *(uint8_t*)0x7fff001fee4e = t424;
    *(uint8_t*)0x7fff001fee4d = t425;
    *(uint8_t*)0x7fff001fee4c = t426;
    *(uint8_t*)0x7fff001fee4b = t427;
    *(uint8_t*)0x7fff001fee4a = t428;
    *(uint8_t*)0x7fff001fee49 = t429;
    *(uint64_t*)0x7fff001fee48 = v5915;

    // 0x1428bf58a: mov qword ptr [r13 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v6023;

    // 0x1428bf5a3: mov qword ptr [r13 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t430;
    *(uint8_t*)0x7fff001fee96 = t431;
    *(uint8_t*)0x7fff001fee95 = t432;
    *(uint8_t*)0x7fff001fee94 = t433;
    *(uint8_t*)0x7fff001fee93 = t434;
    *(uint8_t*)0x7fff001fee92 = t435;
    *(uint8_t*)0x7fff001fee91 = t436;
    *(uint64_t*)0x7fff001fee90 = v6058;

    // 0x1428bf5bc: mov qword ptr [r13 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
    *(uint64_t*)0x7fff001feec8 = v6093;

    // 0x1428bf5df: mov qword ptr [r13 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t444;
    *(uint8_t*)0x7fff001fef2e = t445;
    *(uint8_t*)0x7fff001fef2d = t446;
    *(uint8_t*)0x7fff001fef2c = t447;
    *(uint8_t*)0x7fff001fef2b = t448;
    *(uint8_t*)0x7fff001fef2a = t449;
    *(uint8_t*)0x7fff001fef29 = t450;
    *(uint64_t*)0x7fff001fef28 = v6124;

    // 0x1428bf632: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v5892;

    // 0x1428bf63d: mov qword ptr [r13 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6215;

    // 0x1428bf685: mov qword ptr [r13 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t451;
    *(uint8_t*)0x7fff001fef46 = t452;
    *(uint8_t*)0x7fff001fef45 = t453;
    *(uint8_t*)0x7fff001fef44 = t454;
    *(uint8_t*)0x7fff001fef43 = t455;
    *(uint8_t*)0x7fff001fef42 = t456;
    *(uint8_t*)0x7fff001fef41 = t457;
    *(uint64_t*)0x7fff001fef40 = v6289;

    // 0x1428bf6a4: mov qword ptr [r13 + 0x150], rax
    *(uint8_t*)0x7fff001fef97 = t458;
    *(uint8_t*)0x7fff001fef96 = t459;
    *(uint8_t*)0x7fff001fef95 = t460;
    *(uint8_t*)0x7fff001fef94 = t461;
    *(uint8_t*)0x7fff001fef93 = t462;
    *(uint8_t*)0x7fff001fef92 = t463;
    *(uint8_t*)0x7fff001fef91 = t464;
    *(uint64_t*)0x7fff001fef90 = v6320;

    // 0x1428bf6c6: mov qword ptr [r13 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t465;
    *(uint8_t*)0x7fff001fef9e = t466;
    *(uint8_t*)0x7fff001fef9d = t467;
    *(uint8_t*)0x7fff001fef9c = t468;
    *(uint8_t*)0x7fff001fef9b = t469;
    *(uint8_t*)0x7fff001fef9a = t470;
    *(uint8_t*)0x7fff001fef99 = t471;
    *(uint64_t*)0x7fff001fef98 = v6357;

    // 0x1428bf717: mov qword ptr [r13 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t472;
    *(uint8_t*)0x7fff001fefb6 = t473;
    *(uint8_t*)0x7fff001fefb5 = t474;
    *(uint8_t*)0x7fff001fefb4 = t475;
    *(uint8_t*)0x7fff001fefb3 = t476;
    *(uint8_t*)0x7fff001fefb2 = t477;
    *(uint8_t*)0x7fff001fefb1 = t478;
    *(uint64_t*)0x7fff001fefb0 = v6426;

    // 0x1428bf7ec: cmp rsi, rdi
    *(bytes<0>*)<sym> = t479;

    // 0x1428bf7ef: adc r9d, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1428bf873: mov qword ptr [r13 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v6835;

    // 0x1428bf92d: mov qword ptr [r13 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v7051;

    // 0x1428bf960: mov qword ptr [r13 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v7104;

    // 0x14134c034: push rbp
    *(uint8_t*)0x7fff001fee37 = t481;
    *(uint8_t*)0x7fff001fee36 = t482;
    *(uint8_t*)0x7fff001fee35 = t483;
    *(uint8_t*)0x7fff001fee34 = t484;
    *(uint8_t*)0x7fff001fee33 = t485;
    *(uint8_t*)0x7fff001fee32 = t486;
    *(uint8_t*)0x7fff001fee31 = t487;
    *(uint64_t*)0x7fff001fee30 = v7313;

    // 0x14134c043: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x84;
    *(uint8_t*)0x7fff001fed56 = 0x9b;
    *(uint8_t*)0x7fff001fed55 = 0xa6;
    *(uint8_t*)0x7fff001fed54 = 0x44;
    *(uint8_t*)0x7fff001fed53 = 0xda;
    *(uint8_t*)0x7fff001fed52 = 0xc9;
    *(uint8_t*)0x7fff001fed51 = 0xdf;
    *(uint64_t*)0x7fff001fed50 = v7340;

    // 0x14134c04f: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t488;
    *(uint8_t*)0x7fff001feda6 = t489;
    *(uint8_t*)0x7fff001feda5 = t490;
    *(uint8_t*)0x7fff001feda4 = t491;
    *(uint8_t*)0x7fff001feda3 = t492;
    *(uint8_t*)0x7fff001feda2 = t493;
    *(uint8_t*)0x7fff001feda1 = t494;
    *(uint64_t*)0x7fff001feda0 = v7353;

    // 0x14134c05b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t495;
    *(uint8_t*)0x7fff001fed9e = t496;
    *(uint8_t*)0x7fff001fed9d = t497;
    *(uint8_t*)0x7fff001fed9c = t498;
    *(uint8_t*)0x7fff001fed9b = t499;
    *(uint8_t*)0x7fff001fed9a = t500;
    *(uint8_t*)0x7fff001fed99 = t501;
    *(uint64_t*)0x7fff001fed98 = v7366;

    // 0x14134c084: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfb861a78aa451350;

    // 0x14134c098: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x63421927ec901502;

    // 0x14134c0b1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x63421927ec901501;

    // 0x14134c0b7: mov byte ptr [rbp - 1], cl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14134c0e6: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v7489;

    // 0x14134c0f0: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x1;
    *(uint8_t*)0x7fff001fed8b = 0x40;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x3d;
    *(uint64_t*)0x7fff001fed88 = v7428;

    // 0x14134c102: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t502;
    *(uint8_t*)0x7fff001fedb6 = t503;
    *(uint8_t*)0x7fff001fedb5 = t504;
    *(uint8_t*)0x7fff001fedb4 = t505;
    *(uint8_t*)0x7fff001fedb3 = t506;
    *(uint8_t*)0x7fff001fedb2 = t507;
    *(uint8_t*)0x7fff001fedb1 = t508;
    *(uint64_t*)0x7fff001fedb0 = v7531;

    // 0x14134c116: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t509;
    *(uint8_t*)0x7fff001fed0e = t510;
    *(uint8_t*)0x7fff001fed0d = t511;
    *(uint8_t*)0x7fff001fed0c = t512;
    *(uint8_t*)0x7fff001fed0b = t513;
    *(uint8_t*)0x7fff001fed0a = t514;
    *(uint8_t*)0x7fff001fed09 = t515;
    *(uint64_t*)0x7fff001fed08 = v7546;

    // 0x14134c125: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v7559;

    // 0x14134c13c: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t516;
    *(uint8_t*)0x7fff001fed76 = t517;
    *(uint8_t*)0x7fff001fed75 = t518;
    *(uint8_t*)0x7fff001fed74 = t519;
    *(uint8_t*)0x7fff001fed73 = t520;
    *(uint8_t*)0x7fff001fed72 = t521;
    *(uint8_t*)0x7fff001fed71 = t522;
    *(uint64_t*)0x7fff001fed70 = v7574;

    // 0x14134c14b: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = t523;
    *(uint8_t*)0x7fff001fed06 = t524;
    *(uint8_t*)0x7fff001fed05 = t525;
    *(uint8_t*)0x7fff001fed04 = t526;
    *(uint8_t*)0x7fff001fed03 = t527;
    *(uint8_t*)0x7fff001fed02 = t528;
    *(uint8_t*)0x7fff001fed01 = t529;
    *(uint64_t*)0x7fff001fed00 = v7587;

    // 0x14134c15a: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0x38;
    *(uint8_t*)0x7fff001fecfe = 0x5a;
    *(uint8_t*)0x7fff001fecfd = 0x2a;
    *(uint8_t*)0x7fff001fecfc = 0xfe;
    *(uint8_t*)0x7fff001fecfb = 0x2d;
    *(uint8_t*)0x7fff001fecfa = 0x52;
    *(uint8_t*)0x7fff001fecf9 = 0xd6;
    *(uint64_t*)0x7fff001fecf8 = v7600;

    // 0x14134c16f: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v7615;

    // 0x14134c19a: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v7663;

    // 0x14134c1be: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v7705;

    // 0x14134c1d0: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t530;
    *(uint8_t*)0x7fff001fed5e = t531;
    *(uint8_t*)0x7fff001fed5d = t532;
    *(uint8_t*)0x7fff001fed5c = t533;
    *(uint8_t*)0x7fff001fed5b = t534;
    *(uint8_t*)0x7fff001fed5a = t535;
    *(uint8_t*)0x7fff001fed59 = t536;
    *(uint64_t*)0x7fff001fed58 = v7726;

    // 0x14134c1e8: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t537;
    *(uint8_t*)0x7fff001fed16 = t538;
    *(uint8_t*)0x7fff001fed15 = t539;
    *(uint8_t*)0x7fff001fed14 = t540;
    *(uint8_t*)0x7fff001fed13 = t541;
    *(uint8_t*)0x7fff001fed12 = t542;
    *(uint8_t*)0x7fff001fed11 = t543;
    *(uint64_t*)0x7fff001fed10 = v7743;

    // 0x14134c210: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v7787;

    // 0x14134c234: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v7829;

    // 0x14134c27c: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v7896;

    // 0x14134c2a4: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v7426;

    // 0x14134c2d4: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v7867;

    // 0x14134c32a: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v8112;

    // 0x14134c32e: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v7303;

    // 0x14134c343: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = t544;
    *(uint8_t*)0x7fff001fedae = t545;
    *(uint8_t*)0x7fff001fedad = t546;
    *(uint8_t*)0x7fff001fedac = t547;
    *(uint8_t*)0x7fff001fedab = t548;
    *(uint8_t*)0x7fff001fedaa = t549;
    *(uint8_t*)0x7fff001feda9 = t550;
    *(uint64_t*)0x7fff001feda8 = v8144;

    // 0x14134c35c: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x36;
    *(uint8_t*)0x7fff001fed7a = 0xb7;
    *(uint8_t*)0x7fff001fed79 = 0x44;
    *(uint64_t*)0x7fff001fed78 = v8182;

    // 0x14134c375: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v8223;

    // 0x14134c38e: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8254;

    // 0x14134c398: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v8273;

    // 0x14134c3a0: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8292;

    // 0x14134c3ae: mov qword ptr [rbp - 0xe8], rsi
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8311;

    // 0x14134c3b8: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v8330;

    // 0x14134c3c0: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v8349;

    // 0x14134c3c4: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v8219;

    // 0x14134c3cf: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v8377;

    // 0x14134c3e7: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8420;

    // 0x14134c3fa: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xaa99a185d3292c44;

    // 0x14134c403: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v8452;

    // 0x14134c435: mov qword ptr [rbp - 0xa0], rbx
    *(uint8_t*)0x7fff001fed97 = 0xe6;
    *(uint8_t*)0x7fff001fed96 = 0xed;
    *(uint8_t*)0x7fff001fed95 = 0xcb;
    *(uint8_t*)0x7fff001fed94 = 0x3e;
    *(uint8_t*)0x7fff001fed93 = 0xa1;
    *(uint8_t*)0x7fff001fed92 = 0xd3;
    *(uint8_t*)0x7fff001fed91 = 0x77;
    *(uint64_t*)0x7fff001fed90 = v7379;

    // 0x14134c470: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v8583;

    // 0x14134c50e: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v8768;

    // 0x14134c518: cmp r8, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134c552: cmp r12, r9
    *(bytes<0>*)<sym> = v8662;

    // 0x14134c558: cmp rcx, r9
    *(bytes<0>*)<sym> = v8704;

    // 0x14134c573: cmp esi, 0x2589e8db
    *(bytes<0>*)<sym> = 0x0;

    // 0x14134c58a: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001ff03f = t551;
    *(uint8_t*)0x7fff001ff03e = t552;
    *(uint8_t*)0x7fff001ff03d = t553;
    *(uint8_t*)0x7fff001ff03c = t554;
    *(uint8_t*)0x7fff001ff03b = t555;
    *(uint8_t*)0x7fff001ff03a = t556;
    *(uint8_t*)0x7fff001ff039 = t557;
    *(uint64_t*)0x7fff001ff038 = v8980;

    // 0x14134c5c8: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x51;
    *(uint8_t*)0x7fff001fed26 = 0x5a;
    *(uint8_t*)0x7fff001fed25 = 0x8;
    *(uint8_t*)0x7fff001fed24 = 0xd0;
    *(uint8_t*)0x7fff001fed23 = 0x96;
    *(uint8_t*)0x7fff001fed22 = 0x27;
    *(uint8_t*)0x7fff001fed21 = 0xa3;
    *(uint64_t*)0x7fff001fed20 = v9016;

    // 0x14134c68c: mov qword ptr [rbp - 0x88], r10
    *(uint8_t*)0x7fff001fedaf = 0xdb;
    *(uint8_t*)0x7fff001fedae = 0xed;
    *(uint8_t*)0x7fff001fedad = 0x9c;
    *(uint8_t*)0x7fff001fedac = 0x1e;
    *(uint8_t*)0x7fff001fedab = 0x78;
    *(uint8_t*)0x7fff001fedaa = 0x9f;
    *(uint8_t*)0x7fff001feda9 = 0xb6;
    *(uint64_t*)0x7fff001feda8 = v9281;

    // 0x14134c6b5: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v9332;

    // 0x14134c6f0: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v9389;

    // 0x14134c706: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9406;

    // 0x14134c727: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v9453;

    // 0x14134c772: mov dword ptr [r11 + r10], ecx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x9;
    *(uint8_t*)0x7fff001ff021 = 0x27;
    *(uint8_t*)0x7fff001ff020 = 0xc0;
    *(uint32_t*)0x7fff001ff020 = 0x927c0;

    // 0x14134c78c: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xbf27f76dc5c62997;

    // 0x14134c792: mov qword ptr [rbp - 0x60], rdx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v9586;

    // 0x14134c7a3: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v9603;

    // 0x14134c866: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v9822;

    // 0x14134c8ae: mov qword ptr [r10 + rcx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v9158;

    // 0x14134c8cc: cmp r8, rcx
    *(bytes<0>*)<sym> = t558;

    // 0x14134c8d8: movzx ecx, dil
    *(bytes<0>*)<sym> = t559;
    *(bytes<0>*)<sym> = t560;

    // 0x14134c8dc: and esi, ecx
    *(bytes<0>*)<sym> = t561;

    // 0x14134c8e1: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t562;
    *(uint8_t*)0x7fff001fedfe = t563;
    *(uint8_t*)0x7fff001fedfd = t564;
    *(uint8_t*)0x7fff001fedfc = t565;
    *(uint8_t*)0x7fff001fedfb = t566;
    *(uint8_t*)0x7fff001fedfa = t567;
    *(uint8_t*)0x7fff001fedf9 = t568;
    *(uint64_t*)0x7fff001fedf8 = v9964;

    // 0x14134c914: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t569;
    *(uint8_t*)0x7fff001fedbe = t570;
    *(uint8_t*)0x7fff001fedbd = t571;
    *(uint8_t*)0x7fff001fedbc = t572;
    *(uint8_t*)0x7fff001fedbb = t573;
    *(uint8_t*)0x7fff001fedba = t574;
    *(uint8_t*)0x7fff001fedb9 = t575;
    *(uint64_t*)0x7fff001fedb8 = v10035;

    // 0x14134c9a7: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x15;
    *(uint8_t*)0x7fff001fede6 = 0x18;
    *(uint8_t*)0x7fff001fede5 = 0x4c;
    *(uint8_t*)0x7fff001fede4 = 0xd3;
    *(uint8_t*)0x7fff001fede3 = 0x8d;
    *(uint8_t*)0x7fff001fede2 = 0x10;
    *(uint8_t*)0x7fff001fede1 = 0x54;
    *(uint64_t*)0x7fff001fede0 = v10208;

    // 0x14134ca0f: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x82;
    *(uint8_t*)0x7fff001fedde = 0xf0;
    *(uint8_t*)0x7fff001feddd = 0xa4;
    *(uint8_t*)0x7fff001feddc = 0x24;
    *(uint8_t*)0x7fff001feddb = 0x3e;
    *(uint8_t*)0x7fff001fedda = 0x7d;
    *(uint8_t*)0x7fff001fedd9 = 0x46;
    *(uint64_t*)0x7fff001fedd8 = v10328;

    // 0x14134ca2d: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0xbc;
    *(uint8_t*)0x7fff001fedee = 0x7e;
    *(uint8_t*)0x7fff001feded = 0x76;
    *(uint8_t*)0x7fff001fedec = 0x9e;
    *(uint8_t*)0x7fff001fedeb = 0xb;
    *(uint8_t*)0x7fff001fedea = 0xe8;
    *(uint8_t*)0x7fff001fede9 = 0x18;
    *(uint64_t*)0x7fff001fede8 = v10368;

    // 0x14134ca4a: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10409;

    // 0x14134ca8a: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v10491;

    // 0x14134ca98: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x5d;
    *(uint8_t*)0x7fff001fedce = 0x12;
    *(uint8_t*)0x7fff001fedcd = 0xdf;
    *(uint8_t*)0x7fff001fedcc = 0x67;
    *(uint8_t*)0x7fff001fedcb = 0xed;
    *(uint8_t*)0x7fff001fedca = 0x45;
    *(uint8_t*)0x7fff001fedc9 = 0x5b;
    *(uint64_t*)0x7fff001fedc8 = v10520;

    // 0x14134cbcc: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v10873;

    // 0x14134cc48: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t576;
    *(uint8_t*)0x7fff001fee06 = t577;
    *(uint8_t*)0x7fff001fee05 = t578;
    *(uint8_t*)0x7fff001fee04 = t579;
    *(uint8_t*)0x7fff001fee03 = t580;
    *(uint8_t*)0x7fff001fee02 = t581;
    *(uint8_t*)0x7fff001fee01 = t582;
    *(uint64_t*)0x7fff001fee00 = v11045;

    // 0x14134ccb5: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v11164;

    // 0x14134cccd: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t583;
    *(uint8_t*)0x7fff001fed86 = t584;
    *(uint8_t*)0x7fff001fed85 = t585;
    *(uint8_t*)0x7fff001fed84 = t586;
    *(uint8_t*)0x7fff001fed83 = t587;
    *(uint8_t*)0x7fff001fed82 = t588;
    *(uint8_t*)0x7fff001fed81 = t589;
    *(uint64_t*)0x7fff001fed80 = v11203;

    // 0x14134cd03: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v11266;

    // 0x14134cd58: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11039;

    // 0x14134cee0: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t590;
    *(uint8_t*)0x7fff001fee46 = t591;
    *(uint8_t*)0x7fff001fee45 = t592;
    *(uint8_t*)0x7fff001fee44 = t593;
    *(uint8_t*)0x7fff001fee43 = t594;
    *(uint8_t*)0x7fff001fee42 = t595;
    *(uint8_t*)0x7fff001fee41 = t596;
    *(uint64_t*)0x7fff001fee40 = v11868;

    // 0x14134ceeb: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t597;
    *(uint8_t*)0x7fff001fee4e = t598;
    *(uint8_t*)0x7fff001fee4d = t599;
    *(uint8_t*)0x7fff001fee4c = t600;
    *(uint8_t*)0x7fff001fee4b = t601;
    *(uint8_t*)0x7fff001fee4a = t602;
    *(uint8_t*)0x7fff001fee49 = t603;
    *(uint64_t*)0x7fff001fee48 = v11881;

    // 0x14134cef0: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x1;
    *(uint8_t*)0x7fff001fee73 = 0x40;
    *(uint8_t*)0x7fff001fee72 = 0x16;
    *(uint8_t*)0x7fff001fee71 = 0xef;
    *(uint64_t*)0x7fff001fee70 = v11401;

    // 0x14134cef5: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t604;
    *(uint8_t*)0x7fff001fef2e = t605;
    *(uint8_t*)0x7fff001fef2d = t606;
    *(uint8_t*)0x7fff001fef2c = t607;
    *(uint8_t*)0x7fff001fef2b = t608;
    *(uint8_t*)0x7fff001fef2a = t609;
    *(uint8_t*)0x7fff001fef29 = t610;
    *(uint64_t*)0x7fff001fef28 = v11634;

    // 0x14134cefd: mov qword ptr [r12 + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = t611;
    *(uint8_t*)0x7fff001fef36 = t612;
    *(uint8_t*)0x7fff001fef35 = t613;
    *(uint8_t*)0x7fff001fef34 = t614;
    *(uint8_t*)0x7fff001fef33 = t615;
    *(uint8_t*)0x7fff001fef32 = t616;
    *(uint8_t*)0x7fff001fef31 = t617;
    *(uint64_t*)0x7fff001fef30 = v11842;

    // 0x14134cf2d: mov qword ptr [r12 + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t618;
    *(uint8_t*)0x7fff001fef46 = t619;
    *(uint8_t*)0x7fff001fef45 = t620;
    *(uint8_t*)0x7fff001fef44 = t621;
    *(uint8_t*)0x7fff001fef43 = t622;
    *(uint8_t*)0x7fff001fef42 = t623;
    *(uint8_t*)0x7fff001fef41 = t624;
    *(uint64_t*)0x7fff001fef40 = v11958;

    // 0x14134cfc7: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t625;
    *(uint8_t*)0x7fff001fefb6 = t626;
    *(uint8_t*)0x7fff001fefb5 = t627;
    *(uint8_t*)0x7fff001fefb4 = t628;
    *(uint8_t*)0x7fff001fefb3 = t629;
    *(uint8_t*)0x7fff001fefb2 = t630;
    *(uint8_t*)0x7fff001fefb1 = t631;
    *(uint64_t*)0x7fff001fefb0 = v12153;

    // 0x14134d051: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t632;
    *(uint8_t*)0x7fff001fefde = t633;
    *(uint8_t*)0x7fff001fefdd = t634;
    *(uint8_t*)0x7fff001fefdc = t635;
    *(uint8_t*)0x7fff001fefdb = t636;
    *(uint8_t*)0x7fff001fefda = t637;
    *(uint8_t*)0x7fff001fefd9 = t638;
    *(uint64_t*)0x7fff001fefd8 = v12298;

    // 0x14134d0c7: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t639;
    *(uint8_t*)0x7fff001fefe6 = t640;
    *(uint8_t*)0x7fff001fefe5 = t641;
    *(uint8_t*)0x7fff001fefe4 = t642;
    *(uint8_t*)0x7fff001fefe3 = t643;
    *(uint8_t*)0x7fff001fefe2 = t644;
    *(uint8_t*)0x7fff001fefe1 = t645;
    *(uint64_t*)0x7fff001fefe0 = v12437;

    // 0x14134d0d9: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v12456;

    // 0x14134d0e8: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v12469;

    // 0x14043661e: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x66;
    *(uint64_t*)0x7fff001fee38 = 0x140436623;

    // 0x14043662b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x66;
    *(uint64_t*)0x7fff001feff8 = 0x14043662f;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t646;
    *(uint8_t*)0x7fff001feff6 = t647;
    *(uint8_t*)0x7fff001feff5 = t648;
    *(uint8_t*)0x7fff001feff4 = t649;
    *(uint8_t*)0x7fff001feff3 = t650;
    *(uint8_t*)0x7fff001feff2 = t651;
    *(uint8_t*)0x7fff001feff1 = t652;
    *(uint64_t*)0x7fff001feff0 = v12752;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t653;
    *(uint8_t*)0x7fff001fefee = t654;
    *(uint8_t*)0x7fff001fefed = t655;
    *(uint8_t*)0x7fff001fefec = t656;
    *(uint8_t*)0x7fff001fefeb = t657;
    *(uint8_t*)0x7fff001fefea = t658;
    *(uint8_t*)0x7fff001fefe9 = t659;
    *(uint64_t*)0x7fff001fefe8 = v12728;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t660;
    *(uint8_t*)0x7fff001fefe6 = t661;
    *(uint8_t*)0x7fff001fefe5 = t662;
    *(uint8_t*)0x7fff001fefe4 = t663;
    *(uint8_t*)0x7fff001fefe3 = t664;
    *(uint8_t*)0x7fff001fefe2 = t665;
    *(uint8_t*)0x7fff001fefe1 = t666;
    *(uint64_t*)0x7fff001fefe0 = v12750;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v12726;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t667;
    *(uint8_t*)0x7fff001fefd6 = t668;
    *(uint8_t*)0x7fff001fefd5 = t669;
    *(uint8_t*)0x7fff001fefd4 = t670;
    *(uint8_t*)0x7fff001fefd3 = t671;
    *(uint8_t*)0x7fff001fefd2 = t672;
    *(uint8_t*)0x7fff001fefd1 = t673;
    *(uint64_t*)0x7fff001fefd0 = v12736;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t674;
    *(uint8_t*)0x7fff001fefce = t675;
    *(uint8_t*)0x7fff001fefcd = t676;
    *(uint8_t*)0x7fff001fefcc = t677;
    *(uint8_t*)0x7fff001fefcb = t678;
    *(uint8_t*)0x7fff001fefca = t679;
    *(uint8_t*)0x7fff001fefc9 = t680;
    *(uint64_t*)0x7fff001fefc8 = v12768;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t681;
    *(uint8_t*)0x7fff001fefc6 = t682;
    *(uint8_t*)0x7fff001fefc5 = t683;
    *(uint8_t*)0x7fff001fefc4 = t684;
    *(uint8_t*)0x7fff001fefc3 = t685;
    *(uint8_t*)0x7fff001fefc2 = t686;
    *(uint8_t*)0x7fff001fefc1 = t687;
    *(uint64_t*)0x7fff001fefc0 = v12758;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t688;
    *(uint8_t*)0x7fff001fefbe = t689;
    *(uint8_t*)0x7fff001fefbd = t690;
    *(uint8_t*)0x7fff001fefbc = t691;
    *(uint8_t*)0x7fff001fefbb = t692;
    *(uint8_t*)0x7fff001fefba = t693;
    *(uint8_t*)0x7fff001fefb9 = t694;
    *(uint64_t*)0x7fff001fefb8 = v12766;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t695;
    *(uint8_t*)0x7fff001fef16 = t696;
    *(uint8_t*)0x7fff001fef15 = t697;
    *(uint8_t*)0x7fff001fef14 = t698;
    *(uint8_t*)0x7fff001fef13 = t699;
    *(uint8_t*)0x7fff001fef12 = t700;
    *(uint8_t*)0x7fff001fef11 = t701;
    *(uint64_t*)0x7fff001fef10 = v12772;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t702;
    *(uint8_t*)0xc7ac146427047829 = t702;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t703;
    *(uint8_t*)0xc7ac146427047829 = t703;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t704;
    *(uint8_t*)0xc7ac146427047829 = t704;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t705;
    *(uint8_t*)0xc7ac146427047829 = t705;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t706;
    *(uint8_t*)0xc7ac146427047829 = t706;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t707;
    *(uint8_t*)0xc7ac146427047829 = t707;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t708;
    *(uint8_t*)0xc7ac146427047829 = t708;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t709;
    *(uint8_t*)0xc7ac146427047829 = t709;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t710;
    *(uint8_t*)0xc7ac146427047829 = t710;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t711;
    *(uint8_t*)0xc7ac146427047829 = t711;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t712;
    *(uint8_t*)0xc7ac146427047829 = t712;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t713;
    *(uint8_t*)0xc7ac146427047829 = t713;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t714;
    *(uint8_t*)0xc7ac146427047829 = t714;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t715;
    *(uint8_t*)0xc7ac146427047829 = t715;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t716;
    *(uint8_t*)0xc7ac146427047829 = t716;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t717;
    *(uint8_t*)0xc7ac146427047829 = t717;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t718;
    *(uint8_t*)0xc7ac146427047829 = t718;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t719;
    *(uint8_t*)0xc7ac146427047829 = t719;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t720;
    *(uint8_t*)0xc7ac146427047829 = t720;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t721;
    *(uint8_t*)0xc7ac146427047829 = t721;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t722;
    *(uint8_t*)0xc7ac146427047829 = t722;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t723;
    *(uint8_t*)0xc7ac146427047829 = t723;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t724;
    *(uint8_t*)0xc7ac146427047829 = t724;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t725;
    *(uint8_t*)0xc7ac146427047829 = t725;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t726;
    *(uint8_t*)0xc7ac146427047829 = t726;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t727;
    *(uint8_t*)0xc7ac146427047829 = t727;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t728;
    *(uint8_t*)0xc7ac146427047829 = t728;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t729;
    *(uint8_t*)0xc7ac146427047829 = t729;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t730;
    *(uint8_t*)0xc7ac146427047829 = t730;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t731;
    *(uint8_t*)0xc7ac146427047829 = t731;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t732;
    *(uint8_t*)0xc7ac146427047829 = t732;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t733;
    *(uint8_t*)0xc7ac146427047829 = t733;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t734;
    *(uint8_t*)0xc7ac146427047829 = t734;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t735;
    *(uint8_t*)0xc7ac146427047829 = t735;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t736;
    *(uint8_t*)0xc7ac146427047829 = t736;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t737;
    *(uint8_t*)0xc7ac146427047829 = t737;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t738;
    *(uint8_t*)0xc7ac146427047829 = t738;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t739;
    *(uint8_t*)0xc7ac146427047829 = t739;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t740;
    *(uint8_t*)0xc7ac146427047829 = t740;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t741;
    *(uint8_t*)0xc7ac146427047829 = t741;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t742;
    *(uint8_t*)0xc7ac146427047829 = t742;
```
