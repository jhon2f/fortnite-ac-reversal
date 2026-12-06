# Devirtualized pseudocode — chain driver_14040d827

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040d827` |
| seed | `0x8592438573b77f6c` |
| insns_emulated | `4000` |
| expected_insns | `3033` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x142c0b987` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3513 |
| raw mem_writes | 4037 |
| stmts after lifting | 7550 |
| constant-only writes before fold | 4459 |
| constant-only writes after fold  | 4459 |
| byte-stores coalesced | 429 |
| stmts killed by DCE | 3644 |
| CSE duplicate RHS avoided | 130 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.18 |

## Final register state (meta.final_regs)

```
   rax = 0x1400ccdb2
   rcx = 0xc6c10dc93ef02306
   rdx = 0x0
   r12 = 0x0
   r13 = 0x7fff001ff000
   rsp = 0x7fff001fec38
   rip = 0x142c0b991
```

## CSE common sub-expressions

```
    t1 = zext<?>(v5220)
    t2 = zext<?>(v5243)
    t3 = zext<?>(v5248)
    t4 = zext<?>(v5256)
    t5 = zext<?>(v5264)
    t6 = zext<?>(v5285)
    t7 = zext<?>(v5288)
    t8 = zext<?>(v5298)
    t9 = zext<?>(v5377)
   t10 = zext<?>(v5385)
   t11 = zext<?>(v5393)
   t12 = zext<?>(v5401)
   t13 = zext<?>(v5418)
   t14 = zext<?>(v5421)
   t15 = zext<?>(v5586)
   t16 = zext<?>(v5596)
   t17 = zext<?>(v5604)
   t18 = zext<?>(v6488)
   t19 = zext<?>(v6524)
   t20 = zext<?>(v6532)
   t21 = zext<?>(v6542)
   t22 = zext<?>(v6545)
   t23 = concat(0x0, (((~(v6599) & ~(v6603)) == 1) ? 0x1 : 0x0))
   t24 = zext<?>(v6637)
   t25 = zext<?>(v6648)
   t26 = zext<?>(v6672)
   t27 = zext<?>(v6680)
   t28 = zext<?>(v6688)
   t29 = zext<?>(v6698)
   t30 = zext<?>(v6701)
   t31 = concat(0x0, (((~(v6734) & ~(v6738)) == 1) ? 0x1 : 0x0))
   t32 = zext<?>(v6742)
   t33 = concat(0x0, ((v6763 == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v6767)
   t35 = zext<?>(v6775)
   t36 = zext<?>(v6862)
   t37 = zext<?>(v6881)
   t38 = zext<?>(v6889)
   t39 = zext<?>(v6897)
   t40 = concat(extract<63:8>(v6702), 0x1)
   t41 = (v7176 - v7178)
   t42 = (v7180 + v7169)
   t43 = (v7196 + v7188)
   t44 = (v7212 - v7178)
   t45 = (v7219 - v7206)
   t46 = (v7235 + v7227)
   t47 = (v7206 + v7178)
   t48 = zext<?>(v7294)
   t49 = concat(extract<63:8>(v7295), 0x1)
   t50 = (v7818 * v7799)
   t51 = (v7848 + v7257)
   t52 = (v7964 * v7945)
   t53 = (v7994 + v7257)
   t54 = (v8155 * v8136)
   t55 = (v8185 + v7257)
   t56 = (v8878 ^ v8876)
   t57 = (v8880 * v8876)
   t58 = (v8891 >> 0x3c)
   t59 = (v8900 >> 0x20)
   t60 = (v8902 >> (zext<64>(extract<7:0>(v8893)) & 0x3f))
   t61 = (v8909 ^ v8887)
   t62 = (v8926 * v8876)
   t63 = (v8939 ^ v8937)
   t64 = (v8941 * v8937)
   t65 = (v8952 >> 0x3c)
   t66 = (v8961 >> 0x20)
   t67 = (v8963 >> (zext<64>(extract<7:0>(v8954)) & 0x3f))
   t68 = (v8970 ^ v8948)
   t69 = (v8977 * v8937)
   t70 = (v8933 ^ v8984)
   t71 = (v8997 ^ v8995)
   t72 = (v9001 * v8995)
   t73 = (v9012 >> 0x3c)
   t74 = (v9021 >> 0x20)
   t75 = (v9023 >> (zext<64>(extract<7:0>(v9014)) & 0x3f))
   t76 = (v9037 ^ v8988)
   t77 = (v9030 ^ v9008)
   t78 = (v9046 * v8995)
   t79 = (v9053 ^ v8984)
   t80 = (v9064 ^ v9057)
   t81 = (v9073 | v9039)
   t82 = concat(0x0, ((v9200 == 1) ? 0x1 : 0x0))
   t83 = (v9224 ^ v9222)
   t84 = (v9239 * v9222)
   t85 = (v9250 >> 0x3c)
   t86 = (v9259 >> 0x20)
   t87 = (v9261 >> (zext<64>(extract<7:0>(v9252)) & 0x3f))
   t88 = (v9268 ^ v9246)
   t89 = (v9275 * v9222)
   t90 = (v9282 ^ v8984)
   t91 = (v9293 ^ v9286)
   t92 = concat(0x0, ((v9300 == 1) ? 0x1 : 0x0))
   t93 = (v9341 ^ v9339)
   t94 = (v9343 * v9339)
   t95 = (v9354 >> 0x3c)
   t96 = (v9363 >> 0x20)
   t97 = (v9365 >> (zext<64>(extract<7:0>(v9356)) & 0x3f))
   t98 = (v9372 ^ v9350)
   t99 = (v9379 * v9339)
  t100 = (v9386 ^ v8984)
  t101 = (v9426 + v9390)
  t102 = (v9428 + v9418)
  t103 = (v9468 ^ v9464)
  t104 = (v9470 * v9464)
  t105 = (v9481 >> 0x3c)
  t106 = (v9490 >> 0x20)
  t107 = (v9492 >> (zext<64>(extract<7:0>(v9483)) & 0x3f))
  t108 = (v9499 ^ v9477)
  t109 = (v9516 * v9464)
  t110 = (v9529 ^ v9527)
  t111 = (v9531 * v9527)
  t112 = (v9542 >> 0x3c)
  t113 = (v9551 >> 0x20)
  t114 = (v9553 >> (zext<64>(extract<7:0>(v9544)) & 0x3f))
  t115 = (v9560 ^ v9538)
  t116 = (v9567 * v9527)
  t117 = (v9523 ^ v9574)
  t118 = (v9587 ^ v9585)
  t119 = (v9589 * v9585)
  t120 = (v9600 >> 0x3c)
  t121 = (v9609 >> 0x20)
  t122 = (v9611 >> (zext<64>(extract<7:0>(v9602)) & 0x3f))
  t123 = (v9625 ^ v9578)
  t124 = (v9618 ^ v9596)
  t125 = (v9634 * v9585)
  t126 = (v9641 ^ v9574)
  t127 = (v9652 ^ v9645)
  t128 = (v9654 | v9627)
  t129 = (v9670 ^ v9668)
  t130 = (v9672 * v9668)
  t131 = (v9683 >> 0x3c)
  t132 = (v9692 >> 0x20)
  t133 = (v9694 >> (zext<64>(extract<7:0>(v9685)) & 0x3f))
  t134 = (v9701 ^ v9679)
  t135 = (v9708 * v9668)
  t136 = (v9715 ^ v9574)
  t137 = (v9726 ^ v9719)
  t138 = (v9728 | v9661)
  t139 = concat(0x0, ((v9770 == 1) ? 0x1 : 0x0))
  t140 = (v9787 ^ v9785)
  t141 = (v9789 * v9785)
  t142 = (v9800 >> 0x3c)
  t143 = (v9809 >> 0x20)
  t144 = (v9811 >> (zext<64>(extract<7:0>(v9802)) & 0x3f))
  t145 = (v9818 ^ v9796)
  t146 = (v9825 * v9785)
  t147 = (v9832 ^ v9574)
  t148 = (v9123 + v9836)
  t149 = (v9894 + v9886)
  t150 = (v9990 - v9983)
  t151 = (v10000 + v9992)
  t152 = (v10110 + v10104)
  t153 = (v10192 - v10139)
  t154 = (v10212 + v10210)
  t155 = (v10232 + v10265)
  t156 = (v10288 - v10290)
  t157 = (v10318 | v9195)
  t158 = concat(extract<63:8>(v10320), ((v10325 == 0) ? 0x1 : 0x0))
  t159 = concat(extract<63:8>(v10320), (((v10325 == 0) ? 0x1 : 0x0) | 0x1))
  t160 = concat(extract<63:8>(v10320), ((((v10325 == 0) ? 0x1 : 0x0) | 0x1) & 0xef))
  t161 = zext<?>(v10344)
  t162 = (v10292 * v10347)
  t163 = (v10354 + v10290)
  t164 = (v10377 - v10379)
  t165 = (v10381 * v10347)
  t166 = (v10389 + v10379)
  t167 = (v10414 * v10421)
  t168 = (v10429 * v10421)
  t169 = (v10614 * v10621)
  t170 = (v10621 * v10631)
  t171 = (v10786 * v10793)
  t172 = (v10793 * v10803)
  t173 = (v10874 - v10876)
  t174 = (v10878 * v10347)
  t175 = (v10886 + v10876)
  t176 = (v10909 - v10911)
  t177 = (v10913 * v10347)
  t178 = (v10921 + v10911)
  t179 = zext<?>(v11223)
  t180 = zext<?>(v11286)
  t181 = zext<?>(v11294)
  t182 = (v11276 + v11305)
  t183 = (v11307 - v11295)
  t184 = (v11274 & v11325)
  t185 = (v11303 & v11325)
  t186 = (v11315 & v11325)
  t187 = concat(0x0, (((~(v11571) & ~(v11575)) == 1) ? 0x1 : 0x0))
  t188 = concat(0x0, (((~(v11588) & ~(v11592)) == 1) ? 0x1 : 0x0))
  t189 = (v11317 & v11325)
  t190 = zext<?>(v11647)
  t191 = zext<?>(v11849)
  t192 = zext<?>(v11871)
  t193 = (v11872 << 0x25)
  t194 = (v11880 | v11630)
  t195 = (v11894 * v11887)
  t196 = (v11896 + v4262)
  t197 = (v3452 + v4262)
  t198 = (v11940 + v11928)
  t199 = (v11702 - v11981)
  t200 = (v11993 + v11985)
  t201 = (v12138 + v9836)
  t202 = (v12194 + v12186)
  t203 = (v12265 + v9390)
  t204 = (v13474 - v13481)
  t205 = (v13491 + v13483)
  t206 = (v14411 ^ v14407)
  t207 = (v14413 * v14407)
  t208 = (v14424 >> 0x3c)
  t209 = (v14433 >> 0x20)
  t210 = (v14435 >> (zext<64>(extract<7:0>(v14426)) & 0x3f))
  t211 = (v14442 ^ v14420)
  t212 = (v14468 * v14407)
  t213 = (v14481 ^ v14479)
  t214 = (v14483 * v14479)
  t215 = (v14494 >> 0x3c)
  t216 = (v14503 >> 0x20)
  t217 = (v14505 >> (zext<64>(extract<7:0>(v14496)) & 0x3f))
  t218 = (v14512 ^ v14490)
  t219 = (v14528 ^ v14526)
  t220 = (v14530 * v14526)
  t221 = (v14541 >> 0x3c)
  t222 = (v14550 >> 0x20)
  t223 = (v14552 >> (zext<64>(extract<7:0>(v14543)) & 0x3f))
  t224 = (v14519 * v14479)
  t225 = (v14559 ^ v14537)
  t226 = (v14570 * v14526)
  t227 = (v14583 ^ v14581)
  t228 = (v14585 * v14581)
  t229 = (v14596 >> 0x3c)
  t230 = (v14605 >> 0x20)
  t231 = (v14607 >> (zext<64>(extract<7:0>(v14598)) & 0x3f))
  t232 = (v14614 ^ v14592)
  t233 = (v14621 * v14581)
  t234 = (v14566 ^ v14475)
  t235 = (v14577 ^ v14475)
  t236 = (v14628 ^ v14475)
  t237 = concat(0x0, ((v14686 == 0) ? 0x1 : 0x0))
  t238 = concat(0x0, ((v14686 == 1) ? 0x1 : 0x0))
  t239 = (v14703 ^ v14650)
  t240 = concat(0x0, ((v14717 == 0) ? 0x1 : 0x0))
  t241 = (v14732 ^ v14643)
  t242 = concat(0x0, ((v14746 == 0) ? 0x1 : 0x0))
  t243 = (v14741 | v14712)
  t244 = concat(0x0, ((v14773 == 1) ? 0x1 : 0x0))
  t245 = zext<?>(v14777)
  t246 = (v15545 * v15547)
  t247 = (v15564 * v15549)
  t248 = (v15570 - v15543)
  t249 = (v15580 + v15572)
  t250 = (v15566 - v15592)
  t251 = (v15572 - v15592)
  t252 = (v15649 + v15412)
  t253 = (v15779 ^ v15777)
  t254 = (v15781 * v15777)
  t255 = (v15792 >> 0x3c)
  t256 = (v15801 >> 0x20)
  t257 = (v15803 >> (zext<64>(extract<7:0>(v15794)) & 0x3f))
  t258 = (v15810 ^ v15788)
  t259 = (v15824 * v15777)
  t260 = (v15831 ^ v14475)
  t261 = (v15911 + v15835)
  t262 = (v15913 * v15547)
  t263 = (v15925 - v15921)
  t264 = (v15935 + v15921)
  t265 = (v15904 - v15939)
  t266 = (v15955 + v15947)
  t267 = -(v16046)
  t268 = (v16056 - v15969)
  t269 = (v16093 + v16072)
  t270 = (v16169 + v16121)
  t271 = (v16497 - v16490)
  t272 = (v16499 + v16507)
  t273 = (v16517 * v14778)
  t274 = (v16490 + v16519)
  t275 = (v16507 - v16523)
  t276 = (v16531 + v16539)
  t277 = (v16519 + v16543)
  t278 = (v16509 - v16547)
  t279 = (v16531 - v16543)
  t280 = (v16577 + v16585)
  t281 = (v16697 + v16693)
  t282 = (v15969 + v12499)
  t283 = (v16543 + v16523)
  t284 = (v16795 + v16787)
  t285 = (v16830 + v16741)
  t286 = (v16832 + 0x599bf)
  t287 = (v16877 | v14748)
  t288 = (v16886 | v16879)
  t289 = (v16888 | v16895)
  t290 = (v16913 * v16915)
  t291 = (v16923 * v16915)
  t292 = (v16936 * v16934)
  t293 = (v16938 + v16917)
  t294 = (v16930 * v16911)
  t295 = (v16965 * v16915)
  t296 = (v16971 + v16967)
  t297 = (v16987 + v16979)
  t298 = (v16997 * v16934)
  t299 = (v16989 + v16950)
  t300 = (v16999 + v16950)
  t301 = (v17071 - v17064)
  t302 = (v17081 + v17073)
  t303 = (v17147 + v17155)
  t304 = (v17157 + v17176)
  t305 = (v17178 * v17180)
  t306 = (v17203 * v17180)
  t307 = (v17228 * v17226)
  t308 = (v17245 * v17226)
  t309 = (v17253 | v16895)
  t310 = (v17409 + v17247)
  t311 = (v17247 - v17419)
  t312 = (v17444 + v17436)
  t313 = (v17477 + v17469)
  t314 = (v17506 + v17498)
  t315 = (v17533 + v17477)
  t316 = (v17667 * v17083)
  t317 = (v17680 + v17674)
  t318 = (v17718 - v17711)
  t319 = (v17728 + v17720)
  t320 = (v17749 + v17782)
  t321 = (v17807 >> 0x2)
  t322 = zext<?>(v17833)
  t323 = (v17879 ^ v17834)
  t324 = (v17888 * v17881)
  t325 = (v17894 * v17155)
  t326 = (v17900 - v17182)
  t327 = (v17910 - v12551)
  t328 = (v17912 - v17127)
  t329 = (v17896 + v17920)
  t330 = (v17920 - v17949)
  t331 = (v17953 + v17890)
  t332 = (v18060 - v17211)
  t333 = (v17805 >> 0x8)
  t334 = (v18102 * v18085)
  t335 = (v18104 + v18062)
  t336 = (v18085 + v18062)
  t337 = (v18108 - v18132)
  t338 = (v18116 - v18132)
  t339 = (v18124 - v18132)
  t340 = (v17902 + v17157)
  t341 = (v18239 + v17182)
  t342 = (v18229 - v17949)
  t343 = (v18247 + v17949)
  t344 = (v18293 + v18291)
  t345 = (v18328 - v17973)
  t346 = (v18338 + v18330)
  t347 = (v18356 + v18350)
  t348 = (v18383 + v13891)
  t349 = (v18385 + v18132)
  t350 = (v18454 * v18450)
  t351 = (v18460 * v18450)
  t352 = (v18456 + v18448)
  t353 = (v18474 - v18448)
  t354 = (v18476 + v18440)
  t355 = (v18537 - v18539)
  t356 = (v18549 + v18541)
  t357 = (v18561 + v18571)
  t358 = (v18596 ^ v17834)
  t359 = (v18611 * v18604)
  t360 = (v18625 * v18621)
  t361 = (v18627 + v18619)
  t362 = (v18613 - v18619)
  t363 = (v18647 * v18621)
  t364 = (v18639 + v18649)
  t365 = (v18704 - v18706)
  t366 = (v18716 + v18708)
  t367 = (v18728 + v18736)
  t368 = (v18759 - v18761)
  t369 = (v18771 + v18763)
  t370 = (v18787 + v18781)
  t371 = (v18814 * v15549)
  t372 = (v18816 + v12765)
  t373 = (v18820 + v15592)
  t374 = (v18912 + v15835)
  t375 = (v18933 + v12661)
  t376 = (v18935 + v17419)
  t377 = (v18985 + v18983)
  t378 = (v18987 + v16834)
  t379 = (v19217 * v19215)
  t380 = (v19223 >> 0x20)
  t381 = (v19232 >> 0x3c)
  t382 = (v19225 >> (zext<64>(extract<7:0>(v19234)) & 0x3f))
  t383 = (v19241 ^ v19219)
  t384 = (v19248 * v19215)
  t385 = (v19255 ^ v19213)
  t386 = (v19266 * v19259)
  t387 = -(v19268)
  t388 = (v20082 - v20067)
  t389 = (v20094 + v20084)
  t390 = (v20513 - v20067)
  t391 = (v20094 + v20515)
  t392 = (v20523 - v20470)
  t393 = (v20075 + v20067)
  t394 = (v20539 + v20470)
  t395 = (v20766 + v20084)
  t396 = (v20766 + v20515)
  t397 = (v20780 - v20776)
  t398 = (v20757 + v20067)
  t399 = (v20796 + v20776)
  t400 = (v20850 + v20084)
  t401 = (v20850 + v20515)
  t402 = (v20866 - v20860)
  t403 = (v20841 + v20067)
  t404 = (v20882 + v20860)
  t405 = (v20925 + v20084)
  t406 = (v20925 + v20515)
  t407 = (v20939 - v20935)
  t408 = (v20916 + v20067)
  t409 = (v20955 + v20935)
  t410 = (v20084 + v21026)
  t411 = (v21026 + v20515)
  t412 = (v20515 - v21011)
  t413 = (v21011 + v20067)
  t414 = (v21042 - v21083)
  t415 = (v21017 + v20067)
  t416 = (v21095 + v21083)
  t417 = zext<?>(v22495)
  t418 = zext<?>(v22518)
  t419 = zext<?>(v22523)
  t420 = zext<?>(v22531)
  t421 = zext<?>(v22539)
  t422 = zext<?>(v22560)
  t423 = zext<?>(v22563)
  t424 = zext<?>(v22573)
  t425 = zext<?>(v22652)
  t426 = zext<?>(v22660)
  t427 = zext<?>(v22668)
  t428 = zext<?>(v22676)
  t429 = zext<?>(v22693)
  t430 = zext<?>(v22696)
  t431 = zext<?>(v22861)
  t432 = zext<?>(v22871)
  t433 = zext<?>(v22879)
  t434 = zext<?>(v23763)
  t435 = zext<?>(v23799)
  t436 = zext<?>(v23807)
  t437 = zext<?>(v23817)
  t438 = zext<?>(v23820)
  t439 = concat(0x0, (((~(v23874) & ~(v23878)) == 1) ? 0x1 : 0x0))
  t440 = zext<?>(v23912)
  t441 = zext<?>(v23923)
  t442 = zext<?>(v23947)
  t443 = zext<?>(v23955)
  t444 = zext<?>(v23963)
  t445 = zext<?>(v23973)
  t446 = zext<?>(v23976)
  t447 = concat(0x0, (((~(v24009) & ~(v24013)) == 1) ? 0x1 : 0x0))
  t448 = zext<?>(v24017)
  t449 = concat(0x0, ((v24038 == 1) ? 0x1 : 0x0))
  t450 = zext<?>(v24042)
  t451 = zext<?>(v24050)
  t452 = zext<?>(v24137)
  t453 = zext<?>(v24156)
  t454 = zext<?>(v24164)
  t455 = zext<?>(v24172)
  t456 = concat(extract<63:8>(v23977), 0x1)
  t457 = (v24451 - v24453)
  t458 = (v24455 + v24444)
  t459 = (v24471 + v24463)
  t460 = extract<63:56>(v2048)
  t461 = extract<55:48>(v2048)
  t462 = extract<47:40>(v2048)
  t463 = extract<39:32>(v2048)
  t464 = extract<31:24>(v2048)
  t465 = extract<23:16>(v2048)
  t466 = extract<15:8>(v2048)
  t467 = extract<63:56>(v2050)
  t468 = extract<55:48>(v2050)
  t469 = extract<47:40>(v2050)
  t470 = extract<39:32>(v2050)
  t471 = extract<31:24>(v2050)
  t472 = extract<23:16>(v2050)
  t473 = extract<15:8>(v2050)
  t474 = extract<63:56>(v2054)
  t475 = extract<55:48>(v2054)
  t476 = extract<47:40>(v2054)
  t477 = extract<39:32>(v2054)
  t478 = extract<31:24>(v2054)
  t479 = extract<23:16>(v2054)
  t480 = extract<15:8>(v2054)
  t481 = extract<63:56>(v2058)
  t482 = extract<55:48>(v2058)
  t483 = extract<47:40>(v2058)
  t484 = extract<39:32>(v2058)
  t485 = extract<31:24>(v2058)
  t486 = extract<23:16>(v2058)
  t487 = extract<15:8>(v2058)
  t488 = extract<63:56>(v2056)
  t489 = extract<55:48>(v2056)
  t490 = extract<47:40>(v2056)
  t491 = extract<39:32>(v2056)
  t492 = extract<31:24>(v2056)
  t493 = extract<23:16>(v2056)
  t494 = extract<15:8>(v2056)
  t495 = extract<63:56>(v2051)
  t496 = extract<55:48>(v2051)
  t497 = extract<47:40>(v2051)
  t498 = extract<39:32>(v2051)
  t499 = extract<31:24>(v2051)
  t500 = extract<23:16>(v2051)
  t501 = extract<15:8>(v2051)
  t502 = extract<63:56>(v2053)
  t503 = extract<55:48>(v2053)
  t504 = extract<47:40>(v2053)
  t505 = extract<39:32>(v2053)
  t506 = extract<31:24>(v2053)
  t507 = extract<23:16>(v2053)
  t508 = extract<15:8>(v2053)
  t509 = extract<63:56>(v2055)
  t510 = extract<55:48>(v2055)
  t511 = extract<47:40>(v2055)
  t512 = extract<39:32>(v2055)
  t513 = extract<31:24>(v2055)
  t514 = extract<23:16>(v2055)
  t515 = extract<15:8>(v2055)
  t516 = extract<63:56>(v2057)
  t517 = extract<55:48>(v2057)
  t518 = extract<47:40>(v2057)
  t519 = extract<39:32>(v2057)
  t520 = extract<31:24>(v2057)
  t521 = extract<23:16>(v2057)
  t522 = extract<15:8>(v2057)
  t523 = extract<63:56>(v2403)
  t524 = extract<55:48>(v2403)
  t525 = extract<47:40>(v2403)
  t526 = extract<39:32>(v2403)
  t527 = extract<31:24>(v2403)
  t528 = extract<23:16>(v2403)
  t529 = extract<15:8>(v2403)
  t530 = extract<63:56>(v2059)
  t531 = extract<55:48>(v2059)
  t532 = extract<47:40>(v2059)
  t533 = extract<39:32>(v2059)
  t534 = extract<31:24>(v2059)
  t535 = extract<23:16>(v2059)
  t536 = extract<15:8>(v2059)
  t537 = extract<63:56>(v2049)
  t538 = extract<55:48>(v2049)
  t539 = extract<47:40>(v2049)
  t540 = extract<39:32>(v2049)
  t541 = extract<31:24>(v2049)
  t542 = extract<23:16>(v2049)
  t543 = extract<15:8>(v2049)
  t544 = extract<63:56>(v3307)
  t545 = extract<55:48>(v3307)
  t546 = extract<47:40>(v3307)
  t547 = extract<39:32>(v3307)
  t548 = extract<31:24>(v3307)
  t549 = extract<23:16>(v3307)
  t550 = extract<15:8>(v3307)
  t551 = extract<63:56>(v3320)
  t552 = extract<55:48>(v3320)
  t553 = extract<47:40>(v3320)
  t554 = extract<39:32>(v3320)
  t555 = extract<31:24>(v3320)
  t556 = extract<23:16>(v3320)
  t557 = extract<15:8>(v3320)
  t558 = extract<63:56>(v3333)
  t559 = extract<55:48>(v3333)
  t560 = extract<47:40>(v3333)
  t561 = extract<39:32>(v3333)
  t562 = extract<31:24>(v3333)
  t563 = extract<23:16>(v3333)
  t564 = extract<15:8>(v3333)
  t565 = extract<63:56>(v3346)
  t566 = extract<55:48>(v3346)
  t567 = extract<47:40>(v3346)
  t568 = extract<39:32>(v3346)
  t569 = extract<31:24>(v3346)
  t570 = extract<23:16>(v3346)
  t571 = extract<15:8>(v3346)
  t572 = extract<63:56>(v3374)
  t573 = extract<55:48>(v3374)
  t574 = extract<47:40>(v3374)
  t575 = extract<39:32>(v3374)
  t576 = extract<31:24>(v3374)
  t577 = extract<23:16>(v3374)
  t578 = extract<15:8>(v3374)
  t579 = extract<63:56>(v3387)
  t580 = extract<55:48>(v3387)
  t581 = extract<47:40>(v3387)
  t582 = extract<39:32>(v3387)
  t583 = extract<31:24>(v3387)
  t584 = extract<23:16>(v3387)
  t585 = extract<15:8>(v3387)
  t586 = extract<63:56>(v3400)
  t587 = extract<55:48>(v3400)
  t588 = extract<47:40>(v3400)
  t589 = extract<39:32>(v3400)
  t590 = extract<31:24>(v3400)
  t591 = extract<23:16>(v3400)
  t592 = extract<15:8>(v3400)
  t593 = extract<63:56>(v3413)
  t594 = extract<55:48>(v3413)
  t595 = extract<47:40>(v3413)
  t596 = extract<39:32>(v3413)
  t597 = extract<31:24>(v3413)
  t598 = extract<23:16>(v3413)
  t599 = extract<15:8>(v3413)
  t600 = extract<63:56>(v3426)
  t601 = extract<55:48>(v3426)
  t602 = extract<47:40>(v3426)
  t603 = extract<39:32>(v3426)
  t604 = extract<31:24>(v3426)
  t605 = extract<23:16>(v3426)
  t606 = extract<15:8>(v3426)
  t607 = extract<63:56>(v3439)
  t608 = extract<55:48>(v3439)
  t609 = extract<47:40>(v3439)
  t610 = extract<39:32>(v3439)
  t611 = extract<31:24>(v3439)
  t612 = extract<23:16>(v3439)
  t613 = extract<15:8>(v3439)
  t614 = extract<63:56>(v3452)
  t615 = extract<55:48>(v3452)
  t616 = extract<47:40>(v3452)
  t617 = extract<39:32>(v3452)
  t618 = extract<31:24>(v3452)
  t619 = extract<23:16>(v3452)
  t620 = extract<15:8>(v3452)
  t621 = extract<63:56>((v3452 + v4262))
  t622 = extract<55:48>((v3452 + v4262))
  t623 = extract<47:40>((v3452 + v4262))
  t624 = extract<39:32>((v3452 + v4262))
  t625 = extract<31:24>((v3452 + v4262))
  t626 = extract<23:16>((v3452 + v4262))
  t627 = extract<15:8>((v3452 + v4262))
  t628 = extract<31:0>(v5211)
  t629 = (v5243 & 0x7ff)
  t630 = (v5220 & 0x7ff)
  t631 = (v5285 >> 0xb)
  t632 = (v5288 & 0x7ff)
  t633 = (v5288 << 0xb)
  t634 = (v5377 | v5264)
  t635 = (v5418 >> 0x16)
  t636 = (v5421 << 0x16)
  t637 = (v5385 & 0x3fffff)
  t638 = (v5596 | v5586)
  t639 = extract<31:24>(v5604)
  t640 = extract<23:16>(v5604)
  t641 = extract<15:8>(v5604)
  t642 = extract<31:0>(v6479)
  t643 = (v6488 & 0x7ff)
  t644 = extract<31:0>(v6491)
  t645 = (v6542 >> 0xb)
  t646 = -(extract<15:0>(v6524))
  t647 = (v6545 + extract<31:0>(v6605))
  t648 = (v6637 & 0x7ff)
  t649 = (0x7ff & v6637)
  t650 = (v6637 << 0xb)
  t651 = (v6680 | v6532)
  t652 = extract<31:0>(v6696)
  t653 = (v6698 >> 0x16)
  t654 = -(extract<15:0>(v6648))
  t655 = (v6742 & 0x7ff)
  t656 = (extract<31:0>(v6765) & extract<31:0>(v6605))
  t657 = (v6767 | extract<31:0>(v6740))
  t658 = (v6701 + v6775)
  t659 = (v6688 & 0x3fffff)
  t660 = (v6862 << 0x16)
  t661 = (v6881 | v6889)
  t662 = extract<31:24>(v6897)
  t663 = extract<23:16>(v6897)
  t664 = extract<15:8>(v6897)
  t665 = extract<31:0>(v7004)
  t666 = extract<63:56>(v7257)
  t667 = extract<55:48>(v7257)
  t668 = extract<47:40>(v7257)
  t669 = extract<39:32>(v7257)
  t670 = extract<31:24>(v7257)
  t671 = extract<23:16>(v7257)
  t672 = extract<15:8>(v7257)
  t673 = extract<63:56>(v7716)
  t674 = extract<55:48>(v7716)
  t675 = extract<47:40>(v7716)
  t676 = extract<39:32>(v7716)
  t677 = extract<31:24>(v7716)
  t678 = extract<23:16>(v7716)
  t679 = extract<15:8>(v7716)
  t680 = extract<63:56>(v7858)
  t681 = extract<55:48>(v7858)
  t682 = extract<47:40>(v7858)
  t683 = extract<39:32>(v7858)
  t684 = extract<31:24>(v7858)
  t685 = extract<23:16>(v7858)
  t686 = extract<15:8>(v7858)
  t687 = extract<63:56>(v7879)
  t688 = extract<55:48>(v7879)
  t689 = extract<47:40>(v7879)
  t690 = extract<39:32>(v7879)
  t691 = extract<31:24>(v7879)
  t692 = extract<23:16>(v7879)
  t693 = extract<15:8>(v7879)
  t694 = extract<63:56>(v8004)
  t695 = extract<55:48>(v8004)
  t696 = extract<47:40>(v8004)
  t697 = extract<39:32>(v8004)
  t698 = extract<31:24>(v8004)
  t699 = extract<23:16>(v8004)
  t700 = extract<15:8>(v8004)
  t701 = extract<63:56>(v8074)
  t702 = extract<55:48>(v8074)
  t703 = extract<47:40>(v8074)
  t704 = extract<39:32>(v8074)
  t705 = extract<31:24>(v8074)
  t706 = extract<23:16>(v8074)
  t707 = extract<15:8>(v8074)
  t708 = extract<63:56>(v8195)
  t709 = extract<55:48>(v8195)
  t710 = extract<47:40>(v8195)
  t711 = extract<39:32>(v8195)
  t712 = extract<31:24>(v8195)
  t713 = extract<23:16>(v8195)
  t714 = extract<15:8>(v8195)
  t715 = extract<63:56>(v9195)
  t716 = extract<55:48>(v9195)
  t717 = extract<47:40>(v9195)
  t718 = extract<39:32>(v9195)
  t719 = extract<31:24>(v9195)
  t720 = extract<23:16>(v9195)
  t721 = extract<15:8>(v9195)
  t722 = extract<63:56>(v8999)
  t723 = extract<55:48>(v8999)
  t724 = extract<47:40>(v8999)
  t725 = extract<39:32>(v8999)
  t726 = extract<31:24>(v8999)
  t727 = extract<23:16>(v8999)
  t728 = extract<15:8>(v8999)
  t729 = extract<63:56>(v9295)
  t730 = extract<55:48>(v9295)
  t731 = extract<47:40>(v9295)
  t732 = extract<39:32>(v9295)
  t733 = extract<31:24>(v9295)
  t734 = extract<23:16>(v9295)
  t735 = extract<15:8>(v9295)
  t736 = extract<63:56>(v9390)
  t737 = extract<55:48>(v9390)
  t738 = extract<47:40>(v9390)
  t739 = extract<39:32>(v9390)
  t740 = extract<31:24>(v9390)
  t741 = extract<23:16>(v9390)
  t742 = extract<15:8>(v9390)
  t743 = extract<63:56>(v9836)
  t744 = extract<55:48>(v9836)
  t745 = extract<47:40>(v9836)
  t746 = extract<39:32>(v9836)
  t747 = extract<31:24>(v9836)
  t748 = extract<23:16>(v9836)
  t749 = extract<15:8>(v9836)
  t750 = extract<63:56>(v10118)
  t751 = extract<55:48>(v10118)
  t752 = extract<47:40>(v10118)
  t753 = extract<39:32>(v10118)
  t754 = extract<31:24>(v10118)
  t755 = extract<23:16>(v10118)
  t756 = extract<15:8>(v10118)
  t757 = extract<63:56>(v10269)
  t758 = extract<55:48>(v10269)
  t759 = extract<47:40>(v10269)
  t760 = extract<39:32>(v10269)
  t761 = extract<31:24>(v10269)
  t762 = extract<23:16>(v10269)
  t763 = extract<15:8>(v10269)
  t764 = ((((v10325 == 0) ? 0x1 : 0x0) | 0x1) & 0xef)
  t765 = zext<?>(v10343)
  t766 = extract<63:56>(v10358)
  t767 = extract<55:48>(v10358)
  t768 = extract<47:40>(v10358)
  t769 = extract<39:32>(v10358)
  t770 = extract<31:24>(v10358)
  t771 = extract<23:16>(v10358)
  t772 = extract<15:8>(v10358)
  t773 = extract<63:56>(v10393)
  t774 = extract<55:48>(v10393)
  t775 = extract<47:40>(v10393)
  t776 = extract<39:32>(v10393)
  t777 = extract<31:24>(v10393)
  t778 = extract<23:16>(v10393)
  t779 = extract<15:8>(v10393)
  t780 = extract<63:56>(v10494)
  t781 = extract<55:48>(v10494)
  t782 = extract<47:40>(v10494)
  t783 = extract<39:32>(v10494)
  t784 = extract<31:24>(v10494)
  t785 = extract<23:16>(v10494)
  t786 = extract<15:8>(v10494)
  t787 = extract<63:56>(v10705)
  t788 = extract<55:48>(v10705)
  t789 = extract<47:40>(v10705)
  t790 = extract<39:32>(v10705)
  t791 = extract<31:24>(v10705)
  t792 = extract<23:16>(v10705)
  t793 = extract<15:8>(v10705)
  t794 = extract<63:56>(v10765)
  t795 = extract<55:48>(v10765)
  t796 = extract<47:40>(v10765)
  t797 = extract<39:32>(v10765)
  t798 = extract<31:24>(v10765)
  t799 = extract<23:16>(v10765)
  t800 = extract<15:8>(v10765)
  t801 = extract<63:56>(v10855)
  t802 = extract<55:48>(v10855)
  t803 = extract<47:40>(v10855)
  t804 = extract<39:32>(v10855)
  t805 = extract<31:24>(v10855)
  t806 = extract<23:16>(v10855)
  t807 = extract<15:8>(v10855)
  t808 = extract<63:56>(v10890)
  t809 = extract<55:48>(v10890)
  t810 = extract<47:40>(v10890)
  t811 = extract<39:32>(v10890)
  t812 = extract<31:24>(v10890)
  t813 = extract<23:16>(v10890)
  t814 = extract<15:8>(v10890)
  t815 = extract<63:56>(v10925)
  t816 = extract<55:48>(v10925)
  t817 = extract<47:40>(v10925)
  t818 = extract<39:32>(v10925)
  t819 = extract<31:24>(v10925)
  t820 = extract<23:16>(v10925)
  t821 = extract<15:8>(v10925)
  t822 = extract<31:0>(v11221)
  t823 = extract<63:56>(v11224)
  t824 = extract<55:48>(v11224)
  t825 = extract<47:40>(v11224)
  t826 = extract<39:32>(v11224)
  t827 = extract<31:24>(v11221)
  t828 = extract<23:16>(v11221)
  t829 = extract<15:8>(v11221)
  t830 = (v11223 & 0x43f1dfd1)
  t831 = (v11286 + v11286)
  t832 = extract<63:56>(v11438)
  t833 = extract<55:48>(v11438)
  t834 = extract<47:40>(v11438)
  t835 = extract<39:32>(v11438)
  t836 = extract<31:24>(v11438)
  t837 = extract<23:16>(v11438)
  t838 = extract<15:8>(v11438)
  t839 = (v11224 - v11410)
  t840 = (v11431 - v11410)
  t841 = (v11637 - v11630)
  t842 = (extract<31:0>(v11594) + zext<?>(v11641))
  t843 = (v11637 - v11688)
  t844 = extract<63:56>(v11719)
  t845 = extract<55:48>(v11719)
  t846 = extract<47:40>(v11719)
  t847 = extract<39:32>(v11719)
  t848 = extract<31:24>(v11719)
  t849 = extract<23:16>(v11719)
  t850 = extract<15:8>(v11719)
  t851 = extract<63:56>(v11732)
  t852 = extract<55:48>(v11732)
  t853 = extract<47:40>(v11732)
  t854 = extract<39:32>(v11732)
  t855 = extract<31:24>(v11732)
  t856 = extract<23:16>(v11732)
  t857 = extract<15:8>(v11732)
  t858 = extract<63:56>(v11745)
  t859 = extract<55:48>(v11745)
  t860 = extract<47:40>(v11745)
  t861 = extract<39:32>(v11745)
  t862 = extract<31:24>(v11745)
  t863 = extract<23:16>(v11745)
  t864 = extract<15:8>(v11745)
  t865 = extract<63:56>(v11758)
  t866 = extract<55:48>(v11758)
  t867 = extract<47:40>(v11758)
  t868 = extract<39:32>(v11758)
  t869 = extract<31:24>(v11758)
  t870 = extract<23:16>(v11758)
  t871 = extract<15:8>(v11758)
  t872 = extract<63:56>(v11771)
  t873 = extract<55:48>(v11771)
  t874 = extract<47:40>(v11771)
  t875 = extract<39:32>(v11771)
  t876 = extract<31:24>(v11771)
  t877 = extract<23:16>(v11771)
  t878 = extract<15:8>(v11771)
  t879 = extract<63:56>(v11797)
  t880 = extract<55:48>(v11797)
  t881 = extract<47:40>(v11797)
  t882 = extract<39:32>(v11797)
  t883 = extract<31:24>(v11797)
  t884 = extract<23:16>(v11797)
  t885 = extract<15:8>(v11797)
  t886 = extract<63:56>(v11810)
  t887 = extract<55:48>(v11810)
  t888 = extract<47:40>(v11810)
  t889 = extract<39:32>(v11810)
  t890 = extract<31:24>(v11810)
  t891 = extract<23:16>(v11810)
  t892 = extract<15:8>(v11810)
  t893 = extract<63:56>(v11823)
  t894 = extract<55:48>(v11823)
  t895 = extract<47:40>(v11823)
  t896 = extract<39:32>(v11823)
  t897 = extract<31:24>(v11823)
  t898 = extract<23:16>(v11823)
  t899 = extract<15:8>(v11823)
  t900 = extract<63:56>(v11836)
  t901 = extract<55:48>(v11836)
  t902 = extract<47:40>(v11836)
  t903 = extract<39:32>(v11836)
  t904 = extract<31:24>(v11836)
  t905 = extract<23:16>(v11836)
  t906 = extract<15:8>(v11836)
  t907 = (extract<31:0>(v11577) + zext<?>(v11692))
  t908 = extract<63:56>(v11858)
  t909 = extract<55:48>(v11858)
  t910 = extract<47:40>(v11858)
  t911 = extract<39:32>(v11858)
  t912 = extract<31:24>(v11858)
  t913 = extract<23:16>(v11858)
  t914 = extract<15:8>(v11858)
  t915 = (v11849 - v11647)
  t916 = extract<63:56>(v11948)
  t917 = extract<55:48>(v11948)
  t918 = extract<47:40>(v11948)
  t919 = extract<39:32>(v11948)
  t920 = extract<31:24>(v11948)
  t921 = extract<23:16>(v11948)
  t922 = extract<15:8>(v11948)
  t923 = extract<63:56>(v12472)
  t924 = extract<55:48>(v12472)
  t925 = extract<47:40>(v12472)
  t926 = extract<39:32>(v12472)
  t927 = extract<31:24>(v12472)
  t928 = extract<23:16>(v12472)
  t929 = extract<15:8>(v12472)
  t930 = extract<63:56>(v12512)
  t931 = extract<55:48>(v12512)
  t932 = extract<47:40>(v12512)
  t933 = extract<39:32>(v12512)
  t934 = extract<31:24>(v12512)
  t935 = extract<23:16>(v12512)
  t936 = extract<15:8>(v12512)
  t937 = extract<63:56>(v12525)
  t938 = extract<55:48>(v12525)
  t939 = extract<47:40>(v12525)
  t940 = extract<39:32>(v12525)
  t941 = extract<31:24>(v12525)
  t942 = extract<23:16>(v12525)
  t943 = extract<15:8>(v12525)
  t944 = extract<63:56>(v12538)
  t945 = extract<55:48>(v12538)
  t946 = extract<47:40>(v12538)
  t947 = extract<39:32>(v12538)
  t948 = extract<31:24>(v12538)
  t949 = extract<23:16>(v12538)
  t950 = extract<15:8>(v12538)
  t951 = extract<63:56>(v12615)
  t952 = extract<55:48>(v12615)
  t953 = extract<47:40>(v12615)
  t954 = extract<39:32>(v12615)
  t955 = extract<31:24>(v12615)
  t956 = extract<23:16>(v12615)
  t957 = extract<15:8>(v12615)
  t958 = extract<63:56>(v12648)
  t959 = extract<55:48>(v12648)
  t960 = extract<47:40>(v12648)
  t961 = extract<39:32>(v12648)
  t962 = extract<31:24>(v12648)
  t963 = extract<23:16>(v12648)
  t964 = extract<15:8>(v12648)
  t965 = extract<63:56>(v12674)
  t966 = extract<55:48>(v12674)
  t967 = extract<47:40>(v12674)
  t968 = extract<39:32>(v12674)
  t969 = extract<31:24>(v12674)
  t970 = extract<23:16>(v12674)
  t971 = extract<15:8>(v12674)
  t972 = extract<63:56>(v12700)
  t973 = extract<55:48>(v12700)
  t974 = extract<47:40>(v12700)
  t975 = extract<39:32>(v12700)
  t976 = extract<31:24>(v12700)
  t977 = extract<23:16>(v12700)
  t978 = extract<15:8>(v12700)
  t979 = extract<63:56>(v12713)
  t980 = extract<55:48>(v12713)
  t981 = extract<47:40>(v12713)
  t982 = extract<39:32>(v12713)
  t983 = extract<31:24>(v12713)
  t984 = extract<23:16>(v12713)
  t985 = extract<15:8>(v12713)
  t986 = extract<63:56>(v12726)
  t987 = extract<55:48>(v12726)
  t988 = extract<47:40>(v12726)
  t989 = extract<39:32>(v12726)
  t990 = extract<31:24>(v12726)
  t991 = extract<23:16>(v12726)
  t992 = extract<15:8>(v12726)
  t993 = extract<63:56>(v12739)
  t994 = extract<55:48>(v12739)
  t995 = extract<47:40>(v12739)
  t996 = extract<39:32>(v12739)
  t997 = extract<31:24>(v12739)
  t998 = extract<23:16>(v12739)
  t999 = extract<15:8>(v12739)
  t1000 = extract<63:56>(v12752)
  t1001 = extract<55:48>(v12752)
  t1002 = extract<47:40>(v12752)
  t1003 = extract<39:32>(v12752)
  t1004 = extract<31:24>(v12752)
  t1005 = extract<23:16>(v12752)
  t1006 = extract<15:8>(v12752)
  t1007 = extract<63:56>(v12765)
  t1008 = extract<55:48>(v12765)
  t1009 = extract<47:40>(v12765)
  t1010 = extract<39:32>(v12765)
  t1011 = extract<31:24>(v12765)
  t1012 = extract<23:16>(v12765)
  t1013 = extract<15:8>(v12765)
  t1014 = extract<63:56>(v13214)
  t1015 = extract<55:48>(v13214)
  t1016 = extract<47:40>(v13214)
  t1017 = extract<39:32>(v13214)
  t1018 = extract<31:24>(v13214)
  t1019 = extract<23:16>(v13214)
  t1020 = extract<15:8>(v13214)
  t1021 = extract<63:56>(v13278)
  t1022 = extract<55:48>(v13278)
  t1023 = extract<47:40>(v13278)
  t1024 = extract<39:32>(v13278)
  t1025 = extract<31:24>(v13278)
  t1026 = extract<23:16>(v13278)
  t1027 = extract<15:8>(v13278)
  t1028 = extract<63:56>(v13505)
  t1029 = extract<55:48>(v13505)
  t1030 = extract<47:40>(v13505)
  t1031 = extract<39:32>(v13505)
  t1032 = extract<31:24>(v13505)
  t1033 = extract<23:16>(v13505)
  t1034 = extract<15:8>(v13505)
  t1035 = extract<63:56>(v14475)
  t1036 = extract<55:48>(v14475)
  t1037 = extract<47:40>(v14475)
  t1038 = extract<39:32>(v14475)
  t1039 = extract<31:24>(v14475)
  t1040 = extract<23:16>(v14475)
  t1041 = extract<15:8>(v14475)
  t1042 = (v14657 - v14664)
  t1043 = (extract<31:0>(v14701) & extract<31:0>(v14775))
  t1044 = extract<63:56>(v14778)
  t1045 = extract<55:48>(v14778)
  t1046 = extract<47:40>(v14778)
  t1047 = extract<39:32>(v14778)
  t1048 = extract<31:24>(v14777)
  t1049 = extract<23:16>(v14777)
  t1050 = extract<15:8>(v14777)
  t1051 = extract<63:56>(v15549)
  t1052 = extract<55:48>(v15549)
  t1053 = extract<47:40>(v15549)
  t1054 = extract<39:32>(v15549)
  t1055 = extract<31:24>(v15549)
  t1056 = extract<23:16>(v15549)
  t1057 = extract<15:8>(v15549)
  t1058 = extract<63:56>(v15592)
  t1059 = extract<55:48>(v15592)
  t1060 = extract<47:40>(v15592)
  t1061 = extract<39:32>(v15592)
  t1062 = extract<31:24>(v15592)
  t1063 = extract<23:16>(v15592)
  t1064 = extract<15:8>(v15592)
  t1065 = extract<63:56>(v15607)
  t1066 = extract<55:48>(v15607)
  t1067 = extract<47:40>(v15607)
  t1068 = extract<39:32>(v15607)
  t1069 = extract<31:24>(v15607)
  t1070 = extract<23:16>(v15607)
  t1071 = extract<15:8>(v15607)
  t1072 = extract<63:56>(v15659)
  t1073 = extract<55:48>(v15659)
  t1074 = extract<47:40>(v15659)
  t1075 = extract<39:32>(v15659)
  t1076 = extract<31:24>(v15659)
  t1077 = extract<23:16>(v15659)
  t1078 = extract<15:8>(v15659)
  t1079 = extract<63:56>(v15835)
  t1080 = extract<55:48>(v15835)
  t1081 = extract<47:40>(v15835)
  t1082 = extract<39:32>(v15835)
  t1083 = extract<31:24>(v15835)
  t1084 = extract<23:16>(v15835)
  t1085 = extract<15:8>(v15835)
  t1086 = extract<63:56>(v16072)
  t1087 = extract<55:48>(v16072)
  t1088 = extract<47:40>(v16072)
  t1089 = extract<39:32>(v16072)
  t1090 = extract<31:24>(v16072)
  t1091 = extract<23:16>(v16072)
  t1092 = extract<15:8>(v16072)
  t1093 = extract<63:56>(v16834)
  t1094 = extract<55:48>(v16834)
  t1095 = extract<47:40>(v16834)
  t1096 = extract<39:32>(v16834)
  t1097 = extract<31:24>(v16834)
  t1098 = extract<23:16>(v16834)
  t1099 = extract<15:8>(v16834)
  t1100 = extract<63:56>(v16822)
  t1101 = extract<55:48>(v16822)
  t1102 = extract<47:40>(v16822)
  t1103 = extract<39:32>(v16822)
  t1104 = extract<31:24>(v16822)
  t1105 = extract<23:16>(v16822)
  t1106 = extract<15:8>(v16822)
  t1107 = extract<63:56>(v17043)
  t1108 = extract<55:48>(v17043)
  t1109 = extract<47:40>(v17043)
  t1110 = extract<39:32>(v17043)
  t1111 = extract<31:24>(v17043)
  t1112 = extract<23:16>(v17043)
  t1113 = extract<15:8>(v17043)
  t1114 = extract<63:56>(v17083)
  t1115 = extract<55:48>(v17083)
  t1116 = extract<47:40>(v17083)
  t1117 = extract<39:32>(v17083)
  t1118 = extract<31:24>(v17083)
  t1119 = extract<23:16>(v17083)
  t1120 = extract<15:8>(v17083)
  t1121 = extract<63:56>(v17157)
  t1122 = extract<55:48>(v17157)
  t1123 = extract<47:40>(v17157)
  t1124 = extract<39:32>(v17157)
  t1125 = extract<31:24>(v17157)
  t1126 = extract<23:16>(v17157)
  t1127 = extract<15:8>(v17157)
  t1128 = extract<63:56>(v17182)
  t1129 = extract<55:48>(v17182)
  t1130 = extract<47:40>(v17182)
  t1131 = extract<39:32>(v17182)
  t1132 = extract<31:24>(v17182)
  t1133 = extract<23:16>(v17182)
  t1134 = extract<15:8>(v17182)
  t1135 = extract<63:56>(v17211)
  t1136 = extract<55:48>(v17211)
  t1137 = extract<47:40>(v17211)
  t1138 = extract<39:32>(v17211)
  t1139 = extract<31:24>(v17211)
  t1140 = extract<23:16>(v17211)
  t1141 = extract<15:8>(v17211)
  t1142 = extract<63:56>(v17230)
  t1143 = extract<55:48>(v17230)
  t1144 = extract<47:40>(v17230)
  t1145 = extract<39:32>(v17230)
  t1146 = extract<31:24>(v17230)
  t1147 = extract<23:16>(v17230)
  t1148 = extract<15:8>(v17230)
  t1149 = extract<63:56>(v17419)
  t1150 = extract<55:48>(v17419)
  t1151 = extract<47:40>(v17419)
  t1152 = extract<39:32>(v17419)
  t1153 = extract<31:24>(v17419)
  t1154 = extract<23:16>(v17419)
  t1155 = extract<15:8>(v17419)
  t1156 = extract<63:56>(v17688)
  t1157 = extract<55:48>(v17688)
  t1158 = extract<47:40>(v17688)
  t1159 = extract<39:32>(v17688)
  t1160 = extract<31:24>(v17688)
  t1161 = extract<23:16>(v17688)
  t1162 = extract<15:8>(v17688)
  t1163 = extract<63:56>(v17786)
  t1164 = extract<55:48>(v17786)
  t1165 = extract<47:40>(v17786)
  t1166 = extract<39:32>(v17786)
  t1167 = extract<31:24>(v17786)
  t1168 = extract<23:16>(v17786)
  t1169 = extract<15:8>(v17786)
  t1170 = (extract<31:0>(v17809) * 0x66176d5d)
  t1171 = extract<63:56>(v18307)
  t1172 = extract<55:48>(v18307)
  t1173 = extract<47:40>(v18307)
  t1174 = extract<39:32>(v18307)
  t1175 = extract<31:24>(v18307)
  t1176 = extract<23:16>(v18307)
  t1177 = extract<15:8>(v18307)
  t1178 = extract<63:56>(v18364)
  t1179 = extract<55:48>(v18364)
  t1180 = extract<47:40>(v18364)
  t1181 = extract<39:32>(v18364)
  t1182 = extract<31:24>(v18364)
  t1183 = extract<23:16>(v18364)
  t1184 = extract<15:8>(v18364)
  t1185 = extract<63:56>(v18417)
  t1186 = extract<55:48>(v18417)
  t1187 = extract<47:40>(v18417)
  t1188 = extract<39:32>(v18417)
  t1189 = extract<31:24>(v18417)
  t1190 = extract<23:16>(v18417)
  t1191 = extract<15:8>(v18417)
  t1192 = extract<63:56>(v18518)
  t1193 = extract<55:48>(v18518)
  t1194 = extract<47:40>(v18518)
  t1195 = extract<39:32>(v18518)
  t1196 = extract<31:24>(v18518)
  t1197 = extract<23:16>(v18518)
  t1198 = extract<15:8>(v18518)
  t1199 = extract<63:56>(v18575)
  t1200 = extract<55:48>(v18575)
  t1201 = extract<47:40>(v18575)
  t1202 = extract<39:32>(v18575)
  t1203 = extract<31:24>(v18575)
  t1204 = extract<23:16>(v18575)
  t1205 = extract<15:8>(v18575)
  t1206 = extract<63:56>(v18685)
  t1207 = extract<55:48>(v18685)
  t1208 = extract<47:40>(v18685)
  t1209 = extract<39:32>(v18685)
  t1210 = extract<31:24>(v18685)
  t1211 = extract<23:16>(v18685)
  t1212 = extract<15:8>(v18685)
  t1213 = extract<63:56>(v18740)
  t1214 = extract<55:48>(v18740)
  t1215 = extract<47:40>(v18740)
  t1216 = extract<39:32>(v18740)
  t1217 = extract<31:24>(v18740)
  t1218 = extract<23:16>(v18740)
  t1219 = extract<15:8>(v18740)
  t1220 = extract<63:56>(v18795)
  t1221 = extract<55:48>(v18795)
  t1222 = extract<47:40>(v18795)
  t1223 = extract<39:32>(v18795)
  t1224 = extract<31:24>(v18795)
  t1225 = extract<23:16>(v18795)
  t1226 = extract<15:8>(v18795)
  t1227 = extract<63:56>(v18854)
  t1228 = extract<55:48>(v18854)
  t1229 = extract<47:40>(v18854)
  t1230 = extract<39:32>(v18854)
  t1231 = extract<31:24>(v18854)
  t1232 = extract<23:16>(v18854)
  t1233 = extract<15:8>(v18854)
  t1234 = extract<63:56>(v18914)
  t1235 = extract<55:48>(v18914)
  t1236 = extract<47:40>(v18914)
  t1237 = extract<39:32>(v18914)
  t1238 = extract<31:24>(v18914)
  t1239 = extract<23:16>(v18914)
  t1240 = extract<15:8>(v18914)
  t1241 = extract<63:56>(v19065)
  t1242 = extract<55:48>(v19065)
  t1243 = extract<47:40>(v19065)
  t1244 = extract<39:32>(v19065)
  t1245 = extract<31:24>(v19065)
  t1246 = extract<23:16>(v19065)
  t1247 = extract<15:8>(v19065)
  t1248 = extract<63:56>(v19041)
  t1249 = extract<55:48>(v19041)
  t1250 = extract<47:40>(v19041)
  t1251 = extract<39:32>(v19041)
  t1252 = extract<31:24>(v19041)
  t1253 = extract<23:16>(v19041)
  t1254 = extract<15:8>(v19041)
  t1255 = extract<63:56>(v19063)
  t1256 = extract<55:48>(v19063)
  t1257 = extract<47:40>(v19063)
  t1258 = extract<39:32>(v19063)
  t1259 = extract<31:24>(v19063)
  t1260 = extract<23:16>(v19063)
  t1261 = extract<15:8>(v19063)
  t1262 = extract<63:56>(v19039)
  t1263 = extract<55:48>(v19039)
  t1264 = extract<47:40>(v19039)
  t1265 = extract<39:32>(v19039)
  t1266 = extract<31:24>(v19039)
  t1267 = extract<23:16>(v19039)
  t1268 = extract<15:8>(v19039)
  t1269 = extract<63:56>(v19049)
  t1270 = extract<55:48>(v19049)
  t1271 = extract<47:40>(v19049)
  t1272 = extract<39:32>(v19049)
  t1273 = extract<31:24>(v19049)
  t1274 = extract<23:16>(v19049)
  t1275 = extract<15:8>(v19049)
  t1276 = extract<63:56>(v19081)
  t1277 = extract<55:48>(v19081)
  t1278 = extract<47:40>(v19081)
  t1279 = extract<39:32>(v19081)
  t1280 = extract<31:24>(v19081)
  t1281 = extract<23:16>(v19081)
  t1282 = extract<15:8>(v19081)
  t1283 = extract<63:56>(v19071)
  t1284 = extract<55:48>(v19071)
  t1285 = extract<47:40>(v19071)
  t1286 = extract<39:32>(v19071)
  t1287 = extract<31:24>(v19071)
  t1288 = extract<23:16>(v19071)
  t1289 = extract<15:8>(v19071)
  t1290 = extract<63:56>(v19079)
  t1291 = extract<55:48>(v19079)
  t1292 = extract<47:40>(v19079)
  t1293 = extract<39:32>(v19079)
  t1294 = extract<31:24>(v19079)
  t1295 = extract<23:16>(v19079)
  t1296 = extract<15:8>(v19079)
  t1297 = extract<63:56>(v19035)
  t1298 = extract<55:48>(v19035)
  t1299 = extract<47:40>(v19035)
  t1300 = extract<39:32>(v19035)
  t1301 = extract<31:24>(v19035)
  t1302 = extract<23:16>(v19035)
  t1303 = extract<15:8>(v19035)
  t1304 = extract<63:56>(v19321)
  t1305 = extract<55:48>(v19321)
  t1306 = extract<47:40>(v19321)
  t1307 = extract<39:32>(v19321)
  t1308 = extract<31:24>(v19321)
  t1309 = extract<23:16>(v19321)
  t1310 = extract<15:8>(v19321)
  t1311 = extract<63:56>(v19327)
  t1312 = extract<55:48>(v19327)
  t1313 = extract<47:40>(v19327)
  t1314 = extract<39:32>(v19327)
  t1315 = extract<31:24>(v19327)
  t1316 = extract<23:16>(v19327)
  t1317 = extract<15:8>(v19327)
  t1318 = extract<63:56>(v19318)
  t1319 = extract<55:48>(v19318)
  t1320 = extract<47:40>(v19318)
  t1321 = extract<39:32>(v19318)
  t1322 = extract<31:24>(v19318)
  t1323 = extract<23:16>(v19318)
  t1324 = extract<15:8>(v19318)
  t1325 = extract<63:56>(v19309)
  t1326 = extract<55:48>(v19309)
  t1327 = extract<47:40>(v19309)
  t1328 = extract<39:32>(v19309)
  t1329 = extract<31:24>(v19309)
  t1330 = extract<23:16>(v19309)
  t1331 = extract<15:8>(v19309)
  t1332 = extract<63:56>(v19059)
  t1333 = extract<55:48>(v19059)
  t1334 = extract<47:40>(v19059)
  t1335 = extract<39:32>(v19059)
  t1336 = extract<31:24>(v19059)
  t1337 = extract<23:16>(v19059)
  t1338 = extract<15:8>(v19059)
  t1339 = extract<63:56>(v19324)
  t1340 = extract<55:48>(v19324)
  t1341 = extract<47:40>(v19324)
  t1342 = extract<39:32>(v19324)
  t1343 = extract<31:24>(v19324)
  t1344 = extract<23:16>(v19324)
  t1345 = extract<15:8>(v19324)
  t1346 = extract<63:56>(v19330)
  t1347 = extract<55:48>(v19330)
  t1348 = extract<47:40>(v19330)
  t1349 = extract<39:32>(v19330)
  t1350 = extract<31:24>(v19330)
  t1351 = extract<23:16>(v19330)
  t1352 = extract<15:8>(v19330)
  t1353 = extract<63:56>(v19312)
  t1354 = extract<55:48>(v19312)
  t1355 = extract<47:40>(v19312)
  t1356 = extract<39:32>(v19312)
  t1357 = extract<31:24>(v19312)
  t1358 = extract<23:16>(v19312)
  t1359 = extract<15:8>(v19312)
  t1360 = extract<63:56>(v19678)
  t1361 = extract<55:48>(v19678)
  t1362 = extract<47:40>(v19678)
  t1363 = extract<39:32>(v19678)
  t1364 = extract<31:24>(v19678)
  t1365 = extract<23:16>(v19678)
  t1366 = extract<15:8>(v19678)
  t1367 = extract<63:56>(v19315)
  t1368 = extract<55:48>(v19315)
  t1369 = extract<47:40>(v19315)
  t1370 = extract<39:32>(v19315)
  t1371 = extract<31:24>(v19315)
  t1372 = extract<23:16>(v19315)
  t1373 = extract<15:8>(v19315)
  t1374 = extract<63:56>(v19219)
  t1375 = extract<55:48>(v19219)
  t1376 = extract<47:40>(v19219)
  t1377 = extract<39:32>(v19219)
  t1378 = extract<31:24>(v19219)
  t1379 = extract<23:16>(v19219)
  t1380 = extract<15:8>(v19219)
  t1381 = extract<63:56>(v20595)
  t1382 = extract<55:48>(v20595)
  t1383 = extract<47:40>(v20595)
  t1384 = extract<39:32>(v20595)
  t1385 = extract<31:24>(v20595)
  t1386 = extract<23:16>(v20595)
  t1387 = extract<15:8>(v20595)
  t1388 = extract<63:56>(v20608)
  t1389 = extract<55:48>(v20608)
  t1390 = extract<47:40>(v20608)
  t1391 = extract<39:32>(v20608)
  t1392 = extract<31:24>(v20608)
  t1393 = extract<23:16>(v20608)
  t1394 = extract<15:8>(v20608)
  t1395 = extract<63:56>(v20621)
  t1396 = extract<55:48>(v20621)
  t1397 = extract<47:40>(v20621)
  t1398 = extract<39:32>(v20621)
  t1399 = extract<31:24>(v20621)
  t1400 = extract<23:16>(v20621)
  t1401 = extract<15:8>(v20621)
  t1402 = extract<63:56>(v20649)
  t1403 = extract<55:48>(v20649)
  t1404 = extract<47:40>(v20649)
  t1405 = extract<39:32>(v20649)
  t1406 = extract<31:24>(v20649)
  t1407 = extract<23:16>(v20649)
  t1408 = extract<15:8>(v20649)
  t1409 = extract<63:56>(v20662)
  t1410 = extract<55:48>(v20662)
  t1411 = extract<47:40>(v20662)
  t1412 = extract<39:32>(v20662)
  t1413 = extract<31:24>(v20662)
  t1414 = extract<23:16>(v20662)
  t1415 = extract<15:8>(v20662)
  t1416 = extract<63:56>(v20675)
  t1417 = extract<55:48>(v20675)
  t1418 = extract<47:40>(v20675)
  t1419 = extract<39:32>(v20675)
  t1420 = extract<31:24>(v20675)
  t1421 = extract<23:16>(v20675)
  t1422 = extract<15:8>(v20675)
  t1423 = extract<63:56>(v20688)
  t1424 = extract<55:48>(v20688)
  t1425 = extract<47:40>(v20688)
  t1426 = extract<39:32>(v20688)
  t1427 = extract<31:24>(v20688)
  t1428 = extract<23:16>(v20688)
  t1429 = extract<15:8>(v20688)
  t1430 = extract<63:56>(v20701)
  t1431 = extract<55:48>(v20701)
  t1432 = extract<47:40>(v20701)
  t1433 = extract<39:32>(v20701)
  t1434 = extract<31:24>(v20701)
  t1435 = extract<23:16>(v20701)
  t1436 = extract<15:8>(v20701)
  t1437 = extract<63:56>(v20714)
  t1438 = extract<55:48>(v20714)
  t1439 = extract<47:40>(v20714)
  t1440 = extract<39:32>(v20714)
  t1441 = extract<31:24>(v20714)
  t1442 = extract<23:16>(v20714)
  t1443 = extract<15:8>(v20714)
  t1444 = extract<63:56>(v20727)
  t1445 = extract<55:48>(v20727)
  t1446 = extract<47:40>(v20727)
  t1447 = extract<39:32>(v20727)
  t1448 = extract<31:24>(v20727)
  t1449 = extract<23:16>(v20727)
  t1450 = extract<15:8>(v20727)
  t1451 = extract<63:56>(v20067)
  t1452 = extract<55:48>(v20067)
  t1453 = extract<47:40>(v20067)
  t1454 = extract<39:32>(v20067)
  t1455 = extract<31:24>(v20067)
  t1456 = extract<23:16>(v20067)
  t1457 = extract<15:8>(v20067)
  t1458 = extract<63:56>((v20727 + v21537))
  t1459 = extract<55:48>((v20727 + v21537))
  t1460 = extract<47:40>((v20727 + v21537))
  t1461 = extract<39:32>((v20727 + v21537))
  t1462 = extract<31:24>((v20727 + v21537))
  t1463 = extract<23:16>((v20727 + v21537))
  t1464 = extract<15:8>((v20727 + v21537))
  t1465 = (v20727 + v21537)
  t1466 = extract<31:0>(v22486)
  t1467 = (v22518 & 0x7ff)
  t1468 = (v22495 & 0x7ff)
  t1469 = (v22560 >> 0xb)
  t1470 = (v22563 & 0x7ff)
  t1471 = (v22563 << 0xb)
  t1472 = (v22652 | v22539)
  t1473 = (v22693 >> 0x16)
  t1474 = (v22696 << 0x16)
  t1475 = (v22660 & 0x3fffff)
  t1476 = (v22871 | v22861)
  t1477 = extract<31:24>(v22879)
  t1478 = extract<23:16>(v22879)
  t1479 = extract<15:8>(v22879)
  t1480 = extract<31:0>(v23754)
  t1481 = (v23763 & 0x7ff)
  t1482 = extract<31:0>(v23766)
  t1483 = (v23817 >> 0xb)
  t1484 = -(extract<15:0>(v23799))
  t1485 = (v23820 + extract<31:0>(v23880))
  t1486 = (v23912 & 0x7ff)
  t1487 = (0x7ff & v23912)
  t1488 = (v23912 << 0xb)
  t1489 = (v23955 | v23807)
  t1490 = extract<31:0>(v23971)
  t1491 = (v23973 >> 0x16)
  t1492 = -(extract<15:0>(v23923))
  t1493 = (v24017 & 0x7ff)
  t1494 = (extract<31:0>(v24040) & extract<31:0>(v23880))
  t1495 = (v24042 | extract<31:0>(v24015))
  t1496 = (v23976 + v24050)
  t1497 = (v23963 & 0x3fffff)
  t1498 = (v24137 << 0x16)
  t1499 = (v24156 | v24164)
  t1500 = extract<31:24>(v24172)
  t1501 = extract<23:16>(v24172)
  t1502 = extract<15:8>(v24172)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141ef2e04: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x142c0acf4: mov rbp, rsp
    rbp = v2770;

    // 0x142c0ad03: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x142c0ad0b: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x142c0ad41: mov r9, rax
    r9 = v2794;

    // 0x142c0ad44: mov rbx, rax
    rbx = v2794;

    // 0x142c0ad47: xor r9, rsi
    r9 = v2827;

    // 0x142c0ad4e: mov rcx, r9
    rcx = v2840;

    // 0x142c0ad55: mov rax, r9
    rax = v2840;

    // 0x142c0ad6c: mov r10, rbx
    r10 = v2831;

    // 0x142c0ad6f: mov r14, rbx
    r14 = v2831;

    // 0x142c0ad72: xor r10, r9
    r10 = v2876;

    // 0x142c0ad79: mov rcx, r10
    rcx = v2889;

    // 0x142c0ad80: mov rbx, r10
    rbx = v2889;

    // 0x142c0adbb: mov r9, r14
    r9 = v2880;

    // 0x142c0adc2: xor r9, rax
    r9 = v2969;

    // 0x142c0adc9: mov rcx, r9
    rcx = v2991;

    // 0x142c0add0: mov r10, r9
    r10 = v2991;

    // 0x142c0ae06: or rcx, rsi
    rcx = v2949;

    // 0x142c0ae16: mov r9, r14
    r9 = v2880;

    // 0x142c0ae19: xor r9, rsi
    r9 = v3094;

    // 0x142c0ae20: mov rcx, r9
    rcx = v3105;

    // 0x142c0ae27: mov r10, r9
    r10 = v3105;

    // 0x142c0ae63: imul rax, rcx
    rax = v3193;

    // 0x142c0ae67: mov r9, rcx
    r9 = v3186;

    // 0x142c0ae74: mov rbx, r15
    rbx = v2796;

    // 0x142c0ae9b: mov rcx, r13
    rcx = v3236;

    // 0x142c0aead: imul rdx, rsi
    rdx = v3256;

    // 0x142c0aeb1: mov r15, rsi
    r15 = v3234;

    // 0x142c0aeb7: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x142c0aec2: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x142c0aece: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142c0aeda: mov rax, qword ptr [r12 + 0x50]
    rax = v2054;

    // 0x142c0aee6: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x142c0aef2: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x142c0aefa: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x142c0af09: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142c0af18: mov rax, qword ptr [r12 + 0xf8]
    rax = v2053;

    // 0x142c0af24: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x142c0af33: mov rax, qword ptr [r12 + 0x120]
    rax = v2057;

    // 0x142c0af42: mov rax, qword ptr [r12 + 0x150]
    rax = v2403;

    // 0x142c0af51: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x142c0af60: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x142c0afa2: imul rsi, r9
    rsi = v3499;

    // 0x142c0afb2: imul rdx, r15
    rdx = v3513;

    // 0x142c0afeb: imul rsi, r9
    rsi = v3583;

    // 0x142c0afef: mov r8, r9
    r8 = v3199;

    // 0x142c0affe: imul rdx, r15
    rdx = v3599;

    // 0x142c0b031: imul rsi, r8
    rsi = v3658;

    // 0x142c0b048: imul rdx, r15
    rdx = v3672;

    // 0x142c0b060: mov rdx, r8
    rdx = v3589;

    // 0x142c0b063: imul rdx, rdi
    rdx = v2809;

    // 0x142c0b08d: imul rcx, r15
    rcx = v3775;

    // 0x142c0b09b: imul rdi, r8
    rdi = v3759;

    // 0x142c0b0a8: imul rsi, r15
    rsi = v3812;

    // 0x142c0b0eb: mov rsi, rdx
    rsi = v3874;

    // 0x142c0b0ee: imul rcx, r8
    rcx = v3892;

    // 0x142c0b0f2: mov rdx, r8
    rdx = v3589;

    // 0x142c0b104: imul rax, r15
    rax = v3918;

    // 0x142c0b14b: imul rcx, rdx
    rcx = v4003;

    // 0x142c0b167: imul rax, r15
    rax = v4050;

    // 0x142c0b190: imul rcx, rdx
    rcx = v4127;

    // 0x142c0b1a0: imul rax, r15
    rax = v4141;

    // 0x142c0b1ab: mov rax, r9
    rax = v3637;

    // 0x142c0b1b1: mov r14, qword ptr [rbp - 0x90]
    r14 = v3551;

    // 0x142c0b1be: mov rdx, rax
    rdx = v4188;

    // 0x142c0b213: mov rsi, rdx
    rsi = v4209;

    // 0x142c0b283: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3965;

    // 0x142c0b30f: mov rax, qword ptr [rbp - 0x90]
    rax = v3551;

    // 0x142c0b31b: mov rax, qword ptr [rbp - 0x130]
    rax = v4209;

    // 0x142c0b40d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4169;

    // 0x142c0b42f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3894;

    // 0x142c0b436: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5140;

    // 0x142c0b449: imul rax, qword ptr [rbp - 0x18]
    rax = v5160;

    // 0x142c0b455: mov rax, qword ptr [rbp - 0x50]
    rax = v3721;

    // 0x142c0b45c: mov r12, qword ptr [rbp - 0x98]
    r12 = v3413;

    // 0x142c0b466: lea esi, [rax + r12]
    rsi = t1;

    // 0x142c0b46a: mov rdi, rax
    rdi = v5207;

    // 0x142c0b46d: mov ebx, esi
    rbx = t1;

    // 0x142c0b46f: sub esi, r8d
    rsi = t1;

    // 0x142c0b472: sub esi, r8d
    rsi = t1;

    // 0x142c0b475: mov ecx, r12d
    rcx = t2;

    // 0x142c0b47d: and ecx, edx
    rcx = t3;

    // 0x142c0b47f: and ebx, edx
    rbx = t4;

    // 0x142c0b481: and esi, edx
    rsi = t5;

    // 0x142c0b48b: mov r15, rdi
    r15 = v5223;

    // 0x142c0b491: mov r9d, r12d
    r9 = t6;

    // 0x142c0b494: shr r9d, 0xb
    r9 = t7;

    // 0x142c0b498: lea r10d, [rdx + r9]
    r10 = t7;

    // 0x142c0b49c: and r9d, r13d
    r9 = t8;

    // 0x142c0b4b6: add r10d, edi
    r10 = t7;

    // 0x142c0b4b9: mov r11d, r10d
    r11 = t7;

    // 0x142c0b4bc: sub r10d, eax
    r10 = t7;

    // 0x142c0b4bf: sub r10d, ecx
    r10 = t7;

    // 0x142c0b4c2: mov r14d, r10d
    r14 = t7;

    // 0x142c0b4c5: shl r10d, 0xb
    r10 = t9;

    // 0x142c0b4c9: or r10d, esi
    r10 = t10;

    // 0x142c0b4cc: and r11d, r13d
    r11 = t11;

    // 0x142c0b4cf: and r14d, r13d
    r14 = t12;

    // 0x142c0b4d8: mov esi, r12d
    rsi = t13;

    // 0x142c0b4db: shr esi, 0x16
    rsi = t14;

    // 0x142c0b521: add esi, ebx
    rsi = t14;

    // 0x142c0b523: add esi, r9d
    rsi = t14;

    // 0x142c0b526: sub esi, edi
    rsi = t14;

    // 0x142c0b528: shl esi, 0x16
    rsi = t15;

    // 0x142c0b530: and r10d, eax
    r10 = t16;

    // 0x142c0b533: or r10d, esi
    r10 = t17;

    // 0x142c0b551: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3894;

    // 0x142c0b558: imul rcx, qword ptr [rbp - 0x20]
    rcx = v5633;

    // 0x142c0b56b: imul rax, qword ptr [rbp - 0x18]
    rax = v5653;

    // 0x142c0b577: mov rcx, qword ptr [rbp - 0x88]
    rcx = v3795;

    // 0x142c0b580: mov rax, qword ptr [rbp - 0x120]
    rax = v3467;

    // 0x142c0b58c: mov r9, rax
    r9 = v5704;

    // 0x142c0b591: mov r11, rsi
    r11 = v5706;

    // 0x142c0b59e: mov r8, rcx
    r8 = v5700;

    // 0x142c0b5db: mov rbx, r9
    rbx = v5715;

    // 0x142c0b664: mov rax, qword ptr [rbp - 0x88]
    rax = v3795;

    // 0x142c0b672: mov rax, qword ptr [rbp - 0x48]
    rax = v5706;

    // 0x142c0b69a: mov r8, qword ptr [rbp - 0x10]
    r8 = v5188;

    // 0x142c0b73e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3894;

    // 0x142c0b745: imul rdx, qword ptr [rbp - 0x20]
    rdx = v6419;

    // 0x142c0b758: imul rax, qword ptr [rbp - 0x18]
    rax = v6439;

    // 0x142c0b760: mov rsi, qword ptr [rbp - 0x118]
    rsi = v3850;

    // 0x142c0b769: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3387;

    // 0x142c0b76f: lea r10d, [rsi + rdx]
    r10 = t18;

    // 0x142c0b773: mov rcx, rdx
    rcx = v6479;

    // 0x142c0b776: mov ebx, r10d
    rbx = t18;

    // 0x142c0b779: sub r10d, eax
    r10 = t18;

    // 0x142c0b77c: sub r10d, eax
    r10 = t18;

    // 0x142c0b782: mov rdx, rsi
    rdx = v6475;

    // 0x142c0b78d: and ebx, esi
    rbx = t19;

    // 0x142c0b78f: and r10d, esi
    r10 = t20;

    // 0x142c0b797: mov r9d, ecx
    r9 = t21;

    // 0x142c0b79a: shr r9d, 0xb
    r9 = t22;

    // 0x142c0b7a0: mov r12, rdx
    r12 = v6513;

    // 0x142c0b7ac: add esi, r9d
    rsi = t22;

    // 0x142c0b7bb: seta r11b
    r11 = t23;

    // 0x142c0b7d4: mov r15, qword ptr [rbp - 0x30]
    r15 = v5681;

    // 0x142c0b7df: add esi, r11d
    rsi = t24;

    // 0x142c0b7e2: mov r15d, esi
    r15 = t24;

    // 0x142c0b7e5: and r15d, edi
    r15 = t25;

    // 0x142c0b7e8: sub esi, edx
    rsi = t24;

    // 0x142c0b7ea: sub esi, r8d
    rsi = t24;

    // 0x142c0b7ed: and edi, esi
    rdi = t26;

    // 0x142c0b7ef: shl esi, 0xb
    rsi = t27;

    // 0x142c0b7f2: or esi, r10d
    rsi = t28;

    // 0x142c0b7f5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3387;

    // 0x142c0b7f9: mov ebx, ecx
    rbx = t29;

    // 0x142c0b7fb: shr ebx, 0x16
    rbx = t30;

    // 0x142c0b80e: seta r12b
    r12 = t31;

    // 0x142c0b812: add r9d, r11d
    r9 = t32;

    // 0x142c0b81f: sete r10b
    r10 = t33;

    // 0x142c0b823: and r10d, r11d
    r10 = t34;

    // 0x142c0b826: or r10d, r12d
    r10 = t35;

    // 0x142c0b84f: add ecx, ebx
    rcx = t30;

    // 0x142c0b851: add ecx, r10d
    rcx = t36;

    // 0x142c0b854: sub ecx, r11d
    rcx = t36;

    // 0x142c0b85c: and esi, eax
    rsi = t37;

    // 0x142c0b85e: shl ecx, 0x16
    rcx = t38;

    // 0x142c0b861: or esi, ecx
    rsi = t39;

    // 0x142c0b87b: mov r14, qword ptr [rbp - 0x40]
    r14 = v3203;

    // 0x142c0b89f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v3900;

    // 0x142c0b8a3: imul r8, rdi
    r8 = v6944;

    // 0x142c0b8aa: mov r9, qword ptr [rbp - 8]
    r9 = v3902;

    // 0x142c0b8ae: mov rcx, r9
    rcx = v6966;

    // 0x142c0b8c1: mov rcx, rax
    rcx = v6980;

    // 0x142c0b8c4: imul rcx, qword ptr [rbp - 0x18]
    rcx = v6988;

    // 0x142c0b8d6: setb bl
    rbx = t40;

    // 0x142c0b8ef: mov r10, rsi
    r10 = v7027;

    // 0x142c0b916: mov r11, r10
    r11 = v7029;

    // 0x142c0b937: mov r13, qword ptr [rbp - 0x38]
    r13 = v3359;

    // 0x142c0b941: sub rax, rsi
    rax = v7102;

    // 0x142c0b944: add r8, rsi
    r8 = v7120;

    // 0x142c0b952: add r8, rax
    r8 = v7136;

    // 0x142c0b962: mov rcx, qword ptr [rbp - 0x160]
    rcx = v3361;

    // 0x142c0b969: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v3426;

    // 0x142c0b970: sub rcx, rdx
    rcx = t41;

    // 0x142c0b973: add rcx, rax
    rcx = t42;

    // 0x142c0b980: add rax, rcx
    rax = t43;

    // 0x142c0b983: imul rax, rdi
    rax = v7198;

    // 0x142c0b994: sub rcx, rdx
    rcx = t44;

    // 0x142c0b997: sub rcx, rax
    rcx = t45;

    // 0x142c0b9a4: add r15, rcx
    r15 = t46;

    // 0x142c0b9a7: add rax, rdx
    rax = t47;

    // 0x142c0b9ae: add r15, rax
    r15 = v7245;

    // 0x142c0b9be: mov rax, r9
    rax = v6966;

    // 0x142c0b9d1: mov eax, ebx
    rax = t48;

    // 0x142c0b9d3: or al, r10b
    rax = t49;

    // 0x142c0b9d9: imul rcx, rdi
    rcx = v7286;

    // 0x142c0b9f0: mov rax, r9
    rax = v6966;

    // 0x142c0b9f3: mov rdx, r9
    rdx = v6966;

    // 0x142c0ba06: imul rcx, rdi
    rcx = v7349;

    // 0x142c0ba0d: mov r9, r13
    r9 = v7110;

    // 0x142c0ba20: mov rax, rdx
    rax = v7337;

    // 0x142c0ba33: imul rdx, rdi
    rdx = v7400;

    // 0x142c0ba44: mov r12, qword ptr [rbp - 0x78]
    r12 = v2880;

    // 0x142c0ba48: mov r14, r12
    r14 = v7422;

    // 0x142c0ba4b: xor r14, rax
    r14 = v7420;

    // 0x142c0ba52: mov rcx, r14
    rcx = v7433;

    // 0x142c0ba59: mov r13, r14
    r13 = v7433;

    // 0x142c0ba77: mov rdx, r12
    rdx = v7422;

    // 0x142c0ba7a: xor rdx, rax
    rdx = v7481;

    // 0x142c0ba81: mov rcx, rdx
    rcx = v7492;

    // 0x142c0ba88: mov r14, rdx
    r14 = v7492;

    // 0x142c0bab3: mov r14, r12
    r14 = v7422;

    // 0x142c0bab6: mov rdx, r12
    rdx = v7422;

    // 0x142c0bab9: xor r14, rsi
    r14 = v7548;

    // 0x142c0bac0: mov rcx, r14
    rcx = v7561;

    // 0x142c0bac7: mov r12, r14
    r12 = v7561;

    // 0x142c0baf8: xor rdx, rsi
    rdx = v7626;

    // 0x142c0baff: mov rcx, rdx
    rcx = v7635;

    // 0x142c0bb06: mov r12, rdx
    r12 = v7635;

    // 0x142c0bb25: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3284;

    // 0x142c0bb45: mov rax, qword ptr [rax + r11]
    rax = v7257;

    // 0x142c0bb5a: mov r14, qword ptr [rbp - 0x40]
    r14 = v3203;

    // 0x142c0bb78: or rax, rdx
    rax = v7735;

    // 0x142c0bb7b: mov r15, rdx
    r15 = v7735;

    // 0x142c0bb82: mov rdx, rax
    rdx = v7775;

    // 0x142c0bb85: mov r11, rax
    r11 = v7775;

    // 0x142c0bb88: mov rax, qword ptr [rbp - 0x98]
    rax = v3413;

    // 0x142c0bba7: imul rcx, rax
    rcx = t50;

    // 0x142c0bbb5: mov rax, rdx
    rax = v7801;

    // 0x142c0bbc3: add rcx, rax
    rcx = v7825;

    // 0x142c0bbd0: add rcx, qword ptr [rax + r10]
    rcx = t51;

    // 0x142c0bbe5: mov rax, qword ptr [rax + rbx]
    rax = v7257;

    // 0x142c0bbfa: mov rsi, qword ptr [rbp - 8]
    rsi = v3902;

    // 0x142c0bbfe: mov rcx, rsi
    rcx = v7901;

    // 0x142c0bc11: imul rdx, rdi
    rdx = v7915;

    // 0x142c0bc1b: mov r8, r11
    r8 = v7797;

    // 0x142c0bc1e: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3346;

    // 0x142c0bc3a: imul rdx, rcx
    rdx = t52;

    // 0x142c0bc48: mov rcx, r8
    rcx = v7947;

    // 0x142c0bc56: add rdx, rcx
    rdx = v7971;

    // 0x142c0bc63: add rdx, qword ptr [rcx + rax]
    rdx = t53;

    // 0x142c0bc7b: mov rcx, rsi
    rcx = v7901;

    // 0x142c0bc8e: imul rdx, rdi
    rdx = v8044;

    // 0x142c0bca2: mov rax, qword ptr [rcx + rax]
    rax = v7257;

    // 0x142c0bcba: mov rcx, rsi
    rcx = v7901;

    // 0x142c0bccd: imul rdx, rdi
    rdx = v8108;

    // 0x142c0bcd7: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3387;

    // 0x142c0bcf3: imul rdx, rcx
    rdx = t54;

    // 0x142c0bd01: mov rcx, r11
    rcx = v8138;

    // 0x142c0bd0f: add rdx, rcx
    rdx = v8162;

    // 0x142c0bd1c: add rdx, qword ptr [rcx + rax]
    rdx = t55;

    // 0x142c0bd34: mov rcx, rsi
    rcx = v7901;

    // 0x142c0bd47: imul rdx, rdi
    rdx = v8235;

    // 0x142c0bd5b: mov r12, qword ptr [rcx + rax]
    r12 = v7257;

    // 0x142c0bd6c: mov rcx, rsi
    rcx = v7901;

    // 0x142c0bd7f: imul rax, rdi
    rax = v8288;

    // 0x142c0bd97: mov r9, qword ptr [rbp - 0x78]
    r9 = v2880;

    // 0x142c0bd9b: mov rdx, r9
    rdx = v8329;

    // 0x142c0bd9e: xor rdx, rax
    rdx = v8327;

    // 0x142c0bda5: mov rcx, rdx
    rcx = v8340;

    // 0x142c0bdac: mov rdi, rdx
    rdi = v8340;

    // 0x142c0bddb: mov r8, r9
    r8 = v8329;

    // 0x142c0bdde: xor r8, rdi
    r8 = v8397;

    // 0x142c0bde5: mov rcx, r8
    rcx = v8408;

    // 0x142c0bdec: mov rdx, r8
    rdx = v8408;

    // 0x142c0be00: mov r11, r9
    r11 = v8329;

    // 0x142c0be03: xor r11, r10
    r11 = v8437;

    // 0x142c0be0a: mov rcx, r11
    rcx = v8448;

    // 0x142c0be11: mov rbx, r11
    rbx = v8448;

    // 0x142c0be43: mov r10, r9
    r10 = v8329;

    // 0x142c0be46: xor r10, rdi
    r10 = v8515;

    // 0x142c0be4d: mov rcx, r10
    rcx = v8526;

    // 0x142c0be54: mov r11, r10
    r11 = v8526;

    // 0x142c0be75: imul rax, qword ptr [rbp - 0x20]
    rax = v8389;

    // 0x142c0be94: mov r10, r9
    r10 = v8329;

    // 0x142c0be97: mov rbx, r9
    rbx = v8329;

    // 0x142c0be9a: xor r10, r8
    r10 = v8613;

    // 0x142c0bea1: mov rcx, r10
    rcx = v8626;

    // 0x142c0bea8: mov r11, r10
    r11 = v8626;

    // 0x142c0beaf: shr r11, cl
    r11 = v8641;

    // 0x142c0beda: mov r9, rcx
    r9 = v8697;

    // 0x142c0beeb: mov r8, rbx
    r8 = v8617;

    // 0x142c0beee: xor r8, rdi
    r8 = v8717;

    // 0x142c0bef5: mov rcx, r8
    rcx = v8728;

    // 0x142c0befc: mov r10, r8
    r10 = v8728;

    // 0x142c0bf21: mov r10, rcx
    r10 = v8777;

    // 0x142c0bf35: mov r8, rbx
    r8 = v8617;

    // 0x142c0bf38: xor r8, rdi
    r8 = v8810;

    // 0x142c0bf3f: mov rcx, r8
    rcx = v8821;

    // 0x142c0bf46: mov rdx, r8
    rdx = v8821;

    // 0x142c0bf4d: shr rdx, cl
    rdx = v8836;

    // 0x142c0bf50: add r10, rax
    r10 = v8582;

    // 0x142c0bf67: mov rdi, r12
    rdi = v8265;

    // 0x142c0bf6a: xor rdi, rsi
    rdi = t56;

    // 0x142c0bf6d: imul rdi, rsi
    rdi = t57;

    // 0x142c0bf71: mov rcx, rdi
    rcx = v8887;

    // 0x142c0bf74: shr rcx, 0x3c
    rcx = t58;

    // 0x142c0bf78: mov rax, rdi
    rax = v8887;

    // 0x142c0bf7b: shr rax, 0x20
    rax = t59;

    // 0x142c0bf7f: shr rax, cl
    rax = t60;

    // 0x142c0bf8f: xor rax, rdi
    rax = t61;

    // 0x142c0bf92: imul rax, rsi
    rax = t62;

    // 0x142c0bfa0: mov rdi, r12
    rdi = v8265;

    // 0x142c0bfa3: xor rdi, rsi
    rdi = t63;

    // 0x142c0bfa6: imul rdi, rsi
    rdi = t64;

    // 0x142c0bfaa: mov rcx, rdi
    rcx = v8948;

    // 0x142c0bfad: shr rcx, 0x3c
    rcx = t65;

    // 0x142c0bfb1: mov rdx, rdi
    rdx = v8948;

    // 0x142c0bfb4: shr rdx, 0x20
    rdx = t66;

    // 0x142c0bfb8: shr rdx, cl
    rdx = t67;

    // 0x142c0bfbb: xor rdx, rdi
    rdx = t68;

    // 0x142c0bfbe: imul rdx, rsi
    rdx = t69;

    // 0x142c0bfc2: xor rax, rdx
    rax = t70;

    // 0x142c0bfcf: mov rdi, r12
    rdi = v8265;

    // 0x142c0bfd2: mov r9, r12
    r9 = v8265;

    // 0x142c0bfd5: xor rdi, rsi
    rdi = t71;

    // 0x142c0bfd8: imul rdi, rsi
    rdi = t72;

    // 0x142c0bfdc: mov rcx, rdi
    rcx = v9008;

    // 0x142c0bfdf: shr rcx, 0x3c
    rcx = t73;

    // 0x142c0bfe3: mov r8, rdi
    r8 = v9008;

    // 0x142c0bfe6: shr r8, 0x20
    r8 = t74;

    // 0x142c0bfea: shr r8, cl
    r8 = t75;

    // 0x142c0bff7: xor rcx, rax
    rcx = t76;

    // 0x142c0bffa: xor r8, rdi
    r8 = t77;

    // 0x142c0bffd: imul r8, rsi
    r8 = t78;

    // 0x142c0c001: xor r8, rdx
    r8 = t79;

    // 0x142c0c00e: xor rax, r8
    rax = t80;

    // 0x142c0c011: mov rbx, rax
    rbx = v9066;

    // 0x142c0c014: mov rax, qword ptr [rbp - 0x18]
    rax = v3284;

    // 0x142c0c018: mov rsi, r14
    rsi = v7742;

    // 0x142c0c021: mov r11, r10
    r11 = v8850;

    // 0x142c0c034: imul r14, rax
    r14 = v9109;

    // 0x142c0c038: mov rdi, r11
    rdi = v9099;

    // 0x142c0c045: mov rax, qword ptr [rbp - 0xc8]
    rax = v7029;

    // 0x142c0c04f: add r14, r13
    r14 = v9117;

    // 0x142c0c06e: or rbx, rcx
    rbx = t81;

    // 0x142c0c078: sete sil
    rsi = t82;

    // 0x142c0c089: mov r15, r9
    r15 = v8999;

    // 0x142c0c08c: mov rbx, r9
    rbx = v8999;

    // 0x142c0c096: xor r15, r8
    r15 = t83;

    // 0x142c0c099: imul r15, r8
    r15 = t84;

    // 0x142c0c09d: mov rcx, r15
    rcx = v9246;

    // 0x142c0c0a0: shr rcx, 0x3c
    rcx = t85;

    // 0x142c0c0a4: mov r9, r15
    r9 = v9246;

    // 0x142c0c0a7: shr r9, 0x20
    r9 = t86;

    // 0x142c0c0ab: shr r9, cl
    r9 = t87;

    // 0x142c0c0ae: xor r9, r15
    r9 = t88;

    // 0x142c0c0b1: imul r9, r8
    r9 = t89;

    // 0x142c0c0b5: xor r9, rdx
    r9 = t90;

    // 0x142c0c0c2: xor rax, r9
    rax = t91;

    // 0x142c0c0d1: sete al
    rax = t92;

    // 0x142c0c0da: mov r9, rax
    r9 = v9319;

    // 0x142c0c0ee: mov r8, rbx
    r8 = v9226;

    // 0x142c0c0f1: xor r8, rsi
    r8 = t93;

    // 0x142c0c0f4: imul r8, rsi
    r8 = t94;

    // 0x142c0c0f8: mov rcx, r8
    rcx = v9350;

    // 0x142c0c0fb: shr rcx, 0x3c
    rcx = t95;

    // 0x142c0c0ff: mov rax, r8
    rax = v9350;

    // 0x142c0c102: shr rax, 0x20
    rax = t96;

    // 0x142c0c106: shr rax, cl
    rax = t97;

    // 0x142c0c109: xor rax, r8
    rax = t98;

    // 0x142c0c10c: imul rax, rsi
    rax = t99;

    // 0x142c0c110: xor rax, rdx
    rax = t100;

    // 0x142c0c11a: mov rcx, rdi
    rcx = v9123;

    // 0x142c0c11d: sub rcx, r13
    rcx = v9408;

    // 0x142c0c120: sub rcx, r12
    rcx = v9410;

    // 0x142c0c12d: add rsi, rax
    rsi = t101;

    // 0x142c0c130: add rsi, rcx
    rsi = t102;

    // 0x142c0c137: sub r11, r12
    r11 = v9160;

    // 0x142c0c13a: sub r11, rsi
    r11 = v9448;

    // 0x142c0c147: mov r15, qword ptr [rbp - 0xf0]
    r15 = v3374;

    // 0x142c0c14e: mov r8, r15
    r8 = v9466;

    // 0x142c0c151: xor r8, r9
    r8 = t103;

    // 0x142c0c154: imul r8, r9
    r8 = t104;

    // 0x142c0c158: mov rcx, r8
    rcx = v9477;

    // 0x142c0c15b: shr rcx, 0x3c
    rcx = t105;

    // 0x142c0c15f: mov rdx, r8
    rdx = v9477;

    // 0x142c0c162: shr rdx, 0x20
    rdx = t106;

    // 0x142c0c166: shr rdx, cl
    rdx = t107;

    // 0x142c0c176: xor rdx, r8
    rdx = t108;

    // 0x142c0c179: imul rdx, r9
    rdx = t109;

    // 0x142c0c187: mov r11, r15
    r11 = v9466;

    // 0x142c0c18a: xor r11, r8
    r11 = t110;

    // 0x142c0c18d: imul r11, r8
    r11 = t111;

    // 0x142c0c191: mov rcx, r11
    rcx = v9538;

    // 0x142c0c194: shr rcx, 0x3c
    rcx = t112;

    // 0x142c0c198: mov r9, r11
    r9 = v9538;

    // 0x142c0c19b: shr r9, 0x20
    r9 = t113;

    // 0x142c0c19f: shr r9, cl
    r9 = t114;

    // 0x142c0c1a2: xor r9, r11
    r9 = t115;

    // 0x142c0c1a5: imul r9, r8
    r9 = t116;

    // 0x142c0c1a9: xor rdx, r9
    rdx = t117;

    // 0x142c0c1b6: mov rax, r15
    rax = v9466;

    // 0x142c0c1b9: xor rax, r8
    rax = t118;

    // 0x142c0c1bc: imul rax, r8
    rax = t119;

    // 0x142c0c1c0: mov rcx, rax
    rcx = v9596;

    // 0x142c0c1c3: shr rcx, 0x3c
    rcx = t120;

    // 0x142c0c1c7: mov r11, rax
    r11 = v9596;

    // 0x142c0c1ca: shr r11, 0x20
    r11 = t121;

    // 0x142c0c1ce: shr r11, cl
    r11 = t122;

    // 0x142c0c1db: xor rcx, rdx
    rcx = t123;

    // 0x142c0c1de: xor r11, rax
    r11 = t124;

    // 0x142c0c1e1: imul r11, r8
    r11 = t125;

    // 0x142c0c1e5: xor r11, r9
    r11 = t126;

    // 0x142c0c1f2: xor r8, r11
    r8 = t127;

    // 0x142c0c1f5: or r8, rcx
    r8 = t128;

    // 0x142c0c202: mov rdx, r15
    rdx = v9466;

    // 0x142c0c205: xor rdx, rax
    rdx = t129;

    // 0x142c0c208: imul rdx, rax
    rdx = t130;

    // 0x142c0c20c: mov rcx, rdx
    rcx = v9679;

    // 0x142c0c20f: shr rcx, 0x3c
    rcx = t131;

    // 0x142c0c213: mov r11, rdx
    r11 = v9679;

    // 0x142c0c216: shr r11, 0x20
    r11 = t132;

    // 0x142c0c21a: shr r11, cl
    r11 = t133;

    // 0x142c0c21d: xor r11, rdx
    r11 = t134;

    // 0x142c0c220: imul r11, rax
    r11 = t135;

    // 0x142c0c224: xor r11, r9
    r11 = t136;

    // 0x142c0c231: xor rax, r11
    rax = t137;

    // 0x142c0c234: mov r11, qword ptr [rbp - 0x40]
    r11 = v3203;

    // 0x142c0c23b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v7100;

    // 0x142c0c252: or rax, r8
    rax = t138;

    // 0x142c0c25a: sete al
    rax = t139;

    // 0x142c0c25f: mov r8, rax
    r8 = v9776;

    // 0x142c0c26c: mov rdx, r15
    rdx = v9466;

    // 0x142c0c26f: xor rdx, rax
    rdx = t140;

    // 0x142c0c272: imul rdx, rax
    rdx = t141;

    // 0x142c0c276: mov rcx, rdx
    rcx = v9796;

    // 0x142c0c279: shr rcx, 0x3c
    rcx = t142;

    // 0x142c0c27d: mov r15, rdx
    r15 = v9796;

    // 0x142c0c280: shr r15, 0x20
    r15 = t143;

    // 0x142c0c284: shr r15, cl
    r15 = t144;

    // 0x142c0c287: xor r15, rdx
    r15 = t145;

    // 0x142c0c28a: imul r15, rax
    r15 = t146;

    // 0x142c0c28e: xor r15, r9
    r15 = t147;

    // 0x142c0c298: add rdi, r15
    rdi = t148;

    // 0x142c0c29b: sub rdi, r13
    rdi = v9854;

    // 0x142c0c29e: sub rdi, r12
    rdi = v9862;

    // 0x142c0c2a1: sub rdi, rbx
    rdi = v9870;

    // 0x142c0c2a4: sub rdi, rsi
    rdi = v9878;

    // 0x142c0c2b1: add rax, rdi
    rax = t149;

    // 0x142c0c2be: add r10, r12
    r10 = v9912;

    // 0x142c0c2c1: add r10, rsi
    r10 = v9920;

    // 0x142c0c2c4: add r10, rbx
    r10 = v9928;

    // 0x142c0c2d4: mov r13, r8
    r13 = v9783;

    // 0x142c0c2db: add rcx, rax
    rcx = v9946;

    // 0x142c0c2ef: mov r14, r11
    r14 = v9735;

    // 0x142c0c2f5: mov rax, qword ptr [rbp - 0xf8]
    rax = v3307;

    // 0x142c0c2fc: sub rax, rcx
    rax = t150;

    // 0x142c0c309: add rdx, rax
    rdx = t151;

    // 0x142c0c30c: mov rax, qword ptr [rbp - 0xa0]
    rax = v2956;

    // 0x142c0c313: or rax, qword ptr [rbp - 0x100]
    rax = v3169;

    // 0x142c0c31a: mov r8, qword ptr [rbp - 0x138]
    r8 = v3065;

    // 0x142c0c321: or r8, rax
    r8 = v10012;

    // 0x142c0c324: mov r11, qword ptr [rbp - 0xb0]
    r11 = v9748;

    // 0x142c0c32b: mov rax, r11
    rax = v10028;

    // 0x142c0c32e: or rax, qword ptr [rbp - 8]
    rax = v9178;

    // 0x142c0c332: mov r15, rax
    r15 = v10032;

    // 0x142c0c335: mov r10, qword ptr [rbp - 0x18]
    r10 = v9079;

    // 0x142c0c339: or r15, r10
    r15 = v10041;

    // 0x142c0c33c: mov rsi, r13
    rsi = v9954;

    // 0x142c0c346: or rsi, qword ptr [rbp - 0x58]
    rsi = v7735;

    // 0x142c0c34a: or r8, qword ptr [rbp - 0x38]
    r8 = v8697;

    // 0x142c0c34e: mov rdi, rsi
    rdi = v10063;

    // 0x142c0c351: or rdi, r8
    rdi = v10070;

    // 0x142c0c354: mov r9, r8
    r9 = v10070;

    // 0x142c0c357: or rdi, r15
    rdi = v10043;

    // 0x142c0c35a: mov r12, qword ptr [rbp - 0xa8]
    r12 = v9319;

    // 0x142c0c361: or rdi, r12
    rdi = v10088;

    // 0x142c0c364: imul rdi, rdx
    rdi = v10002;

    // 0x142c0c375: add rdx, rdi
    rdx = t152;

    // 0x142c0c399: mov rdi, rcx
    rdi = v10148;

    // 0x142c0c3b0: mov r14, r9
    r14 = v10086;

    // 0x142c0c3ba: mov rdi, qword ptr [rbp - 0x108]
    rdi = v3320;

    // 0x142c0c3c1: sub rdi, rdx
    rdi = t153;

    // 0x142c0c3c4: sub rdi, r8
    rdi = v10194;

    // 0x142c0c3c7: mov r9, rdi
    r9 = v10202;

    // 0x142c0c3d4: add rdi, r9
    rdi = t154;

    // 0x142c0c3d7: add r8, rdx
    r8 = v10139;

    // 0x142c0c3e7: or r15, rsi
    r15 = v10043;

    // 0x142c0c3ea: or r15, r12
    r15 = v10240;

    // 0x142c0c3f4: imul rdi, r15
    rdi = v10214;

    // 0x142c0c3f8: add rdx, rdi
    rdx = t155;

    // 0x142c0c402: mov rdi, qword ptr [rbp - 0x128]
    rdi = v2792;

    // 0x142c0c409: mov r9, qword ptr [rbp - 0x1a0]
    r9 = v8074;

    // 0x142c0c410: sub rdi, r9
    rdi = t156;

    // 0x142c0c413: or r13, r11
    r13 = v10028;

    // 0x142c0c423: mov rdx, qword ptr [rbp - 0x168]
    rdx = v9295;

    // 0x142c0c42a: or rdx, qword ptr [rbp - 0x180]
    rdx = t157;

    // 0x142c0c431: setne dl
    rdx = t158;

    // 0x142c0c434: or dl, bl
    rdx = t159;

    // 0x142c0c436: and dl, r8b
    rdx = t160;

    // 0x142c0c439: movzx edx, dl
    rdx = t161;

    // 0x142c0c43c: or rdx, r13
    rdx = v10345;

    // 0x142c0c43f: imul rdi, rdx
    rdi = t162;

    // 0x142c0c443: add rdi, r9
    rdi = t163;

    // 0x142c0c44d: mov rdi, qword ptr [rbp - 0x140]
    rdi = v3333;

    // 0x142c0c454: mov r8, qword ptr [rbp - 0x178]
    r8 = v8999;

    // 0x142c0c45b: sub rdi, r8
    rdi = t164;

    // 0x142c0c45e: imul rdi, rdx
    rdi = t165;

    // 0x142c0c462: add rdi, r8
    rdi = t166;

    // 0x142c0c479: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3346;

    // 0x142c0c47d: imul rdi, rbx
    rdi = t167;

    // 0x142c0c481: mov r9, rdi
    r9 = v10423;

    // 0x142c0c48e: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v7947;

    // 0x142c0c499: add r8, r9
    r8 = v10427;

    // 0x142c0c49c: mov r11, r8
    r11 = v10437;

    // 0x142c0c49f: imul rdi, rbx
    rdi = t168;

    // 0x142c0c4a3: add rdi, qword ptr [rbp - 0x1c8]
    rdi = v10447;

    // 0x142c0c4aa: mov r15, qword ptr [rbp - 8]
    r15 = v9178;

    // 0x142c0c4ae: or r15, r12
    r15 = v10095;

    // 0x142c0c4b1: mov rbx, qword ptr [rbp - 0x1b8]
    rbx = v8004;

    // 0x142c0c4bc: add r11, rbx
    r11 = v10445;

    // 0x142c0c4bf: sub rdi, rbx
    rdi = v10451;

    // 0x142c0c4c6: add rdi, r11
    rdi = v10474;

    // 0x142c0c4d0: mov r8, qword ptr [rbp - 0x78]
    r8 = v2880;

    // 0x142c0c4d4: sub rcx, r8
    rcx = v10148;

    // 0x142c0c4f6: mov rcx, r8
    rcx = v10513;

    // 0x142c0c4f9: sub r11, rdi
    r11 = v10539;

    // 0x142c0c500: add r11, rdi
    r11 = v10533;

    // 0x142c0c503: or rsi, rax
    rsi = v10032;

    // 0x142c0c506: or rsi, r12
    rsi = v10095;

    // 0x142c0c514: add r11, rax
    r11 = v10579;

    // 0x142c0c528: mov rax, qword ptr [rbp - 0x60]
    rax = v3387;

    // 0x142c0c52c: imul rsi, rax
    rsi = t169;

    // 0x142c0c530: mov r8, rsi
    r8 = v10623;

    // 0x142c0c533: mov rsi, qword ptr [rbp - 0x1b0]
    rsi = v8138;

    // 0x142c0c548: add rsi, r8
    rsi = v10627;

    // 0x142c0c54b: imul rax, rdi
    rax = t170;

    // 0x142c0c54f: add rax, qword ptr [rbp - 0x1d0]
    rax = v10645;

    // 0x142c0c556: mov rdi, qword ptr [rbp - 0x1c0]
    rdi = v8195;

    // 0x142c0c565: add rsi, rdi
    rsi = v10637;

    // 0x142c0c568: sub rax, rdi
    rax = v10649;

    // 0x142c0c576: add rax, rsi
    rax = v10674;

    // 0x142c0c57d: mov rax, qword ptr [rbp - 0x110]
    rax = v3400;

    // 0x142c0c584: sub rax, rcx
    rax = v10724;

    // 0x142c0c587: mov rsi, qword ptr [rbp - 0x190]
    rsi = v8675;

    // 0x142c0c5a8: imul rsi, rax
    rsi = v10726;

    // 0x142c0c5ac: add rsi, rcx
    rsi = v10761;

    // 0x142c0c5c0: mov rax, qword ptr [rbp - 0x98]
    rax = v3413;

    // 0x142c0c5c7: imul rcx, rax
    rcx = t171;

    // 0x142c0c5cb: mov rdi, rcx
    rdi = v10795;

    // 0x142c0c5ce: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v7801;

    // 0x142c0c5e3: add rcx, rdi
    rcx = v10799;

    // 0x142c0c5e6: imul rax, rsi
    rax = t172;

    // 0x142c0c5ea: add rax, qword ptr [rbp - 0xe8]
    rax = v10817;

    // 0x142c0c5f1: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v7858;

    // 0x142c0c5fc: add rcx, rsi
    rcx = v10809;

    // 0x142c0c5ff: sub rax, rsi
    rax = v10821;

    // 0x142c0c606: add rax, rcx
    rax = v10835;

    // 0x142c0c610: mov rax, qword ptr [rbp - 0xb8]
    rax = v3426;

    // 0x142c0c617: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7716;

    // 0x142c0c61b: sub rax, rcx
    rax = t173;

    // 0x142c0c61e: imul rax, rdx
    rax = t174;

    // 0x142c0c622: add rax, rcx
    rax = t175;

    // 0x142c0c62c: mov rax, qword ptr [rbp - 0x148]
    rax = v3439;

    // 0x142c0c633: mov rcx, qword ptr [rbp - 0x68]
    rcx = v7879;

    // 0x142c0c637: sub rax, rcx
    rax = t176;

    // 0x142c0c63a: imul rax, rdx
    rax = t177;

    // 0x142c0c63e: add rax, rcx
    rax = t178;

    // 0x142c0c648: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3721;

    // 0x142c0c64c: mov r8, qword ptr [rbp - 0x88]
    r8 = v3795;

    // 0x142c0c653: mov r15, qword ptr [rbp - 0x130]
    r15 = v4209;

    // 0x142c0c65a: mov r9, qword ptr [rbp - 0x90]
    r9 = v3551;

    // 0x142c0c665: add rax, r8
    rax = v10946;

    // 0x142c0c668: add rax, rsi
    rax = v10944;

    // 0x142c0c66b: mov rdi, qword ptr [rbp - 0x48]
    rdi = v5706;

    // 0x142c0c673: mov r10, qword ptr [rbp - 0x120]
    r10 = v3467;

    // 0x142c0c682: mov r13, r11
    r13 = v10976;

    // 0x142c0c685: sub r13, rcx
    r13 = v10989;

    // 0x142c0c688: add r11, rsi
    r11 = v10944;

    // 0x142c0c68b: sub r11, rcx
    r11 = v10999;

    // 0x142c0c69a: add rcx, rcx
    rcx = v11028;

    // 0x142c0c69d: sub r11, rcx
    r11 = v11007;

    // 0x142c0c6aa: add r9, rsi
    r9 = v10944;

    // 0x142c0c6ad: add r9, r8
    r9 = v10946;

    // 0x142c0c6b0: mov r14, qword ptr [rbp - 0x118]
    r14 = v3850;

    // 0x142c0c6bb: add r8, rax
    r8 = v10962;

    // 0x142c0c6be: mov rsi, r10
    rsi = v10974;

    // 0x142c0c6c1: sub rsi, rdi
    rsi = v11090;

    // 0x142c0c6c4: add r9, rsi
    r9 = v11092;

    // 0x142c0c6c7: add rsi, rax
    rsi = v10962;

    // 0x142c0c6ca: sub r8, rdi
    r8 = v11082;

    // 0x142c0c6cd: add rcx, rcx
    rcx = v11055;

    // 0x142c0c6d0: mov rax, r9
    rax = v11100;

    // 0x142c0c6d3: mov r12, r9
    r12 = v11100;

    // 0x142c0c6d6: sub rax, rcx
    rax = v11132;

    // 0x142c0c6d9: sub rsi, rcx
    rsi = v11108;

    // 0x142c0c6dc: sub r8, rcx
    r8 = v11116;

    // 0x142c0c6df: mov rbx, rax
    rbx = v11136;

    // 0x142c0c6e5: add rax, rax
    rax = v11162;

    // 0x142c0c6ec: sub rsi, rax
    rsi = v11144;

    // 0x142c0c6ef: sub r8, rax
    r8 = v11152;

    // 0x142c0c6f2: mov rdx, rsi
    rdx = v11188;

    // 0x142c0c6f8: add rsi, rsi
    rsi = v11206;

    // 0x142c0c6fb: mov rcx, qword ptr [rbp - 0x80]
    rcx = v3346;

    // 0x142c0c6ff: mov eax, ecx
    rax = t179;

    // 0x142c0c708: lea r14, [r8 + rax]
    r14 = v11224;

    // 0x142c0c70c: sub r14, rsi
    r14 = v11237;

    // 0x142c0c70f: mov r9, r8
    r9 = v11196;

    // 0x142c0c712: sub r9, rsi
    r9 = v11247;

    // 0x142c0c71a: add rax, rax
    rax = v11259;

    // 0x142c0c71d: mov r10, r14
    r10 = v11239;

    // 0x142c0c720: sub r14, rax
    r14 = v11239;

    // 0x142c0c723: mov eax, r14d
    rax = t179;

    // 0x142c0c726: and eax, 0x43f1dfd1
    rax = t180;

    // 0x142c0c72b: add eax, eax
    rax = t181;

    // 0x142c0c72d: mov r15, r14
    r15 = v11276;

    // 0x142c0c735: add r14, rcx
    r14 = t182;

    // 0x142c0c738: mov rcx, r14
    rcx = v11307;

    // 0x142c0c73b: sub r14, rax
    r14 = t183;

    // 0x142c0c748: mov rax, r11
    rax = v11043;

    // 0x142c0c763: mov rbx, qword ptr [rbp - 0x50]
    rbx = v11144;

    // 0x142c0c771: and r10, rdi
    r10 = t184;

    // 0x142c0c77a: and r15, rdi
    r15 = t185;

    // 0x142c0c77d: and rcx, rdi
    rcx = t186;

    // 0x142c0c787: mov rcx, qword ptr [rbp - 0x78]
    rcx = v10976;

    // 0x142c0c798: mov rdx, qword ptr [rbp - 0x110]
    rdx = v11007;

    // 0x142c0c7d8: seta bl
    rbx = t187;

    // 0x142c0c7e0: seta cl
    rcx = t188;

    // 0x142c0c7e3: mov r10, qword ptr [rbp - 0x48]
    r10 = v11347;

    // 0x142c0c7f4: and r14, rdi
    r14 = t189;

    // 0x142c0c7f7: mov rdx, qword ptr [rbp - 0x80]
    rdx = v11438;

    // 0x142c0c7fe: adc r13d, ecx
    r13 = t190;

    // 0x142c0c827: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8308;

    // 0x142c0c82b: mov rcx, qword ptr [rcx + rdx]
    rcx = v7257;

    // 0x142c0c82f: mov r12, qword ptr [rbp - 0x1d8]
    r12 = v2673;

    // 0x142c0c836: mov r10, qword ptr [rbp - 0x188]
    r10 = v9960;

    // 0x142c0c841: mov rdx, qword ptr [rbp - 0x100]
    rdx = v10118;

    // 0x142c0c84d: mov rdx, qword ptr [rbp - 0x108]
    rdx = v10269;

    // 0x142c0c859: mov rdx, qword ptr [rbp - 0x128]
    rdx = v10358;

    // 0x142c0c865: mov rdx, qword ptr [rbp - 0x140]
    rdx = v10393;

    // 0x142c0c871: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v10494;

    // 0x142c0c880: mov rdx, qword ptr [rbp - 0x28]
    rdx = v10593;

    // 0x142c0c88c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v10705;

    // 0x142c0c898: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10765;

    // 0x142c0c8a4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v10855;

    // 0x142c0c8b3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v10890;

    // 0x142c0c8c2: adc eax, ebx
    rax = t191;

    // 0x142c0c8c4: mov rdx, qword ptr [rbp - 0x148]
    rdx = v10925;

    // 0x142c0c8d3: sub eax, r13d
    rax = t192;

    // 0x142c0c8d6: shl rax, 0x25
    rax = t193;

    // 0x142c0c8da: or rax, r14
    rax = t194;

    // 0x142c0c8e7: imul rdx, rax
    rdx = t195;

    // 0x142c0c8eb: add rdx, qword ptr [rbp - 0x1e0]
    rdx = t196;

    // 0x142c0c8f2: mov r14, qword ptr [rbp - 0x138]
    r14 = v10086;

    // 0x142c0c8fd: mov rax, qword ptr [rbp - 0x150]
    rax = t197;

    // 0x142c0c904: sub rax, rdx
    rax = v11914;

    // 0x142c0c907: imul rax, qword ptr [rbp - 0xa0]
    rax = v11916;

    // 0x142c0c90f: mov rsi, rax
    rsi = v11924;

    // 0x142c0c912: add rdx, qword ptr [rbp - 0x1e8]
    rdx = v4242;

    // 0x142c0c926: add rax, rsi
    rax = t198;

    // 0x142c0c93b: mov r8, qword ptr [rbp - 0x158]
    r8 = v3294;

    // 0x142c0c945: mov rbx, qword ptr [rbp - 0x18]
    rbx = v9079;

    // 0x142c0c949: imul rax, rbx
    rax = v11971;

    // 0x142c0c94d: sub rcx, rax
    rcx = t199;

    // 0x142c0c95a: add rdx, rcx
    rdx = t200;

    // 0x142c0c95d: mov r11, qword ptr [rbp - 8]
    r11 = v10461;

    // 0x142c0c96f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3203;

    // 0x142c0c979: sub rcx, rdx
    rcx = v12020;

    // 0x142c0c989: add rdx, rax
    rdx = v11981;

    // 0x142c0c999: mov r15, qword ptr [rbp - 0x170]
    r15 = v10300;

    // 0x142c0c9a4: add rax, rsi
    rax = v12056;

    // 0x142c0c9af: mov r9, qword ptr [rbp - 0x70]
    r9 = v8777;

    // 0x142c0c9c8: sub rax, r9
    rax = v12104;

    // 0x142c0c9dc: mov rdi, qword ptr [rbp - 0x160]
    rdi = v3361;

    // 0x142c0c9e3: mov rax, rdi
    rax = v12134;

    // 0x142c0c9e6: sub rax, r9
    rax = v12136;

    // 0x142c0c9e9: mov rdx, rax
    rdx = v12138;

    // 0x142c0c9ec: sub rdx, rcx
    rdx = v12146;

    // 0x142c0ca04: add rax, qword ptr [rbp - 0xf0]
    rax = t201;

    // 0x142c0ca0b: sub rax, rcx
    rax = v12170;

    // 0x142c0ca0e: sub rax, rsi
    rax = v12178;

    // 0x142c0ca1b: add rdx, rax
    rdx = t202;

    // 0x142c0ca26: mov rax, r9
    rax = v12091;

    // 0x142c0ca29: add rax, r8
    rax = v11969;

    // 0x142c0ca2c: add rax, rcx
    rax = v12210;

    // 0x142c0ca2f: add rax, rsi
    rax = v12218;

    // 0x142c0ca32: mov rcx, rax
    rcx = v12226;

    // 0x142c0ca42: add rax, rdx
    rax = v12238;

    // 0x142c0ca57: add rax, qword ptr [rbp - 0xc8]
    rax = t203;

    // 0x142c0ca66: mov rdx, r8
    rdx = v11969;

    // 0x142c0ca6c: mov r8, rdi
    r8 = v12134;

    // 0x142c0ca7c: add rcx, rax
    rcx = v12293;

    // 0x142c0caad: add rdx, rcx
    rdx = v12332;

    // 0x142c0cab0: imul rdx, rbx
    rdx = v12334;

    // 0x142c0cab7: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7735;

    // 0x142c0cabf: sub rcx, rsi
    rcx = v12346;

    // 0x142c0cac2: mov r9, rsi
    r9 = v12356;

    // 0x142c0cad6: sub rcx, rsi
    rcx = v12360;

    // 0x142c0caea: add rax, r8
    rax = v12289;

    // 0x142c0caf0: add rax, r9
    rax = v12414;

    // 0x142c0caf3: add rax, rsi
    rax = v12422;

    // 0x142c0caf6: add rax, rdi
    rax = v12430;

    // 0x142c0cb10: pop rbp
    rbp = v2057;

    // 0x141534212: mov rbp, rsp
    rbp = v12477;

    // 0x14153421c: mov rax, qword ptr [r12]
    rax = v11706;

    // 0x141534227: mov rax, qword ptr [r12 + 8]
    rax = v11719;

    // 0x141534230: mov rax, qword ptr [r12 + 0x30]
    rax = v11732;

    // 0x141534239: mov r9, qword ptr [r12 + 0x48]
    r9 = v11745;

    // 0x141534242: mov r10, qword ptr [r12 + 0xa8]
    r10 = v2315;

    // 0x14153424a: mov r13, qword ptr [r12 + 0x198]
    r13 = v12070;

    // 0x14153427c: mov rcx, rdx
    rcx = v12585;

    // 0x14153427f: mov r11, rdx
    r11 = v12585;

    // 0x141534292: mov rsi, qword ptr [r12 + 0x50]
    rsi = v11758;

    // 0x14153429e: imul rdx, rdi
    rdx = v12607;

    // 0x1415342a8: mov r15, qword ptr [r12 + 0x88]
    r15 = v11771;

    // 0x1415342b7: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x1415342c6: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1415342d5: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v11784;

    // 0x1415342e4: mov rbx, qword ptr [r12 + 0xf8]
    rbx = v11797;

    // 0x1415342f3: mov rdx, qword ptr [r12 + 0x100]
    rdx = v11810;

    // 0x141534302: mov r14, qword ptr [r12 + 0x120]
    r14 = v11823;

    // 0x141534311: mov rcx, qword ptr [r12 + 0x150]
    rcx = v11836;

    // 0x141534320: mov r8, qword ptr [r12 + 0x158]
    r8 = v11858;

    // 0x14153432f: mov rcx, qword ptr [r12 + 0x170]
    rcx = v11948;

    // 0x141534359: mov rcx, r11
    rcx = v12595;

    // 0x14153436c: imul rdx, rdi
    rdx = v12812;

    // 0x141534391: mov rcx, r11
    rcx = v12595;

    // 0x1415343a4: imul rdx, rdi
    rdx = v12874;

    // 0x1415343c9: mov rcx, r11
    rcx = v12595;

    // 0x1415343dc: imul rdx, rdi
    rdx = v12936;

    // 0x141534401: mov rcx, r11
    rcx = v12595;

    // 0x141534414: imul rdx, rdi
    rdx = v12998;

    // 0x141534439: mov rcx, r11
    rcx = v12595;

    // 0x14153444c: imul rdx, rdi
    rdx = v13060;

    // 0x141534471: mov rcx, r11
    rcx = v12595;

    // 0x141534484: imul rdx, rdi
    rdx = v13122;

    // 0x1415344a9: mov rcx, r11
    rcx = v12595;

    // 0x1415344bc: imul rdx, rdi
    rdx = v13184;

    // 0x1415344d0: mov rdx, qword ptr [rbp - 0x130]
    rdx = v12739;

    // 0x1415344e8: mov rcx, r11
    rcx = v12595;

    // 0x1415344fb: imul rdx, rdi
    rdx = v13248;

    // 0x14153450f: mov rdx, qword ptr [rbp - 0x100]
    rdx = v12765;

    // 0x141534527: mov rdx, r11
    rdx = v12595;

    // 0x14153452a: mov r8, r11
    r8 = v12595;

    // 0x141534541: mov rdx, r10
    rdx = v12551;

    // 0x14153454e: imul rcx, rdi
    rcx = v13325;

    // 0x141534552: mov r9, rdi
    r9 = v12581;

    // 0x1415345ad: add rax, rsi
    rax = v13452;

    // 0x1415345bd: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12512;

    // 0x1415345c1: sub rcx, rsi
    rcx = t204;

    // 0x1415345ce: add rdx, rcx
    rdx = t205;

    // 0x1415345d5: add rdx, rsi
    rdx = v13481;

    // 0x1415345f3: mov rax, r8
    rax = v13302;

    // 0x141534606: imul rax, rdi
    rax = v13547;

    // 0x14153467a: add rdi, r8
    rdi = v13664;

    // 0x14153468a: mov rsi, r10
    rsi = v12551;

    // 0x1415346e3: mov r12, r10
    r12 = v12551;

    // 0x1415346ec: imul rbx, r9
    rbx = v13761;

    // 0x141534707: add rbx, r15
    rbx = v13829;

    // 0x14153471e: mov r15, r10
    r15 = v12551;

    // 0x14153472b: mov r10, r8
    r10 = v13883;

    // 0x14153472e: mov r8, qword ptr [rbp - 0xa8]
    r8 = v13335;

    // 0x141534738: mov r14, r8
    r14 = v13895;

    // 0x14153475c: mov r12, r8
    r12 = v13935;

    // 0x1415347a6: mov rbx, qword ptr [rbp - 0x38]
    rbx = v13597;

    // 0x1415347b8: mov r8, qword ptr [rbp - 0x18]
    r8 = v13715;

    // 0x1415347cb: add rcx, r10
    rcx = v13891;

    // 0x1415347e5: mov r14, qword ptr [rbp - 0x30]
    r14 = v12581;

    // 0x1415347e9: imul r9, r14
    r9 = v14000;

    // 0x141534816: mov rsi, rcx
    rsi = v14164;

    // 0x141534824: mov rax, qword ptr [rbp - 8]
    rax = v12595;

    // 0x14153484c: sub rax, rcx
    rax = v14231;

    // 0x14153485f: add r9, rcx
    r9 = v14257;

    // 0x14153486a: add r9, rdx
    r9 = v14265;

    // 0x141534897: imul rdx, r14
    rdx = v14324;

    // 0x14153489b: mov rbx, r14
    rbx = v14111;

    // 0x1415348ab: mov r14, r13
    r14 = v12553;

    // 0x1415348d8: mov r10, rcx
    r10 = v14393;

    // 0x1415348e9: mov rsi, qword ptr [rbp - 0x28]
    rsi = v12525;

    // 0x1415348ed: mov rdx, rsi
    rdx = v14409;

    // 0x1415348f0: xor rdx, rax
    rdx = t206;

    // 0x1415348f3: imul rdx, rax
    rdx = t207;

    // 0x1415348f7: mov rcx, rdx
    rcx = v14420;

    // 0x1415348fa: shr rcx, 0x3c
    rcx = t208;

    // 0x1415348fe: mov rdi, rdx
    rdi = v14420;

    // 0x141534901: shr rdi, 0x20
    rdi = t209;

    // 0x141534905: shr rdi, cl
    rdi = t210;

    // 0x141534908: add r10, r8
    r10 = v14401;

    // 0x14153490f: xor rdi, rdx
    rdi = t211;

    // 0x141534912: imul rdi, rax
    rdi = t212;

    // 0x141534920: mov rdx, rsi
    rdx = v14409;

    // 0x141534923: xor rdx, r8
    rdx = t213;

    // 0x141534926: imul rdx, r8
    rdx = t214;

    // 0x14153492a: mov rcx, rdx
    rcx = v14490;

    // 0x14153492d: shr rcx, 0x3c
    rcx = t215;

    // 0x141534931: mov rax, rdx
    rax = v14490;

    // 0x141534934: shr rax, 0x20
    rax = t216;

    // 0x141534938: shr rax, cl
    rax = t217;

    // 0x14153493b: xor rax, rdx
    rax = t218;

    // 0x141534948: mov r13, rsi
    r13 = v14409;

    // 0x14153494b: xor r13, r15
    r13 = t219;

    // 0x14153494e: imul r13, r15
    r13 = t220;

    // 0x141534952: mov rcx, r13
    rcx = v14537;

    // 0x141534955: shr rcx, 0x3c
    rcx = t221;

    // 0x141534959: mov rdx, r13
    rdx = v14537;

    // 0x14153495c: shr rdx, 0x20
    rdx = t222;

    // 0x141534960: shr rdx, cl
    rdx = t223;

    // 0x141534963: imul rax, r8
    rax = t224;

    // 0x141534967: xor rdx, r13
    rdx = t225;

    // 0x14153496a: imul rdx, r15
    rdx = t226;

    // 0x141534978: mov r15, rsi
    r15 = v14409;

    // 0x14153497b: xor r15, r8
    r15 = t227;

    // 0x14153497e: imul r15, r8
    r15 = t228;

    // 0x141534982: mov rcx, r15
    rcx = v14592;

    // 0x141534985: shr rcx, 0x3c
    rcx = t229;

    // 0x141534989: mov r13, r15
    r13 = v14592;

    // 0x14153498c: shr r13, 0x20
    r13 = t230;

    // 0x141534990: shr r13, cl
    r13 = t231;

    // 0x141534993: xor r13, r15
    r13 = t232;

    // 0x141534996: imul r13, r8
    r13 = t233;

    // 0x1415349a1: xor rax, rdi
    rax = t234;

    // 0x1415349a4: xor rdx, rdi
    rdx = t235;

    // 0x1415349a7: xor r13, rdi
    r13 = t236;

    // 0x1415349bb: setne dil
    rdi = t237;

    // 0x1415349c6: sete sil
    rsi = t238;

    // 0x1415349d6: xor rcx, rdx
    rcx = t239;

    // 0x1415349d9: setne dil
    rdi = t240;

    // 0x1415349f0: xor rdx, rax
    rdx = t241;

    // 0x1415349f3: setne dil
    rdi = t242;

    // 0x141534a00: or rdx, rcx
    rdx = t243;

    // 0x141534a03: sete al
    rax = t244;

    // 0x141534a06: and esi, eax
    rsi = t245;

    // 0x141534a16: mov r12, qword ptr [rbp - 0xa0]
    r12 = v12687;

    // 0x141534a2b: mov r15, rax
    r15 = v14800;

    // 0x141534a2e: xor r15, rdi
    r15 = v14804;

    // 0x141534a35: mov rcx, r15
    rcx = v14815;

    // 0x141534a3c: mov r10, r15
    r10 = v14815;

    // 0x141534a50: mov rdx, rax
    rdx = v14800;

    // 0x141534a53: mov r8, rax
    r8 = v14800;

    // 0x141534a56: xor rdx, r13
    rdx = v14844;

    // 0x141534a5d: mov rcx, rdx
    rcx = v14857;

    // 0x141534a64: mov rax, rdx
    rax = v14857;

    // 0x141534a96: mov rdi, r8
    rdi = v14848;

    // 0x141534aa0: xor rdi, rax
    rdi = v14924;

    // 0x141534aa7: mov rcx, rdi
    rcx = v14946;

    // 0x141534aae: mov r15, rdi
    r15 = v14946;

    // 0x141534ad2: mov r11, rbx
    r11 = v14336;

    // 0x141534aec: mov rdi, r8
    rdi = v14848;

    // 0x141534aef: xor rdi, rdx
    rdi = v15033;

    // 0x141534af6: mov rcx, rdi
    rcx = v15044;

    // 0x141534afd: mov r15, rdi
    r15 = v15044;

    // 0x141534b11: mov r8, r11
    r8 = v15084;

    // 0x141534b29: mov rdx, rcx
    rdx = v15117;

    // 0x141534b36: mov rdi, r12
    rdi = v14798;

    // 0x141534b39: xor rdi, rax
    rdi = v15121;

    // 0x141534b40: mov rcx, rdi
    rcx = v15132;

    // 0x141534b47: mov rsi, rdi
    rsi = v15132;

    // 0x141534b6c: mov rdi, r12
    rdi = v14798;

    // 0x141534b6f: xor rdi, rax
    rdi = v15192;

    // 0x141534b76: mov rcx, rdi
    rcx = v15203;

    // 0x141534b7d: mov r11, rdi
    r11 = v15203;

    // 0x141534b9b: mov rdi, r12
    rdi = v14798;

    // 0x141534b9e: xor rdi, rax
    rdi = v15250;

    // 0x141534ba5: mov rcx, rdi
    rcx = v15261;

    // 0x141534bac: mov r15, rdi
    r15 = v15261;

    // 0x141534bda: mov rdx, qword ptr [rbp - 0x80]
    rdx = v14164;

    // 0x141534be4: mov rbx, r14
    rbx = v14347;

    // 0x141534bf1: mov rdi, r12
    rdi = v14798;

    // 0x141534bfb: mov rax, qword ptr [rbp - 0x18]
    rax = v14035;

    // 0x141534c11: xor rdi, rax
    rdi = v15372;

    // 0x141534c18: mov rcx, rdi
    rcx = v15381;

    // 0x141534c1f: mov r13, rdi
    r13 = v15381;

    // 0x141534c33: mov r8, qword ptr [rbp - 0x88]
    r8 = v14062;

    // 0x141534c3a: mov r14, qword ptr [rbp - 0xf0]
    r14 = v13841;

    // 0x141534c71: mov rax, qword ptr [rbp - 0x68]
    rax = v14081;

    // 0x141534c75: mov rdx, qword ptr [rax + r12]
    rdx = v15412;

    // 0x141534c81: or rcx, rax
    rcx = v15490;

    // 0x141534c8b: mov r13, qword ptr [rbp - 0x30]
    r13 = v15163;

    // 0x141534c8f: or rcx, r13
    rcx = v15521;

    // 0x141534c92: mov rdi, rcx
    rdi = v15523;

    // 0x141534c9c: mov rax, qword ptr [rbp - 0x100]
    rax = v12765;

    // 0x141534ca3: mov rcx, rax
    rcx = v15543;

    // 0x141534ca6: mov r8, qword ptr [rbp - 0x60]
    r8 = v14778;

    // 0x141534caa: imul rcx, r8
    rcx = t246;

    // 0x141534cbf: imul r11, rcx
    r11 = t247;

    // 0x141534cc3: mov rcx, r11
    rcx = v15566;

    // 0x141534cc6: sub rcx, rax
    rcx = t248;

    // 0x141534cc9: mov rax, qword ptr [rbp - 0x138]
    rax = v12713;

    // 0x141534cd0: add rax, rcx
    rax = t249;

    // 0x141534cd3: mov r15, qword ptr [rbp - 0x58]
    r15 = v15006;

    // 0x141534cd7: imul rax, r15
    rax = v15582;

    // 0x141534ce2: sub r11, rax
    r11 = t250;

    // 0x141534cf4: sub rcx, rax
    rcx = t251;

    // 0x141534cf7: sub rcx, rdi
    rcx = v15641;

    // 0x141534cfa: mov rax, qword ptr [rbp - 0x70]
    rax = v14096;

    // 0x141534cfe: add rcx, qword ptr [rax + r12]
    rcx = t252;

    // 0x141534d10: mov rcx, qword ptr [rbp - 0x20]
    rcx = v14449;

    // 0x141534d25: mov rdi, qword ptr [rbp - 8]
    rdi = v12595;

    // 0x141534d39: mov rdi, qword ptr [rbp - 0x38]
    rdi = v14134;

    // 0x141534d3d: or rdi, qword ptr [rbp - 0x10]
    rdi = v15722;

    // 0x141534d41: imul rdi, rcx
    rdi = v15714;

    // 0x141534d59: mov r12, rcx
    r12 = v15745;

    // 0x141534d63: mov r14, qword ptr [rbp - 0xa0]
    r14 = v12687;

    // 0x141534d6a: mov rax, r14
    rax = v15766;

    // 0x141534d7b: mov r11, qword ptr [rbp - 0x28]
    r11 = v12525;

    // 0x141534d7f: xor r11, r9
    r11 = t253;

    // 0x141534d82: imul r11, r9
    r11 = t254;

    // 0x141534d86: mov rcx, r11
    rcx = v15788;

    // 0x141534d89: shr rcx, 0x3c
    rcx = t255;

    // 0x141534d8d: mov rbx, r11
    rbx = v15788;

    // 0x141534d90: shr rbx, 0x20
    rbx = t256;

    // 0x141534d94: shr rbx, cl
    rbx = t257;

    // 0x141534d9b: xor rbx, r11
    rbx = t258;

    // 0x141534d9e: imul rbx, r9
    rbx = t259;

    // 0x141534da2: xor rbx, qword ptr [rbp - 0xe8]
    rbx = t260;

    // 0x141534dba: mov rdi, qword ptr [rbp - 0x128]
    rdi = v14848;

    // 0x141534dc1: xor rdi, rax
    rdi = v15853;

    // 0x141534dc8: mov rcx, rdi
    rcx = v15864;

    // 0x141534dcf: mov r9, rdi
    r9 = v15864;

    // 0x141534dd6: shr r9, cl
    r9 = v15879;

    // 0x141534ded: add rax, rbx
    rax = t261;

    // 0x141534df0: imul rax, r8
    rax = t262;

    // 0x141534dfe: sub rcx, rax
    rcx = t263;

    // 0x141534e01: imul rcx, r15
    rcx = v15927;

    // 0x141534e05: add rcx, rax
    rcx = t264;

    // 0x141534e08: sub r9, rcx
    r9 = t265;

    // 0x141534e15: add r10, r9
    r10 = t266;

    // 0x141534e1c: add r10, rcx
    r10 = v15939;

    // 0x141534e29: mov rdi, r14
    rdi = v15766;

    // 0x141534e2c: xor rdi, rax
    rdi = v15977;

    // 0x141534e33: mov rcx, rdi
    rcx = v15988;

    // 0x141534e3a: mov r8, rdi
    r8 = v15988;

    // 0x141534e55: mov r11, r10
    r11 = v15969;

    // 0x141534e58: neg r11
    r11 = t267;

    // 0x141534e65: sub r12, r10
    r12 = t268;

    // 0x141534e6d: mov rcx, r11
    rcx = v16048;

    // 0x141534e70: sub rcx, r12
    rcx = v16070;

    // 0x141534e87: add r13, rcx
    r13 = t269;

    // 0x141534e8f: add r12, r13
    r12 = v16109;

    // 0x141534e92: sub r11, r12
    r11 = v16048;

    // 0x141534e9f: mov rbx, rdx
    rbx = v15488;

    // 0x141534ea9: mov rcx, rbx
    rcx = v16140;

    // 0x141534eb0: mov r15, rbx
    r15 = v16140;

    // 0x141534eb7: shr r15, cl
    r15 = v16155;

    // 0x141534ec4: add rcx, r11
    rcx = t270;

    // 0x141534ec7: mov rsi, rcx
    rsi = v16171;

    // 0x141534edb: mov r11, rdx
    r11 = v15488;

    // 0x141534ee5: mov rcx, r11
    rcx = v16203;

    // 0x141534eec: mov rbx, r11
    rbx = v16203;

    // 0x141534f17: mov r14, rdx
    r14 = v15488;

    // 0x141534f1a: mov rdi, rdx
    rdi = v15488;

    // 0x141534f28: mov rcx, r14
    rcx = v16283;

    // 0x141534f2f: mov r15, r14
    r15 = v16283;

    // 0x141534f50: mov rax, qword ptr [rbp - 0x120]
    rax = v14347;

    // 0x141534f5a: mov r14, qword ptr [rbp - 0x10]
    r14 = v13407;

    // 0x141534f8a: mov r11, rdi
    r11 = v16263;

    // 0x141534f94: mov rcx, r11
    rcx = v16411;

    // 0x141534f9b: mov r14, r11
    r14 = v16411;

    // 0x141534fd2: mov rsi, qword ptr [rbp - 0x50]
    rsi = v12512;

    // 0x141534fd6: sub rsi, r14
    rsi = t271;

    // 0x141534fe3: add rsi, r11
    rsi = t272;

    // 0x141534fe6: mov rcx, rsi
    rcx = v16509;

    // 0x141534fe9: imul rcx, qword ptr [rbp - 0x60]
    rcx = t273;

    // 0x141534fee: add r14, rcx
    r14 = t274;

    // 0x141534ff1: sub r11, r14
    r11 = t275;

    // 0x141534ff4: mov rdx, qword ptr [rbp - 0x98]
    rdx = v12615;

    // 0x141534ffb: lea r15, [r11 + rdx]
    r15 = t276;

    // 0x141534fff: imul r15, qword ptr [rbp - 0x58]
    r15 = v16541;

    // 0x141535004: add rcx, r15
    rcx = t277;

    // 0x141535007: sub rsi, rcx
    rsi = t278;

    // 0x14153500a: mov r8, qword ptr [rbp - 0xe0]
    r8 = v15523;

    // 0x141535015: sub r11, r15
    r11 = t279;

    // 0x141535018: sub r11, r8
    r11 = v16569;

    // 0x14153501b: mov rax, qword ptr [rbp - 0x40]
    rax = v15488;

    // 0x14153501f: add r11, rax
    r11 = t280;

    // 0x141535033: mov rcx, rax
    rcx = v16604;

    // 0x14153503a: mov r9, rax
    r9 = v16604;

    // 0x141535048: mov rdx, qword ptr [rbp - 8]
    rdx = v16475;

    // 0x14153505c: mov rcx, qword ptr [rbp - 0x148]
    rcx = v16072;

    // 0x141535063: sub rcx, r13
    rcx = v16673;

    // 0x141535066: mov rax, qword ptr [rbp - 0x150]
    rax = v16365;

    // 0x14153506d: sub rcx, rax
    rcx = v16675;

    // 0x141535070: mov rdi, rcx
    rdi = v16685;

    // 0x141535080: add rcx, rdi
    rcx = t281;

    // 0x141535083: add r10, qword ptr [rbp - 0x90]
    r10 = t282;

    // 0x14153508a: add r10, r12
    r10 = v16713;

    // 0x14153508d: add r10, rax
    r10 = v16721;

    // 0x141535094: add r10, rcx
    r10 = v16729;

    // 0x141535097: add r15, r14
    r15 = t283;

    // 0x14153509a: sub rsi, r8
    rsi = v16555;

    // 0x14153509d: add r15, r8
    r15 = v16749;

    // 0x1415350a0: mov rbx, qword ptr [rbp - 0x20]
    rbx = v16352;

    // 0x1415350a8: sub rsi, r11
    rsi = v16757;

    // 0x1415350ab: add r15, r11
    r15 = v16765;

    // 0x1415350b8: add rcx, r15
    rcx = t284;

    // 0x1415350bf: mov rdi, rdx
    rdi = v16637;

    // 0x1415350c6: add rcx, rsi
    rcx = v16797;

    // 0x1415350d3: lea rdx, [rax + r10]
    rdx = t285;

    // 0x1415350d7: add rdx, 0x599bf
    rdx = t286;

    // 0x1415350e5: mov r10, qword ptr [rbp - 0xf8]
    r10 = v11704;

    // 0x1415350f3: mov rax, qword ptr [rbp - 0xd0]
    rax = v14688;

    // 0x1415350fa: or rax, qword ptr [rbp - 0xc0]
    rax = t287;

    // 0x141535101: mov r9, qword ptr [rbp - 0xc8]
    r9 = v14719;

    // 0x141535108: or r9, rax
    r9 = t288;

    // 0x14153510b: mov r15, qword ptr [rbp - 0x58]
    r15 = v15006;

    // 0x14153510f: or r9, r15
    r9 = t289;

    // 0x141535112: or r9, qword ptr [rbp - 0xb8]
    r9 = v16897;

    // 0x141535127: mov r8, qword ptr [rbp - 0x28]
    r8 = v12525;

    // 0x14153512b: imul rsi, r8
    rsi = t290;

    // 0x14153512f: mov r11, qword ptr [rbp - 0x30]
    r11 = v15163;

    // 0x141535133: or r9, r11
    r9 = v16904;

    // 0x141535136: imul r9, r8
    r9 = t291;

    // 0x141535144: mov rax, r9
    rax = v16930;

    // 0x141535147: imul rax, rcx
    rax = t292;

    // 0x14153514b: add rax, rsi
    rax = t293;

    // 0x14153514e: imul r9, rdx
    r9 = t294;

    // 0x14153515c: mov r14, qword ptr [rbp - 0x120]
    r14 = v14347;

    // 0x14153516a: imul rsi, r8
    rsi = t295;

    // 0x141535175: add rdx, rsi
    rdx = t296;

    // 0x141535182: add rsi, rdx
    rsi = t297;

    // 0x141535185: mov rdx, r8
    rdx = v16915;

    // 0x141535188: imul rdx, rcx
    rdx = t298;

    // 0x14153518c: add rsi, r9
    rsi = t299;

    // 0x14153518f: add rdx, r9
    rdx = t300;

    // 0x141535196: add rax, rsi
    rax = v16942;

    // 0x141535199: sub rdx, rsi
    rdx = v17011;

    // 0x1415351a0: add rdx, rax
    rdx = v17023;

    // 0x1415351b4: mov rax, qword ptr [rbp - 0x48]
    rax = v12538;

    // 0x1415351b8: sub rax, r9
    rax = t301;

    // 0x1415351c5: add rdx, rax
    rdx = t302;

    // 0x1415351cc: mov rdx, qword ptr [rbp - 0x78]
    rdx = v13895;

    // 0x1415351f2: mov rax, qword ptr [rbp - 0xa8]
    rax = v13335;

    // 0x1415351fc: mov r12, qword ptr [rbp - 0x108]
    r12 = v12648;

    // 0x141535203: add rax, r12
    rax = t303;

    // 0x141535217: lea rcx, [rax + rsi]
    rcx = t304;

    // 0x14153521b: mov rax, qword ptr [rbp - 0x60]
    rax = v14778;

    // 0x14153521f: imul rcx, rax
    rcx = t305;

    // 0x141535239: add rsi, rdx
    rsi = v17106;

    // 0x14153523c: imul rsi, rax
    rsi = t306;

    // 0x141535244: mov rdx, rax
    rdx = v17180;

    // 0x141535251: imul rax, rdx
    rax = t307;

    // 0x141535266: imul r13, rdx
    r13 = t308;

    // 0x14153526a: mov r10, qword ptr [rbp - 0x68]
    r10 = v15490;

    // 0x14153526e: or rdx, r10
    rdx = v17226;

    // 0x141535271: or rdx, r15
    rdx = t309;

    // 0x141535274: mov r8, qword ptr [rbp - 0x80]
    r8 = v15468;

    // 0x141535278: or rdx, r8
    rdx = v17260;

    // 0x14153527b: mov rax, r11
    rax = v16921;

    // 0x14153527e: or rdx, r11
    rdx = v17269;

    // 0x141535281: or rax, r15
    rax = v16895;

    // 0x141535284: mov r11, rax
    r11 = v17285;

    // 0x141535291: mov rax, qword ptr [rbp - 0x90]
    rax = v12499;

    // 0x1415352b4: sub rax, rdi
    rax = v17296;

    // 0x1415352d6: sub rax, rcx
    rax = v17342;

    // 0x1415352f4: add rax, r13
    rax = t310;

    // 0x1415352f7: imul rax, r11
    rax = v17411;

    // 0x1415352fb: mov rbx, r11
    rbx = v17292;

    // 0x141535305: sub r13, rax
    r13 = t311;

    // 0x141535312: add rax, r13
    rax = t312;

    // 0x141535320: sub r13, rax
    r13 = v17436;

    // 0x14153532d: lea rsi, [rax + r13]
    rsi = t313;

    // 0x141535335: mov r10, r8
    r10 = v17267;

    // 0x14153533f: sub r13, rsi
    r13 = v17469;

    // 0x14153534c: add rsi, r13
    rsi = t314;

    // 0x14153534f: mov r8, qword ptr [rbp - 0x20]
    r8 = v16352;

    // 0x14153535e: sub r13, rsi
    r13 = v17498;

    // 0x141535361: add r13, rax
    r13 = t315;

    // 0x14153536f: mov rsi, qword ptr [rbp - 0x118]
    rsi = v13377;

    // 0x141535376: or rsi, rax
    rsi = v17562;

    // 0x141535379: mov r11, qword ptr [rbp - 8]
    r11 = v16637;

    // 0x14153537d: or rsi, r11
    rsi = v17564;

    // 0x141535387: mov rdi, qword ptr [rbp - 0x70]
    rdi = v15659;

    // 0x141535393: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15607;

    // 0x141535397: sub rsi, qword ptr [rbp - 0x88]
    rsi = v17608;

    // 0x14153539e: sub rsi, rdi
    rsi = v17610;

    // 0x1415353b5: or r11, r8
    r11 = v17516;

    // 0x1415353b8: or rdx, r11
    rdx = v17278;

    // 0x1415353bb: imul rdx, qword ptr [rbp - 0x48]
    rdx = t316;

    // 0x1415353cd: add rdi, rdx
    rdi = t317;

    // 0x1415353d0: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11704;

    // 0x1415353e8: mov rdi, qword ptr [rbp - 0x98]
    rdi = v12615;

    // 0x1415353ef: sub rdi, rcx
    rdi = t318;

    // 0x1415353fc: add rdx, rdi
    rdx = t319;

    // 0x1415353ff: mov rdi, qword ptr [rbp - 0x38]
    rdi = v14134;

    // 0x141535403: or rdi, rax
    rdi = v17738;

    // 0x141535413: or rdi, r10
    rdi = v17740;

    // 0x141535416: or rdi, r11
    rdi = v17757;

    // 0x14153541d: imul rdx, rdi
    rdx = v17730;

    // 0x141535421: add rax, rdx
    rax = t320;

    // 0x141535428: mov r9, r12
    r9 = v17155;

    // 0x14153542b: mov r15, r12
    r15 = v17155;

    // 0x14153542e: shr r15, 2
    r15 = t321;

    // 0x14153543f: imul r15d, eax
    r15 = t322;

    // 0x141535443: mov rcx, qword ptr [rbp - 0x158]
    rcx = v15745;

    // 0x14153545e: mov rdx, r14
    rdx = v16956;

    // 0x141535471: mov rax, rcx
    rax = v17847;

    // 0x141535474: xor rax, r15
    rax = t323;

    // 0x141535481: imul rcx, rax
    rcx = t324;

    // 0x14153548f: imul rsi, r12
    rsi = t325;

    // 0x14153549d: sub rdi, qword ptr [rbp - 0x10]
    rdi = t326;

    // 0x1415354a1: mov r12, rdi
    r12 = v17902;

    // 0x1415354a4: sub r12, qword ptr [rbp - 0x110]
    r12 = t327;

    // 0x1415354ab: sub r12, qword ptr [rbp - 0x50]
    r12 = t328;

    // 0x1415354af: add rsi, r12
    rsi = t329;

    // 0x1415354b2: mov r8, rbx
    r8 = v17423;

    // 0x1415354b9: imul rsi, rbx
    rsi = v17928;

    // 0x1415354bd: sub r12, rsi
    r12 = t330;

    // 0x1415354c0: add r12, rcx
    r12 = t331;

    // 0x1415354cd: mov rcx, rdx
    rcx = v17860;

    // 0x14153551a: mov rax, qword ptr [rbp - 0x78]
    rax = v17106;

    // 0x14153551e: sub rax, qword ptr [rbp - 0x28]
    rax = t332;

    // 0x141535528: shr r9, cl
    r9 = t333;

    // 0x14153552b: mov rcx, qword ptr [rbp - 0x128]
    rcx = v14848;

    // 0x141535532: add rcx, rax
    rcx = v18062;

    // 0x14153553f: imul rdx, r9
    rdx = t334;

    // 0x141535543: add rdx, rax
    rdx = t335;

    // 0x141535546: add r9, rax
    r9 = t336;

    // 0x141535549: add rax, qword ptr [rbp - 0xa0]
    rax = v18062;

    // 0x141535550: imul rcx, r8
    rcx = v18094;

    // 0x141535554: sub rdx, rcx
    rdx = t337;

    // 0x141535557: mov r8, qword ptr [rbp - 0x68]
    r8 = v15490;

    // 0x14153555f: sub r9, rcx
    r9 = t338;

    // 0x141535562: sub r9, rdx
    r9 = v18150;

    // 0x141535570: sub rax, rcx
    rax = t339;

    // 0x141535573: sub rax, rdx
    rax = v18181;

    // 0x141535576: sub rax, r9
    rax = v18189;

    // 0x141535581: mov r9, r11
    r9 = v17660;

    // 0x141535584: or r9, r10
    r9 = v17485;

    // 0x141535587: add rdi, qword ptr [rbp - 0xa8]
    rdi = t340;

    // 0x14153558e: mov rax, qword ptr [rbp - 0x50]
    rax = v17127;

    // 0x141535599: add rax, qword ptr [rbp - 0x10]
    rax = t341;

    // 0x14153559d: sub rdi, rsi
    rdi = t342;

    // 0x1415355a0: add rax, rsi
    rax = t343;

    // 0x1415355a7: sub rdi, r12
    rdi = v18255;

    // 0x1415355aa: add rax, r12
    rax = v18263;

    // 0x1415355ad: mov rsi, rax
    rsi = v18283;

    // 0x1415355ba: add rax, rsi
    rax = t344;

    // 0x1415355c1: add rax, rdi
    rax = v18295;

    // 0x1415355c4: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v11704;

    // 0x1415355d2: mov r12, qword ptr [rbp - 0x188]
    r12 = v12674;

    // 0x1415355d9: sub r12, rbx
    r12 = t345;

    // 0x1415355e6: add rax, r12
    rax = t346;

    // 0x1415355e9: mov rdi, qword ptr [rbp - 0x118]
    rdi = v17573;

    // 0x1415355f0: imul rdi, rax
    rdi = v18340;

    // 0x141535601: add rax, rdi
    rax = t347;

    // 0x14153560b: mov rax, qword ptr [rbp - 0x28]
    rax = v17211;

    // 0x14153560f: add rax, qword ptr [rbp - 0x168]
    rax = t348;

    // 0x141535616: add rax, rcx
    rax = t349;

    // 0x141535619: add rax, rdx
    rax = v18393;

    // 0x14153561c: add rax, qword ptr [rbp - 0x108]
    rax = v18401;

    // 0x141535623: add rax, qword ptr [rbp - 0x78]
    rax = v18409;

    // 0x14153562e: mov r12, rsi
    r12 = v18315;

    // 0x14153563f: mov r10, qword ptr [rbp - 0x30]
    r10 = v17423;

    // 0x141535643: mov rcx, r10
    rcx = v18444;

    // 0x141535646: mov r11, qword ptr [rbp - 0x178]
    r11 = v12700;

    // 0x14153564d: imul rcx, r11
    rcx = v18448;

    // 0x14153565b: imul rdx, rcx
    rdx = t350;

    // 0x141535669: imul rdi, rcx
    rdi = t351;

    // 0x14153566d: add rdx, r11
    rdx = t352;

    // 0x141535670: mov rcx, rdi
    rcx = v18462;

    // 0x141535673: sub rcx, r11
    rcx = t353;

    // 0x141535676: add rcx, rax
    rcx = t354;

    // 0x141535679: mov rsi, r8
    rsi = v18144;

    // 0x141535680: add rdx, rcx
    rdx = v18466;

    // 0x141535683: sub rdi, rcx
    rdi = v18462;

    // 0x14153568a: add rdi, rdx
    rdi = v18498;

    // 0x141535695: mov rcx, qword ptr [rbp - 0x138]
    rcx = v12713;

    // 0x14153569c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v17982;

    // 0x1415356a0: sub rcx, rdx
    rcx = t355;

    // 0x1415356ad: add rax, rcx
    rax = t356;

    // 0x1415356bd: mov r8, qword ptr [rbp - 0x38]
    r8 = v17764;

    // 0x1415356c1: imul rax, r8
    rax = v18551;

    // 0x1415356c5: add rcx, rax
    rcx = t357;

    // 0x1415356de: xor rax, r15
    rax = t358;

    // 0x1415356eb: imul rcx, rax
    rcx = t359;

    // 0x1415356ef: mov rax, r10
    rax = v18444;

    // 0x1415356f2: mov rdi, qword ptr [rbp - 0x170]
    rdi = v12726;

    // 0x1415356f9: imul rax, rdi
    rax = v18619;

    // 0x141535707: imul rdx, rax
    rdx = t360;

    // 0x14153570b: add rdx, rdi
    rdx = t361;

    // 0x14153570e: sub rcx, rdi
    rcx = t362;

    // 0x14153571b: imul rdi, rax
    rdi = t363;

    // 0x14153571f: add rcx, rdi
    rcx = t364;

    // 0x141535726: add rdx, rcx
    rdx = v18631;

    // 0x141535729: sub rdi, rcx
    rdi = v18649;

    // 0x141535730: add rdi, rdx
    rdi = v18665;

    // 0x14153573b: mov rcx, qword ptr [rbp - 0x130]
    rcx = v12739;

    // 0x141535742: mov rdx, qword ptr [rbp - 0x98]
    rdx = v18022;

    // 0x141535749: sub rcx, rdx
    rcx = t365;

    // 0x141535756: add rax, rcx
    rax = t366;

    // 0x141535766: imul rax, r8
    rax = v18718;

    // 0x14153576a: add rcx, rax
    rcx = t367;

    // 0x141535775: mov rcx, qword ptr [rbp - 0x180]
    rcx = v12752;

    // 0x14153577c: mov rsi, qword ptr [rbp - 8]
    rsi = v18042;

    // 0x141535780: sub rcx, rsi
    rcx = t368;

    // 0x14153578d: add rax, rcx
    rax = t369;

    // 0x141535790: imul rax, r8
    rax = v18773;

    // 0x1415357a1: add rcx, rax
    rcx = t370;

    // 0x1415357b6: imul rax, qword ptr [rbp - 0xf0]
    rax = t371;

    // 0x1415357be: add rax, qword ptr [rbp - 0x100]
    rax = t372;

    // 0x1415357c5: add rax, qword ptr [rbp - 0x160]
    rax = t373;

    // 0x1415357cc: add rax, qword ptr [rbp - 0x88]
    rax = v18828;

    // 0x1415357d3: add rax, qword ptr [rbp - 0x70]
    rax = v18836;

    // 0x1415357d7: mov rcx, qword ptr [rbp - 0x18]
    rcx = v17626;

    // 0x1415357db: add rcx, rax
    rcx = v18844;

    // 0x1415357e6: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v17368;

    // 0x1415357ed: add rcx, qword ptr [rbp - 0x58]
    rcx = v17306;

    // 0x1415357fb: add rax, rcx
    rax = v18883;

    // 0x1415357fe: add rax, qword ptr [rbp - 0x40]
    rax = v18885;

    // 0x14153580a: mov rax, qword ptr [rbp - 0x60]
    rax = v17323;

    // 0x14153580e: add rax, qword ptr [rbp - 0xe8]
    rax = t374;

    // 0x14153581d: mov rax, qword ptr [rbp - 0xb8]
    rax = v17230;

    // 0x141535824: add rax, qword ptr [rbp - 0xb0]
    rax = t375;

    // 0x14153582b: add rax, qword ptr [rbp - 0x90]
    rax = t376;

    // 0x141535832: add rax, qword ptr [rbp - 0xd0]
    rax = v18943;

    // 0x141535839: add rax, qword ptr [rbp - 0xc8]
    rax = v18951;

    // 0x141535840: add rax, qword ptr [rbp - 0xc0]
    rax = v18959;

    // 0x141535847: add rax, r13
    rax = v18967;

    // 0x14153584a: mov rcx, rax
    rcx = v18975;

    // 0x141535857: add rax, rcx
    rax = t377;

    // 0x14153585a: add rax, qword ptr [rbp - 0xe0]
    rax = t378;

    // 0x141535868: pop rbp
    rbp = v12472;

    // 0x14049bb4e: mov rsp, r12
    rsp = v18436;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v16822;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v17043;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v17688;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v17786;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v18307;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v18364;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v18417;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v18518;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v18575;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v18685;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v18740;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v18795;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v18854;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14001cc8e: mov rsi, rdx
    rsi = v19085;

    // 0x14001cc91: mov rdi, rcx
    rdi = v19029;

    // 0x14001cc9e: mov rdx, rcx
    rdx = v19029;

    // 0x14001cca1: imul rdx, rax
    rdx = t379;

    // 0x14001cca5: mov r12, rdx
    r12 = v19219;

    // 0x14001cca8: shr r12, 0x20
    r12 = t380;

    // 0x14001ccac: mov rcx, rdx
    rcx = v19219;

    // 0x14001ccaf: shr rcx, 0x3c
    rcx = t381;

    // 0x14001ccb3: shr r12, cl
    r12 = t382;

    // 0x14001ccb6: xor r12, rdx
    r12 = t383;

    // 0x14001ccb9: imul r12, rax
    r12 = t384;

    // 0x14001ccbd: xor r12, rdi
    r12 = t385;

    // 0x14001ccca: imul rax, r12
    rax = t386;

    // 0x14001ccd5: neg rax
    rax = t387;

    // 0x14001cd06: mov rax, r15
    rax = v19292;

    // 0x14001cd0d: pop rbx
    rbx = v19079;

    // 0x14001cd0e: pop rbp
    rbp = v19071;

    // 0x14001cd0f: pop rdi
    rdi = v19081;

    // 0x14001cd10: pop rsi
    rsi = v19049;

    // 0x14001cd11: pop r12
    r12 = v19039;

    // 0x14001cd13: pop r13
    r13 = v19063;

    // 0x14001cd15: pop r14
    r14 = v19041;

    // 0x14001cd17: pop r15
    r15 = v19065;

    // 0x14038d0ae: pop rax
    rax = v19299;

    // 0x14038d0c9: pop rax
    rax = v19556;

    // 0x14038d18b: pop rbx
    rbx = v19309;

    // 0x14038d18c: pop rax
    rax = v19603;

    // 0x140212ec3: mov rax, qword ptr [r12]
    rax = v19952;

    // 0x142c0acf4: mov rbp, rsp
    rbp = v20045;

    // 0x142c0acf7: sub rsp, 0x1f8
    rsp = 0x7fff001fec38;

    // 0x142c0acfe: mov r11, qword ptr [r12 + 0x48]
    r11 = v19321;

    // 0x142c0ad03: mov rax, qword ptr [r12 + 0xf0]
    rax = v19681;

    // 0x142c0ad0b: mov r15, qword ptr [r12 + 0x198]
    r15 = v20006;

    // 0x142c0ad27: sub rdi, r11
    rdi = t388;

    // 0x142c0ad41: mov r9, rax
    r9 = v20069;

    // 0x142c0ad44: mov rbx, rax
    rbx = v20069;

    // 0x142c0ad47: xor r9, rsi
    r9 = v20102;

    // 0x142c0ad4e: mov rcx, r9
    rcx = v20115;

    // 0x142c0ad55: mov rax, r9
    rax = v20115;

    // 0x142c0ad6c: mov r10, rbx
    r10 = v20106;

    // 0x142c0ad6f: mov r14, rbx
    r14 = v20106;

    // 0x142c0ad72: xor r10, r9
    r10 = v20151;

    // 0x142c0ad79: mov rcx, r10
    rcx = v20164;

    // 0x142c0ad80: mov rbx, r10
    rbx = v20164;

    // 0x142c0adbb: mov r9, r14
    r9 = v20155;

    // 0x142c0adc2: xor r9, rax
    r9 = v20244;

    // 0x142c0adc9: mov rcx, r9
    rcx = v20266;

    // 0x142c0add0: mov r10, r9
    r10 = v20266;

    // 0x142c0ae06: or rcx, rsi
    rcx = v20224;

    // 0x142c0ae16: mov r9, r14
    r9 = v20155;

    // 0x142c0ae19: xor r9, rsi
    r9 = v20369;

    // 0x142c0ae20: mov rcx, r9
    rcx = v20380;

    // 0x142c0ae27: mov r10, r9
    r10 = v20380;

    // 0x142c0ae5f: lea rax, [rdx + rdi]
    rax = t389;

    // 0x142c0ae63: imul rax, rcx
    rax = v20468;

    // 0x142c0ae67: mov r9, rcx
    r9 = v20461;

    // 0x142c0ae74: mov rbx, r15
    rbx = v20071;

    // 0x142c0ae9b: mov rcx, r13
    rcx = v20511;

    // 0x142c0ae9e: sub rcx, r11
    rcx = t390;

    // 0x142c0aea1: add rdx, rcx
    rdx = t391;

    // 0x142c0aea4: sub rdx, rax
    rdx = t392;

    // 0x142c0aea7: add r8, r11
    r8 = t393;

    // 0x142c0aeaa: add r8, rax
    r8 = t394;

    // 0x142c0aeb1: mov r15, rsi
    r15 = v20509;

    // 0x142c0aeb4: add r8, rdx
    r8 = v20547;

    // 0x142c0aeb7: mov rax, qword ptr [r12]
    rax = v19985;

    // 0x142c0aec2: mov rax, qword ptr [r12 + 8]
    rax = v19272;

    // 0x142c0aece: mov rax, qword ptr [r12 + 0x30]
    rax = v19035;

    // 0x142c0aeda: mov rax, qword ptr [r12 + 0x50]
    rax = v19327;

    // 0x142c0aee6: mov rax, qword ptr [r12 + 0x88]
    rax = v19318;

    // 0x142c0aef2: mov r14, qword ptr [r12 + 0xa8]
    r14 = v19590;

    // 0x142c0aefa: mov rax, qword ptr [r12 + 0xc0]
    rax = v19665;

    // 0x142c0af09: mov rax, qword ptr [r12 + 0xe8]
    rax = v19059;

    // 0x142c0af18: mov rax, qword ptr [r12 + 0xf8]
    rax = v19324;

    // 0x142c0af24: mov rax, qword ptr [r12 + 0x100]
    rax = v19330;

    // 0x142c0af33: mov rax, qword ptr [r12 + 0x120]
    rax = v19312;

    // 0x142c0af42: mov rax, qword ptr [r12 + 0x150]
    rax = v19678;

    // 0x142c0af51: mov rax, qword ptr [r12 + 0x158]
    rax = v19315;

    // 0x142c0af60: mov rax, qword ptr [r12 + 0x170]
    rax = v19219;

    // 0x142c0af9e: lea rsi, [rdx + rdi]
    rsi = t395;

    // 0x142c0afa2: imul rsi, r9
    rsi = v20774;

    // 0x142c0afa6: add rdx, rcx
    rdx = t396;

    // 0x142c0afa9: sub rdx, rsi
    rdx = t397;

    // 0x142c0afac: add rax, r11
    rax = t398;

    // 0x142c0afaf: add rax, rsi
    rax = t399;

    // 0x142c0afb6: add rax, rdx
    rax = v20804;

    // 0x142c0afe7: lea rsi, [rdx + rdi]
    rsi = t400;

    // 0x142c0afeb: imul rsi, r9
    rsi = v20858;

    // 0x142c0afef: mov r8, r9
    r8 = v20474;

    // 0x142c0aff2: add rdx, rcx
    rdx = t401;

    // 0x142c0aff5: sub rdx, rsi
    rdx = t402;

    // 0x142c0aff8: add rax, r11
    rax = t403;

    // 0x142c0affb: add rax, rsi
    rax = t404;

    // 0x142c0b002: add rax, rdx
    rax = v20890;

    // 0x142c0b02d: lea rsi, [rdx + rdi]
    rsi = t405;

    // 0x142c0b031: imul rsi, r8
    rsi = v20933;

    // 0x142c0b035: add rdx, rcx
    rdx = t406;

    // 0x142c0b038: sub rdx, rsi
    rdx = t407;

    // 0x142c0b03b: add rax, r11
    rax = t408;

    // 0x142c0b045: add rax, rsi
    rax = t409;

    // 0x142c0b04c: add rax, rdx
    rax = v20974;

    // 0x142c0b060: mov rdx, r8
    rdx = v20864;

    // 0x142c0b063: imul rdx, rdi
    rdx = v20084;

    // 0x142c0b081: add rdi, rsi
    rdi = t410;

    // 0x142c0b084: add rsi, rcx
    rsi = t411;

    // 0x142c0b087: sub rcx, rdx
    rcx = t412;

    // 0x142c0b08a: add rdx, r11
    rdx = t413;

    // 0x142c0b09b: imul rdi, r8
    rdi = v21034;

    // 0x142c0b09f: sub rsi, rdi
    rsi = t414;

    // 0x142c0b0a2: add rax, r11
    rax = t415;

    // 0x142c0b0a5: add rax, rdi
    rax = t416;

    // 0x142c0b0ac: add rax, rsi
    rax = v21103;

    // 0x142c0b0eb: mov rsi, rdx
    rsi = v21149;

    // 0x142c0b0ee: imul rcx, r8
    rcx = v21167;

    // 0x142c0b0f2: mov rdx, r8
    rdx = v20864;

    // 0x142c0b108: add r10, rax
    r10 = v21209;

    // 0x142c0b14b: imul rcx, rdx
    rcx = v21278;

    // 0x142c0b16f: add r8, rax
    r8 = v21352;

    // 0x142c0b190: imul rcx, rdx
    rcx = v21402;

    // 0x142c0b1a4: add rdi, rax
    rdi = v21432;

    // 0x142c0b1ab: mov rax, r9
    rax = v20912;

    // 0x142c0b1b1: mov r14, qword ptr [rbp - 0x90]
    r14 = v20826;

    // 0x142c0b1be: mov rdx, rax
    rdx = v21463;

    // 0x142c0b213: mov rsi, rdx
    rsi = v21484;

    // 0x142c0b283: mov rsi, qword ptr [rbp - 0x10]
    rsi = v21240;

    // 0x142c0b30f: mov rax, qword ptr [rbp - 0x90]
    rax = v20826;

    // 0x142c0b31b: mov rax, qword ptr [rbp - 0x130]
    rax = v21484;

    // 0x142c0b40d: mov rdx, qword ptr [rbp - 0x48]
    rdx = v21444;

    // 0x142c0b42f: mov rcx, qword ptr [rbp - 0x58]
    rcx = v21169;

    // 0x142c0b436: imul rcx, qword ptr [rbp - 0x20]
    rcx = v22415;

    // 0x142c0b44e: add rdx, rax
    rdx = v22451;

    // 0x142c0b455: mov rax, qword ptr [rbp - 0x50]
    rax = v20996;

    // 0x142c0b45c: mov r12, qword ptr [rbp - 0x98]
    r12 = v20688;

    // 0x142c0b466: lea esi, [rax + r12]
    rsi = t417;

    // 0x142c0b46a: mov rdi, rax
    rdi = v22482;

    // 0x142c0b46d: mov ebx, esi
    rbx = t417;

    // 0x142c0b46f: sub esi, r8d
    rsi = t417;

    // 0x142c0b472: sub esi, r8d
    rsi = t417;

    // 0x142c0b475: mov ecx, r12d
    rcx = t418;

    // 0x142c0b47d: and ecx, edx
    rcx = t419;

    // 0x142c0b47f: and ebx, edx
    rbx = t420;

    // 0x142c0b481: and esi, edx
    rsi = t421;

    // 0x142c0b48b: mov r15, rdi
    r15 = v22498;

    // 0x142c0b491: mov r9d, r12d
    r9 = t422;

    // 0x142c0b494: shr r9d, 0xb
    r9 = t423;

    // 0x142c0b498: lea r10d, [rdx + r9]
    r10 = t423;

    // 0x142c0b49c: and r9d, r13d
    r9 = t424;

    // 0x142c0b4b6: add r10d, edi
    r10 = t423;

    // 0x142c0b4b9: mov r11d, r10d
    r11 = t423;

    // 0x142c0b4bc: sub r10d, eax
    r10 = t423;

    // 0x142c0b4bf: sub r10d, ecx
    r10 = t423;

    // 0x142c0b4c2: mov r14d, r10d
    r14 = t423;

    // 0x142c0b4c5: shl r10d, 0xb
    r10 = t425;

    // 0x142c0b4c9: or r10d, esi
    r10 = t426;

    // 0x142c0b4cc: and r11d, r13d
    r11 = t427;

    // 0x142c0b4cf: and r14d, r13d
    r14 = t428;

    // 0x142c0b4d8: mov esi, r12d
    rsi = t429;

    // 0x142c0b4db: shr esi, 0x16
    rsi = t430;

    // 0x142c0b521: add esi, ebx
    rsi = t430;

    // 0x142c0b523: add esi, r9d
    rsi = t430;

    // 0x142c0b526: sub esi, edi
    rsi = t430;

    // 0x142c0b528: shl esi, 0x16
    rsi = t431;

    // 0x142c0b530: and r10d, eax
    r10 = t432;

    // 0x142c0b533: or r10d, esi
    r10 = t433;

    // 0x142c0b551: mov rcx, qword ptr [rbp - 0x58]
    rcx = v21169;

    // 0x142c0b558: imul rcx, qword ptr [rbp - 0x20]
    rcx = v22908;

    // 0x142c0b570: add rdx, rax
    rdx = v22944;

    // 0x142c0b577: mov rcx, qword ptr [rbp - 0x88]
    rcx = v21070;

    // 0x142c0b580: mov rax, qword ptr [rbp - 0x120]
    rax = v20742;

    // 0x142c0b58c: mov r9, rax
    r9 = v22979;

    // 0x142c0b591: mov r11, rsi
    r11 = v22981;

    // 0x142c0b59e: mov r8, rcx
    r8 = v22975;

    // 0x142c0b5db: mov rbx, r9
    rbx = v22990;

    // 0x142c0b664: mov rax, qword ptr [rbp - 0x88]
    rax = v21070;

    // 0x142c0b672: mov rax, qword ptr [rbp - 0x48]
    rax = v22981;

    // 0x142c0b69a: mov r8, qword ptr [rbp - 0x10]
    r8 = v22463;

    // 0x142c0b73e: mov rdx, qword ptr [rbp - 0x58]
    rdx = v21169;

    // 0x142c0b745: imul rdx, qword ptr [rbp - 0x20]
    rdx = v23694;

    // 0x142c0b75d: add r14, rax
    r14 = v23730;

    // 0x142c0b760: mov rsi, qword ptr [rbp - 0x118]
    rsi = v21125;

    // 0x142c0b769: mov rdx, qword ptr [rbp - 0x60]
    rdx = v20662;

    // 0x142c0b76f: lea r10d, [rsi + rdx]
    r10 = t434;

    // 0x142c0b773: mov rcx, rdx
    rcx = v23754;

    // 0x142c0b776: mov ebx, r10d
    rbx = t434;

    // 0x142c0b779: sub r10d, eax
    r10 = t434;

    // 0x142c0b77c: sub r10d, eax
    r10 = t434;

    // 0x142c0b782: mov rdx, rsi
    rdx = v23750;

    // 0x142c0b78d: and ebx, esi
    rbx = t435;

    // 0x142c0b78f: and r10d, esi
    r10 = t436;

    // 0x142c0b797: mov r9d, ecx
    r9 = t437;

    // 0x142c0b79a: shr r9d, 0xb
    r9 = t438;

    // 0x142c0b7a0: mov r12, rdx
    r12 = v23788;

    // 0x142c0b7ac: add esi, r9d
    rsi = t438;

    // 0x142c0b7bb: seta r11b
    r11 = t439;

    // 0x142c0b7d4: mov r15, qword ptr [rbp - 0x30]
    r15 = v22956;

    // 0x142c0b7df: add esi, r11d
    rsi = t440;

    // 0x142c0b7e2: mov r15d, esi
    r15 = t440;

    // 0x142c0b7e5: and r15d, edi
    r15 = t441;

    // 0x142c0b7e8: sub esi, edx
    rsi = t440;

    // 0x142c0b7ea: sub esi, r8d
    rsi = t440;

    // 0x142c0b7ed: and edi, esi
    rdi = t442;

    // 0x142c0b7ef: shl esi, 0xb
    rsi = t443;

    // 0x142c0b7f2: or esi, r10d
    rsi = t444;

    // 0x142c0b7f5: mov rcx, qword ptr [rbp - 0x60]
    rcx = v20662;

    // 0x142c0b7f9: mov ebx, ecx
    rbx = t445;

    // 0x142c0b7fb: shr ebx, 0x16
    rbx = t446;

    // 0x142c0b80e: seta r12b
    r12 = t447;

    // 0x142c0b812: add r9d, r11d
    r9 = t448;

    // 0x142c0b81f: sete r10b
    r10 = t449;

    // 0x142c0b823: and r10d, r11d
    r10 = t450;

    // 0x142c0b826: or r10d, r12d
    r10 = t451;

    // 0x142c0b84f: add ecx, ebx
    rcx = t446;

    // 0x142c0b851: add ecx, r10d
    rcx = t452;

    // 0x142c0b854: sub ecx, r11d
    rcx = t452;

    // 0x142c0b85c: and esi, eax
    rsi = t453;

    // 0x142c0b85e: shl ecx, 0x16
    rcx = t454;

    // 0x142c0b861: or esi, ecx
    rsi = t455;

    // 0x142c0b87b: mov r14, qword ptr [rbp - 0x40]
    r14 = v20478;

    // 0x142c0b89f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v21175;

    // 0x142c0b8a3: imul r8, rdi
    r8 = v24219;

    // 0x142c0b8aa: mov r9, qword ptr [rbp - 8]
    r9 = v21177;

    // 0x142c0b8ae: mov rcx, r9
    rcx = v24241;

    // 0x142c0b8c1: mov rcx, rax
    rcx = v24255;

    // 0x142c0b8d6: setb bl
    rbx = t456;

    // 0x142c0b8ef: mov r10, rsi
    r10 = v24302;

    // 0x142c0b902: sub rdx, rcx
    rdx = v24315;

    // 0x142c0b912: imul rsi, r10
    rsi = 0x0;

    // 0x142c0b916: mov r11, r10
    r11 = v24304;

    // 0x142c0b930: seta r10b
    r10 = 0x0;

    // 0x142c0b934: sub rax, rcx
    rax = v24255;

    // 0x142c0b937: mov r13, qword ptr [rbp - 0x38]
    r13 = v20634;

    // 0x142c0b93e: add r8, rcx
    r8 = v24387;

    // 0x142c0b941: sub rax, rsi
    rax = v24377;

    // 0x142c0b944: add r8, rsi
    r8 = v24395;

    // 0x142c0b952: add r8, rax
    r8 = v24411;

    // 0x142c0b962: mov rcx, qword ptr [rbp - 0x160]
    rcx = v20636;

    // 0x142c0b969: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v20701;

    // 0x142c0b970: sub rcx, rdx
    rcx = t457;

    // 0x142c0b973: add rcx, rax
    rcx = t458;

    // 0x142c0b980: add rax, rcx
    rax = t459;

    // 0x142c0b983: imul rax, rdi
    rax = v24473;

    // 0x142c0b987: movabs rcx, 0xc6c10dc93ef02306
    rcx = 0xc6c10dc93ef02306;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t460;
    *(uint8_t*)0x7fff001fee4e = t461;
    *(uint8_t*)0x7fff001fee4d = t462;
    *(uint8_t*)0x7fff001fee4c = t463;
    *(uint8_t*)0x7fff001fee4b = t464;
    *(uint8_t*)0x7fff001fee4a = t465;
    *(uint8_t*)0x7fff001fee49 = t466;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t467;
    *(uint8_t*)0x7fff001fee76 = t468;
    *(uint8_t*)0x7fff001fee75 = t469;
    *(uint8_t*)0x7fff001fee74 = t470;
    *(uint8_t*)0x7fff001fee73 = t471;
    *(uint8_t*)0x7fff001fee72 = t472;
    *(uint8_t*)0x7fff001fee71 = t473;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t474;
    *(uint8_t*)0x7fff001fee96 = t475;
    *(uint8_t*)0x7fff001fee95 = t476;
    *(uint8_t*)0x7fff001fee94 = t477;
    *(uint8_t*)0x7fff001fee93 = t478;
    *(uint8_t*)0x7fff001fee92 = t479;
    *(uint8_t*)0x7fff001fee91 = t480;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t481;
    *(uint8_t*)0x7fff001feece = t482;
    *(uint8_t*)0x7fff001feecd = t483;
    *(uint8_t*)0x7fff001feecc = t484;
    *(uint8_t*)0x7fff001feecb = t485;
    *(uint8_t*)0x7fff001feeca = t486;
    *(uint8_t*)0x7fff001feec9 = t487;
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
    *(uint8_t*)0x7fff001fee27 = t488;
    *(uint8_t*)0x7fff001fee26 = t489;
    *(uint8_t*)0x7fff001fee25 = t490;
    *(uint8_t*)0x7fff001fee24 = t491;
    *(uint8_t*)0x7fff001fee23 = t492;
    *(uint8_t*)0x7fff001fee22 = t493;
    *(uint8_t*)0x7fff001fee21 = t494;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t495;
    *(uint8_t*)0x7fff001fef2e = t496;
    *(uint8_t*)0x7fff001fef2d = t497;
    *(uint8_t*)0x7fff001fef2c = t498;
    *(uint8_t*)0x7fff001fef2b = t499;
    *(uint8_t*)0x7fff001fef2a = t500;
    *(uint8_t*)0x7fff001fef29 = t501;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t502;
    *(uint8_t*)0x7fff001fef3e = t503;
    *(uint8_t*)0x7fff001fef3d = t504;
    *(uint8_t*)0x7fff001fef3c = t505;
    *(uint8_t*)0x7fff001fef3b = t506;
    *(uint8_t*)0x7fff001fef3a = t507;
    *(uint8_t*)0x7fff001fef39 = t508;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t509;
    *(uint8_t*)0x7fff001fef46 = t510;
    *(uint8_t*)0x7fff001fef45 = t511;
    *(uint8_t*)0x7fff001fef44 = t512;
    *(uint8_t*)0x7fff001fef43 = t513;
    *(uint8_t*)0x7fff001fef42 = t514;
    *(uint8_t*)0x7fff001fef41 = t515;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t516;
    *(uint8_t*)0x7fff001fef66 = t517;
    *(uint8_t*)0x7fff001fef65 = t518;
    *(uint8_t*)0x7fff001fef64 = t519;
    *(uint8_t*)0x7fff001fef63 = t520;
    *(uint8_t*)0x7fff001fef62 = t521;
    *(uint8_t*)0x7fff001fef61 = t522;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t523;
    *(uint8_t*)0x7fff001fef96 = t524;
    *(uint8_t*)0x7fff001fef95 = t525;
    *(uint8_t*)0x7fff001fef94 = t526;
    *(uint8_t*)0x7fff001fef93 = t527;
    *(uint8_t*)0x7fff001fef92 = t528;
    *(uint8_t*)0x7fff001fef91 = t529;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t530;
    *(uint8_t*)0x7fff001fef9e = t531;
    *(uint8_t*)0x7fff001fef9d = t532;
    *(uint8_t*)0x7fff001fef9c = t533;
    *(uint8_t*)0x7fff001fef9b = t534;
    *(uint8_t*)0x7fff001fef9a = t535;
    *(uint8_t*)0x7fff001fef99 = t536;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t537;
    *(uint8_t*)0x7fff001fefb6 = t538;
    *(uint8_t*)0x7fff001fefb5 = t539;
    *(uint8_t*)0x7fff001fefb4 = t540;
    *(uint8_t*)0x7fff001fefb3 = t541;
    *(uint8_t*)0x7fff001fefb2 = t542;
    *(uint8_t*)0x7fff001fefb1 = t543;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14040d83e: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141ef2e15: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141ef2e26: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x142c0acf3: push rbp
    *(uint8_t*)0x7fff001fee37 = t516;
    *(uint8_t*)0x7fff001fee36 = t517;
    *(uint8_t*)0x7fff001fee35 = t518;
    *(uint8_t*)0x7fff001fee34 = t519;
    *(uint8_t*)0x7fff001fee33 = t520;
    *(uint8_t*)0x7fff001fee32 = t521;
    *(uint8_t*)0x7fff001fee31 = t522;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x142c0adaa: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v2956;

    // 0x142c0adbe: mov qword ptr [rbp - 0x78], r14
    *(uint64_t*)0x7fff001fedb8 = v2880;

    // 0x142c0ade4: mov qword ptr [rbp - 0xb0], rbx
    *(uint64_t*)0x7fff001fed80 = v2929;

    // 0x142c0adfd: mov qword ptr [rbp - 0x138], rax
    *(uint64_t*)0x7fff001fecf8 = v3065;

    // 0x142c0ae47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0ae4e: mov qword ptr [rbp - 0x100], rsi
    *(uint64_t*)0x7fff001fed30 = v3169;

    // 0x142c0ae77: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1f96d96d3bfcddc1;

    // 0x142c0ae8d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x1f96d96d3bfcddc2;

    // 0x142c0aebb: mov qword ptr [rbp - 0x158], rax
    *(uint64_t*)0x7fff001fecd8 = v3294;

    // 0x142c0aec7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t544;
    *(uint8_t*)0x7fff001fed3e = t545;
    *(uint8_t*)0x7fff001fed3d = t546;
    *(uint8_t*)0x7fff001fed3c = t547;
    *(uint8_t*)0x7fff001fed3b = t548;
    *(uint8_t*)0x7fff001fed3a = t549;
    *(uint8_t*)0x7fff001fed39 = t550;
    *(uint64_t*)0x7fff001fed38 = v3307;

    // 0x142c0aed3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t551;
    *(uint8_t*)0x7fff001fed2e = t552;
    *(uint8_t*)0x7fff001fed2d = t553;
    *(uint8_t*)0x7fff001fed2c = t554;
    *(uint8_t*)0x7fff001fed2b = t555;
    *(uint8_t*)0x7fff001fed2a = t556;
    *(uint8_t*)0x7fff001fed29 = t557;
    *(uint64_t*)0x7fff001fed28 = v3320;

    // 0x142c0aedf: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t558;
    *(uint8_t*)0x7fff001fecf6 = t559;
    *(uint8_t*)0x7fff001fecf5 = t560;
    *(uint8_t*)0x7fff001fecf4 = t561;
    *(uint8_t*)0x7fff001fecf3 = t562;
    *(uint8_t*)0x7fff001fecf2 = t563;
    *(uint8_t*)0x7fff001fecf1 = t564;
    *(uint64_t*)0x7fff001fecf0 = v3333;

    // 0x142c0aeee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t565;
    *(uint8_t*)0x7fff001fedb6 = t566;
    *(uint8_t*)0x7fff001fedb5 = t567;
    *(uint8_t*)0x7fff001fedb4 = t568;
    *(uint8_t*)0x7fff001fedb3 = t569;
    *(uint8_t*)0x7fff001fedb2 = t570;
    *(uint8_t*)0x7fff001fedb1 = t571;
    *(uint64_t*)0x7fff001fedb0 = v3346;

    // 0x142c0af02: mov qword ptr [rbp - 0x160], rax
    *(uint64_t*)0x7fff001fecd0 = v3361;

    // 0x142c0af11: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t572;
    *(uint8_t*)0x7fff001fed46 = t573;
    *(uint8_t*)0x7fff001fed45 = t574;
    *(uint8_t*)0x7fff001fed44 = t575;
    *(uint8_t*)0x7fff001fed43 = t576;
    *(uint8_t*)0x7fff001fed42 = t577;
    *(uint8_t*)0x7fff001fed41 = t578;
    *(uint64_t*)0x7fff001fed40 = v3374;

    // 0x142c0af20: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t579;
    *(uint8_t*)0x7fff001fedd6 = t580;
    *(uint8_t*)0x7fff001fedd5 = t581;
    *(uint8_t*)0x7fff001fedd4 = t582;
    *(uint8_t*)0x7fff001fedd3 = t583;
    *(uint8_t*)0x7fff001fedd2 = t584;
    *(uint8_t*)0x7fff001fedd1 = t585;
    *(uint64_t*)0x7fff001fedd0 = v3387;

    // 0x142c0af2c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t586;
    *(uint8_t*)0x7fff001fed26 = t587;
    *(uint8_t*)0x7fff001fed25 = t588;
    *(uint8_t*)0x7fff001fed24 = t589;
    *(uint8_t*)0x7fff001fed23 = t590;
    *(uint8_t*)0x7fff001fed22 = t591;
    *(uint8_t*)0x7fff001fed21 = t592;
    *(uint64_t*)0x7fff001fed20 = v3400;

    // 0x142c0af3b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t593;
    *(uint8_t*)0x7fff001fed9e = t594;
    *(uint8_t*)0x7fff001fed9d = t595;
    *(uint8_t*)0x7fff001fed9c = t596;
    *(uint8_t*)0x7fff001fed9b = t597;
    *(uint8_t*)0x7fff001fed9a = t598;
    *(uint8_t*)0x7fff001fed99 = t599;
    *(uint64_t*)0x7fff001fed98 = v3413;

    // 0x142c0af4a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t600;
    *(uint8_t*)0x7fff001fed7e = t601;
    *(uint8_t*)0x7fff001fed7d = t602;
    *(uint8_t*)0x7fff001fed7c = t603;
    *(uint8_t*)0x7fff001fed7b = t604;
    *(uint8_t*)0x7fff001fed7a = t605;
    *(uint8_t*)0x7fff001fed79 = t606;
    *(uint64_t*)0x7fff001fed78 = v3426;

    // 0x142c0af59: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t607;
    *(uint8_t*)0x7fff001fecee = t608;
    *(uint8_t*)0x7fff001feced = t609;
    *(uint8_t*)0x7fff001fecec = t610;
    *(uint8_t*)0x7fff001feceb = t611;
    *(uint8_t*)0x7fff001fecea = t612;
    *(uint8_t*)0x7fff001fece9 = t613;
    *(uint64_t*)0x7fff001fece8 = v3439;

    // 0x142c0af68: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t614;
    *(uint8_t*)0x7fff001fece6 = t615;
    *(uint8_t*)0x7fff001fece5 = t616;
    *(uint8_t*)0x7fff001fece4 = t617;
    *(uint8_t*)0x7fff001fece3 = t618;
    *(uint8_t*)0x7fff001fece2 = t619;
    *(uint8_t*)0x7fff001fece1 = t620;
    *(uint64_t*)0x7fff001fece0 = v3452;

    // 0x142c0af7d: mov qword ptr [rbp - 0x120], rax
    *(uint64_t*)0x7fff001fed10 = v3467;

    // 0x142c0afc6: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v3551;

    // 0x142c0b03e: mov qword ptr [rbp - 0x128], r11
    *(uint64_t*)0x7fff001fed08 = v2792;

    // 0x142c0b05c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v3721;

    // 0x142c0b094: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v3795;

    // 0x142c0b0bc: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v3850;

    // 0x142c0b125: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v3965;

    // 0x142c0b147: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedd8 = v3894;

    // 0x142c0b14f: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3900;

    // 0x142c0b153: mov qword ptr [rbp - 8], r13
    *(uint64_t*)0x7fff001fee28 = v3902;

    // 0x142c0b15d: mov qword ptr [rbp - 0x38], r14
    *(uint64_t*)0x7fff001fedf8 = v3359;

    // 0x142c0b16b: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3284;

    // 0x142c0b1a7: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v4169;

    // 0x142c0b1d4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v3203;

    // 0x142c0b1db: mov qword ptr [rbp - 0x1e8], rax
    *(uint64_t*)0x7fff001fec48 = v4242;

    // 0x142c0b1ef: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v4262;

    // 0x142c0b1f6: add qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t621;
    *(uint8_t*)0x7fff001fece6 = t622;
    *(uint8_t*)0x7fff001fece5 = t623;
    *(uint8_t*)0x7fff001fece4 = t624;
    *(uint8_t*)0x7fff001fece3 = t625;
    *(uint8_t*)0x7fff001fece2 = t626;
    *(uint8_t*)0x7fff001fece1 = t627;
    *(uint64_t*)0x7fff001fece0 = t197;

    // 0x142c0b216: mov qword ptr [rbp - 0x130], rdx
    *(uint64_t*)0x7fff001fed00 = v4209;

    // 0x142c0b24d: mov qword ptr [rbp - 0x1d8], r12
    *(uint64_t*)0x7fff001fec58 = v2673;

    // 0x142c0b26f: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b287: mov qword ptr [rdi + r10], rsi
    *(uint64_t*)0x7fff001fec38 = v4507;

    // 0x142c0b2a3: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b2af: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b2ce: mov qword ptr [rbp - 0xe8], r10
    *(uint64_t*)0x7fff001fed48 = v4623;

    // 0x142c0b2df: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b329: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v4758;

    // 0x142c0b338: cmp word ptr [rbp - 0x70], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b35c: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b36e: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b37d: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b39a: test dword ptr [rbp - 0xe8], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b3b7: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b3ce: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b3de: cmp word ptr [rbp - 0x28], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b451: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v5188;

    // 0x142c0b466: lea esi, [rax + r12]
    *(bytes<0>*)<sym> = t628;

    // 0x142c0b475: mov ecx, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x142c0b47d: and ecx, edx
    *(bytes<0>*)<sym> = t629;

    // 0x142c0b47f: and ebx, edx
    *(bytes<0>*)<sym> = t630;

    // 0x142c0b481: and esi, edx
    *(bytes<0>*)<sym> = t630;

    // 0x142c0b491: mov r9d, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x142c0b494: shr r9d, 0xb
    *(bytes<0>*)<sym> = t631;

    // 0x142c0b49c: and r9d, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x142c0b4a7: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b4b0: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b4c5: shl r10d, 0xb
    *(bytes<0>*)<sym> = t633;

    // 0x142c0b4c9: or r10d, esi
    *(bytes<0>*)<sym> = t634;

    // 0x142c0b4cc: and r11d, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x142c0b4cf: and r14d, r13d
    *(bytes<0>*)<sym> = t632;

    // 0x142c0b4d8: mov esi, r12d
    *(bytes<0>*)<sym> = t628;

    // 0x142c0b4db: shr esi, 0x16
    *(bytes<0>*)<sym> = t635;

    // 0x142c0b4e5: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b4f2: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b504: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b511: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b528: shl esi, 0x16
    *(bytes<0>*)<sym> = t636;

    // 0x142c0b530: and r10d, eax
    *(bytes<0>*)<sym> = t637;

    // 0x142c0b533: or r10d, esi
    *(bytes<0>*)<sym> = t638;

    // 0x142c0b573: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v5681;

    // 0x142c0b594: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v5706;

    // 0x142c0b5ef: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b610: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b623: cmp si, di
    *(bytes<0>*)<sym> = 0x747;

    // 0x142c0b63f: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b688: cmp word ptr [rbp - 0x70], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b69e: mov dword ptr [rcx + r8], r10d
    *(uint8_t*)0x7fff001fec3b = t639;
    *(uint8_t*)0x7fff001fec3a = t640;
    *(uint8_t*)0x7fff001fec39 = t641;
    *(uint32_t*)0x7fff001fec38 = v5604;

    // 0x142c0b6a7: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6be: cmp r8w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6cd: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6e7: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6ff: cmp si, r8w
    *(bytes<0>*)<sym> = 0xe1;

    // 0x142c0b76f: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t642;

    // 0x142c0b78d: and ebx, esi
    *(bytes<0>*)<sym> = t643;

    // 0x142c0b78f: and r10d, esi
    *(bytes<0>*)<sym> = t643;

    // 0x142c0b797: mov r9d, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x142c0b79a: shr r9d, 0xb
    *(bytes<0>*)<sym> = t645;

    // 0x142c0b7b7: cmp r8w, bx
    *(bytes<0>*)<sym> = t646;

    // 0x142c0b7c2: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b7df: add esi, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x142c0b7e5: and r15d, edi
    *(bytes<0>*)<sym> = t648;

    // 0x142c0b7ed: and edi, esi
    *(bytes<0>*)<sym> = t649;

    // 0x142c0b7ef: shl esi, 0xb
    *(bytes<0>*)<sym> = t650;

    // 0x142c0b7f2: or esi, r10d
    *(bytes<0>*)<sym> = t651;

    // 0x142c0b7f9: mov ebx, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x142c0b7fb: shr ebx, 0x16
    *(bytes<0>*)<sym> = t653;

    // 0x142c0b80a: cmp r13w, r15w
    *(bytes<0>*)<sym> = t654;

    // 0x142c0b812: add r9d, r11d
    *(bytes<0>*)<sym> = t647;

    // 0x142c0b818: test r9d, 0x7ff
    *(bytes<0>*)<sym> = t655;

    // 0x142c0b823: and r10d, r11d
    *(bytes<0>*)<sym> = t656;

    // 0x142c0b826: or r10d, r12d
    *(bytes<0>*)<sym> = t657;

    // 0x142c0b82c: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b83c: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b851: add ecx, r10d
    *(bytes<0>*)<sym> = t658;

    // 0x142c0b85c: and esi, eax
    *(bytes<0>*)<sym> = t659;

    // 0x142c0b85e: shl ecx, 0x16
    *(bytes<0>*)<sym> = t660;

    // 0x142c0b861: or esi, ecx
    *(bytes<0>*)<sym> = t661;

    // 0x142c0b86d: mov dword ptr [rax + r14], esi
    *(uint8_t*)0x7fff001fec3b = t662;
    *(uint8_t*)0x7fff001fec3a = t663;
    *(uint8_t*)0x7fff001fec39 = t664;
    *(uint32_t*)0x7fff001fec38 = v6897;

    // 0x142c0b8d3: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf1f7895b063635ed;

    // 0x142c0b8e8: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xf1f7895b063635ee;

    // 0x142c0b919: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v7029;

    // 0x142c0b92d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x75563112044bca90;

    // 0x142c0b94b: mov qword ptr [rbp - 0xc0], r10
    *(uint64_t*)0x7fff001fed70 = v7100;

    // 0x142c0b9d1: mov eax, ebx
    *(bytes<0>*)<sym> = t665;

    // 0x142c0bb1a: mov qword ptr [rcx + r8], r15
    *(uint8_t*)0x7fff001fec3f = t666;
    *(uint8_t*)0x7fff001fec3e = t667;
    *(uint8_t*)0x7fff001fec3d = t668;
    *(uint8_t*)0x7fff001fec3c = t669;
    *(uint8_t*)0x7fff001fec3b = t670;
    *(uint8_t*)0x7fff001fec3a = t671;
    *(uint8_t*)0x7fff001fec39 = t672;
    *(uint64_t*)0x7fff001fec38 = v7257;

    // 0x142c0bb38: cmp r12, rax
    *(bytes<0>*)<sym> = 0xb08fbc29ec878652;

    // 0x142c0bb49: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t673;
    *(uint8_t*)0x7fff001fee06 = t674;
    *(uint8_t*)0x7fff001fee05 = t675;
    *(uint8_t*)0x7fff001fee04 = t676;
    *(uint8_t*)0x7fff001fee03 = t677;
    *(uint8_t*)0x7fff001fee02 = t678;
    *(uint8_t*)0x7fff001fee01 = t679;
    *(uint64_t*)0x7fff001fee00 = v7716;

    // 0x142c0bb7e: mov qword ptr [rbp - 0x58], rdx
    *(uint64_t*)0x7fff001fedd8 = v7735;

    // 0x142c0bb93: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v7801;

    // 0x142c0bbbc: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v7833;

    // 0x142c0bbd4: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t680;
    *(uint8_t*)0x7fff001fed56 = t681;
    *(uint8_t*)0x7fff001fed55 = t682;
    *(uint8_t*)0x7fff001fed54 = t683;
    *(uint8_t*)0x7fff001fed53 = t684;
    *(uint8_t*)0x7fff001fed52 = t685;
    *(uint8_t*)0x7fff001fed51 = t686;
    *(uint64_t*)0x7fff001fed50 = v7858;

    // 0x142c0bbe9: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t687;
    *(uint8_t*)0x7fff001fedce = t688;
    *(uint8_t*)0x7fff001fedcd = t689;
    *(uint8_t*)0x7fff001fedcc = t690;
    *(uint8_t*)0x7fff001fedcb = t691;
    *(uint8_t*)0x7fff001fedca = t692;
    *(uint8_t*)0x7fff001fedc9 = t693;
    *(uint64_t*)0x7fff001fedc8 = v7879;

    // 0x142c0bc26: mov qword ptr [rbp - 0x1a8], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v7947;

    // 0x142c0bc4f: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v7979;

    // 0x142c0bc67: mov qword ptr [rbp - 0x1b8], rdx
    *(uint8_t*)0x7fff001fec7f = t694;
    *(uint8_t*)0x7fff001fec7e = t695;
    *(uint8_t*)0x7fff001fec7d = t696;
    *(uint8_t*)0x7fff001fec7c = t697;
    *(uint8_t*)0x7fff001fec7b = t698;
    *(uint8_t*)0x7fff001fec7a = t699;
    *(uint8_t*)0x7fff001fec79 = t700;
    *(uint64_t*)0x7fff001fec78 = v8004;

    // 0x142c0bca6: mov qword ptr [rbp - 0x1a0], rax
    *(uint8_t*)0x7fff001fec97 = t701;
    *(uint8_t*)0x7fff001fec96 = t702;
    *(uint8_t*)0x7fff001fec95 = t703;
    *(uint8_t*)0x7fff001fec94 = t704;
    *(uint8_t*)0x7fff001fec93 = t705;
    *(uint8_t*)0x7fff001fec92 = t706;
    *(uint8_t*)0x7fff001fec91 = t707;
    *(uint64_t*)0x7fff001fec90 = v8074;

    // 0x142c0bcdf: mov qword ptr [rbp - 0x1b0], r11
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v8138;

    // 0x142c0bd08: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v8170;

    // 0x142c0bd20: mov qword ptr [rbp - 0x1c0], rdx
    *(uint8_t*)0x7fff001fec77 = t708;
    *(uint8_t*)0x7fff001fec76 = t709;
    *(uint8_t*)0x7fff001fec75 = t710;
    *(uint8_t*)0x7fff001fec74 = t711;
    *(uint8_t*)0x7fff001fec73 = t712;
    *(uint8_t*)0x7fff001fec72 = t713;
    *(uint8_t*)0x7fff001fec71 = t714;
    *(uint64_t*)0x7fff001fec70 = v8195;

    // 0x142c0bd89: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8308;

    // 0x142c0be7f: mov qword ptr [rbp - 0x198], rcx
    *(uint8_t*)0x7fff001fec9f = 0x9f;
    *(uint8_t*)0x7fff001fec9e = 0xaf;
    *(uint8_t*)0x7fff001fec9d = 0x5f;
    *(uint8_t*)0x7fff001fec9c = 0x8f;
    *(uint8_t*)0x7fff001fec9b = 0xbc;
    *(uint8_t*)0x7fff001fec9a = 0x67;
    *(uint8_t*)0x7fff001fec99 = 0xdf;
    *(uint64_t*)0x7fff001fec98 = v8593;

    // 0x142c0bec9: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0xbc;
    *(uint8_t*)0x7fff001feca6 = 0x99;
    *(uint8_t*)0x7fff001feca5 = 0x6f;
    *(uint8_t*)0x7fff001feca4 = 0xe9;
    *(uint8_t*)0x7fff001feca3 = 0x3c;
    *(uint8_t*)0x7fff001feca2 = 0xb3;
    *(uint8_t*)0x7fff001feca1 = 0x79;
    *(uint64_t*)0x7fff001feca0 = v8675;

    // 0x142c0bedd: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v8697;

    // 0x142c0bf1d: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v8777;

    // 0x142c0c01d: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9079;

    // 0x142c0c066: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v9178;

    // 0x142c0c071: mov qword ptr [rbp - 0x180], rbx
    *(uint8_t*)0x7fff001fecb7 = t715;
    *(uint8_t*)0x7fff001fecb6 = t716;
    *(uint8_t*)0x7fff001fecb5 = t717;
    *(uint8_t*)0x7fff001fecb4 = t718;
    *(uint8_t*)0x7fff001fecb3 = t719;
    *(uint8_t*)0x7fff001fecb2 = t720;
    *(uint8_t*)0x7fff001fecb1 = t721;
    *(uint64_t*)0x7fff001fecb0 = v9195;

    // 0x142c0c08f: mov qword ptr [rbp - 0x178], r9
    *(uint8_t*)0x7fff001fecbf = t722;
    *(uint8_t*)0x7fff001fecbe = t723;
    *(uint8_t*)0x7fff001fecbd = t724;
    *(uint8_t*)0x7fff001fecbc = t725;
    *(uint8_t*)0x7fff001fecbb = t726;
    *(uint8_t*)0x7fff001fecba = t727;
    *(uint8_t*)0x7fff001fecb9 = t728;
    *(uint64_t*)0x7fff001fecb8 = v8999;

    // 0x142c0c0c5: mov qword ptr [rbp - 0x168], rax
    *(uint8_t*)0x7fff001feccf = t729;
    *(uint8_t*)0x7fff001fecce = t730;
    *(uint8_t*)0x7fff001feccd = t731;
    *(uint8_t*)0x7fff001feccc = t732;
    *(uint8_t*)0x7fff001feccb = t733;
    *(uint8_t*)0x7fff001fecca = t734;
    *(uint8_t*)0x7fff001fecc9 = t735;
    *(uint64_t*)0x7fff001fecc8 = v9295;

    // 0x142c0c0dd: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v9319;

    // 0x142c0c113: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t736;
    *(uint8_t*)0x7fff001fed6e = t737;
    *(uint8_t*)0x7fff001fed6d = t738;
    *(uint8_t*)0x7fff001fed6c = t739;
    *(uint8_t*)0x7fff001fed6b = t740;
    *(uint8_t*)0x7fff001fed6a = t741;
    *(uint8_t*)0x7fff001fed69 = t742;
    *(uint64_t*)0x7fff001fed68 = v9390;

    // 0x142c0c247: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v9748;

    // 0x142c0c291: mov qword ptr [rbp - 0xf0], r15
    *(uint8_t*)0x7fff001fed47 = t743;
    *(uint8_t*)0x7fff001fed46 = t744;
    *(uint8_t*)0x7fff001fed45 = t745;
    *(uint8_t*)0x7fff001fed44 = t746;
    *(uint8_t*)0x7fff001fed43 = t747;
    *(uint8_t*)0x7fff001fed42 = t748;
    *(uint8_t*)0x7fff001fed41 = t749;
    *(uint64_t*)0x7fff001fed40 = v9836;

    // 0x142c0c2de: mov qword ptr [rbp - 0x188], rcx
    *(uint64_t*)0x7fff001feca8 = v9960;

    // 0x142c0c33f: mov qword ptr [rbp - 0xc0], r13
    *(uint64_t*)0x7fff001fed70 = v9954;

    // 0x142c0c378: mov qword ptr [rbp - 0x100], rdx
    *(uint8_t*)0x7fff001fed37 = t750;
    *(uint8_t*)0x7fff001fed36 = t751;
    *(uint8_t*)0x7fff001fed35 = t752;
    *(uint8_t*)0x7fff001fed34 = t753;
    *(uint8_t*)0x7fff001fed33 = t754;
    *(uint8_t*)0x7fff001fed32 = t755;
    *(uint8_t*)0x7fff001fed31 = t756;
    *(uint64_t*)0x7fff001fed30 = v10118;

    // 0x142c0c3b3: mov qword ptr [rbp - 0x138], r9
    *(uint64_t*)0x7fff001fecf8 = v10086;

    // 0x142c0c3ed: mov qword ptr [rbp - 0xa0], r15
    *(uint64_t*)0x7fff001fed90 = v10247;

    // 0x142c0c3fb: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = t757;
    *(uint8_t*)0x7fff001fed2e = t758;
    *(uint8_t*)0x7fff001fed2d = t759;
    *(uint8_t*)0x7fff001fed2c = t760;
    *(uint8_t*)0x7fff001fed2b = t761;
    *(uint8_t*)0x7fff001fed2a = t762;
    *(uint8_t*)0x7fff001fed29 = t763;
    *(uint64_t*)0x7fff001fed28 = v10269;

    // 0x142c0c439: movzx edx, dl
    *(bytes<0>*)<sym> = t764;
    *(bytes<0>*)<sym> = t765;

    // 0x142c0c446: mov qword ptr [rbp - 0x128], rdi
    *(uint8_t*)0x7fff001fed0f = t766;
    *(uint8_t*)0x7fff001fed0e = t767;
    *(uint8_t*)0x7fff001fed0d = t768;
    *(uint8_t*)0x7fff001fed0c = t769;
    *(uint8_t*)0x7fff001fed0b = t770;
    *(uint8_t*)0x7fff001fed0a = t771;
    *(uint8_t*)0x7fff001fed09 = t772;
    *(uint64_t*)0x7fff001fed08 = v10358;

    // 0x142c0c465: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = t773;
    *(uint8_t*)0x7fff001fecf6 = t774;
    *(uint8_t*)0x7fff001fecf5 = t775;
    *(uint8_t*)0x7fff001fecf4 = t776;
    *(uint8_t*)0x7fff001fecf3 = t777;
    *(uint8_t*)0x7fff001fecf2 = t778;
    *(uint8_t*)0x7fff001fecf1 = t779;
    *(uint64_t*)0x7fff001fecf0 = v10393;

    // 0x142c0c4c9: mov qword ptr [rbp - 0xf8], rdi
    *(uint8_t*)0x7fff001fed3f = t780;
    *(uint8_t*)0x7fff001fed3e = t781;
    *(uint8_t*)0x7fff001fed3d = t782;
    *(uint8_t*)0x7fff001fed3c = t783;
    *(uint8_t*)0x7fff001fed3b = t784;
    *(uint8_t*)0x7fff001fed3a = t785;
    *(uint8_t*)0x7fff001fed39 = t786;
    *(uint64_t*)0x7fff001fed38 = v10494;

    // 0x142c0c517: mov qword ptr [rbp - 0x28], r11
    *(uint64_t*)0x7fff001fee08 = v10593;

    // 0x142c0c55d: mov qword ptr [rbp - 8], r15
    *(uint64_t*)0x7fff001fee28 = v10461;

    // 0x142c0c56b: mov qword ptr [rbp - 0x170], r13
    *(uint64_t*)0x7fff001fecc0 = v10300;

    // 0x142c0c579: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t787;
    *(uint8_t*)0x7fff001fedd6 = t788;
    *(uint8_t*)0x7fff001fedd5 = t789;
    *(uint8_t*)0x7fff001fedd4 = t790;
    *(uint8_t*)0x7fff001fedd3 = t791;
    *(uint8_t*)0x7fff001fedd2 = t792;
    *(uint8_t*)0x7fff001fedd1 = t793;
    *(uint64_t*)0x7fff001fedd0 = v10705;

    // 0x142c0c5af: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t794;
    *(uint8_t*)0x7fff001fee16 = t795;
    *(uint8_t*)0x7fff001fee15 = t796;
    *(uint8_t*)0x7fff001fee14 = t797;
    *(uint8_t*)0x7fff001fee13 = t798;
    *(uint8_t*)0x7fff001fee12 = t799;
    *(uint8_t*)0x7fff001fee11 = t800;
    *(uint64_t*)0x7fff001fee10 = v10765;

    // 0x142c0c609: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t801;
    *(uint8_t*)0x7fff001fed9e = t802;
    *(uint8_t*)0x7fff001fed9d = t803;
    *(uint8_t*)0x7fff001fed9c = t804;
    *(uint8_t*)0x7fff001fed9b = t805;
    *(uint8_t*)0x7fff001fed9a = t806;
    *(uint8_t*)0x7fff001fed99 = t807;
    *(uint64_t*)0x7fff001fed98 = v10855;

    // 0x142c0c625: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t808;
    *(uint8_t*)0x7fff001fed7e = t809;
    *(uint8_t*)0x7fff001fed7d = t810;
    *(uint8_t*)0x7fff001fed7c = t811;
    *(uint8_t*)0x7fff001fed7b = t812;
    *(uint8_t*)0x7fff001fed7a = t813;
    *(uint8_t*)0x7fff001fed79 = t814;
    *(uint64_t*)0x7fff001fed78 = v10890;

    // 0x142c0c641: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t815;
    *(uint8_t*)0x7fff001fecee = t816;
    *(uint8_t*)0x7fff001feced = t817;
    *(uint8_t*)0x7fff001fecec = t818;
    *(uint8_t*)0x7fff001feceb = t819;
    *(uint8_t*)0x7fff001fecea = t820;
    *(uint8_t*)0x7fff001fece9 = t821;
    *(uint64_t*)0x7fff001fece8 = v10925;

    // 0x142c0c67e: mov qword ptr [rbp - 0x78], r11
    *(uint64_t*)0x7fff001fedb8 = v10976;

    // 0x142c0c68e: mov qword ptr [rbp - 0x110], r11
    *(uint64_t*)0x7fff001fed20 = v11007;

    // 0x142c0c6e8: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v11144;

    // 0x142c0c6ff: mov eax, ecx
    *(bytes<0>*)<sym> = t822;

    // 0x142c0c701: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t823;
    *(uint8_t*)0x7fff001feda6 = t824;
    *(uint8_t*)0x7fff001feda5 = t825;
    *(uint8_t*)0x7fff001feda4 = t826;
    *(uint8_t*)0x7fff001feda3 = t827;
    *(uint8_t*)0x7fff001feda2 = t828;
    *(uint8_t*)0x7fff001feda1 = t829;
    *(uint64_t*)0x7fff001feda0 = v11224;

    // 0x142c0c726: and eax, 0x43f1dfd1
    *(bytes<0>*)<sym> = t830;

    // 0x142c0c72b: add eax, eax
    *(bytes<0>*)<sym> = t831;

    // 0x142c0c74e: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v11329;

    // 0x142c0c758: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v11347;

    // 0x142c0c75f: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v11365;

    // 0x142c0c76d: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v11392;

    // 0x142c0c780: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t832;
    *(uint8_t*)0x7fff001fedb6 = t833;
    *(uint8_t*)0x7fff001fedb5 = t834;
    *(uint8_t*)0x7fff001fedb4 = t835;
    *(uint8_t*)0x7fff001fedb3 = t836;
    *(uint8_t*)0x7fff001fedb2 = t837;
    *(uint8_t*)0x7fff001fedb1 = t838;
    *(uint64_t*)0x7fff001fedb0 = v11438;

    // 0x142c0c78b: cmp qword ptr [rbp - 0x120], rcx
    *(bytes<0>*)<sym> = v3467;

    // 0x142c0c79f: cmp r13, rdx
    *(bytes<0>*)<sym> = v10991;

    // 0x142c0c7a7: cmp r13, rcx
    *(bytes<0>*)<sym> = v10991;

    // 0x142c0c7b1: cmp r11, rdx
    *(bytes<0>*)<sym> = v11043;

    // 0x142c0c7bb: cmp qword ptr [rbp - 0x130], rbx
    *(bytes<0>*)<sym> = v4209;

    // 0x142c0c7c8: cmp qword ptr [rbp - 0x50], rbx
    *(bytes<0>*)<sym> = v11392;

    // 0x142c0c7d1: cmp qword ptr [rbp - 0x90], r10
    *(bytes<0>*)<sym> = t839;

    // 0x142c0c7dd: cmp r15, r10
    *(bytes<0>*)<sym> = t840;

    // 0x142c0c7e7: cmp r10, qword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = v11596;

    // 0x142c0c7ee: cmp r8, r9
    *(bytes<0>*)<sym> = v11417;

    // 0x142c0c7fb: cmp rdx, r14
    *(bytes<0>*)<sym> = t841;

    // 0x142c0c7fe: adc r13d, ecx
    *(bytes<0>*)<sym> = t842;

    // 0x142c0c801: cmp r10, qword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = v11596;

    // 0x142c0c80b: cmp r8, qword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = v11417;

    // 0x142c0c81a: cmp rdx, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x142c0c83d: mov qword ptr [r12], r10
    *(uint64_t*)0x7fff001fee40 = v11706;

    // 0x142c0c848: mov qword ptr [r12 + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t844;
    *(uint8_t*)0x7fff001fee4e = t845;
    *(uint8_t*)0x7fff001fee4d = t846;
    *(uint8_t*)0x7fff001fee4c = t847;
    *(uint8_t*)0x7fff001fee4b = t848;
    *(uint8_t*)0x7fff001fee4a = t849;
    *(uint8_t*)0x7fff001fee49 = t850;
    *(uint64_t*)0x7fff001fee48 = v11719;

    // 0x142c0c854: mov qword ptr [r12 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t851;
    *(uint8_t*)0x7fff001fee76 = t852;
    *(uint8_t*)0x7fff001fee75 = t853;
    *(uint8_t*)0x7fff001fee74 = t854;
    *(uint8_t*)0x7fff001fee73 = t855;
    *(uint8_t*)0x7fff001fee72 = t856;
    *(uint8_t*)0x7fff001fee71 = t857;
    *(uint64_t*)0x7fff001fee70 = v11732;

    // 0x142c0c860: mov qword ptr [r12 + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t858;
    *(uint8_t*)0x7fff001fee8e = t859;
    *(uint8_t*)0x7fff001fee8d = t860;
    *(uint8_t*)0x7fff001fee8c = t861;
    *(uint8_t*)0x7fff001fee8b = t862;
    *(uint8_t*)0x7fff001fee8a = t863;
    *(uint8_t*)0x7fff001fee89 = t864;
    *(uint64_t*)0x7fff001fee88 = v11745;

    // 0x142c0c86c: mov qword ptr [r12 + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t865;
    *(uint8_t*)0x7fff001fee96 = t866;
    *(uint8_t*)0x7fff001fee95 = t867;
    *(uint8_t*)0x7fff001fee94 = t868;
    *(uint8_t*)0x7fff001fee93 = t869;
    *(uint8_t*)0x7fff001fee92 = t870;
    *(uint8_t*)0x7fff001fee91 = t871;
    *(uint64_t*)0x7fff001fee90 = v11758;

    // 0x142c0c878: mov qword ptr [r12 + 0x88], rdx
    *(uint8_t*)0x7fff001feecf = t872;
    *(uint8_t*)0x7fff001feece = t873;
    *(uint8_t*)0x7fff001feecd = t874;
    *(uint8_t*)0x7fff001feecc = t875;
    *(uint8_t*)0x7fff001feecb = t876;
    *(uint8_t*)0x7fff001feeca = t877;
    *(uint8_t*)0x7fff001feec9 = t878;
    *(uint64_t*)0x7fff001feec8 = v11771;

    // 0x142c0c884: mov qword ptr [r12 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v11784;

    // 0x142c0c890: mov qword ptr [r12 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t879;
    *(uint8_t*)0x7fff001fef3e = t880;
    *(uint8_t*)0x7fff001fef3d = t881;
    *(uint8_t*)0x7fff001fef3c = t882;
    *(uint8_t*)0x7fff001fef3b = t883;
    *(uint8_t*)0x7fff001fef3a = t884;
    *(uint8_t*)0x7fff001fef39 = t885;
    *(uint64_t*)0x7fff001fef38 = v11797;

    // 0x142c0c89c: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t886;
    *(uint8_t*)0x7fff001fef46 = t887;
    *(uint8_t*)0x7fff001fef45 = t888;
    *(uint8_t*)0x7fff001fef44 = t889;
    *(uint8_t*)0x7fff001fef43 = t890;
    *(uint8_t*)0x7fff001fef42 = t891;
    *(uint8_t*)0x7fff001fef41 = t892;
    *(uint64_t*)0x7fff001fef40 = v11810;

    // 0x142c0c8ab: mov qword ptr [r12 + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t893;
    *(uint8_t*)0x7fff001fef66 = t894;
    *(uint8_t*)0x7fff001fef65 = t895;
    *(uint8_t*)0x7fff001fef64 = t896;
    *(uint8_t*)0x7fff001fef63 = t897;
    *(uint8_t*)0x7fff001fef62 = t898;
    *(uint8_t*)0x7fff001fef61 = t899;
    *(uint64_t*)0x7fff001fef60 = v11823;

    // 0x142c0c8ba: mov qword ptr [r12 + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t900;
    *(uint8_t*)0x7fff001fef96 = t901;
    *(uint8_t*)0x7fff001fef95 = t902;
    *(uint8_t*)0x7fff001fef94 = t903;
    *(uint8_t*)0x7fff001fef93 = t904;
    *(uint8_t*)0x7fff001fef92 = t905;
    *(uint8_t*)0x7fff001fef91 = t906;
    *(uint64_t*)0x7fff001fef90 = v11836;

    // 0x142c0c8c2: adc eax, ebx
    *(bytes<0>*)<sym> = t907;

    // 0x142c0c8cb: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t908;
    *(uint8_t*)0x7fff001fef9e = t909;
    *(uint8_t*)0x7fff001fef9d = t910;
    *(uint8_t*)0x7fff001fef9c = t911;
    *(uint8_t*)0x7fff001fef9b = t912;
    *(uint8_t*)0x7fff001fef9a = t913;
    *(uint8_t*)0x7fff001fef99 = t914;
    *(uint64_t*)0x7fff001fef98 = v11858;

    // 0x142c0c8d3: sub eax, r13d
    *(bytes<0>*)<sym> = t915;

    // 0x142c0c929: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t916;
    *(uint8_t*)0x7fff001fefb6 = t917;
    *(uint8_t*)0x7fff001fefb5 = t918;
    *(uint8_t*)0x7fff001fefb4 = t919;
    *(uint8_t*)0x7fff001fefb3 = t920;
    *(uint8_t*)0x7fff001fefb2 = t921;
    *(uint8_t*)0x7fff001fefb1 = t922;
    *(uint64_t*)0x7fff001fefb0 = v11948;

    // 0x142c0c9a7: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v12070;

    // 0x142c0ca45: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v12246;

    // 0x142c0ca7f: mov qword ptr [r12 + 0x1a8], rcx
    *(uint64_t*)0x7fff001fefe8 = v12301;

    // 0x141534211: push rbp
    *(uint8_t*)0x7fff001fee37 = t923;
    *(uint8_t*)0x7fff001fee36 = t924;
    *(uint8_t*)0x7fff001fee35 = t925;
    *(uint8_t*)0x7fff001fee34 = t926;
    *(uint8_t*)0x7fff001fee33 = t927;
    *(uint8_t*)0x7fff001fee32 = t928;
    *(uint8_t*)0x7fff001fee31 = t929;
    *(uint64_t*)0x7fff001fee30 = v12472;

    // 0x141534220: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v12499;

    // 0x14153422c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t930;
    *(uint8_t*)0x7fff001fede6 = t931;
    *(uint8_t*)0x7fff001fede5 = t932;
    *(uint8_t*)0x7fff001fede4 = t933;
    *(uint8_t*)0x7fff001fede3 = t934;
    *(uint8_t*)0x7fff001fede2 = t935;
    *(uint8_t*)0x7fff001fede1 = t936;
    *(uint64_t*)0x7fff001fede0 = v12512;

    // 0x141534235: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t937;
    *(uint8_t*)0x7fff001fee0e = t938;
    *(uint8_t*)0x7fff001fee0d = t939;
    *(uint8_t*)0x7fff001fee0c = t940;
    *(uint8_t*)0x7fff001fee0b = t941;
    *(uint8_t*)0x7fff001fee0a = t942;
    *(uint8_t*)0x7fff001fee09 = t943;
    *(uint64_t*)0x7fff001fee08 = v12525;

    // 0x14153423e: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = t944;
    *(uint8_t*)0x7fff001fedee = t945;
    *(uint8_t*)0x7fff001feded = t946;
    *(uint8_t*)0x7fff001fedec = t947;
    *(uint8_t*)0x7fff001fedeb = t948;
    *(uint8_t*)0x7fff001fedea = t949;
    *(uint8_t*)0x7fff001fede9 = t950;
    *(uint64_t*)0x7fff001fede8 = v12538;

    // 0x14153426b: cmp r13, rcx
    *(bytes<0>*)<sym> = 0x4702ea439e2b8b06;

    // 0x141534297: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t951;
    *(uint8_t*)0x7fff001fed9e = t952;
    *(uint8_t*)0x7fff001fed9d = t953;
    *(uint8_t*)0x7fff001fed9c = t954;
    *(uint8_t*)0x7fff001fed9b = t955;
    *(uint8_t*)0x7fff001fed9a = t956;
    *(uint8_t*)0x7fff001fed99 = t957;
    *(uint64_t*)0x7fff001fed98 = v12615;

    // 0x1415342b0: mov qword ptr [rbp - 0x108], r15
    *(uint8_t*)0x7fff001fed2f = t958;
    *(uint8_t*)0x7fff001fed2e = t959;
    *(uint8_t*)0x7fff001fed2d = t960;
    *(uint8_t*)0x7fff001fed2c = t961;
    *(uint8_t*)0x7fff001fed2b = t962;
    *(uint8_t*)0x7fff001fed2a = t963;
    *(uint8_t*)0x7fff001fed29 = t964;
    *(uint64_t*)0x7fff001fed28 = v12648;

    // 0x1415342bf: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v12661;

    // 0x1415342ce: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t965;
    *(uint8_t*)0x7fff001fecae = t966;
    *(uint8_t*)0x7fff001fecad = t967;
    *(uint8_t*)0x7fff001fecac = t968;
    *(uint8_t*)0x7fff001fecab = t969;
    *(uint8_t*)0x7fff001fecaa = t970;
    *(uint8_t*)0x7fff001feca9 = t971;
    *(uint64_t*)0x7fff001feca8 = v12674;

    // 0x1415342dd: mov qword ptr [rbp - 0xa0], rcx
    *(uint64_t*)0x7fff001fed90 = v12687;

    // 0x1415342ec: mov qword ptr [rbp - 0x178], rbx
    *(uint8_t*)0x7fff001fecbf = t972;
    *(uint8_t*)0x7fff001fecbe = t973;
    *(uint8_t*)0x7fff001fecbd = t974;
    *(uint8_t*)0x7fff001fecbc = t975;
    *(uint8_t*)0x7fff001fecbb = t976;
    *(uint8_t*)0x7fff001fecba = t977;
    *(uint8_t*)0x7fff001fecb9 = t978;
    *(uint64_t*)0x7fff001fecb8 = v12700;

    // 0x1415342fb: mov qword ptr [rbp - 0x138], rdx
    *(uint8_t*)0x7fff001fecff = t979;
    *(uint8_t*)0x7fff001fecfe = t980;
    *(uint8_t*)0x7fff001fecfd = t981;
    *(uint8_t*)0x7fff001fecfc = t982;
    *(uint8_t*)0x7fff001fecfb = t983;
    *(uint8_t*)0x7fff001fecfa = t984;
    *(uint8_t*)0x7fff001fecf9 = t985;
    *(uint64_t*)0x7fff001fecf8 = v12713;

    // 0x14153430a: mov qword ptr [rbp - 0x170], r14
    *(uint8_t*)0x7fff001fecc7 = t986;
    *(uint8_t*)0x7fff001fecc6 = t987;
    *(uint8_t*)0x7fff001fecc5 = t988;
    *(uint8_t*)0x7fff001fecc4 = t989;
    *(uint8_t*)0x7fff001fecc3 = t990;
    *(uint8_t*)0x7fff001fecc2 = t991;
    *(uint8_t*)0x7fff001fecc1 = t992;
    *(uint64_t*)0x7fff001fecc0 = v12726;

    // 0x141534319: mov qword ptr [rbp - 0x130], rcx
    *(uint8_t*)0x7fff001fed07 = t993;
    *(uint8_t*)0x7fff001fed06 = t994;
    *(uint8_t*)0x7fff001fed05 = t995;
    *(uint8_t*)0x7fff001fed04 = t996;
    *(uint8_t*)0x7fff001fed03 = t997;
    *(uint8_t*)0x7fff001fed02 = t998;
    *(uint8_t*)0x7fff001fed01 = t999;
    *(uint64_t*)0x7fff001fed00 = v12739;

    // 0x141534328: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t1000;
    *(uint8_t*)0x7fff001fecb6 = t1001;
    *(uint8_t*)0x7fff001fecb5 = t1002;
    *(uint8_t*)0x7fff001fecb4 = t1003;
    *(uint8_t*)0x7fff001fecb3 = t1004;
    *(uint8_t*)0x7fff001fecb2 = t1005;
    *(uint8_t*)0x7fff001fecb1 = t1006;
    *(uint64_t*)0x7fff001fecb0 = v12752;

    // 0x141534337: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = t1007;
    *(uint8_t*)0x7fff001fed36 = t1008;
    *(uint8_t*)0x7fff001fed35 = t1009;
    *(uint8_t*)0x7fff001fed34 = t1010;
    *(uint8_t*)0x7fff001fed33 = t1011;
    *(uint8_t*)0x7fff001fed32 = t1012;
    *(uint8_t*)0x7fff001fed31 = t1013;
    *(uint64_t*)0x7fff001fed30 = v12765;

    // 0x141534348: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t979;
    *(uint8_t*)0x7fff001fecf6 = t980;
    *(uint8_t*)0x7fff001fecf5 = t981;
    *(uint8_t*)0x7fff001fecf4 = t982;
    *(uint8_t*)0x7fff001fecf3 = t983;
    *(uint8_t*)0x7fff001fecf2 = t984;
    *(uint8_t*)0x7fff001fecf1 = t985;
    *(uint64_t*)0x7fff001fecf0 = v12713;

    // 0x141534380: mov qword ptr [rcx + rax], rsi
    *(uint8_t*)0x7fff001fecf7 = t951;
    *(uint8_t*)0x7fff001fecf6 = t952;
    *(uint8_t*)0x7fff001fecf5 = t953;
    *(uint8_t*)0x7fff001fecf4 = t954;
    *(uint8_t*)0x7fff001fecf3 = t955;
    *(uint8_t*)0x7fff001fecf2 = t956;
    *(uint8_t*)0x7fff001fecf1 = t957;
    *(uint64_t*)0x7fff001fecf0 = v12615;

    // 0x1415343b8: mov qword ptr [rcx + rax], rbx
    *(uint8_t*)0x7fff001fecf7 = t972;
    *(uint8_t*)0x7fff001fecf6 = t973;
    *(uint8_t*)0x7fff001fecf5 = t974;
    *(uint8_t*)0x7fff001fecf4 = t975;
    *(uint8_t*)0x7fff001fecf3 = t976;
    *(uint8_t*)0x7fff001fecf2 = t977;
    *(uint8_t*)0x7fff001fecf1 = t978;
    *(uint64_t*)0x7fff001fecf0 = v12700;

    // 0x1415343f0: mov qword ptr [rcx + rax], r9
    *(uint8_t*)0x7fff001fecf7 = t944;
    *(uint8_t*)0x7fff001fecf6 = t945;
    *(uint8_t*)0x7fff001fecf5 = t946;
    *(uint8_t*)0x7fff001fecf4 = t947;
    *(uint8_t*)0x7fff001fecf3 = t948;
    *(uint8_t*)0x7fff001fecf2 = t949;
    *(uint8_t*)0x7fff001fecf1 = t950;
    *(uint64_t*)0x7fff001fecf0 = v12538;

    // 0x141534428: mov qword ptr [rcx + rax], r15
    *(uint8_t*)0x7fff001fecf7 = t958;
    *(uint8_t*)0x7fff001fecf6 = t959;
    *(uint8_t*)0x7fff001fecf5 = t960;
    *(uint8_t*)0x7fff001fecf4 = t961;
    *(uint8_t*)0x7fff001fecf3 = t962;
    *(uint8_t*)0x7fff001fecf2 = t963;
    *(uint8_t*)0x7fff001fecf1 = t964;
    *(uint64_t*)0x7fff001fecf0 = v12648;

    // 0x141534460: mov qword ptr [rcx + rax], r8
    *(uint8_t*)0x7fff001fecf7 = t1000;
    *(uint8_t*)0x7fff001fecf6 = t1001;
    *(uint8_t*)0x7fff001fecf5 = t1002;
    *(uint8_t*)0x7fff001fecf4 = t1003;
    *(uint8_t*)0x7fff001fecf3 = t1004;
    *(uint8_t*)0x7fff001fecf2 = t1005;
    *(uint8_t*)0x7fff001fecf1 = t1006;
    *(uint64_t*)0x7fff001fecf0 = v12752;

    // 0x141534498: mov qword ptr [rcx + rax], r14
    *(uint8_t*)0x7fff001fecf7 = t986;
    *(uint8_t*)0x7fff001fecf6 = t987;
    *(uint8_t*)0x7fff001fecf5 = t988;
    *(uint8_t*)0x7fff001fecf4 = t989;
    *(uint8_t*)0x7fff001fecf3 = t990;
    *(uint8_t*)0x7fff001fecf2 = t991;
    *(uint8_t*)0x7fff001fecf1 = t992;
    *(uint64_t*)0x7fff001fecf0 = v12726;

    // 0x1415344d7: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t1014;
    *(uint8_t*)0x7fff001fecf6 = t1015;
    *(uint8_t*)0x7fff001fecf5 = t1016;
    *(uint8_t*)0x7fff001fecf4 = t1017;
    *(uint8_t*)0x7fff001fecf3 = t1018;
    *(uint8_t*)0x7fff001fecf2 = t1019;
    *(uint8_t*)0x7fff001fecf1 = t1020;
    *(uint64_t*)0x7fff001fecf0 = v13214;

    // 0x141534516: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t1021;
    *(uint8_t*)0x7fff001fecf6 = t1022;
    *(uint8_t*)0x7fff001fecf5 = t1023;
    *(uint8_t*)0x7fff001fecf4 = t1024;
    *(uint8_t*)0x7fff001fecf3 = t1025;
    *(uint8_t*)0x7fff001fecf2 = t1026;
    *(uint8_t*)0x7fff001fecf1 = t1027;
    *(uint64_t*)0x7fff001fecf0 = v13278;

    // 0x14153452d: mov qword ptr [rbp - 8], r11
    *(uint64_t*)0x7fff001fee28 = v12595;

    // 0x141534547: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed88 = v13335;

    // 0x141534561: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x9d75e297e0b9137d;

    // 0x141534568: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v13377;

    // 0x14153457c: cmp r13, rdx
    *(bytes<0>*)<sym> = 0x9d75e297e0b9137e;

    // 0x1415345e2: mov qword ptr [rcx + rax], rdx
    *(uint8_t*)0x7fff001fecf7 = t1028;
    *(uint8_t*)0x7fff001fecf6 = t1029;
    *(uint8_t*)0x7fff001fecf5 = t1030;
    *(uint8_t*)0x7fff001fecf4 = t1031;
    *(uint8_t*)0x7fff001fecf3 = t1032;
    *(uint8_t*)0x7fff001fecf2 = t1033;
    *(uint8_t*)0x7fff001fecf1 = t1034;
    *(uint64_t*)0x7fff001fecf0 = v13505;

    // 0x14153460a: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v12581;

    // 0x14153462e: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v13597;

    // 0x1415346a7: mov qword ptr [rbp - 0x18], r14
    *(uint64_t*)0x7fff001fee18 = v13715;

    // 0x1415346dc: mov qword ptr [rbp - 0xf8], r12
    *(uint64_t*)0x7fff001fed38 = v11704;

    // 0x14153470a: mov qword ptr [rbp - 0xf0], rbx
    *(uint64_t*)0x7fff001fed40 = v13841;

    // 0x141534721: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v12551;

    // 0x14153473b: mov qword ptr [rbp - 0x78], r8
    *(uint64_t*)0x7fff001fedb8 = v13895;

    // 0x1415347ae: mov qword ptr [rbp - 0x168], r10
    *(uint8_t*)0x7fff001feccf = 0x4c;
    *(uint8_t*)0x7fff001fecce = 0xe4;
    *(uint8_t*)0x7fff001feccd = 0xa5;
    *(uint8_t*)0x7fff001feccc = 0xb;
    *(uint8_t*)0x7fff001feccb = 0xec;
    *(uint8_t*)0x7fff001fecca = 0xb8;
    *(uint8_t*)0x7fff001fecc9 = 0xa6;
    *(uint64_t*)0x7fff001fecc8 = v13891;

    // 0x1415347c0: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v14035;

    // 0x1415347ce: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v14062;

    // 0x1415347d9: mov qword ptr [rbp - 0x68], r12
    *(uint64_t*)0x7fff001fedc8 = v14081;

    // 0x1415347e1: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v14096;

    // 0x1415347f9: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe1940785ea868959;

    // 0x141534800: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v14134;

    // 0x141534810: cmp r13, r8
    *(bytes<0>*)<sym> = 0xe1940785ea86895a;

    // 0x141534819: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v14164;

    // 0x14153481d: mov qword ptr [rbx + rax], rdi
    *(uint64_t*)0x7fff001fecf0 = v13676;

    // 0x141534862: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v13407;

    // 0x14153490b: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v14449;

    // 0x14153499a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed4f = t1035;
    *(uint8_t*)0x7fff001fed4e = t1036;
    *(uint8_t*)0x7fff001fed4d = t1037;
    *(uint8_t*)0x7fff001fed4c = t1038;
    *(uint8_t*)0x7fff001fed4b = t1039;
    *(uint8_t*)0x7fff001fed4a = t1040;
    *(uint8_t*)0x7fff001fed49 = t1041;
    *(uint64_t*)0x7fff001fed48 = v14475;

    // 0x1415349b8: cmp r13, rcx
    *(bytes<0>*)<sym> = t1042;

    // 0x1415349bf: mov qword ptr [rbp - 0xd0], rdi
    *(uint64_t*)0x7fff001fed60 = v14688;

    // 0x1415349dd: mov qword ptr [rbp - 0xc8], rdi
    *(uint64_t*)0x7fff001fed68 = v14719;

    // 0x1415349f7: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed70 = v14748;

    // 0x141534a06: and esi, eax
    *(bytes<0>*)<sym> = t1043;

    // 0x141534a08: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = t1044;
    *(uint8_t*)0x7fff001fedd6 = t1045;
    *(uint8_t*)0x7fff001fedd5 = t1046;
    *(uint8_t*)0x7fff001fedd4 = t1047;
    *(uint8_t*)0x7fff001fedd3 = t1048;
    *(uint8_t*)0x7fff001fedd2 = t1049;
    *(uint8_t*)0x7fff001fedd1 = t1050;
    *(uint64_t*)0x7fff001fedd0 = v14778;

    // 0x141534a99: mov qword ptr [rbp - 0x128], r8
    *(uint64_t*)0x7fff001fed08 = v14848;

    // 0x141534ad8: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v15006;

    // 0x141534b23: cmp r15, rax
    *(bytes<0>*)<sym> = 0x7117fce82e63caa8;

    // 0x141534b57: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v15163;

    // 0x141534be7: mov qword ptr [rbp - 0x120], r14
    *(uint64_t*)0x7fff001fed10 = v14347;

    // 0x141534c41: mov qword ptr [rcx + r14], r8
    *(uint64_t*)0x7fff001fecf0 = v15412;

    // 0x141534c5c: cmp r13, rax
    *(bytes<0>*)<sym> = 0xf0eef824b0802dff;

    // 0x141534c6d: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v15468;

    // 0x141534c7d: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v15490;

    // 0x141534c84: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v15503;

    // 0x141534c95: mov qword ptr [rbp - 0xe0], rcx
    *(uint64_t*)0x7fff001fed50 = v15523;

    // 0x141534cae: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = t1051;
    *(uint8_t*)0x7fff001fed46 = t1052;
    *(uint8_t*)0x7fff001fed45 = t1053;
    *(uint8_t*)0x7fff001fed44 = t1054;
    *(uint8_t*)0x7fff001fed43 = t1055;
    *(uint8_t*)0x7fff001fed42 = t1056;
    *(uint8_t*)0x7fff001fed41 = t1057;
    *(uint64_t*)0x7fff001fed40 = v15549;

    // 0x141534cdb: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = t1058;
    *(uint8_t*)0x7fff001fecd6 = t1059;
    *(uint8_t*)0x7fff001fecd5 = t1060;
    *(uint8_t*)0x7fff001fecd4 = t1061;
    *(uint8_t*)0x7fff001fecd3 = t1062;
    *(uint8_t*)0x7fff001fecd2 = t1063;
    *(uint8_t*)0x7fff001fecd1 = t1064;
    *(uint64_t*)0x7fff001fecd0 = v15592;

    // 0x141534ce5: mov qword ptr [rbp - 0x18], r11
    *(uint8_t*)0x7fff001fee1f = t1065;
    *(uint8_t*)0x7fff001fee1e = t1066;
    *(uint8_t*)0x7fff001fee1d = t1067;
    *(uint8_t*)0x7fff001fee1c = t1068;
    *(uint8_t*)0x7fff001fee1b = t1069;
    *(uint8_t*)0x7fff001fee1a = t1070;
    *(uint8_t*)0x7fff001fee19 = t1071;
    *(uint64_t*)0x7fff001fee18 = v15607;

    // 0x141534ced: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v15626;

    // 0x141534d02: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = t1072;
    *(uint8_t*)0x7fff001fedc6 = t1073;
    *(uint8_t*)0x7fff001fedc5 = t1074;
    *(uint8_t*)0x7fff001fedc4 = t1075;
    *(uint8_t*)0x7fff001fedc3 = t1076;
    *(uint8_t*)0x7fff001fedc2 = t1077;
    *(uint8_t*)0x7fff001fedc1 = t1078;
    *(uint64_t*)0x7fff001fedc0 = v15659;

    // 0x141534d14: mov qword ptr [rax + r9], rcx
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1;
    *(uint8_t*)0x7fff001ff009 = 0xcc;
    *(uint64_t*)0x7fff001ff008 = v15680;

    // 0x141534d5c: mov qword ptr [rbp - 0x158], rcx
    *(uint64_t*)0x7fff001fecd8 = v15745;

    // 0x141534d97: mov dword ptr [rdi + r12], eax
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x141534da9: mov qword ptr [rbp - 0xe8], rbx
    *(uint8_t*)0x7fff001fed4f = t1079;
    *(uint8_t*)0x7fff001fed4e = t1080;
    *(uint8_t*)0x7fff001fed4d = t1081;
    *(uint8_t*)0x7fff001fed4c = t1082;
    *(uint8_t*)0x7fff001fed4b = t1083;
    *(uint8_t*)0x7fff001fed4a = t1084;
    *(uint8_t*)0x7fff001fed49 = t1085;
    *(uint64_t*)0x7fff001fed48 = v15835;

    // 0x141534e4e: mov qword ptr [rbp - 0xd8], r8
    *(uint64_t*)0x7fff001fed58 = v16028;

    // 0x141534e73: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecef = t1086;
    *(uint8_t*)0x7fff001fecee = t1087;
    *(uint8_t*)0x7fff001feced = t1088;
    *(uint8_t*)0x7fff001fecec = t1089;
    *(uint8_t*)0x7fff001feceb = t1090;
    *(uint8_t*)0x7fff001fecea = t1091;
    *(uint8_t*)0x7fff001fece9 = t1092;
    *(uint64_t*)0x7fff001fece8 = v16072;

    // 0x141534f1d: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v15488;

    // 0x141534f65: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v16352;

    // 0x141534f6d: mov qword ptr [rbp - 0x150], rsi
    *(uint64_t*)0x7fff001fece0 = v16365;

    // 0x141534fbb: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xfd470669a5f9a5c5;

    // 0x141534fc1: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16475;

    // 0x141535058: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v16655;

    // 0x1415350c2: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v16637;

    // 0x1415350de: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = t1093;
    *(uint8_t*)0x7fff001fed56 = t1094;
    *(uint8_t*)0x7fff001fed55 = t1095;
    *(uint8_t*)0x7fff001fed54 = t1096;
    *(uint8_t*)0x7fff001fed53 = t1097;
    *(uint8_t*)0x7fff001fed52 = t1098;
    *(uint8_t*)0x7fff001fed51 = t1099;
    *(uint64_t*)0x7fff001fed50 = v16834;

    // 0x1415350ec: mov qword ptr [r10], rdx
    *(uint8_t*)0x7fff001fee47 = t1093;
    *(uint8_t*)0x7fff001fee46 = t1094;
    *(uint8_t*)0x7fff001fee45 = t1095;
    *(uint8_t*)0x7fff001fee44 = t1096;
    *(uint8_t*)0x7fff001fee43 = t1097;
    *(uint8_t*)0x7fff001fee42 = t1098;
    *(uint8_t*)0x7fff001fee41 = t1099;
    *(uint64_t*)0x7fff001fee40 = v16834;

    // 0x1415350ef: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t1100;
    *(uint8_t*)0x7fff001fee4e = t1101;
    *(uint8_t*)0x7fff001fee4d = t1102;
    *(uint8_t*)0x7fff001fee4c = t1103;
    *(uint8_t*)0x7fff001fee4b = t1104;
    *(uint8_t*)0x7fff001fee4a = t1105;
    *(uint8_t*)0x7fff001fee49 = t1106;
    *(uint64_t*)0x7fff001fee48 = v16822;

    // 0x1415351a3: mov qword ptr [r10 + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1107;
    *(uint8_t*)0x7fff001fee76 = t1108;
    *(uint8_t*)0x7fff001fee75 = t1109;
    *(uint8_t*)0x7fff001fee74 = t1110;
    *(uint8_t*)0x7fff001fee73 = t1111;
    *(uint8_t*)0x7fff001fee72 = t1112;
    *(uint8_t*)0x7fff001fee71 = t1113;
    *(uint64_t*)0x7fff001fee70 = v17043;

    // 0x1415351c8: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t1114;
    *(uint8_t*)0x7fff001fedee = t1115;
    *(uint8_t*)0x7fff001feded = t1116;
    *(uint8_t*)0x7fff001fedec = t1117;
    *(uint8_t*)0x7fff001fedeb = t1118;
    *(uint8_t*)0x7fff001fedea = t1119;
    *(uint8_t*)0x7fff001fede9 = t1120;
    *(uint64_t*)0x7fff001fede8 = v17083;

    // 0x1415351dd: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v17106;

    // 0x1415351ee: mov qword ptr [rbp - 0x50], rsi
    *(uint64_t*)0x7fff001fede0 = v17127;

    // 0x141535206: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t1121;
    *(uint8_t*)0x7fff001fed8e = t1122;
    *(uint8_t*)0x7fff001fed8d = t1123;
    *(uint8_t*)0x7fff001fed8c = t1124;
    *(uint8_t*)0x7fff001fed8b = t1125;
    *(uint8_t*)0x7fff001fed8a = t1126;
    *(uint8_t*)0x7fff001fed89 = t1127;
    *(uint64_t*)0x7fff001fed88 = v17157;

    // 0x141535223: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t1128;
    *(uint8_t*)0x7fff001fee26 = t1129;
    *(uint8_t*)0x7fff001fee25 = t1130;
    *(uint8_t*)0x7fff001fee24 = t1131;
    *(uint8_t*)0x7fff001fee23 = t1132;
    *(uint8_t*)0x7fff001fee22 = t1133;
    *(uint8_t*)0x7fff001fee21 = t1134;
    *(uint64_t*)0x7fff001fee20 = v17182;

    // 0x141535240: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t1135;
    *(uint8_t*)0x7fff001fee0e = t1136;
    *(uint8_t*)0x7fff001fee0d = t1137;
    *(uint8_t*)0x7fff001fee0c = t1138;
    *(uint8_t*)0x7fff001fee0b = t1139;
    *(uint8_t*)0x7fff001fee0a = t1140;
    *(uint8_t*)0x7fff001fee09 = t1141;
    *(uint64_t*)0x7fff001fee08 = v17211;

    // 0x141535255: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1142;
    *(uint8_t*)0x7fff001fed7e = t1143;
    *(uint8_t*)0x7fff001fed7d = t1144;
    *(uint8_t*)0x7fff001fed7c = t1145;
    *(uint8_t*)0x7fff001fed7b = t1146;
    *(uint8_t*)0x7fff001fed7a = t1147;
    *(uint8_t*)0x7fff001fed79 = t1148;
    *(uint64_t*)0x7fff001fed78 = v17230;

    // 0x14153529f: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v17306;

    // 0x1415352b0: mov qword ptr [rbp - 0x60], rsi
    *(uint64_t*)0x7fff001fedd0 = v17323;

    // 0x1415352cf: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint64_t*)0x7fff001fed58 = v17368;

    // 0x1415352fe: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t1149;
    *(uint8_t*)0x7fff001feda6 = t1150;
    *(uint8_t*)0x7fff001feda5 = t1151;
    *(uint8_t*)0x7fff001feda4 = t1152;
    *(uint8_t*)0x7fff001feda3 = t1153;
    *(uint8_t*)0x7fff001feda2 = t1154;
    *(uint8_t*)0x7fff001feda1 = t1155;
    *(uint64_t*)0x7fff001feda0 = v17419;

    // 0x141535319: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v17454;

    // 0x141535338: mov qword ptr [rbp - 0xc8], rsi
    *(uint64_t*)0x7fff001fed68 = v17481;

    // 0x141535357: mov qword ptr [rbp - 0xc0], rsi
    *(uint64_t*)0x7fff001fed70 = v17518;

    // 0x141535380: mov qword ptr [rbp - 0x118], rsi
    *(uint64_t*)0x7fff001fed18 = v17573;

    // 0x14153538f: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v17593;

    // 0x1415353a5: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v17626;

    // 0x1415353ad: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v17641;

    // 0x1415353d7: mov qword ptr [rsi + 0x48], rdi
    *(uint8_t*)0x7fff001fee8f = t1156;
    *(uint8_t*)0x7fff001fee8e = t1157;
    *(uint8_t*)0x7fff001fee8d = t1158;
    *(uint8_t*)0x7fff001fee8c = t1159;
    *(uint8_t*)0x7fff001fee8b = t1160;
    *(uint8_t*)0x7fff001fee8a = t1161;
    *(uint8_t*)0x7fff001fee89 = t1162;
    *(uint64_t*)0x7fff001fee88 = v17688;

    // 0x141535419: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v17764;

    // 0x141535424: mov qword ptr [rsi + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t1163;
    *(uint8_t*)0x7fff001fee96 = t1164;
    *(uint8_t*)0x7fff001fee95 = t1165;
    *(uint8_t*)0x7fff001fee94 = t1166;
    *(uint8_t*)0x7fff001fee93 = t1167;
    *(uint8_t*)0x7fff001fee92 = t1168;
    *(uint8_t*)0x7fff001fee91 = t1169;
    *(uint64_t*)0x7fff001fee90 = v17786;

    // 0x14153543f: imul r15d, eax
    *(bytes<0>*)<sym> = t1170;

    // 0x1415354b5: mov qword ptr [rbp - 0x30], rbx
    *(uint64_t*)0x7fff001fee00 = v17423;

    // 0x1415354e0: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v17982;

    // 0x1415354f1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v18002;

    // 0x141535502: mov qword ptr [rbp - 0x98], rax
    *(uint64_t*)0x7fff001fed98 = v18022;

    // 0x141535516: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v18042;

    // 0x141535569: mov qword ptr [rbp - 0x108], r9
    *(uint64_t*)0x7fff001fed28 = v18166;

    // 0x14153557d: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v18205;

    // 0x1415355cb: mov qword ptr [rsi + 0x88], rax
    *(uint8_t*)0x7fff001feecf = t1171;
    *(uint8_t*)0x7fff001feece = t1172;
    *(uint8_t*)0x7fff001feecd = t1173;
    *(uint8_t*)0x7fff001feecc = t1174;
    *(uint8_t*)0x7fff001feecb = t1175;
    *(uint8_t*)0x7fff001feeca = t1176;
    *(uint8_t*)0x7fff001feec9 = t1177;
    *(uint64_t*)0x7fff001feec8 = v18307;

    // 0x141535604: mov qword ptr [rsi + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t1178;
    *(uint8_t*)0x7fff001fef2e = t1179;
    *(uint8_t*)0x7fff001fef2d = t1180;
    *(uint8_t*)0x7fff001fef2c = t1181;
    *(uint8_t*)0x7fff001fef2b = t1182;
    *(uint8_t*)0x7fff001fef2a = t1183;
    *(uint8_t*)0x7fff001fef29 = t1184;
    *(uint64_t*)0x7fff001fef28 = v18364;

    // 0x141535627: mov qword ptr [rsi + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t1185;
    *(uint8_t*)0x7fff001fef36 = t1186;
    *(uint8_t*)0x7fff001fef35 = t1187;
    *(uint8_t*)0x7fff001fef34 = t1188;
    *(uint8_t*)0x7fff001fef33 = t1189;
    *(uint8_t*)0x7fff001fef32 = t1190;
    *(uint8_t*)0x7fff001fef31 = t1191;
    *(uint64_t*)0x7fff001fef30 = v18417;

    // 0x14153568d: mov qword ptr [r12 + 0xf8], rdi
    *(uint8_t*)0x7fff001fef3f = t1192;
    *(uint8_t*)0x7fff001fef3e = t1193;
    *(uint8_t*)0x7fff001fef3d = t1194;
    *(uint8_t*)0x7fff001fef3c = t1195;
    *(uint8_t*)0x7fff001fef3b = t1196;
    *(uint8_t*)0x7fff001fef3a = t1197;
    *(uint8_t*)0x7fff001fef39 = t1198;
    *(uint64_t*)0x7fff001fef38 = v18518;

    // 0x1415356c8: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t1199;
    *(uint8_t*)0x7fff001fef46 = t1200;
    *(uint8_t*)0x7fff001fef45 = t1201;
    *(uint8_t*)0x7fff001fef44 = t1202;
    *(uint8_t*)0x7fff001fef43 = t1203;
    *(uint8_t*)0x7fff001fef42 = t1204;
    *(uint8_t*)0x7fff001fef41 = t1205;
    *(uint64_t*)0x7fff001fef40 = v18575;

    // 0x141535733: mov qword ptr [r12 + 0x120], rdi
    *(uint8_t*)0x7fff001fef67 = t1206;
    *(uint8_t*)0x7fff001fef66 = t1207;
    *(uint8_t*)0x7fff001fef65 = t1208;
    *(uint8_t*)0x7fff001fef64 = t1209;
    *(uint8_t*)0x7fff001fef63 = t1210;
    *(uint8_t*)0x7fff001fef62 = t1211;
    *(uint8_t*)0x7fff001fef61 = t1212;
    *(uint64_t*)0x7fff001fef60 = v18685;

    // 0x14153576d: mov qword ptr [r12 + 0x150], rcx
    *(uint8_t*)0x7fff001fef97 = t1213;
    *(uint8_t*)0x7fff001fef96 = t1214;
    *(uint8_t*)0x7fff001fef95 = t1215;
    *(uint8_t*)0x7fff001fef94 = t1216;
    *(uint8_t*)0x7fff001fef93 = t1217;
    *(uint8_t*)0x7fff001fef92 = t1218;
    *(uint8_t*)0x7fff001fef91 = t1219;
    *(uint64_t*)0x7fff001fef90 = v18740;

    // 0x1415357a4: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t1220;
    *(uint8_t*)0x7fff001fef9e = t1221;
    *(uint8_t*)0x7fff001fef9d = t1222;
    *(uint8_t*)0x7fff001fef9c = t1223;
    *(uint8_t*)0x7fff001fef9b = t1224;
    *(uint8_t*)0x7fff001fef9a = t1225;
    *(uint8_t*)0x7fff001fef99 = t1226;
    *(uint64_t*)0x7fff001fef98 = v18795;

    // 0x1415357de: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t1227;
    *(uint8_t*)0x7fff001fefb6 = t1228;
    *(uint8_t*)0x7fff001fefb5 = t1229;
    *(uint8_t*)0x7fff001fefb4 = t1230;
    *(uint8_t*)0x7fff001fefb3 = t1231;
    *(uint8_t*)0x7fff001fefb2 = t1232;
    *(uint8_t*)0x7fff001fefb1 = t1233;
    *(uint64_t*)0x7fff001fefb0 = v18854;

    // 0x141535802: mov qword ptr [r12 + 0x198], rax
    *(uint64_t*)0x7fff001fefd8 = v18893;

    // 0x141535815: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t1234;
    *(uint8_t*)0x7fff001fefe6 = t1235;
    *(uint8_t*)0x7fff001fefe5 = t1236;
    *(uint8_t*)0x7fff001fefe4 = t1237;
    *(uint8_t*)0x7fff001fefe3 = t1238;
    *(uint8_t*)0x7fff001fefe2 = t1239;
    *(uint8_t*)0x7fff001fefe1 = t1240;
    *(uint64_t*)0x7fff001fefe0 = v18914;

    // 0x14049bb5e: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x49;
    *(uint8_t*)0x7fff001feff9 = 0xbb;
    *(uint64_t*)0x7fff001feff8 = 0x14049bb62;

    // 0x14001cc7e: push r15
    *(uint8_t*)0x7fff001feff7 = t1241;
    *(uint8_t*)0x7fff001feff6 = t1242;
    *(uint8_t*)0x7fff001feff5 = t1243;
    *(uint8_t*)0x7fff001feff4 = t1244;
    *(uint8_t*)0x7fff001feff3 = t1245;
    *(uint8_t*)0x7fff001feff2 = t1246;
    *(uint8_t*)0x7fff001feff1 = t1247;
    *(uint64_t*)0x7fff001feff0 = v19065;

    // 0x14001cc80: push r14
    *(uint8_t*)0x7fff001fefef = t1248;
    *(uint8_t*)0x7fff001fefee = t1249;
    *(uint8_t*)0x7fff001fefed = t1250;
    *(uint8_t*)0x7fff001fefec = t1251;
    *(uint8_t*)0x7fff001fefeb = t1252;
    *(uint8_t*)0x7fff001fefea = t1253;
    *(uint8_t*)0x7fff001fefe9 = t1254;
    *(uint64_t*)0x7fff001fefe8 = v19041;

    // 0x14001cc82: push r13
    *(uint8_t*)0x7fff001fefe7 = t1255;
    *(uint8_t*)0x7fff001fefe6 = t1256;
    *(uint8_t*)0x7fff001fefe5 = t1257;
    *(uint8_t*)0x7fff001fefe4 = t1258;
    *(uint8_t*)0x7fff001fefe3 = t1259;
    *(uint8_t*)0x7fff001fefe2 = t1260;
    *(uint8_t*)0x7fff001fefe1 = t1261;
    *(uint64_t*)0x7fff001fefe0 = v19063;

    // 0x14001cc84: push r12
    *(uint8_t*)0x7fff001fefdf = t1262;
    *(uint8_t*)0x7fff001fefde = t1263;
    *(uint8_t*)0x7fff001fefdd = t1264;
    *(uint8_t*)0x7fff001fefdc = t1265;
    *(uint8_t*)0x7fff001fefdb = t1266;
    *(uint8_t*)0x7fff001fefda = t1267;
    *(uint8_t*)0x7fff001fefd9 = t1268;
    *(uint64_t*)0x7fff001fefd8 = v19039;

    // 0x14001cc86: push rsi
    *(uint8_t*)0x7fff001fefd7 = t1269;
    *(uint8_t*)0x7fff001fefd6 = t1270;
    *(uint8_t*)0x7fff001fefd5 = t1271;
    *(uint8_t*)0x7fff001fefd4 = t1272;
    *(uint8_t*)0x7fff001fefd3 = t1273;
    *(uint8_t*)0x7fff001fefd2 = t1274;
    *(uint8_t*)0x7fff001fefd1 = t1275;
    *(uint64_t*)0x7fff001fefd0 = v19049;

    // 0x14001cc87: push rdi
    *(uint8_t*)0x7fff001fefcf = t1276;
    *(uint8_t*)0x7fff001fefce = t1277;
    *(uint8_t*)0x7fff001fefcd = t1278;
    *(uint8_t*)0x7fff001fefcc = t1279;
    *(uint8_t*)0x7fff001fefcb = t1280;
    *(uint8_t*)0x7fff001fefca = t1281;
    *(uint8_t*)0x7fff001fefc9 = t1282;
    *(uint64_t*)0x7fff001fefc8 = v19081;

    // 0x14001cc88: push rbp
    *(uint8_t*)0x7fff001fefc7 = t1283;
    *(uint8_t*)0x7fff001fefc6 = t1284;
    *(uint8_t*)0x7fff001fefc5 = t1285;
    *(uint8_t*)0x7fff001fefc4 = t1286;
    *(uint8_t*)0x7fff001fefc3 = t1287;
    *(uint8_t*)0x7fff001fefc2 = t1288;
    *(uint8_t*)0x7fff001fefc1 = t1289;
    *(uint64_t*)0x7fff001fefc0 = v19071;

    // 0x14001cc89: push rbx
    *(uint8_t*)0x7fff001fefbf = t1290;
    *(uint8_t*)0x7fff001fefbe = t1291;
    *(uint8_t*)0x7fff001fefbd = t1292;
    *(uint8_t*)0x7fff001fefbc = t1293;
    *(uint8_t*)0x7fff001fefbb = t1294;
    *(uint8_t*)0x7fff001fefba = t1295;
    *(uint8_t*)0x7fff001fefb9 = t1296;
    *(uint64_t*)0x7fff001fefb8 = v19079;

    // 0x14001ccdb: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x14049bb6a: call 0x14038d063
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x49;
    *(uint8_t*)0x7fff001fee39 = 0xbb;
    *(uint64_t*)0x7fff001fee38 = 0x14049bb6f;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = 0x93;
    *(uint8_t*)0x7fff001fee4e = 0xe9;
    *(uint8_t*)0x7fff001fee4d = 0x9d;
    *(uint8_t*)0x7fff001fee4c = 0xd6;
    *(uint8_t*)0x7fff001fee4b = 0x10;
    *(uint8_t*)0x7fff001fee4a = 0xbc;
    *(uint8_t*)0x7fff001fee49 = 0x6e;
    *(uint64_t*)0x7fff001fee48 = v19272;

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
    *(uint8_t*)0x7fff001fee77 = t1297;
    *(uint8_t*)0x7fff001fee76 = t1298;
    *(uint8_t*)0x7fff001fee75 = t1299;
    *(uint8_t*)0x7fff001fee74 = t1300;
    *(uint8_t*)0x7fff001fee73 = t1301;
    *(uint8_t*)0x7fff001fee72 = t1302;
    *(uint8_t*)0x7fff001fee71 = t1303;
    *(uint64_t*)0x7fff001fee70 = v19035;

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
    *(uint8_t*)0x7fff001fee8f = t1304;
    *(uint8_t*)0x7fff001fee8e = t1305;
    *(uint8_t*)0x7fff001fee8d = t1306;
    *(uint8_t*)0x7fff001fee8c = t1307;
    *(uint8_t*)0x7fff001fee8b = t1308;
    *(uint8_t*)0x7fff001fee8a = t1309;
    *(uint8_t*)0x7fff001fee89 = t1310;
    *(uint64_t*)0x7fff001fee88 = v19321;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t1311;
    *(uint8_t*)0x7fff001fee96 = t1312;
    *(uint8_t*)0x7fff001fee95 = t1313;
    *(uint8_t*)0x7fff001fee94 = t1314;
    *(uint8_t*)0x7fff001fee93 = t1315;
    *(uint8_t*)0x7fff001fee92 = t1316;
    *(uint8_t*)0x7fff001fee91 = t1317;
    *(uint64_t*)0x7fff001fee90 = v19327;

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
    *(uint8_t*)0x7fff001feecf = t1318;
    *(uint8_t*)0x7fff001feece = t1319;
    *(uint8_t*)0x7fff001feecd = t1320;
    *(uint8_t*)0x7fff001feecc = t1321;
    *(uint8_t*)0x7fff001feecb = t1322;
    *(uint8_t*)0x7fff001feeca = t1323;
    *(uint8_t*)0x7fff001feec9 = t1324;
    *(uint64_t*)0x7fff001feec8 = v19318;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v19299;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v19542;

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
    *(uint64_t*)0x7fff001fee30 = v19556;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v19590;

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
    *(uint64_t*)0x7fff001fee28 = v19603;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t1325;
    *(uint8_t*)0x7fff001fee26 = t1326;
    *(uint8_t*)0x7fff001fee25 = t1327;
    *(uint8_t*)0x7fff001fee24 = t1328;
    *(uint8_t*)0x7fff001fee23 = t1329;
    *(uint8_t*)0x7fff001fee22 = t1330;
    *(uint8_t*)0x7fff001fee21 = t1331;
    *(uint64_t*)0x7fff001fee20 = v19309;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v19665;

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
    *(uint8_t*)0x7fff001fef2f = t1332;
    *(uint8_t*)0x7fff001fef2e = t1333;
    *(uint8_t*)0x7fff001fef2d = t1334;
    *(uint8_t*)0x7fff001fef2c = t1335;
    *(uint8_t*)0x7fff001fef2b = t1336;
    *(uint8_t*)0x7fff001fef2a = t1337;
    *(uint8_t*)0x7fff001fef29 = t1338;
    *(uint64_t*)0x7fff001fef28 = v19059;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v19681;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t1339;
    *(uint8_t*)0x7fff001fef3e = t1340;
    *(uint8_t*)0x7fff001fef3d = t1341;
    *(uint8_t*)0x7fff001fef3c = t1342;
    *(uint8_t*)0x7fff001fef3b = t1343;
    *(uint8_t*)0x7fff001fef3a = t1344;
    *(uint8_t*)0x7fff001fef39 = t1345;
    *(uint64_t*)0x7fff001fef38 = v19324;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t1346;
    *(uint8_t*)0x7fff001fef46 = t1347;
    *(uint8_t*)0x7fff001fef45 = t1348;
    *(uint8_t*)0x7fff001fef44 = t1349;
    *(uint8_t*)0x7fff001fef43 = t1350;
    *(uint8_t*)0x7fff001fef42 = t1351;
    *(uint8_t*)0x7fff001fef41 = t1352;
    *(uint64_t*)0x7fff001fef40 = v19330;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v19067;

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
    *(uint8_t*)0x7fff001fef67 = t1353;
    *(uint8_t*)0x7fff001fef66 = t1354;
    *(uint8_t*)0x7fff001fef65 = t1355;
    *(uint8_t*)0x7fff001fef64 = t1356;
    *(uint8_t*)0x7fff001fef63 = t1357;
    *(uint8_t*)0x7fff001fef62 = t1358;
    *(uint8_t*)0x7fff001fef61 = t1359;
    *(uint64_t*)0x7fff001fef60 = v19312;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v19073;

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
    *(uint8_t*)0x7fff001fef97 = t1360;
    *(uint8_t*)0x7fff001fef96 = t1361;
    *(uint8_t*)0x7fff001fef95 = t1362;
    *(uint8_t*)0x7fff001fef94 = t1363;
    *(uint8_t*)0x7fff001fef93 = t1364;
    *(uint8_t*)0x7fff001fef92 = t1365;
    *(uint8_t*)0x7fff001fef91 = t1366;
    *(uint64_t*)0x7fff001fef90 = v19678;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t1367;
    *(uint8_t*)0x7fff001fef9e = t1368;
    *(uint8_t*)0x7fff001fef9d = t1369;
    *(uint8_t*)0x7fff001fef9c = t1370;
    *(uint8_t*)0x7fff001fef9b = t1371;
    *(uint8_t*)0x7fff001fef9a = t1372;
    *(uint8_t*)0x7fff001fef99 = t1373;
    *(uint64_t*)0x7fff001fef98 = v19315;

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
    *(uint8_t*)0x7fff001fefb7 = t1374;
    *(uint8_t*)0x7fff001fefb6 = t1375;
    *(uint8_t*)0x7fff001fefb5 = t1376;
    *(uint8_t*)0x7fff001fefb4 = t1377;
    *(uint8_t*)0x7fff001fefb3 = t1378;
    *(uint8_t*)0x7fff001fefb2 = t1379;
    *(uint8_t*)0x7fff001fefb1 = t1380;
    *(uint64_t*)0x7fff001fefb0 = v19219;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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

    // 0x14049bb79: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v19952;

    // 0x140212ed4: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee47 = 0x4e;
    *(uint8_t*)0x7fff001fee46 = 0x47;
    *(uint8_t*)0x7fff001fee45 = 0x65;
    *(uint8_t*)0x7fff001fee44 = 0x29;
    *(uint8_t*)0x7fff001fee43 = 0xa7;
    *(uint8_t*)0x7fff001fee42 = 0x34;
    *(uint8_t*)0x7fff001fee41 = 0xe;
    *(uint64_t*)0x7fff001fee40 = v19985;

    // 0x140212ee5: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = 0x1a;
    *(uint8_t*)0x7fff001fefde = 0x71;
    *(uint8_t*)0x7fff001fefdd = 0x11;
    *(uint8_t*)0x7fff001fefdc = 0x3a;
    *(uint8_t*)0x7fff001fefdb = 0x27;
    *(uint8_t*)0x7fff001fefda = 0xf7;
    *(uint8_t*)0x7fff001fefd9 = 0x55;
    *(uint64_t*)0x7fff001fefd8 = v20006;

    // 0x142c0acf3: push rbp
    *(uint8_t*)0x7fff001fee37 = t1353;
    *(uint8_t*)0x7fff001fee36 = t1354;
    *(uint8_t*)0x7fff001fee35 = t1355;
    *(uint8_t*)0x7fff001fee34 = t1356;
    *(uint8_t*)0x7fff001fee33 = t1357;
    *(uint8_t*)0x7fff001fee32 = t1358;
    *(uint8_t*)0x7fff001fee31 = t1359;
    *(uint64_t*)0x7fff001fee30 = v19312;

    // 0x142c0adaa: mov qword ptr [rbp - 0xa0], rcx
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v20231;

    // 0x142c0adbe: mov qword ptr [rbp - 0x78], r14
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v20155;

    // 0x142c0ade4: mov qword ptr [rbp - 0xb0], rbx
    *(uint8_t*)0x7fff001fed87 = 0xa7;
    *(uint8_t*)0x7fff001fed86 = 0x69;
    *(uint8_t*)0x7fff001fed85 = 0xb4;
    *(uint8_t*)0x7fff001fed84 = 0x1c;
    *(uint8_t*)0x7fff001fed83 = 0x1a;
    *(uint8_t*)0x7fff001fed82 = 0xa4;
    *(uint8_t*)0x7fff001fed81 = 0x47;
    *(uint64_t*)0x7fff001fed80 = v20204;

    // 0x142c0adfd: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v20340;

    // 0x142c0ae47: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0ae4e: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v20444;

    // 0x142c0ae77: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe43ad342efb2c009;

    // 0x142c0ae8d: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xe43ad342efb2c00a;

    // 0x142c0aebb: mov qword ptr [rbp - 0x158], rax
    *(uint8_t*)0x7fff001fecdf = 0x4e;
    *(uint8_t*)0x7fff001fecde = 0x47;
    *(uint8_t*)0x7fff001fecdd = 0x65;
    *(uint8_t*)0x7fff001fecdc = 0x29;
    *(uint8_t*)0x7fff001fecdb = 0xa7;
    *(uint8_t*)0x7fff001fecda = 0x34;
    *(uint8_t*)0x7fff001fecd9 = 0xe;
    *(uint64_t*)0x7fff001fecd8 = v20569;

    // 0x142c0aec7: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x93;
    *(uint8_t*)0x7fff001fed3e = 0xe9;
    *(uint8_t*)0x7fff001fed3d = 0x9d;
    *(uint8_t*)0x7fff001fed3c = 0xd6;
    *(uint8_t*)0x7fff001fed3b = 0x10;
    *(uint8_t*)0x7fff001fed3a = 0xbc;
    *(uint8_t*)0x7fff001fed39 = 0x6e;
    *(uint64_t*)0x7fff001fed38 = v20582;

    // 0x142c0aed3: mov qword ptr [rbp - 0x108], rax
    *(uint8_t*)0x7fff001fed2f = t1381;
    *(uint8_t*)0x7fff001fed2e = t1382;
    *(uint8_t*)0x7fff001fed2d = t1383;
    *(uint8_t*)0x7fff001fed2c = t1384;
    *(uint8_t*)0x7fff001fed2b = t1385;
    *(uint8_t*)0x7fff001fed2a = t1386;
    *(uint8_t*)0x7fff001fed29 = t1387;
    *(uint64_t*)0x7fff001fed28 = v20595;

    // 0x142c0aedf: mov qword ptr [rbp - 0x140], rax
    *(uint8_t*)0x7fff001fecf7 = t1388;
    *(uint8_t*)0x7fff001fecf6 = t1389;
    *(uint8_t*)0x7fff001fecf5 = t1390;
    *(uint8_t*)0x7fff001fecf4 = t1391;
    *(uint8_t*)0x7fff001fecf3 = t1392;
    *(uint8_t*)0x7fff001fecf2 = t1393;
    *(uint8_t*)0x7fff001fecf1 = t1394;
    *(uint64_t*)0x7fff001fecf0 = v20608;

    // 0x142c0aeee: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1395;
    *(uint8_t*)0x7fff001fedb6 = t1396;
    *(uint8_t*)0x7fff001fedb5 = t1397;
    *(uint8_t*)0x7fff001fedb4 = t1398;
    *(uint8_t*)0x7fff001fedb3 = t1399;
    *(uint8_t*)0x7fff001fedb2 = t1400;
    *(uint8_t*)0x7fff001fedb1 = t1401;
    *(uint64_t*)0x7fff001fedb0 = v20621;

    // 0x142c0af02: mov qword ptr [rbp - 0x160], rax
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x1;
    *(uint8_t*)0x7fff001fecd3 = 0x40;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x3d;
    *(uint64_t*)0x7fff001fecd0 = v20636;

    // 0x142c0af11: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t1402;
    *(uint8_t*)0x7fff001fed46 = t1403;
    *(uint8_t*)0x7fff001fed45 = t1404;
    *(uint8_t*)0x7fff001fed44 = t1405;
    *(uint8_t*)0x7fff001fed43 = t1406;
    *(uint8_t*)0x7fff001fed42 = t1407;
    *(uint8_t*)0x7fff001fed41 = t1408;
    *(uint64_t*)0x7fff001fed40 = v20649;

    // 0x142c0af20: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t1409;
    *(uint8_t*)0x7fff001fedd6 = t1410;
    *(uint8_t*)0x7fff001fedd5 = t1411;
    *(uint8_t*)0x7fff001fedd4 = t1412;
    *(uint8_t*)0x7fff001fedd3 = t1413;
    *(uint8_t*)0x7fff001fedd2 = t1414;
    *(uint8_t*)0x7fff001fedd1 = t1415;
    *(uint64_t*)0x7fff001fedd0 = v20662;

    // 0x142c0af2c: mov qword ptr [rbp - 0x110], rax
    *(uint8_t*)0x7fff001fed27 = t1416;
    *(uint8_t*)0x7fff001fed26 = t1417;
    *(uint8_t*)0x7fff001fed25 = t1418;
    *(uint8_t*)0x7fff001fed24 = t1419;
    *(uint8_t*)0x7fff001fed23 = t1420;
    *(uint8_t*)0x7fff001fed22 = t1421;
    *(uint8_t*)0x7fff001fed21 = t1422;
    *(uint64_t*)0x7fff001fed20 = v20675;

    // 0x142c0af3b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t1423;
    *(uint8_t*)0x7fff001fed9e = t1424;
    *(uint8_t*)0x7fff001fed9d = t1425;
    *(uint8_t*)0x7fff001fed9c = t1426;
    *(uint8_t*)0x7fff001fed9b = t1427;
    *(uint8_t*)0x7fff001fed9a = t1428;
    *(uint8_t*)0x7fff001fed99 = t1429;
    *(uint64_t*)0x7fff001fed98 = v20688;

    // 0x142c0af4a: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t1430;
    *(uint8_t*)0x7fff001fed7e = t1431;
    *(uint8_t*)0x7fff001fed7d = t1432;
    *(uint8_t*)0x7fff001fed7c = t1433;
    *(uint8_t*)0x7fff001fed7b = t1434;
    *(uint8_t*)0x7fff001fed7a = t1435;
    *(uint8_t*)0x7fff001fed79 = t1436;
    *(uint64_t*)0x7fff001fed78 = v20701;

    // 0x142c0af59: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t1437;
    *(uint8_t*)0x7fff001fecee = t1438;
    *(uint8_t*)0x7fff001feced = t1439;
    *(uint8_t*)0x7fff001fecec = t1440;
    *(uint8_t*)0x7fff001feceb = t1441;
    *(uint8_t*)0x7fff001fecea = t1442;
    *(uint8_t*)0x7fff001fece9 = t1443;
    *(uint64_t*)0x7fff001fece8 = v20714;

    // 0x142c0af68: mov qword ptr [rbp - 0x150], rax
    *(uint8_t*)0x7fff001fece7 = t1444;
    *(uint8_t*)0x7fff001fece6 = t1445;
    *(uint8_t*)0x7fff001fece5 = t1446;
    *(uint8_t*)0x7fff001fece4 = t1447;
    *(uint8_t*)0x7fff001fece3 = t1448;
    *(uint8_t*)0x7fff001fece2 = t1449;
    *(uint8_t*)0x7fff001fece1 = t1450;
    *(uint64_t*)0x7fff001fece0 = v20727;

    // 0x142c0af7d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v20742;

    // 0x142c0afc6: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v20826;

    // 0x142c0b03e: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t1451;
    *(uint8_t*)0x7fff001fed0e = t1452;
    *(uint8_t*)0x7fff001fed0d = t1453;
    *(uint8_t*)0x7fff001fed0c = t1454;
    *(uint8_t*)0x7fff001fed0b = t1455;
    *(uint8_t*)0x7fff001fed0a = t1456;
    *(uint8_t*)0x7fff001fed09 = t1457;
    *(uint64_t*)0x7fff001fed08 = v20067;

    // 0x142c0b05c: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v20996;

    // 0x142c0b094: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21070;

    // 0x142c0b0bc: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v21125;

    // 0x142c0b125: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v21240;

    // 0x142c0b147: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xff;
    *(uint8_t*)0x7fff001fedde = 0xff;
    *(uint8_t*)0x7fff001feddd = 0xff;
    *(uint8_t*)0x7fff001feddc = 0xff;
    *(uint8_t*)0x7fff001feddb = 0xff;
    *(uint8_t*)0x7fff001fedda = 0xff;
    *(uint8_t*)0x7fff001fedd9 = 0xfc;
    *(uint64_t*)0x7fff001fedd8 = v21169;

    // 0x142c0b14f: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v21175;

    // 0x142c0b153: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = 0xff;
    *(uint8_t*)0x7fff001fee2e = 0xff;
    *(uint8_t*)0x7fff001fee2d = 0xff;
    *(uint8_t*)0x7fff001fee2c = 0xff;
    *(uint8_t*)0x7fff001fee2b = 0xff;
    *(uint8_t*)0x7fff001fee2a = 0xff;
    *(uint8_t*)0x7fff001fee29 = 0xfc;
    *(uint64_t*)0x7fff001fee28 = v21177;

    // 0x142c0b15d: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x7f;
    *(uint8_t*)0x7fff001fedfc = 0xff;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x1f;
    *(uint8_t*)0x7fff001fedf9 = 0xf0;
    *(uint64_t*)0x7fff001fedf8 = v20634;

    // 0x142c0b16b: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v20559;

    // 0x142c0b1a7: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v21444;

    // 0x142c0b1d4: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x1a;
    *(uint8_t*)0x7fff001fedf6 = 0x71;
    *(uint8_t*)0x7fff001fedf5 = 0x11;
    *(uint8_t*)0x7fff001fedf4 = 0x3a;
    *(uint8_t*)0x7fff001fedf3 = 0x27;
    *(uint8_t*)0x7fff001fedf2 = 0xf7;
    *(uint8_t*)0x7fff001fedf1 = 0x55;
    *(uint64_t*)0x7fff001fedf0 = v20478;

    // 0x142c0b1db: mov qword ptr [rbp - 0x1e8], rax
    *(uint8_t*)0x7fff001fec4f = 0xf4;
    *(uint8_t*)0x7fff001fec4e = 0x2;
    *(uint8_t*)0x7fff001fec4d = 0x10;
    *(uint8_t*)0x7fff001fec4c = 0xd4;
    *(uint8_t*)0x7fff001fec4b = 0x17;
    *(uint8_t*)0x7fff001fec4a = 0xb4;
    *(uint8_t*)0x7fff001fec49 = 0xbb;
    *(uint64_t*)0x7fff001fec48 = v21517;

    // 0x142c0b1ef: mov qword ptr [rbp - 0x1e0], rcx
    *(uint8_t*)0x7fff001fec57 = 0xff;
    *(uint8_t*)0x7fff001fec56 = 0xff;
    *(uint8_t*)0x7fff001fec55 = 0xff;
    *(uint8_t*)0x7fff001fec54 = 0xff;
    *(uint8_t*)0x7fff001fec53 = 0xff;
    *(uint8_t*)0x7fff001fec52 = 0xfe;
    *(uint8_t*)0x7fff001fec51 = 0x2b;
    *(uint64_t*)0x7fff001fec50 = v21537;

    // 0x142c0b1f6: add qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = t1458;
    *(uint8_t*)0x7fff001fece6 = t1459;
    *(uint8_t*)0x7fff001fece5 = t1460;
    *(uint8_t*)0x7fff001fece4 = t1461;
    *(uint8_t*)0x7fff001fece3 = t1462;
    *(uint8_t*)0x7fff001fece2 = t1463;
    *(uint8_t*)0x7fff001fece1 = t1464;
    *(uint64_t*)0x7fff001fece0 = t1465;

    // 0x142c0b209: mov dword ptr [rbp - 0x30], eax
    *(uint32_t*)0x7fff001fee00 = 0x80721116;

    // 0x142c0b216: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v21484;

    // 0x142c0b24d: mov qword ptr [rbp - 0x1d8], r12
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x7f;
    *(uint8_t*)0x7fff001fec5c = 0xff;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x1f;
    *(uint8_t*)0x7fff001fec59 = 0xee;
    *(uint64_t*)0x7fff001fec58 = v19948;

    // 0x142c0b26f: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b287: mov qword ptr [rdi + r10], rsi
    *(uint8_t*)0x7fff001fec47 = 0x8c;
    *(uint8_t*)0x7fff001fec46 = 0xe6;
    *(uint8_t*)0x7fff001fec45 = 0xc0;
    *(uint8_t*)0x7fff001fec44 = 0x83;
    *(uint64_t*)0x7fff001fec40 = v21782;

    // 0x142c0b293: mov dword ptr [rbp - 0xe0], edx
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint32_t*)0x7fff001fed50 = 0x0;

    // 0x142c0b2a3: cmp r13d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b2af: cmp r9w, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b2ce: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v21898;

    // 0x142c0b2df: cmp ax, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b304: mov dword ptr [rbp - 0xd8], esi
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x2;
    *(uint32_t*)0x7fff001fed58 = 0x290;

    // 0x142c0b329: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v22033;

    // 0x142c0b338: cmp word ptr [rbp - 0x70], dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b35c: test ebx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b36e: cmp r9w, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b37d: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b39a: test dword ptr [rbp - 0xe8], 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b3b7: cmp ebx, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b3ce: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b3de: cmp word ptr [rbp - 0x28], bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b451: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x80;
    *(uint8_t*)0x7fff001fee26 = 0xc4;
    *(uint8_t*)0x7fff001fee25 = 0xce;
    *(uint8_t*)0x7fff001fee24 = 0x41;
    *(uint64_t*)0x7fff001fee20 = v22463;

    // 0x142c0b466: lea esi, [rax + r12]
    *(bytes<0>*)<sym> = t1466;

    // 0x142c0b475: mov ecx, r12d
    *(bytes<0>*)<sym> = t1466;

    // 0x142c0b47d: and ecx, edx
    *(bytes<0>*)<sym> = t1467;

    // 0x142c0b47f: and ebx, edx
    *(bytes<0>*)<sym> = t1468;

    // 0x142c0b481: and esi, edx
    *(bytes<0>*)<sym> = t1468;

    // 0x142c0b491: mov r9d, r12d
    *(bytes<0>*)<sym> = t1466;

    // 0x142c0b494: shr r9d, 0xb
    *(bytes<0>*)<sym> = t1469;

    // 0x142c0b49c: and r9d, r13d
    *(bytes<0>*)<sym> = t1470;

    // 0x142c0b4a7: cmp cx, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b4b0: cmp si, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b4c5: shl r10d, 0xb
    *(bytes<0>*)<sym> = t1471;

    // 0x142c0b4c9: or r10d, esi
    *(bytes<0>*)<sym> = t1472;

    // 0x142c0b4cc: and r11d, r13d
    *(bytes<0>*)<sym> = t1470;

    // 0x142c0b4cf: and r14d, r13d
    *(bytes<0>*)<sym> = t1470;

    // 0x142c0b4d8: mov esi, r12d
    *(bytes<0>*)<sym> = t1466;

    // 0x142c0b4db: shr esi, 0x16
    *(bytes<0>*)<sym> = t1473;

    // 0x142c0b4e5: cmp r9w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b4f2: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b504: cmp r14w, r11w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b511: test eax, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b528: shl esi, 0x16
    *(bytes<0>*)<sym> = t1474;

    // 0x142c0b530: and r10d, eax
    *(bytes<0>*)<sym> = t1475;

    // 0x142c0b533: or r10d, esi
    *(bytes<0>*)<sym> = t1476;

    // 0x142c0b573: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0xe0;
    *(uint8_t*)0x7fff001fee06 = 0x93;
    *(uint8_t*)0x7fff001fee05 = 0x6b;
    *(uint8_t*)0x7fff001fee04 = 0xe4;
    *(uint8_t*)0x7fff001fee03 = 0x50;
    *(uint8_t*)0x7fff001fee02 = 0x14;
    *(uint8_t*)0x7fff001fee01 = 0x15;
    *(uint64_t*)0x7fff001fee00 = v22956;

    // 0x142c0b594: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v22981;

    // 0x142c0b5d4: mov dword ptr [rbp - 0x70], r14d
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142c0b5ef: cmp ax, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b610: cmp di, dx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b620: mov dword ptr [rbp - 0x28], eax
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x142c0b623: cmp si, di
    *(bytes<0>*)<sym> = 0x747;

    // 0x142c0b63a: mov dword ptr [rbp - 0x68], eax
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x0;

    // 0x142c0b63f: cmp cx, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b688: cmp word ptr [rbp - 0x70], r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b69e: mov dword ptr [rcx + r8], r10d
    *(uint8_t*)0x7fff001fec43 = t1477;
    *(uint8_t*)0x7fff001fec42 = t1478;
    *(uint8_t*)0x7fff001fec41 = t1479;
    *(uint32_t*)0x7fff001fec40 = v22879;

    // 0x142c0b6a7: test r15d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6be: cmp r8w, r13w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6cd: test r14d, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6e7: cmp di, si
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b6ff: cmp si, r8w
    *(bytes<0>*)<sym> = 0xe1;

    // 0x142c0b720: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x21;
    *(uint8_t*)0x7fff001fee22 = 0xc7;
    *(uint8_t*)0x7fff001fee21 = 0xf;
    *(uint32_t*)0x7fff001fee20 = 0x21c70f47;

    // 0x142c0b76f: lea r10d, [rsi + rdx]
    *(bytes<0>*)<sym> = t1480;

    // 0x142c0b78d: and ebx, esi
    *(bytes<0>*)<sym> = t1481;

    // 0x142c0b78f: and r10d, esi
    *(bytes<0>*)<sym> = t1481;

    // 0x142c0b797: mov r9d, ecx
    *(bytes<0>*)<sym> = t1482;

    // 0x142c0b79a: shr r9d, 0xb
    *(bytes<0>*)<sym> = t1483;

    // 0x142c0b7b7: cmp r8w, bx
    *(bytes<0>*)<sym> = t1484;

    // 0x142c0b7c2: cmp r10w, bx
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b7df: add esi, r11d
    *(bytes<0>*)<sym> = t1485;

    // 0x142c0b7e5: and r15d, edi
    *(bytes<0>*)<sym> = t1486;

    // 0x142c0b7ed: and edi, esi
    *(bytes<0>*)<sym> = t1487;

    // 0x142c0b7ef: shl esi, 0xb
    *(bytes<0>*)<sym> = t1488;

    // 0x142c0b7f2: or esi, r10d
    *(bytes<0>*)<sym> = t1489;

    // 0x142c0b7f9: mov ebx, ecx
    *(bytes<0>*)<sym> = t1490;

    // 0x142c0b7fb: shr ebx, 0x16
    *(bytes<0>*)<sym> = t1491;

    // 0x142c0b80a: cmp r13w, r15w
    *(bytes<0>*)<sym> = t1492;

    // 0x142c0b812: add r9d, r11d
    *(bytes<0>*)<sym> = t1485;

    // 0x142c0b818: test r9d, 0x7ff
    *(bytes<0>*)<sym> = t1493;

    // 0x142c0b823: and r10d, r11d
    *(bytes<0>*)<sym> = t1494;

    // 0x142c0b826: or r10d, r12d
    *(bytes<0>*)<sym> = t1495;

    // 0x142c0b82c: cmp di, r15w
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b83c: test edx, 0x7ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x142c0b851: add ecx, r10d
    *(bytes<0>*)<sym> = t1496;

    // 0x142c0b85c: and esi, eax
    *(bytes<0>*)<sym> = t1497;

    // 0x142c0b85e: shl ecx, 0x16
    *(bytes<0>*)<sym> = t1498;

    // 0x142c0b861: or esi, ecx
    *(bytes<0>*)<sym> = t1499;

    // 0x142c0b86d: mov dword ptr [rax + r14], esi
    *(uint8_t*)0x7fff001fec43 = t1500;
    *(uint8_t*)0x7fff001fec42 = t1501;
    *(uint8_t*)0x7fff001fec41 = t1502;
    *(uint32_t*)0x7fff001fec40 = v24172;

    // 0x142c0b8d3: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xb69b8330b9ec1835;

    // 0x142c0b8e8: cmp r14, rdx
    *(bytes<0>*)<sym> = 0xb69b8330b9ec1836;

    // 0x142c0b919: mov qword ptr [rbp - 0xc8], r10
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v24304;

    // 0x142c0b92d: cmp r14, rdx
    *(bytes<0>*)<sym> = 0x39fa2ae7b801acd8;

    // 0x142c0b94b: mov qword ptr [rbp - 0xc0], r10
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v24375;
```
