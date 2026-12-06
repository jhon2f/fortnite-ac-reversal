# Devirtualized pseudocode — chain driver_1403f7cd8

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403f7cd8` |
| seed | `0x19cb1cbedd538238` |
| insns_emulated | `1579` |
| expected_insns | `1518` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1404266da` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1394 |
| raw mem_writes | 1730 |
| stmts after lifting | 3124 |
| constant-only writes before fold | 1613 |
| constant-only writes after fold  | 1613 |
| byte-stores coalesced | 173 |
| stmts killed by DCE | 1121 |
| CSE duplicate RHS avoided | 7 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff050
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4220 ^ v4216)
    t2 = (v4222 * v4216)
    t3 = (v4233 >> 0x3c)
    t4 = (v4242 >> 0x20)
    t5 = (v4244 >> (zext<64>(extract<7:0>(v4235)) & 0x3f))
    t6 = (v4251 ^ v4229)
    t7 = (v4267 ^ v4265)
    t8 = (v4269 * v4265)
    t9 = (v4280 >> 0x3c)
   t10 = (v4289 >> 0x20)
   t11 = (v4291 >> (zext<64>(extract<7:0>(v4282)) & 0x3f))
   t12 = (v4258 * v4216)
   t13 = (v4298 ^ v4276)
   t14 = (v4309 * v4265)
   t15 = (v4305 ^ v4316)
   t16 = (v4329 ^ v4327)
   t17 = (v4331 * v4327)
   t18 = (v4342 >> 0x3c)
   t19 = (v4351 >> 0x20)
   t20 = (v4353 >> (zext<64>(extract<7:0>(v4344)) & 0x3f))
   t21 = (v4367 ^ v4320)
   t22 = (v4360 ^ v4338)
   t23 = (v4376 * v4327)
   t24 = (v4383 ^ v4316)
   t25 = (v4394 ^ v4387)
   t26 = (v4403 | v4369)
   t27 = concat(0x0, ((v4549 == 1) ? 0x1 : 0x0))
   t28 = (v4568 ^ v4564)
   t29 = (v4570 * v4564)
   t30 = (v4581 >> 0x3c)
   t31 = (v4590 >> 0x20)
   t32 = (v4592 >> (zext<64>(extract<7:0>(v4583)) & 0x3f))
   t33 = (v4599 ^ v4577)
   t34 = (v4606 * v4564)
   t35 = (v4613 ^ v4316)
   t36 = (v4624 ^ v4617)
   t37 = concat(0x0, ((v4631 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4648)
   t39 = (v4671 ^ v4669)
   t40 = (v4673 * v4669)
   t41 = (v4684 >> 0x3c)
   t42 = (v4693 >> 0x20)
   t43 = (v4695 >> (zext<64>(extract<7:0>(v4686)) & 0x3f))
   t44 = (v4702 ^ v4680)
   t45 = (v4709 * v4669)
   t46 = (v4716 ^ v4316)
   t47 = (v4743 + v4735)
   t48 = (v4745 * v4656)
   t49 = (v4523 - v4799)
   t50 = (v5165 - v4799)
   t51 = (v5167 - v4982)
   t52 = (v5183 + v5175)
   t53 = concat(extract<63:8>(v4656), 0x0)
   t54 = (v5215 ^ v5211)
   t55 = (v5217 * v5211)
   t56 = (v5228 >> 0x3c)
   t57 = (v5237 >> 0x20)
   t58 = (v5239 >> (zext<64>(extract<7:0>(v5230)) & 0x3f))
   t59 = (v5246 ^ v5224)
   t60 = (v5253 * v5211)
   t61 = (v5266 ^ v5264)
   t62 = (v5268 * v5264)
   t63 = (v5279 >> 0x3c)
   t64 = (v5288 >> 0x20)
   t65 = (v5290 >> (zext<64>(extract<7:0>(v5281)) & 0x3f))
   t66 = (v5297 ^ v5275)
   t67 = (v5304 * v5264)
   t68 = (v5260 ^ v5311)
   t69 = (v5322 ^ v5315)
   t70 = (v5333 ^ v5331)
   t71 = (v5335 * v5331)
   t72 = (v5346 >> 0x3c)
   t73 = (v5355 >> 0x20)
   t74 = (v5357 >> (zext<64>(extract<7:0>(v5348)) & 0x3f))
   t75 = (v5364 ^ v5342)
   t76 = (v5371 * v5331)
   t77 = (v5378 ^ v5311)
   t78 = (v5389 ^ v5382)
   t79 = (v5407 + v4799)
   t80 = (v5417 - v5409)
   t81 = (v5391 | v5324)
   t82 = concat(extract<63:8>(v5324), ((v5449 == 1) ? 0x1 : 0x0))
   t83 = (v5455 ^ v5453)
   t84 = (v5457 * v5453)
   t85 = (v5468 >> 0x3c)
   t86 = (v5477 >> 0x20)
   t87 = (v5479 >> (zext<64>(extract<7:0>(v5470)) & 0x3f))
   t88 = (v5486 ^ v5464)
   t89 = (v5493 * v5453)
   t90 = concat(extract<63:8>(v5324), 0x0)
   t91 = (v5500 ^ v5311)
   t92 = concat(0x0, ((v5533 == 1) ? 0x1 : 0x0))
   t93 = (v5541 ^ v5539)
   t94 = (v5543 * v5539)
   t95 = (v5554 >> 0x3c)
   t96 = (v5563 >> 0x20)
   t97 = (v5565 >> (zext<64>(extract<7:0>(v5556)) & 0x3f))
   t98 = (v5572 ^ v5550)
   t99 = (v5588 * v5539)
  t100 = (v5595 ^ v5311)
  t101 = (v5617 - v4799)
  t102 = (v5619 - v4982)
  t103 = (v5651 + v5643)
  t104 = (v5409 + v2792)
  t105 = (v5677 + v5669)
  t106 = zext<?>(v5714)
  t107 = zext<?>(v5717)
  t108 = (v5718 + v5718)
  t109 = (v5733 + v5712)
  t110 = (v5735 - v5725)
  t111 = (v5755 & v5753)
  t112 = (v5743 & v5753)
  t113 = (v5771 >> 0x21)
  t114 = (v5780 >> 0x20)
  t115 = zext<?>(v5789)
  t116 = zext<?>(v5805)
  t117 = (v5745 & v5753)
  t118 = zext<?>(v5829)
  t119 = zext<?>(v5855)
  t120 = (v5856 << 0x21)
  t121 = (v5864 | v5814)
  t122 = (v5712 - v5871)
  t123 = (v5901 | v5888)
  t124 = (v5942 * v5878)
  t125 = (v5949 + v5871)
  t126 = zext<?>(v6021)
  t127 = (v6022 * v5977)
  t128 = (v5975 - v6029)
  t129 = (v5977 - v6029)
  t130 = (v6029 + v5965)
  t131 = (v6041 - v6057)
  t132 = (v6049 + v6057)
  t133 = (v6077 + v6069)
  t134 = (v6539 * v6601)
  t135 = (v6577 - v6603)
  t136 = (v6585 - v6603)
  t137 = (v6593 + v6603)
  t138 = (v6615 - v6631)
  t139 = (v6623 + v6631)
  t140 = (v6651 + v6643)
  t141 = (v6675 * v6703)
  t142 = (v6705 - v6695)
  t143 = (v6703 - v6695)
  t144 = (v6739 * v6601)
  t145 = (v6745 - v6741)
  t146 = (v6731 - v6741)
  t147 = (v6753 + v6741)
  t148 = (v6769 - v6785)
  t149 = (v6777 + v6785)
  t150 = (v6957 + v5599)
  t151 = (v7006 | v4544)
  t152 = concat(0x0, ((v7013 == 0) ? 0x1 : 0x0))
  t153 = (v7164 + v7017)
  t154 = (v7266 * v7215)
  t155 = (v7273 - v7277)
  t156 = (v7289 + v7279)
  t157 = (v7352 ^ v7350)
  t158 = (v7354 * v7350)
  t159 = (v7365 >> 0x3c)
  t160 = (v7374 >> 0x20)
  t161 = (v7376 >> (zext<64>(extract<7:0>(v7367)) & 0x3f))
  t162 = (v7392 ^ v7390)
  t163 = (v7394 * v7390)
  t164 = (v7405 >> 0x3c)
  t165 = (v7414 >> 0x20)
  t166 = (v7416 >> (zext<64>(extract<7:0>(v7407)) & 0x3f))
  t167 = (v7383 ^ v7361)
  t168 = (v7430 * v7350)
  t169 = (v7423 ^ v7401)
  t170 = (v7441 * v7390)
  t171 = (v7437 ^ v7448)
  t172 = (v7459 + v7452)
  t173 = (v7471 ^ v7469)
  t174 = (v7473 * v7469)
  t175 = (v7484 >> 0x3c)
  t176 = (v7493 >> 0x20)
  t177 = (v7495 >> (zext<64>(extract<7:0>(v7486)) & 0x3f))
  t178 = (v7502 ^ v7480)
  t179 = (v7509 * v7469)
  t180 = (v7516 ^ v7448)
  t181 = (v7527 ^ v7520)
  t182 = (v7538 ^ v7536)
  t183 = (v7540 * v7536)
  t184 = (v7551 >> 0x3c)
  t185 = (v7560 >> 0x20)
  t186 = (v7562 >> (zext<64>(extract<7:0>(v7553)) & 0x3f))
  t187 = (v7569 ^ v7547)
  t188 = (v7576 * v7536)
  t189 = (v7583 ^ v7448)
  t190 = (v7594 ^ v7587)
  t191 = (v7596 | v7529)
  t192 = concat(0x0, ((v7630 == 1) ? 0x1 : 0x0))
  t193 = (v7228 ^ v7634)
  t194 = (v7636 * v7634)
  t195 = (v7647 >> 0x3c)
  t196 = (v7656 >> 0x20)
  t197 = (v7658 >> (zext<64>(extract<7:0>(v7649)) & 0x3f))
  t198 = (v7665 ^ v7643)
  t199 = (v7672 * v7634)
  t200 = (v7679 ^ v7448)
  t201 = concat(0x0, ((v7705 == 1) ? 0x1 : 0x0))
  t202 = zext<?>(v7722)
  t203 = (v7732 * v7707)
  t204 = (v7740 ^ v7738)
  t205 = (v7742 * v7738)
  t206 = (v7753 >> 0x3c)
  t207 = (v7762 >> 0x20)
  t208 = (v7764 >> (zext<64>(extract<7:0>(v7755)) & 0x3f))
  t209 = (v7723 * v7461)
  t210 = (v7771 ^ v7749)
  t211 = (v7782 * v7738)
  t212 = (v7795 ^ v7793)
  t213 = (v7797 * v7793)
  t214 = (v7808 >> 0x3c)
  t215 = (v7817 >> 0x20)
  t216 = (v7819 >> (zext<64>(extract<7:0>(v7810)) & 0x3f))
  t217 = (v7826 ^ v7804)
  t218 = (v7833 * v7793)
  t219 = (v7789 ^ v7840)
  t220 = (v7851 ^ v7844)
  t221 = (v7862 ^ v7860)
  t222 = (v7864 * v7860)
  t223 = (v7875 >> 0x3c)
  t224 = (v7884 >> 0x20)
  t225 = (v7886 >> (zext<64>(extract<7:0>(v7877)) & 0x3f))
  t226 = (v7893 ^ v7871)
  t227 = (v7900 * v7860)
  t228 = (v7907 ^ v7840)
  t229 = (v7918 ^ v7911)
  t230 = (v7938 - v7778)
  t231 = (v7920 | v7853)
  t232 = concat(extract<63:8>(v7871), ((v7957 == 1) ? 0x1 : 0x0))
  t233 = (v7963 ^ v7961)
  t234 = (v7965 * v7961)
  t235 = (v7976 >> 0x3c)
  t236 = (v7985 >> 0x20)
  t237 = (v7987 >> (zext<64>(extract<7:0>(v7978)) & 0x3f))
  t238 = (v7994 ^ v7972)
  t239 = (v8057 * v7961)
  t240 = concat(0x0, (0x1 & ((v7957 == 1) ? 0x1 : 0x0)))
  t241 = (v8064 ^ v7840)
  t242 = concat(0x0, ((v8097 == 1) ? 0x1 : 0x0))
  t243 = zext<?>(v8102)
  t244 = zext<?>(v8105)
  t245 = (v7734 ^ v8113)
  t246 = (v8115 * v8113)
  t247 = (v8126 >> 0x3c)
  t248 = (v8135 >> 0x20)
  t249 = (v8137 >> (zext<64>(extract<7:0>(v8128)) & 0x3f))
  t250 = (v8144 ^ v8122)
  t251 = (v8151 * v8113)
  t252 = (v8158 ^ v7840)
  t253 = (v8169 + v8162)
  t254 = (v8162 - v7778)
  t255 = (v8179 - v7948)
  t256 = (v8195 + v8187)
  t257 = (v7778 + v8205)
  t258 = (v8207 + v7948)
  t259 = (v8223 + v8215)
  t260 = (v8197 * v8106)
  t261 = (v8225 + v8233)
  t262 = (v7931 | v8106)
  t263 = (v8254 * v8252)
  t264 = (v8256 * v8245)
  t265 = (v8260 + v8252)
  t266 = (v8296 * v8294)
  t267 = (v8298 * v8245)
  t268 = (v8302 + v8294)
  t269 = (v8325 * v8327)
  t270 = (v8329 * v8245)
  t271 = (v8333 + v8327)
  t272 = (v8171 * v8106)
  t273 = (v8205 + v8390)
  t274 = (v8400 + v8392)
  t275 = (v8402 + v8386)
  t276 = (v8429 * v8245)
  t277 = (v8431 + v8390)
  t278 = (v8443 + v8435)
  t279 = (v8445 + v8237)
  t280 = zext<?>(v8559)
  t281 = zext<?>(v8620)
  t282 = zext<?>(v8711)
  t283 = zext<?>(v8772)
  t284 = zext<?>(v8803)
  t285 = zext<?>(v8834)
  t286 = zext<?>(v8955)
  t287 = zext<?>(v9016)
  t288 = zext<?>(v9107)
  t289 = zext<?>(v9168)
  t290 = zext<?>(v9259)
  t291 = (v9312 + v9310)
  t292 = (v9333 + v9310)
  t293 = (v9314 + 0x140003dc3)
  t294 = (v9362 + v9354)
  t295 = concat(0x0, (((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0))
  t296 = (v9434 ^ v9411)
  t297 = (v9447 * v9396)
  t298 = (v9454 - v9458)
  t299 = (v9468 + v9436)
  t300 = (v9470 + v9460)
  t301 = (v9488 ^ v9443)
  t302 = (v9510 + v9490)
  t303 = (v9533 ^ v9531)
  t304 = (v9535 * v9531)
  t305 = (v9546 >> 0x3c)
  t306 = (v9555 >> 0x20)
  t307 = (v9557 >> (zext<64>(extract<7:0>(v9548)) & 0x3f))
  t308 = (v9573 ^ v9571)
  t309 = (v9575 * v9571)
  t310 = (v9586 >> 0x3c)
  t311 = (v9595 >> 0x20)
  t312 = (v9597 >> (zext<64>(extract<7:0>(v9588)) & 0x3f))
  t313 = (v9564 ^ v9542)
  t314 = (v9611 * v9531)
  t315 = (v9604 ^ v9582)
  t316 = (v9622 * v9571)
  t317 = (v9618 ^ v9629)
  t318 = (v9640 + v9633)
  t319 = (v9652 ^ v9650)
  t320 = (v9654 * v9650)
  t321 = (v9665 >> 0x3c)
  t322 = (v9674 >> 0x20)
  t323 = (v9676 >> (zext<64>(extract<7:0>(v9667)) & 0x3f))
  t324 = (v9683 ^ v9661)
  t325 = (v9690 * v9650)
  t326 = (v9697 ^ v9629)
  t327 = (v9708 ^ v9701)
  t328 = (v9719 ^ v9717)
  t329 = (v9721 * v9717)
  t330 = (v9732 >> 0x3c)
  t331 = (v9741 >> 0x20)
  t332 = (v9743 >> (zext<64>(extract<7:0>(v9734)) & 0x3f))
  t333 = (v9750 ^ v9728)
  t334 = (v9757 * v9717)
  t335 = (v9764 ^ v9629)
  t336 = (v9775 ^ v9768)
  t337 = (v9486 * v9432)
  t338 = (v9777 | v9710)
  t339 = concat(0x0, ((v9811 == 1) ? 0x1 : 0x0))
  t340 = (v9409 ^ v9815)
  t341 = (v9817 * v9815)
  t342 = (v9828 >> 0x3c)
  t343 = (v9837 >> 0x20)
  t344 = (v9839 >> (zext<64>(extract<7:0>(v9830)) & 0x3f))
  t345 = (v9846 ^ v9824)
  t346 = (v9853 * v9815)
  t347 = (v9860 ^ v9629)
  t348 = concat(0x0, ((v9886 == 1) ? 0x1 : 0x0))
  t349 = zext<?>(v9903)
  t350 = (v9913 * v9888)
  t351 = (v9921 ^ v9919)
  t352 = (v9923 * v9919)
  t353 = (v9934 >> 0x3c)
  t354 = (v9943 >> 0x20)
  t355 = (v9945 >> (zext<64>(extract<7:0>(v9936)) & 0x3f))
  t356 = (v9904 * v9642)
  t357 = (v9952 ^ v9930)
  t358 = (v9963 * v9919)
  t359 = (v9976 ^ v9974)
  t360 = (v9978 * v9974)
  t361 = (v9989 >> 0x3c)
  t362 = (v9998 >> 0x20)
  t363 = (v10000 >> (zext<64>(extract<7:0>(v9991)) & 0x3f))
  t364 = (v10007 ^ v9985)
  t365 = (v10014 * v9974)
  t366 = (v9970 ^ v10021)
  t367 = (v10032 ^ v10025)
  t368 = (v10043 ^ v10041)
  t369 = (v10045 * v10041)
  t370 = (v10056 >> 0x3c)
  t371 = (v10065 >> 0x20)
  t372 = (v10067 >> (zext<64>(extract<7:0>(v10058)) & 0x3f))
  t373 = (v10074 ^ v10052)
  t374 = (v10081 * v10041)
  t375 = (v10088 ^ v10021)
  t376 = (v10099 ^ v10092)
  t377 = zext<?>(v10108)
  t378 = zext<?>(v10113)
  t379 = (v10121 - v9959)
  t380 = (v10123 * v10114)
  t381 = (v10101 | v10034)
  t382 = concat(extract<63:8>(v10052), ((v10140 == 1) ? 0x1 : 0x0))
  t383 = (v10146 ^ v10144)
  t384 = (v10148 * v10144)
  t385 = (v10159 >> 0x3c)
  t386 = (v10168 >> 0x20)
  t387 = (v10170 >> (zext<64>(extract<7:0>(v10161)) & 0x3f))
  t388 = (v10177 ^ v10155)
  t389 = (v10240 * v10144)
  t390 = concat(0x0, ((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v10140 == 1) ? 0x1 : 0x0)))
  t391 = (v10247 ^ v10021)
  t392 = concat(0x0, ((v10280 == 1) ? 0x1 : 0x0))
  t393 = zext<?>(v10285)
  t394 = zext<?>(v10288)
  t395 = (v9915 ^ v10296)
  t396 = (v10298 * v10296)
  t397 = (v10309 >> 0x3c)
  t398 = (v10318 >> 0x20)
  t399 = (v10320 >> (zext<64>(extract<7:0>(v10311)) & 0x3f))
  t400 = (v10327 ^ v10305)
  t401 = (v10334 * v10296)
  t402 = (v10341 ^ v10021)
  t403 = (v10352 + v10345)
  t404 = (v10345 - v9959)
  t405 = (v10362 - v10131)
  t406 = (v10378 + v10370)
  t407 = (v9959 + v10388)
  t408 = (v10390 + v10131)
  t409 = (v10406 + v10398)
  t410 = (v10380 * v10289)
  t411 = (v10408 + v10416)
  t412 = (v10114 | v10289)
  t413 = (v10437 * v10435)
  t414 = (v10439 * v10428)
  t415 = (v10443 + v10435)
  t416 = (v10479 * v10477)
  t417 = (v10481 * v10428)
  t418 = (v10485 + v10477)
  t419 = (v10508 * v10510)
  t420 = (v10512 * v10428)
  t421 = (v10516 + v10510)
  t422 = (v10539 ^ v9443)
  t423 = (v10548 + v10541)
  t424 = (v10354 * v10289)
  t425 = (v10388 + v10573)
  t426 = (v10583 + v10575)
  t427 = (v10585 + v10569)
  t428 = (v10612 * v10428)
  t429 = (v10614 + v10573)
  t430 = (v10626 + v10618)
  t431 = (v10628 + v10420)
  t432 = extract<63:56>(v2048)
  t433 = extract<55:48>(v2048)
  t434 = extract<47:40>(v2048)
  t435 = extract<39:32>(v2048)
  t436 = extract<31:24>(v2048)
  t437 = extract<23:16>(v2048)
  t438 = extract<15:8>(v2048)
  t439 = extract<63:56>(v2050)
  t440 = extract<55:48>(v2050)
  t441 = extract<47:40>(v2050)
  t442 = extract<39:32>(v2050)
  t443 = extract<31:24>(v2050)
  t444 = extract<23:16>(v2050)
  t445 = extract<15:8>(v2050)
  t446 = extract<63:56>(v2054)
  t447 = extract<55:48>(v2054)
  t448 = extract<47:40>(v2054)
  t449 = extract<39:32>(v2054)
  t450 = extract<31:24>(v2054)
  t451 = extract<23:16>(v2054)
  t452 = extract<15:8>(v2054)
  t453 = extract<63:56>(v2058)
  t454 = extract<55:48>(v2058)
  t455 = extract<47:40>(v2058)
  t456 = extract<39:32>(v2058)
  t457 = extract<31:24>(v2058)
  t458 = extract<23:16>(v2058)
  t459 = extract<15:8>(v2058)
  t460 = extract<63:56>(v2056)
  t461 = extract<55:48>(v2056)
  t462 = extract<47:40>(v2056)
  t463 = extract<39:32>(v2056)
  t464 = extract<31:24>(v2056)
  t465 = extract<23:16>(v2056)
  t466 = extract<15:8>(v2056)
  t467 = extract<63:56>(v2051)
  t468 = extract<55:48>(v2051)
  t469 = extract<47:40>(v2051)
  t470 = extract<39:32>(v2051)
  t471 = extract<31:24>(v2051)
  t472 = extract<23:16>(v2051)
  t473 = extract<15:8>(v2051)
  t474 = extract<63:56>(v2053)
  t475 = extract<55:48>(v2053)
  t476 = extract<47:40>(v2053)
  t477 = extract<39:32>(v2053)
  t478 = extract<31:24>(v2053)
  t479 = extract<23:16>(v2053)
  t480 = extract<15:8>(v2053)
  t481 = extract<63:56>(v2055)
  t482 = extract<55:48>(v2055)
  t483 = extract<47:40>(v2055)
  t484 = extract<39:32>(v2055)
  t485 = extract<31:24>(v2055)
  t486 = extract<23:16>(v2055)
  t487 = extract<15:8>(v2055)
  t488 = extract<63:56>(v2057)
  t489 = extract<55:48>(v2057)
  t490 = extract<47:40>(v2057)
  t491 = extract<39:32>(v2057)
  t492 = extract<31:24>(v2057)
  t493 = extract<23:16>(v2057)
  t494 = extract<15:8>(v2057)
  t495 = extract<63:56>(v2403)
  t496 = extract<55:48>(v2403)
  t497 = extract<47:40>(v2403)
  t498 = extract<39:32>(v2403)
  t499 = extract<31:24>(v2403)
  t500 = extract<23:16>(v2403)
  t501 = extract<15:8>(v2403)
  t502 = extract<63:56>(v2059)
  t503 = extract<55:48>(v2059)
  t504 = extract<47:40>(v2059)
  t505 = extract<39:32>(v2059)
  t506 = extract<31:24>(v2059)
  t507 = extract<23:16>(v2059)
  t508 = extract<15:8>(v2059)
  t509 = extract<63:56>(v2049)
  t510 = extract<55:48>(v2049)
  t511 = extract<47:40>(v2049)
  t512 = extract<39:32>(v2049)
  t513 = extract<31:24>(v2049)
  t514 = extract<23:16>(v2049)
  t515 = extract<15:8>(v2049)
  t516 = extract<63:56>(v2805)
  t517 = extract<55:48>(v2805)
  t518 = extract<47:40>(v2805)
  t519 = extract<39:32>(v2805)
  t520 = extract<31:24>(v2805)
  t521 = extract<23:16>(v2805)
  t522 = extract<15:8>(v2805)
  t523 = extract<63:56>(v2971)
  t524 = extract<55:48>(v2971)
  t525 = extract<47:40>(v2971)
  t526 = extract<39:32>(v2971)
  t527 = extract<31:24>(v2971)
  t528 = extract<23:16>(v2971)
  t529 = extract<15:8>(v2971)
  t530 = extract<63:56>(v4544)
  t531 = extract<55:48>(v4544)
  t532 = extract<47:40>(v4544)
  t533 = extract<39:32>(v4544)
  t534 = extract<31:24>(v4544)
  t535 = extract<23:16>(v4544)
  t536 = extract<15:8>(v4544)
  t537 = extract<63:56>(v4626)
  t538 = extract<55:48>(v4626)
  t539 = extract<47:40>(v4626)
  t540 = extract<39:32>(v4626)
  t541 = extract<31:24>(v4626)
  t542 = extract<23:16>(v4626)
  t543 = extract<15:8>(v4626)
  t544 = (extract<31:0>(v4646) & extract<31:0>(v4562))
  t545 = extract<63:56>(v4649)
  t546 = extract<55:48>(v4649)
  t547 = extract<47:40>(v4649)
  t548 = extract<39:32>(v4649)
  t549 = extract<31:24>(v4648)
  t550 = extract<23:16>(v4648)
  t551 = extract<15:8>(v4648)
  t552 = (v5511 - v5518)
  t553 = extract<63:56>(v5599)
  t554 = extract<55:48>(v5599)
  t555 = extract<47:40>(v5599)
  t556 = extract<39:32>(v5599)
  t557 = extract<31:24>(v5599)
  t558 = extract<23:16>(v5599)
  t559 = extract<15:8>(v5599)
  t560 = extract<63:56>(v5693)
  t561 = extract<55:48>(v5693)
  t562 = extract<47:40>(v5693)
  t563 = extract<39:32>(v5693)
  t564 = extract<31:24>(v5693)
  t565 = extract<23:16>(v5693)
  t566 = extract<15:8>(v5693)
  t567 = extract<31:0>(v5712)
  t568 = (v5714 & 0xa297bf3)
  t569 = (extract<31:0>(v5782) & 0x79974587)
  t570 = (v5764 - v5757)
  t571 = (extract<31:0>(v5773) + zext<?>(v5799))
  t572 = (v5764 - v5814)
  t573 = (v5805 - (v5789 + zext<?>(v5823)))
  t574 = (v5829 + 0x7ccba2c3)
  t575 = (0x1 | v4648)
  t576 = extract<63:56>(v7017)
  t577 = extract<55:48>(v7017)
  t578 = extract<47:40>(v7017)
  t579 = extract<39:32>(v7017)
  t580 = extract<31:24>(v7017)
  t581 = extract<23:16>(v7017)
  t582 = extract<15:8>(v7017)
  t583 = extract<63:56>(v5953)
  t584 = extract<55:48>(v5953)
  t585 = extract<47:40>(v5953)
  t586 = extract<39:32>(v5953)
  t587 = extract<31:24>(v5953)
  t588 = extract<23:16>(v5953)
  t589 = extract<15:8>(v5953)
  t590 = extract<63:56>(v6153)
  t591 = extract<55:48>(v6153)
  t592 = extract<47:40>(v6153)
  t593 = extract<39:32>(v6153)
  t594 = extract<31:24>(v6153)
  t595 = extract<23:16>(v6153)
  t596 = extract<15:8>(v6153)
  t597 = extract<63:56>(v6667)
  t598 = extract<55:48>(v6667)
  t599 = extract<47:40>(v6667)
  t600 = extract<39:32>(v6667)
  t601 = extract<31:24>(v6667)
  t602 = extract<23:16>(v6667)
  t603 = extract<15:8>(v6667)
  t604 = extract<63:56>(v6809)
  t605 = extract<55:48>(v6809)
  t606 = extract<47:40>(v6809)
  t607 = extract<39:32>(v6809)
  t608 = extract<31:24>(v6809)
  t609 = extract<23:16>(v6809)
  t610 = extract<15:8>(v6809)
  t611 = extract<63:56>(v7188)
  t612 = extract<55:48>(v7188)
  t613 = extract<47:40>(v7188)
  t614 = extract<39:32>(v7188)
  t615 = extract<31:24>(v7188)
  t616 = extract<23:16>(v7188)
  t617 = extract<15:8>(v7188)
  t618 = extract<63:56>(v7215)
  t619 = extract<55:48>(v7215)
  t620 = extract<47:40>(v7215)
  t621 = extract<39:32>(v7215)
  t622 = extract<31:24>(v7215)
  t623 = extract<23:16>(v7215)
  t624 = extract<15:8>(v7215)
  t625 = extract<63:56>(v7603)
  t626 = extract<55:48>(v7603)
  t627 = extract<47:40>(v7603)
  t628 = extract<39:32>(v7603)
  t629 = extract<31:24>(v7603)
  t630 = extract<23:16>(v7603)
  t631 = extract<15:8>(v7603)
  t632 = (v7683 - v7690)
  t633 = extract<63:56>(v7707)
  t634 = extract<55:48>(v7707)
  t635 = extract<47:40>(v7707)
  t636 = extract<39:32>(v7707)
  t637 = extract<31:24>(v7707)
  t638 = extract<23:16>(v7707)
  t639 = extract<15:8>(v7707)
  t640 = (extract<31:0>(v7720) & extract<31:0>(v7632))
  t641 = extract<63:56>(v8001)
  t642 = extract<55:48>(v8001)
  t643 = extract<47:40>(v8001)
  t644 = extract<39:32>(v8001)
  t645 = extract<31:24>(v8001)
  t646 = extract<23:16>(v8001)
  t647 = extract<15:8>(v8001)
  t648 = extract<63:56>(v8027)
  t649 = extract<55:48>(v8027)
  t650 = extract<47:40>(v8027)
  t651 = extract<39:32>(v8027)
  t652 = extract<31:24>(v8027)
  t653 = extract<23:16>(v8027)
  t654 = extract<15:8>(v8027)
  t655 = (v8075 - v8082)
  t656 = (0x1 & ((v7957 == 1) ? 0x1 : 0x0))
  t657 = zext<?>(v8101)
  t658 = (extract<31:0>(v8099) & v8102)
  t659 = extract<63:56>(v8237)
  t660 = extract<55:48>(v8237)
  t661 = extract<47:40>(v8237)
  t662 = extract<39:32>(v8237)
  t663 = extract<31:24>(v8237)
  t664 = extract<23:16>(v8237)
  t665 = extract<15:8>(v8237)
  t666 = extract<63:56>(v8264)
  t667 = extract<55:48>(v8264)
  t668 = extract<47:40>(v8264)
  t669 = extract<39:32>(v8264)
  t670 = extract<31:24>(v8264)
  t671 = extract<23:16>(v8264)
  t672 = extract<15:8>(v8264)
  t673 = extract<63:56>(v8306)
  t674 = extract<55:48>(v8306)
  t675 = extract<47:40>(v8306)
  t676 = extract<39:32>(v8306)
  t677 = extract<31:24>(v8306)
  t678 = extract<23:16>(v8306)
  t679 = extract<15:8>(v8306)
  t680 = extract<63:56>(v8337)
  t681 = extract<55:48>(v8337)
  t682 = extract<47:40>(v8337)
  t683 = extract<39:32>(v8337)
  t684 = extract<31:24>(v8337)
  t685 = extract<23:16>(v8337)
  t686 = extract<15:8>(v8337)
  t687 = extract<63:56>(v8410)
  t688 = extract<55:48>(v8410)
  t689 = extract<47:40>(v8410)
  t690 = extract<39:32>(v8410)
  t691 = extract<31:24>(v8410)
  t692 = extract<23:16>(v8410)
  t693 = extract<15:8>(v8410)
  t694 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v8346, v8347, v8348, v8349, v8350, v8351, v8352, v8353)
  t695 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t696 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t697 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t698 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v8315, v8316, v8317, v8318, v8319, v8320, v8321, v8322)
  t699 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t700 = concat(v8284, v8285, v8286, v8287, v8288, v8289, v8290, v8291, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t701 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t702 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t703 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t704 = concat(v7031, v7032, v7033, v7034, v7035, v7036, v7037, v7038, v8273, v8274, v8275, v8276, v8277, v8278, v8279, v8280)
  t705 = extract<63:56>(v9314)
  t706 = extract<55:48>(v9314)
  t707 = extract<47:40>(v9314)
  t708 = extract<39:32>(v9314)
  t709 = extract<31:24>(v9314)
  t710 = extract<23:16>(v9314)
  t711 = extract<15:8>(v9314)
  t712 = extract<63:56>(v9335)
  t713 = extract<55:48>(v9335)
  t714 = extract<47:40>(v9335)
  t715 = extract<39:32>(v9335)
  t716 = extract<31:24>(v9335)
  t717 = extract<23:16>(v9335)
  t718 = extract<15:8>(v9335)
  t719 = extract<63:56>(v8469)
  t720 = extract<55:48>(v8469)
  t721 = extract<47:40>(v8469)
  t722 = extract<39:32>(v8469)
  t723 = extract<31:24>(v8469)
  t724 = extract<23:16>(v8469)
  t725 = extract<15:8>(v8469)
  t726 = extract<63:56>(v9396)
  t727 = extract<55:48>(v9396)
  t728 = extract<47:40>(v9396)
  t729 = extract<39:32>(v9396)
  t730 = extract<31:24>(v9396)
  t731 = extract<23:16>(v9396)
  t732 = extract<15:8>(v9396)
  t733 = (v9411 - v9413)
  t734 = extract<63:56>(v9443)
  t735 = extract<55:48>(v9443)
  t736 = extract<47:40>(v9443)
  t737 = extract<39:32>(v9443)
  t738 = extract<31:24>(v9443)
  t739 = extract<23:16>(v9443)
  t740 = extract<15:8>(v9443)
  t741 = extract<63:56>(v9512)
  t742 = extract<55:48>(v9512)
  t743 = extract<47:40>(v9512)
  t744 = extract<39:32>(v9512)
  t745 = extract<31:24>(v9512)
  t746 = extract<23:16>(v9512)
  t747 = extract<15:8>(v9512)
  t748 = extract<63:56>(v9784)
  t749 = extract<55:48>(v9784)
  t750 = extract<47:40>(v9784)
  t751 = extract<39:32>(v9784)
  t752 = extract<31:24>(v9784)
  t753 = extract<23:16>(v9784)
  t754 = extract<15:8>(v9784)
  t755 = (v9864 - v9871)
  t756 = extract<63:56>(v9888)
  t757 = extract<55:48>(v9888)
  t758 = extract<47:40>(v9888)
  t759 = extract<39:32>(v9888)
  t760 = extract<31:24>(v9888)
  t761 = extract<23:16>(v9888)
  t762 = extract<15:8>(v9888)
  t763 = (extract<31:0>(v9901) & extract<31:0>(v9813))
  t764 = extract<31:0>(v9497)
  t765 = (v10108 & extract<31:0>(v10111))
  t766 = extract<63:56>(v10184)
  t767 = extract<55:48>(v10184)
  t768 = extract<47:40>(v10184)
  t769 = extract<39:32>(v10184)
  t770 = extract<31:24>(v10184)
  t771 = extract<23:16>(v10184)
  t772 = extract<15:8>(v10184)
  t773 = extract<63:56>(v10210)
  t774 = extract<55:48>(v10210)
  t775 = extract<47:40>(v10210)
  t776 = extract<39:32>(v10210)
  t777 = extract<31:24>(v10210)
  t778 = extract<23:16>(v10210)
  t779 = extract<15:8>(v10210)
  t780 = extract<63:56>(v10225)
  t781 = extract<55:48>(v10225)
  t782 = extract<47:40>(v10225)
  t783 = extract<39:32>(v10225)
  t784 = extract<31:24>(v10225)
  t785 = extract<23:16>(v10225)
  t786 = extract<15:8>(v10225)
  t787 = (v10258 - v10265)
  t788 = ((((~(v9424) & ~(v9428)) == 1) ? 0x1 : 0x0) & ((v10140 == 1) ? 0x1 : 0x0))
  t789 = zext<?>(v10284)
  t790 = (extract<31:0>(v10282) & v10285)
  t791 = extract<63:56>(v10420)
  t792 = extract<55:48>(v10420)
  t793 = extract<47:40>(v10420)
  t794 = extract<39:32>(v10420)
  t795 = extract<31:24>(v10420)
  t796 = extract<23:16>(v10420)
  t797 = extract<15:8>(v10420)
  t798 = extract<63:56>(v10447)
  t799 = extract<55:48>(v10447)
  t800 = extract<47:40>(v10447)
  t801 = extract<39:32>(v10447)
  t802 = extract<31:24>(v10447)
  t803 = extract<23:16>(v10447)
  t804 = extract<15:8>(v10447)
  t805 = extract<63:56>(v10489)
  t806 = extract<55:48>(v10489)
  t807 = extract<47:40>(v10489)
  t808 = extract<39:32>(v10489)
  t809 = extract<31:24>(v10489)
  t810 = extract<23:16>(v10489)
  t811 = extract<15:8>(v10489)
  t812 = extract<63:56>(v10520)
  t813 = extract<55:48>(v10520)
  t814 = extract<47:40>(v10520)
  t815 = extract<39:32>(v10520)
  t816 = extract<31:24>(v10520)
  t817 = extract<23:16>(v10520)
  t818 = extract<15:8>(v10520)
  t819 = extract<63:56>(v10550)
  t820 = extract<55:48>(v10550)
  t821 = extract<47:40>(v10550)
  t822 = extract<39:32>(v10550)
  t823 = extract<31:24>(v10550)
  t824 = extract<23:16>(v10550)
  t825 = extract<15:8>(v10550)
  t826 = extract<63:56>(v10593)
  t827 = extract<55:48>(v10593)
  t828 = extract<47:40>(v10593)
  t829 = extract<39:32>(v10593)
  t830 = extract<31:24>(v10593)
  t831 = extract<23:16>(v10593)
  t832 = extract<15:8>(v10593)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1401ad40e: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140855b73: mov rbp, rsp
    rbp = v2770;

    // 0x140855b7d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140855b85: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140855b8e: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x140855b96: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x140855bb5: mov rdx, r12
    rdx = v2673;

    // 0x140855bc2: mov r9, qword ptr [rdx + 0xc0]
    r9 = v2390;

    // 0x140855bd0: mov rsi, rcx
    rsi = v2854;

    // 0x140855c1f: mov rax, qword ptr [rdx + 0xf0]
    rax = v2406;

    // 0x140855c2a: imul rdi, r12
    rdi = v2898;

    // 0x140855c2e: mov rax, qword ptr [rdx + 0x170]
    rax = v2049;

    // 0x140855c4a: mov rdx, rcx
    rdx = v2854;

    // 0x140855c4d: mov rax, r9
    rax = v2852;

    // 0x140855c53: mov r8, rdx
    r8 = v3008;

    // 0x140855c66: imul r9, r12
    r9 = v3028;

    // 0x140855c6d: mov r10, rax
    r10 = v3006;

    // 0x140855cad: imul rsi, r12
    rsi = v3123;

    // 0x140855d37: mov r15, rax
    r15 = v3145;

    // 0x140855d41: mov rcx, r15
    rcx = v3319;

    // 0x140855d48: mov rbx, r15
    rbx = v3319;

    // 0x140855d5f: mov r9, rax
    r9 = v3145;

    // 0x140855d69: mov rcx, r9
    rcx = v3366;

    // 0x140855d70: mov r15, r9
    r15 = v3366;

    // 0x140855d92: mov r14, rax
    r14 = v3145;

    // 0x140855d9c: mov rcx, r14
    rcx = v3428;

    // 0x140855da3: mov r13, r14
    r13 = v3428;

    // 0x140855de5: mov rcx, rax
    rcx = v3509;

    // 0x140855dec: mov r15, rax
    r15 = v3509;

    // 0x140855e2b: mov r10, rax
    r10 = v3610;

    // 0x140855e2e: sub rdi, r8
    rdi = v3581;

    // 0x140855e31: mov r9, qword ptr [rbp - 0x70]
    r9 = v3006;

    // 0x140855e38: add rsi, r8
    rsi = v3628;

    // 0x140855e3b: imul rdi, r12
    rdi = v3618;

    // 0x140855e9b: mov rdx, rcx
    rdx = v3756;

    // 0x140855e9e: mov r8, rcx
    r8 = v3756;

    // 0x140855ea8: mov rcx, rdx
    rcx = v3771;

    // 0x140855eaf: mov rsi, rdx
    rsi = v3771;

    // 0x140855eca: mov rdi, r8
    rdi = v3762;

    // 0x140855ed4: mov rcx, rdi
    rcx = v3822;

    // 0x140855edb: mov rax, rdi
    rax = v3822;

    // 0x140855ef9: mov rdi, r8
    rdi = v3762;

    // 0x140855efc: mov r11, r8
    r11 = v3762;

    // 0x140855f06: mov rcx, rdi
    rcx = v3882;

    // 0x140855f0d: mov r8, rdi
    r8 = v3882;

    // 0x140855f3b: mov rbx, qword ptr [rbp - 0x38]
    rbx = v2818;

    // 0x140855f6b: mov rdi, r11
    rdi = v3873;

    // 0x140855f7c: mov rcx, rdi
    rcx = v4027;

    // 0x140855f83: mov r8, rdi
    r8 = v4027;

    // 0x140855fb5: mov r13, rcx
    r13 = v4098;

    // 0x140855fe7: mov rsi, r11
    rsi = v3873;

    // 0x140855ff1: mov rcx, rsi
    rcx = v4156;

    // 0x140855ff8: mov rdi, rsi
    rdi = v4156;

    // 0x14085600c: mov r14, rdi
    r14 = v4196;

    // 0x140856020: mov r9, qword ptr [rbp - 0x30]
    r9 = v2805;

    // 0x140856024: mov rax, r9
    rax = v4218;

    // 0x140856027: xor rax, rdi
    rax = t1;

    // 0x14085602a: imul rax, rdi
    rax = t2;

    // 0x14085602e: mov rcx, rax
    rcx = v4229;

    // 0x140856031: shr rcx, 0x3c
    rcx = t3;

    // 0x140856035: mov rsi, rax
    rsi = v4229;

    // 0x140856038: shr rsi, 0x20
    rsi = t4;

    // 0x14085603c: shr rsi, cl
    rsi = t5;

    // 0x14085603f: xor rsi, rax
    rsi = t6;

    // 0x14085604c: mov r8, r9
    r8 = v4218;

    // 0x14085604f: xor r8, rdx
    r8 = t7;

    // 0x140856052: imul r8, rdx
    r8 = t8;

    // 0x140856056: mov rcx, r8
    rcx = v4276;

    // 0x140856059: shr rcx, 0x3c
    rcx = t9;

    // 0x14085605d: mov rax, r8
    rax = v4276;

    // 0x140856060: shr rax, 0x20
    rax = t10;

    // 0x140856064: shr rax, cl
    rax = t11;

    // 0x140856067: imul rsi, rdi
    rsi = t12;

    // 0x14085606b: xor rax, r8
    rax = t13;

    // 0x14085606e: imul rax, rdx
    rax = t14;

    // 0x140856072: xor rsi, rax
    rsi = t15;

    // 0x14085607f: mov rdi, r9
    rdi = v4218;

    // 0x140856082: xor rdi, rdx
    rdi = t16;

    // 0x140856085: imul rdi, rdx
    rdi = t17;

    // 0x140856089: mov rcx, rdi
    rcx = v4338;

    // 0x14085608c: shr rcx, 0x3c
    rcx = t18;

    // 0x140856090: mov r8, rdi
    r8 = v4338;

    // 0x140856093: shr r8, 0x20
    r8 = t19;

    // 0x140856097: shr r8, cl
    r8 = t20;

    // 0x1408560a4: xor rcx, rsi
    rcx = t21;

    // 0x1408560a7: xor r8, rdi
    r8 = t22;

    // 0x1408560aa: imul r8, rdx
    r8 = t23;

    // 0x1408560ae: xor r8, rax
    r8 = t24;

    // 0x1408560bb: xor rdx, r8
    rdx = t25;

    // 0x1408560be: mov r8, rdx
    r8 = v4396;

    // 0x1408560c5: mov rdx, r13
    rdx = v4105;

    // 0x1408560cf: or rdx, r10
    rdx = v3616;

    // 0x1408560d9: mov rsi, qword ptr [rbp - 0x10]
    rsi = v3959;

    // 0x1408560e1: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2869;

    // 0x1408560e5: sub rdx, rsi
    rdx = v4453;

    // 0x1408560ec: imul rdx, r12
    rdx = v4463;

    // 0x1408560f4: add rsi, rbx
    rsi = v3947;

    // 0x140856116: mov rsi, rdx
    rsi = v4519;

    // 0x140856119: mov r14, rdx
    r14 = v4519;

    // 0x14085611c: sub rsi, rdi
    rsi = v4521;

    // 0x140856125: or r8, rcx
    r8 = t26;

    // 0x14085612f: sete bl
    rbx = t27;

    // 0x14085613c: mov r10, r9
    r10 = v4218;

    // 0x14085613f: mov r8, r9
    r8 = v4218;

    // 0x140856142: xor r8, rdx
    r8 = t28;

    // 0x140856145: imul r8, rdx
    r8 = t29;

    // 0x140856149: mov rcx, r8
    rcx = v4577;

    // 0x14085614c: shr rcx, 0x3c
    rcx = t30;

    // 0x140856150: mov r9, r8
    r9 = v4577;

    // 0x140856153: shr r9, 0x20
    r9 = t31;

    // 0x140856157: shr r9, cl
    r9 = t32;

    // 0x14085615a: xor r9, r8
    r9 = t33;

    // 0x14085615d: imul r9, rdx
    r9 = t34;

    // 0x140856161: xor r9, rax
    r9 = t35;

    // 0x14085616e: xor rcx, r9
    rcx = t36;

    // 0x14085617d: sete cl
    rcx = t37;

    // 0x140856180: and ecx, ebx
    rcx = t38;

    // 0x140856182: mov r11, rcx
    r11 = v4649;

    // 0x140856193: mov r8, r10
    r8 = v4566;

    // 0x140856196: xor r8, rdx
    r8 = t39;

    // 0x140856199: imul r8, rdx
    r8 = t40;

    // 0x14085619d: mov rcx, r8
    rcx = v4680;

    // 0x1408561a0: shr rcx, 0x3c
    rcx = t41;

    // 0x1408561a4: mov r9, r8
    r9 = v4680;

    // 0x1408561a7: shr r9, 0x20
    r9 = t42;

    // 0x1408561ab: shr r9, cl
    r9 = t43;

    // 0x1408561ae: xor r9, r8
    r9 = t44;

    // 0x1408561b1: imul r9, rdx
    r9 = t45;

    // 0x1408561b5: xor r9, rax
    r9 = t46;

    // 0x1408561b8: add rsi, rdi
    rsi = v4515;

    // 0x1408561bb: sub r9, rsi
    r9 = v4720;

    // 0x1408561c8: add r10, r9
    r10 = t47;

    // 0x1408561cb: imul r10, r11
    r10 = t48;

    // 0x1408561d9: mov r8, qword ptr [rbp - 0x48]
    r8 = v2954;

    // 0x1408561dd: mov rdi, r8
    rdi = v4759;

    // 0x1408561e0: xor rdi, rdx
    rdi = v4757;

    // 0x1408561e7: mov rcx, rdi
    rcx = v4770;

    // 0x1408561ee: mov rax, rdi
    rax = v4770;

    // 0x1408561f8: add r10, rsi
    r10 = v4753;

    // 0x14085620c: mov rsi, r8
    rsi = v4759;

    // 0x14085620f: xor rsi, rdx
    rsi = v4818;

    // 0x140856216: mov rcx, rsi
    rcx = v4829;

    // 0x14085621d: mov rdi, rsi
    rdi = v4829;

    // 0x140856248: mov rdi, r8
    rdi = v4759;

    // 0x14085624b: xor rdi, rdx
    rdi = v4885;

    // 0x140856252: mov rcx, rdi
    rcx = v4896;

    // 0x140856259: mov r9, rdi
    r9 = v4896;

    // 0x14085627a: mov rbx, qword ptr [rbp - 0x20]
    rbx = v2820;

    // 0x140856287: sub r14, r10
    r14 = t49;

    // 0x14085628a: imul r14, rdx
    r14 = v4974;

    // 0x14085629e: mov rdi, r8
    rdi = v4759;

    // 0x1408562a1: xor rdi, rsi
    rdi = v4995;

    // 0x1408562a8: mov rcx, rdi
    rcx = v5006;

    // 0x1408562af: mov r9, rdi
    r9 = v5006;

    // 0x1408562e1: mov rdi, rdx
    rdi = v5076;

    // 0x1408562f2: mov rsi, r8
    rsi = v4759;

    // 0x1408562f5: xor rsi, rdx
    rsi = v5096;

    // 0x1408562fc: mov rcx, rsi
    rcx = v5107;

    // 0x140856303: mov r8, rsi
    r8 = v5107;

    // 0x14085631e: mov rax, r8
    rax = v5147;

    // 0x140856321: sub rax, r10
    rax = t50;

    // 0x140856324: sub rax, r14
    rax = t51;

    // 0x140856331: add r9, rax
    r9 = t52;

    // 0x140856345: mov r13, rbx
    r13 = v4952;

    // 0x140856348: seta r11b
    r11 = t53;

    // 0x140856356: mov r8, qword ptr [rbp - 0x60]
    r8 = v2971;

    // 0x14085635a: mov rsi, r8
    rsi = v5213;

    // 0x14085635d: xor rsi, rax
    rsi = t54;

    // 0x140856360: imul rsi, rax
    rsi = t55;

    // 0x140856364: mov rcx, rsi
    rcx = v5224;

    // 0x140856367: shr rcx, 0x3c
    rcx = t56;

    // 0x14085636b: mov rdx, rsi
    rdx = v5224;

    // 0x14085636e: shr rdx, 0x20
    rdx = t57;

    // 0x140856372: shr rdx, cl
    rdx = t58;

    // 0x140856375: xor rdx, rsi
    rdx = t59;

    // 0x140856378: imul rdx, rax
    rdx = t60;

    // 0x140856386: mov rbx, r8
    rbx = v5213;

    // 0x140856389: xor rbx, rsi
    rbx = t61;

    // 0x14085638c: imul rbx, rsi
    rbx = t62;

    // 0x140856390: mov rcx, rbx
    rcx = v5275;

    // 0x140856393: shr rcx, 0x3c
    rcx = t63;

    // 0x140856397: mov rdi, rbx
    rdi = v5275;

    // 0x14085639a: shr rdi, 0x20
    rdi = t64;

    // 0x14085639e: shr rdi, cl
    rdi = t65;

    // 0x1408563a1: xor rdi, rbx
    rdi = t66;

    // 0x1408563a4: imul rdi, rsi
    rdi = t67;

    // 0x1408563a8: xor rdx, rdi
    rdx = t68;

    // 0x1408563b5: xor rbx, rdx
    rbx = t69;

    // 0x1408563c2: mov rsi, r8
    rsi = v5213;

    // 0x1408563c5: xor rsi, rdx
    rsi = t70;

    // 0x1408563c8: imul rsi, rdx
    rsi = t71;

    // 0x1408563cc: mov rcx, rsi
    rcx = v5342;

    // 0x1408563cf: shr rcx, 0x3c
    rcx = t72;

    // 0x1408563d3: mov r12, rsi
    r12 = v5342;

    // 0x1408563d6: shr r12, 0x20
    r12 = t73;

    // 0x1408563da: shr r12, cl
    r12 = t74;

    // 0x1408563dd: xor r12, rsi
    r12 = t75;

    // 0x1408563e0: imul r12, rdx
    r12 = t76;

    // 0x1408563e4: xor r12, rdi
    r12 = t77;

    // 0x1408563f1: xor rcx, r12
    rcx = t78;

    // 0x1408563fa: lea rdx, [r14 + r9]
    rdx = v4982;

    // 0x1408563fe: add rdx, r10
    rdx = t79;

    // 0x14085640b: sub rsi, rdx
    rsi = t80;

    // 0x14085641a: or rcx, rbx
    rcx = t81;

    // 0x14085641d: sete bl
    rbx = t82;

    // 0x14085642a: mov rax, r8
    rax = v5213;

    // 0x14085642d: xor rax, r12
    rax = t83;

    // 0x140856430: imul rax, r12
    rax = t84;

    // 0x140856434: mov rcx, rax
    rcx = v5464;

    // 0x140856437: shr rcx, 0x3c
    rcx = t85;

    // 0x14085643b: mov r13, rax
    r13 = v5464;

    // 0x14085643e: shr r13, 0x20
    r13 = t86;

    // 0x140856442: shr r13, cl
    r13 = t87;

    // 0x140856445: xor r13, rax
    r13 = t88;

    // 0x140856448: imul r13, r12
    r13 = t89;

    // 0x14085644c: and bl, r11b
    rbx = t90;

    // 0x14085644f: xor r13, rdi
    r13 = t91;

    // 0x140856461: sete cl
    rcx = t92;

    // 0x140856464: mov r13, rcx
    r13 = v5535;

    // 0x140856471: mov r12, r8
    r12 = v5213;

    // 0x140856474: xor r12, rax
    r12 = t93;

    // 0x140856477: imul r12, rax
    r12 = t94;

    // 0x14085647b: mov rcx, r12
    rcx = v5550;

    // 0x14085647e: shr rcx, 0x3c
    rcx = t95;

    // 0x140856482: mov r8, r12
    r8 = v5550;

    // 0x140856485: shr r8, 0x20
    r8 = t96;

    // 0x140856489: shr r8, cl
    r8 = t97;

    // 0x140856492: xor r8, r12
    r8 = t98;

    // 0x140856495: imul r8, rax
    r8 = t99;

    // 0x140856499: xor r8, rdi
    r8 = t100;

    // 0x1408564a3: mov rax, r8
    rax = v5599;

    // 0x1408564a6: sub rax, r10
    rax = t101;

    // 0x1408564a9: sub rax, r14
    rax = t102;

    // 0x1408564ac: sub rax, r9
    rax = v5627;

    // 0x1408564af: sub rax, rsi
    rax = v5635;

    // 0x1408564bc: add rcx, rax
    rcx = t103;

    // 0x1408564bf: add rdx, qword ptr [rbp - 0x68]
    rdx = t104;

    // 0x1408564c3: add rdx, rsi
    rdx = v5661;

    // 0x1408564d0: add rax, rdx
    rax = t105;

    // 0x1408564d7: mov r9, r13
    r9 = v5581;

    // 0x1408564da: add rax, rcx
    rax = v5679;

    // 0x1408564e1: mov r10, qword ptr [rbp - 0x30]
    r10 = v2805;

    // 0x1408564e5: mov eax, r10d
    rax = t106;

    // 0x1408564e8: and eax, 0xa297bf3
    rax = t107;

    // 0x1408564ed: add rax, rax
    rax = t108;

    // 0x1408564fa: add rcx, r10
    rcx = t109;

    // 0x1408564fd: mov rdx, rcx
    rdx = v5735;

    // 0x140856500: sub rcx, rax
    rcx = t110;

    // 0x14085650d: mov rdi, r10
    rdi = v5712;

    // 0x140856510: and rdi, rsi
    rdi = t111;

    // 0x140856513: and rdx, rsi
    rdx = t112;

    // 0x140856516: mov rax, r10
    rax = v5712;

    // 0x140856519: shr rax, 0x21
    rax = t113;

    // 0x14085651d: mov r8, r10
    r8 = v5712;

    // 0x140856520: shr r8, 0x20
    r8 = t114;

    // 0x140856524: and r8d, 0x79974587
    r8 = t115;

    // 0x14085652e: adc eax, 0
    rax = t116;

    // 0x140856531: and rcx, rsi
    rcx = t117;

    // 0x140856537: sbb eax, r8d
    rax = t118;

    // 0x14085653a: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v4126;

    // 0x140856541: mov rsi, qword ptr [rbp - 0x18]
    rsi = v4471;

    // 0x140856545: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4486;

    // 0x14085654e: add eax, 0x7ccba2c3
    rax = t119;

    // 0x140856553: shl rax, 0x21
    rax = t120;

    // 0x140856557: or rax, rcx
    rax = t121;

    // 0x14085655a: sub r10, rax
    r10 = t122;

    // 0x14085655d: mov r13, qword ptr [rbp - 0x40]
    r13 = v5076;

    // 0x140856561: or r13, qword ptr [rbp - 0x50]
    r13 = v4956;

    // 0x140856565: mov r11, qword ptr [rbp - 8]
    r11 = v5427;

    // 0x140856569: mov r8, r11
    r8 = v5895;

    // 0x14085656c: mov rcx, qword ptr [rbp - 0x28]
    rcx = v4649;

    // 0x140856570: or r8, rcx
    r8 = v5899;

    // 0x140856573: or r8, r13
    r8 = t123;

    // 0x140856576: or r8, r9
    r8 = v5908;

    // 0x14085657d: mov r12, qword ptr [rbp - 0x90]
    r12 = v3616;

    // 0x140856584: or r8, r12
    r8 = v5915;

    // 0x140856587: or r8, qword ptr [rbp - 0x58]
    r8 = v5935;

    // 0x14085658b: imul r8, r10
    r8 = t124;

    // 0x14085658f: add r8, rax
    r8 = t125;

    // 0x14085659c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v2818;

    // 0x1408565c7: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v4076;

    // 0x1408565de: or edi, ecx
    rdi = t126;

    // 0x1408565e0: imul rdi, rax
    rdi = t127;

    // 0x1408565e4: sub rdx, rdi
    rdx = t128;

    // 0x1408565e7: sub rax, rdi
    rax = t129;

    // 0x1408565ea: add rdi, r10
    rdi = t130;

    // 0x1408565ed: imul rdx, r13
    rdx = v6033;

    // 0x1408565f1: sub rax, rdx
    rax = t131;

    // 0x1408565f4: add rdi, rdx
    rdi = t132;

    // 0x140856601: add r14, rdi
    r14 = t133;

    // 0x140856604: mov rcx, r11
    rcx = v5895;

    // 0x140856607: or rcx, r9
    rcx = v5691;

    // 0x14085661c: mov rsi, qword ptr [rbp - 0x98]
    rsi = v3873;

    // 0x140856623: mov rdi, rsi
    rdi = v6113;

    // 0x14085662d: mov rcx, rdi
    rcx = v6124;

    // 0x140856634: mov r10, rdi
    r10 = v6124;

    // 0x14085663e: add r14, rax
    r14 = v6079;

    // 0x140856652: mov rcx, rsi
    rcx = v6170;

    // 0x140856659: mov rbx, rsi
    rbx = v6170;

    // 0x140856678: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v3658;

    // 0x1408566fd: mov r9, qword ptr [rbp - 0x20]
    r9 = v2820;

    // 0x140856722: mov rbx, qword ptr [rbp - 0x58]
    rbx = v4105;

    // 0x14085672a: add r15, rdi
    r15 = v6460;

    // 0x14085673e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v3084;

    // 0x140856748: sub r10, rdi
    r10 = v6521;

    // 0x140856758: mov r10, qword ptr [rbp - 0x48]
    r10 = v2954;

    // 0x140856763: add rcx, rdx
    rcx = v6553;

    // 0x140856766: add rdx, r10
    rdx = v6553;

    // 0x140856769: sub rcx, rdi
    rcx = v6561;

    // 0x14085676c: sub rdx, rdi
    rdx = v6569;

    // 0x14085676f: add rdi, r15
    rdi = v6497;

    // 0x140856772: mov rsi, qword ptr [rbp - 0x28]
    rsi = v4649;

    // 0x140856776: imul r11, rsi
    r11 = t134;

    // 0x14085677a: sub rcx, r11
    rcx = t135;

    // 0x14085677d: sub rdx, r11
    rdx = t136;

    // 0x140856780: add rdi, r11
    rdi = t137;

    // 0x140856783: imul rcx, r13
    rcx = v6607;

    // 0x140856787: sub rdx, rcx
    rdx = t138;

    // 0x14085678a: add rdi, rcx
    rdi = t139;

    // 0x140856797: add rcx, rdi
    rcx = t140;

    // 0x14085679a: mov r15, qword ptr [rbp - 8]
    r15 = v6089;

    // 0x1408567a2: add rcx, rdx
    rcx = v6653;

    // 0x1408567b3: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3727;

    // 0x1408567c1: add rax, rdx
    rax = v6681;

    // 0x1408567c4: mov r11, qword ptr [rbp - 0x60]
    r11 = v2971;

    // 0x1408567c8: imul rdi, r11
    rdi = t141;

    // 0x1408567cc: sub rdi, rax
    rdi = t142;

    // 0x1408567cf: mov rdx, rdi
    rdx = v6709;

    // 0x1408567d6: sub r11, rax
    r11 = t143;

    // 0x1408567d9: sub r11, rdx
    r11 = v6723;

    // 0x1408567dc: mov r10, r11
    r10 = v6731;

    // 0x1408567df: imul r10, rsi
    r10 = t144;

    // 0x1408567e3: sub rdi, rdx
    rdi = v6709;

    // 0x1408567e6: add rdx, rax
    rdx = v6695;

    // 0x1408567e9: sub rdi, r10
    rdi = t145;

    // 0x1408567ec: sub r11, r10
    r11 = t146;

    // 0x1408567ef: add rdx, r10
    rdx = t147;

    // 0x1408567f2: imul rdi, r13
    rdi = v6761;

    // 0x1408567f6: sub r11, rdi
    r11 = t148;

    // 0x1408567f9: add rdx, rdi
    rdx = t149;

    // 0x140856800: add rdx, r11
    rdx = v6797;

    // 0x140856803: mov r10, qword ptr [rbp - 0x50]
    r10 = v4956;

    // 0x140856807: or r10, r12
    r10 = v6817;

    // 0x140856814: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v4196;

    // 0x14085681e: imul rax, r10
    rax = v6830;

    // 0x140856825: mov r10, qword ptr [rbp - 0xa8]
    r10 = v5147;

    // 0x140856851: mov rbx, qword ptr [rbp - 0x68]
    rbx = v2792;

    // 0x140856855: sub r10, rdi
    r10 = v6883;

    // 0x14085686b: add rax, rdi
    rax = v6919;

    // 0x14085687f: add rdi, r11
    rdi = v6937;

    // 0x14085688c: add rax, qword ptr [rbp - 0x88]
    rax = t150;

    // 0x140856898: mov r10, qword ptr [rbp - 0x70]
    r10 = v3006;

    // 0x1408568ac: add r9, rax
    r9 = v6983;

    // 0x1408568b1: mov r11, qword ptr [rbp - 0xc8]
    r11 = v4626;

    // 0x1408568b8: or r11, qword ptr [rbp - 0xd0]
    r11 = t151;

    // 0x1408568bf: mov r12, qword ptr [rbp - 0xf8]
    r12 = v2833;

    // 0x1408568c6: mov rsi, qword ptr [rbp - 0x80]
    rsi = v5693;

    // 0x1408568fb: setne al
    rax = t152;

    // 0x140856904: or rax, r13
    rax = v5888;

    // 0x140856911: imul rcx, rax
    rcx = v7112;

    // 0x140856926: imul rdx, rax
    rdx = v7120;

    // 0x14085693e: add rcx, rax
    rcx = v7146;

    // 0x14085694e: add rax, rsi
    rax = t153;

    // 0x140856958: pop rbp
    rbp = v2057;

    // 0x1422ffd83: mov rbp, rsp
    rbp = v7193;

    // 0x1422ffd8a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v6153;

    // 0x1422ffd96: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1422ffd9e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v6949;

    // 0x1422ffdb8: mov r10, rdx
    r10 = v7249;

    // 0x1422ffdc8: mov rdx, rcx
    rdx = v7230;

    // 0x1422ffdd8: imul rcx, rsi
    rcx = t154;

    // 0x1422ffde0: sub rcx, rsi
    rcx = t155;

    // 0x1422ffdf0: add rsi, rcx
    rsi = t156;

    // 0x1422ffdf3: mov r9, rsi
    r9 = v7297;

    // 0x1422ffe03: mov r8, rdx
    r8 = v7262;

    // 0x1422ffe25: mov rdi, r11
    rdi = v7228;

    // 0x1422ffe28: xor rdi, rax
    rdi = t157;

    // 0x1422ffe2b: imul rdi, rax
    rdi = t158;

    // 0x1422ffe2f: mov rcx, rdi
    rcx = v7361;

    // 0x1422ffe32: shr rcx, 0x3c
    rcx = t159;

    // 0x1422ffe36: mov rsi, rdi
    rsi = v7361;

    // 0x1422ffe39: shr rsi, 0x20
    rsi = t160;

    // 0x1422ffe3d: shr rsi, cl
    rsi = t161;

    // 0x1422ffe4a: mov r14, r11
    r14 = v7228;

    // 0x1422ffe4d: xor r14, rbx
    r14 = t162;

    // 0x1422ffe50: imul r14, rbx
    r14 = t163;

    // 0x1422ffe54: mov rcx, r14
    rcx = v7401;

    // 0x1422ffe57: shr rcx, 0x3c
    rcx = t164;

    // 0x1422ffe5b: mov rdx, r14
    rdx = v7401;

    // 0x1422ffe5e: shr rdx, 0x20
    rdx = t165;

    // 0x1422ffe62: shr rdx, cl
    rdx = t166;

    // 0x1422ffe65: xor rsi, rdi
    rsi = t167;

    // 0x1422ffe68: imul rsi, rax
    rsi = t168;

    // 0x1422ffe6c: xor rdx, r14
    rdx = t169;

    // 0x1422ffe6f: imul rdx, rbx
    rdx = t170;

    // 0x1422ffe73: xor rsi, rdx
    rsi = t171;

    // 0x1422ffe80: add rax, rsi
    rax = t172;

    // 0x1422ffe8d: mov rdi, r11
    rdi = v7228;

    // 0x1422ffe90: xor rdi, rsi
    rdi = t173;

    // 0x1422ffe93: imul rdi, rsi
    rdi = t174;

    // 0x1422ffe97: mov rcx, rdi
    rcx = v7480;

    // 0x1422ffe9a: shr rcx, 0x3c
    rcx = t175;

    // 0x1422ffe9e: mov rbx, rdi
    rbx = v7480;

    // 0x1422ffea1: shr rbx, 0x20
    rbx = t176;

    // 0x1422ffea5: shr rbx, cl
    rbx = t177;

    // 0x1422ffea8: xor rbx, rdi
    rbx = t178;

    // 0x1422ffeab: imul rbx, rsi
    rbx = t179;

    // 0x1422ffeaf: xor rbx, rdx
    rbx = t180;

    // 0x1422ffebc: xor rdi, rbx
    rdi = t181;

    // 0x1422ffec9: mov rbx, r11
    rbx = v7228;

    // 0x1422ffecc: xor rbx, rsi
    rbx = t182;

    // 0x1422ffecf: imul rbx, rsi
    rbx = t183;

    // 0x1422ffed3: mov rcx, rbx
    rcx = v7547;

    // 0x1422ffed6: shr rcx, 0x3c
    rcx = t184;

    // 0x1422ffeda: mov r14, rbx
    r14 = v7547;

    // 0x1422ffedd: shr r14, 0x20
    r14 = t185;

    // 0x1422ffee1: shr r14, cl
    r14 = t186;

    // 0x1422ffee4: xor r14, rbx
    r14 = t187;

    // 0x1422ffee7: imul r14, rsi
    r14 = t188;

    // 0x1422ffeeb: xor r14, rdx
    r14 = t189;

    // 0x1422ffef8: xor rcx, r14
    rcx = t190;

    // 0x1422ffefb: imul r9, r10
    r9 = v7305;

    // 0x1422fff05: or rcx, rdi
    rcx = t191;

    // 0x1422fff08: sete sil
    rsi = t192;

    // 0x1422fff16: xor r11, rdi
    r11 = t193;

    // 0x1422fff19: imul r11, rdi
    r11 = t194;

    // 0x1422fff1d: mov rcx, r11
    rcx = v7643;

    // 0x1422fff20: shr rcx, 0x3c
    rcx = t195;

    // 0x1422fff24: mov r14, r11
    r14 = v7643;

    // 0x1422fff27: shr r14, 0x20
    r14 = t196;

    // 0x1422fff2b: shr r14, cl
    r14 = t197;

    // 0x1422fff2e: xor r14, r11
    r14 = t198;

    // 0x1422fff31: imul r14, rdi
    r14 = t199;

    // 0x1422fff35: xor r14, rdx
    r14 = t200;

    // 0x1422fff47: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v6667;

    // 0x1422fff53: sete bl
    rbx = t201;

    // 0x1422fff56: and ebx, esi
    rbx = t202;

    // 0x1422fff66: imul r9, rcx
    r9 = t203;

    // 0x1422fff74: mov r11, r9
    r11 = v7734;

    // 0x1422fff77: xor r11, rdx
    r11 = t204;

    // 0x1422fff7a: imul r11, rdx
    r11 = t205;

    // 0x1422fff7e: mov rcx, r11
    rcx = v7749;

    // 0x1422fff81: shr rcx, 0x3c
    rcx = t206;

    // 0x1422fff85: mov rsi, r11
    rsi = v7749;

    // 0x1422fff88: shr rsi, 0x20
    rsi = t207;

    // 0x1422fff8c: shr rsi, cl
    rsi = t208;

    // 0x1422fff8f: imul rbx, rax
    rbx = t209;

    // 0x1422fff93: xor rsi, r11
    rsi = t210;

    // 0x1422fff96: imul rsi, rdx
    rsi = t211;

    // 0x1422fffa4: mov r11, r9
    r11 = v7734;

    // 0x1422fffa7: xor r11, rdx
    r11 = t212;

    // 0x1422fffaa: imul r11, rdx
    r11 = t213;

    // 0x1422fffae: mov rcx, r11
    rcx = v7804;

    // 0x1422fffb1: shr rcx, 0x3c
    rcx = t214;

    // 0x1422fffb5: mov rax, r11
    rax = v7804;

    // 0x1422fffb8: shr rax, 0x20
    rax = t215;

    // 0x1422fffbc: shr rax, cl
    rax = t216;

    // 0x1422fffbf: xor rax, r11
    rax = t217;

    // 0x1422fffc2: imul rax, rdx
    rax = t218;

    // 0x1422fffc6: xor rsi, rax
    rsi = t219;

    // 0x1422fffd3: xor rdx, rsi
    rdx = t220;

    // 0x1422fffe0: mov r11, r9
    r11 = v7734;

    // 0x1422fffe3: xor r11, rsi
    r11 = t221;

    // 0x1422fffe6: imul r11, rsi
    r11 = t222;

    // 0x1422fffea: mov rcx, r11
    rcx = v7871;

    // 0x1422fffed: shr rcx, 0x3c
    rcx = t223;

    // 0x1422ffff1: mov r15, r11
    r15 = v7871;

    // 0x1422ffff4: shr r15, 0x20
    r15 = t224;

    // 0x1422ffff8: shr r15, cl
    r15 = t225;

    // 0x1422ffffb: xor r15, r11
    r15 = t226;

    // 0x1422ffffe: imul r15, rsi
    r15 = t227;

    // 0x142300002: xor r15, rax
    r15 = t228;

    // 0x14230000f: xor rcx, r15
    rcx = t229;

    // 0x142300015: mov r8, r10
    r8 = v7251;

    // 0x142300025: sub rsi, rbx
    rsi = t230;

    // 0x142300028: imul rsi, r15
    rsi = v7940;

    // 0x14230002c: or rcx, rdx
    rcx = t231;

    // 0x14230002f: sete r11b
    r11 = t232;

    // 0x14230003d: mov rdi, r9
    rdi = v7734;

    // 0x142300040: xor rdi, r10
    rdi = t233;

    // 0x142300043: imul rdi, r10
    rdi = t234;

    // 0x142300047: mov rcx, rdi
    rcx = v7972;

    // 0x14230004a: shr rcx, 0x3c
    rcx = t235;

    // 0x14230004e: mov rdx, rdi
    rdx = v7972;

    // 0x142300051: shr rdx, 0x20
    rdx = t236;

    // 0x142300055: shr rdx, cl
    rdx = t237;

    // 0x142300058: mov rcx, qword ptr [r12]
    rcx = v7017;

    // 0x142300060: mov rcx, qword ptr [r12 + 0xc0]
    rcx = v2390;

    // 0x14230006c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v6809;

    // 0x14230007c: mov r13, qword ptr [rbp - 0x38]
    r13 = v7331;

    // 0x142300080: mov r14, qword ptr [rbp - 0x20]
    r14 = v7603;

    // 0x142300088: xor rdx, rdi
    rdx = t238;

    // 0x14230008b: imul rdx, r10
    rdx = t239;

    // 0x14230008f: and r8b, r11b
    r8 = t240;

    // 0x142300092: xor rdx, rax
    rdx = t241;

    // 0x1423000a4: sete dil
    rdi = t242;

    // 0x1423000a8: movzx ecx, r8b
    rcx = t243;

    // 0x1423000ac: and edi, ecx
    rdi = t244;

    // 0x1423000b8: xor r9, rdx
    r9 = t245;

    // 0x1423000bb: imul r9, rdx
    r9 = t246;

    // 0x1423000bf: mov rcx, r9
    rcx = v8122;

    // 0x1423000c2: shr rcx, 0x3c
    rcx = t247;

    // 0x1423000c6: mov r8, r9
    r8 = v8122;

    // 0x1423000c9: shr r8, 0x20
    r8 = t248;

    // 0x1423000cd: shr r8, cl
    r8 = t249;

    // 0x1423000d0: xor r8, r9
    r8 = t250;

    // 0x1423000d3: imul r8, rdx
    r8 = t251;

    // 0x1423000d7: xor r8, rax
    r8 = t252;

    // 0x1423000e4: add rcx, r8
    rcx = t253;

    // 0x1423000e7: sub r8, rbx
    r8 = t254;

    // 0x1423000ea: sub r8, rsi
    r8 = t255;

    // 0x1423000f7: add rdx, r8
    rdx = t256;

    // 0x1423000fa: mov r8, qword ptr [rbp - 8]
    r8 = v8001;

    // 0x1423000fe: add rbx, r8
    rbx = t257;

    // 0x142300101: add rbx, rsi
    rbx = t258;

    // 0x14230010e: add rax, rbx
    rax = t259;

    // 0x142300111: imul rdx, rdi
    rdx = t260;

    // 0x142300115: add rax, rdx
    rax = t261;

    // 0x142300118: or r15, rdi
    r15 = t262;

    // 0x14230011b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v7215;

    // 0x142300129: imul rsi, rdx
    rsi = t263;

    // 0x14230012d: imul rsi, r15
    rsi = t264;

    // 0x142300131: add rsi, rdx
    rsi = t265;

    // 0x142300140: mov rdx, qword ptr [rbp - 0x30]
    rdx = v7707;

    // 0x14230014e: imul rsi, rdx
    rsi = t266;

    // 0x142300152: imul rsi, r15
    rsi = t267;

    // 0x142300156: add rsi, rdx
    rsi = t268;

    // 0x14230016b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v8027;

    // 0x14230016f: imul rdx, rsi
    rdx = t269;

    // 0x142300173: imul rdx, r15
    rdx = t270;

    // 0x142300177: add rdx, rsi
    rdx = t271;

    // 0x1423001a5: imul rcx, rdi
    rcx = t272;

    // 0x1423001a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v8014;

    // 0x1423001ad: add r8, rsi
    r8 = t273;

    // 0x1423001ba: add rdx, r8
    rdx = t274;

    // 0x1423001bd: add rdx, rcx
    rdx = t275;

    // 0x1423001d2: imul rcx, r15
    rcx = t276;

    // 0x1423001d6: add rcx, rsi
    rcx = t277;

    // 0x1423001e3: add rdx, rcx
    rdx = t278;

    // 0x1423001e6: add rdx, rax
    rdx = t279;

    // 0x1423001ed: pop rbp
    rbp = v7188;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v8367;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8410;

    // 0x14038d534: mov rsp, r12
    rsp = v7015;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t280;
    zmm0 = t281;
    zmm0 = t282;
    zmm0 = t283;
    zmm0 = t284;
    zmm0 = t285;
    zmm0 = t286;
    zmm0 = t287;
    zmm0 = t288;
    zmm0 = t289;
    zmm0 = t290;

    // 0x14038d56b: mov r12, rsp
    r12 = v9282;

    // 0x141d1f0bd: mov rax, qword ptr [r12]
    rax = v8237;

    // 0x141d1f0cb: add rcx, rax
    rcx = t291;

    // 0x141d1f0dc: add rdx, rax
    rdx = t292;

    // 0x141d1f0e7: add rcx, qword ptr [r12 + 0xc0]
    rcx = t293;

    // 0x141d1f0f9: add rax, rcx
    rax = t294;

    // 0x1422ffd83: mov rbp, rsp
    rbp = v9374;

    // 0x1422ffd8a: mov rsi, qword ptr [r12 + 0xa8]
    rsi = v8264;

    // 0x1422ffd96: mov r11, qword ptr [r12 + 0xe8]
    r11 = v2051;

    // 0x1422ffd9e: mov rcx, qword ptr [r12 + 0x198]
    rcx = v9335;

    // 0x1422ffdb5: seta dl
    rdx = t295;

    // 0x1422ffdb8: mov r10, rdx
    r10 = v9430;

    // 0x1422ffdc5: xor rax, rcx
    rax = t296;

    // 0x1422ffdc8: mov rdx, rcx
    rdx = v9411;

    // 0x1422ffdd8: imul rcx, rsi
    rcx = t297;

    // 0x1422ffde0: sub rcx, rsi
    rcx = t298;

    // 0x1422ffded: add rsi, rax
    rsi = t299;

    // 0x1422ffdf0: add rsi, rcx
    rsi = t300;

    // 0x1422ffdf3: mov r9, rsi
    r9 = v9478;

    // 0x1422ffe00: xor rax, rdx
    rax = t301;

    // 0x1422ffe03: mov r8, rdx
    r8 = v9443;

    // 0x1422ffe14: add rcx, rax
    rcx = t302;

    // 0x1422ffe25: mov rdi, r11
    rdi = v9409;

    // 0x1422ffe28: xor rdi, rax
    rdi = t303;

    // 0x1422ffe2b: imul rdi, rax
    rdi = t304;

    // 0x1422ffe2f: mov rcx, rdi
    rcx = v9542;

    // 0x1422ffe32: shr rcx, 0x3c
    rcx = t305;

    // 0x1422ffe36: mov rsi, rdi
    rsi = v9542;

    // 0x1422ffe39: shr rsi, 0x20
    rsi = t306;

    // 0x1422ffe3d: shr rsi, cl
    rsi = t307;

    // 0x1422ffe4a: mov r14, r11
    r14 = v9409;

    // 0x1422ffe4d: xor r14, rbx
    r14 = t308;

    // 0x1422ffe50: imul r14, rbx
    r14 = t309;

    // 0x1422ffe54: mov rcx, r14
    rcx = v9582;

    // 0x1422ffe57: shr rcx, 0x3c
    rcx = t310;

    // 0x1422ffe5b: mov rdx, r14
    rdx = v9582;

    // 0x1422ffe5e: shr rdx, 0x20
    rdx = t311;

    // 0x1422ffe62: shr rdx, cl
    rdx = t312;

    // 0x1422ffe65: xor rsi, rdi
    rsi = t313;

    // 0x1422ffe68: imul rsi, rax
    rsi = t314;

    // 0x1422ffe6c: xor rdx, r14
    rdx = t315;

    // 0x1422ffe6f: imul rdx, rbx
    rdx = t316;

    // 0x1422ffe73: xor rsi, rdx
    rsi = t317;

    // 0x1422ffe80: add rax, rsi
    rax = t318;

    // 0x1422ffe8d: mov rdi, r11
    rdi = v9409;

    // 0x1422ffe90: xor rdi, rsi
    rdi = t319;

    // 0x1422ffe93: imul rdi, rsi
    rdi = t320;

    // 0x1422ffe97: mov rcx, rdi
    rcx = v9661;

    // 0x1422ffe9a: shr rcx, 0x3c
    rcx = t321;

    // 0x1422ffe9e: mov rbx, rdi
    rbx = v9661;

    // 0x1422ffea1: shr rbx, 0x20
    rbx = t322;

    // 0x1422ffea5: shr rbx, cl
    rbx = t323;

    // 0x1422ffea8: xor rbx, rdi
    rbx = t324;

    // 0x1422ffeab: imul rbx, rsi
    rbx = t325;

    // 0x1422ffeaf: xor rbx, rdx
    rbx = t326;

    // 0x1422ffebc: xor rdi, rbx
    rdi = t327;

    // 0x1422ffec9: mov rbx, r11
    rbx = v9409;

    // 0x1422ffecc: xor rbx, rsi
    rbx = t328;

    // 0x1422ffecf: imul rbx, rsi
    rbx = t329;

    // 0x1422ffed3: mov rcx, rbx
    rcx = v9728;

    // 0x1422ffed6: shr rcx, 0x3c
    rcx = t330;

    // 0x1422ffeda: mov r14, rbx
    r14 = v9728;

    // 0x1422ffedd: shr r14, 0x20
    r14 = t331;

    // 0x1422ffee1: shr r14, cl
    r14 = t332;

    // 0x1422ffee4: xor r14, rbx
    r14 = t333;

    // 0x1422ffee7: imul r14, rsi
    r14 = t334;

    // 0x1422ffeeb: xor r14, rdx
    r14 = t335;

    // 0x1422ffef8: xor rcx, r14
    rcx = t336;

    // 0x1422ffefb: imul r9, r10
    r9 = t337;

    // 0x1422fff05: or rcx, rdi
    rcx = t338;

    // 0x1422fff08: sete sil
    rsi = t339;

    // 0x1422fff16: xor r11, rdi
    r11 = t340;

    // 0x1422fff19: imul r11, rdi
    r11 = t341;

    // 0x1422fff1d: mov rcx, r11
    rcx = v9824;

    // 0x1422fff20: shr rcx, 0x3c
    rcx = t342;

    // 0x1422fff24: mov r14, r11
    r14 = v9824;

    // 0x1422fff27: shr r14, 0x20
    r14 = t343;

    // 0x1422fff2b: shr r14, cl
    r14 = t344;

    // 0x1422fff2e: xor r14, r11
    r14 = t345;

    // 0x1422fff31: imul r14, rdi
    r14 = t346;

    // 0x1422fff35: xor r14, rdx
    r14 = t347;

    // 0x1422fff47: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v8306;

    // 0x1422fff53: sete bl
    rbx = t348;

    // 0x1422fff56: and ebx, esi
    rbx = t349;

    // 0x1422fff66: imul r9, rcx
    r9 = t350;

    // 0x1422fff74: mov r11, r9
    r11 = v9915;

    // 0x1422fff77: xor r11, rdx
    r11 = t351;

    // 0x1422fff7a: imul r11, rdx
    r11 = t352;

    // 0x1422fff7e: mov rcx, r11
    rcx = v9930;

    // 0x1422fff81: shr rcx, 0x3c
    rcx = t353;

    // 0x1422fff85: mov rsi, r11
    rsi = v9930;

    // 0x1422fff88: shr rsi, 0x20
    rsi = t354;

    // 0x1422fff8c: shr rsi, cl
    rsi = t355;

    // 0x1422fff8f: imul rbx, rax
    rbx = t356;

    // 0x1422fff93: xor rsi, r11
    rsi = t357;

    // 0x1422fff96: imul rsi, rdx
    rsi = t358;

    // 0x1422fffa4: mov r11, r9
    r11 = v9915;

    // 0x1422fffa7: xor r11, rdx
    r11 = t359;

    // 0x1422fffaa: imul r11, rdx
    r11 = t360;

    // 0x1422fffae: mov rcx, r11
    rcx = v9985;

    // 0x1422fffb1: shr rcx, 0x3c
    rcx = t361;

    // 0x1422fffb5: mov rax, r11
    rax = v9985;

    // 0x1422fffb8: shr rax, 0x20
    rax = t362;

    // 0x1422fffbc: shr rax, cl
    rax = t363;

    // 0x1422fffbf: xor rax, r11
    rax = t364;

    // 0x1422fffc2: imul rax, rdx
    rax = t365;

    // 0x1422fffc6: xor rsi, rax
    rsi = t366;

    // 0x1422fffd3: xor rdx, rsi
    rdx = t367;

    // 0x1422fffe0: mov r11, r9
    r11 = v9915;

    // 0x1422fffe3: xor r11, rsi
    r11 = t368;

    // 0x1422fffe6: imul r11, rsi
    r11 = t369;

    // 0x1422fffea: mov rcx, r11
    rcx = v10052;

    // 0x1422fffed: shr rcx, 0x3c
    rcx = t370;

    // 0x1422ffff1: mov r15, r11
    r15 = v10052;

    // 0x1422ffff4: shr r15, 0x20
    r15 = t371;

    // 0x1422ffff8: shr r15, cl
    r15 = t372;

    // 0x1422ffffb: xor r15, r11
    r15 = t373;

    // 0x1422ffffe: imul r15, rsi
    r15 = t374;

    // 0x142300002: xor r15, rax
    r15 = t375;

    // 0x14230000f: xor rcx, r15
    rcx = t376;

    // 0x142300012: mov r15d, r8d
    r15 = t377;

    // 0x142300015: mov r8, r10
    r8 = v9432;

    // 0x142300018: and r15d, r8d
    r15 = t378;

    // 0x142300025: sub rsi, rbx
    rsi = t379;

    // 0x142300028: imul rsi, r15
    rsi = t380;

    // 0x14230002c: or rcx, rdx
    rcx = t381;

    // 0x14230002f: sete r11b
    r11 = t382;

    // 0x14230003d: mov rdi, r9
    rdi = v9915;

    // 0x142300040: xor rdi, r10
    rdi = t383;

    // 0x142300043: imul rdi, r10
    rdi = t384;

    // 0x142300047: mov rcx, rdi
    rcx = v10155;

    // 0x14230004a: shr rcx, 0x3c
    rcx = t385;

    // 0x14230004e: mov rdx, rdi
    rdx = v10155;

    // 0x142300051: shr rdx, 0x20
    rdx = t386;

    // 0x142300055: shr rdx, cl
    rdx = t387;

    // 0x142300058: mov rcx, qword ptr [r12]
    rcx = v9314;

    // 0x14230006c: mov rcx, qword ptr [r12 + 0x170]
    rcx = v8337;

    // 0x14230007c: mov r13, qword ptr [rbp - 0x38]
    r13 = v9512;

    // 0x142300080: mov r14, qword ptr [rbp - 0x20]
    r14 = v9784;

    // 0x142300088: xor rdx, rdi
    rdx = t388;

    // 0x14230008b: imul rdx, r10
    rdx = t389;

    // 0x14230008f: and r8b, r11b
    r8 = t390;

    // 0x142300092: xor rdx, rax
    rdx = t391;

    // 0x1423000a4: sete dil
    rdi = t392;

    // 0x1423000a8: movzx ecx, r8b
    rcx = t393;

    // 0x1423000ac: and edi, ecx
    rdi = t394;

    // 0x1423000b8: xor r9, rdx
    r9 = t395;

    // 0x1423000bb: imul r9, rdx
    r9 = t396;

    // 0x1423000bf: mov rcx, r9
    rcx = v10305;

    // 0x1423000c2: shr rcx, 0x3c
    rcx = t397;

    // 0x1423000c6: mov r8, r9
    r8 = v10305;

    // 0x1423000c9: shr r8, 0x20
    r8 = t398;

    // 0x1423000cd: shr r8, cl
    r8 = t399;

    // 0x1423000d0: xor r8, r9
    r8 = t400;

    // 0x1423000d3: imul r8, rdx
    r8 = t401;

    // 0x1423000d7: xor r8, rax
    r8 = t402;

    // 0x1423000e4: add rcx, r8
    rcx = t403;

    // 0x1423000e7: sub r8, rbx
    r8 = t404;

    // 0x1423000ea: sub r8, rsi
    r8 = t405;

    // 0x1423000f7: add rdx, r8
    rdx = t406;

    // 0x1423000fa: mov r8, qword ptr [rbp - 8]
    r8 = v10184;

    // 0x1423000fe: add rbx, r8
    rbx = t407;

    // 0x142300101: add rbx, rsi
    rbx = t408;

    // 0x14230010e: add rax, rbx
    rax = t409;

    // 0x142300111: imul rdx, rdi
    rdx = t410;

    // 0x142300115: add rax, rdx
    rax = t411;

    // 0x142300118: or r15, rdi
    r15 = t412;

    // 0x14230011b: mov rdx, qword ptr [rbp - 0x40]
    rdx = v9396;

    // 0x142300129: imul rsi, rdx
    rsi = t413;

    // 0x14230012d: imul rsi, r15
    rsi = t414;

    // 0x142300131: add rsi, rdx
    rsi = t415;

    // 0x142300140: mov rdx, qword ptr [rbp - 0x30]
    rdx = v9888;

    // 0x14230014e: imul rsi, rdx
    rsi = t416;

    // 0x142300152: imul rsi, r15
    rsi = t417;

    // 0x142300156: add rsi, rdx
    rsi = t418;

    // 0x14230016b: mov rsi, qword ptr [rbp - 0x10]
    rsi = v10210;

    // 0x14230016f: imul rdx, rsi
    rdx = t419;

    // 0x142300173: imul rdx, r15
    rdx = t420;

    // 0x142300177: add rdx, rsi
    rdx = t421;

    // 0x14230018c: xor rdx, qword ptr [rbp - 0x28]
    rdx = t422;

    // 0x14230019a: add rsi, rdx
    rsi = t423;

    // 0x1423001a5: imul rcx, rdi
    rcx = t424;

    // 0x1423001a9: mov rsi, qword ptr [rbp - 0x18]
    rsi = v10197;

    // 0x1423001ad: add r8, rsi
    r8 = t425;

    // 0x1423001ba: add rdx, r8
    rdx = t426;

    // 0x1423001bd: add rdx, rcx
    rdx = t427;

    // 0x1423001d2: imul rcx, r15
    rcx = t428;

    // 0x1423001d6: add rcx, rsi
    rcx = t429;

    // 0x1423001e3: add rdx, rcx
    rdx = t430;

    // 0x1423001e6: add rdx, rax
    rdx = t431;

    // 0x1423001ed: pop rbp
    rbp = v8469;

    // 0x1404266ca: mov rsp, r12
    rsp = v9291;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v5953;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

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
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10489;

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

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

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
    rdx = v10520;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1404266da: ret
    rsp = 0x7fff001ff050;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t432;
    *(uint8_t*)0x7fff001fee4e = t433;
    *(uint8_t*)0x7fff001fee4d = t434;
    *(uint8_t*)0x7fff001fee4c = t435;
    *(uint8_t*)0x7fff001fee4b = t436;
    *(uint8_t*)0x7fff001fee4a = t437;
    *(uint8_t*)0x7fff001fee49 = t438;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t439;
    *(uint8_t*)0x7fff001fee76 = t440;
    *(uint8_t*)0x7fff001fee75 = t441;
    *(uint8_t*)0x7fff001fee74 = t442;
    *(uint8_t*)0x7fff001fee73 = t443;
    *(uint8_t*)0x7fff001fee72 = t444;
    *(uint8_t*)0x7fff001fee71 = t445;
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
    *(uint8_t*)0x7fff001fee97 = t446;
    *(uint8_t*)0x7fff001fee96 = t447;
    *(uint8_t*)0x7fff001fee95 = t448;
    *(uint8_t*)0x7fff001fee94 = t449;
    *(uint8_t*)0x7fff001fee93 = t450;
    *(uint8_t*)0x7fff001fee92 = t451;
    *(uint8_t*)0x7fff001fee91 = t452;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t453;
    *(uint8_t*)0x7fff001feece = t454;
    *(uint8_t*)0x7fff001feecd = t455;
    *(uint8_t*)0x7fff001feecc = t456;
    *(uint8_t*)0x7fff001feecb = t457;
    *(uint8_t*)0x7fff001feeca = t458;
    *(uint8_t*)0x7fff001feec9 = t459;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t460;
    *(uint8_t*)0x7fff001fee26 = t461;
    *(uint8_t*)0x7fff001fee25 = t462;
    *(uint8_t*)0x7fff001fee24 = t463;
    *(uint8_t*)0x7fff001fee23 = t464;
    *(uint8_t*)0x7fff001fee22 = t465;
    *(uint8_t*)0x7fff001fee21 = t466;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t467;
    *(uint8_t*)0x7fff001fef2e = t468;
    *(uint8_t*)0x7fff001fef2d = t469;
    *(uint8_t*)0x7fff001fef2c = t470;
    *(uint8_t*)0x7fff001fef2b = t471;
    *(uint8_t*)0x7fff001fef2a = t472;
    *(uint8_t*)0x7fff001fef29 = t473;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t474;
    *(uint8_t*)0x7fff001fef3e = t475;
    *(uint8_t*)0x7fff001fef3d = t476;
    *(uint8_t*)0x7fff001fef3c = t477;
    *(uint8_t*)0x7fff001fef3b = t478;
    *(uint8_t*)0x7fff001fef3a = t479;
    *(uint8_t*)0x7fff001fef39 = t480;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t481;
    *(uint8_t*)0x7fff001fef46 = t482;
    *(uint8_t*)0x7fff001fef45 = t483;
    *(uint8_t*)0x7fff001fef44 = t484;
    *(uint8_t*)0x7fff001fef43 = t485;
    *(uint8_t*)0x7fff001fef42 = t486;
    *(uint8_t*)0x7fff001fef41 = t487;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t488;
    *(uint8_t*)0x7fff001fef66 = t489;
    *(uint8_t*)0x7fff001fef65 = t490;
    *(uint8_t*)0x7fff001fef64 = t491;
    *(uint8_t*)0x7fff001fef63 = t492;
    *(uint8_t*)0x7fff001fef62 = t493;
    *(uint8_t*)0x7fff001fef61 = t494;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t495;
    *(uint8_t*)0x7fff001fef96 = t496;
    *(uint8_t*)0x7fff001fef95 = t497;
    *(uint8_t*)0x7fff001fef94 = t498;
    *(uint8_t*)0x7fff001fef93 = t499;
    *(uint8_t*)0x7fff001fef92 = t500;
    *(uint8_t*)0x7fff001fef91 = t501;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t502;
    *(uint8_t*)0x7fff001fef9e = t503;
    *(uint8_t*)0x7fff001fef9d = t504;
    *(uint8_t*)0x7fff001fef9c = t505;
    *(uint8_t*)0x7fff001fef9b = t506;
    *(uint8_t*)0x7fff001fef9a = t507;
    *(uint8_t*)0x7fff001fef99 = t508;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t509;
    *(uint8_t*)0x7fff001fefb6 = t510;
    *(uint8_t*)0x7fff001fefb5 = t511;
    *(uint8_t*)0x7fff001fefb4 = t512;
    *(uint8_t*)0x7fff001fefb3 = t513;
    *(uint8_t*)0x7fff001fefb2 = t514;
    *(uint8_t*)0x7fff001fefb1 = t515;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403f7cef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1401ad41f: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1401ad430: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140855b72: push rbp
    *(uint8_t*)0x7fff001fee37 = t488;
    *(uint8_t*)0x7fff001fee36 = t489;
    *(uint8_t*)0x7fff001fee35 = t490;
    *(uint8_t*)0x7fff001fee34 = t491;
    *(uint8_t*)0x7fff001fee33 = t492;
    *(uint8_t*)0x7fff001fee32 = t493;
    *(uint8_t*)0x7fff001fee31 = t494;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140855b81: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = 0x21;
    *(uint8_t*)0x7fff001fedce = 0x74;
    *(uint8_t*)0x7fff001fedcd = 0x72;
    *(uint8_t*)0x7fff001fedcc = 0xc5;
    *(uint8_t*)0x7fff001fedcb = 0x88;
    *(uint8_t*)0x7fff001fedca = 0x3;
    *(uint8_t*)0x7fff001fedc9 = 0x93;
    *(uint64_t*)0x7fff001fedc8 = v2792;

    // 0x140855b8a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t516;
    *(uint8_t*)0x7fff001fee06 = t517;
    *(uint8_t*)0x7fff001fee05 = t518;
    *(uint8_t*)0x7fff001fee04 = t519;
    *(uint8_t*)0x7fff001fee03 = t520;
    *(uint8_t*)0x7fff001fee02 = t521;
    *(uint8_t*)0x7fff001fee01 = t522;
    *(uint64_t*)0x7fff001fee00 = v2805;

    // 0x140855bbb: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2953648b372693d0;

    // 0x140855bd3: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v2818;

    // 0x140855bda: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v2869;

    // 0x140855c18: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x7f;
    *(uint8_t*)0x7fff001fed3c = 0xff;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x1f;
    *(uint8_t*)0x7fff001fed39 = 0xee;
    *(uint64_t*)0x7fff001fed38 = v2833;

    // 0x140855c26: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v2954;

    // 0x140855c35: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t523;
    *(uint8_t*)0x7fff001fedd6 = t524;
    *(uint8_t*)0x7fff001fedd5 = t525;
    *(uint8_t*)0x7fff001fedd4 = t526;
    *(uint8_t*)0x7fff001fedd3 = t527;
    *(uint8_t*)0x7fff001fedd2 = t528;
    *(uint8_t*)0x7fff001fedd1 = t529;
    *(uint64_t*)0x7fff001fedd0 = v2971;

    // 0x140855c39: mov qword ptr [rdi + rsi], r8
    *(uint64_t*)0x7fff001fed28 = v2935;

    // 0x140855c70: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v3006;

    // 0x140855c81: mov qword ptr [r8 + rdi], rsi
    *(uint64_t*)0x7fff001fed28 = v2916;

    // 0x140855c92: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0x24;
    *(uint8_t*)0x7fff001fed44 = 0xe;
    *(uint8_t*)0x7fff001fed43 = 0xd;
    *(uint8_t*)0x7fff001fed42 = 0xa5;
    *(uint8_t*)0x7fff001fed41 = 0xbb;
    *(uint64_t*)0x7fff001fed40 = v3084;

    // 0x140855c99: mov qword ptr [rbp - 0x20], r11
    *(uint64_t*)0x7fff001fee10 = v2820;

    // 0x140855d03: cmp ecx, 1
    *(bytes<0>*)<sym> = 0x187a3;

    // 0x140855d0b: cmp ebx, ecx
    *(bytes<0>*)<sym> = 0x55f0;

    // 0x140855e50: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v3658;

    // 0x140855e7f: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v3727;

    // 0x140855f4d: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v3959;

    // 0x140855f56: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xef;
    *(uint8_t*)0x7fff001fed7e = 0xdf;
    *(uint8_t*)0x7fff001fed7d = 0x2f;
    *(uint8_t*)0x7fff001fed7c = 0xf7;
    *(uint8_t*)0x7fff001fed7b = 0xff;
    *(uint8_t*)0x7fff001fed7a = 0xdf;
    *(uint8_t*)0x7fff001fed79 = 0xd5;
    *(uint64_t*)0x7fff001fed78 = v3985;

    // 0x140855f6e: mov qword ptr [rbp - 0x98], r11
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3873;

    // 0x140855fa4: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = 0xc6;
    *(uint8_t*)0x7fff001fed86 = 0x8b;
    *(uint8_t*)0x7fff001fed85 = 0x9c;
    *(uint8_t*)0x7fff001fed84 = 0x20;
    *(uint8_t*)0x7fff001fed83 = 0x3d;
    *(uint8_t*)0x7fff001fed82 = 0x94;
    *(uint8_t*)0x7fff001fed81 = 0xd;
    *(uint64_t*)0x7fff001fed80 = v4076;

    // 0x140855fd6: mov qword ptr [rbp - 0xa0], rdx
    *(uint8_t*)0x7fff001fed97 = 0x3f;
    *(uint8_t*)0x7fff001fed96 = 0x68;
    *(uint8_t*)0x7fff001fed95 = 0x3;
    *(uint8_t*)0x7fff001fed94 = 0x97;
    *(uint8_t*)0x7fff001fed93 = 0x5;
    *(uint8_t*)0x7fff001fed92 = 0x53;
    *(uint8_t*)0x7fff001fed91 = 0xd8;
    *(uint64_t*)0x7fff001fed90 = v4126;

    // 0x14085600f: mov qword ptr [rbp - 0xc0], rdi
    *(uint8_t*)0x7fff001fed77 = 0x5;
    *(uint8_t*)0x7fff001fed76 = 0x6b;
    *(uint8_t*)0x7fff001fed75 = 0xad;
    *(uint8_t*)0x7fff001fed74 = 0x23;
    *(uint8_t*)0x7fff001fed73 = 0x7e;
    *(uint8_t*)0x7fff001fed72 = 0xf4;
    *(uint8_t*)0x7fff001fed71 = 0x67;
    *(uint64_t*)0x7fff001fed70 = v4196;

    // 0x1408560c1: mov qword ptr [rbp - 0x58], r13
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4105;

    // 0x1408560c8: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v3616;

    // 0x1408560d2: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4429;

    // 0x1408560f0: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v4471;

    // 0x1408560f7: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v4486;

    // 0x140856128: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t530;
    *(uint8_t*)0x7fff001fed66 = t531;
    *(uint8_t*)0x7fff001fed65 = t532;
    *(uint8_t*)0x7fff001fed64 = t533;
    *(uint8_t*)0x7fff001fed63 = t534;
    *(uint8_t*)0x7fff001fed62 = t535;
    *(uint8_t*)0x7fff001fed61 = t536;
    *(uint64_t*)0x7fff001fed60 = v4544;

    // 0x140856171: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed6f = t537;
    *(uint8_t*)0x7fff001fed6e = t538;
    *(uint8_t*)0x7fff001fed6d = t539;
    *(uint8_t*)0x7fff001fed6c = t540;
    *(uint8_t*)0x7fff001fed6b = t541;
    *(uint8_t*)0x7fff001fed6a = t542;
    *(uint8_t*)0x7fff001fed69 = t543;
    *(uint64_t*)0x7fff001fed68 = v4626;

    // 0x140856180: and ecx, ebx
    *(bytes<0>*)<sym> = t544;

    // 0x140856185: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t545;
    *(uint8_t*)0x7fff001fee0e = t546;
    *(uint8_t*)0x7fff001fee0d = t547;
    *(uint8_t*)0x7fff001fee0c = t548;
    *(uint8_t*)0x7fff001fee0b = t549;
    *(uint8_t*)0x7fff001fee0a = t550;
    *(uint8_t*)0x7fff001fee09 = t551;
    *(uint64_t*)0x7fff001fee08 = v4649;

    // 0x140856283: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v4956;

    // 0x1408562d0: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xad73c00990da91a7;

    // 0x1408562e4: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v5076;

    // 0x140856317: mov qword ptr [rbp - 0xa8], r8
    *(uint8_t*)0x7fff001fed8f = 0xf7;
    *(uint8_t*)0x7fff001fed8e = 0x2f;
    *(uint8_t*)0x7fff001fed8d = 0x96;
    *(uint8_t*)0x7fff001fed8c = 0xf4;
    *(uint8_t*)0x7fff001fed8b = 0x1e;
    *(uint8_t*)0x7fff001fed8a = 0xb9;
    *(uint8_t*)0x7fff001fed89 = 0x1c;
    *(uint64_t*)0x7fff001fed88 = v5147;

    // 0x140856342: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xb00640b1e2784cd0;

    // 0x140856412: mov qword ptr [rbp - 8], rax
    *(uint64_t*)0x7fff001fee28 = v5427;

    // 0x14085645e: cmp r13, rax
    *(bytes<0>*)<sym> = t552;

    // 0x14085649c: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t553;
    *(uint8_t*)0x7fff001fedae = t554;
    *(uint8_t*)0x7fff001fedad = t555;
    *(uint8_t*)0x7fff001fedac = t556;
    *(uint8_t*)0x7fff001fedab = t557;
    *(uint8_t*)0x7fff001fedaa = t558;
    *(uint8_t*)0x7fff001feda9 = t559;
    *(uint64_t*)0x7fff001feda8 = v5599;

    // 0x1408564dd: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t560;
    *(uint8_t*)0x7fff001fedb6 = t561;
    *(uint8_t*)0x7fff001fedb5 = t562;
    *(uint8_t*)0x7fff001fedb4 = t563;
    *(uint8_t*)0x7fff001fedb3 = t564;
    *(uint8_t*)0x7fff001fedb2 = t565;
    *(uint8_t*)0x7fff001fedb1 = t566;
    *(uint64_t*)0x7fff001fedb0 = v5693;

    // 0x1408564e5: mov eax, r10d
    *(bytes<0>*)<sym> = t567;

    // 0x1408564e8: and eax, 0xa297bf3
    *(bytes<0>*)<sym> = t568;

    // 0x140856524: and r8d, 0x79974587
    *(bytes<0>*)<sym> = t569;

    // 0x14085652b: cmp rdx, rdi
    *(bytes<0>*)<sym> = t570;

    // 0x14085652e: adc eax, 0
    *(bytes<0>*)<sym> = t571;

    // 0x140856534: cmp rdx, rcx
    *(bytes<0>*)<sym> = t572;

    // 0x140856537: sbb eax, r8d
    *(bytes<0>*)<sym> = t573;

    // 0x140856549: mov qword ptr [rsi + rdi - 0x40], rdx
    *(uint8_t*)0x7fff001fed2f = 0x3f;
    *(uint8_t*)0x7fff001fed2e = 0x68;
    *(uint8_t*)0x7fff001fed2d = 0x3;
    *(uint8_t*)0x7fff001fed2c = 0x97;
    *(uint8_t*)0x7fff001fed2b = 0x5;
    *(uint8_t*)0x7fff001fed2a = 0x53;
    *(uint8_t*)0x7fff001fed29 = 0xd8;
    *(uint64_t*)0x7fff001fed28 = v5838;

    // 0x14085654e: add eax, 0x7ccba2c3
    *(bytes<0>*)<sym> = t574;

    // 0x140856579: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5691;

    // 0x1408565de: or edi, ecx
    *(bytes<0>*)<sym> = t575;

    // 0x14085660a: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v6089;

    // 0x1408568ca: mov qword ptr [r12], rsi
    *(uint8_t*)0x7fff001fee47 = t576;
    *(uint8_t*)0x7fff001fee46 = t577;
    *(uint8_t*)0x7fff001fee45 = t578;
    *(uint8_t*)0x7fff001fee44 = t579;
    *(uint8_t*)0x7fff001fee43 = t580;
    *(uint8_t*)0x7fff001fee42 = t581;
    *(uint8_t*)0x7fff001fee41 = t582;
    *(uint64_t*)0x7fff001fee40 = v7017;

    // 0x1408568ce: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t583;
    *(uint8_t*)0x7fff001fee4e = t584;
    *(uint8_t*)0x7fff001fee4d = t585;
    *(uint8_t*)0x7fff001fee4c = t586;
    *(uint8_t*)0x7fff001fee4b = t587;
    *(uint8_t*)0x7fff001fee4a = t588;
    *(uint8_t*)0x7fff001fee49 = t589;
    *(uint64_t*)0x7fff001fee48 = v5953;

    // 0x1408568d3: mov qword ptr [r12 + 0xa8], r14
    *(uint8_t*)0x7fff001feeef = t590;
    *(uint8_t*)0x7fff001feeee = t591;
    *(uint8_t*)0x7fff001feeed = t592;
    *(uint8_t*)0x7fff001feeec = t593;
    *(uint8_t*)0x7fff001feeeb = t594;
    *(uint8_t*)0x7fff001feeea = t595;
    *(uint8_t*)0x7fff001feee9 = t596;
    *(uint64_t*)0x7fff001feee8 = v6153;

    // 0x1408568db: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t597;
    *(uint8_t*)0x7fff001fef36 = t598;
    *(uint8_t*)0x7fff001fef35 = t599;
    *(uint8_t*)0x7fff001fef34 = t600;
    *(uint8_t*)0x7fff001fef33 = t601;
    *(uint8_t*)0x7fff001fef32 = t602;
    *(uint8_t*)0x7fff001fef31 = t603;
    *(uint64_t*)0x7fff001fef30 = v6667;

    // 0x1408568e3: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t604;
    *(uint8_t*)0x7fff001fefb6 = t605;
    *(uint8_t*)0x7fff001fefb5 = t606;
    *(uint8_t*)0x7fff001fefb4 = t607;
    *(uint8_t*)0x7fff001fefb3 = t608;
    *(uint8_t*)0x7fff001fefb2 = t609;
    *(uint8_t*)0x7fff001fefb1 = t610;
    *(uint64_t*)0x7fff001fefb0 = v6809;

    // 0x1408568eb: mov qword ptr [r12 + 0x198], rdi
    *(uint64_t*)0x7fff001fefd8 = v6949;

    // 0x1408568f3: mov qword ptr [r12 + 0x1a0], r9
    *(uint64_t*)0x7fff001fefe0 = v6991;

    // 0x1422ffd82: push rbp
    *(uint8_t*)0x7fff001fee37 = t611;
    *(uint8_t*)0x7fff001fee36 = t612;
    *(uint8_t*)0x7fff001fee35 = t613;
    *(uint8_t*)0x7fff001fee34 = t614;
    *(uint8_t*)0x7fff001fee33 = t615;
    *(uint8_t*)0x7fff001fee32 = t616;
    *(uint8_t*)0x7fff001fee31 = t617;
    *(uint64_t*)0x7fff001fee30 = v7188;

    // 0x1422ffd92: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = t618;
    *(uint8_t*)0x7fff001fedf6 = t619;
    *(uint8_t*)0x7fff001fedf5 = t620;
    *(uint8_t*)0x7fff001fedf4 = t621;
    *(uint8_t*)0x7fff001fedf3 = t622;
    *(uint8_t*)0x7fff001fedf2 = t623;
    *(uint8_t*)0x7fff001fedf1 = t624;
    *(uint64_t*)0x7fff001fedf0 = v7215;

    // 0x1422ffdb2: cmp rcx, rax
    *(bytes<0>*)<sym> = 0x247a3cc6b50165ac;

    // 0x1422ffe06: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = 0x99;
    *(uint8_t*)0x7fff001fee0e = 0x20;
    *(uint8_t*)0x7fff001fee0d = 0xf7;
    *(uint8_t*)0x7fff001fee0c = 0xb9;
    *(uint8_t*)0x7fff001fee0b = 0x35;
    *(uint8_t*)0x7fff001fee0a = 0xc5;
    *(uint8_t*)0x7fff001fee09 = 0xd;
    *(uint64_t*)0x7fff001fee08 = v7262;

    // 0x1422ffe17: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7331;

    // 0x1422ffeff: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t625;
    *(uint8_t*)0x7fff001fee16 = t626;
    *(uint8_t*)0x7fff001fee15 = t627;
    *(uint8_t*)0x7fff001fee14 = t628;
    *(uint8_t*)0x7fff001fee13 = t629;
    *(uint8_t*)0x7fff001fee12 = t630;
    *(uint8_t*)0x7fff001fee11 = t631;
    *(uint64_t*)0x7fff001fee10 = v7603;

    // 0x1422fff44: cmp r14, rcx
    *(bytes<0>*)<sym> = t632;

    // 0x1422fff4f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t633;
    *(uint8_t*)0x7fff001fee06 = t634;
    *(uint8_t*)0x7fff001fee05 = t635;
    *(uint8_t*)0x7fff001fee04 = t636;
    *(uint8_t*)0x7fff001fee03 = t637;
    *(uint8_t*)0x7fff001fee02 = t638;
    *(uint8_t*)0x7fff001fee01 = t639;
    *(uint64_t*)0x7fff001fee00 = v7707;

    // 0x1422fff56: and ebx, esi
    *(bytes<0>*)<sym> = t640;

    // 0x14230005c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t641;
    *(uint8_t*)0x7fff001fee2e = t642;
    *(uint8_t*)0x7fff001fee2d = t643;
    *(uint8_t*)0x7fff001fee2c = t644;
    *(uint8_t*)0x7fff001fee2b = t645;
    *(uint8_t*)0x7fff001fee2a = t646;
    *(uint8_t*)0x7fff001fee29 = t647;
    *(uint64_t*)0x7fff001fee28 = v8001;

    // 0x142300068: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x1;
    *(uint8_t*)0x7fff001fee1b = 0x40;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x3d;
    *(uint64_t*)0x7fff001fee18 = v8014;

    // 0x142300074: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t648;
    *(uint8_t*)0x7fff001fee26 = t649;
    *(uint8_t*)0x7fff001fee25 = t650;
    *(uint8_t*)0x7fff001fee24 = t651;
    *(uint8_t*)0x7fff001fee23 = t652;
    *(uint8_t*)0x7fff001fee22 = t653;
    *(uint8_t*)0x7fff001fee21 = t654;
    *(uint64_t*)0x7fff001fee20 = v8027;

    // 0x142300084: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint64_t*)0x7fff001ff040 = v8042;

    // 0x1423000a1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t655;

    // 0x1423000a8: movzx ecx, r8b
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x1423000ac: and edi, ecx
    *(bytes<0>*)<sym> = t658;

    // 0x142300134: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee47 = t659;
    *(uint8_t*)0x7fff001fee46 = t660;
    *(uint8_t*)0x7fff001fee45 = t661;
    *(uint8_t*)0x7fff001fee44 = t662;
    *(uint8_t*)0x7fff001fee43 = t663;
    *(uint8_t*)0x7fff001fee42 = t664;
    *(uint8_t*)0x7fff001fee41 = t665;
    *(uint64_t*)0x7fff001fee40 = v8237;

    // 0x142300138: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001feeef = t666;
    *(uint8_t*)0x7fff001feeee = t667;
    *(uint8_t*)0x7fff001feeed = t668;
    *(uint8_t*)0x7fff001feeec = t669;
    *(uint8_t*)0x7fff001feeeb = t670;
    *(uint8_t*)0x7fff001feeea = t671;
    *(uint8_t*)0x7fff001feee9 = t672;
    *(uint64_t*)0x7fff001feee8 = v8264;

    // 0x142300159: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = t673;
    *(uint8_t*)0x7fff001fef36 = t674;
    *(uint8_t*)0x7fff001fef35 = t675;
    *(uint8_t*)0x7fff001fef34 = t676;
    *(uint8_t*)0x7fff001fef33 = t677;
    *(uint8_t*)0x7fff001fef32 = t678;
    *(uint8_t*)0x7fff001fef31 = t679;
    *(uint64_t*)0x7fff001fef30 = v8306;

    // 0x14230017a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t680;
    *(uint8_t*)0x7fff001fefb6 = t681;
    *(uint8_t*)0x7fff001fefb5 = t682;
    *(uint8_t*)0x7fff001fefb4 = t683;
    *(uint8_t*)0x7fff001fefb3 = t684;
    *(uint8_t*)0x7fff001fefb2 = t685;
    *(uint8_t*)0x7fff001fefb1 = t686;
    *(uint64_t*)0x7fff001fefb0 = v8337;

    // 0x14230019d: mov qword ptr [r12 + 0x198], rsi
    *(uint64_t*)0x7fff001fefd8 = v8367;

    // 0x1423001c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001fefe7 = t687;
    *(uint8_t*)0x7fff001fefe6 = t688;
    *(uint8_t*)0x7fff001fefe5 = t689;
    *(uint8_t*)0x7fff001fefe4 = t690;
    *(uint8_t*)0x7fff001fefe3 = t691;
    *(uint8_t*)0x7fff001fefe2 = t692;
    *(uint8_t*)0x7fff001fefe1 = t693;
    *(uint64_t*)0x7fff001fefe0 = v8410;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v8473;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x480000000000000000;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2644;
    *(uint8_t*)0x7fff001ff006 = v2645;
    *(uint8_t*)0x7fff001ff005 = v2646;
    *(uint8_t*)0x7fff001ff004 = v2647;
    *(uint8_t*)0x7fff001ff003 = v2648;
    *(uint8_t*)0x7fff001ff002 = v2649;
    *(uint8_t*)0x7fff001ff001 = v2650;
    *(uint8_t*)0x7fff001ff000 = v2651;
    *(uint8_t*)0x7fff001fefff = v8346;
    *(uint8_t*)0x7fff001feffe = v8347;
    *(uint8_t*)0x7fff001feffd = v8348;
    *(uint8_t*)0x7fff001feffc = v8349;
    *(uint8_t*)0x7fff001feffb = v8350;
    *(uint8_t*)0x7fff001feffa = v8351;
    *(uint8_t*)0x7fff001feff9 = v8352;
    *(uint128_t*)0x7fff001feff8 = v8559;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2595;
    *(uint8_t*)0x7fff001fefe6 = v2596;
    *(uint8_t*)0x7fff001fefe5 = v2597;
    *(uint8_t*)0x7fff001fefe4 = v2598;
    *(uint8_t*)0x7fff001fefe3 = v2599;
    *(uint8_t*)0x7fff001fefe2 = v2600;
    *(uint8_t*)0x7fff001fefe1 = v2601;
    *(uint8_t*)0x7fff001fefdf = v2584;
    *(uint8_t*)0x7fff001fefde = v2585;
    *(uint8_t*)0x7fff001fefdd = v2586;
    *(uint8_t*)0x7fff001fefdc = v2587;
    *(uint8_t*)0x7fff001fefdb = v2588;
    *(uint8_t*)0x7fff001fefda = v2589;
    *(uint8_t*)0x7fff001fefd9 = v2590;
    *(uint128_t*)0x7fff001fefd8 = v8620;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2535;
    *(uint8_t*)0x7fff001fefb6 = v2536;
    *(uint8_t*)0x7fff001fefb5 = v2537;
    *(uint8_t*)0x7fff001fefb4 = v2538;
    *(uint8_t*)0x7fff001fefb3 = v2539;
    *(uint8_t*)0x7fff001fefb2 = v2540;
    *(uint8_t*)0x7fff001fefb1 = v2541;
    *(uint8_t*)0x7fff001fefaf = v2524;
    *(uint8_t*)0x7fff001fefae = v2525;
    *(uint8_t*)0x7fff001fefad = v2526;
    *(uint8_t*)0x7fff001fefac = v2527;
    *(uint8_t*)0x7fff001fefab = v2528;
    *(uint8_t*)0x7fff001fefaa = v2529;
    *(uint8_t*)0x7fff001fefa9 = v2530;
    *(uint128_t*)0x7fff001fefa8 = v8711;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2494;
    *(uint8_t*)0x7fff001fef96 = v2495;
    *(uint8_t*)0x7fff001fef95 = v2496;
    *(uint8_t*)0x7fff001fef94 = v2497;
    *(uint8_t*)0x7fff001fef93 = v2498;
    *(uint8_t*)0x7fff001fef92 = v2499;
    *(uint8_t*)0x7fff001fef91 = v2500;
    *(uint8_t*)0x7fff001fef8f = v2483;
    *(uint8_t*)0x7fff001fef8e = v2484;
    *(uint8_t*)0x7fff001fef8d = v2485;
    *(uint8_t*)0x7fff001fef8c = v2486;
    *(uint8_t*)0x7fff001fef8b = v2487;
    *(uint8_t*)0x7fff001fef8a = v2488;
    *(uint8_t*)0x7fff001fef89 = v2489;
    *(uint128_t*)0x7fff001fef88 = v8772;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t698;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef87 = v2472;
    *(uint8_t*)0x7fff001fef86 = v2473;
    *(uint8_t*)0x7fff001fef85 = v2474;
    *(uint8_t*)0x7fff001fef84 = v2475;
    *(uint8_t*)0x7fff001fef83 = v2476;
    *(uint8_t*)0x7fff001fef82 = v2477;
    *(uint8_t*)0x7fff001fef81 = v2478;
    *(uint8_t*)0x7fff001fef7f = v8315;
    *(uint8_t*)0x7fff001fef7e = v8316;
    *(uint8_t*)0x7fff001fef7d = v8317;
    *(uint8_t*)0x7fff001fef7c = v8318;
    *(uint8_t*)0x7fff001fef7b = v8319;
    *(uint8_t*)0x7fff001fef7a = v8320;
    *(uint8_t*)0x7fff001fef79 = v8321;
    *(uint128_t*)0x7fff001fef78 = v8803;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t699;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef77 = v2450;
    *(uint8_t*)0x7fff001fef76 = v2451;
    *(uint8_t*)0x7fff001fef75 = v2452;
    *(uint8_t*)0x7fff001fef74 = v2453;
    *(uint8_t*)0x7fff001fef73 = v2454;
    *(uint8_t*)0x7fff001fef72 = v2455;
    *(uint8_t*)0x7fff001fef71 = v2456;
    *(uint8_t*)0x7fff001fef6f = v2431;
    *(uint8_t*)0x7fff001fef6e = v2432;
    *(uint8_t*)0x7fff001fef6d = v2433;
    *(uint8_t*)0x7fff001fef6c = v2434;
    *(uint8_t*)0x7fff001fef6b = v2435;
    *(uint8_t*)0x7fff001fef6a = v2436;
    *(uint8_t*)0x7fff001fef69 = v2437;
    *(uint128_t*)0x7fff001fef68 = v8834;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x1;
    *(uint8_t*)0x7fff001fef4b = 0x40;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x3d;
    *(uint128_t*)0x7fff001fef48 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t700;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v8284;
    *(uint8_t*)0x7fff001fef36 = v8285;
    *(uint8_t*)0x7fff001fef35 = v8286;
    *(uint8_t*)0x7fff001fef34 = v8287;
    *(uint8_t*)0x7fff001fef33 = v8288;
    *(uint8_t*)0x7fff001fef32 = v8289;
    *(uint8_t*)0x7fff001fef31 = v8290;
    *(uint8_t*)0x7fff001fef2f = v2285;
    *(uint8_t*)0x7fff001fef2e = v2286;
    *(uint8_t*)0x7fff001fef2d = v2287;
    *(uint8_t*)0x7fff001fef2c = v2288;
    *(uint8_t*)0x7fff001fef2b = v2289;
    *(uint8_t*)0x7fff001fef2a = v2290;
    *(uint8_t*)0x7fff001fef29 = v2291;
    *(uint128_t*)0x7fff001fef28 = v8955;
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
    *(uint128_t*)0x7fff001fef18 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t701;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2233;
    *(uint8_t*)0x7fff001fef16 = v2234;
    *(uint8_t*)0x7fff001fef15 = v2235;
    *(uint8_t*)0x7fff001fef14 = v2236;
    *(uint8_t*)0x7fff001fef13 = v2237;
    *(uint8_t*)0x7fff001fef12 = v2238;
    *(uint8_t*)0x7fff001fef11 = v2239;
    *(uint8_t*)0x7fff001fef10 = v2240;
    *(uint8_t*)0x7fff001fef0f = v2214;
    *(uint8_t*)0x7fff001fef0e = v2215;
    *(uint8_t*)0x7fff001fef0d = v2216;
    *(uint8_t*)0x7fff001fef0c = v2217;
    *(uint8_t*)0x7fff001fef0b = v2218;
    *(uint8_t*)0x7fff001fef0a = v2219;
    *(uint8_t*)0x7fff001fef09 = v2220;
    *(uint128_t*)0x7fff001fef08 = v9016;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x0;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t702;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2184;
    *(uint8_t*)0x7fff001feee6 = v2185;
    *(uint8_t*)0x7fff001feee5 = v2186;
    *(uint8_t*)0x7fff001feee4 = v2187;
    *(uint8_t*)0x7fff001feee3 = v2188;
    *(uint8_t*)0x7fff001feee2 = v2189;
    *(uint8_t*)0x7fff001feee1 = v2190;
    *(uint8_t*)0x7fff001feee0 = v2191;
    *(uint8_t*)0x7fff001feedf = v2165;
    *(uint8_t*)0x7fff001feede = v2166;
    *(uint8_t*)0x7fff001feedd = v2167;
    *(uint8_t*)0x7fff001feedc = v2168;
    *(uint8_t*)0x7fff001feedb = v2169;
    *(uint8_t*)0x7fff001feeda = v2170;
    *(uint8_t*)0x7fff001feed9 = v2171;
    *(uint128_t*)0x7fff001feed8 = v9107;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x60;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x4;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t703;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v2143;
    *(uint8_t*)0x7fff001feec6 = v2144;
    *(uint8_t*)0x7fff001feec5 = v2145;
    *(uint8_t*)0x7fff001feec4 = v2146;
    *(uint8_t*)0x7fff001feec3 = v2147;
    *(uint8_t*)0x7fff001feec2 = v2148;
    *(uint8_t*)0x7fff001feec1 = v2149;
    *(uint8_t*)0x7fff001feec0 = v2150;
    *(uint8_t*)0x7fff001feebf = v2124;
    *(uint8_t*)0x7fff001feebe = v2125;
    *(uint8_t*)0x7fff001feebd = v2126;
    *(uint8_t*)0x7fff001feebc = v2127;
    *(uint8_t*)0x7fff001feebb = v2128;
    *(uint8_t*)0x7fff001feeba = v2129;
    *(uint8_t*)0x7fff001feeb9 = v2130;
    *(uint128_t*)0x7fff001feeb8 = v9168;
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

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t704;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fee97 = v7031;
    *(uint8_t*)0x7fff001fee96 = v7032;
    *(uint8_t*)0x7fff001fee95 = v7033;
    *(uint8_t*)0x7fff001fee94 = v7034;
    *(uint8_t*)0x7fff001fee93 = v7035;
    *(uint8_t*)0x7fff001fee92 = v7036;
    *(uint8_t*)0x7fff001fee91 = v7037;
    *(uint8_t*)0x7fff001fee8f = v8273;
    *(uint8_t*)0x7fff001fee8e = v8274;
    *(uint8_t*)0x7fff001fee8d = v8275;
    *(uint8_t*)0x7fff001fee8c = v8276;
    *(uint8_t*)0x7fff001fee8b = v8277;
    *(uint8_t*)0x7fff001fee8a = v8278;
    *(uint8_t*)0x7fff001fee89 = v8279;
    *(uint128_t*)0x7fff001fee88 = v9259;

    // 0x141d1f0ce: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee8f = t705;
    *(uint8_t*)0x7fff001fee8e = t706;
    *(uint8_t*)0x7fff001fee8d = t707;
    *(uint8_t*)0x7fff001fee8c = t708;
    *(uint8_t*)0x7fff001fee8b = t709;
    *(uint8_t*)0x7fff001fee8a = t710;
    *(uint8_t*)0x7fff001fee89 = t711;
    *(uint64_t*)0x7fff001fee88 = v9314;

    // 0x141d1f0df: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff027 = t712;
    *(uint8_t*)0x7fff001ff026 = t713;
    *(uint8_t*)0x7fff001ff025 = t714;
    *(uint8_t*)0x7fff001ff024 = t715;
    *(uint8_t*)0x7fff001ff023 = t716;
    *(uint8_t*)0x7fff001ff022 = t717;
    *(uint8_t*)0x7fff001ff021 = t718;
    *(uint64_t*)0x7fff001ff020 = v9335;

    // 0x1422ffd82: push rbp
    *(uint8_t*)0x7fff001fee77 = t719;
    *(uint8_t*)0x7fff001fee76 = t720;
    *(uint8_t*)0x7fff001fee75 = t721;
    *(uint8_t*)0x7fff001fee74 = t722;
    *(uint8_t*)0x7fff001fee73 = t723;
    *(uint8_t*)0x7fff001fee72 = t724;
    *(uint8_t*)0x7fff001fee71 = t725;
    *(uint64_t*)0x7fff001fee70 = v8469;

    // 0x1422ffd92: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee37 = t726;
    *(uint8_t*)0x7fff001fee36 = t727;
    *(uint8_t*)0x7fff001fee35 = t728;
    *(uint8_t*)0x7fff001fee34 = t729;
    *(uint8_t*)0x7fff001fee33 = t730;
    *(uint8_t*)0x7fff001fee32 = t731;
    *(uint8_t*)0x7fff001fee31 = t732;
    *(uint64_t*)0x7fff001fee30 = v9396;

    // 0x1422ffdb2: cmp rcx, rax
    *(bytes<0>*)<sym> = t733;

    // 0x1422ffe06: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee4f = t734;
    *(uint8_t*)0x7fff001fee4e = t735;
    *(uint8_t*)0x7fff001fee4d = t736;
    *(uint8_t*)0x7fff001fee4c = t737;
    *(uint8_t*)0x7fff001fee4b = t738;
    *(uint8_t*)0x7fff001fee4a = t739;
    *(uint8_t*)0x7fff001fee49 = t740;
    *(uint64_t*)0x7fff001fee48 = v9443;

    // 0x1422ffe17: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee3f = t741;
    *(uint8_t*)0x7fff001fee3e = t742;
    *(uint8_t*)0x7fff001fee3d = t743;
    *(uint8_t*)0x7fff001fee3c = t744;
    *(uint8_t*)0x7fff001fee3b = t745;
    *(uint8_t*)0x7fff001fee3a = t746;
    *(uint8_t*)0x7fff001fee39 = t747;
    *(uint64_t*)0x7fff001fee38 = v9512;

    // 0x1422ffeff: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee57 = t748;
    *(uint8_t*)0x7fff001fee56 = t749;
    *(uint8_t*)0x7fff001fee55 = t750;
    *(uint8_t*)0x7fff001fee54 = t751;
    *(uint8_t*)0x7fff001fee53 = t752;
    *(uint8_t*)0x7fff001fee52 = t753;
    *(uint8_t*)0x7fff001fee51 = t754;
    *(uint64_t*)0x7fff001fee50 = v9784;

    // 0x1422fff44: cmp r14, rcx
    *(bytes<0>*)<sym> = t755;

    // 0x1422fff4f: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee47 = t756;
    *(uint8_t*)0x7fff001fee46 = t757;
    *(uint8_t*)0x7fff001fee45 = t758;
    *(uint8_t*)0x7fff001fee44 = t759;
    *(uint8_t*)0x7fff001fee43 = t760;
    *(uint8_t*)0x7fff001fee42 = t761;
    *(uint8_t*)0x7fff001fee41 = t762;
    *(uint64_t*)0x7fff001fee40 = v9888;

    // 0x1422fff56: and ebx, esi
    *(bytes<0>*)<sym> = t763;

    // 0x142300012: mov r15d, r8d
    *(bytes<0>*)<sym> = t764;

    // 0x142300018: and r15d, r8d
    *(bytes<0>*)<sym> = t765;

    // 0x14230005c: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee6f = t766;
    *(uint8_t*)0x7fff001fee6e = t767;
    *(uint8_t*)0x7fff001fee6d = t768;
    *(uint8_t*)0x7fff001fee6c = t769;
    *(uint8_t*)0x7fff001fee6b = t770;
    *(uint8_t*)0x7fff001fee6a = t771;
    *(uint8_t*)0x7fff001fee69 = t772;
    *(uint64_t*)0x7fff001fee68 = v10184;

    // 0x142300068: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x1;
    *(uint8_t*)0x7fff001fee5b = 0x40;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x3d;
    *(uint64_t*)0x7fff001fee58 = v10197;

    // 0x142300074: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee67 = t773;
    *(uint8_t*)0x7fff001fee66 = t774;
    *(uint8_t*)0x7fff001fee65 = t775;
    *(uint8_t*)0x7fff001fee64 = t776;
    *(uint8_t*)0x7fff001fee63 = t777;
    *(uint8_t*)0x7fff001fee62 = t778;
    *(uint8_t*)0x7fff001fee61 = t779;
    *(uint64_t*)0x7fff001fee60 = v10210;

    // 0x142300084: mov qword ptr [r14 + rcx], r13
    *(uint8_t*)0x7fff001fee2f = t780;
    *(uint8_t*)0x7fff001fee2e = t781;
    *(uint8_t*)0x7fff001fee2d = t782;
    *(uint8_t*)0x7fff001fee2c = t783;
    *(uint8_t*)0x7fff001fee2b = t784;
    *(uint8_t*)0x7fff001fee2a = t785;
    *(uint8_t*)0x7fff001fee29 = t786;
    *(uint64_t*)0x7fff001fee28 = v10225;

    // 0x1423000a1: cmp rdx, rcx
    *(bytes<0>*)<sym> = t787;

    // 0x1423000a8: movzx ecx, r8b
    *(bytes<0>*)<sym> = t788;
    *(bytes<0>*)<sym> = t789;

    // 0x1423000ac: and edi, ecx
    *(bytes<0>*)<sym> = t790;

    // 0x142300134: mov qword ptr [r12], rax
    *(uint8_t*)0x7fff001fee8f = t791;
    *(uint8_t*)0x7fff001fee8e = t792;
    *(uint8_t*)0x7fff001fee8d = t793;
    *(uint8_t*)0x7fff001fee8c = t794;
    *(uint8_t*)0x7fff001fee8b = t795;
    *(uint8_t*)0x7fff001fee8a = t796;
    *(uint8_t*)0x7fff001fee89 = t797;
    *(uint64_t*)0x7fff001fee88 = v10420;

    // 0x142300138: mov qword ptr [r12 + 0xa8], rsi
    *(uint8_t*)0x7fff001fef37 = t798;
    *(uint8_t*)0x7fff001fef36 = t799;
    *(uint8_t*)0x7fff001fef35 = t800;
    *(uint8_t*)0x7fff001fef34 = t801;
    *(uint8_t*)0x7fff001fef33 = t802;
    *(uint8_t*)0x7fff001fef32 = t803;
    *(uint8_t*)0x7fff001fef31 = t804;
    *(uint64_t*)0x7fff001fef30 = v10447;

    // 0x142300159: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef7f = t805;
    *(uint8_t*)0x7fff001fef7e = t806;
    *(uint8_t*)0x7fff001fef7d = t807;
    *(uint8_t*)0x7fff001fef7c = t808;
    *(uint8_t*)0x7fff001fef7b = t809;
    *(uint8_t*)0x7fff001fef7a = t810;
    *(uint8_t*)0x7fff001fef79 = t811;
    *(uint64_t*)0x7fff001fef78 = v10489;

    // 0x14230017a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefff = t812;
    *(uint8_t*)0x7fff001feffe = t813;
    *(uint8_t*)0x7fff001feffd = t814;
    *(uint8_t*)0x7fff001feffc = t815;
    *(uint8_t*)0x7fff001feffb = t816;
    *(uint8_t*)0x7fff001feffa = t817;
    *(uint8_t*)0x7fff001feff9 = t818;
    *(uint64_t*)0x7fff001feff8 = v10520;

    // 0x14230019d: mov qword ptr [r12 + 0x198], rsi
    *(uint8_t*)0x7fff001ff027 = t819;
    *(uint8_t*)0x7fff001ff026 = t820;
    *(uint8_t*)0x7fff001ff025 = t821;
    *(uint8_t*)0x7fff001ff024 = t822;
    *(uint8_t*)0x7fff001ff023 = t823;
    *(uint8_t*)0x7fff001ff022 = t824;
    *(uint8_t*)0x7fff001ff021 = t825;
    *(uint64_t*)0x7fff001ff020 = v10550;

    // 0x1423001c0: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff02f = t826;
    *(uint8_t*)0x7fff001ff02e = t827;
    *(uint8_t*)0x7fff001ff02d = t828;
    *(uint8_t*)0x7fff001ff02c = t829;
    *(uint8_t*)0x7fff001ff02b = t830;
    *(uint8_t*)0x7fff001ff02a = t831;
    *(uint8_t*)0x7fff001ff029 = t832;
    *(uint64_t*)0x7fff001ff028 = v10593;

    // 0x1404266cd: call 0x14038d18e
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x1;
    *(uint8_t*)0x7fff001fee83 = 0x40;
    *(uint8_t*)0x7fff001fee82 = 0x42;
    *(uint8_t*)0x7fff001fee81 = 0x66;
    *(uint64_t*)0x7fff001fee80 = 0x1404266d2;
```
