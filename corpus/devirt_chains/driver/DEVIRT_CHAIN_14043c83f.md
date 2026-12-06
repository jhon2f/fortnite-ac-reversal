# Devirtualized pseudocode — chain driver_14043c83f

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14043c83f` |
| seed | `0x1c8a95a1a85056fb` |
| insns_emulated | `4000` |
| expected_insns | `2084` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048635` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1994 |
| raw mem_writes | 5608 |
| stmts after lifting | 4086 |
| constant-only writes before fold | 2089 |
| constant-only writes after fold  | 2089 |
| byte-stores coalesced | 208 |
| stmts killed by DCE | 1514 |
| CSE duplicate RHS avoided | 66 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.50 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048637
```

## CSE common sub-expressions

```
    t1 = (v5039 ^ v5037)
    t2 = (v5041 * v5037)
    t3 = (v5052 >> 0x3c)
    t4 = (v5061 >> 0x20)
    t5 = (v5063 >> (zext<64>(extract<7:0>(v5054)) & 0x3f))
    t6 = (v5070 ^ v5048)
    t7 = (v5112 * v5037)
    t8 = (v5125 ^ v5123)
    t9 = (v5127 * v5123)
   t10 = (v5138 >> 0x3c)
   t11 = (v5147 >> 0x20)
   t12 = (v5149 >> (zext<64>(extract<7:0>(v5140)) & 0x3f))
   t13 = (v5156 ^ v5134)
   t14 = (v5163 * v5123)
   t15 = (v5170 ^ v5119)
   t16 = (v5183 ^ v5181)
   t17 = (v5185 * v5181)
   t18 = (v5196 >> 0x3c)
   t19 = (v5205 >> 0x20)
   t20 = (v5207 >> (zext<64>(extract<7:0>(v5198)) & 0x3f))
   t21 = (v5221 ^ v5174)
   t22 = (v5214 ^ v5192)
   t23 = (v5230 * v5181)
   t24 = (v5237 ^ v5119)
   t25 = (v5248 ^ v5241)
   t26 = (v5250 | v5223)
   t27 = (v5266 ^ v5264)
   t28 = (v5268 * v5264)
   t29 = (v5279 >> 0x3c)
   t30 = (v5288 >> 0x20)
   t31 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t32 = (v5297 ^ v5275)
   t33 = (v5304 * v5264)
   t34 = (v5311 ^ v5119)
   t35 = (v5322 ^ v5315)
   t36 = (v5324 | v5257)
   t37 = concat(0x0, ((v5404 == 1) ? 0x1 : 0x0))
   t38 = (v5410 ^ v5408)
   t39 = (v5412 * v5408)
   t40 = (v5423 >> 0x3c)
   t41 = (v5432 >> 0x20)
   t42 = (v5434 >> (zext<64>(extract<7:0>(v5425)) & 0x3f))
   t43 = zext<?>(v5465)
   t44 = (v5441 ^ v5419)
   t45 = (v5484 * v5408)
   t46 = (v5491 ^ v5119)
   t47 = (v5495 - v5502)
   t48 = (v5518 + v5510)
   t49 = (v5520 * v5466)
   t50 = (v5528 + v5502)
   t51 = (v5544 ^ v5540)
   t52 = (v5546 * v5540)
   t53 = (v5557 >> 0x3c)
   t54 = (v5566 >> 0x20)
   t55 = (v5568 >> (zext<64>(extract<7:0>(v5559)) & 0x3f))
   t56 = (v5575 ^ v5553)
   t57 = (v5591 ^ v5589)
   t58 = (v5593 * v5589)
   t59 = (v5604 >> 0x3c)
   t60 = (v5613 >> 0x20)
   t61 = (v5615 >> (zext<64>(extract<7:0>(v5606)) & 0x3f))
   t62 = (v5582 * v5540)
   t63 = (v5622 ^ v5600)
   t64 = (v5633 * v5589)
   t65 = (v5629 ^ v5640)
   t66 = (v5653 ^ v5651)
   t67 = (v5655 * v5651)
   t68 = (v5666 >> 0x3c)
   t69 = (v5675 >> 0x20)
   t70 = (v5677 >> (zext<64>(extract<7:0>(v5668)) & 0x3f))
   t71 = (v5691 ^ v5644)
   t72 = (v5684 ^ v5662)
   t73 = (v5700 * v5651)
   t74 = (v5707 ^ v5640)
   t75 = (v5718 ^ v5711)
   t76 = (v5720 | v5693)
   t77 = (v5736 ^ v5734)
   t78 = (v5738 * v5734)
   t79 = (v5749 >> 0x3c)
   t80 = (v5758 >> 0x20)
   t81 = (v5760 >> (zext<64>(extract<7:0>(v5751)) & 0x3f))
   t82 = (v5767 ^ v5745)
   t83 = (v5774 * v5734)
   t84 = (v5781 ^ v5640)
   t85 = (v5792 ^ v5785)
   t86 = (v5812 - v5532)
   t87 = (v5794 | v5727)
   t88 = concat(0x0, ((v5851 == 1) ? 0x1 : 0x0))
   t89 = (v5865 ^ v5863)
   t90 = (v5867 * v5863)
   t91 = (v5878 >> 0x3c)
   t92 = (v5887 >> 0x20)
   t93 = (v5889 >> (zext<64>(extract<7:0>(v5880)) & 0x3f))
   t94 = (v5896 ^ v5874)
   t95 = (v5932 * v5863)
   t96 = (v5939 ^ v5640)
   t97 = (v5943 - v5532)
   t98 = (v6008 + v5958)
   t99 = (v6415 - v5532)
  t100 = (v6441 - v6407)
  t101 = (v6463 + v6455)
  t102 = (v6407 + v4254)
  t103 = (v6489 + v6481)
  t104 = (v6522 | v5352)
  t105 = (v6538 & v5542)
  t106 = (v6542 + v6542)
  t107 = (v6557 + v5542)
  t108 = (v6559 - v6549)
  t109 = zext<?>(v6604)
  t110 = zext<?>(v6612)
  t111 = (v6622 * v6594)
  t112 = (v6635 & v6633)
  t113 = (v6567 & v6633)
  t114 = (v6651 >> 0x24)
  t115 = (v6540 >> 0x23)
  t116 = zext<?>(v6667)
  t117 = zext<?>(v6683)
  t118 = (v6569 & v6633)
  t119 = zext<?>(v6707)
  t120 = zext<?>(v6716)
  t121 = (v6717 << 0x24)
  t122 = (v6732 + v6725)
  t123 = (v6740 - v6629)
  t124 = (v6594 - v6629)
  t125 = (v6835 * v6837)
  t126 = (v6837 - v6845)
  t127 = (v6847 + v6855)
  t128 = (v6865 * v6857)
  t129 = (v6828 + v6867)
  t130 = (v6873 - v6880)
  t131 = (v6896 + v6888)
  t132 = (v6921 - v6867)
  t133 = (v6839 - v6845)
  t134 = (v6949 - v6867)
  t135 = (v6965 + v6855)
  t136 = (v6867 + v6845)
  t137 = (v7005 + v6997)
  t138 = (v7051 - v7044)
  t139 = (v7061 + v7053)
  t140 = (v7071 * v7063)
  t141 = (v7086 - v7073)
  t142 = (v7102 + v7094)
  t143 = (v7063 - v7073)
  t144 = (v7073 + v7044)
  t145 = (v7150 + v7142)
  t146 = (v7192 * v7194)
  t147 = (v7202 - v7196)
  t148 = (v7194 - v7196)
  t149 = (v7196 + v7232)
  t150 = (v7282 - v7275)
  t151 = (v7292 + v7284)
  t152 = (v7350 + v7344)
  t153 = (v7379 * v7381)
  t154 = (v7412 - v3336)
  t155 = (v7414 + v7422)
  t156 = (v6531 * v7424)
  t157 = (v7436 - v7432)
  t158 = (v7424 - v7432)
  t159 = (v7432 + v7232)
  t160 = (v7560 * v5466)
  t161 = (v7554 - v7568)
  t162 = (v7580 + v7572)
  t163 = (v7616 + v7608)
  t164 = (v7636 + v7630)
  t165 = (v7656 + v7568)
  t166 = (v7704 + v7696)
  t167 = (v7706 + v6503)
  t168 = concat(extract<63:8>(v7987), 0x1)
  t169 = (v8851 - v8849)
  t170 = (v8853 - v8842)
  t171 = (v8869 + v8861)
  t172 = (v8902 + v8888)
  t173 = (v9737 & v9733)
  t174 = (v9746 >> 0x19)
  t175 = (v9748 & v9733)
  t176 = (v9755 * 0x14e3889)
  t177 = (v9766 << 0x19)
  t178 = (v9739 * 0xaedb86)
  t179 = (v9779 << 0x19)
  t180 = (v9739 * 0x14e3889)
  t181 = (v9781 + v9788)
  t182 = (v9803 + v9768)
  t183 = (v9811 & v9821)
  t184 = (v9821 & v9813)
  t185 = (v9839 & v9837)
  t186 = (v9813 + v9837)
  t187 = (v9841 + v9841)
  t188 = (v9850 - v9858)
  t189 = zext<?>(v9876)
  t190 = zext<?>(v9881)
  t191 = zext<?>(v9886)
  t192 = (v9762 >> 0x19)
  t193 = zext<?>(v9902)
  t194 = (v9775 >> 0x19)
  t195 = (v9735 >> 0x32)
  t196 = zext<?>(v9925)
  t197 = zext<?>(v9930)
  t198 = zext<?>(v9939)
  t199 = zext<?>(v9989)
  t200 = zext<?>(v9998)
  t201 = (v9848 & v10037)
  t202 = (v9866 & v10037)
  t203 = (v10053 >> 0x29)
  t204 = concat(0x0, (((~(v10071) & ~(v10075)) == 1) ? 0x1 : 0x0))
  t205 = zext<?>(v10098)
  t206 = (v9868 & v10037)
  t207 = zext<?>(v10116)
  t208 = concat(0x0, (((~(v10133) & ~(v10137)) == 1) ? 0x1 : 0x0))
  t209 = (v9830 >> 0x28)
  t210 = zext<?>(v10148)
  t211 = zext<?>(v10156)
  t212 = zext<?>(v10164)
  t213 = zext<?>(v10172)
  t214 = zext<?>(v10188)
  t215 = zext<?>(v10197)
  t216 = zext<?>(v10206)
  t217 = (v10207 << 0x29)
  t218 = (v10215 | v10107)
  t219 = (v10244 - v10242)
  t220 = (v10254 + v10246)
  t221 = (v10323 * v10325)
  t222 = (v10333 ^ v10331)
  t223 = (v10337 * v10331)
  t224 = (v10348 >> 0x3c)
  t225 = (v10357 >> 0x20)
  t226 = (v10359 >> (zext<64>(extract<7:0>(v10350)) & 0x3f))
  t227 = (v10366 ^ v10344)
  t228 = (v10385 * v10331)
  t229 = (v10396 ^ v10398)
  t230 = (v10400 * v10398)
  t231 = (v10411 >> 0x3c)
  t232 = (v10420 >> 0x20)
  t233 = (v10422 >> (zext<64>(extract<7:0>(v10413)) & 0x3f))
  t234 = (v10429 ^ v10407)
  t235 = (v10436 * v10398)
  t236 = (v10443 ^ v10392)
  t237 = (v10454 ^ v10458)
  t238 = (v10460 * v10458)
  t239 = (v10471 >> 0x3c)
  t240 = (v10480 >> 0x20)
  t241 = (v10482 >> (zext<64>(extract<7:0>(v10473)) & 0x3f))
  t242 = (v10496 + v10447)
  t243 = (v10489 ^ v10467)
  t244 = (v10506 * v10458)
  t245 = (v10513 ^ v10392)
  t246 = (v10524 ^ v10537)
  t247 = (v10539 * v10537)
  t248 = (v10550 >> 0x3c)
  t249 = (v10559 >> 0x20)
  t250 = (v10561 >> (zext<64>(extract<7:0>(v10552)) & 0x3f))
  t251 = (v10575 ^ v10517)
  t252 = (v10568 ^ v10546)
  t253 = (v10584 * v10537)
  t254 = (v10591 ^ v10392)
  t255 = (v10602 ^ v10595)
  t256 = (v10604 | v10577)
  t257 = concat(0x0, ((v10623 == 1) ? 0x1 : 0x0))
  t258 = (v10631 ^ v10633)
  t259 = (v10635 * v10633)
  t260 = (v10646 >> 0x3c)
  t261 = (v10655 >> 0x20)
  t262 = (v10657 >> (zext<64>(extract<7:0>(v10648)) & 0x3f))
  t263 = (v10664 ^ v10642)
  t264 = (v10697 * v10633)
  t265 = (v10704 ^ v10392)
  t266 = concat(0x0, ((v10730 == 1) ? 0x1 : 0x0))
  t267 = zext<?>(v10734)
  t268 = (v10735 * v10498)
  t269 = (v10750 ^ v10746)
  t270 = (v10752 * v10746)
  t271 = (v10763 >> 0x3c)
  t272 = (v10772 >> 0x20)
  t273 = (v10774 >> (zext<64>(extract<7:0>(v10765)) & 0x3f))
  t274 = (v10781 ^ v10759)
  t275 = (v10797 ^ v10795)
  t276 = (v10799 * v10795)
  t277 = (v10810 >> 0x3c)
  t278 = (v10819 >> 0x20)
  t279 = (v10821 >> (zext<64>(extract<7:0>(v10812)) & 0x3f))
  t280 = (v10788 * v10746)
  t281 = (v10828 ^ v10806)
  t282 = (v10839 * v10795)
  t283 = (v10835 ^ v10846)
  t284 = (v10859 ^ v10857)
  t285 = (v10861 * v10857)
  t286 = (v10872 >> 0x3c)
  t287 = (v10881 >> 0x20)
  t288 = (v10883 >> (zext<64>(extract<7:0>(v10874)) & 0x3f))
  t289 = (v10897 ^ v10850)
  t290 = (v10890 ^ v10868)
  t291 = (v10906 * v10857)
  t292 = (v10913 ^ v10846)
  t293 = (v10924 ^ v10917)
  t294 = (v10926 | v10899)
  t295 = (v10942 ^ v10940)
  t296 = (v10946 * v10940)
  t297 = (v10957 >> 0x3c)
  t298 = (v10966 >> 0x20)
  t299 = (v10968 >> (zext<64>(extract<7:0>(v10959)) & 0x3f))
  t300 = (v10975 ^ v10953)
  t301 = (v10982 * v10940)
  t302 = (v10989 ^ v10846)
  t303 = (v11000 ^ v10993)
  t304 = (v11033 - v10742)
  t305 = (v11035 + 0x104aff)
  t306 = (v11002 | v10933)
  t307 = concat(0x0, ((v11060 == 1) ? 0x1 : 0x0))
  t308 = zext<?>(v11066)
  t309 = (v11089 ^ v11087)
  t310 = (v11091 * v11087)
  t311 = (v11102 >> 0x3c)
  t312 = (v11111 >> 0x20)
  t313 = (v11113 >> (zext<64>(extract<7:0>(v11104)) & 0x3f))
  t314 = (v11120 ^ v11098)
  t315 = (v11127 * v11087)
  t316 = (v11134 ^ v10846)
  t317 = (v11145 + v10742)
  t318 = (v10742 + v11051)
  t319 = (v11138 - v11166)
  t320 = (v11182 + v11174)
  t321 = (v11196 ^ v11192)
  t322 = (v11198 * v11192)
  t323 = (v11209 >> 0x3c)
  t324 = (v11218 >> 0x20)
  t325 = (v11220 >> (zext<64>(extract<7:0>(v11211)) & 0x3f))
  t326 = (v10325 ^ v11234)
  t327 = (v11236 * v11234)
  t328 = (v11247 >> 0x3c)
  t329 = (v11256 >> 0x20)
  t330 = (v11258 >> (zext<64>(extract<7:0>(v11249)) & 0x3f))
  t331 = (v11227 ^ v11205)
  t332 = (v11272 * v11192)
  t333 = (v11265 ^ v11243)
  t334 = (v11283 * v11234)
  t335 = (v11290 ^ v11279)
  t336 = (v11301 ^ v11294)
  t337 = (v11312 ^ v11310)
  t338 = (v11314 * v11310)
  t339 = (v11325 >> 0x3c)
  t340 = (v11334 >> 0x20)
  t341 = (v11336 >> (zext<64>(extract<7:0>(v11327)) & 0x3f))
  t342 = (v11343 ^ v11321)
  t343 = (v11350 * v11310)
  t344 = (v11357 ^ v11279)
  t345 = (v11368 ^ v11361)
  t346 = (v11184 * v11074)
  t347 = (v11166 + v11377)
  t348 = (v11411 - v11403)
  t349 = (v11370 | v11303)
  t350 = concat(0xa0a35b, ((v11443 == 1) ? 0x1 : 0x0))
  t351 = (v11456 ^ v11454)
  t352 = (v11458 * v11454)
  t353 = (v11469 >> 0x3c)
  t354 = (v11478 >> 0x20)
  t355 = (v11480 >> (zext<64>(extract<7:0>(v11471)) & 0x3f))
  t356 = (v11487 ^ v11465)
  t357 = (v11494 * v11454)
  t358 = (v11501 ^ v11279)
  t359 = concat(0x0, ((v11520 == 1) ? 0x1 : 0x0))
  t360 = (v11550 ^ v11548)
  t361 = (v11552 * v11548)
  t362 = (v11563 >> 0x3c)
  t363 = (v11572 >> 0x20)
  t364 = (v11574 >> (zext<64>(extract<7:0>(v11565)) & 0x3f))
  t365 = (v11581 ^ v11559)
  t366 = (v11588 * v11548)
  t367 = (v11595 ^ v11279)
  t368 = (v11617 - v11403)
  t369 = (v11635 + v11627)
  t370 = (v11704 - v11403)
  t371 = (v12059 - v11403)
  t372 = (v12098 + v12090)
  t373 = (v11051 + v11147)
  t374 = (v12108 + v11377)
  t375 = (v12140 + v12132)
  t376 = (v12340 * v12333)
  t377 = (v12314 - v12342)
  t378 = (v12354 + v12346)
  t379 = (v12306 - v12370)
  t380 = (v12410 - v9105)
  t381 = (v12420 + v12412)
  t382 = zext<?>(v12430)
  t383 = (v12446 * v12444)
  t384 = (v12448 + v7961)
  t385 = (v12402 + v12452)
  t386 = (v12333 * v12422)
  t387 = (v12422 - v12496)
  t388 = -(v12431)
  t389 = (v12589 * v12331)
  t390 = (v12583 - v12597)
  t391 = (v12620 + v12612)
  t392 = (v12653 + v12645)
  t393 = (v12688 + v12680)
  t394 = (v12723 + v12715)
  t395 = (v12759 + v7757)
  t396 = (v12779 + v12771)
  t397 = -(v12392)
  t398 = (v12860 * v12862)
  t399 = (v12868 * v12862)
  t400 = (v12864 + v12470)
  t401 = (v12875 - v12470)
  t402 = (v12452 - v12470)
  t403 = (v12903 * v12905)
  t404 = (v12911 + v12895)
  t405 = (v12913 - v12907)
  t406 = (v12931 + v12929)
  t407 = (v12879 + v12947)
  t408 = (v12887 - v12947)
  t409 = (v12965 + v12895)
  t410 = (v12967 - v12907)
  t411 = (v13011 + v13003)
  t412 = (v12478 | v12905)
  t413 = (v13050 * v13074)
  t414 = (v13081 + v13048)
  t415 = (v13104 - v13106)
  t416 = (v13108 * v13074)
  t417 = (v13116 + v13106)
  t418 = (v13139 - v13141)
  t419 = (v13143 * v13074)
  t420 = (v13151 + v13141)
  t421 = (v13176 - v13178)
  t422 = (v13180 + v13188)
  t423 = (v13198 * v13190)
  t424 = (v13178 + v13200)
  t425 = (v13214 - v13204)
  t426 = (v13216 + v13188)
  t427 = (v13238 - v13200)
  t428 = (v13258 - v13204)
  t429 = (v13286 + v13284)
  t430 = (v13312 + v13304)
  t431 = (v12571 + v12431)
  t432 = (v13353 - v13345)
  t433 = (v13363 * v13355)
  t434 = (v13345 + v13365)
  t435 = (v13377 - v13369)
  t436 = (v13355 - v13391)
  t437 = (v13411 - v13369)
  t438 = (v13439 + v13437)
  t439 = (v13488 - v13490)
  t440 = (v13492 * v13074)
  t441 = (v13500 + v13490)
  t442 = (v13212 - v13523)
  t443 = (v13525 * v13074)
  t444 = (v13533 + v13523)
  t445 = (v13556 - v13558)
  t446 = (v13560 * v13074)
  t447 = (v13568 + v13558)
  t448 = (v9459 - v12496)
  t449 = (v9147 - v12496)
  t450 = (v13706 + v11147)
  t451 = (v13733 + v12597)
  t452 = (v13781 + v13773)
  t453 = (v13783 + v12154)
  t454 = (v14036 * v14034)
  t455 = (v14042 >> 0x20)
  t456 = (v14051 >> 0x3c)
  t457 = (v14044 >> (zext<64>(extract<7:0>(v14053)) & 0x3f))
  t458 = (v14060 ^ v14038)
  t459 = (v14067 * v14034)
  t460 = (v14074 ^ v14028)
  t461 = (v14085 * v14078)
  t462 = (v14091 ^ v14087)
  t463 = (v14104 * v14078)
  t464 = -(v14106)
  t465 = (v14122 * v14078)
  t466 = -(v14124)
  t467 = (v14140 * v14078)
  t468 = (v14146 ^ v14028)
  t469 = (v14148 ^ v14142)
  t470 = (v14030 * v14078)
  t471 = (v14182 - v14178)
  t472 = extract<63:56>(v2048)
  t473 = extract<55:48>(v2048)
  t474 = extract<47:40>(v2048)
  t475 = extract<39:32>(v2048)
  t476 = extract<31:24>(v2048)
  t477 = extract<23:16>(v2048)
  t478 = extract<15:8>(v2048)
  t479 = extract<63:56>(v2050)
  t480 = extract<55:48>(v2050)
  t481 = extract<47:40>(v2050)
  t482 = extract<39:32>(v2050)
  t483 = extract<31:24>(v2050)
  t484 = extract<23:16>(v2050)
  t485 = extract<15:8>(v2050)
  t486 = extract<63:56>(v2054)
  t487 = extract<55:48>(v2054)
  t488 = extract<47:40>(v2054)
  t489 = extract<39:32>(v2054)
  t490 = extract<31:24>(v2054)
  t491 = extract<23:16>(v2054)
  t492 = extract<15:8>(v2054)
  t493 = extract<63:56>(v2058)
  t494 = extract<55:48>(v2058)
  t495 = extract<47:40>(v2058)
  t496 = extract<39:32>(v2058)
  t497 = extract<31:24>(v2058)
  t498 = extract<23:16>(v2058)
  t499 = extract<15:8>(v2058)
  t500 = extract<63:56>(v2056)
  t501 = extract<55:48>(v2056)
  t502 = extract<47:40>(v2056)
  t503 = extract<39:32>(v2056)
  t504 = extract<31:24>(v2056)
  t505 = extract<23:16>(v2056)
  t506 = extract<15:8>(v2056)
  t507 = extract<63:56>(v2051)
  t508 = extract<55:48>(v2051)
  t509 = extract<47:40>(v2051)
  t510 = extract<39:32>(v2051)
  t511 = extract<31:24>(v2051)
  t512 = extract<23:16>(v2051)
  t513 = extract<15:8>(v2051)
  t514 = extract<63:56>(v2053)
  t515 = extract<55:48>(v2053)
  t516 = extract<47:40>(v2053)
  t517 = extract<39:32>(v2053)
  t518 = extract<31:24>(v2053)
  t519 = extract<23:16>(v2053)
  t520 = extract<15:8>(v2053)
  t521 = extract<63:56>(v2055)
  t522 = extract<55:48>(v2055)
  t523 = extract<47:40>(v2055)
  t524 = extract<39:32>(v2055)
  t525 = extract<31:24>(v2055)
  t526 = extract<23:16>(v2055)
  t527 = extract<15:8>(v2055)
  t528 = extract<63:56>(v2057)
  t529 = extract<55:48>(v2057)
  t530 = extract<47:40>(v2057)
  t531 = extract<39:32>(v2057)
  t532 = extract<31:24>(v2057)
  t533 = extract<23:16>(v2057)
  t534 = extract<15:8>(v2057)
  t535 = extract<63:56>(v2403)
  t536 = extract<55:48>(v2403)
  t537 = extract<47:40>(v2403)
  t538 = extract<39:32>(v2403)
  t539 = extract<31:24>(v2403)
  t540 = extract<23:16>(v2403)
  t541 = extract<15:8>(v2403)
  t542 = extract<63:56>(v2059)
  t543 = extract<55:48>(v2059)
  t544 = extract<47:40>(v2059)
  t545 = extract<39:32>(v2059)
  t546 = extract<31:24>(v2059)
  t547 = extract<23:16>(v2059)
  t548 = extract<15:8>(v2059)
  t549 = extract<63:56>(v2049)
  t550 = extract<55:48>(v2049)
  t551 = extract<47:40>(v2049)
  t552 = extract<39:32>(v2049)
  t553 = extract<31:24>(v2049)
  t554 = extract<23:16>(v2049)
  t555 = extract<15:8>(v2049)
  t556 = extract<63:56>(v4267)
  t557 = extract<55:48>(v4267)
  t558 = extract<47:40>(v4267)
  t559 = extract<39:32>(v4267)
  t560 = extract<31:24>(v4267)
  t561 = extract<23:16>(v4267)
  t562 = extract<15:8>(v4267)
  t563 = extract<63:56>(v4280)
  t564 = extract<55:48>(v4280)
  t565 = extract<47:40>(v4280)
  t566 = extract<39:32>(v4280)
  t567 = extract<31:24>(v4280)
  t568 = extract<23:16>(v4280)
  t569 = extract<15:8>(v4280)
  t570 = extract<63:56>(v4295)
  t571 = extract<55:48>(v4295)
  t572 = extract<47:40>(v4295)
  t573 = extract<39:32>(v4295)
  t574 = extract<31:24>(v4295)
  t575 = extract<23:16>(v4295)
  t576 = extract<15:8>(v4295)
  t577 = extract<63:56>(v4308)
  t578 = extract<55:48>(v4308)
  t579 = extract<47:40>(v4308)
  t580 = extract<39:32>(v4308)
  t581 = extract<31:24>(v4308)
  t582 = extract<23:16>(v4308)
  t583 = extract<15:8>(v4308)
  t584 = extract<63:56>(v4321)
  t585 = extract<55:48>(v4321)
  t586 = extract<47:40>(v4321)
  t587 = extract<39:32>(v4321)
  t588 = extract<31:24>(v4321)
  t589 = extract<23:16>(v4321)
  t590 = extract<15:8>(v4321)
  t591 = extract<63:56>(v4334)
  t592 = extract<55:48>(v4334)
  t593 = extract<47:40>(v4334)
  t594 = extract<39:32>(v4334)
  t595 = extract<31:24>(v4334)
  t596 = extract<23:16>(v4334)
  t597 = extract<15:8>(v4334)
  t598 = (extract<31:0>(v5406) & 0x1)
  t599 = extract<63:56>(v5466)
  t600 = extract<55:48>(v5466)
  t601 = extract<47:40>(v5466)
  t602 = extract<39:32>(v5466)
  t603 = extract<31:24>(v5465)
  t604 = extract<23:16>(v5465)
  t605 = extract<15:8>(v5465)
  t606 = extract<63:56>(v6503)
  t607 = extract<55:48>(v6503)
  t608 = extract<47:40>(v6503)
  t609 = extract<39:32>(v6503)
  t610 = extract<31:24>(v6503)
  t611 = extract<23:16>(v6503)
  t612 = extract<15:8>(v6503)
  t613 = (0x13 & extract<31:0>(v6531))
  t614 = (v6604 & 0x1)
  t615 = (extract<31:0>(v6660) & 0x7b2d183)
  t616 = (v6644 - v6637)
  t617 = (extract<31:0>(v6653) + zext<?>(v6677))
  t618 = (v6644 - v6692)
  t619 = (v6683 - (v6667 + zext<?>(v6701)))
  t620 = (v6707 + 0x3d968c1)
  t621 = extract<63:56>(v6802)
  t622 = extract<55:48>(v6802)
  t623 = extract<47:40>(v6802)
  t624 = extract<39:32>(v6802)
  t625 = extract<31:24>(v6802)
  t626 = extract<23:16>(v6802)
  t627 = extract<15:8>(v6802)
  t628 = extract<63:56>(v6792)
  t629 = extract<55:48>(v6792)
  t630 = extract<47:40>(v6792)
  t631 = extract<39:32>(v6792)
  t632 = extract<31:24>(v6792)
  t633 = extract<23:16>(v6792)
  t634 = extract<15:8>(v6792)
  t635 = extract<63:56>(v7021)
  t636 = extract<55:48>(v7021)
  t637 = extract<47:40>(v7021)
  t638 = extract<39:32>(v7021)
  t639 = extract<31:24>(v7021)
  t640 = extract<23:16>(v7021)
  t641 = extract<15:8>(v7021)
  t642 = extract<63:56>(v7173)
  t643 = extract<55:48>(v7173)
  t644 = extract<47:40>(v7173)
  t645 = extract<39:32>(v7173)
  t646 = extract<31:24>(v7173)
  t647 = extract<23:16>(v7173)
  t648 = extract<15:8>(v7173)
  t649 = extract<63:56>(v7254)
  t650 = extract<55:48>(v7254)
  t651 = extract<47:40>(v7254)
  t652 = extract<39:32>(v7254)
  t653 = extract<31:24>(v7254)
  t654 = extract<23:16>(v7254)
  t655 = extract<15:8>(v7254)
  t656 = extract<63:56>(v7358)
  t657 = extract<55:48>(v7358)
  t658 = extract<47:40>(v7358)
  t659 = extract<39:32>(v7358)
  t660 = extract<31:24>(v7358)
  t661 = extract<23:16>(v7358)
  t662 = extract<15:8>(v7358)
  t663 = extract<63:56>(v7393)
  t664 = extract<55:48>(v7393)
  t665 = extract<47:40>(v7393)
  t666 = extract<39:32>(v7393)
  t667 = extract<31:24>(v7393)
  t668 = extract<23:16>(v7393)
  t669 = extract<15:8>(v7393)
  t670 = extract<63:56>(v7486)
  t671 = extract<55:48>(v7486)
  t672 = extract<47:40>(v7486)
  t673 = extract<39:32>(v7486)
  t674 = extract<31:24>(v7486)
  t675 = extract<23:16>(v7486)
  t676 = extract<15:8>(v7486)
  t677 = extract<63:56>(v7730)
  t678 = extract<55:48>(v7730)
  t679 = extract<47:40>(v7730)
  t680 = extract<39:32>(v7730)
  t681 = extract<31:24>(v7730)
  t682 = extract<23:16>(v7730)
  t683 = extract<15:8>(v7730)
  t684 = extract<63:56>(v7757)
  t685 = extract<55:48>(v7757)
  t686 = extract<47:40>(v7757)
  t687 = extract<39:32>(v7757)
  t688 = extract<31:24>(v7757)
  t689 = extract<23:16>(v7757)
  t690 = extract<15:8>(v7757)
  t691 = extract<63:56>(v7770)
  t692 = extract<55:48>(v7770)
  t693 = extract<47:40>(v7770)
  t694 = extract<39:32>(v7770)
  t695 = extract<31:24>(v7770)
  t696 = extract<23:16>(v7770)
  t697 = extract<15:8>(v7770)
  t698 = extract<63:56>(v7783)
  t699 = extract<55:48>(v7783)
  t700 = extract<47:40>(v7783)
  t701 = extract<39:32>(v7783)
  t702 = extract<31:24>(v7783)
  t703 = extract<23:16>(v7783)
  t704 = extract<15:8>(v7783)
  t705 = extract<63:56>(v7935)
  t706 = extract<55:48>(v7935)
  t707 = extract<47:40>(v7935)
  t708 = extract<39:32>(v7935)
  t709 = extract<31:24>(v7935)
  t710 = extract<23:16>(v7935)
  t711 = extract<15:8>(v7935)
  t712 = extract<63:56>(v7948)
  t713 = extract<55:48>(v7948)
  t714 = extract<47:40>(v7948)
  t715 = extract<39:32>(v7948)
  t716 = extract<31:24>(v7948)
  t717 = extract<23:16>(v7948)
  t718 = extract<15:8>(v7948)
  t719 = extract<63:56>(v7974)
  t720 = extract<55:48>(v7974)
  t721 = extract<47:40>(v7974)
  t722 = extract<39:32>(v7974)
  t723 = extract<31:24>(v7974)
  t724 = extract<23:16>(v7974)
  t725 = extract<15:8>(v7974)
  t726 = extract<63:56>(v7987)
  t727 = extract<55:48>(v7987)
  t728 = extract<47:40>(v7987)
  t729 = extract<39:32>(v7987)
  t730 = extract<31:24>(v7987)
  t731 = extract<23:16>(v7987)
  t732 = extract<15:8>(v7987)
  t733 = extract<63:56>(v8000)
  t734 = extract<55:48>(v8000)
  t735 = extract<47:40>(v8000)
  t736 = extract<39:32>(v8000)
  t737 = extract<31:24>(v8000)
  t738 = extract<23:16>(v8000)
  t739 = extract<15:8>(v8000)
  t740 = extract<63:56>(v8013)
  t741 = extract<55:48>(v8013)
  t742 = extract<47:40>(v8013)
  t743 = extract<39:32>(v8013)
  t744 = extract<31:24>(v8013)
  t745 = extract<23:16>(v8013)
  t746 = extract<15:8>(v8013)
  t747 = extract<63:56>(v8026)
  t748 = extract<55:48>(v8026)
  t749 = extract<47:40>(v8026)
  t750 = extract<39:32>(v8026)
  t751 = extract<31:24>(v8026)
  t752 = extract<23:16>(v8026)
  t753 = extract<15:8>(v8026)
  t754 = extract<63:56>(v8039)
  t755 = extract<55:48>(v8039)
  t756 = extract<47:40>(v8039)
  t757 = extract<39:32>(v8039)
  t758 = extract<31:24>(v8039)
  t759 = extract<23:16>(v8039)
  t760 = extract<15:8>(v8039)
  t761 = extract<63:56>(v8052)
  t762 = extract<55:48>(v8052)
  t763 = extract<47:40>(v8052)
  t764 = extract<39:32>(v8052)
  t765 = extract<31:24>(v8052)
  t766 = extract<23:16>(v8052)
  t767 = extract<15:8>(v8052)
  t768 = extract<63:56>(v8910)
  t769 = extract<55:48>(v8910)
  t770 = extract<47:40>(v8910)
  t771 = extract<39:32>(v8910)
  t772 = extract<31:24>(v8910)
  t773 = extract<23:16>(v8910)
  t774 = extract<15:8>(v8910)
  t775 = extract<63:56>(v9788)
  t776 = extract<55:48>(v9788)
  t777 = extract<47:40>(v9788)
  t778 = extract<39:32>(v9788)
  t779 = extract<31:24>(v9788)
  t780 = extract<23:16>(v9788)
  t781 = extract<15:8>(v9788)
  t782 = (extract<31:0>(v9739) * 0x17f6)
  t783 = (extract<31:0>(v9755) * 0xaedb86)
  t784 = (v9881 + v9876)
  t785 = (extract<31:0>(v9895) + v9886)
  t786 = (extract<31:0>(v9918) * 0x14e3889)
  t787 = (v9925 + extract<31:0>(v9911))
  t788 = (v9930 + v9902)
  t789 = (extract<31:0>(v9987) - 0x56d1c8d)
  t790 = (v9989 + 0x56d1c8d)
  t791 = (v9788 - v9823)
  t792 = (v9830 - v9823)
  t793 = ((extract<31:0>(v10077) + v9939) + zext<?>(v10092))
  t794 = (v10098 << 0x9)
  t795 = (v10107 - v10046)
  t796 = (v10098 << 0xa)
  t797 = (extract<31:0>(v10141) | v10148)
  t798 = (v10156 & 0x349432)
  t799 = (v10164 | extract<31:0>(v10139))
  t800 = (v10046 - v10039)
  t801 = ((extract<31:0>(v10055) + v10116) + zext<?>(v10182))
  t802 = (v10188 - v10172)
  t803 = (v10197 + 0x5a4a19)
  t804 = extract<63:56>(v10222)
  t805 = extract<55:48>(v10222)
  t806 = extract<47:40>(v10222)
  t807 = extract<39:32>(v10222)
  t808 = extract<31:24>(v10222)
  t809 = extract<23:16>(v10222)
  t810 = extract<15:8>(v10222)
  t811 = extract<63:56>(v10456)
  t812 = extract<55:48>(v10456)
  t813 = extract<47:40>(v10456)
  t814 = extract<39:32>(v10456)
  t815 = extract<31:24>(v10456)
  t816 = extract<23:16>(v10456)
  t817 = extract<15:8>(v10456)
  t818 = (v10708 - v10715)
  t819 = (extract<31:0>(v10732) & extract<31:0>(v10629))
  t820 = (extract<31:0>(v11064) & 0x1)
  t821 = extract<63:56>(v11067)
  t822 = extract<55:48>(v11067)
  t823 = extract<47:40>(v11067)
  t824 = extract<39:32>(v11067)
  t825 = extract<31:24>(v11066)
  t826 = extract<23:16>(v11066)
  t827 = extract<15:8>(v11066)
  t828 = extract<63:56>(v11147)
  t829 = extract<55:48>(v11147)
  t830 = extract<47:40>(v11147)
  t831 = extract<39:32>(v11147)
  t832 = extract<31:24>(v11147)
  t833 = extract<23:16>(v11147)
  t834 = extract<15:8>(v11147)
  t835 = extract<63:56>(v11377)
  t836 = extract<55:48>(v11377)
  t837 = extract<47:40>(v11377)
  t838 = extract<39:32>(v11377)
  t839 = extract<31:24>(v11377)
  t840 = extract<23:16>(v11377)
  t841 = extract<15:8>(v11377)
  t842 = (v11505 - v11512)
  t843 = extract<63:56>(v11599)
  t844 = extract<55:48>(v11599)
  t845 = extract<47:40>(v11599)
  t846 = extract<39:32>(v11599)
  t847 = extract<31:24>(v11599)
  t848 = extract<23:16>(v11599)
  t849 = extract<15:8>(v11599)
  t850 = extract<63:56>(v12154)
  t851 = extract<55:48>(v12154)
  t852 = extract<47:40>(v12154)
  t853 = extract<39:32>(v12154)
  t854 = extract<31:24>(v12154)
  t855 = extract<23:16>(v12154)
  t856 = extract<15:8>(v12154)
  t857 = extract<31:0>(v10456)
  t858 = extract<63:56>(v12431)
  t859 = extract<55:48>(v12431)
  t860 = extract<47:40>(v12431)
  t861 = extract<39:32>(v12431)
  t862 = extract<63:56>(v12333)
  t863 = extract<55:48>(v12333)
  t864 = extract<47:40>(v12333)
  t865 = extract<39:32>(v12333)
  t866 = extract<63:56>((v9459 - v12496))
  t867 = extract<55:48>((v9459 - v12496))
  t868 = extract<47:40>((v9459 - v12496))
  t869 = extract<39:32>((v9459 - v12496))
  t870 = extract<31:24>((v9459 - v12496))
  t871 = extract<23:16>((v9459 - v12496))
  t872 = extract<15:8>((v9459 - v12496))
  t873 = extract<63:56>(v12517)
  t874 = extract<55:48>(v12517)
  t875 = extract<47:40>(v12517)
  t876 = extract<39:32>(v12517)
  t877 = extract<31:24>(v12517)
  t878 = extract<23:16>(v12517)
  t879 = extract<15:8>(v12517)
  t880 = extract<63:56>((v9147 - v12496))
  t881 = extract<55:48>((v9147 - v12496))
  t882 = extract<47:40>((v9147 - v12496))
  t883 = extract<39:32>((v9147 - v12496))
  t884 = extract<31:24>((v9147 - v12496))
  t885 = extract<23:16>((v9147 - v12496))
  t886 = extract<15:8>((v9147 - v12496))
  t887 = extract<63:56>(v12597)
  t888 = extract<55:48>(v12597)
  t889 = extract<47:40>(v12597)
  t890 = extract<39:32>(v12597)
  t891 = extract<31:24>(v12597)
  t892 = extract<23:16>(v12597)
  t893 = extract<15:8>(v12597)
  t894 = extract<63:56>(v12836)
  t895 = extract<55:48>(v12836)
  t896 = extract<47:40>(v12836)
  t897 = extract<39:32>(v12836)
  t898 = extract<31:24>(v12836)
  t899 = extract<23:16>(v12836)
  t900 = extract<15:8>(v12836)
  t901 = extract<63:56>(v12826)
  t902 = extract<55:48>(v12826)
  t903 = extract<47:40>(v12826)
  t904 = extract<39:32>(v12826)
  t905 = extract<31:24>(v12826)
  t906 = extract<23:16>(v12826)
  t907 = extract<15:8>(v12826)
  t908 = extract<63:56>(v13025)
  t909 = extract<55:48>(v13025)
  t910 = extract<47:40>(v13025)
  t911 = extract<39:32>(v13025)
  t912 = extract<31:24>(v13025)
  t913 = extract<23:16>(v13025)
  t914 = extract<15:8>(v13025)
  t915 = extract<63:56>(v13085)
  t916 = extract<55:48>(v13085)
  t917 = extract<47:40>(v13085)
  t918 = extract<39:32>(v13085)
  t919 = extract<31:24>(v13085)
  t920 = extract<23:16>(v13085)
  t921 = extract<15:8>(v13085)
  t922 = extract<63:56>(v13120)
  t923 = extract<55:48>(v13120)
  t924 = extract<47:40>(v13120)
  t925 = extract<39:32>(v13120)
  t926 = extract<31:24>(v13120)
  t927 = extract<23:16>(v13120)
  t928 = extract<15:8>(v13120)
  t929 = extract<63:56>(v13155)
  t930 = extract<55:48>(v13155)
  t931 = extract<47:40>(v13155)
  t932 = extract<39:32>(v13155)
  t933 = extract<31:24>(v13155)
  t934 = extract<23:16>(v13155)
  t935 = extract<15:8>(v13155)
  t936 = extract<63:56>(v13326)
  t937 = extract<55:48>(v13326)
  t938 = extract<47:40>(v13326)
  t939 = extract<39:32>(v13326)
  t940 = extract<31:24>(v13326)
  t941 = extract<23:16>(v13326)
  t942 = extract<15:8>(v13326)
  t943 = extract<63:56>(v13469)
  t944 = extract<55:48>(v13469)
  t945 = extract<47:40>(v13469)
  t946 = extract<39:32>(v13469)
  t947 = extract<31:24>(v13469)
  t948 = extract<23:16>(v13469)
  t949 = extract<15:8>(v13469)
  t950 = extract<63:56>(v13504)
  t951 = extract<55:48>(v13504)
  t952 = extract<47:40>(v13504)
  t953 = extract<39:32>(v13504)
  t954 = extract<31:24>(v13504)
  t955 = extract<23:16>(v13504)
  t956 = extract<15:8>(v13504)
  t957 = extract<63:56>(v13537)
  t958 = extract<55:48>(v13537)
  t959 = extract<47:40>(v13537)
  t960 = extract<39:32>(v13537)
  t961 = extract<31:24>(v13537)
  t962 = extract<23:16>(v13537)
  t963 = extract<15:8>(v13537)
  t964 = extract<63:56>(v13572)
  t965 = extract<55:48>(v13572)
  t966 = extract<47:40>(v13572)
  t967 = extract<39:32>(v13572)
  t968 = extract<31:24>(v13572)
  t969 = extract<23:16>(v13572)
  t970 = extract<15:8>(v13572)
  t971 = extract<63:56>(v13649)
  t972 = extract<55:48>(v13649)
  t973 = extract<47:40>(v13649)
  t974 = extract<39:32>(v13649)
  t975 = extract<31:24>(v13649)
  t976 = extract<23:16>(v13649)
  t977 = extract<15:8>(v13649)
  t978 = extract<63:56>(v13714)
  t979 = extract<55:48>(v13714)
  t980 = extract<47:40>(v13714)
  t981 = extract<39:32>(v13714)
  t982 = extract<31:24>(v13714)
  t983 = extract<23:16>(v13714)
  t984 = extract<15:8>(v13714)
  t985 = extract<63:56>(v13863)
  t986 = extract<55:48>(v13863)
  t987 = extract<47:40>(v13863)
  t988 = extract<39:32>(v13863)
  t989 = extract<31:24>(v13863)
  t990 = extract<23:16>(v13863)
  t991 = extract<15:8>(v13863)
  t992 = extract<63:56>(v13839)
  t993 = extract<55:48>(v13839)
  t994 = extract<47:40>(v13839)
  t995 = extract<39:32>(v13839)
  t996 = extract<31:24>(v13839)
  t997 = extract<23:16>(v13839)
  t998 = extract<15:8>(v13839)
  t999 = extract<63:56>(v13861)
  t1000 = extract<55:48>(v13861)
  t1001 = extract<47:40>(v13861)
  t1002 = extract<39:32>(v13861)
  t1003 = extract<31:24>(v13861)
  t1004 = extract<23:16>(v13861)
  t1005 = extract<15:8>(v13861)
  t1006 = extract<63:56>(v13837)
  t1007 = extract<55:48>(v13837)
  t1008 = extract<47:40>(v13837)
  t1009 = extract<39:32>(v13837)
  t1010 = extract<31:24>(v13837)
  t1011 = extract<23:16>(v13837)
  t1012 = extract<15:8>(v13837)
  t1013 = extract<63:56>(v13847)
  t1014 = extract<55:48>(v13847)
  t1015 = extract<47:40>(v13847)
  t1016 = extract<39:32>(v13847)
  t1017 = extract<31:24>(v13847)
  t1018 = extract<23:16>(v13847)
  t1019 = extract<15:8>(v13847)
  t1020 = extract<63:56>(v13879)
  t1021 = extract<55:48>(v13879)
  t1022 = extract<47:40>(v13879)
  t1023 = extract<39:32>(v13879)
  t1024 = extract<31:24>(v13879)
  t1025 = extract<23:16>(v13879)
  t1026 = extract<15:8>(v13879)
  t1027 = extract<63:56>(v13869)
  t1028 = extract<55:48>(v13869)
  t1029 = extract<47:40>(v13869)
  t1030 = extract<39:32>(v13869)
  t1031 = extract<31:24>(v13869)
  t1032 = extract<23:16>(v13869)
  t1033 = extract<15:8>(v13869)
  t1034 = extract<63:56>(v13877)
  t1035 = extract<55:48>(v13877)
  t1036 = extract<47:40>(v13877)
  t1037 = extract<39:32>(v13877)
  t1038 = extract<31:24>(v13877)
  t1039 = extract<23:16>(v13877)
  t1040 = extract<15:8>(v13877)
  t1041 = extract<63:56>(v13883)
  t1042 = extract<55:48>(v13883)
  t1043 = extract<47:40>(v13883)
  t1044 = extract<39:32>(v13883)
  t1045 = extract<31:24>(v13883)
  t1046 = extract<23:16>(v13883)
  t1047 = extract<15:8>(v13883)
  t1048 = extract<7:0>(v14184)
  t1049 = (0x2 * extract<7:0>(v14184))
  t1050 = (0x3 * extract<7:0>(v14184))
  t1051 = (0x4 * extract<7:0>(v14184))
  t1052 = (0x5 * extract<7:0>(v14184))
  t1053 = (0x6 * extract<7:0>(v14184))
  t1054 = (0x7 * extract<7:0>(v14184))
  t1055 = (0x8 * extract<7:0>(v14184))
  t1056 = (0x9 * extract<7:0>(v14184))
  t1057 = (0xa * extract<7:0>(v14184))
  t1058 = (0xb * extract<7:0>(v14184))
  t1059 = (0xc * extract<7:0>(v14184))
  t1060 = (0xd * extract<7:0>(v14184))
  t1061 = (0xe * extract<7:0>(v14184))
  t1062 = (0xf * extract<7:0>(v14184))
  t1063 = (0x10 * extract<7:0>(v14184))
  t1064 = (0x11 * extract<7:0>(v14184))
  t1065 = (0x12 * extract<7:0>(v14184))
  t1066 = (0x13 * extract<7:0>(v14184))
  t1067 = (0x14 * extract<7:0>(v14184))
  t1068 = (0x15 * extract<7:0>(v14184))
  t1069 = (0x16 * extract<7:0>(v14184))
  t1070 = (0x17 * extract<7:0>(v14184))
  t1071 = (0x18 * extract<7:0>(v14184))
  t1072 = (0x19 * extract<7:0>(v14184))
  t1073 = (0x1a * extract<7:0>(v14184))
  t1074 = (0x1b * extract<7:0>(v14184))
  t1075 = (0x1c * extract<7:0>(v14184))
  t1076 = (0x1d * extract<7:0>(v14184))
  t1077 = (0x1e * extract<7:0>(v14184))
  t1078 = (0x1f * extract<7:0>(v14184))
  t1079 = (0x20 * extract<7:0>(v14184))
  t1080 = (0x21 * extract<7:0>(v14184))
  t1081 = (0x22 * extract<7:0>(v14184))
  t1082 = (0x23 * extract<7:0>(v14184))
  t1083 = (0x24 * extract<7:0>(v14184))
  t1084 = (0x25 * extract<7:0>(v14184))
  t1085 = (0x26 * extract<7:0>(v14184))
  t1086 = (0x27 * extract<7:0>(v14184))
  t1087 = (0x28 * extract<7:0>(v14184))
  t1088 = (0x29 * extract<7:0>(v14184))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14014d39d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1425d8a2e: mov rbp, rsp
    rbp = v2770;

    // 0x1425d8a38: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x1425d8a40: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x1425d8a67: mov rdi, rcx
    rdi = v2822;

    // 0x1425d8a71: mov rdx, rcx
    rdx = v2826;

    // 0x1425d8a87: mov rdx, rax
    rdx = v2848;

    // 0x1425d8a8a: imul rdx, rdi
    rdx = v2856;

    // 0x1425d8a8e: mov r10, rdi
    r10 = v2824;

    // 0x1425d8b16: mov r11, qword ptr [r12 + 0xa8]
    r11 = v2315;

    // 0x1425d8b1e: sub rax, rsi
    rax = v2985;

    // 0x1425d8b25: mov r13, r9
    r13 = v2983;

    // 0x1425d8b28: add r15, rsi
    r15 = v3012;

    // 0x1425d8b2b: add r15, rax
    r15 = v3036;

    // 0x1425d8b3e: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8b51: mov rdx, rax
    rdx = v3081;

    // 0x1425d8b54: imul rdx, r10
    rdx = v3089;

    // 0x1425d8b85: sub rax, rdi
    rax = v3130;

    // 0x1425d8b88: add r9, rdi
    r9 = v3146;

    // 0x1425d8b8f: add r9, rax
    r9 = v3166;

    // 0x1425d8ba3: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8bb6: mov rdx, rax
    rdx = v3218;

    // 0x1425d8bb9: imul rdx, r10
    rdx = v3226;

    // 0x1425d8bea: sub rax, rdi
    rax = v3267;

    // 0x1425d8bed: add r9, rdi
    r9 = v3283;

    // 0x1425d8bf4: add r9, rax
    r9 = v3303;

    // 0x1425d8c40: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8c53: imul rsi, r10
    rsi = v3413;

    // 0x1425d8c6a: mov rdi, rsi
    rdi = v3425;

    // 0x1425d8c87: mov rsi, r8
    rsi = v2792;

    // 0x1425d8c97: sub rsi, rdx
    rsi = v3489;

    // 0x1425d8caa: add rdi, rdx
    rdi = v3519;

    // 0x1425d8cb5: add rdi, rax
    rdi = v3527;

    // 0x1425d8cc9: mov rdx, rcx
    rdx = v3061;

    // 0x1425d8cdc: mov rdx, rax
    rdx = v3590;

    // 0x1425d8cdf: imul rdx, r10
    rdx = v3598;

    // 0x1425d8d0a: mov rsi, r11
    rsi = v3020;

    // 0x1425d8d1b: sub rax, rdi
    rax = v3650;

    // 0x1425d8d1e: add r8, rdi
    r8 = v3679;

    // 0x1425d8d25: add r8, rax
    r8 = v3699;

    // 0x1425d8d49: imul rdx, r10
    rdx = v3749;

    // 0x1425d8d8b: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1425d8d9d: mov r9, rdi
    r9 = v3834;

    // 0x1425d8da0: xor r9, r13
    r9 = v3836;

    // 0x1425d8da7: mov rcx, r9
    rcx = v3847;

    // 0x1425d8dae: mov rax, r9
    rax = v3847;

    // 0x1425d8dd6: mov r9, rdi
    r9 = v3834;

    // 0x1425d8dd9: xor r9, rdx
    r9 = v3897;

    // 0x1425d8de0: mov rcx, r9
    rcx = v3908;

    // 0x1425d8de7: mov rsi, r9
    rsi = v3908;

    // 0x1425d8e09: mov r9, rdi
    r9 = v3834;

    // 0x1425d8e0c: xor r9, rdx
    r9 = v3966;

    // 0x1425d8e13: mov rcx, r9
    rcx = v3977;

    // 0x1425d8e1a: mov r13, r9
    r13 = v3977;

    // 0x1425d8e48: mov rax, qword ptr [rbp - 0x98]
    rax = v3373;

    // 0x1425d8e5d: mov rsi, qword ptr [rbp - 0x88]
    rsi = v3336;

    // 0x1425d8e6e: mov r9, rdi
    r9 = v3834;

    // 0x1425d8e8f: sub r9, rax
    r9 = v4094;

    // 0x1425d8e92: add rax, r13
    rax = v4052;

    // 0x1425d8e99: mov r13, qword ptr [rbp - 0x68]
    r13 = v3034;

    // 0x1425d8ea1: add r9, rax
    r9 = v4121;

    // 0x1425d8edb: or rdx, rcx
    rdx = v4008;

    // 0x1425d8ede: mov rcx, qword ptr [r12]
    rcx = v2710;

    // 0x1425d8ee9: mov rcx, qword ptr [r12 + 8]
    rcx = v2048;

    // 0x1425d8ef5: mov rcx, qword ptr [r12 + 0x30]
    rcx = v2050;

    // 0x1425d8f01: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x1425d8f09: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1425d8f18: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x1425d8f27: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1425d8f36: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1425d8f68: mov r12, rdi
    r12 = v3834;

    // 0x1425d8f6b: xor r12, rdx
    r12 = v4364;

    // 0x1425d8f72: mov rcx, r12
    rcx = v4386;

    // 0x1425d8f79: mov r15, r12
    r15 = v4386;

    // 0x1425d8f8d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v3178;

    // 0x1425d8fbb: mov rdx, qword ptr [rbp - 0x10]
    rdx = v3761;

    // 0x1425d8fc2: sub r8, r11
    r8 = v4482;

    // 0x1425d8fd2: imul r10, rcx
    r10 = v3878;

    // 0x1425d8fdd: add rdx, r11
    rdx = v4520;

    // 0x1425d8fe4: add rdx, rax
    rdx = v4528;

    // 0x1425d9026: mov r11, rbx
    r11 = v2794;

    // 0x1425d902c: sub rcx, rdx
    rcx = v4610;

    // 0x1425d9040: add rax, rdx
    rax = v4636;

    // 0x1425d9054: add rcx, rsi
    rcx = v4654;

    // 0x1425d9065: mov r10, qword ptr [rbp - 0x70]
    r10 = v4349;

    // 0x1425d9069: mov rsi, r10
    rsi = v4687;

    // 0x1425d906c: xor rsi, rax
    rsi = v4685;

    // 0x1425d9073: mov rcx, rsi
    rcx = v4698;

    // 0x1425d907a: mov rdx, rsi
    rdx = v4698;

    // 0x1425d908e: mov r8, r10
    r8 = v4687;

    // 0x1425d9091: mov rbx, r10
    rbx = v4687;

    // 0x1425d9094: xor r8, rdi
    r8 = v4727;

    // 0x1425d909b: mov rcx, r8
    rcx = v4740;

    // 0x1425d90a2: mov r10, r8
    r10 = v4740;

    // 0x1425d90d4: mov rdi, rbx
    rdi = v4731;

    // 0x1425d90d7: xor rdi, rsi
    rdi = v4808;

    // 0x1425d90de: mov rcx, rdi
    rcx = v4819;

    // 0x1425d90e5: mov r8, rdi
    r8 = v4819;

    // 0x1425d9110: mov r8, rbx
    r8 = v4731;

    // 0x1425d9113: xor r8, rdi
    r8 = v4875;

    // 0x1425d911a: mov rcx, r8
    rcx = v4886;

    // 0x1425d9121: mov r10, r8
    r10 = v4886;

    // 0x1425d9155: mov r8, rbx
    r8 = v4731;

    // 0x1425d9158: xor r8, rsi
    r8 = v4958;

    // 0x1425d915f: mov rcx, r8
    rcx = v4969;

    // 0x1425d9166: mov r10, r8
    r10 = v4969;

    // 0x1425d918c: mov rbx, rdx
    rbx = v5033;

    // 0x1425d9199: mov r8, r9
    r8 = v4293;

    // 0x1425d919c: xor r8, rdx
    r8 = t1;

    // 0x1425d919f: imul r8, rdx
    r8 = t2;

    // 0x1425d91a3: mov rcx, r8
    rcx = v5048;

    // 0x1425d91a6: shr rcx, 0x3c
    rcx = t3;

    // 0x1425d91aa: mov rsi, r8
    rsi = v5048;

    // 0x1425d91ad: shr rsi, 0x20
    rsi = t4;

    // 0x1425d91b1: shr rsi, cl
    rsi = t5;

    // 0x1425d91be: mov r10, qword ptr [rbp - 0x38]
    r10 = v3315;

    // 0x1425d91c2: mov r14, qword ptr [rbp - 0x48]
    r14 = v4121;

    // 0x1425d91d0: xor rsi, r8
    rsi = t6;

    // 0x1425d91d3: imul rsi, rdx
    rsi = t7;

    // 0x1425d91e1: mov r8, r9
    r8 = v4293;

    // 0x1425d91e4: xor r8, rdi
    r8 = t8;

    // 0x1425d91e7: imul r8, rdi
    r8 = t9;

    // 0x1425d91eb: mov rcx, r8
    rcx = v5134;

    // 0x1425d91ee: shr rcx, 0x3c
    rcx = t10;

    // 0x1425d91f2: mov rdx, r8
    rdx = v5134;

    // 0x1425d91f5: shr rdx, 0x20
    rdx = t11;

    // 0x1425d91f9: shr rdx, cl
    rdx = t12;

    // 0x1425d91fc: xor rdx, r8
    rdx = t13;

    // 0x1425d91ff: imul rdx, rdi
    rdx = t14;

    // 0x1425d9203: xor rdx, rsi
    rdx = t15;

    // 0x1425d9210: mov r8, r9
    r8 = v4293;

    // 0x1425d9213: xor r8, rdi
    r8 = t16;

    // 0x1425d9216: imul r8, rdi
    r8 = t17;

    // 0x1425d921a: mov rcx, r8
    rcx = v5192;

    // 0x1425d921d: shr rcx, 0x3c
    rcx = t18;

    // 0x1425d9221: mov r10, r8
    r10 = v5192;

    // 0x1425d9224: shr r10, 0x20
    r10 = t19;

    // 0x1425d9228: shr r10, cl
    r10 = t20;

    // 0x1425d9235: xor rcx, rdx
    rcx = t21;

    // 0x1425d9238: xor r10, r8
    r10 = t22;

    // 0x1425d923b: imul r10, rdi
    r10 = t23;

    // 0x1425d923f: xor r10, rsi
    r10 = t24;

    // 0x1425d924c: xor r8, r10
    r8 = t25;

    // 0x1425d924f: or r8, rcx
    r8 = t26;

    // 0x1425d925c: mov rdi, r9
    rdi = v4293;

    // 0x1425d925f: xor rdi, rdx
    rdi = t27;

    // 0x1425d9262: imul rdi, rdx
    rdi = t28;

    // 0x1425d9266: mov rcx, rdi
    rcx = v5275;

    // 0x1425d9269: shr rcx, 0x3c
    rcx = t29;

    // 0x1425d926d: mov r10, rdi
    r10 = v5275;

    // 0x1425d9270: shr r10, 0x20
    r10 = t30;

    // 0x1425d9274: shr r10, cl
    r10 = t31;

    // 0x1425d9277: xor r10, rdi
    r10 = t32;

    // 0x1425d927a: imul r10, rdx
    r10 = t33;

    // 0x1425d927e: xor r10, rsi
    r10 = t34;

    // 0x1425d928b: xor rcx, r10
    rcx = t35;

    // 0x1425d9295: mov rbx, r11
    rbx = v4608;

    // 0x1425d929f: mov r11, qword ptr [rbp - 0x50]
    r11 = v2862;

    // 0x1425d92b4: sub rdi, rax
    rdi = v5370;

    // 0x1425d92be: imul rdi, rdx
    rdi = v5380;

    // 0x1425d92c4: or rcx, r8
    rcx = t36;

    // 0x1425d92c7: sete dl
    rdx = t37;

    // 0x1425d92d4: mov r10, r9
    r10 = v4293;

    // 0x1425d92d7: xor r10, r8
    r10 = t38;

    // 0x1425d92da: imul r10, r8
    r10 = t39;

    // 0x1425d92de: mov rcx, r10
    rcx = v5419;

    // 0x1425d92e1: shr rcx, 0x3c
    rcx = t40;

    // 0x1425d92e5: mov r14, r10
    r14 = v5419;

    // 0x1425d92e8: shr r14, 0x20
    r14 = t41;

    // 0x1425d92ec: shr r14, cl
    r14 = t42;

    // 0x1425d92f9: mov r15, qword ptr [rbp - 0x40]
    r15 = v3550;

    // 0x1425d92fd: mov r13, qword ptr [rbp - 0xa8]
    r13 = v4146;

    // 0x1425d9308: and edx, r11d
    rdx = t43;

    // 0x1425d930f: xor r14, r10
    r14 = t44;

    // 0x1425d9312: imul r14, r8
    r14 = t45;

    // 0x1425d9316: xor r14, rsi
    r14 = t46;

    // 0x1425d9319: add rdi, rax
    rdi = v5388;

    // 0x1425d931c: sub r14, rdi
    r14 = t47;

    // 0x1425d9329: add r13, r14
    r13 = t48;

    // 0x1425d932c: imul r13, rdx
    r13 = t49;

    // 0x1425d9330: add r13, rdi
    r13 = t50;

    // 0x1425d933d: mov r15, r9
    r15 = v4293;

    // 0x1425d9340: mov rax, r9
    rax = v4293;

    // 0x1425d9343: xor rax, rdi
    rax = t51;

    // 0x1425d9346: imul rax, rdi
    rax = t52;

    // 0x1425d934a: mov rcx, rax
    rcx = v5553;

    // 0x1425d934d: shr rcx, 0x3c
    rcx = t53;

    // 0x1425d9351: mov rsi, rax
    rsi = v5553;

    // 0x1425d9354: shr rsi, 0x20
    rsi = t54;

    // 0x1425d9358: shr rsi, cl
    rsi = t55;

    // 0x1425d935b: xor rsi, rax
    rsi = t56;

    // 0x1425d9368: mov r10, r9
    r10 = v4293;

    // 0x1425d936b: xor r10, r8
    r10 = t57;

    // 0x1425d936e: imul r10, r8
    r10 = t58;

    // 0x1425d9372: mov rcx, r10
    rcx = v5600;

    // 0x1425d9375: shr rcx, 0x3c
    rcx = t59;

    // 0x1425d9379: mov rax, r10
    rax = v5600;

    // 0x1425d937c: shr rax, 0x20
    rax = t60;

    // 0x1425d9380: shr rax, cl
    rax = t61;

    // 0x1425d9383: imul rsi, rdi
    rsi = t62;

    // 0x1425d9387: xor rax, r10
    rax = t63;

    // 0x1425d938a: imul rax, r8
    rax = t64;

    // 0x1425d938e: xor rsi, rax
    rsi = t65;

    // 0x1425d939b: mov r8, r9
    r8 = v4293;

    // 0x1425d939e: xor r8, rdi
    r8 = t66;

    // 0x1425d93a1: imul r8, rdi
    r8 = t67;

    // 0x1425d93a5: mov rcx, r8
    rcx = v5662;

    // 0x1425d93a8: shr rcx, 0x3c
    rcx = t68;

    // 0x1425d93ac: mov r10, r8
    r10 = v5662;

    // 0x1425d93af: shr r10, 0x20
    r10 = t69;

    // 0x1425d93b3: shr r10, cl
    r10 = t70;

    // 0x1425d93c0: xor rcx, rsi
    rcx = t71;

    // 0x1425d93c3: xor r10, r8
    r10 = t72;

    // 0x1425d93c6: imul r10, rdi
    r10 = t73;

    // 0x1425d93ca: xor r10, rax
    r10 = t74;

    // 0x1425d93d7: xor rsi, r10
    rsi = t75;

    // 0x1425d93da: or rsi, rcx
    rsi = t76;

    // 0x1425d93e7: mov r8, r9
    r8 = v4293;

    // 0x1425d93ea: xor r8, rdi
    r8 = t77;

    // 0x1425d93ed: imul r8, rdi
    r8 = t78;

    // 0x1425d93f1: mov rcx, r8
    rcx = v5745;

    // 0x1425d93f4: shr rcx, 0x3c
    rcx = t79;

    // 0x1425d93f8: mov r10, r8
    r10 = v5745;

    // 0x1425d93fb: shr r10, 0x20
    r10 = t80;

    // 0x1425d93ff: shr r10, cl
    r10 = t81;

    // 0x1425d9402: xor r10, r8
    r10 = t82;

    // 0x1425d9405: imul r10, rdi
    r10 = t83;

    // 0x1425d9409: xor r10, rax
    r10 = t84;

    // 0x1425d9416: xor rcx, r10
    rcx = t85;

    // 0x1425d9419: mov r14, qword ptr [rbp - 0xb0]
    r14 = v2895;

    // 0x1425d9430: sub r10, r13
    r10 = t86;

    // 0x1425d9441: or rcx, rsi
    rcx = t87;

    // 0x1425d9444: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4167;

    // 0x1425d9448: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4210;

    // 0x1425d9453: sete dl
    rdx = t88;

    // 0x1425d9456: mov r9, rdx
    r9 = v5859;

    // 0x1425d9463: mov r11, r15
    r11 = v5542;

    // 0x1425d9466: xor r11, r8
    r11 = t89;

    // 0x1425d9469: imul r11, r8
    r11 = t90;

    // 0x1425d946d: mov rcx, r11
    rcx = v5874;

    // 0x1425d9470: shr rcx, 0x3c
    rcx = t91;

    // 0x1425d9474: mov rsi, r11
    rsi = v5874;

    // 0x1425d9477: shr rsi, 0x20
    rsi = t92;

    // 0x1425d947b: shr rsi, cl
    rsi = t93;

    // 0x1425d9488: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3711;

    // 0x1425d9496: xor rsi, r11
    rsi = t94;

    // 0x1425d9499: imul rsi, r8
    rsi = t95;

    // 0x1425d949d: xor rsi, rax
    rsi = t96;

    // 0x1425d94a0: sub rsi, r13
    rsi = t97;

    // 0x1425d94a3: sub rsi, r10
    rsi = v5950;

    // 0x1425d94b0: mov r14, qword ptr [rbp - 0xb8]
    r14 = v3834;

    // 0x1425d94b7: mov r11, r14
    r11 = v5968;

    // 0x1425d94ba: xor r11, r8
    r11 = v5966;

    // 0x1425d94c1: mov rcx, r11
    rcx = v5979;

    // 0x1425d94c8: mov rdx, r11
    rdx = v5979;

    // 0x1425d94dc: add rdi, rsi
    rdi = t98;

    // 0x1425d94f0: mov r8, r14
    r8 = v5968;

    // 0x1425d94f3: xor r8, rsi
    r8 = v6029;

    // 0x1425d94fa: mov rcx, r8
    rcx = v6040;

    // 0x1425d9501: mov r11, r8
    r11 = v6040;

    // 0x1425d9539: mov r12, r14
    r12 = v5968;

    // 0x1425d953c: xor r12, r11
    r12 = v6120;

    // 0x1425d9543: mov rcx, r12
    rcx = v6131;

    // 0x1425d954a: mov rsi, r12
    rsi = v6131;

    // 0x1425d955e: mov rax, qword ptr [rbp - 0x10]
    rax = v4540;

    // 0x1425d9562: mov r9, qword ptr [rbp - 0x20]
    r9 = v4666;

    // 0x1425d957e: mov rax, r14
    rax = v5968;

    // 0x1425d9581: xor rax, r11
    rax = v6195;

    // 0x1425d9588: mov rcx, rax
    rcx = v6206;

    // 0x1425d958f: mov r12, rax
    r12 = v6206;

    // 0x1425d95cc: mov rax, qword ptr [rbp - 0x68]
    rax = v3034;

    // 0x1425d95d2: mov r8, rcx
    r8 = v6307;

    // 0x1425d95d9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4462;

    // 0x1425d95ed: mov rax, r14
    rax = v5968;

    // 0x1425d95f0: xor rax, rdx
    rax = v6347;

    // 0x1425d95f7: mov rcx, rax
    rcx = v6358;

    // 0x1425d95fe: mov rbx, rax
    rbx = v6358;

    // 0x1425d9617: add rdx, r13
    rdx = v5532;

    // 0x1425d961a: mov rcx, rbx
    rcx = v6398;

    // 0x1425d961d: sub rcx, r13
    rcx = t99;

    // 0x1425d9620: sub rcx, r10
    rcx = v6417;

    // 0x1425d9623: sub rcx, rdi
    rcx = v6425;

    // 0x1425d9630: sub rdi, rdx
    rdi = t100;

    // 0x1425d9637: sub rcx, rdi
    rcx = v6433;

    // 0x1425d9644: add r8, rcx
    r8 = t101;

    // 0x1425d9647: add rdx, qword ptr [rbp - 0x90]
    rdx = t102;

    // 0x1425d964e: add rdx, rdi
    rdx = v6473;

    // 0x1425d965b: add rax, rdx
    rax = t103;

    // 0x1425d9662: add rax, r8
    rax = v6491;

    // 0x1425d9669: mov r8, qword ptr [rbp - 0x40]
    r8 = v5466;

    // 0x1425d966d: or r8, qword ptr [rbp - 0x38]
    r8 = t104;

    // 0x1425d9671: or r8, qword ptr [rbp - 0x48]
    r8 = v6524;

    // 0x1425d967f: mov rcx, r15
    rcx = v5542;

    // 0x1425d9682: and rdx, r15
    rdx = t105;

    // 0x1425d9685: add rdx, rdx
    rdx = t106;

    // 0x1425d9692: add rdi, r15
    rdi = t107;

    // 0x1425d9695: mov r12, rdi
    r12 = v6559;

    // 0x1425d9698: sub rdi, rdx
    rdi = t108;

    // 0x1425d969b: mov r14, qword ptr [rbp - 0xa0]
    r14 = v4608;

    // 0x1425d96aa: mov rax, qword ptr [rbp - 0xc0]
    rax = v4267;

    // 0x1425d96b1: mov r11, qword ptr [rbp - 0x70]
    r11 = v4349;

    // 0x1425d96b5: sub rax, r11
    rax = v6590;

    // 0x1425d96bc: and r10d, r8d
    r10 = t109;

    // 0x1425d96bf: and r10d, 1
    r10 = t110;

    // 0x1425d96c3: mov r15, qword ptr [rbp - 0x28]
    r15 = v5914;

    // 0x1425d96c7: or r10d, r15d
    r10 = t110;

    // 0x1425d96ca: imul r10, rax
    r10 = t111;

    // 0x1425d96d8: mov r13, rcx
    r13 = v6540;

    // 0x1425d96db: and r13, rdx
    r13 = t112;

    // 0x1425d96de: and r12, rdx
    r12 = t113;

    // 0x1425d96e1: mov r9, rcx
    r9 = v6540;

    // 0x1425d96e4: shr r9, 0x24
    r9 = t114;

    // 0x1425d96e8: shr rcx, 0x23
    rcx = t115;

    // 0x1425d96ec: and ecx, 0x7b2d183
    rcx = t116;

    // 0x1425d96f5: adc r9d, 0
    r9 = t117;

    // 0x1425d96f9: and rdi, rdx
    rdi = t118;

    // 0x1425d96ff: sbb r9d, ecx
    r9 = t119;

    // 0x1425d9702: add r9d, 0x3d968c1
    r9 = t120;

    // 0x1425d9709: shl r9, 0x24
    r9 = t121;

    // 0x1425d970d: sub rdi, r11
    rdi = v6692;

    // 0x1425d9710: add rdi, r9
    rdi = t122;

    // 0x1425d9713: lea rdx, [r10 + r11]
    rdx = v6629;

    // 0x1425d9717: sub rdi, r10
    rdi = t123;

    // 0x1425d971a: sub rax, r10
    rax = t124;

    // 0x1425d971d: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6307;

    // 0x1425d9725: add rdx, rdi
    rdx = v6748;

    // 0x1425d9728: sub rax, rdi
    rax = v6758;

    // 0x1425d9730: add rax, rdx
    rax = v6772;

    // 0x1425d9733: mov rdx, qword ptr [rbp - 0x80]
    rdx = v2673;

    // 0x1425d9737: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6503;

    // 0x1425d9759: mov r10, qword ptr [rbp - 0xc8]
    r10 = v4280;

    // 0x1425d9760: imul r9, r10
    r9 = t125;

    // 0x1425d9764: mov rax, qword ptr [rbp - 0x60]
    rax = v2792;

    // 0x1425d976c: sub r10, r13
    r10 = t126;

    // 0x1425d9779: add r10, rdx
    r10 = t127;

    // 0x1425d977c: mov r12, r8
    r12 = v6531;

    // 0x1425d977f: imul r12, r10
    r12 = t128;

    // 0x1425d9790: add rdi, r12
    rdi = t129;

    // 0x1425d9793: sub rax, rdi
    rax = t130;

    // 0x1425d97a0: add rcx, rax
    rcx = t131;

    // 0x1425d97a3: mov r11, qword ptr [rbp - 0x50]
    r11 = v5822;

    // 0x1425d97ab: mov rdi, rsi
    rdi = v6766;

    // 0x1425d97ae: or rdi, r15
    rdi = v6620;

    // 0x1425d97b1: sub r10, rcx
    r10 = v6857;

    // 0x1425d97b4: sub r10, r12
    r10 = t132;

    // 0x1425d97bb: sub r9, r13
    r9 = t133;

    // 0x1425d97be: sub r9, rcx
    r9 = v6941;

    // 0x1425d97c1: sub r9, r12
    r9 = t134;

    // 0x1425d97c4: sub r9, r10
    r9 = v6957;

    // 0x1425d97c7: add r9, rdx
    r9 = t135;

    // 0x1425d97ca: add r12, r13
    r12 = t136;

    // 0x1425d97cd: add r12, rcx
    r12 = v6981;

    // 0x1425d97d0: add r12, r10
    r12 = v6989;

    // 0x1425d97dd: add rax, r12
    rax = t137;

    // 0x1425d97e0: mov rdx, qword ptr [rbp - 0x18]
    rdx = v6329;

    // 0x1425d97e8: add rax, r9
    rax = v7007;

    // 0x1425d97eb: mov rsi, qword ptr [rbp - 0x80]
    rsi = v2673;

    // 0x1425d9800: mov rax, qword ptr [rbp - 0xd0]
    rax = v4295;

    // 0x1425d9807: sub rax, r10
    rax = t138;

    // 0x1425d9814: add r9, rax
    r9 = t139;

    // 0x1425d9817: mov r12, r8
    r12 = v6531;

    // 0x1425d981a: imul r12, r9
    r12 = t140;

    // 0x1425d982e: sub rax, r12
    rax = t141;

    // 0x1425d983b: add rcx, rax
    rcx = t142;

    // 0x1425d983e: sub r9, r12
    r9 = t143;

    // 0x1425d9841: add r12, r10
    r12 = t144;

    // 0x1425d9844: mov r15, r11
    r15 = v6906;

    // 0x1425d984b: sub r9, rcx
    r9 = v7112;

    // 0x1425d984e: add r12, rcx
    r12 = v7120;

    // 0x1425d985b: add rax, r12
    rax = t145;

    // 0x1425d985e: or rdi, rdx
    rdi = v7015;

    // 0x1425d9861: mov r12, rdx
    r12 = v7015;

    // 0x1425d9868: add rax, r9
    rax = v7152;

    // 0x1425d9872: mov rax, r8
    rax = v6531;

    // 0x1425d9875: mov r9, qword ptr [rbp - 0xe0]
    r9 = v4094;

    // 0x1425d987c: imul rax, r9
    rax = t146;

    // 0x1425d9880: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3373;

    // 0x1425d9887: mov rcx, rdx
    rcx = v7200;

    // 0x1425d988a: sub rcx, rax
    rcx = t147;

    // 0x1425d9891: sub r9, rax
    r9 = t148;

    // 0x1425d9894: sub r9, rcx
    r9 = v7216;

    // 0x1425d9897: mov r10, qword ptr [rbp - 0xe8]
    r10 = v4052;

    // 0x1425d989e: add rax, r10
    rax = t149;

    // 0x1425d98a1: add rax, rcx
    rax = v7234;

    // 0x1425d98a8: add rax, r9
    rax = v7242;

    // 0x1425d98bf: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4308;

    // 0x1425d98c6: sub rcx, r9
    rcx = t150;

    // 0x1425d98d3: add rax, rcx
    rax = t151;

    // 0x1425d98e0: mov r11, qword ptr [rbp - 0x58]
    r11 = v6107;

    // 0x1425d98e7: or r11, qword ptr [rbp - 0x100]
    r11 = v2953;

    // 0x1425d98ee: mov rcx, r12
    rcx = v7167;

    // 0x1425d98f1: or r11, r12
    r11 = v7328;

    // 0x1425d98f4: imul r11, rax
    r11 = v7294;

    // 0x1425d9905: add rax, r11
    rax = t152;

    // 0x1425d9908: mov r12, rsi
    r12 = v7029;

    // 0x1425d991c: mov r14, qword ptr [rbp - 0xf0]
    r14 = v4321;

    // 0x1425d9923: imul rax, r14
    rax = t153;

    // 0x1425d992b: mov r9, rcx
    r9 = v7335;

    // 0x1425d992e: add rax, r14
    rax = v7381;

    // 0x1425d9938: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v4334;

    // 0x1425d993f: sub rcx, qword ptr [rbp - 0x88]
    rcx = t154;

    // 0x1425d9950: add rcx, rax
    rcx = t155;

    // 0x1425d9953: imul r8, rcx
    r8 = t156;

    // 0x1425d9957: mov rax, rdx
    rax = v7200;

    // 0x1425d995a: sub rax, r8
    rax = t157;

    // 0x1425d9961: sub rcx, r8
    rcx = t158;

    // 0x1425d9964: sub rcx, rax
    rcx = v7450;

    // 0x1425d996b: add r8, r10
    r8 = t159;

    // 0x1425d996e: add r8, rax
    r8 = v7470;

    // 0x1425d9971: add r8, rcx
    r8 = v7478;

    // 0x1425d999d: add rcx, rax
    rcx = v7517;

    // 0x1425d99a7: mov r10, qword ptr [rbp - 0x38]
    r10 = v5352;

    // 0x1425d99ab: mov rax, r10
    rax = v7548;

    // 0x1425d99b8: imul r10, rcx
    r10 = v7552;

    // 0x1425d99c9: imul rsi, qword ptr [rbp - 0x40]
    rsi = t160;

    // 0x1425d99ce: sub r10, rsi
    r10 = t161;

    // 0x1425d99db: add rdi, r10
    rdi = t162;

    // 0x1425d99e2: sub r10, rdi
    r10 = v7572;

    // 0x1425d99e5: mov rcx, r10
    rcx = v7594;

    // 0x1425d99ed: sub r10, rcx
    r10 = v7594;

    // 0x1425d99fa: add rdx, r10
    rdx = t163;

    // 0x1425d9a0c: imul rax, r8
    rax = v7630;

    // 0x1425d9a10: sub r10, rdx
    r10 = v7608;

    // 0x1425d9a13: add r10, r8
    r10 = t164;

    // 0x1425d9a1e: add rax, rsi
    rax = t165;

    // 0x1425d9a21: add rax, rdi
    rax = v7664;

    // 0x1425d9a24: add rax, rcx
    rax = v7672;

    // 0x1425d9a27: add rax, rdx
    rax = v7680;

    // 0x1425d9a2a: add rax, r10
    rax = v7688;

    // 0x1425d9a37: add rcx, rax
    rcx = t166;

    // 0x1425d9a3a: add rcx, qword ptr [rbp - 0x10]
    rcx = t167;

    // 0x1425d9a45: pop rbp
    rbp = v2057;

    // 0x1422b4168: mov rbp, rsp
    rbp = v7735;

    // 0x1422b4172: mov rax, qword ptr [r12]
    rax = v6802;

    // 0x1422b417a: mov rax, qword ptr [r12 + 8]
    rax = v6792;

    // 0x1422b4186: mov rax, qword ptr [r12 + 0x30]
    rax = v7021;

    // 0x1422b4192: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1422b419a: mov r15, qword ptr [r12 + 0x198]
    r15 = v7529;

    // 0x1422b41db: mov rdx, rcx
    rdx = v7844;

    // 0x1422b41ee: imul rdi, r14
    rdi = v7864;

    // 0x1422b4225: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2054;

    // 0x1422b4231: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x1422b4240: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2390;

    // 0x1422b424c: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v7173;

    // 0x1422b425b: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7254;

    // 0x1422b426a: mov rax, qword ptr [r12 + 0x100]
    rax = v7358;

    // 0x1422b4276: mov r8, qword ptr [r12 + 0x120]
    r8 = v2057;

    // 0x1422b4285: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1422b4294: mov r8, qword ptr [r12 + 0x158]
    r8 = v7393;

    // 0x1422b42a3: mov r8, qword ptr [r12 + 0x170]
    r8 = v7486;

    // 0x1422b42cd: mov rdi, rcx
    rdi = v7844;

    // 0x1422b42e0: imul r8, r14
    r8 = v8099;

    // 0x1422b42f4: mov rsi, qword ptr [rdi + rsi]
    rsi = v7903;

    // 0x1422b430c: mov rdi, rcx
    rdi = v7844;

    // 0x1422b431f: imul r8, r14
    r8 = v8163;

    // 0x1422b4333: mov rsi, qword ptr [rdi + rsi]
    rsi = v7903;

    // 0x1422b434b: mov rdi, rcx
    rdi = v7844;

    // 0x1422b435e: imul r8, r14
    r8 = v8227;

    // 0x1422b4372: mov rsi, qword ptr [rdi + rsi]
    rsi = v7903;

    // 0x1422b438a: mov rdi, rcx
    rdi = v7844;

    // 0x1422b439d: imul r8, r14
    r8 = v8291;

    // 0x1422b43b1: mov rsi, qword ptr [rdi + rsi]
    rsi = v7903;

    // 0x1422b43c9: mov rdi, rcx
    rdi = v7844;

    // 0x1422b43dc: imul r8, r14
    r8 = v8355;

    // 0x1422b43f0: mov rsi, qword ptr [rdi + rsi]
    rsi = v7903;

    // 0x1422b4408: mov rdi, rcx
    rdi = v7844;

    // 0x1422b441b: imul r8, r14
    r8 = v8419;

    // 0x1422b442f: mov rsi, qword ptr [rdi + rsi]
    rsi = v7903;

    // 0x1422b4454: mov rdi, r11
    rdi = v7961;

    // 0x1422b446d: imul r9, r14
    r9 = v8508;

    // 0x1422b447e: setb dl
    rdx = t168;

    // 0x1422b4497: mov r11, rcx
    r11 = v7844;

    // 0x1422b44d6: sub r11, r10
    r11 = v8621;

    // 0x1422b44e9: add r8, r10
    r8 = v8647;

    // 0x1422b44f0: add r8, rsi
    r8 = v8655;

    // 0x1422b4508: mov r12, r13
    r12 = v7796;

    // 0x1422b4549: mov r11, r14
    r11 = v7840;

    // 0x1422b4550: imul rdi, r14
    rdi = v8721;

    // 0x1422b4554: mov rsi, r12
    rsi = v8694;

    // 0x1422b4574: mov r9, rax
    r9 = v8549;

    // 0x1422b4577: add rdi, r8
    rdi = v8800;

    // 0x1422b457a: sub r10, r8
    r10 = v8792;

    // 0x1422b4597: mov r14, qword ptr [rbp - 0x60]
    r14 = v7961;

    // 0x1422b459b: mov rax, qword ptr [rbp - 0x30]
    rax = v8000;

    // 0x1422b459f: sub rax, r14
    rax = t169;

    // 0x1422b45a2: sub rax, r8
    rax = t170;

    // 0x1422b45af: add r10, rax
    r10 = t171;

    // 0x1422b45b2: or dl, bl
    rdx = t168;

    // 0x1422b45b7: imul r10, rdx
    r10 = v8871;

    // 0x1422b45cb: add rdx, r10
    rdx = t172;

    // 0x1422b460d: imul rdx, r11
    rdx = v8952;

    // 0x1422b4611: mov rsi, r12
    rsi = v8694;

    // 0x1422b4631: mov rax, r9
    rax = v8812;

    // 0x1422b463c: add rdx, rdi
    rdx = v9020;

    // 0x1422b463f: sub r8, rdi
    r8 = v9010;

    // 0x1422b466f: mov r11, r8
    r11 = v9073;

    // 0x1422b46ab: mov rdi, r9
    rdi = v9147;

    // 0x1422b46ae: sub rdi, r8
    rdi = v9170;

    // 0x1422b46d1: add r8, rax
    r8 = v9197;

    // 0x1422b46d4: add r8, rdi
    r8 = v9191;

    // 0x1422b4739: mov r10, qword ptr [rbp - 0x20]
    r10 = v7840;

    // 0x1422b473d: imul rbx, r10
    rbx = v9319;

    // 0x1422b4741: mov rax, r12
    rax = v8694;

    // 0x1422b4761: mov r13, qword ptr [rbp - 0x38]
    r13 = v8812;

    // 0x1422b4769: add rbx, rsi
    rbx = v9389;

    // 0x1422b476c: sub rdi, rsi
    rdi = v9379;

    // 0x1422b47ab: mov rax, qword ptr [rbp - 0x30]
    rax = v9147;

    // 0x1422b47af: sub rax, r11
    rax = v9482;

    // 0x1422b47b2: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8594;

    // 0x1422b47ba: add r11, qword ptr [rbp - 0x50]
    r11 = v9197;

    // 0x1422b47be: add r11, rax
    r11 = v9494;

    // 0x1422b47db: sub rdx, rcx
    rdx = v9284;

    // 0x1422b47eb: add r9, rcx
    r9 = v9292;

    // 0x1422b47f2: add r9, rax
    r9 = v9557;

    // 0x1422b4816: imul rcx, r10
    rcx = v9607;

    // 0x1422b4855: add rdx, rcx
    rdx = v9621;

    // 0x1422b485f: sub rax, rcx
    rax = v9673;

    // 0x1422b4878: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7987;

    // 0x1422b487f: mov r14, rdi
    r14 = v9735;

    // 0x1422b4882: and r14, rcx
    r14 = t173;

    // 0x1422b4885: mov rax, rdi
    rax = v9735;

    // 0x1422b4888: shr rax, 0x19
    rax = t174;

    // 0x1422b488c: and rax, rcx
    rax = t175;

    // 0x1422b488f: imul rdx, rax, 0x14e3889
    rdx = t176;

    // 0x1422b4896: mov r10, rdx
    r10 = v9762;

    // 0x1422b4899: shl r10, 0x19
    r10 = t177;

    // 0x1422b489d: imul r9, r14, 0xaedb86
    r9 = t178;

    // 0x1422b48a4: mov rsi, r9
    rsi = v9775;

    // 0x1422b48a7: shl rsi, 0x19
    rsi = t179;

    // 0x1422b48ab: imul rcx, r14, 0x14e3889
    rcx = t180;

    // 0x1422b48b6: add rsi, rcx
    rsi = t181;

    // 0x1422b48b9: mov r8, rsi
    r8 = v9803;

    // 0x1422b48bc: add rsi, r10
    rsi = t182;

    // 0x1422b48c9: and r8, r10
    r8 = t183;

    // 0x1422b48cc: and r10, rsi
    r10 = t184;

    // 0x1422b48d9: mov rcx, rsi
    rcx = v9813;

    // 0x1422b48dc: and rcx, r12
    rcx = t185;

    // 0x1422b48df: mov r13, rsi
    r13 = v9813;

    // 0x1422b48e2: add rsi, r12
    rsi = t186;

    // 0x1422b48e5: add rcx, rcx
    rcx = t187;

    // 0x1422b48e8: mov r12, rsi
    r12 = v9850;

    // 0x1422b48eb: sub rsi, rcx
    rsi = t188;

    // 0x1422b48ee: imul ecx, r14d, 0x17f6
    rcx = t189;

    // 0x1422b48f5: imul eax, eax, 0xaedb86
    rax = t190;

    // 0x1422b48fb: add eax, ecx
    rax = t191;

    // 0x1422b48fd: shr rdx, 0x19
    rdx = t192;

    // 0x1422b4901: add edx, eax
    rdx = t193;

    // 0x1422b4903: shr r9, 0x19
    r9 = t194;

    // 0x1422b4907: shr rdi, 0x32
    rdi = t195;

    // 0x1422b490b: imul ecx, edi, 0x14e3889
    rcx = t196;

    // 0x1422b4911: add ecx, r9d
    rcx = t197;

    // 0x1422b4914: add ecx, edx
    rcx = t198;

    // 0x1422b4916: mov rax, qword ptr [rbp - 0x10]
    rax = v8594;

    // 0x1422b491a: mov rdi, qword ptr [rbp - 0x90]
    rdi = v9421;

    // 0x1422b4936: mov r14, qword ptr [rbp - 0xe8]
    r14 = v8013;

    // 0x1422b493d: sub r14d, edx
    r14 = t199;

    // 0x1422b4940: add r14d, 0x56d1c8d
    r14 = t200;

    // 0x1422b494b: mov rdx, qword ptr [rbp - 8]
    rdx = v9714;

    // 0x1422b496e: and r13, r9
    r13 = t201;

    // 0x1422b4971: and r12, r9
    r12 = t202;

    // 0x1422b4974: mov r15, r10
    r15 = v9830;

    // 0x1422b4977: shr r15, 0x29
    r15 = t203;

    // 0x1422b4981: seta al
    rax = t204;

    // 0x1422b498b: adc eax, ecx
    rax = t205;

    // 0x1422b498d: and rsi, r9
    rsi = t206;

    // 0x1422b4990: mov ecx, eax
    rcx = t205;

    // 0x1422b4992: shl ecx, 9
    rcx = t207;

    // 0x1422b499a: seta dil
    rdi = t208;

    // 0x1422b499e: shr r10, 0x28
    r10 = t209;

    // 0x1422b49a2: shl eax, 0xa
    rax = t210;

    // 0x1422b49a5: or r10d, eax
    r10 = t211;

    // 0x1422b49a8: and r10d, 0x349432
    r10 = t212;

    // 0x1422b49af: or r10d, edi
    r10 = t213;

    // 0x1422b49b5: adc r15d, ecx
    r15 = t214;

    // 0x1422b49b8: sub r15d, r10d
    r15 = t215;

    // 0x1422b49bb: add r15d, 0x5a4a19
    r15 = t216;

    // 0x1422b49c2: shl r15, 0x29
    r15 = t217;

    // 0x1422b49c6: or r15, rsi
    r15 = t218;

    // 0x1422b49d0: mov rax, qword ptr [rbp - 0x60]
    rax = v7961;

    // 0x1422b49d8: mov rax, r15
    rax = v10222;

    // 0x1422b49db: sub rax, rcx
    rax = t219;

    // 0x1422b49e8: add rsi, rax
    rsi = t220;

    // 0x1422b49fc: mov r15, qword ptr [rbp - 0x38]
    r15 = v8812;

    // 0x1422b4a04: sub rdi, rsi
    rdi = v10273;

    // 0x1422b4a14: add rsi, rcx
    rsi = v10242;

    // 0x1422b4a2e: mov r11, qword ptr [rbp - 0xb8]
    r11 = v8039;

    // 0x1422b4a35: imul rcx, r11
    rcx = t221;

    // 0x1422b4a43: mov rsi, rcx
    rsi = v10327;

    // 0x1422b4a46: mov rdi, rcx
    rdi = v10327;

    // 0x1422b4a49: xor rsi, rdx
    rsi = t222;

    // 0x1422b4a4c: imul rsi, rdx
    rsi = t223;

    // 0x1422b4a50: mov rcx, rsi
    rcx = v10344;

    // 0x1422b4a53: shr rcx, 0x3c
    rcx = t224;

    // 0x1422b4a57: mov r10, rsi
    r10 = v10344;

    // 0x1422b4a5a: shr r10, 0x20
    r10 = t225;

    // 0x1422b4a5e: shr r10, cl
    r10 = t226;

    // 0x1422b4a66: add r8, rax
    r8 = v10315;

    // 0x1422b4a69: xor r10, rsi
    r10 = t227;

    // 0x1422b4a6c: imul r10, rdx
    r10 = t228;

    // 0x1422b4a70: mov rax, rdi
    rax = v10335;

    // 0x1422b4a7d: xor rax, rsi
    rax = t229;

    // 0x1422b4a80: imul rax, rsi
    rax = t230;

    // 0x1422b4a84: mov rcx, rax
    rcx = v10407;

    // 0x1422b4a87: shr rcx, 0x3c
    rcx = t231;

    // 0x1422b4a8b: mov rdx, rax
    rdx = v10407;

    // 0x1422b4a8e: shr rdx, 0x20
    rdx = t232;

    // 0x1422b4a92: shr rdx, cl
    rdx = t233;

    // 0x1422b4a95: xor rdx, rax
    rdx = t234;

    // 0x1422b4a98: imul rdx, rsi
    rdx = t235;

    // 0x1422b4a9c: xor rdx, r10
    rdx = t236;

    // 0x1422b4a9f: mov rsi, rdi
    rsi = v10335;

    // 0x1422b4aa2: mov r9, rdi
    r9 = v10335;

    // 0x1422b4aaf: xor rsi, rdi
    rsi = t237;

    // 0x1422b4ab2: imul rsi, rdi
    rsi = t238;

    // 0x1422b4ab6: mov rcx, rsi
    rcx = v10467;

    // 0x1422b4ab9: shr rcx, 0x3c
    rcx = t239;

    // 0x1422b4abd: mov rax, rsi
    rax = v10467;

    // 0x1422b4ac0: shr rax, 0x20
    rax = t240;

    // 0x1422b4ac4: shr rax, cl
    rax = t241;

    // 0x1422b4ad1: add rbx, rdx
    rbx = t242;

    // 0x1422b4ad4: xor rax, rsi
    rax = t243;

    // 0x1422b4ad7: imul rax, rdi
    rax = t244;

    // 0x1422b4adb: xor rax, r10
    rax = t245;

    // 0x1422b4ade: mov rdx, r9
    rdx = v10456;

    // 0x1422b4aef: xor rdx, rsi
    rdx = t246;

    // 0x1422b4af2: imul rdx, rsi
    rdx = t247;

    // 0x1422b4af6: mov rcx, rdx
    rcx = v10546;

    // 0x1422b4af9: shr rcx, 0x3c
    rcx = t248;

    // 0x1422b4afd: mov rdi, rdx
    rdi = v10546;

    // 0x1422b4b00: shr rdi, 0x20
    rdi = t249;

    // 0x1422b4b04: shr rdi, cl
    rdi = t250;

    // 0x1422b4b11: xor rcx, rax
    rcx = t251;

    // 0x1422b4b14: xor rdi, rdx
    rdi = t252;

    // 0x1422b4b17: imul rdi, rsi
    rdi = t253;

    // 0x1422b4b1b: xor rdi, r10
    rdi = t254;

    // 0x1422b4b28: xor rdx, rdi
    rdx = t255;

    // 0x1422b4b2d: or rdx, rcx
    rdx = t256;

    // 0x1422b4b30: mov rcx, qword ptr [rbp - 0x80]
    rcx = v9969;

    // 0x1422b4b3c: sete al
    rax = t257;

    // 0x1422b4b3f: mov rsi, r9
    rsi = v10456;

    // 0x1422b4b4c: xor rsi, rdi
    rsi = t258;

    // 0x1422b4b4f: imul rsi, rdi
    rsi = t259;

    // 0x1422b4b53: mov rcx, rsi
    rcx = v10642;

    // 0x1422b4b56: shr rcx, 0x3c
    rcx = t260;

    // 0x1422b4b5a: mov r9, rsi
    r9 = v10642;

    // 0x1422b4b5d: shr r9, 0x20
    r9 = t261;

    // 0x1422b4b61: shr r9, cl
    r9 = t262;

    // 0x1422b4b6e: mov r14, qword ptr [rbp - 0x40]
    r14 = v9569;

    // 0x1422b4b76: mov rcx, qword ptr [rbp - 0x88]
    rcx = v9685;

    // 0x1422b4b7d: mov rdx, qword ptr [rbp - 8]
    rdx = v10013;

    // 0x1422b4b85: xor r9, rsi
    r9 = t263;

    // 0x1422b4b88: imul r9, rdi
    r9 = t264;

    // 0x1422b4b8c: xor r9, r10
    r9 = t265;

    // 0x1422b4b9f: sete r12b
    r12 = t266;

    // 0x1422b4ba3: and r12d, eax
    r12 = t267;

    // 0x1422b4ba6: imul r12, rbx
    r12 = t268;

    // 0x1422b4bb4: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7948;

    // 0x1422b4bbb: mov rdi, rdx
    rdi = v10748;

    // 0x1422b4bbe: xor rdi, rsi
    rdi = t269;

    // 0x1422b4bc1: imul rdi, rsi
    rdi = t270;

    // 0x1422b4bc5: mov rcx, rdi
    rcx = v10759;

    // 0x1422b4bc8: shr rcx, 0x3c
    rcx = t271;

    // 0x1422b4bcc: mov rax, rdi
    rax = v10759;

    // 0x1422b4bcf: shr rax, 0x20
    rax = t272;

    // 0x1422b4bd3: shr rax, cl
    rax = t273;

    // 0x1422b4bd6: xor rax, rdi
    rax = t274;

    // 0x1422b4be3: mov r9, rdx
    r9 = v10748;

    // 0x1422b4be6: xor r9, r8
    r9 = t275;

    // 0x1422b4be9: imul r9, r8
    r9 = t276;

    // 0x1422b4bed: mov rcx, r9
    rcx = v10806;

    // 0x1422b4bf0: shr rcx, 0x3c
    rcx = t277;

    // 0x1422b4bf4: mov rdi, r9
    rdi = v10806;

    // 0x1422b4bf7: shr rdi, 0x20
    rdi = t278;

    // 0x1422b4bfb: shr rdi, cl
    rdi = t279;

    // 0x1422b4bfe: imul rax, rsi
    rax = t280;

    // 0x1422b4c02: xor rdi, r9
    rdi = t281;

    // 0x1422b4c05: imul rdi, r8
    rdi = t282;

    // 0x1422b4c09: xor rax, rdi
    rax = t283;

    // 0x1422b4c16: mov r8, rdx
    r8 = v10748;

    // 0x1422b4c19: xor r8, rsi
    r8 = t284;

    // 0x1422b4c1c: imul r8, rsi
    r8 = t285;

    // 0x1422b4c20: mov rcx, r8
    rcx = v10868;

    // 0x1422b4c23: shr rcx, 0x3c
    rcx = t286;

    // 0x1422b4c27: mov r9, r8
    r9 = v10868;

    // 0x1422b4c2a: shr r9, 0x20
    r9 = t287;

    // 0x1422b4c2e: shr r9, cl
    r9 = t288;

    // 0x1422b4c3b: xor rcx, rax
    rcx = t289;

    // 0x1422b4c3e: xor r9, r8
    r9 = t290;

    // 0x1422b4c41: imul r9, rsi
    r9 = t291;

    // 0x1422b4c45: xor r9, rdi
    r9 = t292;

    // 0x1422b4c52: xor rsi, r9
    rsi = t293;

    // 0x1422b4c55: or rsi, rcx
    rsi = t294;

    // 0x1422b4c62: mov r8, rdx
    r8 = v10748;

    // 0x1422b4c65: mov r10, rdx
    r10 = v10748;

    // 0x1422b4c68: xor r8, rax
    r8 = t295;

    // 0x1422b4c6b: imul r8, rax
    r8 = t296;

    // 0x1422b4c6f: mov rcx, r8
    rcx = v10953;

    // 0x1422b4c72: shr rcx, 0x3c
    rcx = t297;

    // 0x1422b4c76: mov r9, r8
    r9 = v10953;

    // 0x1422b4c79: shr r9, 0x20
    r9 = t298;

    // 0x1422b4c7d: shr r9, cl
    r9 = t299;

    // 0x1422b4c80: xor r9, r8
    r9 = t300;

    // 0x1422b4c83: imul r9, rax
    r9 = t301;

    // 0x1422b4c87: xor r9, rdi
    r9 = t302;

    // 0x1422b4c94: xor rcx, r9
    rcx = t303;

    // 0x1422b4c97: mov r13, qword ptr [rbp - 0x28]
    r13 = v7798;

    // 0x1422b4c9e: mov rax, qword ptr [rbp - 0x20]
    rax = v7840;

    // 0x1422b4cb6: sub rdx, r12
    rdx = t304;

    // 0x1422b4cb9: add rdx, 0x104aff
    rdx = t305;

    // 0x1422b4cc0: imul rdx, r8
    rdx = v11043;

    // 0x1422b4cc4: or rcx, rsi
    rcx = t306;

    // 0x1422b4ccc: sete cl
    rcx = t307;

    // 0x1422b4ccf: and ecx, eax
    rcx = t308;

    // 0x1422b4cd1: mov r9, rcx
    r9 = v11067;

    // 0x1422b4ce2: mov r8, r10
    r8 = v10944;

    // 0x1422b4ce5: xor r8, rsi
    r8 = t309;

    // 0x1422b4ce8: imul r8, rsi
    r8 = t310;

    // 0x1422b4cec: mov rcx, r8
    rcx = v11098;

    // 0x1422b4cef: shr rcx, 0x3c
    rcx = t311;

    // 0x1422b4cf3: mov r10, r8
    r10 = v11098;

    // 0x1422b4cf6: shr r10, 0x20
    r10 = t312;

    // 0x1422b4cfa: shr r10, cl
    r10 = t313;

    // 0x1422b4cfd: xor r10, r8
    r10 = t314;

    // 0x1422b4d00: imul r10, rsi
    r10 = t315;

    // 0x1422b4d04: xor r10, rdi
    r10 = t316;

    // 0x1422b4d07: mov rax, qword ptr [rbp - 0x58]
    rax = v7757;

    // 0x1422b4d0b: add rax, r12
    rax = t317;

    // 0x1422b4d12: add r12, rdx
    r12 = t318;

    // 0x1422b4d15: sub r10, r12
    r10 = t319;

    // 0x1422b4d22: add r14, r10
    r14 = t320;

    // 0x1422b4d2f: mov rax, r11
    rax = v10325;

    // 0x1422b4d32: mov r8, r11
    r8 = v10325;

    // 0x1422b4d35: xor r8, rsi
    r8 = t321;

    // 0x1422b4d38: imul r8, rsi
    r8 = t322;

    // 0x1422b4d3c: mov rcx, r8
    rcx = v11205;

    // 0x1422b4d3f: shr rcx, 0x3c
    rcx = t323;

    // 0x1422b4d43: mov rdi, r8
    rdi = v11205;

    // 0x1422b4d46: shr rdi, 0x20
    rdi = t324;

    // 0x1422b4d4a: shr rdi, cl
    rdi = t325;

    // 0x1422b4d57: xor r11, r10
    r11 = t326;

    // 0x1422b4d5a: imul r11, r10
    r11 = t327;

    // 0x1422b4d5e: mov rcx, r11
    rcx = v11243;

    // 0x1422b4d61: shr rcx, 0x3c
    rcx = t328;

    // 0x1422b4d65: mov rbx, r11
    rbx = v11243;

    // 0x1422b4d68: shr rbx, 0x20
    rbx = t329;

    // 0x1422b4d6c: shr rbx, cl
    rbx = t330;

    // 0x1422b4d6f: xor rdi, r8
    rdi = t331;

    // 0x1422b4d72: imul rdi, rsi
    rdi = t332;

    // 0x1422b4d76: xor rbx, r11
    rbx = t333;

    // 0x1422b4d79: imul rbx, r10
    rbx = t334;

    // 0x1422b4d7d: xor rbx, rdi
    rbx = t335;

    // 0x1422b4d8a: xor rsi, rbx
    rsi = t336;

    // 0x1422b4d97: mov r10, rax
    r10 = v11194;

    // 0x1422b4d9a: xor r10, r8
    r10 = t337;

    // 0x1422b4d9d: imul r10, r8
    r10 = t338;

    // 0x1422b4da1: mov rcx, r10
    rcx = v11321;

    // 0x1422b4da4: shr rcx, 0x3c
    rcx = t339;

    // 0x1422b4da8: mov r11, r10
    r11 = v11321;

    // 0x1422b4dab: shr r11, 0x20
    r11 = t340;

    // 0x1422b4daf: shr r11, cl
    r11 = t341;

    // 0x1422b4db2: xor r11, r10
    r11 = t342;

    // 0x1422b4db5: imul r11, r8
    r11 = t343;

    // 0x1422b4db9: xor r11, rdi
    r11 = t344;

    // 0x1422b4dc6: xor rcx, r11
    rcx = t345;

    // 0x1422b4dc9: imul r14, r9
    r14 = t346;

    // 0x1422b4dd4: mov r9, r15
    r9 = v10281;

    // 0x1422b4dda: add r12, r14
    r12 = t347;

    // 0x1422b4de7: sub r13, r12
    r13 = t348;

    // 0x1422b4df6: or rcx, rsi
    rcx = t349;

    // 0x1422b4df9: sete bl
    rbx = t350;

    // 0x1422b4e09: mov r8, rax
    r8 = v11194;

    // 0x1422b4e0c: xor r8, rsi
    r8 = t351;

    // 0x1422b4e0f: imul r8, rsi
    r8 = t352;

    // 0x1422b4e13: mov rcx, r8
    rcx = v11465;

    // 0x1422b4e16: shr rcx, 0x3c
    rcx = t353;

    // 0x1422b4e1a: mov r10, r8
    r10 = v11465;

    // 0x1422b4e1d: shr r10, 0x20
    r10 = t354;

    // 0x1422b4e21: shr r10, cl
    r10 = t355;

    // 0x1422b4e24: xor r10, r8
    r10 = t356;

    // 0x1422b4e27: imul r10, rsi
    r10 = t357;

    // 0x1422b4e2b: xor r10, rdi
    r10 = t358;

    // 0x1422b4e40: sete sil
    rsi = t359;

    // 0x1422b4e49: mov r10, rsi
    r10 = v11528;

    // 0x1422b4e5d: mov r8, rax
    r8 = v11194;

    // 0x1422b4e60: xor r8, rsi
    r8 = t360;

    // 0x1422b4e63: imul r8, rsi
    r8 = t361;

    // 0x1422b4e67: mov rcx, r8
    rcx = v11559;

    // 0x1422b4e6a: shr rcx, 0x3c
    rcx = t362;

    // 0x1422b4e6e: mov rax, r8
    rax = v11559;

    // 0x1422b4e71: shr rax, 0x20
    rax = t363;

    // 0x1422b4e75: shr rax, cl
    rax = t364;

    // 0x1422b4e78: xor rax, r8
    rax = t365;

    // 0x1422b4e7b: imul rax, rsi
    rax = t366;

    // 0x1422b4e7f: xor rax, rdi
    rax = t367;

    // 0x1422b4e86: mov rcx, rax
    rcx = v11599;

    // 0x1422b4e89: sub rcx, r12
    rcx = t368;

    // 0x1422b4e8c: sub rcx, r13
    rcx = v11619;

    // 0x1422b4e99: add r11, rcx
    r11 = t369;

    // 0x1422b4ea6: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8677;

    // 0x1422b4ead: mov r14, rdi
    r14 = v11647;

    // 0x1422b4eb0: xor r14, rbx
    r14 = v11645;

    // 0x1422b4eb7: mov rcx, r14
    rcx = v11658;

    // 0x1422b4ebe: mov rsi, r14
    rsi = v11658;

    // 0x1422b4ede: sub r10, r12
    r10 = t370;

    // 0x1422b4ee1: sub r10, rax
    r10 = v11706;

    // 0x1422b4ef5: mov r15, rdi
    r15 = v11647;

    // 0x1422b4ef8: xor r15, r14
    r15 = v11733;

    // 0x1422b4eff: mov rcx, r15
    rcx = v11744;

    // 0x1422b4f06: mov rbx, r15
    rbx = v11744;

    // 0x1422b4f31: mov rax, rdi
    rax = v11647;

    // 0x1422b4f34: xor rax, rsi
    rax = v11800;

    // 0x1422b4f3b: mov rcx, rax
    rcx = v11811;

    // 0x1422b4f42: mov r15, rax
    r15 = v11811;

    // 0x1422b4f63: mov r9, qword ptr [rbp - 0x28]
    r9 = v7798;

    // 0x1422b4f6a: mov r15, qword ptr [rbp - 0x10]
    r15 = v8594;

    // 0x1422b4f90: mov r14, rdi
    r14 = v11647;

    // 0x1422b4f93: xor r14, rax
    r14 = v11913;

    // 0x1422b4f9a: mov rcx, r14
    rcx = v11924;

    // 0x1422b4fa1: mov r15, r14
    r15 = v11924;

    // 0x1422b4fd3: xor rdi, rax
    rdi = v11990;

    // 0x1422b4fda: mov rcx, rdi
    rcx = v11999;

    // 0x1422b4fe1: mov r15, rdi
    r15 = v11999;

    // 0x1422b5003: sub r15, r12
    r15 = t371;

    // 0x1422b5006: sub r15, r13
    r15 = v12066;

    // 0x1422b5009: sub r15, r11
    r15 = v12074;

    // 0x1422b500c: sub r15, r10
    r15 = v12082;

    // 0x1422b5019: add rax, r15
    rax = t372;

    // 0x1422b501c: add rdx, qword ptr [rbp - 0x20]
    rdx = t373;

    // 0x1422b5020: add rdx, qword ptr [rbp - 0x78]
    rdx = t374;

    // 0x1422b5024: add rdx, qword ptr [rbp - 0x70]
    rdx = v12116;

    // 0x1422b5028: add rdx, r10
    rdx = v12124;

    // 0x1422b5035: add rcx, rdx
    rcx = t375;

    // 0x1422b503c: add rcx, rax
    rcx = v12142;

    // 0x1422b50c3: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v7770;

    // 0x1422b50ca: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v8677;

    // 0x1422b50d1: sub rsi, rdi
    rsi = v12302;

    // 0x1422b50d4: sub rcx, rdi
    rcx = v12175;

    // 0x1422b50df: mov rbx, qword ptr [rbp - 8]
    rbx = v11067;

    // 0x1422b50e3: or r8, rbx
    r8 = v12331;

    // 0x1422b50e6: mov rdx, rsi
    rdx = v12306;

    // 0x1422b50e9: imul rdx, r8
    rdx = t376;

    // 0x1422b50ed: sub rcx, rdx
    rcx = t377;

    // 0x1422b50fa: add rdi, rcx
    rdi = t378;

    // 0x1422b50fd: mov r11, qword ptr [rbp - 0x40]
    r11 = v11421;

    // 0x1422b5105: add rdi, rdx
    rdi = v12342;

    // 0x1422b5108: sub rsi, rdi
    rsi = t379;

    // 0x1422b510b: mov r9, qword ptr [rbp - 0x118]
    r9 = v11528;

    // 0x1422b5116: add rsi, rdi
    rsi = v12370;

    // 0x1422b5126: mov rax, qword ptr [rbp - 0xa0]
    rax = v8052;

    // 0x1422b512d: sub rax, qword ptr [rbp - 0x98]
    rax = t380;

    // 0x1422b513e: add r10, rax
    r10 = t381;

    // 0x1422b5141: mov r15d, dword ptr [rbp - 0x18]
    r15 = t382;

    // 0x1422b5156: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v7783;

    // 0x1422b515d: imul rdi, rdx
    rdi = t383;

    // 0x1422b5161: add rdi, qword ptr [rbp - 0x60]
    rdi = t384;

    // 0x1422b5165: add rcx, rdi
    rcx = t385;

    // 0x1422b5168: mov r12, qword ptr [rbp - 0x88]
    r12 = v11015;

    // 0x1422b516f: imul rcx, r12
    rcx = v12460;

    // 0x1422b5173: mov r14, r11
    r14 = v12364;

    // 0x1422b5176: mov rax, r11
    rax = v12364;

    // 0x1422b5179: or r14, r12
    r14 = v12468;

    // 0x1422b5180: imul r8, r10
    r8 = t386;

    // 0x1422b518b: sub r10, r8
    r10 = t387;

    // 0x1422b5199: mov r11, qword ptr [rbp - 0x50]
    r11 = v9197;

    // 0x1422b519d: add r8, r11
    r8 = v12496;

    // 0x1422b51a0: sub r11, r15
    r11 = t388;

    // 0x1422b51a3: imul r11, r12
    r11 = v12563;

    // 0x1422b51b1: imul r13, r12
    r13 = v12575;

    // 0x1422b51bf: imul r12, r15
    r12 = v12581;

    // 0x1422b51d0: imul r15, rbx
    r15 = t389;

    // 0x1422b51d8: sub r12, r15
    r12 = t390;

    // 0x1422b51e5: add rbx, r12
    rbx = t391;

    // 0x1422b51f0: sub r12, rbx
    r12 = v12612;

    // 0x1422b51fd: add rbx, r12
    rbx = t392;

    // 0x1422b5200: mov r15, r9
    r15 = v12386;

    // 0x1422b520b: sub r12, rbx
    r12 = v12645;

    // 0x1422b5218: add rbx, r12
    rbx = t393;

    // 0x1422b521b: mov r9, qword ptr [rbp - 0x80]
    r9 = v11880;

    // 0x1422b522a: sub r12, rbx
    r12 = v12680;

    // 0x1422b5237: add rbx, r12
    rbx = t394;

    // 0x1422b523a: mov r12, rbx
    r12 = v12725;

    // 0x1422b523d: mov rbx, qword ptr [rbp - 0x110]
    rbx = v12030;

    // 0x1422b524f: or rbx, r9
    rbx = v12698;

    // 0x1422b5252: mov r12, qword ptr [rbp - 0x38]
    r12 = v11599;

    // 0x1422b5256: add r12, qword ptr [rbp - 0x58]
    r12 = t395;

    // 0x1422b525a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8677;

    // 0x1422b5261: sub r12, r10
    r12 = v12761;

    // 0x1422b526e: add r9, r12
    r9 = t396;

    // 0x1422b5275: add r9, r10
    r9 = v12769;

    // 0x1422b527c: lea r9, [rsi + r10]
    r9 = v12392;

    // 0x1422b5280: neg rsi
    rsi = t397;

    // 0x1422b5287: add rsi, r9
    rsi = v12812;

    // 0x1422b528a: mov rax, qword ptr [rbp - 0xc8]
    rax = v7366;

    // 0x1422b5291: mov r12, qword ptr [rbp - 0x10]
    r12 = v12154;

    // 0x1422b52a6: mov rax, qword ptr [rbp - 0xe0]
    rax = v7783;

    // 0x1422b52ad: imul r9, rax
    r9 = t398;

    // 0x1422b52b4: imul rdx, rax
    rdx = t399;

    // 0x1422b52b8: add r9, rcx
    r9 = t400;

    // 0x1422b52bb: sub rdx, rcx
    rdx = t401;

    // 0x1422b52be: sub rdi, rcx
    rdi = t402;

    // 0x1422b52c1: mov rcx, rdx
    rcx = v12887;

    // 0x1422b52c4: mov r10, qword ptr [rbp - 8]
    r10 = v11067;

    // 0x1422b52c8: imul rcx, r10
    rcx = t403;

    // 0x1422b52cc: mov rax, qword ptr [rbp - 0x78]
    rax = v12193;

    // 0x1422b52d0: add rax, rdi
    rax = t404;

    // 0x1422b52d3: sub rax, rcx
    rax = t405;

    // 0x1422b52d6: mov rsi, rax
    rsi = v12921;

    // 0x1422b52e3: add rax, rsi
    rax = t406;

    // 0x1422b52e6: mov r12, qword ptr [rbp - 0x40]
    r12 = v11421;

    // 0x1422b52ee: lea rsi, [rcx + rax]
    rsi = v12907;

    // 0x1422b52f2: add r9, rsi
    r9 = t407;

    // 0x1422b52f5: sub rdx, rsi
    rdx = t408;

    // 0x1422b52f8: mov rsi, qword ptr [rbp - 0x70]
    rsi = v12213;

    // 0x1422b52fc: add rsi, rdi
    rsi = t409;

    // 0x1422b52ff: sub rsi, rcx
    rsi = t410;

    // 0x1422b5302: sub rsi, rax
    rsi = v12975;

    // 0x1422b5309: add r9, rdx
    r9 = v12949;

    // 0x1422b530c: sub rsi, rdx
    rsi = v12983;

    // 0x1422b5319: add rax, rsi
    rax = t411;

    // 0x1422b5320: add rax, r9
    rax = v12995;

    // 0x1422b5323: mov rdi, qword ptr [rbp - 0xc8]
    rdi = v7366;

    // 0x1422b532e: mov rax, qword ptr [rbp - 0x140]
    rax = v7922;

    // 0x1422b5335: mov rcx, qword ptr [rbp - 0x130]
    rcx = v8385;

    // 0x1422b533f: or r14, r10
    r14 = t412;

    // 0x1422b5342: or r14, r15
    r14 = v13058;

    // 0x1422b5345: mov r10, r15
    r10 = v12663;

    // 0x1422b5348: or r14, rbx
    r14 = v13065;

    // 0x1422b534b: imul rax, r14
    rax = t413;

    // 0x1422b534f: add rax, rcx
    rax = t414;

    // 0x1422b5356: mov rax, qword ptr [rbp - 0x148]
    rax = v7935;

    // 0x1422b535d: mov rcx, qword ptr [rbp - 0x128]
    rcx = v8449;

    // 0x1422b5364: sub rax, rcx
    rax = t415;

    // 0x1422b5367: imul rax, r14
    rax = t416;

    // 0x1422b536b: add rax, rcx
    rax = t417;

    // 0x1422b5372: mov rax, qword ptr [rbp - 0xc0]
    rax = v7948;

    // 0x1422b5379: mov rcx, qword ptr [rbp - 0x138]
    rcx = v8321;

    // 0x1422b5380: sub rax, rcx
    rax = t418;

    // 0x1422b5383: imul rax, r14
    rax = t419;

    // 0x1422b5387: add rax, rcx
    rax = t420;

    // 0x1422b5391: mov r15, rdi
    r15 = v13033;

    // 0x1422b5394: mov rdx, qword ptr [rbp - 0x158]
    rdx = v7974;

    // 0x1422b539b: mov r9, qword ptr [rbp - 0x108]
    r9 = v12233;

    // 0x1422b53a2: sub rdx, r9
    rdx = t421;

    // 0x1422b53af: add rdx, rsi
    rdx = t422;

    // 0x1422b53b2: mov rax, qword ptr [rbp - 0x18]
    rax = v12333;

    // 0x1422b53b6: imul rax, rdx
    rax = t423;

    // 0x1422b53ba: add r9, rax
    r9 = t424;

    // 0x1422b53bd: mov rdi, qword ptr [rbp - 0x160]
    rdi = v8026;

    // 0x1422b53c4: mov rcx, rdi
    rcx = v13212;

    // 0x1422b53c7: sub rcx, r9
    rcx = t425;

    // 0x1422b53ca: add rcx, rsi
    rcx = t426;

    // 0x1422b53d1: mov rsi, r12
    rsi = v12941;

    // 0x1422b53d4: sub rdx, rcx
    rdx = v13190;

    // 0x1422b53d7: sub rdx, rax
    rdx = t427;

    // 0x1422b53de: mov rax, qword ptr [rbp - 0x100]
    rax = v12253;

    // 0x1422b53e5: sub rax, r9
    rax = t428;

    // 0x1422b53e8: sub rax, rcx
    rax = v13260;

    // 0x1422b53eb: sub rax, rdx
    rax = v13268;

    // 0x1422b53ee: mov r12, rax
    r12 = v13276;

    // 0x1422b53fb: add rax, r12
    rax = t429;

    // 0x1422b53fe: add rcx, r9
    rcx = v13204;

    // 0x1422b5401: add rcx, rdx
    rcx = v13296;

    // 0x1422b540e: add rdx, rcx
    rdx = t430;

    // 0x1422b5415: add rdx, rax
    rdx = v13314;

    // 0x1422b541f: add r11, qword ptr [rbp - 0x98]
    r11 = t431;

    // 0x1422b5426: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v7987;

    // 0x1422b542d: sub rcx, r11
    rcx = t432;

    // 0x1422b5430: mov rax, qword ptr [rbp - 8]
    rax = v11067;

    // 0x1422b5434: imul rax, rcx
    rax = t433;

    // 0x1422b5438: add r11, rax
    r11 = t434;

    // 0x1422b543b: mov r9, qword ptr [rbp - 0x90]
    r9 = v10222;

    // 0x1422b5442: sub r9, r11
    r9 = t435;

    // 0x1422b5449: add rax, r9
    rax = v13365;

    // 0x1422b544c: sub rcx, rax
    rcx = t436;

    // 0x1422b5453: mov rax, qword ptr [rbp - 0x120]
    rax = v9119;

    // 0x1422b545a: sub rax, r11
    rax = t437;

    // 0x1422b545d: sub rax, rcx
    rax = v13413;

    // 0x1422b5460: sub rax, r9
    rax = v13421;

    // 0x1422b5463: mov rdx, rax
    rdx = v13429;

    // 0x1422b5470: add rax, rdx
    rax = t438;

    // 0x1422b5473: add r9, r11
    r9 = v13369;

    // 0x1422b5476: add r9, rcx
    r9 = v13449;

    // 0x1422b547d: add r9, rax
    r9 = v13457;

    // 0x1422b5487: mov rax, qword ptr [rbp - 0xe8]
    rax = v8013;

    // 0x1422b548e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v8193;

    // 0x1422b5495: sub rax, rcx
    rax = t439;

    // 0x1422b5498: imul rax, r14
    rax = t440;

    // 0x1422b549c: add rax, rcx
    rax = t441;

    // 0x1422b54a6: mov rcx, qword ptr [rbp - 0x170]
    rcx = v8129;

    // 0x1422b54ad: sub rdi, rcx
    rdi = t442;

    // 0x1422b54b0: imul rdi, r14
    rdi = t443;

    // 0x1422b54b4: add rdi, rcx
    rdi = t444;

    // 0x1422b54be: mov rax, qword ptr [rbp - 0xb8]
    rax = v8039;

    // 0x1422b54c5: mov rcx, qword ptr [rbp - 0x150]
    rcx = v8257;

    // 0x1422b54cc: sub rax, rcx
    rax = t445;

    // 0x1422b54cf: imul rax, r14
    rax = t446;

    // 0x1422b54d3: add rax, rcx
    rax = t447;

    // 0x1422b54dd: mov rcx, qword ptr [rbp - 0xd8]
    rcx = t448;

    // 0x1422b54e8: mov rsi, qword ptr [rbp - 0xf0]
    rsi = v12517;

    // 0x1422b54ef: sub rsi, rcx
    rsi = v13597;

    // 0x1422b54f6: mov rax, qword ptr [rbp - 0x30]
    rax = t449;

    // 0x1422b54fa: sub rax, rcx
    rax = v13611;

    // 0x1422b54fd: sub rax, rsi
    rax = v13613;

    // 0x1422b5504: add r8, rcx
    r8 = v12555;

    // 0x1422b5507: add r8, rsi
    r8 = v13633;

    // 0x1422b550a: add r8, rax
    r8 = v13641;

    // 0x1422b5514: mov rax, qword ptr [rbp - 0x58]
    rax = v12793;

    // 0x1422b5541: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7961;

    // 0x1422b5548: add rax, qword ptr [rbp - 0x20]
    rax = t450;

    // 0x1422b5556: add r13, qword ptr [rbp - 0x28]
    r13 = t451;

    // 0x1422b555a: add r13, qword ptr [rbp - 0x50]
    r13 = v13741;

    // 0x1422b555e: add r13, qword ptr [rbp - 0x48]
    r13 = v13749;

    // 0x1422b5562: add r13, qword ptr [rbp - 0xa8]
    r13 = v13757;

    // 0x1422b5569: add r13, qword ptr [rbp - 0xa0]
    r13 = v13765;

    // 0x1422b557a: add rax, r13
    rax = t452;

    // 0x1422b557d: add rax, qword ptr [rbp - 0x10]
    rax = t453;

    // 0x1422b5581: mov r12, r15
    r12 = v13174;

    // 0x1422b558b: pop rbp
    rbp = v7730;

    // 0x140492142: mov rsp, r12
    rsp = v13799;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12826;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13025;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13085;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v13120;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v13155;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13326;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13469;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7358;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v13504;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v13537;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v13572;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13649;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v13857;

    // 0x1401c07ec: mov rsi, r8
    rsi = v13833;

    // 0x1401c07f4: mov r15, rcx
    r15 = v13827;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8910;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v14028;

    // 0x1401c0827: imul r8, rdx
    r8 = t454;

    // 0x1401c082b: mov r13, r8
    r13 = v14038;

    // 0x1401c082e: shr r13, 0x20
    r13 = t455;

    // 0x1401c0832: mov rcx, r8
    rcx = v14038;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t456;

    // 0x1401c0839: shr r13, cl
    r13 = t457;

    // 0x1401c083c: xor r13, r8
    r13 = t458;

    // 0x1401c083f: imul r13, rdx
    r13 = t459;

    // 0x1401c0843: xor r13, rbx
    r13 = t460;

    // 0x1401c0850: imul rcx, r13
    rcx = t461;

    // 0x1401c085e: xor r14, rcx
    r14 = t462;

    // 0x1401c0861: imul r14, rax
    r14 = 0x0;

    // 0x1401c086f: imul rax, r13
    rax = t463;

    // 0x1401c087a: neg rax
    rax = t464;

    // 0x1401c088b: imul rax, r13
    rax = t465;

    // 0x1401c0896: neg rax
    rax = t466;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t467;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t468;

    // 0x1401c08b8: xor rbp, rax
    rbp = t469;

    // 0x1401c08bb: mov r9, rcx
    r9 = v14120;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t470;

    // 0x1401c08d0: sub rax, r12
    rax = t471;

    // 0x1401c08d3: mov r8, rbp
    r8 = v14155;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t472;
    *(uint8_t*)0x7fff001fee4e = t473;
    *(uint8_t*)0x7fff001fee4d = t474;
    *(uint8_t*)0x7fff001fee4c = t475;
    *(uint8_t*)0x7fff001fee4b = t476;
    *(uint8_t*)0x7fff001fee4a = t477;
    *(uint8_t*)0x7fff001fee49 = t478;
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
    *(uint8_t*)0x7fff001fee77 = t479;
    *(uint8_t*)0x7fff001fee76 = t480;
    *(uint8_t*)0x7fff001fee75 = t481;
    *(uint8_t*)0x7fff001fee74 = t482;
    *(uint8_t*)0x7fff001fee73 = t483;
    *(uint8_t*)0x7fff001fee72 = t484;
    *(uint8_t*)0x7fff001fee71 = t485;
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
    *(uint8_t*)0x7fff001fee97 = t486;
    *(uint8_t*)0x7fff001fee96 = t487;
    *(uint8_t*)0x7fff001fee95 = t488;
    *(uint8_t*)0x7fff001fee94 = t489;
    *(uint8_t*)0x7fff001fee93 = t490;
    *(uint8_t*)0x7fff001fee92 = t491;
    *(uint8_t*)0x7fff001fee91 = t492;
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
    *(uint8_t*)0x7fff001feecf = t493;
    *(uint8_t*)0x7fff001feece = t494;
    *(uint8_t*)0x7fff001feecd = t495;
    *(uint8_t*)0x7fff001feecc = t496;
    *(uint8_t*)0x7fff001feecb = t497;
    *(uint8_t*)0x7fff001feeca = t498;
    *(uint8_t*)0x7fff001feec9 = t499;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t500;
    *(uint8_t*)0x7fff001fee26 = t501;
    *(uint8_t*)0x7fff001fee25 = t502;
    *(uint8_t*)0x7fff001fee24 = t503;
    *(uint8_t*)0x7fff001fee23 = t504;
    *(uint8_t*)0x7fff001fee22 = t505;
    *(uint8_t*)0x7fff001fee21 = t506;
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
    *(uint8_t*)0x7fff001fef2f = t507;
    *(uint8_t*)0x7fff001fef2e = t508;
    *(uint8_t*)0x7fff001fef2d = t509;
    *(uint8_t*)0x7fff001fef2c = t510;
    *(uint8_t*)0x7fff001fef2b = t511;
    *(uint8_t*)0x7fff001fef2a = t512;
    *(uint8_t*)0x7fff001fef29 = t513;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t514;
    *(uint8_t*)0x7fff001fef3e = t515;
    *(uint8_t*)0x7fff001fef3d = t516;
    *(uint8_t*)0x7fff001fef3c = t517;
    *(uint8_t*)0x7fff001fef3b = t518;
    *(uint8_t*)0x7fff001fef3a = t519;
    *(uint8_t*)0x7fff001fef39 = t520;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t521;
    *(uint8_t*)0x7fff001fef46 = t522;
    *(uint8_t*)0x7fff001fef45 = t523;
    *(uint8_t*)0x7fff001fef44 = t524;
    *(uint8_t*)0x7fff001fef43 = t525;
    *(uint8_t*)0x7fff001fef42 = t526;
    *(uint8_t*)0x7fff001fef41 = t527;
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
    *(uint8_t*)0x7fff001fef67 = t528;
    *(uint8_t*)0x7fff001fef66 = t529;
    *(uint8_t*)0x7fff001fef65 = t530;
    *(uint8_t*)0x7fff001fef64 = t531;
    *(uint8_t*)0x7fff001fef63 = t532;
    *(uint8_t*)0x7fff001fef62 = t533;
    *(uint8_t*)0x7fff001fef61 = t534;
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
    *(uint8_t*)0x7fff001fef97 = t535;
    *(uint8_t*)0x7fff001fef96 = t536;
    *(uint8_t*)0x7fff001fef95 = t537;
    *(uint8_t*)0x7fff001fef94 = t538;
    *(uint8_t*)0x7fff001fef93 = t539;
    *(uint8_t*)0x7fff001fef92 = t540;
    *(uint8_t*)0x7fff001fef91 = t541;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t542;
    *(uint8_t*)0x7fff001fef9e = t543;
    *(uint8_t*)0x7fff001fef9d = t544;
    *(uint8_t*)0x7fff001fef9c = t545;
    *(uint8_t*)0x7fff001fef9b = t546;
    *(uint8_t*)0x7fff001fef9a = t547;
    *(uint8_t*)0x7fff001fef99 = t548;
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
    *(uint8_t*)0x7fff001fefb7 = t549;
    *(uint8_t*)0x7fff001fefb6 = t550;
    *(uint8_t*)0x7fff001fefb5 = t551;
    *(uint8_t*)0x7fff001fefb4 = t552;
    *(uint8_t*)0x7fff001fefb3 = t553;
    *(uint8_t*)0x7fff001fefb2 = t554;
    *(uint8_t*)0x7fff001fefb1 = t555;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14043c856: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14014d3ae: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14014d3bf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1425d8a2d: push rbp
    *(uint8_t*)0x7fff001fee37 = t528;
    *(uint8_t*)0x7fff001fee36 = t529;
    *(uint8_t*)0x7fff001fee35 = t530;
    *(uint8_t*)0x7fff001fee34 = t531;
    *(uint8_t*)0x7fff001fee33 = t532;
    *(uint8_t*)0x7fff001fee32 = t533;
    *(uint8_t*)0x7fff001fee31 = t534;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1425d8a61: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x1485b66cc4c9b870;

    // 0x1425d8a9b: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xffae6020a9c30f8b;

    // 0x1425d8aaf: cmp rbx, rsi
    *(bytes<0>*)<sym> = 0xffae6020a9c30f8c;

    // 0x1425d8ae7: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xba5620685d054671;

    // 0x1425d8aee: mov qword ptr [rbp - 0x100], r9
    *(uint64_t*)0x7fff001fed30 = v2953;

    // 0x1425d8b02: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0xba5620685d054672;

    // 0x1425d8b0f: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v2792;

    // 0x1425d8b92: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v3178;

    // 0x1425d8bf7: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v3315;

    // 0x1425d8c08: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v3336;

    // 0x1425d8c2c: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v3373;

    // 0x1425d8cad: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v3034;

    // 0x1425d8cb8: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3550;

    // 0x1425d8ce3: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v2862;

    // 0x1425d8d0d: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v3020;

    // 0x1425d8d28: mov qword ptr [rbp - 0x30], r8
    *(uint64_t*)0x7fff001fee00 = v3711;

    // 0x1425d8d50: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3761;

    // 0x1425d8dfb: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v3944;

    // 0x1425d8e67: mov qword ptr [rbp - 0xe8], r13
    *(uint64_t*)0x7fff001fed48 = v4052;

    // 0x1425d8e71: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3834;

    // 0x1425d8e88: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v4094;

    // 0x1425d8e95: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v4121;

    // 0x1425d8ea4: mov qword ptr [rbp - 0xa8], r9
    *(uint64_t*)0x7fff001fed88 = v4146;

    // 0x1425d8eb2: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4167;

    // 0x1425d8eca: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v4210;

    // 0x1425d8ed2: mov qword ptr [rbp - 0xb0], r14
    *(uint64_t*)0x7fff001fed80 = v2895;

    // 0x1425d8ee2: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001feda0 = v4254;

    // 0x1425d8eee: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t556;
    *(uint8_t*)0x7fff001fed76 = t557;
    *(uint8_t*)0x7fff001fed75 = t558;
    *(uint8_t*)0x7fff001fed74 = t559;
    *(uint8_t*)0x7fff001fed73 = t560;
    *(uint8_t*)0x7fff001fed72 = t561;
    *(uint8_t*)0x7fff001fed71 = t562;
    *(uint64_t*)0x7fff001fed70 = v4267;

    // 0x1425d8efa: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t563;
    *(uint8_t*)0x7fff001fed6e = t564;
    *(uint8_t*)0x7fff001fed6d = t565;
    *(uint8_t*)0x7fff001fed6c = t566;
    *(uint8_t*)0x7fff001fed6b = t567;
    *(uint8_t*)0x7fff001fed6a = t568;
    *(uint8_t*)0x7fff001fed69 = t569;
    *(uint64_t*)0x7fff001fed68 = v4280;

    // 0x1425d8f11: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t570;
    *(uint8_t*)0x7fff001fed66 = t571;
    *(uint8_t*)0x7fff001fed65 = t572;
    *(uint8_t*)0x7fff001fed64 = t573;
    *(uint8_t*)0x7fff001fed63 = t574;
    *(uint8_t*)0x7fff001fed62 = t575;
    *(uint8_t*)0x7fff001fed61 = t576;
    *(uint64_t*)0x7fff001fed60 = v4295;

    // 0x1425d8f20: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t577;
    *(uint8_t*)0x7fff001fed5e = t578;
    *(uint8_t*)0x7fff001fed5d = t579;
    *(uint8_t*)0x7fff001fed5c = t580;
    *(uint8_t*)0x7fff001fed5b = t581;
    *(uint8_t*)0x7fff001fed5a = t582;
    *(uint8_t*)0x7fff001fed59 = t583;
    *(uint64_t*)0x7fff001fed58 = v4308;

    // 0x1425d8f2f: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t584;
    *(uint8_t*)0x7fff001fed46 = t585;
    *(uint8_t*)0x7fff001fed45 = t586;
    *(uint8_t*)0x7fff001fed44 = t587;
    *(uint8_t*)0x7fff001fed43 = t588;
    *(uint8_t*)0x7fff001fed42 = t589;
    *(uint8_t*)0x7fff001fed41 = t590;
    *(uint64_t*)0x7fff001fed40 = v4321;

    // 0x1425d8f3e: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t591;
    *(uint8_t*)0x7fff001fed3e = t592;
    *(uint8_t*)0x7fff001fed3d = t593;
    *(uint8_t*)0x7fff001fed3c = t594;
    *(uint8_t*)0x7fff001fed3b = t595;
    *(uint8_t*)0x7fff001fed3a = t596;
    *(uint8_t*)0x7fff001fed39 = t597;
    *(uint64_t*)0x7fff001fed38 = v4334;

    // 0x1425d8f53: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4349;

    // 0x1425d8f64: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v2673;

    // 0x1425d8f91: mov qword ptr [rcx + rdi], rsi
    *(uint8_t*)0x7fff001fed27 = t577;
    *(uint8_t*)0x7fff001fed26 = t578;
    *(uint8_t*)0x7fff001fed25 = t579;
    *(uint8_t*)0x7fff001fed24 = t580;
    *(uint8_t*)0x7fff001fed23 = t581;
    *(uint8_t*)0x7fff001fed22 = t582;
    *(uint8_t*)0x7fff001fed21 = t583;
    *(uint64_t*)0x7fff001fed20 = v4308;

    // 0x1425d8faa: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1425d8fb7: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4462;

    // 0x1425d8fe7: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4540;

    // 0x1425d9057: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4666;

    // 0x1425d9186: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xde66be1f5fa05e2c;

    // 0x1425d91c6: mov qword ptr [rcx + r10], r14
    *(uint64_t*)0x7fff001fed20 = v5081;

    // 0x1425d91cc: mov qword ptr [rbp - 0x48], rbx
    *(uint64_t*)0x7fff001fede8 = v5094;

    // 0x1425d9298: mov qword ptr [rbp - 0xa0], r11
    *(uint64_t*)0x7fff001fed90 = v4608;

    // 0x1425d92a6: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v5352;

    // 0x1425d9304: mov qword ptr [rcx + r15], r13
    *(uint64_t*)0x7fff001fed20 = v5452;

    // 0x1425d9308: and edx, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x1425d930b: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t599;
    *(uint8_t*)0x7fff001fedf6 = t600;
    *(uint8_t*)0x7fff001fedf5 = t601;
    *(uint8_t*)0x7fff001fedf4 = t602;
    *(uint8_t*)0x7fff001fedf3 = t603;
    *(uint8_t*)0x7fff001fedf2 = t604;
    *(uint8_t*)0x7fff001fedf1 = t605;
    *(uint64_t*)0x7fff001fedf0 = v5466;

    // 0x1425d9437: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v5822;

    // 0x1425d948c: mov dword ptr [rcx + rdx], edi
    *(uint32_t*)0x7fff001fed20 = 0x1009fbd8;

    // 0x1425d9492: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v5914;

    // 0x1425d952b: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v6107;

    // 0x1425d9566: mov qword ptr [rcx + rax], r9
    *(uint64_t*)0x7fff001fed20 = v6164;

    // 0x1425d95c0: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v6271;

    // 0x1425d95d5: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6307;

    // 0x1425d95df: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v6329;

    // 0x1425d9665: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t606;
    *(uint8_t*)0x7fff001fee26 = t607;
    *(uint8_t*)0x7fff001fee25 = t608;
    *(uint8_t*)0x7fff001fee24 = t609;
    *(uint8_t*)0x7fff001fee23 = t610;
    *(uint8_t*)0x7fff001fee22 = t611;
    *(uint8_t*)0x7fff001fee21 = t612;
    *(uint64_t*)0x7fff001fee20 = v6503;

    // 0x1425d96bc: and r10d, r8d
    *(bytes<0>*)<sym> = t613;

    // 0x1425d96bf: and r10d, 1
    *(bytes<0>*)<sym> = t614;

    // 0x1425d96ec: and ecx, 0x7b2d183
    *(bytes<0>*)<sym> = t615;

    // 0x1425d96f2: cmp r12, r13
    *(bytes<0>*)<sym> = t616;

    // 0x1425d96f5: adc r9d, 0
    *(bytes<0>*)<sym> = t617;

    // 0x1425d96fc: cmp r12, rdi
    *(bytes<0>*)<sym> = t618;

    // 0x1425d96ff: sbb r9d, ecx
    *(bytes<0>*)<sym> = t619;

    // 0x1425d9702: add r9d, 0x3d968c1
    *(bytes<0>*)<sym> = t620;

    // 0x1425d973b: mov qword ptr [rdx], rcx
    *(uint8_t*)0x7fff001fee47 = t621;
    *(uint8_t*)0x7fff001fee46 = t622;
    *(uint8_t*)0x7fff001fee45 = t623;
    *(uint8_t*)0x7fff001fee44 = t624;
    *(uint8_t*)0x7fff001fee43 = t625;
    *(uint8_t*)0x7fff001fee42 = t626;
    *(uint8_t*)0x7fff001fee41 = t627;
    *(uint64_t*)0x7fff001fee40 = v6802;

    // 0x1425d973e: mov qword ptr [rdx + 8], rax
    *(uint8_t*)0x7fff001fee4f = t628;
    *(uint8_t*)0x7fff001fee4e = t629;
    *(uint8_t*)0x7fff001fee4d = t630;
    *(uint8_t*)0x7fff001fee4c = t631;
    *(uint8_t*)0x7fff001fee4b = t632;
    *(uint8_t*)0x7fff001fee4a = t633;
    *(uint8_t*)0x7fff001fee49 = t634;
    *(uint64_t*)0x7fff001fee48 = v6792;

    // 0x1425d97ef: mov qword ptr [rsi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t635;
    *(uint8_t*)0x7fff001fee76 = t636;
    *(uint8_t*)0x7fff001fee75 = t637;
    *(uint8_t*)0x7fff001fee74 = t638;
    *(uint8_t*)0x7fff001fee73 = t639;
    *(uint8_t*)0x7fff001fee72 = t640;
    *(uint8_t*)0x7fff001fee71 = t641;
    *(uint64_t*)0x7fff001fee70 = v7021;

    // 0x1425d986b: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t642;
    *(uint8_t*)0x7fff001fef2e = t643;
    *(uint8_t*)0x7fff001fef2d = t644;
    *(uint8_t*)0x7fff001fef2c = t645;
    *(uint8_t*)0x7fff001fef2b = t646;
    *(uint8_t*)0x7fff001fef2a = t647;
    *(uint8_t*)0x7fff001fef29 = t648;
    *(uint64_t*)0x7fff001fef28 = v7173;

    // 0x1425d98ab: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t649;
    *(uint8_t*)0x7fff001fef36 = t650;
    *(uint8_t*)0x7fff001fef35 = t651;
    *(uint8_t*)0x7fff001fef34 = t652;
    *(uint8_t*)0x7fff001fef33 = t653;
    *(uint8_t*)0x7fff001fef32 = t654;
    *(uint8_t*)0x7fff001fef31 = t655;
    *(uint64_t*)0x7fff001fef30 = v7254;

    // 0x1425d98d8: cmp qword ptr [rbp - 0x20], 0
    *(bytes<0>*)<sym> = v6271;

    // 0x1425d990b: mov qword ptr [rsi + 0x100], rax
    *(uint8_t*)0x7fff001fef47 = t656;
    *(uint8_t*)0x7fff001fef46 = t657;
    *(uint8_t*)0x7fff001fef45 = t658;
    *(uint8_t*)0x7fff001fef44 = t659;
    *(uint8_t*)0x7fff001fef43 = t660;
    *(uint8_t*)0x7fff001fef42 = t661;
    *(uint8_t*)0x7fff001fef41 = t662;
    *(uint64_t*)0x7fff001fef40 = v7358;

    // 0x1425d9931: mov qword ptr [rsi + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t663;
    *(uint8_t*)0x7fff001fef9e = t664;
    *(uint8_t*)0x7fff001fef9d = t665;
    *(uint8_t*)0x7fff001fef9c = t666;
    *(uint8_t*)0x7fff001fef9b = t667;
    *(uint8_t*)0x7fff001fef9a = t668;
    *(uint8_t*)0x7fff001fef99 = t669;
    *(uint64_t*)0x7fff001fef98 = v7393;

    // 0x1425d9974: mov qword ptr [rsi + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t670;
    *(uint8_t*)0x7fff001fefb6 = t671;
    *(uint8_t*)0x7fff001fefb5 = t672;
    *(uint8_t*)0x7fff001fefb4 = t673;
    *(uint8_t*)0x7fff001fefb3 = t674;
    *(uint8_t*)0x7fff001fefb2 = t675;
    *(uint8_t*)0x7fff001fefb1 = t676;
    *(uint64_t*)0x7fff001fefb0 = v7486;

    // 0x1425d99a0: mov qword ptr [rsi + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v7529;

    // 0x1422b4167: push rbp
    *(uint8_t*)0x7fff001fee37 = t677;
    *(uint8_t*)0x7fff001fee36 = t678;
    *(uint8_t*)0x7fff001fee35 = t679;
    *(uint8_t*)0x7fff001fee34 = t680;
    *(uint8_t*)0x7fff001fee33 = t681;
    *(uint8_t*)0x7fff001fee32 = t682;
    *(uint8_t*)0x7fff001fee31 = t683;
    *(uint64_t*)0x7fff001fee30 = v7730;

    // 0x1422b4176: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t684;
    *(uint8_t*)0x7fff001fedde = t685;
    *(uint8_t*)0x7fff001feddd = t686;
    *(uint8_t*)0x7fff001feddc = t687;
    *(uint8_t*)0x7fff001feddb = t688;
    *(uint8_t*)0x7fff001fedda = t689;
    *(uint8_t*)0x7fff001fedd9 = t690;
    *(uint64_t*)0x7fff001fedd8 = v7757;

    // 0x1422b417f: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t691;
    *(uint8_t*)0x7fff001fed8e = t692;
    *(uint8_t*)0x7fff001fed8d = t693;
    *(uint8_t*)0x7fff001fed8c = t694;
    *(uint8_t*)0x7fff001fed8b = t695;
    *(uint8_t*)0x7fff001fed8a = t696;
    *(uint8_t*)0x7fff001fed89 = t697;
    *(uint64_t*)0x7fff001fed88 = v7770;

    // 0x1422b418b: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t698;
    *(uint8_t*)0x7fff001fed56 = t699;
    *(uint8_t*)0x7fff001fed55 = t700;
    *(uint8_t*)0x7fff001fed54 = t701;
    *(uint8_t*)0x7fff001fed53 = t702;
    *(uint8_t*)0x7fff001fed52 = t703;
    *(uint8_t*)0x7fff001fed51 = t704;
    *(uint64_t*)0x7fff001fed50 = v7783;

    // 0x1422b41b9: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x50930e17f4b8a4f;

    // 0x1422b41cd: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x50930e17f4b8a50;

    // 0x1422b4212: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v7366;

    // 0x1422b421e: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x60;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x4;
    *(uint64_t*)0x7fff001fecf0 = v7922;

    // 0x1422b422a: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t705;
    *(uint8_t*)0x7fff001fecee = t706;
    *(uint8_t*)0x7fff001feced = t707;
    *(uint8_t*)0x7fff001fecec = t708;
    *(uint8_t*)0x7fff001feceb = t709;
    *(uint8_t*)0x7fff001fecea = t710;
    *(uint8_t*)0x7fff001fece9 = t711;
    *(uint64_t*)0x7fff001fece8 = v7935;

    // 0x1422b4239: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = t712;
    *(uint8_t*)0x7fff001fed76 = t713;
    *(uint8_t*)0x7fff001fed75 = t714;
    *(uint8_t*)0x7fff001fed74 = t715;
    *(uint8_t*)0x7fff001fed73 = t716;
    *(uint8_t*)0x7fff001fed72 = t717;
    *(uint8_t*)0x7fff001fed71 = t718;
    *(uint64_t*)0x7fff001fed70 = v7948;

    // 0x1422b4248: mov qword ptr [rbp - 0x60], r11
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v7961;

    // 0x1422b4254: mov qword ptr [rbp - 0x158], rdx
    *(uint8_t*)0x7fff001fecdf = t719;
    *(uint8_t*)0x7fff001fecde = t720;
    *(uint8_t*)0x7fff001fecdd = t721;
    *(uint8_t*)0x7fff001fecdc = t722;
    *(uint8_t*)0x7fff001fecdb = t723;
    *(uint8_t*)0x7fff001fecda = t724;
    *(uint8_t*)0x7fff001fecd9 = t725;
    *(uint64_t*)0x7fff001fecd8 = v7974;

    // 0x1422b4263: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t726;
    *(uint8_t*)0x7fff001fed66 = t727;
    *(uint8_t*)0x7fff001fed65 = t728;
    *(uint8_t*)0x7fff001fed64 = t729;
    *(uint8_t*)0x7fff001fed63 = t730;
    *(uint8_t*)0x7fff001fed62 = t731;
    *(uint8_t*)0x7fff001fed61 = t732;
    *(uint64_t*)0x7fff001fed60 = v7987;

    // 0x1422b4272: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t733;
    *(uint8_t*)0x7fff001fee06 = t734;
    *(uint8_t*)0x7fff001fee05 = t735;
    *(uint8_t*)0x7fff001fee04 = t736;
    *(uint8_t*)0x7fff001fee03 = t737;
    *(uint8_t*)0x7fff001fee02 = t738;
    *(uint8_t*)0x7fff001fee01 = t739;
    *(uint64_t*)0x7fff001fee00 = v8000;

    // 0x1422b427e: mov qword ptr [rbp - 0xe8], r8
    *(uint8_t*)0x7fff001fed4f = t740;
    *(uint8_t*)0x7fff001fed4e = t741;
    *(uint8_t*)0x7fff001fed4d = t742;
    *(uint8_t*)0x7fff001fed4c = t743;
    *(uint8_t*)0x7fff001fed4b = t744;
    *(uint8_t*)0x7fff001fed4a = t745;
    *(uint8_t*)0x7fff001fed49 = t746;
    *(uint64_t*)0x7fff001fed48 = v8013;

    // 0x1422b428d: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t747;
    *(uint8_t*)0x7fff001fecd6 = t748;
    *(uint8_t*)0x7fff001fecd5 = t749;
    *(uint8_t*)0x7fff001fecd4 = t750;
    *(uint8_t*)0x7fff001fecd3 = t751;
    *(uint8_t*)0x7fff001fecd2 = t752;
    *(uint8_t*)0x7fff001fecd1 = t753;
    *(uint64_t*)0x7fff001fecd0 = v8026;

    // 0x1422b429c: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t754;
    *(uint8_t*)0x7fff001fed7e = t755;
    *(uint8_t*)0x7fff001fed7d = t756;
    *(uint8_t*)0x7fff001fed7c = t757;
    *(uint8_t*)0x7fff001fed7b = t758;
    *(uint8_t*)0x7fff001fed7a = t759;
    *(uint8_t*)0x7fff001fed79 = t760;
    *(uint64_t*)0x7fff001fed78 = v8039;

    // 0x1422b42ab: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t761;
    *(uint8_t*)0x7fff001fed96 = t762;
    *(uint8_t*)0x7fff001fed95 = t763;
    *(uint8_t*)0x7fff001fed94 = t764;
    *(uint8_t*)0x7fff001fed93 = t765;
    *(uint8_t*)0x7fff001fed92 = t766;
    *(uint8_t*)0x7fff001fed91 = t767;
    *(uint64_t*)0x7fff001fed90 = v8052;

    // 0x1422b42bc: mov qword ptr [r8 + rsi], rdi
    *(uint8_t*)0x7fff001fedcf = 0xda;
    *(uint8_t*)0x7fff001fedce = 0xf2;
    *(uint8_t*)0x7fff001fedcd = 0x78;
    *(uint8_t*)0x7fff001fedcc = 0x5;
    *(uint8_t*)0x7fff001fedcb = 0xef;
    *(uint8_t*)0x7fff001fedca = 0x7b;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v7903;

    // 0x1422b42f8: mov qword ptr [rbp - 0x170], rsi
    *(uint8_t*)0x7fff001fecc7 = 0xda;
    *(uint8_t*)0x7fff001fecc6 = 0xf2;
    *(uint8_t*)0x7fff001fecc5 = 0x78;
    *(uint8_t*)0x7fff001fecc4 = 0x5;
    *(uint8_t*)0x7fff001fecc3 = 0xef;
    *(uint8_t*)0x7fff001fecc2 = 0x7b;
    *(uint8_t*)0x7fff001fecc1 = 0x3d;
    *(uint64_t*)0x7fff001fecc0 = v8129;

    // 0x1422b4337: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0xda;
    *(uint8_t*)0x7fff001fecce = 0xf2;
    *(uint8_t*)0x7fff001feccd = 0x78;
    *(uint8_t*)0x7fff001feccc = 0x5;
    *(uint8_t*)0x7fff001feccb = 0xef;
    *(uint8_t*)0x7fff001fecca = 0x7b;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v8193;

    // 0x1422b4376: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = 0xda;
    *(uint8_t*)0x7fff001fece6 = 0xf2;
    *(uint8_t*)0x7fff001fece5 = 0x78;
    *(uint8_t*)0x7fff001fece4 = 0x5;
    *(uint8_t*)0x7fff001fece3 = 0xef;
    *(uint8_t*)0x7fff001fece2 = 0x7b;
    *(uint8_t*)0x7fff001fece1 = 0x3d;
    *(uint64_t*)0x7fff001fece0 = v8257;

    // 0x1422b43b5: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = 0xda;
    *(uint8_t*)0x7fff001fecfe = 0xf2;
    *(uint8_t*)0x7fff001fecfd = 0x78;
    *(uint8_t*)0x7fff001fecfc = 0x5;
    *(uint8_t*)0x7fff001fecfb = 0xef;
    *(uint8_t*)0x7fff001fecfa = 0x7b;
    *(uint8_t*)0x7fff001fecf9 = 0x3d;
    *(uint64_t*)0x7fff001fecf8 = v8321;

    // 0x1422b43f4: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0xda;
    *(uint8_t*)0x7fff001fed06 = 0xf2;
    *(uint8_t*)0x7fff001fed05 = 0x78;
    *(uint8_t*)0x7fff001fed04 = 0x5;
    *(uint8_t*)0x7fff001fed03 = 0xef;
    *(uint8_t*)0x7fff001fed02 = 0x7b;
    *(uint8_t*)0x7fff001fed01 = 0x3d;
    *(uint64_t*)0x7fff001fed00 = v8385;

    // 0x1422b4433: mov qword ptr [rbp - 0x128], rsi
    *(uint8_t*)0x7fff001fed0f = 0xda;
    *(uint8_t*)0x7fff001fed0e = 0xf2;
    *(uint8_t*)0x7fff001fed0d = 0x78;
    *(uint8_t*)0x7fff001fed0c = 0x5;
    *(uint8_t*)0x7fff001fed0b = 0xef;
    *(uint8_t*)0x7fff001fed0a = 0x7b;
    *(uint8_t*)0x7fff001fed09 = 0x3d;
    *(uint64_t*)0x7fff001fed08 = v8449;

    // 0x1422b447b: cmp r15, r8
    *(bytes<0>*)<sym> = 0xceb87cfdfd222d3d;

    // 0x1422b448d: cmp r15, r8
    *(bytes<0>*)<sym> = 0xceb87cfdfd222d3e;

    // 0x1422b44ba: cmp r15, r11
    *(bytes<0>*)<sym> = 0x646ca54f121a91c2;

    // 0x1422b4501: mov qword ptr [rbp - 0xb0], rsi
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v8677;

    // 0x1422b454c: mov qword ptr [rbp - 0x20], r14
    *(uint64_t*)0x7fff001fee10 = v7840;

    // 0x1422b45d2: mov qword ptr [rsi + rdi], rdx
    *(uint8_t*)0x7fff001ff03f = t768;
    *(uint8_t*)0x7fff001ff03e = t769;
    *(uint8_t*)0x7fff001ff03d = t770;
    *(uint8_t*)0x7fff001ff03c = t771;
    *(uint8_t*)0x7fff001ff03b = t772;
    *(uint8_t*)0x7fff001ff03a = t773;
    *(uint8_t*)0x7fff001ff039 = t774;
    *(uint64_t*)0x7fff001ff038 = v8910;

    // 0x1422b4634: mov qword ptr [rbp - 0x38], r9
    *(uint64_t*)0x7fff001fedf8 = v8812;

    // 0x1422b468c: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x64;
    *(uint8_t*)0x7fff001fed16 = 0xb;
    *(uint8_t*)0x7fff001fed15 = 0xad;
    *(uint8_t*)0x7fff001fed14 = 0x4b;
    *(uint8_t*)0x7fff001fed13 = 0xbb;
    *(uint8_t*)0x7fff001fed12 = 0x86;
    *(uint8_t*)0x7fff001fed11 = 0x82;
    *(uint64_t*)0x7fff001fed10 = v9119;

    // 0x1422b46a3: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v9147;

    // 0x1422b46b1: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v8594;

    // 0x1422b46c6: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9197;

    // 0x1422b46ca: mov qword ptr [rbp - 0x98], r11
    *(uint64_t*)0x7fff001fed98 = v9105;

    // 0x1422b46db: mov qword ptr [rsi + rdx], r8
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9235;

    // 0x1422b477c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v9421;

    // 0x1422b47a0: mov qword ptr [rbp - 0xd8], r11
    *(uint64_t*)0x7fff001fed58 = v9459;

    // 0x1422b47f5: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v9569;

    // 0x1422b4858: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v9685;

    // 0x1422b486f: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v9714;

    // 0x1422b48b2: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t775;
    *(uint8_t*)0x7fff001fee1e = t776;
    *(uint8_t*)0x7fff001fee1d = t777;
    *(uint8_t*)0x7fff001fee1c = t778;
    *(uint8_t*)0x7fff001fee1b = t779;
    *(uint8_t*)0x7fff001fee1a = t780;
    *(uint8_t*)0x7fff001fee19 = t781;
    *(uint64_t*)0x7fff001fee18 = v9788;

    // 0x1422b48ee: imul ecx, r14d, 0x17f6
    *(bytes<0>*)<sym> = t782;

    // 0x1422b48f5: imul eax, eax, 0xaedb86
    *(bytes<0>*)<sym> = t783;

    // 0x1422b48fb: add eax, ecx
    *(bytes<0>*)<sym> = t784;

    // 0x1422b4901: add edx, eax
    *(bytes<0>*)<sym> = t785;

    // 0x1422b490b: imul ecx, edi, 0x14e3889
    *(bytes<0>*)<sym> = t786;

    // 0x1422b4911: add ecx, r9d
    *(bytes<0>*)<sym> = t787;

    // 0x1422b4914: add ecx, edx
    *(bytes<0>*)<sym> = t788;

    // 0x1422b4925: mov qword ptr [rbp - 0x28], r15
    *(uint64_t*)0x7fff001fee08 = v7798;

    // 0x1422b4932: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v9969;

    // 0x1422b493d: sub r14d, edx
    *(bytes<0>*)<sym> = t789;

    // 0x1422b4940: add r14d, 0x56d1c8d
    *(bytes<0>*)<sym> = t790;

    // 0x1422b4953: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v10013;

    // 0x1422b497d: cmp qword ptr [rbp - 0x18], r8
    *(bytes<0>*)<sym> = t791;

    // 0x1422b4984: mov qword ptr [rdi + rbx], r11
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v9506;

    // 0x1422b4988: cmp r10, r8
    *(bytes<0>*)<sym> = t792;

    // 0x1422b498b: adc eax, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x1422b4992: shl ecx, 9
    *(bytes<0>*)<sym> = t794;

    // 0x1422b4997: cmp rsi, r12
    *(bytes<0>*)<sym> = t795;

    // 0x1422b49a2: shl eax, 0xa
    *(bytes<0>*)<sym> = t796;

    // 0x1422b49a5: or r10d, eax
    *(bytes<0>*)<sym> = t797;

    // 0x1422b49a8: and r10d, 0x349432
    *(bytes<0>*)<sym> = t798;

    // 0x1422b49af: or r10d, edi
    *(bytes<0>*)<sym> = t799;

    // 0x1422b49b2: cmp r12, r13
    *(bytes<0>*)<sym> = t800;

    // 0x1422b49b5: adc r15d, ecx
    *(bytes<0>*)<sym> = t801;

    // 0x1422b49b8: sub r15d, r10d
    *(bytes<0>*)<sym> = t802;

    // 0x1422b49bb: add r15d, 0x5a4a19
    *(bytes<0>*)<sym> = t803;

    // 0x1422b49c9: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t804;
    *(uint8_t*)0x7fff001feda6 = t805;
    *(uint8_t*)0x7fff001feda5 = t806;
    *(uint8_t*)0x7fff001feda4 = t807;
    *(uint8_t*)0x7fff001feda3 = t808;
    *(uint8_t*)0x7fff001feda2 = t809;
    *(uint8_t*)0x7fff001feda1 = t810;
    *(uint64_t*)0x7fff001feda0 = v10222;

    // 0x1422b4ae1: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t811;
    *(uint8_t*)0x7fff001fee1e = t812;
    *(uint8_t*)0x7fff001fee1d = t813;
    *(uint8_t*)0x7fff001fee1c = t814;
    *(uint8_t*)0x7fff001fee1b = t815;
    *(uint8_t*)0x7fff001fee1a = t816;
    *(uint8_t*)0x7fff001fee19 = t817;
    *(uint64_t*)0x7fff001fee18 = v10456;

    // 0x1422b4b72: mov dword ptr [rcx + r14], edx
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint32_t*)0x7fff001ff020 = 0x0;

    // 0x1422b4b81: mov qword ptr [rdx + rcx], r8
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v10377;

    // 0x1422b4b9c: cmp r9, rcx
    *(bytes<0>*)<sym> = t818;

    // 0x1422b4ba3: and r12d, eax
    *(bytes<0>*)<sym> = t819;

    // 0x1422b4ca5: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v11015;

    // 0x1422b4ccf: and ecx, eax
    *(bytes<0>*)<sym> = t820;

    // 0x1422b4cd4: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t821;
    *(uint8_t*)0x7fff001fee2e = t822;
    *(uint8_t*)0x7fff001fee2d = t823;
    *(uint8_t*)0x7fff001fee2c = t824;
    *(uint8_t*)0x7fff001fee2b = t825;
    *(uint8_t*)0x7fff001fee2a = t826;
    *(uint8_t*)0x7fff001fee29 = t827;
    *(uint64_t*)0x7fff001fee28 = v11067;

    // 0x1422b4d0e: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t828;
    *(uint8_t*)0x7fff001fee16 = t829;
    *(uint8_t*)0x7fff001fee15 = t830;
    *(uint8_t*)0x7fff001fee14 = t831;
    *(uint8_t*)0x7fff001fee13 = t832;
    *(uint8_t*)0x7fff001fee12 = t833;
    *(uint8_t*)0x7fff001fee11 = t834;
    *(uint64_t*)0x7fff001fee10 = v11147;

    // 0x1422b4dcd: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = t835;
    *(uint8_t*)0x7fff001fedbe = t836;
    *(uint8_t*)0x7fff001fedbd = t837;
    *(uint8_t*)0x7fff001fedbc = t838;
    *(uint8_t*)0x7fff001fedbb = t839;
    *(uint8_t*)0x7fff001fedba = t840;
    *(uint8_t*)0x7fff001fedb9 = t841;
    *(uint64_t*)0x7fff001fedb8 = v11377;

    // 0x1422b4dee: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11421;

    // 0x1422b4e38: cmp r10, rcx
    *(bytes<0>*)<sym> = t842;

    // 0x1422b4e4c: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v11528;

    // 0x1422b4e82: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t843;
    *(uint8_t*)0x7fff001fedfe = t844;
    *(uint8_t*)0x7fff001fedfd = t845;
    *(uint8_t*)0x7fff001fedfc = t846;
    *(uint8_t*)0x7fff001fedfb = t847;
    *(uint8_t*)0x7fff001fedfa = t848;
    *(uint8_t*)0x7fff001fedf9 = t849;
    *(uint64_t*)0x7fff001fedf8 = v11599;

    // 0x1422b4ed0: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v11691;

    // 0x1422b4f74: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v11880;

    // 0x1422b4fc2: cmp r15, rax
    *(bytes<0>*)<sym> = 0xaecf62e284c4f65d;

    // 0x1422b4ff2: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v12030;

    // 0x1422b503f: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t850;
    *(uint8_t*)0x7fff001fee26 = t851;
    *(uint8_t*)0x7fff001fee25 = t852;
    *(uint8_t*)0x7fff001fee24 = t853;
    *(uint8_t*)0x7fff001fee23 = t854;
    *(uint8_t*)0x7fff001fee22 = t855;
    *(uint8_t*)0x7fff001fee21 = t856;
    *(uint64_t*)0x7fff001fee20 = v12154;

    // 0x1422b506a: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = 0x86;
    *(uint8_t*)0x7fff001fedbe = 0xe3;
    *(uint8_t*)0x7fff001fedbd = 0x11;
    *(uint8_t*)0x7fff001fedbc = 0xef;
    *(uint8_t*)0x7fff001fedbb = 0xd6;
    *(uint8_t*)0x7fff001fedba = 0xd7;
    *(uint8_t*)0x7fff001fedb9 = 0xbc;
    *(uint64_t*)0x7fff001fedb8 = v12193;

    // 0x1422b507b: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = 0x4f;
    *(uint8_t*)0x7fff001fedc6 = 0xda;
    *(uint8_t*)0x7fff001fedc5 = 0xb8;
    *(uint8_t*)0x7fff001fedc4 = 0xfe;
    *(uint8_t*)0x7fff001fedc3 = 0x1b;
    *(uint8_t*)0x7fff001fedc2 = 0x7c;
    *(uint8_t*)0x7fff001fedc1 = 0x23;
    *(uint64_t*)0x7fff001fedc0 = v12213;

    // 0x1422b508c: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = 0x3e;
    *(uint8_t*)0x7fff001fed2e = 0xd;
    *(uint8_t*)0x7fff001fed2d = 0x6f;
    *(uint8_t*)0x7fff001fed2c = 0x77;
    *(uint8_t*)0x7fff001fed2b = 0x65;
    *(uint8_t*)0x7fff001fed2a = 0xb4;
    *(uint8_t*)0x7fff001fed29 = 0xa3;
    *(uint64_t*)0x7fff001fed28 = v12233;

    // 0x1422b50a0: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x29;
    *(uint8_t*)0x7fff001fed36 = 0x63;
    *(uint8_t*)0x7fff001fed35 = 0x18;
    *(uint8_t*)0x7fff001fed34 = 0x3c;
    *(uint8_t*)0x7fff001fed33 = 0x63;
    *(uint8_t*)0x7fff001fed32 = 0x4d;
    *(uint8_t*)0x7fff001fed31 = 0xa7;
    *(uint64_t*)0x7fff001fed30 = v12253;

    // 0x1422b50b4: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0xb1;
    *(uint8_t*)0x7fff001fed3e = 0x45;
    *(uint8_t*)0x7fff001fed3d = 0x93;
    *(uint8_t*)0x7fff001fed3c = 0xd;
    *(uint8_t*)0x7fff001fed3b = 0x1d;
    *(uint8_t*)0x7fff001fed3a = 0xf1;
    *(uint8_t*)0x7fff001fed39 = 0x22;
    *(uint64_t*)0x7fff001fed38 = v12273;

    // 0x1422b5141: mov r15d, dword ptr [rbp - 0x18]
    *(bytes<0>*)<sym> = t857;

    // 0x1422b5145: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t858;
    *(uint8_t*)0x7fff001fed9e = t859;
    *(uint8_t*)0x7fff001fed9d = t860;
    *(uint8_t*)0x7fff001fed9c = t861;
    *(uint8_t*)0x7fff001fed9b = t815;
    *(uint8_t*)0x7fff001fed9a = t816;
    *(uint8_t*)0x7fff001fed99 = t817;
    *(uint64_t*)0x7fff001fed98 = v12431;

    // 0x1422b517c: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = t862;
    *(uint8_t*)0x7fff001fee1e = t863;
    *(uint8_t*)0x7fff001fee1d = t864;
    *(uint8_t*)0x7fff001fee1c = t865;
    *(uint8_t*)0x7fff001fee1b = t825;
    *(uint8_t*)0x7fff001fee1a = t826;
    *(uint8_t*)0x7fff001fee19 = t827;
    *(uint64_t*)0x7fff001fee18 = v12333;

    // 0x1422b5184: sub qword ptr [rbp - 0xd8], r8
    *(uint8_t*)0x7fff001fed5f = t866;
    *(uint8_t*)0x7fff001fed5e = t867;
    *(uint8_t*)0x7fff001fed5d = t868;
    *(uint8_t*)0x7fff001fed5c = t869;
    *(uint8_t*)0x7fff001fed5b = t870;
    *(uint8_t*)0x7fff001fed5a = t871;
    *(uint8_t*)0x7fff001fed59 = t872;
    *(uint64_t*)0x7fff001fed58 = t448;

    // 0x1422b518e: mov qword ptr [rbp - 0xf0], r10
    *(uint8_t*)0x7fff001fed47 = t873;
    *(uint8_t*)0x7fff001fed46 = t874;
    *(uint8_t*)0x7fff001fed45 = t875;
    *(uint8_t*)0x7fff001fed44 = t876;
    *(uint8_t*)0x7fff001fed43 = t877;
    *(uint8_t*)0x7fff001fed42 = t878;
    *(uint8_t*)0x7fff001fed41 = t879;
    *(uint64_t*)0x7fff001fed40 = v12517;

    // 0x1422b5195: sub qword ptr [rbp - 0x30], r8
    *(uint8_t*)0x7fff001fee07 = t880;
    *(uint8_t*)0x7fff001fee06 = t881;
    *(uint8_t*)0x7fff001fee05 = t882;
    *(uint8_t*)0x7fff001fee04 = t883;
    *(uint8_t*)0x7fff001fee03 = t884;
    *(uint8_t*)0x7fff001fee02 = t885;
    *(uint8_t*)0x7fff001fee01 = t886;
    *(uint64_t*)0x7fff001fee00 = t449;

    // 0x1422b51d4: mov qword ptr [rbp - 0x28], r15
    *(uint8_t*)0x7fff001fee0f = t887;
    *(uint8_t*)0x7fff001fee0e = t888;
    *(uint8_t*)0x7fff001fee0d = t889;
    *(uint8_t*)0x7fff001fee0c = t890;
    *(uint8_t*)0x7fff001fee0b = t891;
    *(uint8_t*)0x7fff001fee0a = t892;
    *(uint8_t*)0x7fff001fee09 = t893;
    *(uint64_t*)0x7fff001fee08 = v12597;

    // 0x1422b51ec: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v12630;

    // 0x1422b5207: mov qword ptr [rbp - 0x48], rbx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12665;

    // 0x1422b5223: mov qword ptr [rbp - 0xa8], rbx
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v12700;

    // 0x1422b5248: mov qword ptr [rbp - 0xa0], r12
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v12737;

    // 0x1422b5278: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12793;

    // 0x1422b5295: mov qword ptr [rax], r12
    *(uint8_t*)0x7fff001fee47 = t894;
    *(uint8_t*)0x7fff001fee46 = t895;
    *(uint8_t*)0x7fff001fee45 = t896;
    *(uint8_t*)0x7fff001fee44 = t897;
    *(uint8_t*)0x7fff001fee43 = t898;
    *(uint8_t*)0x7fff001fee42 = t899;
    *(uint8_t*)0x7fff001fee41 = t900;
    *(uint64_t*)0x7fff001fee40 = v12836;

    // 0x1422b5298: mov qword ptr [rax + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t901;
    *(uint8_t*)0x7fff001fee4e = t902;
    *(uint8_t*)0x7fff001fee4d = t903;
    *(uint8_t*)0x7fff001fee4c = t904;
    *(uint8_t*)0x7fff001fee4b = t905;
    *(uint8_t*)0x7fff001fee4a = t906;
    *(uint8_t*)0x7fff001fee49 = t907;
    *(uint64_t*)0x7fff001fee48 = v12826;

    // 0x1422b532a: mov qword ptr [rdi + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t908;
    *(uint8_t*)0x7fff001fee76 = t909;
    *(uint8_t*)0x7fff001fee75 = t910;
    *(uint8_t*)0x7fff001fee74 = t911;
    *(uint8_t*)0x7fff001fee73 = t912;
    *(uint8_t*)0x7fff001fee72 = t913;
    *(uint8_t*)0x7fff001fee71 = t914;
    *(uint64_t*)0x7fff001fee70 = v13025;

    // 0x1422b5352: mov qword ptr [rdi + 0x48], rax
    *(uint8_t*)0x7fff001fee8f = t915;
    *(uint8_t*)0x7fff001fee8e = t916;
    *(uint8_t*)0x7fff001fee8d = t917;
    *(uint8_t*)0x7fff001fee8c = t918;
    *(uint8_t*)0x7fff001fee8b = t919;
    *(uint8_t*)0x7fff001fee8a = t920;
    *(uint8_t*)0x7fff001fee89 = t921;
    *(uint64_t*)0x7fff001fee88 = v13085;

    // 0x1422b536e: mov qword ptr [rdi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t922;
    *(uint8_t*)0x7fff001fee96 = t923;
    *(uint8_t*)0x7fff001fee95 = t924;
    *(uint8_t*)0x7fff001fee94 = t925;
    *(uint8_t*)0x7fff001fee93 = t926;
    *(uint8_t*)0x7fff001fee92 = t927;
    *(uint8_t*)0x7fff001fee91 = t928;
    *(uint64_t*)0x7fff001fee90 = v13120;

    // 0x1422b538a: mov qword ptr [rdi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t929;
    *(uint8_t*)0x7fff001feece = t930;
    *(uint8_t*)0x7fff001feecd = t931;
    *(uint8_t*)0x7fff001feecc = t932;
    *(uint8_t*)0x7fff001feecb = t933;
    *(uint8_t*)0x7fff001feeca = t934;
    *(uint8_t*)0x7fff001feec9 = t935;
    *(uint64_t*)0x7fff001feec8 = v13155;

    // 0x1422b5418: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t936;
    *(uint8_t*)0x7fff001fef2e = t937;
    *(uint8_t*)0x7fff001fef2d = t938;
    *(uint8_t*)0x7fff001fef2c = t939;
    *(uint8_t*)0x7fff001fef2b = t940;
    *(uint8_t*)0x7fff001fef2a = t941;
    *(uint8_t*)0x7fff001fef29 = t942;
    *(uint64_t*)0x7fff001fef28 = v13326;

    // 0x1422b5480: mov qword ptr [r15 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t943;
    *(uint8_t*)0x7fff001fef36 = t944;
    *(uint8_t*)0x7fff001fef35 = t945;
    *(uint8_t*)0x7fff001fef34 = t946;
    *(uint8_t*)0x7fff001fef33 = t947;
    *(uint8_t*)0x7fff001fef32 = t948;
    *(uint8_t*)0x7fff001fef31 = t949;
    *(uint64_t*)0x7fff001fef30 = v13469;

    // 0x1422b549f: mov qword ptr [r15 + 0x120], rax
    *(uint8_t*)0x7fff001fef67 = t950;
    *(uint8_t*)0x7fff001fef66 = t951;
    *(uint8_t*)0x7fff001fef65 = t952;
    *(uint8_t*)0x7fff001fef64 = t953;
    *(uint8_t*)0x7fff001fef63 = t954;
    *(uint8_t*)0x7fff001fef62 = t955;
    *(uint8_t*)0x7fff001fef61 = t956;
    *(uint64_t*)0x7fff001fef60 = v13504;

    // 0x1422b54b7: mov qword ptr [r15 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t957;
    *(uint8_t*)0x7fff001fef96 = t958;
    *(uint8_t*)0x7fff001fef95 = t959;
    *(uint8_t*)0x7fff001fef94 = t960;
    *(uint8_t*)0x7fff001fef93 = t961;
    *(uint8_t*)0x7fff001fef92 = t962;
    *(uint8_t*)0x7fff001fef91 = t963;
    *(uint64_t*)0x7fff001fef90 = v13537;

    // 0x1422b54d6: mov qword ptr [r15 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t964;
    *(uint8_t*)0x7fff001fef9e = t965;
    *(uint8_t*)0x7fff001fef9d = t966;
    *(uint8_t*)0x7fff001fef9c = t967;
    *(uint8_t*)0x7fff001fef9b = t968;
    *(uint8_t*)0x7fff001fef9a = t969;
    *(uint8_t*)0x7fff001fef99 = t970;
    *(uint64_t*)0x7fff001fef98 = v13572;

    // 0x1422b550d: mov qword ptr [r15 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t971;
    *(uint8_t*)0x7fff001fefb6 = t972;
    *(uint8_t*)0x7fff001fefb5 = t973;
    *(uint8_t*)0x7fff001fefb4 = t974;
    *(uint8_t*)0x7fff001fefb3 = t975;
    *(uint8_t*)0x7fff001fefb2 = t976;
    *(uint8_t*)0x7fff001fefb1 = t977;
    *(uint64_t*)0x7fff001fefb0 = v13649;

    // 0x1422b5518: mov qword ptr [r15 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v13668;

    // 0x1422b5530: mov qword ptr [r15 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v13683;

    // 0x1422b554c: mov qword ptr [r15 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t978;
    *(uint8_t*)0x7fff001fefee = t979;
    *(uint8_t*)0x7fff001fefed = t980;
    *(uint8_t*)0x7fff001fefec = t981;
    *(uint8_t*)0x7fff001fefeb = t982;
    *(uint8_t*)0x7fff001fefea = t983;
    *(uint8_t*)0x7fff001fefe9 = t984;
    *(uint64_t*)0x7fff001fefe8 = v13714;

    // 0x140492145: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0x21;
    *(uint64_t*)0x7fff001fee38 = 0x14049214a;

    // 0x140492152: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0x21;
    *(uint64_t*)0x7fff001feff8 = 0x140492156;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t985;
    *(uint8_t*)0x7fff001feff6 = t986;
    *(uint8_t*)0x7fff001feff5 = t987;
    *(uint8_t*)0x7fff001feff4 = t988;
    *(uint8_t*)0x7fff001feff3 = t989;
    *(uint8_t*)0x7fff001feff2 = t990;
    *(uint8_t*)0x7fff001feff1 = t991;
    *(uint64_t*)0x7fff001feff0 = v13863;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t992;
    *(uint8_t*)0x7fff001fefee = t993;
    *(uint8_t*)0x7fff001fefed = t994;
    *(uint8_t*)0x7fff001fefec = t995;
    *(uint8_t*)0x7fff001fefeb = t996;
    *(uint8_t*)0x7fff001fefea = t997;
    *(uint8_t*)0x7fff001fefe9 = t998;
    *(uint64_t*)0x7fff001fefe8 = v13839;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t999;
    *(uint8_t*)0x7fff001fefe6 = t1000;
    *(uint8_t*)0x7fff001fefe5 = t1001;
    *(uint8_t*)0x7fff001fefe4 = t1002;
    *(uint8_t*)0x7fff001fefe3 = t1003;
    *(uint8_t*)0x7fff001fefe2 = t1004;
    *(uint8_t*)0x7fff001fefe1 = t1005;
    *(uint64_t*)0x7fff001fefe0 = v13861;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = t1006;
    *(uint8_t*)0x7fff001fefde = t1007;
    *(uint8_t*)0x7fff001fefdd = t1008;
    *(uint8_t*)0x7fff001fefdc = t1009;
    *(uint8_t*)0x7fff001fefdb = t1010;
    *(uint8_t*)0x7fff001fefda = t1011;
    *(uint8_t*)0x7fff001fefd9 = t1012;
    *(uint64_t*)0x7fff001fefd8 = v13837;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1013;
    *(uint8_t*)0x7fff001fefd6 = t1014;
    *(uint8_t*)0x7fff001fefd5 = t1015;
    *(uint8_t*)0x7fff001fefd4 = t1016;
    *(uint8_t*)0x7fff001fefd3 = t1017;
    *(uint8_t*)0x7fff001fefd2 = t1018;
    *(uint8_t*)0x7fff001fefd1 = t1019;
    *(uint64_t*)0x7fff001fefd0 = v13847;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t1020;
    *(uint8_t*)0x7fff001fefce = t1021;
    *(uint8_t*)0x7fff001fefcd = t1022;
    *(uint8_t*)0x7fff001fefcc = t1023;
    *(uint8_t*)0x7fff001fefcb = t1024;
    *(uint8_t*)0x7fff001fefca = t1025;
    *(uint8_t*)0x7fff001fefc9 = t1026;
    *(uint64_t*)0x7fff001fefc8 = v13879;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1027;
    *(uint8_t*)0x7fff001fefc6 = t1028;
    *(uint8_t*)0x7fff001fefc5 = t1029;
    *(uint8_t*)0x7fff001fefc4 = t1030;
    *(uint8_t*)0x7fff001fefc3 = t1031;
    *(uint8_t*)0x7fff001fefc2 = t1032;
    *(uint8_t*)0x7fff001fefc1 = t1033;
    *(uint64_t*)0x7fff001fefc0 = v13869;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t1034;
    *(uint8_t*)0x7fff001fefbe = t1035;
    *(uint8_t*)0x7fff001fefbd = t1036;
    *(uint8_t*)0x7fff001fefbc = t1037;
    *(uint8_t*)0x7fff001fefbb = t1038;
    *(uint8_t*)0x7fff001fefba = t1039;
    *(uint8_t*)0x7fff001fefb9 = t1040;
    *(uint64_t*)0x7fff001fefb8 = v13877;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t1041;
    *(uint8_t*)0x7fff001fef16 = t1042;
    *(uint8_t*)0x7fff001fef15 = t1043;
    *(uint8_t*)0x7fff001fef14 = t1044;
    *(uint8_t*)0x7fff001fef13 = t1045;
    *(uint8_t*)0x7fff001fef12 = t1046;
    *(uint8_t*)0x7fff001fef11 = t1047;
    *(uint64_t*)0x7fff001fef10 = v13883;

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
    *(uint8_t*)0xc7ac146427047829 = t1048;
    *(uint8_t*)0xc7ac146427047829 = t1048;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1049;
    *(uint8_t*)0xc7ac146427047829 = t1049;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1050;
    *(uint8_t*)0xc7ac146427047829 = t1050;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1051;
    *(uint8_t*)0xc7ac146427047829 = t1051;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1052;
    *(uint8_t*)0xc7ac146427047829 = t1052;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1053;
    *(uint8_t*)0xc7ac146427047829 = t1053;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1054;
    *(uint8_t*)0xc7ac146427047829 = t1054;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1055;
    *(uint8_t*)0xc7ac146427047829 = t1055;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1056;
    *(uint8_t*)0xc7ac146427047829 = t1056;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1057;
    *(uint8_t*)0xc7ac146427047829 = t1057;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1058;
    *(uint8_t*)0xc7ac146427047829 = t1058;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1059;
    *(uint8_t*)0xc7ac146427047829 = t1059;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1060;
    *(uint8_t*)0xc7ac146427047829 = t1060;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1061;
    *(uint8_t*)0xc7ac146427047829 = t1061;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1062;
    *(uint8_t*)0xc7ac146427047829 = t1062;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1063;
    *(uint8_t*)0xc7ac146427047829 = t1063;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1064;
    *(uint8_t*)0xc7ac146427047829 = t1064;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1065;
    *(uint8_t*)0xc7ac146427047829 = t1065;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1066;
    *(uint8_t*)0xc7ac146427047829 = t1066;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1067;
    *(uint8_t*)0xc7ac146427047829 = t1067;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1068;
    *(uint8_t*)0xc7ac146427047829 = t1068;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1069;
    *(uint8_t*)0xc7ac146427047829 = t1069;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1070;
    *(uint8_t*)0xc7ac146427047829 = t1070;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1071;
    *(uint8_t*)0xc7ac146427047829 = t1071;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1072;
    *(uint8_t*)0xc7ac146427047829 = t1072;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1073;
    *(uint8_t*)0xc7ac146427047829 = t1073;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1074;
    *(uint8_t*)0xc7ac146427047829 = t1074;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1075;
    *(uint8_t*)0xc7ac146427047829 = t1075;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1076;
    *(uint8_t*)0xc7ac146427047829 = t1076;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1077;
    *(uint8_t*)0xc7ac146427047829 = t1077;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1078;
    *(uint8_t*)0xc7ac146427047829 = t1078;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1079;
    *(uint8_t*)0xc7ac146427047829 = t1079;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1080;
    *(uint8_t*)0xc7ac146427047829 = t1080;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1081;
    *(uint8_t*)0xc7ac146427047829 = t1081;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1082;
    *(uint8_t*)0xc7ac146427047829 = t1082;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1083;
    *(uint8_t*)0xc7ac146427047829 = t1083;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1084;
    *(uint8_t*)0xc7ac146427047829 = t1084;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1085;
    *(uint8_t*)0xc7ac146427047829 = t1085;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1086;
    *(uint8_t*)0xc7ac146427047829 = t1086;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1087;
    *(uint8_t*)0xc7ac146427047829 = t1087;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t1088;
    *(uint8_t*)0xc7ac146427047829 = t1088;
```
