# Devirtualized pseudocode — chain driver_140476f94

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140476f94` |
| seed | `0x1bd114493728585d` |
| insns_emulated | `4000` |
| expected_insns | `1876` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255e4` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1788 |
| raw mem_writes | 5767 |
| stmts after lifting | 3585 |
| constant-only writes before fold | 1835 |
| constant-only writes after fold  | 1835 |
| byte-stores coalesced | 176 |
| stmts killed by DCE | 1259 |
| CSE duplicate RHS avoided | 52 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.76 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x0
   r13 = 0x2ed822d5d1cf330c
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255e6
```

## CSE common sub-expressions

```
    t1 = (v4596 & v4594)
    t2 = (v4527 & v4594)
    t3 = (v4612 >> 0x29)
    t4 = (v4693 >> 0x28)
    t5 = zext<?>(v4717)
    t6 = (v4529 & v4594)
    t7 = (v4749 << 0x29)
    t8 = (v4774 | v4734)
    t9 = (v4788 & v4508)
   t10 = (v4831 - v4410)
   t11 = (v5188 ^ v5184)
   t12 = (v5190 * v5184)
   t13 = (v5201 >> 0x3c)
   t14 = (v5210 >> 0x20)
   t15 = (v5212 >> (zext<64>(extract<7:0>(v5203)) & 0x3f))
   t16 = (v5219 ^ v5197)
   t17 = (v5250 * v5184)
   t18 = (v5263 ^ v5261)
   t19 = (v5265 * v5261)
   t20 = (v5276 >> 0x3c)
   t21 = (v5285 >> 0x20)
   t22 = (v5287 >> (zext<64>(extract<7:0>(v5278)) & 0x3f))
   t23 = (v5294 ^ v5272)
   t24 = (v5301 * v5261)
   t25 = (v5308 ^ v5257)
   t26 = (v5321 ^ v5319)
   t27 = (v5323 * v5319)
   t28 = (v5334 >> 0x3c)
   t29 = (v5343 >> 0x20)
   t30 = (v5345 >> (zext<64>(extract<7:0>(v5336)) & 0x3f))
   t31 = (v5359 ^ v5312)
   t32 = (v5352 ^ v5330)
   t33 = (v5368 * v5319)
   t34 = (v5375 ^ v5257)
   t35 = (v5386 ^ v5379)
   t36 = (v5388 | v5361)
   t37 = (v5404 ^ v5402)
   t38 = (v5408 * v5402)
   t39 = (v5419 >> 0x3c)
   t40 = (v5428 >> 0x20)
   t41 = (v5430 >> (zext<64>(extract<7:0>(v5421)) & 0x3f))
   t42 = (v5437 ^ v5415)
   t43 = (v5444 * v5402)
   t44 = (v5451 ^ v5257)
   t45 = (v5462 ^ v5455)
   t46 = (v5464 | v5395)
   t47 = concat(0x0, ((v5537 == 1) ? 0x1 : 0x0))
   t48 = (v5545 ^ v5543)
   t49 = (v5547 * v5543)
   t50 = (v5558 >> 0x3c)
   t51 = (v5567 >> 0x20)
   t52 = (v5569 >> (zext<64>(extract<7:0>(v5560)) & 0x3f))
   t53 = (v5576 ^ v5554)
   t54 = (v5601 * v5543)
   t55 = (v5608 ^ v5257)
   t56 = (v5635 + v5627)
   t57 = (v5649 ^ v5645)
   t58 = (v5651 * v5645)
   t59 = (v5662 >> 0x3c)
   t60 = (v5671 >> 0x20)
   t61 = (v5673 >> (zext<64>(extract<7:0>(v5664)) & 0x3f))
   t62 = (v5680 ^ v5658)
   t63 = (v5699 * v5645)
   t64 = (v5712 ^ v5710)
   t65 = (v5714 * v5710)
   t66 = (v5725 >> 0x3c)
   t67 = (v5734 >> 0x20)
   t68 = (v5736 >> (zext<64>(extract<7:0>(v5727)) & 0x3f))
   t69 = (v5743 ^ v5721)
   t70 = (v5750 * v5710)
   t71 = (v5757 ^ v5706)
   t72 = (v5770 ^ v5768)
   t73 = (v5772 * v5768)
   t74 = (v5783 >> 0x3c)
   t75 = (v5792 >> 0x20)
   t76 = (v5794 >> (zext<64>(extract<7:0>(v5785)) & 0x3f))
   t77 = (v5808 ^ v5761)
   t78 = (v5801 ^ v5779)
   t79 = (v5817 * v5768)
   t80 = (v5824 ^ v5706)
   t81 = (v5835 ^ v5828)
   t82 = (v5837 | v5810)
   t83 = (v5853 ^ v5851)
   t84 = (v5855 * v5851)
   t85 = (v5866 >> 0x3c)
   t86 = (v5875 >> 0x20)
   t87 = (v5877 >> (zext<64>(extract<7:0>(v5868)) & 0x3f))
   t88 = (v5884 ^ v5862)
   t89 = (v5891 * v5851)
   t90 = (v5898 ^ v5706)
   t91 = (v5909 ^ v5902)
   t92 = (v5911 | v5844)
   t93 = concat(0x0, ((v5970 == 1) ? 0x1 : 0x0))
   t94 = (v5978 ^ v5976)
   t95 = (v5980 * v5976)
   t96 = (v5991 >> 0x3c)
   t97 = (v6000 >> 0x20)
   t98 = (v6002 >> (zext<64>(extract<7:0>(v5993)) & 0x3f))
   t99 = (v6009 ^ v5987)
  t100 = (v6036 * v5976)
  t101 = (v6043 ^ v5706)
  t102 = (v6114 + v6064)
  t103 = (v6577 - v6074)
  t104 = (v6615 - v6575)
  t105 = (v6617 - v6609)
  t106 = (v6613 - v6641)
  t107 = (v6641 + v6625)
  t108 = -(v6673)
  t109 = (v6754 - v6747)
  t110 = (v6764 + v6756)
  t111 = (v6776 + v6821)
  t112 = (v6864 >> 0x25)
  t113 = (v6866 & v6911)
  t114 = zext<?>(v6937)
  t115 = (v6993 << 0x25)
  t116 = (v7001 | v6922)
  t117 = (v7017 * v7008)
  t118 = (v7008 * v7031)
  t119 = (v7047 + v3365)
  t120 = (v7130 - v7123)
  t121 = (v7140 + v7132)
  t122 = (v7152 + v7160)
  t123 = (v7199 - v7195)
  t124 = (v7303 - v7296)
  t125 = (v7313 + v7305)
  t126 = (v7329 + v7323)
  t127 = (v6047 + v7358)
  t128 = (v7396 + v7388)
  t129 = (v9051 ^ v9049)
  t130 = (v9053 * v9049)
  t131 = (v9064 >> 0x3c)
  t132 = (v9073 >> 0x20)
  t133 = (v9075 >> (zext<64>(extract<7:0>(v9066)) & 0x3f))
  t134 = (v9082 ^ v9060)
  t135 = (v9098 ^ v9096)
  t136 = (v9100 * v9096)
  t137 = (v9111 >> 0x3c)
  t138 = (v9120 >> 0x20)
  t139 = (v9122 >> (zext<64>(extract<7:0>(v9113)) & 0x3f))
  t140 = (v9089 * v9049)
  t141 = (v9129 ^ v9107)
  t142 = (v9140 * v9096)
  t143 = (v9147 ^ v9136)
  t144 = (v9160 ^ v9158)
  t145 = (v9162 * v9158)
  t146 = (v9173 >> 0x3c)
  t147 = (v9182 >> 0x20)
  t148 = (v9184 >> (zext<64>(extract<7:0>(v9175)) & 0x3f))
  t149 = (v9198 ^ v9151)
  t150 = (v9191 ^ v9169)
  t151 = (v9207 * v9158)
  t152 = (v9214 ^ v9136)
  t153 = (v9225 ^ v9218)
  t154 = (v9227 | v9200)
  t155 = (v9243 ^ v9241)
  t156 = (v9245 * v9241)
  t157 = (v9256 >> 0x3c)
  t158 = (v9265 >> 0x20)
  t159 = (v9267 >> (zext<64>(extract<7:0>(v9258)) & 0x3f))
  t160 = (v9274 ^ v9252)
  t161 = (v9281 * v9241)
  t162 = (v9288 ^ v9136)
  t163 = (v9299 ^ v9292)
  t164 = (v9301 | v9234)
  t165 = concat(0x0, ((v9385 == 1) ? 0x1 : 0x0))
  t166 = (v9047 ^ v9389)
  t167 = (v9391 * v9389)
  t168 = (v9402 >> 0x3c)
  t169 = (v9411 >> 0x20)
  t170 = (v9413 >> (zext<64>(extract<7:0>(v9404)) & 0x3f))
  t171 = zext<?>(v9427)
  t172 = (v9420 ^ v9398)
  t173 = (v9446 * v9389)
  t174 = (v9453 ^ v9136)
  t175 = (v9457 - v9464)
  t176 = (v9480 + v9472)
  t177 = (v9482 * v9428)
  t178 = (v9507 * v9494)
  t179 = (v9515 ^ v9513)
  t180 = (v9517 * v9513)
  t181 = (v9528 >> 0x3c)
  t182 = (v9537 >> 0x20)
  t183 = (v9539 >> (zext<64>(extract<7:0>(v9530)) & 0x3f))
  t184 = (v9490 + v9464)
  t185 = (v9546 ^ v9524)
  t186 = (v9561 * v9513)
  t187 = (v9574 ^ v9572)
  t188 = (v9576 * v9572)
  t189 = (v9587 >> 0x3c)
  t190 = (v9596 >> 0x20)
  t191 = (v9598 >> (zext<64>(extract<7:0>(v9589)) & 0x3f))
  t192 = (v9605 ^ v9583)
  t193 = (v9612 * v9572)
  t194 = (v9634 - v9553)
  t195 = (v9568 ^ v9619)
  t196 = (v9670 ^ v9663)
  t197 = concat(0x0, ((v9684 == 0) ? 0x1 : 0x0))
  t198 = (v9701 ^ v9699)
  t199 = (v9703 * v9699)
  t200 = (v9714 >> 0x3c)
  t201 = (v9723 >> 0x20)
  t202 = (v9725 >> (zext<64>(extract<7:0>(v9716)) & 0x3f))
  t203 = (v9732 ^ v9710)
  t204 = (v9739 * v9699)
  t205 = (v9746 ^ v9619)
  t206 = (v9757 ^ v9750)
  t207 = concat(0x0, ((v9771 == 0) ? 0x1 : 0x0))
  t208 = (v9788 ^ v9786)
  t209 = (v9790 * v9786)
  t210 = (v9801 >> 0x3c)
  t211 = (v9810 >> 0x20)
  t212 = (v9812 >> (zext<64>(extract<7:0>(v9803)) & 0x3f))
  t213 = (v9819 ^ v9797)
  t214 = (v9826 * v9786)
  t215 = (v9833 ^ v9619)
  t216 = (v9844 ^ v9837)
  t217 = concat(0x0, ((v9858 == 0) ? 0x1 : 0x0))
  t218 = (v9766 | v9679)
  t219 = (v9873 | v9853)
  t220 = concat(0x0, ((v9892 == 1) ? 0x1 : 0x0))
  t221 = (v9509 ^ v9898)
  t222 = (v9900 * v9898)
  t223 = (v9911 >> 0x3c)
  t224 = (v9920 >> 0x20)
  t225 = (v9922 >> (zext<64>(extract<7:0>(v9913)) & 0x3f))
  t226 = zext<?>(v10078)
  t227 = (v10097 ^ v9907)
  t228 = (v10099 * v9898)
  t229 = (v10106 ^ v9619)
  t230 = (v10110 - v9553)
  t231 = (v10128 - v9661)
  t232 = (v10159 ^ v10157)
  t233 = (v10161 * v10157)
  t234 = (v10172 >> 0x3c)
  t235 = (v10181 >> 0x20)
  t236 = (v10183 >> (zext<64>(extract<7:0>(v10174)) & 0x3f))
  t237 = (v10197 + v10149)
  t238 = (v10190 ^ v10168)
  t239 = (v10207 * v10157)
  t240 = (v10220 ^ v10218)
  t241 = (v10222 * v10218)
  t242 = (v10233 >> 0x3c)
  t243 = (v10242 >> 0x20)
  t244 = (v10244 >> (zext<64>(extract<7:0>(v10235)) & 0x3f))
  t245 = (v10251 ^ v10229)
  t246 = (v10258 * v10218)
  t247 = (v10214 ^ v10265)
  t248 = (v10278 ^ v10276)
  t249 = (v10280 * v10276)
  t250 = (v10291 >> 0x3c)
  t251 = (v10300 >> 0x20)
  t252 = (v10302 >> (zext<64>(extract<7:0>(v10293)) & 0x3f))
  t253 = (v10316 ^ v10269)
  t254 = (v10309 ^ v10287)
  t255 = (v10325 * v10276)
  t256 = (v10332 ^ v10265)
  t257 = (v10343 ^ v10336)
  t258 = (v10345 | v10318)
  t259 = (v10361 ^ v10359)
  t260 = (v10363 * v10359)
  t261 = (v10374 >> 0x3c)
  t262 = (v10383 >> 0x20)
  t263 = (v10385 >> (zext<64>(extract<7:0>(v10376)) & 0x3f))
  t264 = (v10392 ^ v10370)
  t265 = (v10399 * v10359)
  t266 = (v10406 ^ v10265)
  t267 = (v10417 ^ v10410)
  t268 = (v10199 * v10079)
  t269 = (v10136 + v10426)
  t270 = (v10441 + v9553)
  t271 = (v10451 - v10443)
  t272 = (v10419 | v10352)
  t273 = concat(0x0, ((v10490 == 1) ? 0x1 : 0x0))
  t274 = (v10498 ^ v10496)
  t275 = (v10500 * v10496)
  t276 = (v10511 >> 0x3c)
  t277 = (v10520 >> 0x20)
  t278 = (v10522 >> (zext<64>(extract<7:0>(v10513)) & 0x3f))
  t279 = (v10529 ^ v10507)
  t280 = (v10543 * v10496)
  t281 = (v10550 ^ v10265)
  t282 = (v10554 - v9553)
  t283 = (v10572 - v9661)
  t284 = (v10580 - v10426)
  t285 = (v10604 + v10596)
  t286 = (v10443 + v9938)
  t287 = (v10630 + v10622)
  t288 = (v10669 & v10667)
  t289 = (v10671 + v10671)
  t290 = (v9955 + v10667)
  t291 = (v10686 - v10678)
  t292 = (v10688 & v10698)
  t293 = (v10690 & v10698)
  t294 = (v10714 >> 0x25)
  t295 = (v9955 >> 0x24)
  t296 = zext<?>(v10730)
  t297 = concat(0x0, (((~(v10747) & ~(v10751)) == 1) ? 0x1 : 0x0))
  t298 = zext<?>(v10755)
  t299 = zext<?>(v10805)
  t300 = zext<?>(v10831)
  t301 = zext<?>(v10840)
  t302 = (v10841 << 0x25)
  t303 = (v10849 | v10707)
  t304 = (v10863 * v9951)
  t305 = (v10865 - v10856)
  t306 = (v10879 + v10856)
  t307 = (v10891 | v9356)
  t308 = (v9951 - v10883)
  t309 = (v10934 * v10900)
  t310 = -(v10883)
  t311 = (v10948 - v10938)
  t312 = (v10970 - v10938)
  t313 = (v10938 + v10966)
  t314 = (v10978 - v10966)
  t315 = (v10883 + v10986)
  t316 = (v10900 - v10986)
  t317 = (v10994 * v11018)
  t318 = (v11002 + v11020)
  t319 = (v11010 - v11020)
  t320 = (v11127 | v10877)
  t321 = (v11129 * v11106)
  t322 = (v11153 - v11147)
  t323 = (v11106 - v11147)
  t324 = (v11179 | v10964)
  t325 = (v11161 * v11181)
  t326 = (v11177 + v11188)
  t327 = (v11169 - v11188)
  t328 = (v11277 * v11279)
  t329 = (v11292 * v11279)
  t330 = (v11302 * v11300)
  t331 = (v11304 + v11281)
  t332 = (v11296 * v11275)
  t333 = (v11320 * v11279)
  t334 = (v11279 * v11300)
  t335 = (v11322 + v11316)
  t336 = (v11326 + v11316)
  t337 = (v11330 * v11192)
  t338 = (v11308 + v11346)
  t339 = (v11338 - v11346)
  t340 = (v11389 | v9686)
  t341 = (v11425 | v9773)
  t342 = (v11450 * v11432)
  t343 = (v11456 + v11452)
  t344 = (v11458 * v8406)
  t345 = (v11483 * v11485)
  t346 = (v11491 * v11485)
  t347 = (v11501 * v11499)
  t348 = (v11503 + v11487)
  t349 = (v11540 * v11497)
  t350 = (v11530 & v11546)
  t351 = (v11519 >> 0x29)
  t352 = zext<?>(v11582)
  t353 = zext<?>(v11598)
  t354 = zext<?>(v11622)
  t355 = (v11623 << 0x29)
  t356 = (v11493 * v11481)
  t357 = (v11542 + v11645)
  t358 = (v11657 * v11638)
  t359 = (v11649 + v11638)
  t360 = (v11659 + v11649)
  t361 = (v11497 * v11499)
  t362 = (v11507 + v11679)
  t363 = (v11665 - v11679)
  t364 = (v11645 - v11679)
  t365 = (v11699 + v11673)
  t366 = (v11691 * v11715)
  t367 = (v11683 + v11717)
  t368 = (v11707 - v11717)
  t369 = (v11764 * v11432)
  t370 = (v11770 + v11766)
  t371 = (v11807 * v11797)
  t372 = (v11824 - v11809)
  t373 = (v11840 + v11832)
  t374 = (v11797 - v11809)
  t375 = (v11850 + v11860)
  t376 = (v11852 - v11860)
  t377 = (v11889 - v11882)
  t378 = (v11891 + v11899)
  t379 = (v11909 * v11901)
  t380 = (v11882 + v11911)
  t381 = -(v11915)
  t382 = (v11925 + v11899)
  t383 = (v11933 * v11181)
  t384 = (v11901 - v11941)
  t385 = (v11945 - v11911)
  t386 = (v11872 * v11967)
  t387 = (v11974 + v11864)
  t388 = (v11999 - v11997)
  t389 = (v12001 * v12009)
  t390 = (v12015 - v11997)
  t391 = (v12017 - v12011)
  t392 = (v12033 + v12011)
  t393 = (v11997 + v12037)
  t394 = -(v12037)
  t395 = (v12053 * v11967)
  t396 = (v12061 + v12045)
  t397 = (v12093 - v12086)
  t398 = (v12103 + v12095)
  t399 = (v12133 * v12105)
  t400 = (v12146 + v12140)
  t401 = (v11941 + v11915)
  t402 = (v12181 + v12173)
  t403 = (v12212 - v12210)
  t404 = (v12222 + v12214)
  t405 = (v12224 * v11715)
  t406 = (v12232 + v12210)
  t407 = (v12244 - v12236)
  t408 = (v12260 - v12236)
  t409 = (v12280 + v12278)
  t410 = (v12236 + v9938)
  t411 = (v12306 + v12298)
  t412 = (v12351 * v12009)
  t413 = (v12345 - v12359)
  t414 = (v12371 + v12363)
  t415 = (v12363 - v12381)
  t416 = (v12385 + v12391)
  t417 = (v12399 * v11715)
  t418 = (v12391 - v12407)
  t419 = (v12419 + v12411)
  t420 = (v12441 + v12433)
  t421 = (v12455 + v12359)
  t422 = (v12463 + v12381)
  t423 = (v12471 + v12407)
  t424 = (v12503 + v12495)
  t425 = (v12505 + v10646)
  t426 = (v12687 * v12685)
  t427 = (v12693 >> 0x20)
  t428 = (v12702 >> 0x3c)
  t429 = (v12695 >> (zext<64>(extract<7:0>(v12704)) & 0x3f))
  t430 = (v12711 ^ v12689)
  t431 = (v12720 * v12685)
  t432 = (v12727 ^ v12681)
  t433 = (v12683 << 0x30)
  t434 = (v12738 | v12577)
  t435 = (v12752 * v12731)
  t436 = -(v12754)
  t437 = (v12770 * v12731)
  t438 = (v12776 ^ v12681)
  t439 = (v12778 ^ v12772)
  t440 = (v12792 * v12731)
  t441 = (v12798 - v12794)
  t442 = extract<63:56>(v2048)
  t443 = extract<55:48>(v2048)
  t444 = extract<47:40>(v2048)
  t445 = extract<39:32>(v2048)
  t446 = extract<31:24>(v2048)
  t447 = extract<23:16>(v2048)
  t448 = extract<15:8>(v2048)
  t449 = extract<63:56>(v2050)
  t450 = extract<55:48>(v2050)
  t451 = extract<47:40>(v2050)
  t452 = extract<39:32>(v2050)
  t453 = extract<31:24>(v2050)
  t454 = extract<23:16>(v2050)
  t455 = extract<15:8>(v2050)
  t456 = extract<63:56>(v2054)
  t457 = extract<55:48>(v2054)
  t458 = extract<47:40>(v2054)
  t459 = extract<39:32>(v2054)
  t460 = extract<31:24>(v2054)
  t461 = extract<23:16>(v2054)
  t462 = extract<15:8>(v2054)
  t463 = extract<63:56>(v2058)
  t464 = extract<55:48>(v2058)
  t465 = extract<47:40>(v2058)
  t466 = extract<39:32>(v2058)
  t467 = extract<31:24>(v2058)
  t468 = extract<23:16>(v2058)
  t469 = extract<15:8>(v2058)
  t470 = extract<63:56>(v2056)
  t471 = extract<55:48>(v2056)
  t472 = extract<47:40>(v2056)
  t473 = extract<39:32>(v2056)
  t474 = extract<31:24>(v2056)
  t475 = extract<23:16>(v2056)
  t476 = extract<15:8>(v2056)
  t477 = extract<63:56>(v2051)
  t478 = extract<55:48>(v2051)
  t479 = extract<47:40>(v2051)
  t480 = extract<39:32>(v2051)
  t481 = extract<31:24>(v2051)
  t482 = extract<23:16>(v2051)
  t483 = extract<15:8>(v2051)
  t484 = extract<63:56>(v2053)
  t485 = extract<55:48>(v2053)
  t486 = extract<47:40>(v2053)
  t487 = extract<39:32>(v2053)
  t488 = extract<31:24>(v2053)
  t489 = extract<23:16>(v2053)
  t490 = extract<15:8>(v2053)
  t491 = extract<63:56>(v2055)
  t492 = extract<55:48>(v2055)
  t493 = extract<47:40>(v2055)
  t494 = extract<39:32>(v2055)
  t495 = extract<31:24>(v2055)
  t496 = extract<23:16>(v2055)
  t497 = extract<15:8>(v2055)
  t498 = extract<63:56>(v2057)
  t499 = extract<55:48>(v2057)
  t500 = extract<47:40>(v2057)
  t501 = extract<39:32>(v2057)
  t502 = extract<31:24>(v2057)
  t503 = extract<23:16>(v2057)
  t504 = extract<15:8>(v2057)
  t505 = extract<63:56>(v2403)
  t506 = extract<55:48>(v2403)
  t507 = extract<47:40>(v2403)
  t508 = extract<39:32>(v2403)
  t509 = extract<31:24>(v2403)
  t510 = extract<23:16>(v2403)
  t511 = extract<15:8>(v2403)
  t512 = extract<63:56>(v2059)
  t513 = extract<55:48>(v2059)
  t514 = extract<47:40>(v2059)
  t515 = extract<39:32>(v2059)
  t516 = extract<31:24>(v2059)
  t517 = extract<23:16>(v2059)
  t518 = extract<15:8>(v2059)
  t519 = extract<63:56>(v2049)
  t520 = extract<55:48>(v2049)
  t521 = extract<47:40>(v2049)
  t522 = extract<39:32>(v2049)
  t523 = extract<31:24>(v2049)
  t524 = extract<23:16>(v2049)
  t525 = extract<15:8>(v2049)
  t526 = extract<63:56>(v3339)
  t527 = extract<55:48>(v3339)
  t528 = extract<47:40>(v3339)
  t529 = extract<39:32>(v3339)
  t530 = extract<31:24>(v3339)
  t531 = extract<23:16>(v3339)
  t532 = extract<15:8>(v3339)
  t533 = extract<63:56>(v3352)
  t534 = extract<55:48>(v3352)
  t535 = extract<47:40>(v3352)
  t536 = extract<39:32>(v3352)
  t537 = extract<31:24>(v3352)
  t538 = extract<23:16>(v3352)
  t539 = extract<15:8>(v3352)
  t540 = extract<63:56>(v3378)
  t541 = extract<55:48>(v3378)
  t542 = extract<47:40>(v3378)
  t543 = extract<39:32>(v3378)
  t544 = extract<31:24>(v3378)
  t545 = extract<23:16>(v3378)
  t546 = extract<15:8>(v3378)
  t547 = extract<63:56>(v3391)
  t548 = extract<55:48>(v3391)
  t549 = extract<47:40>(v3391)
  t550 = extract<39:32>(v3391)
  t551 = extract<31:24>(v3391)
  t552 = extract<23:16>(v3391)
  t553 = extract<15:8>(v3391)
  t554 = extract<63:56>(v3404)
  t555 = extract<55:48>(v3404)
  t556 = extract<47:40>(v3404)
  t557 = extract<39:32>(v3404)
  t558 = extract<31:24>(v3404)
  t559 = extract<23:16>(v3404)
  t560 = extract<15:8>(v3404)
  t561 = extract<63:56>(v3417)
  t562 = extract<55:48>(v3417)
  t563 = extract<47:40>(v3417)
  t564 = extract<39:32>(v3417)
  t565 = extract<31:24>(v3417)
  t566 = extract<23:16>(v3417)
  t567 = extract<15:8>(v3417)
  t568 = extract<63:56>(v3430)
  t569 = extract<55:48>(v3430)
  t570 = extract<47:40>(v3430)
  t571 = extract<39:32>(v3430)
  t572 = extract<31:24>(v3430)
  t573 = extract<23:16>(v3430)
  t574 = extract<15:8>(v3430)
  t575 = extract<63:56>(v3443)
  t576 = extract<55:48>(v3443)
  t577 = extract<47:40>(v3443)
  t578 = extract<39:32>(v3443)
  t579 = extract<31:24>(v3443)
  t580 = extract<23:16>(v3443)
  t581 = extract<15:8>(v3443)
  t582 = extract<63:56>(v3456)
  t583 = extract<55:48>(v3456)
  t584 = extract<47:40>(v3456)
  t585 = extract<39:32>(v3456)
  t586 = extract<31:24>(v3456)
  t587 = extract<23:16>(v3456)
  t588 = extract<15:8>(v3456)
  t589 = (v4605 - v4598)
  t590 = (extract<31:0>(v4614) + zext<?>(v4711))
  t591 = extract<63:56>(v4759)
  t592 = extract<55:48>(v4759)
  t593 = extract<47:40>(v4759)
  t594 = extract<39:32>(v4759)
  t595 = extract<31:24>(v4759)
  t596 = extract<23:16>(v4759)
  t597 = extract<15:8>(v4759)
  t598 = extract<63:56>(v4833)
  t599 = extract<55:48>(v4833)
  t600 = extract<47:40>(v4833)
  t601 = extract<39:32>(v4833)
  t602 = extract<31:24>(v4833)
  t603 = extract<23:16>(v4833)
  t604 = extract<15:8>(v4833)
  t605 = extract<63:56>(v6726)
  t606 = extract<55:48>(v6726)
  t607 = extract<47:40>(v6726)
  t608 = extract<39:32>(v6726)
  t609 = extract<31:24>(v6726)
  t610 = extract<23:16>(v6726)
  t611 = extract<15:8>(v6726)
  t612 = (extract<31:0>(v6875) + zext<?>(v6931))
  t613 = extract<63:56>(v6969)
  t614 = extract<55:48>(v6969)
  t615 = extract<47:40>(v6969)
  t616 = extract<39:32>(v6969)
  t617 = extract<31:24>(v6969)
  t618 = extract<23:16>(v6969)
  t619 = extract<15:8>(v6969)
  t620 = extract<63:56>(v6825)
  t621 = extract<55:48>(v6825)
  t622 = extract<47:40>(v6825)
  t623 = extract<39:32>(v6825)
  t624 = extract<31:24>(v6825)
  t625 = extract<23:16>(v6825)
  t626 = extract<15:8>(v6825)
  t627 = extract<63:56>(v7100)
  t628 = extract<55:48>(v7100)
  t629 = extract<47:40>(v7100)
  t630 = extract<39:32>(v7100)
  t631 = extract<31:24>(v7100)
  t632 = extract<23:16>(v7100)
  t633 = extract<15:8>(v7100)
  t634 = extract<63:56>(v7164)
  t635 = extract<55:48>(v7164)
  t636 = extract<47:40>(v7164)
  t637 = extract<39:32>(v7164)
  t638 = extract<31:24>(v7164)
  t639 = extract<23:16>(v7164)
  t640 = extract<15:8>(v7164)
  t641 = extract<63:56>(v7337)
  t642 = extract<55:48>(v7337)
  t643 = extract<47:40>(v7337)
  t644 = extract<39:32>(v7337)
  t645 = extract<31:24>(v7337)
  t646 = extract<23:16>(v7337)
  t647 = extract<15:8>(v7337)
  t648 = extract<63:56>(v7666)
  t649 = extract<55:48>(v7666)
  t650 = extract<47:40>(v7666)
  t651 = extract<39:32>(v7666)
  t652 = extract<31:24>(v7666)
  t653 = extract<23:16>(v7666)
  t654 = extract<15:8>(v7666)
  t655 = (extract<31:0>(v9387) & 0x1)
  t656 = extract<63:56>(v9428)
  t657 = extract<55:48>(v9428)
  t658 = extract<47:40>(v9428)
  t659 = extract<39:32>(v9428)
  t660 = extract<31:24>(v9427)
  t661 = extract<23:16>(v9427)
  t662 = extract<15:8>(v9427)
  t663 = extract<63:56>(v9494)
  t664 = extract<55:48>(v9494)
  t665 = extract<47:40>(v9494)
  t666 = extract<39:32>(v9494)
  t667 = extract<31:24>(v9494)
  t668 = extract<23:16>(v9494)
  t669 = extract<15:8>(v9494)
  t670 = extract<63:56>(v9957)
  t671 = extract<55:48>(v9957)
  t672 = extract<47:40>(v9957)
  t673 = extract<39:32>(v9957)
  t674 = extract<31:24>(v9957)
  t675 = extract<23:16>(v9957)
  t676 = extract<15:8>(v9957)
  t677 = extract<63:56>(v9970)
  t678 = extract<55:48>(v9970)
  t679 = extract<47:40>(v9970)
  t680 = extract<39:32>(v9970)
  t681 = extract<31:24>(v9970)
  t682 = extract<23:16>(v9970)
  t683 = extract<15:8>(v9970)
  t684 = extract<63:56>(v9983)
  t685 = extract<55:48>(v9983)
  t686 = extract<47:40>(v9983)
  t687 = extract<39:32>(v9983)
  t688 = extract<31:24>(v9983)
  t689 = extract<23:16>(v9983)
  t690 = extract<15:8>(v9983)
  t691 = extract<63:56>(v9996)
  t692 = extract<55:48>(v9996)
  t693 = extract<47:40>(v9996)
  t694 = extract<39:32>(v9996)
  t695 = extract<31:24>(v9996)
  t696 = extract<23:16>(v9996)
  t697 = extract<15:8>(v9996)
  t698 = extract<63:56>(v10009)
  t699 = extract<55:48>(v10009)
  t700 = extract<47:40>(v10009)
  t701 = extract<39:32>(v10009)
  t702 = extract<31:24>(v10009)
  t703 = extract<23:16>(v10009)
  t704 = extract<15:8>(v10009)
  t705 = extract<63:56>(v10022)
  t706 = extract<55:48>(v10022)
  t707 = extract<47:40>(v10022)
  t708 = extract<39:32>(v10022)
  t709 = extract<31:24>(v10022)
  t710 = extract<23:16>(v10022)
  t711 = extract<15:8>(v10022)
  t712 = extract<63:56>(v10035)
  t713 = extract<55:48>(v10035)
  t714 = extract<47:40>(v10035)
  t715 = extract<39:32>(v10035)
  t716 = extract<31:24>(v10035)
  t717 = extract<23:16>(v10035)
  t718 = extract<15:8>(v10035)
  t719 = (extract<31:0>(v9896) & 0x1)
  t720 = extract<63:56>(v10079)
  t721 = extract<55:48>(v10079)
  t722 = extract<47:40>(v10079)
  t723 = extract<39:32>(v10079)
  t724 = extract<31:24>(v10078)
  t725 = extract<23:16>(v10078)
  t726 = extract<15:8>(v10078)
  t727 = extract<63:56>(v10110)
  t728 = extract<55:48>(v10110)
  t729 = extract<47:40>(v10110)
  t730 = extract<39:32>(v10110)
  t731 = extract<31:24>(v10110)
  t732 = extract<23:16>(v10110)
  t733 = extract<15:8>(v10110)
  t734 = extract<63:56>(v9661)
  t735 = extract<55:48>(v9661)
  t736 = extract<47:40>(v9661)
  t737 = extract<39:32>(v9661)
  t738 = extract<31:24>(v9661)
  t739 = extract<23:16>(v9661)
  t740 = extract<15:8>(v9661)
  t741 = extract<63:56>(v10554)
  t742 = extract<55:48>(v10554)
  t743 = extract<47:40>(v10554)
  t744 = extract<39:32>(v10554)
  t745 = extract<31:24>(v10554)
  t746 = extract<23:16>(v10554)
  t747 = extract<15:8>(v10554)
  t748 = extract<63:56>(v10646)
  t749 = extract<55:48>(v10646)
  t750 = extract<47:40>(v10646)
  t751 = extract<39:32>(v10646)
  t752 = extract<31:24>(v10646)
  t753 = extract<23:16>(v10646)
  t754 = extract<15:8>(v10646)
  t755 = (extract<31:0>(v10723) & 0x70b2cea)
  t756 = (v10707 - v10700)
  t757 = (extract<31:0>(v10753) | v10730)
  t758 = (v10700 - v10667)
  t759 = (extract<31:0>(v10716) + zext<?>(v10765))
  t760 = (v10805 - v10755)
  t761 = (v10831 + 0x7859675)
  t762 = extract<63:56>(v10654)
  t763 = extract<55:48>(v10654)
  t764 = extract<47:40>(v10654)
  t765 = extract<39:32>(v10654)
  t766 = extract<31:24>(v10654)
  t767 = extract<23:16>(v10654)
  t768 = extract<15:8>(v10654)
  t769 = extract<63:56>(v11070)
  t770 = extract<55:48>(v11070)
  t771 = extract<47:40>(v11070)
  t772 = extract<39:32>(v11070)
  t773 = extract<31:24>(v11070)
  t774 = extract<23:16>(v11070)
  t775 = extract<15:8>(v11070)
  t776 = extract<63:56>(v10936)
  t777 = extract<55:48>(v10936)
  t778 = extract<47:40>(v10936)
  t779 = extract<39:32>(v10936)
  t780 = extract<31:24>(v10936)
  t781 = extract<23:16>(v10936)
  t782 = extract<15:8>(v10936)
  t783 = extract<63:56>(v11129)
  t784 = extract<55:48>(v11129)
  t785 = extract<47:40>(v11129)
  t786 = extract<39:32>(v11129)
  t787 = extract<31:24>(v11129)
  t788 = extract<23:16>(v11129)
  t789 = extract<15:8>(v11129)
  t790 = extract<63:56>(v11181)
  t791 = extract<55:48>(v11181)
  t792 = extract<47:40>(v11181)
  t793 = extract<39:32>(v11181)
  t794 = extract<31:24>(v11181)
  t795 = extract<23:16>(v11181)
  t796 = extract<15:8>(v11181)
  t797 = extract<63:56>(v11238)
  t798 = extract<55:48>(v11238)
  t799 = extract<47:40>(v11238)
  t800 = extract<39:32>(v11238)
  t801 = extract<31:24>(v11238)
  t802 = extract<23:16>(v11238)
  t803 = extract<15:8>(v11238)
  t804 = extract<63:56>(v11370)
  t805 = extract<55:48>(v11370)
  t806 = extract<47:40>(v11370)
  t807 = extract<39:32>(v11370)
  t808 = extract<31:24>(v11370)
  t809 = extract<23:16>(v11370)
  t810 = extract<15:8>(v11370)
  t811 = extract<63:56>(v11432)
  t812 = extract<55:48>(v11432)
  t813 = extract<47:40>(v11432)
  t814 = extract<39:32>(v11432)
  t815 = extract<31:24>(v11432)
  t816 = extract<23:16>(v11432)
  t817 = extract<15:8>(v11432)
  t818 = extract<63:56>(v11466)
  t819 = extract<55:48>(v11466)
  t820 = extract<47:40>(v11466)
  t821 = extract<39:32>(v11466)
  t822 = extract<31:24>(v11466)
  t823 = extract<23:16>(v11466)
  t824 = extract<15:8>(v11466)
  t825 = extract<31:0>(v11573)
  t826 = (extract<31:0>(v11573) + zext<?>(v11592))
  t827 = (v11598 - (v11582 + zext<?>(v11616)))
  t828 = extract<63:56>(v11743)
  t829 = extract<55:48>(v11743)
  t830 = extract<47:40>(v11743)
  t831 = extract<39:32>(v11743)
  t832 = extract<31:24>(v11743)
  t833 = extract<23:16>(v11743)
  t834 = extract<15:8>(v11743)
  t835 = extract<63:56>(v11978)
  t836 = extract<55:48>(v11978)
  t837 = extract<47:40>(v11978)
  t838 = extract<39:32>(v11978)
  t839 = extract<31:24>(v11978)
  t840 = extract<23:16>(v11978)
  t841 = extract<15:8>(v11978)
  t842 = extract<63:56>(v12065)
  t843 = extract<55:48>(v12065)
  t844 = extract<47:40>(v12065)
  t845 = extract<39:32>(v12065)
  t846 = extract<31:24>(v12065)
  t847 = extract<23:16>(v12065)
  t848 = extract<15:8>(v12065)
  t849 = extract<63:56>(v12154)
  t850 = extract<55:48>(v12154)
  t851 = extract<47:40>(v12154)
  t852 = extract<39:32>(v12154)
  t853 = extract<31:24>(v12154)
  t854 = extract<23:16>(v12154)
  t855 = extract<15:8>(v12154)
  t856 = extract<63:56>(v12191)
  t857 = extract<55:48>(v12191)
  t858 = extract<47:40>(v12191)
  t859 = extract<39:32>(v12191)
  t860 = extract<31:24>(v12191)
  t861 = extract<23:16>(v12191)
  t862 = extract<15:8>(v12191)
  t863 = extract<63:56>(v12322)
  t864 = extract<55:48>(v12322)
  t865 = extract<47:40>(v12322)
  t866 = extract<39:32>(v12322)
  t867 = extract<31:24>(v12322)
  t868 = extract<23:16>(v12322)
  t869 = extract<15:8>(v12322)
  t870 = extract<63:56>(v12559)
  t871 = extract<55:48>(v12559)
  t872 = extract<47:40>(v12559)
  t873 = extract<39:32>(v12559)
  t874 = extract<31:24>(v12559)
  t875 = extract<23:16>(v12559)
  t876 = extract<15:8>(v12559)
  t877 = extract<63:56>(v12567)
  t878 = extract<55:48>(v12567)
  t879 = extract<47:40>(v12567)
  t880 = extract<39:32>(v12567)
  t881 = extract<31:24>(v12567)
  t882 = extract<23:16>(v12567)
  t883 = extract<15:8>(v12567)
  t884 = extract<63:56>(v12599)
  t885 = extract<55:48>(v12599)
  t886 = extract<47:40>(v12599)
  t887 = extract<39:32>(v12599)
  t888 = extract<31:24>(v12599)
  t889 = extract<23:16>(v12599)
  t890 = extract<15:8>(v12599)
  t891 = extract<63:56>(v12597)
  t892 = extract<55:48>(v12597)
  t893 = extract<47:40>(v12597)
  t894 = extract<39:32>(v12597)
  t895 = extract<31:24>(v12597)
  t896 = extract<23:16>(v12597)
  t897 = extract<15:8>(v12597)
  t898 = extract<7:0>(v12745)
  t899 = (0x2 * extract<7:0>(v12745))
  t900 = (0x3 * extract<7:0>(v12745))
  t901 = (0x4 * extract<7:0>(v12745))
  t902 = (0x5 * extract<7:0>(v12745))
  t903 = (0x6 * extract<7:0>(v12745))
  t904 = (0x7 * extract<7:0>(v12745))
  t905 = (0x8 * extract<7:0>(v12745))
  t906 = (0x9 * extract<7:0>(v12745))
  t907 = (0xa * extract<7:0>(v12745))
  t908 = (0xb * extract<7:0>(v12745))
  t909 = (0xc * extract<7:0>(v12745))
  t910 = (0xd * extract<7:0>(v12745))
  t911 = (0xe * extract<7:0>(v12745))
  t912 = (0xf * extract<7:0>(v12745))
  t913 = (0x10 * extract<7:0>(v12745))
  t914 = (0x11 * extract<7:0>(v12745))
  t915 = (0x12 * extract<7:0>(v12745))
  t916 = (0x13 * extract<7:0>(v12745))
  t917 = (0x14 * extract<7:0>(v12745))
  t918 = (0x15 * extract<7:0>(v12745))
  t919 = (0x16 * extract<7:0>(v12745))
  t920 = (0x17 * extract<7:0>(v12745))
  t921 = (0x18 * extract<7:0>(v12745))
  t922 = (0x19 * extract<7:0>(v12745))
  t923 = (0x1a * extract<7:0>(v12745))
  t924 = (0x1b * extract<7:0>(v12745))
  t925 = (0x1c * extract<7:0>(v12745))
  t926 = (0x1d * extract<7:0>(v12745))
  t927 = (0x1e * extract<7:0>(v12745))
  t928 = (0x1f * extract<7:0>(v12745))
  t929 = (0x20 * extract<7:0>(v12745))
  t930 = (0x21 * extract<7:0>(v12745))
  t931 = (0x22 * extract<7:0>(v12745))
  t932 = (0x23 * extract<7:0>(v12745))
  t933 = (0x24 * extract<7:0>(v12745))
  t934 = (0x25 * extract<7:0>(v12745))
  t935 = (0x26 * extract<7:0>(v12745))
  t936 = (0x27 * extract<7:0>(v12745))
  t937 = (0x28 * extract<7:0>(v12745))
  t938 = (0x29 * extract<7:0>(v12745))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1429408c0: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140fd4572: mov rbp, rsp
    rbp = v2770;

    // 0x140fd457c: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140fd4584: mov r11, qword ptr [r12 + 0xf0]
    r11 = v2406;

    // 0x140fd458c: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140fd45ab: mov rax, r15
    rax = v2809;

    // 0x140fd45fa: mov rsi, rdx
    rsi = v2796;

    // 0x140fd460e: imul rcx, r13
    rcx = v2829;

    // 0x140fd463c: mov rax, r11
    rax = v2794;

    // 0x140fd463f: mov r9, r11
    r9 = v2794;

    // 0x140fd4642: xor r9, r8
    r9 = v2974;

    // 0x140fd4649: mov rcx, r9
    rcx = v2987;

    // 0x140fd4650: mov r11, r9
    r11 = v2987;

    // 0x140fd466e: mov r8, rax
    r8 = v2976;

    // 0x140fd4671: mov rdx, rax
    rdx = v2976;

    // 0x140fd4674: xor r8, rsi
    r8 = v3035;

    // 0x140fd467b: mov rcx, r8
    rcx = v3048;

    // 0x140fd4682: mov r9, r8
    r9 = v3048;

    // 0x140fd4696: mov rax, r11
    rax = v3031;

    // 0x140fd46b0: mov r9, rdx
    r9 = v3039;

    // 0x140fd46b3: mov rsi, rdx
    rsi = v3039;

    // 0x140fd46ba: xor r9, rdi
    r9 = v3106;

    // 0x140fd46c1: mov rcx, r9
    rcx = v3130;

    // 0x140fd46c8: mov r11, r9
    r11 = v3130;

    // 0x140fd46ff: xor rsi, r8
    rsi = v3213;

    // 0x140fd4706: mov rcx, rsi
    rcx = v3222;

    // 0x140fd470d: mov r11, rsi
    r11 = v3222;

    // 0x140fd4750: add rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x140fd475f: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x140fd476a: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x140fd4773: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x140fd478b: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x140fd4794: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x140fd47a0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x140fd47af: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x140fd47bb: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x140fd47ca: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x140fd47d6: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x140fd47fd: mov rbx, qword ptr [rbp - 0x78]
    rbx = v2796;

    // 0x140fd4804: mov rax, r15
    rax = v2809;

    // 0x140fd4817: imul rcx, r13
    rcx = v3505;

    // 0x140fd4842: imul rax, r13
    rax = v3563;

    // 0x140fd488c: sub rcx, rax
    rcx = v3652;

    // 0x140fd48a7: add r13, rax
    r13 = v3602;

    // 0x140fd48af: add r13, rdx
    r13 = v3699;

    // 0x140fd48cc: mov r8, rdi
    r8 = v3747;

    // 0x140fd48e3: sub rcx, rax
    rcx = v3771;

    // 0x140fd48e6: sub rcx, rdx
    rcx = v3779;

    // 0x140fd48f6: mov rcx, rax
    rcx = v3797;

    // 0x140fd48fe: mov rdx, qword ptr [rbp - 0x28]
    rdx = v3039;

    // 0x140fd4902: mov rbx, rdx
    rbx = v3809;

    // 0x140fd490f: mov r12, rdx
    r12 = v3809;

    // 0x140fd4920: mov rax, r9
    rax = v3847;

    // 0x140fd492e: mov rdi, r14
    rdi = v3860;

    // 0x140fd4940: add rdi, rdx
    rdi = v3873;

    // 0x140fd4943: mov r13, rdi
    r13 = v3888;

    // 0x140fd4946: add rdi, rax
    rdi = v3853;

    // 0x140fd4990: mov rcx, rsi
    rcx = v3930;

    // 0x140fd49eb: mov rax, qword ptr [rbp - 0x28]
    rax = v3039;

    // 0x140fd49ff: mov r9, rsi
    r9 = v3930;

    // 0x140fd4a8e: mov r13, qword ptr [rbp - 0x28]
    r13 = v3039;

    // 0x140fd4a92: mov rcx, r13
    rcx = v4419;

    // 0x140fd4a98: mov r10, r13
    r10 = v4419;

    // 0x140fd4ab0: mov rdi, r8
    rdi = v4450;

    // 0x140fd4ab7: add rdi, rsi
    rdi = v4446;

    // 0x140fd4ac1: mov r11, r9
    r11 = v4471;

    // 0x140fd4ac8: add r11, rdi
    r11 = v4463;

    // 0x140fd4adb: mov r15, qword ptr [rbp - 0x48]
    r15 = v3443;

    // 0x140fd4adf: lea rax, [r11 + r15]
    rax = v4508;

    // 0x140fd4ae6: add r11, r11
    r11 = v4512;

    // 0x140fd4ae9: mov rdx, rax
    rdx = v4510;

    // 0x140fd4aec: sub rax, r11
    rax = v4510;

    // 0x140fd4b05: mov r10, r13
    r10 = v4419;

    // 0x140fd4b23: mov r10, r15
    r10 = v4508;

    // 0x140fd4b26: and r10, r8
    r10 = t1;

    // 0x140fd4b29: and rdx, r8
    rdx = t2;

    // 0x140fd4b2c: mov r11, r15
    r11 = v4508;

    // 0x140fd4b2f: shr r11, 0x29
    r11 = t3;

    // 0x140fd4b33: mov r9, rcx
    r9 = v4501;

    // 0x140fd4b5b: mov rdi, r15
    rdi = v4508;

    // 0x140fd4b5e: shr rdi, 0x28
    rdi = t4;

    // 0x140fd4b67: adc r9d, r11d
    r9 = t5;

    // 0x140fd4b6a: add r9d, esi
    r9 = t5;

    // 0x140fd4b6d: and rax, r8
    rax = t6;

    // 0x140fd4b73: sbb r9d, ecx
    r9 = t5;

    // 0x140fd4b80: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3417;

    // 0x140fd4b84: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3525;

    // 0x140fd4b8c: shl r9, 0x29
    r9 = t7;

    // 0x140fd4b90: or r9, rax
    r9 = t8;

    // 0x140fd4b9d: mov rdx, r13
    rdx = v4419;

    // 0x140fd4ba3: and rax, r15
    rax = t9;

    // 0x140fd4ba6: mov rsi, r13
    rsi = v4419;

    // 0x140fd4bb5: add rsi, rdi
    rsi = v4819;

    // 0x140fd4bb8: mov rcx, r9
    rcx = v4781;

    // 0x140fd4bbb: sub rcx, r12
    rcx = t10;

    // 0x140fd4bc2: mov r9, qword ptr [rbp - 0x10]
    r9 = v2854;

    // 0x140fd4bcd: mov r8, rsi
    r8 = v4823;

    // 0x140fd4bd8: add rsi, rax
    rsi = v4858;

    // 0x140fd4be8: lea rax, [rsi + rdi]
    rax = v4895;

    // 0x140fd4bef: add rdi, rdi
    rdi = v4899;

    // 0x140fd4bf2: mov rdx, rax
    rdx = v4897;

    // 0x140fd4bf5: sub rax, rdi
    rax = v4897;

    // 0x140fd4bfc: mov rdi, rsi
    rdi = v4879;

    // 0x140fd4c10: mov r10, rsi
    r10 = v4879;

    // 0x140fd4c40: mov rsi, qword ptr [rbp - 0x68]
    rsi = v3583;

    // 0x140fd4c66: sub rdi, rcx
    rdi = v5077;

    // 0x140fd4c6e: add rdi, rcx
    rdi = v4854;

    // 0x140fd4c71: add rdi, r12
    rdi = v4410;

    // 0x140fd4c82: mov rax, r13
    rax = v4419;

    // 0x140fd4c85: xor rax, rdx
    rax = v5135;

    // 0x140fd4c8c: mov rcx, rax
    rcx = v5146;

    // 0x140fd4c93: mov rsi, rax
    rsi = v5146;

    // 0x140fd4ca0: mov r10, rsi
    r10 = v5175;

    // 0x140fd4cad: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3391;

    // 0x140fd4cb1: mov r8, rdi
    r8 = v5186;

    // 0x140fd4cb4: xor r8, rsi
    r8 = t11;

    // 0x140fd4cb7: imul r8, rsi
    r8 = t12;

    // 0x140fd4cbb: mov rcx, r8
    rcx = v5197;

    // 0x140fd4cbe: shr rcx, 0x3c
    rcx = t13;

    // 0x140fd4cc2: mov rax, r8
    rax = v5197;

    // 0x140fd4cc5: shr rax, 0x20
    rax = t14;

    // 0x140fd4cc9: shr rax, cl
    rax = t15;

    // 0x140fd4cd4: mov r11, r10
    r11 = v5230;

    // 0x140fd4cdb: xor rax, r8
    rax = t16;

    // 0x140fd4cde: imul rax, rsi
    rax = t17;

    // 0x140fd4cec: mov r8, rdi
    r8 = v5186;

    // 0x140fd4cef: xor r8, rsi
    r8 = t18;

    // 0x140fd4cf2: imul r8, rsi
    r8 = t19;

    // 0x140fd4cf6: mov rcx, r8
    rcx = v5272;

    // 0x140fd4cf9: shr rcx, 0x3c
    rcx = t20;

    // 0x140fd4cfd: mov rdx, r8
    rdx = v5272;

    // 0x140fd4d00: shr rdx, 0x20
    rdx = t21;

    // 0x140fd4d04: shr rdx, cl
    rdx = t22;

    // 0x140fd4d07: xor rdx, r8
    rdx = t23;

    // 0x140fd4d0a: imul rdx, rsi
    rdx = t24;

    // 0x140fd4d0e: xor rdx, rax
    rdx = t25;

    // 0x140fd4d1b: mov r8, rdi
    r8 = v5186;

    // 0x140fd4d1e: xor r8, rsi
    r8 = t26;

    // 0x140fd4d21: imul r8, rsi
    r8 = t27;

    // 0x140fd4d25: mov rcx, r8
    rcx = v5330;

    // 0x140fd4d28: shr rcx, 0x3c
    rcx = t28;

    // 0x140fd4d2c: mov r10, r8
    r10 = v5330;

    // 0x140fd4d2f: shr r10, 0x20
    r10 = t29;

    // 0x140fd4d33: shr r10, cl
    r10 = t30;

    // 0x140fd4d40: xor rcx, rdx
    rcx = t31;

    // 0x140fd4d43: xor r10, r8
    r10 = t32;

    // 0x140fd4d46: imul r10, rsi
    r10 = t33;

    // 0x140fd4d4a: xor r10, rax
    r10 = t34;

    // 0x140fd4d57: xor r8, r10
    r8 = t35;

    // 0x140fd4d5a: or r8, rcx
    r8 = t36;

    // 0x140fd4d67: mov rsi, rdi
    rsi = v5186;

    // 0x140fd4d6a: mov r15, rdi
    r15 = v5186;

    // 0x140fd4d6d: xor rsi, rdx
    rsi = t37;

    // 0x140fd4d70: imul rsi, rdx
    rsi = t38;

    // 0x140fd4d74: mov rcx, rsi
    rcx = v5415;

    // 0x140fd4d77: shr rcx, 0x3c
    rcx = t39;

    // 0x140fd4d7b: mov r10, rsi
    r10 = v5415;

    // 0x140fd4d7e: shr r10, 0x20
    r10 = t40;

    // 0x140fd4d82: shr r10, cl
    r10 = t41;

    // 0x140fd4d85: xor r10, rsi
    r10 = t42;

    // 0x140fd4d88: imul r10, rdx
    r10 = t43;

    // 0x140fd4d8c: xor r10, rax
    r10 = t44;

    // 0x140fd4d99: xor rcx, r10
    rcx = t45;

    // 0x140fd4db1: mov r14, qword ptr [rbp - 0x18]
    r14 = v2884;

    // 0x140fd4db8: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2796;

    // 0x140fd4dc9: sub rdx, rsi
    rdx = v5498;

    // 0x140fd4ddb: or rcx, r8
    rcx = t46;

    // 0x140fd4dde: sete r10b
    r10 = t47;

    // 0x140fd4de2: mov rbx, r10
    rbx = v5539;

    // 0x140fd4def: mov r10, r15
    r10 = v5406;

    // 0x140fd4df2: xor r10, r8
    r10 = t48;

    // 0x140fd4df5: imul r10, r8
    r10 = t49;

    // 0x140fd4df9: mov rcx, r10
    rcx = v5554;

    // 0x140fd4dfc: shr rcx, 0x3c
    rcx = t50;

    // 0x140fd4e00: mov r11, r10
    r11 = v5554;

    // 0x140fd4e03: shr r11, 0x20
    r11 = t51;

    // 0x140fd4e07: shr r11, cl
    r11 = t52;

    // 0x140fd4e11: xor r11, r10
    r11 = t53;

    // 0x140fd4e14: imul r11, r8
    r11 = t54;

    // 0x140fd4e18: xor r11, rax
    r11 = t55;

    // 0x140fd4e1b: add rdx, rsi
    rdx = v5481;

    // 0x140fd4e1e: sub r11, rdx
    r11 = v5612;

    // 0x140fd4e2b: add r14, r11
    r14 = t56;

    // 0x140fd4e38: mov r15, qword ptr [rbp - 0x30]
    r15 = v3378;

    // 0x140fd4e3c: mov r10, r15
    r10 = v5647;

    // 0x140fd4e3f: xor r10, rsi
    r10 = t57;

    // 0x140fd4e42: imul r10, rsi
    r10 = t58;

    // 0x140fd4e46: mov rcx, r10
    rcx = v5658;

    // 0x140fd4e49: shr rcx, 0x3c
    rcx = t59;

    // 0x140fd4e4d: mov rax, r10
    rax = v5658;

    // 0x140fd4e50: shr rax, 0x20
    rax = t60;

    // 0x140fd4e54: shr rax, cl
    rax = t61;

    // 0x140fd4e5b: add r14, rdx
    r14 = v5619;

    // 0x140fd4e5e: xor rax, r10
    rax = t62;

    // 0x140fd4e61: imul rax, rsi
    rax = t63;

    // 0x140fd4e6f: mov r10, r15
    r10 = v5647;

    // 0x140fd4e72: xor r10, rsi
    r10 = t64;

    // 0x140fd4e75: imul r10, rsi
    r10 = t65;

    // 0x140fd4e79: mov rcx, r10
    rcx = v5721;

    // 0x140fd4e7c: shr rcx, 0x3c
    rcx = t66;

    // 0x140fd4e80: mov rdx, r10
    rdx = v5721;

    // 0x140fd4e83: shr rdx, 0x20
    rdx = t67;

    // 0x140fd4e87: shr rdx, cl
    rdx = t68;

    // 0x140fd4e8a: xor rdx, r10
    rdx = t69;

    // 0x140fd4e8d: imul rdx, rsi
    rdx = t70;

    // 0x140fd4e91: xor rdx, rax
    rdx = t71;

    // 0x140fd4e9e: mov r10, r15
    r10 = v5647;

    // 0x140fd4ea1: xor r10, rsi
    r10 = t72;

    // 0x140fd4ea4: imul r10, rsi
    r10 = t73;

    // 0x140fd4ea8: mov rcx, r10
    rcx = v5779;

    // 0x140fd4eab: shr rcx, 0x3c
    rcx = t74;

    // 0x140fd4eaf: mov r11, r10
    r11 = v5779;

    // 0x140fd4eb2: shr r11, 0x20
    r11 = t75;

    // 0x140fd4eb6: shr r11, cl
    r11 = t76;

    // 0x140fd4ec3: xor rcx, rdx
    rcx = t77;

    // 0x140fd4ec6: xor r11, r10
    r11 = t78;

    // 0x140fd4ec9: imul r11, rsi
    r11 = t79;

    // 0x140fd4ecd: xor r11, rax
    r11 = t80;

    // 0x140fd4eda: xor rdx, r11
    rdx = t81;

    // 0x140fd4edd: or rdx, rcx
    rdx = t82;

    // 0x140fd4eea: mov r10, r15
    r10 = v5647;

    // 0x140fd4eed: xor r10, rsi
    r10 = t83;

    // 0x140fd4ef0: imul r10, rsi
    r10 = t84;

    // 0x140fd4ef4: mov rcx, r10
    rcx = v5862;

    // 0x140fd4ef7: shr rcx, 0x3c
    rcx = t85;

    // 0x140fd4efb: mov r11, r10
    r11 = v5862;

    // 0x140fd4efe: shr r11, 0x20
    r11 = t86;

    // 0x140fd4f02: shr r11, cl
    r11 = t87;

    // 0x140fd4f05: xor r11, r10
    r11 = t88;

    // 0x140fd4f08: imul r11, rsi
    r11 = t89;

    // 0x140fd4f0c: xor r11, rax
    r11 = t90;

    // 0x140fd4f19: xor rcx, r11
    rcx = t91;

    // 0x140fd4f1c: mov rsi, r9
    rsi = v4852;

    // 0x140fd4f24: mov r10, rdi
    r10 = v5489;

    // 0x140fd4f31: sub r8, r14
    r8 = v5931;

    // 0x140fd4f41: or rcx, rdx
    rcx = t92;

    // 0x140fd4f44: sete dil
    rdi = t93;

    // 0x140fd4f48: mov r9, rdi
    r9 = v5972;

    // 0x140fd4f55: mov rdi, r15
    rdi = v5647;

    // 0x140fd4f58: xor rdi, rdx
    rdi = t94;

    // 0x140fd4f5b: imul rdi, rdx
    rdi = t95;

    // 0x140fd4f5f: mov rcx, rdi
    rcx = v5987;

    // 0x140fd4f62: shr rcx, 0x3c
    rcx = t96;

    // 0x140fd4f66: mov r15, rdi
    r15 = v5987;

    // 0x140fd4f69: shr r15, 0x20
    r15 = t97;

    // 0x140fd4f6d: shr r15, cl
    r15 = t98;

    // 0x140fd4f73: mov rsi, r9
    rsi = v6016;

    // 0x140fd4f7a: xor r15, rdi
    r15 = t99;

    // 0x140fd4f7d: imul r15, rdx
    r15 = t100;

    // 0x140fd4f81: xor r15, rax
    r15 = t101;

    // 0x140fd4f84: mov rax, r15
    rax = v6047;

    // 0x140fd4f87: sub rax, r14
    rax = v6054;

    // 0x140fd4f8a: sub rax, r8
    rax = v6056;

    // 0x140fd4f97: mov r9, qword ptr [rbp - 0x88]
    r9 = v3365;

    // 0x140fd4f9e: mov r12, r9
    r12 = v6074;

    // 0x140fd4fa8: mov rcx, r12
    rcx = v6085;

    // 0x140fd4faf: mov rbx, r12
    rbx = v6085;

    // 0x140fd4fc3: add rdi, rax
    rdi = t102;

    // 0x140fd4fd7: mov r12, r9
    r12 = v6074;

    // 0x140fd4fe1: mov rcx, r12
    rcx = v6146;

    // 0x140fd4fe8: mov rdx, r12
    rdx = v6146;

    // 0x140fd5013: mov r13, r9
    r13 = v6074;

    // 0x140fd501d: mov rcx, r13
    rcx = v6213;

    // 0x140fd5024: mov rbx, r13
    rbx = v6213;

    // 0x140fd5042: mov rax, r9
    rax = v6074;

    // 0x140fd504c: mov rcx, rax
    rcx = v6271;

    // 0x140fd5053: mov r13, rax
    r13 = v6271;

    // 0x140fd5088: mov rsi, qword ptr [rbp - 0x20]
    rsi = v3747;

    // 0x140fd5096: add r11, r14
    r11 = v5691;

    // 0x140fd50a3: sub rbx, r11
    rbx = v6368;

    // 0x140fd50cc: mov rax, r9
    rax = v6074;

    // 0x140fd50d6: mov rcx, rax
    rcx = v6424;

    // 0x140fd50dd: mov r12, rax
    r12 = v6424;

    // 0x140fd50f1: sub r12, r14
    r12 = v6464;

    // 0x140fd50f4: sub r12, r8
    r12 = v6471;

    // 0x140fd50f7: sub r12, rdi
    r12 = v6479;

    // 0x140fd50fa: sub r12, rbx
    r12 = v6487;

    // 0x140fd510a: add r11, qword ptr [rbp - 0x98]
    r11 = v3326;

    // 0x140fd5111: add r11, rbx
    r11 = v6513;

    // 0x140fd5125: add rcx, rax
    rcx = v6531;

    // 0x140fd512c: mov rdx, r10
    rdx = v5929;

    // 0x140fd5136: mov rcx, r9
    rcx = v6074;

    // 0x140fd5139: mov rdi, qword ptr [rbp - 0x80]
    rdi = v3339;

    // 0x140fd513d: sub rdi, r9
    rdi = t103;

    // 0x140fd5148: mov r10, r9
    r10 = v6589;

    // 0x140fd514b: mov r8, qword ptr [rbp - 0x18]
    r8 = v5583;

    // 0x140fd514f: or r10, r8
    r10 = v6596;

    // 0x140fd5152: mov rsi, r10
    rsi = v6600;

    // 0x140fd5155: imul rsi, rdi
    rsi = v6579;

    // 0x140fd5159: mov rax, rdi
    rax = v6579;

    // 0x140fd515c: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3391;

    // 0x140fd5160: sub rdi, rcx
    rdi = t104;

    // 0x140fd5163: mov rbx, rcx
    rbx = v6575;

    // 0x140fd5166: sub rdi, rsi
    rdi = t105;

    // 0x140fd5169: mov rcx, qword ptr [rbp - 0x38]
    rcx = v5941;

    // 0x140fd5171: add rdi, rsi
    rdi = v6609;

    // 0x140fd5174: sub rax, rdi
    rax = t106;

    // 0x140fd5177: mov r14, qword ptr [rbp - 0x30]
    r14 = v6016;

    // 0x140fd517f: lea rsi, [rdi + rbx]
    rsi = t107;

    // 0x140fd5183: add rsi, rax
    rsi = v6663;

    // 0x140fd5186: add rax, rdi
    rax = v6641;

    // 0x140fd5189: mov rdi, r13
    rdi = v6406;

    // 0x140fd5193: mov r12, qword ptr [rbp - 0x10]
    r12 = v6378;

    // 0x140fd5197: or rdi, r12
    rdi = v6694;

    // 0x140fd519e: neg rax
    rax = t108;

    // 0x140fd51a5: add rax, rsi
    rax = v6665;

    // 0x140fd51b9: mov rax, qword ptr [rbp - 0xc0]
    rax = v3352;

    // 0x140fd51c0: sub rax, rsi
    rax = t109;

    // 0x140fd51cd: add rdi, rax
    rdi = t110;

    // 0x140fd51dd: mov rsi, rcx
    rsi = v6635;

    // 0x140fd51e0: or rsi, r12
    rsi = v6694;

    // 0x140fd51e3: or r9, rsi
    r9 = v6589;

    // 0x140fd51e6: or r9, r13
    r9 = v6793;

    // 0x140fd51e9: or r8, r14
    r8 = v6657;

    // 0x140fd51ec: or r9, r8
    r9 = v6800;

    // 0x140fd51ef: imul rdi, r9
    rdi = v6766;

    // 0x140fd51f3: add rbx, rdi
    rbx = t111;

    // 0x140fd51ff: mov r12, rdi
    r12 = v6833;

    // 0x140fd5202: or r12, r14
    r12 = v6835;

    // 0x140fd5205: add r14, rdi
    r14 = v6835;

    // 0x140fd5208: mov rcx, r14
    rcx = v6846;

    // 0x140fd520e: mov rax, qword ptr [rbp - 0xc8]
    rax = v3430;

    // 0x140fd5215: lea rdx, [rcx + rax]
    rdx = v6864;

    // 0x140fd5219: shr rax, 0x25
    rax = t112;

    // 0x140fd521d: mov r11, rax
    r11 = v6868;

    // 0x140fd522a: mov rax, qword ptr [rbp - 0xb8]
    rax = v3711;

    // 0x140fd5231: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3906;

    // 0x140fd5238: mov r13, qword ptr [rbp - 0x58]
    r13 = v5116;

    // 0x140fd524a: mov rax, rcx
    rax = v6856;

    // 0x140fd5250: and rdx, rdi
    rdx = t113;

    // 0x140fd5256: adc r12d, r11d
    r12 = t114;

    // 0x140fd525c: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2673;

    // 0x140fd5263: mov rax, qword ptr [rbp - 0x20]
    rax = v6543;

    // 0x140fd526a: mov rax, qword ptr [rbp - 0x80]
    rax = v6726;

    // 0x140fd5276: sbb r12d, 0
    r12 = t114;

    // 0x140fd527a: shl r12, 0x25
    r12 = t115;

    // 0x140fd527e: or r12, rdx
    r12 = t116;

    // 0x140fd528f: imul rcx, r12
    rcx = t117;

    // 0x140fd5293: mov rdx, r12
    rdx = v7008;

    // 0x140fd5296: mov r14, qword ptr [rbp - 0x90]
    r14 = v3283;

    // 0x140fd52b3: add rbx, rcx
    rbx = v7019;

    // 0x140fd52b6: imul r12, rdi
    r12 = t118;

    // 0x140fd52ba: add r12, qword ptr [rbp - 0x88]
    r12 = t119;

    // 0x140fd52c5: add rdx, r12
    rdx = v7051;

    // 0x140fd52c8: mov r12, qword ptr [rbp - 0x48]
    r12 = v5508;

    // 0x140fd52cc: or rsi, r12
    rsi = v7071;

    // 0x140fd52cf: mov r13, qword ptr [rbp - 0xa0]
    r13 = v6406;

    // 0x140fd52d6: or rsi, r13
    rsi = v7080;

    // 0x140fd52d9: or rsi, r8
    rsi = v6807;

    // 0x140fd52e0: add rsi, rbx
    rsi = v7039;

    // 0x140fd52f1: mov rdi, qword ptr [rbp - 0x78]
    rdi = v2796;

    // 0x140fd52f8: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v3404;

    // 0x140fd52ff: sub rdx, rax
    rdx = t120;

    // 0x140fd530c: add rcx, rdx
    rcx = t121;

    // 0x140fd531c: imul rcx, r9
    rcx = v7142;

    // 0x140fd5320: add rdx, rcx
    rdx = t122;

    // 0x140fd532a: mov rax, qword ptr [rbp - 0x28]
    rax = v3039;

    // 0x140fd532e: mov rsi, qword ptr [rbp - 0x60]
    rsi = v4410;

    // 0x140fd5335: imul r10, rax
    r10 = v7187;

    // 0x140fd5339: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4833;

    // 0x140fd533d: sub rcx, r10
    rcx = t123;

    // 0x140fd5340: mov rbx, qword ptr [rbp - 0x38]
    rbx = v5941;

    // 0x140fd5348: add rcx, r10
    rcx = v7195;

    // 0x140fd5351: mov rdx, qword ptr [rbp - 0x68]
    rdx = v5077;

    // 0x140fd5358: mov r8, qword ptr [rbp - 0x30]
    r8 = v6016;

    // 0x140fd5360: add rsi, rax
    rsi = v7251;

    // 0x140fd5363: sub rdx, rax
    rdx = v7241;

    // 0x140fd536b: add rdx, rsi
    rdx = v7255;

    // 0x140fd5382: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3456;

    // 0x140fd5389: sub rdx, rax
    rdx = t124;

    // 0x140fd5396: add rcx, rdx
    rcx = t125;

    // 0x140fd5399: imul rcx, r9
    rcx = v7315;

    // 0x140fd53aa: add rdx, rcx
    rdx = t126;

    // 0x140fd53be: mov rdi, qword ptr [rbp - 0x98]
    rdi = v3326;

    // 0x140fd53d0: add r15, rdi
    r15 = t127;

    // 0x140fd53d3: sub r15, rax
    r15 = v7380;

    // 0x140fd53e0: add rcx, r15
    rcx = t128;

    // 0x140fd53ed: add rdx, rax
    rdx = v7406;

    // 0x140fd53f4: add rdx, rcx
    rdx = v7408;

    // 0x140fd542a: add rax, rdx
    rax = v7466;

    // 0x140fd5431: sub rdx, rax
    rdx = v7462;

    // 0x140fd543e: add rsi, rdx
    rsi = v7488;

    // 0x140fd5446: sub rdx, rsi
    rdx = v7480;

    // 0x140fd5453: add rdi, rdx
    rdi = v7510;

    // 0x140fd545a: sub rdx, rdi
    rdx = v7502;

    // 0x140fd5467: add rcx, rdx
    rcx = v7532;

    // 0x140fd546e: sub rdx, rcx
    rdx = v7524;

    // 0x140fd547b: add r8, rdx
    r8 = v7554;

    // 0x140fd5483: sub rdx, r8
    rdx = v7546;

    // 0x140fd5490: add r9, rdx
    r9 = v7576;

    // 0x140fd5497: add rax, qword ptr [rbp - 0xe0]
    rax = v3307;

    // 0x140fd549e: add rax, rsi
    rax = v7590;

    // 0x140fd54a1: add rax, rdi
    rax = v7598;

    // 0x140fd54a4: add rax, rcx
    rax = v7606;

    // 0x140fd54a7: add rax, r8
    rax = v7614;

    // 0x140fd54aa: add rax, r9
    rax = v7622;

    // 0x140fd54be: mov r12, r11
    r12 = v6954;

    // 0x140fd54c8: pop rbp
    rbp = v2057;

    // 0x1410d9afa: mov rbp, rsp
    rbp = v7671;

    // 0x1410d9b04: mov r13, r12
    r13 = v7656;

    // 0x1410d9b0b: mov r12, qword ptr [r12 + 0xa8]
    r12 = v2315;

    // 0x1410d9b13: mov r14, qword ptr [r13 + 0x1a0]
    r14 = v7441;

    // 0x1410d9b3e: mov rdi, qword ptr [r13 + 0xf0]
    rdi = v7275;

    // 0x1410d9b7d: or rcx, rsi
    rcx = v7736;

    // 0x1410d9b8a: mov rdx, rsi
    rdx = v7826;

    // 0x1410d9be8: mov rdi, rax
    rdi = v7928;

    // 0x1410d9beb: mov rdx, rax
    rdx = v7928;

    // 0x1410d9bee: xor rdi, r8
    rdi = v7930;

    // 0x1410d9bf5: mov rcx, rdi
    rcx = v7943;

    // 0x1410d9bfc: mov rax, rdi
    rax = v7943;

    // 0x1410d9c13: mov r10, rdx
    r10 = v7934;

    // 0x1410d9c16: xor r10, r9
    r10 = v7979;

    // 0x1410d9c1d: mov rcx, r10
    rcx = v7990;

    // 0x1410d9c24: mov rdi, r10
    rdi = v7990;

    // 0x1410d9c8e: mov r11, rdx
    r11 = v7934;

    // 0x1410d9c91: xor r11, rax
    r11 = v8118;

    // 0x1410d9c98: mov rcx, r11
    rcx = v8140;

    // 0x1410d9c9f: mov rbx, r11
    rbx = v8140;

    // 0x1410d9cce: or rcx, r10
    rcx = v8098;

    // 0x1410d9cde: mov r11, rdx
    r11 = v7934;

    // 0x1410d9ce1: xor r11, r10
    r11 = v8232;

    // 0x1410d9ce8: mov rcx, r11
    rcx = v8243;

    // 0x1410d9cef: mov rbx, r11
    rbx = v8243;

    // 0x1410d9d2c: imul r15, rcx
    r15 = v8074;

    // 0x1410d9d42: mov r11, rax
    r11 = v8363;

    // 0x1410d9d48: mov r8, rsi
    r8 = v7826;

    // 0x1410d9d51: mov rcx, qword ptr [r13 + 0xc0]
    rcx = v2390;

    // 0x1410d9d5f: mov rax, r12
    rax = v7706;

    // 0x1410d9d72: mov r10, rcx
    r10 = v8408;

    // 0x1410d9d7b: mov r9, r8
    r9 = v8385;

    // 0x1410d9d7e: imul r9, r11
    r9 = v8443;

    // 0x1410d9d82: mov r12, r11
    r12 = v8365;

    // 0x1410d9d9e: mov rbx, qword ptr [rbp - 0x40]
    rbx = v7779;

    // 0x1410d9da2: imul r11, rbx
    r11 = v8461;

    // 0x1410d9dac: mov rdx, qword ptr [rbp - 8]
    rdx = v7736;

    // 0x1410d9db4: add r15, r8
    r15 = v8507;

    // 0x1410d9dc8: mov r15, qword ptr [rbp - 0x18]
    r15 = v8045;

    // 0x1410d9dcc: mov r10, r15
    r10 = v8549;

    // 0x1410d9ddf: mov r13, qword ptr [rbp - 0x68]
    r13 = v8324;

    // 0x1410d9de3: imul r10, r13
    r10 = v8563;

    // 0x1410d9dea: mov r8, rsi
    r8 = v7826;

    // 0x1410d9df0: mov r11, r10
    r11 = v8577;

    // 0x1410d9e09: mov r9, r8
    r9 = v8597;

    // 0x1410d9e0c: imul r9, r12
    r9 = v8630;

    // 0x1410d9e30: imul r10, rbx
    r10 = v8646;

    // 0x1410d9e3e: add r11, r8
    r11 = v8701;

    // 0x1410d9e65: imul r15, r13
    r15 = v8751;

    // 0x1410d9e72: mov rcx, rsi
    rcx = v8779;

    // 0x1410d9e75: imul rcx, r12
    rcx = v8787;

    // 0x1410d9e79: mov r11, r12
    r11 = v8449;

    // 0x1410d9ea5: imul r9, rbx
    r9 = v8822;

    // 0x1410d9eb3: add r15, rsi
    r15 = v8866;

    // 0x1410d9ef8: imul r8, rbx
    r8 = v8925;

    // 0x1410d9efc: mov r15, rbx
    r15 = v8493;

    // 0x1410d9f10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7934;

    // 0x1410d9f14: xor rdx, rsi
    rdx = v8976;

    // 0x1410d9f1b: mov rcx, rdx
    rcx = v8987;

    // 0x1410d9f22: mov rax, rdx
    rax = v8987;

    // 0x1410d9f3d: mov r12, qword ptr [rbp - 0x50]
    r12 = v7656;

    // 0x1410d9f41: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1410d9f50: mov r8, rdx
    r8 = v9047;

    // 0x1410d9f53: xor r8, rdi
    r8 = t129;

    // 0x1410d9f56: imul r8, rdi
    r8 = t130;

    // 0x1410d9f5a: mov rcx, r8
    rcx = v9060;

    // 0x1410d9f5d: shr rcx, 0x3c
    rcx = t131;

    // 0x1410d9f61: mov rsi, r8
    rsi = v9060;

    // 0x1410d9f64: shr rsi, 0x20
    rsi = t132;

    // 0x1410d9f68: shr rsi, cl
    rsi = t133;

    // 0x1410d9f6b: xor rsi, r8
    rsi = t134;

    // 0x1410d9f78: mov r10, rdx
    r10 = v9047;

    // 0x1410d9f7b: xor r10, r9
    r10 = t135;

    // 0x1410d9f7e: imul r10, r9
    r10 = t136;

    // 0x1410d9f82: mov rcx, r10
    rcx = v9107;

    // 0x1410d9f85: shr rcx, 0x3c
    rcx = t137;

    // 0x1410d9f89: mov r8, r10
    r8 = v9107;

    // 0x1410d9f8c: shr r8, 0x20
    r8 = t138;

    // 0x1410d9f90: shr r8, cl
    r8 = t139;

    // 0x1410d9f93: imul rsi, rdi
    rsi = t140;

    // 0x1410d9f97: xor r8, r10
    r8 = t141;

    // 0x1410d9f9a: imul r8, r9
    r8 = t142;

    // 0x1410d9f9e: xor r8, rsi
    r8 = t143;

    // 0x1410d9fab: mov r9, rdx
    r9 = v9047;

    // 0x1410d9fae: xor r9, rdi
    r9 = t144;

    // 0x1410d9fb1: imul r9, rdi
    r9 = t145;

    // 0x1410d9fb5: mov rcx, r9
    rcx = v9169;

    // 0x1410d9fb8: shr rcx, 0x3c
    rcx = t146;

    // 0x1410d9fbc: mov r10, r9
    r10 = v9169;

    // 0x1410d9fbf: shr r10, 0x20
    r10 = t147;

    // 0x1410d9fc3: shr r10, cl
    r10 = t148;

    // 0x1410d9fd0: xor rcx, r8
    rcx = t149;

    // 0x1410d9fd3: xor r10, r9
    r10 = t150;

    // 0x1410d9fd6: imul r10, rdi
    r10 = t151;

    // 0x1410d9fda: xor r10, rsi
    r10 = t152;

    // 0x1410d9fe7: xor r9, r10
    r9 = t153;

    // 0x1410d9fea: or r9, rcx
    r9 = t154;

    // 0x1410d9ff7: mov r8, rdx
    r8 = v9047;

    // 0x1410d9ffa: xor r8, rdi
    r8 = t155;

    // 0x1410d9ffd: imul r8, rdi
    r8 = t156;

    // 0x1410da001: mov rcx, r8
    rcx = v9252;

    // 0x1410da004: shr rcx, 0x3c
    rcx = t157;

    // 0x1410da008: mov r10, r8
    r10 = v9252;

    // 0x1410da00b: shr r10, 0x20
    r10 = t158;

    // 0x1410da00f: shr r10, cl
    r10 = t159;

    // 0x1410da012: xor r10, r8
    r10 = t160;

    // 0x1410da015: imul r10, rdi
    r10 = t161;

    // 0x1410da019: xor r10, rsi
    r10 = t162;

    // 0x1410da026: xor rcx, r10
    rcx = t163;

    // 0x1410da036: imul r8, r13
    r8 = v9310;

    // 0x1410da03a: mov r13, r11
    r13 = v8793;

    // 0x1410da043: mov r11, r14
    r11 = v7708;

    // 0x1410da061: imul rdi, rax
    rdi = v9348;

    // 0x1410da067: or rcx, r9
    rcx = t164;

    // 0x1410da06a: sete al
    rax = t165;

    // 0x1410da077: xor rdx, r9
    rdx = t166;

    // 0x1410da07a: imul rdx, r9
    rdx = t167;

    // 0x1410da07e: mov rcx, rdx
    rcx = v9398;

    // 0x1410da081: shr rcx, 0x3c
    rcx = t168;

    // 0x1410da085: mov r10, rdx
    r10 = v9398;

    // 0x1410da088: shr r10, 0x20
    r10 = t169;

    // 0x1410da08c: shr r10, cl
    r10 = t170;

    // 0x1410da08f: and eax, r13d
    rax = t171;

    // 0x1410da096: xor r10, rdx
    r10 = t172;

    // 0x1410da099: imul r10, r9
    r10 = t173;

    // 0x1410da09d: xor r10, rsi
    r10 = t174;

    // 0x1410da0a3: sub r10, rdi
    r10 = t175;

    // 0x1410da0b0: add r14, r10
    r14 = t176;

    // 0x1410da0b3: imul r14, rax
    r14 = t177;

    // 0x1410da0b7: mov rax, qword ptr [r12 + 0x48]
    rax = v7100;

    // 0x1410da0cd: imul r8, rax
    r8 = t178;

    // 0x1410da0db: mov rsi, r8
    rsi = v9509;

    // 0x1410da0de: xor rsi, rax
    rsi = t179;

    // 0x1410da0e1: imul rsi, rax
    rsi = t180;

    // 0x1410da0e5: mov rcx, rsi
    rcx = v9524;

    // 0x1410da0e8: shr rcx, 0x3c
    rcx = t181;

    // 0x1410da0ec: mov rdx, rsi
    rdx = v9524;

    // 0x1410da0ef: shr rdx, 0x20
    rdx = t182;

    // 0x1410da0f3: shr rdx, cl
    rdx = t183;

    // 0x1410da0f6: add r14, rdi
    r14 = t184;

    // 0x1410da0f9: xor rdx, rsi
    rdx = t185;

    // 0x1410da0fc: imul rdx, rax
    rdx = t186;

    // 0x1410da10a: mov rsi, r8
    rsi = v9509;

    // 0x1410da10d: xor rsi, rax
    rsi = t187;

    // 0x1410da110: imul rsi, rax
    rsi = t188;

    // 0x1410da114: mov rcx, rsi
    rcx = v9583;

    // 0x1410da117: shr rcx, 0x3c
    rcx = t189;

    // 0x1410da11b: mov r13, rsi
    r13 = v9583;

    // 0x1410da11e: shr r13, 0x20
    r13 = t190;

    // 0x1410da122: shr r13, cl
    r13 = t191;

    // 0x1410da125: xor r13, rsi
    r13 = t192;

    // 0x1410da128: imul r13, rax
    r13 = t193;

    // 0x1410da12c: mov rbx, r15
    rbx = v8955;

    // 0x1410da13e: sub rcx, r14
    rcx = t194;

    // 0x1410da148: imul rcx, rax
    rcx = v9636;

    // 0x1410da14c: mov r11, rcx
    r11 = v9657;

    // 0x1410da14f: xor rdx, r13
    rdx = t195;

    // 0x1410da15e: xor rax, rdx
    rax = t196;

    // 0x1410da161: setne cl
    rcx = t197;

    // 0x1410da175: mov rsi, r8
    rsi = v9509;

    // 0x1410da178: xor rsi, rdx
    rsi = t198;

    // 0x1410da17b: imul rsi, rdx
    rsi = t199;

    // 0x1410da17f: mov rcx, rsi
    rcx = v9710;

    // 0x1410da182: shr rcx, 0x3c
    rcx = t200;

    // 0x1410da186: mov rdi, rsi
    rdi = v9710;

    // 0x1410da189: shr rdi, 0x20
    rdi = t201;

    // 0x1410da18d: shr rdi, cl
    rdi = t202;

    // 0x1410da190: xor rdi, rsi
    rdi = t203;

    // 0x1410da193: imul rdi, rdx
    rdi = t204;

    // 0x1410da197: xor rdi, r13
    rdi = t205;

    // 0x1410da1a6: xor rdx, rdi
    rdx = t206;

    // 0x1410da1a9: setne cl
    rcx = t207;

    // 0x1410da1bd: mov rdi, r8
    rdi = v9509;

    // 0x1410da1c0: xor rdi, rsi
    rdi = t208;

    // 0x1410da1c3: imul rdi, rsi
    rdi = t209;

    // 0x1410da1c7: mov rcx, rdi
    rcx = v9797;

    // 0x1410da1ca: shr rcx, 0x3c
    rcx = t210;

    // 0x1410da1ce: mov r9, rdi
    r9 = v9797;

    // 0x1410da1d1: shr r9, 0x20
    r9 = t211;

    // 0x1410da1d5: shr r9, cl
    r9 = t212;

    // 0x1410da1d8: xor r9, rdi
    r9 = t213;

    // 0x1410da1db: imul r9, rsi
    r9 = t214;

    // 0x1410da1df: xor r9, r13
    r9 = t215;

    // 0x1410da1ee: xor rcx, r9
    rcx = t216;

    // 0x1410da1f1: setne sil
    rsi = t217;

    // 0x1410da1f9: or rdx, rax
    rdx = t218;

    // 0x1410da1fe: or rdx, rcx
    rdx = t219;

    // 0x1410da201: sete al
    rax = t220;

    // 0x1410da204: mov r9, rax
    r9 = v9894;

    // 0x1410da211: xor r8, rax
    r8 = t221;

    // 0x1410da214: imul r8, rax
    r8 = t222;

    // 0x1410da218: mov rcx, r8
    rcx = v9907;

    // 0x1410da21b: shr rcx, 0x3c
    rcx = t223;

    // 0x1410da21f: mov rsi, r8
    rsi = v9907;

    // 0x1410da222: shr rsi, 0x20
    rsi = t224;

    // 0x1410da226: shr rsi, cl
    rsi = t225;

    // 0x1410da229: mov rcx, r12
    rcx = v9045;

    // 0x1410da22c: mov rdx, qword ptr [r12]
    rdx = v6956;

    // 0x1410da234: mov r15, qword ptr [r12 + 8]
    r15 = v6969;

    // 0x1410da239: mov r12, qword ptr [r12 + 0x30]
    r12 = v6825;

    // 0x1410da23e: mov r10, qword ptr [rcx + 0x88]
    r10 = v2058;

    // 0x1410da245: mov rdx, qword ptr [rcx + 0xe8]
    rdx = v7164;

    // 0x1410da253: mov rdx, qword ptr [rcx + 0xf8]
    rdx = v2053;

    // 0x1410da261: mov rdx, qword ptr [rcx + 0x100]
    rdx = v2055;

    // 0x1410da26f: mov rdx, qword ptr [rcx + 0x120]
    rdx = v2057;

    // 0x1410da27d: mov rdx, qword ptr [rcx + 0x150]
    rdx = v2403;

    // 0x1410da28b: mov rdx, qword ptr [rcx + 0x158]
    rdx = v2059;

    // 0x1410da299: mov rdx, qword ptr [rcx + 0x170]
    rdx = v7337;

    // 0x1410da2a7: mov rdx, qword ptr [rcx + 0x198]
    rdx = v7420;

    // 0x1410da2b5: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7879;

    // 0x1410da2bc: mov rdx, qword ptr [rbp - 0x28]
    rdx = v7854;

    // 0x1410da2c0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7909;

    // 0x1410da2c8: and r9d, ebx
    r9 = t226;

    // 0x1410da2cf: mov rdx, rsi
    rdx = v9929;

    // 0x1410da2d2: xor rdx, r8
    rdx = t227;

    // 0x1410da2d5: imul rdx, rax
    rdx = t228;

    // 0x1410da2d9: xor rdx, r13
    rdx = t229;

    // 0x1410da2e0: sub rdx, r14
    rdx = t230;

    // 0x1410da2e3: mov rbx, r11
    rbx = v9661;

    // 0x1410da2ea: sub rdx, r11
    rdx = t231;

    // 0x1410da2f7: mov r8, r10
    r8 = v9955;

    // 0x1410da2fa: xor r8, rsi
    r8 = t232;

    // 0x1410da2fd: imul r8, rsi
    r8 = t233;

    // 0x1410da301: mov rcx, r8
    rcx = v10168;

    // 0x1410da304: shr rcx, 0x3c
    rcx = t234;

    // 0x1410da308: mov rax, r8
    rax = v10168;

    // 0x1410da30b: shr rax, 0x20
    rax = t235;

    // 0x1410da30f: shr rax, cl
    rax = t236;

    // 0x1410da31c: add r13, rdx
    r13 = t237;

    // 0x1410da31f: xor rax, r8
    rax = t238;

    // 0x1410da322: imul rax, rsi
    rax = t239;

    // 0x1410da330: mov r8, r10
    r8 = v9955;

    // 0x1410da333: xor r8, rsi
    r8 = t240;

    // 0x1410da336: imul r8, rsi
    r8 = t241;

    // 0x1410da33a: mov rcx, r8
    rcx = v10229;

    // 0x1410da33d: shr rcx, 0x3c
    rcx = t242;

    // 0x1410da341: mov rdx, r8
    rdx = v10229;

    // 0x1410da344: shr rdx, 0x20
    rdx = t243;

    // 0x1410da348: shr rdx, cl
    rdx = t244;

    // 0x1410da34b: xor rdx, r8
    rdx = t245;

    // 0x1410da34e: imul rdx, rsi
    rdx = t246;

    // 0x1410da352: xor rax, rdx
    rax = t247;

    // 0x1410da35f: mov rdi, r10
    rdi = v9955;

    // 0x1410da362: xor rdi, rsi
    rdi = t248;

    // 0x1410da365: imul rdi, rsi
    rdi = t249;

    // 0x1410da369: mov rcx, rdi
    rcx = v10287;

    // 0x1410da36c: shr rcx, 0x3c
    rcx = t250;

    // 0x1410da370: mov r8, rdi
    r8 = v10287;

    // 0x1410da373: shr r8, 0x20
    r8 = t251;

    // 0x1410da377: shr r8, cl
    r8 = t252;

    // 0x1410da384: xor rcx, rax
    rcx = t253;

    // 0x1410da387: xor r8, rdi
    r8 = t254;

    // 0x1410da38a: imul r8, rsi
    r8 = t255;

    // 0x1410da38e: xor r8, rdx
    r8 = t256;

    // 0x1410da39b: xor rdi, r8
    rdi = t257;

    // 0x1410da39e: or rdi, rcx
    rdi = t258;

    // 0x1410da3ab: mov rsi, r10
    rsi = v9955;

    // 0x1410da3ae: xor rsi, rax
    rsi = t259;

    // 0x1410da3b1: imul rsi, rax
    rsi = t260;

    // 0x1410da3b5: mov rcx, rsi
    rcx = v10370;

    // 0x1410da3b8: shr rcx, 0x3c
    rcx = t261;

    // 0x1410da3bc: mov r8, rsi
    r8 = v10370;

    // 0x1410da3bf: shr r8, 0x20
    r8 = t262;

    // 0x1410da3c3: shr r8, cl
    r8 = t263;

    // 0x1410da3c6: xor r8, rsi
    r8 = t264;

    // 0x1410da3c9: imul r8, rax
    r8 = t265;

    // 0x1410da3cd: xor r8, rdx
    r8 = t266;

    // 0x1410da3da: xor rcx, r8
    rcx = t267;

    // 0x1410da3dd: imul r13, r9
    r13 = t268;

    // 0x1410da3e1: mov r11, qword ptr [rbp - 8]
    r11 = v7736;

    // 0x1410da3ec: lea rax, [rbx + r13]
    rax = t269;

    // 0x1410da3f0: add rax, r14
    rax = t270;

    // 0x1410da3fd: sub rsi, rax
    rsi = t271;

    // 0x1410da40f: or rcx, rdi
    rcx = t272;

    // 0x1410da412: sete r8b
    r8 = t273;

    // 0x1410da416: mov rdi, r8
    rdi = v10492;

    // 0x1410da423: mov r9, r10
    r9 = v9955;

    // 0x1410da426: xor r9, rbx
    r9 = t274;

    // 0x1410da429: imul r9, rbx
    r9 = t275;

    // 0x1410da42d: mov rcx, r9
    rcx = v10507;

    // 0x1410da430: shr rcx, 0x3c
    rcx = t276;

    // 0x1410da434: mov r8, r9
    r8 = v10507;

    // 0x1410da437: shr r8, 0x20
    r8 = t277;

    // 0x1410da43b: shr r8, cl
    r8 = t278;

    // 0x1410da441: xor r8, r9
    r8 = t279;

    // 0x1410da444: imul r8, rbx
    r8 = t280;

    // 0x1410da448: xor r8, rdx
    r8 = t281;

    // 0x1410da452: sub r8, r14
    r8 = t282;

    // 0x1410da455: sub r8, qword ptr [rbp - 0x30]
    r8 = t283;

    // 0x1410da459: sub r8, r13
    r8 = t284;

    // 0x1410da45c: sub r8, rsi
    r8 = v10588;

    // 0x1410da469: add rdx, r8
    rdx = t285;

    // 0x1410da46c: add rax, qword ptr [rbp - 0x80]
    rax = t286;

    // 0x1410da470: add rax, rsi
    rax = v10614;

    // 0x1410da47d: add rcx, rax
    rcx = t287;

    // 0x1410da484: mov r11, rdi
    r11 = v10536;

    // 0x1410da487: add rcx, rdx
    rcx = v10632;

    // 0x1410da48a: mov r8, rcx
    r8 = v10646;

    // 0x1410da49b: mov rcx, r10
    rcx = v9955;

    // 0x1410da49e: and rcx, rdx
    rcx = t288;

    // 0x1410da4a1: add rcx, rcx
    rcx = t289;

    // 0x1410da4a4: lea rax, [r10 + rdx]
    rax = t290;

    // 0x1410da4a8: mov rsi, rax
    rsi = v10686;

    // 0x1410da4ab: sub rax, rcx
    rax = t291;

    // 0x1410da4b8: and rsi, rcx
    rsi = t292;

    // 0x1410da4bb: and rax, rcx
    rax = t293;

    // 0x1410da4be: mov rcx, r10
    rcx = v9955;

    // 0x1410da4c1: shr rcx, 0x25
    rcx = t294;

    // 0x1410da4c5: shr r10, 0x24
    r10 = t295;

    // 0x1410da4c9: and r10d, 0x70b2cea
    r10 = t296;

    // 0x1410da4d5: seta dil
    rdi = t297;

    // 0x1410da4d9: or edi, r10d
    rdi = t298;

    // 0x1410da4e9: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8521;

    // 0x1410da502: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v8713;

    // 0x1410da511: adc ecx, 0
    rcx = t299;

    // 0x1410da51e: mov rsi, qword ptr [rbp - 0x38]
    rsi = v8957;

    // 0x1410da522: mov r10, qword ptr [rbp - 0x18]
    r10 = v8878;

    // 0x1410da52a: sub ecx, edi
    rcx = t300;

    // 0x1410da52c: add ecx, 0x7859675
    rcx = t301;

    // 0x1410da532: shl rcx, 0x25
    rcx = t302;

    // 0x1410da536: or rcx, rax
    rcx = t303;

    // 0x1410da543: imul rax, r15
    rax = t304;

    // 0x1410da547: sub rax, rcx
    rax = t305;

    // 0x1410da54a: mov rdi, qword ptr [rbp - 0x68]
    rdi = v8324;

    // 0x1410da54e: imul rax, rdi
    rax = v10869;

    // 0x1410da552: add rax, rcx
    rax = t306;

    // 0x1410da555: mov rsi, qword ptr [rbp - 0x58]
    rsi = v9428;

    // 0x1410da559: or rsi, qword ptr [rbp - 0xb8]
    rsi = t307;

    // 0x1410da560: sub r15, rax
    r15 = t308;

    // 0x1410da563: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7708;

    // 0x1410da56d: mov rdx, r9
    rdx = v10775;

    // 0x1410da573: mov rcx, rsi
    rcx = v10893;

    // 0x1410da576: mov r9, rsi
    r9 = v10893;

    // 0x1410da579: imul rcx, r15
    rcx = t309;

    // 0x1410da58b: sub rdx, rax
    rdx = t310;

    // 0x1410da58e: sub rdx, rcx
    rdx = t311;

    // 0x1410da591: mov r14, qword ptr [rbp - 0x78]
    r14 = v9644;

    // 0x1410da595: imul rdx, r14
    rdx = v10956;

    // 0x1410da599: sub rsi, rax
    rsi = t310;

    // 0x1410da59c: sub rsi, rcx
    rsi = t312;

    // 0x1410da59f: add rcx, rdx
    rcx = t313;

    // 0x1410da5a2: sub rsi, rdx
    rsi = t314;

    // 0x1410da5a5: add rax, rcx
    rax = t315;

    // 0x1410da5a8: sub r15, rcx
    r15 = t316;

    // 0x1410da5ab: mov rcx, qword ptr [rbp - 0x20]
    rcx = v10079;

    // 0x1410da5af: imul rsi, rcx
    rsi = t317;

    // 0x1410da5b3: add rax, rsi
    rax = t318;

    // 0x1410da5b6: sub r15, rsi
    r15 = t319;

    // 0x1410da5b9: mov rdx, r11
    rdx = v10644;

    // 0x1410da5bc: mov r13, r11
    r13 = v10644;

    // 0x1410da5c6: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10461;

    // 0x1410da5ca: or rdx, rbx
    rdx = v11055;

    // 0x1410da5d1: mov r10, rdx
    r10 = v11057;

    // 0x1410da5d4: add r15, rax
    r15 = v11024;

    // 0x1410da5d7: mov rax, qword ptr [rbp - 0x50]
    rax = v7656;

    // 0x1410da5e2: mov r15, rax
    r15 = v11078;

    // 0x1410da5e5: mov rax, qword ptr [rbp - 8]
    rax = v10792;

    // 0x1410da5e9: sub r12, rax
    r12 = v9953;

    // 0x1410da5ec: mov r8, r9
    r8 = v10936;

    // 0x1410da5f3: mov rdx, r9
    rdx = v10936;

    // 0x1410da5f6: or rdx, rdi
    rdx = t320;

    // 0x1410da5fd: imul rdx, r12
    rdx = t321;

    // 0x1410da601: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v10009;

    // 0x1410da608: sub rdi, rax
    rdi = v11151;

    // 0x1410da60b: sub rdi, rdx
    rdi = t322;

    // 0x1410da60e: sub r12, rdx
    r12 = t323;

    // 0x1410da611: lea rsi, [rdx + rax]
    rsi = v11147;

    // 0x1410da615: mov rax, rcx
    rax = v11018;

    // 0x1410da618: or rax, r14
    rax = t324;

    // 0x1410da61b: imul rdi, rax
    rdi = t325;

    // 0x1410da61f: mov r14, rax
    r14 = v11181;

    // 0x1410da626: add rsi, rdi
    rsi = t326;

    // 0x1410da629: sub r12, rdi
    r12 = t327;

    // 0x1410da630: mov rdx, r10
    rdx = v11068;

    // 0x1410da637: add r12, rsi
    r12 = v11205;

    // 0x1410da63e: mov rax, qword ptr [rbp - 0x130]
    rax = v8203;

    // 0x1410da645: or rax, qword ptr [rbp - 0x138]
    rax = v8105;

    // 0x1410da64c: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8307;

    // 0x1410da653: or rcx, rax
    rcx = v11259;

    // 0x1410da664: mov rax, qword ptr [rbp - 0xd8]
    rax = v9494;

    // 0x1410da66b: imul r9, rax
    r9 = t328;

    // 0x1410da66f: or rcx, r8
    rcx = v11114;

    // 0x1410da672: mov r10, rcx
    r10 = v11285;

    // 0x1410da675: mov r8, rcx
    r8 = v11285;

    // 0x1410da678: imul r10, rax
    r10 = t329;

    // 0x1410da686: mov rsi, r10
    rsi = v11296;

    // 0x1410da689: imul rsi, r11
    rsi = t330;

    // 0x1410da68d: add rsi, r9
    rsi = t331;

    // 0x1410da690: imul r10, rdi
    r10 = t332;

    // 0x1410da69e: imul rdi, rax
    rdi = t333;

    // 0x1410da6a2: imul rax, r11
    rax = t334;

    // 0x1410da6a6: add rdi, r10
    rdi = t335;

    // 0x1410da6a9: add rax, r10
    rax = t336;

    // 0x1410da6ac: imul rdi, r14
    rdi = t337;

    // 0x1410da6b0: add rsi, rdi
    rsi = t338;

    // 0x1410da6b3: sub rax, rdi
    rax = t339;

    // 0x1410da6ba: add rax, rsi
    rax = v11350;

    // 0x1410da6c1: mov rcx, qword ptr [rbp - 0x10]
    rcx = v9860;

    // 0x1410da6c5: or rcx, qword ptr [rbp - 0xd0]
    rcx = t340;

    // 0x1410da6cc: mov rax, qword ptr [rbp - 0x70]
    rax = v7804;

    // 0x1410da6d0: or rax, rbx
    rax = v11055;

    // 0x1410da6d3: or rax, r13
    rax = v11042;

    // 0x1410da6da: or rcx, rax
    rcx = v11391;

    // 0x1410da6dd: or rcx, qword ptr [rbp - 0xc8]
    rcx = t341;

    // 0x1410da6f2: imul rsi, rcx
    rsi = t342;

    // 0x1410da700: add rdi, rsi
    rdi = t343;

    // 0x1410da703: imul rdi, qword ptr [rbp - 0x118]
    rdi = t344;

    // 0x1410da720: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v9957;

    // 0x1410da727: imul r10, rcx
    r10 = t345;

    // 0x1410da72b: mov rdi, r8
    rdi = v11294;

    // 0x1410da72e: imul rdi, rcx
    rdi = t346;

    // 0x1410da732: mov r8, rcx
    r8 = v11485;

    // 0x1410da73f: mov rsi, rdi
    rsi = v11493;

    // 0x1410da742: imul rsi, r14
    rsi = t347;

    // 0x1410da746: add rsi, r10
    rsi = t348;

    // 0x1410da749: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10775;

    // 0x1410da750: mov r10, rdx
    r10 = v11515;

    // 0x1410da753: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v10022;

    // 0x1410da75a: or r10, rcx
    r10 = v11519;

    // 0x1410da75d: lea r15, [rdx + rcx]
    r15 = v11519;

    // 0x1410da761: mov r11, r15
    r11 = v11528;

    // 0x1410da76b: imul r10, r8
    r10 = t349;

    // 0x1410da779: mov r13, rdx
    r13 = v11515;

    // 0x1410da77f: and r11, r12
    r11 = t350;

    // 0x1410da782: mov rbx, rdx
    rbx = v11515;

    // 0x1410da789: shr rcx, 0x29
    rcx = t351;

    // 0x1410da78f: or eax, ecx
    rax = t352;

    // 0x1410da794: adc ebx, ecx
    rbx = t353;

    // 0x1410da79c: sbb ebx, eax
    rbx = t354;

    // 0x1410da79e: shl rbx, 0x29
    rbx = t355;

    // 0x1410da7a2: or rbx, r15
    rbx = v11631;

    // 0x1410da7a5: imul rdi, r9
    rdi = t356;

    // 0x1410da7a9: add r10, rdi
    r10 = t357;

    // 0x1410da7b6: imul rax, rbx
    rax = t358;

    // 0x1410da7ba: lea r9, [r10 + rbx]
    r9 = t359;

    // 0x1410da7be: add rax, r10
    rax = t360;

    // 0x1410da7c1: imul r8, r14
    r8 = t361;

    // 0x1410da7c5: mov r10, qword ptr [rbp - 0x78]
    r10 = v9644;

    // 0x1410da7c9: imul r9, r10
    r9 = v11663;

    // 0x1410da7cd: add rsi, r9
    rsi = t362;

    // 0x1410da7d0: sub rax, r9
    rax = t363;

    // 0x1410da7d3: sub rdi, r9
    rdi = t364;

    // 0x1410da7d6: add rdi, r8
    rdi = t365;

    // 0x1410da7d9: mov r14, qword ptr [rbp - 0x20]
    r14 = v10079;

    // 0x1410da7dd: imul rax, r14
    rax = t366;

    // 0x1410da7e1: add rsi, rax
    rsi = t367;

    // 0x1410da7e4: sub rdi, rax
    rdi = t368;

    // 0x1410da7e7: mov r13, qword ptr [rbp - 0x38]
    r13 = v11068;

    // 0x1410da7ef: add rdi, rsi
    rdi = v11721;

    // 0x1410da7f2: mov r12, qword ptr [rbp - 0x50]
    r12 = v7656;

    // 0x1410da808: imul rax, qword ptr [rbp - 0x10]
    rax = t369;

    // 0x1410da817: add rsi, rax
    rsi = t370;

    // 0x1410da82a: mov rbx, qword ptr [rbp - 0xf0]
    rbx = v9970;

    // 0x1410da831: sub rbx, rdx
    rbx = v11795;

    // 0x1410da834: mov r8, qword ptr [rbp - 0x48]
    r8 = v11129;

    // 0x1410da838: mov rax, r8
    rax = v11805;

    // 0x1410da83b: imul rax, rbx
    rax = t371;

    // 0x1410da849: mov r9, qword ptr [rbp - 0x60]
    r9 = v7708;

    // 0x1410da850: sub rsi, rdx
    rsi = v11817;

    // 0x1410da853: sub rsi, rax
    rsi = t372;

    // 0x1410da860: add rdi, rsi
    rdi = t373;

    // 0x1410da863: lea rsi, [rax + rdx]
    rsi = v11809;

    // 0x1410da867: sub rbx, rax
    rbx = t374;

    // 0x1410da86a: imul rdi, r10
    rdi = v11842;

    // 0x1410da86e: add rsi, rdi
    rsi = t375;

    // 0x1410da871: sub rbx, rdi
    rbx = t376;

    // 0x1410da881: mov r11, qword ptr [rbp - 0xf8]
    r11 = v10035;

    // 0x1410da888: sub r11, rdi
    r11 = t377;

    // 0x1410da895: add r11, rax
    r11 = t378;

    // 0x1410da898: mov rcx, r8
    rcx = v11805;

    // 0x1410da89b: imul rcx, r11
    rcx = t379;

    // 0x1410da89f: add rdi, rcx
    rdi = t380;

    // 0x1410da8a2: mov r8, qword ptr [rbp - 8]
    r8 = v10792;

    // 0x1410da8a6: sub r8, rdi
    r8 = t381;

    // 0x1410da8a9: add r8, rax
    r8 = t382;

    // 0x1410da8ac: imul r8, qword ptr [rbp - 0x18]
    r8 = t383;

    // 0x1410da8b1: sub r11, r8
    r11 = t384;

    // 0x1410da8b4: sub r11, rcx
    r11 = t385;

    // 0x1410da8b7: mov rax, r13
    rax = v11737;

    // 0x1410da8be: or rax, r14
    rax = v11715;

    // 0x1410da8c1: imul rbx, rax
    rbx = t386;

    // 0x1410da8c5: add rbx, rsi
    rbx = t387;

    // 0x1410da8d0: mov rdx, qword ptr [rbp - 0x108]
    rdx = v9983;

    // 0x1410da8d7: mov rsi, qword ptr [rbp - 0x100]
    rsi = v10048;

    // 0x1410da8de: sub rsi, rdx
    rsi = t388;

    // 0x1410da8e1: mov rbx, qword ptr [rbp - 0x58]
    rbx = v10936;

    // 0x1410da8e5: imul rsi, rbx
    rsi = t389;

    // 0x1410da8e9: mov rcx, qword ptr [rbp - 0x90]
    rcx = v7879;

    // 0x1410da8f0: sub rcx, rdx
    rcx = t390;

    // 0x1410da8f3: sub rcx, rsi
    rcx = t391;

    // 0x1410da8f6: imul rcx, r10
    rcx = v12025;

    // 0x1410da8fa: add rcx, rsi
    rcx = t392;

    // 0x1410da8fd: add rdx, rcx
    rdx = t393;

    // 0x1410da900: neg rcx
    rcx = t394;

    // 0x1410da903: imul rcx, rax
    rcx = t395;

    // 0x1410da907: add rcx, rdx
    rcx = t396;

    // 0x1410da91f: mov rdx, qword ptr [rbp - 0x110]
    rdx = v9996;

    // 0x1410da926: sub rdx, rax
    rdx = t397;

    // 0x1410da933: add rcx, rdx
    rcx = t398;

    // 0x1410da941: or rdx, qword ptr [rbp - 0x70]
    rdx = v11407;

    // 0x1410da945: or rdx, r14
    rdx = v11715;

    // 0x1410da948: imul rdx, rcx
    rdx = t399;

    // 0x1410da959: add rcx, rdx
    rcx = t400;

    // 0x1410da964: add r8, rdi
    r8 = t401;

    // 0x1410da971: add rax, r8
    rax = t402;

    // 0x1410da974: add rax, r11
    rax = v12183;

    // 0x1410da97f: mov rcx, qword ptr [rbp - 0x120]
    rcx = v9027;

    // 0x1410da986: mov rdx, qword ptr [rbp - 0x40]
    rdx = v10110;

    // 0x1410da98a: sub rdx, rcx
    rdx = t403;

    // 0x1410da997: add rax, rdx
    rax = t404;

    // 0x1410da99a: imul rax, r14
    rax = t405;

    // 0x1410da99e: add rax, rcx
    rax = t406;

    // 0x1410da9ab: sub rcx, rax
    rcx = t407;

    // 0x1410da9ae: mov r9, qword ptr [rbp - 0x28]
    r9 = v10461;

    // 0x1410da9b6: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10554;

    // 0x1410da9bd: sub rdx, rax
    rdx = t408;

    // 0x1410da9c0: sub rdx, rcx
    rdx = v12262;

    // 0x1410da9c3: mov rsi, rdx
    rsi = v12270;

    // 0x1410da9d0: add rdx, rsi
    rdx = t409;

    // 0x1410da9d3: add rax, qword ptr [rbp - 0x80]
    rax = t410;

    // 0x1410da9d7: add rax, rcx
    rax = v12290;

    // 0x1410da9e4: add rcx, rax
    rcx = t411;

    // 0x1410da9e7: mov r11, qword ptr [rbp - 0xa0]
    r11 = v10644;

    // 0x1410da9f2: add rcx, rdx
    rcx = v12308;

    // 0x1410daa07: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8324;

    // 0x1410daa0b: imul rdx, rcx
    rdx = v12341;

    // 0x1410daa1c: imul rax, rbx
    rax = t412;

    // 0x1410daa20: sub rdx, rax
    rdx = t413;

    // 0x1410daa2d: add rsi, rdx
    rsi = t414;

    // 0x1410daa30: imul rsi, r10
    rsi = v12373;

    // 0x1410daa3e: imul rcx, rdi
    rcx = v12385;

    // 0x1410daa42: sub rdx, rsi
    rdx = t415;

    // 0x1410daa45: add rdi, rdx
    rdi = t416;

    // 0x1410daa48: imul rdi, r14
    rdi = t417;

    // 0x1410daa4c: sub rdx, rdi
    rdx = t418;

    // 0x1410daa59: add r8, rdx
    r8 = t419;

    // 0x1410daa60: sub rdx, r8
    rdx = v12411;

    // 0x1410daa6d: add r9, rdx
    r9 = t420;

    // 0x1410daa7b: add rcx, rax
    rcx = t421;

    // 0x1410daa7e: add rcx, rsi
    rcx = t422;

    // 0x1410daa81: add rcx, rdi
    rcx = t423;

    // 0x1410daa84: add rcx, r8
    rcx = v12479;

    // 0x1410daa87: add rcx, r9
    rcx = v12487;

    // 0x1410daa94: add rax, rcx
    rax = t424;

    // 0x1410daa97: add rax, qword ptr [rbp - 0x30]
    rax = t425;

    // 0x1410daaa2: pop rbp
    rbp = v7666;

    // 0x140439753: mov rsp, r12
    rsp = v11751;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11070;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11238;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v11370;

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
    r9 = v11743;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11780;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v11978;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12065;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12154;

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
    rdx = v12191;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12553;

    // 0x14014ff7b: mov rax, rcx
    rax = v12547;

    // 0x14014ff88: mov r10, rsi
    r10 = v12681;

    // 0x14014ff8b: imul r10, r8
    r10 = t426;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12689;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t427;

    // 0x14014ff96: mov rcx, r10
    rcx = v12689;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t428;

    // 0x14014ff9d: shr rbx, cl
    rbx = t429;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12603;

    // 0x14014ffa3: xor rbx, r10
    rbx = t430;

    // 0x14014ffa6: imul rbx, r8
    rbx = t431;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t432;

    // 0x14014ffad: shl rax, 0x30
    rax = t433;

    // 0x14014ffb1: or rax, r9
    rax = t434;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t435;

    // 0x14014ffc9: neg rcx
    rcx = t436;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t437;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t438;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t439;

    // 0x14014fff8: imul rdx, rbx
    rdx = t440;

    // 0x140150003: sub r9, rdx
    r9 = t441;

    // 0x140150006: mov rdx, rax
    rdx = v12745;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t442;
    *(uint8_t*)0x7fff001fee4e = t443;
    *(uint8_t*)0x7fff001fee4d = t444;
    *(uint8_t*)0x7fff001fee4c = t445;
    *(uint8_t*)0x7fff001fee4b = t446;
    *(uint8_t*)0x7fff001fee4a = t447;
    *(uint8_t*)0x7fff001fee49 = t448;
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
    *(uint8_t*)0x7fff001fee77 = t449;
    *(uint8_t*)0x7fff001fee76 = t450;
    *(uint8_t*)0x7fff001fee75 = t451;
    *(uint8_t*)0x7fff001fee74 = t452;
    *(uint8_t*)0x7fff001fee73 = t453;
    *(uint8_t*)0x7fff001fee72 = t454;
    *(uint8_t*)0x7fff001fee71 = t455;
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
    *(uint8_t*)0x7fff001fee97 = t456;
    *(uint8_t*)0x7fff001fee96 = t457;
    *(uint8_t*)0x7fff001fee95 = t458;
    *(uint8_t*)0x7fff001fee94 = t459;
    *(uint8_t*)0x7fff001fee93 = t460;
    *(uint8_t*)0x7fff001fee92 = t461;
    *(uint8_t*)0x7fff001fee91 = t462;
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
    *(uint8_t*)0x7fff001feecf = t463;
    *(uint8_t*)0x7fff001feece = t464;
    *(uint8_t*)0x7fff001feecd = t465;
    *(uint8_t*)0x7fff001feecc = t466;
    *(uint8_t*)0x7fff001feecb = t467;
    *(uint8_t*)0x7fff001feeca = t468;
    *(uint8_t*)0x7fff001feec9 = t469;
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
    *(uint8_t*)0x7fff001fee27 = t470;
    *(uint8_t*)0x7fff001fee26 = t471;
    *(uint8_t*)0x7fff001fee25 = t472;
    *(uint8_t*)0x7fff001fee24 = t473;
    *(uint8_t*)0x7fff001fee23 = t474;
    *(uint8_t*)0x7fff001fee22 = t475;
    *(uint8_t*)0x7fff001fee21 = t476;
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
    *(uint8_t*)0x7fff001fef2f = t477;
    *(uint8_t*)0x7fff001fef2e = t478;
    *(uint8_t*)0x7fff001fef2d = t479;
    *(uint8_t*)0x7fff001fef2c = t480;
    *(uint8_t*)0x7fff001fef2b = t481;
    *(uint8_t*)0x7fff001fef2a = t482;
    *(uint8_t*)0x7fff001fef29 = t483;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t484;
    *(uint8_t*)0x7fff001fef3e = t485;
    *(uint8_t*)0x7fff001fef3d = t486;
    *(uint8_t*)0x7fff001fef3c = t487;
    *(uint8_t*)0x7fff001fef3b = t488;
    *(uint8_t*)0x7fff001fef3a = t489;
    *(uint8_t*)0x7fff001fef39 = t490;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t491;
    *(uint8_t*)0x7fff001fef46 = t492;
    *(uint8_t*)0x7fff001fef45 = t493;
    *(uint8_t*)0x7fff001fef44 = t494;
    *(uint8_t*)0x7fff001fef43 = t495;
    *(uint8_t*)0x7fff001fef42 = t496;
    *(uint8_t*)0x7fff001fef41 = t497;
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
    *(uint8_t*)0x7fff001fef67 = t498;
    *(uint8_t*)0x7fff001fef66 = t499;
    *(uint8_t*)0x7fff001fef65 = t500;
    *(uint8_t*)0x7fff001fef64 = t501;
    *(uint8_t*)0x7fff001fef63 = t502;
    *(uint8_t*)0x7fff001fef62 = t503;
    *(uint8_t*)0x7fff001fef61 = t504;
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
    *(uint8_t*)0x7fff001fef97 = t505;
    *(uint8_t*)0x7fff001fef96 = t506;
    *(uint8_t*)0x7fff001fef95 = t507;
    *(uint8_t*)0x7fff001fef94 = t508;
    *(uint8_t*)0x7fff001fef93 = t509;
    *(uint8_t*)0x7fff001fef92 = t510;
    *(uint8_t*)0x7fff001fef91 = t511;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t512;
    *(uint8_t*)0x7fff001fef9e = t513;
    *(uint8_t*)0x7fff001fef9d = t514;
    *(uint8_t*)0x7fff001fef9c = t515;
    *(uint8_t*)0x7fff001fef9b = t516;
    *(uint8_t*)0x7fff001fef9a = t517;
    *(uint8_t*)0x7fff001fef99 = t518;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t519;
    *(uint8_t*)0x7fff001fefb6 = t520;
    *(uint8_t*)0x7fff001fefb5 = t521;
    *(uint8_t*)0x7fff001fefb4 = t522;
    *(uint8_t*)0x7fff001fefb3 = t523;
    *(uint8_t*)0x7fff001fefb2 = t524;
    *(uint8_t*)0x7fff001fefb1 = t525;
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

    // 0x140476fab: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1429408d1: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1429408e2: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140fd4571: push rbp
    *(uint8_t*)0x7fff001fee37 = t498;
    *(uint8_t*)0x7fff001fee36 = t499;
    *(uint8_t*)0x7fff001fee35 = t500;
    *(uint8_t*)0x7fff001fee34 = t501;
    *(uint8_t*)0x7fff001fee33 = t502;
    *(uint8_t*)0x7fff001fee32 = t503;
    *(uint8_t*)0x7fff001fee31 = t504;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140fd45cb: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xe18365b8fee31136;

    // 0x140fd45d2: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v2854;

    // 0x140fd45e2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xff2fd1a5c929e518;

    // 0x140fd45e9: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2884;

    // 0x140fd45f7: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xff2fd1a5c929e517;

    // 0x140fd45fd: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v2796;

    // 0x140fd46b6: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3039;

    // 0x140fd46dc: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3095;

    // 0x140fd472b: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x451783f982b879a0;

    // 0x140fd473b: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v3283;

    // 0x140fd4758: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v3307;

    // 0x140fd4763: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3326;

    // 0x140fd476f: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t526;
    *(uint8_t*)0x7fff001fedb6 = t527;
    *(uint8_t*)0x7fff001fedb5 = t528;
    *(uint8_t*)0x7fff001fedb4 = t529;
    *(uint8_t*)0x7fff001fedb3 = t530;
    *(uint8_t*)0x7fff001fedb2 = t531;
    *(uint8_t*)0x7fff001fedb1 = t532;
    *(uint64_t*)0x7fff001fedb0 = v3339;

    // 0x140fd4778: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t533;
    *(uint8_t*)0x7fff001fed76 = t534;
    *(uint8_t*)0x7fff001fed75 = t535;
    *(uint8_t*)0x7fff001fed74 = t536;
    *(uint8_t*)0x7fff001fed73 = t537;
    *(uint8_t*)0x7fff001fed72 = t538;
    *(uint8_t*)0x7fff001fed71 = t539;
    *(uint64_t*)0x7fff001fed70 = v3352;

    // 0x140fd4784: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3365;

    // 0x140fd4790: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t540;
    *(uint8_t*)0x7fff001fee06 = t541;
    *(uint8_t*)0x7fff001fee05 = t542;
    *(uint8_t*)0x7fff001fee04 = t543;
    *(uint8_t*)0x7fff001fee03 = t544;
    *(uint8_t*)0x7fff001fee02 = t545;
    *(uint8_t*)0x7fff001fee01 = t546;
    *(uint64_t*)0x7fff001fee00 = v3378;

    // 0x140fd479c: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t547;
    *(uint8_t*)0x7fff001fedf6 = t548;
    *(uint8_t*)0x7fff001fedf5 = t549;
    *(uint8_t*)0x7fff001fedf4 = t550;
    *(uint8_t*)0x7fff001fedf3 = t551;
    *(uint8_t*)0x7fff001fedf2 = t552;
    *(uint8_t*)0x7fff001fedf1 = t553;
    *(uint64_t*)0x7fff001fedf0 = v3391;

    // 0x140fd47a8: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t554;
    *(uint8_t*)0x7fff001fed66 = t555;
    *(uint8_t*)0x7fff001fed65 = t556;
    *(uint8_t*)0x7fff001fed64 = t557;
    *(uint8_t*)0x7fff001fed63 = t558;
    *(uint8_t*)0x7fff001fed62 = t559;
    *(uint8_t*)0x7fff001fed61 = t560;
    *(uint64_t*)0x7fff001fed60 = v3404;

    // 0x140fd47b7: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t561;
    *(uint8_t*)0x7fff001fedc6 = t562;
    *(uint8_t*)0x7fff001fedc5 = t563;
    *(uint8_t*)0x7fff001fedc4 = t564;
    *(uint8_t*)0x7fff001fedc3 = t565;
    *(uint8_t*)0x7fff001fedc2 = t566;
    *(uint8_t*)0x7fff001fedc1 = t567;
    *(uint64_t*)0x7fff001fedc0 = v3417;

    // 0x140fd47c3: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t568;
    *(uint8_t*)0x7fff001fed6e = t569;
    *(uint8_t*)0x7fff001fed6d = t570;
    *(uint8_t*)0x7fff001fed6c = t571;
    *(uint8_t*)0x7fff001fed6b = t572;
    *(uint8_t*)0x7fff001fed6a = t573;
    *(uint8_t*)0x7fff001fed69 = t574;
    *(uint64_t*)0x7fff001fed68 = v3430;

    // 0x140fd47d2: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t575;
    *(uint8_t*)0x7fff001fedee = t576;
    *(uint8_t*)0x7fff001feded = t577;
    *(uint8_t*)0x7fff001fedec = t578;
    *(uint8_t*)0x7fff001fedeb = t579;
    *(uint8_t*)0x7fff001fedea = t580;
    *(uint8_t*)0x7fff001fede9 = t581;
    *(uint64_t*)0x7fff001fede8 = v3443;

    // 0x140fd47de: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = t582;
    *(uint8_t*)0x7fff001fed5e = t583;
    *(uint8_t*)0x7fff001fed5d = t584;
    *(uint8_t*)0x7fff001fed5c = t585;
    *(uint8_t*)0x7fff001fed5b = t586;
    *(uint8_t*)0x7fff001fed5a = t587;
    *(uint8_t*)0x7fff001fed59 = t588;
    *(uint64_t*)0x7fff001fed58 = v3456;

    // 0x140fd47ef: mov qword ptr [rcx + r10], rbx
    *(uint64_t*)0x7fff001fed48 = v3016;

    // 0x140fd4821: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v3525;

    // 0x140fd484c: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v3583;

    // 0x140fd48b2: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v3711;

    // 0x140fd48c5: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x9f4c62ff800ec7ac;

    // 0x140fd48cf: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v3747;

    // 0x140fd4908: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x140fd493c: mov qword ptr [rbp - 0x60], rdx
    *(uint64_t*)0x7fff001fedd0 = v3873;

    // 0x140fd494d: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v3906;

    // 0x140fd49a3: cmp r10d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd49ac: cmp r15d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a09: cmp qword ptr [rbp - 0x60], r13
    *(bytes<0>*)<sym> = v3873;

    // 0x140fd4a11: cmp rsi, r13
    *(bytes<0>*)<sym> = v3930;

    // 0x140fd4a20: test ecx, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a34: cmp r10d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4a5b: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4b3d: cmp rsi, rdi
    *(bytes<0>*)<sym> = v4446;

    // 0x140fd4b44: cmp rcx, rdi
    *(bytes<0>*)<sym> = v4501;

    // 0x140fd4b64: cmp rdx, r10
    *(bytes<0>*)<sym> = t589;

    // 0x140fd4b67: adc r9d, r11d
    *(bytes<0>*)<sym> = t590;

    // 0x140fd4b70: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4b88: mov qword ptr [rcx + rsi], rdx
    *(uint8_t*)0x7fff001fed4f = t591;
    *(uint8_t*)0x7fff001fed4e = t592;
    *(uint8_t*)0x7fff001fed4d = t593;
    *(uint8_t*)0x7fff001fed4c = t594;
    *(uint8_t*)0x7fff001fed4b = t595;
    *(uint8_t*)0x7fff001fed4a = t596;
    *(uint8_t*)0x7fff001fed49 = t597;
    *(uint64_t*)0x7fff001fed48 = v4759;

    // 0x140fd4bbe: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t598;
    *(uint8_t*)0x7fff001fedc6 = t599;
    *(uint8_t*)0x7fff001fedc5 = t600;
    *(uint8_t*)0x7fff001fedc4 = t601;
    *(uint8_t*)0x7fff001fedc3 = t602;
    *(uint8_t*)0x7fff001fedc2 = t603;
    *(uint8_t*)0x7fff001fedc1 = t604;
    *(uint64_t*)0x7fff001fedc0 = v4833;

    // 0x140fd4c28: cmp rax, rdx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140fd4c30: cmp rdx, r10
    *(bytes<0>*)<sym> = v4958;

    // 0x140fd4c5b: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v4410;

    // 0x140fd4c62: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v5077;

    // 0x140fd4c74: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v5116;

    // 0x140fd4cd7: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v5230;

    // 0x140fd4dd0: mov qword ptr [rbp - 0x48], r10
    *(uint64_t*)0x7fff001fede8 = v5508;

    // 0x140fd4e0d: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5583;

    // 0x140fd4f37: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v5941;

    // 0x140fd4f76: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v6016;

    // 0x140fd50aa: mov qword ptr [rbp - 0x10], r12
    *(uint64_t*)0x7fff001fee20 = v6378;

    // 0x140fd5128: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6543;

    // 0x140fd518c: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v6406;

    // 0x140fd519a: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v6696;

    // 0x140fd51a8: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t605;
    *(uint8_t*)0x7fff001fedb6 = t606;
    *(uint8_t*)0x7fff001fedb5 = t607;
    *(uint8_t*)0x7fff001fedb4 = t608;
    *(uint8_t*)0x7fff001fedb3 = t609;
    *(uint8_t*)0x7fff001fedb2 = t610;
    *(uint8_t*)0x7fff001fedb1 = t611;
    *(uint64_t*)0x7fff001fedb0 = v6726;

    // 0x140fd5223: cmp rdi, r14
    *(bytes<0>*)<sym> = 0xffffffff00000010;

    // 0x140fd523c: mov qword ptr [rdi + rax], r13
    *(uint64_t*)0x7fff001fed48 = v6898;

    // 0x140fd5253: cmp rdx, rax
    *(bytes<0>*)<sym> = v6922;

    // 0x140fd5256: adc r12d, r11d
    *(bytes<0>*)<sym> = t612;

    // 0x140fd5259: cmp r14, rcx
    *(bytes<0>*)<sym> = v6846;

    // 0x140fd5267: mov qword ptr [r11], rax
    *(uint64_t*)0x7fff001fee40 = v6956;

    // 0x140fd526e: mov qword ptr [r11 + 8], rax
    *(uint8_t*)0x7fff001fee4f = t613;
    *(uint8_t*)0x7fff001fee4e = t614;
    *(uint8_t*)0x7fff001fee4d = t615;
    *(uint8_t*)0x7fff001fee4c = t616;
    *(uint8_t*)0x7fff001fee4b = t617;
    *(uint8_t*)0x7fff001fee4a = t618;
    *(uint8_t*)0x7fff001fee49 = t619;
    *(uint64_t*)0x7fff001fee48 = v6969;

    // 0x140fd5272: mov qword ptr [r11 + 0x30], rbx
    *(uint8_t*)0x7fff001fee77 = t620;
    *(uint8_t*)0x7fff001fee76 = t621;
    *(uint8_t*)0x7fff001fee75 = t622;
    *(uint8_t*)0x7fff001fee74 = t623;
    *(uint8_t*)0x7fff001fee73 = t624;
    *(uint8_t*)0x7fff001fee72 = t625;
    *(uint8_t*)0x7fff001fee71 = t626;
    *(uint64_t*)0x7fff001fee70 = v6825;

    // 0x140fd52e3: mov qword ptr [r11 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = t627;
    *(uint8_t*)0x7fff001fee8e = t628;
    *(uint8_t*)0x7fff001fee8d = t629;
    *(uint8_t*)0x7fff001fee8c = t630;
    *(uint8_t*)0x7fff001fee8b = t631;
    *(uint8_t*)0x7fff001fee8a = t632;
    *(uint8_t*)0x7fff001fee89 = t633;
    *(uint64_t*)0x7fff001fee88 = v7100;

    // 0x140fd5323: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t634;
    *(uint8_t*)0x7fff001fef2e = t635;
    *(uint8_t*)0x7fff001fef2d = t636;
    *(uint8_t*)0x7fff001fef2c = t637;
    *(uint8_t*)0x7fff001fef2b = t638;
    *(uint8_t*)0x7fff001fef2a = t639;
    *(uint8_t*)0x7fff001fef29 = t640;
    *(uint64_t*)0x7fff001fef28 = v7164;

    // 0x140fd536e: mov qword ptr [r11 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v7275;

    // 0x140fd53ad: mov qword ptr [r11 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t641;
    *(uint8_t*)0x7fff001fefb6 = t642;
    *(uint8_t*)0x7fff001fefb5 = t643;
    *(uint8_t*)0x7fff001fefb4 = t644;
    *(uint8_t*)0x7fff001fefb3 = t645;
    *(uint8_t*)0x7fff001fefb2 = t646;
    *(uint8_t*)0x7fff001fefb1 = t647;
    *(uint64_t*)0x7fff001fefb0 = v7337;

    // 0x140fd53f7: mov qword ptr [r11 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7420;

    // 0x140fd540b: mov qword ptr [r11 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v7441;

    // 0x1410d9af9: push rbp
    *(uint8_t*)0x7fff001fee37 = t648;
    *(uint8_t*)0x7fff001fee36 = t649;
    *(uint8_t*)0x7fff001fee35 = t650;
    *(uint8_t*)0x7fff001fee34 = t651;
    *(uint8_t*)0x7fff001fee33 = t652;
    *(uint8_t*)0x7fff001fee32 = t653;
    *(uint8_t*)0x7fff001fee31 = t654;
    *(uint64_t*)0x7fff001fee30 = v7666;

    // 0x1410d9b07: mov qword ptr [rbp - 0x50], r12
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v7656;

    // 0x1410d9b33: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xd0b982a40e9787e6;

    // 0x1410d9b3a: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v7736;

    // 0x1410d9b45: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint64_t*)0x7fff001fecf0 = v7749;

    // 0x1410d9b59: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b42e330fec3f36;

    // 0x1410d9b60: mov qword ptr [rbp - 0x40], r8
    *(uint64_t*)0x7fff001fedf0 = v7779;

    // 0x1410d9b6e: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x2b42e330fec3f35;

    // 0x1410d9b79: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v7804;

    // 0x1410d9ba1: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7854;

    // 0x1410d9bb5: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v7879;

    // 0x1410d9bd6: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7909;

    // 0x1410d9c50: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v8045;

    // 0x1410d9c79: mov qword ptr [rbp - 0x138], rcx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v8105;

    // 0x1410d9c8a: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7934;

    // 0x1410d9cc5: mov qword ptr [rbp - 0x130], rax
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v8203;

    // 0x1410d9d10: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410d9d17: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v8307;

    // 0x1410d9d28: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v8324;

    // 0x1410d9d3c: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x31c3c97bc7b7ce30;

    // 0x1410d9d58: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v8393;

    // 0x1410d9db7: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v8521;

    // 0x1410d9e23: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x7f;
    *(uint8_t*)0x7fff001fed1c = 0xff;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x1f;
    *(uint8_t*)0x7fff001fed19 = 0xf0;
    *(uint64_t*)0x7fff001fed18 = v8406;

    // 0x1410d9e41: mov qword ptr [rbp - 0xe0], r11
    *(uint8_t*)0x7fff001fed57 = 0x21;
    *(uint8_t*)0x7fff001fed56 = 0xe4;
    *(uint8_t*)0x7fff001fed55 = 0xec;
    *(uint8_t*)0x7fff001fed54 = 0xaf;
    *(uint8_t*)0x7fff001fed53 = 0xf;
    *(uint8_t*)0x7fff001fed52 = 0x31;
    *(uint8_t*)0x7fff001fed51 = 0x5a;
    *(uint64_t*)0x7fff001fed50 = v8713;

    // 0x1410d9eb6: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v8878;

    // 0x1410d9f02: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v8957;

    // 0x1410d9f36: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x8;
    *(uint8_t*)0x7fff001fed16 = 0x4a;
    *(uint8_t*)0x7fff001fed15 = 0x6b;
    *(uint8_t*)0x7fff001fed14 = 0x90;
    *(uint8_t*)0x7fff001fed13 = 0x8;
    *(uint8_t*)0x7fff001fed12 = 0x1a;
    *(uint8_t*)0x7fff001fed11 = 0xbb;
    *(uint64_t*)0x7fff001fed10 = v9027;

    // 0x1410da046: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x8d;
    *(uint8_t*)0x7fff001fedd6 = 0x17;
    *(uint8_t*)0x7fff001fedd5 = 0xca;
    *(uint8_t*)0x7fff001fedd4 = 0x5c;
    *(uint8_t*)0x7fff001fedd3 = 0x5e;
    *(uint8_t*)0x7fff001fedd2 = 0x33;
    *(uint8_t*)0x7fff001fedd1 = 0x5b;
    *(uint64_t*)0x7fff001fedd0 = v7708;

    // 0x1410da05a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v9356;

    // 0x1410da08f: and eax, r13d
    *(bytes<0>*)<sym> = t655;

    // 0x1410da092: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t656;
    *(uint8_t*)0x7fff001fedde = t657;
    *(uint8_t*)0x7fff001feddd = t658;
    *(uint8_t*)0x7fff001feddc = t659;
    *(uint8_t*)0x7fff001feddb = t660;
    *(uint8_t*)0x7fff001fedda = t661;
    *(uint8_t*)0x7fff001fedd9 = t662;
    *(uint64_t*)0x7fff001fedd8 = v9428;

    // 0x1410da0bc: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t663;
    *(uint8_t*)0x7fff001fed5e = t664;
    *(uint8_t*)0x7fff001fed5d = t665;
    *(uint8_t*)0x7fff001fed5c = t666;
    *(uint8_t*)0x7fff001fed5b = t667;
    *(uint8_t*)0x7fff001fed5a = t668;
    *(uint8_t*)0x7fff001fed59 = t669;
    *(uint64_t*)0x7fff001fed58 = v9494;

    // 0x1410da144: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9644;

    // 0x1410da164: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v9686;

    // 0x1410da1ac: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v9773;

    // 0x1410da1f5: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v9860;

    // 0x1410da230: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x9a;
    *(uint8_t*)0x7fff001fedb6 = 0x7a;
    *(uint8_t*)0x7fff001fedb5 = 0x3c;
    *(uint8_t*)0x7fff001fedb4 = 0x3;
    *(uint8_t*)0x7fff001fedb3 = 0xb7;
    *(uint8_t*)0x7fff001fedb2 = 0x76;
    *(uint8_t*)0x7fff001fedb1 = 0xab;
    *(uint64_t*)0x7fff001fedb0 = v9938;

    // 0x1410da24c: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = t670;
    *(uint8_t*)0x7fff001fed86 = t671;
    *(uint8_t*)0x7fff001fed85 = t672;
    *(uint8_t*)0x7fff001fed84 = t673;
    *(uint8_t*)0x7fff001fed83 = t674;
    *(uint8_t*)0x7fff001fed82 = t675;
    *(uint8_t*)0x7fff001fed81 = t676;
    *(uint64_t*)0x7fff001fed80 = v9957;

    // 0x1410da25a: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t677;
    *(uint8_t*)0x7fff001fed46 = t678;
    *(uint8_t*)0x7fff001fed45 = t679;
    *(uint8_t*)0x7fff001fed44 = t680;
    *(uint8_t*)0x7fff001fed43 = t681;
    *(uint8_t*)0x7fff001fed42 = t682;
    *(uint8_t*)0x7fff001fed41 = t683;
    *(uint64_t*)0x7fff001fed40 = v9970;

    // 0x1410da268: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t684;
    *(uint8_t*)0x7fff001fed2e = t685;
    *(uint8_t*)0x7fff001fed2d = t686;
    *(uint8_t*)0x7fff001fed2c = t687;
    *(uint8_t*)0x7fff001fed2b = t688;
    *(uint8_t*)0x7fff001fed2a = t689;
    *(uint8_t*)0x7fff001fed29 = t690;
    *(uint64_t*)0x7fff001fed28 = v9983;

    // 0x1410da276: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t691;
    *(uint8_t*)0x7fff001fed26 = t692;
    *(uint8_t*)0x7fff001fed25 = t693;
    *(uint8_t*)0x7fff001fed24 = t694;
    *(uint8_t*)0x7fff001fed23 = t695;
    *(uint8_t*)0x7fff001fed22 = t696;
    *(uint8_t*)0x7fff001fed21 = t697;
    *(uint64_t*)0x7fff001fed20 = v9996;

    // 0x1410da284: mov qword ptr [rbp - 0xa8], rdx
    *(uint8_t*)0x7fff001fed8f = t698;
    *(uint8_t*)0x7fff001fed8e = t699;
    *(uint8_t*)0x7fff001fed8d = t700;
    *(uint8_t*)0x7fff001fed8c = t701;
    *(uint8_t*)0x7fff001fed8b = t702;
    *(uint8_t*)0x7fff001fed8a = t703;
    *(uint8_t*)0x7fff001fed89 = t704;
    *(uint64_t*)0x7fff001fed88 = v10009;

    // 0x1410da292: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t705;
    *(uint8_t*)0x7fff001fed76 = t706;
    *(uint8_t*)0x7fff001fed75 = t707;
    *(uint8_t*)0x7fff001fed74 = t708;
    *(uint8_t*)0x7fff001fed73 = t709;
    *(uint8_t*)0x7fff001fed72 = t710;
    *(uint8_t*)0x7fff001fed71 = t711;
    *(uint64_t*)0x7fff001fed70 = v10022;

    // 0x1410da2a0: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t712;
    *(uint8_t*)0x7fff001fed3e = t713;
    *(uint8_t*)0x7fff001fed3d = t714;
    *(uint8_t*)0x7fff001fed3c = t715;
    *(uint8_t*)0x7fff001fed3b = t716;
    *(uint8_t*)0x7fff001fed3a = t717;
    *(uint8_t*)0x7fff001fed39 = t718;
    *(uint64_t*)0x7fff001fed38 = v10035;

    // 0x1410da2ae: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = 0x27;
    *(uint8_t*)0x7fff001fed36 = 0x90;
    *(uint8_t*)0x7fff001fed35 = 0x44;
    *(uint8_t*)0x7fff001fed34 = 0xe2;
    *(uint8_t*)0x7fff001fed33 = 0xd7;
    *(uint8_t*)0x7fff001fed32 = 0x65;
    *(uint8_t*)0x7fff001fed31 = 0x74;
    *(uint64_t*)0x7fff001fed30 = v10048;

    // 0x1410da2c4: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001ff04f = 0x0;
    *(uint8_t*)0x7fff001ff04e = 0x0;
    *(uint8_t*)0x7fff001ff04d = 0x0;
    *(uint8_t*)0x7fff001ff04c = 0x0;
    *(uint8_t*)0x7fff001ff04b = 0x0;
    *(uint8_t*)0x7fff001ff04a = 0x0;
    *(uint8_t*)0x7fff001ff049 = 0x0;
    *(uint64_t*)0x7fff001ff048 = v10065;

    // 0x1410da2c8: and r9d, ebx
    *(bytes<0>*)<sym> = t719;

    // 0x1410da2cb: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t720;
    *(uint8_t*)0x7fff001fee16 = t721;
    *(uint8_t*)0x7fff001fee15 = t722;
    *(uint8_t*)0x7fff001fee14 = t723;
    *(uint8_t*)0x7fff001fee13 = t724;
    *(uint8_t*)0x7fff001fee12 = t725;
    *(uint8_t*)0x7fff001fee11 = t726;
    *(uint64_t*)0x7fff001fee10 = v10079;

    // 0x1410da2dc: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t727;
    *(uint8_t*)0x7fff001fedf6 = t728;
    *(uint8_t*)0x7fff001fedf5 = t729;
    *(uint8_t*)0x7fff001fedf4 = t730;
    *(uint8_t*)0x7fff001fedf3 = t731;
    *(uint8_t*)0x7fff001fedf2 = t732;
    *(uint8_t*)0x7fff001fedf1 = t733;
    *(uint64_t*)0x7fff001fedf0 = v10110;

    // 0x1410da2e6: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t734;
    *(uint8_t*)0x7fff001fee06 = t735;
    *(uint8_t*)0x7fff001fee05 = t736;
    *(uint8_t*)0x7fff001fee04 = t737;
    *(uint8_t*)0x7fff001fee03 = t738;
    *(uint8_t*)0x7fff001fee02 = t739;
    *(uint8_t*)0x7fff001fee01 = t740;
    *(uint64_t*)0x7fff001fee00 = v9661;

    // 0x1410da404: mov qword ptr [rbp - 0x28], r8
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10461;

    // 0x1410da44b: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t741;
    *(uint8_t*)0x7fff001fed4e = t742;
    *(uint8_t*)0x7fff001fed4d = t743;
    *(uint8_t*)0x7fff001fed4c = t744;
    *(uint8_t*)0x7fff001fed4b = t745;
    *(uint8_t*)0x7fff001fed4a = t746;
    *(uint8_t*)0x7fff001fed49 = t747;
    *(uint64_t*)0x7fff001fed48 = v10554;

    // 0x1410da48d: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t748;
    *(uint8_t*)0x7fff001fee06 = t749;
    *(uint8_t*)0x7fff001fee05 = t750;
    *(uint8_t*)0x7fff001fee04 = t751;
    *(uint8_t*)0x7fff001fee03 = t752;
    *(uint8_t*)0x7fff001fee02 = t753;
    *(uint8_t*)0x7fff001fee01 = t754;
    *(uint64_t*)0x7fff001fee00 = v10646;

    // 0x1410da4c9: and r10d, 0x70b2cea
    *(bytes<0>*)<sym> = t755;

    // 0x1410da4d2: cmp rax, rsi
    *(bytes<0>*)<sym> = t756;

    // 0x1410da4d9: or edi, r10d
    *(bytes<0>*)<sym> = t757;

    // 0x1410da4dc: cmp rsi, rdx
    *(bytes<0>*)<sym> = t758;

    // 0x1410da4f1: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v10775;

    // 0x1410da50d: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v10792;

    // 0x1410da511: adc ecx, 0
    *(bytes<0>*)<sym> = t759;

    // 0x1410da526: mov qword ptr [rdx + r10], rsi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10816;

    // 0x1410da52a: sub ecx, edi
    *(bytes<0>*)<sym> = t760;

    // 0x1410da52c: add ecx, 0x7859675
    *(bytes<0>*)<sym> = t761;

    // 0x1410da5bf: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v10644;

    // 0x1410da5db: mov qword ptr [rax], r8
    *(uint8_t*)0x7fff001fee47 = t762;
    *(uint8_t*)0x7fff001fee46 = t763;
    *(uint8_t*)0x7fff001fee45 = t764;
    *(uint8_t*)0x7fff001fee44 = t765;
    *(uint8_t*)0x7fff001fee43 = t766;
    *(uint8_t*)0x7fff001fee42 = t767;
    *(uint8_t*)0x7fff001fee41 = t768;
    *(uint64_t*)0x7fff001fee40 = v10654;

    // 0x1410da5de: mov qword ptr [rax + 8], r15
    *(uint8_t*)0x7fff001fee4f = t769;
    *(uint8_t*)0x7fff001fee4e = t770;
    *(uint8_t*)0x7fff001fee4d = t771;
    *(uint8_t*)0x7fff001fee4c = t772;
    *(uint8_t*)0x7fff001fee4b = t773;
    *(uint8_t*)0x7fff001fee4a = t774;
    *(uint8_t*)0x7fff001fee49 = t775;
    *(uint64_t*)0x7fff001fee48 = v11070;

    // 0x1410da5ef: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t776;
    *(uint8_t*)0x7fff001fedde = t777;
    *(uint8_t*)0x7fff001feddd = t778;
    *(uint8_t*)0x7fff001feddc = t779;
    *(uint8_t*)0x7fff001feddb = t780;
    *(uint8_t*)0x7fff001fedda = t781;
    *(uint8_t*)0x7fff001fedd9 = t782;
    *(uint64_t*)0x7fff001fedd8 = v10936;

    // 0x1410da5f9: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t783;
    *(uint8_t*)0x7fff001fedee = t784;
    *(uint8_t*)0x7fff001feded = t785;
    *(uint8_t*)0x7fff001fedec = t786;
    *(uint8_t*)0x7fff001fedeb = t787;
    *(uint8_t*)0x7fff001fedea = t788;
    *(uint8_t*)0x7fff001fede9 = t789;
    *(uint64_t*)0x7fff001fede8 = v11129;

    // 0x1410da622: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t790;
    *(uint8_t*)0x7fff001fee1e = t791;
    *(uint8_t*)0x7fff001fee1d = t792;
    *(uint8_t*)0x7fff001fee1c = t793;
    *(uint8_t*)0x7fff001fee1b = t794;
    *(uint8_t*)0x7fff001fee1a = t795;
    *(uint8_t*)0x7fff001fee19 = t796;
    *(uint64_t*)0x7fff001fee18 = v11181;

    // 0x1410da633: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11068;

    // 0x1410da63a: mov qword ptr [r15 + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t797;
    *(uint8_t*)0x7fff001fee76 = t798;
    *(uint8_t*)0x7fff001fee75 = t799;
    *(uint8_t*)0x7fff001fee74 = t800;
    *(uint8_t*)0x7fff001fee73 = t801;
    *(uint8_t*)0x7fff001fee72 = t802;
    *(uint8_t*)0x7fff001fee71 = t803;
    *(uint64_t*)0x7fff001fee70 = v11238;

    // 0x1410da6bd: mov qword ptr [r15 + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t804;
    *(uint8_t*)0x7fff001fee8e = t805;
    *(uint8_t*)0x7fff001fee8d = t806;
    *(uint8_t*)0x7fff001fee8c = t807;
    *(uint8_t*)0x7fff001fee8b = t808;
    *(uint8_t*)0x7fff001fee8a = t809;
    *(uint8_t*)0x7fff001fee89 = t810;
    *(uint64_t*)0x7fff001fee88 = v11370;

    // 0x1410da6d6: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v11407;

    // 0x1410da6e4: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t811;
    *(uint8_t*)0x7fff001fee26 = t812;
    *(uint8_t*)0x7fff001fee25 = t813;
    *(uint8_t*)0x7fff001fee24 = t814;
    *(uint8_t*)0x7fff001fee23 = t815;
    *(uint8_t*)0x7fff001fee22 = t816;
    *(uint8_t*)0x7fff001fee21 = t817;
    *(uint64_t*)0x7fff001fee20 = v11432;

    // 0x1410da70b: mov qword ptr [r15 + 0xa8], rdi
    *(uint8_t*)0x7fff001feeef = t818;
    *(uint8_t*)0x7fff001feeee = t819;
    *(uint8_t*)0x7fff001feeed = t820;
    *(uint8_t*)0x7fff001feeec = t821;
    *(uint8_t*)0x7fff001feeeb = t822;
    *(uint8_t*)0x7fff001feeea = t823;
    *(uint8_t*)0x7fff001feee9 = t824;
    *(uint64_t*)0x7fff001feee8 = v11466;

    // 0x1410da78f: or eax, ecx
    *(bytes<0>*)<sym> = t825;

    // 0x1410da791: cmp r11, r13
    *(bytes<0>*)<sym> = v11557;

    // 0x1410da794: adc ebx, ecx
    *(bytes<0>*)<sym> = t826;

    // 0x1410da799: cmp r11, r15
    *(bytes<0>*)<sym> = v11557;

    // 0x1410da79c: sbb ebx, eax
    *(bytes<0>*)<sym> = t827;

    // 0x1410da7f6: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t828;
    *(uint8_t*)0x7fff001fef2e = t829;
    *(uint8_t*)0x7fff001fef2d = t830;
    *(uint8_t*)0x7fff001fef2c = t831;
    *(uint8_t*)0x7fff001fef2b = t832;
    *(uint8_t*)0x7fff001fef2a = t833;
    *(uint8_t*)0x7fff001fef29 = t834;
    *(uint64_t*)0x7fff001fef28 = v11743;

    // 0x1410da822: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v11780;

    // 0x1410da8c8: mov qword ptr [r12 + 0xf8], rbx
    *(uint8_t*)0x7fff001fef3f = t835;
    *(uint8_t*)0x7fff001fef3e = t836;
    *(uint8_t*)0x7fff001fef3d = t837;
    *(uint8_t*)0x7fff001fef3c = t838;
    *(uint8_t*)0x7fff001fef3b = t839;
    *(uint8_t*)0x7fff001fef3a = t840;
    *(uint8_t*)0x7fff001fef39 = t841;
    *(uint64_t*)0x7fff001fef38 = v11978;

    // 0x1410da90a: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t842;
    *(uint8_t*)0x7fff001fef46 = t843;
    *(uint8_t*)0x7fff001fef45 = t844;
    *(uint8_t*)0x7fff001fef44 = t845;
    *(uint8_t*)0x7fff001fef43 = t846;
    *(uint8_t*)0x7fff001fef42 = t847;
    *(uint8_t*)0x7fff001fef41 = t848;
    *(uint64_t*)0x7fff001fef40 = v12065;

    // 0x1410da95c: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t849;
    *(uint8_t*)0x7fff001fef66 = t850;
    *(uint8_t*)0x7fff001fef65 = t851;
    *(uint8_t*)0x7fff001fef64 = t852;
    *(uint8_t*)0x7fff001fef63 = t853;
    *(uint8_t*)0x7fff001fef62 = t854;
    *(uint8_t*)0x7fff001fef61 = t855;
    *(uint64_t*)0x7fff001fef60 = v12154;

    // 0x1410da977: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t856;
    *(uint8_t*)0x7fff001fefb6 = t857;
    *(uint8_t*)0x7fff001fefb5 = t858;
    *(uint8_t*)0x7fff001fefb4 = t859;
    *(uint8_t*)0x7fff001fefb3 = t860;
    *(uint8_t*)0x7fff001fefb2 = t861;
    *(uint8_t*)0x7fff001fefb1 = t862;
    *(uint64_t*)0x7fff001fefb0 = v12191;

    // 0x1410da9f5: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t863;
    *(uint8_t*)0x7fff001fefde = t864;
    *(uint8_t*)0x7fff001fefdd = t865;
    *(uint8_t*)0x7fff001fefdc = t866;
    *(uint8_t*)0x7fff001fefdb = t867;
    *(uint8_t*)0x7fff001fefda = t868;
    *(uint8_t*)0x7fff001fefd9 = t869;
    *(uint64_t*)0x7fff001fefd8 = v12322;

    // 0x140439756: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x97;
    *(uint64_t*)0x7fff001fee38 = 0x14043975b;

    // 0x140439763: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x97;
    *(uint64_t*)0x7fff001feff8 = 0x140439767;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t870;
    *(uint8_t*)0x7fff001feff6 = t871;
    *(uint8_t*)0x7fff001feff5 = t872;
    *(uint8_t*)0x7fff001feff4 = t873;
    *(uint8_t*)0x7fff001feff3 = t874;
    *(uint8_t*)0x7fff001feff2 = t875;
    *(uint8_t*)0x7fff001feff1 = t876;
    *(uint64_t*)0x7fff001feff0 = v12559;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t877;
    *(uint8_t*)0x7fff001fefee = t878;
    *(uint8_t*)0x7fff001fefed = t879;
    *(uint8_t*)0x7fff001fefec = t880;
    *(uint8_t*)0x7fff001fefeb = t881;
    *(uint8_t*)0x7fff001fefea = t882;
    *(uint8_t*)0x7fff001fefe9 = t883;
    *(uint64_t*)0x7fff001fefe8 = v12567;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t884;
    *(uint8_t*)0x7fff001fefe6 = t885;
    *(uint8_t*)0x7fff001fefe5 = t886;
    *(uint8_t*)0x7fff001fefe4 = t887;
    *(uint8_t*)0x7fff001fefe3 = t888;
    *(uint8_t*)0x7fff001fefe2 = t889;
    *(uint8_t*)0x7fff001fefe1 = t890;
    *(uint64_t*)0x7fff001fefe0 = v12599;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t891;
    *(uint8_t*)0x7fff001fefde = t892;
    *(uint8_t*)0x7fff001fefdd = t893;
    *(uint8_t*)0x7fff001fefdc = t894;
    *(uint8_t*)0x7fff001fefdb = t895;
    *(uint8_t*)0x7fff001fefda = t896;
    *(uint8_t*)0x7fff001fefd9 = t897;
    *(uint64_t*)0x7fff001fefd8 = v12597;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t898;
    *(uint8_t*)0x0 = t898;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t899;
    *(uint8_t*)0x0 = t899;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t900;
    *(uint8_t*)0x0 = t900;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t901;
    *(uint8_t*)0x0 = t901;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t902;
    *(uint8_t*)0x0 = t902;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t903;
    *(uint8_t*)0x0 = t903;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t904;
    *(uint8_t*)0x0 = t904;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t905;
    *(uint8_t*)0x0 = t905;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t906;
    *(uint8_t*)0x0 = t906;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t907;
    *(uint8_t*)0x0 = t907;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t908;
    *(uint8_t*)0x0 = t908;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t909;
    *(uint8_t*)0x0 = t909;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t910;
    *(uint8_t*)0x0 = t910;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t911;
    *(uint8_t*)0x0 = t911;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t912;
    *(uint8_t*)0x0 = t912;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t913;
    *(uint8_t*)0x0 = t913;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t914;
    *(uint8_t*)0x0 = t914;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t915;
    *(uint8_t*)0x0 = t915;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t916;
    *(uint8_t*)0x0 = t916;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t917;
    *(uint8_t*)0x0 = t917;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t918;
    *(uint8_t*)0x0 = t918;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t919;
    *(uint8_t*)0x0 = t919;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t920;
    *(uint8_t*)0x0 = t920;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t921;
    *(uint8_t*)0x0 = t921;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t922;
    *(uint8_t*)0x0 = t922;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t923;
    *(uint8_t*)0x0 = t923;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t924;
    *(uint8_t*)0x0 = t924;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t925;
    *(uint8_t*)0x0 = t925;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t926;
    *(uint8_t*)0x0 = t926;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t927;
    *(uint8_t*)0x0 = t927;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t928;
    *(uint8_t*)0x0 = t928;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t929;
    *(uint8_t*)0x0 = t929;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t930;
    *(uint8_t*)0x0 = t930;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t931;
    *(uint8_t*)0x0 = t931;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t932;
    *(uint8_t*)0x0 = t932;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t933;
    *(uint8_t*)0x0 = t933;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t934;
    *(uint8_t*)0x0 = t934;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t935;
    *(uint8_t*)0x0 = t935;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t936;
    *(uint8_t*)0x0 = t936;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t937;
    *(uint8_t*)0x0 = t937;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t938;
    *(uint8_t*)0x0 = t938;
```
