# Devirtualized pseudocode — chain bdll_1803ea9fc

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ea9fc` |
| seed | `0x3ba276510959df9b` |
| insns_emulated | `4000` |
| expected_insns | `5340` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x180ae274f` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3453 |
| raw mem_writes | 3844 |
| stmts after lifting | 7297 |
| constant-only writes before fold | 4130 |
| constant-only writes after fold  | 4130 |
| byte-stores coalesced | 374 |
| stmts killed by DCE | 2918 |
| CSE duplicate RHS avoided | 180 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.19 |

## Final register state (meta.final_regs)

```
   rax = 0x18e34d47c775bbde
   rcx = 0xfffeffdff5efbffb
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001fec88
   rip = 0x180ae2752
```

## CSE common sub-expressions

```
    t1 = (v2903 - v2844)
    t2 = (v2907 - v2861)
    t3 = (v2923 + v2915)
    t4 = (v2861 + v2844)
    t5 = (v3778 & v3774)
    t6 = (0x8 + v3776)
    t7 = (v3798 & v3774)
    t8 = (v3807 >> 0x21)
    t9 = zext<?>(v3835)
   t10 = (v3846 + v3800)
   t11 = (v3836 << 0x21)
   t12 = (v3854 + v3862)
   t13 = (v3869 - v3707)
   t14 = (v4598 * v3003)
   t15 = (v4584 + v4600)
   t16 = (v4604 - v3844)
   t17 = (v4606 - v4594)
   t18 = zext<?>(v4863)
   t19 = zext<?>(v4866)
   t20 = zext<?>(v4874)
   t21 = zext<?>(v4877)
   t22 = (v4885 >> 0x18)
   t23 = zext<?>(v4896)
   t24 = zext<?>(v4899)
   t25 = zext<?>(v4922)
   t26 = zext<?>(v4936)
   t27 = (v4937 << 0x18)
   t28 = (v4878 | v4960)
   t29 = zext<?>(v4974)
   t30 = (v4995 >> 0x30)
   t31 = zext<?>(v5019)
   t32 = concat(extract<63:16>(v5020), (extract<15:0>(v4997) + zext<?>(v5006)))
   t33 = zext<?>(v5033)
   t34 = (v5034 << 0x30)
   t35 = (v4967 & v5043)
   t36 = (v5045 | v5036)
   t37 = (v5061 - v5052)
   t38 = zext<?>(v5092)
   t39 = zext<?>(v5101)
   t40 = zext<?>(v5119)
   t41 = zext<?>(v5122)
   t42 = (v5123 << 0x18)
   t43 = (v5117 | v5133)
   t44 = zext<?>(v5147)
   t45 = zext<?>(v5163)
   t46 = concat(extract<63:16>(v5164), (extract<15:0>(v5022) + zext<?>(v5157)))
   t47 = zext<?>(v5195)
   t48 = (v5196 << 0x30)
   t49 = (v5140 & v5043)
   t50 = (v5205 | v5198)
   t51 = (v5059 - v5212)
   t52 = zext<?>(v5527)
   t53 = zext<?>(v5530)
   t54 = concat(0x0, ((v5547 == 1) ? 0x1 : 0x0))
   t55 = zext<?>(v5557)
   t56 = (v5558 << 0x18)
   t57 = (v5531 | v5562)
   t58 = zext<?>(v5576)
   t59 = concat(0x0, (((~(v5633) & ~(v5637)) == 1) ? 0x1 : 0x0))
   t60 = zext<?>(v5658)
   t61 = zext<?>(v5661)
   t62 = zext<?>(v5681)
   t63 = zext<?>(v5684)
   t64 = concat(0x0, ((v5705 == 1) ? 0x1 : 0x0))
   t65 = zext<?>(v5709)
   t66 = zext<?>(v5717)
   t67 = zext<?>(v5725)
   t68 = (v5726 << 0x30)
   t69 = (v5569 & v5741)
   t70 = (v5743 | v5734)
   t71 = zext<?>(v5770)
   t72 = zext<?>(v5773)
   t73 = zext<?>(v5783)
   t74 = zext<?>(v5791)
   t75 = zext<?>(v5794)
   t76 = zext<?>(v5802)
   t77 = zext<?>(v5810)
   t78 = zext<?>(v5826)
   t79 = zext<?>(v5847)
   t80 = zext<?>(v5854)
   t81 = zext<?>(v5873)
   t82 = zext<?>(v5896)
   t83 = zext<?>(v5907)
   t84 = (v5958 - v5750)
   t85 = zext<?>(v5985)
   t86 = zext<?>(v5995)
   t87 = zext<?>(v6007)
   t88 = zext<?>(v6015)
   t89 = zext<?>(v6025)
   t90 = zext<?>(v6037)
   t91 = zext<?>(v6045)
   t92 = zext<?>(v6054)
   t93 = zext<?>(v6057)
   t94 = zext<?>(v6065)
   t95 = zext<?>(v6099)
   t96 = zext<?>(v6102)
   t97 = zext<?>(v6127)
   t98 = zext<?>(v6132)
   t99 = zext<?>(v6137)
  t100 = (v6148 >> 0x1a)
  t101 = zext<?>(v6159)
  t102 = zext<?>(v6178)
  t103 = zext<?>(v6183)
  t104 = zext<?>(v6192)
  t105 = zext<?>(v6200)
  t106 = zext<?>(v6208)
  t107 = zext<?>(v6217)
  t108 = zext<?>(v6239)
  t109 = concat(0x0, (((~(v6256) & ~(v6260)) == 1) ? 0x1 : 0x0))
  t110 = zext<?>(v6272)
  t111 = zext<?>(v6294)
  t112 = zext<?>(v6302)
  t113 = zext<?>(v6312)
  t114 = zext<?>(v6322)
  t115 = zext<?>(v6330)
  t116 = zext<?>(v6364)
  t117 = zext<?>(v6374)
  t118 = zext<?>(v6377)
  t119 = zext<?>(v6387)
  t120 = concat(extract<63:16>(v6378), (extract<15:0>(v6377) + zext<?>(v6408)))
  t121 = concat(0x0, (extract<15:0>(v6302) + zext<?>(v6424)))
  t122 = zext<?>(v6438)
  t123 = zext<?>(v6447)
  t124 = zext<?>(v6466)
  t125 = zext<?>(v6473)
  t126 = zext<?>(v6495)
  t127 = zext<?>(v6498)
  t128 = (v6499 << 0x18)
  t129 = (v6491 | v6509)
  t130 = zext<?>(v6523)
  t131 = zext<?>(v6541)
  t132 = concat(extract<63:16>(v6542), (extract<15:0>(v6539) + zext<?>(v6533)))
  t133 = zext<?>(v6553)
  t134 = (v6554 << 0x30)
  t135 = (v6516 & v6563)
  t136 = (v6565 | v6556)
  t137 = (v6670 - v6579)
  t138 = zext<?>(v6885)
  t139 = zext<?>(v6890)
  t140 = zext<?>(v6906)
  t141 = zext<?>(v6909)
  t142 = (v6910 << 0x18)
  t143 = (v6891 | v6920)
  t144 = zext<?>(v6934)
  t145 = zext<?>(v6956)
  t146 = concat(extract<63:16>(v6957), (extract<15:0>(v6539) + zext<?>(v6944)))
  t147 = zext<?>(v6979)
  t148 = (v6980 << 0x30)
  t149 = (v6927 & v6989)
  t150 = (v6991 | v6982)
  t151 = (v7016 - v6998)
  t152 = zext<?>(v7043)
  t153 = zext<?>(v7046)
  t154 = zext<?>(v7056)
  t155 = zext<?>(v7064)
  t156 = zext<?>(v7067)
  t157 = zext<?>(v7075)
  t158 = zext<?>(v7083)
  t159 = zext<?>(v7097)
  t160 = zext<?>(v7105)
  t161 = zext<?>(v7121)
  t162 = zext<?>(v7129)
  t163 = zext<?>(v7148)
  t164 = zext<?>(v7159)
  t165 = zext<?>(v7212)
  t166 = zext<?>(v7222)
  t167 = zext<?>(v7234)
  t168 = zext<?>(v7242)
  t169 = zext<?>(v7252)
  t170 = zext<?>(v7264)
  t171 = zext<?>(v7272)
  t172 = zext<?>(v7283)
  t173 = zext<?>(v7292)
  t174 = zext<?>(v7307)
  t175 = zext<?>(v7341)
  t176 = zext<?>(v7346)
  t177 = zext<?>(v7351)
  t178 = zext<?>(v7364)
  t179 = zext<?>(v7372)
  t180 = (v7380 >> 0x1a)
  t181 = zext<?>(v7391)
  t182 = zext<?>(v7412)
  t183 = zext<?>(v7420)
  t184 = concat(0x0, (((~(v7434) & ~(v7438)) == 1) ? 0x1 : 0x0))
  t185 = zext<?>(v7442)
  t186 = zext<?>(v7451)
  t187 = zext<?>(v7460)
  t188 = zext<?>(v7488)
  t189 = zext<?>(v7510)
  t190 = zext<?>(v7518)
  t191 = zext<?>(v7528)
  t192 = zext<?>(v7538)
  t193 = zext<?>(v7546)
  t194 = zext<?>(v7588)
  t195 = concat(extract<63:16>(v7578), extract<15:0>(v7518))
  t196 = zext<?>(v7612)
  t197 = zext<?>(v7615)
  t198 = zext<?>(v7626)
  t199 = zext<?>(v7645)
  t200 = zext<?>(v7648)
  t201 = concat(extract<63:16>(v7649), (extract<15:0>(v7648) + zext<?>(v7660)))
  t202 = concat(extract<63:16>(v7578), (extract<15:0>(v7518) + zext<?>(v7678)))
  t203 = zext<?>(v7692)
  t204 = zext<?>(v7701)
  t205 = zext<?>(v7759)
  t206 = zext<?>(v7764)
  t207 = concat(0x0, ((v7781 == 1) ? 0x1 : 0x0))
  t208 = zext<?>(v7791)
  t209 = (v7792 << 0x18)
  t210 = (v7765 | v7802)
  t211 = zext<?>(v7816)
  t212 = concat(0x0, (((~(v7833) & ~(v7837)) == 1) ? 0x1 : 0x0))
  t213 = zext<?>(v7845)
  t214 = zext<?>(v7854)
  t215 = zext<?>(v7865)
  t216 = zext<?>(v7874)
  t217 = concat(0x0, ((v7897 == 1) ? 0x1 : 0x0))
  t218 = zext<?>(v7901)
  t219 = zext<?>(v7909)
  t220 = zext<?>(v7917)
  t221 = (v7809 & v7926)
  t222 = (v7939 + v7928)
  t223 = (v7918 << 0x30)
  t224 = (v7947 + v7955)
  t225 = (v7962 - v7753)
  t226 = zext<?>(v9468)
  t227 = (v9644 ^ v9640)
  t228 = (v9646 * v9640)
  t229 = (v9657 >> 0x3c)
  t230 = (v9666 >> 0x20)
  t231 = (v9668 >> (zext<64>(extract<7:0>(v9659)) & 0x3f))
  t232 = (v9675 ^ v9653)
  t233 = (v9691 ^ v9689)
  t234 = (v9695 * v9689)
  t235 = (v9706 >> 0x3c)
  t236 = (v9715 >> 0x20)
  t237 = (v9717 >> (zext<64>(extract<7:0>(v9708)) & 0x3f))
  t238 = (v9682 * v9640)
  t239 = (v9724 ^ v9702)
  t240 = (v9735 * v9689)
  t241 = (v9731 ^ v9742)
  t242 = (v9755 ^ v9753)
  t243 = (v9757 * v9753)
  t244 = (v9768 >> 0x3c)
  t245 = (v9777 >> 0x20)
  t246 = (v9779 >> (zext<64>(extract<7:0>(v9770)) & 0x3f))
  t247 = (v9793 ^ v9746)
  t248 = (v9786 ^ v9764)
  t249 = (v9802 * v9753)
  t250 = (v9809 ^ v9742)
  t251 = (v9820 ^ v9813)
  t252 = (v9822 | v9795)
  t253 = (v9838 ^ v9836)
  t254 = (v9840 * v9836)
  t255 = (v9851 >> 0x3c)
  t256 = (v9860 >> 0x20)
  t257 = (v9862 >> (zext<64>(extract<7:0>(v9853)) & 0x3f))
  t258 = (v9869 ^ v9847)
  t259 = (v9876 * v9836)
  t260 = (v9883 ^ v9742)
  t261 = (v9894 ^ v9887)
  t262 = (v9896 | v9829)
  t263 = concat(0x0, ((v9939 == 1) ? 0x1 : 0x0))
  t264 = (v9945 ^ v9943)
  t265 = (v9947 * v9943)
  t266 = (v9958 >> 0x3c)
  t267 = (v9967 >> 0x20)
  t268 = (v9969 >> (zext<64>(extract<7:0>(v9960)) & 0x3f))
  t269 = zext<?>(v10000)
  t270 = (v9976 ^ v9954)
  t271 = (v10003 * v9943)
  t272 = (v10010 ^ v9742)
  t273 = (v10032 - v9176)
  t274 = (v10066 + v10058)
  t275 = (v10078 ^ v10076)
  t276 = (v10080 * v10076)
  t277 = (v10091 >> 0x3c)
  t278 = (v10100 >> 0x20)
  t279 = (v10102 >> (zext<64>(extract<7:0>(v10093)) & 0x3f))
  t280 = (v10118 ^ v10116)
  t281 = (v10120 * v10116)
  t282 = (v10131 >> 0x3c)
  t283 = (v10140 >> 0x20)
  t284 = (v10142 >> (zext<64>(extract<7:0>(v10133)) & 0x3f))
  t285 = (v10109 ^ v10087)
  t286 = (v10156 * v10076)
  t287 = (v10149 ^ v10127)
  t288 = (v10167 * v10116)
  t289 = (v10163 ^ v10174)
  t290 = (v10185 ^ v10178)
  t291 = (v10196 ^ v10194)
  t292 = (v10198 * v10194)
  t293 = (v10209 >> 0x3c)
  t294 = (v10218 >> 0x20)
  t295 = (v10220 >> (zext<64>(extract<7:0>(v10211)) & 0x3f))
  t296 = (v10227 ^ v10205)
  t297 = (v10234 * v10194)
  t298 = (v10241 ^ v10174)
  t299 = (v10252 ^ v10245)
  t300 = (v10254 | v10187)
  t301 = concat(extract<63:8>(v10187), ((v10292 == 1) ? 0x1 : 0x0))
  t302 = (v10298 ^ v10296)
  t303 = (v10300 * v10296)
  t304 = (v10311 >> 0x3c)
  t305 = (v10320 >> 0x20)
  t306 = (v10322 >> (zext<64>(extract<7:0>(v10313)) & 0x3f))
  t307 = concat(extract<63:8>(v10187), 0x0)
  t308 = (v10329 ^ v10307)
  t309 = (v10343 * v10296)
  t310 = (v10350 ^ v10174)
  t311 = concat(0x0, ((v10369 == 1) ? 0x1 : 0x0))
  t312 = (v10388 ^ v10386)
  t313 = (v10390 * v10386)
  t314 = (v10401 >> 0x3c)
  t315 = (v10410 >> 0x20)
  t316 = (v10412 >> (zext<64>(extract<7:0>(v10403)) & 0x3f))
  t317 = (v10419 ^ v10397)
  t318 = (v10426 * v10386)
  t319 = (v10433 ^ v10174)
  t320 = (v10455 - v9176)
  t321 = (v10497 + v10489)
  t322 = (v10611 >> 0x24)
  t323 = (v10627 & v10629)
  t324 = (v10601 & v10629)
  t325 = (v10645 >> 0x25)
  t326 = zext<?>(v10662)
  t327 = (v10603 & v10629)
  t328 = (v10686 << 0x25)
  t329 = (v10694 | v10671)
  t330 = (v10708 * v10701)
  t331 = (v10714 * v10701)
  t332 = (v10720 + v10716)
  t333 = (v10790 ^ v10788)
  t334 = (v10792 * v10788)
  t335 = (v10803 >> 0x3c)
  t336 = (v10812 >> 0x20)
  t337 = (v10814 >> (zext<64>(extract<7:0>(v10805)) & 0x3f))
  t338 = (v10821 ^ v10799)
  t339 = (v10828 * v10788)
  t340 = (v10001 ^ v10839)
  t341 = (v10841 * v10839)
  t342 = (v10852 >> 0x3c)
  t343 = (v10861 >> 0x20)
  t344 = (v10863 >> (zext<64>(extract<7:0>(v10854)) & 0x3f))
  t345 = (v10870 ^ v10848)
  t346 = (v10877 * v10839)
  t347 = (v10884 ^ v10835)
  t348 = (v10906 ^ v10888)
  t349 = (v10915 + v10908)
  t350 = (v10710 + v10784)
  t351 = (v10933 + v10917)
  t352 = (v10935 & v10943)
  t353 = (v10917 >> 0x21)
  t354 = zext<?>(v10967)
  t355 = (v10968 << 0x21)
  t356 = (v10976 | v10945)
  t357 = (v10990 * v10983)
  t358 = (v10716 - v10784)
  t359 = (v10996 + v10992)
  t360 = concat(extract<63:8>(v10925), 0x0)
  t361 = concat(extract<63:8>(v10925), 0x1)
  t362 = (v11277 - v11279)
  t363 = (v11273 - v11279)
  t364 = (v11311 + v11303)
  t365 = (v11803 * v3003)
  t366 = (v11809 + v4887)
  t367 = -(v11834)
  t368 = (v11869 - v11876)
  t369 = (v11886 + v11878)
  t370 = zext<?>(v11980)
  t371 = zext<?>(v12010)
  t372 = zext<?>(v12017)
  t373 = zext<?>(v12038)
  t374 = zext<?>(v12045)
  t375 = zext<?>(v12085)
  t376 = zext<?>(v12090)
  t377 = zext<?>(v12114)
  t378 = zext<?>(v12150)
  t379 = zext<?>(v12158)
  t380 = zext<?>(v12169)
  t381 = zext<?>(v12239)
  t382 = zext<?>(v12249)
  t383 = zext<?>(v12264)
  t384 = zext<?>(v12279)
  t385 = concat(0x0, (((~(v12448) & ~(v12452)) == 1) ? 0x1 : 0x0))
  t386 = concat(0x0, (((~(v12465) & ~(v12469)) == 1) ? 0x1 : 0x0))
  t387 = zext<?>(v12506)
  t388 = zext<?>(v12513)
  t389 = zext<?>(v12518)
  t390 = zext<?>(v12529)
  t391 = zext<?>(v12534)
  t392 = zext<?>(v12543)
  t393 = zext<?>(v12551)
  t394 = zext<?>(v12560)
  t395 = zext<?>(v12568)
  t396 = concat(0x0, (((~(v12586) & ~(v12590)) == 1) ? 0x1 : 0x0))
  t397 = zext<?>(v12604)
  t398 = zext<?>(v12622)
  t399 = zext<?>(v12633)
  t400 = zext<?>(v12641)
  t401 = zext<?>(v12648)
  t402 = zext<?>(v12669)
  t403 = zext<?>(v12684)
  t404 = zext<?>(v12692)
  t405 = zext<?>(v12703)
  t406 = zext<?>(v12712)
  t407 = (v12713 << 0x18)
  t408 = (v12280 | v12723)
  t409 = zext<?>(v12739)
  t410 = zext<?>(v12747)
  t411 = concat(0x0, (((~(v12934) & ~(v12938)) == 1) ? 0x1 : 0x0))
  t412 = zext<?>(v12946)
  t413 = zext<?>(v12955)
  t414 = zext<?>(v12964)
  t415 = concat(0x0, ((v12987 == 1) ? 0x1 : 0x0))
  t416 = zext<?>(v12991)
  t417 = zext<?>(v12999)
  t418 = concat(0x0, (((~(v13016) & ~(v13020)) == 1) ? 0x1 : 0x0))
  t419 = zext<?>(v13026)
  t420 = zext<?>(v13035)
  t421 = zext<?>(v13044)
  t422 = concat(0x0, ((v13065 == 1) ? 0x1 : 0x0))
  t423 = zext<?>(v13069)
  t424 = zext<?>(v13077)
  t425 = zext<?>(v13109)
  t426 = (v13110 << 0x30)
  t427 = (v12730 & v13125)
  t428 = (v13127 | v13118)
  t429 = (v13141 * v13134)
  t430 = (v13143 - v13147)
  t431 = zext<?>(v13379)
  t432 = zext<?>(v13501)
  t433 = zext<?>(v13510)
  t434 = zext<?>(v13707)
  t435 = zext<?>(v13715)
  t436 = zext<?>(v13726)
  t437 = zext<?>(v13737)
  t438 = zext<?>(v13745)
  t439 = zext<?>(v13754)
  t440 = zext<?>(v13763)
  t441 = zext<?>(v13766)
  t442 = zext<?>(v13777)
  t443 = zext<?>(v13972)
  t444 = zext<?>(v13987)
  t445 = zext<?>(v14002)
  t446 = zext<?>(v14021)
  t447 = zext<?>(v14040)
  t448 = zext<?>(v14055)
  t449 = zext<?>(v14616)
  t450 = zext<?>(v14637)
  t451 = zext<?>(v14711)
  t452 = concat(0x0, (((~(v15313) & ~(v15317)) == 1) ? 0x1 : 0x0))
  t453 = zext<?>(v15354)
  t454 = zext<?>(v15364)
  t455 = zext<?>(v15509)
  t456 = zext<?>(v15588)
  t457 = zext<?>(v15619)
  t458 = concat(0x0, (((~(v15645) & ~(v15649)) == 1) ? 0x1 : 0x0))
  t459 = zext<?>(v15662)
  t460 = zext<?>(v15672)
  t461 = zext<?>(v15677)
  t462 = zext<?>(v15778)
  t463 = zext<?>(v15785)
  t464 = zext<?>(v15793)
  t465 = zext<?>(v15808)
  t466 = zext<?>(v15819)
  t467 = zext<?>(v15834)
  t468 = zext<?>(v15853)
  t469 = zext<?>(v15864)
  t470 = zext<?>(v15893)
  t471 = zext<?>(v15902)
  t472 = zext<?>(v15910)
  t473 = zext<?>(v15913)
  t474 = concat(0x0, (((~(v15941) & ~(v15945)) == 1) ? 0x1 : 0x0))
  t475 = zext<?>(v15962)
  t476 = zext<?>(v15971)
  t477 = (v15972 << 0x18)
  t478 = (v15937 | v15982)
  t479 = zext<?>(v16009)
  t480 = zext<?>(v16024)
  t481 = concat(0x0, (((~(v16986) & ~(v16990)) == 1) ? 0x1 : 0x0))
  t482 = zext<?>(v17139)
  t483 = zext<?>(v17224)
  t484 = zext<?>(v17227)
  t485 = zext<?>(v17240)
  t486 = zext<?>(v17249)
  t487 = concat(0x0, ((v17270 == 1) ? 0x1 : 0x0))
  t488 = zext<?>(v17274)
  t489 = concat(0x0, (((~(v17295) & ~(v17299)) == 1) ? 0x1 : 0x0))
  t490 = zext<?>(v17303)
  t491 = concat(0x0, (((~(v17393) & ~(v17397)) == 1) ? 0x1 : 0x0))
  t492 = zext<?>(v17401)
  t493 = zext<?>(v17404)
  t494 = zext<?>(v17413)
  t495 = zext<?>(v17422)
  t496 = concat(0x0, ((v17445 == 1) ? 0x1 : 0x0))
  t497 = zext<?>(v17449)
  t498 = zext<?>(v17457)
  t499 = zext<?>(v17469)
  t500 = zext<?>(v17478)
  t501 = zext<?>(v17487)
  t502 = concat(0x0, ((v17508 == 1) ? 0x1 : 0x0))
  t503 = zext<?>(v17512)
  t504 = concat(0x0, (((~(v17531) & ~(v17535)) == 1) ? 0x1 : 0x0))
  t505 = zext<?>(v17539)
  t506 = zext<?>(v17555)
  t507 = concat(extract<63:16>(v17585), ((extract<15:0>(v16992) + extract<15:0>(v17303)) + zext<?>(v17595)))
  t508 = zext<?>(v17609)
  t509 = (v17610 << 0x30)
  t510 = (v17627 & v17625)
  t511 = (v17629 | v17618)
  t512 = (v17643 * v17636)
  t513 = zext<?>(v17685)
  t514 = zext<?>(v17692)
  t515 = zext<?>(v17702)
  t516 = zext<?>(v17711)
  t517 = zext<?>(v17726)
  t518 = zext<?>(v17733)
  t519 = zext<?>(v17743)
  t520 = zext<?>(v17752)
  t521 = zext<?>(v17786)
  t522 = zext<?>(v17791)
  t523 = zext<?>(v17794)
  t524 = zext<?>(v17829)
  t525 = zext<?>(v17842)
  t526 = zext<?>(v17851)
  t527 = zext<?>(v17860)
  t528 = zext<?>(v17940)
  t529 = zext<?>(v17948)
  t530 = zext<?>(v17957)
  t531 = zext<?>(v17973)
  t532 = zext<?>(v17984)
  t533 = zext<?>(v17992)
  t534 = zext<?>(v18003)
  t535 = zext<?>(v18014)
  t536 = zext<?>(v18021)
  t537 = zext<?>(v18028)
  t538 = zext<?>(v18033)
  t539 = zext<?>(v18042)
  t540 = zext<?>(v18051)
  t541 = zext<?>(v18059)
  t542 = zext<?>(v18068)
  t543 = zext<?>(v18076)
  t544 = zext<?>(v18123)
  t545 = zext<?>(v18156)
  t546 = zext<?>(v18164)
  t547 = zext<?>(v18183)
  t548 = zext<?>(v18191)
  t549 = zext<?>(v18210)
  t550 = concat(0x0, (((~(v18356) & ~(v18360)) == 1) ? 0x1 : 0x0))
  t551 = zext<?>(v18372)
  t552 = zext<?>(v18383)
  t553 = concat(0x0, (((~(v18417) & ~(v18421)) == 1) ? 0x1 : 0x0))
  t554 = concat(0x0, (((~(v18482) & ~(v18486)) == 1) ? 0x1 : 0x0))
  t555 = concat(0x0, (((~(v18506) & ~(v18510)) == 1) ? 0x1 : 0x0))
  t556 = zext<?>(v18516)
  t557 = zext<?>(v18524)
  t558 = zext<?>(v18529)
  t559 = zext<?>(v18548)
  t560 = zext<?>(v18580)
  t561 = zext<?>(v18627)
  t562 = zext<?>(v18678)
  t563 = zext<?>(v18714)
  t564 = zext<?>(v18736)
  t565 = zext<?>(v18745)
  t566 = zext<?>(v18769)
  t567 = concat(0x0, (((~(v18793) & ~(v18797)) == 1) ? 0x1 : 0x0))
  t568 = zext<?>(v18801)
  t569 = zext<?>(v18822)
  t570 = zext<?>(v18831)
  t571 = zext<?>(v18842)
  t572 = zext<?>(v18868)
  t573 = zext<?>(v18878)
  t574 = zext<?>(v18887)
  t575 = zext<?>(v18890)
  t576 = zext<?>(v18898)
  t577 = zext<?>(v18907)
  t578 = (v18908 << 0x18)
  t579 = (v18211 | v18918)
  t580 = zext<?>(v18936)
  t581 = zext<?>(v18951)
  t582 = zext<?>(v18966)
  t583 = concat(0x0, (((~(v19076) & ~(v19080)) == 1) ? 0x1 : 0x0))
  t584 = zext<?>(v19195)
  t585 = zext<?>(v19224)
  t586 = concat(0x0, ((v19247 == 1) ? 0x1 : 0x0))
  t587 = zext<?>(v19251)
  t588 = zext<?>(v19259)
  t589 = concat(0x0, (((~(v19383) & ~(v19387)) == 1) ? 0x1 : 0x0))
  t590 = zext<?>(v19401)
  t591 = zext<?>(v19426)
  t592 = zext<?>(v19451)
  t593 = zext<?>(v19454)
  t594 = zext<?>(v19465)
  t595 = zext<?>(v19474)
  t596 = zext<?>(v19485)
  t597 = concat(0x0, ((v19510 == 1) ? 0x1 : 0x0))
  t598 = zext<?>(v19514)
  t599 = zext<?>(v19522)
  t600 = concat(0x0, (((~(v19541) & ~(v19545)) == 1) ? 0x1 : 0x0))
  t601 = zext<?>(v19551)
  t602 = zext<?>(v19562)
  t603 = concat(0x0, ((v19589 == 1) ? 0x1 : 0x0))
  t604 = zext<?>(v19593)
  t605 = zext<?>(v19601)
  t606 = concat(0x0, (((~(v19618) & ~(v19622)) == 1) ? 0x1 : 0x0))
  t607 = zext<?>(v19628)
  t608 = zext<?>(v19637)
  t609 = concat(0x0, ((v19660 == 1) ? 0x1 : 0x0))
  t610 = zext<?>(v19783)
  t611 = zext<?>(v19791)
  t612 = zext<?>(v19815)
  t613 = zext<?>(v19920)
  t614 = zext<?>(v19929)
  t615 = (v18925 & v19938)
  t616 = (v19930 << 0x30)
  t617 = (v19940 | v19947)
  t618 = (v19961 * v19954)
  t619 = (v20013 ^ v10888)
  t620 = (v20022 + v20015)
  t621 = (v20034 & v20042)
  t622 = (v20024 >> 0x21)
  t623 = zext<?>(v20066)
  t624 = (v20067 << 0x21)
  t625 = (v20075 | v20044)
  t626 = (v20089 * v20082)
  t627 = (v20354 - v20346)
  t628 = (v20422 + v20414)
  t629 = (v20578 + v10437)
  t630 = (v21078 + v21400)
  t631 = extract<63:56>(v2059)
  t632 = extract<55:48>(v2059)
  t633 = extract<47:40>(v2059)
  t634 = extract<39:32>(v2059)
  t635 = extract<31:24>(v2059)
  t636 = extract<23:16>(v2059)
  t637 = extract<15:8>(v2059)
  t638 = extract<63:56>(v2050)
  t639 = extract<55:48>(v2050)
  t640 = extract<47:40>(v2050)
  t641 = extract<39:32>(v2050)
  t642 = extract<31:24>(v2050)
  t643 = extract<23:16>(v2050)
  t644 = extract<15:8>(v2050)
  t645 = extract<63:56>(v2056)
  t646 = extract<55:48>(v2056)
  t647 = extract<47:40>(v2056)
  t648 = extract<39:32>(v2056)
  t649 = extract<31:24>(v2056)
  t650 = extract<23:16>(v2056)
  t651 = extract<15:8>(v2056)
  t652 = extract<63:56>(v2048)
  t653 = extract<55:48>(v2048)
  t654 = extract<47:40>(v2048)
  t655 = extract<39:32>(v2048)
  t656 = extract<31:24>(v2048)
  t657 = extract<23:16>(v2048)
  t658 = extract<15:8>(v2048)
  t659 = extract<63:56>(v2049)
  t660 = extract<55:48>(v2049)
  t661 = extract<47:40>(v2049)
  t662 = extract<39:32>(v2049)
  t663 = extract<31:24>(v2049)
  t664 = extract<23:16>(v2049)
  t665 = extract<15:8>(v2049)
  t666 = extract<63:56>(v2055)
  t667 = extract<55:48>(v2055)
  t668 = extract<47:40>(v2055)
  t669 = extract<39:32>(v2055)
  t670 = extract<31:24>(v2055)
  t671 = extract<23:16>(v2055)
  t672 = extract<15:8>(v2055)
  t673 = extract<63:56>(v2054)
  t674 = extract<55:48>(v2054)
  t675 = extract<47:40>(v2054)
  t676 = extract<39:32>(v2054)
  t677 = extract<31:24>(v2054)
  t678 = extract<23:16>(v2054)
  t679 = extract<15:8>(v2054)
  t680 = extract<63:56>(v2051)
  t681 = extract<55:48>(v2051)
  t682 = extract<47:40>(v2051)
  t683 = extract<39:32>(v2051)
  t684 = extract<31:24>(v2051)
  t685 = extract<23:16>(v2051)
  t686 = extract<15:8>(v2051)
  t687 = extract<63:56>(v2247)
  t688 = extract<55:48>(v2247)
  t689 = extract<47:40>(v2247)
  t690 = extract<39:32>(v2247)
  t691 = extract<31:24>(v2247)
  t692 = extract<23:16>(v2247)
  t693 = extract<15:8>(v2247)
  t694 = extract<63:56>(v2058)
  t695 = extract<55:48>(v2058)
  t696 = extract<47:40>(v2058)
  t697 = extract<39:32>(v2058)
  t698 = extract<31:24>(v2058)
  t699 = extract<23:16>(v2058)
  t700 = extract<15:8>(v2058)
  t701 = extract<63:56>(v2053)
  t702 = extract<55:48>(v2053)
  t703 = extract<47:40>(v2053)
  t704 = extract<39:32>(v2053)
  t705 = extract<31:24>(v2053)
  t706 = extract<23:16>(v2053)
  t707 = extract<15:8>(v2053)
  t708 = extract<63:56>(v2057)
  t709 = extract<55:48>(v2057)
  t710 = extract<47:40>(v2057)
  t711 = extract<39:32>(v2057)
  t712 = extract<31:24>(v2057)
  t713 = extract<23:16>(v2057)
  t714 = extract<15:8>(v2057)
  t715 = extract<63:56>(v2805)
  t716 = extract<55:48>(v2805)
  t717 = extract<47:40>(v2805)
  t718 = extract<39:32>(v2805)
  t719 = extract<31:24>(v2805)
  t720 = extract<23:16>(v2805)
  t721 = extract<15:8>(v2805)
  t722 = extract<63:56>(v2818)
  t723 = extract<55:48>(v2818)
  t724 = extract<47:40>(v2818)
  t725 = extract<39:32>(v2818)
  t726 = extract<31:24>(v2818)
  t727 = extract<23:16>(v2818)
  t728 = extract<15:8>(v2818)
  t729 = extract<63:56>(v2844)
  t730 = extract<55:48>(v2844)
  t731 = extract<47:40>(v2844)
  t732 = extract<39:32>(v2844)
  t733 = extract<31:24>(v2844)
  t734 = extract<23:16>(v2844)
  t735 = extract<15:8>(v2844)
  t736 = extract<63:56>(v2933)
  t737 = extract<55:48>(v2933)
  t738 = extract<47:40>(v2933)
  t739 = extract<39:32>(v2933)
  t740 = extract<31:24>(v2933)
  t741 = extract<23:16>(v2933)
  t742 = extract<15:8>(v2933)
  t743 = extract<63:56>(v2990)
  t744 = extract<55:48>(v2990)
  t745 = extract<47:40>(v2990)
  t746 = extract<39:32>(v2990)
  t747 = extract<31:24>(v2990)
  t748 = extract<23:16>(v2990)
  t749 = extract<15:8>(v2990)
  t750 = extract<63:56>(v3003)
  t751 = extract<55:48>(v3003)
  t752 = extract<47:40>(v3003)
  t753 = extract<39:32>(v3003)
  t754 = extract<31:24>(v3003)
  t755 = extract<23:16>(v3003)
  t756 = extract<15:8>(v3003)
  t757 = extract<63:56>(v3018)
  t758 = extract<55:48>(v3018)
  t759 = extract<47:40>(v3018)
  t760 = extract<39:32>(v3018)
  t761 = extract<31:24>(v3018)
  t762 = extract<23:16>(v3018)
  t763 = extract<15:8>(v3018)
  t764 = extract<63:56>(v3044)
  t765 = extract<55:48>(v3044)
  t766 = extract<47:40>(v3044)
  t767 = extract<39:32>(v3044)
  t768 = extract<31:24>(v3044)
  t769 = extract<23:16>(v3044)
  t770 = extract<15:8>(v3044)
  t771 = extract<63:56>(v3057)
  t772 = extract<55:48>(v3057)
  t773 = extract<47:40>(v3057)
  t774 = extract<39:32>(v3057)
  t775 = extract<31:24>(v3057)
  t776 = extract<23:16>(v3057)
  t777 = extract<15:8>(v3057)
  t778 = extract<63:56>(v3780)
  t779 = extract<55:48>(v3780)
  t780 = extract<47:40>(v3780)
  t781 = extract<39:32>(v3780)
  t782 = extract<31:24>(v3780)
  t783 = extract<23:16>(v3780)
  t784 = extract<15:8>(v3780)
  t785 = extract<63:56>(v3809)
  t786 = extract<55:48>(v3809)
  t787 = extract<47:40>(v3809)
  t788 = extract<39:32>(v3809)
  t789 = extract<31:24>(v3809)
  t790 = extract<23:16>(v3809)
  t791 = extract<15:8>(v3809)
  t792 = (v3800 - v3780)
  t793 = (extract<31:0>(v3809) + zext<?>(v3829))
  t794 = extract<31:0>(v4600)
  t795 = (v4863 & 0xffffff)
  t796 = extract<31:0>((0x8 + v4600))
  t797 = (v4874 & 0xffffff)
  t798 = extract<31:0>(v4889)
  t799 = (v4896 & 0xffffff)
  t800 = (v4877 - v4866)
  t801 = extract<31:24>(v4866)
  t802 = extract<23:16>(v4866)
  t803 = extract<15:8>(v4866)
  t804 = extract<63:56>(v4889)
  t805 = extract<55:48>(v4889)
  t806 = extract<47:40>(v4889)
  t807 = extract<39:32>(v4889)
  t808 = extract<31:24>(v4889)
  t809 = extract<23:16>(v4889)
  t810 = extract<15:8>(v4889)
  t811 = (v4922 + zext<?>(v4909))
  t812 = (v4936 & 0xffffff)
  t813 = extract<63:56>(v4887)
  t814 = extract<55:48>(v4887)
  t815 = extract<47:40>(v4887)
  t816 = extract<39:32>(v4887)
  t817 = extract<31:24>(v4887)
  t818 = extract<23:16>(v4887)
  t819 = extract<15:8>(v4887)
  t820 = (v4974 - v4899)
  t821 = extract<31:24>(v4899)
  t822 = extract<23:16>(v4899)
  t823 = extract<15:8>(v4899)
  t824 = extract<31:0>(v4997)
  t825 = (extract<15:0>(v4997) + zext<?>(v5006))
  t826 = zext<?>(v5032)
  t827 = (extract<31:0>(v4982) + 0xc)
  t828 = (v5092 & 0xffffff)
  t829 = (v5101 - v4866)
  t830 = (v5119 + zext<?>(v5111))
  t831 = (v5122 & 0xffffff)
  t832 = (v5147 - v4899)
  t833 = extract<31:0>(v5022)
  t834 = extract<63:56>(v5022)
  t835 = extract<55:48>(v5022)
  t836 = extract<47:40>(v5022)
  t837 = extract<39:32>(v5022)
  t838 = extract<31:24>(v5022)
  t839 = extract<23:16>(v5022)
  t840 = extract<15:8>(v5022)
  t841 = (extract<15:0>(v5022) + zext<?>(v5157))
  t842 = zext<?>(v5194)
  t843 = extract<63:56>(v5212)
  t844 = extract<55:48>(v5212)
  t845 = extract<47:40>(v5212)
  t846 = extract<39:32>(v5212)
  t847 = extract<31:24>(v5212)
  t848 = extract<23:16>(v5212)
  t849 = extract<15:8>(v5212)
  t850 = extract<63:56>(v5273)
  t851 = extract<55:48>(v5273)
  t852 = extract<47:40>(v5273)
  t853 = extract<39:32>(v5273)
  t854 = extract<31:24>(v5273)
  t855 = extract<23:16>(v5273)
  t856 = extract<15:8>(v5273)
  t857 = extract<31:0>((0x10 + v5525))
  t858 = (v5527 & 0xffffff)
  t859 = (v5530 - 0x10)
  t860 = extract<31:0>((v5553 + v5555))
  t861 = (v5557 & 0xffffff)
  t862 = (0xda321e - v5576)
  t863 = extract<31:0>(v5555)
  t864 = (v5658 - 0xfdd667c2)
  t865 = extract<63:56>(v5662)
  t866 = extract<55:48>(v5662)
  t867 = extract<47:40>(v5662)
  t868 = extract<39:32>(v5662)
  t869 = extract<31:24>(v5661)
  t870 = extract<23:16>(v5661)
  t871 = extract<15:8>(v5661)
  t872 = extract<31:0>((v5662 + v5553))
  t873 = (v5681 & 0xffffff)
  t874 = (v5684 - 0x3ca5c)
  t875 = (extract<31:0>(v5707) & extract<31:0>(v5553))
  t876 = (v5709 | extract<31:0>(v5639))
  t877 = (v5717 + extract<31:0>(v5166))
  t878 = extract<63:56>(v5750)
  t879 = extract<55:48>(v5750)
  t880 = extract<47:40>(v5750)
  t881 = extract<39:32>(v5750)
  t882 = extract<31:24>(v5750)
  t883 = extract<23:16>(v5750)
  t884 = extract<15:8>(v5750)
  t885 = extract<31:0>(v5768)
  t886 = (v5770 >> 0x2)
  t887 = (v5773 & 0xfff)
  t888 = (v5791 >> 0xe)
  t889 = (v5794 & 0xfff)
  t890 = (v5802 * 0xe81)
  t891 = extract<31:24>(v5802)
  t892 = extract<23:16>(v5802)
  t893 = extract<15:8>(v5802)
  t894 = extract<7:0>(v5802)
  t895 = (v5810 << 0xc)
  t896 = extract<63:56>(v5827)
  t897 = extract<55:48>(v5827)
  t898 = extract<47:40>(v5827)
  t899 = extract<39:32>(v5827)
  t900 = extract<31:24>(v5826)
  t901 = extract<23:16>(v5826)
  t902 = extract<15:8>(v5826)
  t903 = (v5783 * 0x5db)
  t904 = (v5847 << 0xc)
  t905 = extract<63:56>(v5855)
  t906 = extract<55:48>(v5855)
  t907 = extract<47:40>(v5855)
  t908 = extract<39:32>(v5855)
  t909 = extract<31:24>(v5854)
  t910 = extract<23:16>(v5854)
  t911 = extract<15:8>(v5854)
  t912 = (v5783 * 0xe81)
  t913 = extract<63:56>(v5874)
  t914 = extract<55:48>(v5874)
  t915 = extract<47:40>(v5874)
  t916 = extract<39:32>(v5874)
  t917 = extract<31:24>(v5873)
  t918 = extract<23:16>(v5873)
  t919 = extract<15:8>(v5873)
  t920 = extract<31:24>(v5783)
  t921 = extract<23:16>(v5783)
  t922 = extract<15:8>(v5783)
  t923 = (v5826 + v5873)
  t924 = (v5896 + v5854)
  t925 = extract<63:56>(v5908)
  t926 = extract<55:48>(v5908)
  t927 = extract<47:40>(v5908)
  t928 = extract<39:32>(v5908)
  t929 = extract<31:24>(v5907)
  t930 = extract<23:16>(v5907)
  t931 = extract<15:8>(v5907)
  t932 = extract<63:56>(v5968)
  t933 = extract<55:48>(v5968)
  t934 = extract<47:40>(v5968)
  t935 = extract<39:32>(v5968)
  t936 = extract<31:24>(v5968)
  t937 = extract<23:16>(v5968)
  t938 = extract<15:8>(v5968)
  t939 = (v5896 & 0xffffff)
  t940 = (v5907 & 0xffffff)
  t941 = (v5907 & 0x7ffff)
  t942 = (v5907 & 0x3630a)
  t943 = (v6037 + v6037)
  t944 = extract<31:0>((0x7630a + v5950))
  t945 = (v6054 & 0x7ffff)
  t946 = -(v6045)
  t947 = extract<31:0>((v5950 + v6066))
  t948 = (v6099 + 0x7630a)
  t949 = (v5802 * 0x5db)
  t950 = (v5783 * 0xfb2)
  t951 = (v6132 + v6127)
  t952 = (extract<31:0>(v6150) & 0xff)
  t953 = extract<63:56>(v6160)
  t954 = extract<55:48>(v6160)
  t955 = extract<47:40>(v6160)
  t956 = extract<39:32>(v6160)
  t957 = extract<31:24>(v6159)
  t958 = extract<23:16>(v6159)
  t959 = extract<15:8>(v6159)
  t960 = (v6159 * 0xe81)
  t961 = (v6178 + v6137)
  t962 = (v5810 >> 0xc)
  t963 = (v5847 >> 0xc)
  t964 = (v6200 + v6192)
  t965 = (v6208 + v6183)
  t966 = extract<63:56>(v5996)
  t967 = extract<55:48>(v5996)
  t968 = extract<47:40>(v5996)
  t969 = extract<39:32>(v5996)
  t970 = extract<31:24>(v5995)
  t971 = extract<23:16>(v5995)
  t972 = extract<15:8>(v5995)
  t973 = (v5995 >> 0x13)
  t974 = (v5873 - v5985)
  t975 = (v5995 - v5985)
  t976 = ((extract<31:0>(v6262) + v6217) + zext<?>(v6266))
  t977 = extract<63:56>(v6273)
  t978 = extract<55:48>(v6273)
  t979 = extract<47:40>(v6273)
  t980 = extract<39:32>(v6273)
  t981 = extract<31:24>(v6272)
  t982 = extract<23:16>(v6272)
  t983 = extract<15:8>(v6272)
  t984 = (v6272 << 0x5)
  t985 = (v6294 | v6239)
  t986 = (v5995 >> 0x12)
  t987 = (v6272 << 0x6)
  t988 = (v6322 | v6312)
  t989 = (v6025 >> 0x12)
  t990 = extract<31:0>((v6365 + (v6372 * 0x2)))
  t991 = (v6374 & 0x76b)
  t992 = (v6102 & 0x7ffff)
  t993 = extract<63:56>(v6388)
  t994 = extract<55:48>(v6388)
  t995 = extract<47:40>(v6388)
  t996 = extract<39:32>(v6388)
  t997 = extract<31:24>(v6387)
  t998 = extract<23:16>(v6387)
  t999 = extract<15:8>(v6387)
  t1000 = (v6057 - v6387)
  t1001 = (v6057 - v6025)
  t1002 = (extract<31:0>(v6430) - extract<31:0>(v6414))
  t1003 = (v6438 << 0x13)
  t1004 = extract<63:56>(v6448)
  t1005 = extract<55:48>(v6448)
  t1006 = extract<47:40>(v6448)
  t1007 = extract<39:32>(v6448)
  t1008 = extract<31:24>(v6447)
  t1009 = extract<23:16>(v6447)
  t1010 = extract<15:8>(v6447)
  t1011 = extract<31:0>((0x14 + v6146))
  t1012 = (v6466 & 0xffffff)
  t1013 = (v6473 - v4866)
  t1014 = extract<31:0>(v6493)
  t1015 = (v6495 + zext<?>(v6485))
  t1016 = (v6498 & 0xffffff)
  t1017 = (v6523 - v4899)
  t1018 = extract<31:0>(v6539)
  t1019 = (extract<15:0>(v6539) + zext<?>(v6533))
  t1020 = zext<?>(v6552)
  t1021 = extract<63:56>(v6572)
  t1022 = extract<55:48>(v6572)
  t1023 = extract<47:40>(v6572)
  t1024 = extract<39:32>(v6572)
  t1025 = extract<31:24>(v6572)
  t1026 = extract<23:16>(v6572)
  t1027 = extract<15:8>(v6572)
  t1028 = extract<63:56>(v6682)
  t1029 = extract<55:48>(v6682)
  t1030 = extract<47:40>(v6682)
  t1031 = extract<39:32>(v6682)
  t1032 = extract<31:24>(v6682)
  t1033 = extract<23:16>(v6682)
  t1034 = extract<15:8>(v6682)
  t1035 = extract<31:0>((0x18 + v6469))
  t1036 = (v6885 & 0xffffff)
  t1037 = (v6890 - v4866)
  t1038 = (v6906 + zext<?>(v6900))
  t1039 = (v6909 & 0xffffff)
  t1040 = (v6934 - v4899)
  t1041 = (extract<15:0>(v6539) + zext<?>(v6944))
  t1042 = zext<?>(v6978)
  t1043 = extract<63:56>(v6998)
  t1044 = extract<55:48>(v6998)
  t1045 = extract<47:40>(v6998)
  t1046 = extract<39:32>(v6998)
  t1047 = extract<31:24>(v6998)
  t1048 = extract<23:16>(v6998)
  t1049 = extract<15:8>(v6998)
  t1050 = extract<63:56>(v7026)
  t1051 = extract<55:48>(v7026)
  t1052 = extract<47:40>(v7026)
  t1053 = extract<39:32>(v7026)
  t1054 = extract<31:24>(v7026)
  t1055 = extract<23:16>(v7026)
  t1056 = extract<15:8>(v7026)
  t1057 = extract<31:0>(v7041)
  t1058 = (v7043 >> 0x2)
  t1059 = (v7046 & 0xfff)
  t1060 = (v7064 >> 0xe)
  t1061 = (v7067 & 0xfff)
  t1062 = (v7075 * 0xe81)
  t1063 = extract<31:24>(v7075)
  t1064 = extract<23:16>(v7075)
  t1065 = extract<15:8>(v7075)
  t1066 = (v7083 << 0xc)
  t1067 = (v7056 * 0x5db)
  t1068 = extract<63:56>(v7106)
  t1069 = extract<55:48>(v7106)
  t1070 = extract<47:40>(v7106)
  t1071 = extract<39:32>(v7106)
  t1072 = extract<31:24>(v7105)
  t1073 = extract<23:16>(v7105)
  t1074 = extract<15:8>(v7105)
  t1075 = (v7105 << 0xc)
  t1076 = (v7056 * 0xe81)
  t1077 = extract<31:24>(v7129)
  t1078 = extract<23:16>(v7129)
  t1079 = extract<15:8>(v7129)
  t1080 = extract<31:24>(v7056)
  t1081 = extract<23:16>(v7056)
  t1082 = extract<15:8>(v7056)
  t1083 = (v7121 + v7129)
  t1084 = (v7148 + v7097)
  t1085 = extract<63:56>(v7160)
  t1086 = extract<55:48>(v7160)
  t1087 = extract<47:40>(v7160)
  t1088 = extract<39:32>(v7160)
  t1089 = extract<31:24>(v7159)
  t1090 = extract<23:16>(v7159)
  t1091 = extract<15:8>(v7159)
  t1092 = (v7148 & 0xffffff)
  t1093 = (v7159 & 0xffffff)
  t1094 = (v7159 & 0x7ffff)
  t1095 = (v7159 & 0x34d47)
  t1096 = (v7264 + v7264)
  t1097 = (0x74d47 + v7159)
  t1098 = (v7283 & 0x7ffff)
  t1099 = extract<31:24>(v7292)
  t1100 = extract<23:16>(v7292)
  t1101 = extract<15:8>(v7292)
  t1102 = -(v7272)
  t1103 = (v7056 * 0xfb2)
  t1104 = (v7075 * 0x5db)
  t1105 = (v7346 + v7341)
  t1106 = (v7222 >> 0x13)
  t1107 = (v7083 >> 0xc)
  t1108 = (extract<31:0>(v7382) & 0xff)
  t1109 = extract<63:56>(v7392)
  t1110 = extract<55:48>(v7392)
  t1111 = extract<47:40>(v7392)
  t1112 = extract<39:32>(v7392)
  t1113 = extract<31:24>(v7391)
  t1114 = extract<23:16>(v7391)
  t1115 = extract<15:8>(v7391)
  t1116 = (v7105 >> 0xc)
  t1117 = (v7391 * 0xe81)
  t1118 = (v7129 - v7212)
  t1119 = (v7420 + v7351)
  t1120 = (v7412 + v7372)
  t1121 = (v7451 + v7442)
  t1122 = extract<63:56>(v7362)
  t1123 = extract<55:48>(v7362)
  t1124 = extract<47:40>(v7362)
  t1125 = extract<39:32>(v7362)
  t1126 = extract<31:24>(v7222)
  t1127 = extract<23:16>(v7222)
  t1128 = extract<15:8>(v7222)
  t1129 = (v7222 - v7212)
  t1130 = ((v7460 + extract<31:0>(v7440)) + zext<?>(v7482))
  t1131 = extract<63:56>(v7489)
  t1132 = extract<55:48>(v7489)
  t1133 = extract<47:40>(v7489)
  t1134 = extract<39:32>(v7489)
  t1135 = extract<31:24>(v7488)
  t1136 = extract<23:16>(v7488)
  t1137 = extract<15:8>(v7488)
  t1138 = (v7488 << 0x5)
  t1139 = (v7510 | v7364)
  t1140 = (v7222 >> 0x12)
  t1141 = (v7488 << 0x6)
  t1142 = (v7538 | v7528)
  t1143 = (v7252 >> 0x12)
  t1144 = extract<31:0>((v7202 + v7308))
  t1145 = (v7612 + 0x74d47)
  t1146 = (v7615 & 0x7ffff)
  t1147 = extract<63:56>(v7627)
  t1148 = extract<55:48>(v7627)
  t1149 = extract<47:40>(v7627)
  t1150 = extract<39:32>(v7627)
  t1151 = extract<31:24>(v7626)
  t1152 = extract<23:16>(v7626)
  t1153 = extract<15:8>(v7626)
  t1154 = extract<31:0>((v7589 + (v7604 * 0x2)))
  t1155 = (v7645 & 0x13fd)
  t1156 = (v7292 - v7626)
  t1157 = (v7292 - 0x74d47)
  t1158 = (extract<31:0>(v7684) - extract<31:0>(v7666))
  t1159 = (v7692 << 0x13)
  t1160 = extract<63:56>(v7702)
  t1161 = extract<55:48>(v7702)
  t1162 = extract<47:40>(v7702)
  t1163 = extract<39:32>(v7702)
  t1164 = extract<31:24>(v7701)
  t1165 = extract<23:16>(v7701)
  t1166 = extract<15:8>(v7701)
  t1167 = extract<31:0>((0x1c + v7757))
  t1168 = (v7759 & 0xffffff)
  t1169 = (v7764 - 0x1c)
  t1170 = (extract<31:0>(v7789) + extract<31:0>(v7787))
  t1171 = (v7791 & 0xffffff)
  t1172 = (0xda321e - v7816)
  t1173 = (v6387 + v6447)
  t1174 = (v7845 + 0x1da80000)
  t1175 = (v5661 + extract<31:0>(v7787))
  t1176 = (v7865 & 0xffffff)
  t1177 = (v7874 - 0x3ca5c)
  t1178 = (extract<31:0>(v7899) & extract<31:0>(v7787))
  t1179 = (v7901 | extract<31:0>(v7839))
  t1180 = (v7909 + extract<31:0>(v5022))
  t1181 = extract<31:24>(v7854)
  t1182 = extract<23:16>(v7854)
  t1183 = extract<15:8>(v7854)
  t1184 = extract<31:0>((0x4ff00000 + (v9466 + v9464)))
  t1185 = extract<31:24>((0x4ff00000 + (v9466 + v9464)))
  t1186 = extract<23:16>((0x4ff00000 + (v9466 + v9464)))
  t1187 = extract<15:8>((0x4ff00000 + (v9466 + v9464)))
  t1188 = zext<?>(v9527)
  t1189 = extract<63:56>(v10014)
  t1190 = extract<55:48>(v10014)
  t1191 = extract<47:40>(v10014)
  t1192 = extract<39:32>(v10014)
  t1193 = extract<31:24>(v10014)
  t1194 = extract<23:16>(v10014)
  t1195 = extract<15:8>(v10014)
  t1196 = (v10354 - v10361)
  t1197 = extract<63:56>(v10437)
  t1198 = extract<55:48>(v10437)
  t1199 = extract<47:40>(v10437)
  t1200 = extract<39:32>(v10437)
  t1201 = extract<31:24>(v10437)
  t1202 = extract<23:16>(v10437)
  t1203 = extract<15:8>(v10437)
  t1204 = (v10638 - v10631)
  t1205 = (extract<31:0>(v10647) + zext<?>(v10656))
  t1206 = extract<63:56>(v10888)
  t1207 = extract<55:48>(v10888)
  t1208 = extract<47:40>(v10888)
  t1209 = extract<39:32>(v10888)
  t1210 = extract<31:24>(v10888)
  t1211 = extract<23:16>(v10888)
  t1212 = extract<15:8>(v10888)
  t1213 = (v10945 - v3780)
  t1214 = ((extract<31:0>(v10952) + extract<31:0>(v3809)) + zext<?>(v10961))
  t1215 = extract<63:56>(v11029)
  t1216 = extract<55:48>(v11029)
  t1217 = extract<47:40>(v11029)
  t1218 = extract<39:32>(v11029)
  t1219 = extract<31:24>(v11029)
  t1220 = extract<23:16>(v11029)
  t1221 = extract<15:8>(v11029)
  t1222 = extract<63:56>(v11167)
  t1223 = extract<55:48>(v11167)
  t1224 = extract<47:40>(v11167)
  t1225 = extract<39:32>(v11167)
  t1226 = extract<31:24>(v11167)
  t1227 = extract<23:16>(v11167)
  t1228 = extract<15:8>(v11167)
  t1229 = extract<63:56>(v11355)
  t1230 = extract<55:48>(v11355)
  t1231 = extract<47:40>(v11355)
  t1232 = extract<39:32>(v11355)
  t1233 = extract<31:24>(v11355)
  t1234 = extract<23:16>(v11355)
  t1235 = extract<15:8>(v11355)
  t1236 = extract<63:56>(v11813)
  t1237 = extract<55:48>(v11813)
  t1238 = extract<47:40>(v11813)
  t1239 = extract<39:32>(v11813)
  t1240 = extract<31:24>(v11813)
  t1241 = extract<23:16>(v11813)
  t1242 = extract<15:8>(v11813)
  t1243 = extract<63:56>(v11848)
  t1244 = extract<55:48>(v11848)
  t1245 = extract<47:40>(v11848)
  t1246 = extract<39:32>(v11848)
  t1247 = extract<31:24>(v11848)
  t1248 = extract<23:16>(v11848)
  t1249 = extract<15:8>(v11848)
  t1250 = (0xe81 * v7056)
  t1251 = extract<63:56>(v11981)
  t1252 = extract<55:48>(v11981)
  t1253 = extract<47:40>(v11981)
  t1254 = extract<39:32>(v11981)
  t1255 = extract<31:24>(v11980)
  t1256 = extract<23:16>(v11980)
  t1257 = extract<15:8>(v11980)
  t1258 = (0x5db * v7056)
  t1259 = (v12010 << 0xc)
  t1260 = extract<63:56>(v12018)
  t1261 = extract<55:48>(v12018)
  t1262 = extract<47:40>(v12018)
  t1263 = extract<39:32>(v12018)
  t1264 = extract<31:24>(v12017)
  t1265 = extract<23:16>(v12017)
  t1266 = extract<15:8>(v12017)
  t1267 = (0xe81 * v7075)
  t1268 = (v12038 << 0xc)
  t1269 = extract<63:56>(v12046)
  t1270 = extract<55:48>(v12046)
  t1271 = extract<47:40>(v12046)
  t1272 = extract<39:32>(v12046)
  t1273 = extract<31:24>(v12045)
  t1274 = extract<23:16>(v12045)
  t1275 = extract<15:8>(v12045)
  t1276 = extract<31:0>((v12025 + v11981))
  t1277 = (v12085 + v12045)
  t1278 = extract<31:0>((v12091 + v12099))
  t1279 = extract<63:56>(v12091)
  t1280 = extract<55:48>(v12091)
  t1281 = extract<47:40>(v12091)
  t1282 = extract<39:32>(v12091)
  t1283 = extract<31:24>(v12090)
  t1284 = extract<23:16>(v12090)
  t1285 = extract<15:8>(v12090)
  t1286 = (0x4ff74d47 & v12090)
  t1287 = (v12150 + v12150)
  t1288 = (v12114 - v12158)
  t1289 = extract<63:56>(v12193)
  t1290 = extract<55:48>(v12193)
  t1291 = extract<47:40>(v12193)
  t1292 = extract<39:32>(v12193)
  t1293 = extract<31:24>(v12193)
  t1294 = extract<23:16>(v12193)
  t1295 = extract<15:8>(v12193)
  t1296 = (v12085 & 0xffffff)
  t1297 = (v12090 & 0xffffff)
  t1298 = extract<31:24>(v12249)
  t1299 = extract<23:16>(v12249)
  t1300 = extract<15:8>(v12249)
  t1301 = (v12114 & 0xffffff)
  t1302 = (v12169 & 0xffffff)
  t1303 = (0xf74d47 - v12264)
  t1304 = (v12279 - v12264)
  t1305 = (v7056 * 0xffffffb2)
  t1306 = (v12513 + v12506)
  t1307 = (v12518 + v12529)
  t1308 = (v12010 >> 0xc)
  t1309 = (v12543 + v12534)
  t1310 = (v12038 >> 0xc)
  t1311 = (v12560 + v12551)
  t1312 = (v11980 - v12239)
  t1313 = (v12249 - v12239)
  t1314 = ((extract<31:0>(v12592) + v12568) + zext<?>(v12598))
  t1315 = (0x4f + extract<31:0>(v12454))
  t1316 = (v12249 >> 0x17)
  t1317 = extract<31:0>((v12634 + (v12605 * 0x2)))
  t1318 = (v12604 & 0xff)
  t1319 = extract<63:56>(v12649)
  t1320 = extract<55:48>(v12649)
  t1321 = extract<47:40>(v12649)
  t1322 = extract<39:32>(v12649)
  t1323 = extract<31:24>(v12648)
  t1324 = extract<23:16>(v12648)
  t1325 = extract<15:8>(v12648)
  t1326 = (v12641 & 0x1ff)
  t1327 = extract<31:24>(v12669)
  t1328 = extract<23:16>(v12669)
  t1329 = extract<15:8>(v12669)
  t1330 = extract<7:0>(v12669)
  t1331 = (0x9f & v12669)
  t1332 = (v12622 + v12648)
  t1333 = (v12692 - concat(v12478, v12479, v12480, v12481))
  t1334 = (v12703 - v12684)
  t1335 = (v12692 & 0xffffff)
  t1336 = (v12712 & 0xffffff)
  t1337 = (0x4f - v12739)
  t1338 = (v12648 - 0xfdd667c2)
  t1339 = (v12946 + extract<31:0>(v12454))
  t1340 = (v12955 & 0xffffff)
  t1341 = (v12964 - 0x3ca5c)
  t1342 = (extract<31:0>(v12989) & extract<31:0>(v12454))
  t1343 = (v12991 | extract<31:0>(v12940))
  t1344 = (v12747 - v12739)
  t1345 = (v12684 + extract<31:0>(v13024))
  t1346 = (v13026 + 0xfdd667c2)
  t1347 = (v13035 & 0xffffff)
  t1348 = (v13044 - 0xfc35a4)
  t1349 = (extract<31:0>(v13067) & extract<31:0>(v13024))
  t1350 = (v13069 | extract<31:0>(v13022))
  t1351 = (v12999 - v13077)
  t1352 = extract<63:56>(v13189)
  t1353 = extract<55:48>(v13189)
  t1354 = extract<47:40>(v13189)
  t1355 = extract<39:32>(v13189)
  t1356 = extract<31:24>(v13189)
  t1357 = extract<23:16>(v13189)
  t1358 = extract<15:8>(v13189)
  t1359 = (v5854 + v5826)
  t1360 = (v13379 + v7159)
  t1361 = (v13501 + v5873)
  t1362 = (v7159 & v5907)
  t1363 = (v13707 + v13707)
  t1364 = (v13510 - v13715)
  t1365 = (v13726 & 0x53bfe6)
  t1366 = (v13737 + v13737)
  t1367 = -(v13715)
  t1368 = extract<31:0>((v13679 + v13755))
  t1369 = (v13763 + 0xffd3bfe6)
  t1370 = (v13766 - v13745)
  t1371 = (v13510 & 0xffffff)
  t1372 = extract<31:24>(v13972)
  t1373 = extract<23:16>(v13972)
  t1374 = extract<15:8>(v13972)
  t1375 = extract<31:24>(v13987)
  t1376 = extract<23:16>(v13987)
  t1377 = extract<15:8>(v13987)
  t1378 = extract<63:56>(v14003)
  t1379 = extract<55:48>(v14003)
  t1380 = extract<47:40>(v14003)
  t1381 = extract<39:32>(v14003)
  t1382 = extract<31:24>(v14002)
  t1383 = extract<23:16>(v14002)
  t1384 = extract<15:8>(v14002)
  t1385 = (v13726 & 0xffffff)
  t1386 = extract<63:56>(v14022)
  t1387 = extract<55:48>(v14022)
  t1388 = extract<47:40>(v14022)
  t1389 = extract<39:32>(v14022)
  t1390 = extract<31:24>(v14021)
  t1391 = extract<23:16>(v14021)
  t1392 = extract<15:8>(v14021)
  t1393 = (v13766 & 0xffffff)
  t1394 = extract<31:24>(v14040)
  t1395 = extract<23:16>(v14040)
  t1396 = extract<15:8>(v14040)
  t1397 = extract<7:0>(v14040)
  t1398 = (v13777 & 0xffffff)
  t1399 = extract<63:56>(v14056)
  t1400 = extract<55:48>(v14056)
  t1401 = extract<47:40>(v14056)
  t1402 = extract<39:32>(v14056)
  t1403 = extract<31:24>(v14055)
  t1404 = extract<23:16>(v14055)
  t1405 = extract<15:8>(v14055)
  t1406 = (v7488 & 0xff)
  t1407 = extract<63:56>(v14617)
  t1408 = extract<55:48>(v14617)
  t1409 = extract<47:40>(v14617)
  t1410 = extract<39:32>(v14617)
  t1411 = extract<31:24>(v14616)
  t1412 = extract<23:16>(v14616)
  t1413 = extract<15:8>(v14616)
  t1414 = (v6272 & 0xff)
  t1415 = extract<63:56>(v14638)
  t1416 = extract<55:48>(v14638)
  t1417 = extract<47:40>(v14638)
  t1418 = extract<39:32>(v14638)
  t1419 = extract<31:24>(v14637)
  t1420 = extract<23:16>(v14637)
  t1421 = extract<15:8>(v14637)
  t1422 = (v14637 + v14616)
  t1423 = (v14002 - v13972)
  t1424 = extract<31:0>(v15319)
  t1425 = (v7222 >> 0x17)
  t1426 = extract<31:0>((v15355 + (v15362 * 0x2)))
  t1427 = (v15364 & 0x1ff)
  t1428 = (v14711 + extract<31:0>(v15319))
  t1429 = (v15588 & 0xffffff)
  t1430 = extract<31:24>(v15619)
  t1431 = extract<23:16>(v15619)
  t1432 = extract<15:8>(v15619)
  t1433 = (v14021 - v13972)
  t1434 = extract<31:0>(v15651)
  t1435 = (v5995 >> 0x17)
  t1436 = extract<31:0>((v15663 + (v15670 * 0x2)))
  t1437 = (v14002 >> 0x17)
  t1438 = extract<31:0>((v15678 + (v15770 * 0x2)))
  t1439 = (v15672 & 0x1ff)
  t1440 = (v15785 & v15778)
  t1441 = extract<31:24>(v15793)
  t1442 = extract<23:16>(v15793)
  t1443 = extract<15:8>(v15793)
  t1444 = (v15588 - extract<31:0>(v15651))
  t1445 = (v14616 & 0xffffff)
  t1446 = extract<31:24>(v15819)
  t1447 = extract<23:16>(v15819)
  t1448 = extract<15:8>(v15819)
  t1449 = extract<63:56>(v15835)
  t1450 = extract<55:48>(v15835)
  t1451 = extract<47:40>(v15835)
  t1452 = extract<39:32>(v15835)
  t1453 = extract<31:24>(v15834)
  t1454 = extract<23:16>(v15834)
  t1455 = extract<15:8>(v15834)
  t1456 = (v15808 - v15793)
  t1457 = (v15853 & 0xffffff)
  t1458 = extract<31:24>(v15864)
  t1459 = extract<23:16>(v15864)
  t1460 = extract<15:8>(v15864)
  t1461 = extract<7:0>(v15864)
  t1462 = (v14040 - v14021)
  t1463 = ((v15853 + 0xf0) + zext<?>(v15885))
  t1464 = (v14021 >> 0x17)
  t1465 = extract<31:0>((v15903 + (v15854 * 0x2)))
  t1466 = (v15910 & 0x1e1)
  t1467 = extract<31:24>(v15913)
  t1468 = extract<23:16>(v15913)
  t1469 = extract<15:8>(v15913)
  t1470 = extract<7:0>(v15913)
  t1471 = (v14055 - v14040)
  t1472 = (v15893 - extract<31:0>(v15947))
  t1473 = (v15962 - v15913)
  t1474 = extract<63:56>(v15989)
  t1475 = extract<55:48>(v15989)
  t1476 = extract<47:40>(v15989)
  t1477 = extract<39:32>(v15989)
  t1478 = extract<31:24>(v15989)
  t1479 = extract<23:16>(v15989)
  t1480 = extract<15:8>(v15989)
  t1481 = (v15893 & 0xffffff)
  t1482 = extract<31:24>(v16009)
  t1483 = extract<23:16>(v16009)
  t1484 = extract<15:8>(v16009)
  t1485 = extract<7:0>(v16009)
  t1486 = (v15971 & 0xffffff)
  t1487 = extract<31:24>(v16024)
  t1488 = extract<23:16>(v16024)
  t1489 = extract<15:8>(v16024)
  t1490 = extract<7:0>(v16024)
  t1491 = (v14616 - v15819)
  t1492 = extract<31:0>(v16992)
  t1493 = (v14637 + v17224)
  t1494 = (0x229983e - v17227)
  t1495 = (v17240 & 0xffffff)
  t1496 = (v17249 - 0x3ca5c)
  t1497 = (extract<31:0>(v17272) & v17224)
  t1498 = (v15834 - v15619)
  t1499 = (extract<31:0>(v17301) | v17274)
  t1500 = (v15864 - v15619)
  t1501 = (0x229983e - v17401)
  t1502 = (v17404 - v15793)
  t1503 = (v17413 & 0xffffff)
  t1504 = (v17422 - 0x3ca5c)
  t1505 = (extract<31:0>(v17447) & v17401)
  t1506 = (v17449 | extract<31:0>(v17399))
  t1507 = (v15913 + extract<31:0>(v17465))
  t1508 = (v17469 + 0xfdd667c2)
  t1509 = (v17478 & 0xffffff)
  t1510 = (v17487 - 0xfc35a4)
  t1511 = (extract<31:0>(v17510) & extract<31:0>(v17465))
  t1512 = (v16024 - v16009)
  t1513 = (extract<31:0>(v17537) | v17512)
  t1514 = (v17457 + v17539)
  t1515 = (v16009 - v15864)
  t1516 = (extract<31:0>(v17601) - v17555)
  t1517 = extract<63:56>(v17645)
  t1518 = extract<55:48>(v17645)
  t1519 = extract<47:40>(v17645)
  t1520 = extract<39:32>(v17645)
  t1521 = extract<31:24>(v17645)
  t1522 = extract<23:16>(v17645)
  t1523 = extract<15:8>(v17645)
  t1524 = (0xe81 * v5802)
  t1525 = (v17685 << 0xc)
  t1526 = (v11980 + v17692)
  t1527 = (v17702 + v12017)
  t1528 = (0x5db * v5783)
  t1529 = (v17726 << 0xc)
  t1530 = (v12045 + v17733)
  t1531 = (v17743 + v17711)
  t1532 = (0xe81 * v5783)
  t1533 = extract<31:0>((v17763 + v17787))
  t1534 = (v17752 + v17791)
  t1535 = extract<31:0>((v17693 + v17787))
  t1536 = (v17829 + v17733)
  t1537 = (v17733 + v17791)
  t1538 = (v17851 + v17692)
  t1539 = (0xf0d3bfe6 & v17842)
  t1540 = (v17940 + v17940)
  t1541 = (v17794 - v17948)
  t1542 = extract<31:24>(v17860)
  t1543 = extract<23:16>(v17860)
  t1544 = extract<15:8>(v17860)
  t1545 = (v17860 - v17948)
  t1546 = (v17973 & v12090)
  t1547 = (v17984 + v17984)
  t1548 = (v17957 - v17992)
  t1549 = (0x5db * v5802)
  t1550 = (v5783 * 0xffffffb2)
  t1551 = (0xe81 * v6159)
  t1552 = (v18028 + v18021)
  t1553 = (v18033 + v18014)
  t1554 = (v17726 >> 0xc)
  t1555 = (v18051 + v18042)
  t1556 = (v17685 >> 0xc)
  t1557 = (v18068 + v18059)
  t1558 = (v17829 & 0xffffff)
  t1559 = (v17842 & 0xffffff)
  t1560 = (v17957 & 0xffffff)
  t1561 = extract<31:24>(v18164)
  t1562 = extract<23:16>(v18164)
  t1563 = extract<15:8>(v18164)
  t1564 = extract<7:0>(v18164)
  t1565 = (v17860 & 0xffffff)
  t1566 = (v17973 & 0xffffff)
  t1567 = extract<63:56>(v18192)
  t1568 = extract<55:48>(v18192)
  t1569 = extract<47:40>(v18192)
  t1570 = extract<39:32>(v18192)
  t1571 = extract<31:24>(v18191)
  t1572 = extract<23:16>(v18191)
  t1573 = extract<15:8>(v18191)
  t1574 = (v18003 & 0xffffff)
  t1575 = (v17786 - v18123)
  t1576 = (v18156 - v18123)
  t1577 = ((extract<31:0>(v18362) + v18076) + zext<?>(v18366))
  t1578 = (0xff & v18372)
  t1579 = (v18156 - v18183)
  t1580 = (v12249 - v18164)
  t1581 = extract<31:0>(v18488)
  t1582 = (v18191 - v18183)
  t1583 = (v18156 >> 0x17)
  t1584 = extract<31:0>((v18517 + (v18373 * 0x2)))
  t1585 = (v18524 & 0x1ff)
  t1586 = (v12648 + v18383)
  t1587 = (v18548 + 0xf0)
  t1588 = (v18529 & 0x1e1)
  t1589 = (v18580 + extract<31:0>(v18676))
  t1590 = (v18678 + extract<31:0>(v18488))
  t1591 = (v18714 - extract<31:0>(v18723))
  t1592 = (v18736 - v18627)
  t1593 = extract<63:56>(v18628)
  t1594 = extract<55:48>(v18628)
  t1595 = extract<47:40>(v18628)
  t1596 = extract<39:32>(v18628)
  t1597 = extract<31:24>(v18627)
  t1598 = extract<23:16>(v18627)
  t1599 = extract<15:8>(v18627)
  t1600 = (v18745 & 0xffffff)
  t1601 = extract<31:24>(v18769)
  t1602 = extract<23:16>(v18769)
  t1603 = extract<15:8>(v18769)
  t1604 = (v18210 - v18164)
  t1605 = extract<31:0>(v18799)
  t1606 = (((~(v18793) & ~(v18797)) == 1) ? 0x1 : 0x0)
  t1607 = extract<63:56>(v18557)
  t1608 = extract<55:48>(v18557)
  t1609 = extract<47:40>(v18557)
  t1610 = extract<39:32>(v18557)
  t1611 = extract<31:24>(v18383)
  t1612 = extract<23:16>(v18383)
  t1613 = extract<15:8>(v18383)
  t1614 = (0xf0 + v18383)
  t1615 = (v18822 + extract<31:0>(v18676))
  t1616 = (v18191 >> 0x17)
  t1617 = extract<31:0>((v18723 + v18754))
  t1618 = extract<31:24>((v18723 + v18754))
  t1619 = extract<23:16>((v18723 + v18754))
  t1620 = extract<15:8>((v18723 + v18754))
  t1621 = (v18831 - v18868)
  t1622 = extract<31:0>((v18843 + (v18879 * 0x2)))
  t1623 = (v18887 & v12669)
  t1624 = (v18890 + v18801)
  t1625 = (v18745 - v18898)
  t1626 = (v18831 & 0xffffff)
  t1627 = extract<31:24>(v18936)
  t1628 = extract<23:16>(v18936)
  t1629 = extract<15:8>(v18936)
  t1630 = (v18878 & 0xffffff)
  t1631 = extract<31:24>(v18951)
  t1632 = extract<23:16>(v18951)
  t1633 = extract<15:8>(v18951)
  t1634 = (v18907 & 0xffffff)
  t1635 = extract<31:24>(v18966)
  t1636 = extract<23:16>(v18966)
  t1637 = extract<15:8>(v18966)
  t1638 = (v18383 - v18936)
  t1639 = (0x229992e + extract<31:0>(v19185))
  t1640 = (v19195 & 0xffffff)
  t1641 = (v19224 - 0x3ca5c)
  t1642 = (extract<31:0>(v19249) & extract<31:0>(v19185))
  t1643 = (v19251 | extract<31:0>(v19082))
  t1644 = (v12648 - v18769)
  t1645 = (v18383 + 0x229992e)
  t1646 = (v19401 + extract<31:0>(v19185))
  t1647 = (v19426 + v19451)
  t1648 = (v19454 - extract<31:0>(v19463))
  t1649 = (v19465 - v18627)
  t1650 = (v19474 & 0xffffff)
  t1651 = (v19485 - 0x3ca5c)
  t1652 = (extract<31:0>(v19512) & v19451)
  t1653 = (v19514 | extract<31:0>(v19389))
  t1654 = (v18951 - v18936)
  t1655 = (0xfdd667c2 + v18868)
  t1656 = (v19551 & 0xffffff)
  t1657 = (v19562 - 0xfc35a4)
  t1658 = (extract<31:0>(v19591) & extract<31:0>(v19463))
  t1659 = (v19593 | extract<31:0>(v19547))
  t1660 = (v18966 - v18769)
  t1661 = (0x229983e - v18898)
  t1662 = (v19628 & 0xffffff)
  t1663 = (v19637 - 0x3ca5c)
  t1664 = extract<63:56>(v19677)
  t1665 = extract<55:48>(v19677)
  t1666 = extract<47:40>(v19677)
  t1667 = extract<39:32>(v19677)
  t1668 = extract<31:24>(v19677)
  t1669 = extract<23:16>(v19677)
  t1670 = extract<15:8>(v19677)
  t1671 = extract<63:56>(v19690)
  t1672 = extract<55:48>(v19690)
  t1673 = extract<47:40>(v19690)
  t1674 = extract<39:32>(v19690)
  t1675 = extract<31:24>(v19690)
  t1676 = extract<23:16>(v19690)
  t1677 = extract<15:8>(v19690)
  t1678 = extract<63:56>(v19703)
  t1679 = extract<55:48>(v19703)
  t1680 = extract<47:40>(v19703)
  t1681 = extract<39:32>(v19703)
  t1682 = extract<31:24>(v19703)
  t1683 = extract<23:16>(v19703)
  t1684 = extract<15:8>(v19703)
  t1685 = extract<63:56>(v19742)
  t1686 = extract<55:48>(v19742)
  t1687 = extract<47:40>(v19742)
  t1688 = extract<39:32>(v19742)
  t1689 = extract<31:24>(v19742)
  t1690 = extract<23:16>(v19742)
  t1691 = extract<15:8>(v19742)
  t1692 = extract<63:56>(v19755)
  t1693 = extract<55:48>(v19755)
  t1694 = extract<47:40>(v19755)
  t1695 = extract<39:32>(v19755)
  t1696 = extract<31:24>(v19755)
  t1697 = extract<23:16>(v19755)
  t1698 = extract<15:8>(v19755)
  t1699 = extract<63:56>(v19768)
  t1700 = extract<55:48>(v19768)
  t1701 = extract<47:40>(v19768)
  t1702 = extract<39:32>(v19768)
  t1703 = extract<31:24>(v19768)
  t1704 = extract<23:16>(v19768)
  t1705 = extract<15:8>(v19768)
  t1706 = (extract<31:0>(v19781) & extract<31:0>(v18799))
  t1707 = (v19783 | extract<31:0>(v19624))
  t1708 = (v19601 + v19791)
  t1709 = (v19259 + v19522)
  t1710 = (v19920 - v19815)
  t1711 = (extract<31:0>(v20051) + zext<?>(v20060))
  t1712 = extract<63:56>(v20586)
  t1713 = extract<55:48>(v20586)
  t1714 = extract<47:40>(v20586)
  t1715 = extract<39:32>(v20586)
  t1716 = extract<31:24>(v20586)
  t1717 = extract<23:16>(v20586)
  t1718 = extract<15:8>(v20586)
  t1719 = extract<63:56>(v20758)
  t1720 = extract<55:48>(v20758)
  t1721 = extract<47:40>(v20758)
  t1722 = extract<39:32>(v20758)
  t1723 = extract<31:24>(v20758)
  t1724 = extract<23:16>(v20758)
  t1725 = extract<15:8>(v20758)
  t1726 = extract<63:56>(v20798)
  t1727 = extract<55:48>(v20798)
  t1728 = extract<47:40>(v20798)
  t1729 = extract<39:32>(v20798)
  t1730 = extract<31:24>(v20798)
  t1731 = extract<23:16>(v20798)
  t1732 = extract<15:8>(v20798)
  t1733 = extract<63:56>(v20811)
  t1734 = extract<55:48>(v20811)
  t1735 = extract<47:40>(v20811)
  t1736 = extract<39:32>(v20811)
  t1737 = extract<31:24>(v20811)
  t1738 = extract<23:16>(v20811)
  t1739 = extract<15:8>(v20811)
  t1740 = extract<63:56>(v20933)
  t1741 = extract<55:48>(v20933)
  t1742 = extract<47:40>(v20933)
  t1743 = extract<39:32>(v20933)
  t1744 = extract<31:24>(v20933)
  t1745 = extract<23:16>(v20933)
  t1746 = extract<15:8>(v20933)
  t1747 = extract<63:56>(v20959)
  t1748 = extract<55:48>(v20959)
  t1749 = extract<47:40>(v20959)
  t1750 = extract<39:32>(v20959)
  t1751 = extract<31:24>(v20959)
  t1752 = extract<23:16>(v20959)
  t1753 = extract<15:8>(v20959)
  t1754 = extract<63:56>(v20972)
  t1755 = extract<55:48>(v20972)
  t1756 = extract<47:40>(v20972)
  t1757 = extract<39:32>(v20972)
  t1758 = extract<31:24>(v20972)
  t1759 = extract<23:16>(v20972)
  t1760 = extract<15:8>(v20972)
  t1761 = extract<63:56>(v20998)
  t1762 = extract<55:48>(v20998)
  t1763 = extract<47:40>(v20998)
  t1764 = extract<39:32>(v20998)
  t1765 = extract<31:24>(v20998)
  t1766 = extract<23:16>(v20998)
  t1767 = extract<15:8>(v20998)
  t1768 = extract<63:56>(v21011)
  t1769 = extract<55:48>(v21011)
  t1770 = extract<47:40>(v21011)
  t1771 = extract<39:32>(v21011)
  t1772 = extract<31:24>(v21011)
  t1773 = extract<23:16>(v21011)
  t1774 = extract<15:8>(v21011)
  t1775 = extract<63:56>(v21438)
  t1776 = extract<55:48>(v21438)
  t1777 = extract<47:40>(v21438)
  t1778 = extract<39:32>(v21438)
  t1779 = extract<31:24>(v21438)
  t1780 = extract<23:16>(v21438)
  t1781 = extract<15:8>(v21438)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1801e9238: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x180f8617d: mov rbp, rsp
    rbp = v2770;

    // 0x180f86187: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x180f86192: mov rax, qword ptr [r12 + 8]
    rax = v2059;

    // 0x180f8619e: mov rax, qword ptr [r12 + 0x38]
    rax = v2050;

    // 0x180f861aa: mov rax, qword ptr [r12 + 0x50]
    rax = v2234;

    // 0x180f861b6: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x180f861c5: mov r9, qword ptr [r12 + 0x198]
    r9 = v2731;

    // 0x180f86209: mov rcx, rdx
    rcx = v2901;

    // 0x180f8620c: mov rdi, rdx
    rdi = v2901;

    // 0x180f8620f: sub rcx, rsi
    rcx = t1;

    // 0x180f86212: sub rcx, rax
    rcx = t2;

    // 0x180f8621f: add rdx, rcx
    rdx = t3;

    // 0x180f86222: mov rcx, qword ptr [r12 + 0x80]
    rcx = v2049;

    // 0x180f86235: add rax, rsi
    rax = t4;

    // 0x180f86238: add rax, rdx
    rax = v2950;

    // 0x180f86251: mov rcx, qword ptr [r12 + 0xa0]
    rcx = v2055;

    // 0x180f86260: mov rcx, qword ptr [r12 + 0xb8]
    rcx = v2054;

    // 0x180f8626c: mov r11, qword ptr [r12 + 0xc0]
    r11 = v2398;

    // 0x180f86274: mov rcx, qword ptr [r12 + 0xc8]
    rcx = v2051;

    // 0x180f8628f: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2058;

    // 0x180f8629b: mov rcx, qword ptr [r12 + 0x138]
    rcx = v2053;

    // 0x180f862aa: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2411;

    // 0x180f862e7: mov r12, rdi
    r12 = v2905;

    // 0x180f862ed: mov rax, r12
    rax = v3122;

    // 0x180f86312: add rsi, rcx
    rsi = v3165;

    // 0x180f86315: mov rax, rdi
    rax = v2905;

    // 0x180f86318: sub rax, r15
    rax = v3192;

    // 0x180f8634e: mov rcx, r15
    rcx = v3098;

    // 0x180f86361: mov rdi, r8
    rdi = v3206;

    // 0x180f86364: sub rdi, r15
    rdi = v3267;

    // 0x180f86367: mov r9, r8
    r9 = v3206;

    // 0x180f8636e: mov r8, r15
    r8 = v3098;

    // 0x180f86392: or r9, rdi
    r9 = v3306;

    // 0x180f8639f: mov r8, r9
    r8 = v3360;

    // 0x180f863a2: xor r8, r14
    r8 = v3367;

    // 0x180f863a9: mov rcx, r8
    rcx = v3378;

    // 0x180f863b0: mov rbx, r8
    rbx = v3378;

    // 0x180f863c4: mov r10, r9
    r10 = v3360;

    // 0x180f863c7: xor r10, rdi
    r10 = v3407;

    // 0x180f863ce: mov rcx, r10
    rcx = v3418;

    // 0x180f863d5: mov r11, r10
    r11 = v3418;

    // 0x180f86407: mov r11, r9
    r11 = v3360;

    // 0x180f86411: xor r9, rdi
    r9 = v3485;

    // 0x180f86418: mov rcx, r9
    rcx = v3507;

    // 0x180f8641f: mov r10, r9
    r10 = v3507;

    // 0x180f86446: or rcx, r8
    rcx = v3478;

    // 0x180f8645e: mov r9, r11
    r9 = v3487;

    // 0x180f86461: xor r9, r8
    r9 = v3601;

    // 0x180f86468: mov rcx, r9
    rcx = v3612;

    // 0x180f8646f: mov r10, r9
    r10 = v3612;

    // 0x180f86476: shr r10, cl
    r10 = v3627;

    // 0x180f864b0: mov r15, r13
    r15 = v3230;

    // 0x180f864b7: imul rcx, rsi
    rcx = v3705;

    // 0x180f864bb: mov r9, rsi
    r9 = v3696;

    // 0x180f864be: mov r14, r12
    r14 = v3122;

    // 0x180f864cf: mov r12, qword ptr [rbp - 0x28]
    r12 = v2899;

    // 0x180f864e4: mov rbx, qword ptr [rbp - 0x10]
    rbx = v2857;

    // 0x180f864fd: mov r13, qword ptr [rbp - 0x158]
    r13 = v3057;

    // 0x180f86504: mov r10, r13
    r10 = v3776;

    // 0x180f86507: and r10, r8
    r10 = t5;

    // 0x180f86511: lea rdi, [r13 + 8]
    rdi = t6;

    // 0x180f86515: and rdi, r8
    rdi = t7;

    // 0x180f86518: mov r8, r13
    r8 = v3776;

    // 0x180f8651b: shr r8, 0x21
    r8 = t8;

    // 0x180f86529: adc r8d, 0
    r8 = t9;

    // 0x180f8652d: mov r13, qword ptr [rbp - 0x160]
    r13 = v3016;

    // 0x180f86537: add rdx, rdi
    rdx = t10;

    // 0x180f8653a: shl r8, 0x21
    r8 = t11;

    // 0x180f8653e: add rdx, r8
    rdx = t12;

    // 0x180f86541: sub rdx, rcx
    rdx = t13;

    // 0x180f8654a: sub rdx, rsi
    rdx = v3877;

    // 0x180f8654d: add rax, rsi
    rax = v3893;

    // 0x180f86550: mov r11, qword ptr [rbp - 0x58]
    r11 = v3761;

    // 0x180f86558: add rax, rdx
    rax = v3909;

    // 0x180f8658e: imul rdx, r9
    rdx = v3954;

    // 0x180f865a9: add rax, rcx
    rax = v4006;

    // 0x180f865b9: add rdx, rdx
    rdx = v4028;

    // 0x180f865c6: lea rcx, [r10 + rsi]
    rcx = v4043;

    // 0x180f865ca: mov rdi, rcx
    rdi = v4045;

    // 0x180f865cd: sub rcx, rdx
    rcx = v4045;

    // 0x180f865d7: mov r8, r10
    r8 = v3933;

    // 0x180f865f1: mov r8, r10
    r8 = v3933;

    // 0x180f865ff: mov r14, r10
    r14 = v4106;

    // 0x180f86615: mov r10, r8
    r10 = v4099;

    // 0x180f86659: mov rcx, rsi
    rcx = v4233;

    // 0x180f86679: imul rdx, r8
    rdx = v4247;

    // 0x180f8669e: mov rcx, rsi
    rcx = v4233;

    // 0x180f866b1: imul rdx, r8
    rdx = v4314;

    // 0x180f866d9: mov rcx, rsi
    rcx = v4233;

    // 0x180f866ec: imul rdx, r8
    rdx = v4370;

    // 0x180f86714: mov rcx, rsi
    rcx = v4233;

    // 0x180f86727: imul rdx, r8
    rdx = v4426;

    // 0x180f8674f: mov rcx, rsi
    rcx = v4233;

    // 0x180f86762: imul rdx, r8
    rdx = v4482;

    // 0x180f8678a: mov rcx, rsi
    rcx = v4233;

    // 0x180f8679d: imul rdx, r8
    rdx = v4538;

    // 0x180f867d3: imul rdx, r9
    rdx = v4592;

    // 0x180f867e1: imul r9, qword ptr [rbp - 0x40]
    r9 = t14;

    // 0x180f867e6: lea rsi, [rcx + r9]
    rsi = t15;

    // 0x180f867ea: sub rsi, r13
    rsi = t16;

    // 0x180f867ed: sub rsi, rdx
    rsi = t17;

    // 0x180f86800: mov r15, qword ptr [rbp - 0x28]
    r15 = v2899;

    // 0x180f86808: sub rcx, rsi
    rcx = v4630;

    // 0x180f8680b: add rax, rsi
    rax = v4646;

    // 0x180f86812: add rax, rcx
    rax = v4668;

    // 0x180f8681f: mov rsi, qword ptr [rbp - 0x1c8]
    rsi = v3933;

    // 0x180f86826: mov rdx, rsi
    rdx = v4690;

    // 0x180f8682c: add rdx, rdx
    rdx = v4694;

    // 0x180f8682f: add rcx, rsi
    rcx = v4688;

    // 0x180f86832: mov rsi, rcx
    rsi = v4709;

    // 0x180f86835: sub rcx, rdx
    rcx = v4709;

    // 0x180f8688f: add rsi, rdx
    rsi = v4815;

    // 0x180f86898: mov r10d, r9d
    r10 = t18;

    // 0x180f8689b: and r10d, r13d
    r10 = t19;

    // 0x180f8689e: lea ecx, [r9 + 8]
    rcx = t20;

    // 0x180f868a2: and ecx, r13d
    rcx = t21;

    // 0x180f868a5: mov r15, r9
    r15 = v4600;

    // 0x180f868a8: mov r11, r9
    r11 = v4600;

    // 0x180f868ab: shr r15, 0x18
    r15 = t22;

    // 0x180f868af: mov r9d, r15d
    r9 = t23;

    // 0x180f868b2: and r9d, r13d
    r9 = t24;

    // 0x180f868bf: mov edx, r15d
    rdx = t25;

    // 0x180f868c6: adc edx, 0
    rdx = t26;

    // 0x180f868d7: mov eax, edx
    rax = t26;

    // 0x180f868d9: shl rdx, 0x18
    rdx = t27;

    // 0x180f868dd: or rcx, rdx
    rcx = t28;

    // 0x180f868e0: and eax, r13d
    rax = t29;

    // 0x180f868e3: mov rsi, r11
    rsi = v4887;

    // 0x180f868ea: mov rdx, r11
    rdx = v4887;

    // 0x180f868ed: shr rdx, 0x30
    rdx = t30;

    // 0x180f868f8: mov eax, edx
    rax = t31;

    // 0x180f868fa: mov r14, rdx
    r14 = v4997;

    // 0x180f868fd: adc ax, 0
    rax = t32;

    // 0x180f86901: movzx eax, ax
    rax = t33;

    // 0x180f86904: shl rax, 0x30
    rax = t34;

    // 0x180f86912: and rcx, r11
    rcx = t35;

    // 0x180f86915: or rcx, rax
    rcx = t36;

    // 0x180f8691f: mov rax, r12
    rax = v5059;

    // 0x180f86922: sub rax, rcx
    rax = t37;

    // 0x180f86925: imul rax, r8
    rax = v5063;

    // 0x180f86937: add esi, 0xc
    rsi = t38;

    // 0x180f8693a: and esi, r13d
    rsi = t39;

    // 0x180f86940: mov rbx, rsi
    rbx = v5102;

    // 0x180f86943: mov esi, r15d
    rsi = t40;

    // 0x180f86946: adc esi, 0
    rsi = t41;

    // 0x180f86949: mov edi, esi
    rdi = t41;

    // 0x180f8694b: shl rsi, 0x18
    rsi = t42;

    // 0x180f8694f: or rbx, rsi
    rbx = t43;

    // 0x180f86952: and edi, r13d
    rdi = t44;

    // 0x180f86958: mov esi, r14d
    rsi = t45;

    // 0x180f8695b: mov r10, r14
    r10 = v5022;

    // 0x180f86965: adc si, 0
    rsi = t46;

    // 0x180f8696c: movzx eax, si
    rax = t47;

    // 0x180f8696f: shl rax, 0x30
    rax = t48;

    // 0x180f86973: and rbx, r11
    rbx = t49;

    // 0x180f86976: or rbx, rax
    rbx = t50;

    // 0x180f86980: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4336;

    // 0x180f86989: mov r11, qword ptr [rbp - 0x50]
    r11 = v4280;

    // 0x180f86994: mov rdx, rcx
    rdx = v5230;

    // 0x180f8699d: sub r12, rbx
    r12 = t51;

    // 0x180f869a0: imul r12, r8
    r12 = v5265;

    // 0x180f869a8: mov r12, r8
    r12 = v4264;

    // 0x180f869bb: mov r8, r11
    r8 = v5234;

    // 0x180f86a34: mov rbx, qword ptr [rbp - 0x20]
    rbx = v4887;

    // 0x180f86a38: lea r9d, [rbx + 0x10]
    r9 = t52;

    // 0x180f86a3c: and r9d, r13d
    r9 = t53;

    // 0x180f86a45: setb al
    rax = t54;

    // 0x180f86a48: mov r11, qword ptr [rbp - 0x18]
    r11 = v4889;

    // 0x180f86a4c: lea ecx, [rax + r11]
    rcx = t55;

    // 0x180f86a50: mov esi, ecx
    rsi = t55;

    // 0x180f86a52: shl rcx, 0x18
    rcx = t56;

    // 0x180f86a56: or r9, rcx
    r9 = t57;

    // 0x180f86a59: and esi, r13d
    rsi = t58;

    // 0x180f86a5c: mov rdi, qword ptr [rbp - 0x10]
    rdi = v2857;

    // 0x180f86a85: seta cl
    rcx = t59;

    // 0x180f86a92: mov edx, r11d
    rdx = t60;

    // 0x180f86a95: sub edx, edi
    rdx = t61;

    // 0x180f86a9e: lea esi, [rdx + rax]
    rsi = t62;

    // 0x180f86aa1: and esi, r13d
    rsi = t63;

    // 0x180f86aa9: sete dil
    rdi = t64;

    // 0x180f86aad: and edi, eax
    rdi = t65;

    // 0x180f86aaf: or edi, ecx
    rdi = t66;

    // 0x180f86ab1: add edi, r10d
    rdi = t67;

    // 0x180f86ab4: shl rdi, 0x30
    rdi = t68;

    // 0x180f86ac2: and r9, rax
    r9 = t69;

    // 0x180f86ac5: or r9, rdi
    r9 = t70;

    // 0x180f86acf: mov rsi, rbx
    rsi = v5525;

    // 0x180f86ad2: mov r8d, esi
    r8 = t71;

    // 0x180f86ad5: shr r8d, 2
    r8 = t72;

    // 0x180f86ade: and r8d, edx
    r8 = t73;

    // 0x180f86ae1: mov eax, esi
    rax = t74;

    // 0x180f86ae3: shr eax, 0xe
    rax = t75;

    // 0x180f86ae6: and eax, edx
    rax = t76;

    // 0x180f86ae8: imul r11d, eax, 0xe81
    r11 = t77;

    // 0x180f86aef: mov r14d, eax
    r14 = t76;

    // 0x180f86af8: mov eax, r11d
    rax = t77;

    // 0x180f86afb: shl eax, 0xc
    rax = t78;

    // 0x180f86afe: mov rdx, rax
    rdx = v5827;

    // 0x180f86b08: imul esi, r8d, 0x5db
    rsi = t79;

    // 0x180f86b0f: mov edi, esi
    rdi = t79;

    // 0x180f86b11: shl edi, 0xc
    rdi = t80;

    // 0x180f86b1b: imul eax, r8d, 0xe81
    rax = t81;

    // 0x180f86b30: add edx, eax
    rdx = t82;

    // 0x180f86b32: mov ecx, edx
    rcx = t82;

    // 0x180f86b34: add edx, edi
    rdx = t83;

    // 0x180f86b3d: mov r10, qword ptr [rbp - 0xe0]
    r10 = v4392;

    // 0x180f86b4b: lea ebx, [r10 + rdx]
    rbx = t83;

    // 0x180f86b4f: mov edi, ebx
    rdi = t83;

    // 0x180f86b51: sub ebx, eax
    rbx = t83;

    // 0x180f86b5a: sub rax, r9
    rax = t84;

    // 0x180f86b5d: imul rax, r12
    rax = v5960;

    // 0x180f86b6e: and ecx, r9d
    rcx = t85;

    // 0x180f86b71: mov eax, edx
    rax = t83;

    // 0x180f86b73: and eax, r9d
    rax = t86;

    // 0x180f86b76: mov r15d, edx
    r15 = t83;

    // 0x180f86b7f: and r15d, r9d
    r15 = t87;

    // 0x180f86b82: and edi, r9d
    rdi = t88;

    // 0x180f86b85: mov edx, ebx
    rdx = t83;

    // 0x180f86b87: and edx, r9d
    rdx = t89;

    // 0x180f86b90: mov r12d, ebx
    r12 = t83;

    // 0x180f86b93: and r12d, 0x3630a
    r12 = t90;

    // 0x180f86b9a: add r12d, r12d
    r12 = t91;

    // 0x180f86b9d: lea r9d, [rbx + 0x7630a]
    r9 = t92;

    // 0x180f86ba4: and r9d, r13d
    r9 = t93;

    // 0x180f86ba7: neg r12d
    r12 = t94;

    // 0x180f86bb9: lea r15d, [rbx + r12]
    r15 = t95;

    // 0x180f86bbd: add r15d, 0x7630a
    r15 = t96;

    // 0x180f86bcb: imul edi, r14d, 0x5db
    rdi = t97;

    // 0x180f86bd2: imul ebx, r8d, 0xfb2
    rbx = t98;

    // 0x180f86bd9: add ebx, edi
    rbx = t99;

    // 0x180f86bdb: mov r14, qword ptr [rbp - 0x20]
    r14 = v4887;

    // 0x180f86bdf: mov rdi, r14
    rdi = v6146;

    // 0x180f86be2: shr rdi, 0x1a
    rdi = t100;

    // 0x180f86bec: and edi, r8d
    rdi = t101;

    // 0x180f86bf6: imul edi, edi, 0xe81
    rdi = t102;

    // 0x180f86bfc: add edi, ebx
    rdi = t103;

    // 0x180f86bfe: shr r11d, 0xc
    r11 = t104;

    // 0x180f86c02: shr esi, 0xc
    rsi = t105;

    // 0x180f86c05: add esi, r11d
    rsi = t106;

    // 0x180f86c08: add esi, edi
    rsi = t107;

    // 0x180f86c11: mov edi, eax
    rdi = t86;

    // 0x180f86c13: shr edi, 0x13
    rdi = t108;

    // 0x180f86c1f: seta r8b
    r8 = t109;

    // 0x180f86c25: adc r8d, esi
    r8 = t110;

    // 0x180f86c28: mov ecx, r8d
    rcx = t110;

    // 0x180f86c32: shl ecx, 5
    rcx = t111;

    // 0x180f86c35: or ecx, edi
    rcx = t112;

    // 0x180f86c37: mov esi, eax
    rsi = t86;

    // 0x180f86c39: shr esi, 0x12
    rsi = t113;

    // 0x180f86c3c: mov edi, r8d
    rdi = t110;

    // 0x180f86c3f: shl edi, 6
    rdi = t114;

    // 0x180f86c42: or edi, esi
    rdi = t115;

    // 0x180f86c4f: mov esi, edx
    rsi = t89;

    // 0x180f86c51: shr esi, 0x12
    rsi = t116;

    // 0x180f86c54: lea edi, [rcx + r13]
    rdi = t112;

    // 0x180f86c58: lea esi, [rsi + rdi*2]
    rsi = t117;

    // 0x180f86c5b: and esi, 0x76b
    rsi = t118;

    // 0x180f86c66: and r15d, eax
    r15 = t119;

    // 0x180f86c73: adc si, 0
    rsi = t120;

    // 0x180f86c7a: adc r13w, cx
    r13 = t121;

    // 0x180f86c7e: sub r13d, esi
    r13 = t122;

    // 0x180f86c81: shl r13d, 0x13
    r13 = t123;

    // 0x180f86c8c: lea eax, [r14 + 0x14]
    rax = t124;

    // 0x180f86c90: mov r15, r14
    r15 = v6146;

    // 0x180f86c98: and eax, esi
    rax = t125;

    // 0x180f86c9a: mov r14d, dword ptr [rbp - 0x1b0]
    r14 = t19;

    // 0x180f86ca4: mov rdx, rax
    rdx = v6474;

    // 0x180f86ca7: mov r13, qword ptr [rbp - 0x18]
    r13 = v4889;

    // 0x180f86cab: mov eax, r13d
    rax = t126;

    // 0x180f86cae: adc eax, 0
    rax = t127;

    // 0x180f86cb1: mov ecx, eax
    rcx = t127;

    // 0x180f86cb3: shl rax, 0x18
    rax = t128;

    // 0x180f86cb7: or rdx, rax
    rdx = t129;

    // 0x180f86cba: and ecx, esi
    rcx = t130;

    // 0x180f86cbf: mov r12, qword ptr [rbp - 0x1c0]
    r12 = v5022;

    // 0x180f86cc6: mov eax, r12d
    rax = t131;

    // 0x180f86cc9: adc ax, 0
    rax = t132;

    // 0x180f86ccd: movzx eax, ax
    rax = t133;

    // 0x180f86cd0: shl rax, 0x30
    rax = t134;

    // 0x180f86cde: and rdx, rcx
    rdx = t135;

    // 0x180f86ce1: or rdx, rax
    rdx = t136;

    // 0x180f86ce4: mov r9, rdx
    r9 = v6572;

    // 0x180f86cee: mov rax, qword ptr [rbp - 0xc0]
    rax = v4504;

    // 0x180f86cf7: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v4448;

    // 0x180f86d03: mov r8, rdx
    r8 = v6596;

    // 0x180f86d06: mov rdx, rax
    rdx = v6592;

    // 0x180f86d2c: sub rdi, r9
    rdi = t137;

    // 0x180f86d2f: mov r8, qword ptr [rbp - 0x1a8]
    r8 = v4264;

    // 0x180f86d36: imul rdi, r8
    rdi = v6672;

    // 0x180f86db4: lea edx, [r15 + 0x18]
    rdx = t138;

    // 0x180f86dbd: and edx, esi
    rdx = t139;

    // 0x180f86dc2: mov eax, r13d
    rax = t140;

    // 0x180f86dc5: adc eax, 0
    rax = t141;

    // 0x180f86dc8: mov ecx, eax
    rcx = t141;

    // 0x180f86dca: shl rax, 0x18
    rax = t142;

    // 0x180f86dce: or rdx, rax
    rdx = t143;

    // 0x180f86dd1: and ecx, esi
    rcx = t144;

    // 0x180f86dd6: mov rax, qword ptr [rbp - 0x78]
    rax = v5446;

    // 0x180f86dda: mov rcx, qword ptr [rbp - 0x110]
    rcx = v5507;

    // 0x180f86de8: mov ecx, r12d
    rcx = t145;

    // 0x180f86deb: adc cx, 0
    rcx = t146;

    // 0x180f86def: mov rdi, qword ptr [rbp - 0x88]
    rdi = v5212;

    // 0x180f86df6: mov r9, qword ptr [rbp - 0x80]
    r9 = v5273;

    // 0x180f86dfe: movzx eax, cx
    rax = t147;

    // 0x180f86e01: shl rax, 0x30
    rax = t148;

    // 0x180f86e0f: and rdx, rcx
    rdx = t149;

    // 0x180f86e12: or rdx, rax
    rdx = t150;

    // 0x180f86e23: sub rsi, rdx
    rsi = t151;

    // 0x180f86e26: imul rsi, r8
    rsi = v7018;

    // 0x180f86e31: mov rdx, qword ptr [rbp - 0x48]
    rdx = v3018;

    // 0x180f86e35: mov r12d, edx
    r12 = t152;

    // 0x180f86e38: shr r12d, 2
    r12 = t153;

    // 0x180f86e41: and r12d, eax
    r12 = t154;

    // 0x180f86e44: mov ebx, edx
    rbx = t155;

    // 0x180f86e46: shr ebx, 0xe
    rbx = t156;

    // 0x180f86e49: and ebx, eax
    rbx = t157;

    // 0x180f86e4b: imul r14d, ebx, 0xe81
    r14 = t158;

    // 0x180f86e55: mov eax, r14d
    rax = t158;

    // 0x180f86e58: shl eax, 0xc
    rax = t159;

    // 0x180f86e5b: imul edx, r12d, 0x5db
    rdx = t160;

    // 0x180f86e66: shl edx, 0xc
    rdx = t161;

    // 0x180f86e69: imul esi, r12d, 0xe81
    rsi = t162;

    // 0x180f86e7a: add edx, esi
    rdx = t163;

    // 0x180f86e7c: mov r11d, edx
    r11 = t163;

    // 0x180f86e7f: add edx, eax
    rdx = t164;

    // 0x180f86e88: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4560;

    // 0x180f86e92: lea r8d, [rcx + rdx]
    r8 = t164;

    // 0x180f86e96: mov r15d, r8d
    r15 = t164;

    // 0x180f86e99: sub r8d, eax
    r8 = t164;

    // 0x180f86ea1: and r11d, edi
    r11 = t165;

    // 0x180f86ea4: mov r13d, edx
    r13 = t164;

    // 0x180f86ea7: and r13d, edi
    r13 = t166;

    // 0x180f86eaa: mov eax, edx
    rax = t164;

    // 0x180f86eb1: and eax, edx
    rax = t167;

    // 0x180f86eb3: and r15d, edx
    r15 = t168;

    // 0x180f86eb6: mov r9d, r8d
    r9 = t164;

    // 0x180f86eb9: and r9d, edx
    r9 = t169;

    // 0x180f86ec1: mov edi, r8d
    rdi = t164;

    // 0x180f86ec4: and edi, 0x34d47
    rdi = t170;

    // 0x180f86eca: add edi, edi
    rdi = t171;

    // 0x180f86ed1: add edx, r8d
    rdx = t172;

    // 0x180f86ed4: and edx, esi
    rdx = t173;

    // 0x180f86edc: neg edi
    rdi = t174;

    // 0x180f86eea: imul eax, r12d, 0xfb2
    rax = t175;

    // 0x180f86ef1: imul edx, ebx, 0x5db
    rdx = t176;

    // 0x180f86ef7: add edx, eax
    rdx = t177;

    // 0x180f86ef9: mov ebx, r13d
    rbx = t166;

    // 0x180f86efc: mov r12, r13
    r12 = v7223;

    // 0x180f86eff: shr ebx, 0x13
    rbx = t178;

    // 0x180f86f02: shr r14d, 0xc
    r14 = t179;

    // 0x180f86f06: mov rax, qword ptr [rbp - 0x48]
    rax = v3018;

    // 0x180f86f0a: shr rax, 0x1a
    rax = t180;

    // 0x180f86f13: and eax, ecx
    rax = t181;

    // 0x180f86f19: mov r13, qword ptr [rbp - 0x30]
    r13 = v7106;

    // 0x180f86f1d: shr r13d, 0xc
    r13 = t182;

    // 0x180f86f21: imul eax, eax, 0xe81
    rax = t183;

    // 0x180f86f30: seta cl
    rcx = t184;

    // 0x180f86f33: add eax, edx
    rax = t185;

    // 0x180f86f35: add r13d, r14d
    r13 = t186;

    // 0x180f86f38: add r13d, eax
    r13 = t187;

    // 0x180f86f45: adc r13d, ecx
    r13 = t188;

    // 0x180f86f48: mov eax, r13d
    rax = t188;

    // 0x180f86f4f: shl eax, 5
    rax = t189;

    // 0x180f86f52: or eax, ebx
    rax = t190;

    // 0x180f86f54: mov ecx, r12d
    rcx = t166;

    // 0x180f86f57: shr ecx, 0x12
    rcx = t191;

    // 0x180f86f5a: mov edx, r13d
    rdx = t188;

    // 0x180f86f5d: shl edx, 6
    rdx = t192;

    // 0x180f86f60: or edx, ecx
    rdx = t193;

    // 0x180f86f62: mov rcx, qword ptr [rbp - 0x60]
    rcx = v4560;

    // 0x180f86f6d: add esi, eax
    rsi = t190;

    // 0x180f86f6f: mov eax, r9d
    rax = t169;

    // 0x180f86f72: shr eax, 0x12
    rax = t194;

    // 0x180f86f78: sbb si, 0
    rsi = t195;

    // 0x180f86f7c: lea ecx, [r8 + rdi]
    rcx = t196;

    // 0x180f86f80: add ecx, 0x74d47
    rcx = t197;

    // 0x180f86f8b: and ecx, edx
    rcx = t198;

    // 0x180f86f94: lea eax, [rax + rsi*2]
    rax = t199;

    // 0x180f86f97: and eax, 0x13fd
    rax = t200;

    // 0x180f86f9c: mov edx, dword ptr [rbp - 0x190]
    rdx = t173;

    // 0x180f86fa4: adc ax, 0
    rax = t201;

    // 0x180f86faf: adc si, 0
    rsi = t202;

    // 0x180f86fb3: sub esi, eax
    rsi = t203;

    // 0x180f86fb5: shl esi, 0x13
    rsi = t204;

    // 0x180f86fc9: mov r9, qword ptr [rbp - 0x10]
    r9 = v2857;

    // 0x180f86fdd: mov r11, qword ptr [rbp - 0x238]
    r11 = v3703;

    // 0x180f86fe7: mov r15, qword ptr [rbp - 0x250]
    r15 = v3711;

    // 0x180f86fee: imul r11, r15
    r11 = v7743;

    // 0x180f86ff2: mov rax, qword ptr [rbp - 0x20]
    rax = v4887;

    // 0x180f86ff6: lea edx, [rax + 0x1c]
    rdx = t205;

    // 0x180f86fff: and edx, r8d
    rdx = t206;

    // 0x180f87007: setb bl
    rbx = t207;

    // 0x180f8700a: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4889;

    // 0x180f8700e: add esi, ebx
    rsi = t208;

    // 0x180f87010: mov eax, esi
    rax = t208;

    // 0x180f87012: shl rsi, 0x18
    rsi = t209;

    // 0x180f87016: or rdx, rsi
    rdx = t210;

    // 0x180f87019: and eax, r8d
    rax = t211;

    // 0x180f87021: seta sil
    rsi = t212;

    // 0x180f87025: mov rax, qword ptr [rbp - 0x188]
    rax = v6388;

    // 0x180f8702c: mov r14, qword ptr [rbp - 0x180]
    r14 = v6448;

    // 0x180f87033: add eax, r14d
    rax = t213;

    // 0x180f87036: add eax, 0x1da80000
    rax = t214;

    // 0x180f8703b: mov r14, qword ptr [rbp - 0x218]
    r14 = v5662;

    // 0x180f87042: add r14d, ebx
    r14 = t215;

    // 0x180f87045: and r14d, r8d
    r14 = t216;

    // 0x180f87054: sete r8b
    r8 = t217;

    // 0x180f87058: and r8d, ebx
    r8 = t218;

    // 0x180f8705b: or r8d, esi
    r8 = t219;

    // 0x180f8705e: add r8d, dword ptr [rbp - 0x1c0]
    r8 = t220;

    // 0x180f8706f: and rdx, rsi
    rdx = t221;

    // 0x180f87072: mov rsi, rcx
    rsi = v7733;

    // 0x180f87075: mov rbx, qword ptr [rbp - 0x160]
    rbx = v3016;

    // 0x180f8707f: add rsi, rdx
    rsi = t222;

    // 0x180f87082: shl r8, 0x30
    r8 = t223;

    // 0x180f87086: add rsi, r8
    rsi = t224;

    // 0x180f87093: sub rsi, r11
    rsi = t225;

    // 0x180f8709c: mov r12, qword ptr [rbp - 0x28]
    r12 = v2899;

    // 0x180f870a4: sub rcx, rsi
    rcx = v7994;

    // 0x180f870a7: add rdi, rsi
    rdi = v8002;

    // 0x180f870aa: mov r14, qword ptr [rbp - 0x58]
    r14 = v3761;

    // 0x180f870b2: add rdi, rcx
    rdi = v8024;

    // 0x180f870c3: mov r11, qword ptr [rbp - 0x1c8]
    r11 = v3933;

    // 0x180f870ca: mov rdx, r11
    rdx = v8059;

    // 0x180f870d0: add rdx, rdx
    rdx = v8063;

    // 0x180f870d3: add rcx, r11
    rcx = v8057;

    // 0x180f870d6: mov rsi, rcx
    rsi = v8078;

    // 0x180f870d9: sub rcx, rdx
    rcx = v8078;

    // 0x180f870e9: mov rdx, qword ptr [rbp - 0x148]
    rdx = v4106;

    // 0x180f87101: mov rdi, qword ptr [rbp - 0x228]
    rdi = v5750;

    // 0x180f87108: mov r8, qword ptr [rbp - 0x220]
    r8 = v5968;

    // 0x180f8711c: mov rax, qword ptr [rbp - 0x178]
    rax = v6820;

    // 0x180f8712b: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4099;

    // 0x180f87165: add r10, rdx
    r10 = v8201;

    // 0x180f87168: mov rsi, r11
    rsi = v8059;

    // 0x180f8717f: mov rsi, r11
    rsi = v8059;

    // 0x180f8719d: mov rdx, qword ptr [rbp - 0x210]
    rdx = v6572;

    // 0x180f871a4: mov rsi, qword ptr [rbp - 0x208]
    rsi = v6682;

    // 0x180f871bc: add r8, rcx
    r8 = v8336;

    // 0x180f871c9: mov r13, qword ptr [rbp - 0x68]
    r13 = v3098;

    // 0x180f871cd: mov r9, r13
    r9 = v8354;

    // 0x180f871d0: xor r9, rax
    r9 = v8352;

    // 0x180f871d7: mov rcx, r9
    rcx = v8365;

    // 0x180f871de: mov rsi, r9
    rsi = v8365;

    // 0x180f871f2: mov rbx, r13
    rbx = v8354;

    // 0x180f871f5: xor rbx, r11
    rbx = v8394;

    // 0x180f871fc: mov rcx, rbx
    rcx = v8405;

    // 0x180f87203: mov rdx, rbx
    rdx = v8405;

    // 0x180f87235: mov r9, r13
    r9 = v8354;

    // 0x180f87238: xor r9, rsi
    r9 = v8473;

    // 0x180f8723f: mov rcx, r9
    rcx = v8484;

    // 0x180f87246: mov r11, r9
    r11 = v8484;

    // 0x180f87271: mov r11, r13
    r11 = v8354;

    // 0x180f87274: xor r11, rsi
    r11 = v8540;

    // 0x180f8727b: mov rcx, r11
    rcx = v8551;

    // 0x180f87282: mov rbx, r11
    rbx = v8551;

    // 0x180f872ba: mov rbx, r13
    rbx = v8354;

    // 0x180f872bd: xor rbx, r9
    rbx = v8627;

    // 0x180f872c4: mov rcx, rbx
    rcx = v8638;

    // 0x180f872cb: mov r11, rbx
    r11 = v8638;

    // 0x180f872f6: mov rax, rcx
    rax = v8699;

    // 0x180f8730a: mov r11, qword ptr [rbp - 0x1d0]
    r11 = v3360;

    // 0x180f87311: xor r11, rdx
    r11 = v8719;

    // 0x180f87318: mov rcx, r11
    rcx = v8730;

    // 0x180f8731f: mov r9, r11
    r9 = v8730;

    // 0x180f8733f: mov rcx, r9
    rcx = v8770;

    // 0x180f87342: sub rcx, rdi
    rcx = v8792;

    // 0x180f8735c: mov r13, qword ptr [rbp - 0x1e0]
    r13 = v3031;

    // 0x180f87363: mov r11, r13
    r11 = v8814;

    // 0x180f8736d: mov rcx, r11
    rcx = v8825;

    // 0x180f87374: mov rdx, r11
    rdx = v8825;

    // 0x180f8738b: mov r14, r13
    r14 = v8814;

    // 0x180f87395: mov rcx, r14
    rcx = v8872;

    // 0x180f8739c: mov r11, r14
    r11 = v8872;

    // 0x180f873be: mov r14, r13
    r14 = v8814;

    // 0x180f873c8: mov rcx, r14
    rcx = v8934;

    // 0x180f873cf: mov rsi, r14
    rsi = v8934;

    // 0x180f873fe: mov rbx, r13
    rbx = v8814;

    // 0x180f87408: mov rcx, rbx
    rcx = v9012;

    // 0x180f8740f: mov r14, rbx
    r14 = v9012;

    // 0x180f87448: imul r9, r15
    r9 = v8804;

    // 0x180f87477: mov r14, rax
    r14 = v9130;

    // 0x180f8747a: mov rbx, rax
    rbx = v9130;

    // 0x180f8747d: xor r14, r11
    r14 = v9134;

    // 0x180f87484: mov rcx, r14
    rcx = v9147;

    // 0x180f8748b: mov rsi, r14
    rsi = v9147;

    // 0x180f87495: add r9, rdi
    r9 = v9099;

    // 0x180f874a9: mov r11, rbx
    r11 = v9138;

    // 0x180f874ac: xor r11, rax
    r11 = v9195;

    // 0x180f874b3: mov rcx, r11
    rcx = v9206;

    // 0x180f874ba: mov r13, r11
    r13 = v9206;

    // 0x180f874c1: shr r13, cl
    r13 = v9221;

    // 0x180f874e5: mov r14, rbx
    r14 = v9138;

    // 0x180f874e8: xor r14, r11
    r14 = v9262;

    // 0x180f874ef: mov rcx, r14
    rcx = v9273;

    // 0x180f874f6: mov rsi, r14
    rsi = v9273;

    // 0x180f87514: mov r14, rbx
    r14 = v9138;

    // 0x180f87517: mov rdi, rbx
    rdi = v9138;

    // 0x180f87521: xor r14, r11
    r14 = v9320;

    // 0x180f87528: mov rcx, r14
    rcx = v9344;

    // 0x180f8752f: mov r15, r14
    r15 = v9344;

    // 0x180f87546: or rcx, rax
    rcx = v9255;

    // 0x180f87560: mov rbx, r12
    rbx = v8010;

    // 0x180f8757f: or rax, rcx
    rax = v9382;

    // 0x180f87582: mov rax, qword ptr [rbp - 0x1a0]
    rax = v7627;

    // 0x180f87589: mov rcx, qword ptr [rbp - 0x190]
    rcx = v7702;

    // 0x180f87590: lea eax, [rcx + rax + 0x4ff00000]
    rax = t226;

    // 0x180f8759a: mov rsi, rdx
    rsi = v9471;

    // 0x180f875ae: mov r14, rdi
    r14 = v9324;

    // 0x180f875b1: xor r14, r11
    r14 = v9479;

    // 0x180f875b8: mov rcx, r14
    rcx = v9490;

    // 0x180f875bf: mov rdx, r14
    rdx = v9490;

    // 0x180f875c9: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v6998;

    // 0x180f875d0: mov r12, qword ptr [rbp - 0x1a8]
    r12 = v7026;

    // 0x180f875f5: mov rax, rdx
    rax = v9559;

    // 0x180f875fb: sub rax, r15
    rax = v9579;

    // 0x180f87617: add rax, r9
    rax = v9176;

    // 0x180f87631: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v2990;

    // 0x180f87638: mov rax, rdx
    rax = v9642;

    // 0x180f8763b: xor rax, r12
    rax = t227;

    // 0x180f8763e: imul rax, r12
    rax = t228;

    // 0x180f87642: mov rcx, rax
    rcx = v9653;

    // 0x180f87645: shr rcx, 0x3c
    rcx = t229;

    // 0x180f87649: mov r11, rax
    r11 = v9653;

    // 0x180f8764c: shr r11, 0x20
    r11 = t230;

    // 0x180f87650: shr r11, cl
    r11 = t231;

    // 0x180f87653: xor r11, rax
    r11 = t232;

    // 0x180f87660: mov rax, rdx
    rax = v9642;

    // 0x180f87663: mov rdi, rdx
    rdi = v9642;

    // 0x180f87666: xor rax, rsi
    rax = t233;

    // 0x180f87669: imul rax, rsi
    rax = t234;

    // 0x180f8766d: mov rcx, rax
    rcx = v9702;

    // 0x180f87670: shr rcx, 0x3c
    rcx = t235;

    // 0x180f87674: mov rdx, rax
    rdx = v9702;

    // 0x180f87677: shr rdx, 0x20
    rdx = t236;

    // 0x180f8767b: shr rdx, cl
    rdx = t237;

    // 0x180f8767e: imul r11, r12
    r11 = t238;

    // 0x180f87682: xor rdx, rax
    rdx = t239;

    // 0x180f87685: imul rdx, rsi
    rdx = t240;

    // 0x180f87689: xor r11, rdx
    r11 = t241;

    // 0x180f87696: mov rsi, rdi
    rsi = v9693;

    // 0x180f87699: xor rsi, rax
    rsi = t242;

    // 0x180f8769c: imul rsi, rax
    rsi = t243;

    // 0x180f876a0: mov rcx, rsi
    rcx = v9764;

    // 0x180f876a3: shr rcx, 0x3c
    rcx = t244;

    // 0x180f876a7: mov r12, rsi
    r12 = v9764;

    // 0x180f876aa: shr r12, 0x20
    r12 = t245;

    // 0x180f876ae: shr r12, cl
    r12 = t246;

    // 0x180f876bb: xor rcx, r11
    rcx = t247;

    // 0x180f876be: xor r12, rsi
    r12 = t248;

    // 0x180f876c1: imul r12, rax
    r12 = t249;

    // 0x180f876c5: xor r12, rdx
    r12 = t250;

    // 0x180f876d2: xor r11, r12
    r11 = t251;

    // 0x180f876d5: or r11, rcx
    r11 = t252;

    // 0x180f876e2: mov rsi, rdi
    rsi = v9693;

    // 0x180f876e5: xor rsi, rax
    rsi = t253;

    // 0x180f876e8: imul rsi, rax
    rsi = t254;

    // 0x180f876ec: mov rcx, rsi
    rcx = v9847;

    // 0x180f876ef: shr rcx, 0x3c
    rcx = t255;

    // 0x180f876f3: mov r12, rsi
    r12 = v9847;

    // 0x180f876f6: shr r12, 0x20
    r12 = t256;

    // 0x180f876fa: shr r12, cl
    r12 = t257;

    // 0x180f876fd: xor r12, rsi
    r12 = t258;

    // 0x180f87700: imul r12, rax
    r12 = t259;

    // 0x180f87704: xor r12, rdx
    r12 = t260;

    // 0x180f87711: xor rax, r12
    rax = t261;

    // 0x180f87714: mov rcx, qword ptr [rbp - 0x10]
    rcx = v2857;

    // 0x180f87728: or rax, r11
    rax = t262;

    // 0x180f8772b: sete bl
    rbx = t263;

    // 0x180f87738: mov rsi, rdi
    rsi = v9693;

    // 0x180f8773b: xor rsi, rax
    rsi = t264;

    // 0x180f8773e: imul rsi, rax
    rsi = t265;

    // 0x180f87742: mov rcx, rsi
    rcx = v9954;

    // 0x180f87745: shr rcx, 0x3c
    rcx = t266;

    // 0x180f87749: mov r11, rsi
    r11 = v9954;

    // 0x180f8774c: shr r11, 0x20
    r11 = t267;

    // 0x180f87750: shr r11, cl
    r11 = t268;

    // 0x180f8775d: mov rdi, qword ptr [rbp - 0x18]
    rdi = v8038;

    // 0x180f8776c: movzx edi, byte ptr [r8 + rcx]
    rdi = t269;

    // 0x180f87771: xor r11, rsi
    r11 = t270;

    // 0x180f87774: imul r11, rax
    r11 = t271;

    // 0x180f87778: xor r11, rdx
    r11 = t272;

    // 0x180f87782: mov rax, r11
    rax = v10014;

    // 0x180f87785: sub rax, r9
    rax = t273;

    // 0x180f87788: sub rax, r15
    rax = v10034;

    // 0x180f8778b: sub rax, r13
    rax = v10042;

    // 0x180f8778e: sub rax, r14
    rax = v10050;

    // 0x180f8779b: add r8, rax
    r8 = t274;

    // 0x180f877a8: mov r10, rdi
    r10 = v10001;

    // 0x180f877ab: xor r10, r12
    r10 = t275;

    // 0x180f877ae: imul r10, r12
    r10 = t276;

    // 0x180f877b2: mov rcx, r10
    rcx = v10087;

    // 0x180f877b5: shr rcx, 0x3c
    rcx = t277;

    // 0x180f877b9: mov r11, r10
    r11 = v10087;

    // 0x180f877bc: shr r11, 0x20
    r11 = t278;

    // 0x180f877c0: shr r11, cl
    r11 = t279;

    // 0x180f877cd: mov rsi, rdi
    rsi = v10001;

    // 0x180f877d0: xor rsi, rdx
    rsi = t280;

    // 0x180f877d3: imul rsi, rdx
    rsi = t281;

    // 0x180f877d7: mov rcx, rsi
    rcx = v10127;

    // 0x180f877da: shr rcx, 0x3c
    rcx = t282;

    // 0x180f877de: mov rax, rsi
    rax = v10127;

    // 0x180f877e1: shr rax, 0x20
    rax = t283;

    // 0x180f877e5: shr rax, cl
    rax = t284;

    // 0x180f877e8: xor r11, r10
    r11 = t285;

    // 0x180f877eb: imul r11, r12
    r11 = t286;

    // 0x180f877ef: xor rax, rsi
    rax = t287;

    // 0x180f877f2: imul rax, rdx
    rax = t288;

    // 0x180f877f6: xor r11, rax
    r11 = t289;

    // 0x180f87803: xor rdx, r11
    rdx = t290;

    // 0x180f87810: mov r10, rdi
    r10 = v10001;

    // 0x180f87813: xor r10, rsi
    r10 = t291;

    // 0x180f87816: imul r10, rsi
    r10 = t292;

    // 0x180f8781a: mov rcx, r10
    rcx = v10205;

    // 0x180f8781d: shr rcx, 0x3c
    rcx = t293;

    // 0x180f87821: mov r11, r10
    r11 = v10205;

    // 0x180f87824: shr r11, 0x20
    r11 = t294;

    // 0x180f87828: shr r11, cl
    r11 = t295;

    // 0x180f8782b: xor r11, r10
    r11 = t296;

    // 0x180f8782e: imul r11, rsi
    r11 = t297;

    // 0x180f87832: xor r11, rax
    r11 = t298;

    // 0x180f8783f: xor rcx, r11
    rcx = t299;

    // 0x180f87842: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3761;

    // 0x180f8784c: mov r12, rbx
    r12 = v10263;

    // 0x180f87856: or rcx, rdx
    rcx = t300;

    // 0x180f87859: sete dl
    rdx = t301;

    // 0x180f87866: mov r10, rdi
    r10 = v10001;

    // 0x180f87869: xor r10, rbx
    r10 = t302;

    // 0x180f8786c: imul r10, rbx
    r10 = t303;

    // 0x180f87870: mov rcx, r10
    rcx = v10307;

    // 0x180f87873: shr rcx, 0x3c
    rcx = t304;

    // 0x180f87877: mov r11, r10
    r11 = v10307;

    // 0x180f8787a: shr r11, 0x20
    r11 = t305;

    // 0x180f8787e: shr r11, cl
    r11 = t306;

    // 0x180f87881: and dl, sil
    rdx = t307;

    // 0x180f87884: xor r11, r10
    r11 = t308;

    // 0x180f87887: imul r11, rbx
    r11 = t309;

    // 0x180f8788b: xor r11, rax
    r11 = t310;

    // 0x180f878a0: sete sil
    rsi = t311;

    // 0x180f878a9: mov rbx, rsi
    rbx = v10377;

    // 0x180f878b6: mov rsi, rdi
    rsi = v10001;

    // 0x180f878b9: xor rsi, rdx
    rsi = t312;

    // 0x180f878bc: imul rsi, rdx
    rsi = t313;

    // 0x180f878c0: mov rcx, rsi
    rcx = v10397;

    // 0x180f878c3: shr rcx, 0x3c
    rcx = t314;

    // 0x180f878c7: mov r10, rsi
    r10 = v10397;

    // 0x180f878ca: shr r10, 0x20
    r10 = t315;

    // 0x180f878ce: shr r10, cl
    r10 = t316;

    // 0x180f878d1: xor r10, rsi
    r10 = t317;

    // 0x180f878d4: imul r10, rdx
    r10 = t318;

    // 0x180f878d8: xor r10, rax
    r10 = t319;

    // 0x180f878e2: mov rax, r10
    rax = v10437;

    // 0x180f878e5: sub rax, r9
    rax = t320;

    // 0x180f878e8: sub rax, r15
    rax = v10457;

    // 0x180f878eb: sub rax, r13
    rax = v10465;

    // 0x180f878ee: sub rax, r14
    rax = v10473;

    // 0x180f878f1: sub rax, r8
    rax = v10481;

    // 0x180f878fe: add rcx, rax
    rcx = t321;

    // 0x180f87908: add r9, qword ptr [rbp - 0x28]
    r9 = v10507;

    // 0x180f8790c: add r9, r14
    r9 = v10515;

    // 0x180f8790f: add r9, r8
    r9 = v10523;

    // 0x180f87923: add rax, rcx
    rax = v10541;

    // 0x180f8792d: mov rax, qword ptr [rbp - 0x1c8]
    rax = v3933;

    // 0x180f87934: mov rcx, rax
    rcx = v10572;

    // 0x180f87937: mov r9, qword ptr [rbp - 0x38]
    r9 = v3044;

    // 0x180f8793e: add rcx, rcx
    rcx = v10578;

    // 0x180f87941: add rax, r9
    rax = v10576;

    // 0x180f87944: mov rdx, rax
    rdx = v10593;

    // 0x180f87947: sub rax, rcx
    rax = v10593;

    // 0x180f8794a: mov rcx, r9
    rcx = v10576;

    // 0x180f8794d: shr rcx, 0x24
    rcx = t322;

    // 0x180f87957: mov rsi, r9
    rsi = v10576;

    // 0x180f87964: and rsi, r10
    rsi = t323;

    // 0x180f87967: and rdx, r10
    rdx = t324;

    // 0x180f8796a: mov r8, r9
    r8 = v10576;

    // 0x180f8796d: shr r8, 0x25
    r8 = t325;

    // 0x180f87974: adc r8d, dword ptr [rbp - 0xb0]
    r8 = t326;

    // 0x180f8797b: and rax, r10
    rax = t327;

    // 0x180f87981: sbb r8d, ecx
    r8 = t326;

    // 0x180f87984: shl r8, 0x25
    r8 = t328;

    // 0x180f87988: or r8, rax
    r8 = t329;

    // 0x180f87995: imul rax, r8
    rax = t330;

    // 0x180f879a3: imul r15, r8
    r15 = t331;

    // 0x180f879a7: mov rcx, qword ptr [rbp - 0x1d8]
    rcx = v2805;

    // 0x180f879ae: add rcx, r15
    rcx = t332;

    // 0x180f879b1: or r12, qword ptr [rbp - 0x1c0]
    r12 = v9905;

    // 0x180f879b8: mov rsi, r12
    rsi = v10730;

    // 0x180f879c2: mov r14, qword ptr [rbp - 0x168]
    r14 = v9418;

    // 0x180f879c9: or rsi, r14
    rsi = v10750;

    // 0x180f879cc: mov r11, qword ptr [rbp - 0x160]
    r11 = v9530;

    // 0x180f879d3: or rsi, r11
    rsi = v10759;

    // 0x180f879d6: mov r8, rsi
    r8 = v10761;

    // 0x180f879d9: or r8, qword ptr [rbp - 0x170]
    r8 = v8699;

    // 0x180f879e0: or r8, qword ptr [rbp - 0x250]
    r8 = v3711;

    // 0x180f879e7: imul r8, rcx
    r8 = v10722;

    // 0x180f879f5: mov r9, rdi
    r9 = v10001;

    // 0x180f879f8: xor r9, rdx
    r9 = t333;

    // 0x180f879fb: imul r9, rdx
    r9 = t334;

    // 0x180f879ff: mov rcx, r9
    rcx = v10799;

    // 0x180f87a02: shr rcx, 0x3c
    rcx = t335;

    // 0x180f87a06: mov r10, r9
    r10 = v10799;

    // 0x180f87a09: shr r10, 0x20
    r10 = t336;

    // 0x180f87a0d: shr r10, cl
    r10 = t337;

    // 0x180f87a10: xor r10, r9
    r10 = t338;

    // 0x180f87a13: imul r10, rdx
    r10 = t339;

    // 0x180f87a21: xor rdi, rdx
    rdi = t340;

    // 0x180f87a24: imul rdi, rdx
    rdi = t341;

    // 0x180f87a28: mov rcx, rdi
    rcx = v10848;

    // 0x180f87a2b: shr rcx, 0x3c
    rcx = t342;

    // 0x180f87a2f: mov r9, rdi
    r9 = v10848;

    // 0x180f87a32: shr r9, 0x20
    r9 = t343;

    // 0x180f87a36: shr r9, cl
    r9 = t344;

    // 0x180f87a39: xor r9, rdi
    r9 = t345;

    // 0x180f87a3c: imul r9, rdx
    r9 = t346;

    // 0x180f87a40: xor r9, r10
    r9 = t347;

    // 0x180f87a54: xor rcx, r9
    rcx = t348;

    // 0x180f87a61: add rdx, rcx
    rdx = t349;

    // 0x180f87a64: add rax, r8
    rax = t350;

    // 0x180f87a67: mov rdi, qword ptr [rbp - 0x158]
    rdi = v3057;

    // 0x180f87a6e: add rdi, rdx
    rdi = t351;

    // 0x180f87a7b: and rdi, rcx
    rdi = t352;

    // 0x180f87a7e: shr rdx, 0x21
    rdx = t353;

    // 0x180f87a89: adc edx, dword ptr [rbp - 0x130]
    rdx = t354;

    // 0x180f87a8f: shl rdx, 0x21
    rdx = t355;

    // 0x180f87a93: or rdx, rdi
    rdx = t356;

    // 0x180f87aa0: imul rcx, rdx
    rcx = t357;

    // 0x180f87aa4: sub r15, r8
    r15 = t358;

    // 0x180f87aa7: add r15, rcx
    r15 = t359;

    // 0x180f87aaa: mov r13, rbx
    r13 = v10384;

    // 0x180f87ab8: add r15, rax
    r15 = v10925;

    // 0x180f87ac2: mov rcx, qword ptr [rbp - 0x188]
    rcx = v9081;

    // 0x180f87acd: or r13, r12
    r13 = v10730;

    // 0x180f87ad4: sete al
    rax = t360;

    // 0x180f87add: or al, cl
    rax = t361;

    // 0x180f87aef: or rax, r13
    rax = v11095;

    // 0x180f87afc: imul rdx, rax
    rdx = v11109;

    // 0x180f87b0a: mov r10, qword ptr [rbp - 0x180]
    r10 = v9138;

    // 0x180f87b11: mov r9, r10
    r9 = v11117;

    // 0x180f87b14: xor r9, r8
    r9 = v11115;

    // 0x180f87b1b: mov rcx, r9
    rcx = v11128;

    // 0x180f87b22: mov rdi, r9
    rdi = v11128;

    // 0x180f87b39: imul rcx, qword ptr [rbp - 0x138]
    rcx = v2818;

    // 0x180f87b59: mov r9, r10
    r9 = v11117;

    // 0x180f87b5c: xor r9, rdx
    r9 = v11193;

    // 0x180f87b63: mov rcx, r9
    rcx = v11204;

    // 0x180f87b6a: mov r8, r9
    r8 = v11204;

    // 0x180f87baa: mov rdi, qword ptr [rbp - 0x108]
    rdi = v2933;

    // 0x180f87bb1: sub rcx, rdi
    rcx = t362;

    // 0x180f87bb8: mov r15, r14
    r15 = v10750;

    // 0x180f87bbb: sub rdx, rdi
    rdx = t363;

    // 0x180f87bbe: sub rdx, rcx
    rdx = v11295;

    // 0x180f87bcb: add r8, rdx
    r8 = t364;

    // 0x180f87bd2: mov r12, r11
    r12 = v10759;

    // 0x180f87bd5: add r8, rcx
    r8 = v11289;

    // 0x180f87bd8: add rdi, r8
    rdi = v11279;

    // 0x180f87be2: add r8, rdi
    r8 = v11335;

    // 0x180f87c1d: mov r8, rdx
    r8 = v11378;

    // 0x180f87c65: or rcx, r11
    rcx = v11500;

    // 0x180f87cb6: or rdx, rdi
    rdx = v11622;

    // 0x180f87cc7: mov rdi, qword ptr [rbp - 0x98]
    rdi = v2977;

    // 0x180f87cce: sub rcx, rdi
    rcx = v11638;

    // 0x180f87cd1: mov r9, r15
    r9 = v11293;

    // 0x180f87ce6: sub rdx, rcx
    rdx = v11660;

    // 0x180f87ced: add rdx, rcx
    rdx = v11654;

    // 0x180f87cf0: add rdi, rdx
    rdi = v11676;

    // 0x180f87d01: add rdx, rdi
    rdx = v11684;

    // 0x180f87d0b: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3206;

    // 0x180f87d12: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v2990;

    // 0x180f87d19: sub rdi, rcx
    rdi = v11736;

    // 0x180f87d1c: mov rdx, qword ptr [rbp - 0xf8]
    rdx = v3674;

    // 0x180f87d23: or rdx, qword ptr [rbp - 0x100]
    rdx = v3581;

    // 0x180f87d38: or rdx, rsi
    rdx = v10761;

    // 0x180f87d3b: or rdx, qword ptr [rbp - 0x1d0]
    rdx = v10384;

    // 0x180f87d46: add rdx, rcx
    rdx = v11734;

    // 0x180f87d5a: imul rcx, qword ptr [rbp - 0x40]
    rcx = t365;

    // 0x180f87d5f: imul rcx, rax
    rcx = v11805;

    // 0x180f87d63: add rcx, qword ptr [rbp - 0x20]
    rcx = t366;

    // 0x180f87d6e: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3933;

    // 0x180f87d75: mov rax, qword ptr [rbp - 0x140]
    rax = v2844;

    // 0x180f87d7c: sub rcx, rax
    rcx = t367;

    // 0x180f87d83: add rcx, rax
    rcx = v11834;

    // 0x180f87d9b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v3044;

    // 0x180f87d9f: sub rax, rbx
    rax = t368;

    // 0x180f87dac: add r14, rax
    r14 = t369;

    // 0x180f87db9: mov rcx, qword ptr [rbp - 0x158]
    rcx = v11244;

    // 0x180f87dd0: mov r11, rdx
    r11 = v11909;

    // 0x180f87e0d: mov eax, dword ptr [rbp - 0x78]
    rax = t154;

    // 0x180f87e10: imul esi, eax
    rsi = t370;

    // 0x180f87e25: imul r12d, eax
    r12 = t371;

    // 0x180f87e29: mov eax, r12d
    rax = t371;

    // 0x180f87e2c: shl eax, 0xc
    rax = t372;

    // 0x180f87e2f: mov rdi, rax
    rdi = v12018;

    // 0x180f87e39: imul r15d, dword ptr [rbp - 0x80]
    r15 = t373;

    // 0x180f87e3e: mov eax, r15d
    rax = t373;

    // 0x180f87e41: shl eax, 0xc
    rax = t374;

    // 0x180f87e44: mov rdx, rax
    rdx = v12046;

    // 0x180f87e4e: mov r10, qword ptr [rbp - 0x60]
    r10 = v4560;

    // 0x180f87e5a: lea eax, [rdi + rsi]
    rax = t375;

    // 0x180f87e5d: mov r8d, eax
    r8 = t375;

    // 0x180f87e60: add eax, edx
    rax = t376;

    // 0x180f87e66: mov r13, r11
    r13 = v11917;

    // 0x180f87e6d: lea edi, [rax + rsi]
    rdi = t377;

    // 0x180f87e70: mov r11, rax
    r11 = v12091;

    // 0x180f87e7a: sub edi, ecx
    rdi = t377;

    // 0x180f87e82: and esi, r11d
    rsi = t378;

    // 0x180f87e85: add esi, esi
    rsi = t379;

    // 0x180f87e87: mov edx, edi
    rdx = t377;

    // 0x180f87e89: sub edi, esi
    rdi = t380;

    // 0x180f87e93: add rbx, r14
    rbx = v11876;

    // 0x180f87eac: and r8d, esi
    r8 = t381;

    // 0x180f87eaf: mov ebx, r11d
    rbx = t376;

    // 0x180f87eb2: and ebx, esi
    rbx = t382;

    // 0x180f87eba: and edx, esi
    rdx = t383;

    // 0x180f87ebe: and edi, esi
    rdi = t384;

    // 0x180f87ec0: mov rsi, r10
    rsi = v12066;

    // 0x180f87eca: mov r10, r9
    r10 = v12291;

    // 0x180f87ed4: mov r11, r13
    r11 = v12101;

    // 0x180f87ee3: mov r9, r13
    r9 = v12101;

    // 0x180f87f23: seta r14b
    r14 = t385;

    // 0x180f87f2b: seta sil
    rsi = t386;

    // 0x180f87f33: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11930;

    // 0x180f87f45: mov esi, dword ptr [rbp - 0x78]
    rsi = t154;

    // 0x180f87f48: imul esi, edx
    rsi = t387;

    // 0x180f87f4b: mov rdx, qword ptr [rbp - 0x48]
    rdx = v7392;

    // 0x180f87f4f: imul edx, dword ptr [rbp - 4]
    rdx = t388;

    // 0x180f87f53: add edx, esi
    rdx = t389;

    // 0x180f87f55: mov esi, dword ptr [rbp - 0x80]
    rsi = t157;

    // 0x180f87f58: imul esi, dword ptr [rbp - 0xd0]
    rsi = t390;

    // 0x180f87f5f: add edx, esi
    rdx = t391;

    // 0x180f87f61: shr r12d, 0xc
    r12 = t392;

    // 0x180f87f65: add r12d, edx
    r12 = t393;

    // 0x180f87f68: shr r15d, 0xc
    r15 = t394;

    // 0x180f87f6c: add r15d, r12d
    r15 = t395;

    // 0x180f87f78: seta dl
    rdx = t396;

    // 0x180f87f7b: mov esi, dword ptr [rbp - 0x140]
    rsi = t382;

    // 0x180f87f84: adc edx, r15d
    rdx = t397;

    // 0x180f87f8d: add eax, r14d
    rax = t398;

    // 0x180f87f90: mov r8d, esi
    r8 = t382;

    // 0x180f87f93: shr r8d, 0x17
    r8 = t399;

    // 0x180f87f97: lea r8d, [r8 + rdx*2]
    r8 = t400;

    // 0x180f87f9b: mov esi, edx
    rsi = t397;

    // 0x180f87fa2: and esi, edx
    rsi = t401;

    // 0x180f87fb0: and r8d, edx
    r8 = t402;

    // 0x180f87fba: and ecx, r8d
    rcx = t403;

    // 0x180f87fbd: add eax, esi
    rax = t404;

    // 0x180f87fbf: mov r15d, eax
    r15 = t404;

    // 0x180f87fc2: sub eax, dword ptr [rbp - 0x20]
    rax = t405;

    // 0x180f87fc5: sub eax, ecx
    rax = t406;

    // 0x180f87fc7: mov r12d, eax
    r12 = t406;

    // 0x180f87fca: shl rax, 0x18
    rax = t407;

    // 0x180f87fce: or rdi, rax
    rdi = t408;

    // 0x180f87fd6: and r15d, eax
    r15 = t409;

    // 0x180f87fd9: and r12d, eax
    r12 = t410;

    // 0x180f87fed: mov rsi, qword ptr [rbp - 0x248]
    rsi = v5586;

    // 0x180f8804a: seta bl
    rbx = t411;

    // 0x180f8804d: mov r8, qword ptr [rbp - 0x150]
    r8 = v12649;

    // 0x180f88054: mov r9, rsi
    r9 = v12788;

    // 0x180f88057: sub r8d, r9d
    r8 = t412;

    // 0x180f8805a: add r8d, r14d
    r8 = t413;

    // 0x180f8805d: and r8d, r13d
    r8 = t414;

    // 0x180f8806b: sete sil
    rsi = t415;

    // 0x180f8806f: and esi, r14d
    rsi = t416;

    // 0x180f88072: or esi, ebx
    rsi = t417;

    // 0x180f88079: seta bl
    rbx = t418;

    // 0x180f8807c: mov r11, qword ptr [rbp - 0x20]
    r11 = v12471;

    // 0x180f88080: add ecx, r11d
    rcx = t419;

    // 0x180f88083: add ecx, r9d
    rcx = t420;

    // 0x180f88086: and ecx, r13d
    rcx = t421;

    // 0x180f8808f: sete r8b
    r8 = t422;

    // 0x180f88093: and r8d, r11d
    r8 = t423;

    // 0x180f88096: or r8d, ebx
    r8 = t424;

    // 0x180f88099: add r8d, edx
    r8 = t424;

    // 0x180f8809f: add eax, esi
    rax = t417;

    // 0x180f880a1: sub eax, r8d
    rax = t425;

    // 0x180f880a4: shl rax, 0x30
    rax = t426;

    // 0x180f880b2: and rdi, rcx
    rdi = t427;

    // 0x180f880b5: or rdi, rax
    rdi = t428;

    // 0x180f880c2: imul rax, rdi
    rax = t429;

    // 0x180f880c6: mov rcx, qword ptr [rbp - 0x38]
    rcx = v12193;

    // 0x180f880ca: sub rax, rcx
    rax = t430;

    // 0x180f880d5: add rcx, rax
    rcx = v13147;

    // 0x180f880d8: add rax, qword ptr [rbp - 0x28]
    rax = v12178;

    // 0x180f880e7: add rax, rcx
    rax = v13161;

    // 0x180f880f1: mov r10, qword ptr [rbp - 0xa0]
    r10 = v4336;

    // 0x180f880f8: mov r8, qword ptr [rbp - 0xd8]
    r8 = v4448;

    // 0x180f88103: mov r15, qword ptr [rbp - 0x50]
    r15 = v4280;

    // 0x180f88107: mov r12, qword ptr [rbp - 0x60]
    r12 = v4560;

    // 0x180f8810f: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v4392;

    // 0x180f88118: mov r13, qword ptr [rbp - 0xc0]
    r13 = v4504;

    // 0x180f8812c: mov rbx, r15
    rbx = v13214;

    // 0x180f88132: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7160;

    // 0x180f88139: lea r9d, [rcx + r11]
    r9 = t164;

    // 0x180f8813d: sub r9d, edi
    r9 = t164;

    // 0x180f88147: mov r15, r8
    r15 = v13210;

    // 0x180f88160: mov rbx, r8
    rbx = v13210;

    // 0x180f88172: mov r14, qword ptr [rbp - 0xa8]
    r14 = v5855;

    // 0x180f88179: add r14d, dword ptr [rbp - 0xe8]
    r14 = t431;

    // 0x180f881b5: mov rax, qword ptr [rbp - 0x90]
    rax = v5874;

    // 0x180f881bc: sub eax, r10d
    rax = t81;

    // 0x180f881bf: add r14d, r9d
    r14 = t432;

    // 0x180f881c2: add r14d, eax
    r14 = t433;

    // 0x180f881c5: sub r14d, ecx
    r14 = t433;

    // 0x180f881c8: sub r9d, r10d
    r9 = t164;

    // 0x180f881d2: sub r9d, ecx
    r9 = t164;

    // 0x180f881d5: mov rax, r12
    rax = v13423;

    // 0x180f881eb: mov r13, qword ptr [rbp - 0xe0]
    r13 = v4392;

    // 0x180f88209: mov rcx, qword ptr [rbp - 0x88]
    rcx = v7160;

    // 0x180f8821c: sub r14d, eax
    r14 = t433;

    // 0x180f8821f: sub r14d, ecx
    r14 = t433;

    // 0x180f88222: sub r9d, eax
    r9 = t164;

    // 0x180f88225: mov r11d, r9d
    r11 = t164;

    // 0x180f88228: sub r9d, ecx
    r9 = t164;

    // 0x180f8822b: mov edx, r9d
    rdx = t164;

    // 0x180f8822e: and r9d, dword ptr [rbp - 0xf0]
    r9 = t434;

    // 0x180f88235: add r9d, r9d
    r9 = t435;

    // 0x180f88238: mov eax, r14d
    rax = t433;

    // 0x180f8823b: sub eax, r9d
    rax = t436;

    // 0x180f8823e: mov edi, eax
    rdi = t436;

    // 0x180f88240: and eax, 0x53bfe6
    rax = t437;

    // 0x180f88245: add eax, eax
    rax = t438;

    // 0x180f88247: neg r9d
    r9 = t439;

    // 0x180f8824a: lea ecx, [r14 + r9]
    rcx = t440;

    // 0x180f8824e: add ecx, 0xffd3bfe6
    rcx = t441;

    // 0x180f88254: mov r10d, ecx
    r10 = t441;

    // 0x180f88257: sub ecx, eax
    rcx = t442;

    // 0x180f88259: mov r9, rcx
    r9 = v13778;

    // 0x180f88267: mov rax, r13
    rax = v13592;

    // 0x180f8827e: mov r13, qword ptr [rbp - 0x38]
    r13 = v13326;

    // 0x180f8828c: mov r13, qword ptr [rbp - 0x18]
    r13 = v13403;

    // 0x180f8829a: mov r13, qword ptr [rbp - 0x20]
    r13 = v13450;

    // 0x180f882c4: mov esi, r14d
    rsi = t433;

    // 0x180f882c7: and esi, ecx
    rsi = t443;

    // 0x180f882cf: and r11d, ecx
    r11 = t444;

    // 0x180f882d6: and edx, ecx
    rdx = t445;

    // 0x180f882df: and edi, ecx
    rdi = t446;

    // 0x180f882e8: and r10d, ecx
    r10 = t447;

    // 0x180f882f2: and r9d, ecx
    r9 = t448;

    // 0x180f882fb: mov r13, rbx
    r13 = v13346;

    // 0x180f88301: mov rsi, rcx
    rsi = v14078;

    // 0x180f8830b: mov rdx, qword ptr [rbp - 0x50]
    rdx = v4280;

    // 0x180f88314: mov r10, rcx
    r10 = v14102;

    // 0x180f8831c: mov rax, rcx
    rax = v14113;

    // 0x180f88326: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v4504;

    // 0x180f88330: mov rdi, rcx
    rdi = v14135;

    // 0x180f8833a: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4336;

    // 0x180f88344: mov r9, rcx
    r9 = v14157;

    // 0x180f88351: mov r11, r10
    r11 = v14109;

    // 0x180f8835b: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v12291;

    // 0x180f88376: mov rsi, rax
    rsi = v14246;

    // 0x180f88385: mov r9, rax
    r9 = v14273;

    // 0x180f88388: mov rax, rdx
    rax = v14098;

    // 0x180f88391: mov rdi, rax
    rdi = v14286;

    // 0x180f883a4: mov rdx, rax
    rdx = v14323;

    // 0x180f883ad: mov rbx, qword ptr [rbp - 0x38]
    rbx = v13828;

    // 0x180f883c3: mov r12, r9
    r12 = v14275;

    // 0x180f883e0: mov r15, qword ptr [rbp - 0x18]
    r15 = v13860;

    // 0x180f88449: mov rbx, rax
    rbx = v14587;

    // 0x180f88456: mov rax, qword ptr [rbp - 0x30]
    rax = v7489;

    // 0x180f8845a: mov edx, eax
    rdx = t188;

    // 0x180f88461: and edx, eax
    rdx = t449;

    // 0x180f8846a: mov rcx, qword ptr [rbp - 0x1b8]
    rcx = v6273;

    // 0x180f88471: and ecx, eax
    rcx = t450;

    // 0x180f8847c: mov r11, qword ptr [rbp - 0x20]
    r11 = v13892;

    // 0x180f88491: add edx, ebx
    rdx = t449;

    // 0x180f88499: add ecx, eax
    rcx = t450;

    // 0x180f8849b: add ecx, edx
    rcx = t451;

    // 0x180f884a5: mov rdx, rax
    rdx = v14735;

    // 0x180f884a8: mov r13, qword ptr [rbp - 0x78]
    r13 = v14200;

    // 0x180f884ac: mov rax, qword ptr [rbp - 0x40]
    rax = v14323;

    // 0x180f884b5: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4336;

    // 0x180f884d6: sub ecx, edx
    rcx = t451;

    // 0x180f88510: mov r12, qword ptr [rbp - 0x1e8]
    r12 = v13922;

    // 0x180f88525: mov r8, qword ptr [rbp - 0xc0]
    r8 = v4504;

    // 0x180f88534: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v14157;

    // 0x180f8853d: mov r15, qword ptr [rbp - 0x38]
    r15 = v14537;

    // 0x180f88551: mov r10, qword ptr [rbp - 0x48]
    r10 = v14465;

    // 0x180f88590: mov r9d, dword ptr [rbp - 0x70]
    r9 = t444;

    // 0x180f885a4: mov r11, qword ptr [rbp - 0x200]
    r11 = v13952;

    // 0x180f885c3: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v4392;

    // 0x180f885d1: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14275;

    // 0x180f885ed: mov r15, qword ptr [rbp - 0x58]
    r15 = v14675;

    // 0x180f885fe: mov r10, qword ptr [rbp - 0x20]
    r10 = v15009;

    // 0x180f88602: mov rbx, qword ptr [rbp - 0x98]
    rbx = v14901;

    // 0x180f88636: mov rax, qword ptr [rbp - 0xe8]
    rax = v14003;

    // 0x180f88643: seta r14b
    r14 = t452;

    // 0x180f88659: mov rsi, qword ptr [rbp - 0x110]
    rsi = v7362;

    // 0x180f88660: shr esi, 0x17
    rsi = t453;

    // 0x180f88663: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7489;

    // 0x180f88667: lea r9d, [rsi + rdi*2]
    r9 = t454;

    // 0x180f8866b: mov rax, r11
    rax = v15096;

    // 0x180f88671: mov rsi, qword ptr [rbp - 0x90]
    rsi = v14587;

    // 0x180f8868d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v15106;

    // 0x180f88698: mov r11, r8
    r11 = v15263;

    // 0x180f886a5: mov r12, rsi
    r12 = v15412;

    // 0x180f886db: and r9d, r8d
    r9 = t455;

    // 0x180f886e1: add ecx, r15d
    rcx = t451;

    // 0x180f886e7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14787;

    // 0x180f886ee: sub ecx, r8d
    rcx = t451;

    // 0x180f886f1: sub ecx, ebx
    rcx = t451;

    // 0x180f886f3: sub ecx, r10d
    rcx = t451;

    // 0x180f886f6: mov r15, r10
    r15 = v15240;

    // 0x180f886f9: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15076;

    // 0x180f886fd: add ecx, esi
    rcx = t451;

    // 0x180f886ff: sub ecx, edx
    rcx = t451;

    // 0x180f88701: sub ecx, r11d
    rcx = t451;

    // 0x180f88704: add ecx, r14d
    rcx = t456;

    // 0x180f8870b: sub ecx, r14d
    rcx = t456;

    // 0x180f8870e: sub ecx, r9d
    rcx = t456;

    // 0x180f88711: mov eax, ecx
    rax = t456;

    // 0x180f88718: and eax, edx
    rax = t457;

    // 0x180f8871f: mov rdx, qword ptr [rbp - 0xf0]
    rdx = v14022;

    // 0x180f8872c: seta al
    rax = t458;

    // 0x180f88735: mov rdi, qword ptr [rbp - 0x198]
    rdi = v5996;

    // 0x180f8873c: shr edi, 0x17
    rdi = t459;

    // 0x180f8873f: mov r10, qword ptr [rbp - 0x1b8]
    r10 = v6273;

    // 0x180f88746: lea r10d, [rdi + r10*2]
    r10 = t460;

    // 0x180f8874a: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14003;

    // 0x180f88751: shr edi, 0x17
    rdi = t461;

    // 0x180f88754: mov r11d, dword ptr [rbp - 0xd8]
    r11 = t449;

    // 0x180f8875b: sub r11d, r13d
    r11 = t449;

    // 0x180f8875e: mov r13, qword ptr [rbp - 0x58]
    r13 = v14675;

    // 0x180f88762: add r11d, r13d
    r11 = t449;

    // 0x180f88765: sub r11d, dword ptr [rbp - 0x28]
    r11 = t449;

    // 0x180f88769: add r11d, r12d
    r11 = t449;

    // 0x180f8876c: sub r11d, r8d
    r11 = t449;

    // 0x180f8876f: sub r11d, ebx
    r11 = t449;

    // 0x180f88772: sub r11d, r15d
    r11 = t449;

    // 0x180f88775: add r11d, esi
    r11 = t449;

    // 0x180f88782: mov esi, r11d
    rsi = t449;

    // 0x180f88785: sub esi, r9d
    rsi = t449;

    // 0x180f88788: lea edi, [rdi + rsi*2]
    rdi = t462;

    // 0x180f8878b: mov r9d, r10d
    r9 = t460;

    // 0x180f88793: and r9d, edx
    r9 = t463;

    // 0x180f88796: and r9d, edi
    r9 = t464;

    // 0x180f887a0: sub ecx, eax
    rcx = t465;

    // 0x180f887a7: and r11d, eax
    r11 = t466;

    // 0x180f887b1: and esi, eax
    rsi = t467;

    // 0x180f887ba: sub ecx, r9d
    rcx = t468;

    // 0x180f887bd: mov edx, ecx
    rdx = t468;

    // 0x180f887bf: and edx, eax
    rdx = t469;

    // 0x180f887c7: mov rax, qword ptr [rbp - 0xf0]
    rax = v14022;

    // 0x180f887ce: mov edx, dword ptr [rbp - 0x11c]
    rdx = t447;

    // 0x180f887d6: mov edi, ecx
    rdi = t468;

    // 0x180f887d8: adc edi, 0xf0
    rdi = t470;

    // 0x180f887de: shr eax, 0x17
    rax = t471;

    // 0x180f887e1: lea eax, [rax + rcx*2]
    rax = t472;

    // 0x180f887e4: and eax, 0x1e1
    rax = t473;

    // 0x180f887e9: mov ebx, eax
    rbx = t473;

    // 0x180f887f3: mov rax, qword ptr [rbp - 0x80]
    rax = v14056;

    // 0x180f887f9: seta sil
    rsi = t474;

    // 0x180f88804: mov ecx, edi
    rcx = t470;

    // 0x180f88806: sub edi, esi
    rdi = t475;

    // 0x180f88808: sub edi, ebx
    rdi = t476;

    // 0x180f8880a: mov edx, edi
    rdx = t476;

    // 0x180f8880c: shl rdi, 0x18
    rdi = t477;

    // 0x180f88810: or rax, rdi
    rax = t478;

    // 0x180f8881c: and ecx, eax
    rcx = t479;

    // 0x180f88824: and edx, eax
    rdx = t480;

    // 0x180f88845: mov rsi, qword ptr [rbp - 0x10]
    rsi = v14275;

    // 0x180f8884b: mov r8, qword ptr [rbp - 0x248]
    r8 = v5586;

    // 0x180f88855: mov rcx, qword ptr [rbp - 0x2c8]
    rcx = v14109;

    // 0x180f88860: mov rdx, rcx
    rdx = v16084;

    // 0x180f8887d: mov rcx, qword ptr [rbp - 0x2b8]
    rcx = v14751;

    // 0x180f88897: mov rcx, rsi
    rcx = v16060;

    // 0x180f888a7: mov r11, qword ptr [rbp - 0x40]
    r11 = v14323;

    // 0x180f888ab: mov rsi, qword ptr [rbp - 0x2d0]
    rsi = v14492;

    // 0x180f888ec: mov rdx, qword ptr [rbp - 0x128]
    rdx = v14355;

    // 0x180f88904: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v14157;

    // 0x180f88958: mov rcx, qword ptr [rbp - 0x130]
    rcx = v14564;

    // 0x180f8897c: mov rsi, qword ptr [rbp - 0x48]
    rsi = v14465;

    // 0x180f8898a: mov rcx, qword ptr [rbp - 0x2f0]
    rcx = v14135;

    // 0x180f88994: mov r11, r8
    r11 = v16064;

    // 0x180f88997: mov r8, r13
    r8 = v15695;

    // 0x180f889b2: mov r9, r8
    r9 = v16489;

    // 0x180f889f1: mov r15, qword ptr [rbp - 0x28]
    r15 = v14737;

    // 0x180f88a04: mov r8, qword ptr [rbp - 0x90]
    r8 = v15471;

    // 0x180f88a2c: mov r10, r9
    r10 = v16532;

    // 0x180f88a3a: mov r8, qword ptr [rbp - 0xa0]
    r8 = v14787;

    // 0x180f88a44: mov r12, qword ptr [rbp - 0x98]
    r12 = v14901;

    // 0x180f88a4e: mov r9, qword ptr [rbp - 0x20]
    r9 = v15009;

    // 0x180f88a87: mov r14, r11
    r14 = v16487;

    // 0x180f88ad8: mov r11d, dword ptr [rbp - 0xd8]
    r11 = t466;

    // 0x180f88ae6: seta bl
    rbx = t481;

    // 0x180f88ae9: mov rdi, qword ptr [rbp - 0x10]
    rdi = v16164;

    // 0x180f88b11: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v15422;

    // 0x180f88b21: mov rsi, qword ptr [rbp - 0x68]
    rsi = v15076;

    // 0x180f88b41: or eax, ebx
    rax = t482;

    // 0x180f88b45: mov rsi, qword ptr [rbp - 0x90]
    rsi = v15471;

    // 0x180f88b55: mov rdi, r14
    rdi = v16849;

    // 0x180f88b84: mov r9, qword ptr [rbp - 0x308]
    r9 = v14638;

    // 0x180f88b8b: mov r10d, dword ptr [rbp - 0x1f0]
    r10 = t483;

    // 0x180f88b92: add r9d, r10d
    r9 = t484;

    // 0x180f88b9f: sub edx, r9d
    rdx = t485;

    // 0x180f88ba2: and edx, r14d
    rdx = t486;

    // 0x180f88ba9: sete bl
    rbx = t487;

    // 0x180f88bac: and ebx, r10d
    rbx = t488;

    // 0x180f88bb1: mov r15d, dword ptr [rbp - 0x30]
    r15 = t457;

    // 0x180f88bb5: mov rcx, qword ptr [rbp - 0x2c0]
    rcx = v15835;

    // 0x180f88bbf: seta dl
    rdx = t489;

    // 0x180f88bc2: or edx, ebx
    rdx = t490;

    // 0x180f88bcc: mov r10, rdi
    r10 = v17166;

    // 0x180f88bf3: mov r13d, dword ptr [rbp - 0x274]
    r13 = t469;

    // 0x180f88bfd: seta bl
    rbx = t491;

    // 0x180f88c00: mov r11d, dword ptr [rbp - 0x1e8]
    r11 = t492;

    // 0x180f88c07: sub r8d, r11d
    r8 = t493;

    // 0x180f88c0a: sub r8d, dword ptr [rbp - 0x198]
    r8 = t494;

    // 0x180f88c11: and r8d, r14d
    r8 = t495;

    // 0x180f88c1e: sete sil
    rsi = t496;

    // 0x180f88c22: and esi, r11d
    rsi = t497;

    // 0x180f88c25: or esi, ebx
    rsi = t498;

    // 0x180f88c27: mov r11, qword ptr [rbp - 0x2d8]
    r11 = v15947;

    // 0x180f88c2e: mov r8d, dword ptr [rbp - 0x27c]
    r8 = t473;

    // 0x180f88c35: add r8d, r11d
    r8 = t499;

    // 0x180f88c38: add r8d, r10d
    r8 = t500;

    // 0x180f88c3b: and r8d, r14d
    r8 = t501;

    // 0x180f88c43: sete bl
    rbx = t502;

    // 0x180f88c46: and ebx, r11d
    rbx = t503;

    // 0x180f88c4c: mov r9d, dword ptr [rbp - 0x11c]
    r9 = t479;

    // 0x180f88c5a: seta r8b
    r8 = t504;

    // 0x180f88c5e: or r8d, ebx
    r8 = t505;

    // 0x180f88c61: add esi, ecx
    rsi = t498;

    // 0x180f88c63: add esi, r8d
    rsi = t506;

    // 0x180f88c66: mov rcx, qword ptr [rbp - 0x50]
    rcx = v16956;

    // 0x180f88c71: add eax, ecx
    rax = t482;

    // 0x180f88c76: adc ax, dx
    rax = t507;

    // 0x180f88c79: sub eax, esi
    rax = t508;

    // 0x180f88c7b: shl rax, 0x30
    rax = t509;

    // 0x180f88c89: mov rdx, qword ptr [rbp - 0x80]
    rdx = v15989;

    // 0x180f88c8d: and rdx, rcx
    rdx = t510;

    // 0x180f88c90: or rdx, rax
    rdx = t511;

    // 0x180f88c9d: imul rax, rdx
    rax = t512;

    // 0x180f88cc3: mov r8, rcx
    r8 = v17671;

    // 0x180f88ccb: imul eax, dword ptr [rbp - 0xc4]
    rax = t513;

    // 0x180f88cd2: mov esi, eax
    rsi = t513;

    // 0x180f88cd4: shl esi, 0xc
    rsi = t514;

    // 0x180f88cd7: mov rcx, qword ptr [rbp - 0x138]
    rcx = v11981;

    // 0x180f88cde: add ecx, esi
    rcx = t515;

    // 0x180f88ce0: add ecx, dword ptr [rbp - 0x320]
    rcx = t516;

    // 0x180f88cf0: mov edi, dword ptr [rbp - 0x230]
    rdi = t73;

    // 0x180f88cf6: imul r11d, edi
    r11 = t517;

    // 0x180f88cfa: mov r10d, r11d
    r10 = t517;

    // 0x180f88cfd: shl r10d, 0xc
    r10 = t518;

    // 0x180f88d01: mov r14, qword ptr [rbp - 0x328]
    r14 = v12046;

    // 0x180f88d08: add r14d, r10d
    r14 = t519;

    // 0x180f88d0b: add r14d, ecx
    r14 = t520;

    // 0x180f88d0e: mov r15, qword ptr [rbp - 0x310]
    r15 = v13358;

    // 0x180f88d18: mov r13, r8
    r13 = v17679;

    // 0x180f88d24: imul ecx, edi
    rcx = t521;

    // 0x180f88d27: lea ebx, [r15 + rcx]
    rbx = t522;

    // 0x180f88d2b: add r14d, ebx
    r14 = t523;

    // 0x180f88d2e: sub r14d, dword ptr [rbp - 0x290]
    r14 = t523;

    // 0x180f88d35: sub r14d, dword ptr [rbp - 0x318]
    r14 = t523;

    // 0x180f88d46: lea edx, [rsi + rcx]
    rdx = t524;

    // 0x180f88d49: sub esi, r8d
    rsi = t514;

    // 0x180f88d4c: mov r12d, edx
    r12 = t524;

    // 0x180f88d4f: add edx, r10d
    rdx = t525;

    // 0x180f88d52: add r10d, ebx
    r10 = t526;

    // 0x180f88d55: add r10d, esi
    r10 = t527;

    // 0x180f88d58: mov rsi, qword ptr [rbp - 0x60]
    rsi = v13601;

    // 0x180f88d5f: sub r14d, esi
    r14 = t523;

    // 0x180f88d62: sub r10d, esi
    r10 = t527;

    // 0x180f88d76: sub r14d, esi
    r14 = t523;

    // 0x180f88d79: sub r10d, esi
    r10 = t527;

    // 0x180f88d7f: and r15d, edx
    r15 = t528;

    // 0x180f88d82: add r15d, r15d
    r15 = t529;

    // 0x180f88d85: sub r14d, r15d
    r14 = t530;

    // 0x180f88d8c: sub r10d, r15d
    r10 = t531;

    // 0x180f88d8f: mov r15d, r10d
    r15 = t531;

    // 0x180f88d92: and r10d, dword ptr [rbp - 0x330]
    r10 = t532;

    // 0x180f88d99: add r10d, r10d
    r10 = t533;

    // 0x180f88d9c: mov r13d, r14d
    r13 = t530;

    // 0x180f88d9f: sub r14d, r10d
    r14 = t534;

    // 0x180f88da5: imul r10d, dword ptr [rbp - 0xc4]
    r10 = t535;

    // 0x180f88dad: mov r8d, edi
    r8 = t73;

    // 0x180f88db0: imul r8d, dword ptr [rbp - 0xb8]
    r8 = t536;

    // 0x180f88dbc: imul r9d, dword ptr [rbp - 0x240]
    r9 = t537;

    // 0x180f88dc4: add r9d, r8d
    r9 = t538;

    // 0x180f88dc7: add r9d, r10d
    r9 = t539;

    // 0x180f88dca: shr r11d, 0xc
    r11 = t540;

    // 0x180f88dce: add r11d, r9d
    r11 = t541;

    // 0x180f88dd1: shr eax, 0xc
    rax = t542;

    // 0x180f88dd4: add eax, r11d
    rax = t543;

    // 0x180f88dd7: mov r9, qword ptr [rbp - 0x30]
    r9 = v17645;

    // 0x180f88ddb: sub r9, qword ptr [rbp - 0x2a0]
    r9 = v18085;

    // 0x180f88dee: mov r11, qword ptr [rbp - 0x90]
    r11 = v17679;

    // 0x180f88e01: and r12d, r9d
    r12 = t544;

    // 0x180f88e11: and edx, r9d
    rdx = t545;

    // 0x180f88e14: and r13d, r9d
    r13 = t546;

    // 0x180f88e17: mov esi, r13d
    rsi = t546;

    // 0x180f88e1e: mov r8d, dword ptr [rbp - 0x60]
    r8 = t527;

    // 0x180f88e22: and r8d, r9d
    r8 = t547;

    // 0x180f88e25: and r15d, r9d
    r15 = t548;

    // 0x180f88e2c: and r14d, r9d
    r14 = t549;

    // 0x180f88e2f: mov r9, r11
    r9 = v18110;

    // 0x180f88e32: mov r13, r11
    r13 = v18110;

    // 0x180f88e93: seta r9b
    r9 = t550;

    // 0x180f88e9a: adc r9d, eax
    r9 = t551;

    // 0x180f88ea2: and ecx, r9d
    rcx = t552;

    // 0x180f88eb4: seta al
    rax = t553;

    // 0x180f88ebd: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v18138;

    // 0x180f88ec9: mov rbx, rax
    rbx = v18453;

    // 0x180f88ecc: mov r11, r13
    r11 = v18220;

    // 0x180f88ee3: seta r10b
    r10 = t554;

    // 0x180f88ef3: seta al
    rax = t555;

    // 0x180f88ef6: mov r15, rax
    r15 = v18512;

    // 0x180f88ef9: shr edx, 0x17
    rdx = t556;

    // 0x180f88efc: lea edx, [rdx + r9*2]
    rdx = t557;

    // 0x180f88f05: and edx, eax
    rdx = t558;

    // 0x180f88f07: mov rsi, rdi
    rsi = v18443;

    // 0x180f88f0d: mov rax, qword ptr [rbp - 0x150]
    rax = v12649;

    // 0x180f88f14: add eax, ecx
    rax = t559;

    // 0x180f88f16: mov rdi, rcx
    rdi = v18384;

    // 0x180f88f20: add eax, r12d
    rax = t559;

    // 0x180f88f29: add eax, ecx
    rax = t560;

    // 0x180f88f34: mov r13, rbx
    r13 = v18455;

    // 0x180f88f44: and edx, r8d
    rdx = t561;

    // 0x180f88f58: sub eax, dword ptr [rbp - 0xc0]
    rax = t560;

    // 0x180f88f5e: sub eax, dword ptr [rbp - 0x108]
    rax = t560;

    // 0x180f88f64: mov rsi, qword ptr [rbp - 0x40]
    rsi = v18423;

    // 0x180f88f68: add eax, esi
    rax = t562;

    // 0x180f88f6a: sub eax, r13d
    rax = t562;

    // 0x180f88f74: sub eax, r11d
    rax = t562;

    // 0x180f88f77: add eax, r10d
    rax = t563;

    // 0x180f88f7a: mov r10, r15
    r10 = v18514;

    // 0x180f88f81: sub eax, r10d
    rax = t564;

    // 0x180f88f84: sub eax, edx
    rax = t565;

    // 0x180f88f86: mov r12, rdx
    r12 = v18628;

    // 0x180f88f90: mov edx, eax
    rdx = t565;

    // 0x180f88f92: and edx, r8d
    rdx = t566;

    // 0x180f88fa2: seta r8b
    r8 = t567;

    // 0x180f88fa6: mov r15d, r8d
    r15 = t568;

    // 0x180f88fb4: add ecx, edi
    rcx = t569;

    // 0x180f88fb6: add ecx, esi
    rcx = t570;

    // 0x180f88fb8: mov rsi, qword ptr [rbp - 0x68]
    rsi = v18192;

    // 0x180f88fbc: shr esi, 0x17
    rsi = t571;

    // 0x180f88fbf: sub ecx, r13d
    rcx = t570;

    // 0x180f88fc2: sub ecx, r11d
    rcx = t570;

    // 0x180f88fc5: mov r13d, ecx
    r13 = t570;

    // 0x180f88fc8: lea r8d, [r10 + r12]
    r8 = t572;

    // 0x180f88fd3: sub ecx, r8d
    rcx = t573;

    // 0x180f88fd6: lea r12d, [rsi + rcx*2]
    r12 = t574;

    // 0x180f88fda: and r12d, dword ptr [rbp - 0x294]
    r12 = t575;

    // 0x180f88fe1: add r12d, r15d
    r12 = t576;

    // 0x180f88fe4: sub eax, r12d
    rax = t577;

    // 0x180f88fe7: mov esi, eax
    rsi = t577;

    // 0x180f88fe9: shl rax, 0x18
    rax = t578;

    // 0x180f88fed: or r14, rax
    r14 = t579;

    // 0x180f88ff5: mov r10d, r13d
    r10 = t570;

    // 0x180f88ff8: and r10d, eax
    r10 = t580;

    // 0x180f89002: and ecx, eax
    rcx = t581;

    // 0x180f89007: and esi, eax
    rsi = t582;

    // 0x180f89014: mov r8, qword ptr [rbp - 0x90]
    r8 = v17679;

    // 0x180f8901b: mov rsi, r8
    rsi = v18983;

    // 0x180f89032: mov r13, qword ptr [rbp - 0xb8]
    r13 = v18406;

    // 0x180f89039: mov rdx, qword ptr [rbp - 0x1f8]
    rdx = v17081;

    // 0x180f89056: mov rdx, r13
    rdx = v19013;

    // 0x180f89061: seta al
    rax = t583;

    // 0x180f89064: mov rcx, qword ptr [rbp - 0x10]
    rcx = v16996;

    // 0x180f89099: mov r13, qword ptr [rbp - 0x40]
    r13 = v18423;

    // 0x180f8909f: add ecx, r13d
    rcx = t584;

    // 0x180f890a2: mov r10, qword ptr [rbp - 0x230]
    r10 = v18605;

    // 0x180f890a9: sub ecx, r10d
    rcx = t584;

    // 0x180f890ac: sub ecx, r11d
    rcx = t584;

    // 0x180f890b4: and ecx, edx
    rcx = t585;

    // 0x180f890bf: sete dil
    rdi = t586;

    // 0x180f890c3: and edi, r13d
    rdi = t587;

    // 0x180f890c6: or edi, eax
    rdi = t588;

    // 0x180f890c8: mov rax, qword ptr [rbp - 0x110]
    rax = v15489;

    // 0x180f890d2: mov rcx, qword ptr [rbp - 0x50]
    rcx = v17566;

    // 0x180f890ec: mov r8, qword ptr [rbp - 0x248]
    r8 = v5586;

    // 0x180f8910c: mov r9, r10
    r9 = v19204;

    // 0x180f89113: mov r10d, dword ptr [rbp - 0x138]
    r10 = t566;

    // 0x180f89121: seta dl
    rdx = t589;

    // 0x180f89124: mov rcx, qword ptr [rbp - 0x198]
    rcx = v18557;

    // 0x180f8912b: add ecx, dword ptr [rbp - 0xb8]
    rcx = t552;

    // 0x180f89131: add ecx, dword ptr [rbp - 0x10]
    rcx = t590;

    // 0x180f89134: sub ecx, dword ptr [rbp - 0xc0]
    rcx = t590;

    // 0x180f8913a: sub ecx, dword ptr [rbp - 0x108]
    rcx = t590;

    // 0x180f89140: add ecx, r13d
    rcx = t591;

    // 0x180f89143: sub ecx, r9d
    rcx = t591;

    // 0x180f89146: sub ecx, r11d
    rcx = t591;

    // 0x180f89149: mov ebx, dword ptr [rbp - 0xd8]
    rbx = t592;

    // 0x180f8914f: add ecx, ebx
    rcx = t593;

    // 0x180f89151: mov r11, qword ptr [rbp - 0x70]
    r11 = v18514;

    // 0x180f89155: sub ecx, r11d
    rcx = t594;

    // 0x180f89158: sub ecx, dword ptr [rbp - 0xd0]
    rcx = t595;

    // 0x180f89164: and ecx, r9d
    rcx = t596;

    // 0x180f89167: mov r9, rcx
    r9 = v19486;

    // 0x180f89175: sete cl
    rcx = t597;

    // 0x180f89178: and ecx, ebx
    rcx = t598;

    // 0x180f8917a: or ecx, edx
    rcx = t599;

    // 0x180f8917e: mov edx, dword ptr [rbp - 0x240]
    rdx = t580;

    // 0x180f89187: seta bl
    rbx = t600;

    // 0x180f8918a: mov rdx, r8
    rdx = v19318;

    // 0x180f8918d: add edx, dword ptr [rbp - 0x88]
    rdx = t601;

    // 0x180f89199: and edx, r8d
    rdx = t602;

    // 0x180f891a2: mov r9, rdx
    r9 = v19563;

    // 0x180f891b0: sete dl
    rdx = t603;

    // 0x180f891b3: and edx, r11d
    rdx = t604;

    // 0x180f891b6: or edx, ebx
    rdx = t605;

    // 0x180f891c1: seta bl
    rbx = t606;

    // 0x180f891cb: sub r9d, r12d
    r9 = t607;

    // 0x180f891ce: and r9d, r13d
    r9 = t608;

    // 0x180f891dd: mov r12, qword ptr [rbp - 0x358]
    r12 = v2673;

    // 0x180f891e4: mov r9, qword ptr [rbp - 0x1e0]
    r9 = v10553;

    // 0x180f891ef: mov r9, qword ptr [rbp - 0x208]
    r9 = v11029;

    // 0x180f891fb: mov r9, qword ptr [rbp - 0x188]
    r9 = v11167;

    // 0x180f89207: mov r9, qword ptr [rbp - 0x180]
    r9 = v11355;

    // 0x180f89216: mov r9, qword ptr [rbp - 0x178]
    r9 = v11715;

    // 0x180f89225: mov r9, qword ptr [rbp - 0x350]
    r9 = v11784;

    // 0x180f89234: mov r9, qword ptr [rbp - 0x348]
    r9 = v11813;

    // 0x180f89243: mov r9, qword ptr [rbp - 0x340]
    r9 = v11848;

    // 0x180f89252: mov r9, qword ptr [rbp - 0x338]
    r9 = v13189;

    // 0x180f89261: sete r8b
    r8 = t609;

    // 0x180f89265: and r8d, dword ptr [rbp - 4]
    r8 = t610;

    // 0x180f89269: or r8d, ebx
    r8 = t611;

    // 0x180f8926f: add eax, edx
    rax = t605;

    // 0x180f89271: add eax, r8d
    rax = t612;

    // 0x180f892b0: add esi, edi
    rsi = t588;

    // 0x180f892b2: add esi, ecx
    rsi = t613;

    // 0x180f892b4: sub esi, eax
    rsi = t614;

    // 0x180f892c0: and r14, rax
    r14 = t615;

    // 0x180f892c3: shl rsi, 0x30
    rsi = t616;

    // 0x180f892c7: or r14, rsi
    r14 = t617;

    // 0x180f892d4: imul rax, r14
    rax = t618;

    // 0x180f892d8: mov rsi, qword ptr [rbp - 0x2a0]
    rsi = v3070;

    // 0x180f892df: mov r8, qword ptr [rbp - 0x30]
    r8 = v18095;

    // 0x180f892e3: add rsi, r8
    rsi = v19969;

    // 0x180f892e6: sub rax, rsi
    rax = v19963;

    // 0x180f892e9: mov r13, qword ptr [rbp - 0x160]
    r13 = v9530;

    // 0x180f892f4: add r8, rax
    r8 = v19989;

    // 0x180f8930c: xor rcx, qword ptr [rbp - 0x190]
    rcx = t619;

    // 0x180f8931d: add rdx, rcx
    rdx = t620;

    // 0x180f89320: mov rcx, qword ptr [rbp - 0x1c8]
    rcx = v3933;

    // 0x180f89327: add rcx, rdx
    rcx = v20024;

    // 0x180f89334: and rcx, rdi
    rcx = t621;

    // 0x180f89337: shr rdx, 0x21
    rdx = t622;

    // 0x180f89342: adc edx, dword ptr [rbp - 0x228]
    rdx = t623;

    // 0x180f89348: shl rdx, 0x21
    rdx = t624;

    // 0x180f8934c: or rdx, rcx
    rdx = t625;

    // 0x180f89359: imul rcx, rdx
    rcx = t626;

    // 0x180f8935d: sub rcx, rsi
    rcx = v20091;

    // 0x180f89360: sub rcx, rax
    rcx = v20095;

    // 0x180f89363: add rax, rsi
    rax = v19971;

    // 0x180f89366: sub rcx, r8
    rcx = v20103;

    // 0x180f89369: add rax, r8
    rax = v20009;

    // 0x180f8936c: mov r15, qword ptr [rbp - 0x1d0]
    r15 = v10384;

    // 0x180f89377: add rax, rcx
    rax = v20137;

    // 0x180f893b2: mov rdi, qword ptr [rbp - 0x250]
    rdi = v3711;

    // 0x180f893b9: imul rcx, rdi
    rcx = v20177;

    // 0x180f893c7: mov rbx, qword ptr [rbp - 0x170]
    rbx = v8699;

    // 0x180f893dc: add rdx, rsi
    rdx = v20199;

    // 0x180f893df: imul rdx, rdi
    rdx = v20201;

    // 0x180f893f0: mov r9, qword ptr [rbp - 0x168]
    r9 = v9418;

    // 0x180f8940f: mov r11, qword ptr [rbp - 0x2a8]
    r11 = v3083;

    // 0x180f89436: add r14, r11
    r14 = v20251;

    // 0x180f89439: sub rax, r11
    rax = v20171;

    // 0x180f89449: add r9, r10
    r9 = v20265;

    // 0x180f89450: add r14, r9
    r14 = v20303;

    // 0x180f89453: sub r10, r9
    r10 = v20265;

    // 0x180f8945e: add r10, r14
    r10 = v20307;

    // 0x180f89469: add r8, rcx
    r8 = v20187;

    // 0x180f8946c: mov r14, qword ptr [rbp - 0x1a8]
    r14 = v10014;

    // 0x180f89473: sub r14, r8
    r14 = t627;

    // 0x180f89476: mov r9, qword ptr [rbp - 0x2b0]
    r9 = v2792;

    // 0x180f89492: add rax, rcx
    rax = v20366;

    // 0x180f89495: sub r14, rcx
    r14 = v20356;

    // 0x180f894a5: mov r11, qword ptr [rbp - 0x1c0]
    r11 = v9905;

    // 0x180f894b0: sub r14, rcx
    r14 = v20390;

    // 0x180f894bd: add r8, r14
    r8 = t628;

    // 0x180f894c0: add rcx, rax
    rcx = v20382;

    // 0x180f894c3: mov r14, qword ptr [rbp - 0x218]
    r14 = v10263;

    // 0x180f894ce: add rcx, r8
    rcx = v20432;

    // 0x180f894ef: add r8, rax
    r8 = v20466;

    // 0x180f89504: mov rcx, qword ptr [rbp - 0x1b0]
    rcx = v9559;

    // 0x180f89512: mov r8, r9
    r8 = v20364;

    // 0x180f89518: add rcx, rax
    rcx = v20515;

    // 0x180f89528: mov r9, rcx
    r9 = v20523;

    // 0x180f8953c: add rcx, rax
    rcx = v20545;

    // 0x180f89554: add rax, qword ptr [rbp - 0x1a0]
    rax = t629;

    // 0x180f89571: add rax, qword ptr [rbp - 0x360]
    rax = v2831;

    // 0x180f89578: or r13, r11
    r13 = v20408;

    // 0x180f8957b: sub rsi, rdi
    rsi = v20229;

    // 0x180f8958f: sub rsi, rcx
    rsi = v20626;

    // 0x180f895a3: sub rsi, r8
    rsi = v20648;

    // 0x180f895ba: add rdx, rdi
    rdx = v20692;

    // 0x180f895bd: add rdx, rcx
    rdx = v20700;

    // 0x180f895c0: add rdx, r8
    rdx = v20708;

    // 0x180f895c3: add rdx, r9
    rdx = v20716;

    // 0x180f895e1: pop rbp
    rbp = v2057;

    // 0x180ae1b1e: mov rbp, rsp
    rbp = v20763;

    // 0x180ae1b21: sub rsp, 0x1a8
    rsp = 0x7fff001fec88;

    // 0x180ae1b28: mov rax, qword ptr [r12]
    rax = v19664;

    // 0x180ae1b33: mov rax, qword ptr [r12 + 8]
    rax = v19677;

    // 0x180ae1b3f: mov rax, qword ptr [r12 + 0x38]
    rax = v19690;

    // 0x180ae1b4b: mov r8, qword ptr [r12 + 0x50]
    r8 = v2234;

    // 0x180ae1b50: mov r14, qword ptr [r12 + 0xc0]
    r14 = v2398;

    // 0x180ae1b58: mov r9, qword ptr [r12 + 0x198]
    r9 = v20478;

    // 0x180ae1b80: mov r10, rsi
    r10 = v20856;

    // 0x180ae1b8a: mov rsi, rax
    rsi = v20860;

    // 0x180ae1b90: mov rdx, rsi
    rdx = v20864;

    // 0x180ae1b93: mov rbx, rsi
    rbx = v20864;

    // 0x180ae1ba6: imul rsi, r10
    rsi = v20886;

    // 0x180ae1bca: mov rdx, qword ptr [r12 + 0x80]
    rdx = v19703;

    // 0x180ae1bd9: mov rdx, qword ptr [r12 + 0x88]
    rdx = v19716;

    // 0x180ae1be8: mov rdx, qword ptr [r12 + 0xb8]
    rdx = v19742;

    // 0x180ae1bf7: mov rdx, qword ptr [r12 + 0xc8]
    rdx = v2051;

    // 0x180ae1c15: mov rdx, qword ptr [r12 + 0x120]
    rdx = v19768;

    // 0x180ae1c24: mov rdx, qword ptr [r12 + 0x138]
    rdx = v2053;

    // 0x180ae1c33: mov rdx, qword ptr [r12 + 0x170]
    rdx = v20141;

    // 0x180ae1c5d: mov rdx, qword ptr [r12 + 0x190]
    rdx = v20327;

    // 0x180ae1c6c: mov r11, qword ptr [r12 + 0xa0]
    r11 = v19729;

    // 0x180ae1c74: mov rdi, qword ptr [r12 + 0xf0]
    rdi = v19755;

    // 0x180ae1c97: mov rdx, rbx
    rdx = v20874;

    // 0x180ae1caa: imul rsi, r10
    rsi = v21114;

    // 0x180ae1ce9: mov rdx, rbx
    rdx = v20874;

    // 0x180ae1cfc: imul rsi, r10
    rsi = v21195;

    // 0x180ae1d3b: mov rdx, rbx
    rdx = v20874;

    // 0x180ae1d4e: imul rsi, r10
    rsi = v21276;

    // 0x180ae1d8d: mov rsi, rbx
    rsi = v20874;

    // 0x180ae1d90: mov r15, rbx
    r15 = v20874;

    // 0x180ae1dcf: add r11, rsi
    r11 = v21400;

    // 0x180ae1dd9: add rdi, rsi
    rdi = t630;

    // 0x180ae1de3: imul rdx, r10
    rdx = v21370;

    // 0x180ae1dfa: mov r11, rdi
    r11 = v21478;

    // 0x180ae1e23: imul rdi, r11
    rdi = v21509;

    // 0x180ae1e53: mov rdx, r15
    rdx = v21347;

    // 0x180ae1e6d: imul rsi, r10
    rsi = v21592;

    // 0x180ae1ea5: imul rdx, r10
    rdx = v21671;

    // 0x180ae1ebc: mov r10, rsi
    r10 = v21700;

    // 0x180ae1ec3: mov rax, r14
    rax = v20826;

    // 0x180ae1f07: imul rdi, r10
    rdi = v21782;

    // 0x180ae1f27: imul rax, r11
    rax = v21829;

    // 0x180ae1f3c: mov rax, r8
    rax = v21875;

    // 0x180ae1f5e: mov rdi, rax
    rdi = v21903;

    // 0x180ae1f61: mov rcx, rdx
    rcx = v21904;

    // 0x180ae1f7d: mov rax, r8
    rax = v21922;

    // 0x180ae1fc1: mov rdx, rax
    rdx = v21933;

    // 0x180ae1fc4: add rdx, rdi
    rdx = v21908;

    // 0x180ae1fce: mov r13, r8
    r13 = v22030;

    // 0x180ae1fea: mov rcx, rdx
    rcx = v22014;

    // 0x180ae1fed: mov rsi, rdx
    rsi = v22014;

    // 0x180ae2016: mov r8, rsi
    r8 = v22087;

    // 0x180ae2031: mov rdi, r8
    rdi = v22162;

    // 0x180ae2034: mov r12, r8
    r12 = v22162;

    // 0x180ae2060: mov r8, rsi
    r8 = v22173;

    // 0x180ae208b: or r14, r8
    r14 = v22343;

    // 0x180ae2092: mov r8, r12
    r8 = v22210;

    // 0x180ae20f2: or r14, rax
    r14 = v22517;

    // 0x180ae20ff: mov rsi, r14
    rsi = v22533;

    // 0x180ae2102: xor rsi, rdx
    rsi = v22540;

    // 0x180ae2109: mov rcx, rsi
    rcx = v22551;

    // 0x180ae2110: mov rax, rsi
    rax = v22551;

    // 0x180ae2117: shr rax, cl
    rax = v22566;

    // 0x180ae2127: mov rbx, r14
    rbx = v22533;

    // 0x180ae212a: mov r9, r14
    r9 = v22533;

    // 0x180ae212d: xor rbx, rsi
    rbx = v22587;

    // 0x180ae2134: mov rcx, rbx
    rcx = v22600;

    // 0x180ae213b: mov r14, rbx
    r14 = v22600;

    // 0x180ae215d: mov rsi, r9
    rsi = v22591;

    // 0x180ae2160: mov r12, r9
    r12 = v22591;

    // 0x180ae2167: xor rsi, rdx
    rsi = v22651;

    // 0x180ae216e: mov rcx, rsi
    rcx = v22675;

    // 0x180ae2175: mov rbx, rsi
    rbx = v22675;

    // 0x180ae218c: mov r9, rcx
    r9 = v22706;

    // 0x180ae21bb: or rcx, r9
    rcx = v22713;

    // 0x180ae21cb: mov rsi, r12
    rsi = v22655;

    // 0x180ae21ce: xor rsi, rdx
    rsi = v22789;

    // 0x180ae21d5: mov rcx, rsi
    rcx = v22800;

    // 0x180ae21dc: mov rbx, rsi
    rbx = v22800;

    // 0x180ae2212: mov rax, qword ptr [rbp - 0x20]
    rax = v21983;

    // 0x180ae2219: imul rax, rcx
    rax = v22891;

    // 0x180ae2224: mov rcx, qword ptr [rbp - 0x18]
    rcx = v21963;

    // 0x180ae222f: mov r9, qword ptr [rbp - 0xa8]
    r9 = v20858;

    // 0x180ae2236: imul r15, r9
    r15 = v22911;

    // 0x180ae2241: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v22173;

    // 0x180ae224a: mov r10, qword ptr [rbp - 0xf0]
    r10 = v22162;

    // 0x180ae225a: mov r12, rsi
    r12 = v22962;

    // 0x180ae2261: mov rax, r10
    rax = v22966;

    // 0x180ae2277: mov r15, qword ptr [rbp - 0x78]
    r15 = v22294;

    // 0x180ae229c: or rcx, rdi
    rcx = v23108;

    // 0x180ae229f: mov rdi, qword ptr [rbp - 0x80]
    rdi = v22030;

    // 0x180ae22ad: mov rdi, r12
    rdi = v22985;

    // 0x180ae2323: or rcx, r8
    rcx = v23327;

    // 0x180ae2353: add rax, rcx
    rax = v23368;

    // 0x180ae2364: mov r15, qword ptr [rbp - 0xb0]
    r15 = v20828;

    // 0x180ae237b: mov rsi, qword ptr [rbp - 0x20]
    rsi = v21983;

    // 0x180ae238a: mov rdx, qword ptr [rbp - 0x50]
    rdx = v22871;

    // 0x180ae238e: imul rsi, rdx
    rsi = v23420;

    // 0x180ae2398: imul rax, r9
    rax = v23450;

    // 0x180ae23a3: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v20985;

    // 0x180ae23d6: mov rax, rdi
    rax = v23489;

    // 0x180ae23e7: mov rsi, rdi
    rsi = v23489;

    // 0x180ae23ea: mov r9, rdi
    r9 = v23489;

    // 0x180ae2421: mov r10, r9
    r10 = v23575;

    // 0x180ae2424: mov r8, r9
    r8 = v23575;

    // 0x180ae2480: mov rsi, qword ptr [rbp - 0x30]
    rsi = v22591;

    // 0x180ae2484: xor rsi, rax
    rsi = v23832;

    // 0x180ae248b: mov rcx, rsi
    rcx = v23843;

    // 0x180ae2492: mov rdi, rsi
    rdi = v23843;

    // 0x180ae24a6: mov r11, rdi
    r11 = v23883;

    // 0x180ae24ba: mov r10, qword ptr [rbp - 0x48]
    r10 = v21024;

    // 0x180ae24be: mov rsi, r10
    rsi = v23905;

    // 0x180ae24c1: xor rsi, rax
    rsi = v23903;

    // 0x180ae24c8: mov rcx, rsi
    rcx = v23916;

    // 0x180ae24cf: mov rdi, rsi
    rdi = v23916;

    // 0x180ae24e6: mov r9, r10
    r9 = v23905;

    // 0x180ae24e9: mov r13, r10
    r13 = v23905;

    // 0x180ae24ec: xor r9, r8
    r9 = v23952;

    // 0x180ae24f3: mov rcx, r9
    rcx = v23965;

    // 0x180ae24fa: mov rsi, r9
    rsi = v23965;

    // 0x180ae251c: imul r8, rdx
    r8 = v24011;

    // 0x180ae2520: mov r14, qword ptr [rbp - 0xa8]
    r14 = v20858;

    // 0x180ae2527: and r15d, r14d
    r15 = 0x1;

    // 0x180ae253b: imul rax, r15
    rax = v24045;

    // 0x180ae2561: mov r9, r10
    r9 = v23905;

    // 0x180ae2564: xor r9, rdi
    r9 = v24090;

    // 0x180ae256b: mov rcx, r9
    rcx = v24101;

    // 0x180ae2572: mov r10, r9
    r10 = v24101;

    // 0x180ae25a7: mov r10, r13
    r10 = v23956;

    // 0x180ae25aa: xor r10, r9
    r10 = v24178;

    // 0x180ae25b1: mov rcx, r10
    rcx = v24189;

    // 0x180ae25b8: mov r11, r10
    r11 = v24189;

    // 0x180ae25d1: and bl, cl
    rbx = 0x0;

    // 0x180ae25e9: mov r12d, edi
    r12 = 0x0;

    // 0x180ae25fc: mov r10, r13
    r10 = v23956;

    // 0x180ae25ff: xor r10, r9
    r10 = v24282;

    // 0x180ae2606: mov rcx, r10
    rcx = v24293;

    // 0x180ae260d: mov rdi, r10
    rdi = v24293;

    // 0x180ae2628: add rax, r8
    rax = 0x18e34d47c775bbde;

    // 0x180ae262b: mov rcx, rdi
    rcx = v24333;

    // 0x180ae263e: mov rdi, rdx
    rdi = v24371;

    // 0x180ae264b: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v21875;

    // 0x180ae2652: mov r9, rdx
    r9 = v24383;

    // 0x180ae2655: xor r9, r8
    r9 = v24381;

    // 0x180ae265c: mov rcx, r9
    rcx = v24394;

    // 0x180ae2663: mov rsi, r9
    rsi = v24394;

    // 0x180ae2677: mov r11, rdx
    r11 = v24383;

    // 0x180ae267a: xor r11, r10
    r11 = v24423;

    // 0x180ae2681: mov rcx, r11
    rcx = v24434;

    // 0x180ae2688: mov r14, r11
    r14 = v24434;

    // 0x180ae26ba: mov r10, rdx
    r10 = v24383;

    // 0x180ae26bd: xor r10, r9
    r10 = v24501;

    // 0x180ae26c4: mov rcx, r10
    rcx = v24512;

    // 0x180ae26cb: mov r11, r10
    r11 = v24512;

    // 0x180ae26f6: mov r11, rdx
    r11 = v24383;

    // 0x180ae26f9: xor r11, r10
    r11 = v24568;

    // 0x180ae26fc: imul r11, r10
    r11 = 0x5de179a0a87616e9;

    // 0x180ae2700: mov rcx, r11
    rcx = v24579;

    // 0x180ae2707: mov r14, r11
    r14 = v24579;

    // 0x180ae271b: xor r14, rsi
    r14 = 0xde4d75506483c630;

    // 0x180ae272e: and esi, r12d
    rsi = 0x0;

    // 0x180ae2735: mov r10, rdi
    r10 = v24379;

    // 0x180ae2738: imul r10, rsi
    r10 = 0x0;

    // 0x180ae273e: or rcx, r9
    rcx = 0xfffeffdff5efbffb;

    // 0x180ae2741: setne dil
    rdi = 0x1;

    // 0x180ae2745: movabs r8, 0x955cdc65a4c45b19
    r8 = 0x955cdc65a4c45b19;

    // 0x180ae274f: mov r9, rdx
    r9 = v24383;

    // 0x1803eaa04: call 0x180390136
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xaa;
    *(uint64_t*)0x7fff001fee38 = 0x1803eaa09;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t631;
    *(uint8_t*)0x7fff001fee4e = t632;
    *(uint8_t*)0x7fff001fee4d = t633;
    *(uint8_t*)0x7fff001fee4c = t634;
    *(uint8_t*)0x7fff001fee4b = t635;
    *(uint8_t*)0x7fff001fee4a = t636;
    *(uint8_t*)0x7fff001fee49 = t637;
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
    *(uint8_t*)0x7fff001fee7f = t638;
    *(uint8_t*)0x7fff001fee7e = t639;
    *(uint8_t*)0x7fff001fee7d = t640;
    *(uint8_t*)0x7fff001fee7c = t641;
    *(uint8_t*)0x7fff001fee7b = t642;
    *(uint8_t*)0x7fff001fee7a = t643;
    *(uint8_t*)0x7fff001fee79 = t644;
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
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t645;
    *(uint8_t*)0x7fff001fee26 = t646;
    *(uint8_t*)0x7fff001fee25 = t647;
    *(uint8_t*)0x7fff001fee24 = t648;
    *(uint8_t*)0x7fff001fee23 = t649;
    *(uint8_t*)0x7fff001fee22 = t650;
    *(uint8_t*)0x7fff001fee21 = t651;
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
    *(uint8_t*)0x7fff001feebf = t652;
    *(uint8_t*)0x7fff001feebe = t653;
    *(uint8_t*)0x7fff001feebd = t654;
    *(uint8_t*)0x7fff001feebc = t655;
    *(uint8_t*)0x7fff001feebb = t656;
    *(uint8_t*)0x7fff001feeba = t657;
    *(uint8_t*)0x7fff001feeb9 = t658;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t659;
    *(uint8_t*)0x7fff001feec6 = t660;
    *(uint8_t*)0x7fff001feec5 = t661;
    *(uint8_t*)0x7fff001feec4 = t662;
    *(uint8_t*)0x7fff001feec3 = t663;
    *(uint8_t*)0x7fff001feec2 = t664;
    *(uint8_t*)0x7fff001feec1 = t665;
    *(uint64_t*)0x7fff001feec0 = v2049;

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
    *(uint8_t*)0x7fff001feee7 = t666;
    *(uint8_t*)0x7fff001feee6 = t667;
    *(uint8_t*)0x7fff001feee5 = t668;
    *(uint8_t*)0x7fff001feee4 = t669;
    *(uint8_t*)0x7fff001feee3 = t670;
    *(uint8_t*)0x7fff001feee2 = t671;
    *(uint8_t*)0x7fff001feee1 = t672;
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
    *(uint8_t*)0x7fff001feeff = t673;
    *(uint8_t*)0x7fff001feefe = t674;
    *(uint8_t*)0x7fff001feefd = t675;
    *(uint8_t*)0x7fff001feefc = t676;
    *(uint8_t*)0x7fff001feefb = t677;
    *(uint8_t*)0x7fff001feefa = t678;
    *(uint8_t*)0x7fff001feef9 = t679;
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
    *(uint8_t*)0x7fff001fef0f = t680;
    *(uint8_t*)0x7fff001fef0e = t681;
    *(uint8_t*)0x7fff001fef0d = t682;
    *(uint8_t*)0x7fff001fef0c = t683;
    *(uint8_t*)0x7fff001fef0b = t684;
    *(uint8_t*)0x7fff001fef0a = t685;
    *(uint8_t*)0x7fff001fef09 = t686;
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
    *(uint8_t*)0x7fff001fef37 = t687;
    *(uint8_t*)0x7fff001fef36 = t688;
    *(uint8_t*)0x7fff001fef35 = t689;
    *(uint8_t*)0x7fff001fef34 = t690;
    *(uint8_t*)0x7fff001fef33 = t691;
    *(uint8_t*)0x7fff001fef32 = t692;
    *(uint8_t*)0x7fff001fef31 = t693;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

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
    *(uint8_t*)0x7fff001fef67 = t694;
    *(uint8_t*)0x7fff001fef66 = t695;
    *(uint8_t*)0x7fff001fef65 = t696;
    *(uint8_t*)0x7fff001fef64 = t697;
    *(uint8_t*)0x7fff001fef63 = t698;
    *(uint8_t*)0x7fff001fef62 = t699;
    *(uint8_t*)0x7fff001fef61 = t700;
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
    *(uint8_t*)0x7fff001fef7f = t701;
    *(uint8_t*)0x7fff001fef7e = t702;
    *(uint8_t*)0x7fff001fef7d = t703;
    *(uint8_t*)0x7fff001fef7c = t704;
    *(uint8_t*)0x7fff001fef7b = t705;
    *(uint8_t*)0x7fff001fef7a = t706;
    *(uint8_t*)0x7fff001fef79 = t707;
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
    *(uint8_t*)0x7fff001fefbf = t708;
    *(uint8_t*)0x7fff001fefbe = t709;
    *(uint8_t*)0x7fff001fefbd = t710;
    *(uint8_t*)0x7fff001fefbc = t711;
    *(uint8_t*)0x7fff001fefbb = t712;
    *(uint8_t*)0x7fff001fefba = t713;
    *(uint8_t*)0x7fff001fefb9 = t714;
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

    // 0x1803eaa13: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1801e9249: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1801e925a: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x180f8617c: push rbp
    *(uint8_t*)0x7fff001fee37 = t708;
    *(uint8_t*)0x7fff001fee36 = t709;
    *(uint8_t*)0x7fff001fee35 = t710;
    *(uint8_t*)0x7fff001fee34 = t711;
    *(uint8_t*)0x7fff001fee33 = t712;
    *(uint8_t*)0x7fff001fee32 = t713;
    *(uint8_t*)0x7fff001fee31 = t714;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x180f8618b: mov qword ptr [rbp - 0x2b0], rax
    *(uint8_t*)0x7fff001feb87 = 0xc;
    *(uint8_t*)0x7fff001feb86 = 0x9b;
    *(uint8_t*)0x7fff001feb85 = 0x3;
    *(uint8_t*)0x7fff001feb84 = 0x75;
    *(uint8_t*)0x7fff001feb83 = 0x90;
    *(uint8_t*)0x7fff001feb82 = 0x21;
    *(uint8_t*)0x7fff001feb81 = 0x17;
    *(uint64_t*)0x7fff001feb80 = v2792;

    // 0x180f86197: mov qword ptr [rbp - 0x1d8], rax
    *(uint8_t*)0x7fff001fec5f = t715;
    *(uint8_t*)0x7fff001fec5e = t716;
    *(uint8_t*)0x7fff001fec5d = t717;
    *(uint8_t*)0x7fff001fec5c = t718;
    *(uint8_t*)0x7fff001fec5b = t719;
    *(uint8_t*)0x7fff001fec5a = t720;
    *(uint8_t*)0x7fff001fec59 = t721;
    *(uint64_t*)0x7fff001fec58 = v2805;

    // 0x180f861a3: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t722;
    *(uint8_t*)0x7fff001fecfe = t723;
    *(uint8_t*)0x7fff001fecfd = t724;
    *(uint8_t*)0x7fff001fecfc = t725;
    *(uint8_t*)0x7fff001fecfb = t726;
    *(uint8_t*)0x7fff001fecfa = t727;
    *(uint8_t*)0x7fff001fecf9 = t728;
    *(uint64_t*)0x7fff001fecf8 = v2818;

    // 0x180f861af: mov qword ptr [rbp - 0x360], rax
    *(uint8_t*)0x7fff001fead7 = 0x0;
    *(uint8_t*)0x7fff001fead6 = 0x0;
    *(uint8_t*)0x7fff001fead5 = 0x0;
    *(uint8_t*)0x7fff001fead4 = 0x1;
    *(uint8_t*)0x7fff001fead3 = 0x7f;
    *(uint8_t*)0x7fff001fead2 = 0xff;
    *(uint8_t*)0x7fff001fead1 = 0xb6;
    *(uint64_t*)0x7fff001fead0 = v2831;

    // 0x180f861be: mov qword ptr [rbp - 0x140], rsi
    *(uint8_t*)0x7fff001fecf7 = t729;
    *(uint8_t*)0x7fff001fecf6 = t730;
    *(uint8_t*)0x7fff001fecf5 = t731;
    *(uint8_t*)0x7fff001fecf4 = t732;
    *(uint8_t*)0x7fff001fecf3 = t733;
    *(uint8_t*)0x7fff001fecf2 = t734;
    *(uint8_t*)0x7fff001fecf1 = t735;
    *(uint64_t*)0x7fff001fecf0 = v2844;

    // 0x180f861e4: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe2397976b8d1ad4b;

    // 0x180f861fb: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xe2397976b8d1ad4c;

    // 0x180f8622a: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t736;
    *(uint8_t*)0x7fff001fed2e = t737;
    *(uint8_t*)0x7fff001fed2d = t738;
    *(uint8_t*)0x7fff001fed2c = t739;
    *(uint8_t*)0x7fff001fed2b = t740;
    *(uint8_t*)0x7fff001fed2a = t741;
    *(uint8_t*)0x7fff001fed29 = t742;
    *(uint64_t*)0x7fff001fed28 = v2933;

    // 0x180f8623b: mov qword ptr [rbp - 0x358], r12
    *(uint8_t*)0x7fff001feadf = 0x0;
    *(uint8_t*)0x7fff001feade = 0x0;
    *(uint8_t*)0x7fff001feadd = 0x7f;
    *(uint8_t*)0x7fff001feadc = 0xff;
    *(uint8_t*)0x7fff001feadb = 0x0;
    *(uint8_t*)0x7fff001feada = 0x1f;
    *(uint8_t*)0x7fff001fead9 = 0xee;
    *(uint64_t*)0x7fff001fead8 = v2673;

    // 0x180f8624a: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v2977;

    // 0x180f86259: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t743;
    *(uint8_t*)0x7fff001fed7e = t744;
    *(uint8_t*)0x7fff001fed7d = t745;
    *(uint8_t*)0x7fff001fed7c = t746;
    *(uint8_t*)0x7fff001fed7b = t747;
    *(uint8_t*)0x7fff001fed7a = t748;
    *(uint8_t*)0x7fff001fed79 = t749;
    *(uint64_t*)0x7fff001fed78 = v2990;

    // 0x180f86268: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t750;
    *(uint8_t*)0x7fff001fedf6 = t751;
    *(uint8_t*)0x7fff001fedf5 = t752;
    *(uint8_t*)0x7fff001fedf4 = t753;
    *(uint8_t*)0x7fff001fedf3 = t754;
    *(uint8_t*)0x7fff001fedf2 = t755;
    *(uint8_t*)0x7fff001fedf1 = t756;
    *(uint64_t*)0x7fff001fedf0 = v3003;

    // 0x180f8627c: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t757;
    *(uint8_t*)0x7fff001fedee = t758;
    *(uint8_t*)0x7fff001feded = t759;
    *(uint8_t*)0x7fff001fedec = t760;
    *(uint8_t*)0x7fff001fedeb = t761;
    *(uint8_t*)0x7fff001fedea = t762;
    *(uint8_t*)0x7fff001fede9 = t763;
    *(uint64_t*)0x7fff001fede8 = v3018;

    // 0x180f86288: mov qword ptr [rbp - 0x1e0], rcx
    *(uint64_t*)0x7fff001fec50 = v3031;

    // 0x180f86297: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t764;
    *(uint8_t*)0x7fff001fedfe = t765;
    *(uint8_t*)0x7fff001fedfd = t766;
    *(uint8_t*)0x7fff001fedfc = t767;
    *(uint8_t*)0x7fff001fedfb = t768;
    *(uint8_t*)0x7fff001fedfa = t769;
    *(uint8_t*)0x7fff001fedf9 = t770;
    *(uint64_t*)0x7fff001fedf8 = v3044;

    // 0x180f862a3: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = t771;
    *(uint8_t*)0x7fff001fecde = t772;
    *(uint8_t*)0x7fff001fecdd = t773;
    *(uint8_t*)0x7fff001fecdc = t774;
    *(uint8_t*)0x7fff001fecdb = t775;
    *(uint8_t*)0x7fff001fecda = t776;
    *(uint8_t*)0x7fff001fecd9 = t777;
    *(uint64_t*)0x7fff001fecd8 = v3057;

    // 0x180f862b2: mov qword ptr [rbp - 0x2a0], rcx
    *(uint8_t*)0x7fff001feb97 = 0x0;
    *(uint8_t*)0x7fff001feb96 = 0x0;
    *(uint8_t*)0x7fff001feb95 = 0x0;
    *(uint8_t*)0x7fff001feb94 = 0x0;
    *(uint8_t*)0x7fff001feb93 = 0x0;
    *(uint8_t*)0x7fff001feb92 = 0x0;
    *(uint8_t*)0x7fff001feb91 = 0x0;
    *(uint64_t*)0x7fff001feb90 = v3070;

    // 0x180f862c1: mov qword ptr [rbp - 0x2a8], rcx
    *(uint8_t*)0x7fff001feb8f = 0x0;
    *(uint8_t*)0x7fff001feb8e = 0x0;
    *(uint8_t*)0x7fff001feb8d = 0x0;
    *(uint8_t*)0x7fff001feb8c = 0x0;
    *(uint8_t*)0x7fff001feb8b = 0x0;
    *(uint8_t*)0x7fff001feb8a = 0x0;
    *(uint8_t*)0x7fff001feb89 = 0x0;
    *(uint64_t*)0x7fff001feb88 = v3083;

    // 0x180f862e0: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2857;

    // 0x180f86300: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2899;

    // 0x180f8630b: mov qword ptr [rbp - 0x160], r11
    *(uint64_t*)0x7fff001fecd0 = v3016;

    // 0x180f86323: mov qword ptr [rbp - 0xd0], r8
    *(uint64_t*)0x7fff001fed60 = v3206;

    // 0x180f86371: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v3098;

    // 0x180f8637c: cmp rdi, rcx
    *(bytes<0>*)<sym> = v3306;

    // 0x180f86383: cmp rcx, 1
    *(bytes<0>*)<sym> = 0xffffffffffffffff;

    // 0x180f8640a: mov qword ptr [rbp - 0x1d0], r9
    *(uint64_t*)0x7fff001fec60 = v3360;

    // 0x180f86433: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3454;

    // 0x180f86449: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3581;

    // 0x180f86483: mov qword ptr [rcx + rsi], r15
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v3098;

    // 0x180f8649e: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v3674;

    // 0x180f864c1: mov qword ptr [rbp - 0x168], r12
    *(uint64_t*)0x7fff001fecc8 = v3122;

    // 0x180f864e8: cmp rbx, rdi
    *(bytes<0>*)<sym> = 0x830a3db6edd65c44;

    // 0x180f864ef: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3761;

    // 0x180f8650a: mov qword ptr [rbp - 0x128], r10
    *(uint8_t*)0x7fff001fed0f = t778;
    *(uint8_t*)0x7fff001fed0e = t779;
    *(uint8_t*)0x7fff001fed0d = t780;
    *(uint8_t*)0x7fff001fed0c = t781;
    *(uint8_t*)0x7fff001fed0b = t782;
    *(uint8_t*)0x7fff001fed0a = t783;
    *(uint8_t*)0x7fff001fed09 = t784;
    *(uint64_t*)0x7fff001fed08 = v3780;

    // 0x180f8651f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t785;
    *(uint8_t*)0x7fff001fed06 = t786;
    *(uint8_t*)0x7fff001fed05 = t787;
    *(uint8_t*)0x7fff001fed04 = t788;
    *(uint8_t*)0x7fff001fed03 = t789;
    *(uint8_t*)0x7fff001fed02 = t790;
    *(uint8_t*)0x7fff001fed01 = t791;
    *(uint64_t*)0x7fff001fed00 = v3809;

    // 0x180f86526: cmp rdi, r10
    *(bytes<0>*)<sym> = t792;

    // 0x180f86529: adc r8d, 0
    *(bytes<0>*)<sym> = t793;

    // 0x180f86587: mov qword ptr [rbp - 0x238], r15
    *(uint64_t*)0x7fff001febf8 = v3703;

    // 0x180f86592: mov qword ptr [rbp - 0x250], r9
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x0;
    *(uint8_t*)0x7fff001febe4 = 0x0;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x0;
    *(uint8_t*)0x7fff001febe1 = 0x0;
    *(uint64_t*)0x7fff001febe0 = v3711;

    // 0x180f865d0: mov qword ptr [rbp - 0x1c8], r10
    *(uint8_t*)0x7fff001fec6f = 0x0;
    *(uint8_t*)0x7fff001fec6e = 0x0;
    *(uint8_t*)0x7fff001fec6d = 0x0;
    *(uint8_t*)0x7fff001fec6c = 0x0;
    *(uint8_t*)0x7fff001fec6b = 0x0;
    *(uint8_t*)0x7fff001fec6a = 0x0;
    *(uint8_t*)0x7fff001fec69 = 0x0;
    *(uint64_t*)0x7fff001fec68 = v3933;

    // 0x180f865e7: mov qword ptr [rbp - 0x170], r8
    *(uint64_t*)0x7fff001fecc0 = v4072;

    // 0x180f86602: mov qword ptr [rbp - 0x148], r10
    *(uint64_t*)0x7fff001fece8 = v4106;

    // 0x180f8660f: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86618: mov qword ptr [rbp - 0xb0], r8
    *(uint64_t*)0x7fff001fed80 = v4099;

    // 0x180f86625: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86641: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001feac8 = v4204;

    // 0x180f8668d: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4280;

    // 0x180f866c5: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4336;

    // 0x180f86700: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4392;

    // 0x180f8673b: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4448;

    // 0x180f86776: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v4504;

    // 0x180f867b1: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v4560;

    // 0x180f86849: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86852: cmp rsi, qword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = v4727;

    // 0x180f86898: mov r10d, r9d
    *(bytes<0>*)<sym> = t794;

    // 0x180f8689b: and r10d, r13d
    *(bytes<0>*)<sym> = t795;

    // 0x180f8689e: lea ecx, [r9 + 8]
    *(bytes<0>*)<sym> = t796;

    // 0x180f868a2: and ecx, r13d
    *(bytes<0>*)<sym> = t797;

    // 0x180f868af: mov r9d, r15d
    *(bytes<0>*)<sym> = t798;

    // 0x180f868b2: and r9d, r13d
    *(bytes<0>*)<sym> = t799;

    // 0x180f868b5: cmp ecx, r10d
    *(bytes<0>*)<sym> = t800;

    // 0x180f868b8: mov dword ptr [rbp - 0x1b0], r10d
    *(uint8_t*)0x7fff001fec83 = t801;
    *(uint8_t*)0x7fff001fec82 = t802;
    *(uint8_t*)0x7fff001fec81 = t803;
    *(uint32_t*)0x7fff001fec80 = v4866;

    // 0x180f868bf: mov edx, r15d
    *(bytes<0>*)<sym> = t798;

    // 0x180f868c2: mov qword ptr [rbp - 0x18], r15
    *(uint8_t*)0x7fff001fee1f = t804;
    *(uint8_t*)0x7fff001fee1e = t805;
    *(uint8_t*)0x7fff001fee1d = t806;
    *(uint8_t*)0x7fff001fee1c = t807;
    *(uint8_t*)0x7fff001fee1b = t808;
    *(uint8_t*)0x7fff001fee1a = t809;
    *(uint8_t*)0x7fff001fee19 = t810;
    *(uint64_t*)0x7fff001fee18 = v4889;

    // 0x180f868c6: adc edx, 0
    *(bytes<0>*)<sym> = t811;

    // 0x180f868d3: mov qword ptr [rdi + rax], rsi
    *(uint64_t*)0x7fff001feac8 = v4853;

    // 0x180f868e0: and eax, r13d
    *(bytes<0>*)<sym> = t812;

    // 0x180f868e6: mov qword ptr [rbp - 0x20], r11
    *(uint8_t*)0x7fff001fee17 = t813;
    *(uint8_t*)0x7fff001fee16 = t814;
    *(uint8_t*)0x7fff001fee15 = t815;
    *(uint8_t*)0x7fff001fee14 = t816;
    *(uint8_t*)0x7fff001fee13 = t817;
    *(uint8_t*)0x7fff001fee12 = t818;
    *(uint8_t*)0x7fff001fee11 = t819;
    *(uint64_t*)0x7fff001fee10 = v4887;

    // 0x180f868f1: cmp eax, r9d
    *(bytes<0>*)<sym> = t820;

    // 0x180f868f4: mov dword ptr [rbp - 0x30], r9d
    *(uint8_t*)0x7fff001fee03 = t821;
    *(uint8_t*)0x7fff001fee02 = t822;
    *(uint8_t*)0x7fff001fee01 = t823;
    *(uint32_t*)0x7fff001fee00 = v4899;

    // 0x180f868f8: mov eax, edx
    *(bytes<0>*)<sym> = t824;

    // 0x180f86901: movzx eax, ax
    *(bytes<0>*)<sym> = t825;
    *(bytes<0>*)<sym> = t826;

    // 0x180f86937: add esi, 0xc
    *(bytes<0>*)<sym> = t827;

    // 0x180f8693a: and esi, r13d
    *(bytes<0>*)<sym> = t828;

    // 0x180f8693d: cmp esi, r10d
    *(bytes<0>*)<sym> = t829;

    // 0x180f86943: mov esi, r15d
    *(bytes<0>*)<sym> = t798;

    // 0x180f86946: adc esi, 0
    *(bytes<0>*)<sym> = t830;

    // 0x180f86952: and edi, r13d
    *(bytes<0>*)<sym> = t831;

    // 0x180f86955: cmp edi, r9d
    *(bytes<0>*)<sym> = t832;

    // 0x180f86958: mov esi, r14d
    *(bytes<0>*)<sym> = t833;

    // 0x180f8695e: mov qword ptr [rbp - 0x1c0], r14
    *(uint8_t*)0x7fff001fec77 = t834;
    *(uint8_t*)0x7fff001fec76 = t835;
    *(uint8_t*)0x7fff001fec75 = t836;
    *(uint8_t*)0x7fff001fec74 = t837;
    *(uint8_t*)0x7fff001fec73 = t838;
    *(uint8_t*)0x7fff001fec72 = t839;
    *(uint8_t*)0x7fff001fec71 = t840;
    *(uint64_t*)0x7fff001fec70 = v5022;

    // 0x180f8696c: movzx eax, si
    *(bytes<0>*)<sym> = t841;
    *(bytes<0>*)<sym> = t842;

    // 0x180f86979: mov qword ptr [rbp - 0x88], rbx
    *(uint8_t*)0x7fff001fedaf = t843;
    *(uint8_t*)0x7fff001fedae = t844;
    *(uint8_t*)0x7fff001fedad = t845;
    *(uint8_t*)0x7fff001fedac = t846;
    *(uint8_t*)0x7fff001fedab = t847;
    *(uint8_t*)0x7fff001fedaa = t848;
    *(uint8_t*)0x7fff001feda9 = t849;
    *(uint64_t*)0x7fff001feda8 = v5212;

    // 0x180f869a4: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t850;
    *(uint8_t*)0x7fff001fedb6 = t851;
    *(uint8_t*)0x7fff001fedb5 = t852;
    *(uint8_t*)0x7fff001fedb4 = t853;
    *(uint8_t*)0x7fff001fedb3 = t854;
    *(uint8_t*)0x7fff001fedb2 = t855;
    *(uint8_t*)0x7fff001fedb1 = t856;
    *(uint64_t*)0x7fff001fedb0 = v5273;

    // 0x180f869ab: mov qword ptr [rbp - 0x1a8], r8
    *(uint64_t*)0x7fff001fec88 = v4264;

    // 0x180f869ed: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f869f3: cmp edi, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86a10: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5446;

    // 0x180f86a16: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86a1c: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x8701;

    // 0x180f86a2d: mov qword ptr [rbp - 0x110], r8
    *(uint64_t*)0x7fff001fed20 = v5507;

    // 0x180f86a38: lea r9d, [rbx + 0x10]
    *(bytes<0>*)<sym> = t857;

    // 0x180f86a3c: and r9d, r13d
    *(bytes<0>*)<sym> = t858;

    // 0x180f86a41: cmp r9d, 0x10
    *(bytes<0>*)<sym> = t859;

    // 0x180f86a4c: lea ecx, [rax + r11]
    *(bytes<0>*)<sym> = t860;

    // 0x180f86a59: and esi, r13d
    *(bytes<0>*)<sym> = t861;

    // 0x180f86a66: mov qword ptr [rbp - 0x248], rdi
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0xfd;
    *(uint8_t*)0x7fff001febea = 0xd6;
    *(uint8_t*)0x7fff001febe9 = 0x67;
    *(uint64_t*)0x7fff001febe8 = v5586;

    // 0x180f86a83: cmp edx, esi
    *(bytes<0>*)<sym> = t862;

    // 0x180f86a8c: mov dword ptr [rbp - 0x120], edx
    *(uint32_t*)0x7fff001fed10 = 0x229983e;

    // 0x180f86a92: mov edx, r11d
    *(bytes<0>*)<sym> = t863;

    // 0x180f86a95: sub edx, edi
    *(bytes<0>*)<sym> = t864;

    // 0x180f86a97: mov qword ptr [rbp - 0x218], rdx
    *(uint8_t*)0x7fff001fec1f = t865;
    *(uint8_t*)0x7fff001fec1e = t866;
    *(uint8_t*)0x7fff001fec1d = t867;
    *(uint8_t*)0x7fff001fec1c = t868;
    *(uint8_t*)0x7fff001fec1b = t869;
    *(uint8_t*)0x7fff001fec1a = t870;
    *(uint8_t*)0x7fff001fec19 = t871;
    *(uint64_t*)0x7fff001fec18 = v5662;

    // 0x180f86a9e: lea esi, [rdx + rax]
    *(bytes<0>*)<sym> = t872;

    // 0x180f86aa1: and esi, r13d
    *(bytes<0>*)<sym> = t873;

    // 0x180f86aa6: cmp esi, r8d
    *(bytes<0>*)<sym> = t874;

    // 0x180f86aad: and edi, eax
    *(bytes<0>*)<sym> = t875;

    // 0x180f86aaf: or edi, ecx
    *(bytes<0>*)<sym> = t876;

    // 0x180f86ab1: add edi, r10d
    *(bytes<0>*)<sym> = t877;

    // 0x180f86ac8: mov qword ptr [rbp - 0x228], r9
    *(uint8_t*)0x7fff001fec0f = t878;
    *(uint8_t*)0x7fff001fec0e = t879;
    *(uint8_t*)0x7fff001fec0d = t880;
    *(uint8_t*)0x7fff001fec0c = t881;
    *(uint8_t*)0x7fff001fec0b = t882;
    *(uint8_t*)0x7fff001fec0a = t883;
    *(uint8_t*)0x7fff001fec09 = t884;
    *(uint64_t*)0x7fff001fec08 = v5750;

    // 0x180f86ad2: mov r8d, esi
    *(bytes<0>*)<sym> = t885;

    // 0x180f86ad5: shr r8d, 2
    *(bytes<0>*)<sym> = t886;

    // 0x180f86ade: and r8d, edx
    *(bytes<0>*)<sym> = t887;

    // 0x180f86ae1: mov eax, esi
    *(bytes<0>*)<sym> = t885;

    // 0x180f86ae3: shr eax, 0xe
    *(bytes<0>*)<sym> = t888;

    // 0x180f86ae6: and eax, edx
    *(bytes<0>*)<sym> = t889;

    // 0x180f86ae8: imul r11d, eax, 0xe81
    *(bytes<0>*)<sym> = t890;

    // 0x180f86af2: mov dword ptr [rbp - 0xc4], eax
    *(uint8_t*)0x7fff001fed6f = t891;
    *(uint8_t*)0x7fff001fed6e = t892;
    *(uint8_t*)0x7fff001fed6d = t893;
    *(uint8_t*)0x7fff001fed6c = t894;
    *(uint32_t*)0x7fff001fed6c = v5802;

    // 0x180f86afb: shl eax, 0xc
    *(bytes<0>*)<sym> = t895;

    // 0x180f86b01: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t896;
    *(uint8_t*)0x7fff001fed4e = t897;
    *(uint8_t*)0x7fff001fed4d = t898;
    *(uint8_t*)0x7fff001fed4c = t899;
    *(uint8_t*)0x7fff001fed4b = t900;
    *(uint8_t*)0x7fff001fed4a = t901;
    *(uint8_t*)0x7fff001fed49 = t902;
    *(uint64_t*)0x7fff001fed48 = v5827;

    // 0x180f86b08: imul esi, r8d, 0x5db
    *(bytes<0>*)<sym> = t903;

    // 0x180f86b11: shl edi, 0xc
    *(bytes<0>*)<sym> = t904;

    // 0x180f86b14: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t905;
    *(uint8_t*)0x7fff001fed8e = t906;
    *(uint8_t*)0x7fff001fed8d = t907;
    *(uint8_t*)0x7fff001fed8c = t908;
    *(uint8_t*)0x7fff001fed8b = t909;
    *(uint8_t*)0x7fff001fed8a = t910;
    *(uint8_t*)0x7fff001fed89 = t911;
    *(uint64_t*)0x7fff001fed88 = v5855;

    // 0x180f86b1b: imul eax, r8d, 0xe81
    *(bytes<0>*)<sym> = t912;

    // 0x180f86b22: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t913;
    *(uint8_t*)0x7fff001feda6 = t914;
    *(uint8_t*)0x7fff001feda5 = t915;
    *(uint8_t*)0x7fff001feda4 = t916;
    *(uint8_t*)0x7fff001feda3 = t917;
    *(uint8_t*)0x7fff001feda2 = t918;
    *(uint8_t*)0x7fff001feda1 = t919;
    *(uint64_t*)0x7fff001feda0 = v5874;

    // 0x180f86b29: mov dword ptr [rbp - 0x230], r8d
    *(uint8_t*)0x7fff001fec03 = t920;
    *(uint8_t*)0x7fff001fec02 = t921;
    *(uint8_t*)0x7fff001fec01 = t922;
    *(uint32_t*)0x7fff001fec00 = v5783;

    // 0x180f86b30: add edx, eax
    *(bytes<0>*)<sym> = t923;

    // 0x180f86b34: add edx, edi
    *(bytes<0>*)<sym> = t924;

    // 0x180f86b36: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = t925;
    *(uint8_t*)0x7fff001fed46 = t926;
    *(uint8_t*)0x7fff001fed45 = t927;
    *(uint8_t*)0x7fff001fed44 = t928;
    *(uint8_t*)0x7fff001fed43 = t929;
    *(uint8_t*)0x7fff001fed42 = t930;
    *(uint8_t*)0x7fff001fed41 = t931;
    *(uint64_t*)0x7fff001fed40 = v5908;

    // 0x180f86b61: mov qword ptr [rbp - 0x220], rax
    *(uint8_t*)0x7fff001fec17 = t932;
    *(uint8_t*)0x7fff001fec16 = t933;
    *(uint8_t*)0x7fff001fec15 = t934;
    *(uint8_t*)0x7fff001fec14 = t935;
    *(uint8_t*)0x7fff001fec13 = t936;
    *(uint8_t*)0x7fff001fec12 = t937;
    *(uint8_t*)0x7fff001fec11 = t938;
    *(uint64_t*)0x7fff001fec10 = v5968;

    // 0x180f86b6e: and ecx, r9d
    *(bytes<0>*)<sym> = t939;

    // 0x180f86b73: and eax, r9d
    *(bytes<0>*)<sym> = t940;

    // 0x180f86b7f: and r15d, r9d
    *(bytes<0>*)<sym> = t941;

    // 0x180f86b82: and edi, r9d
    *(bytes<0>*)<sym> = t941;

    // 0x180f86b87: and edx, r9d
    *(bytes<0>*)<sym> = t941;

    // 0x180f86b93: and r12d, 0x3630a
    *(bytes<0>*)<sym> = t942;

    // 0x180f86b9a: add r12d, r12d
    *(bytes<0>*)<sym> = t943;

    // 0x180f86b9d: lea r9d, [rbx + 0x7630a]
    *(bytes<0>*)<sym> = t944;

    // 0x180f86ba4: and r9d, r13d
    *(bytes<0>*)<sym> = t945;

    // 0x180f86ba7: neg r12d
    *(bytes<0>*)<sym> = t946;

    // 0x180f86bb1: cmp edi, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86bb9: lea r15d, [rbx + r12]
    *(bytes<0>*)<sym> = t947;

    // 0x180f86bbd: add r15d, 0x7630a
    *(bytes<0>*)<sym> = t948;

    // 0x180f86bc4: cmp edi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86bcb: imul edi, r14d, 0x5db
    *(bytes<0>*)<sym> = t949;

    // 0x180f86bd2: imul ebx, r8d, 0xfb2
    *(bytes<0>*)<sym> = t950;

    // 0x180f86bd9: add ebx, edi
    *(bytes<0>*)<sym> = t951;

    // 0x180f86bec: and edi, r8d
    *(bytes<0>*)<sym> = t952;

    // 0x180f86bef: mov qword ptr [rbp - 0x240], rdi
    *(uint8_t*)0x7fff001febf7 = t953;
    *(uint8_t*)0x7fff001febf6 = t954;
    *(uint8_t*)0x7fff001febf5 = t955;
    *(uint8_t*)0x7fff001febf4 = t956;
    *(uint8_t*)0x7fff001febf3 = t957;
    *(uint8_t*)0x7fff001febf2 = t958;
    *(uint8_t*)0x7fff001febf1 = t959;
    *(uint64_t*)0x7fff001febf0 = v6160;

    // 0x180f86bf6: imul edi, edi, 0xe81
    *(bytes<0>*)<sym> = t960;

    // 0x180f86bfc: add edi, ebx
    *(bytes<0>*)<sym> = t961;

    // 0x180f86bfe: shr r11d, 0xc
    *(bytes<0>*)<sym> = t962;

    // 0x180f86c02: shr esi, 0xc
    *(bytes<0>*)<sym> = t963;

    // 0x180f86c05: add esi, r11d
    *(bytes<0>*)<sym> = t964;

    // 0x180f86c08: add esi, edi
    *(bytes<0>*)<sym> = t965;

    // 0x180f86c0a: mov qword ptr [rbp - 0x198], rax
    *(uint8_t*)0x7fff001fec9f = t966;
    *(uint8_t*)0x7fff001fec9e = t967;
    *(uint8_t*)0x7fff001fec9d = t968;
    *(uint8_t*)0x7fff001fec9c = t969;
    *(uint8_t*)0x7fff001fec9b = t970;
    *(uint8_t*)0x7fff001fec9a = t971;
    *(uint8_t*)0x7fff001fec99 = t972;
    *(uint64_t*)0x7fff001fec98 = v5996;

    // 0x180f86c13: shr edi, 0x13
    *(bytes<0>*)<sym> = t973;

    // 0x180f86c19: cmp dword ptr [rbp - 0x90], ecx
    *(bytes<0>*)<sym> = t974;

    // 0x180f86c23: cmp eax, ecx
    *(bytes<0>*)<sym> = t975;

    // 0x180f86c25: adc r8d, esi
    *(bytes<0>*)<sym> = t976;

    // 0x180f86c2b: mov qword ptr [rbp - 0x1b8], r8
    *(uint8_t*)0x7fff001fec7f = t977;
    *(uint8_t*)0x7fff001fec7e = t978;
    *(uint8_t*)0x7fff001fec7d = t979;
    *(uint8_t*)0x7fff001fec7c = t980;
    *(uint8_t*)0x7fff001fec7b = t981;
    *(uint8_t*)0x7fff001fec7a = t982;
    *(uint8_t*)0x7fff001fec79 = t983;
    *(uint64_t*)0x7fff001fec78 = v6273;

    // 0x180f86c32: shl ecx, 5
    *(bytes<0>*)<sym> = t984;

    // 0x180f86c35: or ecx, edi
    *(bytes<0>*)<sym> = t985;

    // 0x180f86c39: shr esi, 0x12
    *(bytes<0>*)<sym> = t986;

    // 0x180f86c3f: shl edi, 6
    *(bytes<0>*)<sym> = t987;

    // 0x180f86c42: or edi, esi
    *(bytes<0>*)<sym> = t988;

    // 0x180f86c51: shr esi, 0x12
    *(bytes<0>*)<sym> = t989;

    // 0x180f86c58: lea esi, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t990;

    // 0x180f86c5b: and esi, 0x76b
    *(bytes<0>*)<sym> = t991;

    // 0x180f86c66: and r15d, eax
    *(bytes<0>*)<sym> = t992;

    // 0x180f86c69: mov qword ptr [rbp - 0x188], r15
    *(uint8_t*)0x7fff001fecaf = t993;
    *(uint8_t*)0x7fff001fecae = t994;
    *(uint8_t*)0x7fff001fecad = t995;
    *(uint8_t*)0x7fff001fecac = t996;
    *(uint8_t*)0x7fff001fecab = t997;
    *(uint8_t*)0x7fff001fecaa = t998;
    *(uint8_t*)0x7fff001feca9 = t999;
    *(uint64_t*)0x7fff001feca8 = v6388;

    // 0x180f86c70: cmp r9d, r15d
    *(bytes<0>*)<sym> = t1000;

    // 0x180f86c77: cmp r9d, edx
    *(bytes<0>*)<sym> = t1001;

    // 0x180f86c7e: sub r13d, esi
    *(bytes<0>*)<sym> = t1002;

    // 0x180f86c81: shl r13d, 0x13
    *(bytes<0>*)<sym> = t1003;

    // 0x180f86c85: mov qword ptr [rbp - 0x180], r13
    *(uint8_t*)0x7fff001fecb7 = t1004;
    *(uint8_t*)0x7fff001fecb6 = t1005;
    *(uint8_t*)0x7fff001fecb5 = t1006;
    *(uint8_t*)0x7fff001fecb4 = t1007;
    *(uint8_t*)0x7fff001fecb3 = t1008;
    *(uint8_t*)0x7fff001fecb2 = t1009;
    *(uint8_t*)0x7fff001fecb1 = t1010;
    *(uint64_t*)0x7fff001fecb0 = v6448;

    // 0x180f86c8c: lea eax, [r14 + 0x14]
    *(bytes<0>*)<sym> = t1011;

    // 0x180f86c98: and eax, esi
    *(bytes<0>*)<sym> = t1012;

    // 0x180f86ca1: cmp eax, r14d
    *(bytes<0>*)<sym> = t1013;

    // 0x180f86cab: mov eax, r13d
    *(bytes<0>*)<sym> = t1014;

    // 0x180f86cae: adc eax, 0
    *(bytes<0>*)<sym> = t1015;

    // 0x180f86cba: and ecx, esi
    *(bytes<0>*)<sym> = t1016;

    // 0x180f86cbc: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1017;

    // 0x180f86cc6: mov eax, r12d
    *(bytes<0>*)<sym> = t1018;

    // 0x180f86ccd: movzx eax, ax
    *(bytes<0>*)<sym> = t1019;
    *(bytes<0>*)<sym> = t1020;

    // 0x180f86ce7: mov qword ptr [rbp - 0x210], rdx
    *(uint8_t*)0x7fff001fec27 = t1021;
    *(uint8_t*)0x7fff001fec26 = t1022;
    *(uint8_t*)0x7fff001fec25 = t1023;
    *(uint8_t*)0x7fff001fec24 = t1024;
    *(uint8_t*)0x7fff001fec23 = t1025;
    *(uint8_t*)0x7fff001fec22 = t1026;
    *(uint8_t*)0x7fff001fec21 = t1027;
    *(uint64_t*)0x7fff001fec20 = v6572;

    // 0x180f86d3a: mov qword ptr [rbp - 0x208], rdi
    *(uint8_t*)0x7fff001fec2f = t1028;
    *(uint8_t*)0x7fff001fec2e = t1029;
    *(uint8_t*)0x7fff001fec2d = t1030;
    *(uint8_t*)0x7fff001fec2c = t1031;
    *(uint8_t*)0x7fff001fec2b = t1032;
    *(uint8_t*)0x7fff001fec2a = t1033;
    *(uint8_t*)0x7fff001fec29 = t1034;
    *(uint64_t*)0x7fff001fec28 = v6682;

    // 0x180f86d6f: cmp eax, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86d85: cmp eax, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86d97: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v6820;

    // 0x180f86d9e: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86da5: cmp r11d, edi
    *(bytes<0>*)<sym> = 0x6634a;

    // 0x180f86db4: lea edx, [r15 + 0x18]
    *(bytes<0>*)<sym> = t1035;

    // 0x180f86dbd: and edx, esi
    *(bytes<0>*)<sym> = t1036;

    // 0x180f86dbf: cmp edx, r14d
    *(bytes<0>*)<sym> = t1037;

    // 0x180f86dc2: mov eax, r13d
    *(bytes<0>*)<sym> = t1014;

    // 0x180f86dc5: adc eax, 0
    *(bytes<0>*)<sym> = t1038;

    // 0x180f86dd1: and ecx, esi
    *(bytes<0>*)<sym> = t1039;

    // 0x180f86dd3: cmp ecx, dword ptr [rbp - 0x30]
    *(bytes<0>*)<sym> = t1040;

    // 0x180f86de8: mov ecx, r12d
    *(bytes<0>*)<sym> = t1018;

    // 0x180f86dfe: movzx eax, cx
    *(bytes<0>*)<sym> = t1041;
    *(bytes<0>*)<sym> = t1042;

    // 0x180f86e15: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = t1043;
    *(uint8_t*)0x7fff001fec86 = t1044;
    *(uint8_t*)0x7fff001fec85 = t1045;
    *(uint8_t*)0x7fff001fec84 = t1046;
    *(uint8_t*)0x7fff001fec83 = t1047;
    *(uint8_t*)0x7fff001fec82 = t1048;
    *(uint8_t*)0x7fff001fec81 = t1049;
    *(uint64_t*)0x7fff001fec80 = v6998;

    // 0x180f86e2a: mov qword ptr [rbp - 0x1a8], rsi
    *(uint8_t*)0x7fff001fec8f = t1050;
    *(uint8_t*)0x7fff001fec8e = t1051;
    *(uint8_t*)0x7fff001fec8d = t1052;
    *(uint8_t*)0x7fff001fec8c = t1053;
    *(uint8_t*)0x7fff001fec8b = t1054;
    *(uint8_t*)0x7fff001fec8a = t1055;
    *(uint8_t*)0x7fff001fec89 = t1056;
    *(uint64_t*)0x7fff001fec88 = v7026;

    // 0x180f86e35: mov r12d, edx
    *(bytes<0>*)<sym> = t1057;

    // 0x180f86e38: shr r12d, 2
    *(bytes<0>*)<sym> = t1058;

    // 0x180f86e41: and r12d, eax
    *(bytes<0>*)<sym> = t1059;

    // 0x180f86e44: mov ebx, edx
    *(bytes<0>*)<sym> = t1057;

    // 0x180f86e46: shr ebx, 0xe
    *(bytes<0>*)<sym> = t1060;

    // 0x180f86e49: and ebx, eax
    *(bytes<0>*)<sym> = t1061;

    // 0x180f86e4b: imul r14d, ebx, 0xe81
    *(bytes<0>*)<sym> = t1062;

    // 0x180f86e52: mov dword ptr [rbp - 0x80], ebx
    *(uint8_t*)0x7fff001fedb3 = t1063;
    *(uint8_t*)0x7fff001fedb2 = t1064;
    *(uint8_t*)0x7fff001fedb1 = t1065;
    *(uint32_t*)0x7fff001fedb0 = v7075;

    // 0x180f86e58: shl eax, 0xc
    *(bytes<0>*)<sym> = t1066;

    // 0x180f86e5b: imul edx, r12d, 0x5db
    *(bytes<0>*)<sym> = t1067;

    // 0x180f86e62: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t1068;
    *(uint8_t*)0x7fff001fee06 = t1069;
    *(uint8_t*)0x7fff001fee05 = t1070;
    *(uint8_t*)0x7fff001fee04 = t1071;
    *(uint8_t*)0x7fff001fee03 = t1072;
    *(uint8_t*)0x7fff001fee02 = t1073;
    *(uint8_t*)0x7fff001fee01 = t1074;
    *(uint64_t*)0x7fff001fee00 = v7106;

    // 0x180f86e66: shl edx, 0xc
    *(bytes<0>*)<sym> = t1075;

    // 0x180f86e69: imul esi, r12d, 0xe81
    *(bytes<0>*)<sym> = t1076;

    // 0x180f86e70: mov dword ptr [rbp - 0x1a0], esi
    *(uint8_t*)0x7fff001fec93 = t1077;
    *(uint8_t*)0x7fff001fec92 = t1078;
    *(uint8_t*)0x7fff001fec91 = t1079;
    *(uint32_t*)0x7fff001fec90 = v7129;

    // 0x180f86e76: mov dword ptr [rbp - 0x78], r12d
    *(uint8_t*)0x7fff001fedbb = t1080;
    *(uint8_t*)0x7fff001fedba = t1081;
    *(uint8_t*)0x7fff001fedb9 = t1082;
    *(uint32_t*)0x7fff001fedb8 = v7056;

    // 0x180f86e7a: add edx, esi
    *(bytes<0>*)<sym> = t1083;

    // 0x180f86e7f: add edx, eax
    *(bytes<0>*)<sym> = t1084;

    // 0x180f86e81: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t1085;
    *(uint8_t*)0x7fff001fedae = t1086;
    *(uint8_t*)0x7fff001fedad = t1087;
    *(uint8_t*)0x7fff001fedac = t1088;
    *(uint8_t*)0x7fff001fedab = t1089;
    *(uint8_t*)0x7fff001fedaa = t1090;
    *(uint8_t*)0x7fff001feda9 = t1091;
    *(uint64_t*)0x7fff001feda8 = v7160;

    // 0x180f86ea1: and r11d, edi
    *(bytes<0>*)<sym> = t1092;

    // 0x180f86ea7: and r13d, edi
    *(bytes<0>*)<sym> = t1093;

    // 0x180f86eb1: and eax, edx
    *(bytes<0>*)<sym> = t1094;

    // 0x180f86eb3: and r15d, edx
    *(bytes<0>*)<sym> = t1094;

    // 0x180f86eb9: and r9d, edx
    *(bytes<0>*)<sym> = t1094;

    // 0x180f86ec4: and edi, 0x34d47
    *(bytes<0>*)<sym> = t1095;

    // 0x180f86eca: add edi, edi
    *(bytes<0>*)<sym> = t1096;

    // 0x180f86ed1: add edx, r8d
    *(bytes<0>*)<sym> = t1097;

    // 0x180f86ed4: and edx, esi
    *(bytes<0>*)<sym> = t1098;

    // 0x180f86ed6: mov dword ptr [rbp - 0x190], edx
    *(uint8_t*)0x7fff001feca3 = t1099;
    *(uint8_t*)0x7fff001feca2 = t1100;
    *(uint8_t*)0x7fff001feca1 = t1101;
    *(uint32_t*)0x7fff001feca0 = v7292;

    // 0x180f86edc: neg edi
    *(bytes<0>*)<sym> = t1102;

    // 0x180f86ee3: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86eea: imul eax, r12d, 0xfb2
    *(bytes<0>*)<sym> = t1103;

    // 0x180f86ef1: imul edx, ebx, 0x5db
    *(bytes<0>*)<sym> = t1104;

    // 0x180f86ef7: add edx, eax
    *(bytes<0>*)<sym> = t1105;

    // 0x180f86eff: shr ebx, 0x13
    *(bytes<0>*)<sym> = t1106;

    // 0x180f86f02: shr r14d, 0xc
    *(bytes<0>*)<sym> = t1107;

    // 0x180f86f13: and eax, ecx
    *(bytes<0>*)<sym> = t1108;

    // 0x180f86f15: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t1109;
    *(uint8_t*)0x7fff001fedee = t1110;
    *(uint8_t*)0x7fff001feded = t1111;
    *(uint8_t*)0x7fff001fedec = t1112;
    *(uint8_t*)0x7fff001fedeb = t1113;
    *(uint8_t*)0x7fff001fedea = t1114;
    *(uint8_t*)0x7fff001fede9 = t1115;
    *(uint64_t*)0x7fff001fede8 = v7392;

    // 0x180f86f1d: shr r13d, 0xc
    *(bytes<0>*)<sym> = t1116;

    // 0x180f86f21: imul eax, eax, 0xe81
    *(bytes<0>*)<sym> = t1117;

    // 0x180f86f29: cmp dword ptr [rbp - 0x1a0], r11d
    *(bytes<0>*)<sym> = t1118;

    // 0x180f86f33: add eax, edx
    *(bytes<0>*)<sym> = t1119;

    // 0x180f86f35: add r13d, r14d
    *(bytes<0>*)<sym> = t1120;

    // 0x180f86f38: add r13d, eax
    *(bytes<0>*)<sym> = t1121;

    // 0x180f86f3b: mov qword ptr [rbp - 0x110], r12
    *(uint8_t*)0x7fff001fed27 = t1122;
    *(uint8_t*)0x7fff001fed26 = t1123;
    *(uint8_t*)0x7fff001fed25 = t1124;
    *(uint8_t*)0x7fff001fed24 = t1125;
    *(uint8_t*)0x7fff001fed23 = t1126;
    *(uint8_t*)0x7fff001fed22 = t1127;
    *(uint8_t*)0x7fff001fed21 = t1128;
    *(uint64_t*)0x7fff001fed20 = v7362;

    // 0x180f86f42: cmp r12d, r11d
    *(bytes<0>*)<sym> = t1129;

    // 0x180f86f45: adc r13d, ecx
    *(bytes<0>*)<sym> = t1130;

    // 0x180f86f4b: mov qword ptr [rbp - 0x30], r13
    *(uint8_t*)0x7fff001fee07 = t1131;
    *(uint8_t*)0x7fff001fee06 = t1132;
    *(uint8_t*)0x7fff001fee05 = t1133;
    *(uint8_t*)0x7fff001fee04 = t1134;
    *(uint8_t*)0x7fff001fee03 = t1135;
    *(uint8_t*)0x7fff001fee02 = t1136;
    *(uint8_t*)0x7fff001fee01 = t1137;
    *(uint64_t*)0x7fff001fee00 = v7489;

    // 0x180f86f4f: shl eax, 5
    *(bytes<0>*)<sym> = t1138;

    // 0x180f86f52: or eax, ebx
    *(bytes<0>*)<sym> = t1139;

    // 0x180f86f57: shr ecx, 0x12
    *(bytes<0>*)<sym> = t1140;

    // 0x180f86f5d: shl edx, 6
    *(bytes<0>*)<sym> = t1141;

    // 0x180f86f60: or edx, ecx
    *(bytes<0>*)<sym> = t1142;

    // 0x180f86f72: shr eax, 0x12
    *(bytes<0>*)<sym> = t1143;

    // 0x180f86f75: cmp r15d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f86f7c: lea ecx, [r8 + rdi]
    *(bytes<0>*)<sym> = t1144;

    // 0x180f86f80: add ecx, 0x74d47
    *(bytes<0>*)<sym> = t1145;

    // 0x180f86f8b: and ecx, edx
    *(bytes<0>*)<sym> = t1146;

    // 0x180f86f8d: mov qword ptr [rbp - 0x1a0], rcx
    *(uint8_t*)0x7fff001fec97 = t1147;
    *(uint8_t*)0x7fff001fec96 = t1148;
    *(uint8_t*)0x7fff001fec95 = t1149;
    *(uint8_t*)0x7fff001fec94 = t1150;
    *(uint8_t*)0x7fff001fec93 = t1151;
    *(uint8_t*)0x7fff001fec92 = t1152;
    *(uint8_t*)0x7fff001fec91 = t1153;
    *(uint64_t*)0x7fff001fec90 = v7627;

    // 0x180f86f94: lea eax, [rax + rsi*2]
    *(bytes<0>*)<sym> = t1154;

    // 0x180f86f97: and eax, 0x13fd
    *(bytes<0>*)<sym> = t1155;

    // 0x180f86fa2: cmp edx, ecx
    *(bytes<0>*)<sym> = t1156;

    // 0x180f86fad: cmp edx, ecx
    *(bytes<0>*)<sym> = t1157;

    // 0x180f86fb3: sub esi, eax
    *(bytes<0>*)<sym> = t1158;

    // 0x180f86fb5: shl esi, 0x13
    *(bytes<0>*)<sym> = t1159;

    // 0x180f86fb8: mov qword ptr [rbp - 0x190], rsi
    *(uint8_t*)0x7fff001feca7 = t1160;
    *(uint8_t*)0x7fff001feca6 = t1161;
    *(uint8_t*)0x7fff001feca5 = t1162;
    *(uint8_t*)0x7fff001feca4 = t1163;
    *(uint8_t*)0x7fff001feca3 = t1164;
    *(uint8_t*)0x7fff001feca2 = t1165;
    *(uint8_t*)0x7fff001feca1 = t1166;
    *(uint64_t*)0x7fff001feca0 = v7702;

    // 0x180f86ff6: lea edx, [rax + 0x1c]
    *(bytes<0>*)<sym> = t1167;

    // 0x180f86fff: and edx, r8d
    *(bytes<0>*)<sym> = t1168;

    // 0x180f87004: cmp edx, 0x1c
    *(bytes<0>*)<sym> = t1169;

    // 0x180f8700e: add esi, ebx
    *(bytes<0>*)<sym> = t1170;

    // 0x180f87019: and eax, r8d
    *(bytes<0>*)<sym> = t1171;

    // 0x180f8701e: cmp dword ptr [rbp - 4], eax
    *(bytes<0>*)<sym> = t1172;

    // 0x180f87033: add eax, r14d
    *(bytes<0>*)<sym> = t1173;

    // 0x180f87036: add eax, 0x1da80000
    *(bytes<0>*)<sym> = t1174;

    // 0x180f87042: add r14d, ebx
    *(bytes<0>*)<sym> = t1175;

    // 0x180f87045: and r14d, r8d
    *(bytes<0>*)<sym> = t1176;

    // 0x180f87051: cmp r14d, r12d
    *(bytes<0>*)<sym> = t1177;

    // 0x180f87058: and r8d, ebx
    *(bytes<0>*)<sym> = t1178;

    // 0x180f8705b: or r8d, esi
    *(bytes<0>*)<sym> = t1179;

    // 0x180f8705e: add r8d, dword ptr [rbp - 0x1c0]
    *(bytes<0>*)<sym> = t1180;

    // 0x180f870b5: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v8038;

    // 0x180f870fb: cmp rcx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8710f: mov dword ptr [r8 + rdi], eax
    *(uint8_t*)0x7fff001fed1b = t1181;
    *(uint8_t*)0x7fff001fed1a = t1182;
    *(uint8_t*)0x7fff001fed19 = t1183;
    *(uint32_t*)0x7fff001fed18 = v7854;

    // 0x180f87115: cmp rsi, qword ptr [rbp - 0x170]
    *(bytes<0>*)<sym> = v8098;

    // 0x180f87178: mov qword ptr [rbp - 0x238], rsi
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v8251;

    // 0x180f87186: mov qword ptr [rbp - 0x228], rsi
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v8271;

    // 0x180f87194: cmp r8, 0x18
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f872e9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x6d110854bbcf7988;

    // 0x180f872f9: mov qword ptr [rbp - 0x170], rcx
    *(uint64_t*)0x7fff001fecc0 = v8699;

    // 0x180f87334: mov qword ptr [rbp - 0x220], r9
    *(uint8_t*)0x7fff001fec17 = 0x38;
    *(uint8_t*)0x7fff001fec16 = 0x7d;
    *(uint8_t*)0x7fff001fec15 = 0x97;
    *(uint8_t*)0x7fff001fec14 = 0xbb;
    *(uint8_t*)0x7fff001fec13 = 0x82;
    *(uint8_t*)0x7fff001fec12 = 0x60;
    *(uint8_t*)0x7fff001fec11 = 0x68;
    *(uint64_t*)0x7fff001fec10 = v8770;

    // 0x180f873e6: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v8965;

    // 0x180f87426: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v9043;

    // 0x180f87441: mov qword ptr [rbp - 0x188], rsi
    *(uint64_t*)0x7fff001feca8 = v9081;

    // 0x180f8751a: mov qword ptr [rbp - 0x180], rbx
    *(uint64_t*)0x7fff001fecb0 = v9138;

    // 0x180f87565: mov qword ptr [rbp - 0x168], rdx
    *(uint64_t*)0x7fff001fecc8 = v9418;

    // 0x180f87590: lea eax, [rcx + rax + 0x4ff00000]
    *(bytes<0>*)<sym> = t1184;

    // 0x180f875d7: mov dword ptr [r12 + rcx], eax
    *(uint8_t*)0x7fff001fed1b = t1185;
    *(uint8_t*)0x7fff001fed1a = t1186;
    *(uint8_t*)0x7fff001fed19 = t1187;
    *(uint32_t*)0x7fff001fed18 = v9468;

    // 0x180f875dd: mov qword ptr [rbp - 0x160], rsi
    *(uint64_t*)0x7fff001fecd0 = v9530;

    // 0x180f875ee: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec87 = 0x3f;
    *(uint8_t*)0x7fff001fec86 = 0x1a;
    *(uint8_t*)0x7fff001fec85 = 0xe6;
    *(uint8_t*)0x7fff001fec84 = 0x39;
    *(uint8_t*)0x7fff001fec83 = 0x27;
    *(uint8_t*)0x7fff001fec82 = 0xef;
    *(uint8_t*)0x7fff001fec81 = 0x6c;
    *(uint64_t*)0x7fff001fec80 = v9559;

    // 0x180f87613: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v9609;

    // 0x180f8771b: mov qword ptr [rbp - 0x1c0], rcx
    *(uint8_t*)0x7fff001fec77 = 0x0;
    *(uint8_t*)0x7fff001fec76 = 0x0;
    *(uint8_t*)0x7fff001fec75 = 0x0;
    *(uint8_t*)0x7fff001fec74 = 0x0;
    *(uint8_t*)0x7fff001fec73 = 0x0;
    *(uint8_t*)0x7fff001fec72 = 0x0;
    *(uint8_t*)0x7fff001fec71 = 0x0;
    *(uint64_t*)0x7fff001fec70 = v9905;

    // 0x180f87761: mov qword ptr [rcx + rdi], r10
    *(uint8_t*)0x7fff001feacf = 0xd;
    *(uint8_t*)0x7fff001feace = 0x77;
    *(uint8_t*)0x7fff001feacd = 0x4c;
    *(uint8_t*)0x7fff001feacc = 0xcf;
    *(uint8_t*)0x7fff001feacb = 0x11;
    *(uint8_t*)0x7fff001feaca = 0x93;
    *(uint8_t*)0x7fff001feac9 = 0xf2;
    *(uint64_t*)0x7fff001feac8 = v8239;

    // 0x180f8776c: movzx edi, byte ptr [r8 + rcx]
    *(bytes<0>*)<sym> = t1188;

    // 0x180f8777b: mov qword ptr [rbp - 0x1a8], r11
    *(uint8_t*)0x7fff001fec8f = t1189;
    *(uint8_t*)0x7fff001fec8e = t1190;
    *(uint8_t*)0x7fff001fec8d = t1191;
    *(uint8_t*)0x7fff001fec8c = t1192;
    *(uint8_t*)0x7fff001fec8b = t1193;
    *(uint8_t*)0x7fff001fec8a = t1194;
    *(uint8_t*)0x7fff001fec89 = t1195;
    *(uint64_t*)0x7fff001fec88 = v10014;

    // 0x180f8784f: mov qword ptr [rbp - 0x218], rbx
    *(uint8_t*)0x7fff001fec1f = 0x0;
    *(uint8_t*)0x7fff001fec1e = 0x0;
    *(uint8_t*)0x7fff001fec1d = 0x0;
    *(uint8_t*)0x7fff001fec1c = 0x0;
    *(uint8_t*)0x7fff001fec1b = 0x0;
    *(uint8_t*)0x7fff001fec1a = 0x0;
    *(uint8_t*)0x7fff001fec19 = 0x0;
    *(uint64_t*)0x7fff001fec18 = v10263;

    // 0x180f87898: cmp r11, rcx
    *(bytes<0>*)<sym> = t1196;

    // 0x180f878db: mov qword ptr [rbp - 0x1a0], r10
    *(uint8_t*)0x7fff001fec97 = t1197;
    *(uint8_t*)0x7fff001fec96 = t1198;
    *(uint8_t*)0x7fff001fec95 = t1199;
    *(uint8_t*)0x7fff001fec94 = t1200;
    *(uint8_t*)0x7fff001fec93 = t1201;
    *(uint8_t*)0x7fff001fec92 = t1202;
    *(uint8_t*)0x7fff001fec91 = t1203;
    *(uint64_t*)0x7fff001fec90 = v10437;

    // 0x180f87926: mov qword ptr [rbp - 0x1e0], rax
    *(uint8_t*)0x7fff001fec57 = 0x41;
    *(uint8_t*)0x7fff001fec56 = 0x29;
    *(uint8_t*)0x7fff001fec55 = 0x40;
    *(uint8_t*)0x7fff001fec54 = 0xeb;
    *(uint8_t*)0x7fff001fec53 = 0x55;
    *(uint8_t*)0x7fff001fec52 = 0x2e;
    *(uint8_t*)0x7fff001fec51 = 0x4d;
    *(uint64_t*)0x7fff001fec50 = v10553;

    // 0x180f87971: cmp rdx, rsi
    *(bytes<0>*)<sym> = t1204;

    // 0x180f87974: adc r8d, dword ptr [rbp - 0xb0]
    *(bytes<0>*)<sym> = t1205;

    // 0x180f8797e: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f879bb: mov qword ptr [rbp - 0x210], r12
    *(uint8_t*)0x7fff001fec27 = 0x0;
    *(uint8_t*)0x7fff001fec26 = 0x0;
    *(uint8_t*)0x7fff001fec25 = 0x0;
    *(uint8_t*)0x7fff001fec24 = 0x0;
    *(uint8_t*)0x7fff001fec23 = 0x0;
    *(uint8_t*)0x7fff001fec22 = 0x0;
    *(uint8_t*)0x7fff001fec21 = 0x0;
    *(uint64_t*)0x7fff001fec20 = v10730;

    // 0x180f87a43: mov qword ptr [rbp - 0x190], r9
    *(uint8_t*)0x7fff001feca7 = t1206;
    *(uint8_t*)0x7fff001feca6 = t1207;
    *(uint8_t*)0x7fff001feca5 = t1208;
    *(uint8_t*)0x7fff001feca4 = t1209;
    *(uint8_t*)0x7fff001feca3 = t1210;
    *(uint8_t*)0x7fff001feca2 = t1211;
    *(uint8_t*)0x7fff001feca1 = t1212;
    *(uint64_t*)0x7fff001feca0 = v10888;

    // 0x180f87a82: cmp rdi, qword ptr [rbp - 0x128]
    *(bytes<0>*)<sym> = t1213;

    // 0x180f87a89: adc edx, dword ptr [rbp - 0x130]
    *(bytes<0>*)<sym> = t1214;

    // 0x180f87aad: mov qword ptr [rbp - 0x1d0], rbx
    *(uint8_t*)0x7fff001fec67 = 0x0;
    *(uint8_t*)0x7fff001fec66 = 0x0;
    *(uint8_t*)0x7fff001fec65 = 0x0;
    *(uint8_t*)0x7fff001fec64 = 0x0;
    *(uint8_t*)0x7fff001fec63 = 0x0;
    *(uint8_t*)0x7fff001fec62 = 0x0;
    *(uint8_t*)0x7fff001fec61 = 0x0;
    *(uint64_t*)0x7fff001fec60 = v10384;

    // 0x180f87abb: mov qword ptr [rbp - 0x208], r15
    *(uint8_t*)0x7fff001fec2f = t1215;
    *(uint8_t*)0x7fff001fec2e = t1216;
    *(uint8_t*)0x7fff001fec2d = t1217;
    *(uint8_t*)0x7fff001fec2c = t1218;
    *(uint8_t*)0x7fff001fec2b = t1219;
    *(uint8_t*)0x7fff001fec2a = t1220;
    *(uint8_t*)0x7fff001fec29 = t1221;
    *(uint64_t*)0x7fff001fec28 = v11029;

    // 0x180f87b41: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = t1222;
    *(uint8_t*)0x7fff001fecae = t1223;
    *(uint8_t*)0x7fff001fecad = t1224;
    *(uint8_t*)0x7fff001fecac = t1225;
    *(uint8_t*)0x7fff001fecab = t1226;
    *(uint8_t*)0x7fff001fecaa = t1227;
    *(uint8_t*)0x7fff001feca9 = t1228;
    *(uint64_t*)0x7fff001feca8 = v11167;

    // 0x180f87b7e: mov qword ptr [rbp - 0x158], r8
    *(uint64_t*)0x7fff001fecd8 = v11244;

    // 0x180f87be5: mov qword ptr [rbp - 0x180], r8
    *(uint8_t*)0x7fff001fecb7 = t1229;
    *(uint8_t*)0x7fff001fecb6 = t1230;
    *(uint8_t*)0x7fff001fecb5 = t1231;
    *(uint8_t*)0x7fff001fecb4 = t1232;
    *(uint8_t*)0x7fff001fecb3 = t1233;
    *(uint8_t*)0x7fff001fecb2 = t1234;
    *(uint8_t*)0x7fff001fecb1 = t1235;
    *(uint64_t*)0x7fff001fecb0 = v11355;

    // 0x180f87c54: cmp ecx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f87c91: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f87c98: cmp dword ptr [rbp - 4], r9d
    *(bytes<0>*)<sym> = 0xda321e;

    // 0x180f87ca0: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f87cf6: mov qword ptr [rbp - 0x1d8], r13
    *(uint8_t*)0x7fff001fec5f = 0x0;
    *(uint8_t*)0x7fff001fec5e = 0x0;
    *(uint8_t*)0x7fff001fec5d = 0x0;
    *(uint8_t*)0x7fff001fec5c = 0x0;
    *(uint8_t*)0x7fff001fec5b = 0x0;
    *(uint8_t*)0x7fff001fec5a = 0x0;
    *(uint8_t*)0x7fff001fec59 = 0x0;
    *(uint64_t*)0x7fff001fec58 = v11057;

    // 0x180f87d04: mov qword ptr [rbp - 0x178], rdx
    *(uint64_t*)0x7fff001fecb8 = v11715;

    // 0x180f87d49: mov qword ptr [rbp - 0x350], rdx
    *(uint8_t*)0x7fff001feae7 = 0x0;
    *(uint8_t*)0x7fff001feae6 = 0x0;
    *(uint8_t*)0x7fff001feae5 = 0x0;
    *(uint8_t*)0x7fff001feae4 = 0x0;
    *(uint8_t*)0x7fff001feae3 = 0x0;
    *(uint8_t*)0x7fff001feae2 = 0x0;
    *(uint8_t*)0x7fff001feae1 = 0x0;
    *(uint64_t*)0x7fff001feae0 = v11784;

    // 0x180f87d67: mov qword ptr [rbp - 0x348], rcx
    *(uint8_t*)0x7fff001feaef = t1236;
    *(uint8_t*)0x7fff001feaee = t1237;
    *(uint8_t*)0x7fff001feaed = t1238;
    *(uint8_t*)0x7fff001feaec = t1239;
    *(uint8_t*)0x7fff001feaeb = t1240;
    *(uint8_t*)0x7fff001feaea = t1241;
    *(uint8_t*)0x7fff001feae9 = t1242;
    *(uint64_t*)0x7fff001feae8 = v11813;

    // 0x180f87d86: mov qword ptr [rbp - 0x340], rcx
    *(uint8_t*)0x7fff001feaf7 = t1243;
    *(uint8_t*)0x7fff001feaf6 = t1244;
    *(uint8_t*)0x7fff001feaf5 = t1245;
    *(uint8_t*)0x7fff001feaf4 = t1246;
    *(uint8_t*)0x7fff001feaf3 = t1247;
    *(uint8_t*)0x7fff001feaf2 = t1248;
    *(uint8_t*)0x7fff001feaf1 = t1249;
    *(uint64_t*)0x7fff001feaf0 = v11848;

    // 0x180f87ded: mov qword ptr [rbp - 0xb8], rcx
    *(uint64_t*)0x7fff001fed78 = v11930;

    // 0x180f87e10: imul esi, eax
    *(bytes<0>*)<sym> = t1250;

    // 0x180f87e13: mov qword ptr [rbp - 0x138], rsi
    *(uint8_t*)0x7fff001fecff = t1251;
    *(uint8_t*)0x7fff001fecfe = t1252;
    *(uint8_t*)0x7fff001fecfd = t1253;
    *(uint8_t*)0x7fff001fecfc = t1254;
    *(uint8_t*)0x7fff001fecfb = t1255;
    *(uint8_t*)0x7fff001fecfa = t1256;
    *(uint8_t*)0x7fff001fecf9 = t1257;
    *(uint64_t*)0x7fff001fecf8 = v11981;

    // 0x180f87e1e: mov dword ptr [rbp - 0xd0], r12d
    *(uint32_t*)0x7fff001fed60 = 0x5db;

    // 0x180f87e25: imul r12d, eax
    *(bytes<0>*)<sym> = t1258;

    // 0x180f87e2c: shl eax, 0xc
    *(bytes<0>*)<sym> = t1259;

    // 0x180f87e32: mov qword ptr [rbp - 0x320], rax
    *(uint8_t*)0x7fff001feb17 = t1260;
    *(uint8_t*)0x7fff001feb16 = t1261;
    *(uint8_t*)0x7fff001feb15 = t1262;
    *(uint8_t*)0x7fff001feb14 = t1263;
    *(uint8_t*)0x7fff001feb13 = t1264;
    *(uint8_t*)0x7fff001feb12 = t1265;
    *(uint8_t*)0x7fff001feb11 = t1266;
    *(uint64_t*)0x7fff001feb10 = v12018;

    // 0x180f87e39: imul r15d, dword ptr [rbp - 0x80]
    *(bytes<0>*)<sym> = t1267;

    // 0x180f87e41: shl eax, 0xc
    *(bytes<0>*)<sym> = t1268;

    // 0x180f87e47: mov qword ptr [rbp - 0x328], rax
    *(uint8_t*)0x7fff001feb0f = t1269;
    *(uint8_t*)0x7fff001feb0e = t1270;
    *(uint8_t*)0x7fff001feb0d = t1271;
    *(uint8_t*)0x7fff001feb0c = t1272;
    *(uint8_t*)0x7fff001feb0b = t1273;
    *(uint8_t*)0x7fff001feb0a = t1274;
    *(uint8_t*)0x7fff001feb09 = t1275;
    *(uint64_t*)0x7fff001feb08 = v12046;

    // 0x180f87e5a: lea eax, [rdi + rsi]
    *(bytes<0>*)<sym> = t1276;

    // 0x180f87e60: add eax, edx
    *(bytes<0>*)<sym> = t1277;

    // 0x180f87e69: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v11917;

    // 0x180f87e6d: lea edi, [rax + rsi]
    *(bytes<0>*)<sym> = t1278;

    // 0x180f87e73: mov qword ptr [rbp - 0x330], rax
    *(uint8_t*)0x7fff001feb07 = t1279;
    *(uint8_t*)0x7fff001feb06 = t1280;
    *(uint8_t*)0x7fff001feb05 = t1281;
    *(uint8_t*)0x7fff001feb04 = t1282;
    *(uint8_t*)0x7fff001feb03 = t1283;
    *(uint8_t*)0x7fff001feb02 = t1284;
    *(uint8_t*)0x7fff001feb01 = t1285;
    *(uint64_t*)0x7fff001feb00 = v12091;

    // 0x180f87e82: and esi, r11d
    *(bytes<0>*)<sym> = t1286;

    // 0x180f87e85: add esi, esi
    *(bytes<0>*)<sym> = t1287;

    // 0x180f87e89: sub edi, esi
    *(bytes<0>*)<sym> = t1288;

    // 0x180f87e8f: mov qword ptr [rbp - 0x28], r14
    *(uint64_t*)0x7fff001fee08 = v12178;

    // 0x180f87e96: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t1289;
    *(uint8_t*)0x7fff001fedfe = t1290;
    *(uint8_t*)0x7fff001fedfd = t1291;
    *(uint8_t*)0x7fff001fedfc = t1292;
    *(uint8_t*)0x7fff001fedfb = t1293;
    *(uint8_t*)0x7fff001fedfa = t1294;
    *(uint8_t*)0x7fff001fedf9 = t1295;
    *(uint64_t*)0x7fff001fedf8 = v12193;

    // 0x180f87eac: and r8d, esi
    *(bytes<0>*)<sym> = t1296;

    // 0x180f87eb2: and ebx, esi
    *(bytes<0>*)<sym> = t1297;

    // 0x180f87eb4: mov dword ptr [rbp - 0x140], ebx
    *(uint8_t*)0x7fff001fecf3 = t1298;
    *(uint8_t*)0x7fff001fecf2 = t1299;
    *(uint8_t*)0x7fff001fecf1 = t1300;
    *(uint32_t*)0x7fff001fecf0 = v12249;

    // 0x180f87eba: and edx, esi
    *(bytes<0>*)<sym> = t1301;

    // 0x180f87ebe: and edi, esi
    *(bytes<0>*)<sym> = t1302;

    // 0x180f87ecd: mov qword ptr [rbp - 0xb0], r9
    *(uint64_t*)0x7fff001fed80 = v12291;

    // 0x180f87ee0: mov dword ptr [rbp - 0x58], ebx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x180f87ef0: cmp r14d, eax
    *(bytes<0>*)<sym> = 0xff08b2b9;

    // 0x180f87ef9: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f87f21: cmp ecx, edx
    *(bytes<0>*)<sym> = t1303;

    // 0x180f87f29: cmp edi, edx
    *(bytes<0>*)<sym> = t1304;

    // 0x180f87f2f: mov qword ptr [rbp - 0x20], rsi
    *(uint64_t*)0x7fff001fee10 = v12471;

    // 0x180f87f3e: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v12486;

    // 0x180f87f48: imul esi, edx
    *(bytes<0>*)<sym> = t1305;

    // 0x180f87f4f: imul edx, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t1117;

    // 0x180f87f53: add edx, esi
    *(bytes<0>*)<sym> = t1306;

    // 0x180f87f58: imul esi, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1104;

    // 0x180f87f5f: add edx, esi
    *(bytes<0>*)<sym> = t1307;

    // 0x180f87f61: shr r12d, 0xc
    *(bytes<0>*)<sym> = t1308;

    // 0x180f87f65: add r12d, edx
    *(bytes<0>*)<sym> = t1309;

    // 0x180f87f68: shr r15d, 0xc
    *(bytes<0>*)<sym> = t1310;

    // 0x180f87f6c: add r15d, r12d
    *(bytes<0>*)<sym> = t1311;

    // 0x180f87f71: cmp dword ptr [rbp - 0x138], r8d
    *(bytes<0>*)<sym> = t1312;

    // 0x180f87f81: cmp esi, r8d
    *(bytes<0>*)<sym> = t1313;

    // 0x180f87f84: adc edx, r15d
    *(bytes<0>*)<sym> = t1314;

    // 0x180f87f8d: add eax, r14d
    *(bytes<0>*)<sym> = t1315;

    // 0x180f87f93: shr r8d, 0x17
    *(bytes<0>*)<sym> = t1316;

    // 0x180f87f97: lea r8d, [r8 + rdx*2]
    *(bytes<0>*)<sym> = t1317;

    // 0x180f87fa2: and esi, edx
    *(bytes<0>*)<sym> = t1318;

    // 0x180f87fa4: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fece7 = t1319;
    *(uint8_t*)0x7fff001fece6 = t1320;
    *(uint8_t*)0x7fff001fece5 = t1321;
    *(uint8_t*)0x7fff001fece4 = t1322;
    *(uint8_t*)0x7fff001fece3 = t1323;
    *(uint8_t*)0x7fff001fece2 = t1324;
    *(uint8_t*)0x7fff001fece1 = t1325;
    *(uint64_t*)0x7fff001fece0 = v12649;

    // 0x180f87fb0: and r8d, edx
    *(bytes<0>*)<sym> = t1326;

    // 0x180f87fb3: mov dword ptr [rbp - 0x294], r8d
    *(uint8_t*)0x7fff001feb9f = t1327;
    *(uint8_t*)0x7fff001feb9e = t1328;
    *(uint8_t*)0x7fff001feb9d = t1329;
    *(uint8_t*)0x7fff001feb9c = t1330;
    *(uint32_t*)0x7fff001feb9c = v12669;

    // 0x180f87fba: and ecx, r8d
    *(bytes<0>*)<sym> = t1331;

    // 0x180f87fbd: add eax, esi
    *(bytes<0>*)<sym> = t1332;

    // 0x180f87fc2: sub eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t1333;

    // 0x180f87fc5: sub eax, ecx
    *(bytes<0>*)<sym> = t1334;

    // 0x180f87fd6: and r15d, eax
    *(bytes<0>*)<sym> = t1335;

    // 0x180f87fd9: and r12d, eax
    *(bytes<0>*)<sym> = t1336;

    // 0x180f87fe3: cmp dword ptr [rbp - 0xb0], r10d
    *(bytes<0>*)<sym> = 0xffffffb1;

    // 0x180f88005: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x25ce31;

    // 0x180f88017: cmp r11d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8803a: cmp r9d, r10d
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f88047: cmp r11d, r15d
    *(bytes<0>*)<sym> = t1337;

    // 0x180f88057: sub r8d, r9d
    *(bytes<0>*)<sym> = t1338;

    // 0x180f8805a: add r8d, r14d
    *(bytes<0>*)<sym> = t1339;

    // 0x180f8805d: and r8d, r13d
    *(bytes<0>*)<sym> = t1340;

    // 0x180f88068: cmp r8d, r11d
    *(bytes<0>*)<sym> = t1341;

    // 0x180f8806f: and esi, r14d
    *(bytes<0>*)<sym> = t1342;

    // 0x180f88072: or esi, ebx
    *(bytes<0>*)<sym> = t1343;

    // 0x180f88076: cmp r12d, r15d
    *(bytes<0>*)<sym> = t1344;

    // 0x180f88080: add ecx, r11d
    *(bytes<0>*)<sym> = t1345;

    // 0x180f88083: add ecx, r9d
    *(bytes<0>*)<sym> = t1346;

    // 0x180f88086: and ecx, r13d
    *(bytes<0>*)<sym> = t1347;

    // 0x180f8808c: cmp ecx, r10d
    *(bytes<0>*)<sym> = t1348;

    // 0x180f88093: and r8d, r11d
    *(bytes<0>*)<sym> = t1349;

    // 0x180f88096: or r8d, ebx
    *(bytes<0>*)<sym> = t1350;

    // 0x180f880a1: sub eax, r8d
    *(bytes<0>*)<sym> = t1351;

    // 0x180f880ea: mov qword ptr [rbp - 0x338], rax
    *(uint8_t*)0x7fff001feaff = t1352;
    *(uint8_t*)0x7fff001feafe = t1353;
    *(uint8_t*)0x7fff001feafd = t1354;
    *(uint8_t*)0x7fff001feafc = t1355;
    *(uint8_t*)0x7fff001feafb = t1356;
    *(uint8_t*)0x7fff001feafa = t1357;
    *(uint8_t*)0x7fff001feaf9 = t1358;
    *(uint64_t*)0x7fff001feaf8 = v13189;

    // 0x180f88144: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x180f88159: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v13326;

    // 0x180f8816b: mov qword ptr [rbp - 0x310], r11
    *(uint8_t*)0x7fff001feb27 = 0x0;
    *(uint8_t*)0x7fff001feb26 = 0x0;
    *(uint8_t*)0x7fff001feb25 = 0x0;
    *(uint8_t*)0x7fff001feb24 = 0x0;
    *(uint8_t*)0x7fff001feb23 = 0x0;
    *(uint8_t*)0x7fff001feb22 = 0x0;
    *(uint8_t*)0x7fff001feb21 = 0x0;
    *(uint64_t*)0x7fff001feb20 = v13358;

    // 0x180f88179: add r14d, dword ptr [rbp - 0xe8]
    *(bytes<0>*)<sym> = t1359;

    // 0x180f88187: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v13403;

    // 0x180f88199: mov dword ptr [rbp - 0x290], esi
    *(uint8_t*)0x7fff001feba3 = 0x0;
    *(uint8_t*)0x7fff001feba2 = 0x0;
    *(uint8_t*)0x7fff001feba1 = 0x0;
    *(uint8_t*)0x7fff001feba0 = 0x0;
    *(uint32_t*)0x7fff001feba0 = 0x0;

    // 0x180f881a1: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v13450;

    // 0x180f881ae: mov qword ptr [rbp - 0x318], rdi
    *(uint8_t*)0x7fff001feb1f = 0x0;
    *(uint8_t*)0x7fff001feb1e = 0x0;
    *(uint8_t*)0x7fff001feb1d = 0x0;
    *(uint8_t*)0x7fff001feb1c = 0x0;
    *(uint8_t*)0x7fff001feb1b = 0x0;
    *(uint8_t*)0x7fff001feb1a = 0x0;
    *(uint8_t*)0x7fff001feb19 = 0x0;
    *(uint64_t*)0x7fff001feb18 = v13470;

    // 0x180f881bf: add r14d, r9d
    *(bytes<0>*)<sym> = t1360;

    // 0x180f881c2: add r14d, eax
    *(bytes<0>*)<sym> = t1361;

    // 0x180f881cb: mov dword ptr [rbp - 0x28c], r10d
    *(uint8_t*)0x7fff001feba7 = 0x0;
    *(uint8_t*)0x7fff001feba6 = 0x0;
    *(uint8_t*)0x7fff001feba5 = 0x0;
    *(uint8_t*)0x7fff001feba4 = 0x0;
    *(uint32_t*)0x7fff001feba4 = 0x0;

    // 0x180f881f7: mov qword ptr [rbp - 0x60], rax
    *(uint64_t*)0x7fff001fedd0 = v13601;

    // 0x180f88214: mov dword ptr [rbp - 0x288], edx
    *(uint8_t*)0x7fff001febab = 0x0;
    *(uint8_t*)0x7fff001febaa = 0x0;
    *(uint8_t*)0x7fff001feba9 = 0x0;
    *(uint8_t*)0x7fff001feba8 = 0x0;
    *(uint32_t*)0x7fff001feba8 = 0x0;

    // 0x180f8822e: and r9d, dword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = t1362;

    // 0x180f88235: add r9d, r9d
    *(bytes<0>*)<sym> = t1363;

    // 0x180f8823b: sub eax, r9d
    *(bytes<0>*)<sym> = t1364;

    // 0x180f88240: and eax, 0x53bfe6
    *(bytes<0>*)<sym> = t1365;

    // 0x180f88245: add eax, eax
    *(bytes<0>*)<sym> = t1366;

    // 0x180f88247: neg r9d
    *(bytes<0>*)<sym> = t1367;

    // 0x180f8824a: lea ecx, [r14 + r9]
    *(bytes<0>*)<sym> = t1368;

    // 0x180f8824e: add ecx, 0xffd3bfe6
    *(bytes<0>*)<sym> = t1369;

    // 0x180f88257: sub ecx, eax
    *(bytes<0>*)<sym> = t1370;

    // 0x180f88285: mov qword ptr [rbp - 0x38], r13
    *(uint64_t*)0x7fff001fedf8 = v13828;

    // 0x180f88289: and dword ptr [rbp - 0x48], ecx
    *(uint32_t*)0x7fff001fede8 = 0x0;

    // 0x180f88293: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v13860;

    // 0x180f88297: and dword ptr [rbp - 0x28], ecx
    *(uint32_t*)0x7fff001fee08 = 0x0;

    // 0x180f882a1: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v13892;

    // 0x180f882ae: mov qword ptr [rbp - 0x1e8], r12
    *(uint8_t*)0x7fff001fec4f = 0x0;
    *(uint8_t*)0x7fff001fec4e = 0x0;
    *(uint8_t*)0x7fff001fec4d = 0x0;
    *(uint8_t*)0x7fff001fec4c = 0x0;
    *(uint64_t*)0x7fff001fec48 = v13922;

    // 0x180f882b5: and dword ptr [rbp - 0x108], ecx
    *(uint32_t*)0x7fff001fed28 = 0x0;

    // 0x180f882bd: mov qword ptr [rbp - 0x200], rsi
    *(uint8_t*)0x7fff001fec37 = 0x0;
    *(uint8_t*)0x7fff001fec36 = 0x0;
    *(uint8_t*)0x7fff001fec35 = 0x0;
    *(uint8_t*)0x7fff001fec34 = 0x0;
    *(uint64_t*)0x7fff001fec30 = v13952;

    // 0x180f882c7: and esi, ecx
    *(bytes<0>*)<sym> = t1371;

    // 0x180f882c9: mov dword ptr [rbp - 0x100], esi
    *(uint8_t*)0x7fff001fed33 = t1372;
    *(uint8_t*)0x7fff001fed32 = t1373;
    *(uint8_t*)0x7fff001fed31 = t1374;
    *(uint32_t*)0x7fff001fed30 = v13972;

    // 0x180f882cf: and r11d, ecx
    *(bytes<0>*)<sym> = t1093;

    // 0x180f882d2: mov dword ptr [rbp - 0x70], r11d
    *(uint8_t*)0x7fff001fedc3 = t1375;
    *(uint8_t*)0x7fff001fedc2 = t1376;
    *(uint8_t*)0x7fff001fedc1 = t1377;
    *(uint32_t*)0x7fff001fedc0 = v13987;

    // 0x180f882d6: and edx, ecx
    *(bytes<0>*)<sym> = t1093;

    // 0x180f882d8: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = t1378;
    *(uint8_t*)0x7fff001fed4e = t1379;
    *(uint8_t*)0x7fff001fed4d = t1380;
    *(uint8_t*)0x7fff001fed4c = t1381;
    *(uint8_t*)0x7fff001fed4b = t1382;
    *(uint8_t*)0x7fff001fed4a = t1383;
    *(uint8_t*)0x7fff001fed49 = t1384;
    *(uint64_t*)0x7fff001fed48 = v14003;

    // 0x180f882df: and edi, ecx
    *(bytes<0>*)<sym> = t1385;

    // 0x180f882e1: mov qword ptr [rbp - 0xf0], rdi
    *(uint8_t*)0x7fff001fed47 = t1386;
    *(uint8_t*)0x7fff001fed46 = t1387;
    *(uint8_t*)0x7fff001fed45 = t1388;
    *(uint8_t*)0x7fff001fed44 = t1389;
    *(uint8_t*)0x7fff001fed43 = t1390;
    *(uint8_t*)0x7fff001fed42 = t1391;
    *(uint8_t*)0x7fff001fed41 = t1392;
    *(uint64_t*)0x7fff001fed40 = v14022;

    // 0x180f882e8: and r10d, ecx
    *(bytes<0>*)<sym> = t1393;

    // 0x180f882eb: mov dword ptr [rbp - 0x11c], r10d
    *(uint8_t*)0x7fff001fed17 = t1394;
    *(uint8_t*)0x7fff001fed16 = t1395;
    *(uint8_t*)0x7fff001fed15 = t1396;
    *(uint8_t*)0x7fff001fed14 = t1397;
    *(uint32_t*)0x7fff001fed14 = v14040;

    // 0x180f882f2: and r9d, ecx
    *(bytes<0>*)<sym> = t1398;

    // 0x180f882f5: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t1399;
    *(uint8_t*)0x7fff001fedb6 = t1400;
    *(uint8_t*)0x7fff001fedb5 = t1401;
    *(uint8_t*)0x7fff001fedb4 = t1402;
    *(uint8_t*)0x7fff001fedb3 = t1403;
    *(uint8_t*)0x7fff001fedb2 = t1404;
    *(uint8_t*)0x7fff001fedb1 = t1405;
    *(uint64_t*)0x7fff001fedb0 = v14056;

    // 0x180f88304: mov qword ptr [rbp - 0x2e8], rcx
    *(uint8_t*)0x7fff001feb4f = 0x0;
    *(uint8_t*)0x7fff001feb4e = 0x0;
    *(uint8_t*)0x7fff001feb4d = 0x0;
    *(uint8_t*)0x7fff001feb4c = 0x0;
    *(uint8_t*)0x7fff001feb4b = 0x0;
    *(uint8_t*)0x7fff001feb4a = 0x0;
    *(uint8_t*)0x7fff001feb49 = 0x0;
    *(uint64_t*)0x7fff001feb48 = v14078;

    // 0x180f8831f: mov qword ptr [rbp - 0x300], rcx
    *(uint8_t*)0x7fff001feb37 = 0x0;
    *(uint8_t*)0x7fff001feb36 = 0x0;
    *(uint8_t*)0x7fff001feb35 = 0x0;
    *(uint8_t*)0x7fff001feb34 = 0x0;
    *(uint8_t*)0x7fff001feb33 = 0x0;
    *(uint8_t*)0x7fff001feb32 = 0x0;
    *(uint8_t*)0x7fff001feb31 = 0x0;
    *(uint64_t*)0x7fff001feb30 = v14113;

    // 0x180f88333: mov qword ptr [rbp - 0x2f0], rcx
    *(uint8_t*)0x7fff001feb47 = 0x0;
    *(uint8_t*)0x7fff001feb46 = 0x0;
    *(uint8_t*)0x7fff001feb45 = 0x0;
    *(uint8_t*)0x7fff001feb44 = 0x0;
    *(uint8_t*)0x7fff001feb43 = 0x0;
    *(uint8_t*)0x7fff001feb42 = 0x0;
    *(uint8_t*)0x7fff001feb41 = 0x0;
    *(uint64_t*)0x7fff001feb40 = v14135;

    // 0x180f88347: mov qword ptr [rbp - 0xf8], rcx
    *(uint64_t*)0x7fff001fed38 = v14157;

    // 0x180f88354: mov qword ptr [rbp - 0x2c8], r10
    *(uint8_t*)0x7fff001feb6f = 0x0;
    *(uint8_t*)0x7fff001feb6e = 0x0;
    *(uint8_t*)0x7fff001feb6d = 0x0;
    *(uint8_t*)0x7fff001feb6c = 0x0;
    *(uint8_t*)0x7fff001feb6b = 0x0;
    *(uint8_t*)0x7fff001feb6a = 0x0;
    *(uint8_t*)0x7fff001feb69 = 0x0;
    *(uint64_t*)0x7fff001feb68 = v14109;

    // 0x180f88364: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v14200;

    // 0x180f8836b: mov qword ptr [rbp - 0x1f0], rdi
    *(uint8_t*)0x7fff001fec47 = 0x0;
    *(uint8_t*)0x7fff001fec46 = 0x0;
    *(uint8_t*)0x7fff001fec45 = 0x0;
    *(uint8_t*)0x7fff001fec44 = 0x0;
    *(uint64_t*)0x7fff001fec40 = v14219;

    // 0x180f8837e: cmp dword ptr [rbp - 0x40], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88394: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v14286;

    // 0x180f8839e: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f883a7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v14323;

    // 0x180f883b1: cmp ebx, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f883b7: mov qword ptr [rbp - 0x128], rax
    *(uint64_t*)0x7fff001fed08 = v14355;

    // 0x180f883c6: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v14275;

    // 0x180f883cf: mov dword ptr [rbp - 0x270], eax
    *(uint8_t*)0x7fff001febc3 = 0x0;
    *(uint8_t*)0x7fff001febc2 = 0x0;
    *(uint8_t*)0x7fff001febc1 = 0x0;
    *(uint8_t*)0x7fff001febc0 = 0x0;
    *(uint32_t*)0x7fff001febc0 = 0x0;

    // 0x180f883d7: mov qword ptr [rbp - 0x1f8], rsi
    *(uint64_t*)0x7fff001fec38 = v14408;

    // 0x180f883e8: cmp r15d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f883f3: cmp r15d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f883f9: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v14465;

    // 0x180f88408: mov qword ptr [rbp - 0x2d0], rdx
    *(uint8_t*)0x7fff001feb67 = 0x0;
    *(uint8_t*)0x7fff001feb66 = 0x0;
    *(uint8_t*)0x7fff001feb65 = 0x0;
    *(uint8_t*)0x7fff001feb64 = 0x0;
    *(uint8_t*)0x7fff001feb63 = 0x0;
    *(uint8_t*)0x7fff001feb62 = 0x0;
    *(uint8_t*)0x7fff001feb61 = 0x0;
    *(uint64_t*)0x7fff001feb60 = v14492;

    // 0x180f88413: mov dword ptr [rbp - 0x25c], ecx
    *(uint8_t*)0x7fff001febd7 = 0x0;
    *(uint8_t*)0x7fff001febd6 = 0x0;
    *(uint8_t*)0x7fff001febd5 = 0x0;
    *(uint8_t*)0x7fff001febd4 = 0x0;
    *(uint32_t*)0x7fff001febd4 = 0x0;

    // 0x180f8841e: mov qword ptr [rbp - 0x2e0], rdx
    *(uint8_t*)0x7fff001feb57 = 0x0;
    *(uint8_t*)0x7fff001feb56 = 0x0;
    *(uint8_t*)0x7fff001feb55 = 0x0;
    *(uint8_t*)0x7fff001feb54 = 0x0;
    *(uint8_t*)0x7fff001feb53 = 0x0;
    *(uint8_t*)0x7fff001feb52 = 0x0;
    *(uint8_t*)0x7fff001feb51 = 0x0;
    *(uint64_t*)0x7fff001feb50 = v14516;

    // 0x180f8842b: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v14537;

    // 0x180f8843f: mov qword ptr [rbp - 0x130], rsi
    *(uint64_t*)0x7fff001fed00 = v14564;

    // 0x180f8844c: mov qword ptr [rbp - 0x90], rax
    *(uint64_t*)0x7fff001feda0 = v14587;

    // 0x180f88461: and edx, eax
    *(bytes<0>*)<sym> = t1406;

    // 0x180f88463: mov qword ptr [rbp - 0x2f8], rdx
    *(uint8_t*)0x7fff001feb3f = t1407;
    *(uint8_t*)0x7fff001feb3e = t1408;
    *(uint8_t*)0x7fff001feb3d = t1409;
    *(uint8_t*)0x7fff001feb3c = t1410;
    *(uint8_t*)0x7fff001feb3b = t1411;
    *(uint8_t*)0x7fff001feb3a = t1412;
    *(uint8_t*)0x7fff001feb39 = t1413;
    *(uint64_t*)0x7fff001feb38 = v14617;

    // 0x180f88471: and ecx, eax
    *(bytes<0>*)<sym> = t1414;

    // 0x180f88473: mov qword ptr [rbp - 0x308], rcx
    *(uint8_t*)0x7fff001feb2f = t1415;
    *(uint8_t*)0x7fff001feb2e = t1416;
    *(uint8_t*)0x7fff001feb2d = t1417;
    *(uint8_t*)0x7fff001feb2c = t1418;
    *(uint8_t*)0x7fff001feb2b = t1419;
    *(uint8_t*)0x7fff001feb2a = t1420;
    *(uint8_t*)0x7fff001feb29 = t1421;
    *(uint64_t*)0x7fff001feb28 = v14638;

    // 0x180f88487: cmp r11d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8848d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v14675;

    // 0x180f88493: mov dword ptr [rbp - 0xd8], edx
    *(uint8_t*)0x7fff001fed5b = t1411;
    *(uint8_t*)0x7fff001fed5a = t1412;
    *(uint8_t*)0x7fff001fed59 = t1413;
    *(uint32_t*)0x7fff001fed58 = v14616;

    // 0x180f8849b: add ecx, edx
    *(bytes<0>*)<sym> = t1422;

    // 0x180f8849f: cmp r11d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f884cf: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v14787;

    // 0x180f884da: mov qword ptr [rbp - 0x2b8], rdi
    *(uint8_t*)0x7fff001feb7f = 0x0;
    *(uint8_t*)0x7fff001feb7e = 0x0;
    *(uint8_t*)0x7fff001feb7d = 0x0;
    *(uint8_t*)0x7fff001feb7c = 0x0;
    *(uint8_t*)0x7fff001feb7b = 0x0;
    *(uint8_t*)0x7fff001feb7a = 0x0;
    *(uint8_t*)0x7fff001feb79 = 0x0;
    *(uint64_t*)0x7fff001feb78 = v14751;

    // 0x180f884e8: mov dword ptr [rbp - 0x268], esi
    *(uint8_t*)0x7fff001febcb = 0x0;
    *(uint8_t*)0x7fff001febca = 0x0;
    *(uint8_t*)0x7fff001febc9 = 0x0;
    *(uint8_t*)0x7fff001febc8 = 0x0;
    *(uint32_t*)0x7fff001febc8 = 0x0;

    // 0x180f884f3: mov dword ptr [rbp - 0x264], esi
    *(uint8_t*)0x7fff001febcf = 0x0;
    *(uint8_t*)0x7fff001febce = 0x0;
    *(uint8_t*)0x7fff001febcd = 0x0;
    *(uint8_t*)0x7fff001febcc = 0x0;
    *(uint32_t*)0x7fff001febcc = 0x0;

    // 0x180f88501: cmp dword ptr [rbp - 0xa8], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8850b: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x0;

    // 0x180f88517: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8851e: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v14901;

    // 0x180f88547: mov dword ptr [rbp - 0x148], r9d
    *(uint32_t*)0x7fff001fece8 = 0x0;

    // 0x180f88564: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v14737;

    // 0x180f88571: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v15009;

    // 0x180f8857d: mov dword ptr [rbp - 0x258], r9d
    *(uint8_t*)0x7fff001febdb = 0x0;
    *(uint8_t*)0x7fff001febda = 0x0;
    *(uint8_t*)0x7fff001febd9 = 0x0;
    *(uint8_t*)0x7fff001febd8 = 0x0;
    *(uint32_t*)0x7fff001febd8 = 0x0;

    // 0x180f88588: mov dword ptr [rbp - 0x260], eax
    *(uint8_t*)0x7fff001febd3 = 0x0;
    *(uint8_t*)0x7fff001febd2 = 0x0;
    *(uint8_t*)0x7fff001febd1 = 0x0;
    *(uint8_t*)0x7fff001febd0 = 0x0;
    *(uint32_t*)0x7fff001febd0 = 0x0;

    // 0x180f88594: cmp dword ptr [rbp - 0x110], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8859e: mov qword ptr [rbp - 0x68], rax
    *(uint64_t*)0x7fff001fedc8 = v15076;

    // 0x180f885ab: cmp r11d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f885b1: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v15106;

    // 0x180f885bf: mov qword ptr [rbp - 0x78], r13
    *(uint64_t*)0x7fff001fedb8 = v15119;

    // 0x180f8860d: mov dword ptr [rbp - 0x278], edx
    *(uint8_t*)0x7fff001febbb = 0x0;
    *(uint8_t*)0x7fff001febba = 0x0;
    *(uint8_t*)0x7fff001febb9 = 0x0;
    *(uint8_t*)0x7fff001febb8 = 0x0;
    *(uint32_t*)0x7fff001febb8 = 0x0;

    // 0x180f88623: mov dword ptr [rbp - 0x254], eax
    *(uint8_t*)0x7fff001febdf = 0x0;
    *(uint8_t*)0x7fff001febde = 0x0;
    *(uint8_t*)0x7fff001febdd = 0x0;
    *(uint8_t*)0x7fff001febdc = 0x0;
    *(uint32_t*)0x7fff001febdc = 0x0;

    // 0x180f8862d: mov dword ptr [rbp - 0x26c], edx
    *(uint8_t*)0x7fff001febc7 = 0x0;
    *(uint8_t*)0x7fff001febc6 = 0x0;
    *(uint8_t*)0x7fff001febc5 = 0x0;
    *(uint8_t*)0x7fff001febc4 = 0x0;
    *(uint32_t*)0x7fff001febc4 = 0x0;

    // 0x180f8863d: cmp eax, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t1423;

    // 0x180f88647: mov dword ptr [rbp - 0x1f0], r14d
    *(uint8_t*)0x7fff001fec43 = 0x0;
    *(uint8_t*)0x7fff001fec42 = 0x0;
    *(uint8_t*)0x7fff001fec41 = 0x0;
    *(uint32_t*)0x7fff001fec40 = t1424;

    // 0x180f88650: cmp eax, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88656: mov dword ptr [rbp - 0x70], edx
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x180f88660: shr esi, 0x17
    *(bytes<0>*)<sym> = t1425;

    // 0x180f88667: lea r9d, [rsi + rdi*2]
    *(bytes<0>*)<sym> = t1426;

    // 0x180f8869b: mov qword ptr [rbp - 0x108], r8
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v15263;

    // 0x180f886ab: mov qword ptr [rbp - 0xe0], r13
    *(uint64_t*)0x7fff001fed50 = v15422;

    // 0x180f886b6: mov dword ptr [rbp - 0x200], esi
    *(uint8_t*)0x7fff001fec33 = 0x0;
    *(uint8_t*)0x7fff001fec32 = 0x0;
    *(uint8_t*)0x7fff001fec31 = 0x0;
    *(uint32_t*)0x7fff001fec30 = 0x0;

    // 0x180f886c4: mov qword ptr [rbp - 0x90], r12
    *(uint64_t*)0x7fff001feda0 = v15471;

    // 0x180f886ce: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v15489;

    // 0x180f886db: and r9d, r8d
    *(bytes<0>*)<sym> = t1427;

    // 0x180f88704: add ecx, r14d
    *(bytes<0>*)<sym> = t1428;

    // 0x180f88718: and eax, edx
    *(bytes<0>*)<sym> = t1429;

    // 0x180f8871a: mov dword ptr [rbp - 0x30], eax
    *(uint8_t*)0x7fff001fee03 = t1430;
    *(uint8_t*)0x7fff001fee02 = t1431;
    *(uint8_t*)0x7fff001fee01 = t1432;
    *(uint32_t*)0x7fff001fee00 = v15619;

    // 0x180f88726: cmp edx, dword ptr [rbp - 0x100]
    *(bytes<0>*)<sym> = t1433;

    // 0x180f8872f: mov dword ptr [rbp - 0x1e8], eax
    *(uint8_t*)0x7fff001fec4b = 0x0;
    *(uint8_t*)0x7fff001fec4a = 0x0;
    *(uint8_t*)0x7fff001fec49 = 0x0;
    *(uint32_t*)0x7fff001fec48 = t1434;

    // 0x180f8873c: shr edi, 0x17
    *(bytes<0>*)<sym> = t1435;

    // 0x180f88746: lea r10d, [rdi + r10*2]
    *(bytes<0>*)<sym> = t1436;

    // 0x180f88751: shr edi, 0x17
    *(bytes<0>*)<sym> = t1437;

    // 0x180f8877b: mov dword ptr [rbp - 0x284], r9d
    *(uint8_t*)0x7fff001febaf = 0x0;
    *(uint8_t*)0x7fff001febae = 0x0;
    *(uint8_t*)0x7fff001febad = 0x0;
    *(uint8_t*)0x7fff001febac = 0x0;
    *(uint32_t*)0x7fff001febac = 0x0;

    // 0x180f88788: lea edi, [rdi + rsi*2]
    *(bytes<0>*)<sym> = t1438;

    // 0x180f88793: and r9d, edx
    *(bytes<0>*)<sym> = t1439;

    // 0x180f88796: and r9d, edi
    *(bytes<0>*)<sym> = t1440;

    // 0x180f88799: mov dword ptr [rbp - 0x198], r9d
    *(uint8_t*)0x7fff001fec9b = t1441;
    *(uint8_t*)0x7fff001fec9a = t1442;
    *(uint8_t*)0x7fff001fec99 = t1443;
    *(uint32_t*)0x7fff001fec98 = v15793;

    // 0x180f887a0: sub ecx, eax
    *(bytes<0>*)<sym> = t1444;

    // 0x180f887a7: and r11d, eax
    *(bytes<0>*)<sym> = t1445;

    // 0x180f887aa: mov dword ptr [rbp - 0xd8], r11d
    *(uint8_t*)0x7fff001fed5b = t1446;
    *(uint8_t*)0x7fff001fed5a = t1447;
    *(uint8_t*)0x7fff001fed59 = t1448;
    *(uint32_t*)0x7fff001fed58 = v15819;

    // 0x180f887b1: and esi, eax
    *(bytes<0>*)<sym> = t1445;

    // 0x180f887b3: mov qword ptr [rbp - 0x2c0], rsi
    *(uint8_t*)0x7fff001feb77 = t1449;
    *(uint8_t*)0x7fff001feb76 = t1450;
    *(uint8_t*)0x7fff001feb75 = t1451;
    *(uint8_t*)0x7fff001feb74 = t1452;
    *(uint8_t*)0x7fff001feb73 = t1453;
    *(uint8_t*)0x7fff001feb72 = t1454;
    *(uint8_t*)0x7fff001feb71 = t1455;
    *(uint64_t*)0x7fff001feb70 = v15835;

    // 0x180f887ba: sub ecx, r9d
    *(bytes<0>*)<sym> = t1456;

    // 0x180f887bf: and edx, eax
    *(bytes<0>*)<sym> = t1457;

    // 0x180f887c1: mov dword ptr [rbp - 0x274], edx
    *(uint8_t*)0x7fff001febbf = t1458;
    *(uint8_t*)0x7fff001febbe = t1459;
    *(uint8_t*)0x7fff001febbd = t1460;
    *(uint8_t*)0x7fff001febbc = t1461;
    *(uint32_t*)0x7fff001febbc = v15864;

    // 0x180f887d4: cmp edx, eax
    *(bytes<0>*)<sym> = t1462;

    // 0x180f887d8: adc edi, 0xf0
    *(bytes<0>*)<sym> = t1463;

    // 0x180f887de: shr eax, 0x17
    *(bytes<0>*)<sym> = t1464;

    // 0x180f887e1: lea eax, [rax + rcx*2]
    *(bytes<0>*)<sym> = t1465;

    // 0x180f887e4: and eax, 0x1e1
    *(bytes<0>*)<sym> = t1466;

    // 0x180f887eb: mov dword ptr [rbp - 0x27c], eax
    *(uint8_t*)0x7fff001febb7 = t1467;
    *(uint8_t*)0x7fff001febb6 = t1468;
    *(uint8_t*)0x7fff001febb5 = t1469;
    *(uint8_t*)0x7fff001febb4 = t1470;
    *(uint32_t*)0x7fff001febb4 = v15913;

    // 0x180f887f7: cmp eax, edx
    *(bytes<0>*)<sym> = t1471;

    // 0x180f887fd: mov qword ptr [rbp - 0x2d8], rsi
    *(uint8_t*)0x7fff001feb5f = 0x0;
    *(uint8_t*)0x7fff001feb5e = 0x0;
    *(uint8_t*)0x7fff001feb5d = 0x0;
    *(uint8_t*)0x7fff001feb5c = 0x0;
    *(uint8_t*)0x7fff001feb5b = 0x0;
    *(uint8_t*)0x7fff001feb5a = 0x0;
    *(uint8_t*)0x7fff001feb59 = 0x0;
    *(uint64_t*)0x7fff001feb58 = v15947;

    // 0x180f88806: sub edi, esi
    *(bytes<0>*)<sym> = t1472;

    // 0x180f88808: sub edi, ebx
    *(bytes<0>*)<sym> = t1473;

    // 0x180f88813: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t1474;
    *(uint8_t*)0x7fff001fedb6 = t1475;
    *(uint8_t*)0x7fff001fedb5 = t1476;
    *(uint8_t*)0x7fff001fedb4 = t1477;
    *(uint8_t*)0x7fff001fedb3 = t1478;
    *(uint8_t*)0x7fff001fedb2 = t1479;
    *(uint8_t*)0x7fff001fedb1 = t1480;
    *(uint64_t*)0x7fff001fedb0 = v15989;

    // 0x180f8881c: and ecx, eax
    *(bytes<0>*)<sym> = t1481;

    // 0x180f8881e: mov dword ptr [rbp - 0x11c], ecx
    *(uint8_t*)0x7fff001fed17 = t1482;
    *(uint8_t*)0x7fff001fed16 = t1483;
    *(uint8_t*)0x7fff001fed15 = t1484;
    *(uint8_t*)0x7fff001fed14 = t1485;
    *(uint32_t*)0x7fff001fed14 = v16009;

    // 0x180f88824: and edx, eax
    *(bytes<0>*)<sym> = t1486;

    // 0x180f88826: mov dword ptr [rbp - 0x280], edx
    *(uint8_t*)0x7fff001febb3 = t1487;
    *(uint8_t*)0x7fff001febb2 = t1488;
    *(uint8_t*)0x7fff001febb1 = t1489;
    *(uint8_t*)0x7fff001febb0 = t1490;
    *(uint32_t*)0x7fff001febb0 = v16024;

    // 0x180f8883a: cmp dword ptr [rbp - 0xb0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8886b: cmp edx, r10d
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f88875: mov dword ptr [rbp - 0xb0], ecx
    *(uint32_t*)0x7fff001fed80 = 0x0;

    // 0x180f88884: cmp dword ptr [rbp - 0x2e8], ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8889c: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v16164;

    // 0x180f888bb: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f888cb: mov dword ptr [rbp - 0x1b8], ecx
    *(uint8_t*)0x7fff001fec7b = 0x0;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x0;
    *(uint32_t*)0x7fff001fec78 = 0x0;

    // 0x180f888d3: cmp dword ptr [rbp - 0x2e0], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f888e6: cmp edx, r14d
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f888f7: mov dword ptr [rbp - 0x100], ecx
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint32_t*)0x7fff001fed30 = 0x0;

    // 0x180f88921: cmp edi, esi
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f8893e: cmp esi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88946: mov dword ptr [rbp - 0xf8], ecx
    *(uint32_t*)0x7fff001fed38 = 0x0;

    // 0x180f8894e: cmp esi, dword ptr [rbp - 0x268]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8896c: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f88984: mov dword ptr [rbp - 0xf0], ecx
    *(uint32_t*)0x7fff001fed40 = 0x0;

    // 0x180f889a8: cmp ecx, r15d
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f889c5: cmp r8d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f889cd: mov dword ptr [rbp - 0xe8], ecx
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x180f889d5: cmp r8d, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f889eb: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f889fb: mov dword ptr [rbp - 0xa8], r8d
    *(uint32_t*)0x7fff001fed88 = 0x0;

    // 0x180f88a0b: cmp dword ptr [rbp - 0x300], r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88a61: cmp eax, edx
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f88a74: cmp dword ptr [rbp - 0x26c], r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88a93: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f88a9e: mov dword ptr [rbp - 0x128], edi
    *(uint32_t*)0x7fff001fed08 = 0x0;

    // 0x180f88ad2: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v16956;

    // 0x180f88adf: cmp dword ptr [rbp - 0x2f8], r11d
    *(bytes<0>*)<sym> = t1491;

    // 0x180f88af3: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v16996;

    // 0x180f88b1a: mov qword ptr [rbp - 0x1f8], rdi
    *(uint8_t*)0x7fff001fec3f = 0x0;
    *(uint8_t*)0x7fff001fec3e = 0x0;
    *(uint8_t*)0x7fff001fec3d = 0x0;
    *(uint8_t*)0x7fff001fec3c = 0x0;
    *(uint8_t*)0x7fff001fec3b = 0x2;
    *(uint8_t*)0x7fff001fec3a = 0x29;
    *(uint8_t*)0x7fff001fec39 = 0x98;
    *(uint64_t*)0x7fff001fec38 = v17081;

    // 0x180f88b39: cmp r8d, ecx
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f88b41: or eax, ebx
    *(bytes<0>*)<sym> = t1492;

    // 0x180f88b4c: cmp dword ptr [rbp - 0x110], esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88b69: cmp edx, esi
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f88b7e: mov dword ptr [rbp - 0x130], edx
    *(uint32_t*)0x7fff001fed00 = 0x0;

    // 0x180f88b8b: mov r10d, dword ptr [rbp - 0x1f0]
    *(bytes<0>*)<sym> = t1424;

    // 0x180f88b92: add r9d, r10d
    *(bytes<0>*)<sym> = t1493;

    // 0x180f88b9f: sub edx, r9d
    *(bytes<0>*)<sym> = t1494;

    // 0x180f88ba2: and edx, r14d
    *(bytes<0>*)<sym> = t1495;

    // 0x180f88ba7: cmp edx, ecx
    *(bytes<0>*)<sym> = t1496;

    // 0x180f88bac: and ebx, r10d
    *(bytes<0>*)<sym> = t1497;

    // 0x180f88bbc: cmp ecx, r15d
    *(bytes<0>*)<sym> = t1498;

    // 0x180f88bc2: or edx, ebx
    *(bytes<0>*)<sym> = t1499;

    // 0x180f88bc6: cmp ecx, r11d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88be0: cmp r9d, esi
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f88bfa: cmp r13d, r15d
    *(bytes<0>*)<sym> = t1500;

    // 0x180f88c00: mov r11d, dword ptr [rbp - 0x1e8]
    *(bytes<0>*)<sym> = t1434;

    // 0x180f88c07: sub r8d, r11d
    *(bytes<0>*)<sym> = t1501;

    // 0x180f88c0a: sub r8d, dword ptr [rbp - 0x198]
    *(bytes<0>*)<sym> = t1502;

    // 0x180f88c11: and r8d, r14d
    *(bytes<0>*)<sym> = t1503;

    // 0x180f88c1b: cmp r8d, edi
    *(bytes<0>*)<sym> = t1504;

    // 0x180f88c22: and esi, r11d
    *(bytes<0>*)<sym> = t1505;

    // 0x180f88c25: or esi, ebx
    *(bytes<0>*)<sym> = t1506;

    // 0x180f88c35: add r8d, r11d
    *(bytes<0>*)<sym> = t1507;

    // 0x180f88c38: add r8d, r10d
    *(bytes<0>*)<sym> = t1508;

    // 0x180f88c3b: and r8d, r14d
    *(bytes<0>*)<sym> = t1509;

    // 0x180f88c40: cmp r8d, r9d
    *(bytes<0>*)<sym> = t1510;

    // 0x180f88c46: and ebx, r11d
    *(bytes<0>*)<sym> = t1511;

    // 0x180f88c53: cmp dword ptr [rbp - 0x280], r9d
    *(bytes<0>*)<sym> = t1512;

    // 0x180f88c5e: or r8d, ebx
    *(bytes<0>*)<sym> = t1513;

    // 0x180f88c63: add esi, r8d
    *(bytes<0>*)<sym> = t1514;

    // 0x180f88c6d: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v17566;

    // 0x180f88c73: cmp r9d, r13d
    *(bytes<0>*)<sym> = t1515;

    // 0x180f88c79: sub eax, esi
    *(bytes<0>*)<sym> = t1516;

    // 0x180f88ca1: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t1517;
    *(uint8_t*)0x7fff001fee06 = t1518;
    *(uint8_t*)0x7fff001fee05 = t1519;
    *(uint8_t*)0x7fff001fee04 = t1520;
    *(uint8_t*)0x7fff001fee03 = t1521;
    *(uint8_t*)0x7fff001fee02 = t1522;
    *(uint8_t*)0x7fff001fee01 = t1523;
    *(uint64_t*)0x7fff001fee00 = v17645;

    // 0x180f88ccb: imul eax, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t1524;

    // 0x180f88cd4: shl esi, 0xc
    *(bytes<0>*)<sym> = t1525;

    // 0x180f88cde: add ecx, esi
    *(bytes<0>*)<sym> = t1526;

    // 0x180f88ce0: add ecx, dword ptr [rbp - 0x320]
    *(bytes<0>*)<sym> = t1527;

    // 0x180f88cf6: imul r11d, edi
    *(bytes<0>*)<sym> = t1528;

    // 0x180f88cfd: shl r10d, 0xc
    *(bytes<0>*)<sym> = t1529;

    // 0x180f88d08: add r14d, r10d
    *(bytes<0>*)<sym> = t1530;

    // 0x180f88d0b: add r14d, ecx
    *(bytes<0>*)<sym> = t1531;

    // 0x180f88d1b: mov qword ptr [rbp - 0x90], r8
    *(uint64_t*)0x7fff001feda0 = v17679;

    // 0x180f88d24: imul ecx, edi
    *(bytes<0>*)<sym> = t1532;

    // 0x180f88d27: lea ebx, [r15 + rcx]
    *(bytes<0>*)<sym> = t1533;

    // 0x180f88d2b: add r14d, ebx
    *(bytes<0>*)<sym> = t1534;

    // 0x180f88d46: lea edx, [rsi + rcx]
    *(bytes<0>*)<sym> = t1535;

    // 0x180f88d4f: add edx, r10d
    *(bytes<0>*)<sym> = t1536;

    // 0x180f88d52: add r10d, ebx
    *(bytes<0>*)<sym> = t1537;

    // 0x180f88d55: add r10d, esi
    *(bytes<0>*)<sym> = t1538;

    // 0x180f88d7f: and r15d, edx
    *(bytes<0>*)<sym> = t1539;

    // 0x180f88d82: add r15d, r15d
    *(bytes<0>*)<sym> = t1540;

    // 0x180f88d85: sub r14d, r15d
    *(bytes<0>*)<sym> = t1541;

    // 0x180f88d88: mov dword ptr [rbp - 0x60], r10d
    *(uint8_t*)0x7fff001fedd3 = t1542;
    *(uint8_t*)0x7fff001fedd2 = t1543;
    *(uint8_t*)0x7fff001fedd1 = t1544;
    *(uint32_t*)0x7fff001fedd0 = v17860;

    // 0x180f88d8c: sub r10d, r15d
    *(bytes<0>*)<sym> = t1545;

    // 0x180f88d92: and r10d, dword ptr [rbp - 0x330]
    *(bytes<0>*)<sym> = t1546;

    // 0x180f88d99: add r10d, r10d
    *(bytes<0>*)<sym> = t1547;

    // 0x180f88d9f: sub r14d, r10d
    *(bytes<0>*)<sym> = t1548;

    // 0x180f88da5: imul r10d, dword ptr [rbp - 0xc4]
    *(bytes<0>*)<sym> = t1549;

    // 0x180f88db0: imul r8d, dword ptr [rbp - 0xb8]
    *(bytes<0>*)<sym> = t1550;

    // 0x180f88dbc: imul r9d, dword ptr [rbp - 0x240]
    *(bytes<0>*)<sym> = t1551;

    // 0x180f88dc4: add r9d, r8d
    *(bytes<0>*)<sym> = t1552;

    // 0x180f88dc7: add r9d, r10d
    *(bytes<0>*)<sym> = t1553;

    // 0x180f88dca: shr r11d, 0xc
    *(bytes<0>*)<sym> = t1554;

    // 0x180f88dce: add r11d, r9d
    *(bytes<0>*)<sym> = t1555;

    // 0x180f88dd1: shr eax, 0xc
    *(bytes<0>*)<sym> = t1556;

    // 0x180f88dd4: add eax, r11d
    *(bytes<0>*)<sym> = t1557;

    // 0x180f88dea: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v18095;

    // 0x180f88e01: and r12d, r9d
    *(bytes<0>*)<sym> = t1558;

    // 0x180f88e0a: mov qword ptr [rbp - 0xd0], rsi
    *(uint64_t*)0x7fff001fed60 = v18138;

    // 0x180f88e11: and edx, r9d
    *(bytes<0>*)<sym> = t1559;

    // 0x180f88e14: and r13d, r9d
    *(bytes<0>*)<sym> = t1560;

    // 0x180f88e1a: mov dword ptr [rbp - 4], r13d
    *(uint8_t*)0x7fff001fee2f = t1561;
    *(uint8_t*)0x7fff001fee2e = t1562;
    *(uint8_t*)0x7fff001fee2d = t1563;
    *(uint8_t*)0x7fff001fee2c = t1564;
    *(uint32_t*)0x7fff001fee2c = v18164;

    // 0x180f88e22: and r8d, r9d
    *(bytes<0>*)<sym> = t1565;

    // 0x180f88e25: and r15d, r9d
    *(bytes<0>*)<sym> = t1566;

    // 0x180f88e28: mov qword ptr [rbp - 0x68], r15
    *(uint8_t*)0x7fff001fedcf = t1567;
    *(uint8_t*)0x7fff001fedce = t1568;
    *(uint8_t*)0x7fff001fedcd = t1569;
    *(uint8_t*)0x7fff001fedcc = t1570;
    *(uint8_t*)0x7fff001fedcb = t1571;
    *(uint8_t*)0x7fff001fedca = t1572;
    *(uint8_t*)0x7fff001fedc9 = t1573;
    *(uint64_t*)0x7fff001fedc8 = v18192;

    // 0x180f88e2c: and r14d, r9d
    *(bytes<0>*)<sym> = t1574;

    // 0x180f88e39: mov qword ptr [rbp - 0x80], r9
    *(uint64_t*)0x7fff001fedb0 = v18222;

    // 0x180f88e48: mov dword ptr [rbp - 0xc4], r11d
    *(uint32_t*)0x7fff001fed6c = 0xf0;

    // 0x180f88e90: cmp ecx, r12d
    *(bytes<0>*)<sym> = t1575;

    // 0x180f88e97: cmp edx, r12d
    *(bytes<0>*)<sym> = t1576;

    // 0x180f88e9a: adc r9d, eax
    *(bytes<0>*)<sym> = t1577;

    // 0x180f88ea2: and ecx, r9d
    *(bytes<0>*)<sym> = t1578;

    // 0x180f88ea8: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88eb1: cmp edx, r8d
    *(bytes<0>*)<sym> = t1579;

    // 0x180f88eb7: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v18423;

    // 0x180f88ec4: cmp edi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f88edd: cmp dword ptr [rbp - 0x140], esi
    *(bytes<0>*)<sym> = t1580;

    // 0x180f88ee7: mov dword ptr [rbp - 0xd8], r10d
    *(uint32_t*)0x7fff001fed58 = t1581;

    // 0x180f88ef0: cmp r15d, r8d
    *(bytes<0>*)<sym> = t1582;

    // 0x180f88ef9: shr edx, 0x17
    *(bytes<0>*)<sym> = t1583;

    // 0x180f88efc: lea edx, [rdx + r9*2]
    *(bytes<0>*)<sym> = t1584;

    // 0x180f88f05: and edx, eax
    *(bytes<0>*)<sym> = t1585;

    // 0x180f88f14: add eax, ecx
    *(bytes<0>*)<sym> = t1586;

    // 0x180f88f19: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint64_t*)0x7fff001fed78 = v18406;

    // 0x180f88f29: add eax, ecx
    *(bytes<0>*)<sym> = t1587;

    // 0x180f88f44: and edx, r8d
    *(bytes<0>*)<sym> = t1588;

    // 0x180f88f52: mov dword ptr [rbp - 0x60], esi
    *(uint32_t*)0x7fff001fedd0 = 0xf0;

    // 0x180f88f68: add eax, esi
    *(bytes<0>*)<sym> = t1589;

    // 0x180f88f6d: mov qword ptr [rbp - 0x230], r13
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v18605;

    // 0x180f88f77: add eax, r10d
    *(bytes<0>*)<sym> = t1590;

    // 0x180f88f7d: mov qword ptr [rbp - 0x70], r15
    *(uint64_t*)0x7fff001fedc0 = v18514;

    // 0x180f88f81: sub eax, r10d
    *(bytes<0>*)<sym> = t1591;

    // 0x180f88f84: sub eax, edx
    *(bytes<0>*)<sym> = t1592;

    // 0x180f88f89: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t1593;
    *(uint8_t*)0x7fff001fed66 = t1594;
    *(uint8_t*)0x7fff001fed65 = t1595;
    *(uint8_t*)0x7fff001fed64 = t1596;
    *(uint8_t*)0x7fff001fed63 = t1597;
    *(uint8_t*)0x7fff001fed62 = t1598;
    *(uint8_t*)0x7fff001fed61 = t1599;
    *(uint64_t*)0x7fff001fed60 = v18628;

    // 0x180f88f92: and edx, r8d
    *(bytes<0>*)<sym> = t1600;

    // 0x180f88f95: mov dword ptr [rbp - 0x138], edx
    *(uint8_t*)0x7fff001fecfb = t1601;
    *(uint8_t*)0x7fff001fecfa = t1602;
    *(uint8_t*)0x7fff001fecf9 = t1603;
    *(uint32_t*)0x7fff001fecf8 = v18769;

    // 0x180f88f9e: cmp r14d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t1604;

    // 0x180f88fa6: mov r15d, r8d
    *(bytes<0>*)<sym> = t1605;

    // 0x180f88fa9: mov dword ptr [rbp - 4], r8d
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = t1606;
    *(uint32_t*)0x7fff001fee2c = t1605;

    // 0x180f88fad: mov qword ptr [rbp - 0x198], rdi
    *(uint8_t*)0x7fff001fec9f = t1607;
    *(uint8_t*)0x7fff001fec9e = t1608;
    *(uint8_t*)0x7fff001fec9d = t1609;
    *(uint8_t*)0x7fff001fec9c = t1610;
    *(uint8_t*)0x7fff001fec9b = t1611;
    *(uint8_t*)0x7fff001fec9a = t1612;
    *(uint8_t*)0x7fff001fec99 = t1613;
    *(uint64_t*)0x7fff001fec98 = v18557;

    // 0x180f88fb4: add ecx, edi
    *(bytes<0>*)<sym> = t1614;

    // 0x180f88fb6: add ecx, esi
    *(bytes<0>*)<sym> = t1615;

    // 0x180f88fbc: shr esi, 0x17
    *(bytes<0>*)<sym> = t1616;

    // 0x180f88fc8: lea r8d, [r10 + r12]
    *(bytes<0>*)<sym> = t1617;

    // 0x180f88fcc: mov dword ptr [rbp - 0x88], r8d
    *(uint8_t*)0x7fff001fedab = t1618;
    *(uint8_t*)0x7fff001fedaa = t1619;
    *(uint8_t*)0x7fff001feda9 = t1620;
    *(uint32_t*)0x7fff001feda8 = v18868;

    // 0x180f88fd3: sub ecx, r8d
    *(bytes<0>*)<sym> = t1621;

    // 0x180f88fd6: lea r12d, [rsi + rcx*2]
    *(bytes<0>*)<sym> = t1622;

    // 0x180f88fda: and r12d, dword ptr [rbp - 0x294]
    *(bytes<0>*)<sym> = t1623;

    // 0x180f88fe1: add r12d, r15d
    *(bytes<0>*)<sym> = t1624;

    // 0x180f88fe4: sub eax, r12d
    *(bytes<0>*)<sym> = t1625;

    // 0x180f88ff8: and r10d, eax
    *(bytes<0>*)<sym> = t1626;

    // 0x180f88ffb: mov dword ptr [rbp - 0x240], r10d
    *(uint8_t*)0x7fff001febf3 = t1627;
    *(uint8_t*)0x7fff001febf2 = t1628;
    *(uint8_t*)0x7fff001febf1 = t1629;
    *(uint32_t*)0x7fff001febf0 = v18936;

    // 0x180f89002: and ecx, eax
    *(bytes<0>*)<sym> = t1630;

    // 0x180f89004: mov dword ptr [rbp - 0x68], ecx
    *(uint8_t*)0x7fff001fedcb = t1631;
    *(uint8_t*)0x7fff001fedca = t1632;
    *(uint8_t*)0x7fff001fedc9 = t1633;
    *(uint32_t*)0x7fff001fedc8 = v18951;

    // 0x180f89007: and esi, eax
    *(bytes<0>*)<sym> = t1634;

    // 0x180f89009: mov dword ptr [rbp - 0x140], esi
    *(uint8_t*)0x7fff001fecf3 = t1635;
    *(uint8_t*)0x7fff001fecf2 = t1636;
    *(uint8_t*)0x7fff001fecf1 = t1637;
    *(uint32_t*)0x7fff001fecf0 = v18966;

    // 0x180f89028: cmp dword ptr [rbp - 0xc4], r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f8904d: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x25cde2;

    // 0x180f8905e: cmp edi, r10d
    *(bytes<0>*)<sym> = t1638;

    // 0x180f8908f: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v19158;

    // 0x180f8909f: add ecx, r13d
    *(bytes<0>*)<sym> = t1639;

    // 0x180f890b4: and ecx, edx
    *(bytes<0>*)<sym> = t1640;

    // 0x180f890bd: cmp ecx, edx
    *(bytes<0>*)<sym> = t1641;

    // 0x180f890c3: and edi, r13d
    *(bytes<0>*)<sym> = t1642;

    // 0x180f890c6: or edi, eax
    *(bytes<0>*)<sym> = t1643;

    // 0x180f890e0: mov dword ptr [rbp - 0x50], ecx
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x180f890e5: cmp r9d, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = 0x0;

    // 0x180f89104: cmp ebx, edx
    *(bytes<0>*)<sym> = 0xffda321e;

    // 0x180f8911a: cmp dword ptr [rbp - 0x150], r10d
    *(bytes<0>*)<sym> = t1644;

    // 0x180f89131: add ecx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t1645;

    // 0x180f89140: add ecx, r13d
    *(bytes<0>*)<sym> = t1646;

    // 0x180f89149: mov ebx, dword ptr [rbp - 0xd8]
    *(bytes<0>*)<sym> = t1581;

    // 0x180f8914f: add ecx, ebx
    *(bytes<0>*)<sym> = t1647;

    // 0x180f89155: sub ecx, r11d
    *(bytes<0>*)<sym> = t1648;

    // 0x180f89158: sub ecx, dword ptr [rbp - 0xd0]
    *(bytes<0>*)<sym> = t1649;

    // 0x180f89164: and ecx, r9d
    *(bytes<0>*)<sym> = t1650;

    // 0x180f89172: cmp r9d, r13d
    *(bytes<0>*)<sym> = t1651;

    // 0x180f89178: and ecx, ebx
    *(bytes<0>*)<sym> = t1652;

    // 0x180f8917a: or ecx, edx
    *(bytes<0>*)<sym> = t1653;

    // 0x180f89184: cmp dword ptr [rbp - 0x68], edx
    *(bytes<0>*)<sym> = t1654;

    // 0x180f8918d: add edx, dword ptr [rbp - 0x88]
    *(bytes<0>*)<sym> = t1655;

    // 0x180f89199: and edx, r8d
    *(bytes<0>*)<sym> = t1656;

    // 0x180f891ad: cmp r9d, r8d
    *(bytes<0>*)<sym> = t1657;

    // 0x180f891b3: and edx, r11d
    *(bytes<0>*)<sym> = t1658;

    // 0x180f891b6: or edx, ebx
    *(bytes<0>*)<sym> = t1659;

    // 0x180f891ba: cmp dword ptr [rbp - 0x140], r10d
    *(bytes<0>*)<sym> = t1660;

    // 0x180f891cb: sub r9d, r12d
    *(bytes<0>*)<sym> = t1661;

    // 0x180f891ce: and r9d, r13d
    *(bytes<0>*)<sym> = t1662;

    // 0x180f891da: cmp r9d, r10d
    *(bytes<0>*)<sym> = t1663;

    // 0x180f891eb: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = 0x41;
    *(uint8_t*)0x7fff001fee46 = 0x29;
    *(uint8_t*)0x7fff001fee45 = 0x40;
    *(uint8_t*)0x7fff001fee44 = 0xeb;
    *(uint8_t*)0x7fff001fee43 = 0x55;
    *(uint8_t*)0x7fff001fee42 = 0x2e;
    *(uint8_t*)0x7fff001fee41 = 0x4d;
    *(uint64_t*)0x7fff001fee40 = v19664;

    // 0x180f891f6: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t1664;
    *(uint8_t*)0x7fff001fee4e = t1665;
    *(uint8_t*)0x7fff001fee4d = t1666;
    *(uint8_t*)0x7fff001fee4c = t1667;
    *(uint8_t*)0x7fff001fee4b = t1668;
    *(uint8_t*)0x7fff001fee4a = t1669;
    *(uint8_t*)0x7fff001fee49 = t1670;
    *(uint64_t*)0x7fff001fee48 = v19677;

    // 0x180f89202: mov qword ptr [r12 + 0x38], r9
    *(uint8_t*)0x7fff001fee7f = t1671;
    *(uint8_t*)0x7fff001fee7e = t1672;
    *(uint8_t*)0x7fff001fee7d = t1673;
    *(uint8_t*)0x7fff001fee7c = t1674;
    *(uint8_t*)0x7fff001fee7b = t1675;
    *(uint8_t*)0x7fff001fee7a = t1676;
    *(uint8_t*)0x7fff001fee79 = t1677;
    *(uint64_t*)0x7fff001fee78 = v19690;

    // 0x180f8920e: mov qword ptr [r12 + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t1678;
    *(uint8_t*)0x7fff001feec6 = t1679;
    *(uint8_t*)0x7fff001feec5 = t1680;
    *(uint8_t*)0x7fff001feec4 = t1681;
    *(uint8_t*)0x7fff001feec3 = t1682;
    *(uint8_t*)0x7fff001feec2 = t1683;
    *(uint8_t*)0x7fff001feec1 = t1684;
    *(uint64_t*)0x7fff001feec0 = v19703;

    // 0x180f8921d: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = v19716;

    // 0x180f8922c: mov qword ptr [r12 + 0xa0], r9
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint64_t*)0x7fff001feee0 = v19729;

    // 0x180f8923b: mov qword ptr [r12 + 0xb8], r9
    *(uint8_t*)0x7fff001feeff = t1685;
    *(uint8_t*)0x7fff001feefe = t1686;
    *(uint8_t*)0x7fff001feefd = t1687;
    *(uint8_t*)0x7fff001feefc = t1688;
    *(uint8_t*)0x7fff001feefb = t1689;
    *(uint8_t*)0x7fff001feefa = t1690;
    *(uint8_t*)0x7fff001feef9 = t1691;
    *(uint64_t*)0x7fff001feef8 = v19742;

    // 0x180f8924a: mov qword ptr [r12 + 0xf0], r9
    *(uint8_t*)0x7fff001fef37 = t1692;
    *(uint8_t*)0x7fff001fef36 = t1693;
    *(uint8_t*)0x7fff001fef35 = t1694;
    *(uint8_t*)0x7fff001fef34 = t1695;
    *(uint8_t*)0x7fff001fef33 = t1696;
    *(uint8_t*)0x7fff001fef32 = t1697;
    *(uint8_t*)0x7fff001fef31 = t1698;
    *(uint64_t*)0x7fff001fef30 = v19755;

    // 0x180f89259: mov qword ptr [r12 + 0x120], r9
    *(uint8_t*)0x7fff001fef67 = t1699;
    *(uint8_t*)0x7fff001fef66 = t1700;
    *(uint8_t*)0x7fff001fef65 = t1701;
    *(uint8_t*)0x7fff001fef64 = t1702;
    *(uint8_t*)0x7fff001fef63 = t1703;
    *(uint8_t*)0x7fff001fef62 = t1704;
    *(uint8_t*)0x7fff001fef61 = t1705;
    *(uint64_t*)0x7fff001fef60 = v19768;

    // 0x180f89265: and r8d, dword ptr [rbp - 4]
    *(bytes<0>*)<sym> = t1706;

    // 0x180f89269: or r8d, ebx
    *(bytes<0>*)<sym> = t1707;

    // 0x180f89271: add eax, r8d
    *(bytes<0>*)<sym> = t1708;

    // 0x180f892b2: add esi, ecx
    *(bytes<0>*)<sym> = t1709;

    // 0x180f892b4: sub esi, eax
    *(bytes<0>*)<sym> = t1710;

    // 0x180f8933b: cmp rcx, qword ptr [rbp - 0x238]
    *(bytes<0>*)<sym> = v20044;

    // 0x180f89342: adc edx, dword ptr [rbp - 0x228]
    *(bytes<0>*)<sym> = t1711;

    // 0x180f8937a: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v20141;

    // 0x180f89461: mov qword ptr [r12 + 0x190], r10
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint64_t*)0x7fff001fefd0 = v20327;

    // 0x180f894f2: mov qword ptr [r12 + 0x198], r8
    *(uint8_t*)0x7fff001fefdf = 0xf5;
    *(uint8_t*)0x7fff001fefde = 0x25;
    *(uint8_t*)0x7fff001fefdd = 0x1d;
    *(uint8_t*)0x7fff001fefdc = 0x6f;
    *(uint8_t*)0x7fff001fefdb = 0x31;
    *(uint8_t*)0x7fff001fefda = 0x12;
    *(uint8_t*)0x7fff001fefd9 = 0x7c;
    *(uint64_t*)0x7fff001fefd8 = v20478;

    // 0x180f8953f: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = 0x60;
    *(uint8_t*)0x7fff001fefe6 = 0x37;
    *(uint8_t*)0x7fff001fefe5 = 0x4d;
    *(uint8_t*)0x7fff001fefe4 = 0x85;
    *(uint8_t*)0x7fff001fefe3 = 0xe2;
    *(uint8_t*)0x7fff001fefe2 = 0x61;
    *(uint8_t*)0x7fff001fefe1 = 0xb5;
    *(uint64_t*)0x7fff001fefe0 = v20557;

    // 0x180f8955b: mov qword ptr [r12 + 0x1a8], rax
    *(uint8_t*)0x7fff001fefef = t1712;
    *(uint8_t*)0x7fff001fefee = t1713;
    *(uint8_t*)0x7fff001fefed = t1714;
    *(uint8_t*)0x7fff001fefec = t1715;
    *(uint8_t*)0x7fff001fefeb = t1716;
    *(uint8_t*)0x7fff001fefea = t1717;
    *(uint8_t*)0x7fff001fefe9 = t1718;
    *(uint64_t*)0x7fff001fefe8 = v20586;

    // 0x180ae1b1d: push rbp
    *(uint8_t*)0x7fff001fee37 = t1719;
    *(uint8_t*)0x7fff001fee36 = t1720;
    *(uint8_t*)0x7fff001fee35 = t1721;
    *(uint8_t*)0x7fff001fee34 = t1722;
    *(uint8_t*)0x7fff001fee33 = t1723;
    *(uint8_t*)0x7fff001fee32 = t1724;
    *(uint8_t*)0x7fff001fee31 = t1725;
    *(uint64_t*)0x7fff001fee30 = v20758;

    // 0x180ae1b2c: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = 0x41;
    *(uint8_t*)0x7fff001fed3e = 0x29;
    *(uint8_t*)0x7fff001fed3d = 0x40;
    *(uint8_t*)0x7fff001fed3c = 0xeb;
    *(uint8_t*)0x7fff001fed3b = 0x55;
    *(uint8_t*)0x7fff001fed3a = 0x2e;
    *(uint8_t*)0x7fff001fed39 = 0x4d;
    *(uint64_t*)0x7fff001fed38 = v20785;

    // 0x180ae1b38: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t1726;
    *(uint8_t*)0x7fff001fed96 = t1727;
    *(uint8_t*)0x7fff001fed95 = t1728;
    *(uint8_t*)0x7fff001fed94 = t1729;
    *(uint8_t*)0x7fff001fed93 = t1730;
    *(uint8_t*)0x7fff001fed92 = t1731;
    *(uint8_t*)0x7fff001fed91 = t1732;
    *(uint64_t*)0x7fff001fed90 = v20798;

    // 0x180ae1b44: mov qword ptr [rbp - 0x128], rax
    *(uint8_t*)0x7fff001fed0f = t1733;
    *(uint8_t*)0x7fff001fed0e = t1734;
    *(uint8_t*)0x7fff001fed0d = t1735;
    *(uint8_t*)0x7fff001fed0c = t1736;
    *(uint8_t*)0x7fff001fed0b = t1737;
    *(uint8_t*)0x7fff001fed0a = t1738;
    *(uint8_t*)0x7fff001fed09 = t1739;
    *(uint64_t*)0x7fff001fed08 = v20811;

    // 0x180ae1b79: cmp r9, rax
    *(bytes<0>*)<sym> = 0xa92a66c5b582909a;

    // 0x180ae1bd2: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = t1740;
    *(uint8_t*)0x7fff001fecf6 = t1741;
    *(uint8_t*)0x7fff001fecf5 = t1742;
    *(uint8_t*)0x7fff001fecf4 = t1743;
    *(uint8_t*)0x7fff001fecf3 = t1744;
    *(uint8_t*)0x7fff001fecf2 = t1745;
    *(uint8_t*)0x7fff001fecf1 = t1746;
    *(uint64_t*)0x7fff001fecf0 = v20933;

    // 0x180ae1be1: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint8_t*)0x7fff001feceb = 0x0;
    *(uint8_t*)0x7fff001fecea = 0x0;
    *(uint8_t*)0x7fff001fece9 = 0x0;
    *(uint64_t*)0x7fff001fece8 = v20946;

    // 0x180ae1bf0: mov qword ptr [rbp - 0x150], rdx
    *(uint8_t*)0x7fff001fece7 = t1747;
    *(uint8_t*)0x7fff001fece6 = t1748;
    *(uint8_t*)0x7fff001fece5 = t1749;
    *(uint8_t*)0x7fff001fece4 = t1750;
    *(uint8_t*)0x7fff001fece3 = t1751;
    *(uint8_t*)0x7fff001fece2 = t1752;
    *(uint8_t*)0x7fff001fece1 = t1753;
    *(uint64_t*)0x7fff001fece0 = v20959;

    // 0x180ae1bff: mov qword ptr [rbp - 0x160], rdx
    *(uint8_t*)0x7fff001fecd7 = t1754;
    *(uint8_t*)0x7fff001fecd6 = t1755;
    *(uint8_t*)0x7fff001fecd5 = t1756;
    *(uint8_t*)0x7fff001fecd4 = t1757;
    *(uint8_t*)0x7fff001fecd3 = t1758;
    *(uint8_t*)0x7fff001fecd2 = t1759;
    *(uint8_t*)0x7fff001fecd1 = t1760;
    *(uint64_t*)0x7fff001fecd0 = v20972;

    // 0x180ae1c0e: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x60;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x4;
    *(uint64_t*)0x7fff001fed58 = v20985;

    // 0x180ae1c1d: mov qword ptr [rbp - 0x170], rdx
    *(uint8_t*)0x7fff001fecc7 = t1761;
    *(uint8_t*)0x7fff001fecc6 = t1762;
    *(uint8_t*)0x7fff001fecc5 = t1763;
    *(uint8_t*)0x7fff001fecc4 = t1764;
    *(uint8_t*)0x7fff001fecc3 = t1765;
    *(uint8_t*)0x7fff001fecc2 = t1766;
    *(uint8_t*)0x7fff001fecc1 = t1767;
    *(uint64_t*)0x7fff001fecc0 = v20998;

    // 0x180ae1c2c: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = t1768;
    *(uint8_t*)0x7fff001fecbe = t1769;
    *(uint8_t*)0x7fff001fecbd = t1770;
    *(uint8_t*)0x7fff001fecbc = t1771;
    *(uint8_t*)0x7fff001fecbb = t1772;
    *(uint8_t*)0x7fff001fecba = t1773;
    *(uint8_t*)0x7fff001fecb9 = t1774;
    *(uint64_t*)0x7fff001fecb8 = v21011;

    // 0x180ae1c3b: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v21024;

    // 0x180ae1c47: mov qword ptr [rbp - 0x188], rdx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v21037;

    // 0x180ae1c56: mov qword ptr [rbp - 0x180], rdx
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x0;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x0;
    *(uint64_t*)0x7fff001fecb0 = v21050;

    // 0x180ae1c65: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v21063;

    // 0x180ae1c86: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v20925;

    // 0x180ae1cd8: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v21153;

    // 0x180ae1d2a: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v21234;

    // 0x180ae1d7c: mov qword ptr [rdx + rcx], rsi
    *(uint64_t*)0x7fff001fec88 = v21315;

    // 0x180ae1d93: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v20874;

    // 0x180ae1db4: mov qword ptr [rbp - 0x130], rbx
    *(uint8_t*)0x7fff001fed07 = 0x1c;
    *(uint8_t*)0x7fff001fed06 = 0x31;
    *(uint8_t*)0x7fff001fed05 = 0xc5;
    *(uint8_t*)0x7fff001fed04 = 0x43;
    *(uint8_t*)0x7fff001fed03 = 0xf1;
    *(uint8_t*)0x7fff001fed02 = 0xa6;
    *(uint8_t*)0x7fff001fed01 = 0x84;
    *(uint64_t*)0x7fff001fed00 = v21380;

    // 0x180ae1dc8: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0xb0;
    *(uint8_t*)0x7fff001fecde = 0xea;
    *(uint8_t*)0x7fff001fecdd = 0xae;
    *(uint8_t*)0x7fff001fecdc = 0x32;
    *(uint8_t*)0x7fff001fecdb = 0x5;
    *(uint8_t*)0x7fff001fecda = 0x4b;
    *(uint8_t*)0x7fff001fecd9 = 0xb8;
    *(uint64_t*)0x7fff001fecd8 = v21400;

    // 0x180ae1dd2: mov qword ptr [rbp - 0x138], r11
    *(uint8_t*)0x7fff001fecff = 0xb0;
    *(uint8_t*)0x7fff001fecfe = 0xea;
    *(uint8_t*)0x7fff001fecfd = 0xae;
    *(uint8_t*)0x7fff001fecfc = 0x32;
    *(uint8_t*)0x7fff001fecfb = 0x5;
    *(uint8_t*)0x7fff001fecfa = 0x4b;
    *(uint8_t*)0x7fff001fecf9 = 0xb8;
    *(uint64_t*)0x7fff001fecf8 = v21419;

    // 0x180ae1ddc: mov qword ptr [rbp - 0x168], rdi
    *(uint8_t*)0x7fff001feccf = t1775;
    *(uint8_t*)0x7fff001fecce = t1776;
    *(uint8_t*)0x7fff001feccd = t1777;
    *(uint8_t*)0x7fff001feccc = t1778;
    *(uint8_t*)0x7fff001feccb = t1779;
    *(uint8_t*)0x7fff001fecca = t1780;
    *(uint8_t*)0x7fff001fecc9 = t1781;
    *(uint64_t*)0x7fff001fecc8 = v21438;

    // 0x180ae1df3: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x30bcc30f554fd12;

    // 0x180ae1e27: mov qword ptr [rbp - 0xd0], r11
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21480;

    // 0x180ae1e3f: mov qword ptr [rbp - 0x88], rdi
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v21558;

    // 0x180ae1e66: mov qword ptr [rbp - 0xa8], r10
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v20858;

    // 0x180ae1e81: mov qword ptr [rdx + rcx], rdi
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v21558;

    // 0x180ae1eb5: cmp r9, rax
    *(bytes<0>*)<sym> = 0x72b5410a7fe55360;

    // 0x180ae1ebf: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v21700;

    // 0x180ae1ec6: mov qword ptr [rbp - 0x28], r14
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xf0;
    *(uint64_t*)0x7fff001fee08 = v20826;

    // 0x180ae1ecd: mov qword ptr [rbp - 0x198], r8
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x1;
    *(uint8_t*)0x7fff001fec9b = 0x7f;
    *(uint8_t*)0x7fff001fec9a = 0xff;
    *(uint8_t*)0x7fff001fec99 = 0xb6;
    *(uint64_t*)0x7fff001fec98 = v20824;

    // 0x180ae1f3f: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v21875;

    // 0x180ae1f98: mov qword ptr [rbp - 0xb0], r9
    *(uint8_t*)0x7fff001fed87 = 0xf5;
    *(uint8_t*)0x7fff001fed86 = 0x25;
    *(uint8_t*)0x7fff001fed85 = 0x1d;
    *(uint8_t*)0x7fff001fed84 = 0x6f;
    *(uint8_t*)0x7fff001fed83 = 0x31;
    *(uint8_t*)0x7fff001fed82 = 0x12;
    *(uint8_t*)0x7fff001fed81 = 0x7c;
    *(uint64_t*)0x7fff001fed80 = v20828;

    // 0x180ae1fa2: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v21963;

    // 0x180ae1fb0: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = 0xff;
    *(uint8_t*)0x7fff001fee16 = 0xff;
    *(uint8_t*)0x7fff001fee15 = 0xff;
    *(uint8_t*)0x7fff001fee14 = 0xff;
    *(uint8_t*)0x7fff001fee13 = 0xff;
    *(uint8_t*)0x7fff001fee12 = 0xff;
    *(uint8_t*)0x7fff001fee11 = 0xfc;
    *(uint64_t*)0x7fff001fee10 = v21983;

    // 0x180ae1fd1: mov qword ptr [rbp - 0x80], r8
    *(uint64_t*)0x7fff001fedb0 = v22030;

    // 0x180ae1fe0: mov dword ptr [rbp - 0x40], eax
    *(uint32_t*)0x7fff001fedf0 = 0x0;

    // 0x180ae1ffb: cmp dil, 0x1f
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2002: cmp dil, cl
    *(bytes<0>*)<sym> = 0x1f;

    // 0x180ae2021: mov qword ptr [rbp - 0xe8], r12
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x7f;
    *(uint8_t*)0x7fff001fed4c = 0xff;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x1f;
    *(uint8_t*)0x7fff001fed49 = 0xee;
    *(uint64_t*)0x7fff001fed48 = v19662;

    // 0x180ae2037: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v22162;

    // 0x180ae2047: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = 0x0;

    // 0x180ae204f: test eax, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2063: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v22173;

    // 0x180ae206e: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v22294;

    // 0x180ae2074: cmp eax, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae20a3: mov qword ptr [rbp - 0x90], rsi
    *(uint64_t*)0x7fff001feda0 = v22387;

    // 0x180ae20af: test r9d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae20c1: cmp r9d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae20c9: test r10d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2163: mov qword ptr [rbp - 0x30], r9
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v22591;

    // 0x180ae218f: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v22706;

    // 0x180ae21b2: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v22760;

    // 0x180ae21fd: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v22849;

    // 0x180ae220e: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v22871;

    // 0x180ae223d: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x37;
    *(uint8_t*)0x7fff001fee1e = 0xbf;
    *(uint8_t*)0x7fff001fee1d = 0x21;
    *(uint8_t*)0x7fff001fee1c = 0x4a;
    *(uint8_t*)0x7fff001fee1b = 0x70;
    *(uint8_t*)0x7fff001fee1a = 0xf3;
    *(uint8_t*)0x7fff001fee19 = 0x5b;
    *(uint64_t*)0x7fff001fee18 = v22943;

    // 0x180ae2280: cmp dword ptr [rbp - 0x40], ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2288: cmp ecx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae22c6: cmp dword ptr [rbp - 0x98], r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae22d7: test r15d, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae22ea: cmp ebx, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae22f6: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2356: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v23378;

    // 0x180ae239f: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0xae;
    *(uint8_t*)0x7fff001fedc6 = 0xf1;
    *(uint8_t*)0x7fff001fedc5 = 0xed;
    *(uint8_t*)0x7fff001fedc4 = 0x40;
    *(uint8_t*)0x7fff001fedc3 = 0xb;
    *(uint8_t*)0x7fff001fedc2 = 0xd4;
    *(uint8_t*)0x7fff001fedc1 = 0x98;
    *(uint64_t*)0x7fff001fedc0 = v23470;

    // 0x180ae23f9: cmp r12d, r8d
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2400: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x309978;

    // 0x180ae243d: test esi, 0x3fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae244c: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x180ae2458: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x2eb5ad;

    // 0x180ae2472: mov qword ptr [rbp - 0x60], r12
    *(uint8_t*)0x7fff001fedd7 = 0xac;
    *(uint8_t*)0x7fff001fedd6 = 0x6f;
    *(uint8_t*)0x7fff001fedd5 = 0xbb;
    *(uint8_t*)0x7fff001fedd4 = 0xad;
    *(uint8_t*)0x7fff001fedd3 = 0x6b;
    *(uint8_t*)0x7fff001fedd2 = 0x70;
    *(uint8_t*)0x7fff001fedd1 = 0x9d;
    *(uint64_t*)0x7fff001fedd0 = v23814;

    // 0x180ae24a9: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x45;
    *(uint8_t*)0x7fff001fed9e = 0x4c;
    *(uint8_t*)0x7fff001fed9d = 0x50;
    *(uint8_t*)0x7fff001fed9c = 0xf;
    *(uint8_t*)0x7fff001fed9b = 0x7d;
    *(uint8_t*)0x7fff001fed9a = 0x41;
    *(uint8_t*)0x7fff001fed99 = 0xfe;
    *(uint64_t*)0x7fff001fed98 = v23883;

    // 0x180ae252a: mov qword ptr [rbp - 0x10], r15
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v24025;

    // 0x180ae254e: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xb5c837670c264007;

    // 0x180ae2554: mov dword ptr [rbp - 0x78], ebx
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint32_t*)0x7fff001fedb8 = 0x0;

    // 0x180ae2592: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x489a9f7511e580bb;

    // 0x180ae2599: mov qword ptr [rbp - 0x80], rdi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v24165;

    // 0x180ae25e2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x4843254fe19e0727;

    // 0x180ae25ec: mov dword ptr [rbp - 0xb8], edi
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x180ae2621: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = 0xce;
    *(uint8_t*)0x7fff001feda6 = 0x44;
    *(uint8_t*)0x7fff001feda5 = 0x10;
    *(uint8_t*)0x7fff001feda4 = 0x94;
    *(uint8_t*)0x7fff001feda3 = 0xfe;
    *(uint8_t*)0x7fff001feda2 = 0xac;
    *(uint8_t*)0x7fff001feda1 = 0x6c;
    *(uint64_t*)0x7fff001feda0 = v24333;

    // 0x180ae2731: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v24644;
```
