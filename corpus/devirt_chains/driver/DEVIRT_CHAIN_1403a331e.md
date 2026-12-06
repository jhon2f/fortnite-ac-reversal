# Devirtualized pseudocode — chain driver_1403a331e

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403a331e` |
| seed | `0x1082bec944770232` |
| insns_emulated | `4162` |
| expected_insns | `1957` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25686` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1849 |
| raw mem_writes | 6048 |
| stmts after lifting | 3765 |
| constant-only writes before fold | 1736 |
| constant-only writes after fold  | 1736 |
| byte-stores coalesced | 182 |
| stmts killed by DCE | 1227 |
| CSE duplicate RHS avoided | 65 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.48 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25688
```

## CSE common sub-expressions

```
    t1 = (v4423 ^ v4421)
    t2 = (v4425 * v4421)
    t3 = (v4436 >> 0x3c)
    t4 = (v4445 >> 0x20)
    t5 = (v4447 >> (zext<64>(extract<7:0>(v4438)) & 0x3f))
    t6 = (v4454 ^ v4432)
    t7 = (v4470 ^ v4468)
    t8 = (v4474 * v4468)
    t9 = (v4485 >> 0x3c)
   t10 = (v4494 >> 0x20)
   t11 = (v4496 >> (zext<64>(extract<7:0>(v4487)) & 0x3f))
   t12 = (v4461 * v4421)
   t13 = (v4503 ^ v4481)
   t14 = (v4514 * v4468)
   t15 = (v4521 ^ v4510)
   t16 = (v4534 ^ v4532)
   t17 = (v4536 * v4532)
   t18 = (v4547 >> 0x3c)
   t19 = (v4556 >> 0x20)
   t20 = (v4558 >> (zext<64>(extract<7:0>(v4549)) & 0x3f))
   t21 = (v4572 ^ v4525)
   t22 = (v4565 ^ v4543)
   t23 = (v4581 * v4532)
   t24 = (v4588 ^ v4510)
   t25 = (v4599 ^ v4592)
   t26 = (v4601 | v4574)
   t27 = concat(extract<63:8>(v4661), ((v4666 == 1) ? 0x1 : 0x0))
   t28 = concat(extract<63:8>(v4661), (((v4666 == 1) ? 0x1 : 0x0) & 0x1))
   t29 = (v4472 ^ v4677)
   t30 = (v4692 * v4677)
   t31 = (v4703 >> 0x3c)
   t32 = (v4712 >> 0x20)
   t33 = (v4714 >> (zext<64>(extract<7:0>(v4705)) & 0x3f))
   t34 = (v4721 ^ v4699)
   t35 = (v4728 * v4677)
   t36 = (v4735 ^ v4510)
   t37 = concat(0x0, ((v4761 == 1) ? 0x1 : 0x0))
   t38 = (v4769 ^ v4767)
   t39 = (v4771 * v4767)
   t40 = (v4782 >> 0x3c)
   t41 = (v4791 >> 0x20)
   t42 = (v4793 >> (zext<64>(extract<7:0>(v4784)) & 0x3f))
   t43 = zext<?>(v4808)
   t44 = zext<?>(v4811)
   t45 = (v4800 ^ v4778)
   t46 = (v4832 * v4767)
   t47 = (v4839 ^ v4510)
   t48 = (v4861 - v4415)
   t49 = (v4863 - v4659)
   t50 = (v4943 + v4882)
   t51 = (v4945 * v4819)
   t52 = (v4659 + v5100)
   t53 = (v5115 + v4415)
   t54 = (v5125 - v5117)
   t55 = (v5428 - v5100)
   t56 = (v5452 + v5444)
   t57 = (v5117 + v5216)
   t58 = (v5478 + v5470)
   t59 = (v5622 * v5630)
   t60 = (v5612 - v5632)
   t61 = (v5655 + v5647)
   t62 = (v5690 + v5682)
   t63 = (v5761 + v4843)
   t64 = (v5780 - v5782)
   t65 = (v5792 + v5782)
   t66 = (v5804 - v5796)
   t67 = (v5834 | v5814)
   t68 = (v5763 * v5814)
   t69 = (v5814 | v5595)
   t70 = (v5877 * v5870)
   t71 = (v5735 ^ v5883)
   t72 = (v5885 - v5796)
   t73 = (v5796 + v5879)
   t74 = (v5892 - v5879)
   t75 = (v5961 * v5954)
   t76 = (v5967 + v5963)
   t77 = (v5969 * v5778)
   t78 = (v6003 ^ v5883)
   t79 = (v6018 - v6011)
   t80 = (v6020 * v6035)
   t81 = (v6042 + v6011)
   t82 = (v6175 * v6035)
   t83 = (v6213 - v6011)
   t84 = (v6206 * v6215)
   t85 = (v6227 - v6011)
   t86 = (v6229 - v6223)
   t87 = (v6249 + v6011)
   t88 = (v6278 + v5857)
   t89 = (v6335 + v5632)
   t90 = (v6367 + v6359)
   t91 = (v6369 + v5492)
   t92 = (v6422 ^ v6420)
   t93 = concat(0x0, ((v6442 == 1) ? 0x1 : 0x0))
   t94 = concat(0x0, (((~(v6472) & ~(v6476)) == 1) ? 0x1 : 0x0))
   t95 = (v6496 - v6424)
   t96 = (v6506 + v6498)
   t97 = (v6516 * v6478)
   t98 = concat(0x0, (((~(v6549) & ~(v6553)) == 1) ? 0x1 : 0x0))
   t99 = (v6557 ^ v6420)
  t100 = (v6559 - v6424)
  t101 = (v6566 - v6518)
  t102 = (v6582 + v6574)
  t103 = (v6584 * v6555)
  t104 = concat(0x0, (((~(v6609) & ~(v6613)) == 1) ? 0x1 : 0x0))
  t105 = (v6508 - v6518)
  t106 = (v6424 + v6480)
  t107 = (v6625 + v6518)
  t108 = (v6617 - v6592)
  t109 = (v6641 * v6615)
  t110 = (v6633 + v6592)
  t111 = (v6653 + v6649)
  t112 = (v6669 ^ v6420)
  t113 = (v6678 + v6671)
  t114 = (v6699 ^ v6420)
  t115 = (v6725 + v6701)
  t116 = (v6741 + v6733)
  t117 = (v6762 ^ v6420)
  t118 = (v6488 - v6764)
  t119 = (v6779 + v6771)
  t120 = (v6789 ^ v6420)
  t121 = (v6813 + v6791)
  t122 = (v6781 * v6522)
  t123 = (v6821 - v6764)
  t124 = (v6833 - v6829)
  t125 = (v6849 + v6841)
  t126 = (v6764 + v6480)
  t127 = (v6859 + v6829)
  t128 = (v6851 * v6615)
  t129 = (v6867 + v6875)
  t130 = (v6898 ^ v6420)
  t131 = (v6907 ^ v6420)
  t132 = (v6909 - v6900)
  t133 = (v6924 + v6916)
  t134 = (v6926 * v6522)
  t135 = (v6945 + v6900)
  t136 = (v6957 ^ v6420)
  t137 = (v6959 - v6949)
  t138 = (v6974 + v6966)
  t139 = (v6976 * v6596)
  t140 = (v6990 ^ v6420)
  t141 = (v6992 - v6949)
  t142 = (v6999 - v6986)
  t143 = (v7015 + v7007)
  t144 = (v6949 + v6480)
  t145 = (v7025 + v6986)
  t146 = (v7017 * v6615)
  t147 = (v7033 + v7041)
  t148 = (v7064 ^ v6420)
  t149 = (v7073 ^ v6420)
  t150 = (v7075 - v7066)
  t151 = (v7090 + v7082)
  t152 = (v7092 * v6522)
  t153 = (v7100 + v7066)
  t154 = (v7112 ^ v6420)
  t155 = (v7114 - v7104)
  t156 = (v7129 + v7121)
  t157 = (v7131 * v6596)
  t158 = (v7154 ^ v6420)
  t159 = (v7156 - v7104)
  t160 = (v7163 - v7139)
  t161 = (v7179 + v7171)
  t162 = (v7104 + v6800)
  t163 = (v7189 + v7139)
  t164 = (v7205 + v7197)
  t165 = (v7181 * v6615)
  t166 = (v7215 + v7217)
  t167 = (v7530 ^ v6420)
  t168 = (v7563 + v7532)
  t169 = (v7590 & v7571)
  t170 = (v7610 ^ v6420)
  t171 = (v7632 + v7612)
  t172 = (v7640 & v7661)
  t173 = (v7674 - v7592)
  t174 = (v7681 * v6984)
  t175 = (v7689 + v7592)
  t176 = (v7701 * v6615)
  t177 = (v7832 ^ v7830)
  t178 = (v7834 * v7830)
  t179 = (v7845 >> 0x3c)
  t180 = (v7854 >> 0x20)
  t181 = (v7856 >> (zext<64>(extract<7:0>(v7847)) & 0x3f))
  t182 = (v7872 ^ v7870)
  t183 = (v7874 * v7870)
  t184 = (v7885 >> 0x3c)
  t185 = (v7894 >> 0x20)
  t186 = (v7896 >> (zext<64>(extract<7:0>(v7887)) & 0x3f))
  t187 = (v7863 ^ v7841)
  t188 = (v7910 * v7830)
  t189 = (v7903 ^ v7881)
  t190 = (v7921 * v7870)
  t191 = (v7928 ^ v7917)
  t192 = (v7939 ^ v7932)
  t193 = (v7950 ^ v7948)
  t194 = (v7952 * v7948)
  t195 = (v7963 >> 0x3c)
  t196 = (v7972 >> 0x20)
  t197 = (v7974 >> (zext<64>(extract<7:0>(v7965)) & 0x3f))
  t198 = (v7981 ^ v7959)
  t199 = (v7988 * v7948)
  t200 = (v7995 ^ v7917)
  t201 = (v8006 ^ v7999)
  t202 = zext<?>(v8032)
  t203 = zext<?>(v8037)
  t204 = (v8058 * v8038)
  t205 = (v8008 | v7941)
  t206 = concat(0x0, ((v8075 == 1) ? 0x1 : 0x0))
  t207 = (v8081 ^ v8079)
  t208 = (v8094 * v8079)
  t209 = (v8105 >> 0x3c)
  t210 = (v8114 >> 0x20)
  t211 = (v8116 >> (zext<64>(extract<7:0>(v8107)) & 0x3f))
  t212 = (v8123 ^ v8101)
  t213 = (v8273 * v8079)
  t214 = concat(0x0, ((((~(v6472) & ~(v6476)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0)))
  t215 = (v8280 ^ v7917)
  t216 = concat(0x0, ((v8306 == 1) ? 0x1 : 0x0))
  t217 = zext<?>(v8319)
  t218 = zext<?>(v8322)
  t219 = (v7828 ^ v8343)
  t220 = (v8345 * v8343)
  t221 = (v8356 >> 0x3c)
  t222 = (v8365 >> 0x20)
  t223 = (v8367 >> (zext<64>(extract<7:0>(v8358)) & 0x3f))
  t224 = (v8374 ^ v8352)
  t225 = (v8381 * v8343)
  t226 = (v8388 ^ v7917)
  t227 = (v8418 - v8410)
  t228 = (v8428 + v8420)
  t229 = (v8430 * v8330)
  t230 = (v8480 + v8410)
  t231 = zext<?>(v8663)
  t232 = concat(extract<63:8>(v8664), (extract<7:0>(v6420) & (((~(v6549) & ~(v6553)) == 1) ? 0x1 : 0x0)))
  t233 = (v8675 - v8484)
  t234 = zext<?>(v8686)
  t235 = (v8677 * v8687)
  t236 = concat(extract<63:8>(v7917), 0x0)
  t237 = (v8902 - v8484)
  t238 = (v8904 - v8700)
  t239 = (v8960 + v8912)
  t240 = zext<?>(v9121)
  t241 = concat(extract<63:8>(v9122), (extract<7:0>(v9119) ^ 0x1))
  t242 = zext<?>(v9135)
  t243 = concat(extract<63:8>(v9136), (extract<7:0>(v9119) & (((~(v6609) & ~(v6613)) == 1) ? 0x1 : 0x0)))
  t244 = (v9147 + v8484)
  t245 = (v9157 - v9149)
  t246 = zext<?>(v9168)
  t247 = (v9159 * v9169)
  t248 = (v9363 - v8484)
  t249 = (v9365 - v8700)
  t250 = (v9381 - v9182)
  t251 = (v9397 + v9389)
  t252 = (v9149 + v8130)
  t253 = (v9407 + v9182)
  t254 = (v9423 + v9415)
  t255 = zext<?>(v9467)
  t256 = concat(extract<63:8>(v9468), (extract<7:0>(v9119) ^ 0xd0))
  t257 = concat(extract<63:8>(v9468), ((extract<7:0>(v9119) ^ 0xd0) + 0x68))
  t258 = (v9485 >> (zext<64>(((extract<7:0>(v9119) ^ 0xd0) + 0x68)) & 0x3f))
  t259 = (v9494 - v9487)
  t260 = (v9518 ^ v9119)
  t261 = (v9538 + v9520)
  t262 = (v9540 - v9510)
  t263 = (v9559 + v9567)
  t264 = (v9569 * v8038)
  t265 = (v9496 - v9581)
  t266 = (v9597 * v8323)
  t267 = zext<?>(v9603)
  t268 = concat(extract<63:8>(v9604), (extract<7:0>(v9119) ^ 0xa5))
  t269 = concat(extract<63:8>(v9604), ((extract<7:0>(v9119) ^ 0xa5) + 0x19))
  t270 = (v9632 >> (zext<64>(((extract<7:0>(v9119) ^ 0xa5) + 0x19)) & 0x3f))
  t271 = (v9634 - v9510)
  t272 = (v9641 - v9577)
  t273 = (v9649 - v9599)
  t274 = (v9657 * v8687)
  t275 = (v9510 + v9577)
  t276 = (v9599 + v9665)
  t277 = (v9669 + v9671)
  t278 = (v9589 - v9671)
  t279 = zext<?>(v9689)
  t280 = concat(extract<63:8>(v9690), (extract<7:0>(v9119) ^ 0xce))
  t281 = concat(extract<63:8>(v9690), ((extract<7:0>(v9119) ^ 0xce) + 0xfd))
  t282 = -(v9510)
  t283 = (v9714 - v9577)
  t284 = (v9722 - v9599)
  t285 = (v9730 - v9665)
  t286 = (v9760 * v9169)
  t287 = (v9752 + v9776)
  t288 = (v9788 - v9776)
  t289 = (v10415 ^ v9119)
  t290 = (v10424 + v10417)
  t291 = (v10434 - v10408)
  t292 = (v10426 ^ v8234)
  t293 = (v10469 - v10450)
  t294 = (v10476 * v8038)
  t295 = (v10436 - v10488)
  t296 = (v10517 & v10519)
  t297 = (v10528 >> 0x1a)
  t298 = (v10530 & v10519)
  t299 = (v10544 >> 0x34)
  t300 = zext<?>(v10669)
  t301 = (v10676 * v8323)
  t302 = (v10733 & v10713)
  t303 = (v10625 >> 0x28)
  t304 = (v10862 >> 0x27)
  t305 = zext<?>(v10893)
  t306 = (v10655 & v10910)
  t307 = (v10927 << 0x28)
  t308 = (v10935 | v10912)
  t309 = (v10949 - v10953)
  t310 = (v10963 - v10953)
  t311 = (v10953 + v10484)
  t312 = (v10955 - v10484)
  t313 = (v10965 - v10484)
  t314 = (v10981 - v10997)
  t315 = (v10999 * v11007)
  t316 = (v10989 - v10997)
  t317 = (v10997 + v11009)
  t318 = (v11013 - v11009)
  t319 = (v10973 + v11021)
  t320 = (v11039 - v11021)
  t321 = (v11023 * v11049)
  t322 = (v11031 + v11051)
  t323 = (v11041 - v11051)
  t324 = (v11100 + v11108)
  t325 = (v11110 - v11112)
  t326 = (v11124 | v11131)
  t327 = (v11114 * v11133)
  t328 = (v11112 + v11140)
  t329 = (v11163 - v11157)
  t330 = (v11173 + v11165)
  t331 = (v11183 * v11108)
  t332 = (v11185 + v11100)
  t333 = (v11189 - v11161)
  t334 = (v11175 * v11007)
  t335 = (v11197 - v11205)
  t336 = (v11209 - v11159)
  t337 = (v11159 + v7571)
  t338 = (v11225 + v11205)
  t339 = (v11217 * v11243)
  t340 = (v11233 + v11261)
  t341 = (v11284 - v11098)
  t342 = (v11286 - v9520)
  t343 = (v11304 + v11302)
  t344 = zext<?>(v11315)
  t345 = zext<?>(v11329)
  t346 = (v11337 | v11330)
  t347 = (v11339 | v11049)
  t348 = (v11346 | v11131)
  t349 = (v11353 | v11007)
  t350 = (v11369 * v11306)
  t351 = (v11380 + v11382)
  t352 = (v11384 + v11376)
  t353 = (v11411 ^ v11413)
  t354 = (v11422 + v11415)
  t355 = (v11424 ^ v8234)
  t356 = (v11464 - v10860)
  t357 = zext<?>(v11485)
  t358 = concat(extract<63:8>(v11486), (extract<7:0>(v11413) ^ 0xb0))
  t359 = concat(extract<63:8>(v11486), ((extract<7:0>(v11413) ^ 0xb0) + 0xf9))
  t360 = (v11503 >> (zext<64>(((extract<7:0>(v11413) ^ 0xb0) + 0xf9)) & 0x3f))
  t361 = (v11512 * v11466)
  t362 = (v10860 + v11514)
  t363 = (v11522 - v11518)
  t364 = (v11524 * v11367)
  t365 = (v11454 & v11536)
  t366 = (v11443 >> 0x29)
  t367 = zext<?>(v11570)
  t368 = zext<?>(v11586)
  t369 = zext<?>(v11610)
  t370 = (v11611 << 0x29)
  t371 = -(v11518)
  t372 = (v11626 - v11532)
  t373 = (v11634 + v11619)
  t374 = (v11514 + v11532)
  t375 = (v11658 - v11650)
  t376 = (v11532 + v11518)
  t377 = (v11642 * v9169)
  t378 = (v11660 - v11676)
  t379 = (v11668 + v11676)
  t380 = -(v11712)
  t381 = (v11714 * v11133)
  t382 = (v11722 + v11712)
  t383 = (v10951 - v11726)
  t384 = (v11734 * v10695)
  t385 = -(v11726)
  t386 = (v11726 + v11742)
  t387 = (v11752 - v11742)
  t388 = (v11768 * v11776)
  t389 = (v11778 + v11760)
  t390 = (v11520 - v11505)
  t391 = concat(0x1ffffffff, ((v6528 == 1) ? 0x1 : 0x0))
  t392 = concat(extract<63:8>(v11809), (v11314 | ((v6528 == 1) ? 0x1 : 0x0)))
  t393 = concat(0x8e3e595d532ca3, (0x1 | ((v6528 == 1) ? 0x1 : 0x0)))
  t394 = concat(0x8e3e595d532ca3, ((0x1 | ((v6528 == 1) ? 0x1 : 0x0)) & (v11314 | ((v6528 == 1) ? 0x1 : 0x0))))
  t395 = zext<?>(v11859)
  t396 = (v11860 | v11776)
  t397 = (v11799 * v11862)
  t398 = (v11869 + v11505)
  t399 = (v11892 ^ v9119)
  t400 = (v11901 + v11894)
  t401 = (v11903 & v11432)
  t402 = (v11918 - v11911)
  t403 = (v11920 * v11862)
  t404 = (v11945 + v11928)
  t405 = concat(extract<63:8>(v12436), 0x1)
  t406 = (v12539 * v12547)
  t407 = (v12561 - v12553)
  t408 = -(v12553)
  t409 = (v12581 + v11911)
  t410 = (v12607 * v12547)
  t411 = -(v12615)
  t412 = (v12627 + v12619)
  t413 = (v12629 * v12637)
  t414 = (v12637 * v12563)
  t415 = (v12589 - v12645)
  t416 = (v12649 * v12657)
  t417 = (v12643 - v12645)
  t418 = (v12663 - v12659)
  t419 = (v12571 - v12645)
  t420 = (v12687 + v12549)
  t421 = (v12711 - v12659)
  t422 = (v12695 + v12659)
  t423 = (v12719 * v12751)
  t424 = (v12735 - v12753)
  t425 = (v12743 + v12753)
  t426 = (v12800 - v12798)
  t427 = (v12810 + v12802)
  t428 = (v12826 - v12798)
  t429 = (v12846 + v12844)
  t430 = (v12798 + v8130)
  t431 = (v12872 + v12864)
  t432 = (v12619 - v12639)
  t433 = (v12919 + v12911)
  t434 = (v12921 * v12657)
  t435 = (v12911 - v12929)
  t436 = (v12941 + v12933)
  t437 = (v12963 + v12955)
  t438 = (v12965 * v12751)
  t439 = (v12955 - v12973)
  t440 = (v12977 + v12985)
  t441 = (v12999 + v12615)
  t442 = (v13007 + v12639)
  t443 = (v13015 + v12929)
  t444 = (v13031 + v12973)
  t445 = (v13055 + v13047)
  t446 = (v13057 + v9448)
  t447 = (v13241 * v13239)
  t448 = (v13247 >> 0x20)
  t449 = (v13256 >> 0x3c)
  t450 = (v13249 >> (zext<64>(extract<7:0>(v13258)) & 0x3f))
  t451 = (v13265 ^ v13243)
  t452 = (v13274 * v13239)
  t453 = (v13281 ^ v13235)
  t454 = (v13237 << 0x30)
  t455 = (v13292 | v13131)
  t456 = (v13306 * v13285)
  t457 = -(v13308)
  t458 = (v13324 * v13285)
  t459 = (v13330 ^ v13235)
  t460 = (v13332 ^ v13326)
  t461 = (v13346 * v13285)
  t462 = (v13352 - v13348)
  t463 = extract<63:56>(v2048)
  t464 = extract<55:48>(v2048)
  t465 = extract<47:40>(v2048)
  t466 = extract<39:32>(v2048)
  t467 = extract<31:24>(v2048)
  t468 = extract<23:16>(v2048)
  t469 = extract<15:8>(v2048)
  t470 = extract<63:56>(v2050)
  t471 = extract<55:48>(v2050)
  t472 = extract<47:40>(v2050)
  t473 = extract<39:32>(v2050)
  t474 = extract<31:24>(v2050)
  t475 = extract<23:16>(v2050)
  t476 = extract<15:8>(v2050)
  t477 = extract<63:56>(v2054)
  t478 = extract<55:48>(v2054)
  t479 = extract<47:40>(v2054)
  t480 = extract<39:32>(v2054)
  t481 = extract<31:24>(v2054)
  t482 = extract<23:16>(v2054)
  t483 = extract<15:8>(v2054)
  t484 = extract<63:56>(v2058)
  t485 = extract<55:48>(v2058)
  t486 = extract<47:40>(v2058)
  t487 = extract<39:32>(v2058)
  t488 = extract<31:24>(v2058)
  t489 = extract<23:16>(v2058)
  t490 = extract<15:8>(v2058)
  t491 = extract<63:56>(v2056)
  t492 = extract<55:48>(v2056)
  t493 = extract<47:40>(v2056)
  t494 = extract<39:32>(v2056)
  t495 = extract<31:24>(v2056)
  t496 = extract<23:16>(v2056)
  t497 = extract<15:8>(v2056)
  t498 = extract<63:56>(v2051)
  t499 = extract<55:48>(v2051)
  t500 = extract<47:40>(v2051)
  t501 = extract<39:32>(v2051)
  t502 = extract<31:24>(v2051)
  t503 = extract<23:16>(v2051)
  t504 = extract<15:8>(v2051)
  t505 = extract<63:56>(v2053)
  t506 = extract<55:48>(v2053)
  t507 = extract<47:40>(v2053)
  t508 = extract<39:32>(v2053)
  t509 = extract<31:24>(v2053)
  t510 = extract<23:16>(v2053)
  t511 = extract<15:8>(v2053)
  t512 = extract<63:56>(v2055)
  t513 = extract<55:48>(v2055)
  t514 = extract<47:40>(v2055)
  t515 = extract<39:32>(v2055)
  t516 = extract<31:24>(v2055)
  t517 = extract<23:16>(v2055)
  t518 = extract<15:8>(v2055)
  t519 = extract<63:56>(v2057)
  t520 = extract<55:48>(v2057)
  t521 = extract<47:40>(v2057)
  t522 = extract<39:32>(v2057)
  t523 = extract<31:24>(v2057)
  t524 = extract<23:16>(v2057)
  t525 = extract<15:8>(v2057)
  t526 = extract<63:56>(v2403)
  t527 = extract<55:48>(v2403)
  t528 = extract<47:40>(v2403)
  t529 = extract<39:32>(v2403)
  t530 = extract<31:24>(v2403)
  t531 = extract<23:16>(v2403)
  t532 = extract<15:8>(v2403)
  t533 = extract<63:56>(v2059)
  t534 = extract<55:48>(v2059)
  t535 = extract<47:40>(v2059)
  t536 = extract<39:32>(v2059)
  t537 = extract<31:24>(v2059)
  t538 = extract<23:16>(v2059)
  t539 = extract<15:8>(v2059)
  t540 = extract<63:56>(v2049)
  t541 = extract<55:48>(v2049)
  t542 = extract<47:40>(v2049)
  t543 = extract<39:32>(v2049)
  t544 = extract<31:24>(v2049)
  t545 = extract<23:16>(v2049)
  t546 = extract<15:8>(v2049)
  t547 = extract<63:56>(v4472)
  t548 = extract<55:48>(v4472)
  t549 = extract<47:40>(v4472)
  t550 = extract<39:32>(v4472)
  t551 = extract<31:24>(v4472)
  t552 = extract<23:16>(v4472)
  t553 = extract<15:8>(v4472)
  t554 = (v4739 - v4746)
  t555 = (((v4666 == 1) ? 0x1 : 0x0) & 0x1)
  t556 = zext<?>(v4807)
  t557 = (extract<31:0>(v4765) & v4808)
  t558 = extract<63:56>(v4812)
  t559 = extract<55:48>(v4812)
  t560 = extract<47:40>(v4812)
  t561 = extract<39:32>(v4812)
  t562 = extract<31:24>(v4811)
  t563 = extract<23:16>(v4811)
  t564 = extract<15:8>(v4811)
  t565 = extract<63:56>(v4843)
  t566 = extract<55:48>(v4843)
  t567 = extract<47:40>(v4843)
  t568 = extract<39:32>(v4843)
  t569 = extract<31:24>(v4843)
  t570 = extract<23:16>(v4843)
  t571 = extract<15:8>(v4843)
  t572 = extract<63:56>(v5229)
  t573 = extract<55:48>(v5229)
  t574 = extract<47:40>(v5229)
  t575 = extract<39:32>(v5229)
  t576 = extract<31:24>(v5229)
  t577 = extract<23:16>(v5229)
  t578 = extract<15:8>(v5229)
  t579 = extract<63:56>(v5255)
  t580 = extract<55:48>(v5255)
  t581 = extract<47:40>(v5255)
  t582 = extract<39:32>(v5255)
  t583 = extract<31:24>(v5255)
  t584 = extract<23:16>(v5255)
  t585 = extract<15:8>(v5255)
  t586 = extract<63:56>(v5268)
  t587 = extract<55:48>(v5268)
  t588 = extract<47:40>(v5268)
  t589 = extract<39:32>(v5268)
  t590 = extract<31:24>(v5268)
  t591 = extract<23:16>(v5268)
  t592 = extract<15:8>(v5268)
  t593 = extract<63:56>(v5281)
  t594 = extract<55:48>(v5281)
  t595 = extract<47:40>(v5281)
  t596 = extract<39:32>(v5281)
  t597 = extract<31:24>(v5281)
  t598 = extract<23:16>(v5281)
  t599 = extract<15:8>(v5281)
  t600 = extract<63:56>(v5492)
  t601 = extract<55:48>(v5492)
  t602 = extract<47:40>(v5492)
  t603 = extract<39:32>(v5492)
  t604 = extract<31:24>(v5492)
  t605 = extract<23:16>(v5492)
  t606 = extract<15:8>(v5492)
  t607 = extract<63:56>(v5632)
  t608 = extract<55:48>(v5632)
  t609 = extract<47:40>(v5632)
  t610 = extract<39:32>(v5632)
  t611 = extract<31:24>(v5632)
  t612 = extract<23:16>(v5632)
  t613 = extract<15:8>(v5632)
  t614 = extract<63:56>(v5930)
  t615 = extract<55:48>(v5930)
  t616 = extract<47:40>(v5930)
  t617 = extract<39:32>(v5930)
  t618 = extract<31:24>(v5930)
  t619 = extract<23:16>(v5930)
  t620 = extract<15:8>(v5930)
  t621 = extract<63:56>(v5920)
  t622 = extract<55:48>(v5920)
  t623 = extract<47:40>(v5920)
  t624 = extract<39:32>(v5920)
  t625 = extract<31:24>(v5920)
  t626 = extract<23:16>(v5920)
  t627 = extract<15:8>(v5920)
  t628 = extract<63:56>(v5977)
  t629 = extract<55:48>(v5977)
  t630 = extract<47:40>(v5977)
  t631 = extract<39:32>(v5977)
  t632 = extract<31:24>(v5977)
  t633 = extract<23:16>(v5977)
  t634 = extract<15:8>(v5977)
  t635 = extract<63:56>(v6046)
  t636 = extract<55:48>(v6046)
  t637 = extract<47:40>(v6046)
  t638 = extract<39:32>(v6046)
  t639 = extract<31:24>(v6046)
  t640 = extract<23:16>(v6046)
  t641 = extract<15:8>(v6046)
  t642 = extract<63:56>(v6187)
  t643 = extract<55:48>(v6187)
  t644 = extract<47:40>(v6187)
  t645 = extract<39:32>(v6187)
  t646 = extract<31:24>(v6187)
  t647 = extract<23:16>(v6187)
  t648 = extract<15:8>(v6187)
  t649 = extract<63:56>(v6257)
  t650 = extract<55:48>(v6257)
  t651 = extract<47:40>(v6257)
  t652 = extract<39:32>(v6257)
  t653 = extract<31:24>(v6257)
  t654 = extract<23:16>(v6257)
  t655 = extract<15:8>(v6257)
  t656 = extract<63:56>(v6286)
  t657 = extract<55:48>(v6286)
  t658 = extract<47:40>(v6286)
  t659 = extract<39:32>(v6286)
  t660 = extract<31:24>(v6286)
  t661 = extract<23:16>(v6286)
  t662 = extract<15:8>(v6286)
  t663 = extract<63:56>(v6393)
  t664 = extract<55:48>(v6393)
  t665 = extract<47:40>(v6393)
  t666 = extract<39:32>(v6393)
  t667 = extract<31:24>(v6393)
  t668 = extract<23:16>(v6393)
  t669 = extract<15:8>(v6393)
  t670 = (v6420 - v6431)
  t671 = (v6420 - v6461)
  t672 = (v6420 - v6524)
  t673 = ((v6528 == 1) ? 0x1 : 0x0)
  t674 = (v6420 - v6538)
  t675 = (v6420 - v6598)
  t676 = extract<63:56>(v6680)
  t677 = extract<55:48>(v6680)
  t678 = extract<47:40>(v6680)
  t679 = extract<39:32>(v6680)
  t680 = extract<31:24>(v6680)
  t681 = extract<23:16>(v6680)
  t682 = extract<15:8>(v6680)
  t683 = extract<63:56>(v6743)
  t684 = extract<55:48>(v6743)
  t685 = extract<47:40>(v6743)
  t686 = extract<39:32>(v6743)
  t687 = extract<31:24>(v6743)
  t688 = extract<23:16>(v6743)
  t689 = extract<15:8>(v6743)
  t690 = extract<63:56>(v6879)
  t691 = extract<55:48>(v6879)
  t692 = extract<47:40>(v6879)
  t693 = extract<39:32>(v6879)
  t694 = extract<31:24>(v6879)
  t695 = extract<23:16>(v6879)
  t696 = extract<15:8>(v6879)
  t697 = extract<63:56>(v7045)
  t698 = extract<55:48>(v7045)
  t699 = extract<47:40>(v7045)
  t700 = extract<39:32>(v7045)
  t701 = extract<31:24>(v7045)
  t702 = extract<23:16>(v7045)
  t703 = extract<15:8>(v7045)
  t704 = extract<63:56>(v7276)
  t705 = extract<55:48>(v7276)
  t706 = extract<47:40>(v7276)
  t707 = extract<39:32>(v7276)
  t708 = extract<31:24>(v7276)
  t709 = extract<23:16>(v7276)
  t710 = extract<15:8>(v7276)
  t711 = extract<63:56>(v7532)
  t712 = extract<55:48>(v7532)
  t713 = extract<47:40>(v7532)
  t714 = extract<39:32>(v7532)
  t715 = extract<31:24>(v7532)
  t716 = extract<23:16>(v7532)
  t717 = extract<15:8>(v7532)
  t718 = extract<63:56>(v7571)
  t719 = extract<55:48>(v7571)
  t720 = extract<47:40>(v7571)
  t721 = extract<39:32>(v7571)
  t722 = extract<31:24>(v7571)
  t723 = extract<23:16>(v7571)
  t724 = extract<15:8>(v7571)
  t725 = extract<63:56>(v7592)
  t726 = extract<55:48>(v7592)
  t727 = extract<47:40>(v7592)
  t728 = extract<39:32>(v7592)
  t729 = extract<31:24>(v7592)
  t730 = extract<23:16>(v7592)
  t731 = extract<15:8>(v7592)
  t732 = extract<63:56>(v7612)
  t733 = extract<55:48>(v7612)
  t734 = extract<47:40>(v7612)
  t735 = extract<39:32>(v7612)
  t736 = extract<31:24>(v7612)
  t737 = extract<23:16>(v7612)
  t738 = extract<15:8>(v7612)
  t739 = extract<63:56>(v7640)
  t740 = extract<55:48>(v7640)
  t741 = extract<47:40>(v7640)
  t742 = extract<39:32>(v7640)
  t743 = extract<31:24>(v7640)
  t744 = extract<23:16>(v7640)
  t745 = extract<15:8>(v7640)
  t746 = extract<63:56>(v7661)
  t747 = extract<55:48>(v7661)
  t748 = extract<47:40>(v7661)
  t749 = extract<39:32>(v7661)
  t750 = extract<31:24>(v7661)
  t751 = extract<23:16>(v7661)
  t752 = extract<15:8>(v7661)
  t753 = extract<63:56>(v7703)
  t754 = extract<55:48>(v7703)
  t755 = extract<47:40>(v7703)
  t756 = extract<39:32>(v7703)
  t757 = extract<31:24>(v7703)
  t758 = extract<23:16>(v7703)
  t759 = extract<15:8>(v7703)
  t760 = extract<31:0>(v6420)
  t761 = (v8032 & extract<31:0>(v8035))
  t762 = extract<63:56>(v8038)
  t763 = extract<55:48>(v8038)
  t764 = extract<47:40>(v8038)
  t765 = extract<39:32>(v8038)
  t766 = extract<31:24>(v8037)
  t767 = extract<23:16>(v8037)
  t768 = extract<15:8>(v8037)
  t769 = extract<63:56>(v7828)
  t770 = extract<55:48>(v7828)
  t771 = extract<47:40>(v7828)
  t772 = extract<39:32>(v7828)
  t773 = extract<31:24>(v7828)
  t774 = extract<23:16>(v7828)
  t775 = extract<15:8>(v7828)
  t776 = extract<63:56>(v8130)
  t777 = extract<55:48>(v8130)
  t778 = extract<47:40>(v8130)
  t779 = extract<39:32>(v8130)
  t780 = extract<31:24>(v8130)
  t781 = extract<23:16>(v8130)
  t782 = extract<15:8>(v8130)
  t783 = extract<63:56>(v8143)
  t784 = extract<55:48>(v8143)
  t785 = extract<47:40>(v8143)
  t786 = extract<39:32>(v8143)
  t787 = extract<31:24>(v8143)
  t788 = extract<23:16>(v8143)
  t789 = extract<15:8>(v8143)
  t790 = extract<63:56>(v8156)
  t791 = extract<55:48>(v8156)
  t792 = extract<47:40>(v8156)
  t793 = extract<39:32>(v8156)
  t794 = extract<31:24>(v8156)
  t795 = extract<23:16>(v8156)
  t796 = extract<15:8>(v8156)
  t797 = extract<63:56>(v8169)
  t798 = extract<55:48>(v8169)
  t799 = extract<47:40>(v8169)
  t800 = extract<39:32>(v8169)
  t801 = extract<31:24>(v8169)
  t802 = extract<23:16>(v8169)
  t803 = extract<15:8>(v8169)
  t804 = extract<63:56>(v8182)
  t805 = extract<55:48>(v8182)
  t806 = extract<47:40>(v8182)
  t807 = extract<39:32>(v8182)
  t808 = extract<31:24>(v8182)
  t809 = extract<23:16>(v8182)
  t810 = extract<15:8>(v8182)
  t811 = extract<63:56>(v8195)
  t812 = extract<55:48>(v8195)
  t813 = extract<47:40>(v8195)
  t814 = extract<39:32>(v8195)
  t815 = extract<31:24>(v8195)
  t816 = extract<23:16>(v8195)
  t817 = extract<15:8>(v8195)
  t818 = extract<63:56>(v8208)
  t819 = extract<55:48>(v8208)
  t820 = extract<47:40>(v8208)
  t821 = extract<39:32>(v8208)
  t822 = extract<31:24>(v8208)
  t823 = extract<23:16>(v8208)
  t824 = extract<15:8>(v8208)
  t825 = extract<63:56>(v8221)
  t826 = extract<55:48>(v8221)
  t827 = extract<47:40>(v8221)
  t828 = extract<39:32>(v8221)
  t829 = extract<31:24>(v8221)
  t830 = extract<23:16>(v8221)
  t831 = extract<15:8>(v8221)
  t832 = extract<63:56>(v8234)
  t833 = extract<55:48>(v8234)
  t834 = extract<47:40>(v8234)
  t835 = extract<39:32>(v8234)
  t836 = extract<31:24>(v8234)
  t837 = extract<23:16>(v8234)
  t838 = extract<15:8>(v8234)
  t839 = extract<63:56>(v8247)
  t840 = extract<55:48>(v8247)
  t841 = extract<47:40>(v8247)
  t842 = extract<39:32>(v8247)
  t843 = extract<31:24>(v8247)
  t844 = extract<23:16>(v8247)
  t845 = extract<15:8>(v8247)
  t846 = extract<63:56>(v7693)
  t847 = extract<55:48>(v7693)
  t848 = extract<47:40>(v7693)
  t849 = extract<39:32>(v7693)
  t850 = extract<31:24>(v7693)
  t851 = extract<23:16>(v7693)
  t852 = extract<15:8>(v7693)
  t853 = (v8291 - v8298)
  t854 = ((((~(v6472) & ~(v6476)) == 1) ? 0x1 : 0x0) & ((v8075 == 1) ? 0x1 : 0x0))
  t855 = zext<?>(v8318)
  t856 = (extract<31:0>(v8316) & v8319)
  t857 = extract<63:56>(v8323)
  t858 = extract<55:48>(v8323)
  t859 = extract<47:40>(v8323)
  t860 = extract<39:32>(v8323)
  t861 = extract<31:24>(v8322)
  t862 = extract<23:16>(v8322)
  t863 = extract<15:8>(v8322)
  t864 = extract<63:56>(v8392)
  t865 = extract<55:48>(v8392)
  t866 = extract<47:40>(v8392)
  t867 = extract<39:32>(v8392)
  t868 = extract<31:24>(v8392)
  t869 = extract<23:16>(v8392)
  t870 = extract<15:8>(v8392)
  t871 = (extract<7:0>(v6420) & (((~(v6549) & ~(v6553)) == 1) ? 0x1 : 0x0))
  t872 = zext<?>(v8685)
  t873 = extract<63:56>(v8687)
  t874 = extract<55:48>(v8687)
  t875 = extract<47:40>(v8687)
  t876 = extract<39:32>(v8687)
  t877 = extract<31:24>(v8686)
  t878 = extract<23:16>(v8686)
  t879 = extract<15:8>(v8686)
  t880 = extract<31:0>(v9119)
  t881 = (extract<7:0>(v9119) ^ 0x1)
  t882 = (extract<7:0>(v9119) & (((~(v6609) & ~(v6613)) == 1) ? 0x1 : 0x0))
  t883 = zext<?>(v9167)
  t884 = extract<63:56>(v9169)
  t885 = extract<55:48>(v9169)
  t886 = extract<47:40>(v9169)
  t887 = extract<39:32>(v9169)
  t888 = extract<31:24>(v9168)
  t889 = extract<23:16>(v9168)
  t890 = extract<15:8>(v9168)
  t891 = extract<63:56>(v9448)
  t892 = extract<55:48>(v9448)
  t893 = extract<47:40>(v9448)
  t894 = extract<39:32>(v9448)
  t895 = extract<31:24>(v9448)
  t896 = extract<23:16>(v9448)
  t897 = extract<15:8>(v9448)
  t898 = extract<63:56>(v9520)
  t899 = extract<55:48>(v9520)
  t900 = extract<47:40>(v9520)
  t901 = extract<39:32>(v9520)
  t902 = extract<31:24>(v9520)
  t903 = extract<23:16>(v9520)
  t904 = extract<15:8>(v9520)
  t905 = extract<63:56>(v9540)
  t906 = extract<55:48>(v9540)
  t907 = extract<47:40>(v9540)
  t908 = extract<39:32>(v9540)
  t909 = extract<31:24>(v9540)
  t910 = extract<23:16>(v9540)
  t911 = extract<15:8>(v9540)
  t912 = extract<63:56>(v9119)
  t913 = extract<55:48>(v9119)
  t914 = extract<47:40>(v9119)
  t915 = extract<39:32>(v9119)
  t916 = extract<31:24>(v9119)
  t917 = extract<23:16>(v9119)
  t918 = extract<15:8>(v9119)
  t919 = extract<63:56>(v9802)
  t920 = extract<55:48>(v9802)
  t921 = extract<47:40>(v9802)
  t922 = extract<39:32>(v9802)
  t923 = extract<31:24>(v9802)
  t924 = extract<23:16>(v9802)
  t925 = extract<15:8>(v9802)
  t926 = extract<63:56>(v10496)
  t927 = extract<55:48>(v10496)
  t928 = extract<47:40>(v10496)
  t929 = extract<39:32>(v10496)
  t930 = extract<31:24>(v10496)
  t931 = extract<23:16>(v10496)
  t932 = extract<15:8>(v10496)
  t933 = extract<63:56>(v10627)
  t934 = extract<55:48>(v10627)
  t935 = extract<47:40>(v10627)
  t936 = extract<39:32>(v10627)
  t937 = extract<31:24>(v10627)
  t938 = extract<23:16>(v10627)
  t939 = extract<15:8>(v10627)
  t940 = extract<31:0>(v10667)
  t941 = extract<63:56>(v10678)
  t942 = extract<55:48>(v10678)
  t943 = extract<47:40>(v10678)
  t944 = extract<39:32>(v10678)
  t945 = extract<31:24>(v10678)
  t946 = extract<23:16>(v10678)
  t947 = extract<15:8>(v10678)
  t948 = extract<63:56>(v10695)
  t949 = extract<55:48>(v10695)
  t950 = extract<47:40>(v10695)
  t951 = extract<39:32>(v10695)
  t952 = (extract<31:0>(v10742) + zext<?>(v10887))
  t953 = extract<63:56>(v11077)
  t954 = extract<55:48>(v11077)
  t955 = extract<47:40>(v11077)
  t956 = extract<39:32>(v11077)
  t957 = extract<31:24>(v11077)
  t958 = extract<23:16>(v11077)
  t959 = extract<15:8>(v11077)
  t960 = extract<63:56>(v11133)
  t961 = extract<55:48>(v11133)
  t962 = extract<47:40>(v11133)
  t963 = extract<39:32>(v11133)
  t964 = extract<31:24>(v11133)
  t965 = extract<23:16>(v11133)
  t966 = extract<15:8>(v11133)
  t967 = extract<63:56>(v11243)
  t968 = extract<55:48>(v11243)
  t969 = extract<47:40>(v11243)
  t970 = extract<39:32>(v11243)
  t971 = extract<63:56>(v11265)
  t972 = extract<55:48>(v11265)
  t973 = extract<47:40>(v11265)
  t974 = extract<39:32>(v11265)
  t975 = extract<31:24>(v11265)
  t976 = extract<23:16>(v11265)
  t977 = extract<15:8>(v11265)
  t978 = zext<?>(v11314)
  t979 = extract<63:56>(v11316)
  t980 = extract<55:48>(v11316)
  t981 = extract<47:40>(v11316)
  t982 = extract<39:32>(v11316)
  t983 = extract<31:24>(v11315)
  t984 = extract<23:16>(v11315)
  t985 = extract<15:8>(v11315)
  t986 = (v11315 & 0x1)
  t987 = extract<63:56>(v11392)
  t988 = extract<55:48>(v11392)
  t989 = extract<47:40>(v11392)
  t990 = extract<39:32>(v11392)
  t991 = extract<31:24>(v11392)
  t992 = extract<23:16>(v11392)
  t993 = extract<15:8>(v11392)
  t994 = extract<63:56>(v11466)
  t995 = extract<55:48>(v11466)
  t996 = extract<47:40>(v11466)
  t997 = extract<39:32>(v11466)
  t998 = extract<31:24>(v11466)
  t999 = extract<23:16>(v11466)
  t1000 = extract<15:8>(v11466)
  t1001 = extract<31:0>(v11413)
  t1002 = extract<31:0>(v11561)
  t1003 = (extract<31:0>(v11561) + zext<?>(v11580))
  t1004 = (v11586 - (v11570 + zext<?>(v11604)))
  t1005 = ((0x1 | ((v6528 == 1) ? 0x1 : 0x0)) & (v11314 | ((v6528 == 1) ? 0x1 : 0x0)))
  t1006 = zext<?>(v11858)
  t1007 = extract<63:56>(v11873)
  t1008 = extract<55:48>(v11873)
  t1009 = extract<47:40>(v11873)
  t1010 = extract<39:32>(v11873)
  t1011 = extract<31:24>(v11873)
  t1012 = extract<23:16>(v11873)
  t1013 = extract<15:8>(v11873)
  t1014 = extract<63:56>(v11911)
  t1015 = extract<55:48>(v11911)
  t1016 = extract<47:40>(v11911)
  t1017 = extract<39:32>(v11911)
  t1018 = extract<31:24>(v11911)
  t1019 = extract<23:16>(v11911)
  t1020 = extract<15:8>(v11911)
  t1021 = extract<63:56>(v11988)
  t1022 = extract<55:48>(v11988)
  t1023 = extract<47:40>(v11988)
  t1024 = extract<39:32>(v11988)
  t1025 = extract<31:24>(v11988)
  t1026 = extract<23:16>(v11988)
  t1027 = extract<15:8>(v11988)
  t1028 = extract<63:56>(v12009)
  t1029 = extract<55:48>(v12009)
  t1030 = extract<47:40>(v12009)
  t1031 = extract<39:32>(v12009)
  t1032 = extract<31:24>(v12009)
  t1033 = extract<23:16>(v12009)
  t1034 = extract<15:8>(v12009)
  t1035 = extract<63:56>(v12179)
  t1036 = extract<55:48>(v12179)
  t1037 = extract<47:40>(v12179)
  t1038 = extract<39:32>(v12179)
  t1039 = extract<31:24>(v12179)
  t1040 = extract<23:16>(v12179)
  t1041 = extract<15:8>(v12179)
  t1042 = extract<63:56>(v12336)
  t1043 = extract<55:48>(v12336)
  t1044 = extract<47:40>(v12336)
  t1045 = extract<39:32>(v12336)
  t1046 = extract<31:24>(v12336)
  t1047 = extract<23:16>(v12336)
  t1048 = extract<15:8>(v12336)
  t1049 = extract<63:56>(v12349)
  t1050 = extract<55:48>(v12349)
  t1051 = extract<47:40>(v12349)
  t1052 = extract<39:32>(v12349)
  t1053 = extract<31:24>(v12349)
  t1054 = extract<23:16>(v12349)
  t1055 = extract<15:8>(v12349)
  t1056 = extract<63:56>(v12362)
  t1057 = extract<55:48>(v12362)
  t1058 = extract<47:40>(v12362)
  t1059 = extract<39:32>(v12362)
  t1060 = extract<31:24>(v12362)
  t1061 = extract<23:16>(v12362)
  t1062 = extract<15:8>(v12362)
  t1063 = extract<63:56>(v12375)
  t1064 = extract<55:48>(v12375)
  t1065 = extract<47:40>(v12375)
  t1066 = extract<39:32>(v12375)
  t1067 = extract<31:24>(v12375)
  t1068 = extract<23:16>(v12375)
  t1069 = extract<15:8>(v12375)
  t1070 = extract<63:56>(v12388)
  t1071 = extract<55:48>(v12388)
  t1072 = extract<47:40>(v12388)
  t1073 = extract<39:32>(v12388)
  t1074 = extract<31:24>(v12388)
  t1075 = extract<23:16>(v12388)
  t1076 = extract<15:8>(v12388)
  t1077 = extract<63:56>(v11700)
  t1078 = extract<55:48>(v11700)
  t1079 = extract<47:40>(v11700)
  t1080 = extract<39:32>(v11700)
  t1081 = extract<31:24>(v11700)
  t1082 = extract<23:16>(v11700)
  t1083 = extract<15:8>(v11700)
  t1084 = extract<63:56>(v11782)
  t1085 = extract<55:48>(v11782)
  t1086 = extract<47:40>(v11782)
  t1087 = extract<39:32>(v11782)
  t1088 = extract<31:24>(v11782)
  t1089 = extract<23:16>(v11782)
  t1090 = extract<15:8>(v11782)
  t1091 = extract<63:56>(v12423)
  t1092 = extract<55:48>(v12423)
  t1093 = extract<47:40>(v12423)
  t1094 = extract<39:32>(v12423)
  t1095 = extract<31:24>(v12423)
  t1096 = extract<23:16>(v12423)
  t1097 = extract<15:8>(v12423)
  t1098 = extract<63:56>(v12436)
  t1099 = extract<55:48>(v12436)
  t1100 = extract<47:40>(v12436)
  t1101 = extract<39:32>(v12436)
  t1102 = extract<31:24>(v12436)
  t1103 = extract<23:16>(v12436)
  t1104 = extract<15:8>(v12436)
  t1105 = extract<63:56>(v12779)
  t1106 = extract<55:48>(v12779)
  t1107 = extract<47:40>(v12779)
  t1108 = extract<39:32>(v12779)
  t1109 = extract<31:24>(v12779)
  t1110 = extract<23:16>(v12779)
  t1111 = extract<15:8>(v12779)
  t1112 = extract<63:56>(v12886)
  t1113 = extract<55:48>(v12886)
  t1114 = extract<47:40>(v12886)
  t1115 = extract<39:32>(v12886)
  t1116 = extract<31:24>(v12886)
  t1117 = extract<23:16>(v12886)
  t1118 = extract<15:8>(v12886)
  t1119 = extract<63:56>(v13113)
  t1120 = extract<55:48>(v13113)
  t1121 = extract<47:40>(v13113)
  t1122 = extract<39:32>(v13113)
  t1123 = extract<31:24>(v13113)
  t1124 = extract<23:16>(v13113)
  t1125 = extract<15:8>(v13113)
  t1126 = extract<63:56>(v13121)
  t1127 = extract<55:48>(v13121)
  t1128 = extract<47:40>(v13121)
  t1129 = extract<39:32>(v13121)
  t1130 = extract<31:24>(v13121)
  t1131 = extract<23:16>(v13121)
  t1132 = extract<15:8>(v13121)
  t1133 = extract<63:56>(v13153)
  t1134 = extract<55:48>(v13153)
  t1135 = extract<47:40>(v13153)
  t1136 = extract<39:32>(v13153)
  t1137 = extract<31:24>(v13153)
  t1138 = extract<23:16>(v13153)
  t1139 = extract<15:8>(v13153)
  t1140 = extract<63:56>(v13151)
  t1141 = extract<55:48>(v13151)
  t1142 = extract<47:40>(v13151)
  t1143 = extract<39:32>(v13151)
  t1144 = extract<31:24>(v13151)
  t1145 = extract<23:16>(v13151)
  t1146 = extract<15:8>(v13151)
  t1147 = extract<7:0>(v13299)
  t1148 = (0x2 * extract<7:0>(v13299))
  t1149 = (0x3 * extract<7:0>(v13299))
  t1150 = (0x4 * extract<7:0>(v13299))
  t1151 = (0x5 * extract<7:0>(v13299))
  t1152 = (0x6 * extract<7:0>(v13299))
  t1153 = (0x7 * extract<7:0>(v13299))
  t1154 = (0x8 * extract<7:0>(v13299))
  t1155 = (0x9 * extract<7:0>(v13299))
  t1156 = (0xa * extract<7:0>(v13299))
  t1157 = (0xb * extract<7:0>(v13299))
  t1158 = (0xc * extract<7:0>(v13299))
  t1159 = (0xd * extract<7:0>(v13299))
  t1160 = (0xe * extract<7:0>(v13299))
  t1161 = (0xf * extract<7:0>(v13299))
  t1162 = (0x10 * extract<7:0>(v13299))
  t1163 = (0x11 * extract<7:0>(v13299))
  t1164 = (0x12 * extract<7:0>(v13299))
  t1165 = (0x13 * extract<7:0>(v13299))
  t1166 = (0x14 * extract<7:0>(v13299))
  t1167 = (0x15 * extract<7:0>(v13299))
  t1168 = (0x16 * extract<7:0>(v13299))
  t1169 = (0x17 * extract<7:0>(v13299))
  t1170 = (0x18 * extract<7:0>(v13299))
  t1171 = (0x19 * extract<7:0>(v13299))
  t1172 = (0x1a * extract<7:0>(v13299))
  t1173 = (0x1b * extract<7:0>(v13299))
  t1174 = (0x1c * extract<7:0>(v13299))
  t1175 = (0x1d * extract<7:0>(v13299))
  t1176 = (0x1e * extract<7:0>(v13299))
  t1177 = (0x1f * extract<7:0>(v13299))
  t1178 = (0x20 * extract<7:0>(v13299))
  t1179 = (0x21 * extract<7:0>(v13299))
  t1180 = (0x22 * extract<7:0>(v13299))
  t1181 = (0x23 * extract<7:0>(v13299))
  t1182 = (0x24 * extract<7:0>(v13299))
  t1183 = (0x25 * extract<7:0>(v13299))
  t1184 = (0x26 * extract<7:0>(v13299))
  t1185 = (0x27 * extract<7:0>(v13299))
  t1186 = (0x28 * extract<7:0>(v13299))
  t1187 = (0x29 * extract<7:0>(v13299))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401a021b: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x14072f9c9: mov rbp, rsp
    rbp = v2770;

    // 0x14072f9d3: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v2315;

    // 0x14072f9db: mov rdi, qword ptr [r12 + 0x198]
    rdi = v2731;

    // 0x14072fa17: mov r8, qword ptr [r12 + 0xf0]
    r8 = v2406;

    // 0x14072fa3c: imul r10, rax
    r10 = v2870;

    // 0x14072fa6b: mov rax, rdi
    rax = v2794;

    // 0x14072fa93: imul rsi, r9
    rsi = v2972;

    // 0x14072faaa: mov r9, rdi
    r9 = v3001;

    // 0x14072fadb: add r10, rdi
    r10 = v3063;

    // 0x14072fae7: mov r10, r12
    r10 = v2673;

    // 0x14072faee: mov r9, r8
    r9 = v2849;

    // 0x14072faf1: mov r12, r8
    r12 = v2849;

    // 0x14072faf7: mov r13, r8
    r13 = v2849;

    // 0x14072fb08: mov rdx, r11
    rdx = v3132;

    // 0x14072fb16: mov rcx, rdi
    rcx = v3145;

    // 0x14072fb24: add rcx, rbx
    rcx = v3158;

    // 0x14072fb27: mov r14, rcx
    r14 = v3162;

    // 0x14072fb2a: add rcx, rdx
    rcx = v3138;

    // 0x14072fb47: mov r15, rcx
    r15 = v3172;

    // 0x14072fb4d: add r15, r15
    r15 = v3200;

    // 0x14072fb50: add rcx, rsi
    rcx = v3196;

    // 0x14072fb53: mov r8, rcx
    r8 = v3215;

    // 0x14072fb56: sub rcx, r15
    rcx = v3215;

    // 0x14072fb8b: mov r12, r9
    r12 = v3105;

    // 0x14072fba3: mov r12, rdx
    r12 = v3189;

    // 0x14072fbda: mov rsi, qword ptr [r10 + 0xc0]
    rsi = v2390;

    // 0x14072fc13: mov rcx, rsi
    rcx = v3435;

    // 0x14072fc30: mov r10, rax
    r10 = v2929;

    // 0x14072fc36: mov rax, qword ptr [rbp - 0x20]
    rax = v2836;

    // 0x14072fc3a: imul rdx, rax
    rdx = v3518;

    // 0x14072fc52: mov r12, qword ptr [rbp - 0x38]
    r12 = v3001;

    // 0x14072fc5a: add rdi, rcx
    rdi = v3569;

    // 0x14072fc6b: mov r8, r9
    r8 = v3105;

    // 0x14072fc6e: xor r8, rdx
    r8 = v3596;

    // 0x14072fc75: mov rcx, r8
    rcx = v3607;

    // 0x14072fc7c: mov rdi, r8
    rdi = v3607;

    // 0x14072fc90: mov rbx, r9
    rbx = v3105;

    // 0x14072fc93: xor rbx, r11
    rbx = v3636;

    // 0x14072fc9a: mov rcx, rbx
    rcx = v3647;

    // 0x14072fca1: mov rsi, rbx
    rsi = v3647;

    // 0x14072fcd3: mov r8, r9
    r8 = v3105;

    // 0x14072fcd6: xor r8, rdi
    r8 = v3715;

    // 0x14072fcdd: mov rcx, r8
    rcx = v3726;

    // 0x14072fce4: mov r11, r8
    r11 = v3726;

    // 0x14072fd0f: mov r11, r9
    r11 = v3105;

    // 0x14072fd12: xor r11, rdi
    r11 = v3782;

    // 0x14072fd19: mov rcx, r11
    rcx = v3793;

    // 0x14072fd20: mov rbx, r11
    rbx = v3793;

    // 0x14072fd54: mov r11, r9
    r11 = v3105;

    // 0x14072fd57: xor r11, r8
    r11 = v3865;

    // 0x14072fd5e: mov rcx, r11
    rcx = v3876;

    // 0x14072fd65: mov rbx, r11
    rbx = v3876;

    // 0x14072fd8c: mov rbx, rsi
    rbx = v3940;

    // 0x14072fd99: mov r8, r9
    r8 = v3105;

    // 0x14072fd9c: xor r8, rsi
    r8 = v3944;

    // 0x14072fda3: mov rcx, r8
    rcx = v3955;

    // 0x14072fdaa: mov r11, r8
    r11 = v3955;

    // 0x14072fdb6: mov r14, rbx
    r14 = v3984;

    // 0x14072fdce: mov r8, r9
    r8 = v3105;

    // 0x14072fdd1: mov r15, r9
    r15 = v3105;

    // 0x14072fdd4: xor r8, rdi
    r8 = v4015;

    // 0x14072fddb: mov rcx, r8
    rcx = v4028;

    // 0x14072fde2: mov rsi, r8
    rsi = v4028;

    // 0x14072fe0d: mov r11, r9
    r11 = v3105;

    // 0x14072fe10: xor r11, rdi
    r11 = v4084;

    // 0x14072fe17: mov rcx, r11
    rcx = v4095;

    // 0x14072fe1e: mov rbx, r11
    rbx = v4095;

    // 0x14072fe43: mov r9, r10
    r9 = v3535;

    // 0x14072fe4f: mov r13, r10
    r13 = v3535;

    // 0x14072fe63: sub rdi, rdx
    rdi = v4190;

    // 0x14072fe66: imul rdi, r10
    rdi = v4192;

    // 0x14072fe7a: mov r11, r15
    r11 = v4019;

    // 0x14072fe7d: xor r11, r8
    r11 = v4213;

    // 0x14072fe84: mov rcx, r11
    rcx = v4224;

    // 0x14072fe8b: mov r14, r11
    r14 = v4224;

    // 0x14072feb5: mov r9, r8
    r9 = v4295;

    // 0x14072fec5: mov r11, r15
    r11 = v4019;

    // 0x14072fec8: xor r11, r8
    r11 = v4301;

    // 0x14072fecf: mov rcx, r11
    rcx = v4312;

    // 0x14072fed6: mov rbx, r11
    rbx = v4312;

    // 0x14072fef1: add rdi, rdx
    rdi = v4200;

    // 0x14072ff08: add rax, rdi
    rax = v4377;

    // 0x14072ff0b: mov r10, rax
    r10 = v4407;

    // 0x14072ff0e: mov rax, qword ptr [rbp - 0x48]
    rax = v2673;

    // 0x14072ff12: mov rax, qword ptr [rax + 0x50]
    rax = v2054;

    // 0x14072ff20: mov rdi, rax
    rdi = v4419;

    // 0x14072ff23: xor rdi, rdx
    rdi = t1;

    // 0x14072ff26: imul rdi, rdx
    rdi = t2;

    // 0x14072ff2a: mov rcx, rdi
    rcx = v4432;

    // 0x14072ff2d: shr rcx, 0x3c
    rcx = t3;

    // 0x14072ff31: mov rsi, rdi
    rsi = v4432;

    // 0x14072ff34: shr rsi, 0x20
    rsi = t4;

    // 0x14072ff38: shr rsi, cl
    rsi = t5;

    // 0x14072ff3b: xor rsi, rdi
    rsi = t6;

    // 0x14072ff48: mov r11, rax
    r11 = v4419;

    // 0x14072ff4b: mov r9, rax
    r9 = v4419;

    // 0x14072ff4e: xor r11, r8
    r11 = t7;

    // 0x14072ff51: imul r11, r8
    r11 = t8;

    // 0x14072ff55: mov rcx, r11
    rcx = v4481;

    // 0x14072ff58: shr rcx, 0x3c
    rcx = t9;

    // 0x14072ff5c: mov rdi, r11
    rdi = v4481;

    // 0x14072ff5f: shr rdi, 0x20
    rdi = t10;

    // 0x14072ff63: shr rdi, cl
    rdi = t11;

    // 0x14072ff66: imul rsi, rdx
    rsi = t12;

    // 0x14072ff6a: xor rdi, r11
    rdi = t13;

    // 0x14072ff6d: imul rdi, r8
    rdi = t14;

    // 0x14072ff71: xor rdi, rsi
    rdi = t15;

    // 0x14072ff7e: mov r8, rax
    r8 = v4419;

    // 0x14072ff81: xor r8, rdx
    r8 = t16;

    // 0x14072ff84: imul r8, rdx
    r8 = t17;

    // 0x14072ff88: mov rcx, r8
    rcx = v4543;

    // 0x14072ff8b: shr rcx, 0x3c
    rcx = t18;

    // 0x14072ff8f: mov r11, r8
    r11 = v4543;

    // 0x14072ff92: shr r11, 0x20
    r11 = t19;

    // 0x14072ff96: shr r11, cl
    r11 = t20;

    // 0x14072ffa3: xor rcx, rdi
    rcx = t21;

    // 0x14072ffa6: xor r11, r8
    r11 = t22;

    // 0x14072ffa9: imul r11, rdx
    r11 = t23;

    // 0x14072ffad: xor r11, rsi
    r11 = t24;

    // 0x14072ffba: xor rdi, r11
    rdi = t25;

    // 0x14072ffbd: mov rax, r13
    rax = v4170;

    // 0x14072ffc6: mov r8, qword ptr [rbp - 0x10]
    r8 = v2931;

    // 0x14072ffe2: imul rdx, r11
    rdx = v4634;

    // 0x14072ffe6: mov r14, rdx
    r14 = v4655;

    // 0x14072ffe9: or rdi, rcx
    rdi = t26;

    // 0x14072ffec: sete dil
    rdi = t27;

    // 0x14072fff0: and dil, r8b
    rdi = t28;

    // 0x14072fffd: mov rbx, r9
    rbx = v4472;

    // 0x140730004: xor r9, r8
    r9 = t29;

    // 0x140730007: imul r9, r8
    r9 = t30;

    // 0x14073000b: mov rcx, r9
    rcx = v4699;

    // 0x14073000e: shr rcx, 0x3c
    rcx = t31;

    // 0x140730012: mov r11, r9
    r11 = v4699;

    // 0x140730015: shr r11, 0x20
    r11 = t32;

    // 0x140730019: shr r11, cl
    r11 = t33;

    // 0x14073001c: xor r11, r9
    r11 = t34;

    // 0x14073001f: imul r11, r8
    r11 = t35;

    // 0x140730023: xor r11, rsi
    r11 = t36;

    // 0x140730036: sete r8b
    r8 = t37;

    // 0x14073003a: mov r11, r8
    r11 = v4763;

    // 0x140730047: mov r9, rbx
    r9 = v4679;

    // 0x14073004a: xor r9, r8
    r9 = t38;

    // 0x14073004d: imul r9, r8
    r9 = t39;

    // 0x140730051: mov rcx, r9
    rcx = v4778;

    // 0x140730054: shr rcx, 0x3c
    rcx = t40;

    // 0x140730058: mov rbx, r9
    rbx = v4778;

    // 0x14073005b: shr rbx, 0x20
    rbx = t41;

    // 0x14073005f: shr rbx, cl
    rbx = t42;

    // 0x140730062: movzx ecx, dil
    rcx = t43;

    // 0x140730066: and r11d, ecx
    r11 = t44;

    // 0x140730069: mov rdx, r11
    rdx = v4812;

    // 0x140730073: xor rbx, r9
    rbx = t45;

    // 0x140730076: imul rbx, r8
    rbx = t46;

    // 0x14073007a: xor rbx, rsi
    rbx = t47;

    // 0x140730084: mov rsi, rbx
    rsi = v4843;

    // 0x140730087: sub rsi, r10
    rsi = t48;

    // 0x14073008e: sub rsi, r14
    rsi = t49;

    // 0x14073009f: mov r9, r15
    r9 = v4019;

    // 0x1407300a2: mov r8, r15
    r8 = v4019;

    // 0x1407300a5: xor r8, rdi
    r8 = v4901;

    // 0x1407300ac: mov rcx, r8
    rcx = v4914;

    // 0x1407300b3: mov r13, r8
    r13 = v4914;

    // 0x1407300c7: add r15, rsi
    r15 = t50;

    // 0x1407300db: mov rdi, r9
    rdi = v4903;

    // 0x1407300de: mov r11, r9
    r11 = v4903;

    // 0x1407300e1: xor rdi, rsi
    rdi = v4964;

    // 0x1407300e8: mov rcx, rdi
    rcx = v4977;

    // 0x1407300ef: mov r9, rdi
    r9 = v4977;

    // 0x14073011a: mov rdi, r11
    rdi = v4968;

    // 0x14073011d: xor rdi, rsi
    rdi = v5033;

    // 0x140730124: mov rcx, rdi
    rcx = v5044;

    // 0x14073012b: mov r9, rdi
    r9 = v5044;

    // 0x14073014c: imul r15, rdx
    r15 = t51;

    // 0x140730153: mov rax, r12
    rax = v3571;

    // 0x140730159: lea rsi, [r14 + r15]
    rsi = t52;

    // 0x14073015d: add rsi, r10
    rsi = t53;

    // 0x14073016a: sub rdi, rsi
    rdi = t54;

    // 0x14073018d: mov r14, r11
    r14 = v4968;

    // 0x140730190: mov rdx, r11
    rdx = v4968;

    // 0x14073019a: xor r14, r9
    r14 = v5161;

    // 0x1407301a1: mov rcx, r14
    rcx = v5185;

    // 0x1407301a8: mov r12, r14
    r12 = v5185;

    // 0x1407301b2: mov rcx, qword ptr [rbp - 0x48]
    rcx = v2673;

    // 0x1407301b6: mov r10, qword ptr [rcx]
    r10 = v2710;

    // 0x1407301c0: mov r11, qword ptr [rcx + 8]
    r11 = v2048;

    // 0x1407301d3: mov r11, qword ptr [rcx + 0xf8]
    r11 = v2053;

    // 0x1407301e1: mov r11, qword ptr [rcx + 0x150]
    r11 = v2403;

    // 0x1407301ef: mov r11, qword ptr [rcx + 0x170]
    r11 = v2049;

    // 0x140730207: mov rbx, qword ptr [rbp - 0x18]
    rbx = v3071;

    // 0x14073020b: mov r11, qword ptr [rbp - 0x40]
    r11 = v3577;

    // 0x140730242: xor rdx, r8
    rdx = v5364;

    // 0x140730249: mov rcx, rdx
    rcx = v5373;

    // 0x140730250: mov r14, rdx
    r14 = v5373;

    // 0x14073026c: sub r14, r15
    r14 = t55;

    // 0x14073026f: sub r14, rdi
    r14 = v5436;

    // 0x14073027c: add rax, r14
    rax = t56;

    // 0x14073027f: add rsi, r10
    rsi = t57;

    // 0x140730282: add rsi, rdi
    rsi = v5462;

    // 0x14073028f: add rcx, rsi
    rcx = t58;

    // 0x140730296: add rcx, rax
    rcx = v5480;

    // 0x1407302b6: add rcx, rax
    rcx = v5517;

    // 0x1407302b9: mov r9, qword ptr [rbp - 0x68]
    r9 = v4172;

    // 0x1407302bd: imul rcx, r9
    rcx = v5519;

    // 0x1407302de: sub rax, rcx
    rax = v5544;

    // 0x1407302ee: mov r12, qword ptr [rbp - 0x58]
    r12 = v4642;

    // 0x1407302f2: imul rcx, r12
    rcx = v5587;

    // 0x14073030a: mov r11, qword ptr [rbp - 0x90]
    r11 = v4812;

    // 0x140730311: imul rcx, r11
    rcx = t59;

    // 0x140730319: sub rax, rcx
    rax = t60;

    // 0x140730326: add rdx, rax
    rdx = t61;

    // 0x140730329: mov rcx, qword ptr [rbp - 0x88]
    rcx = v5135;

    // 0x140730338: sub rax, rdx
    rax = v5647;

    // 0x140730345: add rdx, rax
    rdx = t62;

    // 0x140730350: mov r10, rbx
    r10 = v5357;

    // 0x140730353: or r10, rcx
    r10 = v5665;

    // 0x14073037a: or rdx, qword ptr [rbp - 0xe0]
    rdx = v2899;

    // 0x14073038b: add r15, qword ptr [rbp - 0xc8]
    r15 = t63;

    // 0x140730396: mov rdi, qword ptr [rbp - 0x10]
    rdi = v5242;

    // 0x14073039a: mov rax, rdi
    rax = v5778;

    // 0x14073039d: mov r8, qword ptr [rbp - 0x60]
    r8 = v4472;

    // 0x1407303a1: sub rax, r8
    rax = t64;

    // 0x1407303a4: imul rax, r9
    rax = v5784;

    // 0x1407303a8: add rax, r8
    rax = t65;

    // 0x1407303ab: mov r8, qword ptr [rbp - 0x98]
    r8 = v5229;

    // 0x1407303b2: sub r8, rax
    r8 = t66;

    // 0x1407303b5: mov rbx, r11
    rbx = v5630;

    // 0x1407303b8: or rdx, r11
    rdx = v5630;

    // 0x1407303c3: mov r11, r14
    r11 = v5825;

    // 0x1407303c6: or r11, r12
    r11 = v5595;

    // 0x1407303c9: or r11, rbx
    r11 = t67;

    // 0x1407303cc: mov r13, r10
    r13 = v5717;

    // 0x1407303cf: or r13, rbx
    r13 = v5814;

    // 0x1407303d2: imul r15, rbx
    r15 = t68;

    // 0x1407303d6: or rbx, r12
    rbx = t69;

    // 0x1407303d9: mov r9, qword ptr [rbp - 0x20]
    r9 = v4341;

    // 0x1407303dd: or rbx, r9
    rbx = v5861;

    // 0x1407303e0: mov rsi, r8
    rsi = v5806;

    // 0x1407303e3: imul rsi, rbx
    rsi = t70;

    // 0x1407303e7: mov r8, qword ptr [rbp - 0xa0]
    r8 = v5268;

    // 0x1407303ee: xor rcx, r8
    rcx = t71;

    // 0x1407303f1: sub rcx, rax
    rcx = t72;

    // 0x1407303f4: add rax, rsi
    rax = t73;

    // 0x1407303f7: sub rcx, rsi
    rcx = t74;

    // 0x1407303fe: add rcx, rax
    rcx = v5900;

    // 0x140730401: mov r12, qword ptr [rbp - 0x48]
    r12 = v2673;

    // 0x140730405: mov rax, qword ptr [rbp - 0x18]
    rax = v5492;

    // 0x140730412: or rdx, r10
    rdx = v5816;

    // 0x14073041f: imul rax, rdx
    rax = t75;

    // 0x14073042d: add rcx, rax
    rcx = t76;

    // 0x140730430: imul rcx, rdi
    rcx = t77;

    // 0x140730454: xor rsi, r8
    rsi = t78;

    // 0x140730457: mov rax, qword ptr [rbp - 0x60]
    rax = v4472;

    // 0x14073045b: sub rax, rsi
    rax = t79;

    // 0x14073045e: or r11, r10
    r11 = v5841;

    // 0x140730461: or r11, r9
    r11 = v6028;

    // 0x140730464: imul rax, r11
    rax = t80;

    // 0x140730468: add rax, rsi
    rax = t81;

    // 0x140730470: or r9, qword ptr [rbp - 0x68]
    r9 = v4172;

    // 0x14073047e: mov r8, qword ptr [rbp - 0xb0]
    r8 = v4968;

    // 0x140730489: mov rax, r8
    rax = v6074;

    // 0x14073048c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v3471;

    // 0x140730496: imul r9, rax
    r9 = v6084;

    // 0x1407304ab: add rdi, rdx
    rdi = v6112;

    // 0x1407304ae: sub rax, rdx
    rax = v6124;

    // 0x1407304b5: add rax, rdi
    rax = v6132;

    // 0x1407304c3: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5255;

    // 0x1407304ca: sub rcx, rax
    rcx = v6173;

    // 0x1407304cd: imul rcx, r11
    rcx = t82;

    // 0x1407304d1: add rcx, rax
    rcx = v6183;

    // 0x1407304dc: or rbx, r14
    rbx = v5870;

    // 0x1407304df: mov rax, qword ptr [rbp - 0xc0]
    rax = v5281;

    // 0x1407304e6: sub rax, rsi
    rax = t83;

    // 0x1407304e9: imul rbx, rax
    rbx = t84;

    // 0x1407304ed: mov rcx, qword ptr [rbp - 0x10]
    rcx = v5242;

    // 0x1407304f1: sub rcx, rsi
    rcx = t85;

    // 0x1407304f4: sub rcx, rbx
    rcx = t86;

    // 0x1407304fb: add rcx, rbx
    rcx = v6223;

    // 0x1407304fe: add rcx, rsi
    rcx = t87;

    // 0x14073051a: add rax, r15
    rax = t88;

    // 0x140730534: add rax, qword ptr [rbp - 0xd8]
    rax = v3435;

    // 0x14073053f: add rax, qword ptr [rbp - 0x38]
    rax = v6319;

    // 0x140730547: add rax, qword ptr [rbp - 0x28]
    rax = t89;

    // 0x14073054b: add rax, qword ptr [rbp - 0x80]
    rax = v6343;

    // 0x14073054f: add rax, qword ptr [rbp - 0x78]
    rax = v6351;

    // 0x14073055d: add rcx, rax
    rcx = t90;

    // 0x140730560: add rcx, qword ptr [rbp - 0x18]
    rcx = t91;

    // 0x14073056b: pop rbp
    rbp = v2057;

    // 0x1415eb924: mov rbp, rsp
    rbp = v6398;

    // 0x1415eb92e: mov r14, qword ptr [r12 + 0x198]
    r14 = v6286;

    // 0x1415eb940: xor r11, r14
    r11 = t92;

    // 0x1415eb952: setb sil
    rsi = t93;

    // 0x1415eb96c: seta dl
    rdx = t94;

    // 0x1415eb96f: mov r13, qword ptr [r12 + 0xa8]
    r13 = v2315;

    // 0x1415eb97e: mov rax, rcx
    rax = v6482;

    // 0x1415eb981: mov r8, rcx
    r8 = v6482;

    // 0x1415eb987: mov rsi, rax
    rsi = v6488;

    // 0x1415eb98a: sub rsi, r11
    rsi = t95;

    // 0x1415eb997: add rcx, rsi
    rcx = t96;

    // 0x1415eb99a: mov rsi, rcx
    rsi = v6508;

    // 0x1415eb99d: imul rsi, rdx
    rsi = t97;

    // 0x1415eb9a1: mov r15, rdx
    r15 = v6478;

    // 0x1415eb9c4: seta dl
    rdx = t98;

    // 0x1415eb9d1: xor rdi, r14
    rdi = t99;

    // 0x1415eb9d4: sub rdi, r11
    rdi = t100;

    // 0x1415eb9d7: sub rdi, rsi
    rdi = t101;

    // 0x1415eb9e4: add r9, rdi
    r9 = t102;

    // 0x1415eb9e7: imul r9, rdx
    r9 = t103;

    // 0x1415eb9eb: mov rbx, rdx
    rbx = v6555;

    // 0x1415eb9fd: seta dl
    rdx = t104;

    // 0x1415eba00: sub rcx, rsi
    rcx = t105;

    // 0x1415eba03: add r11, r13
    r11 = t106;

    // 0x1415eba06: add r11, rsi
    r11 = t107;

    // 0x1415eba09: sub rcx, r9
    rcx = t108;

    // 0x1415eba0c: imul rcx, rdx
    rcx = t109;

    // 0x1415eba10: add r11, r9
    r11 = t110;

    // 0x1415eba13: add r11, rcx
    r11 = t111;

    // 0x1415eba20: xor rcx, r14
    rcx = t112;

    // 0x1415eba2d: add rsi, rcx
    rsi = t113;

    // 0x1415eba3e: xor rcx, r14
    rcx = t114;

    // 0x1415eba41: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1415eba49: mov r9, r12
    r9 = v5928;

    // 0x1415eba53: mov rsi, rdi
    rsi = v6708;

    // 0x1415eba59: add rsi, rcx
    rsi = t115;

    // 0x1415eba66: add rcx, rsi
    rcx = t116;

    // 0x1415eba77: xor r10, r14
    r10 = t117;

    // 0x1415eba7a: sub rax, r10
    rax = t118;

    // 0x1415eba87: add rcx, rax
    rcx = t119;

    // 0x1415eba94: xor rax, r14
    rax = t120;

    // 0x1415eba97: mov rsi, rdi
    rsi = v6708;

    // 0x1415eba9a: mov r8, rdi
    r8 = v6708;

    // 0x1415ebaa7: add rsi, rax
    rsi = t121;

    // 0x1415ebaaa: imul rcx, r15
    rcx = t122;

    // 0x1415ebaae: sub rsi, r10
    rsi = t123;

    // 0x1415ebab1: sub rsi, rcx
    rsi = t124;

    // 0x1415ebabe: add rax, rsi
    rax = t125;

    // 0x1415ebac1: add r10, r13
    r10 = t126;

    // 0x1415ebac4: add r10, rcx
    r10 = t127;

    // 0x1415ebac7: imul rax, rdx
    rax = t128;

    // 0x1415ebacb: add r10, rax
    r10 = t129;

    // 0x1415ebadf: xor rax, r14
    rax = t130;

    // 0x1415ebaec: xor rcx, r14
    rcx = t131;

    // 0x1415ebaef: sub rcx, rax
    rcx = t132;

    // 0x1415ebafc: add rdi, rcx
    rdi = t133;

    // 0x1415ebb03: imul rdi, r15
    rdi = t134;

    // 0x1415ebb07: add rdi, rax
    rdi = t135;

    // 0x1415ebb14: xor rax, r14
    rax = t136;

    // 0x1415ebb17: sub rax, rdi
    rax = t137;

    // 0x1415ebb24: add rcx, rax
    rcx = t138;

    // 0x1415ebb27: mov r12, rbx
    r12 = v6596;

    // 0x1415ebb2a: imul rcx, rbx
    rcx = t139;

    // 0x1415ebb38: xor rax, r14
    rax = t140;

    // 0x1415ebb3b: sub rax, rdi
    rax = t141;

    // 0x1415ebb3e: sub rax, rcx
    rax = t142;

    // 0x1415ebb4b: add rsi, rax
    rsi = t143;

    // 0x1415ebb4e: add rdi, r13
    rdi = t144;

    // 0x1415ebb51: add rdi, rcx
    rdi = t145;

    // 0x1415ebb54: imul rsi, rdx
    rsi = t146;

    // 0x1415ebb58: add rdi, rsi
    rdi = t147;

    // 0x1415ebb6c: xor rcx, r14
    rcx = t148;

    // 0x1415ebb79: xor rsi, r14
    rsi = t149;

    // 0x1415ebb7c: sub rsi, rcx
    rsi = t150;

    // 0x1415ebb89: add rax, rsi
    rax = t151;

    // 0x1415ebb8c: imul rax, r15
    rax = t152;

    // 0x1415ebb90: add rax, rcx
    rax = t153;

    // 0x1415ebb9d: xor rcx, r14
    rcx = t154;

    // 0x1415ebba0: sub rcx, rax
    rcx = t155;

    // 0x1415ebbad: add rsi, rcx
    rsi = t156;

    // 0x1415ebbb0: imul rsi, rbx
    rsi = t157;

    // 0x1415ebbc2: xor rcx, r14
    rcx = t158;

    // 0x1415ebbc5: sub rcx, rax
    rcx = t159;

    // 0x1415ebbc8: sub rcx, rsi
    rcx = t160;

    // 0x1415ebbd5: add rdi, rcx
    rdi = t161;

    // 0x1415ebbd8: add rax, r8
    rax = t162;

    // 0x1415ebbdb: add rax, rsi
    rax = t163;

    // 0x1415ebbe8: add rcx, rax
    rcx = t164;

    // 0x1415ebbeb: mov r8, rcx
    r8 = v7207;

    // 0x1415ebbee: imul rdi, rdx
    rdi = t165;

    // 0x1415ebbf6: mov rcx, qword ptr [r9 + 0xf0]
    rcx = v6152;

    // 0x1415ebc07: mov r10, rcx
    r10 = v7232;

    // 0x1415ebc0a: mov rbx, rcx
    rbx = v7232;

    // 0x1415ebc0d: xor r10, rax
    r10 = v7234;

    // 0x1415ebc14: mov rcx, r10
    rcx = v7247;

    // 0x1415ebc1b: mov rsi, r10
    rsi = v7247;

    // 0x1415ebc25: add r8, rdi
    r8 = t166;

    // 0x1415ebc40: mov rdi, rbx
    rdi = v7238;

    // 0x1415ebc43: mov r8, rbx
    r8 = v7238;

    // 0x1415ebc46: xor rdi, rax
    rdi = v7306;

    // 0x1415ebc4d: mov rcx, rdi
    rcx = v7319;

    // 0x1415ebc54: mov r10, rdi
    r10 = v7319;

    // 0x1415ebc5b: shr r10, cl
    r10 = v7334;

    // 0x1415ebc83: xor rbx, r10
    rbx = v7387;

    // 0x1415ebc8a: mov rcx, rbx
    rcx = v7396;

    // 0x1415ebc91: mov rdi, rbx
    rdi = v7396;

    // 0x1415ebcaf: mov rbx, r8
    rbx = v7310;

    // 0x1415ebcb9: xor rbx, r10
    rbx = v7443;

    // 0x1415ebcc0: mov rcx, rbx
    rcx = v7465;

    // 0x1415ebcc7: mov r15, rbx
    r15 = v7465;

    // 0x1415ebcff: xor rdi, r14
    rdi = t167;

    // 0x1415ebd1a: add rax, rdi
    rax = t168;

    // 0x1415ebd21: mov r9, qword ptr [rbp - 0x58]
    r9 = v6680;

    // 0x1415ebd25: and r9, rax
    r9 = t169;

    // 0x1415ebd36: xor rax, r14
    rax = t170;

    // 0x1415ebd4d: add r15, rax
    r15 = t171;

    // 0x1415ebd54: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v5928;

    // 0x1415ebd5b: mov rax, qword ptr [rdi + 0x50]
    rax = v6046;

    // 0x1415ebd66: and r15, rax
    r15 = t172;

    // 0x1415ebd69: sub r15, r9
    r15 = t173;

    // 0x1415ebd6c: imul r15, r12
    r15 = t174;

    // 0x1415ebd70: add r15, r9
    r15 = t175;

    // 0x1415ebd73: mov rax, qword ptr [rbp - 0x18]
    rax = v6743;

    // 0x1415ebd77: imul rax, rdx
    rax = t176;

    // 0x1415ebd91: mov r9, rdi
    r9 = v7659;

    // 0x1415ebd94: mov r12, r8
    r12 = v7310;

    // 0x1415ebd97: xor r12, r10
    r12 = v7734;

    // 0x1415ebd9e: mov rcx, r12
    rcx = v7747;

    // 0x1415ebda5: mov r13, r12
    r13 = v7747;

    // 0x1415ebdd0: mov rdi, rax
    rdi = v7808;

    // 0x1415ebdd7: mov rdx, qword ptr [r9 + 0x158]
    rdx = v2059;

    // 0x1415ebde8: mov r10, rdx
    r10 = v7828;

    // 0x1415ebdeb: xor r10, rsi
    r10 = t177;

    // 0x1415ebdee: imul r10, rsi
    r10 = t178;

    // 0x1415ebdf2: mov rcx, r10
    rcx = v7841;

    // 0x1415ebdf5: shr rcx, 0x3c
    rcx = t179;

    // 0x1415ebdf9: mov rbx, r10
    rbx = v7841;

    // 0x1415ebdfc: shr rbx, 0x20
    rbx = t180;

    // 0x1415ebe00: shr rbx, cl
    rbx = t181;

    // 0x1415ebe0d: mov rax, rdx
    rax = v7828;

    // 0x1415ebe10: xor rax, r12
    rax = t182;

    // 0x1415ebe13: imul rax, r12
    rax = t183;

    // 0x1415ebe17: mov rcx, rax
    rcx = v7881;

    // 0x1415ebe1a: shr rcx, 0x3c
    rcx = t184;

    // 0x1415ebe1e: mov r13, rax
    r13 = v7881;

    // 0x1415ebe21: shr r13, 0x20
    r13 = t185;

    // 0x1415ebe25: shr r13, cl
    r13 = t186;

    // 0x1415ebe28: xor rbx, r10
    rbx = t187;

    // 0x1415ebe2b: imul rbx, rsi
    rbx = t188;

    // 0x1415ebe2f: xor r13, rax
    r13 = t189;

    // 0x1415ebe32: imul r13, r12
    r13 = t190;

    // 0x1415ebe36: xor r13, rbx
    r13 = t191;

    // 0x1415ebe43: xor rsi, r13
    rsi = t192;

    // 0x1415ebe50: mov r10, rdx
    r10 = v7828;

    // 0x1415ebe53: xor r10, rax
    r10 = t193;

    // 0x1415ebe56: imul r10, rax
    r10 = t194;

    // 0x1415ebe5a: mov rcx, r10
    rcx = v7959;

    // 0x1415ebe5d: shr rcx, 0x3c
    rcx = t195;

    // 0x1415ebe61: mov r12, r10
    r12 = v7959;

    // 0x1415ebe64: shr r12, 0x20
    r12 = t196;

    // 0x1415ebe68: shr r12, cl
    r12 = t197;

    // 0x1415ebe6b: xor r12, r10
    r12 = t198;

    // 0x1415ebe6e: imul r12, rax
    r12 = t199;

    // 0x1415ebe72: xor r12, rbx
    r12 = t200;

    // 0x1415ebe7f: xor rax, r12
    rax = t201;

    // 0x1415ebe82: mov r8, qword ptr [rbp - 0x10]
    r8 = v7368;

    // 0x1415ebe8e: mov ecx, r14d
    rcx = t202;

    // 0x1415ebe91: mov rdi, qword ptr [rbp - 0x48]
    rdi = v6522;

    // 0x1415ebe95: and ecx, edi
    rcx = t203;

    // 0x1415ebea5: sub r13, r8
    r13 = v8056;

    // 0x1415ebea8: imul r13, rcx
    r13 = t204;

    // 0x1415ebeac: or rax, rsi
    rax = t205;

    // 0x1415ebeaf: sete r8b
    r8 = t206;

    // 0x1415ebebd: mov r10, rdx
    r10 = v7828;

    // 0x1415ebec7: xor r10, rax
    r10 = t207;

    // 0x1415ebeca: imul r10, rax
    r10 = t208;

    // 0x1415ebece: mov rcx, r10
    rcx = v8101;

    // 0x1415ebed1: shr rcx, 0x3c
    rcx = t209;

    // 0x1415ebed5: mov r12, r10
    r12 = v8101;

    // 0x1415ebed8: shr r12, 0x20
    r12 = t210;

    // 0x1415ebedc: shr r12, cl
    r12 = t211;

    // 0x1415ebedf: mov rcx, qword ptr [r9]
    rcx = v5930;

    // 0x1415ebee9: mov rcx, qword ptr [r9 + 8]
    rcx = v5920;

    // 0x1415ebef4: mov rcx, qword ptr [r9 + 0x30]
    rcx = v2050;

    // 0x1415ebefc: mov rcx, qword ptr [r9 + 0x48]
    rcx = v5977;

    // 0x1415ebf04: mov rcx, qword ptr [r9 + 0x88]
    rcx = v2058;

    // 0x1415ebf12: mov rcx, qword ptr [r9 + 0xe8]
    rcx = v2051;

    // 0x1415ebf1d: mov rcx, qword ptr [r9 + 0x100]
    rcx = v2055;

    // 0x1415ebf28: mov rcx, qword ptr [r9 + 0x120]
    rcx = v2057;

    // 0x1415ebf36: mov rcx, qword ptr [r9 + 0x150]
    rcx = v2403;

    // 0x1415ebf44: mov rcx, qword ptr [r9 + 0x170]
    rcx = v6257;

    // 0x1415ebf60: xor r12, r10
    r12 = t212;

    // 0x1415ebf63: imul r12, rax
    r12 = t213;

    // 0x1415ebf67: and dil, r8b
    rdi = t214;

    // 0x1415ebf6a: xor r12, rbx
    r12 = t215;

    // 0x1415ebf81: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7703;

    // 0x1415ebf8e: sete cl
    rcx = t216;

    // 0x1415ebf91: movzx eax, dil
    rax = t217;

    // 0x1415ebf95: and ecx, eax
    rcx = t218;

    // 0x1415ebf97: mov rdi, rcx
    rdi = v8323;

    // 0x1415ebfa8: xor rdx, rax
    rdx = t219;

    // 0x1415ebfab: imul rdx, rax
    rdx = t220;

    // 0x1415ebfaf: mov rcx, rdx
    rcx = v8352;

    // 0x1415ebfb2: shr rcx, 0x3c
    rcx = t221;

    // 0x1415ebfb6: mov rsi, rdx
    rsi = v8352;

    // 0x1415ebfb9: shr rsi, 0x20
    rsi = t222;

    // 0x1415ebfbd: shr rsi, cl
    rsi = t223;

    // 0x1415ebfc0: xor rsi, rdx
    rsi = t224;

    // 0x1415ebfc3: imul rsi, rax
    rsi = t225;

    // 0x1415ebfc7: xor rsi, rbx
    rsi = t226;

    // 0x1415ebfd1: add r13, qword ptr [rbp - 0x10]
    r13 = v8066;

    // 0x1415ebfd5: mov rcx, rsi
    rcx = v8392;

    // 0x1415ebfd8: sub rcx, r13
    rcx = t227;

    // 0x1415ebfe5: add rax, rcx
    rax = t228;

    // 0x1415ebff2: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7310;

    // 0x1415ebff9: mov r8, r9
    r8 = v8440;

    // 0x1415ebffc: xor r8, rsi
    r8 = v8438;

    // 0x1415ec003: mov rcx, r8
    rcx = v8451;

    // 0x1415ec00a: mov rdx, r8
    rdx = v8451;

    // 0x1415ec014: imul rax, rdi
    rax = t229;

    // 0x1415ec018: add rax, r13
    rax = t230;

    // 0x1415ec02c: mov r8, r9
    r8 = v8440;

    // 0x1415ec02f: mov r15, r9
    r15 = v8440;

    // 0x1415ec032: xor r8, rsi
    r8 = v8503;

    // 0x1415ec039: mov rcx, r8
    rcx = v8516;

    // 0x1415ec040: mov r9, r8
    r9 = v8516;

    // 0x1415ec05e: mov r8, r15
    r8 = v8507;

    // 0x1415ec061: xor r8, rsi
    r8 = v8563;

    // 0x1415ec068: mov rcx, r8
    rcx = v8574;

    // 0x1415ec06f: mov r10, r8
    r10 = v8574;

    // 0x1415ec086: mov r11, rcx
    r11 = v8605;

    // 0x1415ec0ae: mov ecx, r14d
    rcx = t231;

    // 0x1415ec0b1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v6596;

    // 0x1415ec0b5: and cl, dil
    rcx = t232;

    // 0x1415ec0c2: sub rdx, rax
    rdx = t233;

    // 0x1415ec0c5: movzx ecx, cl
    rcx = t234;

    // 0x1415ec0cc: imul rdx, rcx
    rdx = t235;

    // 0x1415ec0d0: mov rcx, r11
    rcx = v8612;

    // 0x1415ec0d6: sete bl
    rbx = t236;

    // 0x1415ec0d9: and bl, dil
    rbx = t236;

    // 0x1415ec0e6: mov r8, r15
    r8 = v8507;

    // 0x1415ec0e9: xor r8, rsi
    r8 = v8722;

    // 0x1415ec0f0: mov rcx, r8
    rcx = v8733;

    // 0x1415ec0f7: mov r10, r8
    r10 = v8733;

    // 0x1415ec124: mov r11, rcx
    r11 = v8807;

    // 0x1415ec131: mov r8, r15
    r8 = v8507;

    // 0x1415ec134: xor r8, rsi
    r8 = v8811;

    // 0x1415ec13b: mov rcx, r8
    rcx = v8822;

    // 0x1415ec142: mov r10, r8
    r10 = v8822;

    // 0x1415ec152: mov r15, r11
    r15 = v8853;

    // 0x1415ec16a: mov rsi, r10
    rsi = v8884;

    // 0x1415ec16d: sub rsi, rax
    rsi = t237;

    // 0x1415ec170: sub rsi, rdx
    rsi = t238;

    // 0x1415ec17d: mov r9, r12
    r9 = v8312;

    // 0x1415ec180: xor r9, r8
    r9 = v8920;

    // 0x1415ec187: mov rcx, r9
    rcx = v8931;

    // 0x1415ec18e: mov r10, r9
    r10 = v8931;

    // 0x1415ec1a2: add r11, rsi
    r11 = t239;

    // 0x1415ec1b6: mov r8, r12
    r8 = v8312;

    // 0x1415ec1b9: xor r8, rsi
    r8 = v8981;

    // 0x1415ec1c0: mov rcx, r8
    rcx = v8992;

    // 0x1415ec1c7: mov r9, r8
    r9 = v8992;

    // 0x1415ec1f2: mov r8, r12
    r8 = v8312;

    // 0x1415ec1f5: xor r8, rsi
    r8 = v9048;

    // 0x1415ec1fc: mov rcx, r8
    rcx = v9059;

    // 0x1415ec203: mov r10, r8
    r10 = v9059;

    // 0x1415ec228: mov r13, r14
    r13 = v6420;

    // 0x1415ec22b: mov esi, r13d
    rsi = t240;

    // 0x1415ec22e: xor sil, 1
    rsi = t241;

    // 0x1415ec236: mov r8d, r13d
    r8 = t242;

    // 0x1415ec239: mov r14, qword ptr [rbp - 0x30]
    r14 = v6615;

    // 0x1415ec23d: and r8b, r14b
    r8 = t243;

    // 0x1415ec240: lea rsi, [rdx + r11]
    rsi = v8700;

    // 0x1415ec244: add rsi, rax
    rsi = t244;

    // 0x1415ec251: sub r10, rsi
    r10 = t245;

    // 0x1415ec254: movzx r8d, r8b
    r8 = t246;

    // 0x1415ec25c: imul r10, r8
    r10 = t247;

    // 0x1415ec273: mov r14, r12
    r14 = v8312;

    // 0x1415ec276: xor r14, r8
    r14 = v9202;

    // 0x1415ec27d: mov rcx, r14
    rcx = v9213;

    // 0x1415ec284: mov r15, r14
    r15 = v9213;

    // 0x1415ec2bf: mov rbx, r12
    rbx = v8312;

    // 0x1415ec2c9: xor rbx, r8
    rbx = v9283;

    // 0x1415ec2d0: mov rcx, rbx
    rcx = v9305;

    // 0x1415ec2d7: mov r14, rbx
    r14 = v9305;

    // 0x1415ec2f2: mov rcx, r14
    rcx = v9345;

    // 0x1415ec2f5: sub rcx, rax
    rcx = t248;

    // 0x1415ec2f8: sub rcx, rdx
    rcx = t249;

    // 0x1415ec2fb: sub rcx, r11
    rcx = v9373;

    // 0x1415ec2fe: sub rcx, r10
    rcx = t250;

    // 0x1415ec30b: add rax, rcx
    rax = t251;

    // 0x1415ec30e: add rsi, qword ptr [rbp - 0xe0]
    rsi = t252;

    // 0x1415ec315: add rsi, r10
    rsi = t253;

    // 0x1415ec322: add rcx, rsi
    rcx = t254;

    // 0x1415ec330: add rcx, rax
    rcx = v9425;

    // 0x1415ec33a: mov ecx, r13d
    rcx = t255;

    // 0x1415ec33d: xor cl, 0xd0
    rcx = t256;

    // 0x1415ec340: add cl, 0x68
    rcx = t257;

    // 0x1415ec343: mov rax, qword ptr [rbp - 0x70]
    rax = v7571;

    // 0x1415ec347: shr rax, cl
    rax = t258;

    // 0x1415ec34a: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8143;

    // 0x1415ec351: sub r10, rax
    r10 = t259;

    // 0x1415ec354: mov rcx, r10
    rcx = v9496;

    // 0x1415ec35c: add rax, rcx
    rax = v9487;

    // 0x1415ec369: xor rsi, r13
    rsi = t260;

    // 0x1415ec373: mov rdx, qword ptr [rbp - 0x68]
    rdx = v6480;

    // 0x1415ec377: add rdx, rsi
    rdx = t261;

    // 0x1415ec37e: sub rdx, rax
    rdx = t262;

    // 0x1415ec38b: add rdx, rsi
    rdx = t263;

    // 0x1415ec38e: imul rdx, qword ptr [rbp - 0x80]
    rdx = t264;

    // 0x1415ec393: add rcx, rdx
    rcx = v9577;

    // 0x1415ec396: sub r10, rcx
    r10 = t265;

    // 0x1415ec399: mov r8, r10
    r8 = v9589;

    // 0x1415ec39c: imul r8, qword ptr [rbp - 0x18]
    r8 = t266;

    // 0x1415ec3a1: mov ecx, r13d
    rcx = t267;

    // 0x1415ec3ab: xor cl, 0xa5
    rcx = t268;

    // 0x1415ec3ae: add cl, 0x19
    rcx = t269;

    // 0x1415ec3b1: mov rdi, qword ptr [rbp - 0x20]
    rdi = v7640;

    // 0x1415ec3b5: shr rdi, cl
    rdi = t270;

    // 0x1415ec3b8: sub rdi, rax
    rdi = t271;

    // 0x1415ec3bb: sub rdi, rdx
    rdi = t272;

    // 0x1415ec3be: sub rdi, r8
    rdi = t273;

    // 0x1415ec3c1: imul rdi, qword ptr [rbp - 0x48]
    rdi = t274;

    // 0x1415ec3c6: lea rsi, [rax + rdx]
    rsi = t275;

    // 0x1415ec3ca: lea rcx, [r8 + rdi]
    rcx = t276;

    // 0x1415ec3ce: add rsi, rcx
    rsi = t277;

    // 0x1415ec3d1: sub r10, rcx
    r10 = t278;

    // 0x1415ec3d4: mov ecx, r13d
    rcx = t279;

    // 0x1415ec3d7: xor cl, 0xce
    rcx = t280;

    // 0x1415ec3da: add cl, 0xfd
    rcx = t281;

    // 0x1415ec3e0: sub r12, rax
    r12 = t282;

    // 0x1415ec3e3: sub r12, rdx
    r12 = t283;

    // 0x1415ec3e6: sub r12, r8
    r12 = t284;

    // 0x1415ec3e9: sub r12, rdi
    r12 = t285;

    // 0x1415ec3ec: mov rax, r10
    rax = v9681;

    // 0x1415ec3f4: add rsi, rax
    rsi = v9673;

    // 0x1415ec3f7: sub r12, rax
    r12 = v9738;

    // 0x1415ec3fa: sub r10, rax
    r10 = v9681;

    // 0x1415ec3fd: imul r12, qword ptr [rbp - 0x10]
    r12 = t286;

    // 0x1415ec402: add rsi, r12
    rsi = t287;

    // 0x1415ec405: mov rax, r10
    rax = v9768;

    // 0x1415ec408: sub rax, r12
    rax = t288;

    // 0x1415ec40f: add rax, rsi
    rax = v9780;

    // 0x1415ec41e: mov r9, qword ptr [rbp - 0xa0]
    r9 = v7310;

    // 0x1415ec425: mov r14, r9
    r14 = v9823;

    // 0x1415ec432: mov rdx, rsi
    rdx = v9834;

    // 0x1415ec439: mov rdi, r9
    rdi = v9823;

    // 0x1415ec44a: mov r12, rdi
    r12 = v9856;

    // 0x1415ec454: mov rcx, rax
    rcx = v9863;

    // 0x1415ec462: add rcx, r10
    rcx = v9889;

    // 0x1415ec465: mov rdi, rcx
    rdi = v9893;

    // 0x1415ec468: add rcx, rdx
    rcx = v9840;

    // 0x1415ec4e5: mov rdx, rcx
    rdx = v9965;

    // 0x1415ec5a0: xor rax, qword ptr [rbp - 0xa8]
    rax = t289;

    // 0x1415ec5b1: add r13, rax
    r13 = t290;

    // 0x1415ec5b4: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8156;

    // 0x1415ec5b8: sub rcx, rdx
    rcx = t291;

    // 0x1415ec5bb: mov rax, rcx
    rax = v10436;

    // 0x1415ec5c3: add rdx, rax
    rdx = v10408;

    // 0x1415ec5cd: xor r13, qword ptr [rbp - 0xc8]
    r13 = t292;

    // 0x1415ec5d4: sub r13, rdx
    r13 = t293;

    // 0x1415ec5d7: imul r13, qword ptr [rbp - 0x80]
    r13 = t294;

    // 0x1415ec5dc: add rax, r13
    rax = v10484;

    // 0x1415ec5df: sub rcx, rax
    rcx = t295;

    // 0x1415ec5e6: mov rax, qword ptr [rbp - 0x38]
    rax = v8169;

    // 0x1415ec5ea: mov r8, rax
    r8 = v10515;

    // 0x1415ec5f2: and r8, rcx
    r8 = t296;

    // 0x1415ec5f5: mov rdi, rax
    rdi = v10515;

    // 0x1415ec5f8: shr rdi, 0x1a
    rdi = t297;

    // 0x1415ec5fc: and rdi, rcx
    rdi = t298;

    // 0x1415ec5ff: mov rcx, rax
    rcx = v10515;

    // 0x1415ec602: shr rcx, 0x34
    rcx = t299;

    // 0x1415ec60a: mov r15, r14
    r15 = v9827;

    // 0x1415ec611: mov rbx, qword ptr [rbp - 0x88]
    rbx = v9856;

    // 0x1415ec61c: mov r10, r8
    r10 = v10565;

    // 0x1415ec623: add r10, r14
    r10 = v10559;

    // 0x1415ec62a: mov rax, r15
    rax = v10586;

    // 0x1415ec631: add rax, r10
    rax = v10578;

    // 0x1415ec644: mov rdx, rax
    rdx = v10599;

    // 0x1415ec647: mov r12, qword ptr [rbp - 0x78]
    r12 = v8208;

    // 0x1415ec64b: lea r9, [rax + r12]
    r9 = v10625;

    // 0x1415ec652: add rax, rax
    rax = v10629;

    // 0x1415ec65c: sub r9, rax
    r9 = v10627;

    // 0x1415ec662: mov rax, qword ptr [rbp - 0x38]
    rax = v8169;

    // 0x1415ec666: mov esi, eax
    rsi = t300;

    // 0x1415ec66c: mov rax, qword ptr [rbp - 0x28]
    rax = v10496;

    // 0x1415ec670: imul rax, qword ptr [rbp - 0x18]
    rax = t301;

    // 0x1415ec67c: mov rax, qword ptr [rbp - 0x40]
    rax = v8853;

    // 0x1415ec680: or rax, qword ptr [rbp - 0x48]
    rax = v8687;

    // 0x1415ec69c: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v10627;

    // 0x1415ec6a3: and rdx, rax
    rdx = t302;

    // 0x1415ec6a6: shr r12, 0x28
    r12 = t303;

    // 0x1415ec6aa: mov rbx, r11
    rbx = v10616;

    // 0x1415ec6de: mov r15, qword ptr [rbp - 0x78]
    r15 = v8208;

    // 0x1415ec6e2: mov rax, r15
    rax = v10860;

    // 0x1415ec6e5: shr rax, 0x27
    rax = t304;

    // 0x1415ec6f6: adc ebx, r12d
    rbx = t305;

    // 0x1415ec6f9: add ebx, ecx
    rbx = t305;

    // 0x1415ec705: and r9, rax
    r9 = t306;

    // 0x1415ec70b: sbb ebx, r11d
    rbx = t305;

    // 0x1415ec70e: shl rbx, 0x28
    rbx = t307;

    // 0x1415ec712: or rbx, r9
    rbx = t308;

    // 0x1415ec715: mov rax, rbx
    rax = v10942;

    // 0x1415ec718: mov r11, rbx
    r11 = v10942;

    // 0x1415ec71b: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v10450;

    // 0x1415ec722: sub rax, rcx
    rax = t309;

    // 0x1415ec725: mov rsi, qword ptr [rbp - 0x90]
    rsi = v7828;

    // 0x1415ec72c: sub rsi, rcx
    rsi = t310;

    // 0x1415ec72f: add rcx, r13
    rcx = t311;

    // 0x1415ec732: sub rax, r13
    rax = t312;

    // 0x1415ec735: sub rsi, r13
    rsi = t313;

    // 0x1415ec738: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10678;

    // 0x1415ec73f: sub rax, rbx
    rax = t314;

    // 0x1415ec742: mov r12, qword ptr [rbp - 0x20]
    r12 = v10695;

    // 0x1415ec746: imul rax, r12
    rax = t315;

    // 0x1415ec74a: sub rsi, rbx
    rsi = t316;

    // 0x1415ec74d: lea rdx, [rbx + rax]
    rdx = t317;

    // 0x1415ec751: sub rsi, rax
    rsi = t318;

    // 0x1415ec754: add rcx, rdx
    rcx = t319;

    // 0x1415ec757: mov rax, qword ptr [rbp - 0x28]
    rax = v10496;

    // 0x1415ec75b: sub rax, rdx
    rax = t320;

    // 0x1415ec75e: mov rdi, qword ptr [rbp - 0x10]
    rdi = v9169;

    // 0x1415ec762: imul rsi, rdi
    rsi = t321;

    // 0x1415ec766: add rcx, rsi
    rcx = t322;

    // 0x1415ec769: sub rax, rsi
    rax = t323;

    // 0x1415ec76c: mov r10, qword ptr [rbp - 0x98]
    r10 = v9276;

    // 0x1415ec777: add rax, rcx
    rax = v11055;

    // 0x1415ec788: mov r9, qword ptr [rbp - 0x68]
    r9 = v6480;

    // 0x1415ec78f: mov r14, qword ptr [rbp - 0x38]
    r14 = v8169;

    // 0x1415ec793: lea r8, [rax + r14]
    r8 = t324;

    // 0x1415ec797: mov rdx, qword ptr [rbp - 0x130]
    rdx = v7532;

    // 0x1415ec79e: sub r8, rdx
    r8 = t325;

    // 0x1415ec7a1: mov rcx, qword ptr [rbp - 0x60]
    rcx = v7808;

    // 0x1415ec7a5: or rcx, qword ptr [rbp - 0x80]
    rcx = v8038;

    // 0x1415ec7a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8323;

    // 0x1415ec7ad: or rcx, rsi
    rcx = t326;

    // 0x1415ec7b0: imul r8, rcx
    r8 = t327;

    // 0x1415ec7b4: mov r13, rcx
    r13 = v11133;

    // 0x1415ec7be: lea rcx, [rdx + r8]
    rcx = t328;

    // 0x1415ec7c2: mov rbx, r8
    rbx = v11140;

    // 0x1415ec7c5: mov r8, rdx
    r8 = v11112;

    // 0x1415ec7c8: mov rdx, qword ptr [rbp - 0x138]
    rdx = v7612;

    // 0x1415ec7cf: sub rdx, rcx
    rdx = t329;

    // 0x1415ec7dc: add rcx, rdx
    rcx = t330;

    // 0x1415ec7e9: imul rdx, r14
    rdx = t331;

    // 0x1415ec7ed: add rdx, rax
    rdx = t332;

    // 0x1415ec7f0: sub rdx, r8
    rdx = t333;

    // 0x1415ec7f3: imul rcx, r12
    rcx = t334;

    // 0x1415ec7f7: sub rdx, rcx
    rdx = t335;

    // 0x1415ec7fa: sub rdx, rbx
    rdx = t336;

    // 0x1415ec7fd: add rbx, qword ptr [rbp - 0x70]
    rbx = t337;

    // 0x1415ec801: add rbx, rcx
    rbx = t338;

    // 0x1415ec804: mov rax, r10
    rax = v11071;

    // 0x1415ec807: or rax, rdi
    rax = v11049;

    // 0x1415ec80e: imul rdx, rax
    rdx = t339;

    // 0x1415ec812: add rbx, rdx
    rbx = t340;

    // 0x1415ec819: mov rax, qword ptr [rbp - 0x148]
    rax = v7661;

    // 0x1415ec820: sub rax, r9
    rax = t341;

    // 0x1415ec823: sub rax, qword ptr [rbp - 0x100]
    rax = t342;

    // 0x1415ec82a: mov rcx, rax
    rcx = v11294;

    // 0x1415ec837: add rax, rcx
    rax = t343;

    // 0x1415ec83a: movzx ecx, byte ptr [rbp - 1]
    rcx = t344;

    // 0x1415ec842: and ecx, 1
    rcx = t345;

    // 0x1415ec845: mov rdx, qword ptr [rbp - 0x168]
    rdx = v6448;

    // 0x1415ec84c: or rdx, rcx
    rdx = t346;

    // 0x1415ec84f: or rdx, rdi
    rdx = t347;

    // 0x1415ec852: or rdx, rsi
    rdx = t348;

    // 0x1415ec855: or rdx, r12
    rdx = t349;

    // 0x1415ec858: mov rbx, r12
    rbx = v11007;

    // 0x1415ec85b: or rdx, r10
    rdx = v11360;

    // 0x1415ec85e: imul rdx, rax
    rdx = t350;

    // 0x1415ec862: mov rax, qword ptr [rbp - 0x30]
    rax = v9540;

    // 0x1415ec870: add rax, rcx
    rax = t351;

    // 0x1415ec873: add rax, rdx
    rax = t352;

    // 0x1415ec884: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v9119;

    // 0x1415ec88b: xor rcx, rsi
    rcx = t353;

    // 0x1415ec898: add r14, rcx
    r14 = t354;

    // 0x1415ec89b: xor r14, qword ptr [rbp - 0xc8]
    r14 = t355;

    // 0x1415ec8a2: mov r12, qword ptr [rbp - 0x108]
    r12 = v8312;

    // 0x1415ec8a9: mov rcx, r12
    rcx = v11439;

    // 0x1415ec8ac: mov rdx, qword ptr [rbp - 0x128]
    rdx = v8182;

    // 0x1415ec8b3: or rcx, rdx
    rcx = v11443;

    // 0x1415ec8b6: lea r10, [r12 + rdx]
    r10 = v11443;

    // 0x1415ec8ba: mov rdi, r10
    rdi = v11452;

    // 0x1415ec8c0: mov r8, qword ptr [rbp - 0x50]
    r8 = v8195;

    // 0x1415ec8c4: sub r8, r15
    r8 = t356;

    // 0x1415ec8cb: mov ecx, esi
    rcx = t357;

    // 0x1415ec8cd: xor cl, 0xb0
    rcx = t358;

    // 0x1415ec8d0: add cl, 0xf9
    rcx = t359;

    // 0x1415ec8d3: mov r9, r14
    r9 = v11432;

    // 0x1415ec8d6: shr r9, cl
    r9 = t360;

    // 0x1415ec8d9: mov rcx, r13
    rcx = v11144;

    // 0x1415ec8dc: imul rcx, r8
    rcx = t361;

    // 0x1415ec8e0: lea rsi, [r15 + rcx]
    rsi = t362;

    // 0x1415ec8e4: mov r8, r15
    r8 = v10860;

    // 0x1415ec8e7: mov r15, r9
    r15 = v11505;

    // 0x1415ec8ea: sub r15, rsi
    r15 = t363;

    // 0x1415ec8ed: imul r15, rbx
    r15 = t364;

    // 0x1415ec8fb: mov rax, r12
    rax = v11439;

    // 0x1415ec901: and rdi, rbx
    rdi = t365;

    // 0x1415ec908: shr rdx, 0x29
    rdx = t366;

    // 0x1415ec90f: or r13d, edx
    r13 = t367;

    // 0x1415ec915: adc r12d, edx
    r12 = t368;

    // 0x1415ec91e: sbb r12d, r13d
    r12 = t369;

    // 0x1415ec921: shl r12, 0x29
    r12 = t370;

    // 0x1415ec925: sub r10, rsi
    r10 = t371;

    // 0x1415ec928: sub r10, r15
    r10 = t372;

    // 0x1415ec92b: add r10, r12
    r10 = t373;

    // 0x1415ec92e: add rcx, r15
    rcx = t374;

    // 0x1415ec931: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11466;

    // 0x1415ec935: sub rdi, rcx
    rdi = t375;

    // 0x1415ec938: add r15, rsi
    r15 = t376;

    // 0x1415ec93b: imul r10, qword ptr [rbp - 0x10]
    r10 = t377;

    // 0x1415ec940: sub rdi, r10
    rdi = t378;

    // 0x1415ec943: add r15, r10
    r15 = t379;

    // 0x1415ec94e: add r15, rdi
    r15 = v11688;

    // 0x1415ec951: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v7310;

    // 0x1415ec958: mov rcx, rdi
    rcx = v11708;

    // 0x1415ec95b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v7592;

    // 0x1415ec95f: sub rcx, rsi
    rcx = t380;

    // 0x1415ec962: imul rcx, qword ptr [rbp - 0x90]
    rcx = t381;

    // 0x1415ec96a: add rcx, rsi
    rcx = t382;

    // 0x1415ec96d: sub r11, rcx
    r11 = t383;

    // 0x1415ec970: imul r11, qword ptr [rbp - 0x20]
    r11 = t384;

    // 0x1415ec983: sub r13, rcx
    r13 = t385;

    // 0x1415ec986: add rcx, r11
    rcx = t386;

    // 0x1415ec989: sub r13, r11
    r13 = t387;

    // 0x1415ec98c: mov rdx, qword ptr [rbp - 0x70]
    rdx = v11243;

    // 0x1415ec990: imul r13, rdx
    r13 = t388;

    // 0x1415ec994: add r13, rcx
    r13 = t389;

    // 0x1415ec997: mov rax, qword ptr [rbp - 0x110]
    rax = v8789;

    // 0x1415ec9a5: sub r8, r9
    r8 = t390;

    // 0x1415ec9a8: mov bl, byte ptr [rbp - 2]
    rbx = t391;

    // 0x1415ec9ab: mov r11, qword ptr [rbp - 0x68]
    r11 = v11316;

    // 0x1415ec9af: or r11b, bl
    r11 = t392;

    // 0x1415ec9c3: mov rsi, qword ptr [rbp - 0x170]
    rsi = v6879;

    // 0x1415ec9d5: or cl, bl
    rcx = t393;

    // 0x1415ec9d7: and cl, r11b
    rcx = t394;

    // 0x1415ec9da: movzx ecx, cl
    rcx = t395;

    // 0x1415ec9dd: or rcx, rdx
    rcx = t396;

    // 0x1415ec9e0: imul r8, rcx
    r8 = t397;

    // 0x1415ec9e4: add r8, r9
    r8 = t398;

    // 0x1415ec9f5: xor rdx, qword ptr [rbp - 0xa8]
    rdx = t399;

    // 0x1415eca06: add rsi, rdx
    rsi = t400;

    // 0x1415eca09: and rsi, r14
    rsi = t401;

    // 0x1415eca0c: mov rax, qword ptr [rbp - 0xb8]
    rax = v8221;

    // 0x1415eca13: sub rax, rsi
    rax = t402;

    // 0x1415eca16: mov r11, rsi
    r11 = v11911;

    // 0x1415eca1d: imul rax, rcx
    rax = t403;

    // 0x1415eca21: mov r8, rax
    r8 = v11941;

    // 0x1415eca24: mov rax, rdi
    rax = v11708;

    // 0x1415eca42: mov rsi, rax
    rsi = v11958;

    // 0x1415eca48: mov r9, rax
    r9 = v11969;

    // 0x1415eca53: add r8, r11
    r8 = t404;

    // 0x1415eca5d: mov rax, qword ptr [rbp - 0xc0]
    rax = v8247;

    // 0x1415eca64: sub rax, r10
    rax = v12007;

    // 0x1415eca6e: mov r8, qword ptr [rbp - 0x60]
    r8 = v7808;

    // 0x1415eca80: mov rax, rdi
    rax = v11951;

    // 0x1415eca86: mov r14, rdx
    r14 = v12039;

    // 0x1415eca89: add rax, r9
    rax = v11974;

    // 0x1415ecab7: mov r11, rax
    r11 = v12045;

    // 0x1415ecabe: mov r9, rax
    r9 = v12045;

    // 0x1415ecae7: mov rdx, qword ptr [rbp - 0x178]
    rdx = v7045;

    // 0x1415ecaee: mov r10, qword ptr [rbp - 0x160]
    r10 = v7276;

    // 0x1415ecb24: mov rdi, rax
    rdi = v12045;

    // 0x1415ecb56: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v5928;

    // 0x1415ecb5d: mov rdx, qword ptr [rbp - 0xd0]
    rdx = v9448;

    // 0x1415ecb67: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9802;

    // 0x1415ecb72: mov rdx, qword ptr [rbp - 0x28]
    rdx = v11077;

    // 0x1415ecb7a: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11265;

    // 0x1415ecb82: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11392;

    // 0x1415ecb98: mov rdx, qword ptr [rbp - 0x78]
    rdx = v11873;

    // 0x1415ecba3: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v11988;

    // 0x1415ecbb1: mov r15, rcx
    r15 = v12334;

    // 0x1415ecbba: sete dl
    rdx = t405;

    // 0x1415ecbe2: mov rsi, qword ptr [rbp - 0x58]
    rsi = v11829;

    // 0x1415ecbea: sub rax, rcx
    rax = v12503;

    // 0x1415ecbf0: mov r9, qword ptr [rbp - 0x80]
    r9 = v8038;

    // 0x1415ecbf4: imul rax, r9
    rax = t406;

    // 0x1415ecbf8: add r8, rax
    r8 = v12549;

    // 0x1415ecbfb: mov r10, qword ptr [rbp - 0xc0]
    r10 = v12009;

    // 0x1415ecc02: sub r10, r8
    r10 = t407;

    // 0x1415ecc05: neg r8
    r8 = t408;

    // 0x1415ecc08: mov rdx, r8
    rdx = v12571;

    // 0x1415ecc0b: sub rdx, rsi
    rdx = v12579;

    // 0x1415ecc0e: add rdx, qword ptr [rbp - 0x50]
    rdx = t409;

    // 0x1415ecc1c: mov r14, qword ptr [rbp - 0x60]
    r14 = v7808;

    // 0x1415ecc2e: add rdi, rsi
    rdi = v12605;

    // 0x1415ecc31: imul rdi, r9
    rdi = t410;

    // 0x1415ecc35: sub rsi, rdi
    rsi = t411;

    // 0x1415ecc42: add r9, rsi
    r9 = t412;

    // 0x1415ecc45: mov r11, qword ptr [rbp - 0x18]
    r11 = v8323;

    // 0x1415ecc49: imul r9, r11
    r9 = t413;

    // 0x1415ecc4d: mov r12, r10
    r12 = v12563;

    // 0x1415ecc50: imul r11, r10
    r11 = t414;

    // 0x1415ecc54: sub rdx, r11
    rdx = t415;

    // 0x1415ecc57: mov r13, qword ptr [rbp - 0x48]
    r13 = v8687;

    // 0x1415ecc5b: imul rdx, r13
    rdx = t416;

    // 0x1415ecc5f: sub r12, r11
    r12 = t417;

    // 0x1415ecc62: sub r12, rdx
    r12 = t418;

    // 0x1415ecc65: sub r8, r11
    r8 = t419;

    // 0x1415ecc68: add r11, rcx
    r11 = v12645;

    // 0x1415ecc6b: add r11, rax
    r11 = t420;

    // 0x1415ecc6e: mov rax, r12
    rax = v12671;

    // 0x1415ecc71: mov rcx, qword ptr [rbp - 0x40]
    rcx = v8853;

    // 0x1415ecc79: sub r8, rax
    r8 = v12679;

    // 0x1415ecc7c: sub r8, rdx
    r8 = t421;

    // 0x1415ecc7f: add r11, rdx
    r11 = t422;

    // 0x1415ecc82: sub r12, rax
    r12 = v12671;

    // 0x1415ecc85: add r11, rax
    r11 = v12727;

    // 0x1415ecc88: mov r10, qword ptr [rbp - 0x10]
    r10 = v9169;

    // 0x1415ecc8c: imul r8, r10
    r8 = t423;

    // 0x1415ecc90: sub r12, r8
    r12 = t424;

    // 0x1415ecc93: add r11, r8
    r11 = t425;

    // 0x1415ecc96: mov rbx, qword ptr [rbp - 0x98]
    rbx = v9276;

    // 0x1415ecca1: add r11, r12
    r11 = v12765;

    // 0x1415eccab: mov rdx, qword ptr [rbp - 0x158]
    rdx = v8392;

    // 0x1415eccb2: mov r8, qword ptr [rbp - 0x150]
    r8 = v8884;

    // 0x1415eccb9: sub r8, rdx
    r8 = t426;

    // 0x1415eccc6: add rax, r8
    rax = t427;

    // 0x1415ecccd: mov r8, rcx
    r8 = v12705;

    // 0x1415eccd0: mov rcx, qword ptr [rbp - 0x140]
    rcx = v9345;

    // 0x1415eccd7: sub rcx, rdx
    rcx = t428;

    // 0x1415eccda: sub rcx, rax
    rcx = v12828;

    // 0x1415eccdd: mov r11, rcx
    r11 = v12836;

    // 0x1415eccea: add rcx, r11
    rcx = t429;

    // 0x1415ecced: add rdx, qword ptr [rbp - 0xe0]
    rdx = t430;

    // 0x1415eccf4: add rdx, rax
    rdx = v12856;

    // 0x1415ecd01: add rax, rdx
    rax = t431;

    // 0x1415ecd08: add rax, rcx
    rax = v12874;

    // 0x1415ecd20: sub rsi, r9
    rsi = t432;

    // 0x1415ecd2d: add rcx, rsi
    rcx = t433;

    // 0x1415ecd30: imul rcx, r13
    rcx = t434;

    // 0x1415ecd34: sub rsi, rcx
    rsi = t435;

    // 0x1415ecd41: add rdx, rsi
    rdx = t436;

    // 0x1415ecd48: sub rsi, rdx
    rsi = v12933;

    // 0x1415ecd55: add r8, rsi
    r8 = t437;

    // 0x1415ecd58: imul r8, r10
    r8 = t438;

    // 0x1415ecd5c: sub rsi, r8
    rsi = t439;

    // 0x1415ecd69: add rsi, r10
    rsi = t440;

    // 0x1415ecd70: add rax, qword ptr [rbp - 0x180]
    rax = v6708;

    // 0x1415ecd77: add rax, rdi
    rax = t441;

    // 0x1415ecd7a: add rax, r9
    rax = t442;

    // 0x1415ecd7d: add rax, rcx
    rax = t443;

    // 0x1415ecd80: add rax, rdx
    rax = v13023;

    // 0x1415ecd83: add rax, r8
    rax = t444;

    // 0x1415ecd86: add rax, rsi
    rax = v13039;

    // 0x1415ecd93: add rcx, rax
    rcx = t445;

    // 0x1415ecd96: add rcx, qword ptr [rbp - 0xd0]
    rcx = t446;

    // 0x1415ecd9d: mov r12, r15
    r12 = v12449;

    // 0x1415ecda7: pop rbp
    rbp = v6393;

    // 0x1403e3543: mov rsp, r12
    rsp = v13073;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v12349;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v12362;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v12375;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v12388;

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
    r9 = v11700;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11782;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v6187;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v12423;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v12436;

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
    rdx = v12779;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v13107;

    // 0x14014ff7b: mov rax, rcx
    rax = v13101;

    // 0x14014ff88: mov r10, rsi
    r10 = v13235;

    // 0x14014ff8b: imul r10, r8
    r10 = t447;

    // 0x14014ff8f: mov rbx, r10
    rbx = v13243;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t448;

    // 0x14014ff96: mov rcx, r10
    rcx = v13243;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t449;

    // 0x14014ff9d: shr rbx, cl
    rbx = t450;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v13157;

    // 0x14014ffa3: xor rbx, r10
    rbx = t451;

    // 0x14014ffa6: imul rbx, r8
    rbx = t452;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t453;

    // 0x14014ffad: shl rax, 0x30
    rax = t454;

    // 0x14014ffb1: or rax, r9
    rax = t455;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t456;

    // 0x14014ffc9: neg rcx
    rcx = t457;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t458;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t459;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t460;

    // 0x14014fff8: imul rdx, rbx
    rdx = t461;

    // 0x140150003: sub r9, rdx
    r9 = t462;

    // 0x140150006: mov rdx, rax
    rdx = v13299;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t463;
    *(uint8_t*)0x7fff001fee4e = t464;
    *(uint8_t*)0x7fff001fee4d = t465;
    *(uint8_t*)0x7fff001fee4c = t466;
    *(uint8_t*)0x7fff001fee4b = t467;
    *(uint8_t*)0x7fff001fee4a = t468;
    *(uint8_t*)0x7fff001fee49 = t469;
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
    *(uint8_t*)0x7fff001fee77 = t470;
    *(uint8_t*)0x7fff001fee76 = t471;
    *(uint8_t*)0x7fff001fee75 = t472;
    *(uint8_t*)0x7fff001fee74 = t473;
    *(uint8_t*)0x7fff001fee73 = t474;
    *(uint8_t*)0x7fff001fee72 = t475;
    *(uint8_t*)0x7fff001fee71 = t476;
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
    *(uint8_t*)0x7fff001fee97 = t477;
    *(uint8_t*)0x7fff001fee96 = t478;
    *(uint8_t*)0x7fff001fee95 = t479;
    *(uint8_t*)0x7fff001fee94 = t480;
    *(uint8_t*)0x7fff001fee93 = t481;
    *(uint8_t*)0x7fff001fee92 = t482;
    *(uint8_t*)0x7fff001fee91 = t483;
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
    *(uint8_t*)0x7fff001feecf = t484;
    *(uint8_t*)0x7fff001feece = t485;
    *(uint8_t*)0x7fff001feecd = t486;
    *(uint8_t*)0x7fff001feecc = t487;
    *(uint8_t*)0x7fff001feecb = t488;
    *(uint8_t*)0x7fff001feeca = t489;
    *(uint8_t*)0x7fff001feec9 = t490;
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
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t491;
    *(uint8_t*)0x7fff001fee26 = t492;
    *(uint8_t*)0x7fff001fee25 = t493;
    *(uint8_t*)0x7fff001fee24 = t494;
    *(uint8_t*)0x7fff001fee23 = t495;
    *(uint8_t*)0x7fff001fee22 = t496;
    *(uint8_t*)0x7fff001fee21 = t497;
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
    *(uint8_t*)0x7fff001fef2f = t498;
    *(uint8_t*)0x7fff001fef2e = t499;
    *(uint8_t*)0x7fff001fef2d = t500;
    *(uint8_t*)0x7fff001fef2c = t501;
    *(uint8_t*)0x7fff001fef2b = t502;
    *(uint8_t*)0x7fff001fef2a = t503;
    *(uint8_t*)0x7fff001fef29 = t504;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t505;
    *(uint8_t*)0x7fff001fef3e = t506;
    *(uint8_t*)0x7fff001fef3d = t507;
    *(uint8_t*)0x7fff001fef3c = t508;
    *(uint8_t*)0x7fff001fef3b = t509;
    *(uint8_t*)0x7fff001fef3a = t510;
    *(uint8_t*)0x7fff001fef39 = t511;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t512;
    *(uint8_t*)0x7fff001fef46 = t513;
    *(uint8_t*)0x7fff001fef45 = t514;
    *(uint8_t*)0x7fff001fef44 = t515;
    *(uint8_t*)0x7fff001fef43 = t516;
    *(uint8_t*)0x7fff001fef42 = t517;
    *(uint8_t*)0x7fff001fef41 = t518;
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
    *(uint8_t*)0x7fff001fef67 = t519;
    *(uint8_t*)0x7fff001fef66 = t520;
    *(uint8_t*)0x7fff001fef65 = t521;
    *(uint8_t*)0x7fff001fef64 = t522;
    *(uint8_t*)0x7fff001fef63 = t523;
    *(uint8_t*)0x7fff001fef62 = t524;
    *(uint8_t*)0x7fff001fef61 = t525;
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
    *(uint8_t*)0x7fff001fef97 = t526;
    *(uint8_t*)0x7fff001fef96 = t527;
    *(uint8_t*)0x7fff001fef95 = t528;
    *(uint8_t*)0x7fff001fef94 = t529;
    *(uint8_t*)0x7fff001fef93 = t530;
    *(uint8_t*)0x7fff001fef92 = t531;
    *(uint8_t*)0x7fff001fef91 = t532;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t533;
    *(uint8_t*)0x7fff001fef9e = t534;
    *(uint8_t*)0x7fff001fef9d = t535;
    *(uint8_t*)0x7fff001fef9c = t536;
    *(uint8_t*)0x7fff001fef9b = t537;
    *(uint8_t*)0x7fff001fef9a = t538;
    *(uint8_t*)0x7fff001fef99 = t539;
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
    *(uint8_t*)0x7fff001fefb7 = t540;
    *(uint8_t*)0x7fff001fefb6 = t541;
    *(uint8_t*)0x7fff001fefb5 = t542;
    *(uint8_t*)0x7fff001fefb4 = t543;
    *(uint8_t*)0x7fff001fefb3 = t544;
    *(uint8_t*)0x7fff001fefb2 = t545;
    *(uint8_t*)0x7fff001fefb1 = t546;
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

    // 0x1403a3335: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401a022c: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401a023d: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x14072f9c8: push rbp
    *(uint8_t*)0x7fff001fee37 = t519;
    *(uint8_t*)0x7fff001fee36 = t520;
    *(uint8_t*)0x7fff001fee35 = t521;
    *(uint8_t*)0x7fff001fee34 = t522;
    *(uint8_t*)0x7fff001fee33 = t523;
    *(uint8_t*)0x7fff001fee32 = t524;
    *(uint8_t*)0x7fff001fee31 = t525;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x14072f9fa: cmp rdi, rax
    *(bytes<0>*)<sym> = 0x8d672a47e375d9f7;

    // 0x14072fa0d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x8d672a47e375d9f8;

    // 0x14072fa13: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v2836;

    // 0x14072fa4d: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x2d4b5902425f9903;

    // 0x14072fa54: mov qword ptr [rbp - 0xe0], r9
    *(uint64_t*)0x7fff001fed50 = v2899;

    // 0x14072fa68: cmp rdi, rsi
    *(bytes<0>*)<sym> = 0x2d4b5902425f9904;

    // 0x14072fa72: mov qword ptr [rbp - 0x10], r9
    *(uint64_t*)0x7fff001fee20 = v2931;

    // 0x14072faa3: cmp rax, rdx
    *(bytes<0>*)<sym> = 0xf5ba679458a1b9f6;

    // 0x14072faad: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3001;

    // 0x14072fade: mov qword ptr [rbp - 0x18], r10
    *(uint64_t*)0x7fff001fee18 = v3071;

    // 0x14072faea: mov qword ptr [rbp - 0x48], r12
    *(uint64_t*)0x7fff001fede8 = v2673;

    // 0x14072fb6c: cmp rcx, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072fbad: cmp rbx, r14
    *(bytes<0>*)<sym> = v3158;

    // 0x14072fbb4: cmp rdx, r14
    *(bytes<0>*)<sym> = v3189;

    // 0x14072fbd4: cmp r8, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x14072fbe1: mov qword ptr [rbp - 0xd8], rsi
    *(uint64_t*)0x7fff001fed58 = v3435;

    // 0x14072fc19: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v3471;

    // 0x14072fc5d: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v3577;

    // 0x14072fd85: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x829778f64afcd277;

    // 0x14072fdb9: mov qword ptr [rbp - 0x70], rbx
    *(uint64_t*)0x7fff001fedc0 = v3984;

    // 0x14072fe55: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedc8 = v4172;

    // 0x14072feae: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x8bc534ffad8ea235;

    // 0x14072fee3: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v4341;

    // 0x14072ffc0: mov qword ptr [rbp - 0x50], r13
    *(uint64_t*)0x7fff001fede0 = v4170;

    // 0x14072ffde: mov qword ptr [rbp - 0x58], r11
    *(uint64_t*)0x7fff001fedd8 = v4642;

    // 0x140730000: mov qword ptr [rbp - 0x60], r9
    *(uint8_t*)0x7fff001fedd7 = t547;
    *(uint8_t*)0x7fff001fedd6 = t548;
    *(uint8_t*)0x7fff001fedd5 = t549;
    *(uint8_t*)0x7fff001fedd4 = t550;
    *(uint8_t*)0x7fff001fedd3 = t551;
    *(uint8_t*)0x7fff001fedd2 = t552;
    *(uint8_t*)0x7fff001fedd1 = t553;
    *(uint64_t*)0x7fff001fedd0 = v4472;

    // 0x140730033: cmp r11, rcx
    *(bytes<0>*)<sym> = t554;

    // 0x140730062: movzx ecx, dil
    *(bytes<0>*)<sym> = t555;
    *(bytes<0>*)<sym> = t556;

    // 0x140730066: and r11d, ecx
    *(bytes<0>*)<sym> = t557;

    // 0x14073006c: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t558;
    *(uint8_t*)0x7fff001feda6 = t559;
    *(uint8_t*)0x7fff001feda5 = t560;
    *(uint8_t*)0x7fff001feda4 = t561;
    *(uint8_t*)0x7fff001feda3 = t562;
    *(uint8_t*)0x7fff001feda2 = t563;
    *(uint8_t*)0x7fff001feda1 = t564;
    *(uint64_t*)0x7fff001feda0 = v4812;

    // 0x14073007d: mov qword ptr [rbp - 0xc8], rbx
    *(uint8_t*)0x7fff001fed6f = t565;
    *(uint8_t*)0x7fff001fed6e = t566;
    *(uint8_t*)0x7fff001fed6d = t567;
    *(uint8_t*)0x7fff001fed6c = t568;
    *(uint8_t*)0x7fff001fed6b = t569;
    *(uint8_t*)0x7fff001fed6a = t570;
    *(uint8_t*)0x7fff001fed69 = t571;
    *(uint64_t*)0x7fff001fed68 = v4843;

    // 0x14073008a: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v4415;

    // 0x140730091: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v4659;

    // 0x140730171: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001feda8 = v5135;

    // 0x140730193: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v4968;

    // 0x1407301b9: mov qword ptr [rbp - 0xa8], r10
    *(uint64_t*)0x7fff001fed88 = v5216;

    // 0x1407301c4: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = t572;
    *(uint8_t*)0x7fff001fed9e = t573;
    *(uint8_t*)0x7fff001fed9d = t574;
    *(uint8_t*)0x7fff001fed9c = t575;
    *(uint8_t*)0x7fff001fed9b = t576;
    *(uint8_t*)0x7fff001fed9a = t577;
    *(uint8_t*)0x7fff001fed99 = t578;
    *(uint64_t*)0x7fff001fed98 = v5229;

    // 0x1407301cf: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v5242;

    // 0x1407301da: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = t579;
    *(uint8_t*)0x7fff001fed7e = t580;
    *(uint8_t*)0x7fff001fed7d = t581;
    *(uint8_t*)0x7fff001fed7c = t582;
    *(uint8_t*)0x7fff001fed7b = t583;
    *(uint8_t*)0x7fff001fed7a = t584;
    *(uint8_t*)0x7fff001fed79 = t585;
    *(uint64_t*)0x7fff001fed78 = v5255;

    // 0x1407301e8: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t586;
    *(uint8_t*)0x7fff001fed96 = t587;
    *(uint8_t*)0x7fff001fed95 = t588;
    *(uint8_t*)0x7fff001fed94 = t589;
    *(uint8_t*)0x7fff001fed93 = t590;
    *(uint8_t*)0x7fff001fed92 = t591;
    *(uint8_t*)0x7fff001fed91 = t592;
    *(uint64_t*)0x7fff001fed90 = v5268;

    // 0x1407301f6: mov qword ptr [rbp - 0xc0], r11
    *(uint8_t*)0x7fff001fed77 = t593;
    *(uint8_t*)0x7fff001fed76 = t594;
    *(uint8_t*)0x7fff001fed75 = t595;
    *(uint8_t*)0x7fff001fed74 = t596;
    *(uint8_t*)0x7fff001fed73 = t597;
    *(uint8_t*)0x7fff001fed72 = t598;
    *(uint8_t*)0x7fff001fed71 = t599;
    *(uint64_t*)0x7fff001fed70 = v5281;

    // 0x14073020f: mov qword ptr [rcx + rbx], r11
    *(uint64_t*)0x7fff001fed48 = v5298;

    // 0x14073022c: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xa94ec92cb977ab2b;

    // 0x140730299: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t600;
    *(uint8_t*)0x7fff001fee1e = t601;
    *(uint8_t*)0x7fff001fee1d = t602;
    *(uint8_t*)0x7fff001fee1c = t603;
    *(uint8_t*)0x7fff001fee1b = t604;
    *(uint8_t*)0x7fff001fee1a = t605;
    *(uint8_t*)0x7fff001fee19 = t606;
    *(uint64_t*)0x7fff001fee18 = v5492;

    // 0x1407302c1: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5529;

    // 0x1407302da: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v5562;

    // 0x1407302f6: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v5597;

    // 0x140730315: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t607;
    *(uint8_t*)0x7fff001fee0e = t608;
    *(uint8_t*)0x7fff001fee0d = t609;
    *(uint8_t*)0x7fff001fee0c = t610;
    *(uint8_t*)0x7fff001fee0b = t611;
    *(uint8_t*)0x7fff001fee0a = t612;
    *(uint8_t*)0x7fff001fee09 = t613;
    *(uint64_t*)0x7fff001fee08 = v5632;

    // 0x140730334: mov qword ptr [rbp - 0x80], rdx
    *(uint64_t*)0x7fff001fedb0 = v5667;

    // 0x14073034c: mov qword ptr [rbp - 0x78], rdx
    *(uint64_t*)0x7fff001fedb8 = v5700;

    // 0x140730409: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t614;
    *(uint8_t*)0x7fff001fee46 = t615;
    *(uint8_t*)0x7fff001fee45 = t616;
    *(uint8_t*)0x7fff001fee44 = t617;
    *(uint8_t*)0x7fff001fee43 = t618;
    *(uint8_t*)0x7fff001fee42 = t619;
    *(uint8_t*)0x7fff001fee41 = t620;
    *(uint64_t*)0x7fff001fee40 = v5930;

    // 0x14073040d: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t621;
    *(uint8_t*)0x7fff001fee4e = t622;
    *(uint8_t*)0x7fff001fee4d = t623;
    *(uint8_t*)0x7fff001fee4c = t624;
    *(uint8_t*)0x7fff001fee4b = t625;
    *(uint8_t*)0x7fff001fee4a = t626;
    *(uint8_t*)0x7fff001fee49 = t627;
    *(uint64_t*)0x7fff001fee48 = v5920;

    // 0x140730434: mov qword ptr [r12 + 0x48], rcx
    *(uint8_t*)0x7fff001fee8f = t628;
    *(uint8_t*)0x7fff001fee8e = t629;
    *(uint8_t*)0x7fff001fee8d = t630;
    *(uint8_t*)0x7fff001fee8c = t631;
    *(uint8_t*)0x7fff001fee8b = t632;
    *(uint8_t*)0x7fff001fee8a = t633;
    *(uint8_t*)0x7fff001fee89 = t634;
    *(uint64_t*)0x7fff001fee88 = v5977;

    // 0x14073046b: mov qword ptr [r12 + 0x50], rax
    *(uint8_t*)0x7fff001fee97 = t635;
    *(uint8_t*)0x7fff001fee96 = t636;
    *(uint8_t*)0x7fff001fee95 = t637;
    *(uint8_t*)0x7fff001fee94 = t638;
    *(uint8_t*)0x7fff001fee93 = t639;
    *(uint8_t*)0x7fff001fee92 = t640;
    *(uint8_t*)0x7fff001fee91 = t641;
    *(uint64_t*)0x7fff001fee90 = v6046;

    // 0x1407304b8: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v6152;

    // 0x1407304d4: mov qword ptr [r12 + 0xf8], rcx
    *(uint8_t*)0x7fff001fef3f = t642;
    *(uint8_t*)0x7fff001fef3e = t643;
    *(uint8_t*)0x7fff001fef3d = t644;
    *(uint8_t*)0x7fff001fef3c = t645;
    *(uint8_t*)0x7fff001fef3b = t646;
    *(uint8_t*)0x7fff001fef3a = t647;
    *(uint8_t*)0x7fff001fef39 = t648;
    *(uint64_t*)0x7fff001fef38 = v6187;

    // 0x140730501: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t649;
    *(uint8_t*)0x7fff001fefb6 = t650;
    *(uint8_t*)0x7fff001fefb5 = t651;
    *(uint8_t*)0x7fff001fefb4 = t652;
    *(uint8_t*)0x7fff001fefb3 = t653;
    *(uint8_t*)0x7fff001fefb2 = t654;
    *(uint8_t*)0x7fff001fefb1 = t655;
    *(uint64_t*)0x7fff001fefb0 = v6257;

    // 0x14073051d: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t656;
    *(uint8_t*)0x7fff001fefde = t657;
    *(uint8_t*)0x7fff001fefdd = t658;
    *(uint8_t*)0x7fff001fefdc = t659;
    *(uint8_t*)0x7fff001fefdb = t660;
    *(uint8_t*)0x7fff001fefda = t661;
    *(uint8_t*)0x7fff001fefd9 = t662;
    *(uint64_t*)0x7fff001fefd8 = v6286;

    // 0x1415eb923: push rbp
    *(uint8_t*)0x7fff001fee37 = t663;
    *(uint8_t*)0x7fff001fee36 = t664;
    *(uint8_t*)0x7fff001fee35 = t665;
    *(uint8_t*)0x7fff001fee34 = t666;
    *(uint8_t*)0x7fff001fee33 = t667;
    *(uint8_t*)0x7fff001fee32 = t668;
    *(uint8_t*)0x7fff001fee31 = t669;
    *(uint64_t*)0x7fff001fee30 = v6393;

    // 0x1415eb94f: cmp r14, rax
    *(bytes<0>*)<sym> = t670;

    // 0x1415eb956: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6448;

    // 0x1415eb969: cmp r14, rax
    *(bytes<0>*)<sym> = t671;

    // 0x1415eb9ae: cmp r14, rdi
    *(bytes<0>*)<sym> = t672;

    // 0x1415eb9b1: setb byte ptr [rbp - 2]
    *(uint8_t*)0x7fff001fee2e = t673;
    *(uint8_t*)0x7fff001fee2e = t673;

    // 0x1415eb9c1: cmp r14, rdi
    *(bytes<0>*)<sym> = t674;

    // 0x1415eb9fa: cmp r14, rdi
    *(bytes<0>*)<sym> = t675;

    // 0x1415eba30: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t676;
    *(uint8_t*)0x7fff001fedde = t677;
    *(uint8_t*)0x7fff001feddd = t678;
    *(uint8_t*)0x7fff001feddc = t679;
    *(uint8_t*)0x7fff001feddb = t680;
    *(uint8_t*)0x7fff001fedda = t681;
    *(uint8_t*)0x7fff001fedd9 = t682;
    *(uint64_t*)0x7fff001fedd8 = v6680;

    // 0x1415eba4c: mov qword ptr [rbp - 0xd8], r12
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xee;
    *(uint64_t*)0x7fff001fed58 = v5928;

    // 0x1415eba69: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t683;
    *(uint8_t*)0x7fff001fee1e = t684;
    *(uint8_t*)0x7fff001fee1d = t685;
    *(uint8_t*)0x7fff001fee1c = t686;
    *(uint8_t*)0x7fff001fee1b = t687;
    *(uint8_t*)0x7fff001fee1a = t688;
    *(uint8_t*)0x7fff001fee19 = t689;
    *(uint64_t*)0x7fff001fee18 = v6743;

    // 0x1415eba9d: mov qword ptr [rbp - 0x180], rdi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x1;
    *(uint8_t*)0x7fff001fecb3 = 0x40;
    *(uint8_t*)0x7fff001fecb2 = 0x0;
    *(uint8_t*)0x7fff001fecb1 = 0x3d;
    *(uint64_t*)0x7fff001fecb0 = v6708;

    // 0x1415ebace: mov qword ptr [rbp - 0x170], r10
    *(uint8_t*)0x7fff001fecc7 = t690;
    *(uint8_t*)0x7fff001fecc6 = t691;
    *(uint8_t*)0x7fff001fecc5 = t692;
    *(uint8_t*)0x7fff001fecc4 = t693;
    *(uint8_t*)0x7fff001fecc3 = t694;
    *(uint8_t*)0x7fff001fecc2 = t695;
    *(uint8_t*)0x7fff001fecc1 = t696;
    *(uint64_t*)0x7fff001fecc0 = v6879;

    // 0x1415ebaff: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v6522;

    // 0x1415ebb5b: mov qword ptr [rbp - 0x178], rdi
    *(uint8_t*)0x7fff001fecbf = t697;
    *(uint8_t*)0x7fff001fecbe = t698;
    *(uint8_t*)0x7fff001fecbd = t699;
    *(uint8_t*)0x7fff001fecbc = t700;
    *(uint8_t*)0x7fff001fecbb = t701;
    *(uint8_t*)0x7fff001fecba = t702;
    *(uint8_t*)0x7fff001fecb9 = t703;
    *(uint64_t*)0x7fff001fecb8 = v7045;

    // 0x1415ebbb4: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6596;

    // 0x1415ebbf2: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6615;

    // 0x1415ebc28: mov qword ptr [rbp - 0x160], r8
    *(uint8_t*)0x7fff001fecd7 = t704;
    *(uint8_t*)0x7fff001fecd6 = t705;
    *(uint8_t*)0x7fff001fecd5 = t706;
    *(uint8_t*)0x7fff001fecd4 = t707;
    *(uint8_t*)0x7fff001fecd3 = t708;
    *(uint8_t*)0x7fff001fecd2 = t709;
    *(uint8_t*)0x7fff001fecd1 = t710;
    *(uint64_t*)0x7fff001fecd0 = v7276;

    // 0x1415ebc75: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v7368;

    // 0x1415ebcb2: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7310;

    // 0x1415ebd02: mov qword ptr [rbp - 0x130], rdi
    *(uint8_t*)0x7fff001fed07 = t711;
    *(uint8_t*)0x7fff001fed06 = t712;
    *(uint8_t*)0x7fff001fed05 = t713;
    *(uint8_t*)0x7fff001fed04 = t714;
    *(uint8_t*)0x7fff001fed03 = t715;
    *(uint8_t*)0x7fff001fed02 = t716;
    *(uint8_t*)0x7fff001fed01 = t717;
    *(uint64_t*)0x7fff001fed00 = v7532;

    // 0x1415ebd13: mov qword ptr [rbp - 0x68], r13
    *(uint64_t*)0x7fff001fedc8 = v6480;

    // 0x1415ebd1d: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t718;
    *(uint8_t*)0x7fff001fedc6 = t719;
    *(uint8_t*)0x7fff001fedc5 = t720;
    *(uint8_t*)0x7fff001fedc4 = t721;
    *(uint8_t*)0x7fff001fedc3 = t722;
    *(uint8_t*)0x7fff001fedc2 = t723;
    *(uint8_t*)0x7fff001fedc1 = t724;
    *(uint64_t*)0x7fff001fedc0 = v7571;

    // 0x1415ebd28: mov qword ptr [rbp - 0x58], r9
    *(uint8_t*)0x7fff001feddf = t725;
    *(uint8_t*)0x7fff001fedde = t726;
    *(uint8_t*)0x7fff001feddd = t727;
    *(uint8_t*)0x7fff001feddc = t728;
    *(uint8_t*)0x7fff001feddb = t729;
    *(uint8_t*)0x7fff001fedda = t730;
    *(uint8_t*)0x7fff001fedd9 = t731;
    *(uint64_t*)0x7fff001fedd8 = v7592;

    // 0x1415ebd39: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = t732;
    *(uint8_t*)0x7fff001fecfe = t733;
    *(uint8_t*)0x7fff001fecfd = t734;
    *(uint8_t*)0x7fff001fecfc = t735;
    *(uint8_t*)0x7fff001fecfb = t736;
    *(uint8_t*)0x7fff001fecfa = t737;
    *(uint8_t*)0x7fff001fecf9 = t738;
    *(uint64_t*)0x7fff001fecf8 = v7612;

    // 0x1415ebd50: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t739;
    *(uint8_t*)0x7fff001fee16 = t740;
    *(uint8_t*)0x7fff001fee15 = t741;
    *(uint8_t*)0x7fff001fee14 = t742;
    *(uint8_t*)0x7fff001fee13 = t743;
    *(uint8_t*)0x7fff001fee12 = t744;
    *(uint8_t*)0x7fff001fee11 = t745;
    *(uint64_t*)0x7fff001fee10 = v7640;

    // 0x1415ebd5f: mov qword ptr [rbp - 0x148], rax
    *(uint8_t*)0x7fff001fecef = t746;
    *(uint8_t*)0x7fff001fecee = t747;
    *(uint8_t*)0x7fff001feced = t748;
    *(uint8_t*)0x7fff001fecec = t749;
    *(uint8_t*)0x7fff001feceb = t750;
    *(uint8_t*)0x7fff001fecea = t751;
    *(uint8_t*)0x7fff001fece9 = t752;
    *(uint64_t*)0x7fff001fece8 = v7661;

    // 0x1415ebd7b: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t753;
    *(uint8_t*)0x7fff001fee1e = t754;
    *(uint8_t*)0x7fff001fee1d = t755;
    *(uint8_t*)0x7fff001fee1c = t756;
    *(uint8_t*)0x7fff001fee1b = t757;
    *(uint8_t*)0x7fff001fee1a = t758;
    *(uint8_t*)0x7fff001fee19 = t759;
    *(uint64_t*)0x7fff001fee18 = v7703;

    // 0x1415ebdc3: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xe6297234013733d3;

    // 0x1415ebdd3: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7808;

    // 0x1415ebe8a: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v8017;

    // 0x1415ebe8e: mov ecx, r14d
    *(bytes<0>*)<sym> = t760;

    // 0x1415ebe95: and ecx, edi
    *(bytes<0>*)<sym> = t761;

    // 0x1415ebe97: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t762;
    *(uint8_t*)0x7fff001fedb6 = t763;
    *(uint8_t*)0x7fff001fedb5 = t764;
    *(uint8_t*)0x7fff001fedb4 = t765;
    *(uint8_t*)0x7fff001fedb3 = t766;
    *(uint8_t*)0x7fff001fedb2 = t767;
    *(uint8_t*)0x7fff001fedb1 = t768;
    *(uint64_t*)0x7fff001fedb0 = v8038;

    // 0x1415ebec0: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t769;
    *(uint8_t*)0x7fff001feda6 = t770;
    *(uint8_t*)0x7fff001feda5 = t771;
    *(uint8_t*)0x7fff001feda4 = t772;
    *(uint8_t*)0x7fff001feda3 = t773;
    *(uint8_t*)0x7fff001feda2 = t774;
    *(uint8_t*)0x7fff001feda1 = t775;
    *(uint64_t*)0x7fff001feda0 = v7828;

    // 0x1415ebee2: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = t776;
    *(uint8_t*)0x7fff001fed56 = t777;
    *(uint8_t*)0x7fff001fed55 = t778;
    *(uint8_t*)0x7fff001fed54 = t779;
    *(uint8_t*)0x7fff001fed53 = t780;
    *(uint8_t*)0x7fff001fed52 = t781;
    *(uint8_t*)0x7fff001fed51 = t782;
    *(uint64_t*)0x7fff001fed50 = v8130;

    // 0x1415ebeed: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t783;
    *(uint8_t*)0x7fff001fed86 = t784;
    *(uint8_t*)0x7fff001fed85 = t785;
    *(uint8_t*)0x7fff001fed84 = t786;
    *(uint8_t*)0x7fff001fed83 = t787;
    *(uint8_t*)0x7fff001fed82 = t788;
    *(uint8_t*)0x7fff001fed81 = t789;
    *(uint64_t*)0x7fff001fed80 = v8143;

    // 0x1415ebef8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t790;
    *(uint8_t*)0x7fff001fee0e = t791;
    *(uint8_t*)0x7fff001fee0d = t792;
    *(uint8_t*)0x7fff001fee0c = t793;
    *(uint8_t*)0x7fff001fee0b = t794;
    *(uint8_t*)0x7fff001fee0a = t795;
    *(uint8_t*)0x7fff001fee09 = t796;
    *(uint64_t*)0x7fff001fee08 = v8156;

    // 0x1415ebf00: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t797;
    *(uint8_t*)0x7fff001fedfe = t798;
    *(uint8_t*)0x7fff001fedfd = t799;
    *(uint8_t*)0x7fff001fedfc = t800;
    *(uint8_t*)0x7fff001fedfb = t801;
    *(uint8_t*)0x7fff001fedfa = t802;
    *(uint8_t*)0x7fff001fedf9 = t803;
    *(uint64_t*)0x7fff001fedf8 = v8169;

    // 0x1415ebf0b: mov qword ptr [rbp - 0x128], rcx
    *(uint8_t*)0x7fff001fed0f = t804;
    *(uint8_t*)0x7fff001fed0e = t805;
    *(uint8_t*)0x7fff001fed0d = t806;
    *(uint8_t*)0x7fff001fed0c = t807;
    *(uint8_t*)0x7fff001fed0b = t808;
    *(uint8_t*)0x7fff001fed0a = t809;
    *(uint8_t*)0x7fff001fed09 = t810;
    *(uint64_t*)0x7fff001fed08 = v8182;

    // 0x1415ebf19: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t811;
    *(uint8_t*)0x7fff001fede6 = t812;
    *(uint8_t*)0x7fff001fede5 = t813;
    *(uint8_t*)0x7fff001fede4 = t814;
    *(uint8_t*)0x7fff001fede3 = t815;
    *(uint8_t*)0x7fff001fede2 = t816;
    *(uint8_t*)0x7fff001fede1 = t817;
    *(uint64_t*)0x7fff001fede0 = v8195;

    // 0x1415ebf24: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t818;
    *(uint8_t*)0x7fff001fedbe = t819;
    *(uint8_t*)0x7fff001fedbd = t820;
    *(uint8_t*)0x7fff001fedbc = t821;
    *(uint8_t*)0x7fff001fedbb = t822;
    *(uint8_t*)0x7fff001fedba = t823;
    *(uint8_t*)0x7fff001fedb9 = t824;
    *(uint64_t*)0x7fff001fedb8 = v8208;

    // 0x1415ebf2f: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t825;
    *(uint8_t*)0x7fff001fed7e = t826;
    *(uint8_t*)0x7fff001fed7d = t827;
    *(uint8_t*)0x7fff001fed7c = t828;
    *(uint8_t*)0x7fff001fed7b = t829;
    *(uint8_t*)0x7fff001fed7a = t830;
    *(uint8_t*)0x7fff001fed79 = t831;
    *(uint64_t*)0x7fff001fed78 = v8221;

    // 0x1415ebf3d: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t832;
    *(uint8_t*)0x7fff001fed6e = t833;
    *(uint8_t*)0x7fff001fed6d = t834;
    *(uint8_t*)0x7fff001fed6c = t835;
    *(uint8_t*)0x7fff001fed6b = t836;
    *(uint8_t*)0x7fff001fed6a = t837;
    *(uint8_t*)0x7fff001fed69 = t838;
    *(uint64_t*)0x7fff001fed68 = v8234;

    // 0x1415ebf4b: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = t839;
    *(uint8_t*)0x7fff001fed76 = t840;
    *(uint8_t*)0x7fff001fed75 = t841;
    *(uint8_t*)0x7fff001fed74 = t842;
    *(uint8_t*)0x7fff001fed73 = t843;
    *(uint8_t*)0x7fff001fed72 = t844;
    *(uint8_t*)0x7fff001fed71 = t845;
    *(uint64_t*)0x7fff001fed70 = v8247;

    // 0x1415ebf5c: mov qword ptr [rcx + r11], r15
    *(uint8_t*)0x7fff001fecaf = t846;
    *(uint8_t*)0x7fff001fecae = t847;
    *(uint8_t*)0x7fff001fecad = t848;
    *(uint8_t*)0x7fff001fecac = t849;
    *(uint8_t*)0x7fff001fecab = t850;
    *(uint8_t*)0x7fff001fecaa = t851;
    *(uint8_t*)0x7fff001feca9 = t852;
    *(uint64_t*)0x7fff001feca8 = v7693;

    // 0x1415ebf77: cmp r12, rax
    *(bytes<0>*)<sym> = t853;

    // 0x1415ebf91: movzx eax, dil
    *(bytes<0>*)<sym> = t854;
    *(bytes<0>*)<sym> = t855;

    // 0x1415ebf95: and ecx, eax
    *(bytes<0>*)<sym> = t856;

    // 0x1415ebf9a: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t857;
    *(uint8_t*)0x7fff001fee1e = t858;
    *(uint8_t*)0x7fff001fee1d = t859;
    *(uint8_t*)0x7fff001fee1c = t860;
    *(uint8_t*)0x7fff001fee1b = t861;
    *(uint8_t*)0x7fff001fee1a = t862;
    *(uint8_t*)0x7fff001fee19 = t863;
    *(uint64_t*)0x7fff001fee18 = v8323;

    // 0x1415ebfca: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = t864;
    *(uint8_t*)0x7fff001fecde = t865;
    *(uint8_t*)0x7fff001fecdd = t866;
    *(uint8_t*)0x7fff001fecdc = t867;
    *(uint8_t*)0x7fff001fecdb = t868;
    *(uint8_t*)0x7fff001fecda = t869;
    *(uint8_t*)0x7fff001fecd9 = t870;
    *(uint64_t*)0x7fff001fecd8 = v8392;

    // 0x1415ec089: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0x62;
    *(uint8_t*)0x7fff001fed16 = 0x32;
    *(uint8_t*)0x7fff001fed15 = 0x21;
    *(uint8_t*)0x7fff001fed14 = 0xbb;
    *(uint8_t*)0x7fff001fed13 = 0xcd;
    *(uint8_t*)0x7fff001fed12 = 0x2f;
    *(uint8_t*)0x7fff001fed11 = 0x7e;
    *(uint64_t*)0x7fff001fed10 = v8605;

    // 0x1415ec0a7: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0xa;
    *(uint8_t*)0x7fff001fed1e = 0x4a;
    *(uint8_t*)0x7fff001fed1d = 0x52;
    *(uint8_t*)0x7fff001fed1c = 0xe1;
    *(uint8_t*)0x7fff001fed1b = 0x10;
    *(uint8_t*)0x7fff001fed1a = 0xf6;
    *(uint8_t*)0x7fff001fed19 = 0x50;
    *(uint64_t*)0x7fff001fed18 = v8645;

    // 0x1415ec0ae: mov ecx, r14d
    *(bytes<0>*)<sym> = t760;

    // 0x1415ec0c5: movzx ecx, cl
    *(bytes<0>*)<sym> = t871;
    *(bytes<0>*)<sym> = t872;

    // 0x1415ec0c8: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t873;
    *(uint8_t*)0x7fff001fedee = t874;
    *(uint8_t*)0x7fff001feded = t875;
    *(uint8_t*)0x7fff001fedec = t876;
    *(uint8_t*)0x7fff001fedeb = t877;
    *(uint8_t*)0x7fff001fedea = t878;
    *(uint8_t*)0x7fff001fede9 = t879;
    *(uint64_t*)0x7fff001fede8 = v8687;

    // 0x1415ec11a: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x94;
    *(uint8_t*)0x7fff001fed26 = 0xde;
    *(uint8_t*)0x7fff001fed25 = 0xde;
    *(uint8_t*)0x7fff001fed24 = 0x96;
    *(uint8_t*)0x7fff001fed23 = 0x72;
    *(uint8_t*)0x7fff001fed22 = 0x37;
    *(uint8_t*)0x7fff001fed21 = 0x8b;
    *(uint64_t*)0x7fff001fed20 = v8789;

    // 0x1415ec155: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8853;

    // 0x1415ec163: mov qword ptr [rbp - 0x150], r10
    *(uint8_t*)0x7fff001fece7 = 0xf6;
    *(uint8_t*)0x7fff001fece6 = 0x97;
    *(uint8_t*)0x7fff001fece5 = 0x4a;
    *(uint8_t*)0x7fff001fece4 = 0x32;
    *(uint8_t*)0x7fff001fece3 = 0xb7;
    *(uint8_t*)0x7fff001fece2 = 0xb3;
    *(uint8_t*)0x7fff001fece1 = 0x7b;
    *(uint64_t*)0x7fff001fece0 = v8884;

    // 0x1415ec22b: mov esi, r13d
    *(bytes<0>*)<sym> = t880;

    // 0x1415ec232: mov byte ptr [rbp - 1], sil
    *(uint8_t*)0x7fff001fee2f = t881;
    *(uint8_t*)0x7fff001fee2f = t881;

    // 0x1415ec236: mov r8d, r13d
    *(bytes<0>*)<sym> = t880;

    // 0x1415ec254: movzx r8d, r8b
    *(bytes<0>*)<sym> = t882;
    *(bytes<0>*)<sym> = t883;

    // 0x1415ec258: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = t884;
    *(uint8_t*)0x7fff001fee26 = t885;
    *(uint8_t*)0x7fff001fee25 = t886;
    *(uint8_t*)0x7fff001fee24 = t887;
    *(uint8_t*)0x7fff001fee23 = t888;
    *(uint8_t*)0x7fff001fee22 = t889;
    *(uint8_t*)0x7fff001fee21 = t890;
    *(uint64_t*)0x7fff001fee20 = v9169;

    // 0x1415ec2a2: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xf59dc168e6760cf2;

    // 0x1415ec2c2: mov qword ptr [rbp - 0x108], r12
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v8312;

    // 0x1415ec2eb: mov qword ptr [rbp - 0x140], r14
    *(uint8_t*)0x7fff001fecf7 = 0xbe;
    *(uint8_t*)0x7fff001fecf6 = 0xc7;
    *(uint8_t*)0x7fff001fecf5 = 0x43;
    *(uint8_t*)0x7fff001fecf4 = 0x9e;
    *(uint8_t*)0x7fff001fecf3 = 0x46;
    *(uint8_t*)0x7fff001fecf2 = 0x4d;
    *(uint8_t*)0x7fff001fecf1 = 0x46;
    *(uint64_t*)0x7fff001fecf0 = v9345;

    // 0x1415ec325: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v9276;

    // 0x1415ec333: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = t891;
    *(uint8_t*)0x7fff001fed66 = t892;
    *(uint8_t*)0x7fff001fed65 = t893;
    *(uint8_t*)0x7fff001fed64 = t894;
    *(uint8_t*)0x7fff001fed63 = t895;
    *(uint8_t*)0x7fff001fed62 = t896;
    *(uint8_t*)0x7fff001fed61 = t897;
    *(uint64_t*)0x7fff001fed60 = v9448;

    // 0x1415ec33a: mov ecx, r13d
    *(bytes<0>*)<sym> = t880;

    // 0x1415ec36c: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = t898;
    *(uint8_t*)0x7fff001fed36 = t899;
    *(uint8_t*)0x7fff001fed35 = t900;
    *(uint8_t*)0x7fff001fed34 = t901;
    *(uint8_t*)0x7fff001fed33 = t902;
    *(uint8_t*)0x7fff001fed32 = t903;
    *(uint8_t*)0x7fff001fed31 = t904;
    *(uint64_t*)0x7fff001fed30 = v9520;

    // 0x1415ec37a: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t905;
    *(uint8_t*)0x7fff001fee06 = t906;
    *(uint8_t*)0x7fff001fee05 = t907;
    *(uint8_t*)0x7fff001fee04 = t908;
    *(uint8_t*)0x7fff001fee03 = t909;
    *(uint8_t*)0x7fff001fee02 = t910;
    *(uint8_t*)0x7fff001fee01 = t911;
    *(uint64_t*)0x7fff001fee00 = v9540;

    // 0x1415ec3a1: mov ecx, r13d
    *(bytes<0>*)<sym> = t880;

    // 0x1415ec3a4: mov qword ptr [rbp - 0xa8], r13
    *(uint8_t*)0x7fff001fed8f = t912;
    *(uint8_t*)0x7fff001fed8e = t913;
    *(uint8_t*)0x7fff001fed8d = t914;
    *(uint8_t*)0x7fff001fed8c = t915;
    *(uint8_t*)0x7fff001fed8b = t916;
    *(uint8_t*)0x7fff001fed8a = t917;
    *(uint8_t*)0x7fff001fed89 = t918;
    *(uint64_t*)0x7fff001fed88 = v9119;

    // 0x1415ec3d4: mov ecx, r13d
    *(bytes<0>*)<sym> = t880;

    // 0x1415ec412: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t919;
    *(uint8_t*)0x7fff001fed86 = t920;
    *(uint8_t*)0x7fff001fed85 = t921;
    *(uint8_t*)0x7fff001fed84 = t922;
    *(uint8_t*)0x7fff001fed83 = t923;
    *(uint8_t*)0x7fff001fed82 = t924;
    *(uint8_t*)0x7fff001fed81 = t925;
    *(uint64_t*)0x7fff001fed80 = v9802;

    // 0x1415ec44d: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v9856;

    // 0x1415ec4a8: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec4b1: cmp r8d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec4bc: mov qword ptr [rbp - 0x20], r9
    *(uint64_t*)0x7fff001fee10 = v10022;

    // 0x1415ec4ee: cmp r10, rdi
    *(bytes<0>*)<sym> = v9889;

    // 0x1415ec4f4: cmp rcx, rdi
    *(bytes<0>*)<sym> = v9965;

    // 0x1415ec549: cmp ebx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec54f: test edx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec55e: test ecx, 0xfffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec56a: cmp esi, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec5c6: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0xf8;
    *(uint8_t*)0x7fff001fed3e = 0xd9;
    *(uint8_t*)0x7fff001fed3d = 0x66;
    *(uint8_t*)0x7fff001fed3c = 0xa1;
    *(uint8_t*)0x7fff001fed3b = 0x14;
    *(uint8_t*)0x7fff001fed3a = 0xde;
    *(uint8_t*)0x7fff001fed39 = 0xe5;
    *(uint64_t*)0x7fff001fed38 = v10450;

    // 0x1415ec5e2: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t926;
    *(uint8_t*)0x7fff001fee0e = t927;
    *(uint8_t*)0x7fff001fee0d = t928;
    *(uint8_t*)0x7fff001fee0c = t929;
    *(uint8_t*)0x7fff001fee0b = t930;
    *(uint8_t*)0x7fff001fee0a = t931;
    *(uint8_t*)0x7fff001fee09 = t932;
    *(uint64_t*)0x7fff001fee08 = v10496;

    // 0x1415ec655: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = t933;
    *(uint8_t*)0x7fff001fed4e = t934;
    *(uint8_t*)0x7fff001fed4d = t935;
    *(uint8_t*)0x7fff001fed4c = t936;
    *(uint8_t*)0x7fff001fed4b = t937;
    *(uint8_t*)0x7fff001fed4a = t938;
    *(uint8_t*)0x7fff001fed49 = t939;
    *(uint64_t*)0x7fff001fed48 = v10627;

    // 0x1415ec666: mov esi, eax
    *(bytes<0>*)<sym> = t940;

    // 0x1415ec675: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t941;
    *(uint8_t*)0x7fff001fedae = t942;
    *(uint8_t*)0x7fff001fedad = t943;
    *(uint8_t*)0x7fff001fedac = t944;
    *(uint8_t*)0x7fff001fedab = t945;
    *(uint8_t*)0x7fff001fedaa = t946;
    *(uint8_t*)0x7fff001feda9 = t947;
    *(uint64_t*)0x7fff001feda8 = v10678;

    // 0x1415ec684: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t948;
    *(uint8_t*)0x7fff001fee16 = t949;
    *(uint8_t*)0x7fff001fee15 = t950;
    *(uint8_t*)0x7fff001fee14 = t951;
    *(uint8_t*)0x7fff001fee13 = t877;
    *(uint8_t*)0x7fff001fee12 = t878;
    *(uint8_t*)0x7fff001fee11 = t879;
    *(uint64_t*)0x7fff001fee10 = v10695;

    // 0x1415ec695: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v10715;

    // 0x1415ec6bb: cmp r14, r10
    *(bytes<0>*)<sym> = v10559;

    // 0x1415ec6cc: cmp r11, r10
    *(bytes<0>*)<sym> = v10616;

    // 0x1415ec6ef: cmp rdx, qword ptr [rbp - 0xf0]
    *(bytes<0>*)<sym> = v10735;

    // 0x1415ec6f6: adc ebx, r12d
    *(bytes<0>*)<sym> = t952;

    // 0x1415ec708: cmp rdx, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ec77a: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t953;
    *(uint8_t*)0x7fff001fee0e = t954;
    *(uint8_t*)0x7fff001fee0d = t955;
    *(uint8_t*)0x7fff001fee0c = t956;
    *(uint8_t*)0x7fff001fee0b = t957;
    *(uint8_t*)0x7fff001fee0a = t958;
    *(uint8_t*)0x7fff001fee09 = t959;
    *(uint64_t*)0x7fff001fee08 = v11077;

    // 0x1415ec7b7: mov qword ptr [rbp - 0x90], rcx
    *(uint8_t*)0x7fff001feda7 = t960;
    *(uint8_t*)0x7fff001feda6 = t961;
    *(uint8_t*)0x7fff001feda5 = t962;
    *(uint8_t*)0x7fff001feda4 = t963;
    *(uint8_t*)0x7fff001feda3 = t964;
    *(uint8_t*)0x7fff001feda2 = t965;
    *(uint8_t*)0x7fff001feda1 = t966;
    *(uint64_t*)0x7fff001feda0 = v11133;

    // 0x1415ec80a: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t967;
    *(uint8_t*)0x7fff001fedc6 = t968;
    *(uint8_t*)0x7fff001fedc5 = t969;
    *(uint8_t*)0x7fff001fedc4 = t970;
    *(uint8_t*)0x7fff001fedc3 = t888;
    *(uint8_t*)0x7fff001fedc2 = t889;
    *(uint8_t*)0x7fff001fedc1 = t890;
    *(uint64_t*)0x7fff001fedc0 = v11243;

    // 0x1415ec815: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t971;
    *(uint8_t*)0x7fff001fedfe = t972;
    *(uint8_t*)0x7fff001fedfd = t973;
    *(uint8_t*)0x7fff001fedfc = t974;
    *(uint8_t*)0x7fff001fedfb = t975;
    *(uint8_t*)0x7fff001fedfa = t976;
    *(uint8_t*)0x7fff001fedf9 = t977;
    *(uint64_t*)0x7fff001fedf8 = v11265;

    // 0x1415ec83a: movzx ecx, byte ptr [rbp - 1]
    *(bytes<0>*)<sym> = t881;
    *(bytes<0>*)<sym> = t978;

    // 0x1415ec83e: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t979;
    *(uint8_t*)0x7fff001fedce = t980;
    *(uint8_t*)0x7fff001fedcd = t981;
    *(uint8_t*)0x7fff001fedcc = t982;
    *(uint8_t*)0x7fff001fedcb = t983;
    *(uint8_t*)0x7fff001fedca = t984;
    *(uint8_t*)0x7fff001fedc9 = t985;
    *(uint64_t*)0x7fff001fedc8 = v11316;

    // 0x1415ec842: and ecx, 1
    *(bytes<0>*)<sym> = t986;

    // 0x1415ec876: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t987;
    *(uint8_t*)0x7fff001fee06 = t988;
    *(uint8_t*)0x7fff001fee05 = t989;
    *(uint8_t*)0x7fff001fee04 = t990;
    *(uint8_t*)0x7fff001fee03 = t991;
    *(uint8_t*)0x7fff001fee02 = t992;
    *(uint8_t*)0x7fff001fee01 = t993;
    *(uint64_t*)0x7fff001fee00 = v11392;

    // 0x1415ec8c7: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t994;
    *(uint8_t*)0x7fff001fede6 = t995;
    *(uint8_t*)0x7fff001fede5 = t996;
    *(uint8_t*)0x7fff001fede4 = t997;
    *(uint8_t*)0x7fff001fede3 = t998;
    *(uint8_t*)0x7fff001fede2 = t999;
    *(uint8_t*)0x7fff001fede1 = t1000;
    *(uint64_t*)0x7fff001fede0 = v11466;

    // 0x1415ec8cb: mov ecx, esi
    *(bytes<0>*)<sym> = t1001;

    // 0x1415ec90f: or r13d, edx
    *(bytes<0>*)<sym> = t1002;

    // 0x1415ec912: cmp rdi, rax
    *(bytes<0>*)<sym> = v11547;

    // 0x1415ec915: adc r12d, edx
    *(bytes<0>*)<sym> = t1003;

    // 0x1415ec91b: cmp rdi, r10
    *(bytes<0>*)<sym> = v11547;

    // 0x1415ec91e: sbb r12d, r13d
    *(bytes<0>*)<sym> = t1004;

    // 0x1415ec9ce: mov qword ptr [rbp - 0x58], r10
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v11829;

    // 0x1415ec9da: movzx ecx, cl
    *(bytes<0>*)<sym> = t1005;
    *(bytes<0>*)<sym> = t1006;

    // 0x1415ec9e7: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t1007;
    *(uint8_t*)0x7fff001fedbe = t1008;
    *(uint8_t*)0x7fff001fedbd = t1009;
    *(uint8_t*)0x7fff001fedbc = t1010;
    *(uint8_t*)0x7fff001fedbb = t1011;
    *(uint8_t*)0x7fff001fedba = t1012;
    *(uint8_t*)0x7fff001fedb9 = t1013;
    *(uint64_t*)0x7fff001fedb8 = v11873;

    // 0x1415eca19: mov qword ptr [rbp - 0x50], rsi
    *(uint8_t*)0x7fff001fede7 = t1014;
    *(uint8_t*)0x7fff001fede6 = t1015;
    *(uint8_t*)0x7fff001fede5 = t1016;
    *(uint8_t*)0x7fff001fede4 = t1017;
    *(uint8_t*)0x7fff001fede3 = t1018;
    *(uint8_t*)0x7fff001fede2 = t1019;
    *(uint8_t*)0x7fff001fede1 = t1020;
    *(uint64_t*)0x7fff001fede0 = v11911;

    // 0x1415eca56: mov qword ptr [rbp - 0xb8], r8
    *(uint8_t*)0x7fff001fed7f = t1021;
    *(uint8_t*)0x7fff001fed7e = t1022;
    *(uint8_t*)0x7fff001fed7d = t1023;
    *(uint8_t*)0x7fff001fed7c = t1024;
    *(uint8_t*)0x7fff001fed7b = t1025;
    *(uint8_t*)0x7fff001fed7a = t1026;
    *(uint8_t*)0x7fff001fed79 = t1027;
    *(uint64_t*)0x7fff001fed78 = v11988;

    // 0x1415eca67: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t1028;
    *(uint8_t*)0x7fff001fed76 = t1029;
    *(uint8_t*)0x7fff001fed75 = t1030;
    *(uint8_t*)0x7fff001fed74 = t1031;
    *(uint8_t*)0x7fff001fed73 = t1032;
    *(uint8_t*)0x7fff001fed72 = t1033;
    *(uint8_t*)0x7fff001fed71 = t1034;
    *(uint64_t*)0x7fff001fed70 = v12009;

    // 0x1415ecace: cmp r10d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecad7: cmp edi, r10d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecaf5: mov qword ptr [rcx + rdx], r10
    *(uint8_t*)0x7fff001ff00f = t1035;
    *(uint8_t*)0x7fff001ff00e = t1036;
    *(uint8_t*)0x7fff001ff00d = t1037;
    *(uint8_t*)0x7fff001ff00c = t1038;
    *(uint8_t*)0x7fff001ff00b = t1039;
    *(uint8_t*)0x7fff001ff00a = t1040;
    *(uint8_t*)0x7fff001ff009 = t1041;
    *(uint64_t*)0x7fff001ff008 = v12179;

    // 0x1415ecb3d: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb43: test r11d, 0x3fffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb54: cmp edx, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1415ecb64: mov qword ptr [rcx], rdx
    *(uint8_t*)0x7fff001fee47 = t1042;
    *(uint8_t*)0x7fff001fee46 = t1043;
    *(uint8_t*)0x7fff001fee45 = t1044;
    *(uint8_t*)0x7fff001fee44 = t1045;
    *(uint8_t*)0x7fff001fee43 = t1046;
    *(uint8_t*)0x7fff001fee42 = t1047;
    *(uint8_t*)0x7fff001fee41 = t1048;
    *(uint64_t*)0x7fff001fee40 = v12336;

    // 0x1415ecb6e: mov qword ptr [rcx + 8], rdx
    *(uint8_t*)0x7fff001fee4f = t1049;
    *(uint8_t*)0x7fff001fee4e = t1050;
    *(uint8_t*)0x7fff001fee4d = t1051;
    *(uint8_t*)0x7fff001fee4c = t1052;
    *(uint8_t*)0x7fff001fee4b = t1053;
    *(uint8_t*)0x7fff001fee4a = t1054;
    *(uint8_t*)0x7fff001fee49 = t1055;
    *(uint64_t*)0x7fff001fee48 = v12349;

    // 0x1415ecb76: mov qword ptr [rcx + 0x30], rdx
    *(uint8_t*)0x7fff001fee77 = t1056;
    *(uint8_t*)0x7fff001fee76 = t1057;
    *(uint8_t*)0x7fff001fee75 = t1058;
    *(uint8_t*)0x7fff001fee74 = t1059;
    *(uint8_t*)0x7fff001fee73 = t1060;
    *(uint8_t*)0x7fff001fee72 = t1061;
    *(uint8_t*)0x7fff001fee71 = t1062;
    *(uint64_t*)0x7fff001fee70 = v12362;

    // 0x1415ecb7e: mov qword ptr [rcx + 0x48], rdx
    *(uint8_t*)0x7fff001fee8f = t1063;
    *(uint8_t*)0x7fff001fee8e = t1064;
    *(uint8_t*)0x7fff001fee8d = t1065;
    *(uint8_t*)0x7fff001fee8c = t1066;
    *(uint8_t*)0x7fff001fee8b = t1067;
    *(uint8_t*)0x7fff001fee8a = t1068;
    *(uint8_t*)0x7fff001fee89 = t1069;
    *(uint64_t*)0x7fff001fee88 = v12375;

    // 0x1415ecb86: mov qword ptr [rcx + 0x50], rdx
    *(uint8_t*)0x7fff001fee97 = t1070;
    *(uint8_t*)0x7fff001fee96 = t1071;
    *(uint8_t*)0x7fff001fee95 = t1072;
    *(uint8_t*)0x7fff001fee94 = t1073;
    *(uint8_t*)0x7fff001fee93 = t1074;
    *(uint8_t*)0x7fff001fee92 = t1075;
    *(uint8_t*)0x7fff001fee91 = t1076;
    *(uint64_t*)0x7fff001fee90 = v12388;

    // 0x1415ecb8a: mov qword ptr [rcx + 0xe8], r15
    *(uint8_t*)0x7fff001fef2f = t1077;
    *(uint8_t*)0x7fff001fef2e = t1078;
    *(uint8_t*)0x7fff001fef2d = t1079;
    *(uint8_t*)0x7fff001fef2c = t1080;
    *(uint8_t*)0x7fff001fef2b = t1081;
    *(uint8_t*)0x7fff001fef2a = t1082;
    *(uint8_t*)0x7fff001fef29 = t1083;
    *(uint64_t*)0x7fff001fef28 = v11700;

    // 0x1415ecb91: mov qword ptr [rcx + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t1084;
    *(uint8_t*)0x7fff001fef36 = t1085;
    *(uint8_t*)0x7fff001fef35 = t1086;
    *(uint8_t*)0x7fff001fef34 = t1087;
    *(uint8_t*)0x7fff001fef33 = t1088;
    *(uint8_t*)0x7fff001fef32 = t1089;
    *(uint8_t*)0x7fff001fef31 = t1090;
    *(uint64_t*)0x7fff001fef30 = v11782;

    // 0x1415ecb9c: mov qword ptr [rcx + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t1091;
    *(uint8_t*)0x7fff001fef46 = t1092;
    *(uint8_t*)0x7fff001fef45 = t1093;
    *(uint8_t*)0x7fff001fef44 = t1094;
    *(uint8_t*)0x7fff001fef43 = t1095;
    *(uint8_t*)0x7fff001fef42 = t1096;
    *(uint8_t*)0x7fff001fef41 = t1097;
    *(uint64_t*)0x7fff001fef40 = v12423;

    // 0x1415ecbaa: mov qword ptr [rcx + 0x120], rdx
    *(uint8_t*)0x7fff001fef67 = t1098;
    *(uint8_t*)0x7fff001fef66 = t1099;
    *(uint8_t*)0x7fff001fef65 = t1100;
    *(uint8_t*)0x7fff001fef64 = t1101;
    *(uint8_t*)0x7fff001fef63 = t1102;
    *(uint8_t*)0x7fff001fef62 = t1103;
    *(uint8_t*)0x7fff001fef61 = t1104;
    *(uint64_t*)0x7fff001fef60 = v12436;

    // 0x1415ecca4: mov qword ptr [r15 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t1105;
    *(uint8_t*)0x7fff001fefb6 = t1106;
    *(uint8_t*)0x7fff001fefb5 = t1107;
    *(uint8_t*)0x7fff001fefb4 = t1108;
    *(uint8_t*)0x7fff001fefb3 = t1109;
    *(uint8_t*)0x7fff001fefb2 = t1110;
    *(uint8_t*)0x7fff001fefb1 = t1111;
    *(uint64_t*)0x7fff001fefb0 = v12779;

    // 0x1415ecd0b: mov qword ptr [r15 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t1112;
    *(uint8_t*)0x7fff001fefde = t1113;
    *(uint8_t*)0x7fff001fefdd = t1114;
    *(uint8_t*)0x7fff001fefdc = t1115;
    *(uint8_t*)0x7fff001fefdb = t1116;
    *(uint8_t*)0x7fff001fefda = t1117;
    *(uint8_t*)0x7fff001fefd9 = t1118;
    *(uint64_t*)0x7fff001fefd8 = v12886;

    // 0x1403e3546: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0x35;
    *(uint64_t*)0x7fff001fee38 = 0x1403e354b;

    // 0x1403e3553: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0x35;
    *(uint64_t*)0x7fff001feff8 = 0x1403e3557;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1119;
    *(uint8_t*)0x7fff001feff6 = t1120;
    *(uint8_t*)0x7fff001feff5 = t1121;
    *(uint8_t*)0x7fff001feff4 = t1122;
    *(uint8_t*)0x7fff001feff3 = t1123;
    *(uint8_t*)0x7fff001feff2 = t1124;
    *(uint8_t*)0x7fff001feff1 = t1125;
    *(uint64_t*)0x7fff001feff0 = v13113;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1126;
    *(uint8_t*)0x7fff001fefee = t1127;
    *(uint8_t*)0x7fff001fefed = t1128;
    *(uint8_t*)0x7fff001fefec = t1129;
    *(uint8_t*)0x7fff001fefeb = t1130;
    *(uint8_t*)0x7fff001fefea = t1131;
    *(uint8_t*)0x7fff001fefe9 = t1132;
    *(uint64_t*)0x7fff001fefe8 = v13121;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1133;
    *(uint8_t*)0x7fff001fefe6 = t1134;
    *(uint8_t*)0x7fff001fefe5 = t1135;
    *(uint8_t*)0x7fff001fefe4 = t1136;
    *(uint8_t*)0x7fff001fefe3 = t1137;
    *(uint8_t*)0x7fff001fefe2 = t1138;
    *(uint8_t*)0x7fff001fefe1 = t1139;
    *(uint64_t*)0x7fff001fefe0 = v13153;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1140;
    *(uint8_t*)0x7fff001fefde = t1141;
    *(uint8_t*)0x7fff001fefdd = t1142;
    *(uint8_t*)0x7fff001fefdc = t1143;
    *(uint8_t*)0x7fff001fefdb = t1144;
    *(uint8_t*)0x7fff001fefda = t1145;
    *(uint8_t*)0x7fff001fefd9 = t1146;
    *(uint64_t*)0x7fff001fefd8 = v13151;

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
    *(uint8_t*)0x0 = t1147;
    *(uint8_t*)0x0 = t1147;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1148;
    *(uint8_t*)0x0 = t1148;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1149;
    *(uint8_t*)0x0 = t1149;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1150;
    *(uint8_t*)0x0 = t1150;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1151;
    *(uint8_t*)0x0 = t1151;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1152;
    *(uint8_t*)0x0 = t1152;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1153;
    *(uint8_t*)0x0 = t1153;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1154;
    *(uint8_t*)0x0 = t1154;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1155;
    *(uint8_t*)0x0 = t1155;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1156;
    *(uint8_t*)0x0 = t1156;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1157;
    *(uint8_t*)0x0 = t1157;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1158;
    *(uint8_t*)0x0 = t1158;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1159;
    *(uint8_t*)0x0 = t1159;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1160;
    *(uint8_t*)0x0 = t1160;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1161;
    *(uint8_t*)0x0 = t1161;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1162;
    *(uint8_t*)0x0 = t1162;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1163;
    *(uint8_t*)0x0 = t1163;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1164;
    *(uint8_t*)0x0 = t1164;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1165;
    *(uint8_t*)0x0 = t1165;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1166;
    *(uint8_t*)0x0 = t1166;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1167;
    *(uint8_t*)0x0 = t1167;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1168;
    *(uint8_t*)0x0 = t1168;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1169;
    *(uint8_t*)0x0 = t1169;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1170;
    *(uint8_t*)0x0 = t1170;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1171;
    *(uint8_t*)0x0 = t1171;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1172;
    *(uint8_t*)0x0 = t1172;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1173;
    *(uint8_t*)0x0 = t1173;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1174;
    *(uint8_t*)0x0 = t1174;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1175;
    *(uint8_t*)0x0 = t1175;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1176;
    *(uint8_t*)0x0 = t1176;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1177;
    *(uint8_t*)0x0 = t1177;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1178;
    *(uint8_t*)0x0 = t1178;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1179;
    *(uint8_t*)0x0 = t1179;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1180;
    *(uint8_t*)0x0 = t1180;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1181;
    *(uint8_t*)0x0 = t1181;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1182;
    *(uint8_t*)0x0 = t1182;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1183;
    *(uint8_t*)0x0 = t1183;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1184;
    *(uint8_t*)0x0 = t1184;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1185;
    *(uint8_t*)0x0 = t1185;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1186;
    *(uint8_t*)0x0 = t1186;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1187;
    *(uint8_t*)0x0 = t1187;
```
