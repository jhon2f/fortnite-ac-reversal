# Devirtualized pseudocode — chain bdll_1803d9e96

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d9e96` |
| seed | `0xc61c82657dd5522c` |
| insns_emulated | `4000` |
| expected_insns | `17391` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1808b5407` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3608 |
| raw mem_writes | 3088 |
| stmts after lifting | 6696 |
| constant-only writes before fold | 4074 |
| constant-only writes after fold  | 4074 |
| byte-stores coalesced | 316 |
| stmts killed by DCE | 3383 |
| CSE duplicate RHS avoided | 50 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.15 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fece0
   rip = 0x1808b5409
```

## CSE common sub-expressions

```
    t1 = (v2854 * v2818)
    t2 = (v2856 - v2871)
    t3 = zext<?>(v3762)
    t4 = zext<?>(v3817)
    t5 = zext<?>(v3825)
    t6 = zext<?>(v3833)
    t7 = zext<?>(v3865)
    t8 = zext<?>(v3875)
    t9 = zext<?>(v3938)
   t10 = zext<?>(v3962)
   t11 = zext<?>(v3970)
   t12 = zext<?>(v3978)
   t13 = zext<?>(v3995)
   t14 = concat(extract<63:8>(v3876), 0x0)
   t15 = concat(extract<63:8>(v3996), extract<7:0>(v3995))
   t16 = zext<?>(v4133)
   t17 = zext<?>(v4136)
   t18 = zext<?>(v4144)
   t19 = zext<?>(v4152)
   t20 = (v5798 ^ v5794)
   t21 = (v5800 * v5794)
   t22 = (v5811 >> 0x3c)
   t23 = (v5820 >> 0x20)
   t24 = (v5822 >> (zext<64>(extract<7:0>(v5813)) & 0x3f))
   t25 = (v5829 ^ v5807)
   t26 = (v5848 * v5794)
   t27 = (v5861 ^ v5859)
   t28 = (v5865 * v5859)
   t29 = (v5876 >> 0x3c)
   t30 = (v5885 >> 0x20)
   t31 = (v5887 >> (zext<64>(extract<7:0>(v5878)) & 0x3f))
   t32 = (v5894 ^ v5872)
   t33 = (v5901 * v5859)
   t34 = (v5855 ^ v5908)
   t35 = concat(0x0, ((v5972 == 1) ? 0x1 : 0x0))
   t36 = (v5978 ^ v5976)
   t37 = (v5980 * v5976)
   t38 = (v5991 >> 0x3c)
   t39 = (v6000 >> 0x20)
   t40 = (v6002 >> (zext<64>(extract<7:0>(v5993)) & 0x3f))
   t41 = (v6009 ^ v5987)
   t42 = (v6016 * v5976)
   t43 = (v6023 ^ v5908)
   t44 = concat(0x0, ((v6056 == 1) ? 0x1 : 0x0))
   t45 = (v6062 ^ v6060)
   t46 = (v6066 * v6060)
   t47 = (v6077 >> 0x3c)
   t48 = (v6086 >> 0x20)
   t49 = (v6088 >> (zext<64>(extract<7:0>(v6079)) & 0x3f))
   t50 = (v6095 ^ v6073)
   t51 = (v6102 * v6060)
   t52 = (v6109 ^ v5908)
   t53 = concat(0x0, ((v6128 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v6134)
   t55 = (v6146 ^ v6144)
   t56 = (v6148 * v6144)
   t57 = (v6159 >> 0x3c)
   t58 = (v6168 >> 0x20)
   t59 = (v6170 >> (zext<64>(extract<7:0>(v6161)) & 0x3f))
   t60 = (v6177 ^ v6155)
   t61 = (v6202 * v6144)
   t62 = (v6209 ^ v5908)
   t63 = (v6231 - v5840)
   t64 = (v6260 + v6252)
   t65 = (v6434 ^ v6430)
   t66 = (v6436 * v6430)
   t67 = (v6447 >> 0x3c)
   t68 = (v6456 >> 0x20)
   t69 = (v6458 >> (zext<64>(extract<7:0>(v6449)) & 0x3f))
   t70 = (v6465 ^ v6443)
   t71 = (v6481 ^ v6479)
   t72 = (v6483 * v6479)
   t73 = (v6494 >> 0x3c)
   t74 = (v6503 >> 0x20)
   t75 = (v6505 >> (zext<64>(extract<7:0>(v6496)) & 0x3f))
   t76 = (v6472 * v6430)
   t77 = (v6512 ^ v6490)
   t78 = (v6523 * v6479)
   t79 = (v6519 ^ v6530)
   t80 = (v6543 ^ v6541)
   t81 = (v6545 * v6541)
   t82 = (v6556 >> 0x3c)
   t83 = (v6565 >> 0x20)
   t84 = (v6567 >> (zext<64>(extract<7:0>(v6558)) & 0x3f))
   t85 = (v6581 ^ v6534)
   t86 = (v6574 ^ v6552)
   t87 = (v6590 * v6541)
   t88 = (v6597 ^ v6530)
   t89 = (v6608 ^ v6601)
   t90 = (v6610 | v6583)
   t91 = concat(extract<63:8>(v6534), ((v6666 == 1) ? 0x1 : 0x0))
   t92 = concat(extract<63:8>(v6534), 0x0)
   t93 = (v6679 ^ v6677)
   t94 = (v6681 * v6677)
   t95 = (v6692 >> 0x3c)
   t96 = (v6701 >> 0x20)
   t97 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
   t98 = (v6710 ^ v6688)
   t99 = (v6717 * v6677)
  t100 = (v6724 ^ v6530)
  t101 = concat(0x0, ((v6750 == 1) ? 0x1 : 0x0))
  t102 = (v6432 ^ v6754)
  t103 = (v6756 * v6754)
  t104 = (v6767 >> 0x3c)
  t105 = (v6776 >> 0x20)
  t106 = (v6778 >> (zext<64>(extract<7:0>(v6769)) & 0x3f))
  t107 = (v6785 ^ v6763)
  t108 = (v6801 * v6754)
  t109 = (v6808 ^ v6530)
  t110 = (v6819 - v5840)
  t111 = (v6861 + v6853)
  t112 = (v6920 - v6913)
  t113 = (v6930 + v6922)
  t114 = (v7040 + v7034)
  t115 = zext<?>(v7075)
  t116 = zext<?>(v7089)
  t117 = zext<?>(v7098)
  t118 = zext<?>(v7146)
  t119 = zext<?>(v7178)
  t120 = zext<?>(v7186)
  t121 = (v7194 * v7187)
  t122 = (v7266 - v7242)
  t123 = (v7286 + v7276)
  t124 = (v6812 - v7242)
  t125 = (v7405 + v7397)
  t126 = (v7196 - v7417)
  t127 = -(v7686)
  t128 = (v7721 * v7417)
  t129 = (v7745 - v7731)
  t130 = (v7765 + v7763)
  t131 = -(v7731)
  t132 = (v7844 - v7846)
  t133 = -(v7897)
  t134 = (v7881 - v7913)
  t135 = (v7950 - v7913)
  t136 = -(v12410)
  t137 = -(v12611)
  t138 = (v12974 & v12976)
  t139 = (v12978 * 0x2)
  t140 = (v12972 + v12976)
  t141 = (v12996 - v12994)
  t142 = (v12976 >> 0x23)
  t143 = zext<?>(v13026)
  t144 = (v12998 & v13056)
  t145 = (v13017 >> 0x24)
  t146 = zext<?>(v13096)
  t147 = (v13000 & v13056)
  t148 = zext<?>(v13120)
  t149 = (v13121 << 0x24)
  t150 = (v13129 + v13105)
  t151 = (v13263 - v13256)
  t152 = (v13265 + v13273)
  t153 = (v13341 + v13265)
  t154 = -(v13516)
  t155 = (v13760 - v13758)
  t156 = (v18450 ^ v18446)
  t157 = (v18452 * v18446)
  t158 = (v18463 >> 0x3c)
  t159 = (v18472 >> 0x20)
  t160 = (v18474 >> (zext<64>(extract<7:0>(v18465)) & 0x3f))
  t161 = (v18490 ^ v18488)
  t162 = (v18494 * v18488)
  t163 = (v18505 >> 0x3c)
  t164 = (v18514 >> 0x20)
  t165 = (v18516 >> (zext<64>(extract<7:0>(v18507)) & 0x3f))
  t166 = (v18481 ^ v18459)
  t167 = (v18530 * v18446)
  t168 = (v18523 ^ v18501)
  t169 = (v18541 * v18488)
  t170 = (v18537 ^ v18548)
  t171 = (v18559 ^ v18552)
  t172 = (v18570 ^ v18568)
  t173 = (v18572 * v18568)
  t174 = (v18583 >> 0x3c)
  t175 = (v18592 >> 0x20)
  t176 = (v18594 >> (zext<64>(extract<7:0>(v18585)) & 0x3f))
  t177 = (v18601 ^ v18579)
  t178 = (v18608 * v18568)
  t179 = (v18615 ^ v18548)
  t180 = (v18626 ^ v18619)
  t181 = (v18637 ^ v18635)
  t182 = (v18641 * v18635)
  t183 = (v18652 >> 0x3c)
  t184 = (v18661 >> 0x20)
  t185 = (v18663 >> (zext<64>(extract<7:0>(v18654)) & 0x3f))
  t186 = (v18628 | v18561)
  t187 = (v18670 ^ v18648)
  t188 = (v18684 * v18635)
  t189 = (v18691 ^ v18548)
  t190 = (v18702 ^ v18695)
  t191 = (v18704 | v18677)
  t192 = concat(0x0, ((v18761 == 1) ? 0x1 : 0x0))
  t193 = (v18767 ^ v18765)
  t194 = (v18769 * v18765)
  t195 = (v18780 >> 0x3c)
  t196 = (v18789 >> 0x20)
  t197 = (v18791 >> (zext<64>(extract<7:0>(v18782)) & 0x3f))
  t198 = (v18798 ^ v18776)
  t199 = (v18805 * v18765)
  t200 = (v18812 ^ v18548)
  t201 = (v18900 + v18844)
  t202 = zext<?>(v18972)
  t203 = (v18902 * v18973)
  t204 = (v18997 + v18999)
  t205 = (v19327 - v18991)
  t206 = (v19343 + v19335)
  t207 = (v19664 - v19375)
  t208 = (v19367 + v19676)
  t209 = (v19676 + v19375)
  t210 = (v19734 - v19726)
  t211 = (v19744 + v19693)
  t212 = (v19882 * v19884)
  t213 = (v19890 * v19886)
  t214 = (v19896 * v19886)
  t215 = (v19892 + v19884)
  t216 = (v19938 - v19884)
  t217 = (v19940 + v19898)
  t218 = (v19994 + v19971)
  t219 = (v20028 * v20030)
  t220 = (v20036 * v20032)
  t221 = (v20042 * v20032)
  t222 = (v20038 + v20030)
  t223 = (v19922 - v20030)
  t224 = (v20056 + v20044)
  t225 = (v20092 + v20076)
  t226 = (v20238 * v18973)
  t227 = (v20250 - v20246)
  t228 = (v20246 + v20220)
  t229 = -(v20266)
  t230 = (v20320 + v20328)
  t231 = (v20498 | v20218)
  t232 = (v20515 * v20500)
  t233 = (v20523 - v20519)
  t234 = (v20539 + v20531)
  t235 = (v20517 - v20519)
  t236 = (v20551 + v20519)
  t237 = (v20587 + v20597)
  t238 = (v20652 - v20654)
  t239 = (v20664 + v20654)
  t240 = (v20867 * v20875)
  t241 = (v20851 - v20877)
  t242 = (v20843 - v20877)
  t243 = (v20859 + v20877)
  t244 = (v20927 + v20919)
  t245 = (v20929 + v20939)
  t246 = (v20500 | v20937)
  t247 = (v21104 | v21090)
  t248 = (v21284 * v20875)
  t249 = (v21274 - v21294)
  t250 = (v21306 + v21298)
  t251 = (v21298 - v21318)
  t252 = (v21330 + v21322)
  t253 = (v21294 + v21266)
  t254 = (v21340 + v21318)
  t255 = (v21356 + v21348)
  t256 = (v21358 + v21368)
  t257 = (v21393 + v18816)
  t258 = (v21401 * v21292)
  t259 = (v21417 + v21425)
  t260 = (v21515 * v21292)
  t261 = -(v21523)
  t262 = (v21535 + v21527)
  t263 = (v21557 + v21549)
  t264 = (v21549 - v21567)
  t265 = (v21571 + v21485)
  t266 = (v21607 + v21523)
  t267 = (v21623 + v21567)
  t268 = (v21631 + v21587)
  t269 = (v21647 + v21639)
  t270 = (v21649 + v19761)
  t271 = (v21717 ^ v21715)
  t272 = zext<?>(v21726)
  t273 = (v21731 ^ v21729)
  t274 = (v21735 * v21729)
  t275 = (v21746 >> 0x3c)
  t276 = (v21755 >> 0x20)
  t277 = (v21757 >> (zext<64>(extract<7:0>(v21748)) & 0x3f))
  t278 = (v21764 ^ v21742)
  t279 = (v21773 * v21729)
  t280 = (v21788 ^ v21786)
  t281 = (v21790 * v21786)
  t282 = (v21801 >> 0x3c)
  t283 = (v21810 >> 0x20)
  t284 = (v21812 >> (zext<64>(extract<7:0>(v21803)) & 0x3f))
  t285 = (v21819 ^ v21797)
  t286 = (v21826 * v21786)
  t287 = (v21833 ^ v21784)
  t288 = (v21846 ^ v21837)
  t289 = (v21857 ^ v21855)
  t290 = (v21872 * v21855)
  t291 = (v21883 >> 0x3c)
  t292 = (v21892 >> 0x20)
  t293 = (v21894 >> (zext<64>(extract<7:0>(v21885)) & 0x3f))
  t294 = (v21901 ^ v21879)
  t295 = (v21925 - v21719)
  t296 = (v21918 * v21855)
  t297 = (v21935 ^ v21844)
  t298 = (v21957 ^ v21939)
  t299 = (v21959 | v21848)
  t300 = concat(0x0, ((v21978 == 1) ? 0x1 : 0x0))
  t301 = (v21995 ^ v21993)
  t302 = (v21997 * v21993)
  t303 = (v22008 >> 0x3c)
  t304 = (v22017 >> 0x20)
  t305 = (v22019 >> (zext<64>(extract<7:0>(v22010)) & 0x3f))
  t306 = (v22026 ^ v22004)
  t307 = (v22033 * v21993)
  t308 = (v22040 ^ v21844)
  t309 = (v22051 ^ v22044)
  t310 = concat(0x0, ((v22058 == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v22075)
  t312 = (v21927 + v21910)
  t313 = (v22083 * v22076)
  t314 = concat(0x0, (((~(v22113) & ~(v22117)) == 1) ? 0x1 : 0x0))
  t315 = concat(0x0, (((~(v22132) & ~(v22136)) == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((v22153 == 1) ? 0x1 : 0x0))
  t317 = zext<?>(v22172)
  t318 = concat(extract<63:8>(v22173), (((v22153 == 1) ? 0x1 : 0x0) | (((~(v22113) & ~(v22117)) == 1) ? 0x1 : 0x0)))
  t319 = (v21927 + v22182)
  t320 = (v22184 - v21700)
  t321 = (v22192 - v22085)
  t322 = zext<?>(v22209)
  t323 = (v22200 * v22210)
  t324 = (v21719 + v21700)
  t325 = (v22216 + v22085)
  t326 = (v22235 + v22212)
  t327 = (v22251 ^ v22109)
  t328 = concat(0x0, (((~(v22271) & ~(v22275)) == 1) ? 0x1 : 0x0))
  t329 = (v22435 ^ v22109)
  t330 = (v22437 - v22253)
  t331 = (v22452 + v22444)
  t332 = (v22462 ^ v22109)
  t333 = (v21910 - v22464)
  t334 = (v22479 + v22471)
  t335 = (v22454 * v22277)
  t336 = (v22489 + v22253)
  t337 = (v22501 - v22493)
  t338 = (v22503 - v22342)
  t339 = (v22511 + v22464)
  t340 = (v22527 + v22519)
  t341 = (v22481 * v22076)
  t342 = (v22529 + v22537)
  t343 = (v22541 * v22140)
  t344 = (v22574 - v22493)
  t345 = (v22587 - v22560)
  t346 = (v22603 + v22595)
  t347 = (v22493 + v22342)
  t348 = (v22613 + v22560)
  t349 = (v22605 * v22119)
  t350 = (v22621 + v22629)
  t351 = (v22641 ^ v22109)
  t352 = (v22650 ^ v22109)
  t353 = (v22652 - v22643)
  t354 = (v22678 + v22670)
  t355 = (v22680 * v22277)
  t356 = (v22383 - v22643)
  t357 = (v22705 - v22701)
  t358 = (v22721 + v22713)
  t359 = (v22701 + v22643)
  t360 = (v22739 + v22731)
  t361 = (v22723 * v22140)
  t362 = (v22741 + v22749)
  t363 = (v22774 ^ v22109)
  t364 = (v22789 + v22776)
  t365 = (v22805 + v22797)
  t366 = (v22807 * v22119)
  t367 = concat(v20105, v20106, v20107, v20108, v22429, v22430, v22431, v22432)
  t368 = (v22821 * v22316)
  t369 = (v22829 & v22827)
  t370 = (v22819 + v22823)
  t371 = (v22838 & v22827)
  t372 = (v22847 + 0xc)
  t373 = (v22819 >> 0x22)
  t374 = (v22864 >> 0x22)
  t375 = zext<?>(v22873)
  t376 = concat(0x0, (((~(v22891) & ~(v22895)) == 1) ? 0x1 : 0x0))
  t377 = (v22849 & v22827)
  t378 = zext<?>(v22914)
  t379 = (v22915 << 0x22)
  t380 = (v22899 - v22787)
  t381 = (v22930 + v22923)
  t382 = (v22946 ^ v22109)
  t383 = (v22566 - v22948)
  t384 = (v22963 + v22955)
  t385 = (v22965 * v22688)
  t386 = (v22977 ^ v22109)
  t387 = (v22979 - v22948)
  t388 = (v22988 - v22973)
  t389 = (v23004 + v22996)
  t390 = (v22948 + v22785)
  t391 = (v23014 + v22973)
  t392 = (v23006 * v22119)
  t393 = (v23033 + v23041)
  t394 = (v22938 * v22119)
  t395 = concat(extract<63:8>(v22973), v22432)
  t396 = (v23076 >> 0x22)
  t397 = zext<?>(v23085)
  t398 = (v23074 + v22823)
  t399 = (v23105 & v23107)
  t400 = concat(0x0, (((~(v23125) & ~(v23129)) == 1) ? 0x1 : 0x0))
  t401 = (v23133 + 0xc)
  t402 = (v23135 & v23107)
  t403 = zext<?>(v23158)
  t404 = (v23159 << 0x22)
  t405 = (v23143 - v22787)
  t406 = (v23174 + v23167)
  t407 = (v23192 * v21702)
  t408 = zext<?>(v23222)
  t409 = concat(extract<63:8>(v23223), (extract<7:0>(v23209) ^ 0x1))
  t410 = zext<?>(v23232)
  t411 = concat(extract<63:8>(v23233), (v22432 & extract<7:0>(v23194)))
  t412 = zext<?>(v23242)
  t413 = zext<?>(v23245)
  t414 = concat(extract<63:8>(v23243), ((extract<7:0>(v23209) ^ 0x1) & 0x1))
  t415 = zext<?>(v23259)
  t416 = concat(extract<63:8>(v23243), (((extract<7:0>(v23209) ^ 0x1) & 0x1) | extract<7:0>((v23235 + v23235))))
  t417 = zext<?>(v23269)
  t418 = concat(extract<63:8>(v23270), (extract<7:0>((v23070 + v23194)) - (((extract<7:0>(v23209) ^ 0x1) & 0x1) | extract<7:0>((v23235 + v23235)))))
  t419 = (v23190 * v23057)
  t420 = zext<?>(v23297)
  t421 = concat(extract<63:8>(v23298), (extract<7:0>(v23194) & 0x1f))
  t422 = concat(extract<63:8>(v23272), (extract<7:0>((v23070 + v23194)) & 0x1f))
  t423 = concat(extract<63:8>(v22973), (v22432 >> 0x5))
  t424 = zext<?>(v23321)
  t425 = concat(extract<63:8>(v23322), (extract<7:0>(v23194) >> 0x5))
  t426 = concat(extract<63:8>(v23233), ((v22432 & extract<7:0>(v23194)) >> 0x4))
  t427 = concat(extract<63:8>(v23322), (((extract<7:0>(v23194) >> 0x5) + (v22432 >> 0x5)) + zext<?>(v23340)))
  t428 = concat(extract<63:8>(v23270), ((extract<7:0>((v23070 + v23194)) - (((extract<7:0>(v23209) ^ 0x1) & 0x1) | extract<7:0>((v23235 + v23235)))) & 0x1f))
  t429 = concat(extract<63:8>(v23322), ((((extract<7:0>(v23194) >> 0x5) + (v22432 >> 0x5)) + zext<?>(v23340)) - (((v22432 & extract<7:0>(v23194)) >> 0x4) + zext<?>(v23363))))
  t430 = (v23379 ^ v23377)
  t431 = (v23381 * v23377)
  t432 = (v23392 >> 0x3c)
  t433 = (v23401 >> 0x20)
  t434 = (v23403 >> (zext<64>(extract<7:0>(v23394)) & 0x3f))
  t435 = concat(extract<63:8>(v23322), (((((extract<7:0>(v23194) >> 0x5) + (v22432 >> 0x5)) + zext<?>(v23340)) - (((v22432 & extract<7:0>(v23194)) >> 0x4) + zext<?>(v23363))) << 0x5))
  t436 = concat(extract<63:8>(v23322), ((((((extract<7:0>(v23194) >> 0x5) + (v22432 >> 0x5)) + zext<?>(v23340)) - (((v22432 & extract<7:0>(v23194)) >> 0x4) + zext<?>(v23363))) << 0x5) | ((extract<7:0>((v23070 + v23194)) - (((extract<7:0>(v23209) ^ 0x1) & 0x1) | extract<7:0>((v23235 + v23235)))) & 0x1f)))
  t437 = (v23410 ^ v23388)
  t438 = (v23431 * v23377)
  t439 = (v23444 ^ v23442)
  t440 = (v23446 * v23442)
  t441 = (v23457 >> 0x3c)
  t442 = (v23466 >> 0x20)
  t443 = (v23468 >> (zext<64>(extract<7:0>(v23459)) & 0x3f))
  t444 = (v23475 ^ v23453)
  t445 = (v23482 * v23442)
  t446 = (v23489 ^ v23438)
  t447 = (v23502 ^ v23500)
  t448 = (v23504 * v23500)
  t449 = (v23515 >> 0x3c)
  t450 = (v23524 >> 0x20)
  t451 = (v23526 >> (zext<64>(extract<7:0>(v23517)) & 0x3f))
  t452 = (v23540 ^ v23493)
  t453 = (v23533 ^ v23511)
  t454 = (v23549 * v23500)
  t455 = (v23556 ^ v23438)
  t456 = (v23567 ^ v23560)
  t457 = (v23569 | v23542)
  t458 = (v23585 ^ v23583)
  t459 = (v23587 * v23583)
  t460 = (v23598 >> 0x3c)
  t461 = (v23607 >> 0x20)
  t462 = (v23609 >> (zext<64>(extract<7:0>(v23600)) & 0x3f))
  t463 = (v23616 ^ v23594)
  t464 = (v23623 * v23583)
  t465 = (v23630 ^ v23438)
  t466 = (v23641 ^ v23634)
  t467 = (v23650 ^ v22986)
  t468 = (v23669 - v23652)
  t469 = (v23671 + v23679)
  t470 = (v23643 | v23576)
  t471 = concat(extract<63:8>(v23576), ((v23705 == 0) ? 0x1 : 0x0))
  t472 = (v23709 >> 0x34)
  t473 = (v23718 >> 0x1a)
  t474 = zext<?>(v23727)
  t475 = zext<?>(v23730)
  t476 = zext<?>(v23741)
  t477 = zext<?>(v23751)
  t478 = zext<?>(v23760)
  t479 = concat(0x0, ((v23780 == 0) ? 0x1 : 0x0))
  t480 = zext<?>(v23784)
  t481 = zext<?>(v23795)
  t482 = zext<?>(v23804)
  t483 = zext<?>(v23820)
  t484 = zext<?>(v23829)
  t485 = zext<?>(v23838)
  t486 = concat(0x0, ((v23865 == 0) ? 0x1 : 0x0))
  t487 = concat(0x0, ((v23865 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v23871)
  t489 = extract<63:56>(v2059)
  t490 = extract<55:48>(v2059)
  t491 = extract<47:40>(v2059)
  t492 = extract<39:32>(v2059)
  t493 = extract<31:24>(v2059)
  t494 = extract<23:16>(v2059)
  t495 = extract<15:8>(v2059)
  t496 = extract<63:56>(v2050)
  t497 = extract<55:48>(v2050)
  t498 = extract<47:40>(v2050)
  t499 = extract<39:32>(v2050)
  t500 = extract<31:24>(v2050)
  t501 = extract<23:16>(v2050)
  t502 = extract<15:8>(v2050)
  t503 = extract<63:56>(v2056)
  t504 = extract<55:48>(v2056)
  t505 = extract<47:40>(v2056)
  t506 = extract<39:32>(v2056)
  t507 = extract<31:24>(v2056)
  t508 = extract<23:16>(v2056)
  t509 = extract<15:8>(v2056)
  t510 = extract<63:56>(v2048)
  t511 = extract<55:48>(v2048)
  t512 = extract<47:40>(v2048)
  t513 = extract<39:32>(v2048)
  t514 = extract<31:24>(v2048)
  t515 = extract<23:16>(v2048)
  t516 = extract<15:8>(v2048)
  t517 = extract<63:56>(v2049)
  t518 = extract<55:48>(v2049)
  t519 = extract<47:40>(v2049)
  t520 = extract<39:32>(v2049)
  t521 = extract<31:24>(v2049)
  t522 = extract<23:16>(v2049)
  t523 = extract<15:8>(v2049)
  t524 = extract<63:56>(v2055)
  t525 = extract<55:48>(v2055)
  t526 = extract<47:40>(v2055)
  t527 = extract<39:32>(v2055)
  t528 = extract<31:24>(v2055)
  t529 = extract<23:16>(v2055)
  t530 = extract<15:8>(v2055)
  t531 = extract<63:56>(v2054)
  t532 = extract<55:48>(v2054)
  t533 = extract<47:40>(v2054)
  t534 = extract<39:32>(v2054)
  t535 = extract<31:24>(v2054)
  t536 = extract<23:16>(v2054)
  t537 = extract<15:8>(v2054)
  t538 = extract<63:56>(v2051)
  t539 = extract<55:48>(v2051)
  t540 = extract<47:40>(v2051)
  t541 = extract<39:32>(v2051)
  t542 = extract<31:24>(v2051)
  t543 = extract<23:16>(v2051)
  t544 = extract<15:8>(v2051)
  t545 = extract<63:56>(v2247)
  t546 = extract<55:48>(v2247)
  t547 = extract<47:40>(v2247)
  t548 = extract<39:32>(v2247)
  t549 = extract<31:24>(v2247)
  t550 = extract<23:16>(v2247)
  t551 = extract<15:8>(v2247)
  t552 = extract<63:56>(v2058)
  t553 = extract<55:48>(v2058)
  t554 = extract<47:40>(v2058)
  t555 = extract<39:32>(v2058)
  t556 = extract<31:24>(v2058)
  t557 = extract<23:16>(v2058)
  t558 = extract<15:8>(v2058)
  t559 = extract<63:56>(v2053)
  t560 = extract<55:48>(v2053)
  t561 = extract<47:40>(v2053)
  t562 = extract<39:32>(v2053)
  t563 = extract<31:24>(v2053)
  t564 = extract<23:16>(v2053)
  t565 = extract<15:8>(v2053)
  t566 = extract<63:56>(v2057)
  t567 = extract<55:48>(v2057)
  t568 = extract<47:40>(v2057)
  t569 = extract<39:32>(v2057)
  t570 = extract<31:24>(v2057)
  t571 = extract<23:16>(v2057)
  t572 = extract<15:8>(v2057)
  t573 = extract<63:56>(v2818)
  t574 = extract<55:48>(v2818)
  t575 = extract<47:40>(v2818)
  t576 = extract<39:32>(v2818)
  t577 = extract<31:24>(v2818)
  t578 = extract<23:16>(v2818)
  t579 = extract<15:8>(v2818)
  t580 = extract<63:56>(v2856)
  t581 = extract<55:48>(v2856)
  t582 = extract<47:40>(v2856)
  t583 = extract<39:32>(v2856)
  t584 = extract<31:24>(v2856)
  t585 = extract<23:16>(v2856)
  t586 = extract<15:8>(v2856)
  t587 = extract<63:56>(v3076)
  t588 = extract<55:48>(v3076)
  t589 = extract<47:40>(v3076)
  t590 = extract<39:32>(v3076)
  t591 = extract<31:24>(v3076)
  t592 = extract<23:16>(v3076)
  t593 = extract<15:8>(v3076)
  t594 = extract<63:56>(v3089)
  t595 = extract<55:48>(v3089)
  t596 = extract<47:40>(v3089)
  t597 = extract<39:32>(v3089)
  t598 = extract<31:24>(v3089)
  t599 = extract<23:16>(v3089)
  t600 = extract<15:8>(v3089)
  t601 = extract<63:56>(v3102)
  t602 = extract<55:48>(v3102)
  t603 = extract<47:40>(v3102)
  t604 = extract<39:32>(v3102)
  t605 = extract<31:24>(v3102)
  t606 = extract<23:16>(v3102)
  t607 = extract<15:8>(v3102)
  t608 = extract<63:56>(v3115)
  t609 = extract<55:48>(v3115)
  t610 = extract<47:40>(v3115)
  t611 = extract<39:32>(v3115)
  t612 = extract<31:24>(v3115)
  t613 = extract<23:16>(v3115)
  t614 = extract<15:8>(v3115)
  t615 = (extract<31:0>(v3102) * 0x58b3451f)
  t616 = (v3762 & 0x3fff)
  t617 = extract<63:56>(v3763)
  t618 = extract<55:48>(v3763)
  t619 = extract<47:40>(v3763)
  t620 = extract<39:32>(v3763)
  t621 = extract<31:24>(v3762)
  t622 = extract<23:16>(v3762)
  t623 = extract<15:8>(v3762)
  t624 = (v3762 >> 0xe)
  t625 = (v3865 & 0x3fff)
  t626 = (0x3fff & v3865)
  t627 = (v3865 << 0xe)
  t628 = (v3970 | v3833)
  t629 = (v3762 >> 0x1c)
  t630 = extract<7:0>(v3995)
  t631 = zext<?>(v4132)
  t632 = (v4133 << 0x1c)
  t633 = (v3978 & 0xfffffff)
  t634 = (v4144 | v4136)
  t635 = extract<31:24>(v4152)
  t636 = extract<23:16>(v4152)
  t637 = extract<15:8>(v4152)
  t638 = extract<63:56>(v5018)
  t639 = extract<55:48>(v5018)
  t640 = extract<47:40>(v5018)
  t641 = extract<39:32>(v5018)
  t642 = extract<31:24>(v5018)
  t643 = extract<23:16>(v5018)
  t644 = extract<15:8>(v5018)
  t645 = (v5950 - v5957)
  t646 = (v6034 - v6041)
  t647 = (v6113 - v6120)
  t648 = (extract<31:0>(v6132) & extract<31:0>(v6058))
  t649 = extract<63:56>(v6213)
  t650 = extract<55:48>(v6213)
  t651 = extract<47:40>(v6213)
  t652 = extract<39:32>(v6213)
  t653 = extract<31:24>(v6213)
  t654 = extract<23:16>(v6213)
  t655 = extract<15:8>(v6213)
  t656 = (v6728 - v6735)
  t657 = (0xf3b205d7 * v3762)
  t658 = (0x3ec1d42f + v7075)
  t659 = (v7089 + 0xd5760cae)
  t660 = (v7098 << 0x7)
  t661 = extract<63:56>(v7048)
  t662 = extract<55:48>(v7048)
  t663 = extract<47:40>(v7048)
  t664 = extract<39:32>(v7048)
  t665 = extract<31:24>(v7048)
  t666 = extract<23:16>(v7048)
  t667 = extract<15:8>(v7048)
  t668 = (v7098 >> 0x1f)
  t669 = (v7178 | v7146)
  t670 = extract<63:56>(v7700)
  t671 = extract<55:48>(v7700)
  t672 = extract<47:40>(v7700)
  t673 = extract<39:32>(v7700)
  t674 = extract<31:24>(v7700)
  t675 = extract<23:16>(v7700)
  t676 = extract<15:8>(v7700)
  t677 = extract<63:56>(v7825)
  t678 = extract<55:48>(v7825)
  t679 = extract<47:40>(v7825)
  t680 = extract<39:32>(v7825)
  t681 = extract<31:24>(v7825)
  t682 = extract<23:16>(v7825)
  t683 = extract<15:8>(v7825)
  t684 = extract<63:56>(v7860)
  t685 = extract<55:48>(v7860)
  t686 = extract<47:40>(v7860)
  t687 = extract<39:32>(v7860)
  t688 = extract<31:24>(v7860)
  t689 = extract<23:16>(v7860)
  t690 = extract<15:8>(v7860)
  t691 = extract<63:56>(v7988)
  t692 = extract<55:48>(v7988)
  t693 = extract<47:40>(v7988)
  t694 = extract<39:32>(v7988)
  t695 = extract<31:24>(v7988)
  t696 = extract<23:16>(v7988)
  t697 = extract<15:8>(v7988)
  t698 = extract<63:56>(v8310)
  t699 = extract<55:48>(v8310)
  t700 = extract<47:40>(v8310)
  t701 = extract<39:32>(v8310)
  t702 = extract<31:24>(v8310)
  t703 = extract<23:16>(v8310)
  t704 = extract<15:8>(v8310)
  t705 = extract<63:56>(v8350)
  t706 = extract<55:48>(v8350)
  t707 = extract<47:40>(v8350)
  t708 = extract<39:32>(v8350)
  t709 = extract<31:24>(v8350)
  t710 = extract<23:16>(v8350)
  t711 = extract<15:8>(v8350)
  t712 = extract<63:56>(v8363)
  t713 = extract<55:48>(v8363)
  t714 = extract<47:40>(v8363)
  t715 = extract<39:32>(v8363)
  t716 = extract<31:24>(v8363)
  t717 = extract<23:16>(v8363)
  t718 = extract<15:8>(v8363)
  t719 = extract<63:56>(v8380)
  t720 = extract<55:48>(v8380)
  t721 = extract<47:40>(v8380)
  t722 = extract<39:32>(v8380)
  t723 = extract<31:24>(v8380)
  t724 = extract<23:16>(v8380)
  t725 = extract<15:8>(v8380)
  t726 = extract<63:56>(v8455)
  t727 = extract<55:48>(v8455)
  t728 = extract<47:40>(v8455)
  t729 = extract<39:32>(v8455)
  t730 = extract<31:24>(v8455)
  t731 = extract<23:16>(v8455)
  t732 = extract<15:8>(v8455)
  t733 = extract<63:56>(v8472)
  t734 = extract<55:48>(v8472)
  t735 = extract<47:40>(v8472)
  t736 = extract<39:32>(v8472)
  t737 = extract<31:24>(v8472)
  t738 = extract<23:16>(v8472)
  t739 = extract<15:8>(v8472)
  t740 = extract<63:56>(v8485)
  t741 = extract<55:48>(v8485)
  t742 = extract<47:40>(v8485)
  t743 = extract<39:32>(v8485)
  t744 = extract<31:24>(v8485)
  t745 = extract<23:16>(v8485)
  t746 = extract<15:8>(v8485)
  t747 = extract<63:56>(v8498)
  t748 = extract<55:48>(v8498)
  t749 = extract<47:40>(v8498)
  t750 = extract<39:32>(v8498)
  t751 = extract<31:24>(v8498)
  t752 = extract<23:16>(v8498)
  t753 = extract<15:8>(v8498)
  t754 = extract<63:56>(v8524)
  t755 = extract<55:48>(v8524)
  t756 = extract<47:40>(v8524)
  t757 = extract<39:32>(v8524)
  t758 = extract<31:24>(v8524)
  t759 = extract<23:16>(v8524)
  t760 = extract<15:8>(v8524)
  t761 = extract<63:56>(v12504)
  t762 = extract<55:48>(v12504)
  t763 = extract<47:40>(v12504)
  t764 = extract<39:32>(v12504)
  t765 = extract<31:24>(v12504)
  t766 = extract<23:16>(v12504)
  t767 = extract<15:8>(v12504)
  t768 = extract<63:56>(v12832)
  t769 = extract<55:48>(v12832)
  t770 = extract<47:40>(v12832)
  t771 = extract<39:32>(v12832)
  t772 = extract<31:24>(v12832)
  t773 = extract<23:16>(v12832)
  t774 = extract<15:8>(v12832)
  t775 = (extract<31:0>(v13019) & 0xbda02a4)
  t776 = (v13065 - v13058)
  t777 = ((0x5ed0152 + extract<31:0>(v13072)) + zext<?>(v13090))
  t778 = (v13065 - v13105)
  t779 = (v13096 - (v13026 + zext<?>(v13114)))
  t780 = extract<63:56>(v13774)
  t781 = extract<55:48>(v13774)
  t782 = extract<47:40>(v13774)
  t783 = extract<39:32>(v13774)
  t784 = extract<31:24>(v13774)
  t785 = extract<23:16>(v13774)
  t786 = extract<15:8>(v13774)
  t787 = extract<63:56>(v13973)
  t788 = extract<55:48>(v13973)
  t789 = extract<47:40>(v13973)
  t790 = extract<39:32>(v13973)
  t791 = extract<31:24>(v13973)
  t792 = extract<23:16>(v13973)
  t793 = extract<15:8>(v13973)
  t794 = extract<63:56>(v13986)
  t795 = extract<55:48>(v13986)
  t796 = extract<47:40>(v13986)
  t797 = extract<39:32>(v13986)
  t798 = extract<31:24>(v13986)
  t799 = extract<23:16>(v13986)
  t800 = extract<15:8>(v13986)
  t801 = extract<63:56>(v13624)
  t802 = extract<55:48>(v13624)
  t803 = extract<47:40>(v13624)
  t804 = extract<39:32>(v13624)
  t805 = extract<31:24>(v13624)
  t806 = extract<23:16>(v13624)
  t807 = extract<15:8>(v13624)
  t808 = extract<63:56>(v14058)
  t809 = extract<55:48>(v14058)
  t810 = extract<47:40>(v14058)
  t811 = extract<39:32>(v14058)
  t812 = extract<31:24>(v14058)
  t813 = extract<23:16>(v14058)
  t814 = extract<15:8>(v14058)
  t815 = extract<63:56>(v14973)
  t816 = extract<55:48>(v14973)
  t817 = extract<47:40>(v14973)
  t818 = extract<39:32>(v14973)
  t819 = extract<31:24>(v14973)
  t820 = extract<23:16>(v14973)
  t821 = extract<15:8>(v14973)
  t822 = extract<63:56>(v15002)
  t823 = extract<55:48>(v15002)
  t824 = extract<47:40>(v15002)
  t825 = extract<39:32>(v15002)
  t826 = extract<31:24>(v15002)
  t827 = extract<23:16>(v15002)
  t828 = extract<15:8>(v15002)
  t829 = extract<63:56>(v15066)
  t830 = extract<55:48>(v15066)
  t831 = extract<47:40>(v15066)
  t832 = extract<39:32>(v15066)
  t833 = extract<31:24>(v15066)
  t834 = extract<23:16>(v15066)
  t835 = extract<15:8>(v15066)
  t836 = extract<63:56>(v15105)
  t837 = extract<55:48>(v15105)
  t838 = extract<47:40>(v15105)
  t839 = extract<39:32>(v15105)
  t840 = extract<31:24>(v15105)
  t841 = extract<23:16>(v15105)
  t842 = extract<15:8>(v15105)
  t843 = extract<63:56>(v18816)
  t844 = extract<55:48>(v18816)
  t845 = extract<47:40>(v18816)
  t846 = extract<39:32>(v18816)
  t847 = extract<31:24>(v18816)
  t848 = extract<23:16>(v18816)
  t849 = extract<15:8>(v18816)
  t850 = (extract<31:0>(v18763) & 0x1)
  t851 = extract<63:56>(v18973)
  t852 = extract<55:48>(v18973)
  t853 = extract<47:40>(v18973)
  t854 = extract<39:32>(v18973)
  t855 = extract<31:24>(v18972)
  t856 = extract<23:16>(v18972)
  t857 = extract<15:8>(v18972)
  t858 = extract<63:56>(v19761)
  t859 = extract<55:48>(v19761)
  t860 = extract<47:40>(v19761)
  t861 = extract<39:32>(v19761)
  t862 = extract<31:24>(v19761)
  t863 = extract<23:16>(v19761)
  t864 = extract<15:8>(v19761)
  t865 = extract<63:56>(v20009)
  t866 = extract<55:48>(v20009)
  t867 = extract<47:40>(v20009)
  t868 = extract<39:32>(v20009)
  t869 = extract<31:24>(v20009)
  t870 = extract<23:16>(v20009)
  t871 = extract<15:8>(v20009)
  t872 = extract<63:56>(v20096)
  t873 = extract<55:48>(v20096)
  t874 = extract<47:40>(v20096)
  t875 = extract<39:32>(v20096)
  t876 = extract<31:24>(v20096)
  t877 = extract<23:16>(v20096)
  t878 = extract<15:8>(v20096)
  t879 = extract<63:56>(v20332)
  t880 = extract<55:48>(v20332)
  t881 = extract<47:40>(v20332)
  t882 = extract<39:32>(v20332)
  t883 = extract<31:24>(v20332)
  t884 = extract<23:16>(v20332)
  t885 = extract<15:8>(v20332)
  t886 = extract<63:56>(v20601)
  t887 = extract<55:48>(v20601)
  t888 = extract<47:40>(v20601)
  t889 = extract<39:32>(v20601)
  t890 = extract<31:24>(v20601)
  t891 = extract<23:16>(v20601)
  t892 = extract<15:8>(v20601)
  t893 = extract<63:56>(v21001)
  t894 = extract<55:48>(v21001)
  t895 = extract<47:40>(v21001)
  t896 = extract<39:32>(v21001)
  t897 = extract<31:24>(v21001)
  t898 = extract<23:16>(v21001)
  t899 = extract<15:8>(v21001)
  t900 = extract<63:56>(v21014)
  t901 = extract<55:48>(v21014)
  t902 = extract<47:40>(v21014)
  t903 = extract<39:32>(v21014)
  t904 = extract<31:24>(v21014)
  t905 = extract<23:16>(v21014)
  t906 = extract<15:8>(v21014)
  t907 = extract<63:56>(v21027)
  t908 = extract<55:48>(v21027)
  t909 = extract<47:40>(v21027)
  t910 = extract<39:32>(v21027)
  t911 = extract<31:24>(v21027)
  t912 = extract<23:16>(v21027)
  t913 = extract<15:8>(v21027)
  t914 = extract<63:56>(v21040)
  t915 = extract<55:48>(v21040)
  t916 = extract<47:40>(v21040)
  t917 = extract<39:32>(v21040)
  t918 = extract<31:24>(v21040)
  t919 = extract<23:16>(v21040)
  t920 = extract<15:8>(v21040)
  t921 = extract<63:56>(v21053)
  t922 = extract<55:48>(v21053)
  t923 = extract<47:40>(v21053)
  t924 = extract<39:32>(v21053)
  t925 = extract<31:24>(v21053)
  t926 = extract<23:16>(v21053)
  t927 = extract<15:8>(v21053)
  t928 = extract<63:56>(v20668)
  t929 = extract<55:48>(v20668)
  t930 = extract<47:40>(v20668)
  t931 = extract<39:32>(v20668)
  t932 = extract<31:24>(v20668)
  t933 = extract<23:16>(v20668)
  t934 = extract<15:8>(v20668)
  t935 = extract<63:56>(v20943)
  t936 = extract<55:48>(v20943)
  t937 = extract<47:40>(v20943)
  t938 = extract<39:32>(v20943)
  t939 = extract<31:24>(v20943)
  t940 = extract<23:16>(v20943)
  t941 = extract<15:8>(v20943)
  t942 = extract<63:56>(v21372)
  t943 = extract<55:48>(v21372)
  t944 = extract<47:40>(v21372)
  t945 = extract<39:32>(v21372)
  t946 = extract<31:24>(v21372)
  t947 = extract<23:16>(v21372)
  t948 = extract<15:8>(v21372)
  t949 = extract<63:56>(v21429)
  t950 = extract<55:48>(v21429)
  t951 = extract<47:40>(v21429)
  t952 = extract<39:32>(v21429)
  t953 = extract<31:24>(v21429)
  t954 = extract<23:16>(v21429)
  t955 = extract<15:8>(v21429)
  t956 = extract<63:56>(v21702)
  t957 = extract<55:48>(v21702)
  t958 = extract<47:40>(v21702)
  t959 = extract<39:32>(v21702)
  t960 = extract<31:24>(v21702)
  t961 = extract<23:16>(v21702)
  t962 = extract<15:8>(v21702)
  t963 = extract<31:0>(v21702)
  t964 = extract<63:56>(v21733)
  t965 = extract<55:48>(v21733)
  t966 = extract<47:40>(v21733)
  t967 = extract<39:32>(v21733)
  t968 = extract<63:56>(v21844)
  t969 = extract<55:48>(v21844)
  t970 = extract<47:40>(v21844)
  t971 = extract<39:32>(v21844)
  t972 = extract<31:24>(v21844)
  t973 = extract<23:16>(v21844)
  t974 = extract<15:8>(v21844)
  t975 = extract<63:56>(v21973)
  t976 = extract<55:48>(v21973)
  t977 = extract<47:40>(v21973)
  t978 = extract<39:32>(v21973)
  t979 = extract<31:24>(v21973)
  t980 = extract<23:16>(v21973)
  t981 = extract<15:8>(v21973)
  t982 = extract<63:56>(v22053)
  t983 = extract<55:48>(v22053)
  t984 = extract<47:40>(v22053)
  t985 = extract<39:32>(v22053)
  t986 = extract<31:24>(v22053)
  t987 = extract<23:16>(v22053)
  t988 = extract<15:8>(v22053)
  t989 = (extract<31:0>(v22073) & extract<31:0>(v21991))
  t990 = extract<63:56>(v22076)
  t991 = extract<55:48>(v22076)
  t992 = extract<47:40>(v22076)
  t993 = extract<39:32>(v22076)
  t994 = extract<31:24>(v22075)
  t995 = extract<23:16>(v22075)
  t996 = extract<15:8>(v22075)
  t997 = (v21715 - v22100)
  t998 = (v21715 - v22121)
  t999 = (v22109 - v22142)
  t1000 = extract<31:0>(v22159)
  t1001 = (((v22153 == 1) ? 0x1 : 0x0) | (((~(v22113) & ~(v22117)) == 1) ? 0x1 : 0x0))
  t1002 = zext<?>(v22208)
  t1003 = (v22109 - v22260)
  t1004 = extract<63:56>(v22290)
  t1005 = extract<55:48>(v22290)
  t1006 = extract<47:40>(v22290)
  t1007 = extract<39:32>(v22290)
  t1008 = extract<31:24>(v22290)
  t1009 = extract<23:16>(v22290)
  t1010 = extract<15:8>(v22290)
  t1011 = extract<63:56>(v22303)
  t1012 = extract<55:48>(v22303)
  t1013 = extract<47:40>(v22303)
  t1014 = extract<39:32>(v22303)
  t1015 = extract<31:24>(v22303)
  t1016 = extract<23:16>(v22303)
  t1017 = extract<15:8>(v22303)
  t1018 = extract<63:56>(v22316)
  t1019 = extract<55:48>(v22316)
  t1020 = extract<47:40>(v22316)
  t1021 = extract<39:32>(v22316)
  t1022 = extract<31:24>(v22316)
  t1023 = extract<23:16>(v22316)
  t1024 = extract<15:8>(v22316)
  t1025 = extract<63:56>(v22329)
  t1026 = extract<55:48>(v22329)
  t1027 = extract<47:40>(v22329)
  t1028 = extract<39:32>(v22329)
  t1029 = extract<31:24>(v22329)
  t1030 = extract<23:16>(v22329)
  t1031 = extract<15:8>(v22329)
  t1032 = extract<63:56>(v22344)
  t1033 = extract<55:48>(v22344)
  t1034 = extract<47:40>(v22344)
  t1035 = extract<39:32>(v22344)
  t1036 = extract<31:24>(v22344)
  t1037 = extract<23:16>(v22344)
  t1038 = extract<15:8>(v22344)
  t1039 = extract<63:56>(v22385)
  t1040 = extract<55:48>(v22385)
  t1041 = extract<47:40>(v22385)
  t1042 = extract<39:32>(v22385)
  t1043 = extract<31:24>(v22385)
  t1044 = extract<23:16>(v22385)
  t1045 = extract<15:8>(v22385)
  t1046 = extract<31:24>(v22426)
  t1047 = extract<23:16>(v22426)
  t1048 = extract<15:8>(v22426)
  t1049 = extract<31:0>(v22426)
  t1050 = extract<63:56>(v22652)
  t1051 = extract<55:48>(v22652)
  t1052 = extract<47:40>(v22652)
  t1053 = extract<39:32>(v22652)
  t1054 = extract<31:24>(v22652)
  t1055 = extract<23:16>(v22652)
  t1056 = extract<15:8>(v22652)
  t1057 = extract<63:56>(v22753)
  t1058 = extract<55:48>(v22753)
  t1059 = extract<47:40>(v22753)
  t1060 = extract<39:32>(v22753)
  t1061 = extract<31:24>(v22753)
  t1062 = extract<23:16>(v22753)
  t1063 = extract<15:8>(v22753)
  t1064 = (extract<31:0>(v22857) + extract<31:0>(v22866))
  t1065 = (v22831 - v22840)
  t1066 = (v22899 - 0xc)
  t1067 = ((extract<31:0>(v22897) + v22873) + zext<?>(v22908))
  t1068 = (extract<31:0>(v23078) + extract<31:0>(v22866))
  t1069 = extract<63:56>(v22823)
  t1070 = extract<55:48>(v22823)
  t1071 = extract<47:40>(v22823)
  t1072 = extract<39:32>(v22823)
  t1073 = extract<31:24>(v22823)
  t1074 = extract<23:16>(v22823)
  t1075 = extract<15:8>(v22823)
  t1076 = (v22831 - v23109)
  t1077 = (v23143 - 0xc)
  t1078 = ((extract<31:0>(v23131) + v23085) + zext<?>(v23152))
  t1079 = extract<63:56>(v23194)
  t1080 = extract<55:48>(v23194)
  t1081 = extract<47:40>(v23194)
  t1082 = extract<39:32>(v23194)
  t1083 = extract<31:24>(v23194)
  t1084 = extract<23:16>(v23194)
  t1085 = extract<15:8>(v23194)
  t1086 = extract<63:56>(v22986)
  t1087 = extract<55:48>(v22986)
  t1088 = extract<47:40>(v22986)
  t1089 = extract<39:32>(v22986)
  t1090 = extract<31:24>(v22986)
  t1091 = extract<23:16>(v22986)
  t1092 = extract<15:8>(v22986)
  t1093 = extract<31:0>(v23209)
  t1094 = extract<31:0>(v23070)
  t1095 = extract<31:0>(v23225)
  t1096 = (extract<7:0>(v23209) ^ 0x1)
  t1097 = extract<31:0>((v23235 + v23235))
  t1098 = extract<31:0>((v23070 + v23194))
  t1099 = extract<63:56>(v23282)
  t1100 = extract<55:48>(v23282)
  t1101 = extract<47:40>(v23282)
  t1102 = extract<39:32>(v23282)
  t1103 = extract<31:24>(v23282)
  t1104 = extract<23:16>(v23282)
  t1105 = extract<15:8>(v23282)
  t1106 = extract<31:0>(v23194)
  t1107 = ((extract<7:0>((v23070 + v23194)) & 0x1f) - (extract<7:0>(v23194) & 0x1f))
  t1108 = ((extract<7:0>((v23070 + v23194)) & 0x1f) - ((extract<7:0>((v23070 + v23194)) - (((extract<7:0>(v23209) ^ 0x1) & 0x1) | extract<7:0>((v23235 + v23235)))) & 0x1f))
  t1109 = extract<63:56>(v23681)
  t1110 = extract<55:48>(v23681)
  t1111 = extract<47:40>(v23681)
  t1112 = extract<39:32>(v23681)
  t1113 = extract<31:24>(v23681)
  t1114 = extract<23:16>(v23681)
  t1115 = extract<15:8>(v23681)
  t1116 = extract<31:0>(v23074)
  t1117 = -(v23727)
  t1118 = (v23730 & 0x3ffffff)
  t1119 = (0x8 - extract<31:0>(v23074))
  t1120 = (v23751 & 0x3ffffff)
  t1121 = (extract<31:0>(v23720) + extract<31:0>(v23782))
  t1122 = -(v23784)
  t1123 = (v23795 & 0x3ffffff)
  t1124 = (v23760 - v23741)
  t1125 = (v23784 - zext<?>(v23814))
  t1126 = -(v23820)
  t1127 = (v23829 & 0x3ffffff)
  t1128 = (extract<31:0>(v23869) & extract<31:0>(v23782))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x180a03761: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180803795: mov rbp, rsp
    rbp = v2770;

    // 0x18080379f: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1808037ab: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x1808037b7: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2247;

    // 0x1808037c6: mov rcx, qword ptr [r12 + 0x198]
    rcx = v2731;

    // 0x1808037e0: mov rsi, rdx
    rsi = v2850;

    // 0x1808037ed: imul rdx, rdi
    rdx = t1;

    // 0x1808037ff: sub rdx, r11
    rdx = t2;

    // 0x180803806: mov rbx, rsi
    rbx = v2852;

    // 0x18080383e: mov r9, rdi
    r9 = v2938;

    // 0x18080387c: sub rax, rdi
    rax = v3009;

    // 0x18080388f: add rsi, rdi
    rsi = v3035;

    // 0x180803896: add rsi, r9
    rsi = v3043;

    // 0x180803899: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1808038a4: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1808038b0: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1808038bc: mov rax, qword ptr [r12 + 0x78]
    rax = v2048;

    // 0x1808038c8: mov rax, qword ptr [r12 + 0x80]
    rax = v2049;

    // 0x1808038e6: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2411;

    // 0x180803932: mov rax, rsi
    rax = v3169;

    // 0x180803940: mov r10, r11
    r10 = v3173;

    // 0x180803966: or r13, r9
    r13 = v3271;

    // 0x18080396c: mov r9, rsi
    r9 = v3169;

    // 0x180803973: mov rsi, r11
    rsi = v3173;

    // 0x1808039b4: or r13, r15
    r13 = v3384;

    // 0x1808039b7: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2852;

    // 0x1808039c9: mov rax, r12
    rax = v3418;

    // 0x1808039cc: sub rax, r13
    rax = v3420;

    // 0x1808039d3: imul rax, rdi
    rax = v3422;

    // 0x1808039e9: mov r15, rcx
    r15 = v2831;

    // 0x1808039ff: mov r13, r15
    r13 = v3451;

    // 0x180803a1e: mov rax, qword ptr [rbp - 0xc0]
    rax = v3154;

    // 0x180803a28: sub rax, r8
    rax = v3511;

    // 0x180803a38: add rcx, r8
    rcx = v3501;

    // 0x180803a3f: add rcx, r15
    rcx = v3537;

    // 0x180803a56: mov rcx, r8
    rcx = v3559;

    // 0x180803a71: or r11, r10
    r11 = v3625;

    // 0x180803a74: mov r10, r8
    r10 = v3559;

    // 0x180803aaa: or r11, rdx
    r11 = v3720;

    // 0x180803aad: mov rcx, r11
    rcx = v3727;

    // 0x180803ab4: mov rbx, r13
    rbx = v3477;

    // 0x180803ac1: imul r10d, dword ptr [rbp - 0xb8], 0x58b3451f
    r10 = t3;

    // 0x180803ad5: lea r13d, [r9 + r10]
    r13 = t3;

    // 0x180803ad9: mov r11d, r13d
    r11 = t3;

    // 0x180803adc: sub r13d, eax
    r13 = t3;

    // 0x180803adf: sub r12, rcx
    r12 = v3418;

    // 0x180803ae2: imul r12, rdi
    r12 = v3790;

    // 0x180803aef: mov r14d, r10d
    r14 = t3;

    // 0x180803af2: and r14d, esi
    r14 = t4;

    // 0x180803af5: and r11d, esi
    r11 = t5;

    // 0x180803af8: and r13d, esi
    r13 = t6;

    // 0x180803b01: mov eax, r10d
    rax = t3;

    // 0x180803b04: mov rdi, r10
    rdi = v3763;

    // 0x180803b0b: shr eax, 0xe
    rax = t7;

    // 0x180803b0e: lea r12d, [rcx + rax]
    r12 = t7;

    // 0x180803b12: and eax, esi
    rax = t8;

    // 0x180803b31: mov r11d, r12d
    r11 = t7;

    // 0x180803b34: add r11d, r10d
    r11 = t7;

    // 0x180803b37: mov r12d, r11d
    r12 = t7;

    // 0x180803b3a: and r12d, esi
    r12 = t9;

    // 0x180803b3d: sub r11d, r15d
    r11 = t7;

    // 0x180803b40: sub r11d, r14d
    r11 = t7;

    // 0x180803b43: and esi, r11d
    rsi = t10;

    // 0x180803b46: shl r11d, 0xe
    r11 = t11;

    // 0x180803b4a: or r11d, r13d
    r11 = t12;

    // 0x180803b51: mov r13d, edi
    r13 = t3;

    // 0x180803b54: shr r13d, 0x1c
    r13 = t13;

    // 0x180803b5f: seta al
    rax = t14;

    // 0x180803b78: seta al
    rax = t14;

    // 0x180803b94: add r13b, r9b
    r13 = t15;

    // 0x180803b97: add r13b, r10b
    r13 = t15;

    // 0x180803b9a: sub r13b, r14b
    r13 = t15;

    // 0x180803b9d: movzx eax, r13b
    rax = t16;

    // 0x180803ba1: shl eax, 0x1c
    rax = t17;

    // 0x180803ba4: and r11d, 0xfffffff
    r11 = t18;

    // 0x180803bab: or r11d, eax
    r11 = t19;

    // 0x180803bb9: mov r11, qword ptr [rbp - 0x30]
    r11 = v2805;

    // 0x180803c01: mov rdx, r13
    rdx = v4221;

    // 0x180803c04: xor rdx, rax
    rdx = v4225;

    // 0x180803c0b: mov rcx, rdx
    rcx = v4236;

    // 0x180803c12: mov r9, rdx
    r9 = v4236;

    // 0x180803c26: mov rdi, r13
    rdi = v4221;

    // 0x180803c29: xor rdi, rsi
    rdi = v4265;

    // 0x180803c30: mov rcx, rdi
    rcx = v4276;

    // 0x180803c37: mov r10, rdi
    r10 = v4276;

    // 0x180803c69: mov rsi, r13
    rsi = v4221;

    // 0x180803c6c: xor rsi, rax
    rsi = v4343;

    // 0x180803c73: mov rcx, rsi
    rcx = v4354;

    // 0x180803c7a: mov rdi, rsi
    rdi = v4354;

    // 0x180803cb1: mov rsi, r13
    rsi = v4221;

    // 0x180803cb4: xor rsi, rdx
    rsi = v4437;

    // 0x180803cbb: mov rcx, rsi
    rcx = v4448;

    // 0x180803cc2: mov rdi, rsi
    rdi = v4448;

    // 0x180803ced: mov rdx, rcx
    rdx = v4509;

    // 0x180803d1f: mov r11, rax
    r11 = v4562;

    // 0x180803d22: sub r11, r15
    r11 = v4570;

    // 0x180803d25: add r15, r14
    r15 = v4167;

    // 0x180803d2c: add r14, rcx
    r14 = v4167;

    // 0x180803d33: sub rax, rcx
    rax = v4562;

    // 0x180803d36: mov rcx, qword ptr [rbp - 8]
    rcx = v3430;

    // 0x180803d3a: imul r11, rcx
    r11 = v4572;

    // 0x180803d3e: imul rax, rcx
    rax = v4611;

    // 0x180803d46: mov r10, qword ptr [rbp - 0xa0]
    r10 = v3169;

    // 0x180803d64: mov rax, r10
    rax = v4640;

    // 0x180803d6b: mov r14, r8
    r14 = v3559;

    // 0x180803d6e: mov rcx, r8
    rcx = v3559;

    // 0x180803d9c: or rdi, rsi
    rdi = v4770;

    // 0x180803da2: mov r8, r10
    r8 = v4640;

    // 0x180803da9: mov rsi, rcx
    rsi = v4689;

    // 0x180803dcd: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3727;

    // 0x180803dd1: mov r10, qword ptr [rbp - 0x40]
    r10 = v3798;

    // 0x180803dd5: mov ebx, dword ptr [rbp - 0x20]
    rbx = t19;

    // 0x180803e08: or r8, rax
    r8 = v4964;

    // 0x180803e15: mov rdx, r8
    rdx = v4971;

    // 0x180803e18: xor rdx, rax
    rdx = v4978;

    // 0x180803e1f: mov rcx, rdx
    rcx = v4989;

    // 0x180803e26: mov rsi, rdx
    rsi = v4989;

    // 0x180803e30: mov rbx, qword ptr [rbp - 0x88]
    rbx = v3076;

    // 0x180803e42: mov r10, rsi
    r10 = v5038;

    // 0x180803e4f: mov rdx, r8
    rdx = v4971;

    // 0x180803e52: xor rdx, rax
    rdx = v5044;

    // 0x180803e59: mov rcx, rdx
    rcx = v5055;

    // 0x180803e60: mov r9, rdx
    r9 = v5055;

    // 0x180803e77: mov rdi, r8
    rdi = v4971;

    // 0x180803e7a: xor rdi, rsi
    rdi = v5091;

    // 0x180803e81: mov rcx, rdi
    rcx = v5102;

    // 0x180803e88: mov rdx, rdi
    rdx = v5102;

    // 0x180803eaa: mov rsi, r8
    rsi = v4971;

    // 0x180803ead: xor rsi, rax
    rsi = v5153;

    // 0x180803eb4: mov rcx, rsi
    rcx = v5164;

    // 0x180803ebb: mov rdi, rsi
    rdi = v5164;

    // 0x180803eff: or rdx, rcx
    rdx = v5195;

    // 0x180803f0f: xor r8, rdx
    r8 = v5273;

    // 0x180803f16: mov rcx, r8
    rcx = v5282;

    // 0x180803f1d: mov rsi, r8
    rsi = v5282;

    // 0x180803f48: mov r14, rcx
    r14 = v5343;

    // 0x180803f59: mov r10, qword ptr [rbp - 0x90]
    r10 = v3141;

    // 0x180803f60: mov rdx, r10
    rdx = v5365;

    // 0x180803f63: xor rdx, rax
    rdx = v5363;

    // 0x180803f6a: mov rcx, rdx
    rcx = v5376;

    // 0x180803f71: mov r8, rdx
    r8 = v5376;

    // 0x180803f85: mov r9, r10
    r9 = v5365;

    // 0x180803f88: mov r11, r10
    r11 = v5365;

    // 0x180803f8b: xor r9, rsi
    r9 = v5405;

    // 0x180803f92: mov rcx, r9
    rcx = v5418;

    // 0x180803f99: mov r10, r9
    r10 = v5418;

    // 0x180803fcb: mov rsi, r11
    rsi = v5409;

    // 0x180803fce: xor rsi, rax
    rsi = v5485;

    // 0x180803fd5: mov rcx, rsi
    rcx = v5496;

    // 0x180803fdc: mov r9, rsi
    r9 = v5496;

    // 0x180803ffd: imul rdi, r14
    rdi = v5249;

    // 0x180804017: mov rsi, r11
    rsi = v5409;

    // 0x18080401a: xor rsi, rdx
    rsi = v5583;

    // 0x180804021: mov rcx, rsi
    rcx = v5594;

    // 0x180804028: mov r9, rsi
    r9 = v5594;

    // 0x180804032: mov rcx, qword ptr [rbp - 0x10]
    rcx = v4592;

    // 0x180804036: mov r10, qword ptr [rbp - 8]
    r10 = v4625;

    // 0x18080405e: mov r9, rcx
    r9 = v5683;

    // 0x18080406b: mov rsi, r11
    rsi = v5409;

    // 0x18080406e: xor rsi, rdx
    rsi = v5687;

    // 0x180804075: mov rcx, rsi
    rcx = v5698;

    // 0x18080407c: mov r10, rsi
    r10 = v5698;

    // 0x18080409b: mov rax, r10
    rax = v5756;

    // 0x1808040b8: mov r8, qword ptr [rbp - 0x98]
    r8 = v2818;

    // 0x1808040bf: mov rsi, r8
    rsi = v5796;

    // 0x1808040c2: xor rsi, rax
    rsi = t20;

    // 0x1808040c5: imul rsi, rax
    rsi = t21;

    // 0x1808040c9: mov rcx, rsi
    rcx = v5807;

    // 0x1808040cc: shr rcx, 0x3c
    rcx = t22;

    // 0x1808040d0: mov rdx, rsi
    rdx = v5807;

    // 0x1808040d3: shr rdx, 0x20
    rdx = t23;

    // 0x1808040d7: shr rdx, cl
    rdx = t24;

    // 0x1808040de: add r11, rdi
    r11 = v5552;

    // 0x1808040e1: xor rdx, rsi
    rdx = t25;

    // 0x1808040e4: imul rdx, rax
    rdx = t26;

    // 0x1808040f2: mov rdi, r8
    rdi = v5796;

    // 0x1808040f5: mov r9, r8
    r9 = v5796;

    // 0x1808040f8: xor rdi, rsi
    rdi = t27;

    // 0x1808040fb: imul rdi, rsi
    rdi = t28;

    // 0x1808040ff: mov rcx, rdi
    rcx = v5872;

    // 0x180804102: shr rcx, 0x3c
    rcx = t29;

    // 0x180804106: mov rax, rdi
    rax = v5872;

    // 0x180804109: shr rax, 0x20
    rax = t30;

    // 0x18080410d: shr rax, cl
    rax = t31;

    // 0x180804110: xor rax, rdi
    rax = t32;

    // 0x180804113: imul rax, rsi
    rax = t33;

    // 0x180804117: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3747;

    // 0x18080411b: mov r8, qword ptr [rbp - 0x28]
    r8 = v2938;

    // 0x180804126: mov rsi, r11
    rsi = v5840;

    // 0x180804130: mov r14, rsi
    r14 = v5944;

    // 0x180804133: xor rdx, rax
    rdx = t34;

    // 0x180804145: sete sil
    rsi = t35;

    // 0x180804153: mov rdi, r9
    rdi = v5863;

    // 0x180804156: xor rdi, rdx
    rdi = t36;

    // 0x180804159: imul rdi, rdx
    rdi = t37;

    // 0x18080415d: mov rcx, rdi
    rcx = v5987;

    // 0x180804160: shr rcx, 0x3c
    rcx = t38;

    // 0x180804164: mov r10, rdi
    r10 = v5987;

    // 0x180804167: shr r10, 0x20
    r10 = t39;

    // 0x18080416b: shr r10, cl
    r10 = t40;

    // 0x18080416e: xor r10, rdi
    r10 = t41;

    // 0x180804171: imul r10, rdx
    r10 = t42;

    // 0x180804178: xor r10, rax
    r10 = t43;

    // 0x18080418a: sete dl
    rdx = t44;

    // 0x180804197: mov r10, r9
    r10 = v5863;

    // 0x18080419a: mov r15, r9
    r15 = v5863;

    // 0x18080419d: xor r10, rdi
    r10 = t45;

    // 0x1808041a0: imul r10, rdi
    r10 = t46;

    // 0x1808041a4: mov rcx, r10
    rcx = v6073;

    // 0x1808041a7: shr rcx, 0x3c
    rcx = t47;

    // 0x1808041ab: mov rbx, r10
    rbx = v6073;

    // 0x1808041ae: shr rbx, 0x20
    rbx = t48;

    // 0x1808041b2: shr rbx, cl
    rbx = t49;

    // 0x1808041b5: xor rbx, r10
    rbx = t50;

    // 0x1808041b8: imul rbx, rdi
    rbx = t51;

    // 0x1808041bc: xor rbx, rax
    rbx = t52;

    // 0x1808041d1: sete cl
    rcx = t53;

    // 0x1808041d4: and ecx, edx
    rcx = t54;

    // 0x1808041d6: mov r9, rcx
    r9 = v6135;

    // 0x1808041e3: mov rdi, r15
    rdi = v6064;

    // 0x1808041e6: xor rdi, rdx
    rdi = t55;

    // 0x1808041e9: imul rdi, rdx
    rdi = t56;

    // 0x1808041ed: mov rcx, rdi
    rcx = v6155;

    // 0x1808041f0: shr rcx, 0x3c
    rcx = t57;

    // 0x1808041f4: mov r10, rdi
    r10 = v6155;

    // 0x1808041f7: shr r10, 0x20
    r10 = t58;

    // 0x1808041fb: shr r10, cl
    r10 = t59;

    // 0x180804205: xor r10, rdi
    r10 = t60;

    // 0x180804208: imul r10, rdx
    r10 = t61;

    // 0x18080420c: xor r10, rax
    r10 = t62;

    // 0x180804213: mov rax, r10
    rax = v6213;

    // 0x180804216: sub rax, r11
    rax = t63;

    // 0x18080421d: sub rax, r14
    rax = v6233;

    // 0x18080422a: add rbx, rax
    rbx = t64;

    // 0x180804237: xor r13, rax
    r13 = v6270;

    // 0x18080423e: mov rcx, r13
    rcx = v6279;

    // 0x180804245: mov r10, r13
    r10 = v6279;

    // 0x18080424c: shr r10, cl
    r10 = v6294;

    // 0x18080424f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4516;

    // 0x180804269: mov rcx, r10
    rcx = v6339;

    // 0x18080426f: sub rcx, r14
    rcx = v6352;

    // 0x180804272: sub rcx, rbx
    rcx = v6360;

    // 0x180804282: mov rax, qword ptr [rbp - 0xc8]
    rax = v3063;

    // 0x180804291: add r8, rcx
    r8 = v6388;

    // 0x180804298: add rcx, r11
    rcx = v5840;

    // 0x18080429b: add rcx, rdi
    rcx = v6404;

    // 0x1808042b5: mov r14, qword ptr [rbp - 0xa8]
    r14 = v2856;

    // 0x1808042bc: mov r15, r14
    r15 = v6432;

    // 0x1808042bf: xor r15, r13
    r15 = t65;

    // 0x1808042c2: imul r15, r13
    r15 = t66;

    // 0x1808042c6: mov rcx, r15
    rcx = v6443;

    // 0x1808042c9: shr rcx, 0x3c
    rcx = t67;

    // 0x1808042cd: mov r12, r15
    r12 = v6443;

    // 0x1808042d0: shr r12, 0x20
    r12 = t68;

    // 0x1808042d4: shr r12, cl
    r12 = t69;

    // 0x1808042d7: xor r12, r15
    r12 = t70;

    // 0x1808042e4: mov r15, r14
    r15 = v6432;

    // 0x1808042e7: xor r15, rsi
    r15 = t71;

    // 0x1808042ea: imul r15, rsi
    r15 = t72;

    // 0x1808042ee: mov rcx, r15
    rcx = v6490;

    // 0x1808042f1: shr rcx, 0x3c
    rcx = t73;

    // 0x1808042f5: mov rax, r15
    rax = v6490;

    // 0x1808042f8: shr rax, 0x20
    rax = t74;

    // 0x1808042fc: shr rax, cl
    rax = t75;

    // 0x1808042ff: imul r12, r13
    r12 = t76;

    // 0x180804303: xor rax, r15
    rax = t77;

    // 0x180804306: imul rax, rsi
    rax = t78;

    // 0x18080430a: xor r12, rax
    r12 = t79;

    // 0x180804317: mov r15, r14
    r15 = v6432;

    // 0x18080431a: xor r15, rsi
    r15 = t80;

    // 0x18080431d: imul r15, rsi
    r15 = t81;

    // 0x180804321: mov rcx, r15
    rcx = v6552;

    // 0x180804324: shr rcx, 0x3c
    rcx = t82;

    // 0x180804328: mov r13, r15
    r13 = v6552;

    // 0x18080432b: shr r13, 0x20
    r13 = t83;

    // 0x18080432f: shr r13, cl
    r13 = t84;

    // 0x18080433c: xor rcx, r12
    rcx = t85;

    // 0x18080433f: xor r13, r15
    r13 = t86;

    // 0x180804342: imul r13, rsi
    r13 = t87;

    // 0x180804346: xor r13, rax
    r13 = t88;

    // 0x180804353: xor rdx, r13
    rdx = t89;

    // 0x180804356: add r8, rdi
    r8 = v6392;

    // 0x180804359: mov r15, qword ptr [rbp - 0x38]
    r15 = v3747;

    // 0x18080435d: mov r13, qword ptr [rbp - 0x48]
    r13 = v2852;

    // 0x180804370: add r8, r9
    r8 = v6617;

    // 0x180804373: or rdx, rcx
    rdx = t90;

    // 0x180804376: sete r12b
    r12 = t91;

    // 0x18080437a: and r12b, r13b
    r12 = t92;

    // 0x180804387: mov r15, r14
    r15 = v6432;

    // 0x18080438a: xor r15, rdx
    r15 = t93;

    // 0x18080438d: imul r15, rdx
    r15 = t94;

    // 0x180804391: mov rcx, r15
    rcx = v6688;

    // 0x180804394: shr rcx, 0x3c
    rcx = t95;

    // 0x180804398: mov r13, r15
    r13 = v6688;

    // 0x18080439b: shr r13, 0x20
    r13 = t96;

    // 0x18080439f: shr r13, cl
    r13 = t97;

    // 0x1808043a2: xor r13, r15
    r13 = t98;

    // 0x1808043a5: imul r13, rdx
    r13 = t99;

    // 0x1808043a9: xor r13, rax
    r13 = t100;

    // 0x1808043bb: sete dl
    rdx = t101;

    // 0x1808043c8: xor r14, rsi
    r14 = t102;

    // 0x1808043cb: imul r14, rsi
    r14 = t103;

    // 0x1808043cf: mov rcx, r14
    rcx = v6763;

    // 0x1808043d2: shr rcx, 0x3c
    rcx = t104;

    // 0x1808043d6: mov r13, r14
    r13 = v6763;

    // 0x1808043d9: shr r13, 0x20
    r13 = t105;

    // 0x1808043dd: shr r13, cl
    r13 = t106;

    // 0x1808043e6: xor r13, r14
    r13 = t107;

    // 0x1808043e9: imul r13, rsi
    r13 = t108;

    // 0x1808043ed: xor r13, rax
    r13 = t109;

    // 0x1808043f0: mov rax, r13
    rax = v6812;

    // 0x1808043f3: sub rax, r11
    rax = t110;

    // 0x1808043f6: sub rax, qword ptr [rbp - 0x50]
    rax = v6821;

    // 0x1808043fa: sub rax, rbx
    rax = v6829;

    // 0x1808043fd: sub rax, rdi
    rax = v6837;

    // 0x180804400: sub rax, r9
    rax = v6845;

    // 0x18080440d: add rcx, rax
    rcx = t111;

    // 0x180804410: mov rsi, rdx
    rsi = v6794;

    // 0x18080441e: add rcx, r8
    rcx = v6653;

    // 0x180804421: mov r9, rcx
    r9 = v6888;

    // 0x180804432: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3747;

    // 0x180804439: mov rax, qword ptr [rbp - 0x88]
    rax = v3076;

    // 0x180804440: sub rax, rcx
    rax = t112;

    // 0x18080444d: add rdx, rax
    rdx = t113;

    // 0x180804450: mov rbx, qword ptr [rbp - 8]
    rbx = v6184;

    // 0x180804454: mov rax, rbx
    rax = v6940;

    // 0x180804457: mov r11, qword ptr [rbp - 0x10]
    r11 = v5916;

    // 0x18080445b: or rax, r11
    rax = v6944;

    // 0x180804462: or rax, qword ptr [rbp - 0x28]
    rax = v6636;

    // 0x180804466: or rax, rsi
    rax = v6871;

    // 0x180804469: mov r15, qword ptr [rbp - 0x30]
    r15 = v6310;

    // 0x18080446d: or rax, r15
    rax = v6978;

    // 0x180804470: mov r14, rax
    r14 = v6980;

    // 0x180804479: mov rax, qword ptr [rbp - 0x58]
    rax = v5665;

    // 0x180804485: mov r8, qword ptr [rbp - 0x40]
    r8 = v5343;

    // 0x18080448c: or rsi, r14
    rsi = v7020;

    // 0x18080448f: imul rsi, rdx
    rsi = v6932;

    // 0x1808044a0: add rax, rsi
    rax = t114;

    // 0x1808044a3: mov rsi, rdi
    rsi = v6911;

    // 0x1808044b4: imul ecx, dword ptr [rbp - 0x80]
    rcx = t115;

    // 0x1808044c0: add edx, ecx
    rdx = t116;

    // 0x1808044c2: add edx, 0xd5760cae
    rdx = t117;

    // 0x1808044e1: mov esi, edx
    rsi = t117;

    // 0x1808044e3: shl esi, cl
    rsi = t118;

    // 0x1808044e5: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2673;

    // 0x1808044f3: shr edx, 0x1f
    rdx = t119;

    // 0x1808044f6: or edx, esi
    rdx = t120;

    // 0x180804502: imul r9, rdx
    r9 = t121;

    // 0x180804514: mov rcx, r8
    rcx = v7018;

    // 0x180804517: imul rax, r8
    rax = v7202;

    // 0x18080451b: mov rdx, qword ptr [rbp - 0x78]
    rdx = v5756;

    // 0x18080452f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v5727;

    // 0x180804537: add r14, rax
    r14 = v7212;

    // 0x180804547: mov rax, r11
    rax = v6944;

    // 0x18080454e: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6213;

    // 0x180804552: sub rdx, r14
    rdx = t122;

    // 0x180804555: sub rdx, rdi
    rdx = v7268;

    // 0x180804558: mov r11, rdi
    r11 = v7262;

    // 0x180804565: add r8, rdx
    r8 = t123;

    // 0x180804568: mov rdi, rbx
    rdi = v6940;

    // 0x180804576: sub r10, r11
    r10 = v7302;

    // 0x180804579: sub r10, r8
    r10 = v7321;

    // 0x180804595: sub r13, r14
    r13 = t124;

    // 0x180804598: sub r13, r11
    r13 = v7373;

    // 0x18080459b: sub r13, r8
    r13 = v7381;

    // 0x18080459e: sub r13, rdx
    r13 = v7389;

    // 0x1808045ab: add rdx, r13
    rdx = t125;

    // 0x1808045ae: mov r11, rdx
    r11 = v7407;

    // 0x1808045b1: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3102;

    // 0x1808045b8: sub r9, rdx
    r9 = t126;

    // 0x1808045e2: mov r9, rax
    r9 = v7260;

    // 0x1808045ef: imul rax, rcx
    rax = v7456;

    // 0x180804608: sub rax, rcx
    rax = v7458;

    // 0x180804613: sub rax, r9
    rax = v7487;

    // 0x18080462b: sub rax, rcx
    rax = v7510;

    // 0x180804646: mov rbx, r15
    rbx = v6978;

    // 0x180804649: sub rax, rcx
    rax = v7543;

    // 0x180804659: mov rcx, qword ptr [rbp - 0x28]
    rcx = v6636;

    // 0x180804661: sub rax, r13
    rax = v7578;

    // 0x180804671: mov r8, qword ptr [rbp - 0xf8]
    r8 = v6794;

    // 0x18080468b: or r8, rcx
    r8 = v7596;

    // 0x180804698: mov r15, qword ptr [rbp - 0xa0]
    r15 = v3169;

    // 0x1808046ad: mov r9, r15
    r9 = v7661;

    // 0x1808046bb: mov rax, qword ptr [rbp - 0x108]
    rax = v3089;

    // 0x1808046c2: sub r15, rax
    r15 = t127;

    // 0x1808046c9: add r15, rax
    r15 = v7686;

    // 0x1808046cc: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x1808046e1: mov rax, rdx
    rax = v7417;

    // 0x1808046e4: imul r15, rdx
    r15 = t128;

    // 0x1808046e8: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7427;

    // 0x1808046ef: lea rsi, [rdx + rax]
    rsi = v7723;

    // 0x1808046f3: sub r15, rdx
    r15 = v7725;

    // 0x1808046fb: mov rax, qword ptr [rbp - 0x80]
    rax = v7109;

    // 0x1808046ff: sub rax, rsi
    rax = t129;

    // 0x180804702: sub rax, r15
    rax = v7747;

    // 0x180804705: mov rdx, rax
    rdx = v7755;

    // 0x180804712: add rax, rdx
    rax = t130;

    // 0x180804715: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3154;

    // 0x18080471c: sub rdx, rsi
    rdx = t131;

    // 0x18080471f: add rsi, r15
    rsi = v7731;

    // 0x180804722: sub rdx, r15
    rdx = v7777;

    // 0x180804729: add rsi, rax
    rsi = v7785;

    // 0x18080472c: sub rdx, rax
    rdx = v7793;

    // 0x180804733: add rdx, rsi
    rdx = v7805;

    // 0x18080473a: mov rax, qword ptr [rbp - 0x88]
    rax = v3076;

    // 0x180804741: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3115;

    // 0x180804748: sub rax, rdx
    rax = t132;

    // 0x18080474f: add rax, rdx
    rax = v7846;

    // 0x180804759: mov rdx, qword ptr [rbp - 0x98]
    rdx = v2818;

    // 0x180804760: add rdx, r9
    rdx = v7879;

    // 0x18080476d: mov rax, qword ptr [rbp - 0x40]
    rax = v5343;

    // 0x180804771: imul r15, rax
    r15 = v7889;

    // 0x180804775: imul rax, rdx
    rax = v7881;

    // 0x180804779: sub rcx, rax
    rcx = t133;

    // 0x180804781: add rcx, rax
    rcx = v7897;

    // 0x180804784: mov rax, qword ptr [rbp - 0x48]
    rax = v6946;

    // 0x180804788: or rax, rbx
    rax = v7576;

    // 0x18080478b: sub rdx, rcx
    rdx = t134;

    // 0x180804792: add rdi, rcx
    rdi = v7913;

    // 0x180804795: mov rax, qword ptr [rbp - 0xa8]
    rax = v2856;

    // 0x18080479c: sub rax, rcx
    rax = t135;

    // 0x18080479f: add rax, r9
    rax = v7952;

    // 0x1808047a2: add rdi, rdx
    rdi = v7942;

    // 0x1808047a5: sub rax, rdx
    rax = v7960;

    // 0x1808047ac: add rax, rdi
    rax = v7968;

    // 0x1808047b6: mov rax, qword ptr [rbp - 0x118]
    rax = v3128;

    // 0x1808047bd: mov rsi, qword ptr [rbp - 0x100]
    rsi = v3559;

    // 0x1808047c4: sub rax, rsi
    rax = v8007;

    // 0x1808047cc: add rax, rsi
    rax = v8009;

    // 0x1808047d6: mov rax, qword ptr [rbp - 0x90]
    rax = v3141;

    // 0x1808047eb: add rdx, r10
    rdx = v7450;

    // 0x1808047f3: add r12, rax
    r12 = v8042;

    // 0x1808047f6: sub r10, rax
    r10 = v7450;

    // 0x1808047f9: mov rax, r10
    rax = v8070;

    // 0x1808047fc: sub rax, rdx
    rax = v8078;

    // 0x180804809: add rcx, rax
    rcx = v8088;

    // 0x180804810: add r10, rsi
    r10 = v8009;

    // 0x180804813: add r12, rdx
    r12 = v8058;

    // 0x180804816: sub r10, rdx
    r10 = v8102;

    // 0x180804819: add r12, rcx
    r12 = v8098;

    // 0x18080481c: sub r10, rcx
    r10 = v8118;

    // 0x180804823: add r10, r12
    r10 = v8126;

    // 0x180804834: add r14, qword ptr [rbp - 0x38]
    r14 = v8165;

    // 0x180804838: add r14, qword ptr [rbp - 0x20]
    r14 = v8173;

    // 0x18080483c: add r14, qword ptr [rbp - 0x78]
    r14 = v8181;

    // 0x18080484d: add rax, qword ptr [rbp - 0xf0]
    rax = v8199;

    // 0x180804862: add r15, qword ptr [rbp - 0x68]
    r15 = v8226;

    // 0x180804866: add r15, qword ptr [rbp - 0x10]
    r15 = v8234;

    // 0x18080486a: add r15, qword ptr [rbp - 0x60]
    r15 = v8242;

    // 0x18080486e: add r15, qword ptr [rbp - 0xe0]
    r15 = v8250;

    // 0x180804875: add r15, r13
    r15 = v8258;

    // 0x180804878: add r15, qword ptr [rbp - 0x58]
    r15 = v8266;

    // 0x18080488d: mov r12, r11
    r12 = v7708;

    // 0x180804897: pop rbp
    rbp = v2057;

    // 0x181650430: mov rbp, rsp
    rbp = v8315;

    // 0x18165043a: mov rax, qword ptr [r12]
    rax = v6896;

    // 0x181650445: mov rax, qword ptr [r12 + 8]
    rax = v7048;

    // 0x181650451: mov rax, qword ptr [r12 + 0x38]
    rax = v7700;

    // 0x18165045a: mov rdi, qword ptr [r12 + 0x50]
    rdi = v2234;

    // 0x181650465: mov rax, qword ptr [r12 + 0x78]
    rax = v7825;

    // 0x181650471: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2398;

    // 0x181650479: mov r8, qword ptr [r12 + 0x198]
    r8 = v8207;

    // 0x18165049c: mov rax, r10
    rax = v8393;

    // 0x1816504bf: mov rcx, qword ptr [r12 + 0x80]
    rcx = v7860;

    // 0x1816504d2: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x1816504e1: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x1816504f0: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v7988;

    // 0x1816504ff: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8146;

    // 0x18165050e: mov rcx, qword ptr [r12 + 0x178]
    rcx = v2057;

    // 0x1816505f1: mov rsi, rdi
    rsi = v8376;

    // 0x18165068d: mov rax, rdx
    rax = v8941;

    // 0x181650694: mov rdi, rax
    rdi = v8973;

    // 0x1816506a5: mov rax, rdx
    rax = v8941;

    // 0x1816506af: mov rax, rdx
    rax = v8941;

    // 0x1816506c0: mov r8, rdx
    r8 = v8941;

    // 0x1816506de: mov r13, rdx
    r13 = v8941;

    // 0x1816506f6: mov rsi, rdx
    rsi = v8941;

    // 0x181650700: mov rcx, rsi
    rcx = v9143;

    // 0x181650707: mov rdi, rsi
    rdi = v9143;

    // 0x181650722: mov rcx, rdx
    rcx = v9181;

    // 0x181650729: mov rax, rdx
    rax = v9181;

    // 0x18165075b: mov rdx, r8
    rdx = v9042;

    // 0x18165075e: mov r9, r8
    r9 = v9042;

    // 0x18165076c: mov rcx, rdx
    rcx = v9272;

    // 0x181650773: mov r8, rdx
    r8 = v9272;

    // 0x18165079e: mov r8, r9
    r8 = v9252;

    // 0x1816507a8: mov rcx, r8
    rcx = v9339;

    // 0x1816507af: mov r9, r8
    r9 = v9339;

    // 0x1816507ed: mov rcx, qword ptr [rbp - 0x88]
    rcx = v8395;

    // 0x18165081c: add rdx, r12
    rdx = v9477;

    // 0x181650828: add r11, rdx
    r11 = v9517;

    // 0x18165082b: mov rax, qword ptr [rbp - 0x20]
    rax = v8840;

    // 0x18165082f: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8947;

    // 0x181650841: mov rdx, rcx
    rdx = v9541;

    // 0x181650844: mov rsi, rcx
    rsi = v9541;

    // 0x181650847: xor rdx, rax
    rdx = v9543;

    // 0x18165084e: mov rcx, rdx
    rcx = v9556;

    // 0x181650855: mov rdi, rdx
    rdi = v9556;

    // 0x18165086d: mov rbx, rcx
    rbx = v9587;

    // 0x18165087b: mov r8, rdi
    r8 = v9615;

    // 0x181650888: mov rdx, rsi
    rdx = v9547;

    // 0x18165088b: mov rdi, rsi
    rdi = v9547;

    // 0x18165088e: xor rdx, rax
    rdx = v9621;

    // 0x181650895: mov rcx, rdx
    rcx = v9634;

    // 0x18165089c: mov rsi, rdx
    rsi = v9634;

    // 0x1816508b0: mov r9, r8
    r9 = v9619;

    // 0x1816508ca: mov rsi, rdi
    rsi = v9625;

    // 0x1816508cd: mov r8, rdi
    r8 = v9625;

    // 0x1816508d4: xor rsi, rax
    rsi = v9692;

    // 0x1816508db: mov rcx, rsi
    rcx = v9716;

    // 0x1816508e2: mov rdi, rsi
    rdi = v9716;

    // 0x181650919: mov rsi, r8
    rsi = v9696;

    // 0x18165091c: xor rsi, rdx
    rsi = v9799;

    // 0x181650923: mov rcx, rsi
    rcx = v9810;

    // 0x18165092a: mov rdi, rsi
    rdi = v9810;

    // 0x181650980: mov rax, r10
    rax = v9869;

    // 0x18165099a: add rcx, r10
    rcx = v9940;

    // 0x1816509b2: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9042;

    // 0x1816509be: mov rdx, rsi
    rdx = v9998;

    // 0x1816509c5: mov r12, rdx
    r12 = v10007;

    // 0x1816509ce: mov r9, qword ptr [rbp - 0x10]
    r9 = v8997;

    // 0x1816509e3: mov rax, r14
    rax = v10043;

    // 0x1816509fd: mov r13, rsi
    r13 = v9998;

    // 0x181650a04: mov rcx, rdx
    rcx = v10089;

    // 0x181650a0b: mov rdi, rax
    rdi = v10060;

    // 0x181650a24: mov rcx, rdi
    rcx = v10128;

    // 0x181650a3d: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8973;

    // 0x181650a4b: mov r8, r14
    r8 = v10173;

    // 0x181650a52: mov rbx, rdx
    rbx = v10089;

    // 0x181650a79: mov rax, qword ptr [rbp - 0x80]
    rax = v9042;

    // 0x181650a89: mov r12, rax
    r12 = v10285;

    // 0x181650a8c: mov r14, rsi
    r14 = v10183;

    // 0x181650aa3: mov rdx, qword ptr [rbp - 8]
    rdx = v9998;

    // 0x181650acd: mov r9, rdx
    r9 = v10350;

    // 0x181650ade: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8997;

    // 0x181650aea: mov rsi, r12
    rsi = v10300;

    // 0x181650b36: mov r14, rbx
    r14 = v10565;

    // 0x181650b40: mov rcx, r14
    rcx = v10583;

    // 0x181650b47: mov rsi, r14
    rsi = v10583;

    // 0x181650b5b: mov r13, rbx
    r13 = v10565;

    // 0x181650b65: mov rcx, r13
    rcx = v10623;

    // 0x181650b6c: mov rax, r13
    rax = v10623;

    // 0x181650b9e: mov r9, rbx
    r9 = v10565;

    // 0x181650ba8: mov rcx, r9
    rcx = v10701;

    // 0x181650baf: mov r14, r9
    r14 = v10701;

    // 0x181650be4: mov rcx, rbx
    rcx = v10773;

    // 0x181650beb: mov r9, rbx
    r9 = v10773;

    // 0x181650c32: mov rcx, qword ptr [rbp - 0x58]
    rcx = v9914;

    // 0x181650c36: sub r10, rcx
    r10 = v10885;

    // 0x181650c39: add r10, rax
    r10 = v10895;

    // 0x181650c3c: add rcx, qword ptr [rbp - 0x20]
    rcx = v8840;

    // 0x181650c40: mov r15, qword ptr [rbp - 0x38]
    r15 = v8414;

    // 0x181650c56: mov rdx, r13
    rdx = v10925;

    // 0x181650c59: xor rdx, rax
    rdx = v10927;

    // 0x181650c60: mov rcx, rdx
    rcx = v10938;

    // 0x181650c67: mov rsi, rdx
    rsi = v10938;

    // 0x181650c7e: mov rdi, r13
    rdi = v10925;

    // 0x181650c81: xor rdi, rdx
    rdi = v10974;

    // 0x181650c88: mov rcx, rdi
    rcx = v10985;

    // 0x181650c8f: mov r8, rdi
    r8 = v10985;

    // 0x181650cae: mov rdx, r13
    rdx = v10925;

    // 0x181650cb1: xor rdx, rax
    rdx = v11029;

    // 0x181650cb8: mov rcx, rdx
    rcx = v11040;

    // 0x181650cbf: mov rdi, rdx
    rdi = v11040;

    // 0x181650ce0: mov r9, rax
    r9 = v11089;

    // 0x181650cf4: mov rdx, r13
    rdx = v10925;

    // 0x181650cf7: xor rdx, rax
    rdx = v11109;

    // 0x181650cfe: mov rcx, rdx
    rcx = v11120;

    // 0x181650d05: mov rdi, rdx
    rdi = v11120;

    // 0x181650d43: or rcx, r9
    rcx = v11096;

    // 0x181650d53: mov r8, r13
    r8 = v10925;

    // 0x181650d56: xor r8, rdi
    r8 = v11231;

    // 0x181650d5d: mov rcx, r8
    rcx = v11242;

    // 0x181650d64: mov r9, r8
    r9 = v11242;

    // 0x181650d6b: shr r9, cl
    r9 = v11257;

    // 0x181650d96: mov rdi, rcx
    rdi = v11313;

    // 0x181650da7: mov r12, qword ptr [rbp - 0x28]
    r12 = v9625;

    // 0x181650dab: mov rsi, r12
    rsi = v11335;

    // 0x181650dae: xor rsi, rax
    rsi = v11333;

    // 0x181650db5: mov rcx, rsi
    rcx = v11346;

    // 0x181650dbc: mov r8, rsi
    r8 = v11346;

    // 0x181650dd5: imul rdx, rdi
    rdx = v11207;

    // 0x181650dd9: mov rax, r8
    rax = v11386;

    // 0x181650df6: mov r9, r13
    r9 = v10925;

    // 0x181650df9: xor r9, r8
    r9 = v11428;

    // 0x181650e00: mov rcx, r9
    rcx = v11439;

    // 0x181650e07: mov rdi, r9
    rdi = v11439;

    // 0x181650e1b: mov r14, r13
    r14 = v10925;

    // 0x181650e1e: xor r14, r11
    r14 = v11468;

    // 0x181650e25: mov rcx, r14
    rcx = v11479;

    // 0x181650e2c: mov rax, r14
    rax = v11479;

    // 0x181650e5e: mov r9, r13
    r9 = v10925;

    // 0x181650e61: xor r9, rdi
    r9 = v11546;

    // 0x181650e68: mov rcx, r9
    rcx = v11557;

    // 0x181650e6f: mov r11, r9
    r11 = v11557;

    // 0x181650ea8: mov r9, r13
    r9 = v10925;

    // 0x181650eab: xor r9, r8
    r9 = v11633;

    // 0x181650eb2: mov rcx, r9
    rcx = v11644;

    // 0x181650eb9: mov r11, r9
    r11 = v11644;

    // 0x181650ee1: mov r10, r8
    r10 = v11708;

    // 0x181650eee: mov r9, r13
    r9 = v10925;

    // 0x181650ef1: xor r9, r8
    r9 = v11712;

    // 0x181650ef8: mov rcx, r9
    rcx = v11723;

    // 0x181650eff: mov r11, r9
    r11 = v11723;

    // 0x181650f1e: add rsi, rdx
    rsi = v11404;

    // 0x181650f21: mov rax, r11
    rax = v11781;

    // 0x181650f38: add rdx, rsi
    rdx = v11799;

    // 0x181650f45: mov rdi, r12
    rdi = v11335;

    // 0x181650f48: xor rdi, rax
    rdi = v11839;

    // 0x181650f4f: mov rcx, rdi
    rcx = v11850;

    // 0x181650f56: mov rsi, rdi
    rsi = v11850;

    // 0x181650f6a: mov r9, r12
    r9 = v11335;

    // 0x181650f6d: xor r9, r8
    r9 = v11879;

    // 0x181650f74: mov rcx, r9
    rcx = v11890;

    // 0x181650f7b: mov r11, r9
    r11 = v11890;

    // 0x181650fad: mov r8, r12
    r8 = v11335;

    // 0x181650fb0: xor r8, rax
    r8 = v11957;

    // 0x181650fb7: mov rcx, r8
    rcx = v11968;

    // 0x181650fbe: mov r9, r8
    r9 = v11968;

    // 0x181650fdf: mov rax, qword ptr [rbp - 0x88]
    rax = v8395;

    // 0x181650fe9: mov r10, r15
    r10 = v10919;

    // 0x181650ff9: mov rax, r9
    rax = v12037;

    // 0x181651003: mov r15, r8
    r15 = v12030;

    // 0x18165101b: mov r11, r12
    r11 = v11335;

    // 0x18165101e: xor r11, r8
    r11 = v12075;

    // 0x181651025: mov rcx, r11
    rcx = v12086;

    // 0x18165102c: mov r14, r11
    r14 = v12086;

    // 0x181651061: mov r11, r8
    r11 = v12156;

    // 0x18165106e: mov r8, r12
    r8 = v11335;

    // 0x181651071: xor r8, rdi
    r8 = v12165;

    // 0x181651078: mov rcx, r8
    rcx = v12176;

    // 0x18165107f: mov r14, r8
    r14 = v12176;

    // 0x18165109a: mov rsi, r14
    rsi = v12216;

    // 0x1816510a0: sub rsi, rax
    rsi = v12236;

    // 0x1816510b0: mov rsi, r10
    rsi = v12028;

    // 0x1816510b6: mov r8, qword ptr [rbp - 0x18]
    r8 = v9492;

    // 0x1816510c8: lea rsi, [rdx + rax]
    rsi = v11831;

    // 0x1816510cc: add rsi, rcx
    rsi = v12295;

    // 0x1816510d9: mov r10, rdi
    r10 = v12313;

    // 0x1816510dc: add rsi, r9
    rsi = v12297;

    // 0x1816510f3: add rdx, rax
    rdx = v12339;

    // 0x1816510f6: add rdx, rcx
    rdx = v12347;

    // 0x1816510f9: add rdx, r9
    rdx = v12355;

    // 0x181651111: mov rdx, rcx
    rdx = v12381;

    // 0x181651114: add rax, rdi
    rax = v12373;

    // 0x18165111b: mov rax, r12
    rax = v11335;

    // 0x18165111e: mov rcx, qword ptr [rbp - 0x120]
    rcx = v8350;

    // 0x181651125: sub rax, rcx
    rax = t136;

    // 0x181651128: or r11, r15
    r11 = v12053;

    // 0x18165112b: mov rsi, r10
    rsi = v12319;

    // 0x181651135: or rsi, r11
    rsi = v12420;

    // 0x181651146: or rsi, rdx
    rsi = v12387;

    // 0x181651150: mov rbx, rdx
    rbx = v12387;

    // 0x18165115b: add rax, rcx
    rax = v12410;

    // 0x18165116a: mov rax, rdx
    rax = v12523;

    // 0x18165116d: or rax, rcx
    rax = v12525;

    // 0x181651173: add rax, rdx
    rax = v12536;

    // 0x18165117c: lea rsi, [rdx + rcx]
    rsi = v12525;

    // 0x1816511a0: mov r8, qword ptr [rbp - 0x78]
    r8 = v8363;

    // 0x1816511a4: sub rax, r8
    rax = t137;

    // 0x1816511a7: add rax, rdi
    rax = v12613;

    // 0x1816511b4: mov rsi, rdx
    rsi = v12633;

    // 0x1816511b7: or rsi, rcx
    rsi = v12525;

    // 0x1816511bd: lea rdi, [rdx + rsi]
    rdi = v12644;

    // 0x1816511c8: add rdx, rcx
    rdx = v12525;

    // 0x1816511de: mov rdx, rdi
    rdx = v12654;

    // 0x1816511e4: mov rcx, r8
    rcx = v12611;

    // 0x1816511e7: sub rdx, r8
    rdx = t137;

    // 0x1816511ea: add rdx, rsi
    rdx = v12721;

    // 0x1816511ed: sub rdx, rax
    rdx = v12729;

    // 0x1816511f4: add rdx, rax
    rdx = v12629;

    // 0x1816511f7: add rcx, rdx
    rcx = v12719;

    // 0x1816511fa: mov rdi, rcx
    rdi = v12757;

    // 0x181651200: mov r8, rdx
    r8 = v12767;

    // 0x181651214: mov rsi, r13
    rsi = v10925;

    // 0x181651217: xor rsi, rdx
    rsi = v12777;

    // 0x18165121e: mov rcx, rsi
    rcx = v12799;

    // 0x181651225: mov rax, rsi
    rax = v12799;

    // 0x181651233: add r8, rdi
    r8 = v12765;

    // 0x18165124b: xor r13, rdx
    r13 = v12862;

    // 0x181651252: mov rcx, r13
    rcx = v12871;

    // 0x181651259: mov r15, r13
    r15 = v12871;

    // 0x18165126d: mov rax, qword ptr [rbp - 0xe0]
    rax = v11291;

    // 0x181651274: or rax, qword ptr [rbp - 0xe8]
    rax = v11089;

    // 0x181651295: mov r11, qword ptr [rbp - 0x130]
    r11 = v8380;

    // 0x18165129c: add r11, r13
    r11 = v12946;

    // 0x1816512a2: or rax, qword ptr [rbp - 0xf0]
    rax = v11169;

    // 0x1816512ad: mov r12, qword ptr [rbp - 0x48]
    r12 = v9418;

    // 0x1816512b1: mov rax, r12
    rax = v12972;

    // 0x1816512b4: mov rdi, qword ptr [rbp - 0x128]
    rdi = v8472;

    // 0x1816512bb: and rax, rdi
    rax = t138;

    // 0x1816512c5: lea r8, [rcx + rax*2]
    r8 = t139;

    // 0x1816512c9: lea rdx, [r12 + rdi]
    rdx = t140;

    // 0x1816512cd: mov rsi, rdx
    rsi = v12996;

    // 0x1816512d0: sub rdx, r8
    rdx = t141;

    // 0x1816512d3: mov r8, r12
    r8 = v12972;

    // 0x1816512da: mov rcx, rdi
    rcx = v12976;

    // 0x1816512dd: shr rdi, 0x23
    rdi = t142;

    // 0x1816512e1: and edi, r8d
    rdi = t143;

    // 0x1816512e4: or r14, qword ptr [rbp - 0x30]
    r14 = v9886;

    // 0x1816512e8: or r14, qword ptr [rbp - 0x20]
    r14 = v11752;

    // 0x1816512ec: mov rbx, r14
    rbx = v13041;

    // 0x1816512f3: mov rax, r12
    rax = v12972;

    // 0x181651303: and rsi, r8
    rsi = t144;

    // 0x181651306: shr rcx, 0x24
    rcx = t145;

    // 0x18165130a: mov r9, r12
    r9 = v12972;

    // 0x181651314: adc r9d, ecx
    r9 = t146;

    // 0x181651317: and rdx, r8
    rdx = t147;

    // 0x18165131d: sbb r9d, edi
    r9 = t148;

    // 0x181651320: shl r9, 0x24
    r9 = t149;

    // 0x181651324: add r9, rdx
    r9 = t150;

    // 0x181651327: add r9, r13
    r9 = v13136;

    // 0x18165132a: sub r9, rbx
    r9 = v13144;

    // 0x181651346: mov rax, r11
    rax = v12948;

    // 0x181651349: sub rax, rbx
    rax = v13185;

    // 0x18165134c: sub rax, r9
    rax = v13187;

    // 0x18165134f: add rbx, rcx
    rbx = v13166;

    // 0x181651352: add rbx, r9
    rbx = v13160;

    // 0x181651355: mov r11, qword ptr [rbp - 0x18]
    r11 = v12387;

    // 0x18165135d: add rbx, rax
    rbx = v13221;

    // 0x181651360: mov rax, qword ptr [rbp - 0x108]
    rax = v10358;

    // 0x181651367: mov rcx, qword ptr [rbp - 8]
    rcx = v10350;

    // 0x181651383: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8455;

    // 0x18165138a: sub rsi, rax
    rsi = t151;

    // 0x181651397: lea r9, [rsi + rcx]
    r9 = t152;

    // 0x1816513a3: mov rdi, qword ptr [rbp - 0x10]
    rdi = v10441;

    // 0x1816513b8: mov rdx, qword ptr [rbp - 0x110]
    rdx = v10507;

    // 0x1816513ca: sub rcx, r9
    rcx = v13273;

    // 0x1816513d0: mov r10, rdx
    r10 = v13349;

    // 0x1816513d3: mov rdx, rcx
    rdx = v13341;

    // 0x1816513d6: add rcx, rsi
    rcx = t153;

    // 0x1816513df: add r9, rax
    r9 = v13256;

    // 0x1816513e5: mov r12, qword ptr [rbp - 0xd0]
    r12 = v12420;

    // 0x1816513f0: sub r10, rdx
    r10 = v13377;

    // 0x1816513f3: sub rcx, rdx
    rcx = v13361;

    // 0x1816513f6: add r9, rdx
    r9 = v13385;

    // 0x1816513f9: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v12319;

    // 0x181651404: sub rcx, r10
    rcx = v13415;

    // 0x181651407: add r9, r10
    r9 = v13423;

    // 0x18165141b: mov r8, r11
    r8 = v13219;

    // 0x18165141e: add rax, rcx
    rax = v13455;

    // 0x181651425: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8395;

    // 0x181651434: mov r10, qword ptr [rbp - 0xc0]
    r10 = v10925;

    // 0x18165143e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v8485;

    // 0x181651445: sub r10, rsi
    r10 = t154;

    // 0x181651448: mov rax, qword ptr [rbp - 0x90]
    rax = v8498;

    // 0x18165144f: mov r9, qword ptr [rbp - 0xa0]
    r9 = v9869;

    // 0x181651456: sub rax, r9
    rax = v13526;

    // 0x181651459: mov r11, qword ptr [rbp - 0xd8]
    r11 = v12469;

    // 0x181651464: add rax, r9
    rax = v13528;

    // 0x181651475: mov rax, rsi
    rax = v13516;

    // 0x181651478: sub r9, rsi
    r9 = t154;

    // 0x18165147b: sub r9, r10
    r9 = v13576;

    // 0x181651482: add r9, r10
    r9 = v13570;

    // 0x181651485: add rax, r9
    rax = v13574;

    // 0x18165148f: add r9, rax
    r9 = v13604;

    // 0x181651492: mov rax, qword ptr [rbp - 0x150]
    rax = v8511;

    // 0x181651499: add rax, r13
    rax = v12938;

    // 0x1816514a0: mov rcx, qword ptr [rbp - 0x10]
    rcx = v13306;

    // 0x1816514a4: add rcx, r13
    rcx = v13646;

    // 0x1816514a7: sub rcx, r14
    rcx = v13648;

    // 0x1816514ae: add r13, qword ptr [rbp - 0x80]
    r13 = v9042;

    // 0x1816514b2: sub r13, r14
    r13 = v13668;

    // 0x1816514b5: sub rax, r14
    rax = v13634;

    // 0x1816514b8: add r14, qword ptr [rbp - 0x40]
    r14 = v13166;

    // 0x1816514bc: sub r13, rcx
    r13 = v13676;

    // 0x1816514bf: sub rax, rcx
    rax = v13684;

    // 0x1816514c2: add r14, rcx
    r14 = v13664;

    // 0x1816514c9: mov r12, rdi
    r12 = v13431;

    // 0x1816514cc: sub rax, r13
    rax = v13708;

    // 0x1816514cf: add r14, r13
    r14 = v13724;

    // 0x1816514d6: add r14, rax
    r14 = v13746;

    // 0x1816514d9: mov rax, qword ptr [rbp - 0x160]
    rax = v8524;

    // 0x1816514e0: mov rcx, qword ptr [rbp - 0x48]
    rcx = v9418;

    // 0x1816514e4: sub rcx, rax
    rcx = t155;

    // 0x1816514eb: add rcx, rax
    rcx = v13758;

    // 0x181651512: mov rax, qword ptr [rbp - 0x148]
    rax = v8376;

    // 0x181651524: mov r13, rax
    r13 = v13814;

    // 0x181651527: mov r15, rax
    r15 = v13814;

    // 0x181651534: mov r11, rcx
    r11 = v13804;

    // 0x181651552: mov rsi, r15
    rsi = v13836;

    // 0x181651555: mov r13, r15
    r13 = v13836;

    // 0x181651567: mov rdi, qword ptr [rbp - 0x158]
    rdi = v8300;

    // 0x18165156e: mov r15, qword ptr [rbp - 0x38]
    r15 = v12389;

    // 0x181651575: mov r10, qword ptr [rbp - 0x28]
    r10 = v12504;

    // 0x18165157d: mov r8, qword ptr [rbp - 0x78]
    r8 = v12832;

    // 0x181651589: mov r8, qword ptr [rbp - 8]
    r8 = v13469;

    // 0x18165159b: mov r8, qword ptr [rbp - 0x90]
    r8 = v13544;

    // 0x1816515b0: mov r8, qword ptr [rbp - 0x48]
    r8 = v13774;

    // 0x1816515bb: mov rbx, rdi
    rbx = v13958;

    // 0x1816515e2: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8337;

    // 0x1816515fd: add rcx, rdi
    rcx = v14134;

    // 0x181651600: mov r8, qword ptr [rbp - 0x60]
    r8 = v11313;

    // 0x181651604: imul rcx, r8
    rcx = v14149;

    // 0x181651608: mov rdx, qword ptr [rbp - 0x68]
    rdx = v11386;

    // 0x18165161c: mov rdi, qword ptr [rbp - 0x30]
    rdi = v9886;

    // 0x181651624: add rax, rcx
    rax = v14159;

    // 0x181651627: mov rdx, qword ptr [rbp - 0x58]
    rdx = v11781;

    // 0x18165163b: mov r9, qword ptr [rbp - 0x20]
    r9 = v11752;

    // 0x181651643: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12216;

    // 0x18165164d: sub rdx, rcx
    rdx = v14225;

    // 0x181651650: mov r10, rdx
    r10 = v14233;

    // 0x181651663: add rax, rcx
    rax = v14253;

    // 0x181651666: mov r10, qword ptr [rbp - 0xf8]
    r10 = v12163;

    // 0x181651671: add rax, rdx
    rax = v14261;

    // 0x18165168e: mov r11, qword ptr [rbp - 0x18]
    r11 = v12387;

    // 0x181651696: add rdx, rcx
    rdx = v14295;

    // 0x1816516a0: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8755;

    // 0x1816516a7: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11187;

    // 0x1816516bf: mov rcx, rsi
    rcx = v14122;

    // 0x1816516c8: mov rdx, rcx
    rdx = v14364;

    // 0x1816516d8: add rcx, rax
    rcx = v14376;

    // 0x1816516ec: imul rax, r8
    rax = v14403;

    // 0x1816516fa: imul rdx, r8
    rdx = v14409;

    // 0x18165170f: sub rdx, rcx
    rdx = v14411;

    // 0x181651723: sub rdx, rsi
    rdx = v14429;

    // 0x181651739: sub rdx, r8
    rdx = v14451;

    // 0x18165174d: sub rdx, r9
    rdx = v14467;

    // 0x181651757: sub rdx, rdi
    rdx = v14489;

    // 0x18165176e: add rax, rcx
    rax = v14531;

    // 0x181651771: add rax, rsi
    rax = v14539;

    // 0x181651774: add rax, r8
    rax = v14547;

    // 0x181651777: add rax, r9
    rax = v14555;

    // 0x18165177a: add rax, rdi
    rax = v14563;

    // 0x18165177d: add rax, r10
    rax = v14571;

    // 0x181651790: mov r12, rbx
    r12 = v14071;

    // 0x18165179a: pop rbp
    rbp = v8310;

    // 0x1803bc64d: mov rbp, qword ptr [r12 + 0x1a0]
    rbp = v14384;

    // 0x1803bc655: mov rax, qword ptr [r12 + 0x170]
    rax = v13750;

    // 0x1803bc65d: mov rbx, qword ptr [r12 + 0x80]
    rbx = v14010;

    // 0x1803bc665: mov rcx, qword ptr [r12 + 0x198]
    rcx = v14309;

    // 0x1803bc66d: lock cmpxchg qword ptr [rcx], rbx
    rax = v14621;

    // 0x181622596: mov rax, qword ptr [r12]
    rax = v13960;

    // 0x180fb310b: mov rbp, rsp
    rbp = v14753;

    // 0x180fb3115: mov rax, qword ptr [r12]
    rax = v14693;

    // 0x180fb3120: mov rdx, qword ptr [r12 + 0x1a8]
    rdx = v14714;

    // 0x180fb316b: mov rdi, rcx
    rdi = v14867;

    // 0x180fb3172: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2398;

    // 0x180fb31ab: imul rsi, rdi
    rsi = v14923;

    // 0x180fb31b9: mov rcx, rdx
    rcx = v14937;

    // 0x180fb31cf: mov rcx, qword ptr [r12 + 8]
    rcx = v13973;

    // 0x180fb31de: mov rcx, qword ptr [r12 + 0x38]
    rcx = v13986;

    // 0x180fb31ea: imul rdi, r11
    rdi = v14965;

    // 0x180fb31f1: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2234;

    // 0x180fb31fd: mov r13, qword ptr [r12 + 0x78]
    r13 = v13225;

    // 0x180fb3206: mov rcx, qword ptr [r12 + 0x80]
    rcx = v14010;

    // 0x180fb3215: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v13624;

    // 0x180fb3224: mov rcx, qword ptr [r12 + 0xf8]
    rcx = v8023;

    // 0x180fb3233: mov rsi, qword ptr [r12 + 0x170]
    rsi = v13750;

    // 0x180fb3242: mov rcx, qword ptr [r12 + 0x178]
    rcx = v14058;

    // 0x180fb3260: mov rcx, qword ptr [r12 + 0x198]
    rcx = v14642;

    // 0x180fb3284: mov r15, qword ptr [rcx + rax]
    r15 = v12216;

    // 0x180fb32ae: mov rax, r15
    rax = v15155;

    // 0x180fb32b5: mov r10, rbx
    r10 = v15159;

    // 0x180fb32e5: mov r8, r15
    r8 = v15155;

    // 0x180fb32ec: mov r14, rbx
    r14 = v15159;

    // 0x180fb3337: mov r14, r15
    r14 = v15155;

    // 0x180fb333e: mov r8, r15
    r8 = v15155;

    // 0x180fb3352: lea r9, [r15 + rdi]
    r9 = v15155;

    // 0x180fb335d: mov rax, rdi
    rax = v15414;

    // 0x180fb337b: mov rax, qword ptr [rbp - 8]
    rax = v14867;

    // 0x180fb338a: mov r8, r13
    r8 = v15498;

    // 0x180fb3390: add rsi, r14
    rsi = v15381;

    // 0x180fb3393: sub r8, r14
    r8 = v15502;

    // 0x180fb3396: imul r8, r11
    r8 = v15518;

    // 0x180fb33ac: mov r15, qword ptr [rbp - 0x28]
    r15 = v14788;

    // 0x180fb33d0: imul r9, rax
    r9 = v15573;

    // 0x180fb33f1: imul r8, r11
    r8 = v15603;

    // 0x180fb3402: mov r9, qword ptr [rdx + rsi]
    r9 = v12216;

    // 0x180fb341a: mov rsi, qword ptr [rbp - 0xe8]
    rsi = v15027;

    // 0x180fb3444: mov r8, rsi
    r8 = v15656;

    // 0x180fb3454: mov rdx, rax
    rdx = v15652;

    // 0x180fb3466: imul r14, rax
    r14 = v15674;

    // 0x180fb346d: imul r14, r11
    r14 = v15748;

    // 0x180fb3475: imul rsi, rax
    rsi = v15703;

    // 0x180fb3480: imul rsi, r11
    rsi = v15786;

    // 0x180fb34ca: mov r14, r8
    r14 = v15699;

    // 0x180fb34e5: imul r8, rax
    r8 = v15908;

    // 0x180fb34ec: imul r8, r11
    r8 = v15920;

    // 0x180fb3506: mov rsi, r9
    rsi = v15641;

    // 0x180fb3527: mov r8, r9
    r8 = v15641;

    // 0x180fb3560: mov rsi, rax
    rsi = v16118;

    // 0x180fb3563: mov rcx, r9
    rcx = v15641;

    // 0x180fb3573: add rdi, r9
    rdi = v15641;

    // 0x180fb358e: mov r8, r9
    r8 = v16183;

    // 0x180fb35b8: imul rdx, qword ptr [rbp - 0xd8]
    rdx = v16219;

    // 0x180fb35cd: mov r13, qword ptr [rbp - 0x80]
    r13 = v15530;

    // 0x180fb35da: mov rdi, rdx
    rdi = v16221;

    // 0x180fb35f7: imul r10, qword ptr [rbp - 0x10]
    r10 = v16211;

    // 0x180fb3609: sub r10, r8
    r10 = v16313;

    // 0x180fb360c: imul r10, r11
    r10 = v16321;

    // 0x180fb3619: mov rsi, rdi
    rsi = v16251;

    // 0x180fb36d3: mov rcx, qword ptr [rbp - 0x28]
    rcx = v14788;

    // 0x180fb3712: mov rcx, rdi
    rcx = v16719;

    // 0x180fb372a: mov r8, rdi
    r8 = v16719;

    // 0x180fb373c: mov r12, r8
    r12 = v16772;

    // 0x180fb3789: mov r12, qword ptr [rbp - 0x28]
    r12 = v14788;

    // 0x180fb37b9: mov r8, qword ptr [rbp - 0x40]
    r8 = v15040;

    // 0x180fb37c4: mov rdi, qword ptr [rbp - 0x48]
    rdi = v15756;

    // 0x180fb37d4: movsd xmm1, qword ptr [rbp - 0x90]
    zmm1 = 0x0;

    // 0x180fb37dc: movlhps xmm0, xmm1
    zmm0 = 0x0;

    // 0x180fb37df: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v15794;

    // 0x180fb37ea: mov rdi, qword ptr [rbp - 0x88]
    rdi = v15928;

    // 0x180fb382e: mov rdx, qword ptr [rbp - 8]
    rdx = v14867;

    // 0x180fb3856: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v14882;

    // 0x180fb3893: mov r10, rdi
    r10 = v17286;

    // 0x180fb3896: xor r10, r9
    r10 = v17290;

    // 0x180fb389d: mov rcx, r10
    rcx = v17301;

    // 0x180fb38a4: mov r8, r10
    r8 = v17301;

    // 0x180fb38b8: mov rbx, rdi
    rbx = v17286;

    // 0x180fb38bb: xor rbx, r11
    rbx = v17330;

    // 0x180fb38c2: mov rcx, rbx
    rcx = v17341;

    // 0x180fb38c9: mov r12, rbx
    r12 = v17341;

    // 0x180fb3902: mov r9, rdi
    r9 = v17286;

    // 0x180fb3905: xor r9, r8
    r9 = v17419;

    // 0x180fb390c: mov rcx, r9
    rcx = v17430;

    // 0x180fb3913: mov r10, r9
    r10 = v17430;

    // 0x180fb394d: mov r9, rdi
    r9 = v17286;

    // 0x180fb3950: xor r9, r8
    r9 = v17513;

    // 0x180fb3957: mov rcx, r9
    rcx = v17524;

    // 0x180fb395e: mov r10, r9
    r10 = v17524;

    // 0x180fb3997: mov r9, qword ptr [rbp - 0x28]
    r9 = v14788;

    // 0x180fb39bb: mov r8, r9
    r8 = v17609;

    // 0x180fb39cf: imul r10, qword ptr [rbp - 0x10]
    r10 = v17657;

    // 0x180fb39dc: mov rsi, r14
    rsi = v17256;

    // 0x180fb39e9: mov r11, r9
    r11 = v17688;

    // 0x180fb39ec: sub r11, r15
    r11 = v17696;

    // 0x180fb39ef: add r15, r14
    r15 = v17256;

    // 0x180fb39fa: add rsi, rcx
    rsi = v17684;

    // 0x180fb39fd: sub r9, rcx
    r9 = v17688;

    // 0x180fb3a00: sub r10, rcx
    r10 = v17665;

    // 0x180fb3a03: imul r9, rdx
    r9 = v17737;

    // 0x180fb3a35: mov rax, qword ptr [rbp - 0xd0]
    rax = v15118;

    // 0x180fb3a3c: mov rcx, rax
    rcx = v17805;

    // 0x180fb3a43: add rdx, rcx
    rdx = v17795;

    // 0x180fb3a54: mov r9, qword ptr [rbp - 0x58]
    r9 = v15155;

    // 0x180fb3a58: mov rsi, r9
    rsi = v17834;

    // 0x180fb3a62: mov rcx, rsi
    rcx = v17845;

    // 0x180fb3a69: mov rbx, rsi
    rbx = v17845;

    // 0x180fb3a76: mov r15, rbx
    r15 = v17874;

    // 0x180fb3a83: mov r14, r9
    r14 = v17834;

    // 0x180fb3a8d: mov rcx, r14
    rcx = v17894;

    // 0x180fb3a94: mov rsi, r14
    rsi = v17894;

    // 0x180fb3ab3: mov rbx, r9
    rbx = v17834;

    // 0x180fb3abd: mov rcx, rbx
    rcx = v17949;

    // 0x180fb3ac4: mov r14, rbx
    r14 = v17949;

    // 0x180fb3af6: mov rbx, r9
    rbx = v17834;

    // 0x180fb3b00: mov rcx, rbx
    rcx = v18027;

    // 0x180fb3b07: mov r14, rbx
    r14 = v18027;

    // 0x180fb3b28: mov rbx, rcx
    rbx = v18076;

    // 0x180fb3b32: imul r11, qword ptr [rbp - 8]
    r11 = v17698;

    // 0x180fb3b4a: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14848;

    // 0x180fb3b4e: imul r10, rcx
    r10 = v17776;

    // 0x180fb3b64: mov rax, qword ptr [rbp - 0x18]
    rax = v17813;

    // 0x180fb3b68: imul rax, rcx
    rax = v18131;

    // 0x180fb3b6c: add rax, r8
    rax = v18133;

    // 0x180fb3b73: mov rax, r15
    rax = v17923;

    // 0x180fb3b90: mov rcx, rbx
    rcx = v18083;

    // 0x180fb3bab: mov rcx, r9
    rcx = v18213;

    // 0x180fb3bae: mov rdx, r9
    rdx = v18213;

    // 0x180fb3bb5: mov rax, r9
    rax = v18213;

    // 0x180fb3bbf: mov rcx, qword ptr [rbp - 0x30]
    rcx = v16125;

    // 0x180fb3bc3: mov r9, qword ptr [rbp - 0x70]
    r9 = v16284;

    // 0x180fb3bc7: add rcx, r9
    rcx = v18244;

    // 0x180fb3bca: mov r9, qword ptr [rbp - 0x78]
    r9 = v16329;

    // 0x180fb3bfd: xor rdi, rax
    rdi = v18312;

    // 0x180fb3c04: mov rcx, rdi
    rcx = v18321;

    // 0x180fb3c0b: mov rdx, rdi
    rdx = v18321;

    // 0x180fb3c15: mov rcx, qword ptr [rbp - 0x10]
    rcx = v17706;

    // 0x180fb3c36: mov rax, rdx
    rax = v18392;

    // 0x180fb3c39: sub rax, r15
    rax = v18414;

    // 0x180fb3c4e: add r12, r15
    r12 = v18410;

    // 0x180fb3c5b: mov rax, qword ptr [rbp - 0x60]
    rax = v14973;

    // 0x180fb3c5f: mov r8, rax
    r8 = v18448;

    // 0x180fb3c62: xor r8, rsi
    r8 = t156;

    // 0x180fb3c65: imul r8, rsi
    r8 = t157;

    // 0x180fb3c69: mov rcx, r8
    rcx = v18459;

    // 0x180fb3c6c: shr rcx, 0x3c
    rcx = t158;

    // 0x180fb3c70: mov rdi, r8
    rdi = v18459;

    // 0x180fb3c73: shr rdi, 0x20
    rdi = t159;

    // 0x180fb3c77: shr rdi, cl
    rdi = t160;

    // 0x180fb3c84: mov rbx, rax
    rbx = v18448;

    // 0x180fb3c87: mov rdx, rax
    rdx = v18448;

    // 0x180fb3c8a: xor rbx, r11
    rbx = t161;

    // 0x180fb3c8d: imul rbx, r11
    rbx = t162;

    // 0x180fb3c91: mov rcx, rbx
    rcx = v18501;

    // 0x180fb3c94: shr rcx, 0x3c
    rcx = t163;

    // 0x180fb3c98: mov rax, rbx
    rax = v18501;

    // 0x180fb3c9b: shr rax, 0x20
    rax = t164;

    // 0x180fb3c9f: shr rax, cl
    rax = t165;

    // 0x180fb3ca2: xor rdi, r8
    rdi = t166;

    // 0x180fb3ca5: imul rdi, rsi
    rdi = t167;

    // 0x180fb3ca9: xor rax, rbx
    rax = t168;

    // 0x180fb3cac: imul rax, r11
    rax = t169;

    // 0x180fb3cb0: xor rdi, rax
    rdi = t170;

    // 0x180fb3cbd: xor rsi, rdi
    rsi = t171;

    // 0x180fb3cca: mov r8, rdx
    r8 = v18492;

    // 0x180fb3ccd: xor r8, rdi
    r8 = t172;

    // 0x180fb3cd0: imul r8, rdi
    r8 = t173;

    // 0x180fb3cd4: mov rcx, r8
    rcx = v18579;

    // 0x180fb3cd7: shr rcx, 0x3c
    rcx = t174;

    // 0x180fb3cdb: mov r11, r8
    r11 = v18579;

    // 0x180fb3cde: shr r11, 0x20
    r11 = t175;

    // 0x180fb3ce2: shr r11, cl
    r11 = t176;

    // 0x180fb3ce5: xor r11, r8
    r11 = t177;

    // 0x180fb3ce8: imul r11, rdi
    r11 = t178;

    // 0x180fb3cec: xor r11, rax
    r11 = t179;

    // 0x180fb3cf9: xor rdi, r11
    rdi = t180;

    // 0x180fb3d06: mov r11, rdx
    r11 = v18492;

    // 0x180fb3d09: mov r9, rdx
    r9 = v18492;

    // 0x180fb3d0c: xor r11, r8
    r11 = t181;

    // 0x180fb3d0f: imul r11, r8
    r11 = t182;

    // 0x180fb3d13: mov rcx, r11
    rcx = v18648;

    // 0x180fb3d16: shr rcx, 0x3c
    rcx = t183;

    // 0x180fb3d1a: mov rbx, r11
    rbx = v18648;

    // 0x180fb3d1d: shr rbx, 0x20
    rbx = t184;

    // 0x180fb3d21: shr rbx, cl
    rbx = t185;

    // 0x180fb3d24: or rdi, rsi
    rdi = t186;

    // 0x180fb3d27: xor rbx, r11
    rbx = t187;

    // 0x180fb3d2a: imul rbx, r8
    rbx = t188;

    // 0x180fb3d2e: xor rbx, rax
    rbx = t189;

    // 0x180fb3d3b: xor rcx, rbx
    rcx = t190;

    // 0x180fb3d3e: mov rdx, qword ptr [rbp - 8]
    rdx = v14867;

    // 0x180fb3d47: mov r15, r12
    r15 = v18438;

    // 0x180fb3d5b: or rcx, rdi
    rcx = t191;

    // 0x180fb3d5e: sete r8b
    r8 = t192;

    // 0x180fb3d6c: mov rdi, r9
    rdi = v18639;

    // 0x180fb3d6f: xor rdi, rsi
    rdi = t193;

    // 0x180fb3d72: imul rdi, rsi
    rdi = t194;

    // 0x180fb3d76: mov rcx, rdi
    rcx = v18776;

    // 0x180fb3d79: shr rcx, 0x3c
    rcx = t195;

    // 0x180fb3d7d: mov r11, rdi
    r11 = v18776;

    // 0x180fb3d80: shr r11, 0x20
    r11 = t196;

    // 0x180fb3d84: shr r11, cl
    r11 = t197;

    // 0x180fb3d87: xor r11, rdi
    r11 = t198;

    // 0x180fb3d8a: imul r11, rsi
    r11 = t199;

    // 0x180fb3d8e: xor r11, rax
    r11 = t200;

    // 0x180fb3d98: mov rdi, r11
    rdi = v18816;

    // 0x180fb3d9b: sub rdi, r12
    rdi = v18834;

    // 0x180fb3d9e: sub rdi, r15
    rdi = v18836;

    // 0x180fb3dbe: mov rbx, rsi
    rbx = v18856;

    // 0x180fb3dc1: xor rbx, r11
    rbx = v18860;

    // 0x180fb3dc8: mov rcx, rbx
    rcx = v18871;

    // 0x180fb3dcf: mov rax, rbx
    rax = v18871;

    // 0x180fb3de3: add r13, rdi
    r13 = t201;

    // 0x180fb3df7: mov r11, rsi
    r11 = v18856;

    // 0x180fb3dfa: xor r11, rdi
    r11 = v18921;

    // 0x180fb3e01: mov rcx, r11
    rcx = v18932;

    // 0x180fb3e08: mov rbx, r11
    rbx = v18932;

    // 0x180fb3e19: and r8d, edx
    r8 = t202;

    // 0x180fb3e20: imul r13, r8
    r13 = t203;

    // 0x180fb3e24: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v14775;

    // 0x180fb3e2b: lea rdi, [r12 + rcx]
    rdi = v18995;

    // 0x180fb3e2f: lea r11, [r15 + r13]
    r11 = v18991;

    // 0x180fb3e33: add rdi, r11
    rdi = t204;

    // 0x180fb3e5c: mov rdx, rsi
    rdx = v18856;

    // 0x180fb3e5f: xor rdx, rbx
    rdx = v19045;

    // 0x180fb3e66: mov rcx, rdx
    rcx = v19056;

    // 0x180fb3e6d: mov r8, rdx
    r8 = v19056;

    // 0x180fb3e77: mov rcx, qword ptr [rbp - 0x68]
    rcx = v17757;

    // 0x180fb3e7b: mov r9, qword ptr [rbp - 0x18]
    r9 = v18137;

    // 0x180fb3ead: mov r8, rsi
    r8 = v18856;

    // 0x180fb3eb0: xor r8, rdx
    r8 = v19147;

    // 0x180fb3eb7: mov rcx, r8
    rcx = v19158;

    // 0x180fb3ebe: mov r10, r8
    r10 = v19158;

    // 0x180fb3efc: mov r10, rcx
    r10 = v19252;

    // 0x180fb3f09: mov r8, rsi
    r8 = v18856;

    // 0x180fb3f0c: xor r8, rdx
    r8 = v19261;

    // 0x180fb3f13: mov rcx, r8
    rcx = v19272;

    // 0x180fb3f1a: mov r9, r8
    r9 = v19272;

    // 0x180fb3f2e: sub r9, r12
    r9 = v19312;

    // 0x180fb3f31: sub r9, r15
    r9 = v19319;

    // 0x180fb3f34: sub r9, r13
    r9 = t205;

    // 0x180fb3f41: add rax, r9
    rax = t206;

    // 0x180fb3f44: add r12, r11
    r12 = v18999;

    // 0x180fb3f4b: mov r13, r10
    r13 = v19259;

    // 0x180fb3f4e: add rdi, rax
    rdi = v19001;

    // 0x180fb3f51: add r12, rax
    r12 = v19353;

    // 0x180fb3f54: mov rax, qword ptr [rbp - 0x28]
    rax = v14788;

    // 0x180fb3f58: mov rcx, qword ptr [rbp - 0x38]
    rcx = v14848;

    // 0x180fb3f6f: mov rbx, qword ptr [rbp - 0xa8]
    rbx = v15131;

    // 0x180fb3f76: mov rdx, rbx
    rdx = v19405;

    // 0x180fb3f79: xor rdx, r11
    rdx = v19403;

    // 0x180fb3f80: mov rcx, rdx
    rcx = v19416;

    // 0x180fb3f87: mov r10, rdx
    r10 = v19416;

    // 0x180fb3f9e: mov r8, rbx
    r8 = v19405;

    // 0x180fb3fa1: xor r8, rdx
    r8 = v19452;

    // 0x180fb3fa8: mov rcx, r8
    rcx = v19463;

    // 0x180fb3faf: mov r9, r8
    r9 = v19463;

    // 0x180fb3fd1: mov r8, rbx
    r8 = v19405;

    // 0x180fb3fd4: xor r8, rdx
    r8 = v19514;

    // 0x180fb3fdb: mov rcx, r8
    rcx = v19525;

    // 0x180fb3fe2: mov r11, r8
    r11 = v19525;

    // 0x180fb401d: mov r11, rbx
    r11 = v19405;

    // 0x180fb4020: xor r11, rdx
    r11 = v19597;

    // 0x180fb4027: mov rcx, r11
    rcx = v19608;

    // 0x180fb402e: mov r8, r11
    r8 = v19608;

    // 0x180fb4059: sub rdx, r12
    rdx = t207;

    // 0x180fb405f: imul rdx, rax
    rdx = v19666;

    // 0x180fb4063: mov r8, rax
    r8 = v19674;

    // 0x180fb406a: add rdi, rdx
    rdi = t208;

    // 0x180fb407b: add rdx, r12
    rdx = t209;

    // 0x180fb4088: sub rax, rdx
    rax = t210;

    // 0x180fb408b: imul rax, rcx
    rax = v19736;

    // 0x180fb408f: mov r10, rcx
    r10 = v19719;

    // 0x180fb4099: add rax, rdi
    rax = t211;

    // 0x180fb40aa: mov rdx, rsi
    rdx = v18856;

    // 0x180fb40ad: xor rdx, rax
    rdx = v19780;

    // 0x180fb40b4: mov rcx, rdx
    rcx = v19791;

    // 0x180fb40bb: mov r15, rdx
    r15 = v19791;

    // 0x180fb40d6: xor rsi, rax
    rsi = v19831;

    // 0x180fb40dd: mov rcx, rsi
    rcx = v19840;

    // 0x180fb40e4: mov r9, rsi
    r9 = v19840;

    // 0x180fb40f5: mov rsi, qword ptr [rbp - 0x10]
    rsi = v18973;

    // 0x180fb40f9: mov rax, rsi
    rax = v19880;

    // 0x180fb40fc: mov rdi, qword ptr [rbp - 0x60]
    rdi = v14973;

    // 0x180fb4100: imul rax, rdi
    rax = t212;

    // 0x180fb410e: imul rcx, rax
    rcx = t213;

    // 0x180fb411c: imul r14, rax
    r14 = t214;

    // 0x180fb4120: mov rbx, r9
    rbx = v19876;

    // 0x180fb4140: add rcx, rdi
    rcx = t215;

    // 0x180fb4143: mov rdx, rax
    rdx = v19922;

    // 0x180fb4146: sub rdx, rdi
    rdx = t216;

    // 0x180fb4149: add rdx, r14
    rdx = t217;

    // 0x180fb4154: add rcx, rdx
    rcx = v19930;

    // 0x180fb4157: sub r14, rdx
    r14 = v19898;

    // 0x180fb415a: or r10, r8
    r10 = v19748;

    // 0x180fb415d: imul r14, r10
    r14 = v19979;

    // 0x180fb4165: add r14, rcx
    r14 = t218;

    // 0x180fb416c: mov rcx, rsi
    rcx = v19880;

    // 0x180fb416f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v15002;

    // 0x180fb4176: imul rcx, rsi
    rcx = t219;

    // 0x180fb4184: imul rdx, rcx
    rdx = t220;

    // 0x180fb4192: imul rdi, rcx
    rdi = t221;

    // 0x180fb4196: add rdx, rsi
    rdx = t222;

    // 0x180fb4199: sub rax, rsi
    rax = t223;

    // 0x180fb419c: add rax, rdi
    rax = t224;

    // 0x180fb41a3: add rdx, rax
    rdx = v20048;

    // 0x180fb41a6: sub rdi, rax
    rdi = v20044;

    // 0x180fb41a9: imul rdi, r10
    rdi = v20084;

    // 0x180fb41ad: add rdi, rdx
    rdi = t225;

    // 0x180fb41b7: mov r13, qword ptr [rbp - 0x58]
    r13 = v18363;

    // 0x180fb41bb: mov rax, r13
    rax = v20115;

    // 0x180fb41be: mov r11, qword ptr [rbp - 0x40]
    r11 = v15040;

    // 0x180fb41ec: mov r12, qword ptr [rbp - 0x28]
    r12 = v14788;

    // 0x180fb4200: mov rcx, rdx
    rcx = v20133;

    // 0x180fb4203: sub rcx, r11
    rcx = v20158;

    // 0x180fb4206: add rdi, rcx
    rdi = v20150;

    // 0x180fb4209: mov r14, qword ptr [rbp - 0x48]
    r14 = v17600;

    // 0x180fb4211: sub rdx, rdi
    rdx = v20133;

    // 0x180fb4214: mov rcx, rdx
    rcx = v20182;

    // 0x180fb4217: sub rcx, r11
    rcx = v20190;

    // 0x180fb421a: add rcx, qword ptr [rbp - 0x138]
    rcx = v15079;

    // 0x180fb422b: add rsi, rdx
    rsi = v20208;

    // 0x180fb422e: mov r10, qword ptr [rbp - 0x30]
    r10 = v18732;

    // 0x180fb4232: imul rsi, r10
    rsi = v20210;

    // 0x180fb4244: add rax, rdx
    rax = v20182;

    // 0x180fb424a: imul rax, qword ptr [rbp - 0x10]
    rax = t226;

    // 0x180fb4252: sub rcx, rax
    rcx = t227;

    // 0x180fb4255: add rax, rsi
    rax = t228;

    // 0x180fb4258: add r8, r11
    r8 = v20119;

    // 0x180fb425b: add r8, rdi
    r8 = v20178;

    // 0x180fb425e: sub rdx, rax
    rdx = t229;

    // 0x180fb4261: add r8, rax
    r8 = v20266;

    // 0x180fb4264: mov rdi, qword ptr [rbp - 8]
    rdi = v19365;

    // 0x180fb426c: sub rdx, rcx
    rdx = v20290;

    // 0x180fb426f: add r8, rcx
    r8 = v20298;

    // 0x180fb4272: imul rdx, qword ptr [rbp - 0x20]
    rdx = v20312;

    // 0x180fb4277: add r8, rdx
    r8 = t230;

    // 0x180fb427e: mov rcx, r12
    rcx = v20139;

    // 0x180fb4294: mov r12, qword ptr [rbp - 0x50]
    r12 = v16346;

    // 0x180fb42b5: mov rsi, r13
    rsi = v20115;

    // 0x180fb42ca: add rax, rdx
    rax = v20405;

    // 0x180fb42e9: add rcx, rdx
    rcx = v20431;

    // 0x180fb4303: mov r11, qword ptr [rbp - 0xd8]
    r11 = v15053;

    // 0x180fb4314: mov r8, r14
    r8 = v20176;

    // 0x180fb4317: mov rdx, qword ptr [rbp - 0x10]
    rdx = v18973;

    // 0x180fb431b: or rdx, r10
    rdx = t231;

    // 0x180fb431e: sub r11, r12
    r11 = v20476;

    // 0x180fb4321: mov rcx, r11
    rcx = v20507;

    // 0x180fb4324: mov r14, r11
    r14 = v20507;

    // 0x180fb4327: imul rcx, rdx
    rcx = t232;

    // 0x180fb432b: sub rsi, r12
    rsi = v20484;

    // 0x180fb432e: sub rsi, rcx
    rsi = t233;

    // 0x180fb433b: add r11, rsi
    r11 = t234;

    // 0x180fb433e: mov rsi, r12
    rsi = v20492;

    // 0x180fb4341: add rsi, rax
    rsi = v20421;

    // 0x180fb4344: sub r14, rcx
    r14 = t235;

    // 0x180fb4347: add rsi, rcx
    rsi = t236;

    // 0x180fb434e: sub r14, r11
    r14 = v20559;

    // 0x180fb4351: add rsi, r11
    rsi = v20567;

    // 0x180fb4354: mov rcx, qword ptr [rbp - 0x20]
    rcx = v19987;

    // 0x180fb4358: imul r14, rcx
    r14 = v20579;

    // 0x180fb435c: add rsi, r14
    rsi = t237;

    // 0x180fb4363: mov r10, qword ptr [rbp - 0x110]
    r10 = v19032;

    // 0x180fb436e: mov rax, qword ptr [rbp - 0x108]
    rax = v19221;

    // 0x180fb4375: or rax, qword ptr [rbp - 0x158]
    rax = v20629;

    // 0x180fb4382: mov rax, qword ptr [rbp - 0x150]
    rax = v15066;

    // 0x180fb4389: mov rcx, qword ptr [rbp - 0x148]
    rcx = v15105;

    // 0x180fb4390: sub rax, rcx
    rax = t238;

    // 0x180fb4393: imul r10, rax
    r10 = v20656;

    // 0x180fb4397: add r10, rcx
    r10 = t239;

    // 0x180fb43a4: mov r12, qword ptr [rbp - 0xc8]
    r12 = v15092;

    // 0x180fb43b9: add r11, rax
    r11 = v20684;

    // 0x180fb43e0: sub rsi, r14
    rsi = v20706;

    // 0x180fb43f1: sub rcx, rsi
    rcx = v20720;

    // 0x180fb43f4: mov r13, rcx
    r13 = v20722;

    // 0x180fb43f7: sub r13, r12
    r13 = v20730;

    // 0x180fb4435: sub r13, r11
    r13 = v20740;

    // 0x180fb4438: sub rcx, r11
    rcx = v20722;

    // 0x180fb443b: sub rdi, r14
    rdi = v20797;

    // 0x180fb443e: add rsi, r14
    rsi = v20704;

    // 0x180fb4441: mov r11, qword ptr [rbp - 0x30]
    r11 = v18732;

    // 0x180fb4445: imul r13, r11
    r13 = v20805;

    // 0x180fb444f: add rsi, r13
    rsi = v20839;

    // 0x180fb4452: add rax, rcx
    rax = v20843;

    // 0x180fb4455: mov r9, qword ptr [rbp - 0x10]
    r9 = v18973;

    // 0x180fb4459: imul rax, r9
    rax = t240;

    // 0x180fb445d: sub rdi, rax
    rdi = t241;

    // 0x180fb4460: sub rcx, rax
    rcx = t242;

    // 0x180fb4463: add rsi, rax
    rsi = t243;

    // 0x180fb4466: mov r8, qword ptr [rbp - 8]
    r8 = v19365;

    // 0x180fb446e: sub rcx, rdi
    rcx = v20889;

    // 0x180fb4471: add rsi, rdi
    rsi = v20897;

    // 0x180fb447e: add rax, rsi
    rax = t244;

    // 0x180fb4481: mov rbx, qword ptr [rbp - 0x20]
    rbx = v19987;

    // 0x180fb4485: imul rcx, rbx
    rcx = v20911;

    // 0x180fb4489: add rax, rcx
    rax = t245;

    // 0x180fb448c: mov rsi, qword ptr [rbp - 0x70]
    rsi = v18292;

    // 0x180fb44a3: mov rdi, qword ptr [rbp - 0x90]
    rdi = v17580;

    // 0x180fb44ba: mov r12, qword ptr [rbp - 0x140]
    r12 = v14605;

    // 0x180fb44c1: mov rdi, qword ptr [rbp - 0x38]
    rdi = v19761;

    // 0x180fb44c9: mov rdi, qword ptr [rbp - 0x60]
    rdi = v20009;

    // 0x180fb44d2: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v20096;

    // 0x180fb44de: mov rdi, qword ptr [rbp - 0x40]
    rdi = v20332;

    // 0x180fb44e7: mov rdi, qword ptr [rbp - 0x50]
    rdi = v20601;

    // 0x180fb4509: or rdx, rbx
    rdx = t246;

    // 0x180fb450c: or rdx, r8
    rdx = v21097;

    // 0x180fb450f: or rdx, rsi
    rdx = t247;

    // 0x180fb452b: add rax, qword ptr [rbp - 0x80]
    rax = v18116;

    // 0x180fb4541: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v14775;

    // 0x180fb4560: mov r14, qword ptr [rbp - 0x58]
    r14 = v18363;

    // 0x180fb4572: imul rdx, r11
    rdx = v21190;

    // 0x180fb4586: sub rdi, rax
    rdi = v21156;

    // 0x180fb458c: mov r10, qword ptr [rbp - 0x48]
    r10 = v17600;

    // 0x180fb4594: add rax, rcx
    rax = v21232;

    // 0x180fb4597: sub rdi, rcx
    rdi = v21214;

    // 0x180fb45a4: sub rcx, rax
    rcx = v21252;

    // 0x180fb45a7: imul rcx, r11
    rcx = v21254;

    // 0x180fb45ab: add rax, rcx
    rax = v21262;

    // 0x180fb45be: mov rbx, r9
    rbx = v20875;

    // 0x180fb45c1: imul rcx, r9
    rcx = t248;

    // 0x180fb45c5: sub rdi, rcx
    rdi = t249;

    // 0x180fb45d2: add r8, rdi
    r8 = t250;

    // 0x180fb45d5: mov r15, qword ptr [rbp - 0x68]
    r15 = v19674;

    // 0x180fb45d9: imul r8, r15
    r8 = v21308;

    // 0x180fb45dd: sub rdi, r8
    rdi = t251;

    // 0x180fb45ea: add r9, rdi
    r9 = t252;

    // 0x180fb45ed: add rcx, rax
    rcx = t253;

    // 0x180fb45f0: add rcx, r8
    rcx = t254;

    // 0x180fb45fd: add rax, rcx
    rax = t255;

    // 0x180fb4600: mov r13, qword ptr [rbp - 0xa8]
    r13 = v19719;

    // 0x180fb4607: imul r9, r13
    r9 = v21332;

    // 0x180fb460b: add rax, r9
    rax = t256;

    // 0x180fb4623: add rax, qword ptr [rbp - 0x118]
    rax = t257;

    // 0x180fb4634: imul rcx, r11
    rcx = v21409;

    // 0x180fb4645: imul rax, rbx
    rax = t258;

    // 0x180fb4649: add rdx, rax
    rdx = t259;

    // 0x180fb465e: imul rax, r11
    rax = v21448;

    // 0x180fb4693: lea rdx, [rcx + rsi]
    rdx = v21485;

    // 0x180fb469b: sub rcx, rdx
    rcx = v21481;

    // 0x180fb46a2: sub rcx, r11
    rcx = v21493;

    // 0x180fb46af: add rdi, rcx
    rdi = v21513;

    // 0x180fb46b2: imul rdi, rbx
    rdi = t260;

    // 0x180fb46b6: sub rcx, rdi
    rcx = t261;

    // 0x180fb46c3: add r8, rcx
    r8 = t262;

    // 0x180fb46cb: sub rcx, r8
    rcx = v21527;

    // 0x180fb46d8: add r9, rcx
    r9 = t263;

    // 0x180fb46db: imul r9, r15
    r9 = v21559;

    // 0x180fb46df: sub rcx, r9
    rcx = t264;

    // 0x180fb46e2: add rcx, rsi
    rcx = t265;

    // 0x180fb46e5: imul rcx, r13
    rcx = v21579;

    // 0x180fb46e9: add rax, qword ptr [rbp - 0xe8]
    rax = v15027;

    // 0x180fb46f0: add rax, rdx
    rax = v21591;

    // 0x180fb46f3: add rax, r11
    rax = v21599;

    // 0x180fb46f6: add rax, rdi
    rax = t266;

    // 0x180fb46f9: add rax, r8
    rax = v21615;

    // 0x180fb46fc: add rax, r9
    rax = t267;

    // 0x180fb46ff: add rax, rcx
    rax = t268;

    // 0x180fb470c: add rcx, rax
    rcx = t269;

    // 0x180fb470f: add rcx, qword ptr [rbp - 0x38]
    rcx = t270;

    // 0x180fb471a: pop rbp
    rbp = v14619;

    // 0x1808b4d21: mov rbp, rsp
    rbp = v21678;

    // 0x1808b4d24: sub rsp, 0x150
    rsp = 0x7fff001fece0;

    // 0x1808b4d2b: mov r10, qword ptr [r12 + 0x50]
    r10 = v2234;

    // 0x1808b4d30: mov rax, qword ptr [r12 + 0x170]
    rax = v20943;

    // 0x1808b4d3c: mov r13, qword ptr [r12 + 0x198]
    r13 = v21372;

    // 0x1808b4d4e: xor rdx, r13
    rdx = t271;

    // 0x1808b4d51: mov ecx, eax
    rcx = t272;

    // 0x1808b4d5d: mov rsi, rcx
    rsi = v21727;

    // 0x1808b4d60: mov r9, rcx
    r9 = v21727;

    // 0x1808b4d63: xor rsi, rax
    rsi = t273;

    // 0x1808b4d66: imul rsi, rax
    rsi = t274;

    // 0x1808b4d6a: mov rcx, rsi
    rcx = v21742;

    // 0x1808b4d6d: shr rcx, 0x3c
    rcx = t275;

    // 0x1808b4d71: mov rdi, rsi
    rdi = v21742;

    // 0x1808b4d74: shr rdi, 0x20
    rdi = t276;

    // 0x1808b4d78: shr rdi, cl
    rdi = t277;

    // 0x1808b4d82: xor rdi, rsi
    rdi = t278;

    // 0x1808b4d85: imul rdi, rax
    rdi = t279;

    // 0x1808b4d89: mov r8, rdi
    r8 = v21780;

    // 0x1808b4d96: mov rsi, r9
    rsi = v21733;

    // 0x1808b4d99: xor rsi, rax
    rsi = t280;

    // 0x1808b4d9c: imul rsi, rax
    rsi = t281;

    // 0x1808b4da0: mov rcx, rsi
    rcx = v21797;

    // 0x1808b4da3: shr rcx, 0x3c
    rcx = t282;

    // 0x1808b4da7: mov rdi, rsi
    rdi = v21797;

    // 0x1808b4daa: shr rdi, 0x20
    rdi = t283;

    // 0x1808b4dae: shr rdi, cl
    rdi = t284;

    // 0x1808b4db1: xor rdi, rsi
    rdi = t285;

    // 0x1808b4db4: imul rdi, rax
    rdi = t286;

    // 0x1808b4db8: xor rdi, r8
    rdi = t287;

    // 0x1808b4dbb: mov r11, r8
    r11 = v21784;

    // 0x1808b4dc8: xor rax, rdi
    rax = t288;

    // 0x1808b4dd5: mov rdi, r9
    rdi = v21733;

    // 0x1808b4dd8: mov r14, r9
    r14 = v21733;

    // 0x1808b4ddf: xor rdi, r8
    rdi = t289;

    // 0x1808b4de2: imul rdi, r8
    rdi = t290;

    // 0x1808b4de6: mov rcx, rdi
    rcx = v21879;

    // 0x1808b4de9: shr rcx, 0x3c
    rcx = t291;

    // 0x1808b4ded: mov r9, rdi
    r9 = v21879;

    // 0x1808b4df0: shr r9, 0x20
    r9 = t292;

    // 0x1808b4df4: shr r9, cl
    r9 = t293;

    // 0x1808b4df7: mov rsi, rbx
    rsi = v21771;

    // 0x1808b4dfd: xor r9, rdi
    r9 = t294;

    // 0x1808b4e0a: sub rdi, rdx
    rdi = t295;

    // 0x1808b4e0d: imul r9, r8
    r9 = t296;

    // 0x1808b4e11: xor r9, r11
    r9 = t297;

    // 0x1808b4e22: xor rcx, r9
    rcx = t298;

    // 0x1808b4e27: or rcx, rax
    rcx = t299;

    // 0x1808b4e31: sete bl
    rbx = t300;

    // 0x1808b4e3e: mov r8, r14
    r8 = v21859;

    // 0x1808b4e41: xor r8, rax
    r8 = t301;

    // 0x1808b4e44: imul r8, rax
    r8 = t302;

    // 0x1808b4e48: mov rcx, r8
    rcx = v22004;

    // 0x1808b4e4b: shr rcx, 0x3c
    rcx = t303;

    // 0x1808b4e4f: mov r9, r8
    r9 = v22004;

    // 0x1808b4e52: shr r9, 0x20
    r9 = t304;

    // 0x1808b4e56: shr r9, cl
    r9 = t305;

    // 0x1808b4e59: xor r9, r8
    r9 = t306;

    // 0x1808b4e5c: imul r9, rax
    r9 = t307;

    // 0x1808b4e60: xor r9, r11
    r9 = t308;

    // 0x1808b4e6d: xor rax, r9
    rax = t309;

    // 0x1808b4e7d: sete r15b
    r15 = t310;

    // 0x1808b4e81: and r15d, ebx
    r15 = t311;

    // 0x1808b4e84: lea rcx, [rdi + rsi]
    rcx = t312;

    // 0x1808b4e88: imul rcx, r15
    rcx = t313;

    // 0x1808b4e9c: mov r11, r13
    r11 = v21715;

    // 0x1808b4ea2: seta bl
    rbx = t314;

    // 0x1808b4eb5: seta r8b
    r8 = t315;

    // 0x1808b4eb9: mov r13, r8
    r13 = v22138;

    // 0x1808b4ecc: setb r8b
    r8 = t316;

    // 0x1808b4ed7: mov eax, r8d
    rax = t317;

    // 0x1808b4eda: or al, bl
    rax = t318;

    // 0x1808b4ee3: add rdi, r8
    rdi = t319;

    // 0x1808b4ee6: sub rdi, r10
    rdi = t320;

    // 0x1808b4ee9: sub rdi, rcx
    rdi = t321;

    // 0x1808b4eec: movzx eax, al
    rax = t322;

    // 0x1808b4eef: imul rdi, rax
    rdi = t323;

    // 0x1808b4ef3: add rdx, r10
    rdx = t324;

    // 0x1808b4efd: add rdx, rcx
    rdx = t325;

    // 0x1808b4f00: add rdx, rdi
    rdx = t326;

    // 0x1808b4f0d: xor rdi, r11
    rdi = t327;

    // 0x1808b4f20: seta r14b
    r14 = t328;

    // 0x1808b4f2b: mov rax, qword ptr [r12]
    rax = v21001;

    // 0x1808b4f36: mov rax, qword ptr [r12 + 0x38]
    rax = v21027;

    // 0x1808b4f42: mov rax, qword ptr [r12 + 0x78]
    rax = v21040;

    // 0x1808b4f4b: mov rax, qword ptr [r12 + 0x80]
    rax = v21053;

    // 0x1808b4f5a: mov r9, qword ptr [r12 + 0xc0]
    r9 = v2398;

    // 0x1808b4f62: mov rax, qword ptr [r12 + 0xc8]
    rax = v20668;

    // 0x1808b4f71: mov rax, qword ptr [r12 + 0xf0]
    rax = v14034;

    // 0x1808b4f7d: mov rax, qword ptr [r12 + 0xf8]
    rax = v8023;

    // 0x1808b4f89: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x1808b4f91: mov rax, qword ptr [r12 + 0x178]
    rax = v14058;

    // 0x1808b4fc8: mov r8, qword ptr [rbp - 0x60]
    r8 = v21702;

    // 0x1808b4fda: xor rax, r11
    rax = t329;

    // 0x1808b4fdd: sub rax, rdi
    rax = t330;

    // 0x1808b4fea: add rdx, rax
    rdx = t331;

    // 0x1808b4ff7: xor rax, r11
    rax = t332;

    // 0x1808b4ffa: sub rsi, rax
    rsi = t333;

    // 0x1808b5007: add r8, rsi
    r8 = t334;

    // 0x1808b500a: imul rdx, r14
    rdx = t335;

    // 0x1808b500e: add rdx, rdi
    rdx = t336;

    // 0x1808b5011: mov rsi, r10
    rsi = v21700;

    // 0x1808b5014: sub rsi, rdx
    rsi = t337;

    // 0x1808b5017: sub rsi, r9
    rsi = t338;

    // 0x1808b501a: add rsi, rax
    rsi = t339;

    // 0x1808b5027: add rax, rsi
    rax = t340;

    // 0x1808b502a: imul r8, r15
    r8 = t341;

    // 0x1808b502e: add rax, r8
    rax = t342;

    // 0x1808b5035: imul rax, r13
    rax = t343;

    // 0x1808b5043: mov rdi, r15
    rdi = v22566;

    // 0x1808b504a: sub rdi, rdx
    rdi = t344;

    // 0x1808b504d: sub rdi, rax
    rdi = t345;

    // 0x1808b505a: add r8, rdi
    r8 = t346;

    // 0x1808b505d: add rdx, r9
    rdx = t347;

    // 0x1808b5060: add rdx, rax
    rdx = t348;

    // 0x1808b5063: imul r8, rbx
    r8 = t349;

    // 0x1808b5067: add rdx, r8
    rdx = t350;

    // 0x1808b5074: xor rax, r11
    rax = t351;

    // 0x1808b5081: xor rdi, r11
    rdi = t352;

    // 0x1808b508b: sub rdi, rax
    rdi = t353;

    // 0x1808b5098: add r8, rdi
    r8 = t354;

    // 0x1808b509b: mov r10, r14
    r10 = v22277;

    // 0x1808b50a2: imul r8, r14
    r8 = t355;

    // 0x1808b50a6: sub rcx, rax
    rcx = t356;

    // 0x1808b50a9: sub rcx, r8
    rcx = t357;

    // 0x1808b50b6: add rdi, rcx
    rdi = t358;

    // 0x1808b50b9: add r8, rax
    r8 = t359;

    // 0x1808b50c6: add rax, r8
    rax = t360;

    // 0x1808b50c9: imul rdi, r13
    rdi = t361;

    // 0x1808b50cd: add rax, rdi
    rax = t362;

    // 0x1808b50e8: xor rax, r11
    rax = t363;

    // 0x1808b50eb: mov rcx, r9
    rcx = v22342;

    // 0x1808b50ee: mov r14, r9
    r14 = v22342;

    // 0x1808b50fb: add rcx, rax
    rcx = t364;

    // 0x1808b5108: add rax, rcx
    rax = t365;

    // 0x1808b510b: imul rax, rbx
    rax = t366;

    // 0x1808b510f: mov rax, qword ptr [rax + r13]
    rax = t367;

    // 0x1808b511d: imul rsi, qword ptr [rbp - 0x50]
    rsi = t368;

    // 0x1808b512c: mov rcx, rsi
    rcx = v22823;

    // 0x1808b512f: and rcx, r12
    rcx = t369;

    // 0x1808b5132: lea rdi, [rax + rsi]
    rdi = t370;

    // 0x1808b5136: and rdi, r12
    rdi = t371;

    // 0x1808b5139: lea rdx, [rax + rsi]
    rdx = t370;

    // 0x1808b513d: add rdx, 0xc
    rdx = t372;

    // 0x1808b5141: shr rax, 0x22
    rax = t373;

    // 0x1808b5145: mov r8, rsi
    r8 = v22823;

    // 0x1808b5148: shr r8, 0x22
    r8 = t374;

    // 0x1808b514c: add eax, r8d
    rax = t375;

    // 0x1808b5155: seta r9b
    r9 = t376;

    // 0x1808b5159: and rdx, r12
    rdx = t377;

    // 0x1808b5160: adc r9d, eax
    r9 = t378;

    // 0x1808b5163: shl r9, 0x22
    r9 = t379;

    // 0x1808b5167: sub rdx, r13
    rdx = t380;

    // 0x1808b516a: add rdx, r9
    rdx = t381;

    // 0x1808b5177: xor r9, r11
    r9 = t382;

    // 0x1808b517a: sub r15, r9
    r15 = t383;

    // 0x1808b5187: add rdi, r15
    rdi = t384;

    // 0x1808b518a: imul rdi, r10
    rdi = t385;

    // 0x1808b5198: xor rax, r11
    rax = t386;

    // 0x1808b519b: mov r12, r11
    r12 = v22109;

    // 0x1808b519e: sub rax, r9
    rax = t387;

    // 0x1808b51a1: sub rax, rdi
    rax = t388;

    // 0x1808b51ae: add r10, rax
    r10 = t389;

    // 0x1808b51b1: add r9, r14
    r9 = t390;

    // 0x1808b51b8: add r9, rdi
    r9 = t391;

    // 0x1808b51bb: imul r10, rbx
    r10 = t392;

    // 0x1808b51bf: add r9, r10
    r9 = t393;

    // 0x1808b51c2: imul rdx, rbx
    rdx = t394;

    // 0x1808b51c6: mov r11, rbx
    r11 = v22119;

    // 0x1808b51d0: mov dil, byte ptr [rdx + r13]
    rdi = t395;

    // 0x1808b51de: mov r15, qword ptr [rax + r9]
    r15 = t367;

    // 0x1808b51e2: mov rax, r15
    rax = v23074;

    // 0x1808b51e5: shr rax, 0x22
    rax = t396;

    // 0x1808b51e9: add eax, r8d
    rax = t397;

    // 0x1808b51f3: lea r8, [r15 + rsi]
    r8 = t398;

    // 0x1808b5201: and r8, rbx
    r8 = t399;

    // 0x1808b520a: seta r9b
    r9 = t400;

    // 0x1808b520e: lea rcx, [r15 + rsi]
    rcx = t398;

    // 0x1808b5212: add rcx, 0xc
    rcx = t401;

    // 0x1808b5216: and rcx, rbx
    rcx = t402;

    // 0x1808b521d: adc r9d, eax
    r9 = t403;

    // 0x1808b5220: shl r9, 0x22
    r9 = t404;

    // 0x1808b5224: sub rcx, r13
    rcx = t405;

    // 0x1808b5227: add rcx, r9
    rcx = t406;

    // 0x1808b522a: mov rsi, rcx
    rsi = v23182;

    // 0x1808b5237: imul rdx, qword ptr [rbp - 0x60]
    rdx = t407;

    // 0x1808b5243: mov r8, r12
    r8 = v22986;

    // 0x1808b524a: mov ebx, r8d
    rbx = t408;

    // 0x1808b524d: xor bl, 1
    rbx = t409;

    // 0x1808b5250: mov eax, edi
    rax = t410;

    // 0x1808b5252: and al, dl
    rax = t411;

    // 0x1808b5254: mov ecx, ebx
    rcx = t412;

    // 0x1808b5256: mov r9d, ebx
    r9 = t413;

    // 0x1808b525c: and cl, 1
    rcx = t414;

    // 0x1808b525f: lea ebx, [rax + rax]
    rbx = t415;

    // 0x1808b5262: or cl, bl
    rcx = t416;

    // 0x1808b5264: lea ebx, [rdi + rdx]
    rbx = t417;

    // 0x1808b5267: mov r10d, ebx
    r10 = t417;

    // 0x1808b526a: sub bl, cl
    rbx = t418;

    // 0x1808b526c: imul rsi, r11
    rsi = t419;

    // 0x1808b5274: mov ecx, edx
    rcx = t420;

    // 0x1808b5276: and cl, 0x1f
    rcx = t421;

    // 0x1808b5279: and r10b, 0x1f
    r10 = t422;

    // 0x1808b527d: shr dil, 5
    rdi = t423;

    // 0x1808b5281: mov r13d, edx
    r13 = t424;

    // 0x1808b5284: shr r13b, 5
    r13 = t425;

    // 0x1808b5288: shr al, 4
    rax = t426;

    // 0x1808b528e: adc r13b, dil
    r13 = t427;

    // 0x1808b5291: and bl, 0x1f
    rbx = t428;

    // 0x1808b5297: sbb r13b, al
    r13 = t429;

    // 0x1808b52a4: mov r10, r15
    r10 = v23074;

    // 0x1808b52a7: xor r10, rax
    r10 = t430;

    // 0x1808b52aa: imul r10, rax
    r10 = t431;

    // 0x1808b52ae: mov rcx, r10
    rcx = v23388;

    // 0x1808b52b1: shr rcx, 0x3c
    rcx = t432;

    // 0x1808b52b5: mov rdi, r10
    rdi = v23388;

    // 0x1808b52b8: shr rdi, 0x20
    rdi = t433;

    // 0x1808b52bc: shr rdi, cl
    rdi = t434;

    // 0x1808b52bf: shl r13b, 5
    r13 = t435;

    // 0x1808b52c3: or r13b, bl
    r13 = t436;

    // 0x1808b52c6: xor rdi, r10
    rdi = t437;

    // 0x1808b52c9: imul rdi, rax
    rdi = t438;

    // 0x1808b52d7: mov r11, r15
    r11 = v23074;

    // 0x1808b52da: xor r11, r10
    r11 = t439;

    // 0x1808b52dd: imul r11, r10
    r11 = t440;

    // 0x1808b52e1: mov rcx, r11
    rcx = v23453;

    // 0x1808b52e4: shr rcx, 0x3c
    rcx = t441;

    // 0x1808b52e8: mov rax, r11
    rax = v23453;

    // 0x1808b52eb: shr rax, 0x20
    rax = t442;

    // 0x1808b52ef: shr rax, cl
    rax = t443;

    // 0x1808b52f2: xor rax, r11
    rax = t444;

    // 0x1808b52f5: imul rax, r10
    rax = t445;

    // 0x1808b52f9: xor rax, rdi
    rax = t446;

    // 0x1808b5306: mov r11, r15
    r11 = v23074;

    // 0x1808b5309: xor r11, r10
    r11 = t447;

    // 0x1808b530c: imul r11, r10
    r11 = t448;

    // 0x1808b5310: mov rcx, r11
    rcx = v23511;

    // 0x1808b5313: shr rcx, 0x3c
    rcx = t449;

    // 0x1808b5317: mov rbx, r11
    rbx = v23511;

    // 0x1808b531a: shr rbx, 0x20
    rbx = t450;

    // 0x1808b531e: shr rbx, cl
    rbx = t451;

    // 0x1808b532b: xor rcx, rax
    rcx = t452;

    // 0x1808b532e: xor rbx, r11
    rbx = t453;

    // 0x1808b5331: imul rbx, r10
    rbx = t454;

    // 0x1808b5335: xor rbx, rdi
    rbx = t455;

    // 0x1808b5342: xor r11, rbx
    r11 = t456;

    // 0x1808b5345: or r11, rcx
    r11 = t457;

    // 0x1808b5352: mov r10, r15
    r10 = v23074;

    // 0x1808b5355: xor r10, rax
    r10 = t458;

    // 0x1808b5358: imul r10, rax
    r10 = t459;

    // 0x1808b535c: mov rcx, r10
    rcx = v23594;

    // 0x1808b535f: shr rcx, 0x3c
    rcx = t460;

    // 0x1808b5363: mov rbx, r10
    rbx = v23594;

    // 0x1808b5366: shr rbx, 0x20
    rbx = t461;

    // 0x1808b536a: shr rbx, cl
    rbx = t462;

    // 0x1808b536d: xor rbx, r10
    rbx = t463;

    // 0x1808b5370: imul rbx, rax
    rbx = t464;

    // 0x1808b5374: xor rbx, rdi
    rbx = t465;

    // 0x1808b5381: xor rax, rbx
    rax = t466;

    // 0x1808b538e: xor r10, r12
    r10 = t467;

    // 0x1808b5398: sub rdi, r14
    rdi = 0xfffffffffffffd48;

    // 0x1808b539b: mov r8, rdi
    r8 = v23661;

    // 0x1808b539e: sub r8, r10
    r8 = t468;

    // 0x1808b53ab: add r8, rdx
    r8 = t469;

    // 0x1808b53b2: or rax, r11
    rax = t470;

    // 0x1808b53b5: setne r11b
    r11 = t471;

    // 0x1808b53b9: mov r14, r15
    r14 = v23074;

    // 0x1808b53bc: shr r14, 0x34
    r14 = t472;

    // 0x1808b53c0: mov r12, r15
    r12 = v23074;

    // 0x1808b53c3: shr r12, 0x1a
    r12 = t473;

    // 0x1808b53c7: mov eax, r15d
    rax = t474;

    // 0x1808b53ca: neg eax
    rax = t475;

    // 0x1808b53cc: mov ebx, 0x3ffffff
    rbx = 0x3ffffff;

    // 0x1808b53d1: and eax, ebx
    rax = t476;

    // 0x1808b53d8: sub ecx, r15d
    rcx = t477;

    // 0x1808b53db: and ecx, ebx
    rcx = t478;

    // 0x1808b53e1: setne sil
    rsi = t479;

    // 0x1808b53e5: add r12d, esi
    r12 = t480;

    // 0x1808b53e8: mov edx, r12d
    rdx = t480;

    // 0x1808b53eb: neg edx
    rdx = t481;

    // 0x1808b53ed: and edx, ebx
    rdx = t482;

    // 0x1808b53f1: sbb r12d, 0
    r12 = t483;

    // 0x1808b53f5: neg r12d
    r12 = t484;

    // 0x1808b53f8: and r12d, ebx
    r12 = t485;

    // 0x1808b5401: setne cl
    rcx = t486;

    // 0x1808b5404: sete al
    rax = t487;

    // 0x1808b5407: and eax, esi
    rax = t488;

    // 0x1803d9e9e: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x9e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d9ea3;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t489;
    *(uint8_t*)0x7fff001fee4e = t490;
    *(uint8_t*)0x7fff001fee4d = t491;
    *(uint8_t*)0x7fff001fee4c = t492;
    *(uint8_t*)0x7fff001fee4b = t493;
    *(uint8_t*)0x7fff001fee4a = t494;
    *(uint8_t*)0x7fff001fee49 = t495;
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
    *(uint8_t*)0x7fff001fee7f = t496;
    *(uint8_t*)0x7fff001fee7e = t497;
    *(uint8_t*)0x7fff001fee7d = t498;
    *(uint8_t*)0x7fff001fee7c = t499;
    *(uint8_t*)0x7fff001fee7b = t500;
    *(uint8_t*)0x7fff001fee7a = t501;
    *(uint8_t*)0x7fff001fee79 = t502;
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
    *(uint8_t*)0x7fff001fee27 = t503;
    *(uint8_t*)0x7fff001fee26 = t504;
    *(uint8_t*)0x7fff001fee25 = t505;
    *(uint8_t*)0x7fff001fee24 = t506;
    *(uint8_t*)0x7fff001fee23 = t507;
    *(uint8_t*)0x7fff001fee22 = t508;
    *(uint8_t*)0x7fff001fee21 = t509;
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
    *(uint8_t*)0x7fff001feebf = t510;
    *(uint8_t*)0x7fff001feebe = t511;
    *(uint8_t*)0x7fff001feebd = t512;
    *(uint8_t*)0x7fff001feebc = t513;
    *(uint8_t*)0x7fff001feebb = t514;
    *(uint8_t*)0x7fff001feeba = t515;
    *(uint8_t*)0x7fff001feeb9 = t516;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t517;
    *(uint8_t*)0x7fff001feec6 = t518;
    *(uint8_t*)0x7fff001feec5 = t519;
    *(uint8_t*)0x7fff001feec4 = t520;
    *(uint8_t*)0x7fff001feec3 = t521;
    *(uint8_t*)0x7fff001feec2 = t522;
    *(uint8_t*)0x7fff001feec1 = t523;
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
    *(uint8_t*)0x7fff001feee7 = t524;
    *(uint8_t*)0x7fff001feee6 = t525;
    *(uint8_t*)0x7fff001feee5 = t526;
    *(uint8_t*)0x7fff001feee4 = t527;
    *(uint8_t*)0x7fff001feee3 = t528;
    *(uint8_t*)0x7fff001feee2 = t529;
    *(uint8_t*)0x7fff001feee1 = t530;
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
    *(uint8_t*)0x7fff001feeff = t531;
    *(uint8_t*)0x7fff001feefe = t532;
    *(uint8_t*)0x7fff001feefd = t533;
    *(uint8_t*)0x7fff001feefc = t534;
    *(uint8_t*)0x7fff001feefb = t535;
    *(uint8_t*)0x7fff001feefa = t536;
    *(uint8_t*)0x7fff001feef9 = t537;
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
    *(uint8_t*)0x7fff001fef0f = t538;
    *(uint8_t*)0x7fff001fef0e = t539;
    *(uint8_t*)0x7fff001fef0d = t540;
    *(uint8_t*)0x7fff001fef0c = t541;
    *(uint8_t*)0x7fff001fef0b = t542;
    *(uint8_t*)0x7fff001fef0a = t543;
    *(uint8_t*)0x7fff001fef09 = t544;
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
    *(uint8_t*)0x7fff001fef37 = t545;
    *(uint8_t*)0x7fff001fef36 = t546;
    *(uint8_t*)0x7fff001fef35 = t547;
    *(uint8_t*)0x7fff001fef34 = t548;
    *(uint8_t*)0x7fff001fef33 = t549;
    *(uint8_t*)0x7fff001fef32 = t550;
    *(uint8_t*)0x7fff001fef31 = t551;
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
    *(uint8_t*)0x7fff001fef67 = t552;
    *(uint8_t*)0x7fff001fef66 = t553;
    *(uint8_t*)0x7fff001fef65 = t554;
    *(uint8_t*)0x7fff001fef64 = t555;
    *(uint8_t*)0x7fff001fef63 = t556;
    *(uint8_t*)0x7fff001fef62 = t557;
    *(uint8_t*)0x7fff001fef61 = t558;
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
    *(uint8_t*)0x7fff001fef7f = t559;
    *(uint8_t*)0x7fff001fef7e = t560;
    *(uint8_t*)0x7fff001fef7d = t561;
    *(uint8_t*)0x7fff001fef7c = t562;
    *(uint8_t*)0x7fff001fef7b = t563;
    *(uint8_t*)0x7fff001fef7a = t564;
    *(uint8_t*)0x7fff001fef79 = t565;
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
    *(uint8_t*)0x7fff001fefbf = t566;
    *(uint8_t*)0x7fff001fefbe = t567;
    *(uint8_t*)0x7fff001fefbd = t568;
    *(uint8_t*)0x7fff001fefbc = t569;
    *(uint8_t*)0x7fff001fefbb = t570;
    *(uint8_t*)0x7fff001fefba = t571;
    *(uint8_t*)0x7fff001fefb9 = t572;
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

    // 0x1803d9ead: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x180a03772: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x180a03783: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180803794: push rbp
    *(uint8_t*)0x7fff001fee37 = t566;
    *(uint8_t*)0x7fff001fee36 = t567;
    *(uint8_t*)0x7fff001fee35 = t568;
    *(uint8_t*)0x7fff001fee34 = t569;
    *(uint8_t*)0x7fff001fee33 = t570;
    *(uint8_t*)0x7fff001fee32 = t571;
    *(uint8_t*)0x7fff001fee31 = t572;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808037a4: mov qword ptr [rbp - 0xd0], r10
    *(uint64_t*)0x7fff001fed60 = v2792;

    // 0x1808037b3: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x1808037bf: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t573;
    *(uint8_t*)0x7fff001fed9e = t574;
    *(uint8_t*)0x7fff001fed9d = t575;
    *(uint8_t*)0x7fff001fed9c = t576;
    *(uint8_t*)0x7fff001fed9b = t577;
    *(uint8_t*)0x7fff001fed9a = t578;
    *(uint8_t*)0x7fff001fed99 = t579;
    *(uint64_t*)0x7fff001fed98 = v2818;

    // 0x1808037da: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x7fae90551b53dd46;

    // 0x1808037f1: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t580;
    *(uint8_t*)0x7fff001fed8e = t581;
    *(uint8_t*)0x7fff001fed8d = t582;
    *(uint8_t*)0x7fff001fed8c = t583;
    *(uint8_t*)0x7fff001fed8b = t584;
    *(uint8_t*)0x7fff001fed8a = t585;
    *(uint8_t*)0x7fff001fed89 = t586;
    *(uint64_t*)0x7fff001fed88 = v2856;

    // 0x180803809: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v2852;

    // 0x180803824: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdf8173590f46b4d3;

    // 0x180803837: cmp rcx, rax
    *(bytes<0>*)<sym> = 0xdf8173590f46b4d4;

    // 0x180803841: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v2938;

    // 0x18080389d: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v3063;

    // 0x1808038a9: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t587;
    *(uint8_t*)0x7fff001fedae = t588;
    *(uint8_t*)0x7fff001fedad = t589;
    *(uint8_t*)0x7fff001fedac = t590;
    *(uint8_t*)0x7fff001fedab = t591;
    *(uint8_t*)0x7fff001fedaa = t592;
    *(uint8_t*)0x7fff001feda9 = t593;
    *(uint64_t*)0x7fff001feda8 = v3076;

    // 0x1808038b5: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t594;
    *(uint8_t*)0x7fff001fed2e = t595;
    *(uint8_t*)0x7fff001fed2d = t596;
    *(uint8_t*)0x7fff001fed2c = t597;
    *(uint8_t*)0x7fff001fed2b = t598;
    *(uint8_t*)0x7fff001fed2a = t599;
    *(uint8_t*)0x7fff001fed29 = t600;
    *(uint64_t*)0x7fff001fed28 = v3089;

    // 0x1808038c1: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t601;
    *(uint8_t*)0x7fff001fed7e = t602;
    *(uint8_t*)0x7fff001fed7d = t603;
    *(uint8_t*)0x7fff001fed7c = t604;
    *(uint8_t*)0x7fff001fed7b = t605;
    *(uint8_t*)0x7fff001fed7a = t606;
    *(uint8_t*)0x7fff001fed79 = t607;
    *(uint64_t*)0x7fff001fed78 = v3102;

    // 0x1808038d0: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t608;
    *(uint8_t*)0x7fff001fed26 = t609;
    *(uint8_t*)0x7fff001fed25 = t610;
    *(uint8_t*)0x7fff001fed24 = t611;
    *(uint8_t*)0x7fff001fed23 = t612;
    *(uint8_t*)0x7fff001fed22 = t613;
    *(uint8_t*)0x7fff001fed21 = t614;
    *(uint64_t*)0x7fff001fed20 = v3115;

    // 0x1808038df: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3128;

    // 0x1808038ee: mov qword ptr [rbp - 0x90], rdi
    *(uint64_t*)0x7fff001feda0 = v3141;

    // 0x1808038f9: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3154;

    // 0x180803935: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3169;

    // 0x18080394d: mov dword ptr [rbp - 0x18], edx
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180803952: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x18080397d: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x180803987: cmp edx, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803991: test eax, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1808039d7: mov qword ptr [rbp - 8], rdi
    *(uint64_t*)0x7fff001fee28 = v3430;

    // 0x180803a5f: cmp ebx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803a80: cmp dword ptr [rbp - 0x18], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803a89: test ecx, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803ab0: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3727;

    // 0x180803ac1: imul r10d, dword ptr [rbp - 0xb8], 0x58b3451f
    *(bytes<0>*)<sym> = t615;

    // 0x180803ae6: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v3798;

    // 0x180803af2: and r14d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x180803af5: and r11d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x180803af8: and r13d, esi
    *(bytes<0>*)<sym> = t616;

    // 0x180803b07: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t617;
    *(uint8_t*)0x7fff001fedb6 = t618;
    *(uint8_t*)0x7fff001fedb5 = t619;
    *(uint8_t*)0x7fff001fedb4 = t620;
    *(uint8_t*)0x7fff001fedb3 = t621;
    *(uint8_t*)0x7fff001fedb2 = t622;
    *(uint8_t*)0x7fff001fedb1 = t623;
    *(uint64_t*)0x7fff001fedb0 = v3763;

    // 0x180803b0b: shr eax, 0xe
    *(bytes<0>*)<sym> = t624;

    // 0x180803b12: and eax, esi
    *(bytes<0>*)<sym> = t625;

    // 0x180803b1e: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803b29: cmp r13w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803b3a: and r12d, esi
    *(bytes<0>*)<sym> = t625;

    // 0x180803b43: and esi, r11d
    *(bytes<0>*)<sym> = t626;

    // 0x180803b46: shl r11d, 0xe
    *(bytes<0>*)<sym> = t627;

    // 0x180803b4a: or r11d, r13d
    *(bytes<0>*)<sym> = t628;

    // 0x180803b54: shr r13d, 0x1c
    *(bytes<0>*)<sym> = t629;

    // 0x180803b5b: cmp ax, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803b65: test ecx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803b74: cmp si, r12w
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803b81: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803b9d: movzx eax, r13b
    *(bytes<0>*)<sym> = t630;
    *(bytes<0>*)<sym> = t631;

    // 0x180803ba1: shl eax, 0x1c
    *(bytes<0>*)<sym> = t632;

    // 0x180803ba4: and r11d, 0xfffffff
    *(bytes<0>*)<sym> = t633;

    // 0x180803bab: or r11d, eax
    *(bytes<0>*)<sym> = t634;

    // 0x180803bae: mov dword ptr [rbp - 0x20], r11d
    *(uint8_t*)0x7fff001fee13 = t635;
    *(uint8_t*)0x7fff001fee12 = t636;
    *(uint8_t*)0x7fff001fee11 = t637;
    *(uint32_t*)0x7fff001fee10 = v4152;

    // 0x180803bcd: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v3747;

    // 0x180803c8b: mov qword ptr [rbp - 0x70], r9
    *(uint64_t*)0x7fff001fedc0 = v4312;

    // 0x180803ce0: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xeaa30a7919fbafb;

    // 0x180803d0d: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4516;

    // 0x180803d2f: mov qword ptr [rbp - 0x10], r14
    *(uint64_t*)0x7fff001fee20 = v4592;

    // 0x180803d42: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v4625;

    // 0x180803d71: mov qword ptr [rbp - 0x100], r8
    *(uint64_t*)0x7fff001fed30 = v3559;

    // 0x180803d7f: test esi, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803d87: cmp esi, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803db2: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803dc7: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803dd8: mov dword ptr [r10 + rdx], ebx
    *(uint8_t*)0x7fff001fed5b = t635;
    *(uint8_t*)0x7fff001fed5a = t636;
    *(uint8_t*)0x7fff001fed59 = t637;
    *(uint32_t*)0x7fff001fed58 = v4152;

    // 0x180803de2: test r14d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803e37: mov qword ptr [r11 + r15], rbx
    *(uint8_t*)0x7fff001fed5f = t638;
    *(uint8_t*)0x7fff001fed5e = t639;
    *(uint8_t*)0x7fff001fed5d = t640;
    *(uint8_t*)0x7fff001fed5c = t641;
    *(uint8_t*)0x7fff001fed5b = t642;
    *(uint8_t*)0x7fff001fed5a = t643;
    *(uint8_t*)0x7fff001fed59 = t644;
    *(uint64_t*)0x7fff001fed58 = v5018;

    // 0x180803eec: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v5229;

    // 0x180803f3b: cmp rsi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180803f4b: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5343;

    // 0x180804006: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5563;

    // 0x18080403a: mov qword ptr [r10 + rcx], rbx
    *(uint8_t*)0x7fff001fed5f = t638;
    *(uint8_t*)0x7fff001fed5e = t639;
    *(uint8_t*)0x7fff001fed5d = t640;
    *(uint8_t*)0x7fff001fed5c = t641;
    *(uint8_t*)0x7fff001fed5b = t642;
    *(uint8_t*)0x7fff001fed5a = t643;
    *(uint8_t*)0x7fff001fed59 = t644;
    *(uint64_t*)0x7fff001fed58 = v5018;

    // 0x180804057: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v5665;

    // 0x180804089: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v5727;

    // 0x180804097: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v5756;

    // 0x180804122: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v5916;

    // 0x180804142: cmp rdx, rcx
    *(bytes<0>*)<sym> = t645;

    // 0x180804187: cmp r10, rcx
    *(bytes<0>*)<sym> = t646;

    // 0x1808041c9: cmp rbx, rcx
    *(bytes<0>*)<sym> = t647;

    // 0x1808041d4: and ecx, edx
    *(bytes<0>*)<sym> = t648;

    // 0x180804201: mov qword ptr [rbp - 8], r9
    *(uint64_t*)0x7fff001fee28 = v6184;

    // 0x18080420f: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = t649;
    *(uint8_t*)0x7fff001fedce = t650;
    *(uint8_t*)0x7fff001fedcd = t651;
    *(uint8_t*)0x7fff001fedcc = t652;
    *(uint8_t*)0x7fff001fedcb = t653;
    *(uint8_t*)0x7fff001fedca = t654;
    *(uint8_t*)0x7fff001fedc9 = t655;
    *(uint64_t*)0x7fff001fedc8 = v6213;

    // 0x180804219: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v5948;

    // 0x180804256: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6310;

    // 0x180804368: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v6636;

    // 0x1808043b8: cmp r13, rcx
    *(bytes<0>*)<sym> = t656;

    // 0x180804413: mov qword ptr [rbp - 0xf8], rdx
    *(uint64_t*)0x7fff001fed38 = v6794;

    // 0x180804424: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v6888;

    // 0x18080445e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v6946;

    // 0x180804473: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6980;

    // 0x1808044b4: imul ecx, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t657;

    // 0x1808044c0: add edx, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x1808044c2: add edx, 0xd5760cae
    *(bytes<0>*)<sym> = t659;

    // 0x1808044d5: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v7109;

    // 0x1808044e3: shl esi, cl
    *(bytes<0>*)<sym> = t660;

    // 0x1808044ec: mov qword ptr [rcx], r9
    *(uint64_t*)0x7fff001fee40 = v6896;

    // 0x1808044ef: mov qword ptr [rcx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t661;
    *(uint8_t*)0x7fff001fee4e = t662;
    *(uint8_t*)0x7fff001fee4d = t663;
    *(uint8_t*)0x7fff001fee4c = t664;
    *(uint8_t*)0x7fff001fee4b = t665;
    *(uint8_t*)0x7fff001fee4a = t666;
    *(uint8_t*)0x7fff001fee49 = t667;
    *(uint64_t*)0x7fff001fee48 = v7048;

    // 0x1808044f3: shr edx, 0x1f
    *(bytes<0>*)<sym> = t668;

    // 0x1808044f6: or edx, esi
    *(bytes<0>*)<sym> = t669;

    // 0x180804572: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v7284;

    // 0x18080457c: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fee10 = v7298;

    // 0x180804591: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v7358;

    // 0x1808045bf: mov qword ptr [rbp - 0xe8], r9
    *(uint64_t*)0x7fff001fed48 = v7427;

    // 0x180804604: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v7472;

    // 0x18080460f: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v7495;

    // 0x180804627: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7528;

    // 0x18080463f: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v7561;

    // 0x18080467c: mov qword ptr [rbp - 0xf0], r11
    *(uint64_t*)0x7fff001fed40 = v7622;

    // 0x180804687: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v7637;

    // 0x1808046d3: mov qword ptr [r11 + 0x38], r15
    *(uint8_t*)0x7fff001fee7f = t670;
    *(uint8_t*)0x7fff001fee7e = t671;
    *(uint8_t*)0x7fff001fee7d = t672;
    *(uint8_t*)0x7fff001fee7c = t673;
    *(uint8_t*)0x7fff001fee7b = t674;
    *(uint8_t*)0x7fff001fee7a = t675;
    *(uint8_t*)0x7fff001fee79 = t676;
    *(uint64_t*)0x7fff001fee78 = v7700;

    // 0x180804736: mov qword ptr [r11 + 0x78], rdx
    *(uint8_t*)0x7fff001feebf = t677;
    *(uint8_t*)0x7fff001feebe = t678;
    *(uint8_t*)0x7fff001feebd = t679;
    *(uint8_t*)0x7fff001feebc = t680;
    *(uint8_t*)0x7fff001feebb = t681;
    *(uint8_t*)0x7fff001feeba = t682;
    *(uint8_t*)0x7fff001feeb9 = t683;
    *(uint64_t*)0x7fff001feeb8 = v7825;

    // 0x180804752: mov qword ptr [r11 + 0x80], rax
    *(uint8_t*)0x7fff001feec7 = t684;
    *(uint8_t*)0x7fff001feec6 = t685;
    *(uint8_t*)0x7fff001feec5 = t686;
    *(uint8_t*)0x7fff001feec4 = t687;
    *(uint8_t*)0x7fff001feec3 = t688;
    *(uint8_t*)0x7fff001feec2 = t689;
    *(uint8_t*)0x7fff001feec1 = t690;
    *(uint64_t*)0x7fff001feec0 = v7860;

    // 0x1808047af: mov qword ptr [r11 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t691;
    *(uint8_t*)0x7fff001fef36 = t692;
    *(uint8_t*)0x7fff001fef35 = t693;
    *(uint8_t*)0x7fff001fef34 = t694;
    *(uint8_t*)0x7fff001fef33 = t695;
    *(uint8_t*)0x7fff001fef32 = t696;
    *(uint8_t*)0x7fff001fef31 = t697;
    *(uint64_t*)0x7fff001fef30 = v7988;

    // 0x1808047cf: mov qword ptr [r11 + 0xf8], rax
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v8023;

    // 0x180804826: mov qword ptr [r11 + 0x170], r10
    *(uint64_t*)0x7fff001fefb0 = v8146;

    // 0x180804854: mov qword ptr [r11 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v8207;

    // 0x18165042f: push rbp
    *(uint8_t*)0x7fff001fee37 = t698;
    *(uint8_t*)0x7fff001fee36 = t699;
    *(uint8_t*)0x7fff001fee35 = t700;
    *(uint8_t*)0x7fff001fee34 = t701;
    *(uint8_t*)0x7fff001fee33 = t702;
    *(uint8_t*)0x7fff001fee32 = t703;
    *(uint8_t*)0x7fff001fee31 = t704;
    *(uint64_t*)0x7fff001fee30 = v8310;

    // 0x18165043e: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v8337;

    // 0x18165044a: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t705;
    *(uint8_t*)0x7fff001fed16 = t706;
    *(uint8_t*)0x7fff001fed15 = t707;
    *(uint8_t*)0x7fff001fed14 = t708;
    *(uint8_t*)0x7fff001fed13 = t709;
    *(uint8_t*)0x7fff001fed12 = t710;
    *(uint8_t*)0x7fff001fed11 = t711;
    *(uint64_t*)0x7fff001fed10 = v8350;

    // 0x181650456: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t712;
    *(uint8_t*)0x7fff001fedbe = t713;
    *(uint8_t*)0x7fff001fedbd = t714;
    *(uint8_t*)0x7fff001fedbc = t715;
    *(uint8_t*)0x7fff001fedbb = t716;
    *(uint8_t*)0x7fff001fedba = t717;
    *(uint8_t*)0x7fff001fedb9 = t718;
    *(uint64_t*)0x7fff001fedb8 = v8363;

    // 0x18165046a: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t719;
    *(uint8_t*)0x7fff001fed06 = t720;
    *(uint8_t*)0x7fff001fed05 = t721;
    *(uint8_t*)0x7fff001fed04 = t722;
    *(uint8_t*)0x7fff001fed03 = t723;
    *(uint8_t*)0x7fff001fed02 = t724;
    *(uint8_t*)0x7fff001fed01 = t725;
    *(uint64_t*)0x7fff001fed00 = v8380;

    // 0x18165048e: cmp r8, rax
    *(bytes<0>*)<sym> = 0xd5c4dfd407d986e6;

    // 0x1816504c7: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = t726;
    *(uint8_t*)0x7fff001fecfe = t727;
    *(uint8_t*)0x7fff001fecfd = t728;
    *(uint8_t*)0x7fff001fecfc = t729;
    *(uint8_t*)0x7fff001fecfb = t730;
    *(uint8_t*)0x7fff001fecfa = t731;
    *(uint8_t*)0x7fff001fecf9 = t732;
    *(uint64_t*)0x7fff001fecf8 = v8455;

    // 0x1816504da: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t733;
    *(uint8_t*)0x7fff001fed0e = t734;
    *(uint8_t*)0x7fff001fed0d = t735;
    *(uint8_t*)0x7fff001fed0c = t736;
    *(uint8_t*)0x7fff001fed0b = t737;
    *(uint8_t*)0x7fff001fed0a = t738;
    *(uint8_t*)0x7fff001fed09 = t739;
    *(uint64_t*)0x7fff001fed08 = v8472;

    // 0x1816504e9: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecf7 = t740;
    *(uint8_t*)0x7fff001fecf6 = t741;
    *(uint8_t*)0x7fff001fecf5 = t742;
    *(uint8_t*)0x7fff001fecf4 = t743;
    *(uint8_t*)0x7fff001fecf3 = t744;
    *(uint8_t*)0x7fff001fecf2 = t745;
    *(uint8_t*)0x7fff001fecf1 = t746;
    *(uint64_t*)0x7fff001fecf0 = v8485;

    // 0x1816504f8: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t747;
    *(uint8_t*)0x7fff001feda6 = t748;
    *(uint8_t*)0x7fff001feda5 = t749;
    *(uint8_t*)0x7fff001feda4 = t750;
    *(uint8_t*)0x7fff001feda3 = t751;
    *(uint8_t*)0x7fff001feda2 = t752;
    *(uint8_t*)0x7fff001feda1 = t753;
    *(uint64_t*)0x7fff001feda0 = v8498;

    // 0x181650507: mov qword ptr [rbp - 0x150], rcx
    *(uint64_t*)0x7fff001fece0 = v8511;

    // 0x181650516: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t754;
    *(uint8_t*)0x7fff001fecd6 = t755;
    *(uint8_t*)0x7fff001fecd5 = t756;
    *(uint8_t*)0x7fff001fecd4 = t757;
    *(uint8_t*)0x7fff001fecd3 = t758;
    *(uint8_t*)0x7fff001fecd2 = t759;
    *(uint8_t*)0x7fff001fecd1 = t760;
    *(uint64_t*)0x7fff001fecd0 = v8524;

    // 0x18165051d: movups xmmword ptr [rdx + r11], xmm0
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint8_t*)0x7fff001fecb8 = 0x0;
    *(uint128_t*)0x7fff001fecb0 = 0x0;

    // 0x18165055d: mov qword ptr [rdx + r11], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x5e;
    *(uint8_t*)0x7fff001fecb6 = 0xd0;
    *(uint8_t*)0x7fff001fecb5 = 0x15;
    *(uint8_t*)0x7fff001fecb4 = 0x26;
    *(uint8_t*)0x7fff001fecb3 = 0xe3;
    *(uint8_t*)0x7fff001fecb2 = 0xea;
    *(uint64_t*)0x7fff001fecb0 = v8594;

    // 0x181650591: mov word ptr [rdx + r11], cx
    *(uint8_t*)0x7fff001fecb1 = 0x5c;
    *(uint16_t*)0x7fff001fecb0 = 0x5cd6;

    // 0x1816505ea: mov qword ptr [rbp - 0x148], rdi
    *(uint64_t*)0x7fff001fece8 = v8376;

    // 0x1816505f7: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xff;
    *(uint8_t*)0x7fff001fecce = 0xff;
    *(uint8_t*)0x7fff001feccd = 0xff;
    *(uint8_t*)0x7fff001feccc = 0xfe;
    *(uint8_t*)0x7fff001feccb = 0x80;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x49;
    *(uint64_t*)0x7fff001fecc8 = v8755;

    // 0x181650601: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v8774;

    // 0x181650605: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v8393;

    // 0x18165062c: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8840;

    // 0x18165063a: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v8395;

    // 0x181650654: mov qword ptr [rbp - 0x158], r12
    *(uint64_t*)0x7fff001fecd8 = v8300;

    // 0x181650668: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8414;

    // 0x18165067c: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v8947;

    // 0x181650697: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8973;

    // 0x1816506ab: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8997;

    // 0x1816506c6: cmp rax, 1
    *(bytes<0>*)<sym> = 0x91c15a329;

    // 0x1816506cf: cmp rcx, 8
    *(bytes<0>*)<sym> = 0x91c15a32a;

    // 0x181650761: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v9042;

    // 0x1816507e4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v9418;

    // 0x181650814: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9492;

    // 0x181650870: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v9587;

    // 0x1816508d0: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v9625;

    // 0x1816508f6: mov qword ptr [rbp - 0x68], r9
    *(uint64_t*)0x7fff001fedc8 = v9681;

    // 0x181650948: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x249e0040295e05cd;

    // 0x181650959: mov qword ptr [rbp - 0xa0], r10
    *(uint64_t*)0x7fff001fed90 = v9869;

    // 0x18165096a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v9886;

    // 0x18165097c: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v9914;

    // 0x1816509a4: cmp rcx, rax
    *(bytes<0>*)<sym> = v9950;

    // 0x1816509f6: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v10070;

    // 0x181650a00: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9998;

    // 0x181650a63: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xfffffffdc7d00000;

    // 0x181650a95: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xfffffff68ca80000;

    // 0x181650a9b: cmp r15, r11
    *(bytes<0>*)<sym> = 0xffe;

    // 0x181650aad: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v10358;

    // 0x181650ad0: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10350;

    // 0x181650ad7: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v10410;

    // 0x181650aef: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v10441;

    // 0x181650afb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xfffffff238300000;

    // 0x181650b01: mov dword ptr [rbp - 0x94], edx
    *(uint32_t*)0x7fff001fed9c = 0x0;

    // 0x181650b07: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x2;

    // 0x181650b0e: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v10507;

    // 0x181650ce3: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v11089;

    // 0x181650d26: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v11169;

    // 0x181650d30: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v11187;

    // 0x181650d85: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v11291;

    // 0x181650d99: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v11313;

    // 0x181650dd1: mov qword ptr [rbp - 0x68], r8
    *(uint64_t*)0x7fff001fedc8 = v11386;

    // 0x181650eda: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4357c728334e912;

    // 0x181650f0c: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v11752;

    // 0x181650f1a: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v11781;

    // 0x181651006: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v12030;

    // 0x18165104d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x548411738bdefe02;

    // 0x181651093: mov qword ptr [rbp - 0x100], r14
    *(uint64_t*)0x7fff001fed30 = v12216;

    // 0x1816510c1: mov qword ptr [rbp - 0xf8], r11
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v12163;

    // 0x181651117: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v12389;

    // 0x18165112e: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v12319;

    // 0x181651138: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v12440;

    // 0x18165113f: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v12420;

    // 0x181651149: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v12469;

    // 0x181651153: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v12387;

    // 0x18165115e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t761;
    *(uint8_t*)0x7fff001fee0e = t762;
    *(uint8_t*)0x7fff001fee0d = t763;
    *(uint8_t*)0x7fff001fee0c = t764;
    *(uint8_t*)0x7fff001fee0b = t765;
    *(uint8_t*)0x7fff001fee0a = t766;
    *(uint8_t*)0x7fff001fee09 = t767;
    *(uint64_t*)0x7fff001fee08 = v12504;

    // 0x181651182: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xfffffffffffffe01;

    // 0x181651189: cmp rsi, rax
    *(bytes<0>*)<sym> = v12560;

    // 0x1816511cd: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1816511d4: cmp rdx, rdi
    *(bytes<0>*)<sym> = v12662;

    // 0x18165120d: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v10925;

    // 0x181651236: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t768;
    *(uint8_t*)0x7fff001fedbe = t769;
    *(uint8_t*)0x7fff001fedbd = t770;
    *(uint8_t*)0x7fff001fedbc = t771;
    *(uint8_t*)0x7fff001fedbb = t772;
    *(uint8_t*)0x7fff001fedba = t773;
    *(uint8_t*)0x7fff001fedb9 = t774;
    *(uint64_t*)0x7fff001fedb8 = v12832;

    // 0x1816512e1: and edi, r8d
    *(bytes<0>*)<sym> = t775;

    // 0x181651311: cmp rsi, rax
    *(bytes<0>*)<sym> = t776;

    // 0x181651314: adc r9d, ecx
    *(bytes<0>*)<sym> = t777;

    // 0x18165131a: cmp rsi, rdx
    *(bytes<0>*)<sym> = t778;

    // 0x18165131d: sbb r9d, edi
    *(bytes<0>*)<sym> = t779;

    // 0x181651342: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v13166;

    // 0x18165139f: cmp rdx, 0x29
    *(bytes<0>*)<sym> = 0xdc7d4b9ac;

    // 0x1816513b4: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v13306;

    // 0x181651421: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v13469;

    // 0x181651467: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v13544;

    // 0x1816514ee: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t780;
    *(uint8_t*)0x7fff001fedee = t781;
    *(uint8_t*)0x7fff001feded = t782;
    *(uint8_t*)0x7fff001fedec = t783;
    *(uint8_t*)0x7fff001fedeb = t784;
    *(uint8_t*)0x7fff001fedea = t785;
    *(uint8_t*)0x7fff001fede9 = t786;
    *(uint64_t*)0x7fff001fede8 = v13774;

    // 0x18165153d: cmp esi, edx
    *(bytes<0>*)<sym> = 0x7cca5a9;

    // 0x181651564: cmp edi, r10d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x181651572: mov qword ptr [rdi], r15
    *(uint64_t*)0x7fff001fee40 = v13960;

    // 0x181651579: mov qword ptr [rdi + 8], r10
    *(uint8_t*)0x7fff001fee4f = t787;
    *(uint8_t*)0x7fff001fee4e = t788;
    *(uint8_t*)0x7fff001fee4d = t789;
    *(uint8_t*)0x7fff001fee4c = t790;
    *(uint8_t*)0x7fff001fee4b = t791;
    *(uint8_t*)0x7fff001fee4a = t792;
    *(uint8_t*)0x7fff001fee49 = t793;
    *(uint64_t*)0x7fff001fee48 = v13973;

    // 0x181651581: mov qword ptr [rdi + 0x38], r8
    *(uint8_t*)0x7fff001fee7f = t794;
    *(uint8_t*)0x7fff001fee7e = t795;
    *(uint8_t*)0x7fff001fee7d = t796;
    *(uint8_t*)0x7fff001fee7c = t797;
    *(uint8_t*)0x7fff001fee7b = t798;
    *(uint8_t*)0x7fff001fee7a = t799;
    *(uint8_t*)0x7fff001fee79 = t800;
    *(uint64_t*)0x7fff001fee78 = v13986;

    // 0x181651585: mov qword ptr [rdi + 0x78], rbx
    *(uint64_t*)0x7fff001feeb8 = v13225;

    // 0x18165158d: mov qword ptr [rdi + 0x80], r8
    *(uint64_t*)0x7fff001feec0 = v14010;

    // 0x181651594: mov qword ptr [rdi + 0xc8], r9
    *(uint8_t*)0x7fff001fef0f = t801;
    *(uint8_t*)0x7fff001fef0e = t802;
    *(uint8_t*)0x7fff001fef0d = t803;
    *(uint8_t*)0x7fff001fef0c = t804;
    *(uint8_t*)0x7fff001fef0b = t805;
    *(uint8_t*)0x7fff001fef0a = t806;
    *(uint8_t*)0x7fff001fef09 = t807;
    *(uint64_t*)0x7fff001fef08 = v13624;

    // 0x1816515a2: mov qword ptr [rdi + 0xf0], r8
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v14034;

    // 0x1816515a9: mov qword ptr [rdi + 0x170], r14
    *(uint64_t*)0x7fff001fefb0 = v13750;

    // 0x1816515b4: mov qword ptr [rdi + 0x178], r8
    *(uint8_t*)0x7fff001fefbf = t808;
    *(uint8_t*)0x7fff001fefbe = t809;
    *(uint8_t*)0x7fff001fefbd = t810;
    *(uint8_t*)0x7fff001fefbc = t811;
    *(uint8_t*)0x7fff001fefbb = t812;
    *(uint8_t*)0x7fff001fefba = t813;
    *(uint8_t*)0x7fff001fefb9 = t814;
    *(uint64_t*)0x7fff001fefb8 = v14058;

    // 0x1816515c4: test r11d, 0x7ffffff
    *(bytes<0>*)<sym> = 0x1;

    // 0x181651699: mov qword ptr [rbx + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v14309;

    // 0x1816516db: mov qword ptr [rbx + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v14384;

    // 0x1803bc66d: lock cmpxchg qword ptr [rcx], rbx
    *(bytes<0>*)<sym> = v14621;
    *(bytes<0>*)<sym> = v14623;
    *(bytes<0>*)<sym> = v14621;
    *(bytes<0>*)<sym> = v14621;
    *(bytes<0>*)<sym> = v14621;
    *(uint64_t*)0x1803310c0 = v14623;

    // 0x1803bc672: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v14642;

    // 0x1803bc67c: mov qword ptr [r12 + 0x1a0], rdi
    *(uint64_t*)0x7fff001fefe0 = v14673;

    // 0x1816225a7: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v14693;

    // 0x1816225b8: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v14714;

    // 0x180fb310a: push rbp
    *(uint64_t*)0x7fff001fee30 = v14619;

    // 0x180fb3119: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v14775;

    // 0x180fb3128: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14788;

    // 0x180fb3138: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x748f886b41ee0b8d;

    // 0x180fb313e: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v14818;

    // 0x180fb3152: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x6aca69bd7fcf3f6;

    // 0x180fb3165: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x748f886b41ee0b8e;

    // 0x180fb316e: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v14867;

    // 0x180fb317a: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x7f;
    *(uint8_t*)0x7fff001fed74 = 0xff;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0xf0;
    *(uint64_t*)0x7fff001fed70 = v14882;

    // 0x180fb31d4: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t815;
    *(uint8_t*)0x7fff001fedd6 = t816;
    *(uint8_t*)0x7fff001fedd5 = t817;
    *(uint8_t*)0x7fff001fedd4 = t818;
    *(uint8_t*)0x7fff001fedd3 = t819;
    *(uint8_t*)0x7fff001fedd2 = t820;
    *(uint8_t*)0x7fff001fedd1 = t821;
    *(uint64_t*)0x7fff001fedd0 = v14973;

    // 0x180fb31e3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t822;
    *(uint8_t*)0x7fff001fed7e = t823;
    *(uint8_t*)0x7fff001fed7d = t824;
    *(uint8_t*)0x7fff001fed7c = t825;
    *(uint8_t*)0x7fff001fed7b = t826;
    *(uint8_t*)0x7fff001fed7a = t827;
    *(uint8_t*)0x7fff001fed79 = t828;
    *(uint64_t*)0x7fff001fed78 = v15002;

    // 0x180fb31f6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x7f;
    *(uint8_t*)0x7fff001fed4a = 0xff;
    *(uint8_t*)0x7fff001fed49 = 0xb6;
    *(uint64_t*)0x7fff001fed48 = v15027;

    // 0x180fb3202: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v15040;

    // 0x180fb320e: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v15053;

    // 0x180fb321d: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t829;
    *(uint8_t*)0x7fff001fece6 = t830;
    *(uint8_t*)0x7fff001fece5 = t831;
    *(uint8_t*)0x7fff001fece4 = t832;
    *(uint8_t*)0x7fff001fece3 = t833;
    *(uint8_t*)0x7fff001fece2 = t834;
    *(uint8_t*)0x7fff001fece1 = t835;
    *(uint64_t*)0x7fff001fece0 = v15066;

    // 0x180fb322c: mov qword ptr [rbp - 0x138], rcx
    *(uint64_t*)0x7fff001fecf8 = v15079;

    // 0x180fb323b: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15092;

    // 0x180fb324a: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t836;
    *(uint8_t*)0x7fff001fecee = t837;
    *(uint8_t*)0x7fff001feced = t838;
    *(uint8_t*)0x7fff001fecec = t839;
    *(uint8_t*)0x7fff001feceb = t840;
    *(uint8_t*)0x7fff001fecea = t841;
    *(uint8_t*)0x7fff001fece9 = t842;
    *(uint64_t*)0x7fff001fece8 = v15105;

    // 0x180fb3259: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v15118;

    // 0x180fb3268: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v15131;

    // 0x180fb32a0: mov dword ptr [rbp - 0x50], eax
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180fb32cb: cmp r8d, esi
    *(bytes<0>*)<sym> = 0xffc0fafb;

    // 0x180fb32f3: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v15284;

    // 0x180fb32fd: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0xff890ec5;

    // 0x180fb3307: test eax, 0x7fffff
    *(bytes<0>*)<sym> = 0x76f13b;

    // 0x180fb333a: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v15155;

    // 0x180fb3364: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v15436;

    // 0x180fb336b: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fb339e: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v15530;

    // 0x180fb3460: mov dword ptr [rbp - 0x20], eax
    *(uint32_t*)0x7fff001fee10 = 0x1;

    // 0x180fb3471: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v15756;

    // 0x180fb3479: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v15737;

    // 0x180fb3484: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v15794;

    // 0x180fb34a8: mov qword ptr [rbp - 0x98], r13
    *(uint64_t*)0x7fff001fed98 = v15827;

    // 0x180fb34b3: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v15846;

    // 0x180fb34cd: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v15699;

    // 0x180fb34d1: mov qword ptr [rbp - 0x140], r12
    *(uint64_t*)0x7fff001fecf0 = v14605;

    // 0x180fb34f0: mov qword ptr [rbp - 0x88], r8
    *(uint64_t*)0x7fff001feda8 = v15928;

    // 0x180fb34f7: mov qword ptr [rbp - 0x38], r11
    *(uint64_t*)0x7fff001fedf8 = v14848;

    // 0x180fb350f: cmp dword ptr [rbp - 0x50], eax
    *(bytes<0>*)<sym> = 0xffc0fafb;

    // 0x180fb3534: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0xff890ec5;

    // 0x180fb353c: test esi, 0x7fffff
    *(bytes<0>*)<sym> = 0x76f13b;

    // 0x180fb357d: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180fb35e7: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v16125;

    // 0x180fb35f3: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v16284;

    // 0x180fb3610: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v16329;

    // 0x180fb3630: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v16346;

    // 0x180fb3645: cmp r8w, r9w
    *(bytes<0>*)<sym> = 0xfafb;

    // 0x180fb3650: cmp r15w, r9w
    *(bytes<0>*)<sym> = 0xf7fe;

    // 0x180fb3682: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x4482;

    // 0x180fb368c: test edi, 0x7fff
    *(bytes<0>*)<sym> = 0x3b7e;

    // 0x180fb369c: cmp dx, r8w
    *(bytes<0>*)<sym> = 0x6b50;

    // 0x180fb36a8: test eax, 0x7fff
    *(bytes<0>*)<sym> = 0x6b50;

    // 0x180fb36f4: mov dword ptr [rbp - 0xb0], edx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180fb373f: mov qword ptr [rbp - 0x130], r8
    *(uint64_t*)0x7fff001fed00 = v16772;

    // 0x180fb375b: cmp ax, bx
    *(bytes<0>*)<sym> = 0xfafb;

    // 0x180fb3764: cmp dx, bx
    *(bytes<0>*)<sym> = 0xf5fe;

    // 0x180fb379a: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x410;

    // 0x180fb37a5: test edi, 0xfff
    *(bytes<0>*)<sym> = 0xbf0;

    // 0x180fb37b5: cmp si, r8w
    *(bytes<0>*)<sym> = 0xd00;

    // 0x180fb37c8: mov dword ptr [rdi + rsi], r8d
    *(uint8_t*)0x180331093 = 0x0;
    *(uint8_t*)0x180331092 = 0x0;
    *(uint8_t*)0x180331091 = 0x0;
    *(uint8_t*)0x180331090 = 0x0;
    *(uint32_t*)0x180331090 = 0x0;

    // 0x180fb37e6: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x1803310a7 = 0x0;
    *(uint8_t*)0x1803310a6 = 0x0;
    *(uint8_t*)0x1803310a5 = 0x0;
    *(uint8_t*)0x1803310a4 = 0x0;
    *(uint8_t*)0x1803310a3 = 0x0;
    *(uint8_t*)0x1803310a2 = 0x0;
    *(uint8_t*)0x1803310a1 = 0x0;
    *(uint8_t*)0x1803310a0 = 0x0;
    *(uint8_t*)0x18033109f = 0x0;
    *(uint8_t*)0x18033109e = 0x0;
    *(uint8_t*)0x18033109d = 0x0;
    *(uint8_t*)0x18033109c = 0x0;
    *(uint8_t*)0x18033109b = 0x0;
    *(uint8_t*)0x18033109a = 0x0;
    *(uint8_t*)0x180331099 = 0x0;
    *(uint128_t*)0x180331098 = 0x0;

    // 0x180fb37f1: movups xmmword ptr [rdi + rsi], xmm0
    *(uint8_t*)0x1803310b7 = 0x0;
    *(uint8_t*)0x1803310b6 = 0x0;
    *(uint8_t*)0x1803310b5 = 0x0;
    *(uint8_t*)0x1803310b4 = 0x0;
    *(uint8_t*)0x1803310b3 = 0x0;
    *(uint8_t*)0x1803310b2 = 0x0;
    *(uint8_t*)0x1803310b1 = 0x0;
    *(uint8_t*)0x1803310b0 = 0x0;
    *(uint8_t*)0x1803310af = 0x0;
    *(uint8_t*)0x1803310ae = 0x0;
    *(uint8_t*)0x1803310ad = 0x0;
    *(uint8_t*)0x1803310ac = 0x0;
    *(uint8_t*)0x1803310ab = 0x0;
    *(uint8_t*)0x1803310aa = 0x0;
    *(uint8_t*)0x1803310a9 = 0x0;
    *(uint128_t*)0x1803310a8 = 0x0;

    // 0x180fb37ff: test r15d, 0xfff
    *(bytes<0>*)<sym> = 0xd00;

    // 0x180fb38f1: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v17401;

    // 0x180fb3934: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0xa6;
    *(uint8_t*)0x7fff001fed96 = 0x4d;
    *(uint8_t*)0x7fff001fed95 = 0x69;
    *(uint8_t*)0x7fff001fed94 = 0xa4;
    *(uint8_t*)0x7fff001fed93 = 0xa8;
    *(uint8_t*)0x7fff001fed92 = 0x84;
    *(uint8_t*)0x7fff001fed91 = 0x8b;
    *(uint64_t*)0x7fff001fed90 = v17479;

    // 0x180fb3981: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v17580;

    // 0x180fb39d4: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17600;

    // 0x180fb39f2: mov qword ptr [rbp - 0x10], r15
    *(uint64_t*)0x7fff001fee20 = v17706;

    // 0x180fb3a0a: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v17757;

    // 0x180fb3a46: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v17813;

    // 0x180fb3ae5: mov qword ptr [rbp - 0x120], rdx
    *(uint64_t*)0x7fff001fed10 = v17998;

    // 0x180fb3b2b: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v18076;

    // 0x180fb3b60: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v18116;

    // 0x180fb3b6f: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v18137;

    // 0x180fb3b79: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v18158;

    // 0x180fb3bce: mov dword ptr [r9 + rcx], r13d
    *(uint8_t*)0x1803310bb = 0x0;
    *(uint8_t*)0x1803310ba = 0x0;
    *(uint8_t*)0x1803310b9 = 0x0;
    *(uint8_t*)0x1803310b8 = 0x0;
    *(uint32_t*)0x1803310b8 = 0x0;

    // 0x180fb3beb: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v18292;

    // 0x180fb3c19: mov qword ptr [r11 + rcx], r14
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v18104;

    // 0x180fb3c20: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v18363;

    // 0x180fb3c2e: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v18392;

    // 0x180fb3d50: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v18732;

    // 0x180fb3d91: mov qword ptr [rbp - 0x118], r11
    *(uint8_t*)0x7fff001fed1f = t843;
    *(uint8_t*)0x7fff001fed1e = t844;
    *(uint8_t*)0x7fff001fed1d = t845;
    *(uint8_t*)0x7fff001fed1c = t846;
    *(uint8_t*)0x7fff001fed1b = t847;
    *(uint8_t*)0x7fff001fed1a = t848;
    *(uint8_t*)0x7fff001fed19 = t849;
    *(uint64_t*)0x7fff001fed18 = v18816;

    // 0x180fb3e19: and r8d, edx
    *(bytes<0>*)<sym> = t850;

    // 0x180fb3e1c: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t851;
    *(uint8_t*)0x7fff001fee26 = t852;
    *(uint8_t*)0x7fff001fee25 = t853;
    *(uint8_t*)0x7fff001fee24 = t854;
    *(uint8_t*)0x7fff001fee23 = t855;
    *(uint8_t*)0x7fff001fee22 = t856;
    *(uint8_t*)0x7fff001fee21 = t857;
    *(uint64_t*)0x7fff001fee20 = v18973;

    // 0x180fb3e4b: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v19032;

    // 0x180fb3e7f: mov qword ptr [r10 + rcx], r9
    *(uint8_t*)0x1803310c7 = 0x0;
    *(uint8_t*)0x1803310c6 = 0x0;
    *(uint8_t*)0x1803310c5 = 0x0;
    *(uint8_t*)0x1803310c4 = 0x0;
    *(uint8_t*)0x1803310c3 = 0x0;
    *(uint8_t*)0x1803310c2 = 0x0;
    *(uint8_t*)0x1803310c1 = 0x0;
    *(uint64_t*)0x1803310c0 = v19087;

    // 0x180fb3e9f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v19134;

    // 0x180fb3ee4: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v19221;

    // 0x180fb4066: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v19674;

    // 0x180fb4092: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v19719;

    // 0x180fb409c: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t858;
    *(uint8_t*)0x7fff001fedfe = t859;
    *(uint8_t*)0x7fff001fedfd = t860;
    *(uint8_t*)0x7fff001fedfc = t861;
    *(uint8_t*)0x7fff001fedfb = t862;
    *(uint8_t*)0x7fff001fedfa = t863;
    *(uint8_t*)0x7fff001fedf9 = t864;
    *(uint64_t*)0x7fff001fedf8 = v19761;

    // 0x180fb414c: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v19365;

    // 0x180fb4161: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v19987;

    // 0x180fb4168: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = t865;
    *(uint8_t*)0x7fff001fedd6 = t866;
    *(uint8_t*)0x7fff001fedd5 = t867;
    *(uint8_t*)0x7fff001fedd4 = t868;
    *(uint8_t*)0x7fff001fedd3 = t869;
    *(uint8_t*)0x7fff001fedd2 = t870;
    *(uint8_t*)0x7fff001fedd1 = t871;
    *(uint64_t*)0x7fff001fedd0 = v20009;

    // 0x180fb41b0: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = t872;
    *(uint8_t*)0x7fff001fed7e = t873;
    *(uint8_t*)0x7fff001fed7d = t874;
    *(uint8_t*)0x7fff001fed7c = t875;
    *(uint8_t*)0x7fff001fed7b = t876;
    *(uint8_t*)0x7fff001fed7a = t877;
    *(uint8_t*)0x7fff001fed79 = t878;
    *(uint64_t*)0x7fff001fed78 = v20096;

    // 0x180fb427a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t879;
    *(uint8_t*)0x7fff001fedf6 = t880;
    *(uint8_t*)0x7fff001fedf5 = t881;
    *(uint8_t*)0x7fff001fedf4 = t882;
    *(uint8_t*)0x7fff001fedf3 = t883;
    *(uint8_t*)0x7fff001fedf2 = t884;
    *(uint8_t*)0x7fff001fedf1 = t885;
    *(uint64_t*)0x7fff001fedf0 = v20332;

    // 0x180fb435f: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t886;
    *(uint8_t*)0x7fff001fede6 = t887;
    *(uint8_t*)0x7fff001fede5 = t888;
    *(uint8_t*)0x7fff001fede4 = t889;
    *(uint8_t*)0x7fff001fede3 = t890;
    *(uint8_t*)0x7fff001fede2 = t891;
    *(uint8_t*)0x7fff001fede1 = t892;
    *(uint64_t*)0x7fff001fede0 = v20601;

    // 0x180fb44c5: mov qword ptr [r12], rdi
    *(uint8_t*)0x7fff001fee47 = t893;
    *(uint8_t*)0x7fff001fee46 = t894;
    *(uint8_t*)0x7fff001fee45 = t895;
    *(uint8_t*)0x7fff001fee44 = t896;
    *(uint8_t*)0x7fff001fee43 = t897;
    *(uint8_t*)0x7fff001fee42 = t898;
    *(uint8_t*)0x7fff001fee41 = t899;
    *(uint64_t*)0x7fff001fee40 = v21001;

    // 0x180fb44cd: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t900;
    *(uint8_t*)0x7fff001fee4e = t901;
    *(uint8_t*)0x7fff001fee4d = t902;
    *(uint8_t*)0x7fff001fee4c = t903;
    *(uint8_t*)0x7fff001fee4b = t904;
    *(uint8_t*)0x7fff001fee4a = t905;
    *(uint8_t*)0x7fff001fee49 = t906;
    *(uint64_t*)0x7fff001fee48 = v21014;

    // 0x180fb44d9: mov qword ptr [r12 + 0x38], rdi
    *(uint8_t*)0x7fff001fee7f = t907;
    *(uint8_t*)0x7fff001fee7e = t908;
    *(uint8_t*)0x7fff001fee7d = t909;
    *(uint8_t*)0x7fff001fee7c = t910;
    *(uint8_t*)0x7fff001fee7b = t911;
    *(uint8_t*)0x7fff001fee7a = t912;
    *(uint8_t*)0x7fff001fee79 = t913;
    *(uint64_t*)0x7fff001fee78 = v21027;

    // 0x180fb44e2: mov qword ptr [r12 + 0x78], rdi
    *(uint8_t*)0x7fff001feebf = t914;
    *(uint8_t*)0x7fff001feebe = t915;
    *(uint8_t*)0x7fff001feebd = t916;
    *(uint8_t*)0x7fff001feebc = t917;
    *(uint8_t*)0x7fff001feebb = t918;
    *(uint8_t*)0x7fff001feeba = t919;
    *(uint8_t*)0x7fff001feeb9 = t920;
    *(uint64_t*)0x7fff001feeb8 = v21040;

    // 0x180fb44eb: mov qword ptr [r12 + 0x80], rdi
    *(uint8_t*)0x7fff001feec7 = t921;
    *(uint8_t*)0x7fff001feec6 = t922;
    *(uint8_t*)0x7fff001feec5 = t923;
    *(uint8_t*)0x7fff001feec4 = t924;
    *(uint8_t*)0x7fff001feec3 = t925;
    *(uint8_t*)0x7fff001feec2 = t926;
    *(uint8_t*)0x7fff001feec1 = t927;
    *(uint64_t*)0x7fff001feec0 = v21053;

    // 0x180fb44f3: mov qword ptr [r12 + 0xc8], r10
    *(uint8_t*)0x7fff001fef0f = t928;
    *(uint8_t*)0x7fff001fef0e = t929;
    *(uint8_t*)0x7fff001fef0d = t930;
    *(uint8_t*)0x7fff001fef0c = t931;
    *(uint8_t*)0x7fff001fef0b = t932;
    *(uint8_t*)0x7fff001fef0a = t933;
    *(uint8_t*)0x7fff001fef09 = t934;
    *(uint64_t*)0x7fff001fef08 = v20668;

    // 0x180fb44fb: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t935;
    *(uint8_t*)0x7fff001fefb6 = t936;
    *(uint8_t*)0x7fff001fefb5 = t937;
    *(uint8_t*)0x7fff001fefb4 = t938;
    *(uint8_t*)0x7fff001fefb3 = t939;
    *(uint8_t*)0x7fff001fefb2 = t940;
    *(uint8_t*)0x7fff001fefb1 = t941;
    *(uint64_t*)0x7fff001fefb0 = v20943;

    // 0x180fb452f: mov qword ptr [r12 + 0x190], rax
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v21135;

    // 0x180fb460e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t942;
    *(uint8_t*)0x7fff001fefde = t943;
    *(uint8_t*)0x7fff001fefdd = t944;
    *(uint8_t*)0x7fff001fefdc = t945;
    *(uint8_t*)0x7fff001fefdb = t946;
    *(uint8_t*)0x7fff001fefda = t947;
    *(uint8_t*)0x7fff001fefd9 = t948;
    *(uint64_t*)0x7fff001fefd8 = v21372;

    // 0x180fb464c: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t949;
    *(uint8_t*)0x7fff001fefe6 = t950;
    *(uint8_t*)0x7fff001fefe5 = t951;
    *(uint8_t*)0x7fff001fefe4 = t952;
    *(uint8_t*)0x7fff001fefe3 = t953;
    *(uint8_t*)0x7fff001fefe2 = t954;
    *(uint8_t*)0x7fff001fefe1 = t955;
    *(uint64_t*)0x7fff001fefe0 = v21429;

    // 0x180fb4665: mov qword ptr [r12 + 0x1a8], rsi
    *(uint8_t*)0x7fff001fefef = 0xd8;
    *(uint8_t*)0x7fff001fefee = 0x36;
    *(uint8_t*)0x7fff001fefed = 0x4e;
    *(uint8_t*)0x7fff001fefec = 0xab;
    *(uint8_t*)0x7fff001fefeb = 0xdf;
    *(uint8_t*)0x7fff001fefea = 0x31;
    *(uint8_t*)0x7fff001fefe9 = 0x8;
    *(uint64_t*)0x7fff001fefe8 = v21454;

    // 0x1808b4d20: push rbp
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x1;
    *(uint8_t*)0x7fff001fee33 = 0x80;
    *(uint8_t*)0x7fff001fee32 = 0x40;
    *(uint8_t*)0x7fff001fee31 = 0x3c;
    *(uint64_t*)0x7fff001fee30 = v21673;

    // 0x1808b4d38: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t956;
    *(uint8_t*)0x7fff001fedd6 = t957;
    *(uint8_t*)0x7fff001fedd5 = t958;
    *(uint8_t*)0x7fff001fedd4 = t959;
    *(uint8_t*)0x7fff001fedd3 = t960;
    *(uint8_t*)0x7fff001fedd2 = t961;
    *(uint8_t*)0x7fff001fedd1 = t962;
    *(uint64_t*)0x7fff001fedd0 = v21702;

    // 0x1808b4d51: mov ecx, eax
    *(bytes<0>*)<sym> = t963;

    // 0x1808b4ddb: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t964;
    *(uint8_t*)0x7fff001fedb6 = t965;
    *(uint8_t*)0x7fff001fedb5 = t966;
    *(uint8_t*)0x7fff001fedb4 = t967;
    *(uint8_t*)0x7fff001fedb3 = t960;
    *(uint8_t*)0x7fff001fedb2 = t961;
    *(uint8_t*)0x7fff001fedb1 = t962;
    *(uint64_t*)0x7fff001fedb0 = v21733;

    // 0x1808b4e14: mov qword ptr [rbp - 0x78], r11
    *(uint8_t*)0x7fff001fedbf = t968;
    *(uint8_t*)0x7fff001fedbe = t969;
    *(uint8_t*)0x7fff001fedbd = t970;
    *(uint8_t*)0x7fff001fedbc = t971;
    *(uint8_t*)0x7fff001fedbb = t972;
    *(uint8_t*)0x7fff001fedba = t973;
    *(uint8_t*)0x7fff001fedb9 = t974;
    *(uint64_t*)0x7fff001fedb8 = v21844;

    // 0x1808b4e2a: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t975;
    *(uint8_t*)0x7fff001fece6 = t976;
    *(uint8_t*)0x7fff001fece5 = t977;
    *(uint8_t*)0x7fff001fece4 = t978;
    *(uint8_t*)0x7fff001fece3 = t979;
    *(uint8_t*)0x7fff001fece2 = t980;
    *(uint8_t*)0x7fff001fece1 = t981;
    *(uint64_t*)0x7fff001fece0 = v21973;

    // 0x1808b4e70: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t982;
    *(uint8_t*)0x7fff001fecee = t983;
    *(uint8_t*)0x7fff001feced = t984;
    *(uint8_t*)0x7fff001fecec = t985;
    *(uint8_t*)0x7fff001feceb = t986;
    *(uint8_t*)0x7fff001fecea = t987;
    *(uint8_t*)0x7fff001fece9 = t988;
    *(uint64_t*)0x7fff001fece8 = v22053;

    // 0x1808b4e81: and r15d, ebx
    *(bytes<0>*)<sym> = t989;

    // 0x1808b4e8c: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t990;
    *(uint8_t*)0x7fff001fee0e = t991;
    *(uint8_t*)0x7fff001fee0d = t992;
    *(uint8_t*)0x7fff001fee0c = t993;
    *(uint8_t*)0x7fff001fee0b = t994;
    *(uint8_t*)0x7fff001fee0a = t995;
    *(uint8_t*)0x7fff001fee09 = t996;
    *(uint64_t*)0x7fff001fee08 = v22076;

    // 0x1808b4e9f: cmp r13, rax
    *(bytes<0>*)<sym> = t997;

    // 0x1808b4eb2: cmp r13, rax
    *(bytes<0>*)<sym> = t998;

    // 0x1808b4ec9: cmp r11, rax
    *(bytes<0>*)<sym> = t999;

    // 0x1808b4ed0: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22159;

    // 0x1808b4ed7: mov eax, r8d
    *(bytes<0>*)<sym> = t1000;

    // 0x1808b4eec: movzx eax, al
    *(bytes<0>*)<sym> = t1001;
    *(bytes<0>*)<sym> = t1002;

    // 0x1808b4ef6: mov qword ptr [rbp - 0xe0], r10
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x7f;
    *(uint8_t*)0x7fff001fed52 = 0xff;
    *(uint8_t*)0x7fff001fed51 = 0xb6;
    *(uint64_t*)0x7fff001fed50 = v21700;

    // 0x1808b4f1d: cmp r11, rax
    *(bytes<0>*)<sym> = t1003;

    // 0x1808b4f24: mov qword ptr [rbp - 0x118], r12
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xee;
    *(uint64_t*)0x7fff001fed18 = v20999;

    // 0x1808b4f2f: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t1004;
    *(uint8_t*)0x7fff001fed5e = t1005;
    *(uint8_t*)0x7fff001fed5d = t1006;
    *(uint8_t*)0x7fff001fed5c = t1007;
    *(uint8_t*)0x7fff001fed5b = t1008;
    *(uint8_t*)0x7fff001fed5a = t1009;
    *(uint8_t*)0x7fff001fed59 = t1010;
    *(uint64_t*)0x7fff001fed58 = v22290;

    // 0x1808b4f3b: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t1011;
    *(uint8_t*)0x7fff001fedae = t1012;
    *(uint8_t*)0x7fff001fedad = t1013;
    *(uint8_t*)0x7fff001fedac = t1014;
    *(uint8_t*)0x7fff001fedab = t1015;
    *(uint8_t*)0x7fff001fedaa = t1016;
    *(uint8_t*)0x7fff001feda9 = t1017;
    *(uint64_t*)0x7fff001feda8 = v22303;

    // 0x1808b4f47: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t1018;
    *(uint8_t*)0x7fff001fede6 = t1019;
    *(uint8_t*)0x7fff001fede5 = t1020;
    *(uint8_t*)0x7fff001fede4 = t1021;
    *(uint8_t*)0x7fff001fede3 = t1022;
    *(uint8_t*)0x7fff001fede2 = t1023;
    *(uint8_t*)0x7fff001fede1 = t1024;
    *(uint64_t*)0x7fff001fede0 = v22316;

    // 0x1808b4f53: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1025;
    *(uint8_t*)0x7fff001feda6 = t1026;
    *(uint8_t*)0x7fff001feda5 = t1027;
    *(uint8_t*)0x7fff001feda4 = t1028;
    *(uint8_t*)0x7fff001feda3 = t1029;
    *(uint8_t*)0x7fff001feda2 = t1030;
    *(uint8_t*)0x7fff001feda1 = t1031;
    *(uint64_t*)0x7fff001feda0 = v22329;

    // 0x1808b4f6a: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1032;
    *(uint8_t*)0x7fff001fed9e = t1033;
    *(uint8_t*)0x7fff001fed9d = t1034;
    *(uint8_t*)0x7fff001fed9c = t1035;
    *(uint8_t*)0x7fff001fed9b = t1036;
    *(uint8_t*)0x7fff001fed9a = t1037;
    *(uint8_t*)0x7fff001fed99 = t1038;
    *(uint64_t*)0x7fff001fed98 = v22344;

    // 0x1808b4f79: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v22357;

    // 0x1808b4f85: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v22370;

    // 0x1808b4f99: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = t1039;
    *(uint8_t*)0x7fff001fed06 = t1040;
    *(uint8_t*)0x7fff001fed05 = t1041;
    *(uint8_t*)0x7fff001fed04 = t1042;
    *(uint8_t*)0x7fff001fed03 = t1043;
    *(uint8_t*)0x7fff001fed02 = t1044;
    *(uint8_t*)0x7fff001fed01 = t1045;
    *(uint64_t*)0x7fff001fed00 = v22385;

    // 0x1808b4fa8: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v22398;

    // 0x1808b4fb7: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22411;

    // 0x1808b4fcc: mov dword ptr [rax + rdx], r8d
    *(uint8_t*)0x7fff001fed7b = t1046;
    *(uint8_t*)0x7fff001fed7a = t1047;
    *(uint8_t*)0x7fff001fed79 = t1048;
    *(uint32_t*)0x7fff001fed78 = t1049;

    // 0x1808b5031: mov qword ptr [rbp - 0x20], r13
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v22140;

    // 0x1808b5046: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0xff;
    *(uint8_t*)0x7fff001fee26 = 0xff;
    *(uint8_t*)0x7fff001fee25 = 0xff;
    *(uint8_t*)0x7fff001fee24 = 0xff;
    *(uint8_t*)0x7fff001fee23 = 0xff;
    *(uint8_t*)0x7fff001fee22 = 0xff;
    *(uint8_t*)0x7fff001fee21 = 0xfd;
    *(uint64_t*)0x7fff001fee20 = v22566;

    // 0x1808b5084: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t1050;
    *(uint8_t*)0x7fff001fed0e = t1051;
    *(uint8_t*)0x7fff001fed0d = t1052;
    *(uint8_t*)0x7fff001fed0c = t1053;
    *(uint8_t*)0x7fff001fed0b = t1054;
    *(uint8_t*)0x7fff001fed0a = t1055;
    *(uint8_t*)0x7fff001fed09 = t1056;
    *(uint64_t*)0x7fff001fed08 = v22652;

    // 0x1808b509e: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22277;

    // 0x1808b50da: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff297 = t1057;
    *(uint8_t*)0x7fff001ff296 = t1058;
    *(uint8_t*)0x7fff001ff295 = t1059;
    *(uint8_t*)0x7fff001ff294 = t1060;
    *(uint8_t*)0x7fff001ff293 = t1061;
    *(uint8_t*)0x7fff001ff292 = t1062;
    *(uint8_t*)0x7fff001ff291 = t1063;
    *(uint64_t*)0x7fff001ff290 = v22753;

    // 0x1808b514c: add eax, r8d
    *(bytes<0>*)<sym> = t1064;

    // 0x1808b5152: cmp rcx, rdi
    *(bytes<0>*)<sym> = t1065;

    // 0x1808b515c: cmp rdx, 0xc
    *(bytes<0>*)<sym> = t1066;

    // 0x1808b5160: adc r9d, eax
    *(bytes<0>*)<sym> = t1067;

    // 0x1808b51b4: mov qword ptr [rbp - 0x40], r14
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x7f;
    *(uint8_t*)0x7fff001fedf4 = 0xff;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x1f;
    *(uint8_t*)0x7fff001fedf1 = 0xf0;
    *(uint64_t*)0x7fff001fedf0 = v22785;

    // 0x1808b51c9: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22119;

    // 0x1808b51e9: add eax, r8d
    *(bytes<0>*)<sym> = t1068;

    // 0x1808b51ec: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = t1069;
    *(uint8_t*)0x7fff001fed86 = t1070;
    *(uint8_t*)0x7fff001fed85 = t1071;
    *(uint8_t*)0x7fff001fed84 = t1072;
    *(uint8_t*)0x7fff001fed83 = t1073;
    *(uint8_t*)0x7fff001fed82 = t1074;
    *(uint8_t*)0x7fff001fed81 = t1075;
    *(uint64_t*)0x7fff001fed80 = v22823;

    // 0x1808b5207: cmp rcx, r8
    *(bytes<0>*)<sym> = t1076;

    // 0x1808b5219: cmp rcx, 0xc
    *(bytes<0>*)<sym> = t1077;

    // 0x1808b521d: adc r9d, eax
    *(bytes<0>*)<sym> = t1078;

    // 0x1808b523c: mov qword ptr [rbp - 0x120], rdx
    *(uint8_t*)0x7fff001fed17 = t1079;
    *(uint8_t*)0x7fff001fed16 = t1080;
    *(uint8_t*)0x7fff001fed15 = t1081;
    *(uint8_t*)0x7fff001fed14 = t1082;
    *(uint8_t*)0x7fff001fed13 = t1083;
    *(uint8_t*)0x7fff001fed12 = t1084;
    *(uint8_t*)0x7fff001fed11 = t1085;
    *(uint64_t*)0x7fff001fed10 = v23194;

    // 0x1808b5246: mov qword ptr [rbp - 0x38], r12
    *(uint8_t*)0x7fff001fedff = t1086;
    *(uint8_t*)0x7fff001fedfe = t1087;
    *(uint8_t*)0x7fff001fedfd = t1088;
    *(uint8_t*)0x7fff001fedfc = t1089;
    *(uint8_t*)0x7fff001fedfb = t1090;
    *(uint8_t*)0x7fff001fedfa = t1091;
    *(uint8_t*)0x7fff001fedf9 = t1092;
    *(uint64_t*)0x7fff001fedf8 = v22986;

    // 0x1808b524a: mov ebx, r8d
    *(bytes<0>*)<sym> = t1093;

    // 0x1808b5250: mov eax, edi
    *(bytes<0>*)<sym> = t1094;

    // 0x1808b5254: mov ecx, ebx
    *(bytes<0>*)<sym> = t1095;

    // 0x1808b5256: mov r9d, ebx
    *(bytes<0>*)<sym> = t1095;

    // 0x1808b5259: mov byte ptr [rbp - 3], bl
    *(uint8_t*)0x7fff001fee2d = t1096;
    *(uint8_t*)0x7fff001fee2d = t1096;

    // 0x1808b525f: lea ebx, [rax + rax]
    *(bytes<0>*)<sym> = t1097;

    // 0x1808b5264: lea ebx, [rdi + rdx]
    *(bytes<0>*)<sym> = t1098;

    // 0x1808b5270: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t1099;
    *(uint8_t*)0x7fff001fee06 = t1100;
    *(uint8_t*)0x7fff001fee05 = t1101;
    *(uint8_t*)0x7fff001fee04 = t1102;
    *(uint8_t*)0x7fff001fee03 = t1103;
    *(uint8_t*)0x7fff001fee02 = t1104;
    *(uint8_t*)0x7fff001fee01 = t1105;
    *(uint64_t*)0x7fff001fee00 = v23282;

    // 0x1808b5274: mov ecx, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x1808b5281: mov r13d, edx
    *(bytes<0>*)<sym> = t1106;

    // 0x1808b528b: cmp r10b, cl
    *(bytes<0>*)<sym> = t1107;

    // 0x1808b5294: cmp r10b, bl
    *(bytes<0>*)<sym> = t1108;

    // 0x1808b53ae: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedef = t1109;
    *(uint8_t*)0x7fff001fedee = t1110;
    *(uint8_t*)0x7fff001feded = t1111;
    *(uint8_t*)0x7fff001fedec = t1112;
    *(uint8_t*)0x7fff001fedeb = t1113;
    *(uint8_t*)0x7fff001fedea = t1114;
    *(uint8_t*)0x7fff001fede9 = t1115;
    *(uint64_t*)0x7fff001fede8 = v23681;

    // 0x1808b53c7: mov eax, r15d
    *(bytes<0>*)<sym> = t1116;

    // 0x1808b53ca: neg eax
    *(bytes<0>*)<sym> = t1117;

    // 0x1808b53d1: and eax, ebx
    *(bytes<0>*)<sym> = t1118;

    // 0x1808b53d8: sub ecx, r15d
    *(bytes<0>*)<sym> = t1119;

    // 0x1808b53db: and ecx, ebx
    *(bytes<0>*)<sym> = t1120;

    // 0x1808b53df: test eax, eax
    *(bytes<0>*)<sym> = v23741;

    // 0x1808b53e5: add r12d, esi
    *(bytes<0>*)<sym> = t1121;

    // 0x1808b53eb: neg edx
    *(bytes<0>*)<sym> = t1122;

    // 0x1808b53ed: and edx, ebx
    *(bytes<0>*)<sym> = t1123;

    // 0x1808b53ef: cmp ecx, eax
    *(bytes<0>*)<sym> = t1124;

    // 0x1808b53f1: sbb r12d, 0
    *(bytes<0>*)<sym> = t1125;

    // 0x1808b53f5: neg r12d
    *(bytes<0>*)<sym> = t1126;

    // 0x1808b53f8: and r12d, ebx
    *(bytes<0>*)<sym> = t1127;

    // 0x1808b53ff: test edx, edx
    *(bytes<0>*)<sym> = v23804;

    // 0x1808b5407: and eax, esi
    *(bytes<0>*)<sym> = t1128;
```
