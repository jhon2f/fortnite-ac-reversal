# Devirtualized pseudocode — chain driver_14049b94a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14049b94a` |
| seed | `0x3221278efc1c2d1c` |
| insns_emulated | `4000` |
| expected_insns | `1058` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25570` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1820 |
| raw mem_writes | 6235 |
| stmts after lifting | 8055 |
| constant-only writes before fold | 6271 |
| constant-only writes after fold  | 6271 |
| byte-stores coalesced | 228 |
| stmts killed by DCE | 5686 |
| CSE duplicate RHS avoided | 39 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.17 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25572
```

## CSE common sub-expressions

```
    t1 = (v4465 - v4467)
    t2 = (v4458 + v4469)
    t3 = (v4485 + v4477)
    t4 = (v4560 + v4469)
    t5 = (v4577 + v4569)
    t6 = (v4229 - v4501)
    t7 = (v4650 + v4641)
    t8 = (v4666 + v4658)
    t9 = (v5018 ^ v5016)
   t10 = (v5020 * v5016)
   t11 = (v5031 >> 0x3c)
   t12 = (v5040 >> 0x20)
   t13 = (v5042 >> (zext<64>(extract<7:0>(v5033)) & 0x3f))
   t14 = (v5058 ^ v5056)
   t15 = (v5060 * v5056)
   t16 = (v5071 >> 0x3c)
   t17 = (v5080 >> 0x20)
   t18 = (v5082 >> (zext<64>(extract<7:0>(v5073)) & 0x3f))
   t19 = (v5049 ^ v5027)
   t20 = (v5096 * v5016)
   t21 = (v5089 ^ v5067)
   t22 = (v5107 * v5056)
   t23 = (v5114 ^ v5103)
   t24 = (v5125 ^ v5118)
   t25 = (v5136 ^ v5134)
   t26 = (v5138 * v5134)
   t27 = (v5149 >> 0x3c)
   t28 = (v5158 >> 0x20)
   t29 = (v5160 >> (zext<64>(extract<7:0>(v5151)) & 0x3f))
   t30 = (v5167 ^ v5145)
   t31 = (v5174 * v5134)
   t32 = (v5181 ^ v5103)
   t33 = (v5192 ^ v5185)
   t34 = (v5194 | v5127)
   t35 = concat(extract<63:8>(v5127), ((v5295 == 1) ? 0x1 : 0x0))
   t36 = (v5301 ^ v5299)
   t37 = (v5303 * v5299)
   t38 = (v5314 >> 0x3c)
   t39 = (v5323 >> 0x20)
   t40 = (v5325 >> (zext<64>(extract<7:0>(v5316)) & 0x3f))
   t41 = (v5332 ^ v5310)
   t42 = (v5339 * v5299)
   t43 = concat(0x0, (0x1 & ((v5295 == 1) ? 0x1 : 0x0)))
   t44 = (v5346 ^ v5103)
   t45 = concat(0x0, ((v5379 == 1) ? 0x1 : 0x0))
   t46 = (v5387 ^ v5385)
   t47 = (v5389 * v5385)
   t48 = (v5400 >> 0x3c)
   t49 = (v5409 >> 0x20)
   t50 = (v5411 >> (zext<64>(extract<7:0>(v5402)) & 0x3f))
   t51 = zext<?>(v5426)
   t52 = zext<?>(v5429)
   t53 = (v5418 ^ v5396)
   t54 = (v5448 * v5385)
   t55 = (v5461 ^ v5459)
   t56 = (v5463 * v5459)
   t57 = (v5474 >> 0x3c)
   t58 = (v5483 >> 0x20)
   t59 = (v5485 >> (zext<64>(extract<7:0>(v5476)) & 0x3f))
   t60 = (v5455 ^ v5103)
   t61 = (v5492 ^ v5470)
   t62 = (v5517 * v5459)
   t63 = (v5530 ^ v5528)
   t64 = (v5532 * v5528)
   t65 = (v5543 >> 0x3c)
   t66 = (v5552 >> 0x20)
   t67 = (v5554 >> (zext<64>(extract<7:0>(v5545)) & 0x3f))
   t68 = (v5561 ^ v5539)
   t69 = (v5568 * v5528)
   t70 = (v5524 ^ v5575)
   t71 = (v5586 ^ v5579)
   t72 = (v5597 ^ v5595)
   t73 = (v5599 * v5595)
   t74 = (v5610 >> 0x3c)
   t75 = (v5619 >> 0x20)
   t76 = (v5621 >> (zext<64>(extract<7:0>(v5612)) & 0x3f))
   t77 = (v5628 ^ v5606)
   t78 = (v5635 * v5595)
   t79 = (v5642 ^ v5575)
   t80 = (v5653 ^ v5646)
   t81 = (v5670 + v5499)
   t82 = (v5672 + v5662)
   t83 = (v5680 * v5430)
   t84 = (v5662 - v5688)
   t85 = (v5711 + v5703)
   t86 = (v5655 | v5588)
   t87 = concat(extract<63:8>(v5588), ((v5743 == 1) ? 0x1 : 0x0))
   t88 = concat(extract<63:8>(v5588), 0x0)
   t89 = (v5756 ^ v5754)
   t90 = (v5758 * v5754)
   t91 = (v5769 >> 0x3c)
   t92 = (v5778 >> 0x20)
   t93 = (v5780 >> (zext<64>(extract<7:0>(v5771)) & 0x3f))
   t94 = (v5787 ^ v5765)
   t95 = (v5794 * v5754)
   t96 = (v5801 ^ v5575)
   t97 = concat(0x0, ((v5827 == 1) ? 0x1 : 0x0))
   t98 = (v4244 ^ v5839)
   t99 = (v5841 * v5839)
  t100 = (v5852 >> 0x3c)
  t101 = (v5861 >> 0x20)
  t102 = (v5863 >> (zext<64>(extract<7:0>(v5854)) & 0x3f))
  t103 = (v5870 ^ v5848)
  t104 = (v5897 * v5839)
  t105 = (v5904 ^ v5575)
  t106 = (v5703 + v5908)
  t107 = (v5936 + v5928)
  t108 = (v6015 + v5965)
  t109 = (v5703 + v6364)
  t110 = (v6414 + v6406)
  t111 = (v6432 + v5688)
  t112 = (v6464 + v6456)
  t113 = (v6531 - v6588)
  t114 = (v6608 - v6584)
  t115 = (v6632 * v6634)
  t116 = (v6616 - v6636)
  t117 = (v6596 - v6636)
  t118 = (v6624 + v6636)
  t119 = (v6740 - v6604)
  t120 = -(v6604)
  t121 = (v6770 + v6788)
  t122 = (v6780 - v6788)
  t123 = (v6871 * v6853)
  t124 = (v6873 + v6792)
  t125 = (v7157 * v7159)
  t126 = (v7165 - v7161)
  t127 = (v7228 * v7159)
  t128 = (v7218 - v7236)
  t129 = (v7259 + v7251)
  t130 = (v7275 | v7284)
  t131 = (v7286 | v6990)
  t132 = (v6909 + v7300)
  t133 = (v7293 * v7302)
  t134 = (v7300 & 0xffffffffffffff00)
  t135 = (v7308 + v5975)
  t136 = (v7323 * v7315)
  t137 = (v7329 * v7315)
  t138 = (v7325 + v6909)
  t139 = (v7331 + v6909)
  t140 = (v7335 - v7304)
  t141 = (v7343 - v7304)
  t142 = (v7304 + v6889)
  t143 = (v7395 + v7387)
  t144 = (v7499 | v7284)
  t145 = (v7520 * v7529)
  t146 = (v7149 - v7161)
  t147 = (v7600 + v7161)
  t148 = (v7643 - v7582)
  t149 = (v7645 + v7653)
  t150 = (v7663 | v7282)
  t151 = (v7672 | v6983)
  t152 = (v7655 * v7679)
  t153 = (v7686 + v7584)
  t154 = (v7722 - v7715)
  t155 = (v7732 + v7724)
  t156 = (v7734 * v7690)
  t157 = (v7748 + v7742)
  t158 = (v7840 - v7834)
  t159 = (v7856 * v6853)
  t160 = (v7864 + v7848)
  t161 = (v7887 + v5499)
  t162 = (v7889 * v5430)
  t163 = (v7901 - v7897)
  t164 = (v7897 + v7911)
  t165 = (v7921 - v7913)
  t166 = (v7953 - v7937)
  t167 = (v7979 + v7977)
  t168 = (v7997 + v7989)
  t169 = (v8094 + v5908)
  t170 = (v8129 + v8121)
  t171 = (v8151 + v8143)
  t172 = (v8173 + v8165)
  t173 = (v8195 + v7236)
  t174 = (v8243 + v8235)
  t175 = (v8245 + v6480)
  t176 = (v8443 * v8441)
  t177 = (v8449 >> 0x20)
  t178 = (v8458 >> 0x3c)
  t179 = (v8467 >> (zext<64>(extract<7:0>(v8460)) & 0x3f))
  t180 = (v8435 - v8437)
  t181 = concat(extract<63:8>(v8855), 0x0)
  t182 = (v9385 + v8331)
  t183 = (v9409 - v9392)
  t184 = (v9434 + v9424)
  t185 = (v9454 - v9392)
  t186 = (v9456 - v9450)
  t187 = (v9472 + v9464)
  t188 = (v9450 + v9392)
  t189 = (v9576 ^ v9694)
  t190 = (v9698 * v9694)
  t191 = (v9709 >> 0x3c)
  t192 = (v9718 >> 0x20)
  t193 = (v9720 >> (zext<64>(extract<7:0>(v9711)) & 0x3f))
  t194 = (v9736 ^ v9734)
  t195 = (v9738 * v9734)
  t196 = (v9749 >> 0x3c)
  t197 = (v9758 >> 0x20)
  t198 = (v9760 >> (zext<64>(extract<7:0>(v9751)) & 0x3f))
  t199 = (v9727 ^ v9705)
  t200 = (v9774 * v9694)
  t201 = (v9767 ^ v9745)
  t202 = (v9785 * v9734)
  t203 = (v9781 ^ v9792)
  t204 = (v9803 + v9796)
  t205 = (v9815 ^ v9813)
  t206 = (v9817 * v9813)
  t207 = (v9828 >> 0x3c)
  t208 = (v9837 >> 0x20)
  t209 = (v9839 >> (zext<64>(extract<7:0>(v9830)) & 0x3f))
  t210 = (v9846 ^ v9824)
  t211 = (v9853 * v9813)
  t212 = (v9860 ^ v9792)
  t213 = (v9871 ^ v9864)
  t214 = (v9882 ^ v9880)
  t215 = (v9895 * v9880)
  t216 = (v9906 >> 0x3c)
  t217 = (v9915 >> 0x20)
  t218 = (v9917 >> (zext<64>(extract<7:0>(v9908)) & 0x3f))
  t219 = (v9924 ^ v9902)
  t220 = (v9931 * v9880)
  t221 = (v9938 ^ v9792)
  t222 = (v9949 ^ v9942)
  t223 = (v9951 | v9873)
  t224 = concat(0x0, ((v9970 == 1) ? 0x1 : 0x0))
  t225 = (v9696 ^ v9974)
  t226 = (v9976 * v9974)
  t227 = (v9987 >> 0x3c)
  t228 = (v9996 >> 0x20)
  t229 = (v9998 >> (zext<64>(extract<7:0>(v9989)) & 0x3f))
  t230 = (v10005 ^ v9983)
  t231 = (v10012 * v9974)
  t232 = (v10019 ^ v9792)
  t233 = concat(0x0, ((v10045 == 1) ? 0x1 : 0x0))
  t234 = zext<?>(v10253)
  t235 = (v9805 * v10261)
  t236 = (v10456 - v10443)
  t237 = (v10479 + v10443)
  t238 = (v10667 - v10685)
  t239 = (v10701 + v10693)
  t240 = (v10719 ^ v10717)
  t241 = (v10721 * v10717)
  t242 = (v10732 >> 0x3c)
  t243 = (v10741 >> 0x20)
  t244 = (v10743 >> (zext<64>(extract<7:0>(v10734)) & 0x3f))
  t245 = (v10750 ^ v10728)
  t246 = (v10765 * v10717)
  t247 = (v10778 ^ v10776)
  t248 = (v10780 * v10776)
  t249 = (v10791 >> 0x3c)
  t250 = (v10800 >> 0x20)
  t251 = (v10802 >> (zext<64>(extract<7:0>(v10793)) & 0x3f))
  t252 = (v10809 ^ v10787)
  t253 = (v10816 * v10776)
  t254 = (v10823 ^ v10772)
  t255 = (v10834 ^ v10827)
  t256 = (v10845 ^ v10843)
  t257 = (v10847 * v10843)
  t258 = (v10858 >> 0x3c)
  t259 = (v10867 >> 0x20)
  t260 = (v10869 >> (zext<64>(extract<7:0>(v10860)) & 0x3f))
  t261 = (v10876 ^ v10854)
  t262 = (v10883 * v10843)
  t263 = (v10890 ^ v10772)
  t264 = (v10903 ^ v10901)
  t265 = (v10916 * v10901)
  t266 = (v10927 >> 0x3c)
  t267 = (v10936 >> 0x20)
  t268 = (v10938 >> (zext<64>(extract<7:0>(v10929)) & 0x3f))
  t269 = (v10952 ^ v10894)
  t270 = (v10954 | v10836)
  t271 = (v10945 ^ v10923)
  t272 = (v10968 * v10901)
  t273 = (v10975 ^ v10772)
  t274 = (v10986 ^ v10979)
  t275 = (v11015 - v10757)
  t276 = (v10988 | v10961)
  t277 = concat(0x0, ((v11054 == 1) ? 0x1 : 0x0))
  t278 = (v11060 ^ v11058)
  t279 = (v11062 * v11058)
  t280 = (v11073 >> 0x3c)
  t281 = (v11082 >> 0x20)
  t282 = (v11084 >> (zext<64>(extract<7:0>(v11075)) & 0x3f))
  t283 = (v11091 ^ v11069)
  t284 = (v11098 * v11058)
  t285 = (v11105 ^ v10772)
  t286 = (v11127 - v10757)
  t287 = (v11158 + v11150)
  t288 = (v11228 ^ v11224)
  t289 = (v11230 * v11224)
  t290 = (v11241 >> 0x3c)
  t291 = (v11250 >> 0x20)
  t292 = (v11252 >> (zext<64>(extract<7:0>(v11243)) & 0x3f))
  t293 = (v11259 ^ v11237)
  t294 = (v11275 ^ v11273)
  t295 = (v11277 * v11273)
  t296 = (v11288 >> 0x3c)
  t297 = (v11297 >> 0x20)
  t298 = (v11299 >> (zext<64>(extract<7:0>(v11290)) & 0x3f))
  t299 = (v11266 * v11224)
  t300 = (v11306 ^ v11284)
  t301 = (v11317 * v11273)
  t302 = (v11354 - v11346)
  t303 = (v11313 ^ v11324)
  t304 = concat(0x0, ((v11403 == 1) ? 0x1 : 0x0))
  t305 = (v11416 ^ v11414)
  t306 = (v11418 * v11414)
  t307 = (v11429 >> 0x3c)
  t308 = (v11438 >> 0x20)
  t309 = (v11440 >> (zext<64>(extract<7:0>(v11431)) & 0x3f))
  t310 = (v11447 ^ v11425)
  t311 = (v11454 * v11414)
  t312 = zext<?>(v11465)
  t313 = (v11461 ^ v11324)
  t314 = concat(0x0, ((v11497 == 1) ? 0x1 : 0x0))
  t315 = (v11510 ^ v11508)
  t316 = (v11512 * v11508)
  t317 = (v11523 >> 0x3c)
  t318 = (v11532 >> 0x20)
  t319 = (v11534 >> (zext<64>(extract<7:0>(v11525)) & 0x3f))
  t320 = (v11541 ^ v11519)
  t321 = (v11565 * v11508)
  t322 = (v11572 ^ v11324)
  t323 = concat(0x0, ((v11598 == 1) ? 0x1 : 0x0))
  t324 = zext<?>(v11602)
  t325 = (v11226 ^ v11612)
  t326 = (v11614 * v11612)
  t327 = (v11625 >> 0x3c)
  t328 = (v11634 >> 0x20)
  t329 = (v11636 >> (zext<64>(extract<7:0>(v11627)) & 0x3f))
  t330 = zext<?>(v11650)
  t331 = zext<?>(v11653)
  t332 = (v11643 ^ v11621)
  t333 = (v11670 * v11612)
  t334 = (v11677 ^ v11324)
  t335 = (v11688 - v10757)
  t336 = (v11722 + v11714)
  t337 = (v11346 + v10058)
  t338 = (v11748 + v11740)
  t339 = (v11835 + v10071)
  t340 = (v11855 - v11851)
  t341 = (v11952 - v11954)
  t342 = concat(extract<63:8>(v11863), 0x0)
  t343 = (v12054 - v12052)
  t344 = (v12188 - v12179)
  t345 = (v12198 + v12190)
  t346 = (v12299 - v12186)
  t347 = (v12313 - v12297)
  t348 = zext<?>(v12504)
  t349 = zext<?>(v12514)
  t350 = zext<?>(v12517)
  t351 = (v12548 + v11681)
  t352 = zext<?>(v12572)
  t353 = zext<?>(v12583)
  t354 = (v12594 + v11109)
  t355 = zext<?>(v12621)
  t356 = zext<?>(v12634)
  t357 = (v12556 >> 0x20)
  t358 = zext<?>(v12650)
  t359 = zext<?>(v12822)
  t360 = (v12602 >> 0x20)
  t361 = (v12941 * v12943)
  t362 = (v12949 * v12943)
  t363 = (v12955 + v12951)
  t364 = (v12951 - v12965)
  t365 = (v12977 + v12969)
  t366 = (v12999 + v12991)
  t367 = (v13021 + v13013)
  t368 = (v13043 + v13035)
  t369 = (v13065 + v13057)
  t370 = (v12945 + v9257)
  t371 = (v13079 + v12965)
  t372 = (v13135 + v13127)
  t373 = (v13137 + v11775)
  t374 = (v13319 * v13317)
  t375 = (v13325 >> 0x20)
  t376 = (v13334 >> 0x3c)
  t377 = (v13327 >> (zext<64>(extract<7:0>(v13336)) & 0x3f))
  t378 = (v13343 ^ v13321)
  t379 = (v13352 * v13317)
  t380 = (v13359 ^ v13313)
  t381 = (v13384 * v13363)
  t382 = -(v13386)
  t383 = (v13402 * v13363)
  t384 = (v13408 ^ v13313)
  t385 = (v13410 ^ v13404)
  t386 = (v13424 * v13363)
  t387 = (v13430 - v13426)
  t388 = extract<63:56>(v2048)
  t389 = extract<55:48>(v2048)
  t390 = extract<47:40>(v2048)
  t391 = extract<39:32>(v2048)
  t392 = extract<31:24>(v2048)
  t393 = extract<23:16>(v2048)
  t394 = extract<15:8>(v2048)
  t395 = extract<63:56>(v2050)
  t396 = extract<55:48>(v2050)
  t397 = extract<47:40>(v2050)
  t398 = extract<39:32>(v2050)
  t399 = extract<31:24>(v2050)
  t400 = extract<23:16>(v2050)
  t401 = extract<15:8>(v2050)
  t402 = extract<63:56>(v2054)
  t403 = extract<55:48>(v2054)
  t404 = extract<47:40>(v2054)
  t405 = extract<39:32>(v2054)
  t406 = extract<31:24>(v2054)
  t407 = extract<23:16>(v2054)
  t408 = extract<15:8>(v2054)
  t409 = extract<63:56>(v2058)
  t410 = extract<55:48>(v2058)
  t411 = extract<47:40>(v2058)
  t412 = extract<39:32>(v2058)
  t413 = extract<31:24>(v2058)
  t414 = extract<23:16>(v2058)
  t415 = extract<15:8>(v2058)
  t416 = extract<63:56>(v2056)
  t417 = extract<55:48>(v2056)
  t418 = extract<47:40>(v2056)
  t419 = extract<39:32>(v2056)
  t420 = extract<31:24>(v2056)
  t421 = extract<23:16>(v2056)
  t422 = extract<15:8>(v2056)
  t423 = extract<63:56>(v2051)
  t424 = extract<55:48>(v2051)
  t425 = extract<47:40>(v2051)
  t426 = extract<39:32>(v2051)
  t427 = extract<31:24>(v2051)
  t428 = extract<23:16>(v2051)
  t429 = extract<15:8>(v2051)
  t430 = extract<63:56>(v2053)
  t431 = extract<55:48>(v2053)
  t432 = extract<47:40>(v2053)
  t433 = extract<39:32>(v2053)
  t434 = extract<31:24>(v2053)
  t435 = extract<23:16>(v2053)
  t436 = extract<15:8>(v2053)
  t437 = extract<63:56>(v2055)
  t438 = extract<55:48>(v2055)
  t439 = extract<47:40>(v2055)
  t440 = extract<39:32>(v2055)
  t441 = extract<31:24>(v2055)
  t442 = extract<23:16>(v2055)
  t443 = extract<15:8>(v2055)
  t444 = extract<63:56>(v2057)
  t445 = extract<55:48>(v2057)
  t446 = extract<47:40>(v2057)
  t447 = extract<39:32>(v2057)
  t448 = extract<31:24>(v2057)
  t449 = extract<23:16>(v2057)
  t450 = extract<15:8>(v2057)
  t451 = extract<63:56>(v2403)
  t452 = extract<55:48>(v2403)
  t453 = extract<47:40>(v2403)
  t454 = extract<39:32>(v2403)
  t455 = extract<31:24>(v2403)
  t456 = extract<23:16>(v2403)
  t457 = extract<15:8>(v2403)
  t458 = extract<63:56>(v2059)
  t459 = extract<55:48>(v2059)
  t460 = extract<47:40>(v2059)
  t461 = extract<39:32>(v2059)
  t462 = extract<31:24>(v2059)
  t463 = extract<23:16>(v2059)
  t464 = extract<15:8>(v2059)
  t465 = extract<63:56>(v2049)
  t466 = extract<55:48>(v2049)
  t467 = extract<47:40>(v2049)
  t468 = extract<39:32>(v2049)
  t469 = extract<31:24>(v2049)
  t470 = extract<23:16>(v2049)
  t471 = extract<15:8>(v2049)
  t472 = extract<63:56>(v4151)
  t473 = extract<55:48>(v4151)
  t474 = extract<47:40>(v4151)
  t475 = extract<39:32>(v4151)
  t476 = extract<31:24>(v4151)
  t477 = extract<23:16>(v4151)
  t478 = extract<15:8>(v4151)
  t479 = extract<63:56>(v4164)
  t480 = extract<55:48>(v4164)
  t481 = extract<47:40>(v4164)
  t482 = extract<39:32>(v4164)
  t483 = extract<31:24>(v4164)
  t484 = extract<23:16>(v4164)
  t485 = extract<15:8>(v4164)
  t486 = extract<63:56>(v4177)
  t487 = extract<55:48>(v4177)
  t488 = extract<47:40>(v4177)
  t489 = extract<39:32>(v4177)
  t490 = extract<31:24>(v4177)
  t491 = extract<23:16>(v4177)
  t492 = extract<15:8>(v4177)
  t493 = extract<63:56>(v4190)
  t494 = extract<55:48>(v4190)
  t495 = extract<47:40>(v4190)
  t496 = extract<39:32>(v4190)
  t497 = extract<31:24>(v4190)
  t498 = extract<23:16>(v4190)
  t499 = extract<15:8>(v4190)
  t500 = extract<63:56>(v4203)
  t501 = extract<55:48>(v4203)
  t502 = extract<47:40>(v4203)
  t503 = extract<39:32>(v4203)
  t504 = extract<31:24>(v4203)
  t505 = extract<23:16>(v4203)
  t506 = extract<15:8>(v4203)
  t507 = extract<63:56>(v4216)
  t508 = extract<55:48>(v4216)
  t509 = extract<47:40>(v4216)
  t510 = extract<39:32>(v4216)
  t511 = extract<31:24>(v4216)
  t512 = extract<23:16>(v4216)
  t513 = extract<15:8>(v4216)
  t514 = extract<63:56>(v4231)
  t515 = extract<55:48>(v4231)
  t516 = extract<47:40>(v4231)
  t517 = extract<39:32>(v4231)
  t518 = extract<31:24>(v4231)
  t519 = extract<23:16>(v4231)
  t520 = extract<15:8>(v4231)
  t521 = extract<63:56>(v4246)
  t522 = extract<55:48>(v4246)
  t523 = extract<47:40>(v4246)
  t524 = extract<39:32>(v4246)
  t525 = extract<31:24>(v4246)
  t526 = extract<23:16>(v4246)
  t527 = extract<15:8>(v4246)
  t528 = (v5357 - v5364)
  t529 = (0x1 & ((v5295 == 1) ? 0x1 : 0x0))
  t530 = zext<?>(v5425)
  t531 = (extract<31:0>(v5383) & v5426)
  t532 = extract<63:56>(v5430)
  t533 = extract<55:48>(v5430)
  t534 = extract<47:40>(v5430)
  t535 = extract<39:32>(v5430)
  t536 = extract<31:24>(v5429)
  t537 = extract<23:16>(v5429)
  t538 = extract<15:8>(v5429)
  t539 = extract<63:56>(v5499)
  t540 = extract<55:48>(v5499)
  t541 = extract<47:40>(v5499)
  t542 = extract<39:32>(v5499)
  t543 = extract<31:24>(v5499)
  t544 = extract<23:16>(v5499)
  t545 = extract<15:8>(v5499)
  t546 = (v5805 - v5812)
  t547 = extract<63:56>(v5908)
  t548 = extract<55:48>(v5908)
  t549 = extract<47:40>(v5908)
  t550 = extract<39:32>(v5908)
  t551 = extract<31:24>(v5908)
  t552 = extract<23:16>(v5908)
  t553 = extract<15:8>(v5908)
  t554 = extract<63:56>(v6480)
  t555 = extract<55:48>(v6480)
  t556 = extract<47:40>(v6480)
  t557 = extract<39:32>(v6480)
  t558 = extract<31:24>(v6480)
  t559 = extract<23:16>(v6480)
  t560 = extract<15:8>(v6480)
  t561 = extract<63:56>(v6817)
  t562 = extract<55:48>(v6817)
  t563 = extract<47:40>(v6817)
  t564 = extract<39:32>(v6817)
  t565 = extract<63:56>(v6835)
  t566 = extract<55:48>(v6835)
  t567 = extract<47:40>(v6835)
  t568 = extract<39:32>(v6835)
  t569 = extract<63:56>(v6853)
  t570 = extract<55:48>(v6853)
  t571 = extract<47:40>(v6853)
  t572 = extract<39:32>(v6853)
  t573 = extract<63:56>(v6488)
  t574 = extract<55:48>(v6488)
  t575 = extract<47:40>(v6488)
  t576 = extract<39:32>(v6488)
  t577 = extract<31:24>(v6488)
  t578 = extract<23:16>(v6488)
  t579 = extract<15:8>(v6488)
  t580 = extract<63:56>(v6732)
  t581 = extract<55:48>(v6732)
  t582 = extract<47:40>(v6732)
  t583 = extract<39:32>(v6732)
  t584 = extract<31:24>(v6732)
  t585 = extract<23:16>(v6732)
  t586 = extract<15:8>(v6732)
  t587 = extract<63:56>(v6885)
  t588 = extract<55:48>(v6885)
  t589 = extract<47:40>(v6885)
  t590 = extract<39:32>(v6885)
  t591 = extract<31:24>(v6885)
  t592 = extract<23:16>(v6885)
  t593 = extract<15:8>(v6885)
  t594 = extract<63:56>(v7236)
  t595 = extract<55:48>(v7236)
  t596 = extract<47:40>(v7236)
  t597 = extract<39:32>(v7236)
  t598 = extract<31:24>(v7236)
  t599 = extract<23:16>(v7236)
  t600 = extract<15:8>(v7236)
  t601 = extract<63:56>(v7411)
  t602 = extract<55:48>(v7411)
  t603 = extract<47:40>(v7411)
  t604 = extract<39:32>(v7411)
  t605 = extract<31:24>(v7411)
  t606 = extract<23:16>(v7411)
  t607 = extract<15:8>(v7411)
  t608 = extract<63:56>(v7541)
  t609 = extract<55:48>(v7541)
  t610 = extract<47:40>(v7541)
  t611 = extract<39:32>(v7541)
  t612 = extract<31:24>(v7541)
  t613 = extract<23:16>(v7541)
  t614 = extract<15:8>(v7541)
  t615 = extract<63:56>(v7624)
  t616 = extract<55:48>(v7624)
  t617 = extract<47:40>(v7624)
  t618 = extract<39:32>(v7624)
  t619 = extract<31:24>(v7624)
  t620 = extract<23:16>(v7624)
  t621 = extract<15:8>(v7624)
  t622 = extract<63:56>(v7692)
  t623 = extract<55:48>(v7692)
  t624 = extract<47:40>(v7692)
  t625 = extract<39:32>(v7692)
  t626 = extract<31:24>(v7692)
  t627 = extract<23:16>(v7692)
  t628 = extract<15:8>(v7692)
  t629 = extract<63:56>(v7756)
  t630 = extract<55:48>(v7756)
  t631 = extract<47:40>(v7756)
  t632 = extract<39:32>(v7756)
  t633 = extract<31:24>(v7756)
  t634 = extract<23:16>(v7756)
  t635 = extract<15:8>(v7756)
  t636 = extract<63:56>(v7868)
  t637 = extract<55:48>(v7868)
  t638 = extract<47:40>(v7868)
  t639 = extract<39:32>(v7868)
  t640 = extract<31:24>(v7868)
  t641 = extract<23:16>(v7868)
  t642 = extract<15:8>(v7868)
  t643 = extract<63:56>(v8011)
  t644 = extract<55:48>(v8011)
  t645 = extract<47:40>(v8011)
  t646 = extract<39:32>(v8011)
  t647 = extract<31:24>(v8011)
  t648 = extract<23:16>(v8011)
  t649 = extract<15:8>(v8011)
  t650 = extract<63:56>(v8102)
  t651 = extract<55:48>(v8102)
  t652 = extract<47:40>(v8102)
  t653 = extract<39:32>(v8102)
  t654 = extract<31:24>(v8102)
  t655 = extract<23:16>(v8102)
  t656 = extract<15:8>(v8102)
  t657 = extract<63:56>(v8325)
  t658 = extract<55:48>(v8325)
  t659 = extract<47:40>(v8325)
  t660 = extract<39:32>(v8325)
  t661 = extract<31:24>(v8325)
  t662 = extract<23:16>(v8325)
  t663 = extract<15:8>(v8325)
  t664 = extract<63:56>(v8301)
  t665 = extract<55:48>(v8301)
  t666 = extract<47:40>(v8301)
  t667 = extract<39:32>(v8301)
  t668 = extract<31:24>(v8301)
  t669 = extract<23:16>(v8301)
  t670 = extract<15:8>(v8301)
  t671 = extract<63:56>(v8309)
  t672 = extract<55:48>(v8309)
  t673 = extract<47:40>(v8309)
  t674 = extract<39:32>(v8309)
  t675 = extract<31:24>(v8309)
  t676 = extract<23:16>(v8309)
  t677 = extract<15:8>(v8309)
  t678 = extract<63:56>(v8341)
  t679 = extract<55:48>(v8341)
  t680 = extract<47:40>(v8341)
  t681 = extract<39:32>(v8341)
  t682 = extract<31:24>(v8341)
  t683 = extract<23:16>(v8341)
  t684 = extract<15:8>(v8341)
  t685 = extract<63:56>(v8339)
  t686 = extract<55:48>(v8339)
  t687 = extract<47:40>(v8339)
  t688 = extract<39:32>(v8339)
  t689 = extract<31:24>(v8339)
  t690 = extract<23:16>(v8339)
  t691 = extract<15:8>(v8339)
  t692 = extract<63:56>(v8460)
  t693 = extract<55:48>(v8460)
  t694 = extract<47:40>(v8460)
  t695 = extract<39:32>(v8460)
  t696 = extract<31:24>(v8460)
  t697 = extract<23:16>(v8460)
  t698 = extract<15:8>(v8460)
  t699 = extract<63:56>(v8504)
  t700 = extract<55:48>(v8504)
  t701 = extract<47:40>(v8504)
  t702 = extract<39:32>(v8504)
  t703 = extract<31:24>(v8504)
  t704 = extract<23:16>(v8504)
  t705 = extract<15:8>(v8504)
  t706 = extract<63:56>(v8501)
  t707 = extract<55:48>(v8501)
  t708 = extract<47:40>(v8501)
  t709 = extract<39:32>(v8501)
  t710 = extract<31:24>(v8501)
  t711 = extract<23:16>(v8501)
  t712 = extract<15:8>(v8501)
  t713 = extract<63:56>(v8485)
  t714 = extract<55:48>(v8485)
  t715 = extract<47:40>(v8485)
  t716 = extract<39:32>(v8485)
  t717 = extract<31:24>(v8485)
  t718 = extract<23:16>(v8485)
  t719 = extract<15:8>(v8485)
  t720 = extract<63:56>(v8733)
  t721 = extract<55:48>(v8733)
  t722 = extract<47:40>(v8733)
  t723 = extract<39:32>(v8733)
  t724 = extract<31:24>(v8733)
  t725 = extract<23:16>(v8733)
  t726 = extract<15:8>(v8733)
  t727 = extract<63:56>(v8780)
  t728 = extract<55:48>(v8780)
  t729 = extract<47:40>(v8780)
  t730 = extract<39:32>(v8780)
  t731 = extract<31:24>(v8780)
  t732 = extract<23:16>(v8780)
  t733 = extract<15:8>(v8780)
  t734 = extract<63:56>(v8495)
  t735 = extract<55:48>(v8495)
  t736 = extract<47:40>(v8495)
  t737 = extract<39:32>(v8495)
  t738 = extract<31:24>(v8495)
  t739 = extract<23:16>(v8495)
  t740 = extract<15:8>(v8495)
  t741 = extract<63:56>(v8445)
  t742 = extract<55:48>(v8445)
  t743 = extract<47:40>(v8445)
  t744 = extract<39:32>(v8445)
  t745 = extract<31:24>(v8445)
  t746 = extract<23:16>(v8445)
  t747 = extract<15:8>(v8445)
  t748 = extract<63:56>(v8858)
  t749 = extract<55:48>(v8858)
  t750 = extract<47:40>(v8858)
  t751 = extract<39:32>(v8858)
  t752 = extract<31:24>(v8858)
  t753 = extract<23:16>(v8858)
  t754 = extract<15:8>(v8858)
  t755 = extract<63:56>(v8323)
  t756 = extract<55:48>(v8323)
  t757 = extract<47:40>(v8323)
  t758 = extract<39:32>(v8323)
  t759 = extract<31:24>(v8323)
  t760 = extract<23:16>(v8323)
  t761 = extract<15:8>(v8323)
  t762 = extract<63:56>(v8507)
  t763 = extract<55:48>(v8507)
  t764 = extract<47:40>(v8507)
  t765 = extract<39:32>(v8507)
  t766 = extract<31:24>(v8507)
  t767 = extract<23:16>(v8507)
  t768 = extract<15:8>(v8507)
  t769 = extract<63:56>(v8331)
  t770 = extract<55:48>(v8331)
  t771 = extract<47:40>(v8331)
  t772 = extract<39:32>(v8331)
  t773 = extract<31:24>(v8331)
  t774 = extract<23:16>(v8331)
  t775 = extract<15:8>(v8331)
  t776 = extract<63:56>(v8469)
  t777 = extract<55:48>(v8469)
  t778 = extract<47:40>(v8469)
  t779 = extract<39:32>(v8469)
  t780 = extract<31:24>(v8469)
  t781 = extract<23:16>(v8469)
  t782 = extract<15:8>(v8469)
  t783 = extract<63:56>(v8855)
  t784 = extract<55:48>(v8855)
  t785 = extract<47:40>(v8855)
  t786 = extract<39:32>(v8855)
  t787 = extract<31:24>(v8855)
  t788 = extract<23:16>(v8855)
  t789 = extract<15:8>(v8855)
  t790 = extract<63:56>(v8498)
  t791 = extract<55:48>(v8498)
  t792 = extract<47:40>(v8498)
  t793 = extract<39:32>(v8498)
  t794 = extract<31:24>(v8498)
  t795 = extract<23:16>(v8498)
  t796 = extract<15:8>(v8498)
  t797 = extract<63:56>(v8451)
  t798 = extract<55:48>(v8451)
  t799 = extract<47:40>(v8451)
  t800 = extract<39:32>(v8451)
  t801 = extract<31:24>(v8451)
  t802 = extract<23:16>(v8451)
  t803 = extract<15:8>(v8451)
  t804 = extract<63:56>(v9696)
  t805 = extract<55:48>(v9696)
  t806 = extract<47:40>(v9696)
  t807 = extract<39:32>(v9696)
  t808 = extract<31:24>(v9696)
  t809 = extract<23:16>(v9696)
  t810 = extract<15:8>(v9696)
  t811 = (v10023 - v10030)
  t812 = extract<63:56>(v10071)
  t813 = extract<55:48>(v10071)
  t814 = extract<47:40>(v10071)
  t815 = extract<39:32>(v10071)
  t816 = extract<31:24>(v10071)
  t817 = extract<23:16>(v10071)
  t818 = extract<15:8>(v10071)
  t819 = extract<63:56>(v10099)
  t820 = extract<55:48>(v10099)
  t821 = extract<47:40>(v10099)
  t822 = extract<39:32>(v10099)
  t823 = extract<31:24>(v10099)
  t824 = extract<23:16>(v10099)
  t825 = extract<15:8>(v10099)
  t826 = extract<63:56>(v10112)
  t827 = extract<55:48>(v10112)
  t828 = extract<47:40>(v10112)
  t829 = extract<39:32>(v10112)
  t830 = extract<31:24>(v10112)
  t831 = extract<23:16>(v10112)
  t832 = extract<15:8>(v10112)
  t833 = extract<63:56>(v10125)
  t834 = extract<55:48>(v10125)
  t835 = extract<47:40>(v10125)
  t836 = extract<39:32>(v10125)
  t837 = extract<31:24>(v10125)
  t838 = extract<23:16>(v10125)
  t839 = extract<15:8>(v10125)
  t840 = extract<63:56>(v10138)
  t841 = extract<55:48>(v10138)
  t842 = extract<47:40>(v10138)
  t843 = extract<39:32>(v10138)
  t844 = extract<31:24>(v10138)
  t845 = extract<23:16>(v10138)
  t846 = extract<15:8>(v10138)
  t847 = extract<63:56>(v10151)
  t848 = extract<55:48>(v10151)
  t849 = extract<47:40>(v10151)
  t850 = extract<39:32>(v10151)
  t851 = extract<31:24>(v10151)
  t852 = extract<23:16>(v10151)
  t853 = extract<15:8>(v10151)
  t854 = (extract<31:0>(v10211) & extract<31:0>(v9972))
  t855 = extract<63:56>(v10254)
  t856 = extract<55:48>(v10254)
  t857 = extract<47:40>(v10254)
  t858 = extract<39:32>(v10254)
  t859 = extract<31:24>(v10253)
  t860 = extract<23:16>(v10253)
  t861 = extract<15:8>(v10253)
  t862 = extract<63:56>(v10097)
  t863 = extract<55:48>(v10097)
  t864 = extract<47:40>(v10097)
  t865 = extract<39:32>(v10097)
  t866 = extract<31:24>(v10097)
  t867 = extract<23:16>(v10097)
  t868 = extract<15:8>(v10097)
  t869 = extract<63:56>(v11109)
  t870 = extract<55:48>(v11109)
  t871 = extract<47:40>(v11109)
  t872 = extract<39:32>(v11109)
  t873 = extract<31:24>(v11109)
  t874 = extract<23:16>(v11109)
  t875 = extract<15:8>(v11109)
  t876 = extract<63:56>(v10757)
  t877 = extract<55:48>(v10757)
  t878 = extract<47:40>(v10757)
  t879 = extract<39:32>(v10757)
  t880 = extract<31:24>(v10757)
  t881 = extract<23:16>(v10757)
  t882 = extract<15:8>(v10757)
  t883 = (v11381 - v11388)
  t884 = extract<31:0>(v11405)
  t885 = (v11475 - v11482)
  t886 = ((v11497 == 1) ? 0x1 : 0x0)
  t887 = extract<31:0>(v11499)
  t888 = (v11576 - v11583)
  t889 = extract<31:0>(v11600)
  t890 = (v11650 & v11602)
  t891 = extract<63:56>(v11775)
  t892 = extract<55:48>(v11775)
  t893 = extract<47:40>(v11775)
  t894 = extract<39:32>(v11775)
  t895 = extract<31:24>(v11775)
  t896 = extract<23:16>(v11775)
  t897 = extract<15:8>(v11775)
  t898 = extract<63:56>(v12033)
  t899 = extract<55:48>(v12033)
  t900 = extract<47:40>(v12033)
  t901 = extract<39:32>(v12033)
  t902 = extract<31:24>(v12033)
  t903 = extract<23:16>(v12033)
  t904 = extract<15:8>(v12033)
  t905 = extract<63:56>(v12068)
  t906 = extract<55:48>(v12068)
  t907 = extract<47:40>(v12068)
  t908 = extract<39:32>(v12068)
  t909 = extract<31:24>(v12068)
  t910 = extract<23:16>(v12068)
  t911 = extract<15:8>(v12068)
  t912 = extract<63:56>(v12343)
  t913 = extract<55:48>(v12343)
  t914 = extract<47:40>(v12343)
  t915 = extract<39:32>(v12343)
  t916 = extract<31:24>(v12343)
  t917 = extract<23:16>(v12343)
  t918 = extract<15:8>(v12343)
  t919 = (v12514 & extract<31:0>(v11405))
  t920 = extract<31:0>(v12556)
  t921 = (v12572 + 0xbc5b9036)
  t922 = (0x1 - extract<31:0>(v12602))
  t923 = extract<31:0>(v12602)
  t924 = (extract<31:0>(v12643) - v12634)
  t925 = (extract<31:0>(v12820) - 0xde92e5a5)
  t926 = extract<31:24>(v12602)
  t927 = extract<23:16>(v12602)
  t928 = extract<15:8>(v12602)
  t929 = extract<31:24>(v12925)
  t930 = extract<23:16>(v12925)
  t931 = extract<15:8>(v12925)
  t932 = extract<7:0>(v12925)
  t933 = extract<31:0>(v12925)
  t934 = extract<63:56>(v13191)
  t935 = extract<55:48>(v13191)
  t936 = extract<47:40>(v13191)
  t937 = extract<39:32>(v13191)
  t938 = extract<31:24>(v13191)
  t939 = extract<23:16>(v13191)
  t940 = extract<15:8>(v13191)
  t941 = extract<63:56>(v13199)
  t942 = extract<55:48>(v13199)
  t943 = extract<47:40>(v13199)
  t944 = extract<39:32>(v13199)
  t945 = extract<31:24>(v13199)
  t946 = extract<23:16>(v13199)
  t947 = extract<15:8>(v13199)
  t948 = extract<63:56>(v13231)
  t949 = extract<55:48>(v13231)
  t950 = extract<47:40>(v13231)
  t951 = extract<39:32>(v13231)
  t952 = extract<31:24>(v13231)
  t953 = extract<23:16>(v13231)
  t954 = extract<15:8>(v13231)
  t955 = extract<63:56>(v13229)
  t956 = extract<55:48>(v13229)
  t957 = extract<47:40>(v13229)
  t958 = extract<39:32>(v13229)
  t959 = extract<31:24>(v13229)
  t960 = extract<23:16>(v13229)
  t961 = extract<15:8>(v13229)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141c15ea3: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1413ba548: mov rbp, rsp
    rbp = v2770;

    // 0x1413ba552: mov rbx, qword ptr [r12 + 0xc0]
    rbx = v2390;

    // 0x1413ba561: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v2406;

    // 0x1413ba569: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1413ba583: mov rdx, rax
    rdx = v2820;

    // 0x1413ba5a5: mov r8, rdx
    r8 = v2827;

    // 0x1413ba5d4: sub rax, rcx
    rax = v2919;

    // 0x1413ba5d7: imul rax, rsi
    rax = v2927;

    // 0x1413ba5de: add r9, rcx
    r9 = v2939;

    // 0x1413ba5e8: mov rsi, rdi
    rsi = v2805;

    // 0x1413ba5f9: mov rax, rsi
    rax = v2976;

    // 0x1413ba5ff: mov rcx, rax
    rcx = v2987;

    // 0x1413ba614: mov rdx, rdi
    rdx = v2805;

    // 0x1413ba630: mov rsi, rax
    rsi = v3045;

    // 0x1413ba656: add rsi, rcx
    rsi = v2992;

    // 0x1413ba68e: mov rcx, rsi
    rcx = v3091;

    // 0x1413ba69b: mov rax, rsi
    rax = v3091;

    // 0x1413ba6ce: mov r13, rsi
    r13 = v3091;

    // 0x1413ba72b: mov rax, rdi
    rax = v3071;

    // 0x1413ba72e: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x1413ba738: sub rax, r10
    rax = v3480;

    // 0x1413ba73e: mov rbx, qword ptr [rbp - 8]
    rbx = v2885;

    // 0x1413ba742: imul rax, rbx
    rax = v3496;

    // 0x1413ba75d: sub rdi, r10
    rdi = v3529;

    // 0x1413ba763: add r11, r10
    r11 = v3545;

    // 0x1413ba770: mov r9, rsi
    r9 = v3527;

    // 0x1413ba777: add r11, rdi
    r11 = v3569;

    // 0x1413ba78b: mov rax, qword ptr [rbp - 0x58]
    rax = v2673;

    // 0x1413ba78f: mov rcx, qword ptr [rax + 0xa8]
    rcx = v2315;

    // 0x1413ba7b5: add rax, rsi
    rax = v3615;

    // 0x1413ba7d5: imul rsi, rbx
    rsi = v3685;

    // 0x1413ba82b: sub r8, rdi
    r8 = v3792;

    // 0x1413ba82e: add rax, rdi
    rax = v3800;

    // 0x1413ba835: add rax, r8
    rax = v3816;

    // 0x1413ba86b: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2805;

    // 0x1413ba86f: mov rdi, rdx
    rdi = v3885;

    // 0x1413ba875: mov r8, rdx
    r8 = v3885;

    // 0x1413ba886: mov r10, r12
    r10 = v3912;

    // 0x1413ba894: add r10, rsi
    r10 = v3925;

    // 0x1413ba89e: mov r11, rbx
    r11 = v3937;

    // 0x1413ba8a5: add r11, r10
    r11 = v3929;

    // 0x1413ba8b5: add r9, r9
    r9 = v3960;

    // 0x1413ba8c2: add r14, r11
    r14 = v3975;

    // 0x1413ba8c5: mov r13, r14
    r13 = v3977;

    // 0x1413ba8c8: sub r14, r9
    r14 = v3977;

    // 0x1413ba8fb: imul r15, qword ptr [rbp - 8]
    r15 = v3875;

    // 0x1413ba91d: mov rdx, r9
    rdx = v4086;

    // 0x1413ba931: mov r9, qword ptr [rbp - 0x58]
    r9 = v2673;

    // 0x1413ba935: mov rsi, qword ptr [r9]
    rsi = v2710;

    // 0x1413ba93c: mov rsi, qword ptr [r9 + 8]
    rsi = v2048;

    // 0x1413ba944: mov rsi, qword ptr [r9 + 0x30]
    rsi = v2050;

    // 0x1413ba94f: mov rsi, qword ptr [r9 + 0x88]
    rsi = v2058;

    // 0x1413ba95d: mov rsi, qword ptr [r9 + 0xe8]
    rsi = v2051;

    // 0x1413ba96b: mov rsi, qword ptr [r9 + 0xf8]
    rsi = v2053;

    // 0x1413ba979: mov rsi, qword ptr [r9 + 0x100]
    rsi = v2055;

    // 0x1413ba987: mov rsi, qword ptr [r9 + 0x120]
    rsi = v2057;

    // 0x1413ba98e: mov r10, qword ptr [r9 + 0x150]
    r10 = v2403;

    // 0x1413ba99c: mov r10, qword ptr [r9 + 0x158]
    r10 = v2059;

    // 0x1413ba9a3: mov rbx, qword ptr [r9 + 0x170]
    rbx = v2049;

    // 0x1413ba9bb: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2955;

    // 0x1413ba9d4: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3594;

    // 0x1413baa47: add rdx, rdi
    rdx = v4421;

    // 0x1413baa62: mov r14, qword ptr [rbp - 0x50]
    r14 = v2807;

    // 0x1413baa69: mov rcx, rsi
    rcx = v4229;

    // 0x1413baa73: sub rcx, r15
    rcx = t1;

    // 0x1413baa76: add rax, rcx
    rax = t2;

    // 0x1413baa83: add rdx, rax
    rdx = t3;

    // 0x1413baa86: mov r9, qword ptr [rbp - 0x20]
    r9 = v2827;

    // 0x1413baa95: mov rax, r11
    rax = v4501;

    // 0x1413baa9b: mov rdi, rax
    rdi = v4505;

    // 0x1413baa9e: sub rdi, rdx
    rdi = v4513;

    // 0x1413baaa1: add rdx, r15
    rdx = v4467;

    // 0x1413baaa4: mov r13, qword ptr [rbp - 8]
    r13 = v2885;

    // 0x1413baaa8: imul rdi, r13
    rdi = v4515;

    // 0x1413baac8: mov rdi, r14
    rdi = v4456;

    // 0x1413baacb: add rdx, rcx
    rdx = t4;

    // 0x1413baad8: add rcx, rdx
    rcx = t5;

    // 0x1413baadf: mov r14, r9
    r14 = v4495;

    // 0x1413baae2: add r15, rcx
    r15 = v4467;

    // 0x1413baae5: sub rax, rcx
    rax = v4505;

    // 0x1413baae8: imul rax, r13
    rax = v4601;

    // 0x1413baaec: mov rdx, rdi
    rdx = v4567;

    // 0x1413bab0e: mov r15, rdi
    r15 = v4567;

    // 0x1413bab11: sub rsi, r11
    rsi = t6;

    // 0x1413bab14: add rsi, rax
    rsi = t7;

    // 0x1413bab21: add rax, rsi
    rax = t8;

    // 0x1413bab2e: mov rdi, rbx
    rdi = v4280;

    // 0x1413bab31: xor rdi, rsi
    rdi = v4676;

    // 0x1413bab38: mov rcx, rdi
    rcx = v4687;

    // 0x1413bab3f: mov rdx, rdi
    rdx = v4687;

    // 0x1413bab53: mov r9, rbx
    r9 = v4280;

    // 0x1413bab56: xor r9, r8
    r9 = v4716;

    // 0x1413bab5d: mov rcx, r9
    rcx = v4727;

    // 0x1413bab64: mov r11, r9
    r11 = v4727;

    // 0x1413bab9a: mov r8, rbx
    r8 = v4280;

    // 0x1413bab9d: xor r8, rsi
    r8 = v4794;

    // 0x1413baba4: mov rcx, r8
    rcx = v4816;

    // 0x1413babab: mov r9, r8
    r9 = v4816;

    // 0x1413babec: mov r8, rbx
    r8 = v4280;

    // 0x1413babef: xor r8, rdi
    r8 = v4914;

    // 0x1413babf6: mov rcx, r8
    rcx = v4925;

    // 0x1413babfd: mov r9, r8
    r9 = v4925;

    // 0x1413bac2c: mov rbx, rcx
    rbx = v4996;

    // 0x1413bac40: mov rdi, r10
    rdi = v4244;

    // 0x1413bac43: xor rdi, rsi
    rdi = t9;

    // 0x1413bac46: imul rdi, rsi
    rdi = t10;

    // 0x1413bac4a: mov rcx, rdi
    rcx = v5027;

    // 0x1413bac4d: shr rcx, 0x3c
    rcx = t11;

    // 0x1413bac51: mov rdx, rdi
    rdx = v5027;

    // 0x1413bac54: shr rdx, 0x20
    rdx = t12;

    // 0x1413bac58: shr rdx, cl
    rdx = t13;

    // 0x1413bac65: mov r9, r10
    r9 = v4244;

    // 0x1413bac68: xor r9, r8
    r9 = t14;

    // 0x1413bac6b: imul r9, r8
    r9 = t15;

    // 0x1413bac6f: mov rcx, r9
    rcx = v5067;

    // 0x1413bac72: shr rcx, 0x3c
    rcx = t16;

    // 0x1413bac76: mov r11, r9
    r11 = v5067;

    // 0x1413bac79: shr r11, 0x20
    r11 = t17;

    // 0x1413bac7d: shr r11, cl
    r11 = t18;

    // 0x1413bac80: xor rdx, rdi
    rdx = t19;

    // 0x1413bac83: imul rdx, rsi
    rdx = t20;

    // 0x1413bac87: xor r11, r9
    r11 = t21;

    // 0x1413bac8a: imul r11, r8
    r11 = t22;

    // 0x1413bac8e: xor r11, rdx
    r11 = t23;

    // 0x1413bac9b: xor rdi, r11
    rdi = t24;

    // 0x1413baca8: mov r8, r10
    r8 = v4244;

    // 0x1413bacab: xor r8, rsi
    r8 = t25;

    // 0x1413bacae: imul r8, rsi
    r8 = t26;

    // 0x1413bacb2: mov rcx, r8
    rcx = v5145;

    // 0x1413bacb5: shr rcx, 0x3c
    rcx = t27;

    // 0x1413bacb9: mov r9, r8
    r9 = v5145;

    // 0x1413bacbc: shr r9, 0x20
    r9 = t28;

    // 0x1413bacc0: shr r9, cl
    r9 = t29;

    // 0x1413bacc3: xor r9, r8
    r9 = t30;

    // 0x1413bacc6: imul r9, rsi
    r9 = t31;

    // 0x1413bacca: xor r9, rdx
    r9 = t32;

    // 0x1413bacd7: xor rcx, r9
    rcx = t33;

    // 0x1413bacda: or rbx, r14
    rbx = v4591;

    // 0x1413baceb: mov r12, rbx
    r12 = v5201;

    // 0x1413bacf2: mov r11, r15
    r11 = v4648;

    // 0x1413bad23: add rax, rsi
    rax = v5265;

    // 0x1413bad26: imul rax, r8
    rax = v5267;

    // 0x1413bad2e: or rcx, rdi
    rcx = t34;

    // 0x1413bad31: sete dil
    rdi = t35;

    // 0x1413bad3f: mov r14, r10
    r14 = v4244;

    // 0x1413bad42: xor r14, r9
    r14 = t36;

    // 0x1413bad45: imul r14, r9
    r14 = t37;

    // 0x1413bad49: mov rcx, r14
    rcx = v5310;

    // 0x1413bad4c: shr rcx, 0x3c
    rcx = t38;

    // 0x1413bad50: mov r15, r14
    r15 = v5310;

    // 0x1413bad53: shr r15, 0x20
    r15 = t39;

    // 0x1413bad57: shr r15, cl
    r15 = t40;

    // 0x1413bad5a: xor r15, r14
    r15 = t41;

    // 0x1413bad5d: imul r15, r9
    r15 = t42;

    // 0x1413bad61: and r13b, dil
    r13 = t43;

    // 0x1413bad64: xor r15, rdx
    r15 = t44;

    // 0x1413bad76: sete dil
    rdi = t45;

    // 0x1413bad7a: mov r8, rdi
    r8 = v5381;

    // 0x1413bad87: mov r9, r10
    r9 = v4244;

    // 0x1413bad8a: xor r9, rdi
    r9 = t46;

    // 0x1413bad8d: imul r9, rdi
    r9 = t47;

    // 0x1413bad91: mov rcx, r9
    rcx = v5396;

    // 0x1413bad94: shr rcx, 0x3c
    rcx = t48;

    // 0x1413bad98: mov rbx, r9
    rbx = v5396;

    // 0x1413bad9b: shr rbx, 0x20
    rbx = t49;

    // 0x1413bad9f: shr rbx, cl
    rbx = t50;

    // 0x1413bada2: movzx ecx, r13b
    rcx = t51;

    // 0x1413bada6: and r8d, ecx
    r8 = t52;

    // 0x1413badad: xor rbx, r9
    rbx = t53;

    // 0x1413badb0: imul rbx, rdi
    rbx = t54;

    // 0x1413badbe: mov r14, r10
    r14 = v4244;

    // 0x1413badc1: xor r14, r9
    r14 = t55;

    // 0x1413badc4: imul r14, r9
    r14 = t56;

    // 0x1413badc8: mov rcx, r14
    rcx = v5470;

    // 0x1413badcb: shr rcx, 0x3c
    rcx = t57;

    // 0x1413badcf: mov rdi, r14
    rdi = v5470;

    // 0x1413badd2: shr rdi, 0x20
    rdi = t58;

    // 0x1413badd6: shr rdi, cl
    rdi = t59;

    // 0x1413badd9: xor rbx, rdx
    rbx = t60;

    // 0x1413bade3: xor rdi, r14
    rdi = t61;

    // 0x1413bade6: imul rdi, r9
    rdi = t62;

    // 0x1413badf4: mov r14, r10
    r14 = v4244;

    // 0x1413badf7: xor r14, r9
    r14 = t63;

    // 0x1413badfa: imul r14, r9
    r14 = t64;

    // 0x1413badfe: mov rcx, r14
    rcx = v5539;

    // 0x1413bae01: shr rcx, 0x3c
    rcx = t65;

    // 0x1413bae05: mov rdx, r14
    rdx = v5539;

    // 0x1413bae08: shr rdx, 0x20
    rdx = t66;

    // 0x1413bae0c: shr rdx, cl
    rdx = t67;

    // 0x1413bae0f: xor rdx, r14
    rdx = t68;

    // 0x1413bae12: imul rdx, r9
    rdx = t69;

    // 0x1413bae16: xor rdi, rdx
    rdi = t70;

    // 0x1413bae23: xor r9, rdi
    r9 = t71;

    // 0x1413bae30: mov r14, r10
    r14 = v4244;

    // 0x1413bae33: xor r14, rdi
    r14 = t72;

    // 0x1413bae36: imul r14, rdi
    r14 = t73;

    // 0x1413bae3a: mov rcx, r14
    rcx = v5606;

    // 0x1413bae3d: shr rcx, 0x3c
    rcx = t74;

    // 0x1413bae41: mov r15, r14
    r15 = v5606;

    // 0x1413bae44: shr r15, 0x20
    r15 = t75;

    // 0x1413bae48: shr r15, cl
    r15 = t76;

    // 0x1413bae4b: xor r15, r14
    r15 = t77;

    // 0x1413bae4e: imul r15, rdi
    r15 = t78;

    // 0x1413bae52: xor r15, rdx
    r15 = t79;

    // 0x1413bae5f: xor rcx, r15
    rcx = t80;

    // 0x1413bae6f: add r15, rbx
    r15 = t81;

    // 0x1413bae72: add r15, rsi
    r15 = t82;

    // 0x1413bae75: imul r15, r8
    r15 = t83;

    // 0x1413bae7c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v3527;

    // 0x1413bae83: sub rsi, r15
    rsi = t84;

    // 0x1413bae90: add r11, rsi
    r11 = t85;

    // 0x1413baea2: or rcx, r9
    rcx = t86;

    // 0x1413baea5: sete r9b
    r9 = t87;

    // 0x1413baea9: and r9b, dil
    r9 = t88;

    // 0x1413baeb6: mov rbx, r10
    rbx = v4244;

    // 0x1413baeb9: xor rbx, r14
    rbx = t89;

    // 0x1413baebc: imul rbx, r14
    rbx = t90;

    // 0x1413baec0: mov rcx, rbx
    rcx = v5765;

    // 0x1413baec3: shr rcx, 0x3c
    rcx = t91;

    // 0x1413baec7: mov r13, rbx
    r13 = v5765;

    // 0x1413baeca: shr r13, 0x20
    r13 = t92;

    // 0x1413baece: shr r13, cl
    r13 = t93;

    // 0x1413baed1: xor r13, rbx
    r13 = t94;

    // 0x1413baed4: imul r13, r14
    r13 = t95;

    // 0x1413baed8: xor r13, rdx
    r13 = t96;

    // 0x1413baef1: mov rax, qword ptr [rbp - 0x28]
    rax = v4872;

    // 0x1413baefa: sete bl
    rbx = t97;

    // 0x1413baefd: mov r8, rbx
    r8 = v5835;

    // 0x1413baf0a: xor r10, rax
    r10 = t98;

    // 0x1413baf0d: imul r10, rax
    r10 = t99;

    // 0x1413baf11: mov rcx, r10
    rcx = v5848;

    // 0x1413baf14: shr rcx, 0x3c
    rcx = t100;

    // 0x1413baf18: mov rdi, r10
    rdi = v5848;

    // 0x1413baf1b: shr rdi, 0x20
    rdi = t101;

    // 0x1413baf1f: shr rdi, cl
    rdi = t102;

    // 0x1413baf2d: xor rdi, r10
    rdi = t103;

    // 0x1413baf30: imul rdi, rax
    rdi = t104;

    // 0x1413baf34: xor rdi, rdx
    rdi = t105;

    // 0x1413baf3e: lea rax, [rsi + rdi]
    rax = t106;

    // 0x1413baf42: sub rax, r11
    rax = v5926;

    // 0x1413baf4f: add rbx, rax
    rbx = t107;

    // 0x1413baf5e: mov r9, rsi
    r9 = v5703;

    // 0x1413baf61: sub r9, rax
    r9 = v5963;

    // 0x1413baf6e: mov rdi, r13
    rdi = v5833;

    // 0x1413baf71: mov r14, r13
    r14 = v5833;

    // 0x1413baf7b: mov rcx, r14
    rcx = v5986;

    // 0x1413baf82: mov rax, r14
    rax = v5986;

    // 0x1413baf96: add r8, r9
    r8 = t108;

    // 0x1413bafaa: mov r14, r13
    r14 = v5833;

    // 0x1413bafb4: mov rcx, r14
    rcx = v6047;

    // 0x1413bafbb: mov r9, r14
    r9 = v6047;

    // 0x1413bafd9: mov r14, r13
    r14 = v5833;

    // 0x1413bafe3: mov rcx, r14
    rcx = v6105;

    // 0x1413bafea: mov r13, r14
    r13 = v6105;

    // 0x1413bb018: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1413bb01f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v3753;

    // 0x1413bb043: mov r14, rdi
    r14 = v5975;

    // 0x1413bb054: mov rcx, r14
    rcx = v6231;

    // 0x1413bb05b: mov r10, r14
    r10 = v6231;

    // 0x1413bb084: mov r14, rdx
    r14 = v6302;

    // 0x1413bb098: mov rcx, rdi
    rcx = v6315;

    // 0x1413bb09f: mov rdx, rdi
    rdx = v6315;

    // 0x1413bb0be: add rsi, rdx
    rsi = t109;

    // 0x1413bb0c1: sub rsi, r11
    rsi = v6382;

    // 0x1413bb0c4: sub rsi, rbx
    rsi = v6390;

    // 0x1413bb0c7: sub rsi, r8
    rsi = v6398;

    // 0x1413bb0d4: add rax, rsi
    rax = t110;

    // 0x1413bb0d7: add r12, qword ptr [rbp - 0x48]
    r12 = v4138;

    // 0x1413bb0df: add r12, r15
    r12 = t111;

    // 0x1413bb0e2: add r12, qword ptr [rbp - 0x60]
    r12 = v6440;

    // 0x1413bb0e6: add r12, r8
    r12 = v6448;

    // 0x1413bb0f3: add rcx, r12
    rcx = t112;

    // 0x1413bb0fa: mov r15, r14
    r15 = v6346;

    // 0x1413bb0fd: add rcx, rax
    rcx = v6466;

    // 0x1413bb100: mov r13, rcx
    r13 = v6480;

    // 0x1413bb107: mov r12, qword ptr [rbp - 0x50]
    r12 = v2807;

    // 0x1413bb114: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4263;

    // 0x1413bb11e: mov r8, qword ptr [rbp - 0x80]
    r8 = v4151;

    // 0x1413bb122: sub r8, rdx
    r8 = v6529;

    // 0x1413bb125: mov rdi, qword ptr [rbp - 0x18]
    rdi = v5201;

    // 0x1413bb129: mov rcx, rdi
    rcx = v6539;

    // 0x1413bb13d: add rdx, rcx
    rdx = v6543;

    // 0x1413bb140: sub rsi, rdx
    rsi = v6549;

    // 0x1413bb150: mov r9, qword ptr [rbp - 0xe0]
    r9 = v5231;

    // 0x1413bb157: imul rax, r9
    rax = v6574;

    // 0x1413bb15b: add rcx, rax
    rcx = v6584;

    // 0x1413bb15e: sub r8, rcx
    r8 = t113;

    // 0x1413bb161: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4203;

    // 0x1413bb168: mov rcx, rsi
    rcx = v6604;

    // 0x1413bb16b: sub rcx, rdx
    rcx = v6606;

    // 0x1413bb16e: sub rcx, rax
    rcx = t114;

    // 0x1413bb171: add rax, rdx
    rax = v6584;

    // 0x1413bb174: mov rdx, r8
    rdx = v6596;

    // 0x1413bb177: mov r11, qword ptr [rbp - 8]
    r11 = v5430;

    // 0x1413bb17b: imul rdx, r11
    rdx = t115;

    // 0x1413bb17f: sub rcx, rdx
    rcx = t116;

    // 0x1413bb182: sub r8, rdx
    r8 = t117;

    // 0x1413bb185: add rax, rdx
    rax = t118;

    // 0x1413bb188: mov rbx, qword ptr [rbp - 0xc8]
    rbx = v5721;

    // 0x1413bb193: sub r8, rcx
    r8 = v6648;

    // 0x1413bb196: add rax, rcx
    rax = v6656;

    // 0x1413bb199: mov r10, qword ptr [rbp - 0x10]
    r10 = v5879;

    // 0x1413bb19d: mov rcx, r10
    rcx = v6686;

    // 0x1413bb1a0: mov r14, qword ptr [rbp - 0x28]
    r14 = v6183;

    // 0x1413bb1a4: or rcx, r14
    rcx = v6690;

    // 0x1413bb1ae: or rcx, r15
    rcx = v6478;

    // 0x1413bb1b9: add rax, r8
    rax = v6678;

    // 0x1413bb1bc: mov rcx, qword ptr [rbp - 0x90]
    rcx = v4164;

    // 0x1413bb1c3: sub rcx, rsi
    rcx = t119;

    // 0x1413bb1c6: mov rdx, qword ptr [rbp - 0x40]
    rdx = v4280;

    // 0x1413bb1ca: sub rdx, rsi
    rdx = t120;

    // 0x1413bb1cd: mov r8, rsi
    r8 = v6604;

    // 0x1413bb1d0: mov rsi, rdi
    rsi = v6539;

    // 0x1413bb1d7: mov rdi, rcx
    rdi = v6742;

    // 0x1413bb1da: lea rcx, [rsi + r8]
    rcx = v6760;

    // 0x1413bb1de: sub rdx, rsi
    rdx = v6752;

    // 0x1413bb1e1: sub rdi, rsi
    rdi = v6768;

    // 0x1413bb1e4: imul rdx, r9
    rdx = v6772;

    // 0x1413bb1e8: add rcx, rdx
    rcx = t121;

    // 0x1413bb1eb: sub rdi, rdx
    rdi = t122;

    // 0x1413bb1ee: mov rsi, rbx
    rsi = v6664;

    // 0x1413bb1f1: or rsi, r14
    rsi = v6690;

    // 0x1413bb1f4: or r10, r11
    r10 = v6634;

    // 0x1413bb1fe: or rsi, r10
    rsi = v6817;

    // 0x1413bb208: or rsi, r15
    rsi = v6835;

    // 0x1413bb212: mov rdx, rdi
    rdx = v6800;

    // 0x1413bb215: imul rdx, rsi
    rdx = t123;

    // 0x1413bb219: add rdx, rcx
    rdx = t124;

    // 0x1413bb21c: mov rsi, rdx
    rsi = v6877;

    // 0x1413bb23d: mov r8, qword ptr [rbp - 0x20]
    r8 = v2827;

    // 0x1413bb249: mov rdi, qword ptr [rbp - 0x70]
    rdi = v4974;

    // 0x1413bb251: mov rdi, qword ptr [rbp - 0x58]
    rdi = v2673;

    // 0x1413bb268: mov r13, rax
    r13 = v6983;

    // 0x1413bb280: mov rcx, qword ptr [rbp - 0x38]
    rcx = v2805;

    // 0x1413bb295: mov r12, qword ptr [rbp - 0x18]
    r12 = v5201;

    // 0x1413bb29d: mov rdi, r11
    rdi = v7033;

    // 0x1413bb2a3: sub rdi, rsi
    rdi = v7045;

    // 0x1413bb2a6: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3458;

    // 0x1413bb2c9: mov rax, r8
    rax = v6917;

    // 0x1413bb2cc: or rax, r14
    rax = v6690;

    // 0x1413bb2cf: or rax, rbx
    rax = v6664;

    // 0x1413bb2d6: imul rdx, r9
    rdx = v7063;

    // 0x1413bb2e1: sub rcx, rsi
    rcx = v7025;

    // 0x1413bb2ea: mov r8, rcx
    r8 = v7149;

    // 0x1413bb2ed: mov rax, qword ptr [rbp - 8]
    rax = v5430;

    // 0x1413bb2f1: imul r8, rax
    r8 = t125;

    // 0x1413bb2f8: sub rdi, r8
    rdi = t126;

    // 0x1413bb2ff: mov rdx, rbx
    rdx = v6664;

    // 0x1413bb310: add rbx, r10
    rbx = v7191;

    // 0x1413bb313: mov r11, r9
    r11 = v6582;

    // 0x1413bb316: imul rbx, r9
    rbx = v7193;

    // 0x1413bb32e: imul r9, rax
    r9 = t127;

    // 0x1413bb339: sub r10, r9
    r10 = t128;

    // 0x1413bb346: add r12, r10
    r12 = t129;

    // 0x1413bb34d: mov r9, rdx
    r9 = v7185;

    // 0x1413bb350: or r9, r11
    r9 = v7201;

    // 0x1413bb353: mov rbx, r11
    rbx = v7201;

    // 0x1413bb356: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6817;

    // 0x1413bb35d: or r9, r11
    r9 = t130;

    // 0x1413bb360: or r9, r13
    r9 = t131;

    // 0x1413bb363: mov rdx, qword ptr [rbp - 0x108]
    rdx = v4177;

    // 0x1413bb36a: lea r13, [r15 + rdx]
    r13 = t132;

    // 0x1413bb36e: imul r9, r13
    r9 = t133;

    // 0x1413bb372: and rdx, 0xffffffffffffff00
    rdx = t134;

    // 0x1413bb379: add rdx, qword ptr [rbp - 0xe8]
    rdx = t135;

    // 0x1413bb38a: imul r13, rdx
    r13 = t136;

    // 0x1413bb398: imul rax, rdx
    rax = t137;

    // 0x1413bb39c: add r13, r15
    r13 = t138;

    // 0x1413bb39f: add rax, r15
    rax = t139;

    // 0x1413bb3a2: sub r13, r9
    r13 = t140;

    // 0x1413bb3a5: sub rax, r9
    rax = t141;

    // 0x1413bb3a8: add r9, qword ptr [rbp - 0x60]
    r9 = t142;

    // 0x1413bb3b0: sub rax, r13
    rax = v7359;

    // 0x1413bb3b3: add r9, r13
    r9 = v7367;

    // 0x1413bb3c0: add r15, r9
    r15 = t143;

    // 0x1413bb3c3: mov r13, qword ptr [rbp - 0xd8]
    r13 = v6478;

    // 0x1413bb3ce: add r15, rax
    r15 = v7397;

    // 0x1413bb3d1: mov r14, qword ptr [rbp - 0x58]
    r14 = v2673;

    // 0x1413bb3e6: mov r9, qword ptr [rbp - 0xb8]
    r9 = v4263;

    // 0x1413bb409: or rax, r9
    rax = v7483;

    // 0x1413bb40c: mov r9, qword ptr [rbp - 0x20]
    r9 = v7100;

    // 0x1413bb410: or r9, rbx
    r9 = v7282;

    // 0x1413bb413: or r9, r11
    r9 = t144;

    // 0x1413bb416: or r9, r13
    r9 = v7506;

    // 0x1413bb419: or r9, qword ptr [rbp - 0x100]
    r9 = v7513;

    // 0x1413bb420: mov r15, qword ptr [rbp - 0x110]
    r15 = v4190;

    // 0x1413bb427: sub r15, rax
    r15 = v7527;

    // 0x1413bb42a: imul r9, r15
    r9 = t145;

    // 0x1413bb42e: add r9, rax
    r9 = v7537;

    // 0x1413bb438: sub rcx, r8
    rcx = t146;

    // 0x1413bb43b: sub rcx, rdi
    rcx = v7560;

    // 0x1413bb44d: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7005;

    // 0x1413bb454: add rsi, rax
    rsi = v7584;

    // 0x1413bb45e: add rsi, r8
    rsi = t147;

    // 0x1413bb461: add rsi, rdi
    rsi = v7608;

    // 0x1413bb464: add rsi, rcx
    rsi = v7616;

    // 0x1413bb46e: mov rcx, qword ptr [rbp - 0x118]
    rcx = v4216;

    // 0x1413bb475: sub rcx, rdx
    rcx = t148;

    // 0x1413bb482: add rcx, rdx
    rcx = t149;

    // 0x1413bb485: mov rdx, qword ptr [rbp - 0x88]
    rdx = v6835;

    // 0x1413bb48c: or rdx, rbx
    rdx = t150;

    // 0x1413bb48f: or rdx, r13
    rdx = v7665;

    // 0x1413bb492: or rdx, qword ptr [rbp - 0x70]
    rdx = t151;

    // 0x1413bb496: imul rcx, rdx
    rcx = t152;

    // 0x1413bb49a: mov rdi, rdx
    rdi = v7679;

    // 0x1413bb49d: add rcx, rax
    rcx = t153;

    // 0x1413bb4b1: mov rdx, qword ptr [rbp - 0x50]
    rdx = v2807;

    // 0x1413bb4b8: mov rsi, qword ptr [rbp - 0x120]
    rsi = v4231;

    // 0x1413bb4bf: sub rsi, rax
    rsi = t154;

    // 0x1413bb4cc: add rcx, rsi
    rcx = t155;

    // 0x1413bb4cf: imul rcx, rdi
    rcx = t156;

    // 0x1413bb4e0: add rsi, rcx
    rsi = t157;

    // 0x1413bb4f7: mov rdi, qword ptr [rbp - 0x128]
    rdi = v4246;

    // 0x1413bb4fe: mov r8, qword ptr [rbp - 0x40]
    r8 = v4280;

    // 0x1413bb502: sub rdi, r8
    rdi = v7784;

    // 0x1413bb50f: mov rcx, qword ptr [rbp - 0x18]
    rcx = v5201;

    // 0x1413bb51b: sub rax, r8
    rax = v7777;

    // 0x1413bb51e: sub rax, rcx
    rax = v7808;

    // 0x1413bb52e: imul rsi, rbx
    rsi = v7826;

    // 0x1413bb536: sub rdi, rcx
    rdi = v7788;

    // 0x1413bb539: add rax, rsi
    rax = v7834;

    // 0x1413bb53c: sub rdi, rsi
    rdi = t158;

    // 0x1413bb53f: imul rdi, qword ptr [rbp - 0x90]
    rdi = t159;

    // 0x1413bb547: add rdi, rax
    rdi = t160;

    // 0x1413bb55b: add rax, qword ptr [rbp - 0xf8]
    rax = t161;

    // 0x1413bb562: imul rax, qword ptr [rbp - 8]
    rax = t162;

    // 0x1413bb567: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6364;

    // 0x1413bb56b: sub rsi, rax
    rsi = t163;

    // 0x1413bb56e: mov rdi, qword ptr [rbp - 0x48]
    rdi = v4138;

    // 0x1413bb572: add rax, rdi
    rax = t164;

    // 0x1413bb57f: sub rcx, rax
    rcx = t165;

    // 0x1413bb582: mov r11, qword ptr [rbp - 0x10]
    r11 = v5879;

    // 0x1413bb58a: add rax, rcx
    rax = v7913;

    // 0x1413bb58d: sub rsi, rcx
    rsi = v7903;

    // 0x1413bb59a: sub rcx, rax
    rcx = t166;

    // 0x1413bb59d: mov r8, qword ptr [rbp - 0x28]
    r8 = v6183;

    // 0x1413bb5a5: sub rsi, rcx
    rsi = v7945;

    // 0x1413bb5a8: mov r9, rsi
    r9 = v7969;

    // 0x1413bb5b5: add rsi, r9
    rsi = t167;

    // 0x1413bb5b8: add rcx, rax
    rcx = v7937;

    // 0x1413bb5c5: add rax, rcx
    rax = t168;

    // 0x1413bb5cc: add rax, rsi
    rax = v7999;

    // 0x1413bb5ee: add rcx, rax
    rcx = v8036;

    // 0x1413bb613: add rcx, rax
    rcx = v8071;

    // 0x1413bb62a: add rax, qword ptr [rbp - 0xf0]
    rax = t169;

    // 0x1413bb638: sub r10, r12
    r10 = v7251;

    // 0x1413bb645: add rax, r10
    rax = t170;

    // 0x1413bb64c: sub r10, rax
    r10 = v8121;

    // 0x1413bb659: add rcx, r10
    rcx = t171;

    // 0x1413bb660: sub r10, rcx
    r10 = v8143;

    // 0x1413bb66d: add rsi, r10
    rsi = t172;

    // 0x1413bb674: add rdx, qword ptr [rbp - 0xa8]
    rdx = v2792;

    // 0x1413bb67f: add rdx, qword ptr [rbp - 0x98]
    rdx = t173;

    // 0x1413bb686: add rdx, r12
    rdx = v8203;

    // 0x1413bb689: add rdx, rax
    rdx = v8211;

    // 0x1413bb68c: add rdx, rcx
    rdx = v8219;

    // 0x1413bb68f: add rdx, rsi
    rdx = v8227;

    // 0x1413bb69c: add rax, rdx
    rax = t174;

    // 0x1413bb69f: add rax, qword ptr [rbp - 0x68]
    rax = t175;

    // 0x1413bb6a3: mov r12, r14
    r12 = v7419;

    // 0x1413bb6ad: pop rbp
    rbp = v2057;

    // 0x1403f3d54: mov rsp, r12
    rsp = v8261;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v6732;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6885;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7411;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7541;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7624;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7692;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7756;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7868;

    // 0x1400ccdbd: mov rdi, r8
    rdi = v8295;

    // 0x1400ccdc0: mov rsi, rdx
    rsi = v8345;

    // 0x1400ccdc3: mov rax, rcx
    rax = v8289;

    // 0x1400ccdd0: mov r9, rcx
    r9 = v8289;

    // 0x1400ccdd3: imul r9, r8
    r9 = t176;

    // 0x1400ccdd7: mov rdx, r9
    rdx = v8445;

    // 0x1400ccdda: shr rdx, 0x20
    rdx = t177;

    // 0x1400ccdde: mov rcx, r9
    rcx = v8445;

    // 0x1400ccde1: shr rcx, 0x3c
    rcx = t178;

    // 0x1400ccde5: mov r10, rdx
    r10 = v8451;

    // 0x1400ccde8: shr r10, cl
    r10 = t179;

    // 0x1400ccdeb: sub rdi, rsi
    rdi = t180;

    // 0x1400cce8c: mov rax, rsi
    rax = v8437;

    // 0x1400cce93: pop rbx
    rbx = v8339;

    // 0x1400cce94: pop rdi
    rdi = v8341;

    // 0x1400cce95: pop rsi
    rsi = v8309;

    // 0x1400cce96: pop r14
    r14 = v8301;

    // 0x1400cce98: pop r15
    r15 = v8325;

    // 0x14038d0ae: pop rax
    rax = v8485;

    // 0x14038d0c9: pop rax
    rax = v8733;

    // 0x14038d18b: pop rbx
    rbx = v8495;

    // 0x14038d18c: pop rax
    rax = v8780;

    // 0x1424fece7: mov rax, qword ptr [r12]
    rax = v9129;

    // 0x1412ee225: mov rbp, rsp
    rbp = v9235;

    // 0x1412ee22f: mov r10, qword ptr [r12 + 0xc0]
    r10 = v8842;

    // 0x1412ee237: mov r11, r12
    r11 = v9125;

    // 0x1412ee23a: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v9196;

    // 0x1412ee259: mov rcx, rax
    rcx = v9280;

    // 0x1412ee27e: mov r9, rdx
    r9 = v9319;

    // 0x1412ee281: mov rcx, qword ptr [r11 + 0xa8]
    rcx = v8767;

    // 0x1412ee2a7: setb bl
    rbx = t181;

    // 0x1412ee2ad: or bl, r9b
    rbx = t181;

    // 0x1412ee2b0: mov r13, r9
    r13 = v9321;

    // 0x1412ee2ba: add rsi, rdi
    rsi = v9272;

    // 0x1412ee2ca: add rdi, qword ptr [r11 + 0x120]
    rdi = t182;

    // 0x1412ee2de: mov r9, r10
    r9 = v9257;

    // 0x1412ee2e1: mov rbx, r10
    rbx = v9257;

    // 0x1412ee2e8: sub r9, rdi
    r9 = t183;

    // 0x1412ee2f8: add r10, r9
    r10 = t184;

    // 0x1412ee2fb: imul r10, rdx
    r10 = v9442;

    // 0x1412ee2ff: mov r8, rax
    r8 = v9280;

    // 0x1412ee302: sub r8, rdi
    r8 = t185;

    // 0x1412ee305: sub r8, r10
    r8 = t186;

    // 0x1412ee312: add r9, r8
    r9 = t187;

    // 0x1412ee319: add r10, rdi
    r10 = t188;

    // 0x1412ee31c: add r10, r9
    r10 = v9486;

    // 0x1412ee349: imul r8, rdx
    r8 = v9530;

    // 0x1412ee363: mov r9, qword ptr [r11 + 0xf0]
    r9 = v8858;

    // 0x1412ee374: add r14, rdi
    r14 = v9590;

    // 0x1412ee3a5: imul rdi, rdx
    rdi = v9645;

    // 0x1412ee3ca: mov rax, r9
    rax = v9576;

    // 0x1412ee3cd: xor r9, r15
    r9 = t189;

    // 0x1412ee3d0: imul r9, r15
    r9 = t190;

    // 0x1412ee3d4: mov rcx, r9
    rcx = v9705;

    // 0x1412ee3d7: shr rcx, 0x3c
    rcx = t191;

    // 0x1412ee3db: mov rdi, r9
    rdi = v9705;

    // 0x1412ee3de: shr rdi, 0x20
    rdi = t192;

    // 0x1412ee3e2: shr rdi, cl
    rdi = t193;

    // 0x1412ee3ef: mov r14, rax
    r14 = v9696;

    // 0x1412ee3f2: xor r14, rbx
    r14 = t194;

    // 0x1412ee3f5: imul r14, rbx
    r14 = t195;

    // 0x1412ee3f9: mov rcx, r14
    rcx = v9745;

    // 0x1412ee3fc: shr rcx, 0x3c
    rcx = t196;

    // 0x1412ee400: mov r8, r14
    r8 = v9745;

    // 0x1412ee403: shr r8, 0x20
    r8 = t197;

    // 0x1412ee407: shr r8, cl
    r8 = t198;

    // 0x1412ee40a: xor rdi, r9
    rdi = t199;

    // 0x1412ee40d: imul rdi, r15
    rdi = t200;

    // 0x1412ee411: xor r8, r14
    r8 = t201;

    // 0x1412ee414: imul r8, rbx
    r8 = t202;

    // 0x1412ee418: xor rdi, r8
    rdi = t203;

    // 0x1412ee425: add r15, rdi
    r15 = t204;

    // 0x1412ee432: mov r9, rax
    r9 = v9696;

    // 0x1412ee435: xor r9, rdi
    r9 = t205;

    // 0x1412ee438: imul r9, rdi
    r9 = t206;

    // 0x1412ee43c: mov rcx, r9
    rcx = v9824;

    // 0x1412ee43f: shr rcx, 0x3c
    rcx = t207;

    // 0x1412ee443: mov rbx, r9
    rbx = v9824;

    // 0x1412ee446: shr rbx, 0x20
    rbx = t208;

    // 0x1412ee44a: shr rbx, cl
    rbx = t209;

    // 0x1412ee44d: xor rbx, r9
    rbx = t210;

    // 0x1412ee450: imul rbx, rdi
    rbx = t211;

    // 0x1412ee454: xor rbx, r8
    rbx = t212;

    // 0x1412ee461: xor rdi, rbx
    rdi = t213;

    // 0x1412ee46e: mov rbx, rax
    rbx = v9696;

    // 0x1412ee478: xor rbx, r9
    rbx = t214;

    // 0x1412ee47b: imul rbx, r9
    rbx = t215;

    // 0x1412ee47f: mov rcx, rbx
    rcx = v9902;

    // 0x1412ee482: shr rcx, 0x3c
    rcx = t216;

    // 0x1412ee486: mov r14, rbx
    r14 = v9902;

    // 0x1412ee489: shr r14, 0x20
    r14 = t217;

    // 0x1412ee48d: shr r14, cl
    r14 = t218;

    // 0x1412ee490: xor r14, rbx
    r14 = t219;

    // 0x1412ee493: imul r14, r9
    r14 = t220;

    // 0x1412ee497: xor r14, r8
    r14 = t221;

    // 0x1412ee4a4: xor rcx, r14
    rcx = t222;

    // 0x1412ee4a9: or rcx, rdi
    rcx = t223;

    // 0x1412ee4ac: sete bl
    rbx = t224;

    // 0x1412ee4b9: xor rax, rdi
    rax = t225;

    // 0x1412ee4bc: imul rax, rdi
    rax = t226;

    // 0x1412ee4c0: mov rcx, rax
    rcx = v9983;

    // 0x1412ee4c3: shr rcx, 0x3c
    rcx = t227;

    // 0x1412ee4c7: mov r14, rax
    r14 = v9983;

    // 0x1412ee4ca: shr r14, 0x20
    r14 = t228;

    // 0x1412ee4ce: shr r14, cl
    r14 = t229;

    // 0x1412ee4d1: xor r14, rax
    r14 = t230;

    // 0x1412ee4d4: imul r14, rdi
    r14 = t231;

    // 0x1412ee4d8: xor r14, r8
    r14 = t232;

    // 0x1412ee4ee: mov rax, qword ptr [r11]
    rax = v9162;

    // 0x1412ee4f5: mov rcx, qword ptr [r11 + 8]
    rcx = v8460;

    // 0x1412ee4fd: mov rax, qword ptr [r11 + 0x30]
    rax = v8441;

    // 0x1412ee508: mov r14, qword ptr [r11 + 0x50]
    r14 = v8504;

    // 0x1412ee50c: mov rax, qword ptr [r11 + 0xe8]
    rax = v8445;

    // 0x1412ee51a: mov rax, qword ptr [r11 + 0xf8]
    rax = v8323;

    // 0x1412ee528: mov rax, qword ptr [r11 + 0x150]
    rax = v8855;

    // 0x1412ee536: mov rax, qword ptr [r11 + 0x158]
    rax = v8498;

    // 0x1412ee544: mov rax, qword ptr [r11 + 0x170]
    rax = v8451;

    // 0x1412ee591: sete dil
    rdi = t233;

    // 0x1412ee595: mov r9, rdi
    r9 = v10209;

    // 0x1412ee5a2: mov r8, rax
    r8 = v10207;

    // 0x1412ee5a5: xor r8, rdi
    r8 = v10213;

    // 0x1412ee5ac: mov rcx, r8
    rcx = v10224;

    // 0x1412ee5b3: mov rsi, r8
    rsi = v10224;

    // 0x1412ee5bd: and r9d, ebx
    r9 = t234;

    // 0x1412ee5c0: mov r11, r9
    r11 = v10254;

    // 0x1412ee5db: mov r9, rax
    r9 = v10207;

    // 0x1412ee5de: xor r9, r8
    r9 = v10285;

    // 0x1412ee5e5: mov rcx, r9
    rcx = v10296;

    // 0x1412ee5ec: mov rdi, r9
    rdi = v10296;

    // 0x1412ee60a: mov r9, rax
    r9 = v10207;

    // 0x1412ee60d: xor r9, r8
    r9 = v10343;

    // 0x1412ee614: mov rcx, r9
    rcx = v10354;

    // 0x1412ee61b: mov r10, r9
    r10 = v10354;

    // 0x1412ee632: mov rdi, rcx
    rdi = v10385;

    // 0x1412ee65a: imul r15, r11
    r15 = t235;

    // 0x1412ee66d: sub r8, r15
    r8 = t236;

    // 0x1412ee677: imul r8, rcx
    r8 = v10458;

    // 0x1412ee67b: mov rcx, rdi
    rcx = v10392;

    // 0x1412ee68e: mov r9, rax
    r9 = v10207;

    // 0x1412ee698: xor r9, rdi
    r9 = v10494;

    // 0x1412ee69f: mov rcx, r9
    rcx = v10516;

    // 0x1412ee6a6: mov r10, r9
    r10 = v10516;

    // 0x1412ee6dd: mov r9, rdx
    r9 = v10596;

    // 0x1412ee6ee: mov rdi, rax
    rdi = v10207;

    // 0x1412ee6f1: xor rdi, rdx
    rdi = v10616;

    // 0x1412ee6f8: mov rcx, rdi
    rcx = v10627;

    // 0x1412ee6ff: mov rax, rdi
    rax = v10627;

    // 0x1412ee71a: add r8, r15
    r8 = t237;

    // 0x1412ee71d: sub rax, r8
    rax = t238;

    // 0x1412ee72a: add rcx, rax
    rcx = t239;

    // 0x1412ee731: mov r10, rcx
    r10 = v10711;

    // 0x1412ee73e: mov rsi, r14
    rsi = v10097;

    // 0x1412ee741: xor rsi, rdx
    rsi = t240;

    // 0x1412ee744: imul rsi, rdx
    rsi = t241;

    // 0x1412ee748: mov rcx, rsi
    rcx = v10728;

    // 0x1412ee74b: shr rcx, 0x3c
    rcx = t242;

    // 0x1412ee74f: mov rax, rsi
    rax = v10728;

    // 0x1412ee752: shr rax, 0x20
    rax = t243;

    // 0x1412ee756: shr rax, cl
    rax = t244;

    // 0x1412ee759: add r10, r8
    r10 = v10685;

    // 0x1412ee75c: xor rax, rsi
    rax = t245;

    // 0x1412ee75f: imul rax, rdx
    rax = t246;

    // 0x1412ee76d: mov rsi, r14
    rsi = v10097;

    // 0x1412ee770: xor rsi, rdx
    rsi = t247;

    // 0x1412ee773: imul rsi, rdx
    rsi = t248;

    // 0x1412ee777: mov rcx, rsi
    rcx = v10787;

    // 0x1412ee77a: shr rcx, 0x3c
    rcx = t249;

    // 0x1412ee77e: mov rdi, rsi
    rdi = v10787;

    // 0x1412ee781: shr rdi, 0x20
    rdi = t250;

    // 0x1412ee785: shr rdi, cl
    rdi = t251;

    // 0x1412ee788: xor rdi, rsi
    rdi = t252;

    // 0x1412ee78b: imul rdi, rdx
    rdi = t253;

    // 0x1412ee78f: xor rdi, rax
    rdi = t254;

    // 0x1412ee79c: xor rdx, rdi
    rdx = t255;

    // 0x1412ee7a9: mov r8, r14
    r8 = v10097;

    // 0x1412ee7ac: xor r8, rdi
    r8 = t256;

    // 0x1412ee7af: imul r8, rdi
    r8 = t257;

    // 0x1412ee7b3: mov rcx, r8
    rcx = v10854;

    // 0x1412ee7b6: shr rcx, 0x3c
    rcx = t258;

    // 0x1412ee7ba: mov rsi, r8
    rsi = v10854;

    // 0x1412ee7bd: shr rsi, 0x20
    rsi = t259;

    // 0x1412ee7c1: shr rsi, cl
    rsi = t260;

    // 0x1412ee7c4: xor rsi, r8
    rsi = t261;

    // 0x1412ee7c7: imul rsi, rdi
    rsi = t262;

    // 0x1412ee7cb: xor rsi, rax
    rsi = t263;

    // 0x1412ee7d8: mov r8, r14
    r8 = v10097;

    // 0x1412ee7e2: xor r8, rdi
    r8 = t264;

    // 0x1412ee7e5: imul r8, rdi
    r8 = t265;

    // 0x1412ee7e9: mov rcx, r8
    rcx = v10923;

    // 0x1412ee7ec: shr rcx, 0x3c
    rcx = t266;

    // 0x1412ee7f0: mov r9, r8
    r9 = v10923;

    // 0x1412ee7f3: shr r9, 0x20
    r9 = t267;

    // 0x1412ee7f7: shr r9, cl
    r9 = t268;

    // 0x1412ee804: xor rcx, rsi
    rcx = t269;

    // 0x1412ee807: or rcx, rdx
    rcx = t270;

    // 0x1412ee80a: xor r9, r8
    r9 = t271;

    // 0x1412ee80d: imul r9, rdi
    r9 = t272;

    // 0x1412ee811: xor r9, rax
    r9 = t273;

    // 0x1412ee81e: xor rdx, r9
    rdx = t274;

    // 0x1412ee835: sub r11, r10
    r11 = t275;

    // 0x1412ee845: or rdx, rcx
    rdx = t276;

    // 0x1412ee848: sete dil
    rdi = t277;

    // 0x1412ee856: mov rsi, r14
    rsi = v10097;

    // 0x1412ee859: xor rsi, rdx
    rsi = t278;

    // 0x1412ee85c: imul rsi, rdx
    rsi = t279;

    // 0x1412ee860: mov rcx, rsi
    rcx = v11069;

    // 0x1412ee863: shr rcx, 0x3c
    rcx = t280;

    // 0x1412ee867: mov r8, rsi
    r8 = v11069;

    // 0x1412ee86a: shr r8, 0x20
    r8 = t281;

    // 0x1412ee86e: shr r8, cl
    r8 = t282;

    // 0x1412ee871: xor r8, rsi
    r8 = t283;

    // 0x1412ee874: imul r8, rdx
    r8 = t284;

    // 0x1412ee878: xor r8, rax
    r8 = t285;

    // 0x1412ee882: mov rax, r8
    rax = v11109;

    // 0x1412ee885: sub rax, r10
    rax = t286;

    // 0x1412ee888: mov r15, r10
    r15 = v10757;

    // 0x1412ee88f: sub rax, r11
    rax = v11129;

    // 0x1412ee89c: add r10, rax
    r10 = t287;

    // 0x1412ee8b9: mov r9, r12
    r9 = v9261;

    // 0x1412ee8d3: mov r12, qword ptr [rbp - 0x98]
    r12 = v10138;

    // 0x1412ee8da: mov rax, r12
    rax = v11226;

    // 0x1412ee8dd: xor rax, r8
    rax = t288;

    // 0x1412ee8e0: imul rax, r8
    rax = t289;

    // 0x1412ee8e4: mov rcx, rax
    rcx = v11237;

    // 0x1412ee8e7: shr rcx, 0x3c
    rcx = t290;

    // 0x1412ee8eb: mov rdi, rax
    rdi = v11237;

    // 0x1412ee8ee: shr rdi, 0x20
    rdi = t291;

    // 0x1412ee8f2: shr rdi, cl
    rdi = t292;

    // 0x1412ee8f5: xor rdi, rax
    rdi = t293;

    // 0x1412ee902: mov rbx, r12
    rbx = v11226;

    // 0x1412ee905: xor rbx, rsi
    rbx = t294;

    // 0x1412ee908: imul rbx, rsi
    rbx = t295;

    // 0x1412ee90c: mov rcx, rbx
    rcx = v11284;

    // 0x1412ee90f: shr rcx, 0x3c
    rcx = t296;

    // 0x1412ee913: mov rdx, rbx
    rdx = v11284;

    // 0x1412ee916: shr rdx, 0x20
    rdx = t297;

    // 0x1412ee91a: shr rdx, cl
    rdx = t298;

    // 0x1412ee91d: imul rdi, r8
    rdi = t299;

    // 0x1412ee921: xor rdx, rbx
    rdx = t300;

    // 0x1412ee924: imul rdx, rsi
    rdx = t301;

    // 0x1412ee936: add rsi, r15
    rsi = v11137;

    // 0x1412ee943: sub r8, rsi
    r8 = t302;

    // 0x1412ee951: xor rdi, rdx
    rdi = t303;

    // 0x1412ee963: sete al
    rax = t304;

    // 0x1412ee973: mov r13, r12
    r13 = v11226;

    // 0x1412ee976: xor r13, rdi
    r13 = t305;

    // 0x1412ee979: imul r13, rdi
    r13 = t306;

    // 0x1412ee97d: mov rcx, r13
    rcx = v11425;

    // 0x1412ee980: shr rcx, 0x3c
    rcx = t307;

    // 0x1412ee984: mov rbx, r13
    rbx = v11425;

    // 0x1412ee987: shr rbx, 0x20
    rbx = t308;

    // 0x1412ee98b: shr rbx, cl
    rbx = t309;

    // 0x1412ee98e: xor rbx, r13
    rbx = t310;

    // 0x1412ee991: imul rbx, rdi
    rbx = t311;

    // 0x1412ee995: mov edi, eax
    rdi = t312;

    // 0x1412ee99a: xor rbx, rdx
    rbx = t313;

    // 0x1412ee9ad: sete r9b
    r9 = t314;

    // 0x1412ee9bf: mov rax, r12
    rax = v11226;

    // 0x1412ee9c2: xor rax, rbx
    rax = t315;

    // 0x1412ee9c5: imul rax, rbx
    rax = t316;

    // 0x1412ee9c9: mov rcx, rax
    rcx = v11519;

    // 0x1412ee9cc: shr rcx, 0x3c
    rcx = t317;

    // 0x1412ee9d0: mov r13, rax
    r13 = v11519;

    // 0x1412ee9d3: shr r13, 0x20
    r13 = t318;

    // 0x1412ee9d7: shr r13, cl
    r13 = t319;

    // 0x1412ee9e4: mov r14, qword ptr [rbp - 0x18]
    r14 = v9598;

    // 0x1412ee9e8: mov r15, qword ptr [rbp - 0x10]
    r15 = v9675;

    // 0x1412ee9f0: xor r13, rax
    r13 = t320;

    // 0x1412ee9f3: imul r13, rbx
    r13 = t321;

    // 0x1412ee9f7: xor r13, rdx
    r13 = t322;

    // 0x1412eea09: sete cl
    rcx = t323;

    // 0x1412eea0c: mov r14d, ecx
    r14 = t324;

    // 0x1412eea1c: xor r12, rax
    r12 = t325;

    // 0x1412eea1f: imul r12, rax
    r12 = t326;

    // 0x1412eea23: mov rcx, r12
    rcx = v11621;

    // 0x1412eea26: shr rcx, 0x3c
    rcx = t327;

    // 0x1412eea2a: mov r15, r12
    r15 = v11621;

    // 0x1412eea2d: shr r15, 0x20
    r15 = t328;

    // 0x1412eea31: shr r15, cl
    r15 = t329;

    // 0x1412eea34: mov ecx, r9d
    rcx = t330;

    // 0x1412eea37: and ecx, r14d
    rcx = t331;

    // 0x1412eea3c: mov rdi, rcx
    rdi = v11661;

    // 0x1412eea3f: xor r15, r12
    r15 = t332;

    // 0x1412eea42: imul r15, rax
    r15 = t333;

    // 0x1412eea46: xor r15, rdx
    r15 = t334;

    // 0x1412eea49: mov rax, r15
    rax = v11681;

    // 0x1412eea4c: sub rax, qword ptr [rbp - 0x80]
    rax = t335;

    // 0x1412eea50: sub rax, r11
    rax = v11690;

    // 0x1412eea53: sub rax, r10
    rax = v11698;

    // 0x1412eea56: sub rax, r8
    rax = v11706;

    // 0x1412eea63: add rcx, rax
    rcx = t336;

    // 0x1412eea66: add rsi, qword ptr [rbp - 0x60]
    rsi = t337;

    // 0x1412eea6a: add rsi, r8
    rsi = v11732;

    // 0x1412eea77: add r11, rsi
    r11 = t338;

    // 0x1412eea7a: mov rsi, rdi
    rsi = v11668;

    // 0x1412eea85: add r11, rcx
    r11 = v11750;

    // 0x1412eea96: mov r12, qword ptr [rbp - 0x88]
    r12 = v9261;

    // 0x1412eeaa9: mov r14, qword ptr [rbp - 0xc0]
    r14 = v10192;

    // 0x1412eeab0: mov rdi, r14
    rdi = v11822;

    // 0x1412eeac3: add rdi, r9
    rdi = v11835;

    // 0x1412eeac6: imul rdi, qword ptr [rbp - 0x68]
    rdi = v11843;

    // 0x1412eeacb: add r9, qword ptr [rbp - 0x78]
    r9 = t339;

    // 0x1412eeacf: sub r9, rdi
    r9 = t340;

    // 0x1412eead2: mov rdx, qword ptr [rbp - 0x40]
    rdx = v11168;

    // 0x1412eead6: or rdx, qword ptr [rbp - 0x58]
    rdx = v11025;

    // 0x1412eeada: mov rbx, qword ptr [rbp - 0x48]
    rbx = v11364;

    // 0x1412eeade: or rbx, rsi
    rbx = v11758;

    // 0x1412eeae1: mov rsi, rdx
    rsi = v11873;

    // 0x1412eeae4: or rsi, rbx
    rsi = v11882;

    // 0x1412eeae7: mov r13, qword ptr [rbp - 0x38]
    r13 = v10596;

    // 0x1412eeaeb: mov r10, r13
    r10 = v11898;

    // 0x1412eeaee: or r10, rsi
    r10 = v11891;

    // 0x1412eeb05: add rax, r10
    rax = v11909;

    // 0x1412eeb08: mov r8, qword ptr [rbp - 0xa0]
    r8 = v10572;

    // 0x1412eeb1c: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v10084;

    // 0x1412eeb23: mov r10, qword ptr [rbp - 0xd8]
    r10 = v10112;

    // 0x1412eeb2a: sub rcx, r10
    rcx = t341;

    // 0x1412eeb2d: mov r9b, byte ptr [rbp - 1]
    r9 = t342;

    // 0x1412eeb3b: mov r8, qword ptr [rbp - 0x50]
    r8 = v9259;

    // 0x1412eeb52: or rsi, rax
    rsi = v12020;

    // 0x1412eeb59: add rcx, r10
    rcx = v11954;

    // 0x1412eeb60: mov rcx, qword ptr [rbp - 0x90]
    rcx = v10097;

    // 0x1412eeb67: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v10164;

    // 0x1412eeb6e: sub rdi, rcx
    rdi = t343;

    // 0x1412eeb75: add rdi, rcx
    rdi = v12052;

    // 0x1412eeba3: or rdi, r14
    rdi = v12130;

    // 0x1412eeba6: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10099;

    // 0x1412eebad: sub rcx, rdi
    rcx = v12144;

    // 0x1412eebb4: add rcx, rdi
    rcx = v12137;

    // 0x1412eebcb: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v9696;

    // 0x1412eebd2: mov rsi, rcx
    rsi = v12186;

    // 0x1412eebd5: sub rsi, rdi
    rsi = t344;

    // 0x1412eebe2: add r9, rsi
    r9 = t345;

    // 0x1412eebe5: or rax, rdx
    rax = v11873;

    // 0x1412eebf9: mov r10, rsi
    r10 = v12221;

    // 0x1412eebff: sub r10, r9
    r10 = v12230;

    // 0x1412eec0f: add r9, rdi
    r9 = v12179;

    // 0x1412eec23: add rdi, r11
    rdi = v12266;

    // 0x1412eec2d: mov rdi, rcx
    rdi = v12186;

    // 0x1412eec30: mov r9, qword ptr [rbp - 0x100]
    r9 = v10125;

    // 0x1412eec37: sub r9, rcx
    r9 = t346;

    // 0x1412eec3e: mov rcx, qword ptr [rbp - 0x108]
    rcx = v10177;

    // 0x1412eec45: sub rcx, rdi
    rcx = t347;

    // 0x1412eec48: sub rcx, r9
    rcx = v12315;

    // 0x1412eec4f: add rcx, r9
    rcx = v12309;

    // 0x1412eec52: add rcx, rdi
    rcx = v12297;

    // 0x1412eec5c: mov rax, qword ptr [rbp - 0x110]
    rax = v10151;

    // 0x1412eec63: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v10207;

    // 0x1412eec6a: sub rax, rcx
    rax = v12362;

    // 0x1412eec6d: or rdx, r13
    rdx = v11898;

    // 0x1412eec74: sub rsi, rcx
    rsi = v12221;

    // 0x1412eec7b: sub rsi, rdx
    rsi = v12385;

    // 0x1412eec8f: add rdx, rax
    rdx = v12393;

    // 0x1412eec99: mov rax, qword ptr [rbp - 0x70]
    rax = v9257;

    // 0x1412eec9d: mov r13, qword ptr [rbp - 0x60]
    r13 = v10058;

    // 0x1412eecbe: mov rdx, qword ptr [rbp - 0x20]
    rdx = v9367;

    // 0x1412eeccd: mov edi, dword ptr [rbp - 0x24]
    rdi = t348;

    // 0x1412eecd2: mov ebx, dword ptr [rbp - 0x28]
    rbx = t349;

    // 0x1412eecd5: and ebx, dword ptr [rbp - 0x30]
    rbx = t350;

    // 0x1412eed00: add r10, r15
    r10 = t351;

    // 0x1412eed11: mov edi, r10d
    rdi = t352;

    // 0x1412eed14: sub edi, r8d
    rdi = t352;

    // 0x1412eed17: add edi, r11d
    rdi = t353;

    // 0x1412eed27: add r15, qword ptr [rbp - 0xb8]
    r15 = t354;

    // 0x1412eed35: sub r9d, r15d
    r9 = t355;

    // 0x1412eed3c: add r9d, r15d
    r9 = t356;

    // 0x1412eed3f: shr r10, 0x20
    r10 = t357;

    // 0x1412eed43: sub r10d, r9d
    r10 = t358;

    // 0x1412eed50: mov rax, qword ptr [rbp - 0x20]
    rax = v12477;

    // 0x1412eed62: mov r13, qword ptr [rbp - 0x40]
    r13 = v11168;

    // 0x1412eed8b: mov r11, qword ptr [rbp - 0x50]
    r11 = v9259;

    // 0x1412eedb0: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10071;

    // 0x1412eedb4: sub esi, edx
    rsi = t359;

    // 0x1412eedb8: sub esi, ecx
    rsi = t359;

    // 0x1412eedef: add r10d, r9d
    r10 = t356;

    // 0x1412eedf9: shr r15, 0x20
    r15 = t360;

    // 0x1412eee04: mov r12, r11
    r12 = v12763;

    // 0x1412eee11: mov rcx, qword ptr [rbp - 0x118]
    rcx = v10254;

    // 0x1412eee18: imul rax, rcx
    rax = t361;

    // 0x1412eee26: imul rdx, rcx
    rdx = t362;

    // 0x1412eee34: add rcx, rdx
    rcx = t363;

    // 0x1412eee37: imul rcx, qword ptr [rbp - 0x68]
    rcx = v12957;

    // 0x1412eee3c: sub rdx, rcx
    rdx = t364;

    // 0x1412eee49: add rsi, rdx
    rsi = t365;

    // 0x1412eee51: sub rdx, rsi
    rdx = v12969;

    // 0x1412eee5e: add rdi, rdx
    rdi = t366;

    // 0x1412eee66: sub rdx, rdi
    rdx = v12991;

    // 0x1412eee73: add r9, rdx
    r9 = t367;

    // 0x1412eee7a: sub rdx, r9
    rdx = v13013;

    // 0x1412eee87: add r10, rdx
    r10 = t368;

    // 0x1412eee8f: sub rdx, r10
    rdx = v13035;

    // 0x1412eee9c: add r11, rdx
    r11 = t369;

    // 0x1412eeea4: add rax, qword ptr [rbp - 0x70]
    rax = t370;

    // 0x1412eeea8: add rax, rcx
    rax = t371;

    // 0x1412eeeab: add rax, rsi
    rax = v13087;

    // 0x1412eeeae: add rax, rdi
    rax = v13095;

    // 0x1412eeeb1: add rax, r9
    rax = v13103;

    // 0x1412eeeb4: add rax, r10
    rax = v13111;

    // 0x1412eeeb7: add rax, r11
    rax = v13119;

    // 0x1412eeec4: add rcx, rax
    rcx = t372;

    // 0x1412eeec7: add rcx, qword ptr [rbp - 0x10]
    rcx = t373;

    // 0x1412eeed2: pop rbp
    rbp = v8331;

    // 0x1404492a6: mov rsp, r12
    rsp = v12939;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11931;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12033;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8299;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12068;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8501;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12158;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12278;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8323;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8507;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v8327;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8331;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v8469;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v12343;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8498;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12417;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13185;

    // 0x14014ff7b: mov rax, rcx
    rax = v13179;

    // 0x14014ff88: mov r10, rsi
    r10 = v13313;

    // 0x14014ff8b: imul r10, r8
    r10 = t374;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13321;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t375;

    // 0x14014ff96: mov rcx, r10
    rcx = v13321;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t376;

    // 0x14014ff9d: shr rbx, cl
    rbx = t377;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13235;

    // 0x14014ffa3: xor rbx, r10
    rbx = t378;

    // 0x14014ffa6: imul rbx, r8
    rbx = t379;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t380;

    // 0x14014ffb1: or rax, r9
    rax = v13209;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t381;

    // 0x14014ffc9: neg rcx
    rcx = t382;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t383;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t384;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t385;

    // 0x14014fff8: imul rdx, rbx
    rdx = t386;

    // 0x140150003: sub r9, rdx
    r9 = t387;

    // 0x140150006: mov rdx, rax
    rdx = v13377;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t388;
    *(uint8_t*)0x7fff001fee4e = t389;
    *(uint8_t*)0x7fff001fee4d = t390;
    *(uint8_t*)0x7fff001fee4c = t391;
    *(uint8_t*)0x7fff001fee4b = t392;
    *(uint8_t*)0x7fff001fee4a = t393;
    *(uint8_t*)0x7fff001fee49 = t394;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t395;
    *(uint8_t*)0x7fff001fee76 = t396;
    *(uint8_t*)0x7fff001fee75 = t397;
    *(uint8_t*)0x7fff001fee74 = t398;
    *(uint8_t*)0x7fff001fee73 = t399;
    *(uint8_t*)0x7fff001fee72 = t400;
    *(uint8_t*)0x7fff001fee71 = t401;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t402;
    *(uint8_t*)0x7fff001fee96 = t403;
    *(uint8_t*)0x7fff001fee95 = t404;
    *(uint8_t*)0x7fff001fee94 = t405;
    *(uint8_t*)0x7fff001fee93 = t406;
    *(uint8_t*)0x7fff001fee92 = t407;
    *(uint8_t*)0x7fff001fee91 = t408;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t409;
    *(uint8_t*)0x7fff001feece = t410;
    *(uint8_t*)0x7fff001feecd = t411;
    *(uint8_t*)0x7fff001feecc = t412;
    *(uint8_t*)0x7fff001feecb = t413;
    *(uint8_t*)0x7fff001feeca = t414;
    *(uint8_t*)0x7fff001feec9 = t415;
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
    *(uint8_t*)0x7fff001fee27 = t416;
    *(uint8_t*)0x7fff001fee26 = t417;
    *(uint8_t*)0x7fff001fee25 = t418;
    *(uint8_t*)0x7fff001fee24 = t419;
    *(uint8_t*)0x7fff001fee23 = t420;
    *(uint8_t*)0x7fff001fee22 = t421;
    *(uint8_t*)0x7fff001fee21 = t422;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t423;
    *(uint8_t*)0x7fff001fef2e = t424;
    *(uint8_t*)0x7fff001fef2d = t425;
    *(uint8_t*)0x7fff001fef2c = t426;
    *(uint8_t*)0x7fff001fef2b = t427;
    *(uint8_t*)0x7fff001fef2a = t428;
    *(uint8_t*)0x7fff001fef29 = t429;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t430;
    *(uint8_t*)0x7fff001fef3e = t431;
    *(uint8_t*)0x7fff001fef3d = t432;
    *(uint8_t*)0x7fff001fef3c = t433;
    *(uint8_t*)0x7fff001fef3b = t434;
    *(uint8_t*)0x7fff001fef3a = t435;
    *(uint8_t*)0x7fff001fef39 = t436;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t437;
    *(uint8_t*)0x7fff001fef46 = t438;
    *(uint8_t*)0x7fff001fef45 = t439;
    *(uint8_t*)0x7fff001fef44 = t440;
    *(uint8_t*)0x7fff001fef43 = t441;
    *(uint8_t*)0x7fff001fef42 = t442;
    *(uint8_t*)0x7fff001fef41 = t443;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t444;
    *(uint8_t*)0x7fff001fef66 = t445;
    *(uint8_t*)0x7fff001fef65 = t446;
    *(uint8_t*)0x7fff001fef64 = t447;
    *(uint8_t*)0x7fff001fef63 = t448;
    *(uint8_t*)0x7fff001fef62 = t449;
    *(uint8_t*)0x7fff001fef61 = t450;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t451;
    *(uint8_t*)0x7fff001fef96 = t452;
    *(uint8_t*)0x7fff001fef95 = t453;
    *(uint8_t*)0x7fff001fef94 = t454;
    *(uint8_t*)0x7fff001fef93 = t455;
    *(uint8_t*)0x7fff001fef92 = t456;
    *(uint8_t*)0x7fff001fef91 = t457;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t458;
    *(uint8_t*)0x7fff001fef9e = t459;
    *(uint8_t*)0x7fff001fef9d = t460;
    *(uint8_t*)0x7fff001fef9c = t461;
    *(uint8_t*)0x7fff001fef9b = t462;
    *(uint8_t*)0x7fff001fef9a = t463;
    *(uint8_t*)0x7fff001fef99 = t464;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t465;
    *(uint8_t*)0x7fff001fefb6 = t466;
    *(uint8_t*)0x7fff001fefb5 = t467;
    *(uint8_t*)0x7fff001fefb4 = t468;
    *(uint8_t*)0x7fff001fefb3 = t469;
    *(uint8_t*)0x7fff001fefb2 = t470;
    *(uint8_t*)0x7fff001fefb1 = t471;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14049b961: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141c15eb4: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141c15ec5: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1413ba547: push rbp
    *(uint8_t*)0x7fff001fee37 = t444;
    *(uint8_t*)0x7fff001fee36 = t445;
    *(uint8_t*)0x7fff001fee35 = t446;
    *(uint8_t*)0x7fff001fee34 = t447;
    *(uint8_t*)0x7fff001fee33 = t448;
    *(uint8_t*)0x7fff001fee32 = t449;
    *(uint8_t*)0x7fff001fee31 = t450;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1413ba55a: mov qword ptr [rbp - 0xa8], rbx
    *(uint64_t*)0x7fff001fed88 = v2792;

    // 0x1413ba5a8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v2827;

    // 0x1413ba5b8: cmp r15, rdx
    *(bytes<0>*)<sym> = 0x335ccf0b5c318f04;

    // 0x1413ba5bf: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2885;

    // 0x1413ba5cd: mov qword ptr [rbp - 0x48], rdx
    *(uint64_t*)0x7fff001fede8 = v2900;

    // 0x1413ba5e4: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x1413ba617: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v2805;

    // 0x1413ba667: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v2673;

    // 0x1413ba6a9: cmp r13d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba6af: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x3fc0fcc;

    // 0x1413ba6eb: test eax, 0x7ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba6f7: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413ba701: cmp ecx, r9d
    *(bytes<0>*)<sym> = 0x760687d;

    // 0x1413ba724: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v3458;

    // 0x1413ba752: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xc9283276c5d4ed0e;

    // 0x1413ba773: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3527;

    // 0x1413ba77a: mov qword ptr [rbp - 0x40], r11
    *(uint64_t*)0x7fff001fedf0 = v3594;

    // 0x1413ba80a: cmp r15, r8
    *(bytes<0>*)<sym> = 0x9a832bcdc335fae0;

    // 0x1413ba811: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v3753;

    // 0x1413ba842: mov qword ptr [rbp - 0x50], r15
    *(uint64_t*)0x7fff001fede0 = v2807;

    // 0x1413ba927: cmp rsi, r10
    *(bytes<0>*)<sym> = v3925;

    // 0x1413ba92e: cmp r9, r10
    *(bytes<0>*)<sym> = v4086;

    // 0x1413ba938: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v4138;

    // 0x1413ba940: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t472;
    *(uint8_t*)0x7fff001fedb6 = t473;
    *(uint8_t*)0x7fff001fedb5 = t474;
    *(uint8_t*)0x7fff001fedb4 = t475;
    *(uint8_t*)0x7fff001fedb3 = t476;
    *(uint8_t*)0x7fff001fedb2 = t477;
    *(uint8_t*)0x7fff001fedb1 = t478;
    *(uint64_t*)0x7fff001fedb0 = v4151;

    // 0x1413ba948: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t479;
    *(uint8_t*)0x7fff001feda6 = t480;
    *(uint8_t*)0x7fff001feda5 = t481;
    *(uint8_t*)0x7fff001feda4 = t482;
    *(uint8_t*)0x7fff001feda3 = t483;
    *(uint8_t*)0x7fff001feda2 = t484;
    *(uint8_t*)0x7fff001feda1 = t485;
    *(uint64_t*)0x7fff001feda0 = v4164;

    // 0x1413ba956: mov qword ptr [rbp - 0x108], rsi
    *(uint8_t*)0x7fff001fed2f = t486;
    *(uint8_t*)0x7fff001fed2e = t487;
    *(uint8_t*)0x7fff001fed2d = t488;
    *(uint8_t*)0x7fff001fed2c = t489;
    *(uint8_t*)0x7fff001fed2b = t490;
    *(uint8_t*)0x7fff001fed2a = t491;
    *(uint8_t*)0x7fff001fed29 = t492;
    *(uint64_t*)0x7fff001fed28 = v4177;

    // 0x1413ba964: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = t493;
    *(uint8_t*)0x7fff001fed26 = t494;
    *(uint8_t*)0x7fff001fed25 = t495;
    *(uint8_t*)0x7fff001fed24 = t496;
    *(uint8_t*)0x7fff001fed23 = t497;
    *(uint8_t*)0x7fff001fed22 = t498;
    *(uint8_t*)0x7fff001fed21 = t499;
    *(uint64_t*)0x7fff001fed20 = v4190;

    // 0x1413ba972: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t500;
    *(uint8_t*)0x7fff001fedae = t501;
    *(uint8_t*)0x7fff001fedad = t502;
    *(uint8_t*)0x7fff001fedac = t503;
    *(uint8_t*)0x7fff001fedab = t504;
    *(uint8_t*)0x7fff001fedaa = t505;
    *(uint8_t*)0x7fff001feda9 = t506;
    *(uint64_t*)0x7fff001feda8 = v4203;

    // 0x1413ba980: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = t507;
    *(uint8_t*)0x7fff001fed1e = t508;
    *(uint8_t*)0x7fff001fed1d = t509;
    *(uint8_t*)0x7fff001fed1c = t510;
    *(uint8_t*)0x7fff001fed1b = t511;
    *(uint8_t*)0x7fff001fed1a = t512;
    *(uint8_t*)0x7fff001fed19 = t513;
    *(uint64_t*)0x7fff001fed18 = v4216;

    // 0x1413ba995: mov qword ptr [rbp - 0x120], r10
    *(uint8_t*)0x7fff001fed17 = t514;
    *(uint8_t*)0x7fff001fed16 = t515;
    *(uint8_t*)0x7fff001fed15 = t516;
    *(uint8_t*)0x7fff001fed14 = t517;
    *(uint8_t*)0x7fff001fed13 = t518;
    *(uint8_t*)0x7fff001fed12 = t519;
    *(uint8_t*)0x7fff001fed11 = t520;
    *(uint64_t*)0x7fff001fed10 = v4231;

    // 0x1413ba9aa: mov qword ptr [rbp - 0x128], rbx
    *(uint8_t*)0x7fff001fed0f = t521;
    *(uint8_t*)0x7fff001fed0e = t522;
    *(uint8_t*)0x7fff001fed0d = t523;
    *(uint8_t*)0x7fff001fed0c = t524;
    *(uint8_t*)0x7fff001fed0b = t525;
    *(uint8_t*)0x7fff001fed0a = t526;
    *(uint8_t*)0x7fff001fed09 = t527;
    *(uint64_t*)0x7fff001fed08 = v4246;

    // 0x1413ba9c3: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v4263;

    // 0x1413ba9f8: cmp r13, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413baa01: cmp r13, r14
    *(bytes<0>*)<sym> = 0x0;

    // 0x1413baa14: mov qword ptr [rbp - 0x98], rdx
    *(uint64_t*)0x7fff001fed98 = v4367;

    // 0x1413baa54: mov qword ptr [rcx + rax], rdx
    *(uint64_t*)0x7fff001ff008 = v4433;

    // 0x1413baafd: mov dword ptr [rax + r15], ecx
    *(uint32_t*)0x7fff001fed80 = 0xf1d1e693;

    // 0x1413bab96: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v4280;

    // 0x1413babd1: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4872;

    // 0x1413babda: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001fedb8 = v4894;

    // 0x1413bac1e: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4974;

    // 0x1413bac2f: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4996;

    // 0x1413bacdd: mov qword ptr [rbp - 0x18], rbx
    *(uint64_t*)0x7fff001fee18 = v5201;

    // 0x1413bacfb: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5231;

    // 0x1413bad2a: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v5275;

    // 0x1413bad73: cmp r15, rcx
    *(bytes<0>*)<sym> = t528;

    // 0x1413bada2: movzx ecx, r13b
    *(bytes<0>*)<sym> = t529;
    *(bytes<0>*)<sym> = t530;

    // 0x1413bada6: and r8d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1413bada9: mov qword ptr [rbp - 8], r8
    *(uint8_t*)0x7fff001fee2f = t532;
    *(uint8_t*)0x7fff001fee2e = t533;
    *(uint8_t*)0x7fff001fee2d = t534;
    *(uint8_t*)0x7fff001fee2c = t535;
    *(uint8_t*)0x7fff001fee2b = t536;
    *(uint8_t*)0x7fff001fee2a = t537;
    *(uint8_t*)0x7fff001fee29 = t538;
    *(uint64_t*)0x7fff001fee28 = v5430;

    // 0x1413baddc: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t539;
    *(uint8_t*)0x7fff001fed3e = t540;
    *(uint8_t*)0x7fff001fed3d = t541;
    *(uint8_t*)0x7fff001fed3c = t542;
    *(uint8_t*)0x7fff001fed3b = t543;
    *(uint8_t*)0x7fff001fed3a = t544;
    *(uint8_t*)0x7fff001fed39 = t545;
    *(uint64_t*)0x7fff001fed38 = v5499;

    // 0x1413bae97: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v5721;

    // 0x1413baee7: cmp r13, rcx
    *(bytes<0>*)<sym> = t546;

    // 0x1413baf29: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v5879;

    // 0x1413baf37: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t547;
    *(uint8_t*)0x7fff001fed46 = t548;
    *(uint8_t*)0x7fff001fed45 = t549;
    *(uint8_t*)0x7fff001fed44 = t550;
    *(uint8_t*)0x7fff001fed43 = t551;
    *(uint8_t*)0x7fff001fed42 = t552;
    *(uint8_t*)0x7fff001fed41 = t553;
    *(uint64_t*)0x7fff001fed40 = v5908;

    // 0x1413baf5a: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v5950;

    // 0x1413bb02a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6183;

    // 0x1413bb046: mov qword ptr [rbp - 0xe8], rdi
    *(uint64_t*)0x7fff001fed48 = v5975;

    // 0x1413bb07e: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x4b6f0645543821df;

    // 0x1413bb0ba: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6364;

    // 0x1413bb103: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t554;
    *(uint8_t*)0x7fff001fedce = t555;
    *(uint8_t*)0x7fff001fedcd = t556;
    *(uint8_t*)0x7fff001fedcc = t557;
    *(uint8_t*)0x7fff001fedcb = t558;
    *(uint8_t*)0x7fff001fedca = t559;
    *(uint8_t*)0x7fff001fedc9 = t560;
    *(uint64_t*)0x7fff001fedc8 = v6480;

    // 0x1413bb1a7: mov qword ptr [rbp - 0xd8], r15
    *(uint64_t*)0x7fff001fed58 = v6478;

    // 0x1413bb1b1: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v6710;

    // 0x1413bb1f7: mov qword ptr [rbp - 0xd0], r10
    *(uint8_t*)0x7fff001fed67 = t561;
    *(uint8_t*)0x7fff001fed66 = t562;
    *(uint8_t*)0x7fff001fed65 = t563;
    *(uint8_t*)0x7fff001fed64 = t564;
    *(uint8_t*)0x7fff001fed63 = t536;
    *(uint8_t*)0x7fff001fed62 = t537;
    *(uint8_t*)0x7fff001fed61 = t538;
    *(uint64_t*)0x7fff001fed60 = v6817;

    // 0x1413bb201: mov qword ptr [rbp - 0x88], rsi
    *(uint8_t*)0x7fff001fedaf = t565;
    *(uint8_t*)0x7fff001fedae = t566;
    *(uint8_t*)0x7fff001fedad = t567;
    *(uint8_t*)0x7fff001fedac = t568;
    *(uint8_t*)0x7fff001fedab = t536;
    *(uint8_t*)0x7fff001fedaa = t537;
    *(uint8_t*)0x7fff001feda9 = t538;
    *(uint64_t*)0x7fff001feda8 = v6835;

    // 0x1413bb20b: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t569;
    *(uint8_t*)0x7fff001feda6 = t570;
    *(uint8_t*)0x7fff001feda5 = t571;
    *(uint8_t*)0x7fff001feda4 = t572;
    *(uint8_t*)0x7fff001feda3 = t536;
    *(uint8_t*)0x7fff001feda2 = t537;
    *(uint8_t*)0x7fff001feda1 = t538;
    *(uint64_t*)0x7fff001feda0 = v6853;

    // 0x1413bb22c: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v6889;

    // 0x1413bb255: mov qword ptr [rdi], r13
    *(uint8_t*)0x7fff001fee47 = t573;
    *(uint8_t*)0x7fff001fee46 = t574;
    *(uint8_t*)0x7fff001fee45 = t575;
    *(uint8_t*)0x7fff001fee44 = t576;
    *(uint8_t*)0x7fff001fee43 = t577;
    *(uint8_t*)0x7fff001fee42 = t578;
    *(uint8_t*)0x7fff001fee41 = t579;
    *(uint64_t*)0x7fff001fee40 = v6488;

    // 0x1413bb258: mov qword ptr [rdi + 8], rax
    *(uint8_t*)0x7fff001fee4f = t580;
    *(uint8_t*)0x7fff001fee4e = t581;
    *(uint8_t*)0x7fff001fee4d = t582;
    *(uint8_t*)0x7fff001fee4c = t583;
    *(uint8_t*)0x7fff001fee4b = t584;
    *(uint8_t*)0x7fff001fee4a = t585;
    *(uint8_t*)0x7fff001fee49 = t586;
    *(uint64_t*)0x7fff001fee48 = v6732;

    // 0x1413bb25c: mov qword ptr [rdi + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t587;
    *(uint8_t*)0x7fff001fee76 = t588;
    *(uint8_t*)0x7fff001fee75 = t589;
    *(uint8_t*)0x7fff001fee74 = t590;
    *(uint8_t*)0x7fff001fee73 = t591;
    *(uint8_t*)0x7fff001fee72 = t592;
    *(uint8_t*)0x7fff001fee71 = t593;
    *(uint64_t*)0x7fff001fee70 = v6885;

    // 0x1413bb26b: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v6983;

    // 0x1413bb27c: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v7005;

    // 0x1413bb2d2: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v7100;

    // 0x1413bb2da: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v7118;

    // 0x1413bb31a: mov qword ptr [rbp - 0x38], rbx
    *(uint64_t*)0x7fff001fedf8 = v7203;

    // 0x1413bb332: mov qword ptr [rbp - 0x98], r9
    *(uint8_t*)0x7fff001fed9f = t594;
    *(uint8_t*)0x7fff001fed9e = t595;
    *(uint8_t*)0x7fff001fed9d = t596;
    *(uint8_t*)0x7fff001fed9c = t597;
    *(uint8_t*)0x7fff001fed9b = t598;
    *(uint8_t*)0x7fff001fed9a = t599;
    *(uint8_t*)0x7fff001fed99 = t600;
    *(uint64_t*)0x7fff001fed98 = v7236;

    // 0x1413bb3d5: mov qword ptr [r14 + 0x88], r15
    *(uint8_t*)0x7fff001feecf = t601;
    *(uint8_t*)0x7fff001feece = t602;
    *(uint8_t*)0x7fff001feecd = t603;
    *(uint8_t*)0x7fff001feecc = t604;
    *(uint8_t*)0x7fff001feecb = t605;
    *(uint8_t*)0x7fff001feeca = t606;
    *(uint8_t*)0x7fff001feec9 = t607;
    *(uint64_t*)0x7fff001feec8 = v7411;

    // 0x1413bb431: mov qword ptr [r14 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t608;
    *(uint8_t*)0x7fff001fef2e = t609;
    *(uint8_t*)0x7fff001fef2d = t610;
    *(uint8_t*)0x7fff001fef2c = t611;
    *(uint8_t*)0x7fff001fef2b = t612;
    *(uint8_t*)0x7fff001fef2a = t613;
    *(uint8_t*)0x7fff001fef29 = t614;
    *(uint64_t*)0x7fff001fef28 = v7541;

    // 0x1413bb467: mov qword ptr [r14 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t615;
    *(uint8_t*)0x7fff001fef36 = t616;
    *(uint8_t*)0x7fff001fef35 = t617;
    *(uint8_t*)0x7fff001fef34 = t618;
    *(uint8_t*)0x7fff001fef33 = t619;
    *(uint8_t*)0x7fff001fef32 = t620;
    *(uint8_t*)0x7fff001fef31 = t621;
    *(uint64_t*)0x7fff001fef30 = v7624;

    // 0x1413bb4a0: mov qword ptr [r14 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t622;
    *(uint8_t*)0x7fff001fef46 = t623;
    *(uint8_t*)0x7fff001fef45 = t624;
    *(uint8_t*)0x7fff001fef44 = t625;
    *(uint8_t*)0x7fff001fef43 = t626;
    *(uint8_t*)0x7fff001fef42 = t627;
    *(uint8_t*)0x7fff001fef41 = t628;
    *(uint64_t*)0x7fff001fef40 = v7692;

    // 0x1413bb4e3: mov qword ptr [r14 + 0x150], rsi
    *(uint8_t*)0x7fff001fef97 = t629;
    *(uint8_t*)0x7fff001fef96 = t630;
    *(uint8_t*)0x7fff001fef95 = t631;
    *(uint8_t*)0x7fff001fef94 = t632;
    *(uint8_t*)0x7fff001fef93 = t633;
    *(uint8_t*)0x7fff001fef92 = t634;
    *(uint8_t*)0x7fff001fef91 = t635;
    *(uint64_t*)0x7fff001fef90 = v7756;

    // 0x1413bb54a: mov qword ptr [r14 + 0x170], rdi
    *(uint8_t*)0x7fff001fefb7 = t636;
    *(uint8_t*)0x7fff001fefb6 = t637;
    *(uint8_t*)0x7fff001fefb5 = t638;
    *(uint8_t*)0x7fff001fefb4 = t639;
    *(uint8_t*)0x7fff001fefb3 = t640;
    *(uint8_t*)0x7fff001fefb2 = t641;
    *(uint8_t*)0x7fff001fefb1 = t642;
    *(uint64_t*)0x7fff001fefb0 = v7868;

    // 0x1413bb5cf: mov qword ptr [r14 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t643;
    *(uint8_t*)0x7fff001fefde = t644;
    *(uint8_t*)0x7fff001fefdd = t645;
    *(uint8_t*)0x7fff001fefdc = t646;
    *(uint8_t*)0x7fff001fefdb = t647;
    *(uint8_t*)0x7fff001fefda = t648;
    *(uint8_t*)0x7fff001fefd9 = t649;
    *(uint64_t*)0x7fff001fefd8 = v8011;

    // 0x1413bb5f1: mov qword ptr [r14 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8038;

    // 0x1413bb616: mov qword ptr [r14 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v8073;

    // 0x1413bb631: mov qword ptr [r14 + 0x1b0], rax
    *(uint8_t*)0x7fff001feff7 = t650;
    *(uint8_t*)0x7fff001feff6 = t651;
    *(uint8_t*)0x7fff001feff5 = t652;
    *(uint8_t*)0x7fff001feff4 = t653;
    *(uint8_t*)0x7fff001feff3 = t654;
    *(uint8_t*)0x7fff001feff2 = t655;
    *(uint8_t*)0x7fff001feff1 = t656;
    *(uint64_t*)0x7fff001feff0 = v8102;

    // 0x1400ccdb2: push r15
    *(uint8_t*)0x7fff001feff7 = t657;
    *(uint8_t*)0x7fff001feff6 = t658;
    *(uint8_t*)0x7fff001feff5 = t659;
    *(uint8_t*)0x7fff001feff4 = t660;
    *(uint8_t*)0x7fff001feff3 = t661;
    *(uint8_t*)0x7fff001feff2 = t662;
    *(uint8_t*)0x7fff001feff1 = t663;
    *(uint64_t*)0x7fff001feff0 = v8325;

    // 0x1400ccdb4: push r14
    *(uint8_t*)0x7fff001fefef = t664;
    *(uint8_t*)0x7fff001fefee = t665;
    *(uint8_t*)0x7fff001fefed = t666;
    *(uint8_t*)0x7fff001fefec = t667;
    *(uint8_t*)0x7fff001fefeb = t668;
    *(uint8_t*)0x7fff001fefea = t669;
    *(uint8_t*)0x7fff001fefe9 = t670;
    *(uint64_t*)0x7fff001fefe8 = v8301;

    // 0x1400ccdb6: push rsi
    *(uint8_t*)0x7fff001fefe7 = t671;
    *(uint8_t*)0x7fff001fefe6 = t672;
    *(uint8_t*)0x7fff001fefe5 = t673;
    *(uint8_t*)0x7fff001fefe4 = t674;
    *(uint8_t*)0x7fff001fefe3 = t675;
    *(uint8_t*)0x7fff001fefe2 = t676;
    *(uint8_t*)0x7fff001fefe1 = t677;
    *(uint64_t*)0x7fff001fefe0 = v8309;

    // 0x1400ccdb7: push rdi
    *(uint8_t*)0x7fff001fefdf = t678;
    *(uint8_t*)0x7fff001fefde = t679;
    *(uint8_t*)0x7fff001fefdd = t680;
    *(uint8_t*)0x7fff001fefdc = t681;
    *(uint8_t*)0x7fff001fefdb = t682;
    *(uint8_t*)0x7fff001fefda = t683;
    *(uint8_t*)0x7fff001fefd9 = t684;
    *(uint64_t*)0x7fff001fefd8 = v8341;

    // 0x1400ccdb8: push rbx
    *(uint8_t*)0x7fff001fefd7 = t685;
    *(uint8_t*)0x7fff001fefd6 = t686;
    *(uint8_t*)0x7fff001fefd5 = t687;
    *(uint8_t*)0x7fff001fefd4 = t688;
    *(uint8_t*)0x7fff001fefd3 = t689;
    *(uint8_t*)0x7fff001fefd2 = t690;
    *(uint8_t*)0x7fff001fefd1 = t691;
    *(uint64_t*)0x7fff001fefd0 = v8339;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t692;
    *(uint8_t*)0x7fff001fee4e = t693;
    *(uint8_t*)0x7fff001fee4d = t694;
    *(uint8_t*)0x7fff001fee4c = t695;
    *(uint8_t*)0x7fff001fee4b = t696;
    *(uint8_t*)0x7fff001fee4a = t697;
    *(uint8_t*)0x7fff001fee49 = t698;
    *(uint64_t*)0x7fff001fee48 = v8460;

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
    *(uint64_t*)0x7fff001fee70 = v8441;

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
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = v8299;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t699;
    *(uint8_t*)0x7fff001fee96 = t700;
    *(uint8_t*)0x7fff001fee95 = t701;
    *(uint8_t*)0x7fff001fee94 = t702;
    *(uint8_t*)0x7fff001fee93 = t703;
    *(uint8_t*)0x7fff001fee92 = t704;
    *(uint8_t*)0x7fff001fee91 = t705;
    *(uint64_t*)0x7fff001fee90 = v8504;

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
    *(uint8_t*)0x7fff001feecf = t706;
    *(uint8_t*)0x7fff001feece = t707;
    *(uint8_t*)0x7fff001feecd = t708;
    *(uint8_t*)0x7fff001feecc = t709;
    *(uint8_t*)0x7fff001feecb = t710;
    *(uint8_t*)0x7fff001feeca = t711;
    *(uint8_t*)0x7fff001feec9 = t712;
    *(uint64_t*)0x7fff001feec8 = v8501;

    // 0x14038d0a3: push rax
    *(uint8_t*)0x7fff001fee37 = t713;
    *(uint8_t*)0x7fff001fee36 = t714;
    *(uint8_t*)0x7fff001fee35 = t715;
    *(uint8_t*)0x7fff001fee34 = t716;
    *(uint8_t*)0x7fff001fee33 = t717;
    *(uint8_t*)0x7fff001fee32 = t718;
    *(uint8_t*)0x7fff001fee31 = t719;
    *(uint64_t*)0x7fff001fee30 = v8485;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8719;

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
    *(uint8_t*)0x7fff001fee37 = t720;
    *(uint8_t*)0x7fff001fee36 = t721;
    *(uint8_t*)0x7fff001fee35 = t722;
    *(uint8_t*)0x7fff001fee34 = t723;
    *(uint8_t*)0x7fff001fee33 = t724;
    *(uint8_t*)0x7fff001fee32 = t725;
    *(uint8_t*)0x7fff001fee31 = t726;
    *(uint64_t*)0x7fff001fee30 = v8733;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8767;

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
    *(uint8_t*)0x7fff001fee2f = t727;
    *(uint8_t*)0x7fff001fee2e = t728;
    *(uint8_t*)0x7fff001fee2d = t729;
    *(uint8_t*)0x7fff001fee2c = t730;
    *(uint8_t*)0x7fff001fee2b = t731;
    *(uint8_t*)0x7fff001fee2a = t732;
    *(uint8_t*)0x7fff001fee29 = t733;
    *(uint64_t*)0x7fff001fee28 = v8780;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t734;
    *(uint8_t*)0x7fff001fee26 = t735;
    *(uint8_t*)0x7fff001fee25 = t736;
    *(uint8_t*)0x7fff001fee24 = t737;
    *(uint8_t*)0x7fff001fee23 = t738;
    *(uint8_t*)0x7fff001fee22 = t739;
    *(uint8_t*)0x7fff001fee21 = t740;
    *(uint64_t*)0x7fff001fee20 = v8495;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8842;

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
    *(uint8_t*)0x7fff001fef2f = t741;
    *(uint8_t*)0x7fff001fef2e = t742;
    *(uint8_t*)0x7fff001fef2d = t743;
    *(uint8_t*)0x7fff001fef2c = t744;
    *(uint8_t*)0x7fff001fef2b = t745;
    *(uint8_t*)0x7fff001fef2a = t746;
    *(uint8_t*)0x7fff001fef29 = t747;
    *(uint64_t*)0x7fff001fef28 = v8445;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = t748;
    *(uint8_t*)0x7fff001fef36 = t749;
    *(uint8_t*)0x7fff001fef35 = t750;
    *(uint8_t*)0x7fff001fef34 = t751;
    *(uint8_t*)0x7fff001fef33 = t752;
    *(uint8_t*)0x7fff001fef32 = t753;
    *(uint8_t*)0x7fff001fef31 = t754;
    *(uint64_t*)0x7fff001fef30 = v8858;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t755;
    *(uint8_t*)0x7fff001fef3e = t756;
    *(uint8_t*)0x7fff001fef3d = t757;
    *(uint8_t*)0x7fff001fef3c = t758;
    *(uint8_t*)0x7fff001fef3b = t759;
    *(uint8_t*)0x7fff001fef3a = t760;
    *(uint8_t*)0x7fff001fef39 = t761;
    *(uint64_t*)0x7fff001fef38 = v8323;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t762;
    *(uint8_t*)0x7fff001fef46 = t763;
    *(uint8_t*)0x7fff001fef45 = t764;
    *(uint8_t*)0x7fff001fef44 = t765;
    *(uint8_t*)0x7fff001fef43 = t766;
    *(uint8_t*)0x7fff001fef42 = t767;
    *(uint8_t*)0x7fff001fef41 = t768;
    *(uint64_t*)0x7fff001fef40 = v8507;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v8327;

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
    *(uint8_t*)0x7fff001fef67 = t769;
    *(uint8_t*)0x7fff001fef66 = t770;
    *(uint8_t*)0x7fff001fef65 = t771;
    *(uint8_t*)0x7fff001fef64 = t772;
    *(uint8_t*)0x7fff001fef63 = t773;
    *(uint8_t*)0x7fff001fef62 = t774;
    *(uint8_t*)0x7fff001fef61 = t775;
    *(uint64_t*)0x7fff001fef60 = v8331;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = t776;
    *(uint8_t*)0x7fff001fef6e = t777;
    *(uint8_t*)0x7fff001fef6d = t778;
    *(uint8_t*)0x7fff001fef6c = t779;
    *(uint8_t*)0x7fff001fef6b = t780;
    *(uint8_t*)0x7fff001fef6a = t781;
    *(uint8_t*)0x7fff001fef69 = t782;
    *(uint64_t*)0x7fff001fef68 = v8469;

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
    *(uint8_t*)0x7fff001fef97 = t783;
    *(uint8_t*)0x7fff001fef96 = t784;
    *(uint8_t*)0x7fff001fef95 = t785;
    *(uint8_t*)0x7fff001fef94 = t786;
    *(uint8_t*)0x7fff001fef93 = t787;
    *(uint8_t*)0x7fff001fef92 = t788;
    *(uint8_t*)0x7fff001fef91 = t789;
    *(uint64_t*)0x7fff001fef90 = v8855;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t790;
    *(uint8_t*)0x7fff001fef9e = t791;
    *(uint8_t*)0x7fff001fef9d = t792;
    *(uint8_t*)0x7fff001fef9c = t793;
    *(uint8_t*)0x7fff001fef9b = t794;
    *(uint8_t*)0x7fff001fef9a = t795;
    *(uint8_t*)0x7fff001fef99 = t796;
    *(uint64_t*)0x7fff001fef98 = v8498;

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
    *(uint8_t*)0x7fff001fefb7 = t797;
    *(uint8_t*)0x7fff001fefb6 = t798;
    *(uint8_t*)0x7fff001fefb5 = t799;
    *(uint8_t*)0x7fff001fefb4 = t800;
    *(uint8_t*)0x7fff001fefb3 = t801;
    *(uint8_t*)0x7fff001fefb2 = t802;
    *(uint8_t*)0x7fff001fefb1 = t803;
    *(uint64_t*)0x7fff001fefb0 = v8451;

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

    // 0x1403f3d7f: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v9129;

    // 0x1424fecf8: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v9162;

    // 0x1424fed06: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v9181;

    // 0x1424fed1b: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v9196;

    // 0x1412ee224: push rbp
    *(uint8_t*)0x7fff001fee37 = t769;
    *(uint8_t*)0x7fff001fee36 = t770;
    *(uint8_t*)0x7fff001fee35 = t771;
    *(uint8_t*)0x7fff001fee34 = t772;
    *(uint8_t*)0x7fff001fee33 = t773;
    *(uint8_t*)0x7fff001fee32 = t774;
    *(uint8_t*)0x7fff001fee31 = t775;
    *(uint64_t*)0x7fff001fee30 = v8331;

    // 0x1412ee278: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xd2565f4d72ed0804;

    // 0x1412ee294: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x1f6e6b9202db55c;

    // 0x1412ee2a4: cmp r12, rsi
    *(bytes<0>*)<sym> = 0x1f6e6b9202db55b;

    // 0x1412ee2aa: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1412ee2e4: mov qword ptr [rbp - 0x70], r10
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v9257;

    // 0x1412ee377: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v9598;

    // 0x1412ee3bc: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v9675;

    // 0x1412ee471: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t804;
    *(uint8_t*)0x7fff001fed3e = t805;
    *(uint8_t*)0x7fff001fed3d = t806;
    *(uint8_t*)0x7fff001fed3c = t807;
    *(uint8_t*)0x7fff001fed3b = t808;
    *(uint8_t*)0x7fff001fed3a = t809;
    *(uint8_t*)0x7fff001fed39 = t810;
    *(uint64_t*)0x7fff001fed38 = v9696;

    // 0x1412ee4e7: cmp r14, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x1412ee4ea: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x7f;
    *(uint8_t*)0x7fff001fede4 = 0xff;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x1f;
    *(uint8_t*)0x7fff001fede1 = 0xee;
    *(uint64_t*)0x7fff001fede0 = v9259;

    // 0x1412ee4f1: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0xa;
    *(uint8_t*)0x7fff001fedd6 = 0x69;
    *(uint8_t*)0x7fff001fedd5 = 0x37;
    *(uint8_t*)0x7fff001fedd4 = 0x62;
    *(uint8_t*)0x7fff001fedd3 = 0x15;
    *(uint8_t*)0x7fff001fedd2 = 0x93;
    *(uint8_t*)0x7fff001fedd1 = 0x7d;
    *(uint64_t*)0x7fff001fedd0 = v10058;

    // 0x1412ee4f9: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t812;
    *(uint8_t*)0x7fff001fedbe = t813;
    *(uint8_t*)0x7fff001fedbd = t814;
    *(uint8_t*)0x7fff001fedbc = t815;
    *(uint8_t*)0x7fff001fedbb = t816;
    *(uint8_t*)0x7fff001fedba = t817;
    *(uint8_t*)0x7fff001fedb9 = t818;
    *(uint64_t*)0x7fff001fedb8 = v10071;

    // 0x1412ee501: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0xff;
    *(uint8_t*)0x7fff001fed56 = 0x51;
    *(uint8_t*)0x7fff001fed55 = 0xaf;
    *(uint8_t*)0x7fff001fed54 = 0xd7;
    *(uint8_t*)0x7fff001fed53 = 0xed;
    *(uint8_t*)0x7fff001fed52 = 0x55;
    *(uint8_t*)0x7fff001fed51 = 0x8c;
    *(uint64_t*)0x7fff001fed50 = v10084;

    // 0x1412ee513: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t819;
    *(uint8_t*)0x7fff001fed46 = t820;
    *(uint8_t*)0x7fff001fed45 = t821;
    *(uint8_t*)0x7fff001fed44 = t822;
    *(uint8_t*)0x7fff001fed43 = t823;
    *(uint8_t*)0x7fff001fed42 = t824;
    *(uint8_t*)0x7fff001fed41 = t825;
    *(uint64_t*)0x7fff001fed40 = v10099;

    // 0x1412ee521: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = t826;
    *(uint8_t*)0x7fff001fed5e = t827;
    *(uint8_t*)0x7fff001fed5d = t828;
    *(uint8_t*)0x7fff001fed5c = t829;
    *(uint8_t*)0x7fff001fed5b = t830;
    *(uint8_t*)0x7fff001fed5a = t831;
    *(uint8_t*)0x7fff001fed59 = t832;
    *(uint64_t*)0x7fff001fed58 = v10112;

    // 0x1412ee52f: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t833;
    *(uint8_t*)0x7fff001fed36 = t834;
    *(uint8_t*)0x7fff001fed35 = t835;
    *(uint8_t*)0x7fff001fed34 = t836;
    *(uint8_t*)0x7fff001fed33 = t837;
    *(uint8_t*)0x7fff001fed32 = t838;
    *(uint8_t*)0x7fff001fed31 = t839;
    *(uint64_t*)0x7fff001fed30 = v10125;

    // 0x1412ee53d: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t840;
    *(uint8_t*)0x7fff001fed9e = t841;
    *(uint8_t*)0x7fff001fed9d = t842;
    *(uint8_t*)0x7fff001fed9c = t843;
    *(uint8_t*)0x7fff001fed9b = t844;
    *(uint8_t*)0x7fff001fed9a = t845;
    *(uint8_t*)0x7fff001fed99 = t846;
    *(uint64_t*)0x7fff001fed98 = v10138;

    // 0x1412ee54b: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t847;
    *(uint8_t*)0x7fff001fed26 = t848;
    *(uint8_t*)0x7fff001fed25 = t849;
    *(uint8_t*)0x7fff001fed24 = t850;
    *(uint8_t*)0x7fff001fed23 = t851;
    *(uint8_t*)0x7fff001fed22 = t852;
    *(uint8_t*)0x7fff001fed21 = t853;
    *(uint64_t*)0x7fff001fed20 = v10151;

    // 0x1412ee559: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0xac;
    *(uint8_t*)0x7fff001fed4a = 0x53;
    *(uint8_t*)0x7fff001fed49 = 0x7e;
    *(uint64_t*)0x7fff001fed48 = v10164;

    // 0x1412ee567: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0xa6;
    *(uint8_t*)0x7fff001fed2a = 0xbb;
    *(uint8_t*)0x7fff001fed29 = 0x99;
    *(uint64_t*)0x7fff001fed28 = v10177;

    // 0x1412ee57c: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v10192;

    // 0x1412ee5bd: and r9d, ebx
    *(bytes<0>*)<sym> = t854;

    // 0x1412ee5c3: mov qword ptr [rbp - 0x118], r9
    *(uint8_t*)0x7fff001fed1f = t855;
    *(uint8_t*)0x7fff001fed1e = t856;
    *(uint8_t*)0x7fff001fed1d = t857;
    *(uint8_t*)0x7fff001fed1c = t858;
    *(uint8_t*)0x7fff001fed1b = t859;
    *(uint8_t*)0x7fff001fed1a = t860;
    *(uint8_t*)0x7fff001fed19 = t861;
    *(uint64_t*)0x7fff001fed18 = v10254;

    // 0x1412ee635: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xf5;
    *(uint8_t*)0x7fff001fed86 = 0x93;
    *(uint8_t*)0x7fff001fed85 = 0xf2;
    *(uint8_t*)0x7fff001fed84 = 0xce;
    *(uint8_t*)0x7fff001fed83 = 0x6d;
    *(uint8_t*)0x7fff001fed82 = 0xcb;
    *(uint8_t*)0x7fff001fed81 = 0x86;
    *(uint64_t*)0x7fff001fed80 = v10385;

    // 0x1412ee653: mov qword ptr [rbp - 0xa8], r9
    *(uint8_t*)0x7fff001fed8f = 0xf;
    *(uint8_t*)0x7fff001fed8e = 0xc3;
    *(uint8_t*)0x7fff001fed8d = 0xa7;
    *(uint8_t*)0x7fff001fed8c = 0xee;
    *(uint8_t*)0x7fff001fed8b = 0xdb;
    *(uint8_t*)0x7fff001fed8a = 0xc9;
    *(uint8_t*)0x7fff001fed89 = 0xc7;
    *(uint64_t*)0x7fff001fed88 = v10425;

    // 0x1412ee673: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v10466;

    // 0x1412ee691: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v10207;

    // 0x1412ee6c9: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x5a;
    *(uint8_t*)0x7fff001fed96 = 0x6d;
    *(uint8_t*)0x7fff001fed95 = 0x48;
    *(uint8_t*)0x7fff001fed94 = 0x8d;
    *(uint8_t*)0x7fff001fed93 = 0xc9;
    *(uint8_t*)0x7fff001fed92 = 0x8f;
    *(uint8_t*)0x7fff001fed91 = 0x9a;
    *(uint64_t*)0x7fff001fed90 = v10572;

    // 0x1412ee6e0: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v10596;

    // 0x1412ee713: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = 0x50;
    *(uint8_t*)0x7fff001fed66 = 0x4d;
    *(uint8_t*)0x7fff001fed65 = 0x71;
    *(uint8_t*)0x7fff001fed64 = 0x90;
    *(uint8_t*)0x7fff001fed63 = 0x32;
    *(uint8_t*)0x7fff001fed62 = 0x7;
    *(uint8_t*)0x7fff001fed61 = 0x95;
    *(uint64_t*)0x7fff001fed60 = v10667;

    // 0x1412ee7db: mov qword ptr [rbp - 0x90], r14
    *(uint8_t*)0x7fff001feda7 = t862;
    *(uint8_t*)0x7fff001feda6 = t863;
    *(uint8_t*)0x7fff001feda5 = t864;
    *(uint8_t*)0x7fff001feda4 = t865;
    *(uint8_t*)0x7fff001feda3 = t866;
    *(uint8_t*)0x7fff001feda2 = t867;
    *(uint8_t*)0x7fff001feda1 = t868;
    *(uint64_t*)0x7fff001feda0 = v10097;

    // 0x1412ee824: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v9367;

    // 0x1412ee83b: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11025;

    // 0x1412ee87b: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t869;
    *(uint8_t*)0x7fff001fed7e = t870;
    *(uint8_t*)0x7fff001fed7d = t871;
    *(uint8_t*)0x7fff001fed7c = t872;
    *(uint8_t*)0x7fff001fed7b = t873;
    *(uint8_t*)0x7fff001fed7a = t874;
    *(uint8_t*)0x7fff001fed79 = t875;
    *(uint64_t*)0x7fff001fed78 = v11109;

    // 0x1412ee88b: mov qword ptr [rbp - 0x80], r10
    *(uint8_t*)0x7fff001fedb7 = t876;
    *(uint8_t*)0x7fff001fedb6 = t877;
    *(uint8_t*)0x7fff001fedb5 = t878;
    *(uint8_t*)0x7fff001fedb4 = t879;
    *(uint8_t*)0x7fff001fedb3 = t880;
    *(uint8_t*)0x7fff001fedb2 = t881;
    *(uint8_t*)0x7fff001fedb1 = t882;
    *(uint64_t*)0x7fff001fedb0 = v10757;

    // 0x1412ee8a2: mov qword ptr [rbp - 0x40], rdi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11168;

    // 0x1412ee8b6: cmp r12, rax
    *(bytes<0>*)<sym> = 0x45eba7759f60fb9a;

    // 0x1412ee8bc: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x41;
    *(uint8_t*)0x7fff001fedae = 0x4b;
    *(uint8_t*)0x7fff001fedad = 0x1d;
    *(uint8_t*)0x7fff001fedac = 0xb1;
    *(uint8_t*)0x7fff001fedab = 0x15;
    *(uint8_t*)0x7fff001fedaa = 0xc0;
    *(uint8_t*)0x7fff001feda9 = 0x7c;
    *(uint64_t*)0x7fff001feda8 = v9261;

    // 0x1412ee92e: mov dword ptr [rbp - 0x2c], r14d
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint32_t*)0x7fff001fee04 = 0x0;

    // 0x1412ee949: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v11364;

    // 0x1412ee960: cmp rdi, rcx
    *(bytes<0>*)<sym> = t883;

    // 0x1412ee966: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint32_t*)0x7fff001fee00 = t884;

    // 0x1412ee995: mov edi, eax
    *(bytes<0>*)<sym> = t884;

    // 0x1412ee9aa: cmp rbx, rcx
    *(bytes<0>*)<sym> = t885;

    // 0x1412ee9b1: mov dword ptr [rbp - 0x24], r9d
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = t886;
    *(uint32_t*)0x7fff001fee0c = t887;

    // 0x1412ee9ec: mov qword ptr [rcx + r14], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v11552;

    // 0x1412eea06: cmp r13, rax
    *(bytes<0>*)<sym> = t888;

    // 0x1412eea0c: mov r14d, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x1412eea0f: mov dword ptr [rbp - 0x28], ecx
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = t889;

    // 0x1412eea34: mov ecx, r9d
    *(bytes<0>*)<sym> = t887;

    // 0x1412eea37: and ecx, r14d
    *(bytes<0>*)<sym> = t890;

    // 0x1412eea7d: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v11668;

    // 0x1412eea88: mov qword ptr [rbp - 0x10], r11
    *(uint8_t*)0x7fff001fee27 = t891;
    *(uint8_t*)0x7fff001fee26 = t892;
    *(uint8_t*)0x7fff001fee25 = t893;
    *(uint8_t*)0x7fff001fee24 = t894;
    *(uint8_t*)0x7fff001fee23 = t895;
    *(uint8_t*)0x7fff001fee22 = t896;
    *(uint8_t*)0x7fff001fee21 = t897;
    *(uint64_t*)0x7fff001fee20 = v11775;

    // 0x1412eeb3f: mov qword ptr [r8], r11
    *(uint8_t*)0x7fff001fee47 = t891;
    *(uint8_t*)0x7fff001fee46 = t892;
    *(uint8_t*)0x7fff001fee45 = t893;
    *(uint8_t*)0x7fff001fee44 = t894;
    *(uint8_t*)0x7fff001fee43 = t895;
    *(uint8_t*)0x7fff001fee42 = t896;
    *(uint8_t*)0x7fff001fee41 = t897;
    *(uint64_t*)0x7fff001fee40 = v11775;

    // 0x1412eeb42: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v11931;

    // 0x1412eeb5c: mov qword ptr [r8 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t898;
    *(uint8_t*)0x7fff001fee76 = t899;
    *(uint8_t*)0x7fff001fee75 = t900;
    *(uint8_t*)0x7fff001fee74 = t901;
    *(uint8_t*)0x7fff001fee73 = t902;
    *(uint8_t*)0x7fff001fee72 = t903;
    *(uint8_t*)0x7fff001fee71 = t904;
    *(uint64_t*)0x7fff001fee70 = v12033;

    // 0x1412eeb78: mov qword ptr [r8 + 0x50], rdi
    *(uint8_t*)0x7fff001fee97 = t905;
    *(uint8_t*)0x7fff001fee96 = t906;
    *(uint8_t*)0x7fff001fee95 = t907;
    *(uint8_t*)0x7fff001fee94 = t908;
    *(uint8_t*)0x7fff001fee93 = t909;
    *(uint8_t*)0x7fff001fee92 = t910;
    *(uint8_t*)0x7fff001fee91 = t911;
    *(uint64_t*)0x7fff001fee90 = v12068;

    // 0x1412eebb7: mov qword ptr [r8 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint64_t*)0x7fff001fef28 = v12158;

    // 0x1412eec26: mov qword ptr [r8 + 0xf0], rdi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0xff;
    *(uint8_t*)0x7fff001fef34 = 0xff;
    *(uint8_t*)0x7fff001fef33 = 0xff;
    *(uint8_t*)0x7fff001fef32 = 0xff;
    *(uint8_t*)0x7fff001fef31 = 0xff;
    *(uint64_t*)0x7fff001fef30 = v12278;

    // 0x1412eec55: mov qword ptr [r8 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t912;
    *(uint8_t*)0x7fff001fef96 = t913;
    *(uint8_t*)0x7fff001fef95 = t914;
    *(uint8_t*)0x7fff001fef94 = t915;
    *(uint8_t*)0x7fff001fef93 = t916;
    *(uint8_t*)0x7fff001fef92 = t917;
    *(uint8_t*)0x7fff001fef91 = t918;
    *(uint64_t*)0x7fff001fef90 = v12343;

    // 0x1412eec92: mov qword ptr [r8 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v12417;

    // 0x1412eecc4: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v12477;

    // 0x1412eeccd: mov edi, dword ptr [rbp - 0x24]
    *(bytes<0>*)<sym> = t887;

    // 0x1412eecd2: mov ebx, dword ptr [rbp - 0x28]
    *(bytes<0>*)<sym> = t889;

    // 0x1412eecd5: and ebx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t919;

    // 0x1412eed11: mov edi, r10d
    *(bytes<0>*)<sym> = t920;

    // 0x1412eed17: add edi, r11d
    *(bytes<0>*)<sym> = t921;

    // 0x1412eed35: sub r9d, r15d
    *(bytes<0>*)<sym> = t922;

    // 0x1412eed3c: add r9d, r15d
    *(bytes<0>*)<sym> = t923;

    // 0x1412eed43: sub r10d, r9d
    *(bytes<0>*)<sym> = t924;

    // 0x1412eed8f: mov dword ptr [r11 + 0x198], r14d
    *(uint32_t*)0x7fff001fefd8 = 0x898f94fc;

    // 0x1412eedb4: sub esi, edx
    *(bytes<0>*)<sym> = t925;

    // 0x1412eedbf: mov dword ptr [r11 + 0x19c], esi
    *(uint32_t*)0x7fff001fefdc = 0xde92e5a5;

    // 0x1412eedd8: mov dword ptr [r11 + 0x1a0], r12d
    *(uint32_t*)0x7fff001fefe0 = 0x9d2750a2;

    // 0x1412eede8: mov dword ptr [r11 + 0x1a4], eax
    *(uint32_t*)0x7fff001fefe4 = 0x43a46fca;

    // 0x1412eedf2: mov dword ptr [r11 + 0x1a8], r10d
    *(uint8_t*)0x7fff001fefeb = t926;
    *(uint8_t*)0x7fff001fefea = t927;
    *(uint8_t*)0x7fff001fefe9 = t928;
    *(uint32_t*)0x7fff001fefe8 = v12634;

    // 0x1412eedfd: mov dword ptr [r11 + 0x1ac], r15d
    *(uint8_t*)0x7fff001fefef = t929;
    *(uint8_t*)0x7fff001fefee = t930;
    *(uint8_t*)0x7fff001fefed = t931;
    *(uint8_t*)0x7fff001fefec = t932;
    *(uint32_t*)0x7fff001fefec = t933;

    // 0x1404492a9: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x92;
    *(uint64_t*)0x7fff001fee38 = 0x1404492ae;

    // 0x1404492b6: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x92;
    *(uint64_t*)0x7fff001feff8 = 0x1404492ba;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t934;
    *(uint8_t*)0x7fff001feff6 = t935;
    *(uint8_t*)0x7fff001feff5 = t936;
    *(uint8_t*)0x7fff001feff4 = t937;
    *(uint8_t*)0x7fff001feff3 = t938;
    *(uint8_t*)0x7fff001feff2 = t939;
    *(uint8_t*)0x7fff001feff1 = t940;
    *(uint64_t*)0x7fff001feff0 = v13191;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t941;
    *(uint8_t*)0x7fff001fefee = t942;
    *(uint8_t*)0x7fff001fefed = t943;
    *(uint8_t*)0x7fff001fefec = t944;
    *(uint8_t*)0x7fff001fefeb = t945;
    *(uint8_t*)0x7fff001fefea = t946;
    *(uint8_t*)0x7fff001fefe9 = t947;
    *(uint64_t*)0x7fff001fefe8 = v13199;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t948;
    *(uint8_t*)0x7fff001fefe6 = t949;
    *(uint8_t*)0x7fff001fefe5 = t950;
    *(uint8_t*)0x7fff001fefe4 = t951;
    *(uint8_t*)0x7fff001fefe3 = t952;
    *(uint8_t*)0x7fff001fefe2 = t953;
    *(uint8_t*)0x7fff001fefe1 = t954;
    *(uint64_t*)0x7fff001fefe0 = v13231;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t955;
    *(uint8_t*)0x7fff001fefde = t956;
    *(uint8_t*)0x7fff001fefdd = t957;
    *(uint8_t*)0x7fff001fefdc = t958;
    *(uint8_t*)0x7fff001fefdb = t959;
    *(uint8_t*)0x7fff001fefda = t960;
    *(uint8_t*)0x7fff001fefd9 = t961;
    *(uint64_t*)0x7fff001fefd8 = v13229;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd25570: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
