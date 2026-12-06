# Devirtualized pseudocode — chain bdll_1803f51d1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803f51d1` |
| seed | `0xdf656ea28c358535` |
| insns_emulated | `4000` |
| expected_insns | `2305` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1811cccdd` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3498 |
| raw mem_writes | 3269 |
| stmts after lifting | 6767 |
| constant-only writes before fold | 4889 |
| constant-only writes after fold  | 4889 |
| byte-stores coalesced | 341 |
| stmts killed by DCE | 3797 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x127b7d07498c514
   r12 = 0x0
   r13 = 0x1dbe83a
   rsp = 0x7fff001febb0
   rip = 0x1811ccce0
```

## CSE common sub-expressions

```
    t1 = (v3089 + v3663)
    t2 = (v10283 - v10285)
    t3 = (v10295 + v10287)
    t4 = (v10478 + v10465)
    t5 = (v10471 - v10480)
    t6 = (v10496 + v10488)
    t7 = (v10465 + v10510)
    t8 = (v10552 ^ v10579)
    t9 = (v10581 >> 0x1e)
   t10 = (v10595 - v10588)
   t11 = (v10667 - v10588)
   t12 = (v10588 + v10663)
   t13 = (v10669 - v10663)
   t14 = (v10597 - v10663)
   t15 = zext<?>(v10819)
   t16 = (v10820 ^ v10811)
   t17 = (v10822 & v10792)
   t18 = (v10836 - v10829)
   t19 = (v10850 - v10829)
   t20 = (v10852 - v10846)
   t21 = (v10829 + v10874)
   t22 = (v10838 - v10874)
   t23 = (v11137 - v10915)
   t24 = (v11185 - v11215)
   t25 = (v11215 + v11233)
   t26 = (v11245 - v11237)
   t27 = (v11255 + v11247)
   t28 = (v11223 - v11233)
   t29 = zext<?>(v11296)
   t30 = zext<?>(v11304)
   t31 = zext<?>(v11313)
   t32 = zext<?>(v11320)
   t33 = (v11329 >> 0x18)
   t34 = zext<?>(v11349)
   t35 = zext<?>(v11395)
   t36 = zext<?>(v11403)
   t37 = (v11413 >> 0x19)
   t38 = zext<?>(v11442)
   t39 = concat(0x0, (((~(v11460) & ~(v11464)) == 1) ? 0x1 : 0x0))
   t40 = concat(0x0, (((~(v11477) & ~(v11481)) == 1) ? 0x1 : 0x0))
   t41 = zext<?>(v11485)
   t42 = zext<?>(v11496)
   t43 = zext<?>(v11504)
   t44 = zext<?>(v11513)
   t45 = zext<?>(v11522)
   t46 = (v11514 << 0x19)
   t47 = (v11404 | v11530)
   t48 = (v11415 >> 0x31)
   t49 = zext<?>(v11562)
   t50 = (v11570 >> 0x32)
   t51 = concat(0x0, (((~(v11595) & ~(v11599)) == 1) ? 0x1 : 0x0))
   t52 = zext<?>(v11603)
   t53 = concat(0x0, ((v11624 == 1) ? 0x1 : 0x0))
   t54 = zext<?>(v11628)
   t55 = zext<?>(v11636)
   t56 = concat(0x0, (((~(v11653) & ~(v11657)) == 1) ? 0x1 : 0x0))
   t57 = zext<?>(v11661)
   t58 = zext<?>(v11670)
   t59 = concat(0x0, ((v11691 == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v11695)
   t61 = zext<?>(v11703)
   t62 = zext<?>(v11711)
   t63 = zext<?>(v11720)
   t64 = zext<?>(v11729)
   t65 = zext<?>(v11738)
   t66 = (v11537 & v11747)
   t67 = (v11749 - v11764)
   t68 = (v11772 + v11780)
   t69 = (v11739 << 0x32)
   t70 = (v11782 + v11790)
   t71 = (v11805 + v11764)
   t72 = (v11851 ^ v2983)
   t73 = (v11866 - v11859)
   t74 = (v11891 - v11859)
   t75 = (v11885 + v11859)
   t76 = (v11901 + v11859)
   t77 = (v15439 + v16013)
   t78 = zext<?>(v19111)
   t79 = zext<?>(v19114)
   t80 = zext<?>(v19123)
   t81 = zext<?>(v19126)
   t82 = zext<?>(v19137)
   t83 = zext<?>(v19145)
   t84 = (v19153 >> 0x19)
   t85 = (v19173 >> 0x19)
   t86 = concat(0x0, (((~(v19191) & ~(v19195)) == 1) ? 0x1 : 0x0))
   t87 = concat(0x0, ((v19211 == 0) ? 0x1 : 0x0))
   t88 = zext<?>(v19215)
   t89 = zext<?>(v19226)
   t90 = zext<?>(v19235)
   t91 = (v19236 << 0x19)
   t92 = (v19146 | v19246)
   t93 = zext<?>(v19260)
   t94 = (v19268 >> 0x32)
   t95 = (v19107 >> 0x32)
   t96 = zext<?>(v19284)
   t97 = zext<?>(v19293)
   t98 = zext<?>(v19302)
   t99 = concat(0x0, (((~(v19319) & ~(v19323)) == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, ((v19339 == 1) ? 0x1 : 0x0))
  t101 = zext<?>(v19343)
  t102 = zext<?>(v19351)
  t103 = concat(0x0, ((v19378 == 0) ? 0x1 : 0x0))
  t104 = concat(0x0, ((v19378 == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v19384)
  t106 = zext<?>(v19392)
  t107 = zext<?>(v19400)
  t108 = zext<?>(v19409)
  t109 = zext<?>(v19418)
  t110 = (v19419 << 0x32)
  t111 = (v19253 & v19434)
  t112 = (v19436 | v19427)
  t113 = (v19452 ^ v19450)
  t114 = (v19454 * v19450)
  t115 = (v19465 >> 0x3c)
  t116 = (v19474 >> 0x20)
  t117 = (v19476 >> (zext<64>(extract<7:0>(v19467)) & 0x3f))
  t118 = (v19483 ^ v19461)
  t119 = (v19499 ^ v19497)
  t120 = (v19501 * v19497)
  t121 = (v19512 >> 0x3c)
  t122 = (v19521 >> 0x20)
  t123 = (v19523 >> (zext<64>(extract<7:0>(v19514)) & 0x3f))
  t124 = (v19490 * v19450)
  t125 = (v19530 ^ v19508)
  t126 = (v19541 * v19497)
  t127 = (v19548 ^ v19537)
  t128 = concat(0x0, ((v19576 == 1) ? 0x1 : 0x0))
  t129 = (v19589 ^ v19587)
  t130 = (v19602 * v19587)
  t131 = (v19613 >> 0x3c)
  t132 = (v19622 >> 0x20)
  t133 = (v19624 >> (zext<64>(extract<7:0>(v19615)) & 0x3f))
  t134 = (v19631 ^ v19609)
  t135 = (v19638 * v19587)
  t136 = (v19645 ^ v19559)
  t137 = concat(0x0, ((v19682 == 1) ? 0x1 : 0x0))
  t138 = (v19443 ^ v19699)
  t139 = (v19701 * v19699)
  t140 = (v19712 >> 0x3c)
  t141 = (v19721 >> 0x20)
  t142 = (v19723 >> (zext<64>(extract<7:0>(v19714)) & 0x3f))
  t143 = (v19730 ^ v19708)
  t144 = (v19737 * v19699)
  t145 = zext<?>(v19748)
  t146 = concat(extract<63:8>(v19749), (((v19682 == 1) ? 0x1 : 0x0) & ((v19576 == 1) ? 0x1 : 0x0)))
  t147 = (v19744 ^ v19559)
  t148 = concat(0x0, ((v19780 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v19812)
  t150 = zext<?>(v19815)
  t151 = (v19087 * v19816)
  t152 = (v19803 + v19823)
  t153 = (v19862 * v19827)
  t154 = (v19909 + v19901)
  t155 = (v20047 * v19905)
  t156 = (v20065 + v20073)
  t157 = (v20106 * v19905)
  t158 = (v20145 + v20153)
  t159 = (v20199 * v19905)
  t160 = (v20217 + v20225)
  t161 = (v20784 * v19905)
  t162 = (v20816 + v20824)
  t163 = (v21940 ^ v21936)
  t164 = (v21942 * v21936)
  t165 = (v21953 >> 0x3c)
  t166 = (v21962 >> 0x20)
  t167 = (v21964 >> (zext<64>(extract<7:0>(v21955)) & 0x3f))
  t168 = (v21980 ^ v21978)
  t169 = (v21982 * v21978)
  t170 = (v21993 >> 0x3c)
  t171 = (v22002 >> 0x20)
  t172 = (v22004 >> (zext<64>(extract<7:0>(v21995)) & 0x3f))
  t173 = (v21971 ^ v21949)
  t174 = (v22018 * v21936)
  t175 = (v22011 ^ v21989)
  t176 = (v22029 * v21978)
  t177 = (v22025 ^ v22036)
  t178 = concat(0x0, ((v22127 == 1) ? 0x1 : 0x0))
  t179 = (v22144 ^ v22142)
  t180 = (v22146 * v22142)
  t181 = (v22157 >> 0x3c)
  t182 = (v22166 >> 0x20)
  t183 = (v22168 >> (zext<64>(extract<7:0>(v22159)) & 0x3f))
  t184 = (v22175 ^ v22153)
  t185 = (v22182 * v22142)
  t186 = (v22189 ^ v22036)
  t187 = concat(0x0, ((v22215 == 1) ? 0x1 : 0x0))
  t188 = (v22228 ^ v22226)
  t189 = (v22230 * v22226)
  t190 = (v22241 >> 0x3c)
  t191 = (v22250 >> 0x20)
  t192 = (v22252 >> (zext<64>(extract<7:0>(v22243)) & 0x3f))
  t193 = (v22259 ^ v22237)
  t194 = (v22266 * v22226)
  t195 = zext<?>(v22277)
  t196 = concat(extract<63:8>(v22278), (((v22127 == 1) ? 0x1 : 0x0) & ((v22215 == 1) ? 0x1 : 0x0)))
  t197 = concat(extract<63:8>(v22278), 0x0)
  t198 = (v22273 ^ v22036)
  t199 = concat(0x0, ((v22316 == 1) ? 0x1 : 0x0))
  t200 = (v21938 ^ v22350)
  t201 = (v22352 * v22350)
  t202 = (v22363 >> 0x3c)
  t203 = (v22372 >> 0x20)
  t204 = (v22374 >> (zext<64>(extract<7:0>(v22365)) & 0x3f))
  t205 = (v22381 ^ v22359)
  t206 = (v22426 * v22350)
  t207 = (v22433 ^ v22036)
  t208 = (v22489 + v22481)
  t209 = (v22503 ^ v22499)
  t210 = (v22505 * v22499)
  t211 = (v22516 >> 0x3c)
  t212 = (v22525 >> 0x20)
  t213 = (v22527 >> (zext<64>(extract<7:0>(v22518)) & 0x3f))
  t214 = (v22534 ^ v22512)
  t215 = (v22541 * v22499)
  t216 = (v22548 ^ v19559)
  t217 = (v22598 + v22590)
  t218 = (v22658 - v22660)
  t219 = (v22670 + v22662)
  t220 = (v22682 ^ v22680)
  t221 = (v22684 * v22680)
  t222 = (v22695 >> 0x3c)
  t223 = (v22704 >> 0x20)
  t224 = (v22706 >> (zext<64>(extract<7:0>(v22697)) & 0x3f))
  t225 = (v22713 ^ v22691)
  t226 = (v22729 ^ v22727)
  t227 = (v22731 * v22727)
  t228 = (v22742 >> 0x3c)
  t229 = (v22738 >> 0x20)
  t230 = (v22753 >> (zext<64>(extract<7:0>(v22746)) & 0x3f))
  t231 = (v22720 * v22680)
  t232 = (v22760 ^ v22744)
  t233 = (v22771 * v22727)
  t234 = (v22778 ^ v22767)
  t235 = (v22844 ^ v22782)
  t236 = (v22853 + v22840)
  t237 = (v22846 - v22855)
  t238 = (v22871 + v22863)
  t239 = (v22840 + v22885)
  t240 = (v22927 ^ v22954)
  t241 = (v22956 >> 0x36)
  t242 = (v22970 - v22963)
  t243 = (v23042 - v22963)
  t244 = (v22963 + v23038)
  t245 = (v23044 - v23038)
  t246 = (v22972 - v23038)
  t247 = zext<?>(v23194)
  t248 = (v23195 ^ v23186)
  t249 = (v23197 & v23167)
  t250 = (v23211 - v23204)
  t251 = (v23225 - v23204)
  t252 = (v23227 - v23221)
  t253 = (v23204 + v23249)
  t254 = (v23213 - v23249)
  t255 = (v23298 ^ v22782)
  t256 = (v23307 + v23300)
  t257 = zext<?>(v23330)
  t258 = zext<?>(v23333)
  t259 = (v23363 >> 0x19)
  t260 = concat(0x0, (((~(v23381) & ~(v23385)) == 1) ? 0x1 : 0x0))
  t261 = zext<?>(v23389)
  t262 = zext<?>(v23398)
  t263 = (v23399 << 0x19)
  t264 = (v23334 | v23409)
  t265 = (v23309 >> 0x32)
  t266 = zext<?>(v23437)
  t267 = zext<?>(v23446)
  t268 = concat(0x0, (((~(v23463) & ~(v23467)) == 1) ? 0x1 : 0x0))
  t269 = concat(0x0, ((v23483 == 1) ? 0x1 : 0x0))
  t270 = zext<?>(v23487)
  t271 = zext<?>(v23495)
  t272 = zext<?>(v23503)
  t273 = (v23504 << 0x32)
  t274 = (v23416 & v23519)
  t275 = (v23521 - v23290)
  t276 = (v23528 + v23512)
  t277 = (v23657 ^ v22782)
  t278 = (v23666 + v23659)
  t279 = zext<?>(v23676)
  t280 = zext<?>(v23681)
  t281 = zext<?>(v23689)
  t282 = zext<?>(v23698)
  t283 = zext<?>(v23705)
  t284 = (v23714 >> 0x18)
  t285 = (v23725 >> 0x18)
  t286 = zext<?>(v23734)
  t287 = zext<?>(v23769)
  t288 = zext<?>(v23774)
  t289 = zext<?>(v23782)
  t290 = zext<?>(v23790)
  t291 = (v23800 >> 0x19)
  t292 = (v23811 >> 0x19)
  t293 = zext<?>(v23820)
  t294 = zext<?>(v23823)
  t295 = zext<?>(v23831)
  t296 = concat(0x0, (((~(v23849) & ~(v23853)) == 1) ? 0x1 : 0x0))
  t297 = concat(0x0, (((~(v23866) & ~(v23870)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v23874)
  t299 = zext<?>(v23885)
  t300 = zext<?>(v23893)
  t301 = zext<?>(v23902)
  t302 = zext<?>(v23911)
  t303 = (v23903 << 0x19)
  t304 = (v23791 | v23919)
  t305 = (v23802 >> 0x31)
  t306 = (v23668 >> 0x31)
  t307 = zext<?>(v23951)
  t308 = (v23959 >> 0x32)
  t309 = (v23942 >> 0x32)
  t310 = concat(0x0, (((~(v23984) & ~(v23988)) == 1) ? 0x1 : 0x0))
  t311 = zext<?>(v23992)
  t312 = concat(0x0, ((v24013 == 1) ? 0x1 : 0x0))
  t313 = zext<?>(v24017)
  t314 = zext<?>(v24025)
  t315 = concat(0x0, (((~(v24042) & ~(v24046)) == 1) ? 0x1 : 0x0))
  t316 = zext<?>(v24050)
  t317 = zext<?>(v24059)
  t318 = concat(0x0, ((v24080 == 1) ? 0x1 : 0x0))
  t319 = zext<?>(v24084)
  t320 = zext<?>(v24092)
  t321 = extract<63:56>(v2059)
  t322 = extract<55:48>(v2059)
  t323 = extract<47:40>(v2059)
  t324 = extract<39:32>(v2059)
  t325 = extract<31:24>(v2059)
  t326 = extract<23:16>(v2059)
  t327 = extract<15:8>(v2059)
  t328 = extract<63:56>(v2050)
  t329 = extract<55:48>(v2050)
  t330 = extract<47:40>(v2050)
  t331 = extract<39:32>(v2050)
  t332 = extract<31:24>(v2050)
  t333 = extract<23:16>(v2050)
  t334 = extract<15:8>(v2050)
  t335 = extract<63:56>(v2056)
  t336 = extract<55:48>(v2056)
  t337 = extract<47:40>(v2056)
  t338 = extract<39:32>(v2056)
  t339 = extract<31:24>(v2056)
  t340 = extract<23:16>(v2056)
  t341 = extract<15:8>(v2056)
  t342 = extract<63:56>(v2048)
  t343 = extract<55:48>(v2048)
  t344 = extract<47:40>(v2048)
  t345 = extract<39:32>(v2048)
  t346 = extract<31:24>(v2048)
  t347 = extract<23:16>(v2048)
  t348 = extract<15:8>(v2048)
  t349 = extract<63:56>(v2049)
  t350 = extract<55:48>(v2049)
  t351 = extract<47:40>(v2049)
  t352 = extract<39:32>(v2049)
  t353 = extract<31:24>(v2049)
  t354 = extract<23:16>(v2049)
  t355 = extract<15:8>(v2049)
  t356 = extract<63:56>(v2055)
  t357 = extract<55:48>(v2055)
  t358 = extract<47:40>(v2055)
  t359 = extract<39:32>(v2055)
  t360 = extract<31:24>(v2055)
  t361 = extract<23:16>(v2055)
  t362 = extract<15:8>(v2055)
  t363 = extract<63:56>(v2054)
  t364 = extract<55:48>(v2054)
  t365 = extract<47:40>(v2054)
  t366 = extract<39:32>(v2054)
  t367 = extract<31:24>(v2054)
  t368 = extract<23:16>(v2054)
  t369 = extract<15:8>(v2054)
  t370 = extract<63:56>(v2051)
  t371 = extract<55:48>(v2051)
  t372 = extract<47:40>(v2051)
  t373 = extract<39:32>(v2051)
  t374 = extract<31:24>(v2051)
  t375 = extract<23:16>(v2051)
  t376 = extract<15:8>(v2051)
  t377 = extract<63:56>(v2247)
  t378 = extract<55:48>(v2247)
  t379 = extract<47:40>(v2247)
  t380 = extract<39:32>(v2247)
  t381 = extract<31:24>(v2247)
  t382 = extract<23:16>(v2247)
  t383 = extract<15:8>(v2247)
  t384 = extract<63:56>(v2058)
  t385 = extract<55:48>(v2058)
  t386 = extract<47:40>(v2058)
  t387 = extract<39:32>(v2058)
  t388 = extract<31:24>(v2058)
  t389 = extract<23:16>(v2058)
  t390 = extract<15:8>(v2058)
  t391 = extract<63:56>(v2053)
  t392 = extract<55:48>(v2053)
  t393 = extract<47:40>(v2053)
  t394 = extract<39:32>(v2053)
  t395 = extract<31:24>(v2053)
  t396 = extract<23:16>(v2053)
  t397 = extract<15:8>(v2053)
  t398 = extract<63:56>(v2057)
  t399 = extract<55:48>(v2057)
  t400 = extract<47:40>(v2057)
  t401 = extract<39:32>(v2057)
  t402 = extract<31:24>(v2057)
  t403 = extract<23:16>(v2057)
  t404 = extract<15:8>(v2057)
  t405 = extract<63:56>(v2805)
  t406 = extract<55:48>(v2805)
  t407 = extract<47:40>(v2805)
  t408 = extract<39:32>(v2805)
  t409 = extract<31:24>(v2805)
  t410 = extract<23:16>(v2805)
  t411 = extract<15:8>(v2805)
  t412 = extract<63:56>(v2818)
  t413 = extract<55:48>(v2818)
  t414 = extract<47:40>(v2818)
  t415 = extract<39:32>(v2818)
  t416 = extract<31:24>(v2818)
  t417 = extract<23:16>(v2818)
  t418 = extract<15:8>(v2818)
  t419 = extract<63:56>(v2958)
  t420 = extract<55:48>(v2958)
  t421 = extract<47:40>(v2958)
  t422 = extract<39:32>(v2958)
  t423 = extract<31:24>(v2958)
  t424 = extract<23:16>(v2958)
  t425 = extract<15:8>(v2958)
  t426 = extract<63:56>(v2983)
  t427 = extract<55:48>(v2983)
  t428 = extract<47:40>(v2983)
  t429 = extract<39:32>(v2983)
  t430 = extract<31:24>(v2983)
  t431 = extract<23:16>(v2983)
  t432 = extract<15:8>(v2983)
  t433 = extract<63:56>(v2996)
  t434 = extract<55:48>(v2996)
  t435 = extract<47:40>(v2996)
  t436 = extract<39:32>(v2996)
  t437 = extract<31:24>(v2996)
  t438 = extract<23:16>(v2996)
  t439 = extract<15:8>(v2996)
  t440 = extract<63:56>(v3011)
  t441 = extract<55:48>(v3011)
  t442 = extract<47:40>(v3011)
  t443 = extract<39:32>(v3011)
  t444 = extract<31:24>(v3011)
  t445 = extract<23:16>(v3011)
  t446 = extract<15:8>(v3011)
  t447 = extract<63:56>(v3665)
  t448 = extract<55:48>(v3665)
  t449 = extract<47:40>(v3665)
  t450 = extract<39:32>(v3665)
  t451 = extract<31:24>(v3665)
  t452 = extract<23:16>(v3665)
  t453 = extract<15:8>(v3665)
  t454 = extract<63:56>(v10520)
  t455 = extract<55:48>(v10520)
  t456 = extract<47:40>(v10520)
  t457 = extract<39:32>(v10520)
  t458 = extract<31:24>(v10520)
  t459 = extract<23:16>(v10520)
  t460 = extract<15:8>(v10520)
  t461 = extract<63:56>(v10762)
  t462 = extract<55:48>(v10762)
  t463 = extract<47:40>(v10762)
  t464 = extract<39:32>(v10762)
  t465 = extract<31:24>(v10762)
  t466 = extract<23:16>(v10762)
  t467 = extract<15:8>(v10762)
  t468 = extract<31:0>(v10579)
  t469 = extract<63:56>(v11164)
  t470 = extract<55:48>(v11164)
  t471 = extract<47:40>(v11164)
  t472 = extract<39:32>(v11164)
  t473 = extract<31:24>(v11164)
  t474 = extract<23:16>(v11164)
  t475 = extract<15:8>(v11164)
  t476 = (0x7498c514 & extract<31:0>(v11294))
  t477 = (v11296 + v11296)
  t478 = extract<31:0>((v11284 + v11294))
  t479 = (v11313 - v11304)
  t480 = (extract<31:0>(v11333) & 0x27b7d074)
  t481 = (v11313 & 0x1ffffff)
  t482 = (v11320 & 0x1ffffff)
  t483 = (0x93dbe83a + extract<31:0>(v11417))
  t484 = (0x98c514 - v11395)
  t485 = (v11403 - v11395)
  t486 = (v11442 + extract<31:0>(v11466))
  t487 = (v11485 & 0x1ffffff)
  t488 = (v11485 - v11349)
  t489 = (v11504 - extract<31:0>(v11483))
  t490 = (0x1ffffff & v11513)
  t491 = (extract<31:0>(v11546) & 0x2793)
  t492 = (0x1dbe83a - v11496)
  t493 = (extract<31:0>(v11417) + extract<31:0>(v11466))
  t494 = (v11603 & 0x1ffffff)
  t495 = (extract<31:0>(v11626) & extract<31:0>(v11466))
  t496 = (v11628 | extract<31:0>(v11601))
  t497 = (v11522 - v11496)
  t498 = (v11349 + extract<31:0>(v11483))
  t499 = -(v11661)
  t500 = (v11670 & 0x1ffffff)
  t501 = (extract<31:0>(v11693) & extract<31:0>(v11483))
  t502 = (v11695 | extract<31:0>(v11659))
  t503 = (v11703 + v11562)
  t504 = (0x13c9 + extract<31:0>(v11572))
  t505 = (v11720 + v11636)
  t506 = (v11729 - v11711)
  t507 = extract<63:56>(v11821)
  t508 = extract<55:48>(v11821)
  t509 = extract<47:40>(v11821)
  t510 = extract<39:32>(v11821)
  t511 = extract<31:24>(v11821)
  t512 = extract<23:16>(v11821)
  t513 = extract<15:8>(v11821)
  t514 = extract<63:56>(v11905)
  t515 = extract<55:48>(v11905)
  t516 = extract<47:40>(v11905)
  t517 = extract<39:32>(v11905)
  t518 = extract<31:24>(v11905)
  t519 = extract<23:16>(v11905)
  t520 = extract<15:8>(v11905)
  t521 = extract<63:56>(v11924)
  t522 = extract<55:48>(v11924)
  t523 = extract<47:40>(v11924)
  t524 = extract<39:32>(v11924)
  t525 = extract<31:24>(v11924)
  t526 = extract<23:16>(v11924)
  t527 = extract<15:8>(v11924)
  t528 = extract<63:56>(v14122)
  t529 = extract<55:48>(v14122)
  t530 = extract<47:40>(v14122)
  t531 = extract<39:32>(v14122)
  t532 = extract<31:24>(v14122)
  t533 = extract<23:16>(v14122)
  t534 = extract<15:8>(v14122)
  t535 = extract<63:56>(v14504)
  t536 = extract<55:48>(v14504)
  t537 = extract<47:40>(v14504)
  t538 = extract<39:32>(v14504)
  t539 = extract<31:24>(v14504)
  t540 = extract<23:16>(v14504)
  t541 = extract<15:8>(v14504)
  t542 = extract<63:56>(v14517)
  t543 = extract<55:48>(v14517)
  t544 = extract<47:40>(v14517)
  t545 = extract<39:32>(v14517)
  t546 = extract<31:24>(v14517)
  t547 = extract<23:16>(v14517)
  t548 = extract<15:8>(v14517)
  t549 = extract<63:56>(v14530)
  t550 = extract<55:48>(v14530)
  t551 = extract<47:40>(v14530)
  t552 = extract<39:32>(v14530)
  t553 = extract<31:24>(v14530)
  t554 = extract<23:16>(v14530)
  t555 = extract<15:8>(v14530)
  t556 = extract<63:56>(v14543)
  t557 = extract<55:48>(v14543)
  t558 = extract<47:40>(v14543)
  t559 = extract<39:32>(v14543)
  t560 = extract<31:24>(v14543)
  t561 = extract<23:16>(v14543)
  t562 = extract<15:8>(v14543)
  t563 = extract<63:56>(v14556)
  t564 = extract<55:48>(v14556)
  t565 = extract<47:40>(v14556)
  t566 = extract<39:32>(v14556)
  t567 = extract<31:24>(v14556)
  t568 = extract<23:16>(v14556)
  t569 = extract<15:8>(v14556)
  t570 = extract<63:56>(v14569)
  t571 = extract<55:48>(v14569)
  t572 = extract<47:40>(v14569)
  t573 = extract<39:32>(v14569)
  t574 = extract<31:24>(v14569)
  t575 = extract<23:16>(v14569)
  t576 = extract<15:8>(v14569)
  t577 = extract<63:56>(v15115)
  t578 = extract<55:48>(v15115)
  t579 = extract<47:40>(v15115)
  t580 = extract<39:32>(v15115)
  t581 = extract<31:24>(v15115)
  t582 = extract<23:16>(v15115)
  t583 = extract<15:8>(v15115)
  t584 = extract<63:56>(v15155)
  t585 = extract<55:48>(v15155)
  t586 = extract<47:40>(v15155)
  t587 = extract<39:32>(v15155)
  t588 = extract<31:24>(v15155)
  t589 = extract<23:16>(v15155)
  t590 = extract<15:8>(v15155)
  t591 = extract<63:56>(v15168)
  t592 = extract<55:48>(v15168)
  t593 = extract<47:40>(v15168)
  t594 = extract<39:32>(v15168)
  t595 = extract<31:24>(v15168)
  t596 = extract<23:16>(v15168)
  t597 = extract<15:8>(v15168)
  t598 = extract<63:56>(v15308)
  t599 = extract<55:48>(v15308)
  t600 = extract<47:40>(v15308)
  t601 = extract<39:32>(v15308)
  t602 = extract<31:24>(v15308)
  t603 = extract<23:16>(v15308)
  t604 = extract<15:8>(v15308)
  t605 = extract<63:56>(v15333)
  t606 = extract<55:48>(v15333)
  t607 = extract<47:40>(v15333)
  t608 = extract<39:32>(v15333)
  t609 = extract<31:24>(v15333)
  t610 = extract<23:16>(v15333)
  t611 = extract<15:8>(v15333)
  t612 = extract<63:56>(v15346)
  t613 = extract<55:48>(v15346)
  t614 = extract<47:40>(v15346)
  t615 = extract<39:32>(v15346)
  t616 = extract<31:24>(v15346)
  t617 = extract<23:16>(v15346)
  t618 = extract<15:8>(v15346)
  t619 = extract<63:56>(v15361)
  t620 = extract<55:48>(v15361)
  t621 = extract<47:40>(v15361)
  t622 = extract<39:32>(v15361)
  t623 = extract<31:24>(v15361)
  t624 = extract<23:16>(v15361)
  t625 = extract<15:8>(v15361)
  t626 = extract<63:56>(v16015)
  t627 = extract<55:48>(v16015)
  t628 = extract<47:40>(v16015)
  t629 = extract<39:32>(v16015)
  t630 = extract<31:24>(v16015)
  t631 = extract<23:16>(v16015)
  t632 = extract<15:8>(v16015)
  t633 = extract<31:0>(v19109)
  t634 = (v19111 - extract<31:0>(v19107))
  t635 = extract<31:0>(v19107)
  t636 = -(v19123)
  t637 = (v19126 & 0x1ffffff)
  t638 = (v19114 & 0x1ffffff)
  t639 = extract<63:56>(v19109)
  t640 = extract<55:48>(v19109)
  t641 = extract<47:40>(v19109)
  t642 = extract<39:32>(v19109)
  t643 = extract<31:24>(v19109)
  t644 = extract<23:16>(v19109)
  t645 = extract<15:8>(v19109)
  t646 = (v19137 - v19145)
  t647 = (extract<31:0>(v19166) + extract<31:0>(v19197))
  t648 = (v19215 - extract<31:0>(v19175))
  t649 = (v19226 - extract<31:0>(v19213))
  t650 = (v19235 & 0x1ffffff)
  t651 = (extract<31:0>(v19175) + extract<31:0>(v19213))
  t652 = -(v19284)
  t653 = (v19293 & 0x1ffffff)
  t654 = (v19302 - v19260)
  t655 = (v19215 & 0x1ffffff)
  t656 = (extract<31:0>(v19341) & extract<31:0>(v19197))
  t657 = (v19343 | extract<31:0>(v19325))
  t658 = (extract<31:0>(v19382) & extract<31:0>(v19213))
  t659 = (v19384 | extract<31:0>(v19380))
  t660 = (v19392 + extract<31:0>(v19277))
  t661 = (v19351 + extract<31:0>(v19270))
  t662 = (v19409 - v19400)
  t663 = (v19552 - v19561)
  t664 = ((v19576 == 1) ? 0x1 : 0x0)
  t665 = extract<31:0>(v19578)
  t666 = extract<63:56>(v19443)
  t667 = extract<55:48>(v19443)
  t668 = extract<47:40>(v19443)
  t669 = extract<39:32>(v19443)
  t670 = extract<31:24>(v19443)
  t671 = extract<23:16>(v19443)
  t672 = extract<15:8>(v19443)
  t673 = extract<63:56>(v19559)
  t674 = extract<55:48>(v19559)
  t675 = extract<47:40>(v19559)
  t676 = extract<39:32>(v19559)
  t677 = extract<31:24>(v19559)
  t678 = extract<23:16>(v19559)
  t679 = extract<15:8>(v19559)
  t680 = (v19649 - v19667)
  t681 = extract<31:0>(v19686)
  t682 = (v19758 - v19765)
  t683 = ((v19780 == 1) ? 0x1 : 0x0)
  t684 = extract<31:0>(v19782)
  t685 = (((v19682 == 1) ? 0x1 : 0x0) & ((v19576 == 1) ? 0x1 : 0x0))
  t686 = zext<?>(v19811)
  t687 = (v19812 & extract<31:0>(v19782))
  t688 = extract<63:56>(v19905)
  t689 = extract<55:48>(v19905)
  t690 = extract<47:40>(v19905)
  t691 = extract<39:32>(v19905)
  t692 = extract<31:24>(v19815)
  t693 = extract<23:16>(v19815)
  t694 = extract<15:8>(v19815)
  t695 = (v22105 - v22112)
  t696 = (v22193 - v22200)
  t697 = ((v22215 == 1) ? 0x1 : 0x0)
  t698 = extract<31:0>(v22217)
  t699 = extract<31:0>(v22129)
  t700 = (v22294 - v22301)
  t701 = ((v22316 == 1) ? 0x1 : 0x0)
  t702 = extract<31:0>(v22341)
  t703 = extract<63:56>(v22437)
  t704 = extract<55:48>(v22437)
  t705 = extract<47:40>(v22437)
  t706 = extract<39:32>(v22437)
  t707 = extract<31:24>(v22437)
  t708 = extract<23:16>(v22437)
  t709 = extract<15:8>(v22437)
  t710 = extract<63:56>(v22895)
  t711 = extract<55:48>(v22895)
  t712 = extract<47:40>(v22895)
  t713 = extract<39:32>(v22895)
  t714 = extract<31:24>(v22895)
  t715 = extract<23:16>(v22895)
  t716 = extract<15:8>(v22895)
  t717 = extract<63:56>(v23137)
  t718 = extract<55:48>(v23137)
  t719 = extract<47:40>(v23137)
  t720 = extract<39:32>(v23137)
  t721 = extract<31:24>(v23137)
  t722 = extract<23:16>(v23137)
  t723 = extract<15:8>(v23137)
  t724 = extract<31:0>(v22954)
  t725 = extract<31:0>((v23309 + v23317))
  t726 = (v23330 & 0x1ffffff)
  t727 = (0x1ff000 - v23333)
  t728 = (extract<31:0>(v23365) + extract<31:0>(v23387))
  t729 = (0x3fff80 + v23389)
  t730 = extract<31:0>(v23430)
  t731 = (v23398 & 0x1ffffff)
  t732 = (0x3fff80 - v23446)
  t733 = (v23389 & 0x1ffffff)
  t734 = (extract<31:0>(v23485) & extract<31:0>(v23387))
  t735 = (v23487 | extract<31:0>(v23469))
  t736 = (v23495 + v23437)
  t737 = extract<63:56>(v23548)
  t738 = extract<55:48>(v23548)
  t739 = extract<47:40>(v23548)
  t740 = extract<39:32>(v23548)
  t741 = extract<31:24>(v23548)
  t742 = extract<23:16>(v23548)
  t743 = extract<15:8>(v23548)
  t744 = extract<31:0>(v23668)
  t745 = (v23676 & extract<31:0>(v23679))
  t746 = (v23681 + v23681)
  t747 = extract<31:0>((v23668 + v23679))
  t748 = (v23698 - v23689)
  t749 = (extract<31:0>(v23718) & extract<31:0>(v23727))
  t750 = (v23769 & 0x1ffffff)
  t751 = (v23698 & 0x1ffffff)
  t752 = (v23705 & 0x1ffffff)
  t753 = extract<31:0>(v23813)
  t754 = (v23820 & 0x1ffffff)
  t755 = (extract<31:0>(v23813) + extract<31:0>(v23804))
  t756 = (v23774 - v23782)
  t757 = (v23790 - v23782)
  t758 = (v23831 + extract<31:0>(v23855))
  t759 = (v23874 & 0x1ffffff)
  t760 = (v23874 - v23734)
  t761 = (v23893 - extract<31:0>(v23872))
  t762 = (0x1ffffff & v23902)
  t763 = (extract<31:0>(v23935) & extract<31:0>(v23944))
  t764 = (v23823 - v23885)
  t765 = (extract<31:0>(v23804) + extract<31:0>(v23855))
  t766 = (v23992 & 0x1ffffff)
  t767 = (extract<31:0>(v24015) & extract<31:0>(v23855))
  t768 = (v24017 | extract<31:0>(v23990))
  t769 = (v23911 - v23885)
  t770 = (v23734 + extract<31:0>(v23872))
  t771 = -(v24050)
  t772 = (v24059 & 0x1ffffff)
  t773 = (extract<31:0>(v24082) & extract<31:0>(v23872))
  t774 = (v24084 | extract<31:0>(v24048))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x181365922: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1811cb16b: mov rbp, rsp
    rbp = v2770;

    // 0x1811cb175: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1811cb180: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x1811cb18c: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x1811cb198: mov r14, qword ptr [r12 + 0x198]
    r14 = v2731;

    // 0x1811cb1f3: mov r9, rdx
    r9 = v2908;

    // 0x1811cb1f6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811cb216: mov rcx, rdx
    rcx = v2934;

    // 0x1811cb219: mov r11, rdx
    r11 = v2934;

    // 0x1811cb22c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v2048;

    // 0x1811cb238: imul rdx, r9
    rdx = v2950;

    // 0x1811cb23f: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1811cb24e: mov rax, qword ptr [r12 + 0xb8]
    rax = v2054;

    // 0x1811cb25d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811cb265: mov rax, qword ptr [r12 + 0xc8]
    rax = v2051;

    // 0x1811cb280: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1811cb2b9: mov r13, qword ptr [r12 + 0x80]
    r13 = v2049;

    // 0x1811cb2db: mov rcx, r11
    rcx = v2938;

    // 0x1811cb2ee: imul rdx, r9
    rdx = v3116;

    // 0x1811cb310: mov rcx, r11
    rcx = v2938;

    // 0x1811cb323: imul rbx, r9
    rbx = v3161;

    // 0x1811cb33b: mov rcx, r11
    rcx = v2938;

    // 0x1811cb34e: imul rbx, r9
    rbx = v3213;

    // 0x1811cb369: mov rcx, r11
    rcx = v2938;

    // 0x1811cb37c: imul rbx, r9
    rbx = v3265;

    // 0x1811cb397: mov rcx, r11
    rcx = v2938;

    // 0x1811cb3aa: imul rbx, r9
    rbx = v3317;

    // 0x1811cb3c8: mov rcx, r11
    rcx = v3357;

    // 0x1811cb3db: mov r15, rbx
    r15 = v3377;

    // 0x1811cb421: mov rax, r11
    rax = v3357;

    // 0x1811cb434: imul rcx, r9
    rcx = v3478;

    // 0x1811cb450: mov rbx, r14
    rbx = v2831;

    // 0x1811cb45a: mov rax, r11
    rax = v3357;

    // 0x1811cb46d: imul rcx, r9
    rcx = v3562;

    // 0x1811cb492: mov rdx, rdi
    rdx = v3093;

    // 0x1811cb4ae: add r13, rax
    r13 = t1;

    // 0x1811cb4b5: imul r15, r9
    r15 = v3385;

    // 0x1811cb5cb: mov rax, qword ptr [rbp - 0xe8]
    rax = v3138;

    // 0x1811cb5e0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3634;

    // 0x1811cb659: mov rax, qword ptr [rbp - 0x28]
    rax = v3173;

    // 0x1811cb66b: mov rax, qword ptr [rbp - 0xc8]
    rax = v3225;

    // 0x1811cb683: mov rax, qword ptr [rbp - 0xd8]
    rax = v3277;

    // 0x1811cb69e: mov rax, qword ptr [rbp - 0x110]
    rax = v3329;

    // 0x1811cb6b0: mov r15, qword ptr [rbp - 0x60]
    r15 = v3397;

    // 0x1811cb6b4: mov rax, qword ptr [rbp - 0x68]
    rax = v3427;

    // 0x1811cb6b8: mov r13, qword ptr [rbp - 0x58]
    r13 = v3684;

    // 0x1811cb721: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2831;

    // 0x1811cb728: mov rax, qword ptr [rbp - 0x18]
    rax = v3357;

    // 0x1811cb73c: imul rcx, qword ptr [rbp - 0x40]
    rcx = v4538;

    // 0x1811cb766: mov rax, r15
    rax = v4341;

    // 0x1811cb773: mov rcx, rax
    rcx = v4607;

    // 0x1811cb778: mov r12, r9
    r12 = v4286;

    // 0x1811cb782: mov r15, rax
    r15 = v4607;

    // 0x1811cb852: mov rax, r12
    rax = v4615;

    // 0x1811cb863: mov r12, qword ptr [rbp - 0xd8]
    r12 = v4607;

    // 0x1811cb910: mov r9, qword ptr [rbp - 0x30]
    r9 = v3509;

    // 0x1811cb949: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3593;

    // 0x1811cb975: mov rcx, qword ptr [rbp - 0x68]
    rcx = v4558;

    // 0x1811cb98a: mov rax, qword ptr [rbp - 0x18]
    rax = v3357;

    // 0x1811cb99e: imul rcx, qword ptr [rbp - 0x40]
    rcx = v5382;

    // 0x1811cb9ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v4309;

    // 0x1811cb9b7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4292;

    // 0x1811cb9c0: mov r8, rax
    r8 = v5421;

    // 0x1811cb9cc: mov r15, rdi
    r15 = v5425;

    // 0x1811cba4c: mov rbx, r11
    rbx = v5647;

    // 0x1811cbabb: mov rax, qword ptr [rbp - 0x48]
    rax = v4292;

    // 0x1811cbac4: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4309;

    // 0x1811cbb3b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v5647;

    // 0x1811cbba8: mov rcx, qword ptr [rbp - 8]
    rcx = v5402;

    // 0x1811cbbb9: mov r13, qword ptr [rbp - 0x50]
    r13 = v2831;

    // 0x1811cbbc0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v3357;

    // 0x1811cbbd4: imul rcx, qword ptr [rbp - 0x40]
    rcx = v6232;

    // 0x1811cbbd9: mov r12, qword ptr [rbp - 0x20]
    r12 = v3009;

    // 0x1811cbbe8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v4326;

    // 0x1811cbc14: mov r14, rdi
    r14 = v6264;

    // 0x1811cbcc7: mov rax, r12
    rax = v6244;

    // 0x1811cbcde: mov r9, r13
    r9 = v6211;

    // 0x1811cbd30: mov r8, rax
    r8 = v6706;

    // 0x1811cbd43: mov rdx, qword ptr [rbp - 0x170]
    rdx = v2878;

    // 0x1811cbd5a: mov rsi, r8
    rsi = v6751;

    // 0x1811cbd73: mov r14, rsi
    r14 = v6759;

    // 0x1811cbd81: mov r10, rcx
    r10 = v6757;

    // 0x1811cbdaf: or rax, r8
    rax = v6887;

    // 0x1811cbdb5: mov r8, rsi
    r8 = v6759;

    // 0x1811cbe18: or rax, r12
    rax = v7057;

    // 0x1811cbe25: mov r11, rax
    r11 = v7073;

    // 0x1811cbe28: xor r11, r8
    r11 = v7080;

    // 0x1811cbe2f: mov rcx, r11
    rcx = v7091;

    // 0x1811cbe36: mov rsi, r11
    rsi = v7091;

    // 0x1811cbe4d: mov r14, rax
    r14 = v7073;

    // 0x1811cbe50: xor r14, r11
    r14 = v7127;

    // 0x1811cbe57: mov rcx, r14
    rcx = v7138;

    // 0x1811cbe5e: mov r15, r14
    r15 = v7138;

    // 0x1811cbe76: mov r10, rsi
    r10 = v7167;

    // 0x1811cbe9c: mov r11, rax
    r11 = v7073;

    // 0x1811cbea6: xor r11, r8
    r11 = v7217;

    // 0x1811cbead: mov rcx, r11
    rcx = v7239;

    // 0x1811cbeb4: mov r14, r11
    r14 = v7239;

    // 0x1811cbee3: mov r15, r8
    r15 = v7314;

    // 0x1811cbef7: xor rax, r8
    rax = v7329;

    // 0x1811cbefe: mov rcx, rax
    rcx = v7338;

    // 0x1811cbf05: mov r14, rax
    r14 = v7338;

    // 0x1811cbf0c: shr r14, cl
    r14 = v7353;

    // 0x1811cbf38: mov r15, qword ptr [rbp - 0x30]
    r15 = v6620;

    // 0x1811cbf51: imul rbx, rcx
    rbx = v6737;

    // 0x1811cbf55: mov rsi, rcx
    rsi = v7442;

    // 0x1811cbf5b: mov r14, rax
    r14 = v7455;

    // 0x1811cbf6b: mov r13, qword ptr [rbp - 8]
    r13 = v6706;

    // 0x1811cbf6f: mov rdi, r13
    rdi = v7474;

    // 0x1811cbf8c: mov r10, qword ptr [rbp - 0x20]
    r10 = v3009;

    // 0x1811cbf9d: imul r8, rsi
    r8 = v7488;

    // 0x1811cbfa1: mov rbx, rsi
    rbx = v7453;

    // 0x1811cbfd1: mov r12, r9
    r12 = v6630;

    // 0x1811cc006: mov rdx, r13
    rdx = v7474;

    // 0x1811cc009: mov rdi, r13
    rdi = v7474;

    // 0x1811cc02c: imul r8, rbx
    r8 = v7673;

    // 0x1811cc040: mov rcx, r13
    rcx = v7474;

    // 0x1811cc05d: mov rcx, rax
    rcx = v7740;

    // 0x1811cc070: imul rdi, rbx
    rdi = v7732;

    // 0x1811cc07b: mov r13, rsi
    r13 = v7794;

    // 0x1811cc08b: mov rdi, rdx
    rdi = v7659;

    // 0x1811cc0ae: imul r8, rbx
    r8 = v7825;

    // 0x1811cc0b5: mov rsi, rax
    rsi = v7855;

    // 0x1811cc0b8: mov rax, r10
    rax = v7498;

    // 0x1811cc0ec: mov rax, qword ptr [rbp - 0x70]
    rax = v3037;

    // 0x1811cc0f0: mov r11, rax
    r11 = v7906;

    // 0x1811cc0f3: xor r11, r8
    r11 = v7904;

    // 0x1811cc0fa: mov rcx, r11
    rcx = v7917;

    // 0x1811cc101: mov rdi, r11
    rdi = v7917;

    // 0x1811cc115: mov r15, rax
    r15 = v7906;

    // 0x1811cc118: mov r10, rax
    r10 = v7906;

    // 0x1811cc11b: xor r15, r14
    r15 = v7946;

    // 0x1811cc122: mov rcx, r15
    rcx = v7959;

    // 0x1811cc129: mov rax, r15
    rax = v7959;

    // 0x1811cc130: shr rax, cl
    rax = v7974;

    // 0x1811cc151: mov rbx, rcx
    rbx = v8019;

    // 0x1811cc165: mov r15, r10
    r15 = v7950;

    // 0x1811cc168: mov r8, r10
    r8 = v7950;

    // 0x1811cc16b: xor r8, rdi
    r8 = v8039;

    // 0x1811cc172: mov rcx, r8
    rcx = v8052;

    // 0x1811cc179: mov r11, r8
    r11 = v8052;

    // 0x1811cc19a: mov r11, rcx
    r11 = v8101;

    // 0x1811cc1a4: mov rcx, qword ptr [rbp - 0x170]
    rcx = v2878;

    // 0x1811cc200: mov rdi, rcx
    rdi = v8121;

    // 0x1811cc210: mov r10, r12
    r10 = v7583;

    // 0x1811cc216: mov rcx, r11
    rcx = v8108;

    // 0x1811cc219: or rcx, rbx
    rcx = v8026;

    // 0x1811cc22a: mov r14, r15
    r14 = v8041;

    // 0x1811cc22d: mov rbx, r15
    rbx = v8041;

    // 0x1811cc230: xor r14, r11
    r14 = v8261;

    // 0x1811cc237: mov rcx, r14
    rcx = v8274;

    // 0x1811cc23e: mov r15, r14
    r15 = v8274;

    // 0x1811cc270: mov r9, qword ptr [rbp - 8]
    r9 = v6706;

    // 0x1811cc274: mov r8, r9
    r8 = v8357;

    // 0x1811cc287: imul rdx, r13
    rdx = v7896;

    // 0x1811cc2ab: mov r12, qword ptr [rbp - 0x40]
    r12 = v2910;

    // 0x1811cc2af: imul rcx, r12
    rcx = v8383;

    // 0x1811cc2c6: imul r8, qword ptr [rbp - 0x18]
    r8 = v8410;

    // 0x1811cc2d9: add rsi, r9
    rsi = v8470;

    // 0x1811cc2f0: mov rdx, rbx
    rdx = v8265;

    // 0x1811cc303: imul r8, r12
    r8 = v8522;

    // 0x1811cc33b: add rcx, r9
    rcx = v8587;

    // 0x1811cc34f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4326;

    // 0x1811cc353: mov r9, rdx
    r9 = v8612;

    // 0x1811cc356: xor r9, r8
    r9 = v8610;

    // 0x1811cc35d: mov rcx, r9
    rcx = v8623;

    // 0x1811cc364: mov rsi, r9
    rsi = v8623;

    // 0x1811cc378: mov r14, rdx
    r14 = v8612;

    // 0x1811cc37b: mov rbx, rdx
    rbx = v8612;

    // 0x1811cc37e: xor r14, r11
    r14 = v8652;

    // 0x1811cc385: mov rcx, r14
    rcx = v8665;

    // 0x1811cc38c: mov rdx, r14
    rdx = v8665;

    // 0x1811cc3ae: mov r11, rbx
    r11 = v8656;

    // 0x1811cc3b1: xor r11, r9
    r11 = v8716;

    // 0x1811cc3b8: mov rcx, r11
    rcx = v8727;

    // 0x1811cc3bf: mov r8, r11
    r8 = v8727;

    // 0x1811cc3dd: mov r11, rbx
    r11 = v8656;

    // 0x1811cc3e0: xor r11, r9
    r11 = v8774;

    // 0x1811cc3e7: mov rcx, r11
    rcx = v8785;

    // 0x1811cc3ee: mov r14, r11
    r14 = v8785;

    // 0x1811cc447: mov r14, rbx
    r14 = v8656;

    // 0x1811cc44a: xor r14, r8
    r14 = v8894;

    // 0x1811cc451: mov rcx, r14
    rcx = v8905;

    // 0x1811cc458: mov r15, r14
    r15 = v8905;

    // 0x1811cc489: mov r15, qword ptr [rbp - 0x70]
    r15 = v3037;

    // 0x1811cc48d: mov r8, r15
    r8 = v8973;

    // 0x1811cc490: xor r8, rdx
    r8 = v8971;

    // 0x1811cc497: mov rcx, r8
    rcx = v8984;

    // 0x1811cc49e: mov r14, r8
    r14 = v8984;

    // 0x1811cc4bc: mov rcx, r14
    rcx = v9042;

    // 0x1811cc4cd: mov rdx, r10
    rdx = v8241;

    // 0x1811cc4e1: sub rsi, r9
    rsi = v9088;

    // 0x1811cc4e4: imul rsi, rax
    rsi = v9090;

    // 0x1811cc4e8: add rsi, r9
    rsi = v9098;

    // 0x1811cc4fb: mov rbx, rax
    rbx = v9120;

    // 0x1811cc508: mov r10, r15
    r10 = v8973;

    // 0x1811cc50b: mov r9, r15
    r9 = v8973;

    // 0x1811cc50e: xor r9, r11
    r9 = v9130;

    // 0x1811cc515: mov rcx, r9
    rcx = v9143;

    // 0x1811cc51c: mov r8, r9
    r8 = v9143;

    // 0x1811cc533: xor r15, r14
    r15 = v9179;

    // 0x1811cc53a: mov rcx, r15
    rcx = v9188;

    // 0x1811cc541: mov r9, r15
    r9 = v9188;

    // 0x1811cc563: mov r14, r10
    r14 = v9132;

    // 0x1811cc566: xor r14, r11
    r14 = v9239;

    // 0x1811cc56d: mov rcx, r14
    rcx = v9250;

    // 0x1811cc574: mov r15, r14
    r15 = v9250;

    // 0x1811cc5ac: imul rbx, r13
    rbx = v9128;

    // 0x1811cc5c1: mov r14, r10
    r14 = v9132;

    // 0x1811cc5c4: xor r14, r11
    r14 = v9346;

    // 0x1811cc5cb: mov rcx, r14
    rcx = v9357;

    // 0x1811cc5d2: mov r15, r14
    r15 = v9357;

    // 0x1811cc5e3: mov rax, r12
    rax = v8418;

    // 0x1811cc600: mov r12, r8
    r12 = v9430;

    // 0x1811cc611: mov r14, r10
    r14 = v9132;

    // 0x1811cc614: xor r14, r11
    r14 = v9436;

    // 0x1811cc61b: mov rcx, r14
    rcx = v9447;

    // 0x1811cc622: mov r15, r14
    r15 = v9447;

    // 0x1811cc64a: mov r10, rbx
    r10 = v9333;

    // 0x1811cc66e: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v6759;

    // 0x1811cc675: mov r15, rbx
    r15 = v9564;

    // 0x1811cc67f: mov rcx, r15
    rcx = v9575;

    // 0x1811cc686: mov r8, r15
    r8 = v9575;

    // 0x1811cc68d: shr r8, cl
    r8 = v9590;

    // 0x1811cc69a: mov r14, rbx
    r14 = v9564;

    // 0x1811cc6a4: mov rcx, r14
    rcx = v9615;

    // 0x1811cc6ab: mov rax, r14
    rax = v9615;

    // 0x1811cc6d1: mov r12, rdi
    r12 = v8230;

    // 0x1811cc6d7: lea r15, [r10 + r9]
    r15 = v9531;

    // 0x1811cc71d: mov r14, rbx
    r14 = v9564;

    // 0x1811cc727: mov rcx, r14
    rcx = v9779;

    // 0x1811cc72e: mov r13, r14
    r13 = v9779;

    // 0x1811cc767: mov r13, rbx
    r13 = v9564;

    // 0x1811cc771: mov rcx, r13
    rcx = v9863;

    // 0x1811cc778: mov r14, r13
    r14 = v9863;

    // 0x1811cc7a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3024;

    // 0x1811cc7b0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v7551;

    // 0x1811cc7e4: mov rcx, rbx
    rcx = v9984;

    // 0x1811cc7eb: mov rdi, rbx
    rdi = v9984;

    // 0x1811cc7f5: mov rcx, rsi
    rcx = v9945;

    // 0x1811cc7f8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v7566;

    // 0x1811cc803: mov rdx, qword ptr [rbp - 0x78]
    rdx = v8160;

    // 0x1811cc807: mov rsi, qword ptr [rbp - 0x138]
    rsi = v8123;

    // 0x1811cc823: mov rcx, rdi
    rcx = v10062;

    // 0x1811cc834: sub rcx, r9
    rcx = v10090;

    // 0x1811cc837: sub rcx, r10
    rcx = v10098;

    // 0x1811cc851: mov rbx, qword ptr [rbp - 0x150]
    rbx = v7073;

    // 0x1811cc858: mov rsi, rbx
    rsi = v10126;

    // 0x1811cc85b: xor rsi, rdx
    rsi = v10124;

    // 0x1811cc862: mov rcx, rsi
    rcx = v10137;

    // 0x1811cc869: mov r8, rsi
    r8 = v10137;

    // 0x1811cc881: add r10, r15
    r10 = v9696;

    // 0x1811cc88f: mov rdi, rcx
    rdi = v10194;

    // 0x1811cc892: add r10, rax
    r10 = v10184;

    // 0x1811cc8a5: mov r14, qword ptr [rbp - 0x18]
    r14 = v7531;

    // 0x1811cc8c4: add r10, rax
    r10 = v10256;

    // 0x1811cc8ce: mov rax, qword ptr [rbp - 0xa8]
    rax = v2805;

    // 0x1811cc8d5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v8140;

    // 0x1811cc8dc: sub rax, r11
    rax = t2;

    // 0x1811cc8e9: add r9, rax
    r9 = t3;

    // 0x1811cc8f6: mov rdx, rbx
    rdx = v10126;

    // 0x1811cc8f9: xor rdx, rax
    rdx = v10305;

    // 0x1811cc900: mov rcx, rdx
    rcx = v10316;

    // 0x1811cc907: mov r8, rdx
    r8 = v10316;

    // 0x1811cc91e: mov rdx, rbx
    rdx = v10126;

    // 0x1811cc921: xor rdx, rsi
    rdx = v10352;

    // 0x1811cc928: mov rcx, rdx
    rcx = v10363;

    // 0x1811cc92b: mov r10, rdx
    r10 = v10363;

    // 0x1811cc936: shr rdx, cl
    rdx = v10378;

    // 0x1811cc961: mov r10, rdi
    r10 = v10205;

    // 0x1811cc964: or rax, rdi
    rax = v10427;

    // 0x1811cc96e: imul r9, rax
    r9 = v10297;

    // 0x1811cc97f: mov rcx, r11
    rcx = v10285;

    // 0x1811cc982: add rcx, r9
    rcx = t4;

    // 0x1811cc985: sub rax, rcx
    rax = t5;

    // 0x1811cc992: add rcx, rax
    rcx = t6;

    // 0x1811cc999: mov rbx, qword ptr [rbp - 0x78]
    rbx = v8160;

    // 0x1811cc99d: add r9, rbx
    r9 = t7;

    // 0x1811cc9a0: add r9, rcx
    r9 = v10512;

    // 0x1811cc9b4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v2831;

    // 0x1811cc9ca: mov r15, rsi
    r15 = v10541;

    // 0x1811cc9d3: mov r9, qword ptr [rbp - 0x118]
    r9 = v2983;

    // 0x1811cc9da: xor rax, r9
    rax = t8;

    // 0x1811cc9dd: shr rax, cl
    rax = t9;

    // 0x1811cc9e0: mov r8, qword ptr [rbp - 0x178]
    r8 = v2818;

    // 0x1811cc9e7: sub r8, rax
    r8 = t10;

    // 0x1811cca00: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v9315;

    // 0x1811cca07: or rsi, qword ptr [rbp - 0x90]
    rsi = v10634;

    // 0x1811cca12: or rcx, rsi
    rcx = v10636;

    // 0x1811cca15: mov rsi, rcx
    rsi = v10654;

    // 0x1811cca18: imul rsi, r8
    rsi = v10597;

    // 0x1811cca1c: mov r11, qword ptr [rbp - 0x130]
    r11 = v7508;

    // 0x1811cca23: sub r11, rax
    r11 = t11;

    // 0x1811cca26: add rax, rsi
    rax = t12;

    // 0x1811cca29: sub r11, rsi
    r11 = t13;

    // 0x1811cca2c: sub r8, rsi
    r8 = t14;

    // 0x1811cca2f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v9714;

    // 0x1811cca37: add rax, r11
    rax = v10677;

    // 0x1811cca3a: mov rsi, r8
    rsi = v10693;

    // 0x1811cca3d: sub rsi, r11
    rsi = v10715;

    // 0x1811cca40: mov r8, r14
    r8 = v10235;

    // 0x1811cca47: or r8, r10
    r8 = v10445;

    // 0x1811cca51: mov r11, r10
    r11 = v10445;

    // 0x1811cca58: add rsi, rax
    rsi = v10707;

    // 0x1811cca96: mov eax, r9d
    rax = t15;

    // 0x1811cca99: xor rax, r8
    rax = t16;

    // 0x1811cca9c: and rax, rsi
    rax = t17;

    // 0x1811cca9f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v2958;

    // 0x1811ccaa6: sub r10, rax
    r10 = t18;

    // 0x1811ccaa9: imul rcx, r10
    rcx = v10838;

    // 0x1811ccaad: mov rsi, rbx
    rsi = v10510;

    // 0x1811ccab0: sub rsi, rax
    rsi = t19;

    // 0x1811ccab3: sub rsi, rcx
    rsi = t20;

    // 0x1811ccaba: mov r15, rdi
    r15 = v10701;

    // 0x1811ccabd: add rsi, rcx
    rsi = v10846;

    // 0x1811ccac0: add rax, rsi
    rax = t21;

    // 0x1811ccac3: sub r10, rsi
    r10 = t22;

    // 0x1811ccaca: mov r13, r11
    r13 = v10756;

    // 0x1811ccad4: add r10, rax
    r10 = v10882;

    // 0x1811ccaf1: mov rax, qword ptr [rbp - 0x20]
    rax = v3009;

    // 0x1811ccb05: mov r8, rax
    r8 = v10942;

    // 0x1811ccb08: mov r11, rax
    r11 = v10942;

    // 0x1811ccb1a: mov rsi, rcx
    rsi = v10934;

    // 0x1811ccb73: sub r12, r10
    r12 = t23;

    // 0x1811ccb76: add r12, rdi
    r12 = v11144;

    // 0x1811ccb7d: add r12, r10
    r12 = v10915;

    // 0x1811ccb87: mov rax, qword ptr [rbp - 0x98]
    rax = v9013;

    // 0x1811ccb8e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3665;

    // 0x1811ccb96: mov rsi, qword ptr [rbp - 0x70]
    rsi = v3037;

    // 0x1811ccb9a: sub rsi, rax
    rsi = v11191;

    // 0x1811ccba7: add rsi, rdi
    rsi = v11201;

    // 0x1811ccbaa: imul rsi, qword ptr [rbp - 0x30]
    rsi = v11203;

    // 0x1811ccbaf: add rsi, rax
    rsi = v11211;

    // 0x1811ccbb2: sub rcx, rsi
    rcx = t24;

    // 0x1811ccbb5: mov rax, rcx
    rax = v11223;

    // 0x1811ccbb8: imul rax, qword ptr [rbp - 8]
    rax = v11231;

    // 0x1811ccbbd: add rsi, rax
    rsi = t25;

    // 0x1811ccbc0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v7740;

    // 0x1811ccbc7: sub rdi, rsi
    rdi = t26;

    // 0x1811ccbd4: add r12, rdi
    r12 = t27;

    // 0x1811ccbd7: sub rcx, rax
    rcx = t28;

    // 0x1811ccbf6: mov rax, qword ptr [rbp - 0x118]
    rax = v2983;

    // 0x1811ccbfd: and ebx, eax
    rbx = t29;

    // 0x1811ccbff: add ebx, ebx
    rbx = t30;

    // 0x1811ccc01: lea edx, [rdi + rax]
    rdx = t31;

    // 0x1811ccc04: mov r8, rax
    r8 = v11294;

    // 0x1811ccc07: mov eax, edx
    rax = t31;

    // 0x1811ccc09: sub edx, ebx
    rdx = t32;

    // 0x1811ccc0b: mov r9, r8
    r9 = v11316;

    // 0x1811ccc0e: mov r10, r8
    r10 = v11316;

    // 0x1811ccc11: shr r9, 0x18
    r9 = t33;

    // 0x1811ccc15: mov r8, rdi
    r8 = v11284;

    // 0x1811ccc1c: and r9d, r8d
    r9 = t34;

    // 0x1811ccc23: sub rcx, r12
    rcx = v11265;

    // 0x1811ccc37: and eax, ecx
    rax = t35;

    // 0x1811ccc39: and edx, ecx
    rdx = t36;

    // 0x1811ccc41: mov r11, r10
    r11 = v11331;

    // 0x1811ccc44: mov rcx, r10
    rcx = v11331;

    // 0x1811ccc47: shr r11, 0x19
    r11 = t37;

    // 0x1811ccc4b: mov r10, rdi
    r10 = v11284;

    // 0x1811ccc58: add r10d, r11d
    r10 = t38;

    // 0x1811ccc60: seta r14b
    r14 = t39;

    // 0x1811ccc68: seta bl
    rbx = t40;

    // 0x1811ccc6b: add r10d, r14d
    r10 = t41;

    // 0x1811ccc6e: mov r13d, r10d
    r13 = t41;

    // 0x1811ccc71: and r13d, r15d
    r13 = t42;

    // 0x1811ccc74: sub r10d, r9d
    r10 = t43;

    // 0x1811ccc77: sub r10d, ebx
    r10 = t44;

    // 0x1811ccc7a: and r15d, r10d
    r15 = t45;

    // 0x1811ccc7d: shl r10, 0x19
    r10 = t46;

    // 0x1811ccc81: or rdx, r10
    rdx = t47;

    // 0x1811ccc84: mov rax, rcx
    rax = v11415;

    // 0x1811ccc87: shr rcx, 0x31
    rcx = t48;

    // 0x1811ccc8b: mov r10, rdi
    r10 = v11284;

    // 0x1811ccc92: and ecx, edi
    rcx = t49;

    // 0x1811ccc94: mov rdi, rax
    rdi = v11544;

    // 0x1811ccc97: shr rdi, 0x32
    rdi = t50;

    // 0x1811ccca4: seta al
    rax = t51;

    // 0x1811ccca7: add r11d, r14d
    r11 = t52;

    // 0x1811cccb4: sete r8b
    r8 = t53;

    // 0x1811cccb8: and r8d, r14d
    r8 = t54;

    // 0x1811cccbb: or r8d, eax
    r8 = t55;

    // 0x1811cccc3: seta al
    rax = t56;

    // 0x1811cccc6: add r9d, ebx
    r9 = t57;

    // 0x1811cccc9: neg r9d
    r9 = t58;

    // 0x1811cccd6: sete r11b
    r11 = t59;

    // 0x1811cccda: and r11d, ebx
    r11 = t60;

    // 0x1811cccdd: or r11d, eax
    r11 = t61;

    // 0x1811ccce0: add r11d, ecx
    r11 = t62;

    // 0x1811ccce3: add r10d, edi
    r10 = t63;

    // 0x1811ccce6: add r10d, r8d
    r10 = t64;

    // 0x1811ccce9: sub r10d, r11d
    r10 = t65;

    // 0x1811cccf6: and rdx, rax
    rdx = t66;

    // 0x1811cccf9: add r12, rsi
    r12 = v11237;

    // 0x1811cccfc: add r12, qword ptr [rbp - 0x38]
    r12 = v11756;

    // 0x1811ccd00: sub rdx, r12
    rdx = t67;

    // 0x1811ccd0d: add rdx, rax
    rdx = t68;

    // 0x1811ccd10: shl r10, 0x32
    r10 = t69;

    // 0x1811ccd14: add rdx, r10
    rdx = t70;

    // 0x1811ccd21: add rax, r12
    rax = t71;

    // 0x1811ccd24: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10235;

    // 0x1811ccd2c: add rax, rdx
    rax = v11807;

    // 0x1811ccd51: xor rcx, qword ptr [rbp - 0x118]
    rcx = t72;

    // 0x1811ccd58: mov rax, qword ptr [rbp - 0x180]
    rax = v2996;

    // 0x1811ccd5f: sub rax, rcx
    rax = t73;

    // 0x1811ccd62: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v10447;

    // 0x1811ccd69: or rdx, rsi
    rdx = v11876;

    // 0x1811ccd6c: imul rax, rdx
    rax = v11868;

    // 0x1811ccd70: mov rsi, rdx
    rsi = v11878;

    // 0x1811ccd73: mov rdx, qword ptr [rbp - 0x188]
    rdx = v3011;

    // 0x1811ccd7a: sub rdx, rcx
    rdx = t74;

    // 0x1811ccd7d: imul rdx, rsi
    rdx = v11893;

    // 0x1811ccd81: add rax, rcx
    rax = t75;

    // 0x1811ccd8b: add rdx, rcx
    rdx = t76;

    // 0x1811ccd95: mov rax, qword ptr [rbp - 0x148]
    rax = v8330;

    // 0x1811ccd9c: or rax, qword ptr [rbp - 0x158]
    rax = v8101;

    // 0x1811ccda3: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3024;

    // 0x1811ccda7: sub rcx, qword ptr [rbp - 0x70]
    rcx = v11952;

    // 0x1811ccdab: or rax, qword ptr [rbp - 0x160]
    rax = v8019;

    // 0x1811ccdbb: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v10614;

    // 0x1811ccdc7: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9714;

    // 0x1811ccdcb: or rdx, qword ptr [rbp - 0x90]
    rdx = v9476;

    // 0x1811ccdd2: or rdx, rax
    rdx = v11987;

    // 0x1811ccdd5: or rdx, qword ptr [rbp - 0xd0]
    rdx = v10738;

    // 0x1811ccde4: mov r11, qword ptr [rbp - 0x28]
    r11 = v4326;

    // 0x1811ccdeb: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3634;

    // 0x1811ccdf6: mov r10, qword ptr [rbp - 0x48]
    r10 = v4292;

    // 0x1811cce0f: mov rax, qword ptr [rbp - 0x108]
    rax = v4615;

    // 0x1811cce3e: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4309;

    // 0x1811cce6b: mov r14, qword ptr [rbp - 0xe8]
    r14 = v3138;

    // 0x1811cce86: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4607;

    // 0x1811ccec1: mov rcx, qword ptr [rbp - 0x20]
    rcx = v12012;

    // 0x1811ccec5: add rcx, qword ptr [rbp - 0x70]
    rcx = v3037;

    // 0x1811ccedd: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v3634;

    // 0x1811ccf1c: mov r13, qword ptr [rbp - 0x38]
    r13 = v12163;

    // 0x1811ccf84: mov rdx, qword ptr [rbp - 0x28]
    rdx = v4326;

    // 0x1811ccf9d: mov r15, qword ptr [rbp - 0x1f0]
    r15 = v12471;

    // 0x1811ccfbc: mov rax, qword ptr [rbp - 0x1d8]
    rax = v4171;

    // 0x1811ccfc3: mov r8, qword ptr [rbp - 0x1d0]
    r8 = v4151;

    // 0x1811ccfd5: mov rax, qword ptr [rbp - 0x110]
    rax = v5000;

    // 0x1811ccfde: mov r12, qword ptr [rbp - 0x240]
    r12 = v5865;

    // 0x1811ccff0: mov rdx, qword ptr [rbp - 0x58]
    rdx = v6451;

    // 0x1811ccffd: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v5018;

    // 0x1811cd00f: mov rbx, qword ptr [rbp - 0x38]
    rbx = v12500;

    // 0x1811cd03f: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4292;

    // 0x1811cd0a3: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4615;

    // 0x1811cd0e6: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v12530;

    // 0x1811cd0fd: mov r10, qword ptr [rbp - 0x28]
    r10 = v12721;

    // 0x1811cd12d: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3138;

    // 0x1811cd142: mov r8, qword ptr [rbp - 0x80]
    r8 = v12606;

    // 0x1811cd17b: mov r8, qword ptr [rbp - 0xf8]
    r8 = v12562;

    // 0x1811cd1ad: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4309;

    // 0x1811cd1c9: mov r12, qword ptr [rbp - 0x200]
    r12 = v8179;

    // 0x1811cd200: mov rax, qword ptr [rbp - 0x80]
    rax = v12606;

    // 0x1811cd20a: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4607;

    // 0x1811cd230: mov rdx, qword ptr [rbp - 0x128]
    rdx = v12652;

    // 0x1811cd241: mov rsi, rdx
    rsi = v13739;

    // 0x1811cd251: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3037;

    // 0x1811cd265: or rsi, rax
    rsi = v13793;

    // 0x1811cd284: add rdx, rdi
    rdx = v13815;

    // 0x1811cd28e: mov rsi, qword ptr [rbp - 8]
    rsi = v10636;

    // 0x1811cd296: or rsi, qword ptr [rbp - 0x98]
    rsi = v13837;

    // 0x1811cd2a1: mov rcx, rdx
    rcx = v13819;

    // 0x1811cd2a4: imul rcx, rsi
    rcx = v13862;

    // 0x1811cd2b1: mov rcx, rdi
    rcx = v13876;

    // 0x1811cd2b9: add rax, rcx
    rax = v13894;

    // 0x1811cd2bc: sub rdx, rcx
    rdx = v13884;

    // 0x1811cd2bf: sub rdi, rcx
    rdi = v13876;

    // 0x1811cd2c2: mov rcx, rdx
    rcx = v13906;

    // 0x1811cd2cd: add rax, rcx
    rax = v13924;

    // 0x1811cd2d0: sub rdi, rcx
    rdi = v13914;

    // 0x1811cd2d8: add rdi, rax
    rdi = v13928;

    // 0x1811cd2db: mov rdx, qword ptr [rbp - 0x250]
    rdx = v3063;

    // 0x1811cd2f3: mov r8, qword ptr [rbp - 0x258]
    r8 = v3050;

    // 0x1811cd30d: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v9755;

    // 0x1811cd31a: mov rax, qword ptr [rbp - 0x170]
    rax = v2878;

    // 0x1811cd32b: or rdx, qword ptr [rbp - 0x138]
    rdx = v10427;

    // 0x1811cd332: mov rsi, rdx
    rsi = v14023;

    // 0x1811cd33d: mov rax, qword ptr [rbp - 0x238]
    rax = v7314;

    // 0x1811cd34c: or rax, rsi
    rax = v14030;

    // 0x1811cd34f: imul r8, rax
    r8 = v13988;

    // 0x1811cd353: mul rcx
    rax = v13980;

    // 0x1811cd356: or rdx, r8
    rdx = v14064;

    // 0x1811cd369: mov rcx, qword ptr [rbp - 0x220]
    rcx = v8215;

    // 0x1811cd377: mov r8, qword ptr [rbp - 0x118]
    r8 = v2983;

    // 0x1811cd387: mov r9, qword ptr [rbp - 0x248]
    r9 = v3655;

    // 0x1811cd39a: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v13329;

    // 0x1811cd3eb: mov rax, qword ptr [rbp - 0x88]
    rax = v12788;

    // 0x1811cd41f: or rcx, r10
    rcx = v14211;

    // 0x1811cd439: mov r13, qword ptr [rbp - 0x218]
    r13 = v8482;

    // 0x1811cd440: mov rsi, qword ptr [rbp - 0x210]
    rsi = v8591;

    // 0x1811cd44e: mov r13, qword ptr [rbp - 0x1d8]
    r13 = v4171;

    // 0x1811cd487: mov r12, qword ptr [rbp - 0x1e0]
    r12 = v2673;

    // 0x1811cd48e: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v10264;

    // 0x1811cd499: mov rsi, qword ptr [rbp - 0x150]
    rsi = v10520;

    // 0x1811cd4a5: mov rsi, qword ptr [rbp - 0x178]
    rsi = v10762;

    // 0x1811cd4b1: mov rsi, qword ptr [rbp - 0x130]
    rsi = v11164;

    // 0x1811cd4bd: mov rsi, qword ptr [rbp - 0x140]
    rsi = v11821;

    // 0x1811cd4cc: mov rsi, qword ptr [rbp - 0x180]
    rsi = v11905;

    // 0x1811cd4db: mov rsi, qword ptr [rbp - 0x188]
    rsi = v11924;

    // 0x1811cd4ea: mov rsi, qword ptr [rbp - 0x20]
    rsi = v12379;

    // 0x1811cd4fe: mov rax, qword ptr [rbp - 0x28]
    rax = v14099;

    // 0x1811cd50a: mov rax, qword ptr [rbp - 0x70]
    rax = v14080;

    // 0x1811cd52f: or rcx, r10
    rcx = v14650;

    // 0x1811cd54e: add rdx, qword ptr [rbp - 0x260]
    rdx = v14679;

    // 0x1811cd55f: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9013;

    // 0x1811cd574: add rcx, rsi
    rcx = v14699;

    // 0x1811cd577: imul rcx, qword ptr [rbp - 0x30]
    rcx = v14701;

    // 0x1811cd594: mov r15, qword ptr [rbp - 0xc0]
    r15 = v9315;

    // 0x1811cd59b: imul r14, r15
    r14 = v14725;

    // 0x1811cd5b7: sub rsi, r8
    rsi = v14739;

    // 0x1811cd5c7: mov r10, qword ptr [rbp - 0x40]
    r10 = v9714;

    // 0x1811cd5cf: mov rdi, qword ptr [rbp - 0x100]
    rdi = v10756;

    // 0x1811cd5d6: or r10, rdi
    r10 = v14785;

    // 0x1811cd5d9: or r10, qword ptr [rbp - 8]
    r10 = v13844;

    // 0x1811cd5dd: mov r13, qword ptr [rbp - 0x18]
    r13 = v10235;

    // 0x1811cd5e1: or r10, r13
    r10 = v14794;

    // 0x1811cd5e4: imul r10, rdx
    r10 = v14683;

    // 0x1811cd5fd: mov r11, qword ptr [rbp - 0x1e8]
    r11 = v2792;

    // 0x1811cd623: mov r12, rbx
    r12 = v14693;

    // 0x1811cd633: sub r11, rax
    r11 = v14835;

    // 0x1811cd639: imul rdx, r15
    rdx = v14887;

    // 0x1811cd654: add rdx, rax
    rdx = v14895;

    // 0x1811cd664: mov r11, rdi
    r11 = v14785;

    // 0x1811cd66b: add rax, rbx
    rax = v14935;

    // 0x1811cd66e: mov rdi, qword ptr [rbp - 0x1e0]
    rdi = v2673;

    // 0x1811cd691: add rax, qword ptr [rbp - 0x268]
    rax = v2912;

    // 0x1811cd698: sub rsi, r9
    rsi = v14761;

    // 0x1811cd6ac: sub rsi, rdx
    rsi = v14995;

    // 0x1811cd6c6: add rcx, r8
    rcx = v15047;

    // 0x1811cd6c9: add rcx, r9
    rcx = v15055;

    // 0x1811cd6cc: add rcx, rdx
    rcx = v15063;

    // 0x1811cd6cf: add rcx, r10
    rcx = v15071;

    // 0x1811cd6e6: mov r12, rdi
    r12 = v14957;

    // 0x1811cd6f0: pop rbp
    rbp = v2057;

    // 0x1811cb16b: mov rbp, rsp
    rbp = v15120;

    // 0x1811cb16e: sub rsp, 0x280
    rsp = 0x7fff001febb0;

    // 0x1811cb175: mov rax, qword ptr [r12]
    rax = v14491;

    // 0x1811cb180: mov rax, qword ptr [r12 + 8]
    rax = v14504;

    // 0x1811cb18c: mov rax, qword ptr [r12 + 0x38]
    rax = v14517;

    // 0x1811cb198: mov r14, qword ptr [r12 + 0x198]
    r14 = v14949;

    // 0x1811cb1f3: mov r9, rdx
    r9 = v15258;

    // 0x1811cb1f6: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x1811cb216: mov rcx, rdx
    rcx = v15284;

    // 0x1811cb219: mov r11, rdx
    r11 = v15284;

    // 0x1811cb22c: mov rcx, qword ptr [r12 + 0x78]
    rcx = v14530;

    // 0x1811cb23c: add rdx, rax
    rdx = v15277;

    // 0x1811cb23f: mov rax, qword ptr [r12 + 0xa0]
    rax = v2055;

    // 0x1811cb24e: mov rax, qword ptr [r12 + 0xb8]
    rax = v14556;

    // 0x1811cb25d: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1811cb265: mov rax, qword ptr [r12 + 0xc8]
    rax = v14569;

    // 0x1811cb274: mov rax, qword ptr [r12 + 0xf8]
    rax = v14582;

    // 0x1811cb280: mov rax, qword ptr [r12 + 0x170]
    rax = v13948;

    // 0x1811cb28c: mov rax, qword ptr [r12 + 0x188]
    rax = v14606;

    // 0x1811cb29b: mov rax, qword ptr [r12 + 0x180]
    rax = v14619;

    // 0x1811cb2aa: mov rax, qword ptr [r12 + 0x190]
    rax = v14814;

    // 0x1811cb2b9: mov r13, qword ptr [r12 + 0x80]
    r13 = v14543;

    // 0x1811cb2db: mov rcx, r11
    rcx = v15288;

    // 0x1811cb2f2: add rdx, rax
    rdx = v15447;

    // 0x1811cb310: mov rcx, r11
    rcx = v15288;

    // 0x1811cb327: add rbx, rax
    rbx = v15492;

    // 0x1811cb33b: mov rcx, r11
    rcx = v15288;

    // 0x1811cb352: add rbx, rax
    rbx = v15544;

    // 0x1811cb369: mov rcx, r11
    rcx = v15288;

    // 0x1811cb380: add rbx, rax
    rbx = v15596;

    // 0x1811cb397: mov rcx, r11
    rcx = v15288;

    // 0x1811cb3ae: add rbx, rax
    rbx = v15648;

    // 0x1811cb3c8: mov rcx, r11
    rcx = v15707;

    // 0x1811cb3db: mov r15, rbx
    r15 = v15727;

    // 0x1811cb421: mov rax, r11
    rax = v15707;

    // 0x1811cb43f: add rbx, rcx
    rbx = v15851;

    // 0x1811cb450: mov rbx, r14
    rbx = v15181;

    // 0x1811cb45a: mov rax, r11
    rax = v15707;

    // 0x1811cb478: add r10, rcx
    r10 = v15935;

    // 0x1811cb492: mov rdx, rdi
    rdx = v15443;

    // 0x1811cb4ae: add r13, rax
    r13 = t77;

    // 0x1811cb5cb: mov rax, qword ptr [rbp - 0xe8]
    rax = v15488;

    // 0x1811cb5e0: mov r11, qword ptr [rbp - 0xe0]
    r11 = v15984;

    // 0x1811cb659: mov rax, qword ptr [rbp - 0x28]
    rax = v15523;

    // 0x1811cb66b: mov rax, qword ptr [rbp - 0xc8]
    rax = v15575;

    // 0x1811cb683: mov rax, qword ptr [rbp - 0xd8]
    rax = v15627;

    // 0x1811cb69e: mov rax, qword ptr [rbp - 0x110]
    rax = v15679;

    // 0x1811cb6b0: mov r15, qword ptr [rbp - 0x60]
    r15 = v15747;

    // 0x1811cb6b4: mov rax, qword ptr [rbp - 0x68]
    rax = v15777;

    // 0x1811cb6b8: mov r13, qword ptr [rbp - 0x58]
    r13 = v16034;

    // 0x1811cb721: mov rdx, qword ptr [rbp - 0x50]
    rdx = v15181;

    // 0x1811cb728: mov rax, qword ptr [rbp - 0x18]
    rax = v15707;

    // 0x1811cb745: add rsi, rcx
    rsi = v16900;

    // 0x1811cb766: mov rax, r15
    rax = v16691;

    // 0x1811cb773: mov rcx, rax
    rcx = v16957;

    // 0x1811cb778: mov r12, r9
    r12 = v16636;

    // 0x1811cb782: mov r15, rax
    r15 = v16957;

    // 0x1811cb852: mov rax, r12
    rax = v16965;

    // 0x1811cb863: mov r12, qword ptr [rbp - 0xd8]
    r12 = v16957;

    // 0x1811cb910: mov r9, qword ptr [rbp - 0x30]
    r9 = v15859;

    // 0x1811cb949: mov rsi, qword ptr [rbp - 0x98]
    rsi = v15943;

    // 0x1811cb975: mov rcx, qword ptr [rbp - 0x68]
    rcx = v16908;

    // 0x1811cb98a: mov rax, qword ptr [rbp - 0x18]
    rax = v15707;

    // 0x1811cb9a7: add rdx, rcx
    rdx = v17744;

    // 0x1811cb9ae: mov rax, qword ptr [rbp - 0xc8]
    rax = v16659;

    // 0x1811cb9b7: mov rdi, qword ptr [rbp - 0x48]
    rdi = v16642;

    // 0x1811cb9c0: mov r8, rax
    r8 = v17771;

    // 0x1811cb9cc: mov r15, rdi
    r15 = v17775;

    // 0x1811cba4c: mov rbx, r11
    rbx = v17997;

    // 0x1811cbabb: mov rax, qword ptr [rbp - 0x48]
    rax = v16642;

    // 0x1811cbac4: mov r12, qword ptr [rbp - 0xc8]
    r12 = v16659;

    // 0x1811cbb3b: mov rcx, qword ptr [rbp - 0x98]
    rcx = v17997;

    // 0x1811cbba8: mov rcx, qword ptr [rbp - 8]
    rcx = v17752;

    // 0x1811cbbb9: mov r13, qword ptr [rbp - 0x50]
    r13 = v15181;

    // 0x1811cbbc0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v15707;

    // 0x1811cbbd9: mov r12, qword ptr [rbp - 0x20]
    r12 = v15359;

    // 0x1811cbbe0: add rax, rcx
    rax = v18596;

    // 0x1811cbbe8: mov rdi, qword ptr [rbp - 0x28]
    rdi = v16676;

    // 0x1811cbc14: mov r14, rdi
    r14 = v18614;

    // 0x1811cbcc7: mov rax, r12
    rax = v18594;

    // 0x1811cbcde: mov r9, r13
    r9 = v18561;

    // 0x1811cbd30: mov r8, rax
    r8 = v19056;

    // 0x1811cbd43: mov rdx, qword ptr [rbp - 0x170]
    rdx = v15228;

    // 0x1811cbd4e: mov r8, qword ptr [rcx + r10]
    r8 = v14122;

    // 0x1811cbd56: mov rcx, qword ptr [rsi + r10]
    rcx = v14122;

    // 0x1811cbd5a: mov rsi, r8
    rsi = v19101;

    // 0x1811cbd5d: mov eax, esi
    rax = t78;

    // 0x1811cbd5f: sub eax, ecx
    rax = t79;

    // 0x1811cbd61: mov r8d, ecx
    r8 = t80;

    // 0x1811cbd64: neg r8d
    r8 = t81;

    // 0x1811cbd6d: and r8d, r13d
    r8 = t82;

    // 0x1811cbd70: and eax, r13d
    rax = t83;

    // 0x1811cbd73: mov r14, rsi
    r14 = v19109;

    // 0x1811cbd7d: shr r14, 0x19
    r14 = t84;

    // 0x1811cbd81: mov r10, rcx
    r10 = v19107;

    // 0x1811cbd84: shr r10, 0x19
    r10 = t85;

    // 0x1811cbd8e: seta r15b
    r15 = t86;

    // 0x1811cbd98: setne r11b
    r11 = t87;

    // 0x1811cbd9c: add r14d, r15d
    r14 = t88;

    // 0x1811cbd9f: mov r8d, r14d
    r8 = t88;

    // 0x1811cbda2: sub r8d, r10d
    r8 = t89;

    // 0x1811cbda5: sub r8d, r11d
    r8 = t90;

    // 0x1811cbda8: mov r12d, r8d
    r12 = t90;

    // 0x1811cbdab: shl r8, 0x19
    r8 = t91;

    // 0x1811cbdaf: or rax, r8
    rax = t92;

    // 0x1811cbdb2: and r12d, r13d
    r12 = t93;

    // 0x1811cbdb5: mov r8, rsi
    r8 = v19109;

    // 0x1811cbdb8: shr r8, 0x32
    r8 = t94;

    // 0x1811cbdbc: shr rcx, 0x32
    rcx = t95;

    // 0x1811cbdc0: add r10d, r11d
    r10 = t96;

    // 0x1811cbdc3: neg r10d
    r10 = t97;

    // 0x1811cbdc6: and r10d, r13d
    r10 = t98;

    // 0x1811cbdcf: seta r13b
    r13 = t99;

    // 0x1811cbddd: sete r12b
    r12 = t100;

    // 0x1811cbde1: and r12d, r15d
    r12 = t101;

    // 0x1811cbde4: or r12d, r13d
    r12 = t102;

    // 0x1811cbdf0: setne r14b
    r14 = t103;

    // 0x1811cbdf4: sete r15b
    r15 = t104;

    // 0x1811cbdf8: and r15d, r11d
    r15 = t105;

    // 0x1811cbdfb: or r15d, r14d
    r15 = t106;

    // 0x1811cbdfe: add r15d, ecx
    r15 = t107;

    // 0x1811cbe01: add r12d, r8d
    r12 = t108;

    // 0x1811cbe04: sub r12d, r15d
    r12 = t109;

    // 0x1811cbe07: shl r12, 0x32
    r12 = t110;

    // 0x1811cbe15: and rax, rcx
    rax = t111;

    // 0x1811cbe18: or rax, r12
    rax = t112;

    // 0x1811cbe25: mov r11, rax
    r11 = v19443;

    // 0x1811cbe28: xor r11, r8
    r11 = t113;

    // 0x1811cbe2b: imul r11, r8
    r11 = t114;

    // 0x1811cbe2f: mov rcx, r11
    rcx = v19461;

    // 0x1811cbe32: shr rcx, 0x3c
    rcx = t115;

    // 0x1811cbe36: mov rsi, r11
    rsi = v19461;

    // 0x1811cbe39: shr rsi, 0x20
    rsi = t116;

    // 0x1811cbe3d: shr rsi, cl
    rsi = t117;

    // 0x1811cbe40: xor rsi, r11
    rsi = t118;

    // 0x1811cbe4d: mov r14, rax
    r14 = v19443;

    // 0x1811cbe50: xor r14, r11
    r14 = t119;

    // 0x1811cbe53: imul r14, r11
    r14 = t120;

    // 0x1811cbe57: mov rcx, r14
    rcx = v19508;

    // 0x1811cbe5a: shr rcx, 0x3c
    rcx = t121;

    // 0x1811cbe5e: mov r15, r14
    r15 = v19508;

    // 0x1811cbe61: shr r15, 0x20
    r15 = t122;

    // 0x1811cbe65: shr r15, cl
    r15 = t123;

    // 0x1811cbe68: imul rsi, r8
    rsi = t124;

    // 0x1811cbe6c: xor r15, r14
    r15 = t125;

    // 0x1811cbe6f: imul r15, r11
    r15 = t126;

    // 0x1811cbe73: xor r15, rsi
    r15 = t127;

    // 0x1811cbe76: mov r10, rsi
    r10 = v19537;

    // 0x1811cbe88: sete sil
    rsi = t128;

    // 0x1811cbe9c: mov r11, rax
    r11 = v19443;

    // 0x1811cbea6: xor r11, r8
    r11 = t129;

    // 0x1811cbea9: imul r11, r8
    r11 = t130;

    // 0x1811cbead: mov rcx, r11
    rcx = v19609;

    // 0x1811cbeb0: shr rcx, 0x3c
    rcx = t131;

    // 0x1811cbeb4: mov r14, r11
    r14 = v19609;

    // 0x1811cbeb7: shr r14, 0x20
    r14 = t132;

    // 0x1811cbebb: shr r14, cl
    r14 = t133;

    // 0x1811cbebe: xor r14, r11
    r14 = t134;

    // 0x1811cbec1: imul r14, r8
    r14 = t135;

    // 0x1811cbec5: xor r14, r10
    r14 = t136;

    // 0x1811cbedf: sete r8b
    r8 = t137;

    // 0x1811cbee3: mov r15, r8
    r15 = v19684;

    // 0x1811cbef7: xor rax, r8
    rax = t138;

    // 0x1811cbefa: imul rax, r8
    rax = t139;

    // 0x1811cbefe: mov rcx, rax
    rcx = v19708;

    // 0x1811cbf01: shr rcx, 0x3c
    rcx = t140;

    // 0x1811cbf05: mov r14, rax
    r14 = v19708;

    // 0x1811cbf08: shr r14, 0x20
    r14 = t141;

    // 0x1811cbf0c: shr r14, cl
    r14 = t142;

    // 0x1811cbf0f: xor r14, rax
    r14 = t143;

    // 0x1811cbf12: imul r14, r8
    r14 = t144;

    // 0x1811cbf16: mov ecx, r15d
    rcx = t145;

    // 0x1811cbf19: and cl, sil
    rcx = t146;

    // 0x1811cbf1c: xor r14, r10
    r14 = t147;

    // 0x1811cbf2e: sete sil
    rsi = t148;

    // 0x1811cbf38: mov r15, qword ptr [rbp - 0x30]
    r15 = v18970;

    // 0x1811cbf4c: movzx ecx, cl
    rcx = t149;

    // 0x1811cbf4f: and ecx, esi
    rcx = t150;

    // 0x1811cbf51: imul rbx, rcx
    rbx = t151;

    // 0x1811cbf55: mov rsi, rcx
    rsi = v19816;

    // 0x1811cbf58: add rax, rbx
    rax = t152;

    // 0x1811cbf5b: mov r14, rax
    r14 = v19829;

    // 0x1811cbf6b: mov r13, qword ptr [rbp - 8]
    r13 = v19056;

    // 0x1811cbf6f: mov rdi, r13
    rdi = v19848;

    // 0x1811cbf8c: mov r10, qword ptr [rbp - 0x20]
    r10 = v15359;

    // 0x1811cbf9d: imul r8, rsi
    r8 = t153;

    // 0x1811cbfa1: mov rbx, rsi
    rbx = v19827;

    // 0x1811cbfae: add rax, r8
    rax = t154;

    // 0x1811cbfd1: mov r12, r9
    r12 = v18980;

    // 0x1811cc006: mov rdx, r13
    rdx = v19848;

    // 0x1811cc009: mov rdi, r13
    rdi = v19848;

    // 0x1811cc02c: imul r8, rbx
    r8 = t155;

    // 0x1811cc030: add r9, r8
    r9 = t156;

    // 0x1811cc040: mov rcx, r13
    rcx = v19848;

    // 0x1811cc05d: mov rcx, rax
    rcx = v20114;

    // 0x1811cc070: imul rdi, rbx
    rdi = t157;

    // 0x1811cc078: add rsi, rdi
    rsi = t158;

    // 0x1811cc07b: mov r13, rsi
    r13 = v20168;

    // 0x1811cc08b: mov rdi, rdx
    rdi = v20033;

    // 0x1811cc0ae: imul r8, rbx
    r8 = t159;

    // 0x1811cc0b2: add rax, r8
    rax = t160;

    // 0x1811cc0b5: mov rsi, rax
    rsi = v20229;

    // 0x1811cc0b8: mov rax, r10
    rax = v19872;

    // 0x1811cc0ec: mov rax, qword ptr [rbp - 0x70]
    rax = v15387;

    // 0x1811cc0f0: mov r11, rax
    r11 = v20280;

    // 0x1811cc0f3: xor r11, r8
    r11 = v20278;

    // 0x1811cc0fa: mov rcx, r11
    rcx = v20291;

    // 0x1811cc101: mov rdi, r11
    rdi = v20291;

    // 0x1811cc115: mov r15, rax
    r15 = v20280;

    // 0x1811cc118: mov r10, rax
    r10 = v20280;

    // 0x1811cc11b: xor r15, r14
    r15 = v20320;

    // 0x1811cc122: mov rcx, r15
    rcx = v20333;

    // 0x1811cc129: mov rax, r15
    rax = v20333;

    // 0x1811cc130: shr rax, cl
    rax = v20348;

    // 0x1811cc151: mov rbx, rcx
    rbx = v20393;

    // 0x1811cc165: mov r15, r10
    r15 = v20324;

    // 0x1811cc168: mov r8, r10
    r8 = v20324;

    // 0x1811cc16b: xor r8, rdi
    r8 = v20413;

    // 0x1811cc172: mov rcx, r8
    rcx = v20426;

    // 0x1811cc179: mov r11, r8
    r11 = v20426;

    // 0x1811cc19a: mov r11, rcx
    r11 = v20475;

    // 0x1811cc1a4: mov rcx, qword ptr [rbp - 0x170]
    rcx = v15228;

    // 0x1811cc200: mov rdi, rcx
    rdi = v20495;

    // 0x1811cc210: mov r10, r12
    r10 = v19957;

    // 0x1811cc216: mov rcx, r11
    rcx = v20482;

    // 0x1811cc219: or rcx, rbx
    rcx = v20400;

    // 0x1811cc22a: mov r14, r15
    r14 = v20415;

    // 0x1811cc22d: mov rbx, r15
    rbx = v20415;

    // 0x1811cc230: xor r14, r11
    r14 = v20635;

    // 0x1811cc237: mov rcx, r14
    rcx = v20648;

    // 0x1811cc23e: mov r15, r14
    r15 = v20648;

    // 0x1811cc270: mov r9, qword ptr [rbp - 8]
    r9 = v19056;

    // 0x1811cc274: mov r8, r9
    r8 = v20731;

    // 0x1811cc287: imul rdx, r13
    rdx = v20270;

    // 0x1811cc2ab: mov r12, qword ptr [rbp - 0x40]
    r12 = v15260;

    // 0x1811cc2b6: sub rdx, rcx
    rdx = v20798;

    // 0x1811cc2c6: imul r8, qword ptr [rbp - 0x18]
    r8 = t161;

    // 0x1811cc2cb: add r9, r8
    r9 = t162;

    // 0x1811cc2d2: add rsi, rcx
    rsi = v20836;

    // 0x1811cc2d9: add rsi, r9
    rsi = v20844;

    // 0x1811cc2f0: mov rdx, rbx
    rdx = v20639;

    // 0x1811cc317: sub rdx, r8
    rdx = v20917;

    // 0x1811cc327: add r8, rcx
    r8 = v20877;

    // 0x1811cc33b: add rcx, r9
    rcx = v20953;

    // 0x1811cc34f: mov rdx, qword ptr [rbp - 0x28]
    rdx = v16676;

    // 0x1811cc353: mov r9, rdx
    r9 = v20986;

    // 0x1811cc356: xor r9, r8
    r9 = v20984;

    // 0x1811cc35d: mov rcx, r9
    rcx = v20997;

    // 0x1811cc364: mov rsi, r9
    rsi = v20997;

    // 0x1811cc378: mov r14, rdx
    r14 = v20986;

    // 0x1811cc37b: mov rbx, rdx
    rbx = v20986;

    // 0x1811cc37e: xor r14, r11
    r14 = v21026;

    // 0x1811cc385: mov rcx, r14
    rcx = v21039;

    // 0x1811cc38c: mov rdx, r14
    rdx = v21039;

    // 0x1811cc3ae: mov r11, rbx
    r11 = v21030;

    // 0x1811cc3b1: xor r11, r9
    r11 = v21090;

    // 0x1811cc3b8: mov rcx, r11
    rcx = v21101;

    // 0x1811cc3bf: mov r8, r11
    r8 = v21101;

    // 0x1811cc3dd: mov r11, rbx
    r11 = v21030;

    // 0x1811cc3e0: xor r11, r9
    r11 = v21148;

    // 0x1811cc3e7: mov rcx, r11
    rcx = v21159;

    // 0x1811cc3ee: mov r14, r11
    r14 = v21159;

    // 0x1811cc447: mov r14, rbx
    r14 = v21030;

    // 0x1811cc44a: xor r14, r8
    r14 = v21268;

    // 0x1811cc451: mov rcx, r14
    rcx = v21279;

    // 0x1811cc458: mov r15, r14
    r15 = v21279;

    // 0x1811cc489: mov r15, qword ptr [rbp - 0x70]
    r15 = v15387;

    // 0x1811cc48d: mov r8, r15
    r8 = v21347;

    // 0x1811cc490: xor r8, rdx
    r8 = v21345;

    // 0x1811cc497: mov rcx, r8
    rcx = v21358;

    // 0x1811cc49e: mov r14, r8
    r14 = v21358;

    // 0x1811cc4bc: mov rcx, r14
    rcx = v21416;

    // 0x1811cc4cd: mov rdx, r10
    rdx = v20615;

    // 0x1811cc4e1: sub rsi, r9
    rsi = v21462;

    // 0x1811cc4e8: add rsi, r9
    rsi = v21436;

    // 0x1811cc4eb: sub rcx, rsi
    rcx = v21423;

    // 0x1811cc4fb: mov rbx, rax
    rbx = v21494;

    // 0x1811cc508: mov r10, r15
    r10 = v21347;

    // 0x1811cc50b: mov r9, r15
    r9 = v21347;

    // 0x1811cc50e: xor r9, r11
    r9 = v21504;

    // 0x1811cc515: mov rcx, r9
    rcx = v21517;

    // 0x1811cc51c: mov r8, r9
    r8 = v21517;

    // 0x1811cc533: xor r15, r14
    r15 = v21553;

    // 0x1811cc53a: mov rcx, r15
    rcx = v21562;

    // 0x1811cc541: mov r9, r15
    r9 = v21562;

    // 0x1811cc563: mov r14, r10
    r14 = v21506;

    // 0x1811cc566: xor r14, r11
    r14 = v21613;

    // 0x1811cc56d: mov rcx, r14
    rcx = v21624;

    // 0x1811cc574: mov r15, r14
    r15 = v21624;

    // 0x1811cc5c1: mov r14, r10
    r14 = v21506;

    // 0x1811cc5c4: xor r14, r11
    r14 = v21720;

    // 0x1811cc5cb: mov rcx, r14
    rcx = v21731;

    // 0x1811cc5d2: mov r15, r14
    r15 = v21731;

    // 0x1811cc5e3: mov rax, r12
    rax = v20792;

    // 0x1811cc600: mov r12, r8
    r12 = v21804;

    // 0x1811cc611: mov r14, r10
    r14 = v21506;

    // 0x1811cc614: xor r14, r11
    r14 = v21810;

    // 0x1811cc61b: mov rcx, r14
    rcx = v21821;

    // 0x1811cc622: mov r15, r14
    r15 = v21821;

    // 0x1811cc647: sub r15, rsi
    r15 = v21879;

    // 0x1811cc64a: mov r10, rbx
    r10 = v21707;

    // 0x1811cc654: sub r15, rbx
    r15 = v21897;

    // 0x1811cc66e: mov rbx, qword ptr [rbp - 0x1c8]
    rbx = v19109;

    // 0x1811cc675: mov r15, rbx
    r15 = v21938;

    // 0x1811cc678: xor r15, r11
    r15 = t163;

    // 0x1811cc67b: imul r15, r11
    r15 = t164;

    // 0x1811cc67f: mov rcx, r15
    rcx = v21949;

    // 0x1811cc682: shr rcx, 0x3c
    rcx = t165;

    // 0x1811cc686: mov r8, r15
    r8 = v21949;

    // 0x1811cc689: shr r8, 0x20
    r8 = t166;

    // 0x1811cc68d: shr r8, cl
    r8 = t167;

    // 0x1811cc69a: mov r14, rbx
    r14 = v21938;

    // 0x1811cc69d: xor r14, r13
    r14 = t168;

    // 0x1811cc6a0: imul r14, r13
    r14 = t169;

    // 0x1811cc6a4: mov rcx, r14
    rcx = v21989;

    // 0x1811cc6a7: shr rcx, 0x3c
    rcx = t170;

    // 0x1811cc6ab: mov rax, r14
    rax = v21989;

    // 0x1811cc6ae: shr rax, 0x20
    rax = t171;

    // 0x1811cc6b2: shr rax, cl
    rax = t172;

    // 0x1811cc6b5: xor r8, r15
    r8 = t173;

    // 0x1811cc6b8: imul r8, r11
    r8 = t174;

    // 0x1811cc6bc: xor rax, r14
    rax = t175;

    // 0x1811cc6bf: imul rax, r13
    rax = t176;

    // 0x1811cc6d1: mov r12, rdi
    r12 = v20604;

    // 0x1811cc6db: add r15, rsi
    r15 = v21476;

    // 0x1811cc6e8: sub r10, r15
    r10 = v22078;

    // 0x1811cc6f6: xor r8, rax
    r8 = t177;

    // 0x1811cc708: sete sil
    rsi = t178;

    // 0x1811cc71d: mov r14, rbx
    r14 = v21938;

    // 0x1811cc720: xor r14, r8
    r14 = t179;

    // 0x1811cc723: imul r14, r8
    r14 = t180;

    // 0x1811cc727: mov rcx, r14
    rcx = v22153;

    // 0x1811cc72a: shr rcx, 0x3c
    rcx = t181;

    // 0x1811cc72e: mov r13, r14
    r13 = v22153;

    // 0x1811cc731: shr r13, 0x20
    r13 = t182;

    // 0x1811cc735: shr r13, cl
    r13 = t183;

    // 0x1811cc738: xor r13, r14
    r13 = t184;

    // 0x1811cc73b: imul r13, r8
    r13 = t185;

    // 0x1811cc73f: xor r13, rax
    r13 = t186;

    // 0x1811cc752: sete r8b
    r8 = t187;

    // 0x1811cc767: mov r13, rbx
    r13 = v21938;

    // 0x1811cc76a: xor r13, rdx
    r13 = t188;

    // 0x1811cc76d: imul r13, rdx
    r13 = t189;

    // 0x1811cc771: mov rcx, r13
    rcx = v22237;

    // 0x1811cc774: shr rcx, 0x3c
    rcx = t190;

    // 0x1811cc778: mov r14, r13
    r14 = v22237;

    // 0x1811cc77b: shr r14, 0x20
    r14 = t191;

    // 0x1811cc77f: shr r14, cl
    r14 = t192;

    // 0x1811cc782: xor r14, r13
    r14 = t193;

    // 0x1811cc785: imul r14, rdx
    r14 = t194;

    // 0x1811cc789: mov r13d, esi
    r13 = t195;

    // 0x1811cc78c: and r13b, r8b
    r13 = t196;

    // 0x1811cc78f: and r13b, r12b
    r13 = t197;

    // 0x1811cc792: xor r14, rax
    r14 = t198;

    // 0x1811cc7a5: mov rcx, qword ptr [rbp - 0x80]
    rcx = v15374;

    // 0x1811cc7b0: mov rdi, qword ptr [rbp - 0x168]
    rdi = v19925;

    // 0x1811cc7c0: movsd xmm1, qword ptr [rbp - 0x60]
    zmm1 = 0xffffffffffffffff;

    // 0x1811cc7c5: movlhps xmm0, xmm1
    zmm0 = 0xffffffffffffffff7747b2c325ae87a6;

    // 0x1811cc7c8: sete r11b
    r11 = t199;

    // 0x1811cc7dd: xor rbx, r8
    rbx = t200;

    // 0x1811cc7e0: imul rbx, r8
    rbx = t201;

    // 0x1811cc7e4: mov rcx, rbx
    rcx = v22359;

    // 0x1811cc7e7: shr rcx, 0x3c
    rcx = t202;

    // 0x1811cc7eb: mov rdi, rbx
    rdi = v22359;

    // 0x1811cc7ee: shr rdi, 0x20
    rdi = t203;

    // 0x1811cc7f2: shr rdi, cl
    rdi = t204;

    // 0x1811cc7f5: mov rcx, rsi
    rcx = v22320;

    // 0x1811cc7f8: mov rdx, qword ptr [rbp - 0x100]
    rdx = v19940;

    // 0x1811cc803: mov rdx, qword ptr [rbp - 0x78]
    rdx = v20534;

    // 0x1811cc807: mov rsi, qword ptr [rbp - 0x138]
    rsi = v20497;

    // 0x1811cc812: xor rdi, rbx
    rdi = t205;

    // 0x1811cc815: imul rdi, r8
    rdi = t206;

    // 0x1811cc819: xor rdi, rax
    rdi = t207;

    // 0x1811cc823: mov rcx, rdi
    rcx = v22437;

    // 0x1811cc826: sub rcx, qword ptr [rbp - 0x120]
    rcx = v22455;

    // 0x1811cc82d: sub rcx, qword ptr [rbp - 0x128]
    rcx = v22457;

    // 0x1811cc834: sub rcx, r9
    rcx = v22465;

    // 0x1811cc837: sub rcx, r10
    rcx = v22473;

    // 0x1811cc844: add rax, rcx
    rax = t208;

    // 0x1811cc851: mov rbx, qword ptr [rbp - 0x150]
    rbx = v19443;

    // 0x1811cc858: mov rsi, rbx
    rsi = v22501;

    // 0x1811cc85b: xor rsi, rdx
    rsi = t209;

    // 0x1811cc85e: imul rsi, rdx
    rsi = t210;

    // 0x1811cc862: mov rcx, rsi
    rcx = v22512;

    // 0x1811cc865: shr rcx, 0x3c
    rcx = t211;

    // 0x1811cc869: mov r8, rsi
    r8 = v22512;

    // 0x1811cc86c: shr r8, 0x20
    r8 = t212;

    // 0x1811cc870: shr r8, cl
    r8 = t213;

    // 0x1811cc873: xor r8, rsi
    r8 = t214;

    // 0x1811cc876: imul r8, rdx
    r8 = t215;

    // 0x1811cc87a: xor r8, qword ptr [rbp - 0xb8]
    r8 = t216;

    // 0x1811cc881: add r10, r15
    r10 = v22070;

    // 0x1811cc88f: mov rdi, rcx
    rdi = v22569;

    // 0x1811cc892: add r10, rax
    r10 = v22576;

    // 0x1811cc895: sub r8, r10
    r8 = v22552;

    // 0x1811cc8a2: add rax, r8
    rax = t217;

    // 0x1811cc8a5: mov r14, qword ptr [rbp - 0x18]
    r14 = v19905;

    // 0x1811cc8b0: add r10, qword ptr [rbp - 0x1e8]
    r10 = v15142;

    // 0x1811cc8c4: add r10, rax
    r10 = v22631;

    // 0x1811cc8ce: mov rax, qword ptr [rbp - 0xa8]
    rax = v15155;

    // 0x1811cc8d5: mov r11, qword ptr [rbp - 0xd0]
    r11 = v20514;

    // 0x1811cc8dc: sub rax, r11
    rax = t218;

    // 0x1811cc8e9: add r9, rax
    r9 = t219;

    // 0x1811cc8f6: mov rdx, rbx
    rdx = v22501;

    // 0x1811cc8f9: xor rdx, rax
    rdx = t220;

    // 0x1811cc8fc: imul rdx, rax
    rdx = t221;

    // 0x1811cc900: mov rcx, rdx
    rcx = v22691;

    // 0x1811cc903: shr rcx, 0x3c
    rcx = t222;

    // 0x1811cc907: mov r8, rdx
    r8 = v22691;

    // 0x1811cc90a: shr r8, 0x20
    r8 = t223;

    // 0x1811cc90e: shr r8, cl
    r8 = t224;

    // 0x1811cc911: xor r8, rdx
    r8 = t225;

    // 0x1811cc91e: mov rdx, rbx
    rdx = v22501;

    // 0x1811cc921: xor rdx, rsi
    rdx = t226;

    // 0x1811cc924: imul rdx, rsi
    rdx = t227;

    // 0x1811cc928: mov rcx, rdx
    rcx = v22738;

    // 0x1811cc92b: mov r10, rdx
    r10 = v22738;

    // 0x1811cc92e: shr rcx, 0x3c
    rcx = t228;

    // 0x1811cc932: shr rdx, 0x20
    rdx = t229;

    // 0x1811cc936: shr rdx, cl
    rdx = t230;

    // 0x1811cc939: imul r8, rax
    r8 = t231;

    // 0x1811cc93d: xor rdx, r10
    rdx = t232;

    // 0x1811cc940: imul rdx, rsi
    rdx = t233;

    // 0x1811cc944: xor rdx, r8
    rdx = t234;

    // 0x1811cc961: mov r10, rdi
    r10 = v22580;

    // 0x1811cc964: or rax, rdi
    rax = v22802;

    // 0x1811cc96e: imul r9, rax
    r9 = v22672;

    // 0x1811cc97c: xor rax, rdx
    rax = t235;

    // 0x1811cc97f: mov rcx, r11
    rcx = v22660;

    // 0x1811cc982: add rcx, r9
    rcx = t236;

    // 0x1811cc985: sub rax, rcx
    rax = t237;

    // 0x1811cc992: add rcx, rax
    rcx = t238;

    // 0x1811cc999: mov rbx, qword ptr [rbp - 0x78]
    rbx = v20534;

    // 0x1811cc99d: add r9, rbx
    r9 = t239;

    // 0x1811cc9a0: add r9, rcx
    r9 = v22887;

    // 0x1811cc9b4: mov rsi, qword ptr [rbp - 0x50]
    rsi = v15181;

    // 0x1811cc9ca: mov r15, rsi
    r15 = v22916;

    // 0x1811cc9d3: mov r9, qword ptr [rbp - 0x118]
    r9 = v15333;

    // 0x1811cc9da: xor rax, r9
    rax = t240;

    // 0x1811cc9dd: shr rax, cl
    rax = t241;

    // 0x1811cc9e0: mov r8, qword ptr [rbp - 0x178]
    r8 = v15168;

    // 0x1811cc9e7: sub r8, rax
    r8 = t242;

    // 0x1811cca00: mov rsi, qword ptr [rbp - 0xc0]
    rsi = v21689;

    // 0x1811cca07: or rsi, qword ptr [rbp - 0x90]
    rsi = v21850;

    // 0x1811cca12: or rcx, rsi
    rcx = v23002;

    // 0x1811cca15: mov rsi, rcx
    rsi = v23029;

    // 0x1811cca18: imul rsi, r8
    rsi = v22972;

    // 0x1811cca1c: mov r11, qword ptr [rbp - 0x130]
    r11 = v19882;

    // 0x1811cca23: sub r11, rax
    r11 = t243;

    // 0x1811cca26: add rax, rsi
    rax = t244;

    // 0x1811cca29: sub r11, rsi
    r11 = t245;

    // 0x1811cca2c: sub r8, rsi
    r8 = t246;

    // 0x1811cca2f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v22088;

    // 0x1811cca37: add rax, r11
    rax = v23052;

    // 0x1811cca3a: mov rsi, r8
    rsi = v23068;

    // 0x1811cca3d: sub rsi, r11
    rsi = v23090;

    // 0x1811cca40: mov r8, r14
    r8 = v22610;

    // 0x1811cca47: or r8, r10
    r8 = v22820;

    // 0x1811cca51: mov r11, r10
    r11 = v22820;

    // 0x1811cca58: add rsi, rax
    rsi = v23082;

    // 0x1811cca96: mov eax, r9d
    rax = t247;

    // 0x1811cca99: xor rax, r8
    rax = t248;

    // 0x1811cca9c: and rax, rsi
    rax = t249;

    // 0x1811cca9f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v15308;

    // 0x1811ccaa6: sub r10, rax
    r10 = t250;

    // 0x1811ccaa9: imul rcx, r10
    rcx = v23213;

    // 0x1811ccaad: mov rsi, rbx
    rsi = v22885;

    // 0x1811ccab0: sub rsi, rax
    rsi = t251;

    // 0x1811ccab3: sub rsi, rcx
    rsi = t252;

    // 0x1811ccaba: mov r15, rdi
    r15 = v23076;

    // 0x1811ccabd: add rsi, rcx
    rsi = v23221;

    // 0x1811ccac0: add rax, rsi
    rax = t253;

    // 0x1811ccac3: sub r10, rsi
    r10 = t254;

    // 0x1811ccaca: mov r13, r11
    r13 = v23131;

    // 0x1811ccad4: add r10, rax
    r10 = v23257;

    // 0x1811ccae1: xor rax, rdx
    rax = t255;

    // 0x1811ccaee: add rcx, rax
    rcx = t256;

    // 0x1811ccaf1: mov rax, qword ptr [rbp - 0x20]
    rax = v15359;

    // 0x1811ccafe: lea r12d, [rcx + rax]
    r12 = t257;

    // 0x1811ccb02: and r12d, esi
    r12 = t258;

    // 0x1811ccb05: mov r8, rax
    r8 = v23317;

    // 0x1811ccb08: mov r11, rax
    r11 = v23317;

    // 0x1811ccb1a: mov rsi, rcx
    rsi = v23309;

    // 0x1811ccb1d: shr rsi, 0x19
    rsi = t259;

    // 0x1811ccb26: seta al
    rax = t260;

    // 0x1811ccb29: add esi, eax
    rsi = t261;

    // 0x1811ccb2b: add r8d, esi
    r8 = t262;

    // 0x1811ccb2e: mov ebx, r8d
    rbx = t262;

    // 0x1811ccb31: shl r8, 0x19
    r8 = t263;

    // 0x1811ccb35: or r12, r8
    r12 = t264;

    // 0x1811ccb3c: shr rcx, 0x32
    rcx = t265;

    // 0x1811ccb40: add ecx, r11d
    rcx = t266;

    // 0x1811ccb43: and ebx, r9d
    rbx = t267;

    // 0x1811ccb4b: seta r8b
    r8 = t268;

    // 0x1811ccb57: sete dil
    rdi = t269;

    // 0x1811ccb5b: and edi, eax
    rdi = t270;

    // 0x1811ccb5d: or edi, r8d
    rdi = t271;

    // 0x1811ccb60: add edi, ecx
    rdi = t272;

    // 0x1811ccb62: shl rdi, 0x32
    rdi = t273;

    // 0x1811ccb70: and r12, rax
    r12 = t274;

    // 0x1811ccb73: sub r12, r10
    r12 = t275;

    // 0x1811ccb76: add r12, rdi
    r12 = t276;

    // 0x1811ccb7d: add r12, r10
    r12 = v23290;

    // 0x1811ccb87: mov rax, qword ptr [rbp - 0x98]
    rax = v21387;

    // 0x1811ccb8e: mov rcx, qword ptr [rbp - 0x38]
    rcx = v16015;

    // 0x1811ccb96: mov rsi, qword ptr [rbp - 0x70]
    rsi = v15387;

    // 0x1811ccb9a: sub rsi, rax
    rsi = v23575;

    // 0x1811ccba7: add rsi, rdi
    rsi = v23585;

    // 0x1811ccbaf: add rsi, rax
    rsi = v23571;

    // 0x1811ccbb2: sub rcx, rsi
    rcx = v23569;

    // 0x1811ccbb5: mov rax, rcx
    rax = v23607;

    // 0x1811ccbbd: add rsi, rax
    rsi = v23617;

    // 0x1811ccbc0: mov rdi, qword ptr [rbp - 0x140]
    rdi = v20114;

    // 0x1811ccbc7: sub rdi, rsi
    rdi = v23629;

    // 0x1811ccbd7: sub rcx, rax
    rcx = v23607;

    // 0x1811ccbe4: xor rax, rdx
    rax = t277;

    // 0x1811ccbf1: add rdi, rax
    rdi = t278;

    // 0x1811ccbf4: mov ebx, edi
    rbx = t279;

    // 0x1811ccbf6: mov rax, qword ptr [rbp - 0x118]
    rax = v15333;

    // 0x1811ccbfd: and ebx, eax
    rbx = t280;

    // 0x1811ccbff: add ebx, ebx
    rbx = t281;

    // 0x1811ccc01: lea edx, [rdi + rax]
    rdx = t282;

    // 0x1811ccc04: mov r8, rax
    r8 = v23679;

    // 0x1811ccc07: mov eax, edx
    rax = t282;

    // 0x1811ccc09: sub edx, ebx
    rdx = t283;

    // 0x1811ccc0b: mov r9, r8
    r9 = v23701;

    // 0x1811ccc0e: mov r10, r8
    r10 = v23701;

    // 0x1811ccc11: shr r9, 0x18
    r9 = t284;

    // 0x1811ccc15: mov r8, rdi
    r8 = v23668;

    // 0x1811ccc18: shr r8, 0x18
    r8 = t285;

    // 0x1811ccc1c: and r9d, r8d
    r9 = t286;

    // 0x1811ccc1f: imul r12, r15
    r12 = 0x0;

    // 0x1811ccc23: sub rcx, r12
    rcx = v23649;

    // 0x1811ccc2e: mov ebx, edi
    rbx = t287;

    // 0x1811ccc35: and ebx, ecx
    rbx = t288;

    // 0x1811ccc37: and eax, ecx
    rax = t289;

    // 0x1811ccc39: and edx, ecx
    rdx = t290;

    // 0x1811ccc41: mov r11, r10
    r11 = v23716;

    // 0x1811ccc44: mov rcx, r10
    rcx = v23716;

    // 0x1811ccc47: shr r11, 0x19
    r11 = t291;

    // 0x1811ccc4b: mov r10, rdi
    r10 = v23668;

    // 0x1811ccc4e: shr r10, 0x19
    r10 = t292;

    // 0x1811ccc52: mov r8d, r10d
    r8 = t293;

    // 0x1811ccc55: and r8d, r15d
    r8 = t294;

    // 0x1811ccc58: add r10d, r11d
    r10 = t295;

    // 0x1811ccc60: seta r14b
    r14 = t296;

    // 0x1811ccc68: seta bl
    rbx = t297;

    // 0x1811ccc6b: add r10d, r14d
    r10 = t298;

    // 0x1811ccc6e: mov r13d, r10d
    r13 = t298;

    // 0x1811ccc71: and r13d, r15d
    r13 = t299;

    // 0x1811ccc74: sub r10d, r9d
    r10 = t300;

    // 0x1811ccc77: sub r10d, ebx
    r10 = t301;

    // 0x1811ccc7a: and r15d, r10d
    r15 = t302;

    // 0x1811ccc7d: shl r10, 0x19
    r10 = t303;

    // 0x1811ccc81: or rdx, r10
    rdx = t304;

    // 0x1811ccc84: mov rax, rcx
    rax = v23802;

    // 0x1811ccc87: shr rcx, 0x31
    rcx = t305;

    // 0x1811ccc8b: mov r10, rdi
    r10 = v23668;

    // 0x1811ccc8e: shr rdi, 0x31
    rdi = t306;

    // 0x1811ccc92: and ecx, edi
    rcx = t307;

    // 0x1811ccc94: mov rdi, rax
    rdi = v23933;

    // 0x1811ccc97: shr rdi, 0x32
    rdi = t308;

    // 0x1811ccc9b: shr r10, 0x32
    r10 = t309;

    // 0x1811ccca4: seta al
    rax = t310;

    // 0x1811ccca7: add r11d, r14d
    r11 = t311;

    // 0x1811cccb4: sete r8b
    r8 = t312;

    // 0x1811cccb8: and r8d, r14d
    r8 = t313;

    // 0x1811cccbb: or r8d, eax
    r8 = t314;

    // 0x1811cccc3: seta al
    rax = t315;

    // 0x1811cccc6: add r9d, ebx
    r9 = t316;

    // 0x1811cccc9: neg r9d
    r9 = t317;

    // 0x1811cccd6: sete r11b
    r11 = t318;

    // 0x1811cccda: and r11d, ebx
    r11 = t319;

    // 0x1811cccdd: or r11d, eax
    r11 = t320;

    // 0x1803f51d9: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3f;
    *(uint8_t*)0x7fff001fee39 = 0x51;
    *(uint64_t*)0x7fff001fee38 = 0x1803f51de;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t321;
    *(uint8_t*)0x7fff001fee4e = t322;
    *(uint8_t*)0x7fff001fee4d = t323;
    *(uint8_t*)0x7fff001fee4c = t324;
    *(uint8_t*)0x7fff001fee4b = t325;
    *(uint8_t*)0x7fff001fee4a = t326;
    *(uint8_t*)0x7fff001fee49 = t327;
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
    *(uint8_t*)0x7fff001fee7f = t328;
    *(uint8_t*)0x7fff001fee7e = t329;
    *(uint8_t*)0x7fff001fee7d = t330;
    *(uint8_t*)0x7fff001fee7c = t331;
    *(uint8_t*)0x7fff001fee7b = t332;
    *(uint8_t*)0x7fff001fee7a = t333;
    *(uint8_t*)0x7fff001fee79 = t334;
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
    *(uint8_t*)0x7fff001fee27 = t335;
    *(uint8_t*)0x7fff001fee26 = t336;
    *(uint8_t*)0x7fff001fee25 = t337;
    *(uint8_t*)0x7fff001fee24 = t338;
    *(uint8_t*)0x7fff001fee23 = t339;
    *(uint8_t*)0x7fff001fee22 = t340;
    *(uint8_t*)0x7fff001fee21 = t341;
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
    *(uint8_t*)0x7fff001feebf = t342;
    *(uint8_t*)0x7fff001feebe = t343;
    *(uint8_t*)0x7fff001feebd = t344;
    *(uint8_t*)0x7fff001feebc = t345;
    *(uint8_t*)0x7fff001feebb = t346;
    *(uint8_t*)0x7fff001feeba = t347;
    *(uint8_t*)0x7fff001feeb9 = t348;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t349;
    *(uint8_t*)0x7fff001feec6 = t350;
    *(uint8_t*)0x7fff001feec5 = t351;
    *(uint8_t*)0x7fff001feec4 = t352;
    *(uint8_t*)0x7fff001feec3 = t353;
    *(uint8_t*)0x7fff001feec2 = t354;
    *(uint8_t*)0x7fff001feec1 = t355;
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
    *(uint8_t*)0x7fff001feee7 = t356;
    *(uint8_t*)0x7fff001feee6 = t357;
    *(uint8_t*)0x7fff001feee5 = t358;
    *(uint8_t*)0x7fff001feee4 = t359;
    *(uint8_t*)0x7fff001feee3 = t360;
    *(uint8_t*)0x7fff001feee2 = t361;
    *(uint8_t*)0x7fff001feee1 = t362;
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
    *(uint8_t*)0x7fff001feeff = t363;
    *(uint8_t*)0x7fff001feefe = t364;
    *(uint8_t*)0x7fff001feefd = t365;
    *(uint8_t*)0x7fff001feefc = t366;
    *(uint8_t*)0x7fff001feefb = t367;
    *(uint8_t*)0x7fff001feefa = t368;
    *(uint8_t*)0x7fff001feef9 = t369;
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
    *(uint8_t*)0x7fff001fef0f = t370;
    *(uint8_t*)0x7fff001fef0e = t371;
    *(uint8_t*)0x7fff001fef0d = t372;
    *(uint8_t*)0x7fff001fef0c = t373;
    *(uint8_t*)0x7fff001fef0b = t374;
    *(uint8_t*)0x7fff001fef0a = t375;
    *(uint8_t*)0x7fff001fef09 = t376;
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
    *(uint8_t*)0x7fff001fef37 = t377;
    *(uint8_t*)0x7fff001fef36 = t378;
    *(uint8_t*)0x7fff001fef35 = t379;
    *(uint8_t*)0x7fff001fef34 = t380;
    *(uint8_t*)0x7fff001fef33 = t381;
    *(uint8_t*)0x7fff001fef32 = t382;
    *(uint8_t*)0x7fff001fef31 = t383;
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
    *(uint8_t*)0x7fff001fef67 = t384;
    *(uint8_t*)0x7fff001fef66 = t385;
    *(uint8_t*)0x7fff001fef65 = t386;
    *(uint8_t*)0x7fff001fef64 = t387;
    *(uint8_t*)0x7fff001fef63 = t388;
    *(uint8_t*)0x7fff001fef62 = t389;
    *(uint8_t*)0x7fff001fef61 = t390;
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
    *(uint8_t*)0x7fff001fef7f = t391;
    *(uint8_t*)0x7fff001fef7e = t392;
    *(uint8_t*)0x7fff001fef7d = t393;
    *(uint8_t*)0x7fff001fef7c = t394;
    *(uint8_t*)0x7fff001fef7b = t395;
    *(uint8_t*)0x7fff001fef7a = t396;
    *(uint8_t*)0x7fff001fef79 = t397;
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
    *(uint8_t*)0x7fff001fefbf = t398;
    *(uint8_t*)0x7fff001fefbe = t399;
    *(uint8_t*)0x7fff001fefbd = t400;
    *(uint8_t*)0x7fff001fefbc = t401;
    *(uint8_t*)0x7fff001fefbb = t402;
    *(uint8_t*)0x7fff001fefba = t403;
    *(uint8_t*)0x7fff001fefb9 = t404;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803f51e8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x181365933: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x181365944: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1811cb16a: push rbp
    *(uint8_t*)0x7fff001fee37 = t398;
    *(uint8_t*)0x7fff001fee36 = t399;
    *(uint8_t*)0x7fff001fee35 = t400;
    *(uint8_t*)0x7fff001fee34 = t401;
    *(uint8_t*)0x7fff001fee33 = t402;
    *(uint8_t*)0x7fff001fee32 = t403;
    *(uint8_t*)0x7fff001fee31 = t404;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1811cb179: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v2792;

    // 0x1811cb185: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t405;
    *(uint8_t*)0x7fff001fed8e = t406;
    *(uint8_t*)0x7fff001fed8d = t407;
    *(uint8_t*)0x7fff001fed8c = t408;
    *(uint8_t*)0x7fff001fed8b = t409;
    *(uint8_t*)0x7fff001fed8a = t410;
    *(uint8_t*)0x7fff001fed89 = t411;
    *(uint64_t*)0x7fff001fed88 = v2805;

    // 0x1811cb191: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t412;
    *(uint8_t*)0x7fff001fecbe = t413;
    *(uint8_t*)0x7fff001fecbd = t414;
    *(uint8_t*)0x7fff001fecbc = t415;
    *(uint8_t*)0x7fff001fecbb = t416;
    *(uint8_t*)0x7fff001fecba = t417;
    *(uint8_t*)0x7fff001fecb9 = t418;
    *(uint64_t*)0x7fff001fecb8 = v2818;

    // 0x1811cb1aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf1ca11d0d97cd19;

    // 0x1811cb1be: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc7ff50544531bff;

    // 0x1811cb1d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xcc7ff50544531c00;

    // 0x1811cb1da: mov qword ptr [rbp - 0x170], rdx
    *(uint64_t*)0x7fff001fecc0 = v2878;

    // 0x1811cb1ed: cmp r14, rax
    *(bytes<0>*)<sym> = 0xf1ca11d0d97cd1a;

    // 0x1811cb1fb: mov qword ptr [rbp - 0x268], rax
    *(uint64_t*)0x7fff001febc8 = v2912;

    // 0x1811cb231: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t419;
    *(uint8_t*)0x7fff001fed3e = t420;
    *(uint8_t*)0x7fff001fed3d = t421;
    *(uint8_t*)0x7fff001fed3c = t422;
    *(uint8_t*)0x7fff001fed3b = t423;
    *(uint8_t*)0x7fff001fed3a = t424;
    *(uint8_t*)0x7fff001fed39 = t425;
    *(uint64_t*)0x7fff001fed38 = v2958;

    // 0x1811cb247: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t426;
    *(uint8_t*)0x7fff001fed1e = t427;
    *(uint8_t*)0x7fff001fed1d = t428;
    *(uint8_t*)0x7fff001fed1c = t429;
    *(uint8_t*)0x7fff001fed1b = t430;
    *(uint8_t*)0x7fff001fed1a = t431;
    *(uint8_t*)0x7fff001fed19 = t432;
    *(uint64_t*)0x7fff001fed18 = v2983;

    // 0x1811cb256: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t433;
    *(uint8_t*)0x7fff001fecb6 = t434;
    *(uint8_t*)0x7fff001fecb5 = t435;
    *(uint8_t*)0x7fff001fecb4 = t436;
    *(uint8_t*)0x7fff001fecb3 = t437;
    *(uint8_t*)0x7fff001fecb2 = t438;
    *(uint8_t*)0x7fff001fecb1 = t439;
    *(uint64_t*)0x7fff001fecb0 = v2996;

    // 0x1811cb26d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t440;
    *(uint8_t*)0x7fff001fecae = t441;
    *(uint8_t*)0x7fff001fecad = t442;
    *(uint8_t*)0x7fff001fecac = t443;
    *(uint8_t*)0x7fff001fecab = t444;
    *(uint8_t*)0x7fff001fecaa = t445;
    *(uint8_t*)0x7fff001feca9 = t446;
    *(uint64_t*)0x7fff001feca8 = v3011;

    // 0x1811cb27c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3024;

    // 0x1811cb288: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3037;

    // 0x1811cb294: mov qword ptr [rbp - 0x258], rax
    *(uint64_t*)0x7fff001febd8 = v3050;

    // 0x1811cb2a3: mov qword ptr [rbp - 0x250], rax
    *(uint64_t*)0x7fff001febe0 = v3063;

    // 0x1811cb2b2: mov qword ptr [rbp - 0x260], rax
    *(uint64_t*)0x7fff001febd0 = v3076;

    // 0x1811cb32a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v3173;

    // 0x1811cb355: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v3225;

    // 0x1811cb383: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v3277;

    // 0x1811cb3b1: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v3329;

    // 0x1811cb3ee: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v3397;

    // 0x1811cb40c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3427;

    // 0x1811cb41d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v3357;

    // 0x1811cb438: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v3009;

    // 0x1811cb442: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v3509;

    // 0x1811cb453: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v2831;

    // 0x1811cb471: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v2910;

    // 0x1811cb47b: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v3593;

    // 0x1811cb48b: mov qword ptr [rbp - 0xe8], r8
    *(uint64_t*)0x7fff001fed48 = v3138;

    // 0x1811cb4b1: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t447;
    *(uint8_t*)0x7fff001fedfe = t448;
    *(uint8_t*)0x7fff001fedfd = t449;
    *(uint8_t*)0x7fff001fedfc = t450;
    *(uint8_t*)0x7fff001fedfb = t451;
    *(uint8_t*)0x7fff001fedfa = t452;
    *(uint8_t*)0x7fff001fedf9 = t453;
    *(uint64_t*)0x7fff001fedf8 = v3665;

    // 0x1811cb4b9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v3684;

    // 0x1811cb4cf: mov qword ptr [rbp - 0x1e0], r12
    *(uint64_t*)0x7fff001fec50 = v2673;

    // 0x1811cb4de: mov qword ptr [rbp - 0xe0], rdx
    *(uint64_t*)0x7fff001fed50 = v3634;

    // 0x1811cb4fc: mov qword ptr [rbp - 0x248], rdi
    *(uint64_t*)0x7fff001febe8 = v3655;

    // 0x1811cb549: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb560: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb569: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb57c: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v3985;

    // 0x1811cb597: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb5f5: mov qword ptr [rbp - 0x1d0], r15
    *(uint64_t*)0x7fff001fec60 = v4151;

    // 0x1811cb603: mov qword ptr [rbp - 0x1d8], r11
    *(uint64_t*)0x7fff001fec58 = v4171;

    // 0x1811cb610: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb61a: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb630: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb637: test dword ptr [rbp - 0x108], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb64b: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb675: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4292;

    // 0x1811cb68d: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v4309;

    // 0x1811cb6a8: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4326;

    // 0x1811cb6bc: mov qword ptr [r13 + r15], rax
    *(uint64_t*)0x7fff001fec70 = v4343;

    // 0x1811cb6c5: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb6df: cmp word ptr [rbp - 0xb8], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb748: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v4558;

    // 0x1811cb785: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4607;

    // 0x1811cb7e8: cmp di, dx
    *(bytes<0>*)<sym> = 0xce1e;

    // 0x1811cb7f1: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb814: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xefda;

    // 0x1811cb831: cmp si, ax
    *(bytes<0>*)<sym> = 0xfc7c;

    // 0x1811cb855: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v4615;

    // 0x1811cb878: mov qword ptr [rbp - 0x110], rdi
    *(uint64_t*)0x7fff001fed20 = v5000;

    // 0x1811cb883: mov qword ptr [rbp - 0xf0], r12
    *(uint64_t*)0x7fff001fed40 = v5018;

    // 0x1811cb8ae: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xdda3;

    // 0x1811cb8b9: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x225d;

    // 0x1811cb8d0: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8dc: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8fe: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0xffc7;

    // 0x1811cb924: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x3fc7;

    // 0x1811cb938: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0xf93f;

    // 0x1811cb9aa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5402;

    // 0x1811cba2d: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba45: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba4f: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v5647;

    // 0x1811cba59: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba73: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5710;

    // 0x1811cba91: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbad5: mov qword ptr [rbp - 0x240], rax
    *(uint64_t*)0x7fff001febf0 = v5865;

    // 0x1811cbaed: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbaf8: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb09: cmp word ptr [rbp - 0x58], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb15: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb31: test dword ptr [rbp - 0x60], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb49: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb6b: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb77: cmp word ptr [rbp - 0x90], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc22: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc2b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc64: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v6451;

    // 0x1811cbc6b: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc79: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc83: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc8f: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbcc4: mov dword ptr [rcx + rax], edx
    *(uint32_t*)0x7fff001fec70 = 0xf52a0684;

    // 0x1811cbce7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v6620;

    // 0x1811cbd2c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v6706;

    // 0x1811cbd76: mov qword ptr [rbp - 0x1c8], rsi
    *(uint64_t*)0x7fff001fec68 = v6759;

    // 0x1811cbd8b: cmp r8d, eax
    *(bytes<0>*)<sym> = 0xd5f97c;

    // 0x1811cbd95: test r8d, r8d
    *(bytes<0>*)<sym> = 0xd5f97c;

    // 0x1811cbdcc: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x1629805;

    // 0x1811cbdd6: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = 0x9d67fb;

    // 0x1811cbded: test r10d, r10d
    *(bytes<0>*)<sym> = 0x1629805;

    // 0x1811cbe85: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbe9f: mov qword ptr [rbp - 0x150], rax
    *(uint64_t*)0x7fff001fece0 = v7073;

    // 0x1811cbec8: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v7189;

    // 0x1811cbedc: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbee6: mov qword ptr [rbp - 0x238], r8
    *(uint64_t*)0x7fff001febf8 = v7314;

    // 0x1811cbf2b: cmp r14, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbf96: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v7508;

    // 0x1811cbfb5: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v7551;

    // 0x1811cbfc0: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v7566;

    // 0x1811cbfd7: mov qword ptr [rbp - 0x230], rdi
    *(uint64_t*)0x7fff001fec00 = v7585;

    // 0x1811cbfed: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v7612;

    // 0x1811cbff5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v7631;

    // 0x1811cc056: mov qword ptr [rbp - 0x140], rax
    *(uint64_t*)0x7fff001fecf0 = v7740;

    // 0x1811cc074: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v7531;

    // 0x1811cc154: mov qword ptr [rbp - 0x160], rcx
    *(uint64_t*)0x7fff001fecd0 = v8019;

    // 0x1811cc19d: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v8101;

    // 0x1811cc1af: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v8123;

    // 0x1811cc1c3: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v8140;

    // 0x1811cc1d7: mov qword ptr [rbp - 0x78], rdi
    *(uint64_t*)0x7fff001fedb8 = v8160;

    // 0x1811cc1df: mov qword ptr [rbp - 0x200], r13
    *(uint64_t*)0x7fff001fec30 = v8179;

    // 0x1811cc1f9: mov qword ptr [rbp - 0x220], rsi
    *(uint64_t*)0x7fff001fec10 = v8215;

    // 0x1811cc262: mov qword ptr [rbp - 0x148], rcx
    *(uint64_t*)0x7fff001fece8 = v8330;

    // 0x1811cc2dc: mov qword ptr [rbp - 0x218], rsi
    *(uint64_t*)0x7fff001fec18 = v8482;

    // 0x1811cc33e: mov qword ptr [rbp - 0x210], rcx
    *(uint64_t*)0x7fff001fec20 = v8591;

    // 0x1811cc41f: mov qword ptr [rbp - 0x228], rsi
    *(uint64_t*)0x7fff001fec08 = v8850;

    // 0x1811cc478: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf84453028ad82a4c;

    // 0x1811cc4ab: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v9013;

    // 0x1811cc4bf: mov qword ptr [rbp - 0x208], r14
    *(uint64_t*)0x7fff001fec28 = v9042;

    // 0x1811cc4d3: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v9070;

    // 0x1811cc5a5: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v9315;

    // 0x1811cc5f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaab1b5b11feaafaf;

    // 0x1811cc62f: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v9476;

    // 0x1811cc640: mov qword ptr [rbp - 0x120], rsi
    *(uint64_t*)0x7fff001fed10 = v9102;

    // 0x1811cc64d: mov qword ptr [rbp - 0x128], rbx
    *(uint64_t*)0x7fff001fed08 = v9333;

    // 0x1811cc6ee: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v9714;

    // 0x1811cc705: cmp r8, rcx
    *(bytes<0>*)<sym> = 0x9eaace3ca307f120;

    // 0x1811cc70c: mov qword ptr [rbp - 0x1f8], rsi
    *(uint64_t*)0x7fff001fec38 = v9755;

    // 0x1811cc74f: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xa72e90f4cd32dd6b;

    // 0x1811cc7a2: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xf076ed381cfbb7bb;

    // 0x1811cc7b7: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001fec70 = v9943;

    // 0x1811cc80e: mov qword ptr [rsi + rcx], rdx
    *(uint64_t*)0x7fff001fec70 = v10036;

    // 0x1811cc81c: mov qword ptr [rbp - 0x168], rdi
    *(uint64_t*)0x7fff001fecc8 = v10062;

    // 0x1811cc8c7: mov qword ptr [rbp - 0xb8], r10
    *(uint64_t*)0x7fff001fed78 = v10264;

    // 0x1811cc95a: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v10427;

    // 0x1811cc967: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v10447;

    // 0x1811cc9a3: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t454;
    *(uint8_t*)0x7fff001fece6 = t455;
    *(uint8_t*)0x7fff001fece5 = t456;
    *(uint8_t*)0x7fff001fece4 = t457;
    *(uint8_t*)0x7fff001fece3 = t458;
    *(uint8_t*)0x7fff001fece2 = t459;
    *(uint8_t*)0x7fff001fece1 = t460;
    *(uint64_t*)0x7fff001fece0 = v10520;

    // 0x1811cc9f6: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v10614;

    // 0x1811cca0e: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v10636;

    // 0x1811cca43: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v10235;

    // 0x1811cca4a: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v10738;

    // 0x1811cca5b: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t461;
    *(uint8_t*)0x7fff001fecbe = t462;
    *(uint8_t*)0x7fff001fecbd = t463;
    *(uint8_t*)0x7fff001fecbc = t464;
    *(uint8_t*)0x7fff001fecbb = t465;
    *(uint8_t*)0x7fff001fecba = t466;
    *(uint8_t*)0x7fff001fecb9 = t467;
    *(uint64_t*)0x7fff001fecb8 = v10762;

    // 0x1811cca96: mov eax, r9d
    *(bytes<0>*)<sym> = t468;

    // 0x1811ccacd: mov qword ptr [rbp - 0x100], r11
    *(uint64_t*)0x7fff001fed30 = v10756;

    // 0x1811ccb23: cmp ebx, r12d
    *(bytes<0>*)<sym> = 0xffffff70;

    // 0x1811ccb49: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccb51: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccb80: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t469;
    *(uint8_t*)0x7fff001fed06 = t470;
    *(uint8_t*)0x7fff001fed05 = t471;
    *(uint8_t*)0x7fff001fed04 = t472;
    *(uint8_t*)0x7fff001fed03 = t473;
    *(uint8_t*)0x7fff001fed02 = t474;
    *(uint8_t*)0x7fff001fed01 = t475;
    *(uint64_t*)0x7fff001fed00 = v11164;

    // 0x1811ccbfd: and ebx, eax
    *(bytes<0>*)<sym> = t476;

    // 0x1811ccbff: add ebx, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1811ccc01: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t478;

    // 0x1811ccc09: sub edx, ebx
    *(bytes<0>*)<sym> = t479;

    // 0x1811ccc1c: and r9d, r8d
    *(bytes<0>*)<sym> = t480;

    // 0x1811ccc2a: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v11369;

    // 0x1811ccc37: and eax, ecx
    *(bytes<0>*)<sym> = t481;

    // 0x1811ccc39: and edx, ecx
    *(bytes<0>*)<sym> = t482;

    // 0x1811ccc58: add r10d, r11d
    *(bytes<0>*)<sym> = t483;

    // 0x1811ccc5e: cmp ebx, eax
    *(bytes<0>*)<sym> = t484;

    // 0x1811ccc66: cmp edx, eax
    *(bytes<0>*)<sym> = t485;

    // 0x1811ccc6b: add r10d, r14d
    *(bytes<0>*)<sym> = t486;

    // 0x1811ccc71: and r13d, r15d
    *(bytes<0>*)<sym> = t487;

    // 0x1811ccc74: sub r10d, r9d
    *(bytes<0>*)<sym> = t488;

    // 0x1811ccc77: sub r10d, ebx
    *(bytes<0>*)<sym> = t489;

    // 0x1811ccc7a: and r15d, r10d
    *(bytes<0>*)<sym> = t490;

    // 0x1811ccc92: and ecx, edi
    *(bytes<0>*)<sym> = t491;

    // 0x1811ccca1: cmp r8d, r13d
    *(bytes<0>*)<sym> = t492;

    // 0x1811ccca7: add r11d, r14d
    *(bytes<0>*)<sym> = t493;

    // 0x1811cccad: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t494;

    // 0x1811cccb8: and r8d, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1811cccbb: or r8d, eax
    *(bytes<0>*)<sym> = t496;

    // 0x1811cccc0: cmp r15d, r13d
    *(bytes<0>*)<sym> = t497;

    // 0x1811cccc6: add r9d, ebx
    *(bytes<0>*)<sym> = t498;

    // 0x1811cccc9: neg r9d
    *(bytes<0>*)<sym> = t499;

    // 0x1811ccccf: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t500;

    // 0x1811cccda: and r11d, ebx
    *(bytes<0>*)<sym> = t501;

    // 0x1811cccdd: or r11d, eax
    *(bytes<0>*)<sym> = t502;

    // 0x1811ccce0: add r11d, ecx
    *(bytes<0>*)<sym> = t503;

    // 0x1811ccce3: add r10d, edi
    *(bytes<0>*)<sym> = t504;

    // 0x1811ccce6: add r10d, r8d
    *(bytes<0>*)<sym> = t505;

    // 0x1811ccce9: sub r10d, r11d
    *(bytes<0>*)<sym> = t506;

    // 0x1811ccd2f: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t507;
    *(uint8_t*)0x7fff001fecf6 = t508;
    *(uint8_t*)0x7fff001fecf5 = t509;
    *(uint8_t*)0x7fff001fecf4 = t510;
    *(uint8_t*)0x7fff001fecf3 = t511;
    *(uint8_t*)0x7fff001fecf2 = t512;
    *(uint8_t*)0x7fff001fecf1 = t513;
    *(uint64_t*)0x7fff001fecf0 = v11821;

    // 0x1811ccd84: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t514;
    *(uint8_t*)0x7fff001fecb6 = t515;
    *(uint8_t*)0x7fff001fecb5 = t516;
    *(uint8_t*)0x7fff001fecb4 = t517;
    *(uint8_t*)0x7fff001fecb3 = t518;
    *(uint8_t*)0x7fff001fecb2 = t519;
    *(uint8_t*)0x7fff001fecb1 = t520;
    *(uint64_t*)0x7fff001fecb0 = v11905;

    // 0x1811ccd8e: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = t521;
    *(uint8_t*)0x7fff001fecae = t522;
    *(uint8_t*)0x7fff001fecad = t523;
    *(uint8_t*)0x7fff001fecac = t524;
    *(uint8_t*)0x7fff001fecab = t525;
    *(uint8_t*)0x7fff001fecaa = t526;
    *(uint8_t*)0x7fff001feca9 = t527;
    *(uint64_t*)0x7fff001feca8 = v11924;

    // 0x1811ccde0: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v12012;

    // 0x1811cce03: mov dword ptr [rbp - 0x88], esi
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1811cce34: mov dword ptr [rbp - 0x80], r8d
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x1811cce4f: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v12163;

    // 0x1811ccec9: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v12379;

    // 0x1811cced7: mov dword ptr [rbp - 0x198], ecx
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint8_t*)0x7fff001fec98 = 0x0;
    *(uint32_t*)0x7fff001fec98 = 0x0;

    // 0x1811ccee8: mov dword ptr [rbp - 0x160], ecx
    *(uint32_t*)0x7fff001fecd0 = 0x0;

    // 0x1811ccefa: mov dword ptr [rbp - 0x120], r14d
    *(uint32_t*)0x7fff001fed10 = 0x0;

    // 0x1811ccf0e: mov qword ptr [rbp - 0x1f0], r13
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v12471;

    // 0x1811ccf23: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v12500;

    // 0x1811ccf2d: mov qword ptr [rbp - 0xb0], r15
    *(uint64_t*)0x7fff001fed80 = v12530;

    // 0x1811ccf37: mov dword ptr [rbp - 0x194], r10d
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint32_t*)0x7fff001fec9c = 0x0;

    // 0x1811ccf41: mov qword ptr [rbp - 0xf8], r9
    *(uint64_t*)0x7fff001fed38 = v12562;

    // 0x1811ccf4a: mov dword ptr [rbp - 0xd0], esi
    *(uint32_t*)0x7fff001fed60 = 0x9771e2;

    // 0x1811ccf50: and dword ptr [rbp - 0x50], ebx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1811ccf55: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v12606;

    // 0x1811ccf5c: mov dword ptr [rbp - 0x148], r8d
    *(uint32_t*)0x7fff001fece8 = 0x9771e2;

    // 0x1811ccf65: mov dword ptr [rbp - 0x158], edx
    *(uint32_t*)0x7fff001fecd8 = 0x5ef573f;

    // 0x1811ccf6e: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v12652;

    // 0x1811ccf77: cmp ecx, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccf7e: mov dword ptr [rbp - 0x19c], esi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint32_t*)0x7fff001fec94 = 0x0;

    // 0x1811ccf8e: mov qword ptr [rbp - 0xe0], rdi
    *(uint64_t*)0x7fff001fed50 = v12703;

    // 0x1811ccf97: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v12721;

    // 0x1811ccfa4: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccfac: mov dword ptr [rbp - 0xa8], eax
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x1811ccfb5: cmp r15d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811ccfce: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v12788;

    // 0x1811cd013: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd019: mov dword ptr [rbp - 0xf0], eax
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x1811cd024: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd049: mov dword ptr [rbp - 0x190], r11d
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint8_t*)0x7fff001feca0 = 0x0;
    *(uint32_t*)0x7fff001feca0 = 0x0;

    // 0x1811cd05f: cmp dword ptr [rbp - 0x198], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd074: cmp dword ptr [rbp - 0xb0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd092: mov dword ptr [rbp - 0x18c], r13d
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint32_t*)0x7fff001feca4 = 0x0;

    // 0x1811cd0b0: mov dword ptr [rbp - 0x78], r14d
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x1811cd0bd: cmp dword ptr [rbp - 0x120], edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd0cb: mov dword ptr [rbp - 0x38], edx
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1811cd0d2: cmp dword ptr [rbp - 0xf8], r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd137: mov qword ptr [rbp - 0xe8], rdx
    *(uint64_t*)0x7fff001fed48 = v13329;

    // 0x1811cd14d: cmp r13d, r8d
    *(bytes<0>*)<sym> = 0x9771e2;

    // 0x1811cd155: cmp r8d, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd1c3: cmp r13d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd22b: cmp esi, edx
    *(bytes<0>*)<sym> = 0x557e55d;

    // 0x1811cd237: cmp esi, edx
    *(bytes<0>*)<sym> = 0x2ec280;

    // 0x1811cd29d: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v13844;

    // 0x1811cd35d: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v14080;

    // 0x1811cd365: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14099;

    // 0x1811cd37e: mov qword ptr [rcx + rsi], r8
    *(uint8_t*)0x7fff001fec77 = t528;
    *(uint8_t*)0x7fff001fec76 = t529;
    *(uint8_t*)0x7fff001fec75 = t530;
    *(uint8_t*)0x7fff001fec74 = t531;
    *(uint8_t*)0x7fff001fec73 = t532;
    *(uint8_t*)0x7fff001fec72 = t533;
    *(uint8_t*)0x7fff001fec71 = t534;
    *(uint64_t*)0x7fff001fec70 = v14122;

    // 0x1811cd3d6: cmp dword ptr [rbp - 0x160], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd3e4: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd3fe: cmp r10d, r11d
    *(bytes<0>*)<sym> = 0xe02b3a;

    // 0x1811cd40e: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd425: cmp dword ptr [rbp - 0x1d0], eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd447: mov qword ptr [r10 + r13], rsi
    *(uint8_t*)0x7fff001ff08f = 0x0;
    *(uint8_t*)0x7fff001ff08e = 0x0;
    *(uint8_t*)0x7fff001ff08d = 0x0;
    *(uint8_t*)0x7fff001ff08c = 0x0;
    *(uint8_t*)0x7fff001ff08b = 0x0;
    *(uint8_t*)0x7fff001ff08a = 0x0;
    *(uint8_t*)0x7fff001ff089 = 0x0;
    *(uint64_t*)0x7fff001ff088 = v14371;

    // 0x1811cd465: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd47c: cmp r14d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd484: cmp r11d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cd495: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = 0x89;
    *(uint8_t*)0x7fff001fee46 = 0xb8;
    *(uint8_t*)0x7fff001fee45 = 0xb7;
    *(uint8_t*)0x7fff001fee44 = 0xf;
    *(uint8_t*)0x7fff001fee43 = 0x93;
    *(uint8_t*)0x7fff001fee42 = 0xf7;
    *(uint8_t*)0x7fff001fee41 = 0x35;
    *(uint64_t*)0x7fff001fee40 = v14491;

    // 0x1811cd4a0: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t535;
    *(uint8_t*)0x7fff001fee4e = t536;
    *(uint8_t*)0x7fff001fee4d = t537;
    *(uint8_t*)0x7fff001fee4c = t538;
    *(uint8_t*)0x7fff001fee4b = t539;
    *(uint8_t*)0x7fff001fee4a = t540;
    *(uint8_t*)0x7fff001fee49 = t541;
    *(uint64_t*)0x7fff001fee48 = v14504;

    // 0x1811cd4ac: mov qword ptr [r12 + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t542;
    *(uint8_t*)0x7fff001fee7e = t543;
    *(uint8_t*)0x7fff001fee7d = t544;
    *(uint8_t*)0x7fff001fee7c = t545;
    *(uint8_t*)0x7fff001fee7b = t546;
    *(uint8_t*)0x7fff001fee7a = t547;
    *(uint8_t*)0x7fff001fee79 = t548;
    *(uint64_t*)0x7fff001fee78 = v14517;

    // 0x1811cd4b8: mov qword ptr [r12 + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t549;
    *(uint8_t*)0x7fff001feebe = t550;
    *(uint8_t*)0x7fff001feebd = t551;
    *(uint8_t*)0x7fff001feebc = t552;
    *(uint8_t*)0x7fff001feebb = t553;
    *(uint8_t*)0x7fff001feeba = t554;
    *(uint8_t*)0x7fff001feeb9 = t555;
    *(uint64_t*)0x7fff001feeb8 = v14530;

    // 0x1811cd4c4: mov qword ptr [r12 + 0x80], rsi
    *(uint8_t*)0x7fff001feec7 = t556;
    *(uint8_t*)0x7fff001feec6 = t557;
    *(uint8_t*)0x7fff001feec5 = t558;
    *(uint8_t*)0x7fff001feec4 = t559;
    *(uint8_t*)0x7fff001feec3 = t560;
    *(uint8_t*)0x7fff001feec2 = t561;
    *(uint8_t*)0x7fff001feec1 = t562;
    *(uint64_t*)0x7fff001feec0 = v14543;

    // 0x1811cd4d3: mov qword ptr [r12 + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t563;
    *(uint8_t*)0x7fff001feefe = t564;
    *(uint8_t*)0x7fff001feefd = t565;
    *(uint8_t*)0x7fff001feefc = t566;
    *(uint8_t*)0x7fff001feefb = t567;
    *(uint8_t*)0x7fff001feefa = t568;
    *(uint8_t*)0x7fff001feef9 = t569;
    *(uint64_t*)0x7fff001feef8 = v14556;

    // 0x1811cd4e2: mov qword ptr [r12 + 0xc8], rsi
    *(uint8_t*)0x7fff001fef0f = t570;
    *(uint8_t*)0x7fff001fef0e = t571;
    *(uint8_t*)0x7fff001fef0d = t572;
    *(uint8_t*)0x7fff001fef0c = t573;
    *(uint8_t*)0x7fff001fef0b = t574;
    *(uint8_t*)0x7fff001fef0a = t575;
    *(uint8_t*)0x7fff001fef09 = t576;
    *(uint64_t*)0x7fff001fef08 = v14569;

    // 0x1811cd4ee: mov qword ptr [r12 + 0xf8], rsi
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint64_t*)0x7fff001fef38 = v14582;

    // 0x1811cd4f6: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13948;

    // 0x1811cd502: mov qword ptr [r12 + 0x188], rax
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint64_t*)0x7fff001fefc8 = v14606;

    // 0x1811cd50e: mov qword ptr [r12 + 0x180], rax
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v14619;

    // 0x1811cd5eb: mov qword ptr [r12 + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v14814;

    // 0x1811cd675: mov qword ptr [rdi + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = 0x7c;
    *(uint8_t*)0x7fff001fefde = 0x10;
    *(uint8_t*)0x7fff001fefdd = 0x3f;
    *(uint8_t*)0x7fff001fefdc = 0x4f;
    *(uint8_t*)0x7fff001fefdb = 0xb8;
    *(uint8_t*)0x7fff001fefda = 0xe0;
    *(uint8_t*)0x7fff001fefd9 = 0x7b;
    *(uint64_t*)0x7fff001fefd8 = v14949;

    // 0x1811cd67c: mov qword ptr [rdi + 0x1a0], r10
    *(uint8_t*)0x7fff001fefe7 = 0x7e;
    *(uint8_t*)0x7fff001fefe6 = 0x10;
    *(uint8_t*)0x7fff001fefe5 = 0xf9;
    *(uint8_t*)0x7fff001fefe4 = 0xff;
    *(uint8_t*)0x7fff001fefe3 = 0x93;
    *(uint8_t*)0x7fff001fefe2 = 0x6e;
    *(uint8_t*)0x7fff001fefe1 = 0x93;
    *(uint64_t*)0x7fff001fefe0 = v14871;

    // 0x1811cb16a: push rbp
    *(uint8_t*)0x7fff001fee37 = t577;
    *(uint8_t*)0x7fff001fee36 = t578;
    *(uint8_t*)0x7fff001fee35 = t579;
    *(uint8_t*)0x7fff001fee34 = t580;
    *(uint8_t*)0x7fff001fee33 = t581;
    *(uint8_t*)0x7fff001fee32 = t582;
    *(uint8_t*)0x7fff001fee31 = t583;
    *(uint64_t*)0x7fff001fee30 = v15115;

    // 0x1811cb179: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0x89;
    *(uint8_t*)0x7fff001fec4e = 0xb8;
    *(uint8_t*)0x7fff001fec4d = 0xb7;
    *(uint8_t*)0x7fff001fec4c = 0xf;
    *(uint8_t*)0x7fff001fec4b = 0x93;
    *(uint8_t*)0x7fff001fec4a = 0xf7;
    *(uint8_t*)0x7fff001fec49 = 0x35;
    *(uint64_t*)0x7fff001fec48 = v15142;

    // 0x1811cb185: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t584;
    *(uint8_t*)0x7fff001fed8e = t585;
    *(uint8_t*)0x7fff001fed8d = t586;
    *(uint8_t*)0x7fff001fed8c = t587;
    *(uint8_t*)0x7fff001fed8b = t588;
    *(uint8_t*)0x7fff001fed8a = t589;
    *(uint8_t*)0x7fff001fed89 = t590;
    *(uint64_t*)0x7fff001fed88 = v15155;

    // 0x1811cb191: mov qword ptr [rbp - 0x178], rax
    *(uint8_t*)0x7fff001fecbf = t591;
    *(uint8_t*)0x7fff001fecbe = t592;
    *(uint8_t*)0x7fff001fecbd = t593;
    *(uint8_t*)0x7fff001fecbc = t594;
    *(uint8_t*)0x7fff001fecbb = t595;
    *(uint8_t*)0x7fff001fecba = t596;
    *(uint8_t*)0x7fff001fecb9 = t597;
    *(uint64_t*)0x7fff001fecb8 = v15168;

    // 0x1811cb1aa: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe8381e44269c5301;

    // 0x1811cb1be: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa59b722c5d57a1e7;

    // 0x1811cb1d4: cmp r14, rax
    *(bytes<0>*)<sym> = 0xa59b722c5d57a1e8;

    // 0x1811cb1da: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v15228;

    // 0x1811cb1ed: cmp r14, rax
    *(bytes<0>*)<sym> = 0xe8381e44269c5302;

    // 0x1811cb1fb: mov qword ptr [rbp - 0x268], rax
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x1;
    *(uint8_t*)0x7fff001febcb = 0x7f;
    *(uint8_t*)0x7fff001febca = 0xff;
    *(uint8_t*)0x7fff001febc9 = 0xb6;
    *(uint64_t*)0x7fff001febc8 = v15262;

    // 0x1811cb231: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t598;
    *(uint8_t*)0x7fff001fed3e = t599;
    *(uint8_t*)0x7fff001fed3d = t600;
    *(uint8_t*)0x7fff001fed3c = t601;
    *(uint8_t*)0x7fff001fed3b = t602;
    *(uint8_t*)0x7fff001fed3a = t603;
    *(uint8_t*)0x7fff001fed39 = t604;
    *(uint64_t*)0x7fff001fed38 = v15308;

    // 0x1811cb247: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t605;
    *(uint8_t*)0x7fff001fed1e = t606;
    *(uint8_t*)0x7fff001fed1d = t607;
    *(uint8_t*)0x7fff001fed1c = t608;
    *(uint8_t*)0x7fff001fed1b = t609;
    *(uint8_t*)0x7fff001fed1a = t610;
    *(uint8_t*)0x7fff001fed19 = t611;
    *(uint64_t*)0x7fff001fed18 = v15333;

    // 0x1811cb256: mov qword ptr [rbp - 0x180], rax
    *(uint8_t*)0x7fff001fecb7 = t612;
    *(uint8_t*)0x7fff001fecb6 = t613;
    *(uint8_t*)0x7fff001fecb5 = t614;
    *(uint8_t*)0x7fff001fecb4 = t615;
    *(uint8_t*)0x7fff001fecb3 = t616;
    *(uint8_t*)0x7fff001fecb2 = t617;
    *(uint8_t*)0x7fff001fecb1 = t618;
    *(uint64_t*)0x7fff001fecb0 = v15346;

    // 0x1811cb26d: mov qword ptr [rbp - 0x188], rax
    *(uint8_t*)0x7fff001fecaf = t619;
    *(uint8_t*)0x7fff001fecae = t620;
    *(uint8_t*)0x7fff001fecad = t621;
    *(uint8_t*)0x7fff001fecac = t622;
    *(uint8_t*)0x7fff001fecab = t623;
    *(uint8_t*)0x7fff001fecaa = t624;
    *(uint8_t*)0x7fff001feca9 = t625;
    *(uint64_t*)0x7fff001feca8 = v15361;

    // 0x1811cb27c: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v15374;

    // 0x1811cb288: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v15387;

    // 0x1811cb294: mov qword ptr [rbp - 0x258], rax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint64_t*)0x7fff001febd8 = v15400;

    // 0x1811cb2a3: mov qword ptr [rbp - 0x250], rax
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v15413;

    // 0x1811cb2b2: mov qword ptr [rbp - 0x260], rax
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint64_t*)0x7fff001febd0 = v15426;

    // 0x1811cb32a: mov qword ptr [rbp - 0x28], rbx
    *(uint64_t*)0x7fff001fee08 = v15523;

    // 0x1811cb355: mov qword ptr [rbp - 0xc8], rbx
    *(uint64_t*)0x7fff001fed68 = v15575;

    // 0x1811cb383: mov qword ptr [rbp - 0xd8], rbx
    *(uint64_t*)0x7fff001fed58 = v15627;

    // 0x1811cb3b1: mov qword ptr [rbp - 0x110], rbx
    *(uint64_t*)0x7fff001fed20 = v15679;

    // 0x1811cb3ee: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v15747;

    // 0x1811cb40c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v15777;

    // 0x1811cb41d: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v15707;

    // 0x1811cb438: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x7f;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x1f;
    *(uint8_t*)0x7fff001fee11 = 0xf0;
    *(uint64_t*)0x7fff001fee10 = v15359;

    // 0x1811cb442: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v15859;

    // 0x1811cb453: mov qword ptr [rbp - 0x50], r14
    *(uint8_t*)0x7fff001fede7 = 0x7c;
    *(uint8_t*)0x7fff001fede6 = 0x10;
    *(uint8_t*)0x7fff001fede5 = 0x3f;
    *(uint8_t*)0x7fff001fede4 = 0x4f;
    *(uint8_t*)0x7fff001fede3 = 0xb8;
    *(uint8_t*)0x7fff001fede2 = 0xe0;
    *(uint8_t*)0x7fff001fede1 = 0x7b;
    *(uint64_t*)0x7fff001fede0 = v15181;

    // 0x1811cb471: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v15260;

    // 0x1811cb47b: mov qword ptr [rbp - 0x98], r10
    *(uint64_t*)0x7fff001fed98 = v15943;

    // 0x1811cb48b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v15488;

    // 0x1811cb49a: mov dword ptr [rbp - 0xa0], ecx
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint8_t*)0x7fff001fed90 = 0x0;
    *(uint32_t*)0x7fff001fed90 = 0x0;

    // 0x1811cb4b1: mov qword ptr [rbp - 0x38], r13
    *(uint8_t*)0x7fff001fedff = t626;
    *(uint8_t*)0x7fff001fedfe = t627;
    *(uint8_t*)0x7fff001fedfd = t628;
    *(uint8_t*)0x7fff001fedfc = t629;
    *(uint8_t*)0x7fff001fedfb = t630;
    *(uint8_t*)0x7fff001fedfa = t631;
    *(uint8_t*)0x7fff001fedf9 = t632;
    *(uint64_t*)0x7fff001fedf8 = v16015;

    // 0x1811cb4b9: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v16034;

    // 0x1811cb4cf: mov qword ptr [rbp - 0x1e0], r12
    *(uint8_t*)0x7fff001fec57 = 0x0;
    *(uint8_t*)0x7fff001fec56 = 0x0;
    *(uint8_t*)0x7fff001fec55 = 0x7f;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0x0;
    *(uint8_t*)0x7fff001fec52 = 0x1f;
    *(uint8_t*)0x7fff001fec51 = 0xee;
    *(uint64_t*)0x7fff001fec50 = v15105;

    // 0x1811cb4de: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v15984;

    // 0x1811cb4fc: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v16005;

    // 0x1811cb549: cmp r12w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb558: mov dword ptr [rbp - 0x48], eax
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x1811cb560: cmp r11d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb569: cmp r15w, r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb57c: mov qword ptr [rbp - 0x108], r14
    *(uint64_t*)0x7fff001fed28 = v16335;

    // 0x1811cb597: cmp r10w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb5c4: mov dword ptr [rbp - 0xb8], r11d
    *(uint32_t*)0x7fff001fed78 = 0x380;

    // 0x1811cb5f5: mov qword ptr [rbp - 0x1d0], r15
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v16501;

    // 0x1811cb603: mov qword ptr [rbp - 0x1d8], r11
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v16521;

    // 0x1811cb610: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb61a: test r9d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb630: cmp r14d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb637: test dword ptr [rbp - 0x108], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb64b: cmp r13w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb675: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v16642;

    // 0x1811cb68d: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v16659;

    // 0x1811cb6a8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16676;

    // 0x1811cb6bc: mov qword ptr [r13 + r15], rax
    *(uint8_t*)0x7fff001ff0e7 = 0x81;
    *(uint8_t*)0x7fff001ff0e6 = 0x60;
    *(uint8_t*)0x7fff001ff0e5 = 0x90;
    *(uint8_t*)0x7fff001ff0e4 = 0x28;
    *(uint8_t*)0x7fff001ff0e3 = 0x4f;
    *(uint8_t*)0x7fff001ff0e2 = 0xea;
    *(uint8_t*)0x7fff001ff0e1 = 0x4;
    *(uint64_t*)0x7fff001ff0e0 = v16693;

    // 0x1811cb6c5: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb6df: cmp word ptr [rbp - 0xb8], r14w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb714: mov dword ptr [rbp - 8], edx
    *(uint32_t*)0x7fff001fee28 = 0xe02b3a;

    // 0x1811cb748: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v16908;

    // 0x1811cb785: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xca;
    *(uint8_t*)0x7fff001fed5e = 0xc9;
    *(uint8_t*)0x7fff001fed5d = 0xc9;
    *(uint8_t*)0x7fff001fed5c = 0x67;
    *(uint8_t*)0x7fff001fed5b = 0x79;
    *(uint8_t*)0x7fff001fed5a = 0xf8;
    *(uint8_t*)0x7fff001fed59 = 0xb9;
    *(uint64_t*)0x7fff001fed58 = v16957;

    // 0x1811cb7e8: cmp di, dx
    *(bytes<0>*)<sym> = 0xc6b8;

    // 0x1811cb7f1: cmp r8w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb811: mov dword ptr [rbp - 0x60], edx
    *(uint32_t*)0x7fff001fedd0 = 0x27e2;

    // 0x1811cb814: cmp ax, r8w
    *(bytes<0>*)<sym> = 0xefda;

    // 0x1811cb831: cmp si, ax
    *(bytes<0>*)<sym> = 0xed70;

    // 0x1811cb847: mov dword ptr [rbp - 0xc0], edx
    *(uint32_t*)0x7fff001fed70 = 0x21edc;

    // 0x1811cb855: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v16965;

    // 0x1811cb878: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v17350;

    // 0x1811cb883: mov qword ptr [rbp - 0xf0], r12
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x19;
    *(uint8_t*)0x7fff001fed43 = 0x59;
    *(uint8_t*)0x7fff001fed42 = 0x39;
    *(uint8_t*)0x7fff001fed41 = 0x2c;
    *(uint64_t*)0x7fff001fed40 = v17368;

    // 0x1811cb8ae: cmp r13w, ax
    *(bytes<0>*)<sym> = 0xd81e;

    // 0x1811cb8b9: test r15d, 0x3fff
    *(bytes<0>*)<sym> = 0x27e2;

    // 0x1811cb8d0: cmp di, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8dc: test ebx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cb8fe: cmp r11w, r14w
    *(bytes<0>*)<sym> = 0xfdbb;

    // 0x1811cb91a: mov dword ptr [rdi + r9], ebx
    *(uint8_t*)0x7fff001ff0eb = 0xab;
    *(uint8_t*)0x7fff001ff0ea = 0x22;
    *(uint8_t*)0x7fff001ff0e9 = 0x9c;
    *(uint8_t*)0x7fff001ff0e8 = 0xa8;
    *(uint32_t*)0x7fff001ff0e8 = 0xab229ca8;

    // 0x1811cb924: test r10d, 0x3fff
    *(bytes<0>*)<sym> = 0x3dbb;

    // 0x1811cb938: cmp r14w, r15w
    *(bytes<0>*)<sym> = 0xf93f;

    // 0x1811cb953: mov dword ptr [rax + rsi], edi
    *(uint8_t*)0x7fff001ff0ef = 0x0;
    *(uint8_t*)0x7fff001ff0ee = 0xe0;
    *(uint8_t*)0x7fff001ff0ed = 0x2b;
    *(uint8_t*)0x7fff001ff0ec = 0x3a;
    *(uint32_t*)0x7fff001ff0ec = 0xe02b3a;

    // 0x1811cb979: mov dword ptr [rax + rcx], edx
    *(uint8_t*)0x7fff001ff0f3 = 0xe7;
    *(uint8_t*)0x7fff001ff0f2 = 0xb7;
    *(uint8_t*)0x7fff001ff0f1 = 0x16;
    *(uint8_t*)0x7fff001ff0f0 = 0x92;
    *(uint32_t*)0x7fff001ff0f0 = 0xe7b71692;

    // 0x1811cb9aa: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v17752;

    // 0x1811cba2d: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba3d: mov dword ptr [rbp - 0x68], ebx
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x1811cba45: cmp edi, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba4f: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v17997;

    // 0x1811cba59: cmp cx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cba66: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x1811cba73: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v18060;

    // 0x1811cba84: mov dword ptr [rbp - 0x58], r9d
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x1811cba91: cmp r13w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbab5: mov dword ptr [rbp - 0x90], ebx
    *(uint32_t*)0x7fff001feda0 = 0x3730;

    // 0x1811cbad5: mov qword ptr [rbp - 0x240], rax
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v18215;

    // 0x1811cbae2: mov dword ptr [rbp - 0x9c], ecx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1811cbaed: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbaf8: test r14d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb09: cmp word ptr [rbp - 0x58], ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb15: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb31: test dword ptr [rbp - 0x60], 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb49: cmp r9d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb6b: test edx, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbb77: cmp word ptr [rbp - 0x90], r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbbac: mov dword ptr [rax + rcx], edi
    *(uint8_t*)0x7fff001ff0f7 = 0xcd;
    *(uint8_t*)0x7fff001ff0f6 = 0xcc;
    *(uint8_t*)0x7fff001ff0f5 = 0x3b;
    *(uint8_t*)0x7fff001ff0f4 = 0x66;
    *(uint32_t*)0x7fff001ff0f4 = 0xcdcc3b66;

    // 0x1811cbc22: cmp r9d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc2b: cmp bx, r9w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc64: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v18801;

    // 0x1811cbc6b: test r8d, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc79: cmp r10d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc83: cmp r11w, r10w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbc8f: test esi, 0x3fff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1811cbcc4: mov dword ptr [rcx + rax], edx
    *(uint8_t*)0x7fff001ff0fb = 0xf5;
    *(uint8_t*)0x7fff001ff0fa = 0x2a;
    *(uint8_t*)0x7fff001ff0f9 = 0x6;
    *(uint8_t*)0x7fff001ff0f8 = 0x84;
    *(uint32_t*)0x7fff001ff0f8 = 0xf52a0684;

    // 0x1811cbce7: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v18970;

    // 0x1811cbd2c: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v19056;

    // 0x1811cbd5d: mov eax, esi
    *(bytes<0>*)<sym> = t633;

    // 0x1811cbd5f: sub eax, ecx
    *(bytes<0>*)<sym> = t634;

    // 0x1811cbd61: mov r8d, ecx
    *(bytes<0>*)<sym> = t635;

    // 0x1811cbd64: neg r8d
    *(bytes<0>*)<sym> = t636;

    // 0x1811cbd6d: and r8d, r13d
    *(bytes<0>*)<sym> = t637;

    // 0x1811cbd70: and eax, r13d
    *(bytes<0>*)<sym> = t638;

    // 0x1811cbd76: mov qword ptr [rbp - 0x1c8], rsi
    *(uint8_t*)0x7fff001fec6f = t639;
    *(uint8_t*)0x7fff001fec6e = t640;
    *(uint8_t*)0x7fff001fec6d = t641;
    *(uint8_t*)0x7fff001fec6c = t642;
    *(uint8_t*)0x7fff001fec6b = t643;
    *(uint8_t*)0x7fff001fec6a = t644;
    *(uint8_t*)0x7fff001fec69 = t645;
    *(uint64_t*)0x7fff001fec68 = v19109;

    // 0x1811cbd8b: cmp r8d, eax
    *(bytes<0>*)<sym> = t646;

    // 0x1811cbd95: test r8d, r8d
    *(bytes<0>*)<sym> = v19137;

    // 0x1811cbd9c: add r14d, r15d
    *(bytes<0>*)<sym> = t647;

    // 0x1811cbda2: sub r8d, r10d
    *(bytes<0>*)<sym> = t648;

    // 0x1811cbda5: sub r8d, r11d
    *(bytes<0>*)<sym> = t649;

    // 0x1811cbdb2: and r12d, r13d
    *(bytes<0>*)<sym> = t650;

    // 0x1811cbdc0: add r10d, r11d
    *(bytes<0>*)<sym> = t651;

    // 0x1811cbdc3: neg r10d
    *(bytes<0>*)<sym> = t652;

    // 0x1811cbdc6: and r10d, r13d
    *(bytes<0>*)<sym> = t653;

    // 0x1811cbdcc: cmp r10d, r12d
    *(bytes<0>*)<sym> = t654;

    // 0x1811cbdd6: test r14d, 0x1ffffff
    *(bytes<0>*)<sym> = t655;

    // 0x1811cbde1: and r12d, r15d
    *(bytes<0>*)<sym> = t656;

    // 0x1811cbde4: or r12d, r13d
    *(bytes<0>*)<sym> = t657;

    // 0x1811cbded: test r10d, r10d
    *(bytes<0>*)<sym> = v19302;

    // 0x1811cbdf8: and r15d, r11d
    *(bytes<0>*)<sym> = t658;

    // 0x1811cbdfb: or r15d, r14d
    *(bytes<0>*)<sym> = t659;

    // 0x1811cbdfe: add r15d, ecx
    *(bytes<0>*)<sym> = t660;

    // 0x1811cbe01: add r12d, r8d
    *(bytes<0>*)<sym> = t661;

    // 0x1811cbe04: sub r12d, r15d
    *(bytes<0>*)<sym> = t662;

    // 0x1811cbe85: cmp r15, rcx
    *(bytes<0>*)<sym> = t663;

    // 0x1811cbe8c: mov dword ptr [rbp - 0x1ac], esi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = t664;
    *(uint32_t*)0x7fff001fec84 = t665;

    // 0x1811cbe9f: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t666;
    *(uint8_t*)0x7fff001fece6 = t667;
    *(uint8_t*)0x7fff001fece5 = t668;
    *(uint8_t*)0x7fff001fece4 = t669;
    *(uint8_t*)0x7fff001fece3 = t670;
    *(uint8_t*)0x7fff001fece2 = t671;
    *(uint8_t*)0x7fff001fece1 = t672;
    *(uint64_t*)0x7fff001fece0 = v19443;

    // 0x1811cbec8: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = t673;
    *(uint8_t*)0x7fff001fed7e = t674;
    *(uint8_t*)0x7fff001fed7d = t675;
    *(uint8_t*)0x7fff001fed7c = t676;
    *(uint8_t*)0x7fff001fed7b = t677;
    *(uint8_t*)0x7fff001fed7a = t678;
    *(uint8_t*)0x7fff001fed79 = t679;
    *(uint64_t*)0x7fff001fed78 = v19559;

    // 0x1811cbedc: cmp r14, rcx
    *(bytes<0>*)<sym> = t680;

    // 0x1811cbee6: mov qword ptr [rbp - 0x238], r8
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v19684;

    // 0x1811cbf16: mov ecx, r15d
    *(bytes<0>*)<sym> = t681;

    // 0x1811cbf2b: cmp r14, r8
    *(bytes<0>*)<sym> = t682;

    // 0x1811cbf32: mov dword ptr [rbp - 0x1a8], esi
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint8_t*)0x7fff001fec88 = t683;
    *(uint32_t*)0x7fff001fec88 = t684;

    // 0x1811cbf4c: movzx ecx, cl
    *(bytes<0>*)<sym> = t685;
    *(bytes<0>*)<sym> = t686;

    // 0x1811cbf4f: and ecx, esi
    *(bytes<0>*)<sym> = t687;

    // 0x1811cbf96: mov qword ptr [rbp - 0x130], rax
    *(uint64_t*)0x7fff001fed00 = v19882;

    // 0x1811cbfb5: mov qword ptr [rbp - 0x168], r14
    *(uint64_t*)0x7fff001fecc8 = v19925;

    // 0x1811cbfc0: mov qword ptr [rbp - 0x100], rax
    *(uint64_t*)0x7fff001fed30 = v19940;

    // 0x1811cbfd7: mov qword ptr [rbp - 0x230], rdi
    *(uint8_t*)0x7fff001fec07 = 0x2b;
    *(uint8_t*)0x7fff001fec06 = 0x23;
    *(uint8_t*)0x7fff001fec05 = 0x87;
    *(uint8_t*)0x7fff001fec04 = 0xbf;
    *(uint8_t*)0x7fff001fec03 = 0x18;
    *(uint8_t*)0x7fff001fec02 = 0x43;
    *(uint8_t*)0x7fff001fec01 = 0xa3;
    *(uint64_t*)0x7fff001fec00 = v19959;

    // 0x1811cbfed: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = 0x77;
    *(uint8_t*)0x7fff001fedce = 0x47;
    *(uint8_t*)0x7fff001fedcd = 0xb2;
    *(uint8_t*)0x7fff001fedcc = 0xc3;
    *(uint8_t*)0x7fff001fedcb = 0x25;
    *(uint8_t*)0x7fff001fedca = 0xae;
    *(uint8_t*)0x7fff001fedc9 = 0x87;
    *(uint64_t*)0x7fff001fedc8 = v19986;

    // 0x1811cbff5: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0xff;
    *(uint8_t*)0x7fff001fedd6 = 0xff;
    *(uint8_t*)0x7fff001fedd5 = 0xff;
    *(uint8_t*)0x7fff001fedd4 = 0xff;
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v20005;

    // 0x1811cc056: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0xdf;
    *(uint8_t*)0x7fff001fecf6 = 0xdd;
    *(uint8_t*)0x7fff001fecf5 = 0xc3;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x95;
    *(uint8_t*)0x7fff001fecf2 = 0xe6;
    *(uint8_t*)0x7fff001fecf1 = 0x90;
    *(uint64_t*)0x7fff001fecf0 = v20114;

    // 0x1811cc074: mov qword ptr [rbp - 0x18], rbx
    *(uint8_t*)0x7fff001fee1f = t688;
    *(uint8_t*)0x7fff001fee1e = t689;
    *(uint8_t*)0x7fff001fee1d = t690;
    *(uint8_t*)0x7fff001fee1c = t691;
    *(uint8_t*)0x7fff001fee1b = t692;
    *(uint8_t*)0x7fff001fee1a = t693;
    *(uint8_t*)0x7fff001fee19 = t694;
    *(uint64_t*)0x7fff001fee18 = v19905;

    // 0x1811cc154: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v20393;

    // 0x1811cc19d: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v20475;

    // 0x1811cc1af: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v20497;

    // 0x1811cc1c3: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v20514;

    // 0x1811cc1d7: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x77;
    *(uint8_t*)0x7fff001fedbe = 0xd8;
    *(uint8_t*)0x7fff001fedbd = 0x30;
    *(uint8_t*)0x7fff001fedbc = 0xbb;
    *(uint8_t*)0x7fff001fedbb = 0xa9;
    *(uint8_t*)0x7fff001fedba = 0x4e;
    *(uint8_t*)0x7fff001fedb9 = 0x97;
    *(uint64_t*)0x7fff001fedb8 = v20534;

    // 0x1811cc1df: mov qword ptr [rbp - 0x200], r13
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v20553;

    // 0x1811cc1f1: mov byte ptr [rbp - 9], dil
    *(uint8_t*)0x7fff001fee27 = 0xb0;

    // 0x1811cc1f9: mov qword ptr [rbp - 0x220], rsi
    *(uint8_t*)0x7fff001fec17 = 0x0;
    *(uint8_t*)0x7fff001fec16 = 0x0;
    *(uint8_t*)0x7fff001fec15 = 0x0;
    *(uint8_t*)0x7fff001fec14 = 0x0;
    *(uint8_t*)0x7fff001fec13 = 0x0;
    *(uint8_t*)0x7fff001fec12 = 0x0;
    *(uint8_t*)0x7fff001fec11 = 0x0;
    *(uint64_t*)0x7fff001fec10 = v20589;

    // 0x1811cc262: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20704;

    // 0x1811cc2dc: mov qword ptr [rbp - 0x218], rsi
    *(uint8_t*)0x7fff001fec1f = 0xbf;
    *(uint8_t*)0x7fff001fec1e = 0x32;
    *(uint8_t*)0x7fff001fec1d = 0x97;
    *(uint8_t*)0x7fff001fec1c = 0xa2;
    *(uint8_t*)0x7fff001fec1b = 0x2a;
    *(uint8_t*)0x7fff001fec1a = 0x8;
    *(uint8_t*)0x7fff001fec19 = 0xac;
    *(uint64_t*)0x7fff001fec18 = v20856;

    // 0x1811cc33e: mov qword ptr [rbp - 0x210], rcx
    *(uint8_t*)0x7fff001fec27 = 0xb;
    *(uint8_t*)0x7fff001fec26 = 0x94;
    *(uint8_t*)0x7fff001fec25 = 0x2e;
    *(uint8_t*)0x7fff001fec24 = 0xa8;
    *(uint8_t*)0x7fff001fec23 = 0x74;
    *(uint8_t*)0x7fff001fec22 = 0xa0;
    *(uint8_t*)0x7fff001fec21 = 0x27;
    *(uint64_t*)0x7fff001fec20 = v20965;

    // 0x1811cc41f: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x54;
    *(uint8_t*)0x7fff001fec0e = 0x68;
    *(uint8_t*)0x7fff001fec0d = 0x1b;
    *(uint8_t*)0x7fff001fec0c = 0xc;
    *(uint8_t*)0x7fff001fec0b = 0x43;
    *(uint8_t*)0x7fff001fec0a = 0xf2;
    *(uint8_t*)0x7fff001fec09 = 0x8f;
    *(uint64_t*)0x7fff001fec08 = v21224;

    // 0x1811cc478: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf84453028ad82a4c;

    // 0x1811cc4ab: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v21387;

    // 0x1811cc4bf: mov qword ptr [rbp - 0x208], r14
    *(uint8_t*)0x7fff001fec2f = 0x96;
    *(uint8_t*)0x7fff001fec2e = 0x76;
    *(uint8_t*)0x7fff001fec2d = 0x1e;
    *(uint8_t*)0x7fff001fec2c = 0x91;
    *(uint8_t*)0x7fff001fec2b = 0xe3;
    *(uint8_t*)0x7fff001fec2a = 0xfb;
    *(uint8_t*)0x7fff001fec29 = 0x12;
    *(uint64_t*)0x7fff001fec28 = v21416;

    // 0x1811cc4d3: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v21444;

    // 0x1811cc5a5: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21689;

    // 0x1811cc5f9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xaab1b5b11feaafaf;

    // 0x1811cc62f: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v21850;

    // 0x1811cc640: mov qword ptr [rbp - 0x120], rsi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v21476;

    // 0x1811cc64d: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v21707;

    // 0x1811cc6ee: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v22088;

    // 0x1811cc705: cmp r8, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x1811cc70c: mov qword ptr [rbp - 0x1f8], rsi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x0;
    *(uint8_t*)0x7fff001fec3a = 0x0;
    *(uint8_t*)0x7fff001fec39 = 0x0;
    *(uint64_t*)0x7fff001fec38 = v22129;

    // 0x1811cc74f: cmp r13, rcx
    *(bytes<0>*)<sym> = t696;

    // 0x1811cc756: mov dword ptr [rbp - 0x1a4], r8d
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = t697;
    *(uint32_t*)0x7fff001fec8c = t698;

    // 0x1811cc789: mov r13d, esi
    *(bytes<0>*)<sym> = t699;

    // 0x1811cc7a2: cmp r14, rcx
    *(bytes<0>*)<sym> = t700;

    // 0x1811cc7b7: mov qword ptr [rdi + rsi], rcx
    *(uint64_t*)0x7fff001fec70 = v22318;

    // 0x1811cc7cc: mov dword ptr [rbp - 0x1a0], r11d
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint8_t*)0x7fff001fec90 = t701;
    *(uint32_t*)0x7fff001fec90 = t702;

    // 0x1811cc7ff: movups xmmword ptr [rdx + rsi], xmm0
    *(uint8_t*)0x7fff001fec7f = 0xff;
    *(uint8_t*)0x7fff001fec7e = 0xff;
    *(uint8_t*)0x7fff001fec7d = 0xff;
    *(uint8_t*)0x7fff001fec7c = 0xff;
    *(uint8_t*)0x7fff001fec7b = 0xff;
    *(uint8_t*)0x7fff001fec7a = 0xff;
    *(uint8_t*)0x7fff001fec79 = 0xff;
    *(uint8_t*)0x7fff001fec78 = 0xff;
    *(uint128_t*)0x7fff001fec70 = 0xffffffffffffffff7747b2c325ae87a6;

    // 0x1811cc80e: mov qword ptr [rsi + rcx], rdx
    *(uint8_t*)0x7fff001fec77 = 0x77;
    *(uint8_t*)0x7fff001fec76 = 0xd8;
    *(uint8_t*)0x7fff001fec75 = 0x30;
    *(uint8_t*)0x7fff001fec74 = 0xbb;
    *(uint8_t*)0x7fff001fec73 = 0xa9;
    *(uint8_t*)0x7fff001fec72 = 0x4e;
    *(uint8_t*)0x7fff001fec71 = 0x97;
    *(uint64_t*)0x7fff001fec70 = v22411;

    // 0x1811cc81c: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t703;
    *(uint8_t*)0x7fff001fecce = t704;
    *(uint8_t*)0x7fff001feccd = t705;
    *(uint8_t*)0x7fff001feccc = t706;
    *(uint8_t*)0x7fff001feccb = t707;
    *(uint8_t*)0x7fff001fecca = t708;
    *(uint8_t*)0x7fff001fecc9 = t709;
    *(uint64_t*)0x7fff001fecc8 = v22437;

    // 0x1811cc8c7: mov qword ptr [rbp - 0xb8], r10
    *(uint8_t*)0x7fff001fed7f = 0x85;
    *(uint8_t*)0x7fff001fed7e = 0x70;
    *(uint8_t*)0x7fff001fed7d = 0x4c;
    *(uint8_t*)0x7fff001fed7c = 0x22;
    *(uint8_t*)0x7fff001fed7b = 0xc3;
    *(uint8_t*)0x7fff001fed7a = 0x30;
    *(uint8_t*)0x7fff001fed79 = 0x5;
    *(uint64_t*)0x7fff001fed78 = v22639;

    // 0x1811cc95a: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v22802;

    // 0x1811cc967: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v22822;

    // 0x1811cc9a3: mov qword ptr [rbp - 0x150], r9
    *(uint8_t*)0x7fff001fece7 = t710;
    *(uint8_t*)0x7fff001fece6 = t711;
    *(uint8_t*)0x7fff001fece5 = t712;
    *(uint8_t*)0x7fff001fece4 = t713;
    *(uint8_t*)0x7fff001fece3 = t714;
    *(uint8_t*)0x7fff001fece2 = t715;
    *(uint8_t*)0x7fff001fece1 = t716;
    *(uint64_t*)0x7fff001fece0 = v22895;

    // 0x1811cc9f6: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v22989;

    // 0x1811cca0e: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v23011;

    // 0x1811cca43: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v22610;

    // 0x1811cca4a: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v23113;

    // 0x1811cca5b: mov qword ptr [rbp - 0x178], rsi
    *(uint8_t*)0x7fff001fecbf = t717;
    *(uint8_t*)0x7fff001fecbe = t718;
    *(uint8_t*)0x7fff001fecbd = t719;
    *(uint8_t*)0x7fff001fecbc = t720;
    *(uint8_t*)0x7fff001fecbb = t721;
    *(uint8_t*)0x7fff001fecba = t722;
    *(uint8_t*)0x7fff001fecb9 = t723;
    *(uint64_t*)0x7fff001fecb8 = v23137;

    // 0x1811cca96: mov eax, r9d
    *(bytes<0>*)<sym> = t724;

    // 0x1811ccacd: mov qword ptr [rbp - 0x100], r11
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v23131;

    // 0x1811ccafe: lea r12d, [rcx + rax]
    *(bytes<0>*)<sym> = t725;

    // 0x1811ccb02: and r12d, esi
    *(bytes<0>*)<sym> = t726;

    // 0x1811ccb23: cmp ebx, r12d
    *(bytes<0>*)<sym> = t727;

    // 0x1811ccb29: add esi, eax
    *(bytes<0>*)<sym> = t728;

    // 0x1811ccb2b: add r8d, esi
    *(bytes<0>*)<sym> = t729;

    // 0x1811ccb40: add ecx, r11d
    *(bytes<0>*)<sym> = t730;

    // 0x1811ccb43: and ebx, r9d
    *(bytes<0>*)<sym> = t731;

    // 0x1811ccb49: cmp edi, ebx
    *(bytes<0>*)<sym> = t732;

    // 0x1811ccb51: test esi, 0x1ffffff
    *(bytes<0>*)<sym> = t733;

    // 0x1811ccb5b: and edi, eax
    *(bytes<0>*)<sym> = t734;

    // 0x1811ccb5d: or edi, r8d
    *(bytes<0>*)<sym> = t735;

    // 0x1811ccb60: add edi, ecx
    *(bytes<0>*)<sym> = t736;

    // 0x1811ccb80: mov qword ptr [rbp - 0x130], r12
    *(uint8_t*)0x7fff001fed07 = t737;
    *(uint8_t*)0x7fff001fed06 = t738;
    *(uint8_t*)0x7fff001fed05 = t739;
    *(uint8_t*)0x7fff001fed04 = t740;
    *(uint8_t*)0x7fff001fed03 = t741;
    *(uint8_t*)0x7fff001fed02 = t742;
    *(uint8_t*)0x7fff001fed01 = t743;
    *(uint64_t*)0x7fff001fed00 = v23548;

    // 0x1811ccbf4: mov ebx, edi
    *(bytes<0>*)<sym> = t744;

    // 0x1811ccbfd: and ebx, eax
    *(bytes<0>*)<sym> = t745;

    // 0x1811ccbff: add ebx, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x1811ccc01: lea edx, [rdi + rax]
    *(bytes<0>*)<sym> = t747;

    // 0x1811ccc09: sub edx, ebx
    *(bytes<0>*)<sym> = t748;

    // 0x1811ccc1c: and r9d, r8d
    *(bytes<0>*)<sym> = t749;

    // 0x1811ccc2a: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v23754;

    // 0x1811ccc2e: mov ebx, edi
    *(bytes<0>*)<sym> = t744;

    // 0x1811ccc35: and ebx, ecx
    *(bytes<0>*)<sym> = t750;

    // 0x1811ccc37: and eax, ecx
    *(bytes<0>*)<sym> = t751;

    // 0x1811ccc39: and edx, ecx
    *(bytes<0>*)<sym> = t752;

    // 0x1811ccc52: mov r8d, r10d
    *(bytes<0>*)<sym> = t753;

    // 0x1811ccc55: and r8d, r15d
    *(bytes<0>*)<sym> = t754;

    // 0x1811ccc58: add r10d, r11d
    *(bytes<0>*)<sym> = t755;

    // 0x1811ccc5e: cmp ebx, eax
    *(bytes<0>*)<sym> = t756;

    // 0x1811ccc66: cmp edx, eax
    *(bytes<0>*)<sym> = t757;

    // 0x1811ccc6b: add r10d, r14d
    *(bytes<0>*)<sym> = t758;

    // 0x1811ccc71: and r13d, r15d
    *(bytes<0>*)<sym> = t759;

    // 0x1811ccc74: sub r10d, r9d
    *(bytes<0>*)<sym> = t760;

    // 0x1811ccc77: sub r10d, ebx
    *(bytes<0>*)<sym> = t761;

    // 0x1811ccc7a: and r15d, r10d
    *(bytes<0>*)<sym> = t762;

    // 0x1811ccc92: and ecx, edi
    *(bytes<0>*)<sym> = t763;

    // 0x1811ccca1: cmp r8d, r13d
    *(bytes<0>*)<sym> = t764;

    // 0x1811ccca7: add r11d, r14d
    *(bytes<0>*)<sym> = t765;

    // 0x1811cccad: test r11d, 0x1ffffff
    *(bytes<0>*)<sym> = t766;

    // 0x1811cccb8: and r8d, r14d
    *(bytes<0>*)<sym> = t767;

    // 0x1811cccbb: or r8d, eax
    *(bytes<0>*)<sym> = t768;

    // 0x1811cccc0: cmp r15d, r13d
    *(bytes<0>*)<sym> = t769;

    // 0x1811cccc6: add r9d, ebx
    *(bytes<0>*)<sym> = t770;

    // 0x1811cccc9: neg r9d
    *(bytes<0>*)<sym> = t771;

    // 0x1811ccccf: test r9d, 0x1ffffff
    *(bytes<0>*)<sym> = t772;

    // 0x1811cccda: and r11d, ebx
    *(bytes<0>*)<sym> = t773;

    // 0x1811cccdd: or r11d, eax
    *(bytes<0>*)<sym> = t774;
```
