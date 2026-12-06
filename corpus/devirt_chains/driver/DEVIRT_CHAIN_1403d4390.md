# Devirtualized pseudocode — chain driver_1403d4390

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d4390` |
| seed | `0xacc9939c10ad8d32` |
| insns_emulated | `2324` |
| expected_insns | `2181` |
| halt_reason | `cpu_fault=3 (disasm='xgetbv' va=0x140272053)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140272053` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2096 |
| raw mem_writes | 2170 |
| stmts after lifting | 4266 |
| constant-only writes before fold | 2250 |
| constant-only writes after fold  | 2250 |
| byte-stores coalesced | 224 |
| stmts killed by DCE | 1730 |
| CSE duplicate RHS avoided | 58 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.11 |

## Final register state (meta.final_regs)

```
   rax = 0x306a9
   rcx = 0x0
   rdx = 0xbfebfbff
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fee80
   rip = 0x140272053
```

## CSE common sub-expressions

```
    t1 = (v2919 * v2831)
    t2 = (v2948 - v2936)
    t3 = (v2940 + v2950)
    t4 = (v5065 * v5063)
    t5 = (v5067 + v5071)
    t6 = (v4947 + v2921)
    t7 = (v5085 - v4698)
    t8 = (v5123 - v5102)
    t9 = (v5131 + v5119)
   t10 = (v6015 ^ v6011)
   t11 = (v6017 * v6011)
   t12 = (v6028 >> 0x3c)
   t13 = (v6037 >> 0x20)
   t14 = (v6039 >> (zext<64>(extract<7:0>(v6030)) & 0x3f))
   t15 = (v6046 ^ v6024)
   t16 = (v6062 ^ v6060)
   t17 = (v6064 * v6060)
   t18 = (v6075 >> 0x3c)
   t19 = (v6084 >> 0x20)
   t20 = (v6086 >> (zext<64>(extract<7:0>(v6077)) & 0x3f))
   t21 = (v6053 * v6011)
   t22 = (v6093 ^ v6071)
   t23 = (v6104 * v6060)
   t24 = (v6111 ^ v6100)
   t25 = (v6124 ^ v6122)
   t26 = (v6126 * v6122)
   t27 = (v6137 >> 0x3c)
   t28 = (v6146 >> 0x20)
   t29 = (v6148 >> (zext<64>(extract<7:0>(v6139)) & 0x3f))
   t30 = (v6162 ^ v6115)
   t31 = (v6155 ^ v6133)
   t32 = (v6182 * v6122)
   t33 = (v6189 ^ v6100)
   t34 = (v6200 ^ v6193)
   t35 = (v6164 | v6202)
   t36 = concat(extract<63:8>(v6193), ((v6249 == 1) ? 0x1 : 0x0))
   t37 = (v6255 ^ v6253)
   t38 = (v6257 * v6253)
   t39 = (v6268 >> 0x3c)
   t40 = (v6277 >> 0x20)
   t41 = (v6279 >> (zext<64>(extract<7:0>(v6270)) & 0x3f))
   t42 = (v6286 ^ v6264)
   t43 = (v6306 * v6253)
   t44 = (v6313 ^ v6100)
   t45 = (v6333 ^ v6326)
   t46 = concat(0x0, ((v6347 == 1) ? 0x1 : 0x0))
   t47 = (v6366 ^ v6364)
   t48 = (v6368 * v6364)
   t49 = (v6379 >> 0x3c)
   t50 = (v6388 >> 0x20)
   t51 = (v6390 >> (zext<64>(extract<7:0>(v6381)) & 0x3f))
   t52 = (v6397 ^ v6375)
   t53 = (v6424 * v6364)
   t54 = (v6431 ^ v6100)
   t55 = (v6435 - v5947)
   t56 = (v6508 + v6458)
   t57 = -(v6714)
   t58 = concat(extract<63:8>(v6193), 0x7)
   t59 = concat(extract<63:8>(v6193), 0xf8)
   t60 = (v7042 * v7016)
   t61 = (v7016 * v7028)
   t62 = (v7148 * v7113)
   t63 = (v7113 * v7134)
   t64 = -(v7372)
   t65 = -(v7386)
   t66 = (v7598 - v7602)
   t67 = (v7612 + v7604)
   t68 = (v7602 + v7622)
   t69 = (v7744 - v7748)
   t70 = (v7758 + v7750)
   t71 = (v7748 + v7770)
   t72 = (v7770 + v7622)
   t73 = -(v7774)
   t74 = -(v7804)
   t75 = (v7842 | v6202)
   t76 = (v7602 - v7851)
   t77 = (v7844 | v6164)
   t78 = concat(extract<63:8>(v7922), ((v7868 == 0) ? 0x1 : 0x0))
   t79 = concat(extract<63:8>(v7922), (((v7868 == 0) ? 0x1 : 0x0) | 0x1))
   t80 = concat(extract<63:8>(v7352), 0x0)
   t81 = concat(extract<63:8>(v7352), 0x1)
   t82 = zext<?>(v7989)
   t83 = -(v8089)
   t84 = (v8079 - v8089)
   t85 = (v10520 ^ v10516)
   t86 = (v10522 * v10516)
   t87 = (v10533 >> 0x3c)
   t88 = (v10542 >> 0x20)
   t89 = (v10544 >> (zext<64>(extract<7:0>(v10535)) & 0x3f))
   t90 = (v10551 ^ v10529)
   t91 = (v10558 * v10516)
   t92 = (v10571 ^ v10569)
   t93 = (v10573 * v10569)
   t94 = (v10584 >> 0x3c)
   t95 = (v10593 >> 0x20)
   t96 = (v10595 >> (zext<64>(extract<7:0>(v10586)) & 0x3f))
   t97 = (v10602 ^ v10580)
   t98 = (v10609 * v10569)
   t99 = (v10565 ^ v10616)
  t100 = (v10661 ^ v10654)
  t101 = concat(0x0, ((v10675 == 0) ? 0x1 : 0x0))
  t102 = (v10692 ^ v10690)
  t103 = (v10694 * v10690)
  t104 = (v10705 >> 0x3c)
  t105 = (v10714 >> 0x20)
  t106 = (v10716 >> (zext<64>(extract<7:0>(v10707)) & 0x3f))
  t107 = (v10723 ^ v10701)
  t108 = (v10730 * v10690)
  t109 = (v10737 ^ v10616)
  t110 = (v10748 ^ v10741)
  t111 = concat(0x0, ((v10762 == 0) ? 0x1 : 0x0))
  t112 = (v10779 ^ v10777)
  t113 = (v10781 * v10777)
  t114 = (v10792 >> 0x3c)
  t115 = (v10801 >> 0x20)
  t116 = (v10803 >> (zext<64>(extract<7:0>(v10794)) & 0x3f))
  t117 = (v10810 ^ v10788)
  t118 = (v10817 * v10777)
  t119 = (v10824 ^ v10616)
  t120 = (v10835 ^ v10828)
  t121 = concat(0x0, ((v10849 == 0) ? 0x1 : 0x0))
  t122 = (v10757 | v10670)
  t123 = (v10864 | v10844)
  t124 = concat(0x0, ((v10883 == 1) ? 0x1 : 0x0))
  t125 = (v10518 ^ v10889)
  t126 = (v10891 * v10889)
  t127 = (v10902 >> 0x3c)
  t128 = (v10911 >> 0x20)
  t129 = (v10913 >> (zext<64>(extract<7:0>(v10904)) & 0x3f))
  t130 = zext<?>(v10927)
  t131 = (v10920 ^ v10898)
  t132 = (v10946 * v10889)
  t133 = (v10953 ^ v10616)
  t134 = (v10983 - v10975)
  t135 = (v10993 + v10985)
  t136 = (v10995 * v10928)
  t137 = (v11003 + v10975)
  t138 = (v11021 ^ v11017)
  t139 = (v11023 * v11017)
  t140 = (v11034 >> 0x3c)
  t141 = (v11043 >> 0x20)
  t142 = (v11045 >> (zext<64>(extract<7:0>(v11036)) & 0x3f))
  t143 = (v11052 ^ v11030)
  t144 = (v11068 ^ v11066)
  t145 = (v11070 * v11066)
  t146 = (v11081 >> 0x3c)
  t147 = (v11090 >> 0x20)
  t148 = (v11092 >> (zext<64>(extract<7:0>(v11083)) & 0x3f))
  t149 = (v11059 * v11017)
  t150 = (v11099 ^ v11077)
  t151 = (v11110 * v11066)
  t152 = (v11117 ^ v11106)
  t153 = (v11130 ^ v11128)
  t154 = (v11132 * v11128)
  t155 = (v11143 >> 0x3c)
  t156 = (v11152 >> 0x20)
  t157 = (v11154 >> (zext<64>(extract<7:0>(v11145)) & 0x3f))
  t158 = (v11168 ^ v11121)
  t159 = (v11161 ^ v11139)
  t160 = (v11190 * v11128)
  t161 = (v11197 ^ v11106)
  t162 = (v11208 ^ v11201)
  t163 = (v11232 ^ v11230)
  t164 = (v11234 * v11230)
  t165 = (v11245 >> 0x3c)
  t166 = (v11254 >> 0x20)
  t167 = (v11256 >> (zext<64>(extract<7:0>(v11247)) & 0x3f))
  t168 = (v11263 ^ v11241)
  t169 = (v11270 * v11230)
  t170 = (v11277 ^ v11106)
  t171 = (v11288 ^ v11281)
  t172 = (v11345 - v11015)
  t173 = (v11374 | v11177)
  t174 = (v11376 | v11297)
  t175 = concat(0x0, ((v11395 == 1) ? 0x1 : 0x0))
  t176 = (v11401 ^ v11399)
  t177 = (v11403 * v11399)
  t178 = (v11414 >> 0x3c)
  t179 = (v11423 >> 0x20)
  t180 = (v11425 >> (zext<64>(extract<7:0>(v11416)) & 0x3f))
  t181 = zext<?>(v11439)
  t182 = (v11432 ^ v11410)
  t183 = (v11458 * v11399)
  t184 = (v11465 ^ v11106)
  t185 = (v11469 - v11015)
  t186 = (v11476 - v11370)
  t187 = (v11507 ^ v11503)
  t188 = (v11509 * v11503)
  t189 = (v11520 >> 0x3c)
  t190 = (v11529 >> 0x20)
  t191 = (v11531 >> (zext<64>(extract<7:0>(v11522)) & 0x3f))
  t192 = (v11545 + v11495)
  t193 = (v11538 ^ v11516)
  t194 = (v11555 * v11503)
  t195 = (v11568 ^ v11566)
  t196 = (v11570 * v11566)
  t197 = (v11581 >> 0x3c)
  t198 = (v11590 >> 0x20)
  t199 = (v11592 >> (zext<64>(extract<7:0>(v11583)) & 0x3f))
  t200 = (v11599 ^ v11577)
  t201 = (v11606 * v11566)
  t202 = (v11562 ^ v11613)
  t203 = (v11624 ^ v11617)
  t204 = (v11635 ^ v11633)
  t205 = (v11637 * v11633)
  t206 = (v11648 >> 0x3c)
  t207 = (v11657 >> 0x20)
  t208 = (v11659 >> (zext<64>(extract<7:0>(v11650)) & 0x3f))
  t209 = (v11666 ^ v11644)
  t210 = (v11673 * v11633)
  t211 = (v11680 ^ v11613)
  t212 = (v11691 ^ v11684)
  t213 = (v11547 * v11440)
  t214 = (v11370 + v11700)
  t215 = (v11717 + v11347)
  t216 = (v11727 - v11719)
  t217 = (v11693 | v11626)
  t218 = concat(extract<63:8>(v11626), ((v11759 == 1) ? 0x1 : 0x0))
  t219 = (v11765 ^ v11763)
  t220 = (v11767 * v11763)
  t221 = (v11778 >> 0x3c)
  t222 = (v11787 >> 0x20)
  t223 = (v11789 >> (zext<64>(extract<7:0>(v11780)) & 0x3f))
  t224 = concat(extract<63:8>(v11626), (((v11759 == 1) ? 0x1 : 0x0) & 0x1))
  t225 = (v11796 ^ v11774)
  t226 = (v11827 * v11763)
  t227 = (v11834 ^ v11613)
  t228 = concat(0x0, ((v11853 == 1) ? 0x1 : 0x0))
  t229 = zext<?>(v11860)
  t230 = zext<?>(v11863)
  t231 = (v11505 ^ v11873)
  t232 = (v11875 * v11873)
  t233 = (v11886 >> 0x3c)
  t234 = (v11895 >> 0x20)
  t235 = (v11897 >> (zext<64>(extract<7:0>(v11888)) & 0x3f))
  t236 = (v11904 ^ v11882)
  t237 = (v11911 * v11873)
  t238 = (v11918 ^ v11613)
  t239 = (v11940 - v11015)
  t240 = (v11942 - v11370)
  t241 = (v11950 - v11700)
  t242 = (v11958 - v11750)
  t243 = (v11974 + v11966)
  t244 = (v11719 + v8539)
  t245 = (v11984 + v11750)
  t246 = (v12000 + v11992)
  t247 = (v11976 * v11871)
  t248 = (v12002 + v12010)
  t249 = (v12037 * v12039)
  t250 = (v12045 * v12041)
  t251 = (v12051 * v12041)
  t252 = (v12053 - v12039)
  t253 = (v12065 + v12073)
  t254 = (v12095 + v12073)
  t255 = (v12097 - v12091)
  t256 = (v12105 * v12113)
  t257 = (v12132 + v12073)
  t258 = (v12140 - v12091)
  t259 = (v12148 - v12115)
  t260 = (v12164 + v12156)
  t261 = (v12176 + v12073)
  t262 = (v12180 - v12091)
  t263 = (v12194 - v12115)
  t264 = (v12202 - v12190)
  t265 = (v12218 + v12210)
  t266 = (v12047 + v12039)
  t267 = (v12228 + v12091)
  t268 = (v12236 + v12115)
  t269 = (v12244 + v12190)
  t270 = (v12220 * v12014)
  t271 = (v12252 + v12262)
  t272 = (v12274 | v10677)
  t273 = (v12283 | v12276)
  t274 = (v12301 * v12303)
  t275 = (v12309 | v12089)
  t276 = (v12292 | v12311)
  t277 = (v12325 * v12303)
  t278 = (v12337 * v12329)
  t279 = (v12339 + v12305)
  t280 = (v12329 * v12299)
  t281 = (v12335 * v12333)
  t282 = (v12351 + v12355)
  t283 = zext<?>(v12367)
  t284 = (v12370 * v12368)
  t285 = (v12359 + v12368)
  t286 = (v12372 + v12359)
  t287 = (v12378 - v12386)
  t288 = (v12386 + v12343)
  t289 = (v12390 * v12260)
  t290 = (v12398 + v12406)
  t291 = (v12447 | v12188)
  t292 = (v12467 | v12035)
  t293 = (v12469 | v12260)
  t294 = (v12489 | v12449)
  t295 = (v12496 * v12439)
  t296 = (v12509 + v12503)
  t297 = (v12525 | v12260)
  t298 = (v12327 | v12527)
  t299 = (v12552 * v12534)
  t300 = (v12558 + v12554)
  t301 = (v12560 * v8763)
  t302 = (v12572 | v11210)
  t303 = (v12583 - v12581)
  t304 = (v12574 | v11170)
  t305 = concat(extract<63:8>(v12568), ((v12618 == 0) ? 0x1 : 0x0))
  t306 = concat(extract<63:8>(v12568), (((v12618 == 0) ? 0x1 : 0x0) & 0x7e))
  t307 = (v12704 * v12706)
  t308 = (v12725 - v12706)
  t309 = (v12735 * v12712)
  t310 = (v12727 + v12737)
  t311 = (v12751 * v12706)
  t312 = (v12753 + v12737)
  t313 = (v12807 * v12815)
  t314 = (v12817 + v12793)
  t315 = (v12829 | v12527)
  t316 = (v12749 * v12311)
  t317 = (v12757 - v12843)
  t318 = (v12858 * v12527)
  t319 = -(v12821)
  t320 = (v12889 * v12527)
  t321 = zext<?>(v12913)
  t322 = (v12527 | v12914)
  t323 = (v12916 * v12585)
  t324 = (v12923 + v8906)
  t325 = (v12836 * v12960)
  t326 = (v12974 + v12968)
  t327 = (v13035 * v12311)
  t328 = -(v13043)
  t329 = (v13055 + v13087)
  t330 = (v13272 | v13107)
  t331 = (v13264 * v13274)
  t332 = (v13304 * v12708)
  t333 = (v13306 + v8841)
  t334 = (v13310 + v12843)
  t335 = (v12866 + v13318)
  t336 = (v13345 + v12870)
  t337 = (v13366 * v12534)
  t338 = (v13372 + v13368)
  t339 = (v13374 * v8880)
  t340 = (v13397 * v13399)
  t341 = (v13399 - v13405)
  t342 = (v12914 | v13085)
  t343 = (v13417 * v13407)
  t344 = (v13401 - v13405)
  t345 = (v13428 - v13424)
  t346 = (v13436 * v13107)
  t347 = (v13444 + v13424)
  t348 = (v13448 + v13405)
  t349 = (v13483 + v10957)
  t350 = (v13491 * v13250)
  t351 = (v13529 * v13250)
  t352 = (v13503 * v13541)
  t353 = (v13547 * v13543)
  t354 = (v13553 * v13543)
  t355 = (v13549 + v13541)
  t356 = (v13555 - v13541)
  t357 = (v13584 + v13567)
  t358 = (v13559 + v13596)
  t359 = (v13567 - v13596)
  t360 = (v13618 + v13608)
  t361 = (v13626 * v13634)
  t362 = (v13600 + v13636)
  t363 = (v13608 - v13636)
  t364 = (v13640 + v13680)
  t365 = (v13672 - v13680)
  t366 = (v13692 * v13107)
  t367 = (v13702 + v13684)
  t368 = (v13477 - v13499)
  t369 = (v13741 + v13733)
  t370 = (v13733 + v11922)
  t371 = (v13751 - v13759)
  t372 = (v13771 + v13763)
  t373 = (v13781 + v13499)
  t374 = (v13789 + v13759)
  t375 = (v13805 + v13797)
  t376 = (v13773 * v13700)
  t377 = (v13807 + v13815)
  t378 = (v13519 - v13537)
  t379 = (v13846 + v13838)
  t380 = (v13838 - v13856)
  t381 = (v13868 + v13860)
  t382 = (v13870 * v13634)
  t383 = (v13860 - v13878)
  t384 = (v13890 + v13882)
  t385 = (v13882 - v13900)
  t386 = (v13912 + v13904)
  t387 = (v13914 * v13700)
  t388 = (v13934 + v13537)
  t389 = (v13942 + v13856)
  t390 = (v13950 + v13878)
  t391 = (v13958 + v13900)
  t392 = (v13966 + v13922)
  t393 = (v13982 + v13974)
  t394 = (v13984 + v12016)
  t395 = (v14230 * v14228)
  t396 = (v14236 >> 0x20)
  t397 = (v14245 >> 0x3c)
  t398 = (v14238 >> (zext<64>(extract<7:0>(v14247)) & 0x3f))
  t399 = (v14254 ^ v14232)
  t400 = (v14263 * v14228)
  t401 = (v14270 ^ v14082)
  t402 = (v14292 * v14285)
  t403 = (v14298 ^ v14261)
  t404 = concat(extract<63:8>(v14300), 0x0)
  t405 = concat(extract<63:8>(v14300), 0x8)
  t406 = extract<63:56>(v2048)
  t407 = extract<55:48>(v2048)
  t408 = extract<47:40>(v2048)
  t409 = extract<39:32>(v2048)
  t410 = extract<31:24>(v2048)
  t411 = extract<23:16>(v2048)
  t412 = extract<15:8>(v2048)
  t413 = extract<63:56>(v2050)
  t414 = extract<55:48>(v2050)
  t415 = extract<47:40>(v2050)
  t416 = extract<39:32>(v2050)
  t417 = extract<31:24>(v2050)
  t418 = extract<23:16>(v2050)
  t419 = extract<15:8>(v2050)
  t420 = extract<63:56>(v2054)
  t421 = extract<55:48>(v2054)
  t422 = extract<47:40>(v2054)
  t423 = extract<39:32>(v2054)
  t424 = extract<31:24>(v2054)
  t425 = extract<23:16>(v2054)
  t426 = extract<15:8>(v2054)
  t427 = extract<63:56>(v2058)
  t428 = extract<55:48>(v2058)
  t429 = extract<47:40>(v2058)
  t430 = extract<39:32>(v2058)
  t431 = extract<31:24>(v2058)
  t432 = extract<23:16>(v2058)
  t433 = extract<15:8>(v2058)
  t434 = extract<63:56>(v2056)
  t435 = extract<55:48>(v2056)
  t436 = extract<47:40>(v2056)
  t437 = extract<39:32>(v2056)
  t438 = extract<31:24>(v2056)
  t439 = extract<23:16>(v2056)
  t440 = extract<15:8>(v2056)
  t441 = extract<63:56>(v2051)
  t442 = extract<55:48>(v2051)
  t443 = extract<47:40>(v2051)
  t444 = extract<39:32>(v2051)
  t445 = extract<31:24>(v2051)
  t446 = extract<23:16>(v2051)
  t447 = extract<15:8>(v2051)
  t448 = extract<63:56>(v2053)
  t449 = extract<55:48>(v2053)
  t450 = extract<47:40>(v2053)
  t451 = extract<39:32>(v2053)
  t452 = extract<31:24>(v2053)
  t453 = extract<23:16>(v2053)
  t454 = extract<15:8>(v2053)
  t455 = extract<63:56>(v2055)
  t456 = extract<55:48>(v2055)
  t457 = extract<47:40>(v2055)
  t458 = extract<39:32>(v2055)
  t459 = extract<31:24>(v2055)
  t460 = extract<23:16>(v2055)
  t461 = extract<15:8>(v2055)
  t462 = extract<63:56>(v2057)
  t463 = extract<55:48>(v2057)
  t464 = extract<47:40>(v2057)
  t465 = extract<39:32>(v2057)
  t466 = extract<31:24>(v2057)
  t467 = extract<23:16>(v2057)
  t468 = extract<15:8>(v2057)
  t469 = extract<63:56>(v2403)
  t470 = extract<55:48>(v2403)
  t471 = extract<47:40>(v2403)
  t472 = extract<39:32>(v2403)
  t473 = extract<31:24>(v2403)
  t474 = extract<23:16>(v2403)
  t475 = extract<15:8>(v2403)
  t476 = extract<63:56>(v2059)
  t477 = extract<55:48>(v2059)
  t478 = extract<47:40>(v2059)
  t479 = extract<39:32>(v2059)
  t480 = extract<31:24>(v2059)
  t481 = extract<23:16>(v2059)
  t482 = extract<15:8>(v2059)
  t483 = extract<63:56>(v2049)
  t484 = extract<55:48>(v2049)
  t485 = extract<47:40>(v2049)
  t486 = extract<39:32>(v2049)
  t487 = extract<31:24>(v2049)
  t488 = extract<23:16>(v2049)
  t489 = extract<15:8>(v2049)
  t490 = extract<63:56>(v2805)
  t491 = extract<55:48>(v2805)
  t492 = extract<47:40>(v2805)
  t493 = extract<39:32>(v2805)
  t494 = extract<31:24>(v2805)
  t495 = extract<23:16>(v2805)
  t496 = extract<15:8>(v2805)
  t497 = extract<63:56>(v2818)
  t498 = extract<55:48>(v2818)
  t499 = extract<47:40>(v2818)
  t500 = extract<39:32>(v2818)
  t501 = extract<31:24>(v2818)
  t502 = extract<23:16>(v2818)
  t503 = extract<15:8>(v2818)
  t504 = extract<63:56>(v2831)
  t505 = extract<55:48>(v2831)
  t506 = extract<47:40>(v2831)
  t507 = extract<39:32>(v2831)
  t508 = extract<31:24>(v2831)
  t509 = extract<23:16>(v2831)
  t510 = extract<15:8>(v2831)
  t511 = extract<63:56>(v2921)
  t512 = extract<55:48>(v2921)
  t513 = extract<47:40>(v2921)
  t514 = extract<39:32>(v2921)
  t515 = extract<31:24>(v2921)
  t516 = extract<23:16>(v2921)
  t517 = extract<15:8>(v2921)
  t518 = extract<63:56>(v2966)
  t519 = extract<55:48>(v2966)
  t520 = extract<47:40>(v2966)
  t521 = extract<39:32>(v2966)
  t522 = extract<31:24>(v2966)
  t523 = extract<23:16>(v2966)
  t524 = extract<15:8>(v2966)
  t525 = extract<63:56>(v3011)
  t526 = extract<55:48>(v3011)
  t527 = extract<47:40>(v3011)
  t528 = extract<39:32>(v3011)
  t529 = extract<31:24>(v3011)
  t530 = extract<23:16>(v3011)
  t531 = extract<15:8>(v3011)
  t532 = extract<63:56>(v3024)
  t533 = extract<55:48>(v3024)
  t534 = extract<47:40>(v3024)
  t535 = extract<39:32>(v3024)
  t536 = extract<31:24>(v3024)
  t537 = extract<23:16>(v3024)
  t538 = extract<15:8>(v3024)
  t539 = extract<63:56>(v3037)
  t540 = extract<55:48>(v3037)
  t541 = extract<47:40>(v3037)
  t542 = extract<39:32>(v3037)
  t543 = extract<31:24>(v3037)
  t544 = extract<23:16>(v3037)
  t545 = extract<15:8>(v3037)
  t546 = extract<63:56>(v3050)
  t547 = extract<55:48>(v3050)
  t548 = extract<47:40>(v3050)
  t549 = extract<39:32>(v3050)
  t550 = extract<31:24>(v3050)
  t551 = extract<23:16>(v3050)
  t552 = extract<15:8>(v3050)
  t553 = extract<63:56>(v6164)
  t554 = extract<55:48>(v6164)
  t555 = extract<47:40>(v6164)
  t556 = extract<39:32>(v6164)
  t557 = extract<31:24>(v6164)
  t558 = extract<23:16>(v6164)
  t559 = extract<15:8>(v6164)
  t560 = extract<63:56>(v6202)
  t561 = extract<55:48>(v6202)
  t562 = extract<47:40>(v6202)
  t563 = extract<39:32>(v6202)
  t564 = extract<31:24>(v6202)
  t565 = extract<23:16>(v6202)
  t566 = extract<15:8>(v6202)
  t567 = extract<63:56>(v6342)
  t568 = extract<55:48>(v6342)
  t569 = extract<47:40>(v6342)
  t570 = extract<39:32>(v6342)
  t571 = extract<31:24>(v6342)
  t572 = extract<23:16>(v6342)
  t573 = extract<15:8>(v6342)
  t574 = extract<63:56>(v6945)
  t575 = extract<55:48>(v6945)
  t576 = extract<47:40>(v6945)
  t577 = extract<39:32>(v6945)
  t578 = extract<31:24>(v6945)
  t579 = extract<23:16>(v6945)
  t580 = extract<15:8>(v6945)
  t581 = extract<63:56>(v7092)
  t582 = extract<55:48>(v7092)
  t583 = extract<47:40>(v7092)
  t584 = extract<39:32>(v7092)
  t585 = extract<31:24>(v7092)
  t586 = extract<23:16>(v7092)
  t587 = extract<15:8>(v7092)
  t588 = extract<63:56>(v7198)
  t589 = extract<55:48>(v7198)
  t590 = extract<47:40>(v7198)
  t591 = extract<39:32>(v7198)
  t592 = extract<31:24>(v7198)
  t593 = extract<23:16>(v7198)
  t594 = extract<15:8>(v7198)
  t595 = extract<63:56>(v7885)
  t596 = extract<55:48>(v7885)
  t597 = extract<47:40>(v7885)
  t598 = extract<39:32>(v7885)
  t599 = extract<31:24>(v7885)
  t600 = extract<23:16>(v7885)
  t601 = extract<15:8>(v7885)
  t602 = extract<63:56>(v7352)
  t603 = extract<55:48>(v7352)
  t604 = extract<47:40>(v7352)
  t605 = extract<39:32>(v7352)
  t606 = extract<31:24>(v7352)
  t607 = extract<23:16>(v7352)
  t608 = extract<15:8>(v7352)
  t609 = extract<63:56>(v7909)
  t610 = extract<55:48>(v7909)
  t611 = extract<47:40>(v7909)
  t612 = extract<39:32>(v7909)
  t613 = extract<31:24>(v7909)
  t614 = extract<23:16>(v7909)
  t615 = extract<15:8>(v7909)
  t616 = extract<63:56>(v7922)
  t617 = extract<55:48>(v7922)
  t618 = extract<47:40>(v7922)
  t619 = extract<39:32>(v7922)
  t620 = extract<31:24>(v7922)
  t621 = extract<23:16>(v7922)
  t622 = extract<15:8>(v7922)
  t623 = extract<63:56>(v7470)
  t624 = extract<55:48>(v7470)
  t625 = extract<47:40>(v7470)
  t626 = extract<39:32>(v7470)
  t627 = extract<31:24>(v7470)
  t628 = extract<23:16>(v7470)
  t629 = extract<15:8>(v7470)
  t630 = extract<63:56>(v7834)
  t631 = extract<55:48>(v7834)
  t632 = extract<47:40>(v7834)
  t633 = extract<39:32>(v7834)
  t634 = extract<31:24>(v7834)
  t635 = extract<23:16>(v7834)
  t636 = extract<15:8>(v7834)
  t637 = (((v7868 == 0) ? 0x1 : 0x0) | 0x1)
  t638 = zext<?>(v7988)
  t639 = extract<63:56>(v8056)
  t640 = extract<55:48>(v8056)
  t641 = extract<47:40>(v8056)
  t642 = extract<39:32>(v8056)
  t643 = extract<31:24>(v8056)
  t644 = extract<23:16>(v8056)
  t645 = extract<15:8>(v8056)
  t646 = extract<63:56>(v8151)
  t647 = extract<55:48>(v8151)
  t648 = extract<47:40>(v8151)
  t649 = extract<39:32>(v8151)
  t650 = extract<31:24>(v8151)
  t651 = extract<23:16>(v8151)
  t652 = extract<15:8>(v8151)
  t653 = extract<63:56>(v8512)
  t654 = extract<55:48>(v8512)
  t655 = extract<47:40>(v8512)
  t656 = extract<39:32>(v8512)
  t657 = extract<31:24>(v8512)
  t658 = extract<23:16>(v8512)
  t659 = extract<15:8>(v8512)
  t660 = extract<63:56>(v8552)
  t661 = extract<55:48>(v8552)
  t662 = extract<47:40>(v8552)
  t663 = extract<39:32>(v8552)
  t664 = extract<31:24>(v8552)
  t665 = extract<23:16>(v8552)
  t666 = extract<15:8>(v8552)
  t667 = extract<63:56>(v8746)
  t668 = extract<55:48>(v8746)
  t669 = extract<47:40>(v8746)
  t670 = extract<39:32>(v8746)
  t671 = extract<31:24>(v8746)
  t672 = extract<23:16>(v8746)
  t673 = extract<15:8>(v8746)
  t674 = extract<63:56>(v8763)
  t675 = extract<55:48>(v8763)
  t676 = extract<47:40>(v8763)
  t677 = extract<39:32>(v8763)
  t678 = extract<31:24>(v8763)
  t679 = extract<23:16>(v8763)
  t680 = extract<15:8>(v8763)
  t681 = extract<63:56>(v8776)
  t682 = extract<55:48>(v8776)
  t683 = extract<47:40>(v8776)
  t684 = extract<39:32>(v8776)
  t685 = extract<31:24>(v8776)
  t686 = extract<23:16>(v8776)
  t687 = extract<15:8>(v8776)
  t688 = extract<63:56>(v8802)
  t689 = extract<55:48>(v8802)
  t690 = extract<47:40>(v8802)
  t691 = extract<39:32>(v8802)
  t692 = extract<31:24>(v8802)
  t693 = extract<23:16>(v8802)
  t694 = extract<15:8>(v8802)
  t695 = extract<63:56>(v8828)
  t696 = extract<55:48>(v8828)
  t697 = extract<47:40>(v8828)
  t698 = extract<39:32>(v8828)
  t699 = extract<31:24>(v8828)
  t700 = extract<23:16>(v8828)
  t701 = extract<15:8>(v8828)
  t702 = extract<63:56>(v8841)
  t703 = extract<55:48>(v8841)
  t704 = extract<47:40>(v8841)
  t705 = extract<39:32>(v8841)
  t706 = extract<31:24>(v8841)
  t707 = extract<23:16>(v8841)
  t708 = extract<15:8>(v8841)
  t709 = extract<63:56>(v8854)
  t710 = extract<55:48>(v8854)
  t711 = extract<47:40>(v8854)
  t712 = extract<39:32>(v8854)
  t713 = extract<31:24>(v8854)
  t714 = extract<23:16>(v8854)
  t715 = extract<15:8>(v8854)
  t716 = extract<63:56>(v8880)
  t717 = extract<55:48>(v8880)
  t718 = extract<47:40>(v8880)
  t719 = extract<39:32>(v8880)
  t720 = extract<31:24>(v8880)
  t721 = extract<23:16>(v8880)
  t722 = extract<15:8>(v8880)
  t723 = extract<63:56>(v8893)
  t724 = extract<55:48>(v8893)
  t725 = extract<47:40>(v8893)
  t726 = extract<39:32>(v8893)
  t727 = extract<31:24>(v8893)
  t728 = extract<23:16>(v8893)
  t729 = extract<15:8>(v8893)
  t730 = extract<63:56>(v8906)
  t731 = extract<55:48>(v8906)
  t732 = extract<47:40>(v8906)
  t733 = extract<39:32>(v8906)
  t734 = extract<31:24>(v8906)
  t735 = extract<23:16>(v8906)
  t736 = extract<15:8>(v8906)
  t737 = extract<63:56>(v9295)
  t738 = extract<55:48>(v9295)
  t739 = extract<47:40>(v9295)
  t740 = extract<39:32>(v9295)
  t741 = extract<31:24>(v9295)
  t742 = extract<23:16>(v9295)
  t743 = extract<15:8>(v9295)
  t744 = (extract<31:0>(v10887) & 0x1)
  t745 = extract<63:56>(v10928)
  t746 = extract<55:48>(v10928)
  t747 = extract<47:40>(v10928)
  t748 = extract<39:32>(v10928)
  t749 = extract<31:24>(v10927)
  t750 = extract<23:16>(v10927)
  t751 = extract<15:8>(v10927)
  t752 = extract<63:56>(v10957)
  t753 = extract<55:48>(v10957)
  t754 = extract<47:40>(v10957)
  t755 = extract<39:32>(v10957)
  t756 = extract<31:24>(v10957)
  t757 = extract<23:16>(v10957)
  t758 = extract<15:8>(v10957)
  t759 = extract<63:56>(v11170)
  t760 = extract<55:48>(v11170)
  t761 = extract<47:40>(v11170)
  t762 = extract<39:32>(v11170)
  t763 = extract<31:24>(v11170)
  t764 = extract<23:16>(v11170)
  t765 = extract<15:8>(v11170)
  t766 = extract<63:56>(v11210)
  t767 = extract<55:48>(v11210)
  t768 = extract<47:40>(v11210)
  t769 = extract<39:32>(v11210)
  t770 = extract<31:24>(v11210)
  t771 = extract<23:16>(v11210)
  t772 = extract<15:8>(v11210)
  t773 = extract<63:56>(v11290)
  t774 = extract<55:48>(v11290)
  t775 = extract<47:40>(v11290)
  t776 = extract<39:32>(v11290)
  t777 = extract<31:24>(v11290)
  t778 = extract<23:16>(v11290)
  t779 = extract<15:8>(v11290)
  t780 = (extract<31:0>(v11397) & 0x1)
  t781 = extract<63:56>(v11440)
  t782 = extract<55:48>(v11440)
  t783 = extract<47:40>(v11440)
  t784 = extract<39:32>(v11440)
  t785 = extract<31:24>(v11439)
  t786 = extract<23:16>(v11439)
  t787 = extract<15:8>(v11439)
  t788 = extract<63:56>(v11015)
  t789 = extract<55:48>(v11015)
  t790 = extract<47:40>(v11015)
  t791 = extract<39:32>(v11015)
  t792 = extract<31:24>(v11015)
  t793 = extract<23:16>(v11015)
  t794 = extract<15:8>(v11015)
  t795 = (v11838 - v11845)
  t796 = (((v11759 == 1) ? 0x1 : 0x0) & 0x1)
  t797 = zext<?>(v11859)
  t798 = (extract<31:0>(v11857) & v11860)
  t799 = extract<63:56>(v11922)
  t800 = extract<55:48>(v11922)
  t801 = extract<47:40>(v11922)
  t802 = extract<39:32>(v11922)
  t803 = extract<31:24>(v11922)
  t804 = extract<23:16>(v11922)
  t805 = extract<15:8>(v11922)
  t806 = extract<63:56>(v12016)
  t807 = extract<55:48>(v12016)
  t808 = extract<47:40>(v12016)
  t809 = extract<39:32>(v12016)
  t810 = extract<31:24>(v12016)
  t811 = extract<23:16>(v12016)
  t812 = extract<15:8>(v12016)
  t813 = extract<31:0>(v8828)
  t814 = extract<63:56>(v12449)
  t815 = extract<55:48>(v12449)
  t816 = extract<47:40>(v12449)
  t817 = extract<39:32>(v12449)
  t818 = extract<31:24>(v12449)
  t819 = extract<23:16>(v12449)
  t820 = extract<15:8>(v12449)
  t821 = extract<63:56>(v12260)
  t822 = extract<55:48>(v12260)
  t823 = extract<47:40>(v12260)
  t824 = extract<39:32>(v12260)
  t825 = extract<31:24>(v11863)
  t826 = extract<23:16>(v11863)
  t827 = extract<15:8>(v11863)
  t828 = extract<63:56>(v12534)
  t829 = extract<55:48>(v12534)
  t830 = extract<47:40>(v12534)
  t831 = extract<39:32>(v12534)
  t832 = extract<31:24>(v12534)
  t833 = extract<23:16>(v12534)
  t834 = extract<15:8>(v12534)
  t835 = extract<63:56>(v12622)
  t836 = extract<55:48>(v12622)
  t837 = extract<47:40>(v12622)
  t838 = extract<39:32>(v12622)
  t839 = extract<31:24>(v12622)
  t840 = extract<23:16>(v12622)
  t841 = extract<15:8>(v12622)
  t842 = extract<63:56>(v12266)
  t843 = extract<55:48>(v12266)
  t844 = extract<47:40>(v12266)
  t845 = extract<39:32>(v12266)
  t846 = extract<31:24>(v12266)
  t847 = extract<23:16>(v12266)
  t848 = extract<15:8>(v12266)
  t849 = extract<63:56>(v12410)
  t850 = extract<55:48>(v12410)
  t851 = extract<47:40>(v12410)
  t852 = extract<39:32>(v12410)
  t853 = extract<31:24>(v12410)
  t854 = extract<23:16>(v12410)
  t855 = extract<15:8>(v12410)
  t856 = extract<63:56>(v12517)
  t857 = extract<55:48>(v12517)
  t858 = extract<47:40>(v12517)
  t859 = extract<39:32>(v12517)
  t860 = extract<31:24>(v12517)
  t861 = extract<23:16>(v12517)
  t862 = extract<15:8>(v12517)
  t863 = extract<63:56>(v12568)
  t864 = extract<55:48>(v12568)
  t865 = extract<47:40>(v12568)
  t866 = extract<39:32>(v12568)
  t867 = extract<31:24>(v12568)
  t868 = extract<23:16>(v12568)
  t869 = extract<15:8>(v12568)
  t870 = extract<63:56>(v12708)
  t871 = extract<55:48>(v12708)
  t872 = extract<47:40>(v12708)
  t873 = extract<39:32>(v12708)
  t874 = extract<31:24>(v12708)
  t875 = extract<23:16>(v12708)
  t876 = extract<15:8>(v12708)
  t877 = extract<63:56>(v12843)
  t878 = extract<55:48>(v12843)
  t879 = extract<47:40>(v12843)
  t880 = extract<39:32>(v12843)
  t881 = extract<31:24>(v12843)
  t882 = extract<23:16>(v12843)
  t883 = extract<15:8>(v12843)
  t884 = extract<63:56>(v12870)
  t885 = extract<55:48>(v12870)
  t886 = extract<47:40>(v12870)
  t887 = extract<39:32>(v12870)
  t888 = extract<31:24>(v12870)
  t889 = extract<23:16>(v12870)
  t890 = extract<15:8>(v12870)
  t891 = extract<63:56>(v12897)
  t892 = extract<55:48>(v12897)
  t893 = extract<47:40>(v12897)
  t894 = extract<39:32>(v12897)
  t895 = extract<31:24>(v12897)
  t896 = extract<23:16>(v12897)
  t897 = extract<15:8>(v12897)
  t898 = (((v12618 == 0) ? 0x1 : 0x0) & 0x7e)
  t899 = zext<?>(v12912)
  t900 = extract<63:56>(v12927)
  t901 = extract<55:48>(v12927)
  t902 = extract<47:40>(v12927)
  t903 = extract<39:32>(v12927)
  t904 = extract<31:24>(v12927)
  t905 = extract<23:16>(v12927)
  t906 = extract<15:8>(v12927)
  t907 = extract<63:56>(v12982)
  t908 = extract<55:48>(v12982)
  t909 = extract<47:40>(v12982)
  t910 = extract<39:32>(v12982)
  t911 = extract<31:24>(v12982)
  t912 = extract<23:16>(v12982)
  t913 = extract<15:8>(v12982)
  t914 = extract<63:56>(v13113)
  t915 = extract<55:48>(v13113)
  t916 = extract<47:40>(v13113)
  t917 = extract<39:32>(v13113)
  t918 = extract<31:24>(v13113)
  t919 = extract<23:16>(v13113)
  t920 = extract<15:8>(v13113)
  t921 = extract<63:56>(v13285)
  t922 = extract<55:48>(v13285)
  t923 = extract<47:40>(v13285)
  t924 = extract<39:32>(v13285)
  t925 = extract<31:24>(v13285)
  t926 = extract<23:16>(v13285)
  t927 = extract<15:8>(v13285)
  t928 = extract<63:56>(v13326)
  t929 = extract<55:48>(v13326)
  t930 = extract<47:40>(v13326)
  t931 = extract<39:32>(v13326)
  t932 = extract<31:24>(v13326)
  t933 = extract<23:16>(v13326)
  t934 = extract<15:8>(v13326)
  t935 = extract<63:56>(v13347)
  t936 = extract<55:48>(v13347)
  t937 = extract<47:40>(v13347)
  t938 = extract<39:32>(v13347)
  t939 = extract<31:24>(v13347)
  t940 = extract<23:16>(v13347)
  t941 = extract<15:8>(v13347)
  t942 = extract<63:56>(v13382)
  t943 = extract<55:48>(v13382)
  t944 = extract<47:40>(v13382)
  t945 = extract<39:32>(v13382)
  t946 = extract<31:24>(v13382)
  t947 = extract<23:16>(v13382)
  t948 = extract<15:8>(v13382)
  t949 = extract<63:56>(v13456)
  t950 = extract<55:48>(v13456)
  t951 = extract<47:40>(v13456)
  t952 = extract<39:32>(v13456)
  t953 = extract<31:24>(v13456)
  t954 = extract<23:16>(v13456)
  t955 = extract<15:8>(v13456)
  t956 = extract<63:56>(v13706)
  t957 = extract<55:48>(v13706)
  t958 = extract<47:40>(v13706)
  t959 = extract<39:32>(v13706)
  t960 = extract<31:24>(v13706)
  t961 = extract<23:16>(v13706)
  t962 = extract<15:8>(v13706)
  t963 = extract<63:56>(v13819)
  t964 = extract<55:48>(v13819)
  t965 = extract<47:40>(v13819)
  t966 = extract<39:32>(v13819)
  t967 = extract<31:24>(v13819)
  t968 = extract<23:16>(v13819)
  t969 = extract<15:8>(v13819)
  t970 = extract<63:56>(v14062)
  t971 = extract<55:48>(v14062)
  t972 = extract<47:40>(v14062)
  t973 = extract<39:32>(v14062)
  t974 = extract<31:24>(v14062)
  t975 = extract<23:16>(v14062)
  t976 = extract<15:8>(v14062)
  t977 = extract<63:56>(v14038)
  t978 = extract<55:48>(v14038)
  t979 = extract<47:40>(v14038)
  t980 = extract<39:32>(v14038)
  t981 = extract<31:24>(v14038)
  t982 = extract<23:16>(v14038)
  t983 = extract<15:8>(v14038)
  t984 = extract<63:56>(v14060)
  t985 = extract<55:48>(v14060)
  t986 = extract<47:40>(v14060)
  t987 = extract<39:32>(v14060)
  t988 = extract<31:24>(v14060)
  t989 = extract<23:16>(v14060)
  t990 = extract<15:8>(v14060)
  t991 = extract<63:56>(v14036)
  t992 = extract<55:48>(v14036)
  t993 = extract<47:40>(v14036)
  t994 = extract<39:32>(v14036)
  t995 = extract<31:24>(v14036)
  t996 = extract<23:16>(v14036)
  t997 = extract<15:8>(v14036)
  t998 = extract<63:56>(v14046)
  t999 = extract<55:48>(v14046)
  t1000 = extract<47:40>(v14046)
  t1001 = extract<39:32>(v14046)
  t1002 = extract<31:24>(v14046)
  t1003 = extract<23:16>(v14046)
  t1004 = extract<15:8>(v14046)
  t1005 = extract<63:56>(v14078)
  t1006 = extract<55:48>(v14078)
  t1007 = extract<47:40>(v14078)
  t1008 = extract<39:32>(v14078)
  t1009 = extract<31:24>(v14078)
  t1010 = extract<23:16>(v14078)
  t1011 = extract<15:8>(v14078)
  t1012 = extract<63:56>(v14068)
  t1013 = extract<55:48>(v14068)
  t1014 = extract<47:40>(v14068)
  t1015 = extract<39:32>(v14068)
  t1016 = extract<31:24>(v14068)
  t1017 = extract<23:16>(v14068)
  t1018 = extract<15:8>(v14068)
  t1019 = extract<63:56>(v14076)
  t1020 = extract<55:48>(v14076)
  t1021 = extract<47:40>(v14076)
  t1022 = extract<39:32>(v14076)
  t1023 = extract<31:24>(v14076)
  t1024 = extract<23:16>(v14076)
  t1025 = extract<15:8>(v14076)
  t1026 = extract<31:24>(v14032)
  t1027 = extract<23:16>(v14032)
  t1028 = extract<15:8>(v14032)
  t1029 = extract<7:0>(v14032)
  t1030 = extract<31:0>(v14032)
  t1031 = extract<63:56>(v14026)
  t1032 = extract<55:48>(v14026)
  t1033 = extract<47:40>(v14026)
  t1034 = extract<39:32>(v14026)
  t1035 = extract<31:24>(v14026)
  t1036 = extract<23:16>(v14026)
  t1037 = extract<15:8>(v14026)
  t1038 = extract<63:56>(v14082)
  t1039 = extract<55:48>(v14082)
  t1040 = extract<47:40>(v14082)
  t1041 = extract<39:32>(v14082)
  t1042 = extract<31:24>(v14082)
  t1043 = extract<23:16>(v14082)
  t1044 = extract<15:8>(v14082)
  t1045 = extract<63:56>(v14300)
  t1046 = extract<55:48>(v14300)
  t1047 = extract<47:40>(v14300)
  t1048 = extract<39:32>(v14300)
  t1049 = extract<31:24>(v14300)
  t1050 = extract<23:16>(v14300)
  t1051 = extract<15:8>(v14300)
  t1052 = (v14300 - 0x40)
  t1053 = (v14300 - 0x320)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14132fab1: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412a7efb: mov rbp, rsp
    rbp = v2770;

    // 0x1412a7f05: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1412a7f10: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412a7f19: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412a7f25: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1412a7f31: mov rsi, qword ptr [r12 + 0x198]
    rsi = v2731;

    // 0x1412a7f64: mov rdi, rcx
    rdi = v2893;

    // 0x1412a7f86: imul r8, rdx
    r8 = t1;

    // 0x1412a7f9f: mov rax, r8
    rax = v2921;

    // 0x1412a7fa2: sub rax, rdx
    rax = t2;

    // 0x1412a7fa5: add rcx, rax
    rcx = t3;

    // 0x1412a7fa8: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x1412a7fb5: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x1412a7fbd: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1412a7fcc: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x1412a7fdb: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x1412a7fea: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1412a7ff9: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x1412a8008: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x1412a8028: mov rdx, rsi
    rdx = v2844;

    // 0x1412a8039: mov rdi, rcx
    rdi = v3078;

    // 0x1412a803c: mov r13, rcx
    r13 = v3078;

    // 0x1412a804c: mov r9, rbx
    r9 = v3063;

    // 0x1412a804f: xor r9, r8
    r9 = v3109;

    // 0x1412a8056: mov rcx, r9
    rcx = v3120;

    // 0x1412a805d: mov r10, r9
    r10 = v3120;

    // 0x1412a8085: mov r8, rbx
    r8 = v3063;

    // 0x1412a8088: xor r8, rdi
    r8 = v3170;

    // 0x1412a808f: mov rcx, r8
    rcx = v3181;

    // 0x1412a8096: mov r9, r8
    r9 = v3181;

    // 0x1412a80aa: mov r14, r10
    r14 = v3166;

    // 0x1412a80c4: mov r9, rbx
    r9 = v3063;

    // 0x1412a80c7: xor r9, rdi
    r9 = v3239;

    // 0x1412a80ce: mov rcx, r9
    rcx = v3250;

    // 0x1412a80d5: mov r10, r9
    r10 = v3250;

    // 0x1412a80dc: shr r10, cl
    r10 = v3265;

    // 0x1412a80fc: or rcx, r8
    rcx = v3232;

    // 0x1412a810d: mov r9, rbx
    r9 = v3063;

    // 0x1412a8110: xor r9, r8
    r9 = v3333;

    // 0x1412a8117: mov rcx, r9
    rcx = v3344;

    // 0x1412a811e: mov r10, r9
    r10 = v3344;

    // 0x1412a8149: mov rdi, rcx
    rdi = v3405;

    // 0x1412a8150: mov rcx, r15
    rcx = v2983;

    // 0x1412a816a: imul rsi, rdi
    rsi = v3151;

    // 0x1412a8186: mov r15, r13
    r15 = v3099;

    // 0x1412a818d: mov rcx, r13
    rcx = v3099;

    // 0x1412a81b2: mov rdi, rcx
    rdi = v3542;

    // 0x1412a81b5: mov r14, rcx
    r14 = v3542;

    // 0x1412a81b8: xor rdi, rsi
    rdi = v3544;

    // 0x1412a81bf: mov rcx, rdi
    rcx = v3557;

    // 0x1412a81c6: mov r10, rdi
    r10 = v3557;

    // 0x1412a81da: mov r9, r14
    r9 = v3548;

    // 0x1412a81dd: xor r9, r8
    r9 = v3586;

    // 0x1412a81e4: mov rcx, r9
    rcx = v3597;

    // 0x1412a81eb: mov r11, r9
    r11 = v3597;

    // 0x1412a8224: mov r8, r14
    r8 = v3548;

    // 0x1412a8227: xor r8, rsi
    r8 = v3664;

    // 0x1412a822e: mov rcx, r8
    rcx = v3686;

    // 0x1412a8235: mov r9, r8
    r9 = v3686;

    // 0x1412a8261: or rcx, rdi
    rcx = v3657;

    // 0x1412a8272: mov r8, r14
    r8 = v3548;

    // 0x1412a8275: xor r8, rdi
    r8 = v3773;

    // 0x1412a827c: mov rcx, r8
    rcx = v3784;

    // 0x1412a8283: mov r9, r8
    r9 = v3784;

    // 0x1412a82b7: mov rcx, rax
    rcx = v3849;

    // 0x1412a82ce: mov rax, r15
    rax = v3498;

    // 0x1412a82e1: mov rax, qword ptr [rbp - 0x10]
    rax = v3523;

    // 0x1412a82e5: imul rax, rcx
    rax = v3898;

    // 0x1412a83d9: mov rdi, rax
    rdi = v4295;

    // 0x1412a83dc: xor rdi, rsi
    rdi = v4302;

    // 0x1412a83e3: mov rcx, rdi
    rcx = v4313;

    // 0x1412a83ea: mov rdx, rdi
    rdx = v4313;

    // 0x1412a8405: mov rdi, rax
    rdi = v4295;

    // 0x1412a8408: xor rdi, rsi
    rdi = v4353;

    // 0x1412a840f: mov rcx, rdi
    rcx = v4364;

    // 0x1412a8416: mov r8, rdi
    r8 = v4364;

    // 0x1412a8434: mov r9, rax
    r9 = v4295;

    // 0x1412a8437: xor r9, rdi
    r9 = v4411;

    // 0x1412a843e: mov rcx, r9
    rcx = v4422;

    // 0x1412a8445: mov rsi, r9
    rsi = v4422;

    // 0x1412a8470: xor rax, rdx
    rax = v4478;

    // 0x1412a8477: mov rcx, rax
    rcx = v4487;

    // 0x1412a847e: mov rdi, rax
    rdi = v4487;

    // 0x1412a8495: or rcx, r11
    rcx = v4453;

    // 0x1412a8498: mov rsi, rcx
    rsi = v4525;

    // 0x1412a84d5: or rcx, rsi
    rcx = v4532;

    // 0x1412a84e5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3469;

    // 0x1412a84ec: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3900;

    // 0x1412a8503: imul r14, rax
    r14 = v3890;

    // 0x1412a850a: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2983;

    // 0x1412a8514: mov r12, qword ptr [rbp - 0x28]
    r12 = v2893;

    // 0x1412a851c: add rdx, rcx
    rdx = v4708;

    // 0x1412a8537: mov rsi, rcx
    rsi = v4732;

    // 0x1412a853a: mov r9, rcx
    r9 = v4732;

    // 0x1412a853d: xor rsi, rdx
    rsi = v4734;

    // 0x1412a8544: mov rcx, rsi
    rcx = v4747;

    // 0x1412a854b: mov r14, rsi
    r14 = v4747;

    // 0x1412a855f: mov r8, r9
    r8 = v4738;

    // 0x1412a8562: mov r10, r9
    r10 = v4738;

    // 0x1412a8565: xor r8, rdi
    r8 = v4776;

    // 0x1412a856c: mov rcx, r8
    rcx = v4789;

    // 0x1412a8573: mov r9, r8
    r9 = v4789;

    // 0x1412a85a5: mov rdi, r10
    rdi = v4780;

    // 0x1412a85ac: xor rdi, rdx
    rdi = v4856;

    // 0x1412a85b3: mov rcx, rdi
    rcx = v4878;

    // 0x1412a85ba: mov r8, rdi
    r8 = v4878;

    // 0x1412a85e5: mov r13, qword ptr [rbp - 0x48]
    r13 = v3074;

    // 0x1412a85fb: or rcx, rsi
    rcx = v4849;

    // 0x1412a860b: mov rdi, r10
    rdi = v4780;

    // 0x1412a860e: xor rdi, rsi
    rdi = v4971;

    // 0x1412a8615: mov rcx, rdi
    rcx = v4982;

    // 0x1412a861c: mov r10, rdi
    r10 = v4982;

    // 0x1412a8647: mov rsi, rcx
    rsi = v5043;

    // 0x1412a8658: mov rcx, qword ptr [rbp - 0x58]
    rcx = v2831;

    // 0x1412a865c: imul rcx, rdx
    rcx = t4;

    // 0x1412a8667: add rcx, rdx
    rcx = t5;

    // 0x1412a866a: mov r11, qword ptr [rbp - 0x60]
    r11 = v3099;

    // 0x1412a8672: add r9, qword ptr [rbp - 0x40]
    r9 = t6;

    // 0x1412a8676: mov r15, qword ptr [rbp - 0x98]
    r15 = v3849;

    // 0x1412a867d: or rsi, r15
    rsi = v5050;

    // 0x1412a8680: imul rdx, rsi
    rdx = v5083;

    // 0x1412a8684: mov rdi, rsi
    rdi = v5095;

    // 0x1412a868b: imul rcx, rax
    rcx = v5073;

    // 0x1412a868f: sub r9, rbx
    r9 = t7;

    // 0x1412a8692: sub r9, rdx
    r9 = t8;

    // 0x1412a8695: add r9, rcx
    r9 = t9;

    // 0x1412a869b: mov r10, rbx
    r10 = v4698;

    // 0x1412a86a5: add r8, r9
    r8 = v5157;

    // 0x1412a86c3: mov rsi, r11
    rsi = v5081;

    // 0x1412a86c6: mov rdx, r11
    rdx = v5081;

    // 0x1412a86e9: mov r8, rsi
    r8 = v5221;

    // 0x1412a86f9: imul rsi, rax
    rsi = v5233;

    // 0x1412a870a: imul rcx, rdi
    rcx = v5204;

    // 0x1412a8721: add r9, rax
    r9 = v5291;

    // 0x1412a8766: add rdx, rsi
    rdx = v5357;

    // 0x1412a8773: mov r8, rbx
    r8 = v5179;

    // 0x1412a8776: xor r8, rax
    r8 = v5377;

    // 0x1412a877d: mov rcx, r8
    rcx = v5388;

    // 0x1412a8784: mov rsi, r8
    rsi = v5388;

    // 0x1412a8798: mov r11, rbx
    r11 = v5179;

    // 0x1412a879b: xor r11, r10
    r11 = v5417;

    // 0x1412a87a2: mov rcx, r11
    rcx = v5428;

    // 0x1412a87a9: mov rdi, r11
    rdi = v5428;

    // 0x1412a87db: mov r8, rbx
    r8 = v5179;

    // 0x1412a87de: xor r8, rsi
    r8 = v5496;

    // 0x1412a87e5: mov rcx, r8
    rcx = v5507;

    // 0x1412a87ec: mov r10, r8
    r10 = v5507;

    // 0x1412a8817: mov r10, rbx
    r10 = v5179;

    // 0x1412a8821: xor r10, rsi
    r10 = v5563;

    // 0x1412a8828: mov rcx, r10
    rcx = v5585;

    // 0x1412a882f: mov r11, r10
    r11 = v5585;

    // 0x1412a8863: mov r10, rbx
    r10 = v5179;

    // 0x1412a8866: xor r10, r8
    r10 = v5657;

    // 0x1412a886d: mov rcx, r10
    rcx = v5668;

    // 0x1412a8874: mov r11, r10
    r11 = v5668;

    // 0x1412a889f: mov r8, rcx
    r8 = v5729;

    // 0x1412a88b0: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4780;

    // 0x1412a88b4: xor rdi, rsi
    rdi = v5749;

    // 0x1412a88bb: mov rcx, rdi
    rcx = v5760;

    // 0x1412a88c2: mov r10, rdi
    r10 = v5760;

    // 0x1412a88de: mov rcx, r10
    rcx = v5800;

    // 0x1412a88e1: sub rcx, rax
    rcx = v5822;

    // 0x1412a88fb: mov r8, qword ptr [rbp - 0xb8]
    r8 = v3548;

    // 0x1412a8902: xor r8, rdi
    r8 = v5842;

    // 0x1412a8909: mov rcx, r8
    rcx = v5853;

    // 0x1412a8910: mov r10, r8
    r10 = v5853;

    // 0x1412a892c: imul rsi, qword ptr [rbp - 0x30]
    rsi = v5834;

    // 0x1412a8931: add rsi, rax
    rsi = v5911;

    // 0x1412a8934: mov rax, r10
    rax = v5893;

    // 0x1412a894b: add r14, rsi
    r14 = v5915;

    // 0x1412a894e: mov rax, r13
    rax = v4936;

    // 0x1412a8979: sub rax, r13
    rax = v5995;

    // 0x1412a8986: mov r11, qword ptr [rbp - 0xa8]
    r11 = v3011;

    // 0x1412a898d: mov r8, r11
    r8 = v6013;

    // 0x1412a8990: xor r8, rdi
    r8 = t10;

    // 0x1412a8993: imul r8, rdi
    r8 = t11;

    // 0x1412a8997: mov rcx, r8
    rcx = v6024;

    // 0x1412a899a: shr rcx, 0x3c
    rcx = t12;

    // 0x1412a899e: mov rsi, r8
    rsi = v6024;

    // 0x1412a89a1: shr rsi, 0x20
    rsi = t13;

    // 0x1412a89a5: shr rsi, cl
    rsi = t14;

    // 0x1412a89a8: xor rsi, r8
    rsi = t15;

    // 0x1412a89b5: mov rbx, r11
    rbx = v6013;

    // 0x1412a89b8: xor rbx, r10
    rbx = t16;

    // 0x1412a89bb: imul rbx, r10
    rbx = t17;

    // 0x1412a89bf: mov rcx, rbx
    rcx = v6071;

    // 0x1412a89c2: shr rcx, 0x3c
    rcx = t18;

    // 0x1412a89c6: mov r8, rbx
    r8 = v6071;

    // 0x1412a89c9: shr r8, 0x20
    r8 = t19;

    // 0x1412a89cd: shr r8, cl
    r8 = t20;

    // 0x1412a89d0: imul rsi, rdi
    rsi = t21;

    // 0x1412a89d4: xor r8, rbx
    r8 = t22;

    // 0x1412a89d7: imul r8, r10
    r8 = t23;

    // 0x1412a89db: xor r8, rsi
    r8 = t24;

    // 0x1412a89e8: mov r10, r11
    r10 = v6013;

    // 0x1412a89eb: xor r10, rdi
    r10 = t25;

    // 0x1412a89ee: imul r10, rdi
    r10 = t26;

    // 0x1412a89f2: mov rcx, r10
    rcx = v6133;

    // 0x1412a89f5: shr rcx, 0x3c
    rcx = t27;

    // 0x1412a89f9: mov rbx, r10
    rbx = v6133;

    // 0x1412a89fc: shr rbx, 0x20
    rbx = t28;

    // 0x1412a8a00: shr rbx, cl
    rbx = t29;

    // 0x1412a8a0d: xor rcx, r8
    rcx = t30;

    // 0x1412a8a17: xor rbx, r10
    rbx = t31;

    // 0x1412a8a1a: imul rbx, rdi
    rbx = t32;

    // 0x1412a8a1e: xor rbx, rsi
    rbx = t33;

    // 0x1412a8a2b: xor rdi, rbx
    rdi = t34;

    // 0x1412a8a35: mov r8, qword ptr [rbp - 0x50]
    r8 = v4631;

    // 0x1412a8a44: or rcx, rdi
    rcx = t35;

    // 0x1412a8a47: sete bl
    rbx = t36;

    // 0x1412a8a54: mov r8, r11
    r8 = v6013;

    // 0x1412a8a57: xor r8, rdi
    r8 = t37;

    // 0x1412a8a5a: imul r8, rdi
    r8 = t38;

    // 0x1412a8a5e: mov rcx, r8
    rcx = v6264;

    // 0x1412a8a61: shr rcx, 0x3c
    rcx = t39;

    // 0x1412a8a65: mov r10, r8
    r10 = v6264;

    // 0x1412a8a68: shr r10, 0x20
    r10 = t40;

    // 0x1412a8a6c: shr r10, cl
    r10 = t41;

    // 0x1412a8a7d: xor r10, r8
    r10 = t42;

    // 0x1412a8a80: imul r10, rdi
    r10 = t43;

    // 0x1412a8a8a: xor r10, rsi
    r10 = t44;

    // 0x1412a8a99: xor rdx, r10
    rdx = t45;

    // 0x1412a8aa3: sete cl
    rcx = t46;

    // 0x1412a8aa6: mov r10, rcx
    r10 = v6360;

    // 0x1412a8ab3: mov r9, r11
    r9 = v6013;

    // 0x1412a8ab6: xor r9, r8
    r9 = t47;

    // 0x1412a8ab9: imul r9, r8
    r9 = t48;

    // 0x1412a8abd: mov rcx, r9
    rcx = v6375;

    // 0x1412a8ac0: shr rcx, 0x3c
    rcx = t49;

    // 0x1412a8ac4: mov rdx, r9
    rdx = v6375;

    // 0x1412a8ac7: shr rdx, 0x20
    rdx = t50;

    // 0x1412a8acb: shr rdx, cl
    rdx = t51;

    // 0x1412a8ad9: xor rdx, r9
    rdx = t52;

    // 0x1412a8adc: imul rdx, r8
    rdx = t53;

    // 0x1412a8ae0: xor rdx, rsi
    rdx = t54;

    // 0x1412a8ae3: sub rdx, r14
    rdx = t55;

    // 0x1412a8ae6: sub rdx, r13
    rdx = v6442;

    // 0x1412a8ae9: sub rdx, rax
    rdx = v6450;

    // 0x1412a8af6: mov r11, qword ptr [rbp - 0xa0]
    r11 = v3063;

    // 0x1412a8afd: mov rdi, r11
    rdi = v6468;

    // 0x1412a8b00: xor rdi, rsi
    rdi = v6466;

    // 0x1412a8b07: mov rcx, rdi
    rcx = v6479;

    // 0x1412a8b0e: mov r9, rdi
    r9 = v6479;

    // 0x1412a8b22: add rcx, rdx
    rcx = t56;

    // 0x1412a8b25: mov r8, qword ptr [rbp - 0x18]
    r8 = v3405;

    // 0x1412a8b42: mov rdx, r9
    rdx = v6538;

    // 0x1412a8b48: sub rdx, r13
    rdx = v6562;

    // 0x1412a8b4b: sub rdx, rax
    rdx = v6570;

    // 0x1412a8b4e: sub rdx, rcx
    rdx = v6578;

    // 0x1412a8b65: add r14, r13
    r14 = v6604;

    // 0x1412a8b68: add r14, rax
    r14 = v6612;

    // 0x1412a8b6b: add r14, rcx
    r14 = v6620;

    // 0x1412a8b7f: mov r13, r8
    r13 = v6520;

    // 0x1412a8b86: add rax, rsi
    rax = v6638;

    // 0x1412a8b8d: mov r10, qword ptr [rbp - 0x78]
    r10 = v2805;

    // 0x1412a8b91: mov r15, qword ptr [rbp - 0x90]
    r15 = v5179;

    // 0x1412a8b98: sub r10, r15
    r10 = v6682;

    // 0x1412a8b9b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v5095;

    // 0x1412a8b9f: or rdx, qword ptr [rbp - 0x38]
    rdx = v6694;

    // 0x1412a8ba7: imul rdx, r10
    rdx = v6686;

    // 0x1412a8bb5: mov r14, qword ptr [rbp - 0x10]
    r14 = v4780;

    // 0x1412a8bb9: mov rdi, r14
    rdi = v6720;

    // 0x1412a8bc9: mov rax, r8
    rax = v6731;

    // 0x1412a8bcc: or rax, r9
    rax = v6733;

    // 0x1412a8bd2: lea rcx, [r8 + rax]
    rcx = v6744;

    // 0x1412a8bdd: add r8, r9
    r8 = v6733;

    // 0x1412a8c06: or r14, r12
    r14 = v6772;

    // 0x1412a8c09: mov rsi, r14
    rsi = v6849;

    // 0x1412a8c0c: sub rsi, r15
    rsi = v6856;

    // 0x1412a8c0f: sub rsi, rdx
    rsi = t57;

    // 0x1412a8c12: mov r8, r10
    r8 = v6686;

    // 0x1412a8c18: lea rdi, [rdx + r15]
    rdi = v6714;

    // 0x1412a8c1c: mov r9, qword ptr [rbp - 0x48]
    r9 = v5961;

    // 0x1412a8c24: add rdi, rsi
    rdi = v6884;

    // 0x1412a8c27: sub r8, rsi
    r8 = v6876;

    // 0x1412a8c2a: mov rdx, r13
    rdx = v6650;

    // 0x1412a8c2d: mov r13, qword ptr [rbp - 0x20]
    r13 = v6406;

    // 0x1412a8c31: or rdx, r13
    rdx = v6910;

    // 0x1412a8c34: mov r10, qword ptr [rbp - 0x50]
    r10 = v6222;

    // 0x1412a8c38: mov rsi, r10
    rsi = v6919;

    // 0x1412a8c3b: or rsi, rdx
    rsi = v6912;

    // 0x1412a8c46: add r8, rdi
    r8 = v6892;

    // 0x1412a8c4d: mov bl, byte ptr [rbp - 1]
    rbx = t58;

    // 0x1412a8c50: not bl
    rbx = t59;

    // 0x1412a8c52: mov rsi, qword ptr [rbp - 0x110]
    rsi = v2818;

    // 0x1412a8c59: sub rsi, r11
    rsi = v6968;

    // 0x1412a8c62: or rbx, qword ptr [rbp - 0xc0]
    rbx = v2863;

    // 0x1412a8c69: or rbx, rdx
    rbx = v6987;

    // 0x1412a8c6c: or rbx, r10
    rbx = v6994;

    // 0x1412a8c6f: imul rbx, rsi
    rbx = v6970;

    // 0x1412a8c73: mov rsi, r9
    rsi = v6886;

    // 0x1412a8c76: mov r15, r9
    r15 = v6886;

    // 0x1412a8c79: mov r8, qword ptr [rbp - 0x80]
    r8 = v2966;

    // 0x1412a8c9d: add rsi, r8
    rsi = v7016;

    // 0x1412a8caa: imul r12, r8
    r12 = t60;

    // 0x1412a8cae: imul r8, r9
    r8 = t61;

    // 0x1412a8cb2: add r12, rdi
    r12 = v7044;

    // 0x1412a8cb5: add r8, rdi
    r8 = v7048;

    // 0x1412a8cbc: add rsi, r12
    rsi = v7034;

    // 0x1412a8cbf: sub r8, r12
    r8 = v7060;

    // 0x1412a8cc6: add r8, rsi
    r8 = v7072;

    // 0x1412a8ccd: mov rsi, r15
    rsi = v7014;

    // 0x1412a8cd0: mov r8, qword ptr [rbp - 0x58]
    r8 = v2831;

    // 0x1412a8ce9: mov r11, rdi
    r11 = v7128;

    // 0x1412a8cfa: add rsi, r8
    rsi = v7113;

    // 0x1412a8d07: imul rdi, r8
    rdi = t62;

    // 0x1412a8d0b: imul r8, r9
    r8 = t63;

    // 0x1412a8d0f: add rdi, r11
    rdi = v7150;

    // 0x1412a8d12: add r8, r11
    r8 = v7154;

    // 0x1412a8d19: add rsi, rdi
    rsi = v7140;

    // 0x1412a8d1c: sub r8, rdi
    r8 = v7166;

    // 0x1412a8d23: add r8, rsi
    r8 = v7178;

    // 0x1412a8d2e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v2998;

    // 0x1412a8d35: sub rcx, rdx
    rcx = v6803;

    // 0x1412a8d38: add rcx, rax
    rcx = v7217;

    // 0x1412a8d69: add rdx, rcx
    rdx = v7242;

    // 0x1412a8d6c: sub r11, rcx
    r11 = v7248;

    // 0x1412a8d73: add rcx, r11
    rcx = v7280;

    // 0x1412a8d76: sub rsi, rcx
    rsi = v7254;

    // 0x1412a8d79: sub rax, rcx
    rax = v7260;

    // 0x1412a8d7c: add r11, rdx
    r11 = v7264;

    // 0x1412a8d83: sub rax, rsi
    rax = v7300;

    // 0x1412a8d86: add r11, rsi
    r11 = v7316;

    // 0x1412a8d89: mov rsi, qword ptr [rbp - 0x18]
    rsi = v6520;

    // 0x1412a8d91: add r11, rax
    r11 = v7338;

    // 0x1412a8d94: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3063;

    // 0x1412a8d9b: add rbx, rcx
    rbx = v7008;

    // 0x1412a8dba: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3011;

    // 0x1412a8dc1: sub rcx, rdx
    rcx = t64;

    // 0x1412a8dc8: add rdx, rcx
    rdx = v7372;

    // 0x1412a8dcb: sub rax, rdx
    rax = t65;

    // 0x1412a8dd2: sub r8, rdx
    r8 = t65;

    // 0x1412a8dd5: add rdx, rax
    rdx = v7386;

    // 0x1412a8dd8: add rcx, rax
    rcx = v7402;

    // 0x1412a8ddb: sub r8, rax
    r8 = v7406;

    // 0x1412a8de5: add rdx, rcx
    rdx = v7414;

    // 0x1412a8de8: sub r8, rcx
    r8 = v7430;

    // 0x1412a8def: add r8, rdx
    r8 = v7450;

    // 0x1412a8dfc: mov rax, qword ptr [rbp - 0x10]
    rax = v4780;

    // 0x1412a8e00: mov rdx, rax
    rdx = v7480;

    // 0x1412a8e03: xor rdx, r10
    rdx = v7478;

    // 0x1412a8e0a: mov rcx, rdx
    rcx = v7491;

    // 0x1412a8e11: mov r9, rdx
    r9 = v7491;

    // 0x1412a8e28: xor rax, rdx
    rax = v7527;

    // 0x1412a8e2f: mov rcx, rax
    rcx = v7536;

    // 0x1412a8e36: mov r12, rax
    r12 = v7536;

    // 0x1412a8e69: mov r9, qword ptr [rbp - 0x118]
    r9 = v3024;

    // 0x1412a8e70: sub rax, r9
    rax = t66;

    // 0x1412a8e7d: add rdi, rax
    rdi = t67;

    // 0x1412a8e80: imul rdi, qword ptr [rbp - 0x30]
    rdi = v7614;

    // 0x1412a8e8f: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3548;

    // 0x1412a8e96: mov r10, rsi
    r10 = v7628;

    // 0x1412a8e99: xor r10, r12
    r10 = v7626;

    // 0x1412a8ea0: mov rcx, r10
    rcx = v7639;

    // 0x1412a8ea7: mov rdx, r10
    rdx = v7639;

    // 0x1412a8ebe: xor rsi, r10
    rsi = v7675;

    // 0x1412a8ec5: mov rcx, rsi
    rcx = v7684;

    // 0x1412a8ecc: mov rax, rsi
    rax = v7684;

    // 0x1412a8ef5: lea rax, [r9 + rdi]
    rax = t68;

    // 0x1412a8ef9: sub rcx, rax
    rcx = t69;

    // 0x1412a8f06: add rdx, rcx
    rdx = t70;

    // 0x1412a8f09: mov r15, qword ptr [rbp - 0x98]
    r15 = v3849;

    // 0x1412a8f10: imul rdx, r15
    rdx = v7760;

    // 0x1412a8f14: add rax, rdx
    rax = t71;

    // 0x1412a8f17: add rdx, rdi
    rdx = t72;

    // 0x1412a8f1a: sub r14, rax
    r14 = t73;

    // 0x1412a8f1d: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5961;

    // 0x1412a8f25: add rdx, r14
    rdx = v7782;

    // 0x1412a8f28: add r14, rax
    r14 = v7774;

    // 0x1412a8f2b: neg rdx
    rdx = t74;

    // 0x1412a8f2e: mov r10, qword ptr [rbp - 0x68]
    r10 = v6923;

    // 0x1412a8f36: add r14, rdx
    r14 = v7812;

    // 0x1412a8f39: mov rax, qword ptr [rbp - 0xe0]
    rax = v6342;

    // 0x1412a8f40: or rax, qword ptr [rbp - 0xe8]
    rax = t75;

    // 0x1412a8f47: mov rdx, qword ptr [rbp - 0x120]
    rdx = v3037;

    // 0x1412a8f4e: sub r9, rdx
    r9 = t76;

    // 0x1412a8f51: mov rsi, r9
    rsi = v7853;

    // 0x1412a8f54: or rax, qword ptr [rbp - 0xf0]
    rax = t77;

    // 0x1412a8f5b: mov r12, qword ptr [rbp - 0x108]
    r12 = v2673;

    // 0x1412a8f62: mov r13, qword ptr [rbp - 0x70]
    r13 = v6663;

    // 0x1412a8f6a: mov rax, qword ptr [rbp - 0x78]
    rax = v6945;

    // 0x1412a8f78: mov rax, qword ptr [rbp - 0x80]
    rax = v7092;

    // 0x1412a8f81: mov rax, qword ptr [rbp - 0x58]
    rax = v7198;

    // 0x1412a8fa5: setne al
    rax = t78;

    // 0x1412a8fa8: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v2863;

    // 0x1412a8faf: or al, cl
    rax = t79;

    // 0x1412a8fb1: mov bl, byte ptr [rbp - 2]
    rbx = t80;

    // 0x1412a8fb4: or bl, cl
    rbx = t81;

    // 0x1412a8fb6: movzx eax, al
    rax = t82;

    // 0x1412a8fb9: mov r8, rdi
    r8 = v7798;

    // 0x1412a8fdb: mov r9, qword ptr [rbp - 0x18]
    r9 = v6520;

    // 0x1412a8fe6: add rcx, rdx
    rcx = v7851;

    // 0x1412a8ff1: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3050;

    // 0x1412a8ff8: mov rax, qword ptr [rbp - 0x10]
    rax = v4780;

    // 0x1412a8ffc: sub rcx, rax
    rcx = v8075;

    // 0x1412a8fff: mov rsi, qword ptr [rbp - 0x28]
    rsi = v6696;

    // 0x1412a9003: imul rsi, rcx
    rsi = v8079;

    // 0x1412a9007: mov rdx, qword ptr [rbp - 0x90]
    rdx = v5179;

    // 0x1412a900e: sub rdx, rax
    rdx = v8093;

    // 0x1412a9011: add rax, rsi
    rax = v8089;

    // 0x1412a9014: sub rdx, rsi
    rdx = t83;

    // 0x1412a9017: sub rcx, rsi
    rcx = t84;

    // 0x1412a901e: add rax, rdx
    rax = v8103;

    // 0x1412a9021: sub rcx, rdx
    rcx = v8119;

    // 0x1412a9028: add rcx, rax
    rcx = v8131;

    // 0x1412a9033: mov rcx, qword ptr [rbp - 0x60]
    rcx = v5800;

    // 0x1412a9037: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v5893;

    // 0x1412a9052: add rax, rcx
    rax = v8170;

    // 0x1412a9062: mov r11, qword ptr [rbp - 0x50]
    r11 = v6222;

    // 0x1412a906a: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v2792;

    // 0x1412a9071: lea rdx, [rcx + rdi]
    rdx = v8220;

    // 0x1412a9088: add rax, rcx
    rax = v8242;

    // 0x1412a909c: mov r10, r9
    r10 = v8043;

    // 0x1412a909f: add rcx, rsi
    rcx = v8260;

    // 0x1412a90d0: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5729;

    // 0x1412a90f0: add rcx, rdx
    rcx = v8336;

    // 0x1412a90f3: imul rcx, qword ptr [rbp - 0x40]
    rcx = v8338;

    // 0x1412a910c: sub rdx, rsi
    rdx = v8350;

    // 0x1412a9120: sub rdx, rdi
    rdx = v8372;

    // 0x1412a9135: sub rdx, r8
    rdx = v8394;

    // 0x1412a9149: add rax, qword ptr [rbp - 0xd0]
    rax = v2985;

    // 0x1412a9153: add rax, rsi
    rax = v8446;

    // 0x1412a9156: add rax, rdi
    rax = v8454;

    // 0x1412a9159: add rax, r8
    rax = v8462;

    // 0x1412a915c: add rax, r9
    rax = v8470;

    // 0x1412a9176: pop rbp
    rbp = v2057;

    // 0x140e79aba: mov rbp, rsp
    rbp = v8517;

    // 0x140e79ac4: mov rax, qword ptr [r12]
    rax = v7872;

    // 0x140e79acf: mov rax, qword ptr [r12 + 8]
    rax = v7885;

    // 0x140e79ad8: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x140e79ae0: mov r8, r12
    r8 = v7870;

    // 0x140e79ae3: mov r12, qword ptr [r12 + 0x198]
    r12 = v8274;

    // 0x140e79b0a: mov r9, rcx
    r9 = v8597;

    // 0x140e79b39: mov rdi, rcx
    rdi = v8659;

    // 0x140e79b4d: mov rcx, rax
    rcx = v8676;

    // 0x140e79b60: mov rcx, rdi
    rcx = v8661;

    // 0x140e79b63: or rcx, r9
    rcx = v8599;

    // 0x140e79b66: imul rdx, rcx
    rdx = v8696;

    // 0x140e79b70: mov rbx, r8
    rbx = v8567;

    // 0x140e79b7a: mov rdx, qword ptr [r8 + 0x30]
    rdx = v7352;

    // 0x140e79b91: mov r14, qword ptr [r8 + 0x50]
    r14 = v7909;

    // 0x140e79b9c: mov r10, qword ptr [r8 + 0x88]
    r10 = v7922;

    // 0x140e79ba7: mov rdx, qword ptr [r8 + 0xc0]
    rdx = v2390;

    // 0x140e79bb5: mov rdx, qword ptr [r8 + 0xe8]
    rdx = v2051;

    // 0x140e79bc0: mov rdx, qword ptr [r8 + 0xf0]
    rdx = v7342;

    // 0x140e79bce: mov r11, qword ptr [r8 + 0xf8]
    r11 = v7470;

    // 0x140e79bdc: mov r9, qword ptr [r8 + 0x100]
    r9 = v7834;

    // 0x140e79bea: mov rdx, qword ptr [r8 + 0x120]
    rdx = v8056;

    // 0x140e79c00: mov r15, qword ptr [rbx + 0x150]
    r15 = v2403;

    // 0x140e79c0e: mov rdx, qword ptr [rbx + 0x158]
    rdx = v2059;

    // 0x140e79c1c: mov r8, qword ptr [rbx + 0x170]
    r8 = v8151;

    // 0x140e79c42: mov r8, rax
    r8 = v8676;

    // 0x140e79c55: imul r9, rcx
    r9 = v8953;

    // 0x140e79c7a: mov r8, rax
    r8 = v8676;

    // 0x140e79c8d: imul r9, rcx
    r9 = v9015;

    // 0x140e79cb2: mov r8, rax
    r8 = v8676;

    // 0x140e79cc5: imul r9, rcx
    r9 = v9077;

    // 0x140e79cdd: mov r11, rdi
    r11 = v8761;

    // 0x140e79ced: mov r8, rax
    r8 = v8676;

    // 0x140e79d00: imul r9, rcx
    r9 = v9141;

    // 0x140e79d25: mov r8, rax
    r8 = v8676;

    // 0x140e79d38: imul r9, rcx
    r9 = v9203;

    // 0x140e79d5d: mov r8, rax
    r8 = v8676;

    // 0x140e79d70: imul r9, rcx
    r9 = v9265;

    // 0x140e79d84: mov rdx, qword ptr [rbp - 0x18]
    rdx = v8854;

    // 0x140e79d99: mov rsi, rax
    rsi = v8676;

    // 0x140e79dac: imul r8, rcx
    r8 = v9329;

    // 0x140e79dd1: mov rsi, rax
    rsi = v8676;

    // 0x140e79de4: imul r8, rcx
    r8 = v9391;

    // 0x140e79e09: mov rsi, rax
    rsi = v8676;

    // 0x140e79e29: mov r10, r13
    r10 = v8565;

    // 0x140e79e49: imul r8, rcx
    r8 = v9461;

    // 0x140e79e5e: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8789;

    // 0x140e79e6f: mov r8, rbx
    r8 = v9542;

    // 0x140e79e82: imul r9, rcx
    r9 = v9556;

    // 0x140e79ea4: mov rsi, rax
    rsi = v8676;

    // 0x140e79eb7: imul r8, rcx
    r8 = v9610;

    // 0x140e79ee9: mov r9, r8
    r9 = v9649;

    // 0x140e79f00: mov rsi, rax
    rsi = v8676;

    // 0x140e79f13: imul r8, rcx
    r8 = v9704;

    // 0x140e79f4c: imul r8, rcx
    r8 = v9775;

    // 0x140e79f92: mov rax, r13
    rax = v8565;

    // 0x140e79f9c: mov r8, rbx
    r8 = v9542;

    // 0x140e79fdf: mov r14, qword ptr [rbp - 0x20]
    r14 = v8597;

    // 0x140e79fe3: imul rsi, r14
    rsi = v9896;

    // 0x140e79ff2: imul r9, qword ptr [rbp - 0x10]
    r9 = v9923;

    // 0x140e7a01b: mov r9, rdi
    r9 = v9532;

    // 0x140e7a031: mov rdi, r11
    rdi = v9118;

    // 0x140e7a034: mov rdx, r11
    rdx = v9118;

    // 0x140e7a03e: mov rcx, rdx
    rcx = v10056;

    // 0x140e7a045: mov rsi, rdx
    rsi = v10056;

    // 0x140e7a06d: mov rdx, r11
    rdx = v9118;

    // 0x140e7a077: mov rcx, rdx
    rcx = v10117;

    // 0x140e7a07e: mov r9, rdx
    r9 = v10117;

    // 0x140e7a0a9: mov r10, r11
    r10 = v9118;

    // 0x140e7a0b3: mov rcx, r10
    rcx = v10185;

    // 0x140e7a0ba: mov rax, r10
    rax = v10185;

    // 0x140e7a0d8: mov r10, r11
    r10 = v9118;

    // 0x140e7a0e9: mov rcx, r10
    rcx = v10254;

    // 0x140e7a0f0: mov r11, r10
    r11 = v10254;

    // 0x140e7a11e: imul r13, r14
    r13 = v10000;

    // 0x140e7a126: imul rbx, r14
    rbx = v10087;

    // 0x140e7a147: mov r10, rdi
    r10 = v10045;

    // 0x140e7a151: mov rcx, r10
    rcx = v10384;

    // 0x140e7a158: mov r11, r10
    r11 = v10384;

    // 0x140e7a15f: shr r11, cl
    r11 = v10399;

    // 0x140e7a1c3: mov rsi, qword ptr [rbp - 0x30]
    rsi = v8776;

    // 0x140e7a1c7: mov r9, rsi
    r9 = v10518;

    // 0x140e7a1ca: xor r9, rax
    r9 = t85;

    // 0x140e7a1cd: imul r9, rax
    r9 = t86;

    // 0x140e7a1d1: mov rcx, r9
    rcx = v10529;

    // 0x140e7a1d4: shr rcx, 0x3c
    rcx = t87;

    // 0x140e7a1d8: mov r14, r9
    r14 = v10529;

    // 0x140e7a1db: shr r14, 0x20
    r14 = t88;

    // 0x140e7a1df: shr r14, cl
    r14 = t89;

    // 0x140e7a1e2: xor r14, r9
    r14 = t90;

    // 0x140e7a1e5: imul r14, rax
    r14 = t91;

    // 0x140e7a1f3: mov r9, rsi
    r9 = v10518;

    // 0x140e7a1f6: xor r9, rax
    r9 = t92;

    // 0x140e7a1f9: imul r9, rax
    r9 = t93;

    // 0x140e7a1fd: mov rcx, r9
    rcx = v10580;

    // 0x140e7a200: shr rcx, 0x3c
    rcx = t94;

    // 0x140e7a204: mov r11, r9
    r11 = v10580;

    // 0x140e7a207: shr r11, 0x20
    r11 = t95;

    // 0x140e7a20b: shr r11, cl
    r11 = t96;

    // 0x140e7a20e: xor r11, r9
    r11 = t97;

    // 0x140e7a211: imul r11, rax
    r11 = t98;

    // 0x140e7a228: sub r9, r8
    r9 = v10640;

    // 0x140e7a22b: imul r9, rax
    r9 = v10642;

    // 0x140e7a22f: xor r14, r11
    r14 = t99;

    // 0x140e7a23e: xor rdx, r14
    rdx = t100;

    // 0x140e7a241: setne al
    rax = t101;

    // 0x140e7a255: mov rax, rsi
    rax = v10518;

    // 0x140e7a258: xor rax, r10
    rax = t102;

    // 0x140e7a25b: imul rax, r10
    rax = t103;

    // 0x140e7a25f: mov rcx, rax
    rcx = v10701;

    // 0x140e7a262: shr rcx, 0x3c
    rcx = t104;

    // 0x140e7a266: mov r14, rax
    r14 = v10701;

    // 0x140e7a269: shr r14, 0x20
    r14 = t105;

    // 0x140e7a26d: shr r14, cl
    r14 = t106;

    // 0x140e7a270: xor r14, rax
    r14 = t107;

    // 0x140e7a273: imul r14, r10
    r14 = t108;

    // 0x140e7a277: xor r14, r11
    r14 = t109;

    // 0x140e7a286: xor r10, r14
    r10 = t110;

    // 0x140e7a289: setne al
    rax = t111;

    // 0x140e7a29d: mov rax, rsi
    rax = v10518;

    // 0x140e7a2a0: xor rax, rdi
    rax = t112;

    // 0x140e7a2a3: imul rax, rdi
    rax = t113;

    // 0x140e7a2a7: mov rcx, rax
    rcx = v10788;

    // 0x140e7a2aa: shr rcx, 0x3c
    rcx = t114;

    // 0x140e7a2ae: mov r14, rax
    r14 = v10788;

    // 0x140e7a2b1: shr r14, 0x20
    r14 = t115;

    // 0x140e7a2b5: shr r14, cl
    r14 = t116;

    // 0x140e7a2b8: xor r14, rax
    r14 = t117;

    // 0x140e7a2bb: imul r14, rdi
    r14 = t118;

    // 0x140e7a2bf: xor r14, r11
    r14 = t119;

    // 0x140e7a2ce: xor rax, r14
    rax = t120;

    // 0x140e7a2d1: setne cl
    rcx = t121;

    // 0x140e7a2d8: or r10, rdx
    r10 = t122;

    // 0x140e7a2dd: or r10, rax
    r10 = t123;

    // 0x140e7a2e0: sete cl
    rcx = t124;

    // 0x140e7a2e3: mov rdi, rcx
    rdi = v10885;

    // 0x140e7a2f0: xor rsi, rax
    rsi = t125;

    // 0x140e7a2f3: imul rsi, rax
    rsi = t126;

    // 0x140e7a2f7: mov rcx, rsi
    rcx = v10898;

    // 0x140e7a2fa: shr rcx, 0x3c
    rcx = t127;

    // 0x140e7a2fe: mov r10, rsi
    r10 = v10898;

    // 0x140e7a301: shr r10, 0x20
    r10 = t128;

    // 0x140e7a305: shr r10, cl
    r10 = t129;

    // 0x140e7a308: and edi, ebx
    rdi = t130;

    // 0x140e7a311: xor r10, rsi
    r10 = t131;

    // 0x140e7a314: imul r10, rax
    r10 = t132;

    // 0x140e7a318: xor r10, r11
    r10 = t133;

    // 0x140e7a322: add r9, r8
    r9 = v10650;

    // 0x140e7a325: mov rax, r10
    rax = v10957;

    // 0x140e7a328: sub rax, r9
    rax = t134;

    // 0x140e7a335: add rcx, rax
    rcx = t135;

    // 0x140e7a338: imul rcx, rdi
    rcx = t136;

    // 0x140e7a33c: add rcx, r9
    rcx = t137;

    // 0x140e7a33f: mov r11, rcx
    r11 = v11007;

    // 0x140e7a34c: mov r10, qword ptr [rbp - 0x28]
    r10 = v8802;

    // 0x140e7a350: mov rdx, r10
    rdx = v11019;

    // 0x140e7a353: xor rdx, rax
    rdx = t138;

    // 0x140e7a356: imul rdx, rax
    rdx = t139;

    // 0x140e7a35a: mov rcx, rdx
    rcx = v11030;

    // 0x140e7a35d: shr rcx, 0x3c
    rcx = t140;

    // 0x140e7a361: mov rsi, rdx
    rsi = v11030;

    // 0x140e7a364: shr rsi, 0x20
    rsi = t141;

    // 0x140e7a368: shr rsi, cl
    rsi = t142;

    // 0x140e7a36b: xor rsi, rdx
    rsi = t143;

    // 0x140e7a378: mov r8, r10
    r8 = v11019;

    // 0x140e7a37b: xor r8, rdi
    r8 = t144;

    // 0x140e7a37e: imul r8, rdi
    r8 = t145;

    // 0x140e7a382: mov rcx, r8
    rcx = v11077;

    // 0x140e7a385: shr rcx, 0x3c
    rcx = t146;

    // 0x140e7a389: mov rdx, r8
    rdx = v11077;

    // 0x140e7a38c: shr rdx, 0x20
    rdx = t147;

    // 0x140e7a390: shr rdx, cl
    rdx = t148;

    // 0x140e7a393: imul rsi, rax
    rsi = t149;

    // 0x140e7a397: xor rdx, r8
    rdx = t150;

    // 0x140e7a39a: imul rdx, rdi
    rdx = t151;

    // 0x140e7a39e: xor rdx, rsi
    rdx = t152;

    // 0x140e7a3ab: mov rdi, r10
    rdi = v11019;

    // 0x140e7a3ae: xor rdi, rax
    rdi = t153;

    // 0x140e7a3b1: imul rdi, rax
    rdi = t154;

    // 0x140e7a3b5: mov rcx, rdi
    rcx = v11139;

    // 0x140e7a3b8: shr rcx, 0x3c
    rcx = t155;

    // 0x140e7a3bc: mov r8, rdi
    r8 = v11139;

    // 0x140e7a3bf: shr r8, 0x20
    r8 = t156;

    // 0x140e7a3c3: shr r8, cl
    r8 = t157;

    // 0x140e7a3d0: xor rcx, rdx
    rcx = t158;

    // 0x140e7a3d3: mov r9, rcx
    r9 = v11170;

    // 0x140e7a3dd: xor r8, rdi
    r8 = t159;

    // 0x140e7a3e0: imul r8, rax
    r8 = t160;

    // 0x140e7a3e4: xor r8, rsi
    r8 = t161;

    // 0x140e7a3f1: xor rax, r8
    rax = t162;

    // 0x140e7a3f4: mov r8, rax
    r8 = v11210;

    // 0x140e7a408: mov rdx, r10
    rdx = v11019;

    // 0x140e7a40b: xor rdx, rax
    rdx = t163;

    // 0x140e7a40e: imul rdx, rax
    rdx = t164;

    // 0x140e7a412: mov rcx, rdx
    rcx = v11241;

    // 0x140e7a415: shr rcx, 0x3c
    rcx = t165;

    // 0x140e7a419: mov rdi, rdx
    rdi = v11241;

    // 0x140e7a41c: shr rdi, 0x20
    rdi = t166;

    // 0x140e7a420: shr rdi, cl
    rdi = t167;

    // 0x140e7a423: xor rdi, rdx
    rdi = t168;

    // 0x140e7a426: imul rdi, rax
    rdi = t169;

    // 0x140e7a42a: xor rdi, rsi
    rdi = t170;

    // 0x140e7a437: xor rax, rdi
    rax = t171;

    // 0x140e7a43a: mov rdx, rax
    rdx = v11290;

    // 0x140e7a450: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8629;

    // 0x140e7a463: mov r12, r11
    r12 = v11015;

    // 0x140e7a466: sub r14, r11
    r14 = t172;

    // 0x140e7a470: imul r14, rax
    r14 = v11349;

    // 0x140e7a474: mov rax, r8
    rax = v11217;

    // 0x140e7a477: or rax, r9
    rax = t173;

    // 0x140e7a47d: or rax, rdx
    rax = t174;

    // 0x140e7a480: sete r13b
    r13 = t175;

    // 0x140e7a48e: mov r9, r10
    r9 = v11019;

    // 0x140e7a491: xor r9, rdx
    r9 = t176;

    // 0x140e7a494: imul r9, rdx
    r9 = t177;

    // 0x140e7a498: mov rcx, r9
    rcx = v11410;

    // 0x140e7a49b: shr rcx, 0x3c
    rcx = t178;

    // 0x140e7a49f: mov rax, r9
    rax = v11410;

    // 0x140e7a4a2: shr rax, 0x20
    rax = t179;

    // 0x140e7a4a6: shr rax, cl
    rax = t180;

    // 0x140e7a4a9: and r13d, edi
    r13 = t181;

    // 0x140e7a4b0: xor rax, r9
    rax = t182;

    // 0x140e7a4b3: imul rax, rdx
    rax = t183;

    // 0x140e7a4b7: xor rax, rsi
    rax = t184;

    // 0x140e7a4ba: sub rax, r11
    rax = t185;

    // 0x140e7a4c4: sub rax, r14
    rax = t186;

    // 0x140e7a4d1: mov rbx, qword ptr [rbp - 0x98]
    rbx = v8893;

    // 0x140e7a4d8: mov rdi, rbx
    rdi = v11505;

    // 0x140e7a4db: xor rdi, rdx
    rdi = t187;

    // 0x140e7a4de: imul rdi, rdx
    rdi = t188;

    // 0x140e7a4e2: mov rcx, rdi
    rcx = v11516;

    // 0x140e7a4e5: shr rcx, 0x3c
    rcx = t189;

    // 0x140e7a4e9: mov r15, rdi
    r15 = v11516;

    // 0x140e7a4ec: shr r15, 0x20
    r15 = t190;

    // 0x140e7a4f0: shr r15, cl
    r15 = t191;

    // 0x140e7a4fd: add r10, rax
    r10 = t192;

    // 0x140e7a500: xor r15, rdi
    r15 = t193;

    // 0x140e7a503: imul r15, rdx
    r15 = t194;

    // 0x140e7a511: mov rdx, rbx
    rdx = v11505;

    // 0x140e7a514: xor rdx, rax
    rdx = t195;

    // 0x140e7a517: imul rdx, rax
    rdx = t196;

    // 0x140e7a51b: mov rcx, rdx
    rcx = v11577;

    // 0x140e7a51e: shr rcx, 0x3c
    rcx = t197;

    // 0x140e7a522: mov r11, rdx
    r11 = v11577;

    // 0x140e7a525: shr r11, 0x20
    r11 = t198;

    // 0x140e7a529: shr r11, cl
    r11 = t199;

    // 0x140e7a52c: xor r11, rdx
    r11 = t200;

    // 0x140e7a52f: imul r11, rax
    r11 = t201;

    // 0x140e7a533: xor r15, r11
    r15 = t202;

    // 0x140e7a540: xor rdx, r15
    rdx = t203;

    // 0x140e7a54d: mov rdi, rbx
    rdi = v11505;

    // 0x140e7a550: xor rdi, rax
    rdi = t204;

    // 0x140e7a553: imul rdi, rax
    rdi = t205;

    // 0x140e7a557: mov rcx, rdi
    rcx = v11644;

    // 0x140e7a55a: shr rcx, 0x3c
    rcx = t206;

    // 0x140e7a55e: mov r8, rdi
    r8 = v11644;

    // 0x140e7a561: shr r8, 0x20
    r8 = t207;

    // 0x140e7a565: shr r8, cl
    r8 = t208;

    // 0x140e7a568: xor r8, rdi
    r8 = t209;

    // 0x140e7a56b: imul r8, rax
    r8 = t210;

    // 0x140e7a56f: xor r8, r11
    r8 = t211;

    // 0x140e7a57c: xor rcx, r8
    rcx = t212;

    // 0x140e7a57f: imul r10, r13
    r10 = t213;

    // 0x140e7a583: mov rax, qword ptr [rbp - 0x60]
    rax = v8569;

    // 0x140e7a589: mov r9, qword ptr [rbp - 0x20]
    r9 = v8597;

    // 0x140e7a590: lea r15, [r14 + r10]
    r15 = t214;

    // 0x140e7a594: add r15, r12
    r15 = t215;

    // 0x140e7a5a1: sub rsi, r15
    rsi = t216;

    // 0x140e7a5ac: imul rsi, rax
    rsi = v11729;

    // 0x140e7a5b0: or rcx, rdx
    rcx = t217;

    // 0x140e7a5b3: sete dl
    rdx = t218;

    // 0x140e7a5c0: mov rax, rbx
    rax = v11505;

    // 0x140e7a5c3: xor rax, rdi
    rax = t219;

    // 0x140e7a5c6: imul rax, rdi
    rax = t220;

    // 0x140e7a5ca: mov rcx, rax
    rcx = v11774;

    // 0x140e7a5cd: shr rcx, 0x3c
    rcx = t221;

    // 0x140e7a5d1: mov r8, rax
    r8 = v11774;

    // 0x140e7a5d4: shr r8, 0x20
    r8 = t222;

    // 0x140e7a5d8: shr r8, cl
    r8 = t223;

    // 0x140e7a5db: mov rcx, qword ptr [rbp - 0x50]
    rcx = v9971;

    // 0x140e7a5df: mov r12, qword ptr [rbp - 0x40]
    r12 = v10319;

    // 0x140e7a5e3: mov r13, qword ptr [rbp - 0xf0]
    r13 = v10338;

    // 0x140e7a5ee: and dl, r9b
    rdx = t224;

    // 0x140e7a5f1: xor r8, rax
    r8 = t225;

    // 0x140e7a5f4: imul r8, rdi
    r8 = t226;

    // 0x140e7a5f8: xor r8, r11
    r8 = t227;

    // 0x140e7a60d: sete cl
    rcx = t228;

    // 0x140e7a610: movzx eax, dl
    rax = t229;

    // 0x140e7a613: and ecx, eax
    rcx = t230;

    // 0x140e7a615: mov r8, rcx
    r8 = v11864;

    // 0x140e7a622: xor rbx, rax
    rbx = t231;

    // 0x140e7a625: imul rbx, rax
    rbx = t232;

    // 0x140e7a629: mov rcx, rbx
    rcx = v11882;

    // 0x140e7a62c: shr rcx, 0x3c
    rcx = t233;

    // 0x140e7a630: mov rdi, rbx
    rdi = v11882;

    // 0x140e7a633: shr rdi, 0x20
    rdi = t234;

    // 0x140e7a637: shr rdi, cl
    rdi = t235;

    // 0x140e7a63a: xor rdi, rbx
    rdi = t236;

    // 0x140e7a63d: imul rdi, rax
    rdi = t237;

    // 0x140e7a641: xor rdi, r11
    rdi = t238;

    // 0x140e7a648: mov rax, rdi
    rax = v11922;

    // 0x140e7a64b: sub rax, qword ptr [rbp - 0xc8]
    rax = t239;

    // 0x140e7a652: sub rax, r14
    rax = t240;

    // 0x140e7a655: sub rax, r10
    rax = t241;

    // 0x140e7a658: sub rax, rsi
    rax = t242;

    // 0x140e7a665: add rcx, rax
    rcx = t243;

    // 0x140e7a668: add r15, qword ptr [rbp - 0xc0]
    r15 = t244;

    // 0x140e7a66f: add r15, rsi
    r15 = t245;

    // 0x140e7a67c: add rax, r15
    rax = t246;

    // 0x140e7a67f: imul rcx, r8
    rcx = t247;

    // 0x140e7a683: mov r13, r8
    r13 = v11871;

    // 0x140e7a686: add rax, rcx
    rax = t248;

    // 0x140e7a68d: mov r15, qword ptr [rbp - 0xd0]
    r15 = v10928;

    // 0x140e7a694: mov rax, r15
    rax = v12035;

    // 0x140e7a697: mov r11, qword ptr [rbp - 0x38]
    r11 = v8552;

    // 0x140e7a69b: imul rax, r11
    rax = t249;

    // 0x140e7a6a9: imul rcx, rax
    rcx = t250;

    // 0x140e7a6b7: imul rsi, rax
    rsi = t251;

    // 0x140e7a6da: sub rsi, r11
    rsi = t252;

    // 0x140e7a6dd: add rax, rsi
    rax = t253;

    // 0x140e7a6e0: mov r9, qword ptr [rbp - 0x68]
    r9 = v11357;

    // 0x140e7a6e4: imul rax, r9
    rax = v12081;

    // 0x140e7a6e8: mov rbx, qword ptr [rbp - 0x48]
    rbx = v9822;

    // 0x140e7a6ec: add rbx, rsi
    rbx = t254;

    // 0x140e7a6ef: sub rbx, rax
    rbx = t255;

    // 0x140e7a6f2: mov r14, qword ptr [rbp - 0x10]
    r14 = v11440;

    // 0x140e7a6f6: imul rbx, r14
    rbx = t256;

    // 0x140e7a704: mov r10, qword ptr [rbp - 0x60]
    r10 = v8569;

    // 0x140e7a70b: mov rdi, qword ptr [rbp - 0x90]
    rdi = v8565;

    // 0x140e7a715: add r8, rsi
    r8 = t257;

    // 0x140e7a718: sub r8, rax
    r8 = t258;

    // 0x140e7a71b: sub r8, rbx
    r8 = t259;

    // 0x140e7a728: add rdx, r8
    rdx = t260;

    // 0x140e7a739: add r8, rsi
    r8 = t261;

    // 0x140e7a73c: mov r12, qword ptr [rbp - 0x28]
    r12 = v11737;

    // 0x140e7a740: imul rdx, r12
    rdx = v12166;

    // 0x140e7a744: sub r8, rax
    r8 = t262;

    // 0x140e7a747: sub r8, rbx
    r8 = t263;

    // 0x140e7a74a: sub r8, rdx
    r8 = t264;

    // 0x140e7a757: add rsi, r8
    rsi = t265;

    // 0x140e7a75a: add rcx, r11
    rcx = t266;

    // 0x140e7a75d: add rcx, rax
    rcx = t267;

    // 0x140e7a760: add rcx, rbx
    rcx = t268;

    // 0x140e7a763: add rcx, rdx
    rcx = t269;

    // 0x140e7a766: mov rbx, r13
    rbx = v12014;

    // 0x140e7a769: imul rsi, r13
    rsi = t270;

    // 0x140e7a76d: add rcx, rsi
    rcx = t271;

    // 0x140e7a770: mov rax, qword ptr [rbp - 0xf8]
    rax = v10764;

    // 0x140e7a777: or rax, qword ptr [rbp - 0x100]
    rax = t272;

    // 0x140e7a77e: mov rdi, qword ptr [rbp - 0x58]
    rdi = v10851;

    // 0x140e7a782: or rdi, rax
    rdi = t273;

    // 0x140e7a785: or rdi, qword ptr [rbp - 0x108]
    rdi = v12285;

    // 0x140e7a79a: mov rax, qword ptr [rbp - 0xa8]
    rax = v8746;

    // 0x140e7a7a1: imul rsi, rax
    rsi = t274;

    // 0x140e7a7a5: mov r13, r14
    r13 = v12113;

    // 0x140e7a7a8: or r13, r9
    r13 = t275;

    // 0x140e7a7ab: or rdi, r13
    rdi = t276;

    // 0x140e7a7ae: mov r8, rdi
    r8 = v12318;

    // 0x140e7a7b1: mov r14, rdi
    r14 = v12318;

    // 0x140e7a7b4: imul r8, rax
    r8 = t277;

    // 0x140e7a7b8: mov rdi, rax
    rdi = v12303;

    // 0x140e7a7c9: imul rax, r8
    rax = t278;

    // 0x140e7a7cd: add rax, rsi
    rax = t279;

    // 0x140e7a7d0: imul r8, rdx
    r8 = t280;

    // 0x140e7a7d4: imul r9, rdi
    r9 = t281;

    // 0x140e7a7d8: add r8, r9
    r8 = t282;

    // 0x140e7a7db: mov edx, dword ptr [rbp - 0xb8]
    rdx = t283;

    // 0x140e7a7eb: imul r9, rdx
    r9 = t284;

    // 0x140e7a7ef: lea rsi, [r8 + rdx]
    rsi = t285;

    // 0x140e7a7f3: add r9, r8
    r9 = t286;

    // 0x140e7a7f6: imul rsi, r12
    rsi = v12376;

    // 0x140e7a7fa: sub r9, rsi
    r9 = t287;

    // 0x140e7a7fd: add rsi, rax
    rsi = t288;

    // 0x140e7a800: imul r9, rbx
    r9 = t289;

    // 0x140e7a804: add rsi, r9
    rsi = t290;

    // 0x140e7a814: mov rdi, qword ptr [rbp - 0x110]
    rdi = v9118;

    // 0x140e7a82b: mov rdi, r13
    rdi = v12311;

    // 0x140e7a82e: or rdi, r12
    rdi = t291;

    // 0x140e7a835: mov r10, qword ptr [rbp - 0x70]
    r10 = v10622;

    // 0x140e7a839: or r10, r15
    r10 = t292;

    // 0x140e7a83c: mov r9, r15
    r9 = v12035;

    // 0x140e7a843: or r10, rbx
    r10 = t293;

    // 0x140e7a846: or r10, rdi
    r10 = t294;

    // 0x140e7a849: imul r10, rdx
    r10 = t295;

    // 0x140e7a85a: add r8, r10
    r8 = t296;

    // 0x140e7a85d: mov r15, r12
    r15 = v12188;

    // 0x140e7a860: or r15, rbx
    r15 = t297;

    // 0x140e7a863: or r14, r15
    r14 = t298;

    // 0x140e7a874: imul rax, r14
    rax = t299;

    // 0x140e7a882: add rdx, rax
    rdx = t300;

    // 0x140e7a885: imul rdx, qword ptr [rbp - 0x128]
    rdx = t301;

    // 0x140e7a88d: mov r14, qword ptr [rbp - 0xd8]
    r14 = v11290;

    // 0x140e7a894: or r14, qword ptr [rbp - 0xe0]
    r14 = t302;

    // 0x140e7a89b: mov rax, qword ptr [rbp - 0x78]
    rax = v8906;

    // 0x140e7a89f: mov rbx, qword ptr [rbp - 0x30]
    rbx = v8776;

    // 0x140e7a8a3: sub rbx, rax
    rbx = t303;

    // 0x140e7a8b2: mov rdi, qword ptr [rbp - 0x138]
    rdi = v8659;

    // 0x140e7a8bc: or r14, qword ptr [rbp - 0xe8]
    r14 = t304;

    // 0x140e7a8c3: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8567;

    // 0x140e7a8ca: mov r14, qword ptr [rbp - 0x20]
    r14 = v12016;

    // 0x140e7a8e6: setne dl
    rdx = t305;

    // 0x140e7a8e9: or dl, dil
    rdx = t305;

    // 0x140e7a8ec: and dl, r10b
    rdx = t306;

    // 0x140e7a8ef: or r11, rdi
    r11 = v12604;

    // 0x140e7a8f2: mov r10, r9
    r10 = v12476;

    // 0x140e7a8f5: mov rsi, r9
    rsi = v12476;

    // 0x140e7a8f8: mov r9, qword ptr [rbp - 0xb0]
    r9 = v8841;

    // 0x140e7a8ff: imul rsi, r9
    rsi = t307;

    // 0x140e7a903: mov r8, rsi
    r8 = v12708;

    // 0x140e7a90a: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8552;

    // 0x140e7a90e: sub rdi, r9
    rdi = t308;

    // 0x140e7a91b: imul rsi, r8
    rsi = t309;

    // 0x140e7a91f: add rdi, rsi
    rdi = t310;

    // 0x140e7a922: mov rcx, rdi
    rcx = v12741;

    // 0x140e7a92f: imul rdi, r9
    rdi = t311;

    // 0x140e7a933: add rdi, rsi
    rdi = t312;

    // 0x140e7a940: mov r14, qword ptr [rbp - 0x90]
    r14 = v8565;

    // 0x140e7a94b: mov rax, qword ptr [rbp - 0x80]
    rax = v8867;

    // 0x140e7a94f: sub rsi, rax
    rsi = v12769;

    // 0x140e7a95f: imul r8, qword ptr [rbp - 0x68]
    r8 = v12785;

    // 0x140e7a964: mov rsi, qword ptr [rbp - 0x18]
    rsi = v9726;

    // 0x140e7a968: sub rsi, rax
    rsi = v12797;

    // 0x140e7a96e: mov r9, qword ptr [rbp - 0x10]
    r9 = v11440;

    // 0x140e7a972: imul rsi, r9
    rsi = t313;

    // 0x140e7a976: add rsi, r8
    rsi = t314;

    // 0x140e7a979: or r11, r9
    r11 = v12815;

    // 0x140e7a97c: or r11, r15
    r11 = t315;

    // 0x140e7a97f: imul rcx, r13
    rcx = t316;

    // 0x140e7a987: sub rdi, rcx
    rdi = t317;

    // 0x140e7a98a: imul rdi, r15
    rdi = t318;

    // 0x140e7a98e: add rax, rsi
    rax = v12821;

    // 0x140e7a995: neg rsi
    rsi = t319;

    // 0x140e7a998: imul rsi, r15
    rsi = t320;

    // 0x140e7a9a0: movzx r9d, dl
    r9 = t321;

    // 0x140e7a9a4: or r15, r9
    r15 = t322;

    // 0x140e7a9a7: imul r15, rbx
    r15 = t323;

    // 0x140e7a9ab: add r15, qword ptr [rbp - 0x78]
    r15 = t324;

    // 0x140e7a9e0: imul r11, r8
    r11 = t325;

    // 0x140e7a9f1: add rsi, r11
    rsi = t326;

    // 0x140e7a9fc: mov rbx, r12
    rbx = v12620;

    // 0x140e7a9ff: mov rax, r10
    rax = v12702;

    // 0x140e7aa02: mov r8, r10
    r8 = v12702;

    // 0x140e7aa05: mov rcx, qword ptr [rbp - 0x148]
    rcx = v8815;

    // 0x140e7aa2c: mov rax, qword ptr [rbp - 0x130]
    rax = v9649;

    // 0x140e7aa33: sub rax, rcx
    rax = v13025;

    // 0x140e7aa36: add rax, rsi
    rax = v13027;

    // 0x140e7aa39: imul rax, r13
    rax = t327;

    // 0x140e7aa3d: add rdx, rcx
    rdx = v13007;

    // 0x140e7aa40: add rdx, rax
    rdx = v13043;

    // 0x140e7aa43: sub rsi, rax
    rsi = t328;

    // 0x140e7aa54: add rax, rsi
    rax = v13063;

    // 0x140e7aa57: mov r11, qword ptr [rbp - 0x28]
    r11 = v11737;

    // 0x140e7aa5b: imul rsi, r11
    rsi = v13063;

    // 0x140e7aa5f: add rdx, rsi
    rdx = t329;

    // 0x140e7aa65: mov r12, qword ptr [rbp - 0x40]
    r12 = v12260;

    // 0x140e7aa6d: add rax, rdx
    rax = v13091;

    // 0x140e7aa95: mov r10, qword ptr [rbp - 0x120]
    r10 = v10445;

    // 0x140e7aac4: add rax, rsi
    rax = v13138;

    // 0x140e7aad9: add rsi, r10
    rsi = v13176;

    // 0x140e7aadc: mov r15, qword ptr [rbp - 0x70]
    r15 = v10622;

    // 0x140e7aae4: add rax, rsi
    rax = v13196;

    // 0x140e7aae7: sub r10, rsi
    r10 = v13176;

    // 0x140e7aafc: add rdx, qword ptr [rbp - 0xb8]
    rdx = v8828;

    // 0x140e7ab03: add rsi, r10
    rsi = v13208;

    // 0x140e7ab06: add rdx, r10
    rdx = v13226;

    // 0x140e7ab09: mov r10, r8
    r10 = v13005;

    // 0x140e7ab10: add rax, rsi
    rax = v13252;

    // 0x140e7ab13: sub rdx, rsi
    rdx = v13242;

    // 0x140e7ab16: mov rsi, qword ptr [rbp - 0x48]
    rsi = v12449;

    // 0x140e7ab1a: or rsi, r12
    rsi = t330;

    // 0x140e7ab1d: imul rdx, rsi
    rdx = t331;

    // 0x140e7ab21: add rdx, rax
    rdx = v13281;

    // 0x140e7ab35: imul rax, qword ptr [rbp - 0x30]
    rax = t332;

    // 0x140e7ab3a: add rax, qword ptr [rbp - 0xb0]
    rax = t333;

    // 0x140e7ab41: add rax, qword ptr [rbp - 0x38]
    rax = t334;

    // 0x140e7ab45: add rdi, rax
    rdi = t335;

    // 0x140e7ab4f: mov rax, qword ptr [rbp - 0x18]
    rax = v12897;

    // 0x140e7ab53: add rax, qword ptr [rbp - 0x80]
    rax = t336;

    // 0x140e7ab68: imul rax, qword ptr [rbp - 0x58]
    rax = t337;

    // 0x140e7ab77: add rdx, rax
    rdx = t338;

    // 0x140e7ab7a: imul rdx, qword ptr [rbp - 0x150]
    rdx = t339;

    // 0x140e7ab93: mov rdx, qword ptr [rbp - 0x98]
    rdx = v8893;

    // 0x140e7ab9a: imul rax, rdx
    rax = t340;

    // 0x140e7ab9e: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v8746;

    // 0x140e7aba5: sub rdx, rsi
    rdx = t341;

    // 0x140e7aba8: mov r13, r11
    r13 = v13085;

    // 0x140e7abab: or r9, r11
    r9 = t342;

    // 0x140e7abae: imul r9, rdx
    r9 = t343;

    // 0x140e7abb2: sub rax, rsi
    rax = t344;

    // 0x140e7abb5: sub rax, r9
    rax = t345;

    // 0x140e7abb8: imul rax, r12
    rax = t346;

    // 0x140e7abbc: add rax, r9
    rax = t347;

    // 0x140e7abbf: add rax, rsi
    rax = t348;

    // 0x140e7abd3: imul r8, r15
    r8 = v13475;

    // 0x140e7abe4: add rsi, qword ptr [rbp - 0x118]
    rsi = t349;

    // 0x140e7abeb: imul rsi, r10
    rsi = t350;

    // 0x140e7abef: mov rdi, r10
    rdi = v13250;

    // 0x140e7abfc: add rax, r14
    rax = v13505;

    // 0x140e7abff: imul rax, r15
    rax = v13507;

    // 0x140e7ac13: imul rdx, r10
    rdx = t351;

    // 0x140e7ac17: mov r11, qword ptr [rbp - 0x78]
    r11 = v8906;

    // 0x140e7ac1b: imul rdi, r11
    rdi = t352;

    // 0x140e7ac29: imul r9, rdi
    r9 = t353;

    // 0x140e7ac37: imul r10, rdi
    r10 = t354;

    // 0x140e7ac3b: add r9, r11
    r9 = t355;

    // 0x140e7ac3e: sub r10, r11
    r10 = t356;

    // 0x140e7ac59: add r11, r10
    r11 = t357;

    // 0x140e7ac5c: mov rbx, qword ptr [rbp - 0x68]
    rbx = v11357;

    // 0x140e7ac60: imul r11, rbx
    r11 = v13586;

    // 0x140e7ac64: add r9, r11
    r9 = t358;

    // 0x140e7ac67: sub r10, r11
    r10 = t359;

    // 0x140e7ac77: add r11, r10
    r11 = t360;

    // 0x140e7ac7a: mov r15, qword ptr [rbp - 0x10]
    r15 = v11440;

    // 0x140e7ac7e: imul r11, r15
    r11 = t361;

    // 0x140e7ac82: add r9, r11
    r9 = t362;

    // 0x140e7ac85: sub r10, r11
    r10 = t363;

    // 0x140e7ac92: mov r11, qword ptr [rbp - 0x140]
    r11 = v9954;

    // 0x140e7ac9d: add r11, r10
    r11 = v13648;

    // 0x140e7aca0: add rdi, r10
    rdi = v13648;

    // 0x140e7aca3: imul r11, r13
    r11 = v13664;

    // 0x140e7aca7: add r9, r11
    r9 = t364;

    // 0x140e7acaa: sub rdi, r11
    rdi = t365;

    // 0x140e7acad: mov r11, r12
    r11 = v13107;

    // 0x140e7acb0: imul rdi, r12
    rdi = t366;

    // 0x140e7acb4: add rdi, r9
    rdi = t367;

    // 0x140e7acb7: mov r12, qword ptr [rbp - 0xa0]
    r12 = v8567;

    // 0x140e7acd0: imul rdi, qword ptr [rbp - 0x70]
    rdi = v13727;

    // 0x140e7acd5: sub r8, rsi
    r8 = t368;

    // 0x140e7ace2: add r9, r8
    r9 = t369;

    // 0x140e7ace5: add r8, qword ptr [rbp - 0x50]
    r8 = t370;

    // 0x140e7ace9: imul r9, rbx
    r9 = v13743;

    // 0x140e7aced: sub r8, r9
    r8 = t371;

    // 0x140e7acfa: add r10, r8
    r10 = t372;

    // 0x140e7ad04: add rdi, rsi
    rdi = t373;

    // 0x140e7ad07: add rdi, r9
    rdi = t374;

    // 0x140e7ad14: add rsi, rdi
    rsi = t375;

    // 0x140e7ad17: imul r10, r11
    r10 = t376;

    // 0x140e7ad1b: add rsi, r10
    rsi = t377;

    // 0x140e7ad26: sub r14, rdx
    r14 = t378;

    // 0x140e7ad33: add rsi, r14
    rsi = t379;

    // 0x140e7ad36: imul rsi, rbx
    rsi = v13848;

    // 0x140e7ad3a: sub r14, rsi
    r14 = t380;

    // 0x140e7ad47: add rdi, r14
    rdi = t381;

    // 0x140e7ad4a: imul rdi, r15
    rdi = t382;

    // 0x140e7ad4e: sub r14, rdi
    r14 = t383;

    // 0x140e7ad5b: add r8, r14
    r8 = t384;

    // 0x140e7ad5e: imul r8, r13
    r8 = v13892;

    // 0x140e7ad62: sub r14, r8
    r14 = t385;

    // 0x140e7ad6f: add r9, r14
    r9 = t386;

    // 0x140e7ad72: imul r9, r11
    r9 = t387;

    // 0x140e7ad76: add rcx, qword ptr [rbp - 0x88]
    rcx = v8789;

    // 0x140e7ad80: add rcx, rdx
    rcx = t388;

    // 0x140e7ad83: add rcx, rsi
    rcx = t389;

    // 0x140e7ad86: add rcx, rdi
    rcx = t390;

    // 0x140e7ad89: add rcx, r8
    rcx = t391;

    // 0x140e7ad8c: add rcx, r9
    rcx = t392;

    // 0x140e7ad99: add rax, rcx
    rax = t393;

    // 0x140e7ad9c: add rax, qword ptr [rbp - 0x20]
    rax = t394;

    // 0x140e7ada7: pop rbp
    rbp = v8512;

    // 0x14044095d: mov rsp, r12
    rsp = v13714;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12266;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12410;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12517;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12568;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v12927;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13113;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v13285;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13326;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8056;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v13347;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13382;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13456;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13706;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c4eed: movabs r14, 0xd1597c55d916a29a
    r14 = 0xd1597c55d916a29a;

    // 0x1401c4f01: mov r8, rdx
    r8 = v14082;

    // 0x1401c4f04: imul r8, rax
    r8 = t395;

    // 0x1401c4f08: mov rsi, r8
    rsi = v14232;

    // 0x1401c4f0b: shr rsi, 0x20
    rsi = t396;

    // 0x1401c4f0f: mov rcx, r8
    rcx = v14232;

    // 0x1401c4f12: shr rcx, 0x3c
    rcx = t397;

    // 0x1401c4f16: shr rsi, cl
    rsi = t398;

    // 0x1401c4f23: xor rsi, r8
    rsi = t399;

    // 0x1401c4f26: imul rsi, rax
    rsi = t400;

    // 0x1401c4f2f: xor rsi, rdx
    rsi = t401;

    // 0x1401c4f3c: imul r13, rsi
    r13 = t402;

    // 0x1401c4f40: mov r8, r13
    r8 = v14294;

    // 0x1401c4f43: xor r8, rcx
    r8 = t403;

    // 0x1401c4f48: lea rdi, [rsp + 0x8e]
    rdi = 0x7fff001fef9e;

    // 0x1401c4f50: mov rcx, rdi
    rcx = v14314;

    // 0x14027c200: mov rax, rcx
    rax = v14316;

    // 0x14027c219: movlhps xmm0, xmm0
    zmm0 = 0x0;

    // 0x140272012: sub rsp, 0x10
    rsp = 0x7fff001fee80;

    // 0x14027201c: mov r9d, eax
    r9 = 0xd;

    // 0x140272026: xor r8b, r8b
    r8 = t404;

    // 0x140272029: cpuid
    rax = 0x306a9;
    rdx = 0xbfebfbff;

    // 0x140272040: mov bl, 8
    rbx = 0x2100808;

    // 0x140272042: mov r8b, bl
    r8 = t405;

    // 0x140272051: xor ecx, ecx
    rcx = 0x0;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t406;
    *(uint8_t*)0x7fff001fee4e = t407;
    *(uint8_t*)0x7fff001fee4d = t408;
    *(uint8_t*)0x7fff001fee4c = t409;
    *(uint8_t*)0x7fff001fee4b = t410;
    *(uint8_t*)0x7fff001fee4a = t411;
    *(uint8_t*)0x7fff001fee49 = t412;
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
    *(uint8_t*)0x7fff001fee77 = t413;
    *(uint8_t*)0x7fff001fee76 = t414;
    *(uint8_t*)0x7fff001fee75 = t415;
    *(uint8_t*)0x7fff001fee74 = t416;
    *(uint8_t*)0x7fff001fee73 = t417;
    *(uint8_t*)0x7fff001fee72 = t418;
    *(uint8_t*)0x7fff001fee71 = t419;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t420;
    *(uint8_t*)0x7fff001fee96 = t421;
    *(uint8_t*)0x7fff001fee95 = t422;
    *(uint8_t*)0x7fff001fee94 = t423;
    *(uint8_t*)0x7fff001fee93 = t424;
    *(uint8_t*)0x7fff001fee92 = t425;
    *(uint8_t*)0x7fff001fee91 = t426;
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
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t427;
    *(uint8_t*)0x7fff001feece = t428;
    *(uint8_t*)0x7fff001feecd = t429;
    *(uint8_t*)0x7fff001feecc = t430;
    *(uint8_t*)0x7fff001feecb = t431;
    *(uint8_t*)0x7fff001feeca = t432;
    *(uint8_t*)0x7fff001feec9 = t433;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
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
    *(uint8_t*)0x7fff001fef2f = t441;
    *(uint8_t*)0x7fff001fef2e = t442;
    *(uint8_t*)0x7fff001fef2d = t443;
    *(uint8_t*)0x7fff001fef2c = t444;
    *(uint8_t*)0x7fff001fef2b = t445;
    *(uint8_t*)0x7fff001fef2a = t446;
    *(uint8_t*)0x7fff001fef29 = t447;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t448;
    *(uint8_t*)0x7fff001fef3e = t449;
    *(uint8_t*)0x7fff001fef3d = t450;
    *(uint8_t*)0x7fff001fef3c = t451;
    *(uint8_t*)0x7fff001fef3b = t452;
    *(uint8_t*)0x7fff001fef3a = t453;
    *(uint8_t*)0x7fff001fef39 = t454;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t455;
    *(uint8_t*)0x7fff001fef46 = t456;
    *(uint8_t*)0x7fff001fef45 = t457;
    *(uint8_t*)0x7fff001fef44 = t458;
    *(uint8_t*)0x7fff001fef43 = t459;
    *(uint8_t*)0x7fff001fef42 = t460;
    *(uint8_t*)0x7fff001fef41 = t461;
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
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t462;
    *(uint8_t*)0x7fff001fef66 = t463;
    *(uint8_t*)0x7fff001fef65 = t464;
    *(uint8_t*)0x7fff001fef64 = t465;
    *(uint8_t*)0x7fff001fef63 = t466;
    *(uint8_t*)0x7fff001fef62 = t467;
    *(uint8_t*)0x7fff001fef61 = t468;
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
    *(uint8_t*)0x7fff001fef97 = t469;
    *(uint8_t*)0x7fff001fef96 = t470;
    *(uint8_t*)0x7fff001fef95 = t471;
    *(uint8_t*)0x7fff001fef94 = t472;
    *(uint8_t*)0x7fff001fef93 = t473;
    *(uint8_t*)0x7fff001fef92 = t474;
    *(uint8_t*)0x7fff001fef91 = t475;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t476;
    *(uint8_t*)0x7fff001fef9e = t477;
    *(uint8_t*)0x7fff001fef9d = t478;
    *(uint8_t*)0x7fff001fef9c = t479;
    *(uint8_t*)0x7fff001fef9b = t480;
    *(uint8_t*)0x7fff001fef9a = t481;
    *(uint8_t*)0x7fff001fef99 = t482;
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
    *(uint8_t*)0x7fff001fefb7 = t483;
    *(uint8_t*)0x7fff001fefb6 = t484;
    *(uint8_t*)0x7fff001fefb5 = t485;
    *(uint8_t*)0x7fff001fefb4 = t486;
    *(uint8_t*)0x7fff001fefb3 = t487;
    *(uint8_t*)0x7fff001fefb2 = t488;
    *(uint8_t*)0x7fff001fefb1 = t489;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d43a7: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14132fac2: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14132fad3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412a7efa: push rbp
    *(uint8_t*)0x7fff001fee37 = t462;
    *(uint8_t*)0x7fff001fee36 = t463;
    *(uint8_t*)0x7fff001fee35 = t464;
    *(uint8_t*)0x7fff001fee34 = t465;
    *(uint8_t*)0x7fff001fee33 = t466;
    *(uint8_t*)0x7fff001fee32 = t467;
    *(uint8_t*)0x7fff001fee31 = t468;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412a7f09: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x1412a7f15: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t490;
    *(uint8_t*)0x7fff001fedbe = t491;
    *(uint8_t*)0x7fff001fedbd = t492;
    *(uint8_t*)0x7fff001fedbc = t493;
    *(uint8_t*)0x7fff001fedbb = t494;
    *(uint8_t*)0x7fff001fedba = t495;
    *(uint8_t*)0x7fff001fedb9 = t496;
    *(uint64_t*)0x7fff001fedb8 = v2805;

    // 0x1412a7f1e: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t497;
    *(uint8_t*)0x7fff001fed26 = t498;
    *(uint8_t*)0x7fff001fed25 = t499;
    *(uint8_t*)0x7fff001fed24 = t500;
    *(uint8_t*)0x7fff001fed23 = t501;
    *(uint8_t*)0x7fff001fed22 = t502;
    *(uint8_t*)0x7fff001fed21 = t503;
    *(uint64_t*)0x7fff001fed20 = v2818;

    // 0x1412a7f2d: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t504;
    *(uint8_t*)0x7fff001fedde = t505;
    *(uint8_t*)0x7fff001feddd = t506;
    *(uint8_t*)0x7fff001feddc = t507;
    *(uint8_t*)0x7fff001feddb = t508;
    *(uint8_t*)0x7fff001fedda = t509;
    *(uint8_t*)0x7fff001fedd9 = t510;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x1412a7f45: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x53682911af9329cf;

    // 0x1412a7f4b: mov qword ptr [rbp - 0xc0], rcx
    *(uint64_t*)0x7fff001fed70 = v2863;

    // 0x1412a7f5e: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x53682911af9329d0;

    // 0x1412a7f67: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v2893;

    // 0x1412a7f8a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = t511;
    *(uint8_t*)0x7fff001fedf6 = t512;
    *(uint8_t*)0x7fff001fedf5 = t513;
    *(uint8_t*)0x7fff001fedf4 = t514;
    *(uint8_t*)0x7fff001fedf3 = t515;
    *(uint8_t*)0x7fff001fedf2 = t516;
    *(uint8_t*)0x7fff001fedf1 = t517;
    *(uint64_t*)0x7fff001fedf0 = v2921;

    // 0x1412a7fad: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t518;
    *(uint8_t*)0x7fff001fedb6 = t519;
    *(uint8_t*)0x7fff001fedb5 = t520;
    *(uint8_t*)0x7fff001fedb4 = t521;
    *(uint8_t*)0x7fff001fedb3 = t522;
    *(uint8_t*)0x7fff001fedb2 = t523;
    *(uint8_t*)0x7fff001fedb1 = t524;
    *(uint64_t*)0x7fff001fedb0 = v2966;

    // 0x1412a7fc5: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v2985;

    // 0x1412a7fd4: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v2998;

    // 0x1412a7fe3: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t525;
    *(uint8_t*)0x7fff001fed8e = t526;
    *(uint8_t*)0x7fff001fed8d = t527;
    *(uint8_t*)0x7fff001fed8c = t528;
    *(uint8_t*)0x7fff001fed8b = t529;
    *(uint8_t*)0x7fff001fed8a = t530;
    *(uint8_t*)0x7fff001fed89 = t531;
    *(uint64_t*)0x7fff001fed88 = v3011;

    // 0x1412a7ff2: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = t532;
    *(uint8_t*)0x7fff001fed1e = t533;
    *(uint8_t*)0x7fff001fed1d = t534;
    *(uint8_t*)0x7fff001fed1c = t535;
    *(uint8_t*)0x7fff001fed1b = t536;
    *(uint8_t*)0x7fff001fed1a = t537;
    *(uint8_t*)0x7fff001fed19 = t538;
    *(uint64_t*)0x7fff001fed18 = v3024;

    // 0x1412a8001: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t539;
    *(uint8_t*)0x7fff001fed16 = t540;
    *(uint8_t*)0x7fff001fed15 = t541;
    *(uint8_t*)0x7fff001fed14 = t542;
    *(uint8_t*)0x7fff001fed13 = t543;
    *(uint8_t*)0x7fff001fed12 = t544;
    *(uint8_t*)0x7fff001fed11 = t545;
    *(uint64_t*)0x7fff001fed10 = v3037;

    // 0x1412a8010: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t546;
    *(uint8_t*)0x7fff001fed0e = t547;
    *(uint8_t*)0x7fff001fed0d = t548;
    *(uint8_t*)0x7fff001fed0c = t549;
    *(uint8_t*)0x7fff001fed0b = t550;
    *(uint8_t*)0x7fff001fed0a = t551;
    *(uint8_t*)0x7fff001fed09 = t552;
    *(uint64_t*)0x7fff001fed08 = v3050;

    // 0x1412a8035: mov qword ptr [rbp - 0x38], r15
    *(uint64_t*)0x7fff001fedf8 = v2983;

    // 0x1412a80e9: mov qword ptr [rbp - 0x70], r14
    *(uint64_t*)0x7fff001fedc0 = v3228;

    // 0x1412a813c: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a814c: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3405;

    // 0x1412a817e: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3469;

    // 0x1412a8182: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v3074;

    // 0x1412a8189: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v3099;

    // 0x1412a81a0: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3523;

    // 0x1412a821d: mov qword ptr [rbp - 0xb8], r14
    *(uint64_t*)0x7fff001fed78 = v3548;

    // 0x1412a8246: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3633;

    // 0x1412a82a1: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a82ba: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v3849;

    // 0x1412a82e9: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3900;

    // 0x1412a82ed: mov qword ptr [rbp - 0xa0], rbx
    *(uint64_t*)0x7fff001fed90 = v3063;

    // 0x1412a8329: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a8337: cmp cx, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a833f: mov qword ptr [rbp - 0x108], r12
    *(uint64_t*)0x7fff001fed28 = v2673;

    // 0x1412a8369: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v4092;

    // 0x1412a837c: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a8395: cmp r15w, ax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a839c: test di, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a83a9: test cx, cx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a849b: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4525;

    // 0x1412a84b3: mov byte ptr [rbp - 2], r10b
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1412a84cd: mov dword ptr [rbp - 0x84], edx
    *(uint32_t*)0x7fff001fedac = 0x1;

    // 0x1412a84e1: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4631;

    // 0x1412a85a8: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v4780;

    // 0x1412a863a: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a864a: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5043;

    // 0x1412a8687: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v5095;

    // 0x1412a881a: mov qword ptr [rbp - 0x90], rbx
    *(uint64_t*)0x7fff001feda0 = v5179;

    // 0x1412a8892: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x3787a347065aee01;

    // 0x1412a88a2: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5729;

    // 0x1412a88d6: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5800;

    // 0x1412a8925: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v5893;

    // 0x1412a8957: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5961;

    // 0x1412a8a10: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t553;
    *(uint8_t*)0x7fff001fed46 = t554;
    *(uint8_t*)0x7fff001fed45 = t555;
    *(uint8_t*)0x7fff001fed44 = t556;
    *(uint8_t*)0x7fff001fed43 = t557;
    *(uint8_t*)0x7fff001fed42 = t558;
    *(uint8_t*)0x7fff001fed41 = t559;
    *(uint64_t*)0x7fff001fed40 = v6164;

    // 0x1412a8a2e: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t560;
    *(uint8_t*)0x7fff001fed4e = t561;
    *(uint8_t*)0x7fff001fed4d = t562;
    *(uint8_t*)0x7fff001fed4c = t563;
    *(uint8_t*)0x7fff001fed4b = t564;
    *(uint8_t*)0x7fff001fed4a = t565;
    *(uint8_t*)0x7fff001fed49 = t566;
    *(uint64_t*)0x7fff001fed48 = v6202;

    // 0x1412a8a3c: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v6222;

    // 0x1412a8a79: mov qword ptr [rcx + r9], rdx
    *(uint64_t*)0x7fff001fed00 = v5369;

    // 0x1412a8a9c: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t567;
    *(uint8_t*)0x7fff001fed56 = t568;
    *(uint8_t*)0x7fff001fed55 = t569;
    *(uint8_t*)0x7fff001fed54 = t570;
    *(uint8_t*)0x7fff001fed53 = t571;
    *(uint8_t*)0x7fff001fed52 = t572;
    *(uint8_t*)0x7fff001fed51 = t573;
    *(uint64_t*)0x7fff001fed50 = v6342;

    // 0x1412a8ad5: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v6406;

    // 0x1412a8b37: mov qword ptr [rbp - 0xd8], r9
    *(uint64_t*)0x7fff001fed58 = v6538;

    // 0x1412a8b82: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v6520;

    // 0x1412a8b89: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6663;

    // 0x1412a8ba3: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v6696;

    // 0x1412a8bed: cmp r8, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412a8bf6: cmp r8, rcx
    *(bytes<0>*)<sym> = v6762;

    // 0x1412a8bfc: cmp r12, rdi
    *(bytes<0>*)<sym> = v6772;

    // 0x1412a8c3e: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v6923;

    // 0x1412a8c49: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t574;
    *(uint8_t*)0x7fff001fedbe = t575;
    *(uint8_t*)0x7fff001fedbd = t576;
    *(uint8_t*)0x7fff001fedbc = t577;
    *(uint8_t*)0x7fff001fedbb = t578;
    *(uint8_t*)0x7fff001fedba = t579;
    *(uint8_t*)0x7fff001fedb9 = t580;
    *(uint64_t*)0x7fff001fedb8 = v6945;

    // 0x1412a8cc9: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t581;
    *(uint8_t*)0x7fff001fedb6 = t582;
    *(uint8_t*)0x7fff001fedb5 = t583;
    *(uint8_t*)0x7fff001fedb4 = t584;
    *(uint8_t*)0x7fff001fedb3 = t585;
    *(uint8_t*)0x7fff001fedb2 = t586;
    *(uint8_t*)0x7fff001fedb1 = t587;
    *(uint64_t*)0x7fff001fedb0 = v7092;

    // 0x1412a8d26: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t588;
    *(uint8_t*)0x7fff001fedde = t589;
    *(uint8_t*)0x7fff001feddd = t590;
    *(uint8_t*)0x7fff001feddc = t591;
    *(uint8_t*)0x7fff001feddb = t592;
    *(uint8_t*)0x7fff001fedda = t593;
    *(uint8_t*)0x7fff001fedd9 = t594;
    *(uint64_t*)0x7fff001fedd8 = v7198;

    // 0x1412a8f66: mov qword ptr [r12], r13
    *(uint64_t*)0x7fff001fee40 = v7872;

    // 0x1412a8f6e: mov qword ptr [r12 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t595;
    *(uint8_t*)0x7fff001fee4e = t596;
    *(uint8_t*)0x7fff001fee4d = t597;
    *(uint8_t*)0x7fff001fee4c = t598;
    *(uint8_t*)0x7fff001fee4b = t599;
    *(uint8_t*)0x7fff001fee4a = t600;
    *(uint8_t*)0x7fff001fee49 = t601;
    *(uint64_t*)0x7fff001fee48 = v7885;

    // 0x1412a8f73: mov qword ptr [r12 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t602;
    *(uint8_t*)0x7fff001fee76 = t603;
    *(uint8_t*)0x7fff001fee75 = t604;
    *(uint8_t*)0x7fff001fee74 = t605;
    *(uint8_t*)0x7fff001fee73 = t606;
    *(uint8_t*)0x7fff001fee72 = t607;
    *(uint8_t*)0x7fff001fee71 = t608;
    *(uint64_t*)0x7fff001fee70 = v7352;

    // 0x1412a8f7c: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t609;
    *(uint8_t*)0x7fff001fee96 = t610;
    *(uint8_t*)0x7fff001fee95 = t611;
    *(uint8_t*)0x7fff001fee94 = t612;
    *(uint8_t*)0x7fff001fee93 = t613;
    *(uint8_t*)0x7fff001fee92 = t614;
    *(uint8_t*)0x7fff001fee91 = t615;
    *(uint64_t*)0x7fff001fee90 = v7909;

    // 0x1412a8f85: mov qword ptr [r12 + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t616;
    *(uint8_t*)0x7fff001feece = t617;
    *(uint8_t*)0x7fff001feecd = t618;
    *(uint8_t*)0x7fff001feecc = t619;
    *(uint8_t*)0x7fff001feecb = t620;
    *(uint8_t*)0x7fff001feeca = t621;
    *(uint8_t*)0x7fff001feec9 = t622;
    *(uint64_t*)0x7fff001feec8 = v7922;

    // 0x1412a8f8d: mov qword ptr [r12 + 0xf0], r11
    *(uint64_t*)0x7fff001fef30 = v7342;

    // 0x1412a8f95: mov qword ptr [r12 + 0xf8], r8
    *(uint8_t*)0x7fff001fef3f = t623;
    *(uint8_t*)0x7fff001fef3e = t624;
    *(uint8_t*)0x7fff001fef3d = t625;
    *(uint8_t*)0x7fff001fef3c = t626;
    *(uint8_t*)0x7fff001fef3b = t627;
    *(uint8_t*)0x7fff001fef3a = t628;
    *(uint8_t*)0x7fff001fef39 = t629;
    *(uint64_t*)0x7fff001fef38 = v7470;

    // 0x1412a8f9d: mov qword ptr [r12 + 0x100], r14
    *(uint8_t*)0x7fff001fef47 = t630;
    *(uint8_t*)0x7fff001fef46 = t631;
    *(uint8_t*)0x7fff001fef45 = t632;
    *(uint8_t*)0x7fff001fef44 = t633;
    *(uint8_t*)0x7fff001fef43 = t634;
    *(uint8_t*)0x7fff001fef42 = t635;
    *(uint8_t*)0x7fff001fef41 = t636;
    *(uint64_t*)0x7fff001fef40 = v7834;

    // 0x1412a8fb6: movzx eax, al
    *(bytes<0>*)<sym> = t637;
    *(bytes<0>*)<sym> = t638;

    // 0x1412a8fc1: cmp qword ptr [rbp - 0x100], 0
    *(bytes<0>*)<sym> = v4525;

    // 0x1412a8fe9: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t639;
    *(uint8_t*)0x7fff001fef66 = t640;
    *(uint8_t*)0x7fff001fef65 = t641;
    *(uint8_t*)0x7fff001fef64 = t642;
    *(uint8_t*)0x7fff001fef63 = t643;
    *(uint8_t*)0x7fff001fef62 = t644;
    *(uint8_t*)0x7fff001fef61 = t645;
    *(uint64_t*)0x7fff001fef60 = v8056;

    // 0x1412a902b: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t646;
    *(uint8_t*)0x7fff001fefb6 = t647;
    *(uint8_t*)0x7fff001fefb5 = t648;
    *(uint8_t*)0x7fff001fefb4 = t649;
    *(uint8_t*)0x7fff001fefb3 = t650;
    *(uint8_t*)0x7fff001fefb2 = t651;
    *(uint8_t*)0x7fff001fefb1 = t652;
    *(uint64_t*)0x7fff001fefb0 = v8151;

    // 0x1412a90a2: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8274;

    // 0x1412a90be: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v8303;

    // 0x140e79ab9: push rbp
    *(uint8_t*)0x7fff001fee37 = t653;
    *(uint8_t*)0x7fff001fee36 = t654;
    *(uint8_t*)0x7fff001fee35 = t655;
    *(uint8_t*)0x7fff001fee34 = t656;
    *(uint8_t*)0x7fff001fee33 = t657;
    *(uint8_t*)0x7fff001fee32 = t658;
    *(uint8_t*)0x7fff001fee31 = t659;
    *(uint64_t*)0x7fff001fee30 = v8512;

    // 0x140e79ac8: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x80;
    *(uint8_t*)0x7fff001fed76 = 0x5f;
    *(uint8_t*)0x7fff001fed75 = 0xb4;
    *(uint8_t*)0x7fff001fed74 = 0xed;
    *(uint8_t*)0x7fff001fed73 = 0xce;
    *(uint8_t*)0x7fff001fed72 = 0x1f;
    *(uint8_t*)0x7fff001fed71 = 0x55;
    *(uint64_t*)0x7fff001fed70 = v8539;

    // 0x140e79ad4: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t660;
    *(uint8_t*)0x7fff001fedfe = t661;
    *(uint8_t*)0x7fff001fedfd = t662;
    *(uint8_t*)0x7fff001fedfc = t663;
    *(uint8_t*)0x7fff001fedfb = t664;
    *(uint8_t*)0x7fff001fedfa = t665;
    *(uint8_t*)0x7fff001fedf9 = t666;
    *(uint64_t*)0x7fff001fedf8 = v8552;

    // 0x140e79b04: cmp r12, rax
    *(bytes<0>*)<sym> = 0x65b554077cd917a;

    // 0x140e79b0d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v8597;

    // 0x140e79b1d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2aca245564dadd1c;

    // 0x140e79b23: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v8629;

    // 0x140e79b33: cmp r12, rax
    *(bytes<0>*)<sym> = 0x2aca245564dadd1b;

    // 0x140e79b3c: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8659;

    // 0x140e79b73: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xee;
    *(uint64_t*)0x7fff001fed90 = v8567;

    // 0x140e79b7e: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t667;
    *(uint8_t*)0x7fff001fed8e = t668;
    *(uint8_t*)0x7fff001fed8d = t669;
    *(uint8_t*)0x7fff001fed8c = t670;
    *(uint8_t*)0x7fff001fed8b = t671;
    *(uint8_t*)0x7fff001fed8a = t672;
    *(uint8_t*)0x7fff001fed89 = t673;
    *(uint64_t*)0x7fff001fed88 = v8746;

    // 0x140e79b95: mov qword ptr [rbp - 0x128], r14
    *(uint8_t*)0x7fff001fed0f = t674;
    *(uint8_t*)0x7fff001fed0e = t675;
    *(uint8_t*)0x7fff001fed0d = t676;
    *(uint8_t*)0x7fff001fed0c = t677;
    *(uint8_t*)0x7fff001fed0b = t678;
    *(uint8_t*)0x7fff001fed0a = t679;
    *(uint8_t*)0x7fff001fed09 = t680;
    *(uint64_t*)0x7fff001fed08 = v8763;

    // 0x140e79ba3: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = t681;
    *(uint8_t*)0x7fff001fee06 = t682;
    *(uint8_t*)0x7fff001fee05 = t683;
    *(uint8_t*)0x7fff001fee04 = t684;
    *(uint8_t*)0x7fff001fee03 = t685;
    *(uint8_t*)0x7fff001fee02 = t686;
    *(uint8_t*)0x7fff001fee01 = t687;
    *(uint64_t*)0x7fff001fee00 = v8776;

    // 0x140e79bae: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8789;

    // 0x140e79bbc: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t688;
    *(uint8_t*)0x7fff001fee0e = t689;
    *(uint8_t*)0x7fff001fee0d = t690;
    *(uint8_t*)0x7fff001fee0c = t691;
    *(uint8_t*)0x7fff001fee0b = t692;
    *(uint8_t*)0x7fff001fee0a = t693;
    *(uint8_t*)0x7fff001fee09 = t694;
    *(uint64_t*)0x7fff001fee08 = v8802;

    // 0x140e79bc7: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v8815;

    // 0x140e79bd5: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t695;
    *(uint8_t*)0x7fff001fed7e = t696;
    *(uint8_t*)0x7fff001fed7d = t697;
    *(uint8_t*)0x7fff001fed7c = t698;
    *(uint8_t*)0x7fff001fed7b = t699;
    *(uint8_t*)0x7fff001fed7a = t700;
    *(uint8_t*)0x7fff001fed79 = t701;
    *(uint64_t*)0x7fff001fed78 = v8828;

    // 0x140e79be3: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = t702;
    *(uint8_t*)0x7fff001fed86 = t703;
    *(uint8_t*)0x7fff001fed85 = t704;
    *(uint8_t*)0x7fff001fed84 = t705;
    *(uint8_t*)0x7fff001fed83 = t706;
    *(uint8_t*)0x7fff001fed82 = t707;
    *(uint8_t*)0x7fff001fed81 = t708;
    *(uint64_t*)0x7fff001fed80 = v8841;

    // 0x140e79bf1: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee1f = t709;
    *(uint8_t*)0x7fff001fee1e = t710;
    *(uint8_t*)0x7fff001fee1d = t711;
    *(uint8_t*)0x7fff001fee1c = t712;
    *(uint8_t*)0x7fff001fee1b = t713;
    *(uint8_t*)0x7fff001fee1a = t714;
    *(uint8_t*)0x7fff001fee19 = t715;
    *(uint64_t*)0x7fff001fee18 = v8854;

    // 0x140e79bfc: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v8867;

    // 0x140e79c07: mov qword ptr [rbp - 0x150], r15
    *(uint8_t*)0x7fff001fece7 = t716;
    *(uint8_t*)0x7fff001fece6 = t717;
    *(uint8_t*)0x7fff001fece5 = t718;
    *(uint8_t*)0x7fff001fece4 = t719;
    *(uint8_t*)0x7fff001fece3 = t720;
    *(uint8_t*)0x7fff001fece2 = t721;
    *(uint8_t*)0x7fff001fece1 = t722;
    *(uint64_t*)0x7fff001fece0 = v8880;

    // 0x140e79c15: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t723;
    *(uint8_t*)0x7fff001fed9e = t724;
    *(uint8_t*)0x7fff001fed9d = t725;
    *(uint8_t*)0x7fff001fed9c = t726;
    *(uint8_t*)0x7fff001fed9b = t727;
    *(uint8_t*)0x7fff001fed9a = t728;
    *(uint8_t*)0x7fff001fed99 = t729;
    *(uint64_t*)0x7fff001fed98 = v8893;

    // 0x140e79c23: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t730;
    *(uint8_t*)0x7fff001fedbe = t731;
    *(uint8_t*)0x7fff001fedbd = t732;
    *(uint8_t*)0x7fff001fedbc = t733;
    *(uint8_t*)0x7fff001fedbb = t734;
    *(uint8_t*)0x7fff001fedba = t735;
    *(uint8_t*)0x7fff001fedb9 = t736;
    *(uint64_t*)0x7fff001fedb8 = v8906;

    // 0x140e79c31: mov qword ptr [r8 + rsi], r9
    *(uint8_t*)0x7fff001fecd7 = t702;
    *(uint8_t*)0x7fff001fecd6 = t703;
    *(uint8_t*)0x7fff001fecd5 = t704;
    *(uint8_t*)0x7fff001fecd4 = t705;
    *(uint8_t*)0x7fff001fecd3 = t706;
    *(uint8_t*)0x7fff001fecd2 = t707;
    *(uint8_t*)0x7fff001fecd1 = t708;
    *(uint64_t*)0x7fff001fecd0 = v8841;

    // 0x140e79c69: mov qword ptr [r8 + rsi], r14
    *(uint8_t*)0x7fff001fecd7 = t674;
    *(uint8_t*)0x7fff001fecd6 = t675;
    *(uint8_t*)0x7fff001fecd5 = t676;
    *(uint8_t*)0x7fff001fecd4 = t677;
    *(uint8_t*)0x7fff001fecd3 = t678;
    *(uint8_t*)0x7fff001fecd2 = t679;
    *(uint8_t*)0x7fff001fecd1 = t680;
    *(uint64_t*)0x7fff001fecd0 = v8763;

    // 0x140e79ca1: mov qword ptr [r8 + rsi], r11
    *(uint8_t*)0x7fff001fecd7 = t695;
    *(uint8_t*)0x7fff001fecd6 = t696;
    *(uint8_t*)0x7fff001fecd5 = t697;
    *(uint8_t*)0x7fff001fecd4 = t698;
    *(uint8_t*)0x7fff001fecd3 = t699;
    *(uint8_t*)0x7fff001fecd2 = t700;
    *(uint8_t*)0x7fff001fecd1 = t701;
    *(uint64_t*)0x7fff001fecd0 = v8828;

    // 0x140e79cd9: mov qword ptr [r8 + rsi], rdi
    *(uint64_t*)0x7fff001fecd0 = v8761;

    // 0x140e79d14: mov qword ptr [r8 + rsi], r10
    *(uint8_t*)0x7fff001fecd7 = t681;
    *(uint8_t*)0x7fff001fecd6 = t682;
    *(uint8_t*)0x7fff001fecd5 = t683;
    *(uint8_t*)0x7fff001fecd4 = t684;
    *(uint8_t*)0x7fff001fecd3 = t685;
    *(uint8_t*)0x7fff001fecd2 = t686;
    *(uint8_t*)0x7fff001fecd1 = t687;
    *(uint64_t*)0x7fff001fecd0 = v8776;

    // 0x140e79d4c: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fecd7 = t723;
    *(uint8_t*)0x7fff001fecd6 = t724;
    *(uint8_t*)0x7fff001fecd5 = t725;
    *(uint8_t*)0x7fff001fecd4 = t726;
    *(uint8_t*)0x7fff001fecd3 = t727;
    *(uint8_t*)0x7fff001fecd2 = t728;
    *(uint8_t*)0x7fff001fecd1 = t729;
    *(uint64_t*)0x7fff001fecd0 = v8893;

    // 0x140e79d88: mov qword ptr [r8 + rsi], rdx
    *(uint8_t*)0x7fff001fecd7 = t737;
    *(uint8_t*)0x7fff001fecd6 = t738;
    *(uint8_t*)0x7fff001fecd5 = t739;
    *(uint8_t*)0x7fff001fecd4 = t740;
    *(uint8_t*)0x7fff001fecd3 = t741;
    *(uint8_t*)0x7fff001fecd2 = t742;
    *(uint8_t*)0x7fff001fecd1 = t743;
    *(uint64_t*)0x7fff001fecd0 = v9295;

    // 0x140e79dc0: mov qword ptr [rsi + rdx], r15
    *(uint8_t*)0x7fff001fecd7 = t716;
    *(uint8_t*)0x7fff001fecd6 = t717;
    *(uint8_t*)0x7fff001fecd5 = t718;
    *(uint8_t*)0x7fff001fecd4 = t719;
    *(uint8_t*)0x7fff001fecd3 = t720;
    *(uint8_t*)0x7fff001fecd2 = t721;
    *(uint8_t*)0x7fff001fecd1 = t722;
    *(uint64_t*)0x7fff001fecd0 = v8880;

    // 0x140e79df8: movups xmmword ptr [rsi + rdx], xmm0
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint128_t*)0x7fff001fecd0 = 0x0;

    // 0x140e79e4d: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fecd0 = v9500;

    // 0x140e79e93: mov qword ptr [rdx + r9], rsi
    *(uint64_t*)0x7fff001fecd0 = v9481;

    // 0x140e79ee5: mov qword ptr [rsi + rdx], r8
    *(uint64_t*)0x7fff001fecd0 = v9649;

    // 0x140e79eec: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = 0xf7;
    *(uint8_t*)0x7fff001fed06 = 0xb8;
    *(uint8_t*)0x7fff001fed05 = 0x54;
    *(uint8_t*)0x7fff001fed04 = 0x36;
    *(uint8_t*)0x7fff001fed03 = 0x98;
    *(uint8_t*)0x7fff001fed02 = 0x2a;
    *(uint8_t*)0x7fff001fed01 = 0x2;
    *(uint64_t*)0x7fff001fed00 = v9649;

    // 0x140e79f27: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v9726;

    // 0x140e79f2b: mov qword ptr [r8 + rsi], r9
    *(uint64_t*)0x7fff001fecd0 = v9670;

    // 0x140e79f73: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v9822;

    // 0x140e79f81: mov qword ptr [rax + rsi], rcx
    *(uint8_t*)0x7fff001fecd7 = 0xf8;
    *(uint8_t*)0x7fff001fecd6 = 0xc7;
    *(uint8_t*)0x7fff001fecd5 = 0x8c;
    *(uint8_t*)0x7fff001fecd4 = 0xfa;
    *(uint8_t*)0x7fff001fecd3 = 0x68;
    *(uint8_t*)0x7fff001fecd2 = 0x6d;
    *(uint8_t*)0x7fff001fecd1 = 0xbd;
    *(uint64_t*)0x7fff001fecd0 = v9822;

    // 0x140e79f95: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v8565;

    // 0x140e79feb: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v9954;

    // 0x140e79ffa: mov qword ptr [rbp - 0x50], r8
    *(uint64_t*)0x7fff001fede0 = v9971;

    // 0x140e7a0db: mov qword ptr [rbp - 0x110], r11
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x60;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x4;
    *(uint64_t*)0x7fff001fed20 = v9118;

    // 0x140e7a122: mov qword ptr [rbp - 0x40], r13
    *(uint64_t*)0x7fff001fedf0 = v10319;

    // 0x140e7a12e: mov qword ptr [rbp - 0xf0], rbx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x40;
    *(uint8_t*)0x7fff001fed42 = 0x1c;
    *(uint8_t*)0x7fff001fed41 = 0x4e;
    *(uint64_t*)0x7fff001fed40 = v10338;

    // 0x140e7a176: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6b1ddb2fa6e9be12;

    // 0x140e7a183: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v10445;

    // 0x140e7a19a: cmp r12, rax
    *(bytes<0>*)<sym> = 0x75eb84fc9329caaf;

    // 0x140e7a1a0: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v10484;

    // 0x140e7a1b3: cmp r12, rax
    *(bytes<0>*)<sym> = 0x75eb84fc9329cab0;

    // 0x140e7a21a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v10622;

    // 0x140e7a244: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v10677;

    // 0x140e7a28c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v10764;

    // 0x140e7a2d4: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v10851;

    // 0x140e7a308: and edi, ebx
    *(bytes<0>*)<sym> = t744;

    // 0x140e7a30a: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t745;
    *(uint8_t*)0x7fff001fed66 = t746;
    *(uint8_t*)0x7fff001fed65 = t747;
    *(uint8_t*)0x7fff001fed64 = t748;
    *(uint8_t*)0x7fff001fed63 = t749;
    *(uint8_t*)0x7fff001fed62 = t750;
    *(uint8_t*)0x7fff001fed61 = t751;
    *(uint64_t*)0x7fff001fed60 = v10928;

    // 0x140e7a31b: mov qword ptr [rbp - 0x118], r10
    *(uint8_t*)0x7fff001fed1f = t752;
    *(uint8_t*)0x7fff001fed1e = t753;
    *(uint8_t*)0x7fff001fed1d = t754;
    *(uint8_t*)0x7fff001fed1c = t755;
    *(uint8_t*)0x7fff001fed1b = t756;
    *(uint8_t*)0x7fff001fed1a = t757;
    *(uint8_t*)0x7fff001fed19 = t758;
    *(uint64_t*)0x7fff001fed18 = v10957;

    // 0x140e7a3d6: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t759;
    *(uint8_t*)0x7fff001fed4e = t760;
    *(uint8_t*)0x7fff001fed4d = t761;
    *(uint8_t*)0x7fff001fed4c = t762;
    *(uint8_t*)0x7fff001fed4b = t763;
    *(uint8_t*)0x7fff001fed4a = t764;
    *(uint8_t*)0x7fff001fed49 = t765;
    *(uint64_t*)0x7fff001fed48 = v11170;

    // 0x140e7a3f7: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t766;
    *(uint8_t*)0x7fff001fed56 = t767;
    *(uint8_t*)0x7fff001fed55 = t768;
    *(uint8_t*)0x7fff001fed54 = t769;
    *(uint8_t*)0x7fff001fed53 = t770;
    *(uint8_t*)0x7fff001fed52 = t771;
    *(uint8_t*)0x7fff001fed51 = t772;
    *(uint64_t*)0x7fff001fed50 = v11210;

    // 0x140e7a43d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t773;
    *(uint8_t*)0x7fff001fed5e = t774;
    *(uint8_t*)0x7fff001fed5d = t775;
    *(uint8_t*)0x7fff001fed5c = t776;
    *(uint8_t*)0x7fff001fed5b = t777;
    *(uint8_t*)0x7fff001fed5a = t778;
    *(uint8_t*)0x7fff001fed59 = t779;
    *(uint64_t*)0x7fff001fed58 = v11290;

    // 0x140e7a444: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xfb;
    *(uint8_t*)0x7fff001fedd6 = 0x89;
    *(uint8_t*)0x7fff001fedd5 = 0xb;
    *(uint8_t*)0x7fff001fedd4 = 0x34;
    *(uint8_t*)0x7fff001fedd3 = 0x72;
    *(uint8_t*)0x7fff001fedd2 = 0x3;
    *(uint8_t*)0x7fff001fedd1 = 0x5e;
    *(uint64_t*)0x7fff001fedd0 = v8569;

    // 0x140e7a44d: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x7e;

    // 0x140e7a46c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v11357;

    // 0x140e7a4a9: and r13d, edi
    *(bytes<0>*)<sym> = t780;

    // 0x140e7a4ac: mov qword ptr [rbp - 0x10], r13
    *(uint8_t*)0x7fff001fee27 = t781;
    *(uint8_t*)0x7fff001fee26 = t782;
    *(uint8_t*)0x7fff001fee25 = t783;
    *(uint8_t*)0x7fff001fee24 = t784;
    *(uint8_t*)0x7fff001fee23 = t785;
    *(uint8_t*)0x7fff001fee22 = t786;
    *(uint8_t*)0x7fff001fee21 = t787;
    *(uint64_t*)0x7fff001fee20 = v11440;

    // 0x140e7a4bd: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = t788;
    *(uint8_t*)0x7fff001fed6e = t789;
    *(uint8_t*)0x7fff001fed6d = t790;
    *(uint8_t*)0x7fff001fed6c = t791;
    *(uint8_t*)0x7fff001fed6b = t792;
    *(uint8_t*)0x7fff001fed6a = t793;
    *(uint8_t*)0x7fff001fed69 = t794;
    *(uint64_t*)0x7fff001fed68 = v11015;

    // 0x140e7a5a8: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v11737;

    // 0x140e7a5ea: mov qword ptr [r12 + rcx], r13
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x4e;
    *(uint64_t*)0x7fff001ff008 = v11807;

    // 0x140e7a605: cmp r8, rax
    *(bytes<0>*)<sym> = t795;

    // 0x140e7a610: movzx eax, dl
    *(bytes<0>*)<sym> = t796;
    *(bytes<0>*)<sym> = t797;

    // 0x140e7a613: and ecx, eax
    *(bytes<0>*)<sym> = t798;

    // 0x140e7a644: mov qword ptr [rbp - 0x50], rdi
    *(uint8_t*)0x7fff001fede7 = t799;
    *(uint8_t*)0x7fff001fede6 = t800;
    *(uint8_t*)0x7fff001fede5 = t801;
    *(uint8_t*)0x7fff001fede4 = t802;
    *(uint8_t*)0x7fff001fede3 = t803;
    *(uint8_t*)0x7fff001fede2 = t804;
    *(uint8_t*)0x7fff001fede1 = t805;
    *(uint64_t*)0x7fff001fede0 = v11922;

    // 0x140e7a689: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t806;
    *(uint8_t*)0x7fff001fee16 = t807;
    *(uint8_t*)0x7fff001fee15 = t808;
    *(uint8_t*)0x7fff001fee14 = t809;
    *(uint8_t*)0x7fff001fee13 = t810;
    *(uint8_t*)0x7fff001fee12 = t811;
    *(uint8_t*)0x7fff001fee11 = t812;
    *(uint64_t*)0x7fff001fee10 = v12016;

    // 0x140e7a7db: mov edx, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t813;

    // 0x140e7a831: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t814;
    *(uint8_t*)0x7fff001fedee = t815;
    *(uint8_t*)0x7fff001feded = t816;
    *(uint8_t*)0x7fff001fedec = t817;
    *(uint8_t*)0x7fff001fedeb = t818;
    *(uint8_t*)0x7fff001fedea = t819;
    *(uint8_t*)0x7fff001fede9 = t820;
    *(uint64_t*)0x7fff001fede8 = v12449;

    // 0x140e7a83f: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = t821;
    *(uint8_t*)0x7fff001fedf6 = t822;
    *(uint8_t*)0x7fff001fedf5 = t823;
    *(uint8_t*)0x7fff001fedf4 = t824;
    *(uint8_t*)0x7fff001fedf3 = t825;
    *(uint8_t*)0x7fff001fedf2 = t826;
    *(uint8_t*)0x7fff001fedf1 = t827;
    *(uint64_t*)0x7fff001fedf0 = v12260;

    // 0x140e7a866: mov qword ptr [rbp - 0x58], r14
    *(uint8_t*)0x7fff001feddf = t828;
    *(uint8_t*)0x7fff001fedde = t829;
    *(uint8_t*)0x7fff001feddd = t830;
    *(uint8_t*)0x7fff001feddc = t831;
    *(uint8_t*)0x7fff001feddb = t832;
    *(uint8_t*)0x7fff001fedda = t833;
    *(uint8_t*)0x7fff001fedd9 = t834;
    *(uint64_t*)0x7fff001fedd8 = v12534;

    // 0x140e7a8ce: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t835;
    *(uint8_t*)0x7fff001fee46 = t836;
    *(uint8_t*)0x7fff001fee45 = t837;
    *(uint8_t*)0x7fff001fee44 = t838;
    *(uint8_t*)0x7fff001fee43 = t839;
    *(uint8_t*)0x7fff001fee42 = t840;
    *(uint8_t*)0x7fff001fee41 = t841;
    *(uint64_t*)0x7fff001fee40 = v12622;

    // 0x140e7a8d2: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t842;
    *(uint8_t*)0x7fff001fee4e = t843;
    *(uint8_t*)0x7fff001fee4d = t844;
    *(uint8_t*)0x7fff001fee4c = t845;
    *(uint8_t*)0x7fff001fee4b = t846;
    *(uint8_t*)0x7fff001fee4a = t847;
    *(uint8_t*)0x7fff001fee49 = t848;
    *(uint64_t*)0x7fff001fee48 = v12266;

    // 0x140e7a8d7: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t849;
    *(uint8_t*)0x7fff001fee76 = t850;
    *(uint8_t*)0x7fff001fee75 = t851;
    *(uint8_t*)0x7fff001fee74 = t852;
    *(uint8_t*)0x7fff001fee73 = t853;
    *(uint8_t*)0x7fff001fee72 = t854;
    *(uint8_t*)0x7fff001fee71 = t855;
    *(uint64_t*)0x7fff001fee70 = v12410;

    // 0x140e7a8dc: mov qword ptr [r12 + 0x48], r8
    *(uint8_t*)0x7fff001fee8f = t856;
    *(uint8_t*)0x7fff001fee8e = t857;
    *(uint8_t*)0x7fff001fee8d = t858;
    *(uint8_t*)0x7fff001fee8c = t859;
    *(uint8_t*)0x7fff001fee8b = t860;
    *(uint8_t*)0x7fff001fee8a = t861;
    *(uint8_t*)0x7fff001fee89 = t862;
    *(uint64_t*)0x7fff001fee88 = v12517;

    // 0x140e7a8e1: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t863;
    *(uint8_t*)0x7fff001fee96 = t864;
    *(uint8_t*)0x7fff001fee95 = t865;
    *(uint8_t*)0x7fff001fee94 = t866;
    *(uint8_t*)0x7fff001fee93 = t867;
    *(uint8_t*)0x7fff001fee92 = t868;
    *(uint8_t*)0x7fff001fee91 = t869;
    *(uint64_t*)0x7fff001fee90 = v12568;

    // 0x140e7a906: mov qword ptr [rbp - 0x30], rsi
    *(uint8_t*)0x7fff001fee07 = t870;
    *(uint8_t*)0x7fff001fee06 = t871;
    *(uint8_t*)0x7fff001fee05 = t872;
    *(uint8_t*)0x7fff001fee04 = t873;
    *(uint8_t*)0x7fff001fee03 = t874;
    *(uint8_t*)0x7fff001fee02 = t875;
    *(uint8_t*)0x7fff001fee01 = t876;
    *(uint64_t*)0x7fff001fee00 = v12708;

    // 0x140e7a983: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t877;
    *(uint8_t*)0x7fff001fedfe = t878;
    *(uint8_t*)0x7fff001fedfd = t879;
    *(uint8_t*)0x7fff001fedfc = t880;
    *(uint8_t*)0x7fff001fedfb = t881;
    *(uint8_t*)0x7fff001fedfa = t882;
    *(uint8_t*)0x7fff001fedf9 = t883;
    *(uint64_t*)0x7fff001fedf8 = v12843;

    // 0x140e7a991: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t884;
    *(uint8_t*)0x7fff001fedb6 = t885;
    *(uint8_t*)0x7fff001fedb5 = t886;
    *(uint8_t*)0x7fff001fedb4 = t887;
    *(uint8_t*)0x7fff001fedb3 = t888;
    *(uint8_t*)0x7fff001fedb2 = t889;
    *(uint8_t*)0x7fff001fedb1 = t890;
    *(uint64_t*)0x7fff001fedb0 = v12870;

    // 0x140e7a99c: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t891;
    *(uint8_t*)0x7fff001fee1e = t892;
    *(uint8_t*)0x7fff001fee1d = t893;
    *(uint8_t*)0x7fff001fee1c = t894;
    *(uint8_t*)0x7fff001fee1b = t895;
    *(uint8_t*)0x7fff001fee1a = t896;
    *(uint8_t*)0x7fff001fee19 = t897;
    *(uint64_t*)0x7fff001fee18 = v12897;

    // 0x140e7a9a0: movzx r9d, dl
    *(bytes<0>*)<sym> = t898;
    *(bytes<0>*)<sym> = t899;

    // 0x140e7a9af: mov qword ptr [r12 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t900;
    *(uint8_t*)0x7fff001feece = t901;
    *(uint8_t*)0x7fff001feecd = t902;
    *(uint8_t*)0x7fff001feecc = t903;
    *(uint8_t*)0x7fff001feecb = t904;
    *(uint8_t*)0x7fff001feeca = t905;
    *(uint8_t*)0x7fff001feec9 = t906;
    *(uint64_t*)0x7fff001feec8 = v12927;

    // 0x140e7a9f4: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t907;
    *(uint8_t*)0x7fff001feeee = t908;
    *(uint8_t*)0x7fff001feeed = t909;
    *(uint8_t*)0x7fff001feeec = t910;
    *(uint8_t*)0x7fff001feeeb = t911;
    *(uint8_t*)0x7fff001feeea = t912;
    *(uint8_t*)0x7fff001feee9 = t913;
    *(uint64_t*)0x7fff001feee8 = v12982;

    // 0x140e7aa70: mov qword ptr [rbx + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t914;
    *(uint8_t*)0x7fff001fef36 = t915;
    *(uint8_t*)0x7fff001fef35 = t916;
    *(uint8_t*)0x7fff001fef34 = t917;
    *(uint8_t*)0x7fff001fef33 = t918;
    *(uint8_t*)0x7fff001fef32 = t919;
    *(uint8_t*)0x7fff001fef31 = t920;
    *(uint64_t*)0x7fff001fef30 = v13113;

    // 0x140e7ab24: mov qword ptr [rbx + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t921;
    *(uint8_t*)0x7fff001fef3e = t922;
    *(uint8_t*)0x7fff001fef3d = t923;
    *(uint8_t*)0x7fff001fef3c = t924;
    *(uint8_t*)0x7fff001fef3b = t925;
    *(uint8_t*)0x7fff001fef3a = t926;
    *(uint8_t*)0x7fff001fef39 = t927;
    *(uint64_t*)0x7fff001fef38 = v13285;

    // 0x140e7ab48: mov qword ptr [rbx + 0x100], rdi
    *(uint8_t*)0x7fff001fef47 = t928;
    *(uint8_t*)0x7fff001fef46 = t929;
    *(uint8_t*)0x7fff001fef45 = t930;
    *(uint8_t*)0x7fff001fef44 = t931;
    *(uint8_t*)0x7fff001fef43 = t932;
    *(uint8_t*)0x7fff001fef42 = t933;
    *(uint8_t*)0x7fff001fef41 = t934;
    *(uint64_t*)0x7fff001fef40 = v13326;

    // 0x140e7ab57: mov qword ptr [rbx + 0x128], rax
    *(uint8_t*)0x7fff001fef6f = t935;
    *(uint8_t*)0x7fff001fef6e = t936;
    *(uint8_t*)0x7fff001fef6d = t937;
    *(uint8_t*)0x7fff001fef6c = t938;
    *(uint8_t*)0x7fff001fef6b = t939;
    *(uint8_t*)0x7fff001fef6a = t940;
    *(uint8_t*)0x7fff001fef69 = t941;
    *(uint64_t*)0x7fff001fef68 = v13347;

    // 0x140e7ab82: mov qword ptr [rbx + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t942;
    *(uint8_t*)0x7fff001fef96 = t943;
    *(uint8_t*)0x7fff001fef95 = t944;
    *(uint8_t*)0x7fff001fef94 = t945;
    *(uint8_t*)0x7fff001fef93 = t946;
    *(uint8_t*)0x7fff001fef92 = t947;
    *(uint8_t*)0x7fff001fef91 = t948;
    *(uint64_t*)0x7fff001fef90 = v13382;

    // 0x140e7abc2: mov qword ptr [rbx + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t949;
    *(uint8_t*)0x7fff001fef9e = t950;
    *(uint8_t*)0x7fff001fef9d = t951;
    *(uint8_t*)0x7fff001fef9c = t952;
    *(uint8_t*)0x7fff001fef9b = t953;
    *(uint8_t*)0x7fff001fef9a = t954;
    *(uint8_t*)0x7fff001fef99 = t955;
    *(uint64_t*)0x7fff001fef98 = v13456;

    // 0x140e7acbe: mov qword ptr [r12 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t956;
    *(uint8_t*)0x7fff001fefb6 = t957;
    *(uint8_t*)0x7fff001fefb5 = t958;
    *(uint8_t*)0x7fff001fefb4 = t959;
    *(uint8_t*)0x7fff001fefb3 = t960;
    *(uint8_t*)0x7fff001fefb2 = t961;
    *(uint8_t*)0x7fff001fefb1 = t962;
    *(uint64_t*)0x7fff001fefb0 = v13706;

    // 0x140e7ad1e: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001fefdf = t963;
    *(uint8_t*)0x7fff001fefde = t964;
    *(uint8_t*)0x7fff001fefdd = t965;
    *(uint8_t*)0x7fff001fefdc = t966;
    *(uint8_t*)0x7fff001fefdb = t967;
    *(uint8_t*)0x7fff001fefda = t968;
    *(uint8_t*)0x7fff001fefd9 = t969;
    *(uint64_t*)0x7fff001fefd8 = v13819;

    // 0x140440960: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x9;
    *(uint64_t*)0x7fff001fee38 = 0x140440965;

    // 0x14044096d: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x9;
    *(uint64_t*)0x7fff001feff8 = 0x140440971;

    // 0x1401c4ed0: push r15
    *(uint8_t*)0x7fff001feff7 = t970;
    *(uint8_t*)0x7fff001feff6 = t971;
    *(uint8_t*)0x7fff001feff5 = t972;
    *(uint8_t*)0x7fff001feff4 = t973;
    *(uint8_t*)0x7fff001feff3 = t974;
    *(uint8_t*)0x7fff001feff2 = t975;
    *(uint8_t*)0x7fff001feff1 = t976;
    *(uint64_t*)0x7fff001feff0 = v14062;

    // 0x1401c4ed2: push r14
    *(uint8_t*)0x7fff001fefef = t977;
    *(uint8_t*)0x7fff001fefee = t978;
    *(uint8_t*)0x7fff001fefed = t979;
    *(uint8_t*)0x7fff001fefec = t980;
    *(uint8_t*)0x7fff001fefeb = t981;
    *(uint8_t*)0x7fff001fefea = t982;
    *(uint8_t*)0x7fff001fefe9 = t983;
    *(uint64_t*)0x7fff001fefe8 = v14038;

    // 0x1401c4ed4: push r13
    *(uint8_t*)0x7fff001fefe7 = t984;
    *(uint8_t*)0x7fff001fefe6 = t985;
    *(uint8_t*)0x7fff001fefe5 = t986;
    *(uint8_t*)0x7fff001fefe4 = t987;
    *(uint8_t*)0x7fff001fefe3 = t988;
    *(uint8_t*)0x7fff001fefe2 = t989;
    *(uint8_t*)0x7fff001fefe1 = t990;
    *(uint64_t*)0x7fff001fefe0 = v14060;

    // 0x1401c4ed6: push r12
    *(uint8_t*)0x7fff001fefdf = t991;
    *(uint8_t*)0x7fff001fefde = t992;
    *(uint8_t*)0x7fff001fefdd = t993;
    *(uint8_t*)0x7fff001fefdc = t994;
    *(uint8_t*)0x7fff001fefdb = t995;
    *(uint8_t*)0x7fff001fefda = t996;
    *(uint8_t*)0x7fff001fefd9 = t997;
    *(uint64_t*)0x7fff001fefd8 = v14036;

    // 0x1401c4ed8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t998;
    *(uint8_t*)0x7fff001fefd6 = t999;
    *(uint8_t*)0x7fff001fefd5 = t1000;
    *(uint8_t*)0x7fff001fefd4 = t1001;
    *(uint8_t*)0x7fff001fefd3 = t1002;
    *(uint8_t*)0x7fff001fefd2 = t1003;
    *(uint8_t*)0x7fff001fefd1 = t1004;
    *(uint64_t*)0x7fff001fefd0 = v14046;

    // 0x1401c4ed9: push rdi
    *(uint8_t*)0x7fff001fefcf = t1005;
    *(uint8_t*)0x7fff001fefce = t1006;
    *(uint8_t*)0x7fff001fefcd = t1007;
    *(uint8_t*)0x7fff001fefcc = t1008;
    *(uint8_t*)0x7fff001fefcb = t1009;
    *(uint8_t*)0x7fff001fefca = t1010;
    *(uint8_t*)0x7fff001fefc9 = t1011;
    *(uint64_t*)0x7fff001fefc8 = v14078;

    // 0x1401c4eda: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1012;
    *(uint8_t*)0x7fff001fefc6 = t1013;
    *(uint8_t*)0x7fff001fefc5 = t1014;
    *(uint8_t*)0x7fff001fefc4 = t1015;
    *(uint8_t*)0x7fff001fefc3 = t1016;
    *(uint8_t*)0x7fff001fefc2 = t1017;
    *(uint8_t*)0x7fff001fefc1 = t1018;
    *(uint64_t*)0x7fff001fefc0 = v14068;

    // 0x1401c4edb: push rbx
    *(uint8_t*)0x7fff001fefbf = t1019;
    *(uint8_t*)0x7fff001fefbe = t1020;
    *(uint8_t*)0x7fff001fefbd = t1021;
    *(uint8_t*)0x7fff001fefbc = t1022;
    *(uint8_t*)0x7fff001fefbb = t1023;
    *(uint8_t*)0x7fff001fefba = t1024;
    *(uint8_t*)0x7fff001fefb9 = t1025;
    *(uint64_t*)0x7fff001fefb8 = v14076;

    // 0x1401c4ee3: mov dword ptr [rsp + 0x34], r8d
    *(uint8_t*)0x7fff001fef47 = t1026;
    *(uint8_t*)0x7fff001fef46 = t1027;
    *(uint8_t*)0x7fff001fef45 = t1028;
    *(uint8_t*)0x7fff001fef44 = t1029;
    *(uint32_t*)0x7fff001fef44 = t1030;

    // 0x1401c4ee8: mov qword ptr [rsp + 0x38], rcx
    *(uint8_t*)0x7fff001fef4f = t1031;
    *(uint8_t*)0x7fff001fef4e = t1032;
    *(uint8_t*)0x7fff001fef4d = t1033;
    *(uint8_t*)0x7fff001fef4c = t1034;
    *(uint8_t*)0x7fff001fef4b = t1035;
    *(uint8_t*)0x7fff001fef4a = t1036;
    *(uint8_t*)0x7fff001fef49 = t1037;
    *(uint64_t*)0x7fff001fef48 = v14026;

    // 0x1401c4f2a: mov qword ptr [rsp + 0x40], rdx
    *(uint8_t*)0x7fff001fef57 = t1038;
    *(uint8_t*)0x7fff001fef56 = t1039;
    *(uint8_t*)0x7fff001fef55 = t1040;
    *(uint8_t*)0x7fff001fef54 = t1041;
    *(uint8_t*)0x7fff001fef53 = t1042;
    *(uint8_t*)0x7fff001fef52 = t1043;
    *(uint8_t*)0x7fff001fef51 = t1044;
    *(uint64_t*)0x7fff001fef50 = v14082;

    // 0x1401c4f55: mov qword ptr [rsp + 0x58], r8
    *(uint8_t*)0x7fff001fef6f = t1045;
    *(uint8_t*)0x7fff001fef6e = t1046;
    *(uint8_t*)0x7fff001fef6d = t1047;
    *(uint8_t*)0x7fff001fef6c = t1048;
    *(uint8_t*)0x7fff001fef6b = t1049;
    *(uint8_t*)0x7fff001fef6a = t1050;
    *(uint8_t*)0x7fff001fef69 = t1051;
    *(uint64_t*)0x7fff001fef68 = v14300;

    // 0x1401c4f5a: call 0x14027c200
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x1;
    *(uint8_t*)0x7fff001fef0b = 0x40;
    *(uint8_t*)0x7fff001fef0a = 0x1c;
    *(uint8_t*)0x7fff001fef09 = 0x4f;
    *(uint64_t*)0x7fff001fef08 = 0x1401c4f5f;

    // 0x14027c21c: cmp r8, 0x40
    *(bytes<0>*)<sym> = t1052;

    // 0x14027c222: test byte ptr [rip + 0xab017], 2
    *(bytes<0>*)<sym> = 0x2;

    // 0x14027c22b: cmp r8, 0x320
    *(bytes<0>*)<sym> = t1053;

    // 0x14027c340: push rdi
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xef;
    *(uint64_t*)0x7fff001fef00 = v14314;

    // 0x14027c341: test byte ptr [rip + 0xaaef8], 1
    *(bytes<0>*)<sym> = 0x0;

    // 0x14027c37c: call 0x14027c3c0
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x1;
    *(uint8_t*)0x7fff001feefb = 0x40;
    *(uint8_t*)0x7fff001feefa = 0x27;
    *(uint8_t*)0x7fff001feef9 = 0xc3;
    *(uint64_t*)0x7fff001feef8 = 0x14027c381;

    // 0x14027c3c0: push r9
    *(uint8_t*)0x7fff001feef7 = 0x1;
    *(uint8_t*)0x7fff001feef6 = 0x1;
    *(uint8_t*)0x7fff001feef5 = 0x1;
    *(uint8_t*)0x7fff001feef4 = 0x1;
    *(uint8_t*)0x7fff001feef3 = 0x1;
    *(uint8_t*)0x7fff001feef2 = 0x1;
    *(uint8_t*)0x7fff001feef1 = 0x1;
    *(uint64_t*)0x7fff001feef0 = v14352;

    // 0x14027c3c2: push r8
    *(uint8_t*)0x7fff001feeef = t1045;
    *(uint8_t*)0x7fff001feeee = t1046;
    *(uint8_t*)0x7fff001feeed = t1047;
    *(uint8_t*)0x7fff001feeec = t1048;
    *(uint8_t*)0x7fff001feeeb = t1049;
    *(uint8_t*)0x7fff001feeea = t1050;
    *(uint8_t*)0x7fff001feee9 = t1051;
    *(uint64_t*)0x7fff001feee8 = v14300;

    // 0x14027c3c4: push rdx
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v14354;

    // 0x14027c3c5: push rcx
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x7f;
    *(uint8_t*)0x7fff001feedc = 0xff;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x1f;
    *(uint8_t*)0x7fff001feed9 = 0xef;
    *(uint64_t*)0x7fff001feed8 = v14316;

    // 0x14027c3c6: push rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x7f;
    *(uint8_t*)0x7fff001feed4 = 0xff;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x1f;
    *(uint8_t*)0x7fff001feed1 = 0xef;
    *(uint64_t*)0x7fff001feed0 = v14348;

    // 0x14027c3cb: movaps xmmword ptr [rsp + 0x20], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14027c3d0: call 0x140272010
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x1;
    *(uint8_t*)0x7fff001fee9b = 0x40;
    *(uint8_t*)0x7fff001fee9a = 0x27;
    *(uint8_t*)0x7fff001fee99 = 0xc3;
    *(uint64_t*)0x7fff001fee98 = 0x14027c3d5;

    // 0x140272010: push rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x0;
    *(uint8_t*)0x7fff001fee93 = 0x0;
    *(uint8_t*)0x7fff001fee92 = 0x0;
    *(uint8_t*)0x7fff001fee91 = 0x0;
    *(uint64_t*)0x7fff001fee90 = v14307;

    // 0x14027202b: mov dword ptr [rsp], eax
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x3;
    *(uint8_t*)0x7fff001fee81 = 0x6;
    *(uint8_t*)0x7fff001fee80 = 0xa9;
    *(uint32_t*)0x7fff001fee80 = 0x306a9;

    // 0x14027202e: mov dword ptr [rsp + 4], ebx
    *(uint8_t*)0x7fff001fee87 = 0x2;
    *(uint8_t*)0x7fff001fee86 = 0x10;
    *(uint8_t*)0x7fff001fee85 = 0x8;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint32_t*)0x7fff001fee84 = 0x2100800;

    // 0x140272032: mov dword ptr [rsp + 8], ecx
    *(uint8_t*)0x7fff001fee8b = 0x7f;
    *(uint8_t*)0x7fff001fee8a = 0xba;
    *(uint8_t*)0x7fff001fee89 = 0xe3;
    *(uint32_t*)0x7fff001fee88 = 0x7fbae3ff;

    // 0x140272036: mov dword ptr [rsp + 0xc], edx
    *(uint8_t*)0x7fff001fee8f = 0xbf;
    *(uint8_t*)0x7fff001fee8e = 0xeb;
    *(uint8_t*)0x7fff001fee8d = 0xfb;
    *(uint8_t*)0x7fff001fee8c = 0xff;
    *(uint32_t*)0x7fff001fee8c = 0xbfebfbff;
```
