# Devirtualized pseudocode — chain driver_1403f8aa1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f8aa1` |
| seed | `0xf972c9a7249c4538` |
| insns_emulated | `4000` |
| expected_insns | `1885` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd255d2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1795 |
| raw mem_writes | 5608 |
| stmts after lifting | 3451 |
| constant-only writes before fold | 1732 |
| constant-only writes after fold  | 1732 |
| byte-stores coalesced | 156 |
| stmts killed by DCE | 1187 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.04 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd255d4
```

## CSE common sub-expressions

```
    t1 = (v4702 ^ v4698)
    t2 = (v4704 * v4698)
    t3 = (v4715 >> 0x3c)
    t4 = (v4724 >> 0x20)
    t5 = (v4726 >> (zext<64>(extract<7:0>(v4717)) & 0x3f))
    t6 = (v4742 ^ v4740)
    t7 = (v4746 * v4740)
    t8 = (v4757 >> 0x3c)
    t9 = (v4766 >> 0x20)
   t10 = (v4768 >> (zext<64>(extract<7:0>(v4759)) & 0x3f))
   t11 = (v4733 ^ v4711)
   t12 = (v4782 * v4698)
   t13 = (v4775 ^ v4753)
   t14 = (v4793 * v4740)
   t15 = (v4800 ^ v4789)
   t16 = (v4811 + v4804)
   t17 = (v4823 ^ v4821)
   t18 = (v4825 * v4821)
   t19 = (v4836 >> 0x3c)
   t20 = (v4845 >> 0x20)
   t21 = (v4847 >> (zext<64>(extract<7:0>(v4838)) & 0x3f))
   t22 = (v4854 ^ v4832)
   t23 = (v4861 * v4821)
   t24 = (v4868 ^ v4789)
   t25 = (v4879 ^ v4872)
   t26 = (v4890 ^ v4888)
   t27 = (v4892 * v4888)
   t28 = (v4903 >> 0x3c)
   t29 = (v4912 >> 0x20)
   t30 = (v4914 >> (zext<64>(extract<7:0>(v4905)) & 0x3f))
   t31 = (v4921 ^ v4899)
   t32 = (v4928 * v4888)
   t33 = (v4935 ^ v4789)
   t34 = (v4946 ^ v4939)
   t35 = (v4948 | v4881)
   t36 = concat(0x0, ((v4967 == 1) ? 0x1 : 0x0))
   t37 = (v4973 ^ v4971)
   t38 = (v4975 * v4971)
   t39 = (v4986 >> 0x3c)
   t40 = (v4995 >> 0x20)
   t41 = (v4997 >> (zext<64>(extract<7:0>(v4988)) & 0x3f))
   t42 = (v5004 ^ v4982)
   t43 = (v5011 * v4971)
   t44 = (v5018 ^ v4789)
   t45 = concat(0x0, ((v5044 == 1) ? 0x1 : 0x0))
   t46 = (v5052 ^ v5050)
   t47 = (v5054 * v5050)
   t48 = (v5065 >> 0x3c)
   t49 = (v5074 >> 0x20)
   t50 = (v5076 >> (zext<64>(extract<7:0>(v5067)) & 0x3f))
   t51 = zext<?>(v5090)
   t52 = (v5083 ^ v5061)
   t53 = (v5111 * v5050)
   t54 = (v5124 ^ v5122)
   t55 = (v5126 * v5122)
   t56 = (v5137 >> 0x3c)
   t57 = (v5146 >> 0x20)
   t58 = (v5148 >> (zext<64>(extract<7:0>(v5139)) & 0x3f))
   t59 = (v5155 ^ v5133)
   t60 = (v5162 * v5122)
   t61 = (v5169 ^ v5118)
   t62 = (v5182 ^ v5180)
   t63 = (v5184 * v5180)
   t64 = (v5195 >> 0x3c)
   t65 = (v5204 >> 0x20)
   t66 = (v5206 >> (zext<64>(extract<7:0>(v5197)) & 0x3f))
   t67 = (v5220 ^ v5173)
   t68 = (v5213 ^ v5191)
   t69 = (v5242 * v5180)
   t70 = (v5249 ^ v5118)
   t71 = (v5260 ^ v5253)
   t72 = (v4813 * v5098)
   t73 = (v5297 - v5280)
   t74 = (v5324 | v5262)
   t75 = concat(extract<63:8>(v5262), ((v5331 == 1) ? 0x1 : 0x0))
   t76 = (v5337 ^ v5335)
   t77 = (v5339 * v5335)
   t78 = (v5350 >> 0x3c)
   t79 = (v5359 >> 0x20)
   t80 = (v5361 >> (zext<64>(extract<7:0>(v5352)) & 0x3f))
   t81 = concat(extract<63:8>(v5262), 0x0)
   t82 = (v5368 ^ v5346)
   t83 = (v5382 * v5335)
   t84 = (v5389 ^ v5118)
   t85 = (v5400 ^ v5393)
   t86 = concat(0x0, ((v5414 == 1) ? 0x1 : 0x0))
   t87 = (v5433 ^ v5431)
   t88 = (v5435 * v5431)
   t89 = (v5446 >> 0x3c)
   t90 = (v5455 >> 0x20)
   t91 = (v5457 >> (zext<64>(extract<7:0>(v5448)) & 0x3f))
   t92 = (v5464 ^ v5442)
   t93 = (v5491 * v5431)
   t94 = (v5498 ^ v5118)
   t95 = (v5528 - v5520)
   t96 = (v5538 + v5530)
   t97 = (v5562 ^ v5560)
   t98 = (v5564 * v5560)
   t99 = (v5575 >> 0x3c)
  t100 = (v5584 >> 0x20)
  t101 = (v5586 >> (zext<64>(extract<7:0>(v5577)) & 0x3f))
  t102 = (v5602 ^ v5600)
  t103 = (v5604 * v5600)
  t104 = (v5615 >> 0x3c)
  t105 = (v5624 >> 0x20)
  t106 = (v5626 >> (zext<64>(extract<7:0>(v5617)) & 0x3f))
  t107 = (v5593 ^ v5571)
  t108 = (v5640 * v5560)
  t109 = (v5633 ^ v5611)
  t110 = (v5651 * v5600)
  t111 = (v5647 ^ v5658)
  t112 = (v5669 ^ v5662)
  t113 = (v5680 ^ v5678)
  t114 = (v5682 * v5678)
  t115 = (v5693 >> 0x3c)
  t116 = (v5702 >> 0x20)
  t117 = (v5704 >> (zext<64>(extract<7:0>(v5695)) & 0x3f))
  t118 = (v5711 ^ v5689)
  t119 = (v5718 * v5678)
  t120 = (v5725 ^ v5658)
  t121 = (v5736 ^ v5729)
  t122 = (v5756 - v5552)
  t123 = (v5738 | v5671)
  t124 = concat(extract<63:8>(v5783), ((v5788 == 1) ? 0x1 : 0x0))
  t125 = (v5794 ^ v5792)
  t126 = (v5796 * v5792)
  t127 = (v5807 >> 0x3c)
  t128 = (v5816 >> 0x20)
  t129 = (v5818 >> (zext<64>(extract<7:0>(v5809)) & 0x3f))
  t130 = concat(extract<63:8>(v5783), 0x0)
  t131 = (v5825 ^ v5803)
  t132 = (v5850 * v5792)
  t133 = (v5857 ^ v5658)
  t134 = concat(0x0, ((v5876 == 1) ? 0x1 : 0x0))
  t135 = (v5906 ^ v5904)
  t136 = (v5908 * v5904)
  t137 = (v5919 >> 0x3c)
  t138 = (v5928 >> 0x20)
  t139 = (v5930 >> (zext<64>(extract<7:0>(v5921)) & 0x3f))
  t140 = (v5937 ^ v5915)
  t141 = (v5944 * v5904)
  t142 = (v5951 ^ v5658)
  t143 = (v5973 - v5552)
  t144 = (v5991 + v5983)
  t145 = (v6001 * v2970)
  t146 = (v6007 ^ v4821)
  t147 = (v6009 * v4821)
  t148 = (v6022 >> 0x3c)
  t149 = (v6031 >> 0x20)
  t150 = (v6033 >> (zext<64>(extract<7:0>(v6024)) & 0x3f))
  t151 = (v6049 ^ v6047)
  t152 = (v6051 * v6047)
  t153 = (v6062 >> 0x3c)
  t154 = (v6071 >> 0x20)
  t155 = (v6073 >> (zext<64>(extract<7:0>(v6064)) & 0x3f))
  t156 = (v6040 ^ v6016)
  t157 = (v6087 * v6020)
  t158 = (v6080 ^ v6058)
  t159 = (v6098 * v6047)
  t160 = (v6105 ^ v6094)
  t161 = (v6116 ^ v6109)
  t162 = (v6127 ^ v6125)
  t163 = (v6129 * v6125)
  t164 = (v6140 >> 0x3c)
  t165 = (v6149 >> 0x20)
  t166 = (v6151 >> (zext<64>(extract<7:0>(v6142)) & 0x3f))
  t167 = (v6158 ^ v6136)
  t168 = (v6165 * v6125)
  t169 = (v6172 ^ v6094)
  t170 = (v6183 ^ v6176)
  t171 = (v6194 ^ v6192)
  t172 = (v6196 * v6192)
  t173 = (v6207 >> 0x3c)
  t174 = (v6216 >> 0x20)
  t175 = (v6218 >> (zext<64>(extract<7:0>(v6209)) & 0x3f))
  t176 = (v6185 | v6118)
  t177 = (v6225 ^ v6203)
  t178 = (v6239 * v6192)
  t179 = (v6246 ^ v6094)
  t180 = (v6257 ^ v6250)
  t181 = (v6293 - v6272)
  t182 = (v6272 + v2792)
  t183 = (v6259 | v6232)
  t184 = concat(0x0, ((v6348 == 1) ? 0x1 : 0x0))
  t185 = (v6354 ^ v6352)
  t186 = (v6356 * v6352)
  t187 = (v6367 >> 0x3c)
  t188 = (v6376 >> 0x20)
  t189 = (v6378 >> (zext<64>(extract<7:0>(v6369)) & 0x3f))
  t190 = (v6385 ^ v6363)
  t191 = (v6399 * v6352)
  t192 = (v6406 ^ v6094)
  t193 = (v6410 - v5552)
  t194 = (v6449 + v6441)
  t195 = -(v6527)
  t196 = (v6550 * v6527)
  t197 = -(v6556)
  t198 = (v6667 | v5222)
  t199 = (v6680 - v6682)
  t200 = (v6669 | v5262)
  t201 = concat(0x0, ((v6715 == 0) ? 0x1 : 0x0))
  t202 = concat(0x0, (((v6715 == 0) ? 0x1 : 0x0) | 0x1))
  t203 = concat(0x0, ((((v6715 == 0) ? 0x1 : 0x0) | 0x1) & 0x6b))
  t204 = zext<?>(v6758)
  t205 = (v6770 * v6763)
  t206 = (v6003 - v6682)
  t207 = (v6776 - v6772)
  t208 = (v6796 + v6682)
  t209 = (v6840 & 0xffffffffffffff00)
  t210 = (v6849 | v6842)
  t211 = (v6858 * v6851)
  t212 = (v6864 * v6851)
  t213 = (v6870 * v6838)
  t214 = (v6838 + v6866)
  t215 = (v6872 + v6866)
  t216 = (v6894 * v6876)
  t217 = (v6884 - v6896)
  t218 = (v6860 + v6896)
  t219 = (v6876 - v6896)
  t220 = (v6989 & v6999)
  t221 = (v6978 >> 0x26)
  t222 = zext<?>(v7033)
  t223 = zext<?>(v7049)
  t224 = zext<?>(v7073)
  t225 = (v7074 << 0x26)
  t226 = (v7096 * v7098)
  t227 = (v7098 - v7089)
  t228 = (v7114 * v7104)
  t229 = (v7100 - v7089)
  t230 = (v7121 + v7089)
  t231 = (v7125 - v7121)
  t232 = (v7104 - v7121)
  t233 = (v7285 * v7287)
  t234 = (v6763 * v7295)
  t235 = (v7307 - v7303)
  t236 = (v7295 - v7303)
  t237 = (v7386 + v5502)
  t238 = (v7412 + v7404)
  t239 = (v7485 * v6892)
  t240 = (v7491 * v6892)
  t241 = (v7497 + v7493)
  t242 = (v7519 + v7511)
  t243 = (v7541 + v7533)
  t244 = (v7563 + v7555)
  t245 = (v7585 + v7577)
  t246 = (v7607 + v7599)
  t247 = (v7487 + v2818)
  t248 = (v7677 + v7669)
  t249 = (v7679 + v6474)
  t250 = (v9642 ^ v9638)
  t251 = (v9644 * v9638)
  t252 = (v9655 >> 0x3c)
  t253 = (v9664 >> 0x20)
  t254 = (v9666 >> (zext<64>(extract<7:0>(v9657)) & 0x3f))
  t255 = (v9682 ^ v9680)
  t256 = (v9686 * v9680)
  t257 = (v9697 >> 0x3c)
  t258 = (v9706 >> 0x20)
  t259 = (v9708 >> (zext<64>(extract<7:0>(v9699)) & 0x3f))
  t260 = (v9673 ^ v9651)
  t261 = (v9722 * v9638)
  t262 = (v9715 ^ v9693)
  t263 = (v9733 * v9680)
  t264 = (v9740 ^ v9729)
  t265 = (v9751 + v9744)
  t266 = (v9763 ^ v9761)
  t267 = (v9765 * v9761)
  t268 = (v9776 >> 0x3c)
  t269 = (v9785 >> 0x20)
  t270 = (v9787 >> (zext<64>(extract<7:0>(v9778)) & 0x3f))
  t271 = (v9794 ^ v9772)
  t272 = (v9801 * v9761)
  t273 = (v9808 ^ v9729)
  t274 = (v9819 ^ v9812)
  t275 = (v9830 ^ v9828)
  t276 = (v9832 * v9828)
  t277 = (v9843 >> 0x3c)
  t278 = (v9852 >> 0x20)
  t279 = (v9854 >> (zext<64>(extract<7:0>(v9845)) & 0x3f))
  t280 = (v9861 ^ v9839)
  t281 = (v9868 * v9828)
  t282 = (v9875 ^ v9729)
  t283 = (v9886 ^ v9879)
  t284 = (v9888 | v9821)
  t285 = concat(0x0, ((v9907 == 1) ? 0x1 : 0x0))
  t286 = (v9913 ^ v9911)
  t287 = (v9915 * v9911)
  t288 = (v9926 >> 0x3c)
  t289 = (v9935 >> 0x20)
  t290 = (v9937 >> (zext<64>(extract<7:0>(v9928)) & 0x3f))
  t291 = (v9944 ^ v9922)
  t292 = (v9951 * v9911)
  t293 = (v9958 ^ v9729)
  t294 = concat(0x0, ((v9984 == 1) ? 0x1 : 0x0))
  t295 = (v9992 ^ v9990)
  t296 = (v9994 * v9990)
  t297 = (v10005 >> 0x3c)
  t298 = (v10014 >> 0x20)
  t299 = (v10016 >> (zext<64>(extract<7:0>(v10007)) & 0x3f))
  t300 = zext<?>(v10030)
  t301 = (v10023 ^ v10001)
  t302 = (v10051 * v9990)
  t303 = (v10064 ^ v10062)
  t304 = (v10066 * v10062)
  t305 = (v10077 >> 0x3c)
  t306 = (v10086 >> 0x20)
  t307 = (v10088 >> (zext<64>(extract<7:0>(v10079)) & 0x3f))
  t308 = (v10095 ^ v10073)
  t309 = (v10102 * v10062)
  t310 = (v10109 ^ v10058)
  t311 = (v10122 ^ v10120)
  t312 = (v10124 * v10120)
  t313 = (v10135 >> 0x3c)
  t314 = (v10144 >> 0x20)
  t315 = (v10146 >> (zext<64>(extract<7:0>(v10137)) & 0x3f))
  t316 = (v10160 ^ v10113)
  t317 = (v10153 ^ v10131)
  t318 = (v10182 * v10120)
  t319 = (v10189 ^ v10058)
  t320 = (v10200 ^ v10193)
  t321 = (v9753 * v10038)
  t322 = (v10237 - v10220)
  t323 = (v10264 | v10202)
  t324 = concat(extract<63:8>(v10202), ((v10271 == 1) ? 0x1 : 0x0))
  t325 = (v10277 ^ v10275)
  t326 = (v10279 * v10275)
  t327 = (v10290 >> 0x3c)
  t328 = (v10299 >> 0x20)
  t329 = (v10301 >> (zext<64>(extract<7:0>(v10292)) & 0x3f))
  t330 = concat(extract<63:8>(v10202), (((v10271 == 1) ? 0x1 : 0x0) & 0x1))
  t331 = (v10308 ^ v10286)
  t332 = (v10322 * v10275)
  t333 = (v10329 ^ v10058)
  t334 = (v10340 ^ v10333)
  t335 = concat(0x0, ((v10354 == 1) ? 0x1 : 0x0))
  t336 = (v10373 ^ v10371)
  t337 = (v10375 * v10371)
  t338 = (v10386 >> 0x3c)
  t339 = (v10395 >> 0x20)
  t340 = (v10397 >> (zext<64>(extract<7:0>(v10388)) & 0x3f))
  t341 = zext<?>(v10412)
  t342 = zext<?>(v10415)
  t343 = (v10404 ^ v10382)
  t344 = (v10434 * v10371)
  t345 = (v10441 ^ v10058)
  t346 = (v10260 + v10220)
  t347 = (v10471 - v10463)
  t348 = (v10481 + v10473)
  t349 = (v10483 * v10416)
  t350 = (v10491 + v10463)
  t351 = (v10505 ^ v10503)
  t352 = (v10507 * v10503)
  t353 = (v10518 >> 0x3c)
  t354 = (v10527 >> 0x20)
  t355 = (v10529 >> (zext<64>(extract<7:0>(v10520)) & 0x3f))
  t356 = (v10545 ^ v10543)
  t357 = (v10547 * v10543)
  t358 = (v10558 >> 0x3c)
  t359 = (v10567 >> 0x20)
  t360 = (v10569 >> (zext<64>(extract<7:0>(v10560)) & 0x3f))
  t361 = (v10536 ^ v10514)
  t362 = (v10583 * v10503)
  t363 = (v10576 ^ v10554)
  t364 = (v10594 * v10543)
  t365 = (v10590 ^ v10601)
  t366 = (v10612 ^ v10605)
  t367 = (v10623 ^ v10621)
  t368 = (v10625 * v10621)
  t369 = (v10636 >> 0x3c)
  t370 = (v10645 >> 0x20)
  t371 = (v10647 >> (zext<64>(extract<7:0>(v10638)) & 0x3f))
  t372 = (v10654 ^ v10632)
  t373 = (v10661 * v10621)
  t374 = (v10668 ^ v10601)
  t375 = (v10679 ^ v10672)
  t376 = (v10699 - v10495)
  t377 = (v10681 | v10614)
  t378 = concat(extract<63:8>(v10726), ((v10731 == 1) ? 0x1 : 0x0))
  t379 = (v10737 ^ v10735)
  t380 = (v10739 * v10735)
  t381 = (v10750 >> 0x3c)
  t382 = (v10759 >> 0x20)
  t383 = (v10761 >> (zext<64>(extract<7:0>(v10752)) & 0x3f))
  t384 = concat(extract<63:8>(v10726), 0x0)
  t385 = (v10768 ^ v10746)
  t386 = (v10793 * v10735)
  t387 = (v10800 ^ v10601)
  t388 = concat(0x0, ((v10819 == 1) ? 0x1 : 0x0))
  t389 = (v10849 ^ v10847)
  t390 = (v10851 * v10847)
  t391 = (v10862 >> 0x3c)
  t392 = (v10871 >> 0x20)
  t393 = (v10873 >> (zext<64>(extract<7:0>(v10864)) & 0x3f))
  t394 = (v10880 ^ v10858)
  t395 = (v10887 * v10847)
  t396 = (v10894 ^ v10601)
  t397 = (v10916 - v10495)
  t398 = (v10934 + v10926)
  t399 = (v10944 * v7910)
  t400 = (v10950 ^ v9761)
  t401 = (v10952 * v9761)
  t402 = (v10965 >> 0x3c)
  t403 = (v10974 >> 0x20)
  t404 = (v10976 >> (zext<64>(extract<7:0>(v10967)) & 0x3f))
  t405 = (v10992 ^ v10990)
  t406 = (v10994 * v10990)
  t407 = (v11005 >> 0x3c)
  t408 = (v11014 >> 0x20)
  t409 = (v11016 >> (zext<64>(extract<7:0>(v11007)) & 0x3f))
  t410 = (v10983 ^ v10959)
  t411 = (v11030 * v10963)
  t412 = (v11023 ^ v11001)
  t413 = (v11041 * v10990)
  t414 = (v11048 ^ v11037)
  t415 = (v11059 ^ v11052)
  t416 = (v11070 ^ v11068)
  t417 = (v11072 * v11068)
  t418 = (v11083 >> 0x3c)
  t419 = (v11092 >> 0x20)
  t420 = (v11094 >> (zext<64>(extract<7:0>(v11085)) & 0x3f))
  t421 = (v11101 ^ v11079)
  t422 = (v11108 * v11068)
  t423 = (v11115 ^ v11037)
  t424 = (v11126 ^ v11119)
  t425 = (v11137 ^ v11135)
  t426 = (v11139 * v11135)
  t427 = (v11150 >> 0x3c)
  t428 = (v11159 >> 0x20)
  t429 = (v11161 >> (zext<64>(extract<7:0>(v11152)) & 0x3f))
  t430 = (v11128 | v11061)
  t431 = (v11168 ^ v11146)
  t432 = (v11182 * v11135)
  t433 = (v11189 ^ v11037)
  t434 = (v11200 ^ v11193)
  t435 = (v11236 - v11215)
  t436 = (v11215 + v7732)
  t437 = (v11202 | v11175)
  t438 = concat(0x0, ((v11291 == 1) ? 0x1 : 0x0))
  t439 = (v11297 ^ v11295)
  t440 = (v11299 * v11295)
  t441 = (v11310 >> 0x3c)
  t442 = (v11319 >> 0x20)
  t443 = (v11321 >> (zext<64>(extract<7:0>(v11312)) & 0x3f))
  t444 = (v11328 ^ v11306)
  t445 = (v11342 * v11295)
  t446 = (v11349 ^ v11037)
  t447 = (v11353 - v10495)
  t448 = (v11392 + v11384)
  t449 = -(v11470)
  t450 = (v11480 | v10247)
  t451 = (v11472 * v11482)
  t452 = (v11493 * v11470)
  t453 = (v11470 + v11489)
  t454 = (v11495 - v11489)
  t455 = -(v11499)
  t456 = (v11610 | v10162)
  t457 = (v11623 - v11625)
  t458 = (v11612 | v10202)
  t459 = concat(0x0, ((v11658 == 0) ? 0x1 : 0x0))
  t460 = concat(0x0, (((v11658 == 0) ? 0x1 : 0x0) & 0xf8))
  t461 = zext<?>(v11701)
  t462 = (v11713 * v11706)
  t463 = (v10946 - v11625)
  t464 = (v11719 - v11715)
  t465 = (v11739 + v11625)
  t466 = (v11783 & 0xffffffffffffff00)
  t467 = (v11792 | v11785)
  t468 = (v11801 * v11794)
  t469 = (v11807 * v11794)
  t470 = (v11813 * v11781)
  t471 = (v11781 + v11809)
  t472 = (v11815 + v11809)
  t473 = (v11837 * v11819)
  t474 = (v11827 - v11839)
  t475 = (v11843 * v11482)
  t476 = (v11803 + v11839)
  t477 = (v11819 - v11839)
  t478 = (v11855 + v11851)
  t479 = (v11863 - v11851)
  t480 = (v11932 & v11942)
  t481 = (v11921 >> 0x26)
  t482 = zext<?>(v11976)
  t483 = zext<?>(v11992)
  t484 = zext<?>(v12016)
  t485 = (v12017 << 0x26)
  t486 = (v12039 * v12041)
  t487 = (v12041 - v12032)
  t488 = (v12057 * v12047)
  t489 = (v12043 - v12032)
  t490 = (v12064 + v12032)
  t491 = (v12068 - v12064)
  t492 = (v12047 - v12064)
  t493 = (v12228 * v12230)
  t494 = (v11706 * v12238)
  t495 = (v12250 - v12246)
  t496 = (v12238 - v12246)
  t497 = (v12329 + v10445)
  t498 = (v12331 * v12339)
  t499 = (v12345 - v12341)
  t500 = (v12355 + v12347)
  t501 = (v12377 - v12369)
  t502 = (v12369 + v7732)
  t503 = (v12395 + v12387)
  t504 = (v12428 * v11835)
  t505 = (v12434 * v11835)
  t506 = (v12440 + v12436)
  t507 = (v12436 - v12450)
  t508 = (v12462 + v12454)
  t509 = (v12464 * v12339)
  t510 = (v12454 - v12472)
  t511 = (v12484 + v12476)
  t512 = (v12506 + v12498)
  t513 = (v12528 + v12520)
  t514 = (v12550 + v12542)
  t515 = (v12430 + v7758)
  t516 = (v12564 + v12450)
  t517 = (v12572 + v12472)
  t518 = (v12620 + v12612)
  t519 = (v12622 + v11417)
  t520 = (v12806 * v12804)
  t521 = (v12812 >> 0x20)
  t522 = (v12821 >> 0x3c)
  t523 = (v12814 >> (zext<64>(extract<7:0>(v12823)) & 0x3f))
  t524 = (v12830 ^ v12808)
  t525 = (v12839 * v12804)
  t526 = (v12846 ^ v12800)
  t527 = (v12802 << 0x30)
  t528 = (v12857 | v12696)
  t529 = (v12871 * v12850)
  t530 = -(v12873)
  t531 = (v12889 * v12850)
  t532 = (v12895 ^ v12800)
  t533 = (v12897 ^ v12891)
  t534 = (v12911 * v12850)
  t535 = (v12917 - v12913)
  t536 = extract<63:56>(v2048)
  t537 = extract<55:48>(v2048)
  t538 = extract<47:40>(v2048)
  t539 = extract<39:32>(v2048)
  t540 = extract<31:24>(v2048)
  t541 = extract<23:16>(v2048)
  t542 = extract<15:8>(v2048)
  t543 = extract<63:56>(v2050)
  t544 = extract<55:48>(v2050)
  t545 = extract<47:40>(v2050)
  t546 = extract<39:32>(v2050)
  t547 = extract<31:24>(v2050)
  t548 = extract<23:16>(v2050)
  t549 = extract<15:8>(v2050)
  t550 = extract<63:56>(v2054)
  t551 = extract<55:48>(v2054)
  t552 = extract<47:40>(v2054)
  t553 = extract<39:32>(v2054)
  t554 = extract<31:24>(v2054)
  t555 = extract<23:16>(v2054)
  t556 = extract<15:8>(v2054)
  t557 = extract<63:56>(v2058)
  t558 = extract<55:48>(v2058)
  t559 = extract<47:40>(v2058)
  t560 = extract<39:32>(v2058)
  t561 = extract<31:24>(v2058)
  t562 = extract<23:16>(v2058)
  t563 = extract<15:8>(v2058)
  t564 = extract<63:56>(v2056)
  t565 = extract<55:48>(v2056)
  t566 = extract<47:40>(v2056)
  t567 = extract<39:32>(v2056)
  t568 = extract<31:24>(v2056)
  t569 = extract<23:16>(v2056)
  t570 = extract<15:8>(v2056)
  t571 = extract<63:56>(v2051)
  t572 = extract<55:48>(v2051)
  t573 = extract<47:40>(v2051)
  t574 = extract<39:32>(v2051)
  t575 = extract<31:24>(v2051)
  t576 = extract<23:16>(v2051)
  t577 = extract<15:8>(v2051)
  t578 = extract<63:56>(v2053)
  t579 = extract<55:48>(v2053)
  t580 = extract<47:40>(v2053)
  t581 = extract<39:32>(v2053)
  t582 = extract<31:24>(v2053)
  t583 = extract<23:16>(v2053)
  t584 = extract<15:8>(v2053)
  t585 = extract<63:56>(v2055)
  t586 = extract<55:48>(v2055)
  t587 = extract<47:40>(v2055)
  t588 = extract<39:32>(v2055)
  t589 = extract<31:24>(v2055)
  t590 = extract<23:16>(v2055)
  t591 = extract<15:8>(v2055)
  t592 = extract<63:56>(v2057)
  t593 = extract<55:48>(v2057)
  t594 = extract<47:40>(v2057)
  t595 = extract<39:32>(v2057)
  t596 = extract<31:24>(v2057)
  t597 = extract<23:16>(v2057)
  t598 = extract<15:8>(v2057)
  t599 = extract<63:56>(v2403)
  t600 = extract<55:48>(v2403)
  t601 = extract<47:40>(v2403)
  t602 = extract<39:32>(v2403)
  t603 = extract<31:24>(v2403)
  t604 = extract<23:16>(v2403)
  t605 = extract<15:8>(v2403)
  t606 = extract<63:56>(v2059)
  t607 = extract<55:48>(v2059)
  t608 = extract<47:40>(v2059)
  t609 = extract<39:32>(v2059)
  t610 = extract<31:24>(v2059)
  t611 = extract<23:16>(v2059)
  t612 = extract<15:8>(v2059)
  t613 = extract<63:56>(v2049)
  t614 = extract<55:48>(v2049)
  t615 = extract<47:40>(v2049)
  t616 = extract<39:32>(v2049)
  t617 = extract<31:24>(v2049)
  t618 = extract<23:16>(v2049)
  t619 = extract<15:8>(v2049)
  t620 = extract<63:56>(v2805)
  t621 = extract<55:48>(v2805)
  t622 = extract<47:40>(v2805)
  t623 = extract<39:32>(v2805)
  t624 = extract<31:24>(v2805)
  t625 = extract<23:16>(v2805)
  t626 = extract<15:8>(v2805)
  t627 = extract<63:56>(v2970)
  t628 = extract<55:48>(v2970)
  t629 = extract<47:40>(v2970)
  t630 = extract<39:32>(v2970)
  t631 = extract<31:24>(v2970)
  t632 = extract<23:16>(v2970)
  t633 = extract<15:8>(v2970)
  t634 = extract<63:56>(v2983)
  t635 = extract<55:48>(v2983)
  t636 = extract<47:40>(v2983)
  t637 = extract<39:32>(v2983)
  t638 = extract<31:24>(v2983)
  t639 = extract<23:16>(v2983)
  t640 = extract<15:8>(v2983)
  t641 = extract<63:56>(v3009)
  t642 = extract<55:48>(v3009)
  t643 = extract<47:40>(v3009)
  t644 = extract<39:32>(v3009)
  t645 = extract<31:24>(v3009)
  t646 = extract<23:16>(v3009)
  t647 = extract<15:8>(v3009)
  t648 = extract<63:56>(v3024)
  t649 = extract<55:48>(v3024)
  t650 = extract<47:40>(v3024)
  t651 = extract<39:32>(v3024)
  t652 = extract<31:24>(v3024)
  t653 = extract<23:16>(v3024)
  t654 = extract<15:8>(v3024)
  t655 = extract<63:56>(v3037)
  t656 = extract<55:48>(v3037)
  t657 = extract<47:40>(v3037)
  t658 = extract<39:32>(v3037)
  t659 = extract<31:24>(v3037)
  t660 = extract<23:16>(v3037)
  t661 = extract<15:8>(v3037)
  t662 = extract<63:56>(v3050)
  t663 = extract<55:48>(v3050)
  t664 = extract<47:40>(v3050)
  t665 = extract<39:32>(v3050)
  t666 = extract<31:24>(v3050)
  t667 = extract<23:16>(v3050)
  t668 = extract<15:8>(v3050)
  t669 = (v5022 - v5029)
  t670 = (extract<31:0>(v5048) & extract<31:0>(v4969))
  t671 = extract<63:56>(v5091)
  t672 = extract<55:48>(v5091)
  t673 = extract<47:40>(v5091)
  t674 = extract<39:32>(v5091)
  t675 = extract<31:24>(v5090)
  t676 = extract<23:16>(v5090)
  t677 = extract<15:8>(v5090)
  t678 = extract<63:56>(v5222)
  t679 = extract<55:48>(v5222)
  t680 = extract<47:40>(v5222)
  t681 = extract<39:32>(v5222)
  t682 = extract<31:24>(v5222)
  t683 = extract<23:16>(v5222)
  t684 = extract<15:8>(v5222)
  t685 = extract<63:56>(v5262)
  t686 = extract<55:48>(v5262)
  t687 = extract<47:40>(v5262)
  t688 = extract<39:32>(v5262)
  t689 = extract<31:24>(v5262)
  t690 = extract<23:16>(v5262)
  t691 = extract<15:8>(v5262)
  t692 = extract<63:56>(v5409)
  t693 = extract<55:48>(v5409)
  t694 = extract<47:40>(v5409)
  t695 = extract<39:32>(v5409)
  t696 = extract<31:24>(v5409)
  t697 = extract<23:16>(v5409)
  t698 = extract<15:8>(v5409)
  t699 = extract<63:56>(v5502)
  t700 = extract<55:48>(v5502)
  t701 = extract<47:40>(v5502)
  t702 = extract<39:32>(v5502)
  t703 = extract<31:24>(v5502)
  t704 = extract<23:16>(v5502)
  t705 = extract<15:8>(v5502)
  t706 = (v5861 - v5868)
  t707 = extract<63:56>(v5955)
  t708 = extract<55:48>(v5955)
  t709 = extract<47:40>(v5955)
  t710 = extract<39:32>(v5955)
  t711 = extract<31:24>(v5955)
  t712 = extract<23:16>(v5955)
  t713 = extract<15:8>(v5955)
  t714 = extract<63:56>(v6474)
  t715 = extract<55:48>(v6474)
  t716 = extract<47:40>(v6474)
  t717 = extract<39:32>(v6474)
  t718 = extract<31:24>(v6474)
  t719 = extract<23:16>(v6474)
  t720 = extract<15:8>(v6474)
  t721 = extract<63:56>(v6659)
  t722 = extract<55:48>(v6659)
  t723 = extract<47:40>(v6659)
  t724 = extract<39:32>(v6659)
  t725 = extract<31:24>(v6659)
  t726 = extract<23:16>(v6659)
  t727 = extract<15:8>(v6659)
  t728 = ((((v6715 == 0) ? 0x1 : 0x0) | 0x1) & 0x6b)
  t729 = zext<?>(v6757)
  t730 = extract<63:56>(v6804)
  t731 = extract<55:48>(v6804)
  t732 = extract<47:40>(v6804)
  t733 = extract<39:32>(v6804)
  t734 = extract<31:24>(v6804)
  t735 = extract<23:16>(v6804)
  t736 = extract<15:8>(v6804)
  t737 = extract<63:56>(v6955)
  t738 = extract<55:48>(v6955)
  t739 = extract<47:40>(v6955)
  t740 = extract<39:32>(v6955)
  t741 = extract<31:24>(v6955)
  t742 = extract<23:16>(v6955)
  t743 = extract<15:8>(v6955)
  t744 = extract<31:0>(v7024)
  t745 = (extract<31:0>(v7024) + zext<?>(v7043))
  t746 = (v7049 - (v7033 + zext<?>(v7067)))
  t747 = extract<63:56>(v7177)
  t748 = extract<55:48>(v7177)
  t749 = extract<47:40>(v7177)
  t750 = extract<39:32>(v7177)
  t751 = extract<31:24>(v7177)
  t752 = extract<23:16>(v7177)
  t753 = extract<15:8>(v7177)
  t754 = extract<63:56>(v7367)
  t755 = extract<55:48>(v7367)
  t756 = extract<47:40>(v7367)
  t757 = extract<39:32>(v7367)
  t758 = extract<31:24>(v7367)
  t759 = extract<23:16>(v7367)
  t760 = extract<15:8>(v7367)
  t761 = extract<63:56>(v7705)
  t762 = extract<55:48>(v7705)
  t763 = extract<47:40>(v7705)
  t764 = extract<39:32>(v7705)
  t765 = extract<31:24>(v7705)
  t766 = extract<23:16>(v7705)
  t767 = extract<15:8>(v7705)
  t768 = extract<63:56>(v7732)
  t769 = extract<55:48>(v7732)
  t770 = extract<47:40>(v7732)
  t771 = extract<39:32>(v7732)
  t772 = extract<31:24>(v7732)
  t773 = extract<23:16>(v7732)
  t774 = extract<15:8>(v7732)
  t775 = extract<63:56>(v7745)
  t776 = extract<55:48>(v7745)
  t777 = extract<47:40>(v7745)
  t778 = extract<39:32>(v7745)
  t779 = extract<31:24>(v7745)
  t780 = extract<23:16>(v7745)
  t781 = extract<15:8>(v7745)
  t782 = extract<63:56>(v7910)
  t783 = extract<55:48>(v7910)
  t784 = extract<47:40>(v7910)
  t785 = extract<39:32>(v7910)
  t786 = extract<31:24>(v7910)
  t787 = extract<23:16>(v7910)
  t788 = extract<15:8>(v7910)
  t789 = extract<63:56>(v7923)
  t790 = extract<55:48>(v7923)
  t791 = extract<47:40>(v7923)
  t792 = extract<39:32>(v7923)
  t793 = extract<31:24>(v7923)
  t794 = extract<23:16>(v7923)
  t795 = extract<15:8>(v7923)
  t796 = extract<63:56>(v7949)
  t797 = extract<55:48>(v7949)
  t798 = extract<47:40>(v7949)
  t799 = extract<39:32>(v7949)
  t800 = extract<31:24>(v7949)
  t801 = extract<23:16>(v7949)
  t802 = extract<15:8>(v7949)
  t803 = extract<63:56>(v7964)
  t804 = extract<55:48>(v7964)
  t805 = extract<47:40>(v7964)
  t806 = extract<39:32>(v7964)
  t807 = extract<31:24>(v7964)
  t808 = extract<23:16>(v7964)
  t809 = extract<15:8>(v7964)
  t810 = extract<63:56>(v7977)
  t811 = extract<55:48>(v7977)
  t812 = extract<47:40>(v7977)
  t813 = extract<39:32>(v7977)
  t814 = extract<31:24>(v7977)
  t815 = extract<23:16>(v7977)
  t816 = extract<15:8>(v7977)
  t817 = extract<63:56>(v7990)
  t818 = extract<55:48>(v7990)
  t819 = extract<47:40>(v7990)
  t820 = extract<39:32>(v7990)
  t821 = extract<31:24>(v7990)
  t822 = extract<23:16>(v7990)
  t823 = extract<15:8>(v7990)
  t824 = (v9962 - v9969)
  t825 = (extract<31:0>(v9988) & extract<31:0>(v9909))
  t826 = extract<63:56>(v10031)
  t827 = extract<55:48>(v10031)
  t828 = extract<47:40>(v10031)
  t829 = extract<39:32>(v10031)
  t830 = extract<31:24>(v10030)
  t831 = extract<23:16>(v10030)
  t832 = extract<15:8>(v10030)
  t833 = extract<63:56>(v10162)
  t834 = extract<55:48>(v10162)
  t835 = extract<47:40>(v10162)
  t836 = extract<39:32>(v10162)
  t837 = extract<31:24>(v10162)
  t838 = extract<23:16>(v10162)
  t839 = extract<15:8>(v10162)
  t840 = extract<63:56>(v10202)
  t841 = extract<55:48>(v10202)
  t842 = extract<47:40>(v10202)
  t843 = extract<39:32>(v10202)
  t844 = extract<31:24>(v10202)
  t845 = extract<23:16>(v10202)
  t846 = extract<15:8>(v10202)
  t847 = extract<63:56>(v10349)
  t848 = extract<55:48>(v10349)
  t849 = extract<47:40>(v10349)
  t850 = extract<39:32>(v10349)
  t851 = extract<31:24>(v10349)
  t852 = extract<23:16>(v10349)
  t853 = extract<15:8>(v10349)
  t854 = (((v10271 == 1) ? 0x1 : 0x0) & 0x1)
  t855 = zext<?>(v10411)
  t856 = (extract<31:0>(v10369) & v10412)
  t857 = extract<63:56>(v10416)
  t858 = extract<55:48>(v10416)
  t859 = extract<47:40>(v10416)
  t860 = extract<39:32>(v10416)
  t861 = extract<31:24>(v10415)
  t862 = extract<23:16>(v10415)
  t863 = extract<15:8>(v10415)
  t864 = extract<63:56>(v10445)
  t865 = extract<55:48>(v10445)
  t866 = extract<47:40>(v10445)
  t867 = extract<39:32>(v10445)
  t868 = extract<31:24>(v10445)
  t869 = extract<23:16>(v10445)
  t870 = extract<15:8>(v10445)
  t871 = (v10804 - v10811)
  t872 = extract<63:56>(v10898)
  t873 = extract<55:48>(v10898)
  t874 = extract<47:40>(v10898)
  t875 = extract<39:32>(v10898)
  t876 = extract<31:24>(v10898)
  t877 = extract<23:16>(v10898)
  t878 = extract<15:8>(v10898)
  t879 = extract<63:56>(v11417)
  t880 = extract<55:48>(v11417)
  t881 = extract<47:40>(v11417)
  t882 = extract<39:32>(v11417)
  t883 = extract<31:24>(v11417)
  t884 = extract<23:16>(v11417)
  t885 = extract<15:8>(v11417)
  t886 = extract<63:56>(v11602)
  t887 = extract<55:48>(v11602)
  t888 = extract<47:40>(v11602)
  t889 = extract<39:32>(v11602)
  t890 = extract<31:24>(v11602)
  t891 = extract<23:16>(v11602)
  t892 = extract<15:8>(v11602)
  t893 = (((v11658 == 0) ? 0x1 : 0x0) & 0xf8)
  t894 = zext<?>(v11700)
  t895 = extract<63:56>(v11747)
  t896 = extract<55:48>(v11747)
  t897 = extract<47:40>(v11747)
  t898 = extract<39:32>(v11747)
  t899 = extract<31:24>(v11747)
  t900 = extract<23:16>(v11747)
  t901 = extract<15:8>(v11747)
  t902 = extract<63:56>(v11898)
  t903 = extract<55:48>(v11898)
  t904 = extract<47:40>(v11898)
  t905 = extract<39:32>(v11898)
  t906 = extract<31:24>(v11898)
  t907 = extract<23:16>(v11898)
  t908 = extract<15:8>(v11898)
  t909 = extract<31:0>(v11967)
  t910 = (extract<31:0>(v11967) + zext<?>(v11986))
  t911 = (v11992 - (v11976 + zext<?>(v12010)))
  t912 = extract<63:56>(v12120)
  t913 = extract<55:48>(v12120)
  t914 = extract<47:40>(v12120)
  t915 = extract<39:32>(v12120)
  t916 = extract<31:24>(v12120)
  t917 = extract<23:16>(v12120)
  t918 = extract<15:8>(v12120)
  t919 = extract<63:56>(v12310)
  t920 = extract<55:48>(v12310)
  t921 = extract<47:40>(v12310)
  t922 = extract<39:32>(v12310)
  t923 = extract<31:24>(v12310)
  t924 = extract<23:16>(v12310)
  t925 = extract<15:8>(v12310)
  t926 = extract<63:56>(v12409)
  t927 = extract<55:48>(v12409)
  t928 = extract<47:40>(v12409)
  t929 = extract<39:32>(v12409)
  t930 = extract<31:24>(v12409)
  t931 = extract<23:16>(v12409)
  t932 = extract<15:8>(v12409)
  t933 = extract<63:56>(v12678)
  t934 = extract<55:48>(v12678)
  t935 = extract<47:40>(v12678)
  t936 = extract<39:32>(v12678)
  t937 = extract<31:24>(v12678)
  t938 = extract<23:16>(v12678)
  t939 = extract<15:8>(v12678)
  t940 = extract<63:56>(v12686)
  t941 = extract<55:48>(v12686)
  t942 = extract<47:40>(v12686)
  t943 = extract<39:32>(v12686)
  t944 = extract<31:24>(v12686)
  t945 = extract<23:16>(v12686)
  t946 = extract<15:8>(v12686)
  t947 = extract<63:56>(v12718)
  t948 = extract<55:48>(v12718)
  t949 = extract<47:40>(v12718)
  t950 = extract<39:32>(v12718)
  t951 = extract<31:24>(v12718)
  t952 = extract<23:16>(v12718)
  t953 = extract<15:8>(v12718)
  t954 = extract<63:56>(v12716)
  t955 = extract<55:48>(v12716)
  t956 = extract<47:40>(v12716)
  t957 = extract<39:32>(v12716)
  t958 = extract<31:24>(v12716)
  t959 = extract<23:16>(v12716)
  t960 = extract<15:8>(v12716)
  t961 = extract<7:0>(v12864)
  t962 = (0x2 * extract<7:0>(v12864))
  t963 = (0x3 * extract<7:0>(v12864))
  t964 = (0x4 * extract<7:0>(v12864))
  t965 = (0x5 * extract<7:0>(v12864))
  t966 = (0x6 * extract<7:0>(v12864))
  t967 = (0x7 * extract<7:0>(v12864))
  t968 = (0x8 * extract<7:0>(v12864))
  t969 = (0x9 * extract<7:0>(v12864))
  t970 = (0xa * extract<7:0>(v12864))
  t971 = (0xb * extract<7:0>(v12864))
  t972 = (0xc * extract<7:0>(v12864))
  t973 = (0xd * extract<7:0>(v12864))
  t974 = (0xe * extract<7:0>(v12864))
  t975 = (0xf * extract<7:0>(v12864))
  t976 = (0x10 * extract<7:0>(v12864))
  t977 = (0x11 * extract<7:0>(v12864))
  t978 = (0x12 * extract<7:0>(v12864))
  t979 = (0x13 * extract<7:0>(v12864))
  t980 = (0x14 * extract<7:0>(v12864))
  t981 = (0x15 * extract<7:0>(v12864))
  t982 = (0x16 * extract<7:0>(v12864))
  t983 = (0x17 * extract<7:0>(v12864))
  t984 = (0x18 * extract<7:0>(v12864))
  t985 = (0x19 * extract<7:0>(v12864))
  t986 = (0x1a * extract<7:0>(v12864))
  t987 = (0x1b * extract<7:0>(v12864))
  t988 = (0x1c * extract<7:0>(v12864))
  t989 = (0x1d * extract<7:0>(v12864))
  t990 = (0x1e * extract<7:0>(v12864))
  t991 = (0x1f * extract<7:0>(v12864))
  t992 = (0x20 * extract<7:0>(v12864))
  t993 = (0x21 * extract<7:0>(v12864))
  t994 = (0x22 * extract<7:0>(v12864))
  t995 = (0x23 * extract<7:0>(v12864))
  t996 = (0x24 * extract<7:0>(v12864))
  t997 = (0x25 * extract<7:0>(v12864))
  t998 = (0x26 * extract<7:0>(v12864))
  t999 = (0x27 * extract<7:0>(v12864))
  t1000 = (0x28 * extract<7:0>(v12864))
  t1001 = (0x29 * extract<7:0>(v12864))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140157339: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14154601c: mov rbp, rsp
    rbp = v2770;

    // 0x141546026: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x14154602e: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x14154603a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141546042: mov rbx, qword ptr [r12 + 0x198]
    rbx = v2731;

    // 0x14154605e: mov rax, rdi
    rax = v2833;

    // 0x141546098: mov r14, r8
    r14 = v2897;

    // 0x1415460b5: mov r11, rsi
    r11 = v2878;

    // 0x1415460bf: imul rdx, rsi
    rdx = v2853;

    // 0x1415460c9: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1415460d2: mov rax, qword ptr [r12 + 0x88]
    rax = v2058;

    // 0x1415460e1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415460ed: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1415460fc: mov r15, qword ptr [r12 + 0xf0]
    r15 = v2406;

    // 0x141546104: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141546113: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14154611f: mov rax, qword ptr [r12 + 0x170]
    rax = v2049;

    // 0x14154614d: mov rcx, rdi
    rcx = v2833;

    // 0x141546160: imul r8, rsi
    r8 = v3099;

    // 0x1415461b1: sub r8, rcx
    r8 = v3200;

    // 0x1415461db: add rcx, rsi
    rcx = v3129;

    // 0x1415461e1: sub rdi, r9
    rdi = v3268;

    // 0x1415461fb: add rcx, r9
    rcx = v3305;

    // 0x141546202: add rcx, rsi
    rcx = v3313;

    // 0x141546246: mov rdi, r15
    rdi = v3022;

    // 0x141546249: mov r12, r15
    r12 = v3022;

    // 0x14154624f: mov r13, r15
    r13 = v3022;

    // 0x141546260: mov r10, r15
    r10 = v3439;

    // 0x14154626e: mov r9, rsi
    r9 = v3452;

    // 0x14154627c: add r9, r14
    r9 = v3465;

    // 0x14154627f: mov rbx, r9
    rbx = v3469;

    // 0x141546282: add r9, r10
    r9 = v3445;

    // 0x1415462a2: add rax, rax
    rax = v3505;

    // 0x1415462af: add r9, r10
    r9 = v3520;

    // 0x1415462b2: mov r10, r9
    r10 = v3522;

    // 0x1415462b5: sub r9, rax
    r9 = v3522;

    // 0x1415462c3: add r12, rax
    r12 = v3540;

    // 0x1415462ca: add r15, r12
    r15 = v3548;

    // 0x1415462cd: mov rax, rdi
    rax = v3412;

    // 0x1415462df: add rsi, rax
    rsi = v3580;

    // 0x1415462e2: add rsi, r15
    rsi = v3563;

    // 0x1415462fe: mov r12, r11
    r12 = v3496;

    // 0x141546379: add r8, qword ptr [rbp - 0x10]
    r8 = v3346;

    // 0x14154637d: mov rax, r12
    rax = v3794;

    // 0x1415463a2: add rax, rdx
    rax = v3850;

    // 0x1415463c5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2996;

    // 0x1415463e6: mov rsi, rdi
    rsi = v3412;

    // 0x1415463f0: mov rdx, rdi
    rdx = v3412;

    // 0x1415463fd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3247;

    // 0x141546405: mov rcx, rsi
    rcx = v3916;

    // 0x141546419: add r8, rcx
    r8 = v3985;

    // 0x141546435: mov r9, rcx
    r9 = v4018;

    // 0x14154643a: mov r11, rdx
    r11 = v4022;

    // 0x141546459: mov r14, r9
    r14 = v4031;

    // 0x141546532: mov r15, qword ptr [rbp - 0x40]
    r15 = v4031;

    // 0x14154653e: mov rax, qword ptr [rbp - 0x18]
    rax = v4035;

    // 0x1415465b4: mov r9, qword ptr [rbp - 0x60]
    r9 = v3037;

    // 0x1415465b8: mov rdx, r9
    rdx = v4700;

    // 0x1415465bb: xor rdx, rax
    rdx = t1;

    // 0x1415465be: imul rdx, rax
    rdx = t2;

    // 0x1415465c2: mov rcx, rdx
    rcx = v4711;

    // 0x1415465c5: shr rcx, 0x3c
    rcx = t3;

    // 0x1415465c9: mov rdi, rdx
    rdi = v4711;

    // 0x1415465cc: shr rdi, 0x20
    rdi = t4;

    // 0x1415465d0: shr rdi, cl
    rdi = t5;

    // 0x1415465dd: mov r8, r9
    r8 = v4700;

    // 0x1415465e0: mov r14, r9
    r14 = v4700;

    // 0x1415465e3: xor r8, rsi
    r8 = t6;

    // 0x1415465e6: imul r8, rsi
    r8 = t7;

    // 0x1415465ea: mov rcx, r8
    rcx = v4753;

    // 0x1415465ed: shr rcx, 0x3c
    rcx = t8;

    // 0x1415465f1: mov r9, r8
    r9 = v4753;

    // 0x1415465f4: shr r9, 0x20
    r9 = t9;

    // 0x1415465f8: shr r9, cl
    r9 = t10;

    // 0x1415465fb: xor rdi, rdx
    rdi = t11;

    // 0x1415465fe: imul rdi, rax
    rdi = t12;

    // 0x141546602: xor r9, r8
    r9 = t13;

    // 0x141546605: imul r9, rsi
    r9 = t14;

    // 0x141546609: xor r9, rdi
    r9 = t15;

    // 0x141546616: add rdx, r9
    rdx = t16;

    // 0x141546623: mov rax, r14
    rax = v4744;

    // 0x141546626: xor rax, r13
    rax = t17;

    // 0x141546629: imul rax, r13
    rax = t18;

    // 0x14154662d: mov rcx, rax
    rcx = v4832;

    // 0x141546630: shr rcx, 0x3c
    rcx = t19;

    // 0x141546634: mov rsi, rax
    rsi = v4832;

    // 0x141546637: shr rsi, 0x20
    rsi = t20;

    // 0x14154663b: shr rsi, cl
    rsi = t21;

    // 0x14154663e: xor rsi, rax
    rsi = t22;

    // 0x141546641: imul rsi, r13
    rsi = t23;

    // 0x141546645: xor rsi, rdi
    rsi = t24;

    // 0x141546652: xor r8, rsi
    r8 = t25;

    // 0x14154665f: mov rsi, r14
    rsi = v4744;

    // 0x141546662: xor rsi, rax
    rsi = t26;

    // 0x141546665: imul rsi, rax
    rsi = t27;

    // 0x141546669: mov rcx, rsi
    rcx = v4899;

    // 0x14154666c: shr rcx, 0x3c
    rcx = t28;

    // 0x141546670: mov r9, rsi
    r9 = v4899;

    // 0x141546673: shr r9, 0x20
    r9 = t29;

    // 0x141546677: shr r9, cl
    r9 = t30;

    // 0x14154667a: xor r9, rsi
    r9 = t31;

    // 0x14154667d: imul r9, rax
    r9 = t32;

    // 0x141546681: xor r9, rdi
    r9 = t33;

    // 0x14154668e: xor rcx, r9
    rcx = t34;

    // 0x141546693: or rcx, r8
    rcx = t35;

    // 0x141546696: sete al
    rax = t36;

    // 0x1415466a3: mov r8, r14
    r8 = v4744;

    // 0x1415466a6: xor r8, rsi
    r8 = t37;

    // 0x1415466a9: imul r8, rsi
    r8 = t38;

    // 0x1415466ad: mov rcx, r8
    rcx = v4982;

    // 0x1415466b0: shr rcx, 0x3c
    rcx = t39;

    // 0x1415466b4: mov r9, r8
    r9 = v4982;

    // 0x1415466b7: shr r9, 0x20
    r9 = t40;

    // 0x1415466bb: shr r9, cl
    r9 = t41;

    // 0x1415466be: xor r9, r8
    r9 = t42;

    // 0x1415466c1: imul r9, rsi
    r9 = t43;

    // 0x1415466c5: xor r9, rdi
    r9 = t44;

    // 0x1415466d7: sete sil
    rsi = t45;

    // 0x1415466db: mov r9, rsi
    r9 = v5046;

    // 0x1415466e8: mov r8, r14
    r8 = v4744;

    // 0x1415466eb: xor r8, rsi
    r8 = t46;

    // 0x1415466ee: imul r8, rsi
    r8 = t47;

    // 0x1415466f2: mov rcx, r8
    rcx = v5061;

    // 0x1415466f5: shr rcx, 0x3c
    rcx = t48;

    // 0x1415466f9: mov rdi, r8
    rdi = v5061;

    // 0x1415466fc: shr rdi, 0x20
    rdi = t49;

    // 0x141546700: shr rdi, cl
    rdi = t50;

    // 0x141546703: and r9d, eax
    r9 = t51;

    // 0x141546706: mov r10, r9
    r10 = v5091;

    // 0x14154670d: xor rdi, r8
    rdi = t52;

    // 0x141546710: imul rdi, rsi
    rdi = t53;

    // 0x14154671e: mov r8, r14
    r8 = v4744;

    // 0x141546721: xor r8, rsi
    r8 = t54;

    // 0x141546724: imul r8, rsi
    r8 = t55;

    // 0x141546728: mov rcx, r8
    rcx = v5133;

    // 0x14154672b: shr rcx, 0x3c
    rcx = t56;

    // 0x14154672f: mov rax, r8
    rax = v5133;

    // 0x141546732: shr rax, 0x20
    rax = t57;

    // 0x141546736: shr rax, cl
    rax = t58;

    // 0x141546739: xor rax, r8
    rax = t59;

    // 0x14154673c: imul rax, rsi
    rax = t60;

    // 0x141546740: xor rax, rdi
    rax = t61;

    // 0x14154674d: mov r8, r14
    r8 = v4744;

    // 0x141546750: xor r8, rsi
    r8 = t62;

    // 0x141546753: imul r8, rsi
    r8 = t63;

    // 0x141546757: mov rcx, r8
    rcx = v5191;

    // 0x14154675a: shr rcx, 0x3c
    rcx = t64;

    // 0x14154675e: mov r9, r8
    r9 = v5191;

    // 0x141546761: shr r9, 0x20
    r9 = t65;

    // 0x141546765: shr r9, cl
    r9 = t66;

    // 0x141546772: xor rcx, rax
    rcx = t67;

    // 0x141546775: mov r12, rcx
    r12 = v5222;

    // 0x14154677f: xor r9, r8
    r9 = t68;

    // 0x141546782: imul r9, rsi
    r9 = t69;

    // 0x141546786: xor r9, rdi
    r9 = t70;

    // 0x141546793: xor rsi, r9
    rsi = t71;

    // 0x14154679d: imul rdx, r10
    rdx = t72;

    // 0x1415467a1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v2897;

    // 0x1415467a7: mov r11, qword ptr [rbp - 0x58]
    r11 = v2820;

    // 0x1415467b8: sub rax, rdx
    rax = t73;

    // 0x1415467c6: mov rcx, r12
    rcx = v5229;

    // 0x1415467c9: or rcx, rsi
    rcx = t74;

    // 0x1415467cc: sete sil
    rsi = t75;

    // 0x1415467da: mov r9, r14
    r9 = v4744;

    // 0x1415467dd: xor r9, r8
    r9 = t76;

    // 0x1415467e0: imul r9, r8
    r9 = t77;

    // 0x1415467e4: mov rcx, r9
    rcx = v5346;

    // 0x1415467e7: shr rcx, 0x3c
    rcx = t78;

    // 0x1415467eb: mov r10, r9
    r10 = v5346;

    // 0x1415467ee: shr r10, 0x20
    r10 = t79;

    // 0x1415467f2: shr r10, cl
    r10 = t80;

    // 0x1415467f5: and sil, bl
    rsi = t81;

    // 0x1415467f8: xor r10, r9
    r10 = t82;

    // 0x1415467fb: imul r10, r8
    r10 = t83;

    // 0x1415467ff: xor r10, rdi
    r10 = t84;

    // 0x14154680e: xor r8, r10
    r8 = t85;

    // 0x141546818: sete cl
    rcx = t86;

    // 0x14154681b: mov r10, rcx
    r10 = v5427;

    // 0x141546828: mov r9, r14
    r9 = v4744;

    // 0x14154682b: xor r9, r8
    r9 = t87;

    // 0x14154682e: imul r9, r8
    r9 = t88;

    // 0x141546832: mov rcx, r9
    rcx = v5442;

    // 0x141546835: shr rcx, 0x3c
    rcx = t89;

    // 0x141546839: mov rbx, r9
    rbx = v5442;

    // 0x14154683c: shr rbx, 0x20
    rbx = t90;

    // 0x141546840: shr rbx, cl
    rbx = t91;

    // 0x14154684e: xor rbx, r9
    rbx = t92;

    // 0x141546851: imul rbx, r8
    rbx = t93;

    // 0x141546855: xor rbx, rdi
    rbx = t94;

    // 0x14154685c: add rax, rdx
    rax = v5280;

    // 0x14154685f: mov rcx, rbx
    rcx = v5502;

    // 0x141546862: sub rcx, rax
    rcx = t95;

    // 0x14154686f: add rbx, rcx
    rbx = t96;

    // 0x141546876: add rbx, rax
    rbx = v5520;

    // 0x141546883: mov r8, r14
    r8 = v4744;

    // 0x141546886: xor r8, rsi
    r8 = t97;

    // 0x141546889: imul r8, rsi
    r8 = t98;

    // 0x14154688d: mov rcx, r8
    rcx = v5571;

    // 0x141546890: shr rcx, 0x3c
    rcx = t99;

    // 0x141546894: mov rax, r8
    rax = v5571;

    // 0x141546897: shr rax, 0x20
    rax = t100;

    // 0x14154689b: shr rax, cl
    rax = t101;

    // 0x1415468a8: mov r10, r14
    r10 = v4744;

    // 0x1415468ab: xor r10, r9
    r10 = t102;

    // 0x1415468ae: imul r10, r9
    r10 = t103;

    // 0x1415468b2: mov rcx, r10
    rcx = v5611;

    // 0x1415468b5: shr rcx, 0x3c
    rcx = t104;

    // 0x1415468b9: mov rdx, r10
    rdx = v5611;

    // 0x1415468bc: shr rdx, 0x20
    rdx = t105;

    // 0x1415468c0: shr rdx, cl
    rdx = t106;

    // 0x1415468c3: xor rax, r8
    rax = t107;

    // 0x1415468c6: imul rax, rsi
    rax = t108;

    // 0x1415468ca: xor rdx, r10
    rdx = t109;

    // 0x1415468cd: imul rdx, r9
    rdx = t110;

    // 0x1415468d1: xor rax, rdx
    rax = t111;

    // 0x1415468de: xor rsi, rax
    rsi = t112;

    // 0x1415468eb: mov r8, r14
    r8 = v4744;

    // 0x1415468ee: xor r8, rax
    r8 = t113;

    // 0x1415468f1: imul r8, rax
    r8 = t114;

    // 0x1415468f5: mov rcx, r8
    rcx = v5689;

    // 0x1415468f8: shr rcx, 0x3c
    rcx = t115;

    // 0x1415468fc: mov r9, r8
    r9 = v5689;

    // 0x1415468ff: shr r9, 0x20
    r9 = t116;

    // 0x141546903: shr r9, cl
    r9 = t117;

    // 0x141546906: xor r9, r8
    r9 = t118;

    // 0x141546909: imul r9, rax
    r9 = t119;

    // 0x14154690d: xor r9, rdx
    r9 = t120;

    // 0x14154691a: xor rax, r9
    rax = t121;

    // 0x14154691d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v2878;

    // 0x141546930: sub r12, rbx
    r12 = t122;

    // 0x14154693e: or rax, rsi
    rax = t123;

    // 0x141546941: sete al
    rax = t124;

    // 0x14154694e: mov r9, r14
    r9 = v4744;

    // 0x141546951: xor r9, rsi
    r9 = t125;

    // 0x141546954: imul r9, rsi
    r9 = t126;

    // 0x141546958: mov rcx, r9
    rcx = v5803;

    // 0x14154695b: shr rcx, 0x3c
    rcx = t127;

    // 0x14154695f: mov r11, r9
    r11 = v5803;

    // 0x141546962: shr r11, 0x20
    r11 = t128;

    // 0x141546966: shr r11, cl
    r11 = t129;

    // 0x141546969: mov rcx, qword ptr [rbp - 0x48]
    rcx = v4003;

    // 0x141546975: and al, dil
    rax = t130;

    // 0x141546978: xor r11, r9
    r11 = t131;

    // 0x14154697b: imul r11, rsi
    r11 = t132;

    // 0x14154697f: xor r11, rdx
    r11 = t133;

    // 0x141546994: sete cl
    rcx = t134;

    // 0x14154699c: mov r8, rcx
    r8 = v5884;

    // 0x1415469ad: mov rsi, r14
    rsi = v4744;

    // 0x1415469b0: xor rsi, rax
    rsi = t135;

    // 0x1415469b3: imul rsi, rax
    rsi = t136;

    // 0x1415469b7: mov rcx, rsi
    rcx = v5915;

    // 0x1415469ba: shr rcx, 0x3c
    rcx = t137;

    // 0x1415469be: mov rdi, rsi
    rdi = v5915;

    // 0x1415469c1: shr rdi, 0x20
    rdi = t138;

    // 0x1415469c5: shr rdi, cl
    rdi = t139;

    // 0x1415469c8: xor rdi, rsi
    rdi = t140;

    // 0x1415469cb: imul rdi, rax
    rdi = t141;

    // 0x1415469cf: xor rdi, rdx
    rdi = t142;

    // 0x1415469d6: mov rax, rdi
    rax = v5955;

    // 0x1415469d9: sub rax, rbx
    rax = t143;

    // 0x1415469dc: sub rax, r12
    rax = v5975;

    // 0x1415469e9: add r10, rax
    r10 = t144;

    // 0x1415469f6: imul r9, qword ptr [rbp - 0x68]
    r9 = t145;

    // 0x1415469fb: mov rsi, r9
    rsi = v6003;

    // 0x1415469fe: xor rsi, r13
    rsi = t146;

    // 0x141546a01: imul rsi, r13
    rsi = t147;

    // 0x141546a05: mov rax, r13
    rax = v4821;

    // 0x141546a08: mov rcx, rsi
    rcx = v6016;

    // 0x141546a0b: shr rcx, 0x3c
    rcx = t148;

    // 0x141546a0f: mov r13, rsi
    r13 = v6016;

    // 0x141546a12: shr r13, 0x20
    r13 = t149;

    // 0x141546a16: shr r13, cl
    r13 = t150;

    // 0x141546a23: mov r14, r9
    r14 = v6003;

    // 0x141546a26: xor r14, r11
    r14 = t151;

    // 0x141546a29: imul r14, r11
    r14 = t152;

    // 0x141546a2d: mov rcx, r14
    rcx = v6058;

    // 0x141546a30: shr rcx, 0x3c
    rcx = t153;

    // 0x141546a34: mov r15, r14
    r15 = v6058;

    // 0x141546a37: shr r15, 0x20
    r15 = t154;

    // 0x141546a3b: shr r15, cl
    r15 = t155;

    // 0x141546a3e: xor r13, rsi
    r13 = t156;

    // 0x141546a41: imul r13, rax
    r13 = t157;

    // 0x141546a45: xor r15, r14
    r15 = t158;

    // 0x141546a48: imul r15, r11
    r15 = t159;

    // 0x141546a4c: xor r15, r13
    r15 = t160;

    // 0x141546a59: xor rsi, r15
    rsi = t161;

    // 0x141546a66: mov r15, r9
    r15 = v6003;

    // 0x141546a69: xor r15, r11
    r15 = t162;

    // 0x141546a6c: imul r15, r11
    r15 = t163;

    // 0x141546a70: mov rcx, r15
    rcx = v6136;

    // 0x141546a73: shr rcx, 0x3c
    rcx = t164;

    // 0x141546a77: mov r14, r15
    r14 = v6136;

    // 0x141546a7a: shr r14, 0x20
    r14 = t165;

    // 0x141546a7e: shr r14, cl
    r14 = t166;

    // 0x141546a81: xor r14, r15
    r14 = t167;

    // 0x141546a84: imul r14, r11
    r14 = t168;

    // 0x141546a88: xor r14, r13
    r14 = t169;

    // 0x141546a95: xor r15, r14
    r15 = t170;

    // 0x141546aa2: mov rax, r9
    rax = v6003;

    // 0x141546aa5: xor rax, r11
    rax = t171;

    // 0x141546aa8: imul rax, r11
    rax = t172;

    // 0x141546aac: mov rcx, rax
    rcx = v6203;

    // 0x141546aaf: shr rcx, 0x3c
    rcx = t173;

    // 0x141546ab3: mov r14, rax
    r14 = v6203;

    // 0x141546ab6: shr r14, 0x20
    r14 = t174;

    // 0x141546aba: shr r14, cl
    r14 = t175;

    // 0x141546abd: or r15, rsi
    r15 = t176;

    // 0x141546ac0: xor r14, rax
    r14 = t177;

    // 0x141546ac3: imul r14, r11
    r14 = t178;

    // 0x141546ac7: xor r14, r13
    r14 = t179;

    // 0x141546ad4: xor rax, r14
    rax = t180;

    // 0x141546adf: add rsi, rbx
    rsi = v5552;

    // 0x141546ae2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v3247;

    // 0x141546ae8: mov r11, qword ptr [rbp - 0x58]
    r11 = v2820;

    // 0x141546af9: sub r14, rsi
    r14 = t181;

    // 0x141546afc: add rsi, qword ptr [rbp - 0x78]
    rsi = t182;

    // 0x141546b0b: add rsi, r14
    rsi = v6303;

    // 0x141546b11: or rax, r15
    rax = t183;

    // 0x141546b14: sete r8b
    r8 = t184;

    // 0x141546b22: mov rdx, r9
    rdx = v6003;

    // 0x141546b25: xor rdx, rax
    rdx = t185;

    // 0x141546b28: imul rdx, rax
    rdx = t186;

    // 0x141546b2c: mov rcx, rdx
    rcx = v6363;

    // 0x141546b2f: shr rcx, 0x3c
    rcx = t187;

    // 0x141546b33: mov r15, rdx
    r15 = v6363;

    // 0x141546b36: shr r15, 0x20
    r15 = t188;

    // 0x141546b3a: shr r15, cl
    r15 = t189;

    // 0x141546b40: xor r15, rdx
    r15 = t190;

    // 0x141546b43: imul r15, rax
    r15 = t191;

    // 0x141546b47: xor r15, r13
    r15 = t192;

    // 0x141546b4a: sub r15, rbx
    r15 = t193;

    // 0x141546b4d: sub r15, r12
    r15 = v6417;

    // 0x141546b50: sub r15, r10
    r15 = v6425;

    // 0x141546b53: sub r15, r14
    r15 = v6433;

    // 0x141546b60: add r12, r15
    r12 = t194;

    // 0x141546b6b: add r12, rsi
    r12 = v6328;

    // 0x141546b71: mov r14, r11
    r14 = v6284;

    // 0x141546b7a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v3065;

    // 0x141546b81: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v3680;

    // 0x141546b8c: add rdx, qword ptr [rbp - 0xa8]
    rdx = v3496;

    // 0x141546b93: mov rax, qword ptr [rbp - 0xc8]
    rax = v2805;

    // 0x141546b9a: sub rdi, rax
    rdi = t195;

    // 0x141546b9d: mov r13, qword ptr [rbp - 0x10]
    r13 = v5473;

    // 0x141546ba1: or r13, qword ptr [rbp - 0x18]
    r13 = v5307;

    // 0x141546bb3: imul rsi, rax
    rsi = t196;

    // 0x141546bb7: add rax, rdi
    rax = v6527;

    // 0x141546bba: sub rsi, rdi
    rsi = v6552;

    // 0x141546bcb: sub rdx, rax
    rdx = t197;

    // 0x141546bce: mov r10, qword ptr [rbp - 0x28]
    r10 = v5766;

    // 0x141546bd6: sub rcx, rax
    rcx = t197;

    // 0x141546bd9: add rax, rdx
    rax = v6556;

    // 0x141546bdc: sub rcx, rdx
    rcx = v6592;

    // 0x141546bdf: sub rsi, rdx
    rsi = v6564;

    // 0x141546be2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5884;

    // 0x141546bea: add rax, rcx
    rax = v6600;

    // 0x141546bed: sub rsi, rcx
    rsi = v6616;

    // 0x141546bf0: mov r11, r8
    r11 = v6392;

    // 0x141546bf3: or r11, qword ptr [rbp - 0x30]
    r11 = v6311;

    // 0x141546bfb: add rsi, rax
    rsi = v6630;

    // 0x141546bfe: mov r15, qword ptr [rbp - 0x88]
    r15 = v5409;

    // 0x141546c05: or r15, qword ptr [rbp - 0x90]
    r15 = t198;

    // 0x141546c11: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2970;

    // 0x141546c15: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3024;

    // 0x141546c1c: sub rbx, rdi
    rbx = t199;

    // 0x141546c1f: mov r8, rdx
    r8 = v6624;

    // 0x141546c22: or r8, r10
    r8 = v6586;

    // 0x141546c2a: or r15, qword ptr [rbp - 0x98]
    r15 = t200;

    // 0x141546c31: mov r15, qword ptr [rbp - 0xb0]
    r15 = v2673;

    // 0x141546c3f: setne dl
    rdx = t201;

    // 0x141546c42: or dl, cl
    rdx = t202;

    // 0x141546c44: and dl, al
    rdx = t203;

    // 0x141546c46: movzx esi, dl
    rsi = t204;

    // 0x141546c49: mov r10, r8
    r10 = v6694;

    // 0x141546c4c: or r10, rsi
    r10 = v6759;

    // 0x141546c4f: mov rcx, rbx
    rcx = v6684;

    // 0x141546c52: imul rcx, r10
    rcx = t205;

    // 0x141546c56: sub r9, rdi
    r9 = t206;

    // 0x141546c59: sub r9, rcx
    r9 = t207;

    // 0x141546c60: add r9, rcx
    r9 = v6772;

    // 0x141546c63: add r9, rdi
    r9 = t208;

    // 0x141546c72: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v2983;

    // 0x141546c79: mov rax, rbx
    rax = v6838;

    // 0x141546c7c: and rax, 0xffffffffffffff00
    rax = t209;

    // 0x141546c86: or rdx, rax
    rdx = t210;

    // 0x141546c93: imul rax, rdx
    rax = t211;

    // 0x141546ca1: imul r9, rdx
    r9 = t212;

    // 0x141546caf: imul rdx, rbx
    rdx = t213;

    // 0x141546cb3: add rbx, r9
    rbx = t214;

    // 0x141546cb6: add rdx, r9
    rdx = t215;

    // 0x141546cb9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v5091;

    // 0x141546cbd: mov r9, rdi
    r9 = v6892;

    // 0x141546cc0: imul r9, rbx
    r9 = t216;

    // 0x141546cc4: sub rdx, r9
    rdx = t217;

    // 0x141546ccb: add rax, r9
    rax = t218;

    // 0x141546cce: sub rbx, r9
    rbx = t219;

    // 0x141546cd1: add rax, rdx
    rax = v6912;

    // 0x141546cd4: sub rbx, rdx
    rbx = v6920;

    // 0x141546cd7: or r8, r11
    r8 = v6648;

    // 0x141546cde: add rbx, rax
    rbx = v6928;

    // 0x141546ce8: mov r13, qword ptr [rbp - 0x70]
    r13 = v3065;

    // 0x141546cec: mov rax, r13
    rax = v6974;

    // 0x141546cef: mov r8, qword ptr [rbp - 0x60]
    r8 = v3037;

    // 0x141546cf3: or rax, r8
    rax = v6978;

    // 0x141546cf6: lea rdx, [r8 + r13]
    rdx = v6978;

    // 0x141546cfa: mov rcx, rdx
    rcx = v6987;

    // 0x141546d0a: mov r9, r13
    r9 = v6974;

    // 0x141546d10: and rcx, rax
    rcx = t220;

    // 0x141546d17: shr r8, 0x26
    r8 = t221;

    // 0x141546d1e: or ebx, r8d
    rbx = t222;

    // 0x141546d24: adc r13d, r8d
    r13 = t223;

    // 0x141546d2d: sbb r13d, ebx
    r13 = t224;

    // 0x141546d30: shl r13, 0x26
    r13 = t225;

    // 0x141546d34: or r13, rdx
    r13 = v7082;

    // 0x141546d41: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3009;

    // 0x141546d48: imul rax, rdx
    rax = t226;

    // 0x141546d4c: sub rdx, r13
    rdx = t227;

    // 0x141546d4f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v5766;

    // 0x141546d53: or rsi, rbx
    rsi = v6759;

    // 0x141546d56: imul rsi, rdx
    rsi = t228;

    // 0x141546d5a: sub rax, r13
    rax = t229;

    // 0x141546d5d: lea r8, [rsi + r13]
    r8 = t230;

    // 0x141546d61: sub rax, rsi
    rax = t231;

    // 0x141546d64: sub rdx, rsi
    rdx = t232;

    // 0x141546d67: mov r9, qword ptr [rbp - 0x20]
    r9 = v5884;

    // 0x141546d6f: add r8, rax
    r8 = v7133;

    // 0x141546d72: sub rdx, rax
    rdx = v7143;

    // 0x141546d79: add rdx, r8
    rdx = v7157;

    // 0x141546d8d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3794;

    // 0x141546d98: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3412;

    // 0x141546d9f: sub rdx, rcx
    rdx = v7198;

    // 0x141546da6: sub rax, rcx
    rax = v7200;

    // 0x141546da9: sub rax, rdx
    rax = v7218;

    // 0x141546db0: add rax, rdx
    rax = v7214;

    // 0x141546db3: add rcx, rax
    rcx = v7238;

    // 0x141546dbd: add rax, rcx
    rax = v7246;

    // 0x141546dd1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v3050;

    // 0x141546dd8: imul rax, rcx
    rax = t233;

    // 0x141546ddc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v3659;

    // 0x141546de3: sub rcx, rdx
    rcx = v7287;

    // 0x141546de6: imul r10, rcx
    r10 = t234;

    // 0x141546dea: sub rax, rdx
    rax = v7289;

    // 0x141546ded: add rdx, r10
    rdx = v7303;

    // 0x141546df0: sub rax, r10
    rax = t235;

    // 0x141546df3: sub rcx, r10
    rcx = t236;

    // 0x141546df6: mov r10, qword ptr [rbp - 0x30]
    r10 = v6311;

    // 0x141546dfe: add rdx, rax
    rdx = v7315;

    // 0x141546e01: sub rcx, rax
    rcx = v7331;

    // 0x141546e04: mov r11, qword ptr [rbp - 0x38]
    r11 = v6392;

    // 0x141546e0c: add rcx, rdx
    rcx = v7345;

    // 0x141546e20: add rax, qword ptr [rbp - 0x50]
    rax = t237;

    // 0x141546e24: mov r8, qword ptr [rbp - 0x10]
    r8 = v5473;

    // 0x141546e2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v5955;

    // 0x141546e30: sub rdx, rax
    rdx = v7402;

    // 0x141546e3d: add rcx, rdx
    rcx = t238;

    // 0x141546e44: add rcx, rax
    rcx = v7398;

    // 0x141546e51: sub rax, rcx
    rax = v7434;

    // 0x141546e54: add rcx, qword ptr [rbp - 0x78]
    rcx = v2792;

    // 0x141546e69: add rdx, rax
    rdx = v7454;

    // 0x141546e7d: imul rax, rdi
    rax = t239;

    // 0x141546e8b: imul rsi, rdi
    rsi = t240;

    // 0x141546e99: add rcx, rsi
    rcx = t241;

    // 0x141546ea1: sub rsi, rcx
    rsi = v7493;

    // 0x141546eae: add rdi, rsi
    rdi = t242;

    // 0x141546eb5: sub rsi, rdi
    rsi = v7511;

    // 0x141546ec2: add r8, rsi
    r8 = t243;

    // 0x141546ec9: sub rsi, r8
    rsi = v7533;

    // 0x141546ed6: add rdx, rsi
    rdx = t244;

    // 0x141546edd: sub rsi, rdx
    rsi = v7555;

    // 0x141546eea: add r9, rsi
    r9 = t245;

    // 0x141546ef1: sub rsi, r9
    rsi = v7577;

    // 0x141546efe: add r10, rsi
    r10 = t246;

    // 0x141546f05: add rax, qword ptr [rbp - 0xf8]
    rax = t247;

    // 0x141546f0c: add rax, rcx
    rax = v7621;

    // 0x141546f0f: add rax, rdi
    rax = v7629;

    // 0x141546f12: add rax, r8
    rax = v7637;

    // 0x141546f15: add rax, rdx
    rax = v7645;

    // 0x141546f18: add rax, r9
    rax = v7653;

    // 0x141546f1b: add rax, r10
    rax = v7661;

    // 0x141546f28: add rcx, rax
    rcx = t248;

    // 0x141546f2b: add rcx, r12
    rcx = t249;

    // 0x141546f2e: mov r12, r15
    r12 = v6717;

    // 0x141546f38: pop rbp
    rbp = v2057;

    // 0x14154601c: mov rbp, rsp
    rbp = v7710;

    // 0x141546026: mov rax, qword ptr [r12]
    rax = v6474;

    // 0x14154602e: mov rax, qword ptr [r12 + 8]
    rax = v6659;

    // 0x14154603a: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x141546042: mov rbx, qword ptr [r12 + 0x198]
    rbx = v7466;

    // 0x14154605e: mov rax, rdi
    rax = v7773;

    // 0x141546098: mov r14, r8
    r14 = v7837;

    // 0x1415460b5: mov r11, rsi
    r11 = v7818;

    // 0x1415460c6: add rcx, rdx
    rcx = v7894;

    // 0x1415460c9: mov rax, qword ptr [r12 + 0x30]
    rax = v6804;

    // 0x1415460d2: mov rax, qword ptr [r12 + 0x88]
    rax = v6955;

    // 0x1415460e1: mov r9, qword ptr [r12 + 0xa8]
    r9 = v2315;

    // 0x1415460ed: mov rax, qword ptr [r12 + 0xe8]
    rax = v7177;

    // 0x1415460fc: mov r15, qword ptr [r12 + 0xf0]
    r15 = v7266;

    // 0x141546104: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x141546113: mov rax, qword ptr [r12 + 0x158]
    rax = v2059;

    // 0x14154611f: mov rax, qword ptr [r12 + 0x170]
    rax = v7367;

    // 0x14154614d: mov rcx, rdi
    rcx = v7773;

    // 0x141546167: add rdx, r8
    rdx = v8051;

    // 0x1415461aa: imul rcx, r14
    rcx = v8111;

    // 0x1415461e1: sub rdi, r9
    rdi = v8208;

    // 0x1415461fb: add rcx, r9
    rcx = v8245;

    // 0x141546202: add rcx, rsi
    rcx = v8253;

    // 0x141546246: mov rdi, r15
    rdi = v7962;

    // 0x141546249: mov r12, r15
    r12 = v7962;

    // 0x14154624f: mov r13, r15
    r13 = v7962;

    // 0x141546260: mov r10, r15
    r10 = v8379;

    // 0x14154626e: mov r9, rsi
    r9 = v8392;

    // 0x14154627c: add r9, r14
    r9 = v8405;

    // 0x14154627f: mov rbx, r9
    rbx = v8409;

    // 0x141546282: add r9, r10
    r9 = v8385;

    // 0x1415462a2: add rax, rax
    rax = v8445;

    // 0x1415462af: add r9, r10
    r9 = v8460;

    // 0x1415462b2: mov r10, r9
    r10 = v8462;

    // 0x1415462b5: sub r9, rax
    r9 = v8462;

    // 0x1415462c3: add r12, rax
    r12 = v8480;

    // 0x1415462ca: add r15, r12
    r15 = v8488;

    // 0x1415462cd: mov rax, rdi
    rax = v8352;

    // 0x1415462df: add rsi, rax
    rsi = v8520;

    // 0x1415462e2: add rsi, r15
    rsi = v8503;

    // 0x1415462e5: imul r8, qword ptr [rbp - 0x28]
    r8 = v8331;

    // 0x1415462fe: mov r12, r11
    r12 = v8436;

    // 0x14154637d: mov rax, r12
    rax = v8734;

    // 0x1415463a2: add rax, rdx
    rax = v8782;

    // 0x1415463c5: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7936;

    // 0x1415463e6: mov rsi, rdi
    rsi = v8352;

    // 0x1415463f0: mov rdx, rdi
    rdx = v8352;

    // 0x1415463fd: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8187;

    // 0x141546405: mov rcx, rsi
    rcx = v8856;

    // 0x141546419: add r8, rcx
    r8 = v8925;

    // 0x141546435: mov r9, rcx
    r9 = v8958;

    // 0x14154643a: mov r11, rdx
    r11 = v8962;

    // 0x141546459: mov r14, r9
    r14 = v8971;

    // 0x141546532: mov r15, qword ptr [rbp - 0x40]
    r15 = v8971;

    // 0x14154653e: mov rax, qword ptr [rbp - 0x18]
    rax = v8975;

    // 0x1415465b4: mov r9, qword ptr [rbp - 0x60]
    r9 = v7977;

    // 0x1415465b8: mov rdx, r9
    rdx = v9640;

    // 0x1415465bb: xor rdx, rax
    rdx = t250;

    // 0x1415465be: imul rdx, rax
    rdx = t251;

    // 0x1415465c2: mov rcx, rdx
    rcx = v9651;

    // 0x1415465c5: shr rcx, 0x3c
    rcx = t252;

    // 0x1415465c9: mov rdi, rdx
    rdi = v9651;

    // 0x1415465cc: shr rdi, 0x20
    rdi = t253;

    // 0x1415465d0: shr rdi, cl
    rdi = t254;

    // 0x1415465dd: mov r8, r9
    r8 = v9640;

    // 0x1415465e0: mov r14, r9
    r14 = v9640;

    // 0x1415465e3: xor r8, rsi
    r8 = t255;

    // 0x1415465e6: imul r8, rsi
    r8 = t256;

    // 0x1415465ea: mov rcx, r8
    rcx = v9693;

    // 0x1415465ed: shr rcx, 0x3c
    rcx = t257;

    // 0x1415465f1: mov r9, r8
    r9 = v9693;

    // 0x1415465f4: shr r9, 0x20
    r9 = t258;

    // 0x1415465f8: shr r9, cl
    r9 = t259;

    // 0x1415465fb: xor rdi, rdx
    rdi = t260;

    // 0x1415465fe: imul rdi, rax
    rdi = t261;

    // 0x141546602: xor r9, r8
    r9 = t262;

    // 0x141546605: imul r9, rsi
    r9 = t263;

    // 0x141546609: xor r9, rdi
    r9 = t264;

    // 0x141546616: add rdx, r9
    rdx = t265;

    // 0x141546623: mov rax, r14
    rax = v9684;

    // 0x141546626: xor rax, r13
    rax = t266;

    // 0x141546629: imul rax, r13
    rax = t267;

    // 0x14154662d: mov rcx, rax
    rcx = v9772;

    // 0x141546630: shr rcx, 0x3c
    rcx = t268;

    // 0x141546634: mov rsi, rax
    rsi = v9772;

    // 0x141546637: shr rsi, 0x20
    rsi = t269;

    // 0x14154663b: shr rsi, cl
    rsi = t270;

    // 0x14154663e: xor rsi, rax
    rsi = t271;

    // 0x141546641: imul rsi, r13
    rsi = t272;

    // 0x141546645: xor rsi, rdi
    rsi = t273;

    // 0x141546652: xor r8, rsi
    r8 = t274;

    // 0x14154665f: mov rsi, r14
    rsi = v9684;

    // 0x141546662: xor rsi, rax
    rsi = t275;

    // 0x141546665: imul rsi, rax
    rsi = t276;

    // 0x141546669: mov rcx, rsi
    rcx = v9839;

    // 0x14154666c: shr rcx, 0x3c
    rcx = t277;

    // 0x141546670: mov r9, rsi
    r9 = v9839;

    // 0x141546673: shr r9, 0x20
    r9 = t278;

    // 0x141546677: shr r9, cl
    r9 = t279;

    // 0x14154667a: xor r9, rsi
    r9 = t280;

    // 0x14154667d: imul r9, rax
    r9 = t281;

    // 0x141546681: xor r9, rdi
    r9 = t282;

    // 0x14154668e: xor rcx, r9
    rcx = t283;

    // 0x141546693: or rcx, r8
    rcx = t284;

    // 0x141546696: sete al
    rax = t285;

    // 0x1415466a3: mov r8, r14
    r8 = v9684;

    // 0x1415466a6: xor r8, rsi
    r8 = t286;

    // 0x1415466a9: imul r8, rsi
    r8 = t287;

    // 0x1415466ad: mov rcx, r8
    rcx = v9922;

    // 0x1415466b0: shr rcx, 0x3c
    rcx = t288;

    // 0x1415466b4: mov r9, r8
    r9 = v9922;

    // 0x1415466b7: shr r9, 0x20
    r9 = t289;

    // 0x1415466bb: shr r9, cl
    r9 = t290;

    // 0x1415466be: xor r9, r8
    r9 = t291;

    // 0x1415466c1: imul r9, rsi
    r9 = t292;

    // 0x1415466c5: xor r9, rdi
    r9 = t293;

    // 0x1415466d7: sete sil
    rsi = t294;

    // 0x1415466db: mov r9, rsi
    r9 = v9986;

    // 0x1415466e8: mov r8, r14
    r8 = v9684;

    // 0x1415466eb: xor r8, rsi
    r8 = t295;

    // 0x1415466ee: imul r8, rsi
    r8 = t296;

    // 0x1415466f2: mov rcx, r8
    rcx = v10001;

    // 0x1415466f5: shr rcx, 0x3c
    rcx = t297;

    // 0x1415466f9: mov rdi, r8
    rdi = v10001;

    // 0x1415466fc: shr rdi, 0x20
    rdi = t298;

    // 0x141546700: shr rdi, cl
    rdi = t299;

    // 0x141546703: and r9d, eax
    r9 = t300;

    // 0x141546706: mov r10, r9
    r10 = v10031;

    // 0x14154670d: xor rdi, r8
    rdi = t301;

    // 0x141546710: imul rdi, rsi
    rdi = t302;

    // 0x14154671e: mov r8, r14
    r8 = v9684;

    // 0x141546721: xor r8, rsi
    r8 = t303;

    // 0x141546724: imul r8, rsi
    r8 = t304;

    // 0x141546728: mov rcx, r8
    rcx = v10073;

    // 0x14154672b: shr rcx, 0x3c
    rcx = t305;

    // 0x14154672f: mov rax, r8
    rax = v10073;

    // 0x141546732: shr rax, 0x20
    rax = t306;

    // 0x141546736: shr rax, cl
    rax = t307;

    // 0x141546739: xor rax, r8
    rax = t308;

    // 0x14154673c: imul rax, rsi
    rax = t309;

    // 0x141546740: xor rax, rdi
    rax = t310;

    // 0x14154674d: mov r8, r14
    r8 = v9684;

    // 0x141546750: xor r8, rsi
    r8 = t311;

    // 0x141546753: imul r8, rsi
    r8 = t312;

    // 0x141546757: mov rcx, r8
    rcx = v10131;

    // 0x14154675a: shr rcx, 0x3c
    rcx = t313;

    // 0x14154675e: mov r9, r8
    r9 = v10131;

    // 0x141546761: shr r9, 0x20
    r9 = t314;

    // 0x141546765: shr r9, cl
    r9 = t315;

    // 0x141546772: xor rcx, rax
    rcx = t316;

    // 0x141546775: mov r12, rcx
    r12 = v10162;

    // 0x14154677f: xor r9, r8
    r9 = t317;

    // 0x141546782: imul r9, rsi
    r9 = t318;

    // 0x141546786: xor r9, rdi
    r9 = t319;

    // 0x141546793: xor rsi, r9
    rsi = t320;

    // 0x14154679d: imul rdx, r10
    rdx = t321;

    // 0x1415467a1: mov rbx, qword ptr [rbp - 0x28]
    rbx = v7837;

    // 0x1415467a7: mov r11, qword ptr [rbp - 0x58]
    r11 = v7760;

    // 0x1415467b8: sub rax, rdx
    rax = t322;

    // 0x1415467c2: imul rax, rcx
    rax = v10239;

    // 0x1415467c6: mov rcx, r12
    rcx = v10169;

    // 0x1415467c9: or rcx, rsi
    rcx = t323;

    // 0x1415467cc: sete sil
    rsi = t324;

    // 0x1415467da: mov r9, r14
    r9 = v9684;

    // 0x1415467dd: xor r9, r8
    r9 = t325;

    // 0x1415467e0: imul r9, r8
    r9 = t326;

    // 0x1415467e4: mov rcx, r9
    rcx = v10286;

    // 0x1415467e7: shr rcx, 0x3c
    rcx = t327;

    // 0x1415467eb: mov r10, r9
    r10 = v10286;

    // 0x1415467ee: shr r10, 0x20
    r10 = t328;

    // 0x1415467f2: shr r10, cl
    r10 = t329;

    // 0x1415467f5: and sil, bl
    rsi = t330;

    // 0x1415467f8: xor r10, r9
    r10 = t331;

    // 0x1415467fb: imul r10, r8
    r10 = t332;

    // 0x1415467ff: xor r10, rdi
    r10 = t333;

    // 0x14154680e: xor r8, r10
    r8 = t334;

    // 0x141546818: sete cl
    rcx = t335;

    // 0x14154681b: mov r10, rcx
    r10 = v10367;

    // 0x141546828: mov r9, r14
    r9 = v9684;

    // 0x14154682b: xor r9, r8
    r9 = t336;

    // 0x14154682e: imul r9, r8
    r9 = t337;

    // 0x141546832: mov rcx, r9
    rcx = v10382;

    // 0x141546835: shr rcx, 0x3c
    rcx = t338;

    // 0x141546839: mov rbx, r9
    rbx = v10382;

    // 0x14154683c: shr rbx, 0x20
    rbx = t339;

    // 0x141546840: shr rbx, cl
    rbx = t340;

    // 0x141546843: movzx ecx, sil
    rcx = t341;

    // 0x141546847: and r10d, ecx
    r10 = t342;

    // 0x14154684e: xor rbx, r9
    rbx = t343;

    // 0x141546851: imul rbx, r8
    rbx = t344;

    // 0x141546855: xor rbx, rdi
    rbx = t345;

    // 0x14154685c: add rax, rdx
    rax = t346;

    // 0x14154685f: mov rcx, rbx
    rcx = v10445;

    // 0x141546862: sub rcx, rax
    rcx = t347;

    // 0x14154686f: add rbx, rcx
    rbx = t348;

    // 0x141546872: imul rbx, r10
    rbx = t349;

    // 0x141546876: add rbx, rax
    rbx = t350;

    // 0x141546883: mov r8, r14
    r8 = v9684;

    // 0x141546886: xor r8, rsi
    r8 = t351;

    // 0x141546889: imul r8, rsi
    r8 = t352;

    // 0x14154688d: mov rcx, r8
    rcx = v10514;

    // 0x141546890: shr rcx, 0x3c
    rcx = t353;

    // 0x141546894: mov rax, r8
    rax = v10514;

    // 0x141546897: shr rax, 0x20
    rax = t354;

    // 0x14154689b: shr rax, cl
    rax = t355;

    // 0x1415468a8: mov r10, r14
    r10 = v9684;

    // 0x1415468ab: xor r10, r9
    r10 = t356;

    // 0x1415468ae: imul r10, r9
    r10 = t357;

    // 0x1415468b2: mov rcx, r10
    rcx = v10554;

    // 0x1415468b5: shr rcx, 0x3c
    rcx = t358;

    // 0x1415468b9: mov rdx, r10
    rdx = v10554;

    // 0x1415468bc: shr rdx, 0x20
    rdx = t359;

    // 0x1415468c0: shr rdx, cl
    rdx = t360;

    // 0x1415468c3: xor rax, r8
    rax = t361;

    // 0x1415468c6: imul rax, rsi
    rax = t362;

    // 0x1415468ca: xor rdx, r10
    rdx = t363;

    // 0x1415468cd: imul rdx, r9
    rdx = t364;

    // 0x1415468d1: xor rax, rdx
    rax = t365;

    // 0x1415468de: xor rsi, rax
    rsi = t366;

    // 0x1415468eb: mov r8, r14
    r8 = v9684;

    // 0x1415468ee: xor r8, rax
    r8 = t367;

    // 0x1415468f1: imul r8, rax
    r8 = t368;

    // 0x1415468f5: mov rcx, r8
    rcx = v10632;

    // 0x1415468f8: shr rcx, 0x3c
    rcx = t369;

    // 0x1415468fc: mov r9, r8
    r9 = v10632;

    // 0x1415468ff: shr r9, 0x20
    r9 = t370;

    // 0x141546903: shr r9, cl
    r9 = t371;

    // 0x141546906: xor r9, r8
    r9 = t372;

    // 0x141546909: imul r9, rax
    r9 = t373;

    // 0x14154690d: xor r9, rdx
    r9 = t374;

    // 0x14154691a: xor rax, r9
    rax = t375;

    // 0x14154691d: mov rdi, qword ptr [rbp - 0x30]
    rdi = v7818;

    // 0x141546930: sub r12, rbx
    r12 = t376;

    // 0x14154693e: or rax, rsi
    rax = t377;

    // 0x141546941: sete al
    rax = t378;

    // 0x14154694e: mov r9, r14
    r9 = v9684;

    // 0x141546951: xor r9, rsi
    r9 = t379;

    // 0x141546954: imul r9, rsi
    r9 = t380;

    // 0x141546958: mov rcx, r9
    rcx = v10746;

    // 0x14154695b: shr rcx, 0x3c
    rcx = t381;

    // 0x14154695f: mov r11, r9
    r11 = v10746;

    // 0x141546962: shr r11, 0x20
    r11 = t382;

    // 0x141546966: shr r11, cl
    r11 = t383;

    // 0x141546969: mov rcx, qword ptr [rbp - 0x48]
    rcx = v8943;

    // 0x141546975: and al, dil
    rax = t384;

    // 0x141546978: xor r11, r9
    r11 = t385;

    // 0x14154697b: imul r11, rsi
    r11 = t386;

    // 0x14154697f: xor r11, rdx
    r11 = t387;

    // 0x141546994: sete cl
    rcx = t388;

    // 0x14154699c: mov r8, rcx
    r8 = v10827;

    // 0x1415469ad: mov rsi, r14
    rsi = v9684;

    // 0x1415469b0: xor rsi, rax
    rsi = t389;

    // 0x1415469b3: imul rsi, rax
    rsi = t390;

    // 0x1415469b7: mov rcx, rsi
    rcx = v10858;

    // 0x1415469ba: shr rcx, 0x3c
    rcx = t391;

    // 0x1415469be: mov rdi, rsi
    rdi = v10858;

    // 0x1415469c1: shr rdi, 0x20
    rdi = t392;

    // 0x1415469c5: shr rdi, cl
    rdi = t393;

    // 0x1415469c8: xor rdi, rsi
    rdi = t394;

    // 0x1415469cb: imul rdi, rax
    rdi = t395;

    // 0x1415469cf: xor rdi, rdx
    rdi = t396;

    // 0x1415469d6: mov rax, rdi
    rax = v10898;

    // 0x1415469d9: sub rax, rbx
    rax = t397;

    // 0x1415469dc: sub rax, r12
    rax = v10918;

    // 0x1415469e9: add r10, rax
    r10 = t398;

    // 0x1415469f6: imul r9, qword ptr [rbp - 0x68]
    r9 = t399;

    // 0x1415469fb: mov rsi, r9
    rsi = v10946;

    // 0x1415469fe: xor rsi, r13
    rsi = t400;

    // 0x141546a01: imul rsi, r13
    rsi = t401;

    // 0x141546a05: mov rax, r13
    rax = v9761;

    // 0x141546a08: mov rcx, rsi
    rcx = v10959;

    // 0x141546a0b: shr rcx, 0x3c
    rcx = t402;

    // 0x141546a0f: mov r13, rsi
    r13 = v10959;

    // 0x141546a12: shr r13, 0x20
    r13 = t403;

    // 0x141546a16: shr r13, cl
    r13 = t404;

    // 0x141546a23: mov r14, r9
    r14 = v10946;

    // 0x141546a26: xor r14, r11
    r14 = t405;

    // 0x141546a29: imul r14, r11
    r14 = t406;

    // 0x141546a2d: mov rcx, r14
    rcx = v11001;

    // 0x141546a30: shr rcx, 0x3c
    rcx = t407;

    // 0x141546a34: mov r15, r14
    r15 = v11001;

    // 0x141546a37: shr r15, 0x20
    r15 = t408;

    // 0x141546a3b: shr r15, cl
    r15 = t409;

    // 0x141546a3e: xor r13, rsi
    r13 = t410;

    // 0x141546a41: imul r13, rax
    r13 = t411;

    // 0x141546a45: xor r15, r14
    r15 = t412;

    // 0x141546a48: imul r15, r11
    r15 = t413;

    // 0x141546a4c: xor r15, r13
    r15 = t414;

    // 0x141546a59: xor rsi, r15
    rsi = t415;

    // 0x141546a66: mov r15, r9
    r15 = v10946;

    // 0x141546a69: xor r15, r11
    r15 = t416;

    // 0x141546a6c: imul r15, r11
    r15 = t417;

    // 0x141546a70: mov rcx, r15
    rcx = v11079;

    // 0x141546a73: shr rcx, 0x3c
    rcx = t418;

    // 0x141546a77: mov r14, r15
    r14 = v11079;

    // 0x141546a7a: shr r14, 0x20
    r14 = t419;

    // 0x141546a7e: shr r14, cl
    r14 = t420;

    // 0x141546a81: xor r14, r15
    r14 = t421;

    // 0x141546a84: imul r14, r11
    r14 = t422;

    // 0x141546a88: xor r14, r13
    r14 = t423;

    // 0x141546a95: xor r15, r14
    r15 = t424;

    // 0x141546aa2: mov rax, r9
    rax = v10946;

    // 0x141546aa5: xor rax, r11
    rax = t425;

    // 0x141546aa8: imul rax, r11
    rax = t426;

    // 0x141546aac: mov rcx, rax
    rcx = v11146;

    // 0x141546aaf: shr rcx, 0x3c
    rcx = t427;

    // 0x141546ab3: mov r14, rax
    r14 = v11146;

    // 0x141546ab6: shr r14, 0x20
    r14 = t428;

    // 0x141546aba: shr r14, cl
    r14 = t429;

    // 0x141546abd: or r15, rsi
    r15 = t430;

    // 0x141546ac0: xor r14, rax
    r14 = t431;

    // 0x141546ac3: imul r14, r11
    r14 = t432;

    // 0x141546ac7: xor r14, r13
    r14 = t433;

    // 0x141546ad4: xor rax, r14
    rax = t434;

    // 0x141546adf: add rsi, rbx
    rsi = v10495;

    // 0x141546ae2: mov rdi, qword ptr [rbp - 0x38]
    rdi = v8187;

    // 0x141546ae8: mov r11, qword ptr [rbp - 0x58]
    r11 = v7760;

    // 0x141546af9: sub r14, rsi
    r14 = t435;

    // 0x141546afc: add rsi, qword ptr [rbp - 0x78]
    rsi = t436;

    // 0x141546b0b: add rsi, r14
    rsi = v11246;

    // 0x141546b11: or rax, r15
    rax = t437;

    // 0x141546b14: sete r8b
    r8 = t438;

    // 0x141546b22: mov rdx, r9
    rdx = v10946;

    // 0x141546b25: xor rdx, rax
    rdx = t439;

    // 0x141546b28: imul rdx, rax
    rdx = t440;

    // 0x141546b2c: mov rcx, rdx
    rcx = v11306;

    // 0x141546b2f: shr rcx, 0x3c
    rcx = t441;

    // 0x141546b33: mov r15, rdx
    r15 = v11306;

    // 0x141546b36: shr r15, 0x20
    r15 = t442;

    // 0x141546b3a: shr r15, cl
    r15 = t443;

    // 0x141546b40: xor r15, rdx
    r15 = t444;

    // 0x141546b43: imul r15, rax
    r15 = t445;

    // 0x141546b47: xor r15, r13
    r15 = t446;

    // 0x141546b4a: sub r15, rbx
    r15 = t447;

    // 0x141546b4d: sub r15, r12
    r15 = v11360;

    // 0x141546b50: sub r15, r10
    r15 = v11368;

    // 0x141546b53: sub r15, r14
    r15 = v11376;

    // 0x141546b60: add r12, r15
    r12 = t448;

    // 0x141546b6b: add r12, rsi
    r12 = v11271;

    // 0x141546b71: mov r14, r11
    r14 = v11227;

    // 0x141546b7a: mov rdi, qword ptr [rbp - 0x70]
    rdi = v8005;

    // 0x141546b81: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v8620;

    // 0x141546b8c: add rdx, qword ptr [rbp - 0xa8]
    rdx = v8436;

    // 0x141546b93: mov rax, qword ptr [rbp - 0xc8]
    rax = v7745;

    // 0x141546b9a: sub rdi, rax
    rdi = t449;

    // 0x141546b9d: mov r13, qword ptr [rbp - 0x10]
    r13 = v10416;

    // 0x141546ba1: or r13, qword ptr [rbp - 0x18]
    r13 = t450;

    // 0x141546ba5: imul rdi, r13
    rdi = t451;

    // 0x141546bb3: imul rsi, rax
    rsi = t452;

    // 0x141546bb7: add rax, rdi
    rax = t453;

    // 0x141546bba: sub rsi, rdi
    rsi = t454;

    // 0x141546bcb: sub rdx, rax
    rdx = t455;

    // 0x141546bce: mov r10, qword ptr [rbp - 0x28]
    r10 = v10709;

    // 0x141546bd6: sub rcx, rax
    rcx = t455;

    // 0x141546bd9: add rax, rdx
    rax = v11499;

    // 0x141546bdc: sub rcx, rdx
    rcx = v11535;

    // 0x141546bdf: sub rsi, rdx
    rsi = v11507;

    // 0x141546be2: mov rdx, qword ptr [rbp - 0x20]
    rdx = v10827;

    // 0x141546bea: add rax, rcx
    rax = v11543;

    // 0x141546bed: sub rsi, rcx
    rsi = v11559;

    // 0x141546bf0: mov r11, r8
    r11 = v11335;

    // 0x141546bf3: or r11, qword ptr [rbp - 0x30]
    r11 = v11254;

    // 0x141546bfb: add rsi, rax
    rsi = v11573;

    // 0x141546bfe: mov r15, qword ptr [rbp - 0x88]
    r15 = v10349;

    // 0x141546c05: or r15, qword ptr [rbp - 0x90]
    r15 = t456;

    // 0x141546c11: mov rbx, qword ptr [rbp - 0x68]
    rbx = v7910;

    // 0x141546c15: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v7964;

    // 0x141546c1c: sub rbx, rdi
    rbx = t457;

    // 0x141546c1f: mov r8, rdx
    r8 = v11567;

    // 0x141546c22: or r8, r10
    r8 = v11529;

    // 0x141546c2a: or r15, qword ptr [rbp - 0x98]
    r15 = t458;

    // 0x141546c31: mov r15, qword ptr [rbp - 0xb0]
    r15 = v7695;

    // 0x141546c3f: setne dl
    rdx = t459;

    // 0x141546c42: or dl, cl
    rdx = t459;

    // 0x141546c44: and dl, al
    rdx = t460;

    // 0x141546c46: movzx esi, dl
    rsi = t461;

    // 0x141546c49: mov r10, r8
    r10 = v11637;

    // 0x141546c4c: or r10, rsi
    r10 = v11702;

    // 0x141546c4f: mov rcx, rbx
    rcx = v11627;

    // 0x141546c52: imul rcx, r10
    rcx = t462;

    // 0x141546c56: sub r9, rdi
    r9 = t463;

    // 0x141546c59: sub r9, rcx
    r9 = t464;

    // 0x141546c60: add r9, rcx
    r9 = v11715;

    // 0x141546c63: add r9, rdi
    r9 = t465;

    // 0x141546c72: mov rbx, qword ptr [rbp - 0xe0]
    rbx = v7923;

    // 0x141546c79: mov rax, rbx
    rax = v11781;

    // 0x141546c7c: and rax, 0xffffffffffffff00
    rax = t466;

    // 0x141546c86: or rdx, rax
    rdx = t467;

    // 0x141546c93: imul rax, rdx
    rax = t468;

    // 0x141546ca1: imul r9, rdx
    r9 = t469;

    // 0x141546caf: imul rdx, rbx
    rdx = t470;

    // 0x141546cb3: add rbx, r9
    rbx = t471;

    // 0x141546cb6: add rdx, r9
    rdx = t472;

    // 0x141546cb9: mov rdi, qword ptr [rbp - 0x40]
    rdi = v10031;

    // 0x141546cbd: mov r9, rdi
    r9 = v11835;

    // 0x141546cc0: imul r9, rbx
    r9 = t473;

    // 0x141546cc4: sub rdx, r9
    rdx = t474;

    // 0x141546cc7: imul rdx, r13
    rdx = t475;

    // 0x141546ccb: add rax, r9
    rax = t476;

    // 0x141546cce: sub rbx, r9
    rbx = t477;

    // 0x141546cd1: add rax, rdx
    rax = t478;

    // 0x141546cd4: sub rbx, rdx
    rbx = t479;

    // 0x141546cd7: or r8, r11
    r8 = v11591;

    // 0x141546cde: add rbx, rax
    rbx = v11871;

    // 0x141546ce8: mov r13, qword ptr [rbp - 0x70]
    r13 = v8005;

    // 0x141546cec: mov rax, r13
    rax = v11917;

    // 0x141546cef: mov r8, qword ptr [rbp - 0x60]
    r8 = v7977;

    // 0x141546cf3: or rax, r8
    rax = v11921;

    // 0x141546cf6: lea rdx, [r8 + r13]
    rdx = v11921;

    // 0x141546cfa: mov rcx, rdx
    rcx = v11930;

    // 0x141546d0a: mov r9, r13
    r9 = v11917;

    // 0x141546d10: and rcx, rax
    rcx = t480;

    // 0x141546d17: shr r8, 0x26
    r8 = t481;

    // 0x141546d1e: or ebx, r8d
    rbx = t482;

    // 0x141546d24: adc r13d, r8d
    r13 = t483;

    // 0x141546d2d: sbb r13d, ebx
    r13 = t484;

    // 0x141546d30: shl r13, 0x26
    r13 = t485;

    // 0x141546d34: or r13, rdx
    r13 = v12025;

    // 0x141546d41: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v7949;

    // 0x141546d48: imul rax, rdx
    rax = t486;

    // 0x141546d4c: sub rdx, r13
    rdx = t487;

    // 0x141546d4f: mov rbx, qword ptr [rbp - 0x28]
    rbx = v10709;

    // 0x141546d53: or rsi, rbx
    rsi = v11702;

    // 0x141546d56: imul rsi, rdx
    rsi = t488;

    // 0x141546d5a: sub rax, r13
    rax = t489;

    // 0x141546d5d: lea r8, [rsi + r13]
    r8 = t490;

    // 0x141546d61: sub rax, rsi
    rax = t491;

    // 0x141546d64: sub rdx, rsi
    rdx = t492;

    // 0x141546d67: mov r9, qword ptr [rbp - 0x20]
    r9 = v10827;

    // 0x141546d6f: add r8, rax
    r8 = v12076;

    // 0x141546d72: sub rdx, rax
    rdx = v12086;

    // 0x141546d79: add rdx, r8
    rdx = v12100;

    // 0x141546d8d: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v8734;

    // 0x141546d98: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v8352;

    // 0x141546d9f: sub rdx, rcx
    rdx = v12141;

    // 0x141546da6: sub rax, rcx
    rax = v12143;

    // 0x141546da9: sub rax, rdx
    rax = v12161;

    // 0x141546db0: add rax, rdx
    rax = v12157;

    // 0x141546db3: add rcx, rax
    rcx = v12181;

    // 0x141546dbd: add rax, rcx
    rax = v12189;

    // 0x141546dd1: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v7990;

    // 0x141546dd8: imul rax, rcx
    rax = t493;

    // 0x141546ddc: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v8599;

    // 0x141546de3: sub rcx, rdx
    rcx = v12230;

    // 0x141546de6: imul r10, rcx
    r10 = t494;

    // 0x141546dea: sub rax, rdx
    rax = v12232;

    // 0x141546ded: add rdx, r10
    rdx = v12246;

    // 0x141546df0: sub rax, r10
    rax = t495;

    // 0x141546df3: sub rcx, r10
    rcx = t496;

    // 0x141546df6: mov r10, qword ptr [rbp - 0x30]
    r10 = v11254;

    // 0x141546dfe: add rdx, rax
    rdx = v12258;

    // 0x141546e01: sub rcx, rax
    rcx = v12274;

    // 0x141546e04: mov r11, qword ptr [rbp - 0x38]
    r11 = v11335;

    // 0x141546e0c: add rcx, rdx
    rcx = v12288;

    // 0x141546e20: add rax, qword ptr [rbp - 0x50]
    rax = t497;

    // 0x141546e24: mov r8, qword ptr [rbp - 0x10]
    r8 = v10416;

    // 0x141546e28: imul rax, r8
    rax = t498;

    // 0x141546e2c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v10898;

    // 0x141546e30: sub rdx, rax
    rdx = t499;

    // 0x141546e3d: add rcx, rdx
    rcx = t500;

    // 0x141546e44: add rcx, rax
    rcx = v12341;

    // 0x141546e51: sub rax, rcx
    rax = t501;

    // 0x141546e54: add rcx, qword ptr [rbp - 0x78]
    rcx = t502;

    // 0x141546e62: add rdx, rcx
    rdx = t503;

    // 0x141546e69: add rdx, rax
    rdx = v12397;

    // 0x141546e7d: imul rax, rdi
    rax = t504;

    // 0x141546e8b: imul rsi, rdi
    rsi = t505;

    // 0x141546e99: add rcx, rsi
    rcx = t506;

    // 0x141546e9c: imul rcx, qword ptr [rbp - 0x18]
    rcx = v12442;

    // 0x141546ea1: sub rsi, rcx
    rsi = t507;

    // 0x141546eae: add rdi, rsi
    rdi = t508;

    // 0x141546eb1: imul rdi, r8
    rdi = t509;

    // 0x141546eb5: sub rsi, rdi
    rsi = t510;

    // 0x141546ec2: add r8, rsi
    r8 = t511;

    // 0x141546ec9: sub rsi, r8
    rsi = v12476;

    // 0x141546ed6: add rdx, rsi
    rdx = t512;

    // 0x141546edd: sub rsi, rdx
    rsi = v12498;

    // 0x141546eea: add r9, rsi
    r9 = t513;

    // 0x141546ef1: sub rsi, r9
    rsi = v12520;

    // 0x141546efe: add r10, rsi
    r10 = t514;

    // 0x141546f05: add rax, qword ptr [rbp - 0xf8]
    rax = t515;

    // 0x141546f0c: add rax, rcx
    rax = t516;

    // 0x141546f0f: add rax, rdi
    rax = t517;

    // 0x141546f12: add rax, r8
    rax = v12580;

    // 0x141546f15: add rax, rdx
    rax = v12588;

    // 0x141546f18: add rax, r9
    rax = v12596;

    // 0x141546f1b: add rax, r10
    rax = v12604;

    // 0x141546f28: add rcx, rax
    rcx = t518;

    // 0x141546f2b: add rcx, r12
    rcx = t519;

    // 0x141546f2e: mov r12, r15
    r12 = v11660;

    // 0x141546f38: pop rbp
    rbp = v7705;

    // 0x1403aa4ee: mov rsp, r12
    rsp = v12638;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11602;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11747;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v11898;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v12120;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v12209;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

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
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v12310;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v12672;

    // 0x14014ff7b: mov rax, rcx
    rax = v12666;

    // 0x14014ff88: mov r10, rsi
    r10 = v12800;

    // 0x14014ff8b: imul r10, r8
    r10 = t520;

    // 0x14014ff8f: mov rbx, r10
    rbx = v12808;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t521;

    // 0x14014ff96: mov rcx, r10
    rcx = v12808;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t522;

    // 0x14014ff9d: shr rbx, cl
    rbx = t523;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v12722;

    // 0x14014ffa3: xor rbx, r10
    rbx = t524;

    // 0x14014ffa6: imul rbx, r8
    rbx = t525;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t526;

    // 0x14014ffad: shl rax, 0x30
    rax = t527;

    // 0x14014ffb1: or rax, r9
    rax = t528;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t529;

    // 0x14014ffc9: neg rcx
    rcx = t530;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t531;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t532;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t533;

    // 0x14014fff8: imul rdx, rbx
    rdx = t534;

    // 0x140150003: sub r9, rdx
    r9 = t535;

    // 0x140150006: mov rdx, rax
    rdx = v12864;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t536;
    *(uint8_t*)0x7fff001fee4e = t537;
    *(uint8_t*)0x7fff001fee4d = t538;
    *(uint8_t*)0x7fff001fee4c = t539;
    *(uint8_t*)0x7fff001fee4b = t540;
    *(uint8_t*)0x7fff001fee4a = t541;
    *(uint8_t*)0x7fff001fee49 = t542;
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
    *(uint8_t*)0x7fff001fee77 = t543;
    *(uint8_t*)0x7fff001fee76 = t544;
    *(uint8_t*)0x7fff001fee75 = t545;
    *(uint8_t*)0x7fff001fee74 = t546;
    *(uint8_t*)0x7fff001fee73 = t547;
    *(uint8_t*)0x7fff001fee72 = t548;
    *(uint8_t*)0x7fff001fee71 = t549;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t550;
    *(uint8_t*)0x7fff001fee96 = t551;
    *(uint8_t*)0x7fff001fee95 = t552;
    *(uint8_t*)0x7fff001fee94 = t553;
    *(uint8_t*)0x7fff001fee93 = t554;
    *(uint8_t*)0x7fff001fee92 = t555;
    *(uint8_t*)0x7fff001fee91 = t556;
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
    *(uint8_t*)0x7fff001feecf = t557;
    *(uint8_t*)0x7fff001feece = t558;
    *(uint8_t*)0x7fff001feecd = t559;
    *(uint8_t*)0x7fff001feecc = t560;
    *(uint8_t*)0x7fff001feecb = t561;
    *(uint8_t*)0x7fff001feeca = t562;
    *(uint8_t*)0x7fff001feec9 = t563;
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
    *(uint8_t*)0x7fff001fee27 = t564;
    *(uint8_t*)0x7fff001fee26 = t565;
    *(uint8_t*)0x7fff001fee25 = t566;
    *(uint8_t*)0x7fff001fee24 = t567;
    *(uint8_t*)0x7fff001fee23 = t568;
    *(uint8_t*)0x7fff001fee22 = t569;
    *(uint8_t*)0x7fff001fee21 = t570;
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
    *(uint8_t*)0x7fff001fef2f = t571;
    *(uint8_t*)0x7fff001fef2e = t572;
    *(uint8_t*)0x7fff001fef2d = t573;
    *(uint8_t*)0x7fff001fef2c = t574;
    *(uint8_t*)0x7fff001fef2b = t575;
    *(uint8_t*)0x7fff001fef2a = t576;
    *(uint8_t*)0x7fff001fef29 = t577;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t578;
    *(uint8_t*)0x7fff001fef3e = t579;
    *(uint8_t*)0x7fff001fef3d = t580;
    *(uint8_t*)0x7fff001fef3c = t581;
    *(uint8_t*)0x7fff001fef3b = t582;
    *(uint8_t*)0x7fff001fef3a = t583;
    *(uint8_t*)0x7fff001fef39 = t584;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t585;
    *(uint8_t*)0x7fff001fef46 = t586;
    *(uint8_t*)0x7fff001fef45 = t587;
    *(uint8_t*)0x7fff001fef44 = t588;
    *(uint8_t*)0x7fff001fef43 = t589;
    *(uint8_t*)0x7fff001fef42 = t590;
    *(uint8_t*)0x7fff001fef41 = t591;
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
    *(uint8_t*)0x7fff001fef67 = t592;
    *(uint8_t*)0x7fff001fef66 = t593;
    *(uint8_t*)0x7fff001fef65 = t594;
    *(uint8_t*)0x7fff001fef64 = t595;
    *(uint8_t*)0x7fff001fef63 = t596;
    *(uint8_t*)0x7fff001fef62 = t597;
    *(uint8_t*)0x7fff001fef61 = t598;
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
    *(uint8_t*)0x7fff001fef97 = t599;
    *(uint8_t*)0x7fff001fef96 = t600;
    *(uint8_t*)0x7fff001fef95 = t601;
    *(uint8_t*)0x7fff001fef94 = t602;
    *(uint8_t*)0x7fff001fef93 = t603;
    *(uint8_t*)0x7fff001fef92 = t604;
    *(uint8_t*)0x7fff001fef91 = t605;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t606;
    *(uint8_t*)0x7fff001fef9e = t607;
    *(uint8_t*)0x7fff001fef9d = t608;
    *(uint8_t*)0x7fff001fef9c = t609;
    *(uint8_t*)0x7fff001fef9b = t610;
    *(uint8_t*)0x7fff001fef9a = t611;
    *(uint8_t*)0x7fff001fef99 = t612;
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
    *(uint8_t*)0x7fff001fefb7 = t613;
    *(uint8_t*)0x7fff001fefb6 = t614;
    *(uint8_t*)0x7fff001fefb5 = t615;
    *(uint8_t*)0x7fff001fefb4 = t616;
    *(uint8_t*)0x7fff001fefb3 = t617;
    *(uint8_t*)0x7fff001fefb2 = t618;
    *(uint8_t*)0x7fff001fefb1 = t619;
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

    // 0x1403f8ab8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14015734a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14015735b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14154601b: push rbp
    *(uint8_t*)0x7fff001fee37 = t592;
    *(uint8_t*)0x7fff001fee36 = t593;
    *(uint8_t*)0x7fff001fee35 = t594;
    *(uint8_t*)0x7fff001fee34 = t595;
    *(uint8_t*)0x7fff001fee33 = t596;
    *(uint8_t*)0x7fff001fee32 = t597;
    *(uint8_t*)0x7fff001fee31 = t598;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14154602a: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x141546033: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t620;
    *(uint8_t*)0x7fff001fed6e = t621;
    *(uint8_t*)0x7fff001fed6d = t622;
    *(uint8_t*)0x7fff001fed6c = t623;
    *(uint8_t*)0x7fff001fed6b = t624;
    *(uint8_t*)0x7fff001fed6a = t625;
    *(uint8_t*)0x7fff001fed69 = t626;
    *(uint64_t*)0x7fff001fed68 = v2805;

    // 0x14154607d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x9de6d67752ffb484;

    // 0x141546091: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc5cde023cc7b9f82;

    // 0x14154609b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v2897;

    // 0x1415460a9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xc5cde023cc7b9f81;

    // 0x1415460b8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v2878;

    // 0x1415460ce: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t627;
    *(uint8_t*)0x7fff001fedce = t628;
    *(uint8_t*)0x7fff001fedcd = t629;
    *(uint8_t*)0x7fff001fedcc = t630;
    *(uint8_t*)0x7fff001fedcb = t631;
    *(uint8_t*)0x7fff001fedca = t632;
    *(uint8_t*)0x7fff001fedc9 = t633;
    *(uint64_t*)0x7fff001fedc8 = v2970;

    // 0x1415460da: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t634;
    *(uint8_t*)0x7fff001fed56 = t635;
    *(uint8_t*)0x7fff001fed55 = t636;
    *(uint8_t*)0x7fff001fed54 = t637;
    *(uint8_t*)0x7fff001fed53 = t638;
    *(uint8_t*)0x7fff001fed52 = t639;
    *(uint8_t*)0x7fff001fed51 = t640;
    *(uint64_t*)0x7fff001fed50 = v2983;

    // 0x1415460e9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v2996;

    // 0x1415460f5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t641;
    *(uint8_t*)0x7fff001fed4e = t642;
    *(uint8_t*)0x7fff001fed4d = t643;
    *(uint8_t*)0x7fff001fed4c = t644;
    *(uint8_t*)0x7fff001fed4b = t645;
    *(uint8_t*)0x7fff001fed4a = t646;
    *(uint8_t*)0x7fff001fed49 = t647;
    *(uint64_t*)0x7fff001fed48 = v3009;

    // 0x14154610c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t648;
    *(uint8_t*)0x7fff001fed66 = t649;
    *(uint8_t*)0x7fff001fed65 = t650;
    *(uint8_t*)0x7fff001fed64 = t651;
    *(uint8_t*)0x7fff001fed63 = t652;
    *(uint8_t*)0x7fff001fed62 = t653;
    *(uint8_t*)0x7fff001fed61 = t654;
    *(uint64_t*)0x7fff001fed60 = v3024;

    // 0x14154611b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t655;
    *(uint8_t*)0x7fff001fedd6 = t656;
    *(uint8_t*)0x7fff001fedd5 = t657;
    *(uint8_t*)0x7fff001fedd4 = t658;
    *(uint8_t*)0x7fff001fedd3 = t659;
    *(uint8_t*)0x7fff001fedd2 = t660;
    *(uint8_t*)0x7fff001fedd1 = t661;
    *(uint64_t*)0x7fff001fedd0 = v3037;

    // 0x141546127: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t662;
    *(uint8_t*)0x7fff001fed46 = t663;
    *(uint8_t*)0x7fff001fed45 = t664;
    *(uint8_t*)0x7fff001fed44 = t665;
    *(uint8_t*)0x7fff001fed43 = t666;
    *(uint8_t*)0x7fff001fed42 = t667;
    *(uint8_t*)0x7fff001fed41 = t668;
    *(uint64_t*)0x7fff001fed40 = v3050;

    // 0x14154613c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v3065;

    // 0x1415461d1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0x6e0d3e23c49ad7a8;

    // 0x1415461d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v3247;

    // 0x1415461f1: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x14154620f: mov qword ptr [rbp - 0x58], rbx
    *(uint64_t*)0x7fff001fedd8 = v2820;

    // 0x141546216: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3346;

    // 0x14154623f: mov qword ptr [rbp - 0xb0], r12
    *(uint64_t*)0x7fff001fed80 = v2673;

    // 0x1415462f7: mov qword ptr [rbp - 0xa8], r11
    *(uint64_t*)0x7fff001fed88 = v3496;

    // 0x141546308: cmp r14, rbx
    *(bytes<0>*)<sym> = v3465;

    // 0x14154631d: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v3659;

    // 0x141546324: cmp r11, rbx
    *(bytes<0>*)<sym> = v3496;

    // 0x14154632a: mov qword ptr [rbp - 0xa0], r13
    *(uint64_t*)0x7fff001fed90 = v3680;

    // 0x141546355: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154635e: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546372: mov qword ptr [rbp - 0xc0], r12
    *(uint64_t*)0x7fff001fed70 = v3794;

    // 0x1415463af: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x14032bacf = 0x0;
    *(uint8_t*)0x14032bace = 0x0;
    *(uint8_t*)0x14032bacd = 0x0;
    *(uint8_t*)0x14032bacc = 0x0;
    *(uint8_t*)0x14032bacb = 0x0;
    *(uint8_t*)0x14032baca = 0x0;
    *(uint8_t*)0x14032bac9 = 0x0;
    *(uint64_t*)0x14032bac8 = v3854;

    // 0x1415463e9: mov qword ptr [rbp - 0xb8], rdi
    *(uint64_t*)0x7fff001fed78 = v3412;

    // 0x14154640c: cmp r8, rdx
    *(bytes<0>*)<sym> = v3940;

    // 0x141546424: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v4003;

    // 0x14154645c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v4031;

    // 0x14154646c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v4035;

    // 0x141546476: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546481: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4246;

    // 0x1415464cb: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464d8: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464ed: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464fc: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546545: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4505;

    // 0x141546549: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154655a: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546569: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154657b: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415466d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t669;

    // 0x141546703: and r9d, eax
    *(bytes<0>*)<sym> = t670;

    // 0x141546709: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t671;
    *(uint8_t*)0x7fff001fedf6 = t672;
    *(uint8_t*)0x7fff001fedf5 = t673;
    *(uint8_t*)0x7fff001fedf4 = t674;
    *(uint8_t*)0x7fff001fedf3 = t675;
    *(uint8_t*)0x7fff001fedf2 = t676;
    *(uint8_t*)0x7fff001fedf1 = t677;
    *(uint64_t*)0x7fff001fedf0 = v5091;

    // 0x141546778: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t678;
    *(uint8_t*)0x7fff001feda6 = t679;
    *(uint8_t*)0x7fff001feda5 = t680;
    *(uint8_t*)0x7fff001feda4 = t681;
    *(uint8_t*)0x7fff001feda3 = t682;
    *(uint8_t*)0x7fff001feda2 = t683;
    *(uint8_t*)0x7fff001feda1 = t684;
    *(uint64_t*)0x7fff001feda0 = v5222;

    // 0x141546796: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t685;
    *(uint8_t*)0x7fff001fed9e = t686;
    *(uint8_t*)0x7fff001fed9d = t687;
    *(uint8_t*)0x7fff001fed9c = t688;
    *(uint8_t*)0x7fff001fed9b = t689;
    *(uint8_t*)0x7fff001fed9a = t690;
    *(uint8_t*)0x7fff001fed99 = t691;
    *(uint64_t*)0x7fff001fed98 = v5262;

    // 0x1415467be: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5307;

    // 0x141546811: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t692;
    *(uint8_t*)0x7fff001fedae = t693;
    *(uint8_t*)0x7fff001fedad = t694;
    *(uint8_t*)0x7fff001fedac = t695;
    *(uint8_t*)0x7fff001fedab = t696;
    *(uint8_t*)0x7fff001fedaa = t697;
    *(uint8_t*)0x7fff001feda9 = t698;
    *(uint64_t*)0x7fff001feda8 = v5409;

    // 0x14154684a: mov qword ptr [rbp - 0x10], r10
    *(uint64_t*)0x7fff001fee20 = v5473;

    // 0x141546858: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t699;
    *(uint8_t*)0x7fff001fede6 = t700;
    *(uint8_t*)0x7fff001fede5 = t701;
    *(uint8_t*)0x7fff001fede4 = t702;
    *(uint8_t*)0x7fff001fede3 = t703;
    *(uint8_t*)0x7fff001fede2 = t704;
    *(uint8_t*)0x7fff001fede1 = t705;
    *(uint64_t*)0x7fff001fede0 = v5502;

    // 0x141546936: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v5766;

    // 0x14154698c: cmp r11, rcx
    *(bytes<0>*)<sym> = t706;

    // 0x14154699f: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v5884;

    // 0x1415469d2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t707;
    *(uint8_t*)0x7fff001fedee = t708;
    *(uint8_t*)0x7fff001feded = t709;
    *(uint8_t*)0x7fff001fedec = t710;
    *(uint8_t*)0x7fff001fedeb = t711;
    *(uint8_t*)0x7fff001fedea = t712;
    *(uint8_t*)0x7fff001fede9 = t713;
    *(uint64_t*)0x7fff001fede8 = v5955;

    // 0x141546b03: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v6311;

    // 0x141546b67: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v6392;

    // 0x141546c38: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001fee47 = t714;
    *(uint8_t*)0x7fff001fee46 = t715;
    *(uint8_t*)0x7fff001fee45 = t716;
    *(uint8_t*)0x7fff001fee44 = t717;
    *(uint8_t*)0x7fff001fee43 = t718;
    *(uint8_t*)0x7fff001fee42 = t719;
    *(uint8_t*)0x7fff001fee41 = t720;
    *(uint64_t*)0x7fff001fee40 = v6474;

    // 0x141546c3b: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t721;
    *(uint8_t*)0x7fff001fee4e = t722;
    *(uint8_t*)0x7fff001fee4d = t723;
    *(uint8_t*)0x7fff001fee4c = t724;
    *(uint8_t*)0x7fff001fee4b = t725;
    *(uint8_t*)0x7fff001fee4a = t726;
    *(uint8_t*)0x7fff001fee49 = t727;
    *(uint64_t*)0x7fff001fee48 = v6659;

    // 0x141546c46: movzx esi, dl
    *(bytes<0>*)<sym> = t728;
    *(bytes<0>*)<sym> = t729;

    // 0x141546c66: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t730;
    *(uint8_t*)0x7fff001fee76 = t731;
    *(uint8_t*)0x7fff001fee75 = t732;
    *(uint8_t*)0x7fff001fee74 = t733;
    *(uint8_t*)0x7fff001fee73 = t734;
    *(uint8_t*)0x7fff001fee72 = t735;
    *(uint8_t*)0x7fff001fee71 = t736;
    *(uint64_t*)0x7fff001fee70 = v6804;

    // 0x141546ce1: mov qword ptr [r15 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t737;
    *(uint8_t*)0x7fff001feece = t738;
    *(uint8_t*)0x7fff001feecd = t739;
    *(uint8_t*)0x7fff001feecc = t740;
    *(uint8_t*)0x7fff001feecb = t741;
    *(uint8_t*)0x7fff001feeca = t742;
    *(uint8_t*)0x7fff001feec9 = t743;
    *(uint64_t*)0x7fff001feec8 = v6955;

    // 0x141546d1e: or ebx, r8d
    *(bytes<0>*)<sym> = t744;

    // 0x141546d21: cmp rcx, r9
    *(bytes<0>*)<sym> = v7010;

    // 0x141546d24: adc r13d, r8d
    *(bytes<0>*)<sym> = t745;

    // 0x141546d2a: cmp rcx, rdx
    *(bytes<0>*)<sym> = v7010;

    // 0x141546d2d: sbb r13d, ebx
    *(bytes<0>*)<sym> = t746;

    // 0x141546d7c: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t747;
    *(uint8_t*)0x7fff001fef2e = t748;
    *(uint8_t*)0x7fff001fef2d = t749;
    *(uint8_t*)0x7fff001fef2c = t750;
    *(uint8_t*)0x7fff001fef2b = t751;
    *(uint8_t*)0x7fff001fef2a = t752;
    *(uint8_t*)0x7fff001fef29 = t753;
    *(uint64_t*)0x7fff001fef28 = v7177;

    // 0x141546dc0: mov qword ptr [r15 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7266;

    // 0x141546e0f: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t754;
    *(uint8_t*)0x7fff001fefb6 = t755;
    *(uint8_t*)0x7fff001fefb5 = t756;
    *(uint8_t*)0x7fff001fefb4 = t757;
    *(uint8_t*)0x7fff001fefb3 = t758;
    *(uint8_t*)0x7fff001fefb2 = t759;
    *(uint8_t*)0x7fff001fefb1 = t760;
    *(uint64_t*)0x7fff001fefb0 = v7367;

    // 0x141546e6c: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7466;

    // 0x14154601b: push rbp
    *(uint8_t*)0x7fff001fee37 = t761;
    *(uint8_t*)0x7fff001fee36 = t762;
    *(uint8_t*)0x7fff001fee35 = t763;
    *(uint8_t*)0x7fff001fee34 = t764;
    *(uint8_t*)0x7fff001fee33 = t765;
    *(uint8_t*)0x7fff001fee32 = t766;
    *(uint8_t*)0x7fff001fee31 = t767;
    *(uint64_t*)0x7fff001fee30 = v7705;

    // 0x14154602a: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t768;
    *(uint8_t*)0x7fff001fedbe = t769;
    *(uint8_t*)0x7fff001fedbd = t770;
    *(uint8_t*)0x7fff001fedbc = t771;
    *(uint8_t*)0x7fff001fedbb = t772;
    *(uint8_t*)0x7fff001fedba = t773;
    *(uint8_t*)0x7fff001fedb9 = t774;
    *(uint64_t*)0x7fff001fedb8 = v7732;

    // 0x141546033: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t775;
    *(uint8_t*)0x7fff001fed6e = t776;
    *(uint8_t*)0x7fff001fed6d = t777;
    *(uint8_t*)0x7fff001fed6c = t778;
    *(uint8_t*)0x7fff001fed6b = t779;
    *(uint8_t*)0x7fff001fed6a = t780;
    *(uint8_t*)0x7fff001fed69 = t781;
    *(uint64_t*)0x7fff001fed68 = v7745;

    // 0x14154607d: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xe34ac1cafe0e16f6;

    // 0x141546091: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb31cb77778a01f4;

    // 0x14154609b: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v7837;

    // 0x1415460a9: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb31cb77778a01f3;

    // 0x1415460af: mov byte ptr [rbp - 1], al
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x1415460b8: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v7818;

    // 0x1415460ce: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t782;
    *(uint8_t*)0x7fff001fedce = t783;
    *(uint8_t*)0x7fff001fedcd = t784;
    *(uint8_t*)0x7fff001fedcc = t785;
    *(uint8_t*)0x7fff001fedcb = t786;
    *(uint8_t*)0x7fff001fedca = t787;
    *(uint8_t*)0x7fff001fedc9 = t788;
    *(uint64_t*)0x7fff001fedc8 = v7910;

    // 0x1415460da: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t789;
    *(uint8_t*)0x7fff001fed56 = t790;
    *(uint8_t*)0x7fff001fed55 = t791;
    *(uint8_t*)0x7fff001fed54 = t792;
    *(uint8_t*)0x7fff001fed53 = t793;
    *(uint8_t*)0x7fff001fed52 = t794;
    *(uint8_t*)0x7fff001fed51 = t795;
    *(uint64_t*)0x7fff001fed50 = v7923;

    // 0x1415460e9: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fee18 = v7936;

    // 0x1415460f5: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t796;
    *(uint8_t*)0x7fff001fed4e = t797;
    *(uint8_t*)0x7fff001fed4d = t798;
    *(uint8_t*)0x7fff001fed4c = t799;
    *(uint8_t*)0x7fff001fed4b = t800;
    *(uint8_t*)0x7fff001fed4a = t801;
    *(uint8_t*)0x7fff001fed49 = t802;
    *(uint64_t*)0x7fff001fed48 = v7949;

    // 0x14154610c: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t803;
    *(uint8_t*)0x7fff001fed66 = t804;
    *(uint8_t*)0x7fff001fed65 = t805;
    *(uint8_t*)0x7fff001fed64 = t806;
    *(uint8_t*)0x7fff001fed63 = t807;
    *(uint8_t*)0x7fff001fed62 = t808;
    *(uint8_t*)0x7fff001fed61 = t809;
    *(uint64_t*)0x7fff001fed60 = v7964;

    // 0x14154611b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t810;
    *(uint8_t*)0x7fff001fedd6 = t811;
    *(uint8_t*)0x7fff001fedd5 = t812;
    *(uint8_t*)0x7fff001fedd4 = t813;
    *(uint8_t*)0x7fff001fedd3 = t814;
    *(uint8_t*)0x7fff001fedd2 = t815;
    *(uint8_t*)0x7fff001fedd1 = t816;
    *(uint64_t*)0x7fff001fedd0 = v7977;

    // 0x141546127: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t817;
    *(uint8_t*)0x7fff001fed46 = t818;
    *(uint8_t*)0x7fff001fed45 = t819;
    *(uint8_t*)0x7fff001fed44 = t820;
    *(uint8_t*)0x7fff001fed43 = t821;
    *(uint8_t*)0x7fff001fed42 = t822;
    *(uint8_t*)0x7fff001fed41 = t823;
    *(uint64_t*)0x7fff001fed40 = v7990;

    // 0x14154613c: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8005;

    // 0x1415461d1: cmp rbx, r8
    *(bytes<0>*)<sym> = 0xb37129776fa93a1a;

    // 0x1415461d7: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8187;

    // 0x1415461f1: mov qword ptr [rbp - 0xf8], r10
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x1;
    *(uint8_t*)0x7fff001fed3b = 0x40;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x3d;
    *(uint64_t*)0x7fff001fed38 = v7758;

    // 0x14154620f: mov qword ptr [rbp - 0x58], rbx
    *(uint8_t*)0x7fff001feddf = 0x80;
    *(uint8_t*)0x7fff001fedde = 0x17;
    *(uint8_t*)0x7fff001feddd = 0x5b;
    *(uint8_t*)0x7fff001feddc = 0x28;
    *(uint8_t*)0x7fff001feddb = 0x9;
    *(uint8_t*)0x7fff001fedda = 0xd5;
    *(uint8_t*)0x7fff001fedd9 = 0x42;
    *(uint64_t*)0x7fff001fedd8 = v7760;

    // 0x141546216: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v8286;

    // 0x14154623f: mov qword ptr [rbp - 0xb0], r12
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x7f;
    *(uint8_t*)0x7fff001fed84 = 0xff;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x1f;
    *(uint8_t*)0x7fff001fed81 = 0xee;
    *(uint64_t*)0x7fff001fed80 = v7695;

    // 0x1415462f7: mov qword ptr [rbp - 0xa8], r11
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v8436;

    // 0x141546308: cmp r14, rbx
    *(bytes<0>*)<sym> = v8405;

    // 0x14154631d: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v8599;

    // 0x141546324: cmp r11, rbx
    *(bytes<0>*)<sym> = v8436;

    // 0x14154632a: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v8620;

    // 0x141546355: cmp r10, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154635e: cmp r10, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546372: mov qword ptr [rbp - 0xc0], r12
    *(uint8_t*)0x7fff001fed77 = 0xc;
    *(uint8_t*)0x7fff001fed76 = 0x63;
    *(uint8_t*)0x7fff001fed75 = 0x99;
    *(uint8_t*)0x7fff001fed74 = 0x94;
    *(uint8_t*)0x7fff001fed73 = 0xab;
    *(uint8_t*)0x7fff001fed72 = 0xd0;
    *(uint8_t*)0x7fff001fed71 = 0x59;
    *(uint64_t*)0x7fff001fed70 = v8734;

    // 0x1415463af: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v8794;

    // 0x1415463e9: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8352;

    // 0x14154640c: cmp r8, rdx
    *(bytes<0>*)<sym> = v8880;

    // 0x141546424: mov qword ptr [rbp - 0x48], r8
    *(uint64_t*)0x7fff001fede8 = v8943;

    // 0x14154645c: mov qword ptr [rbp - 0x40], r9
    *(uint64_t*)0x7fff001fedf0 = v8971;

    // 0x14154646c: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v8975;

    // 0x141546476: cmp r8w, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546481: cmp ax, di
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464b5: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v9186;

    // 0x1415464c5: mov dword ptr [rbp - 0x20], edi
    *(uint32_t*)0x7fff001fee10 = 0x0;

    // 0x1415464cb: cmp si, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464d8: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464ed: cmp r15w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415464fc: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154652e: mov dword ptr [rbp - 0x10], r15d
    *(uint32_t*)0x7fff001fee20 = 0x0;

    // 0x141546545: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v9445;

    // 0x141546549: cmp r9w, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154655a: test edx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141546569: cmp bx, r8w
    *(bytes<0>*)<sym> = 0x0;

    // 0x14154657b: test ecx, 0x3ff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415466d4: cmp r9, rcx
    *(bytes<0>*)<sym> = t824;

    // 0x141546703: and r9d, eax
    *(bytes<0>*)<sym> = t825;

    // 0x141546709: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedf7 = t826;
    *(uint8_t*)0x7fff001fedf6 = t827;
    *(uint8_t*)0x7fff001fedf5 = t828;
    *(uint8_t*)0x7fff001fedf4 = t829;
    *(uint8_t*)0x7fff001fedf3 = t830;
    *(uint8_t*)0x7fff001fedf2 = t831;
    *(uint8_t*)0x7fff001fedf1 = t832;
    *(uint64_t*)0x7fff001fedf0 = v10031;

    // 0x141546778: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t833;
    *(uint8_t*)0x7fff001feda6 = t834;
    *(uint8_t*)0x7fff001feda5 = t835;
    *(uint8_t*)0x7fff001feda4 = t836;
    *(uint8_t*)0x7fff001feda3 = t837;
    *(uint8_t*)0x7fff001feda2 = t838;
    *(uint8_t*)0x7fff001feda1 = t839;
    *(uint64_t*)0x7fff001feda0 = v10162;

    // 0x141546796: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t840;
    *(uint8_t*)0x7fff001fed9e = t841;
    *(uint8_t*)0x7fff001fed9d = t842;
    *(uint8_t*)0x7fff001fed9c = t843;
    *(uint8_t*)0x7fff001fed9b = t844;
    *(uint8_t*)0x7fff001fed9a = t845;
    *(uint8_t*)0x7fff001fed99 = t846;
    *(uint64_t*)0x7fff001fed98 = v10202;

    // 0x1415467be: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v10247;

    // 0x141546811: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t847;
    *(uint8_t*)0x7fff001fedae = t848;
    *(uint8_t*)0x7fff001fedad = t849;
    *(uint8_t*)0x7fff001fedac = t850;
    *(uint8_t*)0x7fff001fedab = t851;
    *(uint8_t*)0x7fff001fedaa = t852;
    *(uint8_t*)0x7fff001feda9 = t853;
    *(uint64_t*)0x7fff001feda8 = v10349;

    // 0x141546843: movzx ecx, sil
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x141546847: and r10d, ecx
    *(bytes<0>*)<sym> = t856;

    // 0x14154684a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t857;
    *(uint8_t*)0x7fff001fee26 = t858;
    *(uint8_t*)0x7fff001fee25 = t859;
    *(uint8_t*)0x7fff001fee24 = t860;
    *(uint8_t*)0x7fff001fee23 = t861;
    *(uint8_t*)0x7fff001fee22 = t862;
    *(uint8_t*)0x7fff001fee21 = t863;
    *(uint64_t*)0x7fff001fee20 = v10416;

    // 0x141546858: mov qword ptr [rbp - 0x50], rbx
    *(uint8_t*)0x7fff001fede7 = t864;
    *(uint8_t*)0x7fff001fede6 = t865;
    *(uint8_t*)0x7fff001fede5 = t866;
    *(uint8_t*)0x7fff001fede4 = t867;
    *(uint8_t*)0x7fff001fede3 = t868;
    *(uint8_t*)0x7fff001fede2 = t869;
    *(uint8_t*)0x7fff001fede1 = t870;
    *(uint64_t*)0x7fff001fede0 = v10445;

    // 0x141546936: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v10709;

    // 0x141546971: mov dword ptr [rcx + r8], r15d
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint8_t*)0x7fff001fedb0 = 0x0;
    *(uint32_t*)0x7fff001fedb0 = 0x0;

    // 0x14154698c: cmp r11, rcx
    *(bytes<0>*)<sym> = t871;

    // 0x14154699f: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10827;

    // 0x1415469d2: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = t872;
    *(uint8_t*)0x7fff001fedee = t873;
    *(uint8_t*)0x7fff001feded = t874;
    *(uint8_t*)0x7fff001fedec = t875;
    *(uint8_t*)0x7fff001fedeb = t876;
    *(uint8_t*)0x7fff001fedea = t877;
    *(uint8_t*)0x7fff001fede9 = t878;
    *(uint64_t*)0x7fff001fede8 = v10898;

    // 0x141546b03: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11254;

    // 0x141546b67: mov qword ptr [rbp - 0x38], r8
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v11335;

    // 0x141546c38: mov qword ptr [r15], r12
    *(uint8_t*)0x7fff001fee47 = t879;
    *(uint8_t*)0x7fff001fee46 = t880;
    *(uint8_t*)0x7fff001fee45 = t881;
    *(uint8_t*)0x7fff001fee44 = t882;
    *(uint8_t*)0x7fff001fee43 = t883;
    *(uint8_t*)0x7fff001fee42 = t884;
    *(uint8_t*)0x7fff001fee41 = t885;
    *(uint64_t*)0x7fff001fee40 = v11417;

    // 0x141546c3b: mov qword ptr [r15 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t886;
    *(uint8_t*)0x7fff001fee4e = t887;
    *(uint8_t*)0x7fff001fee4d = t888;
    *(uint8_t*)0x7fff001fee4c = t889;
    *(uint8_t*)0x7fff001fee4b = t890;
    *(uint8_t*)0x7fff001fee4a = t891;
    *(uint8_t*)0x7fff001fee49 = t892;
    *(uint64_t*)0x7fff001fee48 = v11602;

    // 0x141546c46: movzx esi, dl
    *(bytes<0>*)<sym> = t893;
    *(bytes<0>*)<sym> = t894;

    // 0x141546c66: mov qword ptr [r15 + 0x30], r9
    *(uint8_t*)0x7fff001fee77 = t895;
    *(uint8_t*)0x7fff001fee76 = t896;
    *(uint8_t*)0x7fff001fee75 = t897;
    *(uint8_t*)0x7fff001fee74 = t898;
    *(uint8_t*)0x7fff001fee73 = t899;
    *(uint8_t*)0x7fff001fee72 = t900;
    *(uint8_t*)0x7fff001fee71 = t901;
    *(uint64_t*)0x7fff001fee70 = v11747;

    // 0x141546ce1: mov qword ptr [r15 + 0x88], rbx
    *(uint8_t*)0x7fff001feecf = t902;
    *(uint8_t*)0x7fff001feece = t903;
    *(uint8_t*)0x7fff001feecd = t904;
    *(uint8_t*)0x7fff001feecc = t905;
    *(uint8_t*)0x7fff001feecb = t906;
    *(uint8_t*)0x7fff001feeca = t907;
    *(uint8_t*)0x7fff001feec9 = t908;
    *(uint64_t*)0x7fff001feec8 = v11898;

    // 0x141546d1e: or ebx, r8d
    *(bytes<0>*)<sym> = t909;

    // 0x141546d21: cmp rcx, r9
    *(bytes<0>*)<sym> = v11953;

    // 0x141546d24: adc r13d, r8d
    *(bytes<0>*)<sym> = t910;

    // 0x141546d2a: cmp rcx, rdx
    *(bytes<0>*)<sym> = v11953;

    // 0x141546d2d: sbb r13d, ebx
    *(bytes<0>*)<sym> = t911;

    // 0x141546d7c: mov qword ptr [r15 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t912;
    *(uint8_t*)0x7fff001fef2e = t913;
    *(uint8_t*)0x7fff001fef2d = t914;
    *(uint8_t*)0x7fff001fef2c = t915;
    *(uint8_t*)0x7fff001fef2b = t916;
    *(uint8_t*)0x7fff001fef2a = t917;
    *(uint8_t*)0x7fff001fef29 = t918;
    *(uint64_t*)0x7fff001fef28 = v12120;

    // 0x141546dc0: mov qword ptr [r15 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v12209;

    // 0x141546e0f: mov qword ptr [r15 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t919;
    *(uint8_t*)0x7fff001fefb6 = t920;
    *(uint8_t*)0x7fff001fefb5 = t921;
    *(uint8_t*)0x7fff001fefb4 = t922;
    *(uint8_t*)0x7fff001fefb3 = t923;
    *(uint8_t*)0x7fff001fefb2 = t924;
    *(uint8_t*)0x7fff001fefb1 = t925;
    *(uint64_t*)0x7fff001fefb0 = v12310;

    // 0x141546e6c: mov qword ptr [r15 + 0x198], rdx
    *(uint8_t*)0x7fff001fefdf = t926;
    *(uint8_t*)0x7fff001fefde = t927;
    *(uint8_t*)0x7fff001fefdd = t928;
    *(uint8_t*)0x7fff001fefdc = t929;
    *(uint8_t*)0x7fff001fefdb = t930;
    *(uint8_t*)0x7fff001fefda = t931;
    *(uint8_t*)0x7fff001fefd9 = t932;
    *(uint64_t*)0x7fff001fefd8 = v12409;

    // 0x1403aa4f1: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0xa4;
    *(uint64_t*)0x7fff001fee38 = 0x1403aa4f6;

    // 0x1403aa4fe: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0xa5;
    *(uint64_t*)0x7fff001feff8 = 0x1403aa502;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t933;
    *(uint8_t*)0x7fff001feff6 = t934;
    *(uint8_t*)0x7fff001feff5 = t935;
    *(uint8_t*)0x7fff001feff4 = t936;
    *(uint8_t*)0x7fff001feff3 = t937;
    *(uint8_t*)0x7fff001feff2 = t938;
    *(uint8_t*)0x7fff001feff1 = t939;
    *(uint64_t*)0x7fff001feff0 = v12678;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t940;
    *(uint8_t*)0x7fff001fefee = t941;
    *(uint8_t*)0x7fff001fefed = t942;
    *(uint8_t*)0x7fff001fefec = t943;
    *(uint8_t*)0x7fff001fefeb = t944;
    *(uint8_t*)0x7fff001fefea = t945;
    *(uint8_t*)0x7fff001fefe9 = t946;
    *(uint64_t*)0x7fff001fefe8 = v12686;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t947;
    *(uint8_t*)0x7fff001fefe6 = t948;
    *(uint8_t*)0x7fff001fefe5 = t949;
    *(uint8_t*)0x7fff001fefe4 = t950;
    *(uint8_t*)0x7fff001fefe3 = t951;
    *(uint8_t*)0x7fff001fefe2 = t952;
    *(uint8_t*)0x7fff001fefe1 = t953;
    *(uint64_t*)0x7fff001fefe0 = v12718;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t954;
    *(uint8_t*)0x7fff001fefde = t955;
    *(uint8_t*)0x7fff001fefdd = t956;
    *(uint8_t*)0x7fff001fefdc = t957;
    *(uint8_t*)0x7fff001fefdb = t958;
    *(uint8_t*)0x7fff001fefda = t959;
    *(uint8_t*)0x7fff001fefd9 = t960;
    *(uint64_t*)0x7fff001fefd8 = v12716;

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
    *(uint8_t*)0x0 = t961;
    *(uint8_t*)0x0 = t961;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t962;
    *(uint8_t*)0x0 = t962;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t963;
    *(uint8_t*)0x0 = t963;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t964;
    *(uint8_t*)0x0 = t964;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t965;
    *(uint8_t*)0x0 = t965;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t966;
    *(uint8_t*)0x0 = t966;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t967;
    *(uint8_t*)0x0 = t967;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t968;
    *(uint8_t*)0x0 = t968;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t969;
    *(uint8_t*)0x0 = t969;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t970;
    *(uint8_t*)0x0 = t970;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t971;
    *(uint8_t*)0x0 = t971;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t972;
    *(uint8_t*)0x0 = t972;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t973;
    *(uint8_t*)0x0 = t973;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t974;
    *(uint8_t*)0x0 = t974;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t975;
    *(uint8_t*)0x0 = t975;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t976;
    *(uint8_t*)0x0 = t976;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t977;
    *(uint8_t*)0x0 = t977;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t978;
    *(uint8_t*)0x0 = t978;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t979;
    *(uint8_t*)0x0 = t979;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t980;
    *(uint8_t*)0x0 = t980;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t981;
    *(uint8_t*)0x0 = t981;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t982;
    *(uint8_t*)0x0 = t982;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t983;
    *(uint8_t*)0x0 = t983;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t984;
    *(uint8_t*)0x0 = t984;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t985;
    *(uint8_t*)0x0 = t985;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t986;
    *(uint8_t*)0x0 = t986;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t987;
    *(uint8_t*)0x0 = t987;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;
```
