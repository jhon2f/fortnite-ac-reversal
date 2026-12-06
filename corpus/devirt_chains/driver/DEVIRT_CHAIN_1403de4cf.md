# Devirtualized pseudocode — chain driver_1403de4cf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403de4cf` |
| seed | `0x6d5d2ec7ed3038d9` |
| insns_emulated | `1534` |
| expected_insns | `1473` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140411c1d` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1339 |
| raw mem_writes | 1762 |
| stmts after lifting | 3101 |
| constant-only writes before fold | 1501 |
| constant-only writes after fold  | 1501 |
| byte-stores coalesced | 183 |
| stmts killed by DCE | 985 |
| CSE duplicate RHS avoided | 29 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.08 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff080
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v4706 ^ v4702)
    t2 = (v4708 * v4702)
    t3 = (v4719 >> 0x3c)
    t4 = (v4728 >> 0x20)
    t5 = (v4730 >> (zext<64>(extract<7:0>(v4721)) & 0x3f))
    t6 = (v4737 ^ v4715)
    t7 = (v4755 * v4702)
    t8 = (v4768 ^ v4766)
    t9 = (v4770 * v4766)
   t10 = (v4781 >> 0x3c)
   t11 = (v4790 >> 0x20)
   t12 = (v4792 >> (zext<64>(extract<7:0>(v4783)) & 0x3f))
   t13 = (v4799 ^ v4777)
   t14 = (v4806 * v4766)
   t15 = (v4813 ^ v4762)
   t16 = (v4824 ^ v4817)
   t17 = (v4835 ^ v4833)
   t18 = (v4837 * v4833)
   t19 = (v4848 >> 0x3c)
   t20 = (v4857 >> 0x20)
   t21 = (v4859 >> (zext<64>(extract<7:0>(v4850)) & 0x3f))
   t22 = (v4866 ^ v4844)
   t23 = (v4873 * v4833)
   t24 = (v4880 ^ v4762)
   t25 = (v4891 ^ v4884)
   t26 = (v4893 | v4826)
   t27 = concat(extract<63:8>(v4826), ((v4973 == 1) ? 0x1 : 0x0))
   t28 = (v4979 ^ v4977)
   t29 = (v4981 * v4977)
   t30 = (v4992 >> 0x3c)
   t31 = (v5001 >> 0x20)
   t32 = (v5003 >> (zext<64>(extract<7:0>(v4994)) & 0x3f))
   t33 = (v5010 ^ v4988)
   t34 = (v5017 * v4977)
   t35 = concat(0x0, (0x1 & ((v4973 == 1) ? 0x1 : 0x0)))
   t36 = (v5024 ^ v4762)
   t37 = concat(0x0, ((v5057 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5064)
   t39 = (v5069 ^ v5067)
   t40 = (v5071 * v5067)
   t41 = (v5082 >> 0x3c)
   t42 = (v5091 >> 0x20)
   t43 = (v5093 >> (zext<64>(extract<7:0>(v5084)) & 0x3f))
   t44 = zext<?>(v5107)
   t45 = (v5100 ^ v5078)
   t46 = (v5128 * v5067)
   t47 = (v5135 ^ v4762)
   t48 = (v5163 ^ v5159)
   t49 = (v5165 * v5159)
   t50 = (v5176 >> 0x3c)
   t51 = (v5185 >> 0x20)
   t52 = (v5187 >> (zext<64>(extract<7:0>(v5178)) & 0x3f))
   t53 = (v5203 ^ v5201)
   t54 = (v5205 * v5201)
   t55 = (v5216 >> 0x3c)
   t56 = (v5225 >> 0x20)
   t57 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t58 = (v5194 ^ v5172)
   t59 = (v5241 * v5159)
   t60 = (v5234 ^ v5212)
   t61 = (v5252 * v5201)
   t62 = (v5248 ^ v5259)
   t63 = (v5270 ^ v5263)
   t64 = (v5281 ^ v5279)
   t65 = (v5283 * v5279)
   t66 = (v5294 >> 0x3c)
   t67 = (v5303 >> 0x20)
   t68 = (v5305 >> (zext<64>(extract<7:0>(v5296)) & 0x3f))
   t69 = (v5312 ^ v5290)
   t70 = (v5319 * v5279)
   t71 = (v5326 ^ v5259)
   t72 = (v5337 ^ v5330)
   t73 = (v5356 + v5146)
   t74 = (v5358 + v5348)
   t75 = (v5366 * v5115)
   t76 = (v5348 - v5374)
   t77 = (v5397 + v5389)
   t78 = (v5339 | v5272)
   t79 = concat(extract<63:8>(v5272), ((v5429 == 1) ? 0x1 : 0x0))
   t80 = concat(extract<63:8>(v5272), (((v5429 == 1) ? 0x1 : 0x0) & 0x1))
   t81 = (v5444 ^ v5440)
   t82 = (v5446 * v5440)
   t83 = (v5457 >> 0x3c)
   t84 = (v5466 >> 0x20)
   t85 = (v5468 >> (zext<64>(extract<7:0>(v5459)) & 0x3f))
   t86 = (v5475 ^ v5453)
   t87 = (v5482 * v5440)
   t88 = (v5489 ^ v5259)
   t89 = concat(0x0, ((v5515 == 1) ? 0x1 : 0x0))
   t90 = (v5523 ^ v5521)
   t91 = (v5525 * v5521)
   t92 = (v5536 >> 0x3c)
   t93 = (v5545 >> 0x20)
   t94 = (v5547 >> (zext<64>(extract<7:0>(v5538)) & 0x3f))
   t95 = zext<?>(v5562)
   t96 = zext<?>(v5565)
   t97 = (v5554 ^ v5532)
   t98 = (v5584 * v5521)
   t99 = (v5591 ^ v5259)
  t100 = (v5389 + v5595)
  t101 = (v5613 - v5420)
  t102 = (v5623 + v5615)
  t103 = (v5625 * v5566)
  t104 = (v5420 + v5633)
  t105 = (v5650 - v5637)
  t106 = (v5664 ^ v5660)
  t107 = (v5666 * v5660)
  t108 = (v5677 >> 0x3c)
  t109 = (v5686 >> 0x20)
  t110 = (v5688 >> (zext<64>(extract<7:0>(v5679)) & 0x3f))
  t111 = (v5702 + v5652)
  t112 = (v5695 ^ v5673)
  t113 = (v5712 * v5660)
  t114 = (v5725 ^ v5723)
  t115 = (v5729 * v5723)
  t116 = (v5740 >> 0x3c)
  t117 = (v5749 >> 0x20)
  t118 = (v5751 >> (zext<64>(extract<7:0>(v5742)) & 0x3f))
  t119 = (v5758 ^ v5736)
  t120 = (v5765 * v5723)
  t121 = (v5719 ^ v5772)
  t122 = (v5785 ^ v5783)
  t123 = (v5787 * v5783)
  t124 = (v5798 >> 0x3c)
  t125 = (v5807 >> 0x20)
  t126 = (v5809 >> (zext<64>(extract<7:0>(v5800)) & 0x3f))
  t127 = (v5823 ^ v5776)
  t128 = (v5816 ^ v5794)
  t129 = (v5832 * v5783)
  t130 = (v5839 ^ v5772)
  t131 = (v5850 ^ v5843)
  t132 = (v5852 | v5825)
  t133 = (v5868 ^ v5866)
  t134 = (v5870 * v5866)
  t135 = (v5881 >> 0x3c)
  t136 = (v5890 >> 0x20)
  t137 = (v5892 >> (zext<64>(extract<7:0>(v5883)) & 0x3f))
  t138 = (v5899 ^ v5877)
  t139 = (v5906 * v5866)
  t140 = (v5913 ^ v5772)
  t141 = (v5924 ^ v5917)
  t142 = (v5926 | v5859)
  t143 = concat(0x0, ((v5966 == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v5970)
  t145 = (v6036 + v5389)
  t146 = (v6043 - v5420)
  t147 = (v6051 - v5633)
  t148 = (v6075 + v6067)
  t149 = (v6108 + v5374)
  t150 = (v6116 + v5637)
  t151 = (v6140 + v6132)
  t152 = (v6188 - v6195)
  t153 = (v6205 + v6197)
  t154 = (v6221 - v6195)
  t155 = (v6244 + v6236)
  t156 = (v6274 - v6276)
  t157 = concat(extract<63:8>(v6266), 0x0)
  t158 = concat(extract<63:8>(v6310), 0x0)
  t159 = -(v6621)
  t160 = (v6631 | v6633)
  t161 = (v6623 * v6635)
  t162 = (v6646 - v6621)
  t163 = (v6621 + v6642)
  t164 = (v6648 - v6642)
  t165 = (v6699 - v6706)
  t166 = (v6716 + v6708)
  t167 = (v6772 + v5139)
  t168 = (v6790 - v6800)
  t169 = (v6812 + v6804)
  t170 = (v6814 * v6822)
  t171 = (v6822 | v6798)
  t172 = (v6760 * v6828)
  t173 = -(v6835)
  t174 = (v6847 + v6839)
  t175 = (v6857 + v6835)
  t176 = (v6849 * v6635)
  t177 = (v6859 + v6867)
  t178 = (v6909 - v6824)
  t179 = (v6919 - v6917)
  t180 = (v6935 + v6927)
  t181 = (v6945 + v6824)
  t182 = (v6961 + v6953)
  t183 = (v6937 * v6635)
  t184 = (v6963 + v6971)
  t185 = (v6994 + v5595)
  t186 = (v6996 * v6633)
  t187 = (v7020 + v7004)
  t188 = (v7047 * v6828)
  t189 = (v7055 * v6828)
  t190 = (v7067 + v7063)
  t191 = (v7069 * v6635)
  t192 = (v7063 - v7077)
  t193 = (v7089 + v7081)
  t194 = (v7111 + v7103)
  t195 = (v7049 + v6768)
  t196 = (v7125 + v7077)
  t197 = (v7157 + v7149)
  t198 = (v7159 + v6154)
  t199 = (v6494 + v7187)
  t200 = zext<?>(v7213)
  t201 = zext<?>(v7274)
  t202 = zext<?>(v7335)
  t203 = zext<?>(v7426)
  t204 = zext<?>(v7487)
  t205 = zext<?>(v7518)
  t206 = zext<?>(v7549)
  t207 = zext<?>(v7730)
  t208 = zext<?>(v7821)
  t209 = zext<?>(v7882)
  t210 = zext<?>(v7973)
  t211 = (v7193 + v7187)
  t212 = (v7996 & 0xfffffffffffffff0)
  t213 = (v8007 - 0x8)
  t214 = (v8026 + v8024)
  t215 = (v8047 + v8024)
  t216 = (v8028 + 0x140003dc3)
  t217 = (v8076 + v8068)
  t218 = (v8014 - 0x8)
  t219 = (v8088 - 0x80)
  t220 = concat(0x0, (((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0))
  t221 = (v8202 ^ v8166)
  t222 = (0xffffffffffffff80 + v8100)
  t223 = (v8213 - v8211)
  t224 = (v8228 + v8204)
  t225 = (v8244 + v8236)
  t226 = (v8246 * v8187)
  t227 = (v8314 ^ v8166)
  t228 = (v8162 - v8211)
  t229 = (v8316 + v8323)
  t230 = (v8339 + v8331)
  t231 = (v8349 ^ v8166)
  t232 = (v8358 + v8351)
  t233 = (v8341 * v8187)
  t234 = (v8383 ^ v8166)
  t235 = (v8387 + v8323)
  t236 = (v8402 + v8394)
  t237 = (v8412 ^ v8166)
  t238 = (v8421 + v8414)
  t239 = (v8442 ^ v8166)
  t240 = (v8444 + v8323)
  t241 = (v8459 + v8451)
  t242 = (v8469 ^ v8166)
  t243 = (v8471 + v8323)
  t244 = (v8486 + v8478)
  t245 = (v8496 ^ v8166)
  t246 = (v8498 + v8323)
  t247 = (v8513 + v8505)
  t248 = (v8525 ^ v8166)
  t249 = (v8547 + v8527)
  t250 = (v8282 ^ v8574)
  t251 = (v8578 * v8574)
  t252 = (v8589 >> 0x3c)
  t253 = (v8598 >> 0x20)
  t254 = (v8600 >> (zext<64>(extract<7:0>(v8591)) & 0x3f))
  t255 = (v8616 ^ v8614)
  t256 = (v8618 * v8614)
  t257 = (v8629 >> 0x3c)
  t258 = (v8638 >> 0x20)
  t259 = (v8640 >> (zext<64>(extract<7:0>(v8631)) & 0x3f))
  t260 = (v8607 ^ v8585)
  t261 = (v8654 * v8574)
  t262 = (v8647 ^ v8625)
  t263 = (v8665 * v8614)
  t264 = (v8672 ^ v8661)
  t265 = (v8683 + v8676)
  t266 = (v8695 ^ v8693)
  t267 = (v8697 * v8693)
  t268 = (v8708 >> 0x3c)
  t269 = (v8717 >> 0x20)
  t270 = (v8719 >> (zext<64>(extract<7:0>(v8710)) & 0x3f))
  t271 = (v8726 ^ v8704)
  t272 = (v8733 * v8693)
  t273 = (v8740 ^ v8661)
  t274 = (v8751 ^ v8744)
  t275 = (v8762 ^ v8760)
  t276 = (v8775 * v8760)
  t277 = (v8786 >> 0x3c)
  t278 = (v8795 >> 0x20)
  t279 = (v8797 >> (zext<64>(extract<7:0>(v8788)) & 0x3f))
  t280 = (v8804 ^ v8782)
  t281 = (v8811 * v8760)
  t282 = (v8818 ^ v8661)
  t283 = (v8829 ^ v8822)
  t284 = (v8404 * v8838)
  t285 = (v8461 * v8838)
  t286 = (v8488 * v8838)
  t287 = zext<?>(v8852)
  t288 = zext<?>(v8855)
  t289 = zext<?>(v8863)
  t290 = (v8523 * v8838)
  t291 = (v8831 | v8753)
  t292 = concat(0x0, ((v8899 == 1) ? 0x1 : 0x0))
  t293 = (v8920 ^ v8918)
  t294 = (v8922 * v8918)
  t295 = (v8933 >> 0x3c)
  t296 = (v8942 >> 0x20)
  t297 = (v8944 >> (zext<64>(extract<7:0>(v8935)) & 0x3f))
  t298 = (v8951 ^ v8929)
  t299 = (v8978 * v8918)
  t300 = (v8985 ^ v8661)
  t301 = concat(0x0, ((v9011 == 1) ? 0x1 : 0x0))
  t302 = zext<?>(v9015)
  t303 = (v9016 * v8685)
  t304 = concat(0x0, (((~(v9040) & ~(v9044)) == 1) ? 0x1 : 0x0))
  t305 = (v9052 ^ v9048)
  t306 = (v9054 * v9048)
  t307 = (v9065 >> 0x3c)
  t308 = (v9074 >> 0x20)
  t309 = (v9076 >> (zext<64>(extract<7:0>(v9067)) & 0x3f))
  t310 = (v9083 ^ v9061)
  t311 = (v9105 * v9048)
  t312 = (v9118 ^ v9116)
  t313 = (v9122 * v9116)
  t314 = (v9133 >> 0x3c)
  t315 = (v9142 >> 0x20)
  t316 = (v9144 >> (zext<64>(extract<7:0>(v9135)) & 0x3f))
  t317 = (v9151 ^ v9129)
  t318 = (v9158 * v9116)
  t319 = (v9165 ^ v9112)
  t320 = (v9176 ^ v9169)
  t321 = (v9187 ^ v9185)
  t322 = (v9189 * v9185)
  t323 = (v9200 >> 0x3c)
  t324 = (v9209 >> 0x20)
  t325 = (v9211 >> (zext<64>(extract<7:0>(v9202)) & 0x3f))
  t326 = (v9218 ^ v9196)
  t327 = (v9225 * v9185)
  t328 = (v9232 ^ v9112)
  t329 = (v9245 ^ v9243)
  t330 = (v9247 * v9243)
  t331 = (v9258 >> 0x3c)
  t332 = (v9267 >> 0x20)
  t333 = (v9269 >> (zext<64>(extract<7:0>(v9260)) & 0x3f))
  t334 = (v9283 ^ v9236)
  t335 = (v9285 | v9178)
  t336 = (v9276 ^ v9254)
  t337 = (v9299 * v9243)
  t338 = (v9306 ^ v9112)
  t339 = (v9317 ^ v9310)
  t340 = zext<?>(v9326)
  t341 = zext<?>(v9331)
  t342 = (v9339 - v9023)
  t343 = (v9341 + v9349)
  t344 = (v9351 * v9332)
  t345 = (v9319 | v9292)
  t346 = concat(0x0, ((v9368 == 1) ? 0x1 : 0x0))
  t347 = zext<?>(v9374)
  t348 = (v9397 ^ v9395)
  t349 = (v9399 * v9395)
  t350 = (v9410 >> 0x3c)
  t351 = (v9430 >> 0x20)
  t352 = (v9432 >> (zext<64>(extract<7:0>(v9412)) & 0x3f))
  t353 = (v9439 ^ v9406)
  t354 = (v9446 * v9395)
  t355 = (v9453 ^ v9112)
  t356 = (v9359 + v9023)
  t357 = (v9472 - v9464)
  t358 = (v9482 + v9474)
  t359 = (v9494 ^ v9492)
  t360 = (v9496 * v9492)
  t361 = (v9507 >> 0x3c)
  t362 = (v9516 >> 0x20)
  t363 = (v9518 >> (zext<64>(extract<7:0>(v9509)) & 0x3f))
  t364 = (v9525 ^ v9503)
  t365 = (v9541 ^ v9539)
  t366 = (v9543 * v9539)
  t367 = (v9554 >> 0x3c)
  t368 = (v9563 >> 0x20)
  t369 = (v9565 >> (zext<64>(extract<7:0>(v9556)) & 0x3f))
  t370 = (v9532 * v9492)
  t371 = (v9572 ^ v9550)
  t372 = (v9583 * v9539)
  t373 = (v9579 ^ v9590)
  t374 = (v9603 ^ v9601)
  t375 = (v9605 * v9601)
  t376 = (v9616 >> 0x3c)
  t377 = (v9625 >> 0x20)
  t378 = (v9627 >> (zext<64>(extract<7:0>(v9618)) & 0x3f))
  t379 = (v9641 ^ v9594)
  t380 = (v9634 ^ v9612)
  t381 = (v9650 * v9601)
  t382 = (v9657 ^ v9590)
  t383 = (v9668 ^ v9661)
  t384 = (v9670 | v9643)
  t385 = (v9686 ^ v9684)
  t386 = (v9688 * v9684)
  t387 = (v9699 >> 0x3c)
  t388 = (v9708 >> 0x20)
  t389 = (v9710 >> (zext<64>(extract<7:0>(v9701)) & 0x3f))
  t390 = (v9717 ^ v9695)
  t391 = (v9724 * v9684)
  t392 = (v9731 ^ v9590)
  t393 = (v9742 ^ v9735)
  t394 = (v9484 * v9382)
  t395 = zext<?>(v9757)
  t396 = concat(extract<63:8>(v9758), ((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9329)))
  t397 = (v9464 + v9751)
  t398 = (v9769 - v9767)
  t399 = zext<?>(v9780)
  t400 = (v9771 * v9781)
  t401 = (v9744 | v9677)
  t402 = concat(0x0, ((v9799 == 1) ? 0x1 : 0x0))
  t403 = (v9805 ^ v9803)
  t404 = (v9807 * v9803)
  t405 = (v9818 >> 0x3c)
  t406 = (v9827 >> 0x20)
  t407 = (v9829 >> (zext<64>(extract<7:0>(v9820)) & 0x3f))
  t408 = zext<?>(v9843)
  t409 = (v9836 ^ v9814)
  t410 = (v9851 * v9803)
  t411 = (v9858 ^ v9590)
  t412 = (v9862 - v9464)
  t413 = (v9869 - v9751)
  t414 = (v9877 - v9783)
  t415 = (v9893 + v9885)
  t416 = (v9767 + v9903)
  t417 = (v9905 + v9783)
  t418 = (v9895 * v9844)
  t419 = (v9913 + v9925)
  t420 = (v9927 + v9921)
  t421 = (v9844 | v9781)
  t422 = (v9952 - v9950)
  t423 = (v9954 * v9943)
  t424 = (v9962 + v9950)
  t425 = (v10008 ^ v10010)
  t426 = (v9332 | v10019)
  t427 = (v10000 * v10021)
  t428 = (v10028 + v10032)
  t429 = (v10032 - v10042)
  t430 = (v10044 + v10012)
  t431 = (v10060 + v10052)
  t432 = (v10062 * v9943)
  t433 = (v10070 + v10042)
  t434 = (v10095 - v10097)
  t435 = (v10107 | v10021)
  t436 = (v10109 * v10099)
  t437 = (v10116 + v10097)
  t438 = (v10139 ^ v10010)
  t439 = (v10141 - v10148)
  t440 = (v10158 + v10150)
  t441 = (v10160 * v9943)
  t442 = (v10168 + v10148)
  t443 = (v10191 ^ v10010)
  t444 = (v10210 + v10202)
  t445 = (v10212 * v10021)
  t446 = (v10226 - v10220)
  t447 = (v10234 * v9943)
  t448 = (v10242 + v10220)
  t449 = (v10273 - v10275)
  t450 = (v10277 * v9943)
  t451 = (v10285 + v10275)
  t452 = (v10321 + v9457)
  t453 = (v10323 * v10019)
  t454 = (v10335 + v9903)
  t455 = (v10337 + v10331)
  t456 = (v10021 * v10366)
  t457 = (v10372 + v10368)
  t458 = (v10374 * v9943)
  t459 = (v10034 + v10382)
  t460 = (v10394 + v10386)
  t461 = (v10396 + v9935)
  t462 = (v8102 + 0x80)
  t463 = (v10412 + 0x8)
  t464 = (v10424 - 0x8)
  t465 = (v10426 + 0x8)
  t466 = (0x1c0 + v10501)
  t467 = (v10502 + 0x8)
  t468 = extract<63:56>(v2048)
  t469 = extract<55:48>(v2048)
  t470 = extract<47:40>(v2048)
  t471 = extract<39:32>(v2048)
  t472 = extract<31:24>(v2048)
  t473 = extract<23:16>(v2048)
  t474 = extract<15:8>(v2048)
  t475 = extract<63:56>(v2050)
  t476 = extract<55:48>(v2050)
  t477 = extract<47:40>(v2050)
  t478 = extract<39:32>(v2050)
  t479 = extract<31:24>(v2050)
  t480 = extract<23:16>(v2050)
  t481 = extract<15:8>(v2050)
  t482 = extract<63:56>(v2054)
  t483 = extract<55:48>(v2054)
  t484 = extract<47:40>(v2054)
  t485 = extract<39:32>(v2054)
  t486 = extract<31:24>(v2054)
  t487 = extract<23:16>(v2054)
  t488 = extract<15:8>(v2054)
  t489 = extract<63:56>(v2058)
  t490 = extract<55:48>(v2058)
  t491 = extract<47:40>(v2058)
  t492 = extract<39:32>(v2058)
  t493 = extract<31:24>(v2058)
  t494 = extract<23:16>(v2058)
  t495 = extract<15:8>(v2058)
  t496 = extract<63:56>(v2056)
  t497 = extract<55:48>(v2056)
  t498 = extract<47:40>(v2056)
  t499 = extract<39:32>(v2056)
  t500 = extract<31:24>(v2056)
  t501 = extract<23:16>(v2056)
  t502 = extract<15:8>(v2056)
  t503 = extract<63:56>(v2051)
  t504 = extract<55:48>(v2051)
  t505 = extract<47:40>(v2051)
  t506 = extract<39:32>(v2051)
  t507 = extract<31:24>(v2051)
  t508 = extract<23:16>(v2051)
  t509 = extract<15:8>(v2051)
  t510 = extract<63:56>(v2053)
  t511 = extract<55:48>(v2053)
  t512 = extract<47:40>(v2053)
  t513 = extract<39:32>(v2053)
  t514 = extract<31:24>(v2053)
  t515 = extract<23:16>(v2053)
  t516 = extract<15:8>(v2053)
  t517 = extract<63:56>(v2055)
  t518 = extract<55:48>(v2055)
  t519 = extract<47:40>(v2055)
  t520 = extract<39:32>(v2055)
  t521 = extract<31:24>(v2055)
  t522 = extract<23:16>(v2055)
  t523 = extract<15:8>(v2055)
  t524 = extract<63:56>(v2057)
  t525 = extract<55:48>(v2057)
  t526 = extract<47:40>(v2057)
  t527 = extract<39:32>(v2057)
  t528 = extract<31:24>(v2057)
  t529 = extract<23:16>(v2057)
  t530 = extract<15:8>(v2057)
  t531 = extract<63:56>(v2403)
  t532 = extract<55:48>(v2403)
  t533 = extract<47:40>(v2403)
  t534 = extract<39:32>(v2403)
  t535 = extract<31:24>(v2403)
  t536 = extract<23:16>(v2403)
  t537 = extract<15:8>(v2403)
  t538 = extract<63:56>(v2059)
  t539 = extract<55:48>(v2059)
  t540 = extract<47:40>(v2059)
  t541 = extract<39:32>(v2059)
  t542 = extract<31:24>(v2059)
  t543 = extract<23:16>(v2059)
  t544 = extract<15:8>(v2059)
  t545 = extract<63:56>(v2049)
  t546 = extract<55:48>(v2049)
  t547 = extract<47:40>(v2049)
  t548 = extract<39:32>(v2049)
  t549 = extract<31:24>(v2049)
  t550 = extract<23:16>(v2049)
  t551 = extract<15:8>(v2049)
  t552 = extract<63:56>(v2805)
  t553 = extract<55:48>(v2805)
  t554 = extract<47:40>(v2805)
  t555 = extract<39:32>(v2805)
  t556 = extract<31:24>(v2805)
  t557 = extract<23:16>(v2805)
  t558 = extract<15:8>(v2805)
  t559 = extract<63:56>(v2818)
  t560 = extract<55:48>(v2818)
  t561 = extract<47:40>(v2818)
  t562 = extract<39:32>(v2818)
  t563 = extract<31:24>(v2818)
  t564 = extract<23:16>(v2818)
  t565 = extract<15:8>(v2818)
  t566 = extract<63:56>(v2932)
  t567 = extract<55:48>(v2932)
  t568 = extract<47:40>(v2932)
  t569 = extract<39:32>(v2932)
  t570 = extract<31:24>(v2932)
  t571 = extract<23:16>(v2932)
  t572 = extract<15:8>(v2932)
  t573 = extract<63:56>(v2949)
  t574 = extract<55:48>(v2949)
  t575 = extract<47:40>(v2949)
  t576 = extract<39:32>(v2949)
  t577 = extract<31:24>(v2949)
  t578 = extract<23:16>(v2949)
  t579 = extract<15:8>(v2949)
  t580 = (v5035 - v5042)
  t581 = (0x1 & ((v4973 == 1) ? 0x1 : 0x0))
  t582 = zext<?>(v5063)
  t583 = (extract<31:0>(v5061) & v5064)
  t584 = extract<63:56>(v5108)
  t585 = extract<55:48>(v5108)
  t586 = extract<47:40>(v5108)
  t587 = extract<39:32>(v5108)
  t588 = extract<31:24>(v5107)
  t589 = extract<23:16>(v5107)
  t590 = extract<15:8>(v5107)
  t591 = extract<63:56>(v5139)
  t592 = extract<55:48>(v5139)
  t593 = extract<47:40>(v5139)
  t594 = extract<39:32>(v5139)
  t595 = extract<31:24>(v5139)
  t596 = extract<23:16>(v5139)
  t597 = extract<15:8>(v5139)
  t598 = (v5493 - v5500)
  t599 = (((v5429 == 1) ? 0x1 : 0x0) & 0x1)
  t600 = zext<?>(v5561)
  t601 = (extract<31:0>(v5519) & v5562)
  t602 = extract<63:56>(v5566)
  t603 = extract<55:48>(v5566)
  t604 = extract<47:40>(v5566)
  t605 = extract<39:32>(v5566)
  t606 = extract<31:24>(v5565)
  t607 = extract<23:16>(v5565)
  t608 = extract<15:8>(v5565)
  t609 = extract<63:56>(v5595)
  t610 = extract<55:48>(v5595)
  t611 = extract<47:40>(v5595)
  t612 = extract<39:32>(v5595)
  t613 = extract<31:24>(v5595)
  t614 = extract<23:16>(v5595)
  t615 = extract<15:8>(v5595)
  t616 = extract<63:56>(v5637)
  t617 = extract<55:48>(v5637)
  t618 = extract<47:40>(v5637)
  t619 = extract<39:32>(v5637)
  t620 = extract<31:24>(v5637)
  t621 = extract<23:16>(v5637)
  t622 = extract<15:8>(v5637)
  t623 = extract<31:0>(v5968)
  t624 = extract<63:56>(v6154)
  t625 = extract<55:48>(v6154)
  t626 = extract<47:40>(v6154)
  t627 = extract<39:32>(v6154)
  t628 = extract<31:24>(v6154)
  t629 = extract<23:16>(v6154)
  t630 = extract<15:8>(v6154)
  t631 = extract<63:56>(v6496)
  t632 = extract<55:48>(v6496)
  t633 = extract<47:40>(v6496)
  t634 = extract<39:32>(v6496)
  t635 = extract<31:24>(v6496)
  t636 = extract<23:16>(v6496)
  t637 = extract<15:8>(v6496)
  t638 = extract<63:56>(v6266)
  t639 = extract<55:48>(v6266)
  t640 = extract<47:40>(v6266)
  t641 = extract<39:32>(v6266)
  t642 = extract<31:24>(v6266)
  t643 = extract<23:16>(v6266)
  t644 = extract<15:8>(v6266)
  t645 = extract<63:56>(v6310)
  t646 = extract<55:48>(v6310)
  t647 = extract<47:40>(v6310)
  t648 = extract<39:32>(v6310)
  t649 = extract<31:24>(v6310)
  t650 = extract<23:16>(v6310)
  t651 = extract<15:8>(v6310)
  t652 = extract<63:56>(v6676)
  t653 = extract<55:48>(v6676)
  t654 = extract<47:40>(v6676)
  t655 = extract<39:32>(v6676)
  t656 = extract<31:24>(v6676)
  t657 = extract<23:16>(v6676)
  t658 = extract<15:8>(v6676)
  t659 = extract<63:56>(v6730)
  t660 = extract<55:48>(v6730)
  t661 = extract<47:40>(v6730)
  t662 = extract<39:32>(v6730)
  t663 = extract<31:24>(v6730)
  t664 = extract<23:16>(v6730)
  t665 = extract<15:8>(v6730)
  t666 = extract<63:56>(v6871)
  t667 = extract<55:48>(v6871)
  t668 = extract<47:40>(v6871)
  t669 = extract<39:32>(v6871)
  t670 = extract<31:24>(v6871)
  t671 = extract<23:16>(v6871)
  t672 = extract<15:8>(v6871)
  t673 = extract<63:56>(v6975)
  t674 = extract<55:48>(v6975)
  t675 = extract<47:40>(v6975)
  t676 = extract<39:32>(v6975)
  t677 = extract<31:24>(v6975)
  t678 = extract<23:16>(v6975)
  t679 = extract<15:8>(v6975)
  t680 = extract<63:56>(v7028)
  t681 = extract<55:48>(v7028)
  t682 = extract<47:40>(v7028)
  t683 = extract<39:32>(v7028)
  t684 = extract<31:24>(v7028)
  t685 = extract<23:16>(v7028)
  t686 = extract<15:8>(v7028)
  t687 = concat(v6880, v6881, v6882, v6883, v6884, v6885, v6886, v6887, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t688 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v6739, v6740, v6741, v6742, v6743, v6744, v6745, v6746)
  t689 = concat(v6685, v6686, v6687, v6688, v6689, v6690, v6691, v6692, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t690 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t691 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t692 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v6611, v6612, v6613, v6614, v6615, v6616, v6617, v6618)
  t693 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t694 = concat(v6521, v6522, v6523, v6524, v6525, v6526, v6527, v6528, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t695 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t696 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t697 = concat(v6510, v6511, v6512, v6513, v6514, v6515, v6516, v6517, v6499, v6500, v6501, v6502, v6503, v6504, v6505, v6506)
  t698 = extract<63:56>(v8028)
  t699 = extract<55:48>(v8028)
  t700 = extract<47:40>(v8028)
  t701 = extract<39:32>(v8028)
  t702 = extract<31:24>(v8028)
  t703 = extract<23:16>(v8028)
  t704 = extract<15:8>(v8028)
  t705 = extract<63:56>(v8049)
  t706 = extract<55:48>(v8049)
  t707 = extract<47:40>(v8049)
  t708 = extract<39:32>(v8049)
  t709 = extract<31:24>(v8049)
  t710 = extract<23:16>(v8049)
  t711 = extract<15:8>(v8049)
  t712 = extract<63:56>(v7183)
  t713 = extract<55:48>(v7183)
  t714 = extract<47:40>(v7183)
  t715 = extract<39:32>(v7183)
  t716 = extract<31:24>(v7183)
  t717 = extract<23:16>(v7183)
  t718 = extract<15:8>(v7183)
  t719 = extract<63:56>(v8110)
  t720 = extract<55:48>(v8110)
  t721 = extract<47:40>(v8110)
  t722 = extract<39:32>(v8110)
  t723 = extract<31:24>(v8110)
  t724 = extract<23:16>(v8110)
  t725 = extract<15:8>(v8110)
  t726 = extract<63:56>(v8123)
  t727 = extract<55:48>(v8123)
  t728 = extract<47:40>(v8123)
  t729 = extract<39:32>(v8123)
  t730 = extract<31:24>(v8123)
  t731 = extract<23:16>(v8123)
  t732 = extract<15:8>(v8123)
  t733 = extract<63:56>(v8136)
  t734 = extract<55:48>(v8136)
  t735 = extract<47:40>(v8136)
  t736 = extract<39:32>(v8136)
  t737 = extract<31:24>(v8136)
  t738 = extract<23:16>(v8136)
  t739 = extract<15:8>(v8136)
  t740 = extract<63:56>(v8149)
  t741 = extract<55:48>(v8149)
  t742 = extract<47:40>(v8149)
  t743 = extract<39:32>(v8149)
  t744 = extract<31:24>(v8149)
  t745 = extract<23:16>(v8149)
  t746 = extract<15:8>(v8149)
  t747 = (v8166 - v8168)
  t748 = extract<63:56>(v8189)
  t749 = extract<55:48>(v8189)
  t750 = extract<47:40>(v8189)
  t751 = extract<39:32>(v8189)
  t752 = extract<31:24>(v8189)
  t753 = extract<23:16>(v8189)
  t754 = extract<15:8>(v8189)
  t755 = extract<63:56>(v8284)
  t756 = extract<55:48>(v8284)
  t757 = extract<47:40>(v8284)
  t758 = extract<39:32>(v8284)
  t759 = extract<31:24>(v8284)
  t760 = extract<23:16>(v8284)
  t761 = extract<15:8>(v8284)
  t762 = extract<63:56>(v8297)
  t763 = extract<55:48>(v8297)
  t764 = extract<47:40>(v8297)
  t765 = extract<39:32>(v8297)
  t766 = extract<31:24>(v8297)
  t767 = extract<23:16>(v8297)
  t768 = extract<15:8>(v8297)
  t769 = extract<63:56>(v8360)
  t770 = extract<55:48>(v8360)
  t771 = extract<47:40>(v8360)
  t772 = extract<39:32>(v8360)
  t773 = extract<31:24>(v8360)
  t774 = extract<23:16>(v8360)
  t775 = extract<15:8>(v8360)
  t776 = extract<63:56>(v8423)
  t777 = extract<55:48>(v8423)
  t778 = extract<47:40>(v8423)
  t779 = extract<39:32>(v8423)
  t780 = extract<31:24>(v8423)
  t781 = extract<23:16>(v8423)
  t782 = extract<15:8>(v8423)
  t783 = extract<63:56>(v8166)
  t784 = extract<55:48>(v8166)
  t785 = extract<47:40>(v8166)
  t786 = extract<39:32>(v8166)
  t787 = extract<31:24>(v8166)
  t788 = extract<23:16>(v8166)
  t789 = extract<15:8>(v8166)
  t790 = extract<63:56>(v8555)
  t791 = extract<55:48>(v8555)
  t792 = extract<47:40>(v8555)
  t793 = extract<39:32>(v8555)
  t794 = extract<31:24>(v8555)
  t795 = extract<23:16>(v8555)
  t796 = extract<15:8>(v8555)
  t797 = extract<63:56>(v8576)
  t798 = extract<55:48>(v8576)
  t799 = extract<47:40>(v8576)
  t800 = extract<39:32>(v8576)
  t801 = extract<31:24>(v8576)
  t802 = extract<23:16>(v8576)
  t803 = extract<15:8>(v8576)
  t804 = extract<31:0>(v8385)
  t805 = (v8852 ^ 0x57638e48)
  t806 = (v8855 + 0x35a5f4b7)
  t807 = extract<63:56>(v8872)
  t808 = extract<55:48>(v8872)
  t809 = extract<47:40>(v8872)
  t810 = extract<39:32>(v8872)
  t811 = extract<31:24>(v8872)
  t812 = extract<23:16>(v8872)
  t813 = extract<15:8>(v8872)
  t814 = extract<63:56>(v8901)
  t815 = extract<55:48>(v8901)
  t816 = extract<47:40>(v8901)
  t817 = extract<39:32>(v8901)
  t818 = extract<31:24>(v8901)
  t819 = extract<23:16>(v8901)
  t820 = extract<15:8>(v8901)
  t821 = extract<31:24>(v8863)
  t822 = extract<23:16>(v8863)
  t823 = extract<15:8>(v8863)
  t824 = (v8989 - v8996)
  t825 = (extract<31:0>(v9013) & extract<31:0>(v8916))
  t826 = (v9036 - v9027)
  t827 = extract<63:56>(v9090)
  t828 = extract<55:48>(v9090)
  t829 = extract<47:40>(v9090)
  t830 = extract<39:32>(v9090)
  t831 = extract<31:24>(v9090)
  t832 = extract<23:16>(v9090)
  t833 = extract<15:8>(v9090)
  t834 = extract<31:0>(v9036)
  t835 = (v9326 & extract<31:0>(v9046))
  t836 = (extract<31:0>(v9372) & extract<31:0>(v9046))
  t837 = extract<63:56>(v9375)
  t838 = extract<55:48>(v9375)
  t839 = extract<47:40>(v9375)
  t840 = extract<39:32>(v9375)
  t841 = extract<31:24>(v9374)
  t842 = extract<23:16>(v9374)
  t843 = extract<15:8>(v9374)
  t844 = extract<63:56>(v8005)
  t845 = extract<55:48>(v8005)
  t846 = extract<47:40>(v8005)
  t847 = extract<39:32>(v8005)
  t848 = extract<31:24>(v8005)
  t849 = extract<23:16>(v8005)
  t850 = extract<15:8>(v8005)
  t851 = extract<31:0>(v9755)
  t852 = ((((~(v8179) & ~(v8183)) == 1) ? 0x1 : 0x0) & extract<7:0>(v9329))
  t853 = zext<?>(v9779)
  t854 = (extract<31:0>(v9801) & extract<31:0>(v9755))
  t855 = extract<63:56>(v9935)
  t856 = extract<55:48>(v9935)
  t857 = extract<47:40>(v9935)
  t858 = extract<39:32>(v9935)
  t859 = extract<31:24>(v9935)
  t860 = extract<23:16>(v9935)
  t861 = extract<15:8>(v9935)
  t862 = extract<63:56>(v9966)
  t863 = extract<55:48>(v9966)
  t864 = extract<47:40>(v9966)
  t865 = extract<39:32>(v9966)
  t866 = extract<31:24>(v9966)
  t867 = extract<23:16>(v9966)
  t868 = extract<15:8>(v9966)
  t869 = extract<63:56>(v10074)
  t870 = extract<55:48>(v10074)
  t871 = extract<47:40>(v10074)
  t872 = extract<39:32>(v10074)
  t873 = extract<31:24>(v10074)
  t874 = extract<23:16>(v10074)
  t875 = extract<15:8>(v10074)
  t876 = extract<63:56>(v10120)
  t877 = extract<55:48>(v10120)
  t878 = extract<47:40>(v10120)
  t879 = extract<39:32>(v10120)
  t880 = extract<31:24>(v10120)
  t881 = extract<23:16>(v10120)
  t882 = extract<15:8>(v10120)
  t883 = extract<63:56>(v10172)
  t884 = extract<55:48>(v10172)
  t885 = extract<47:40>(v10172)
  t886 = extract<39:32>(v10172)
  t887 = extract<31:24>(v10172)
  t888 = extract<23:16>(v10172)
  t889 = extract<15:8>(v10172)
  t890 = extract<63:56>(v10254)
  t891 = extract<55:48>(v10254)
  t892 = extract<47:40>(v10254)
  t893 = extract<39:32>(v10254)
  t894 = extract<31:24>(v10254)
  t895 = extract<23:16>(v10254)
  t896 = extract<15:8>(v10254)
  t897 = extract<63:56>(v10289)
  t898 = extract<55:48>(v10289)
  t899 = extract<47:40>(v10289)
  t900 = extract<39:32>(v10289)
  t901 = extract<31:24>(v10289)
  t902 = extract<23:16>(v10289)
  t903 = extract<15:8>(v10289)
  t904 = extract<63:56>(v10345)
  t905 = extract<55:48>(v10345)
  t906 = extract<47:40>(v10345)
  t907 = extract<39:32>(v10345)
  t908 = extract<31:24>(v10345)
  t909 = extract<23:16>(v10345)
  t910 = extract<15:8>(v10345)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140078334: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x140c450f8: mov rbp, rsp
    rbp = v2770;

    // 0x140c45102: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x140c4510a: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x140c45113: mov r9, qword ptr [r12 + 0x88]
    r9 = v2058;

    // 0x140c45122: mov r14, qword ptr [r12 + 0xa8]
    r14 = v2315;

    // 0x140c4512a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x140c45136: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x140c45142: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x140c4514a: mov r10, r12
    r10 = v2673;

    // 0x140c4517c: mov r8, r14
    r8 = v2831;

    // 0x140c45192: mov r11, qword ptr [r10 + 0x158]
    r11 = v2059;

    // 0x140c451a1: mov rcx, qword ptr [r10 + 0x170]
    rcx = v2049;

    // 0x140c451f2: mov r9, rsi
    r9 = v3034;

    // 0x140c4520f: mov rcx, r9
    rcx = v3042;

    // 0x140c45231: mov rsi, rdi
    rsi = v2833;

    // 0x140c4524f: mov r10, rax
    r10 = v2902;

    // 0x140c452c7: mov r9, rcx
    r9 = v3255;

    // 0x140c452ca: mov r13, rcx
    r13 = v3255;

    // 0x140c452d4: mov rcx, r9
    rcx = v3270;

    // 0x140c452db: mov r15, r9
    r15 = v3270;

    // 0x140c452ef: mov r11, r13
    r11 = v3261;

    // 0x140c452f9: mov rcx, r11
    rcx = v3310;

    // 0x140c45300: mov rbx, r11
    rbx = v3310;

    // 0x140c45332: mov r10, r13
    r10 = v3261;

    // 0x140c4533c: mov rcx, r10
    rcx = v3388;

    // 0x140c45343: mov r11, r10
    r11 = v3388;

    // 0x140c45368: imul rax, rsi
    rax = v3247;

    // 0x140c4537f: mov r10, r13
    r10 = v3261;

    // 0x140c45389: mov rcx, r10
    rcx = v3486;

    // 0x140c45390: mov r11, r10
    r11 = v3486;

    // 0x140c453c9: mov rbx, r13
    rbx = v3261;

    // 0x140c453d3: mov r10, r13
    r10 = v3261;

    // 0x140c453dd: mov rcx, r10
    rcx = v3589;

    // 0x140c453e4: mov r9, r10
    r9 = v3589;

    // 0x140c453ff: mov rcx, rbx
    rcx = v3627;

    // 0x140c45406: mov r15, rbx
    r15 = v3627;

    // 0x140c4544d: mov rsi, r14
    rsi = v2831;

    // 0x140c4545f: mov r10, rsi
    r10 = v3726;

    // 0x140c45466: mov r15, r10
    r15 = v3762;

    // 0x140c45470: mov r10, rcx
    r10 = v3707;

    // 0x140c4549f: mov r13, r10
    r13 = v3853;

    // 0x140c454a9: mov r13, rsi
    r13 = v3726;

    // 0x140c45500: add rcx, rdi
    rcx = v3995;

    // 0x140c45507: mov rbx, qword ptr [rbp - 8]
    rbx = v3547;

    // 0x140c4550f: mov r15, rax
    r15 = v3455;

    // 0x140c45515: lea r14, [r8 + rcx]
    r14 = v4027;

    // 0x140c45554: mov r8, rdx
    r8 = v2859;

    // 0x140c4556f: add r11, r9
    r11 = v4110;

    // 0x140c45583: add rdi, r11
    rdi = v4140;

    // 0x140c455a0: mov rcx, rax
    rcx = v4171;

    // 0x140c455d1: add rdx, r9
    rdx = v4225;

    // 0x140c455e8: mov r13, r8
    r13 = v4090;

    // 0x140c45602: add rdx, r8
    rdx = v4296;

    // 0x140c45616: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2846;

    // 0x140c4561a: mov rax, rdx
    rax = v4325;

    // 0x140c4561d: xor rax, r8
    rax = v4323;

    // 0x140c45624: mov rcx, rax
    rcx = v4336;

    // 0x140c4562b: mov r9, rax
    r9 = v4336;

    // 0x140c45642: mov r11, rdx
    r11 = v4325;

    // 0x140c45645: xor r11, r10
    r11 = v4372;

    // 0x140c4564c: mov rcx, r11
    rcx = v4383;

    // 0x140c45653: mov rax, r11
    rax = v4383;

    // 0x140c45675: mov r11, rdx
    r11 = v4325;

    // 0x140c45678: xor r11, r10
    r11 = v4434;

    // 0x140c4567f: mov rcx, r11
    rcx = v4445;

    // 0x140c45686: mov rbx, r11
    rbx = v4445;

    // 0x140c456be: mov r11, rdx
    r11 = v4325;

    // 0x140c456c1: xor r11, r10
    r11 = v4511;

    // 0x140c456c8: mov rcx, r11
    rcx = v4522;

    // 0x140c456cf: mov rbx, r11
    rbx = v4522;

    // 0x140c45706: mov r10, rdx
    r10 = v4325;

    // 0x140c45709: xor r10, r9
    r10 = v4598;

    // 0x140c45710: mov rcx, r10
    rcx = v4609;

    // 0x140c45717: mov r11, r10
    r11 = v4609;

    // 0x140c45746: mov r11, rax
    r11 = v4677;

    // 0x140c45765: mov r10, qword ptr [rbp - 0x28]
    r10 = v2805;

    // 0x140c45769: mov r9, r10
    r9 = v4704;

    // 0x140c4576c: xor r9, r8
    r9 = t1;

    // 0x140c4576f: imul r9, r8
    r9 = t2;

    // 0x140c45773: mov rcx, r9
    rcx = v4715;

    // 0x140c45776: shr rcx, 0x3c
    rcx = t3;

    // 0x140c4577a: mov rax, r9
    rax = v4715;

    // 0x140c4577d: shr rax, 0x20
    rax = t4;

    // 0x140c45781: shr rax, cl
    rax = t5;

    // 0x140c45788: xor rax, r9
    rax = t6;

    // 0x140c4578b: imul rax, r8
    rax = t7;

    // 0x140c45799: mov rsi, r10
    rsi = v4704;

    // 0x140c4579c: xor rsi, rdx
    rsi = t8;

    // 0x140c4579f: imul rsi, rdx
    rsi = t9;

    // 0x140c457a3: mov rcx, rsi
    rcx = v4777;

    // 0x140c457a6: shr rcx, 0x3c
    rcx = t10;

    // 0x140c457aa: mov rdi, rsi
    rdi = v4777;

    // 0x140c457ad: shr rdi, 0x20
    rdi = t11;

    // 0x140c457b1: shr rdi, cl
    rdi = t12;

    // 0x140c457b4: xor rdi, rsi
    rdi = t13;

    // 0x140c457b7: imul rdi, rdx
    rdi = t14;

    // 0x140c457bb: xor rdi, rax
    rdi = t15;

    // 0x140c457c8: xor rdx, rdi
    rdx = t16;

    // 0x140c457d5: mov rdi, r10
    rdi = v4704;

    // 0x140c457d8: xor rdi, rsi
    rdi = t17;

    // 0x140c457db: imul rdi, rsi
    rdi = t18;

    // 0x140c457df: mov rcx, rdi
    rcx = v4844;

    // 0x140c457e2: shr rcx, 0x3c
    rcx = t19;

    // 0x140c457e6: mov r8, rdi
    r8 = v4844;

    // 0x140c457e9: shr r8, 0x20
    r8 = t20;

    // 0x140c457ed: shr r8, cl
    r8 = t21;

    // 0x140c457f0: xor r8, rdi
    r8 = t22;

    // 0x140c457f3: imul r8, rsi
    r8 = t23;

    // 0x140c457f7: xor r8, rax
    r8 = t24;

    // 0x140c45804: xor rcx, r8
    rcx = t25;

    // 0x140c45817: mov rsi, r11
    rsi = v4681;

    // 0x140c4581d: mov r14, rsi
    r14 = v4933;

    // 0x140c45831: sub r15, r11
    r15 = v4954;

    // 0x140c45834: imul r15, rdi
    r15 = v4956;

    // 0x140c45838: or rcx, rdx
    rcx = t26;

    // 0x140c4583b: sete dl
    rdx = t27;

    // 0x140c45848: mov rdi, r10
    rdi = v4704;

    // 0x140c4584b: xor rdi, rsi
    rdi = t28;

    // 0x140c4584e: imul rdi, rsi
    rdi = t29;

    // 0x140c45852: mov rcx, rdi
    rcx = v4988;

    // 0x140c45855: shr rcx, 0x3c
    rcx = t30;

    // 0x140c45859: mov r8, rdi
    r8 = v4988;

    // 0x140c4585c: shr r8, 0x20
    r8 = t31;

    // 0x140c45860: shr r8, cl
    r8 = t32;

    // 0x140c45863: xor r8, rdi
    r8 = t33;

    // 0x140c45866: imul r8, rsi
    r8 = t34;

    // 0x140c4586a: and bl, dl
    rbx = t35;

    // 0x140c4586c: xor r8, rax
    r8 = t36;

    // 0x140c4587e: sete dl
    rdx = t37;

    // 0x140c45881: mov r8, rdx
    r8 = v5059;

    // 0x140c45884: movzx edx, bl
    rdx = t38;

    // 0x140c45891: mov rdi, r10
    rdi = v4704;

    // 0x140c45894: xor rdi, rsi
    rdi = t39;

    // 0x140c45897: imul rdi, rsi
    rdi = t40;

    // 0x140c4589b: mov rcx, rdi
    rcx = v5078;

    // 0x140c4589e: shr rcx, 0x3c
    rcx = t41;

    // 0x140c458a2: mov r9, rdi
    r9 = v5078;

    // 0x140c458a5: shr r9, 0x20
    r9 = t42;

    // 0x140c458a9: shr r9, cl
    r9 = t43;

    // 0x140c458ac: and r8d, edx
    r8 = t44;

    // 0x140c458af: mov rbx, r8
    rbx = v5108;

    // 0x140c458b9: xor r9, rdi
    r9 = t45;

    // 0x140c458bc: imul r9, rsi
    r9 = t46;

    // 0x140c458c0: xor r9, rax
    r9 = t47;

    // 0x140c458c3: mov r12, r9
    r12 = v5139;

    // 0x140c458d4: mov r10, qword ptr [rbp - 0x38]
    r10 = v2932;

    // 0x140c458d8: mov rdi, r10
    rdi = v5161;

    // 0x140c458db: xor rdi, rdx
    rdi = t48;

    // 0x140c458de: imul rdi, rdx
    rdi = t49;

    // 0x140c458e2: mov rcx, rdi
    rcx = v5172;

    // 0x140c458e5: shr rcx, 0x3c
    rcx = t50;

    // 0x140c458e9: mov rsi, rdi
    rsi = v5172;

    // 0x140c458ec: shr rsi, 0x20
    rsi = t51;

    // 0x140c458f0: shr rsi, cl
    rsi = t52;

    // 0x140c458fd: mov r9, r10
    r9 = v5161;

    // 0x140c45900: xor r9, r8
    r9 = t53;

    // 0x140c45903: imul r9, r8
    r9 = t54;

    // 0x140c45907: mov rcx, r9
    rcx = v5212;

    // 0x140c4590a: shr rcx, 0x3c
    rcx = t55;

    // 0x140c4590e: mov rax, r9
    rax = v5212;

    // 0x140c45911: shr rax, 0x20
    rax = t56;

    // 0x140c45915: shr rax, cl
    rax = t57;

    // 0x140c45918: xor rsi, rdi
    rsi = t58;

    // 0x140c4591b: imul rsi, rdx
    rsi = t59;

    // 0x140c4591f: xor rax, r9
    rax = t60;

    // 0x140c45922: imul rax, r8
    rax = t61;

    // 0x140c45926: xor rsi, rax
    rsi = t62;

    // 0x140c45933: xor rdx, rsi
    rdx = t63;

    // 0x140c45940: mov rdi, r10
    rdi = v5161;

    // 0x140c45943: xor rdi, rsi
    rdi = t64;

    // 0x140c45946: imul rdi, rsi
    rdi = t65;

    // 0x140c4594a: mov rcx, rdi
    rcx = v5290;

    // 0x140c4594d: shr rcx, 0x3c
    rcx = t66;

    // 0x140c45951: mov r8, rdi
    r8 = v5290;

    // 0x140c45954: shr r8, 0x20
    r8 = t67;

    // 0x140c45958: shr r8, cl
    r8 = t68;

    // 0x140c4595b: xor r8, rdi
    r8 = t69;

    // 0x140c4595e: imul r8, rsi
    r8 = t70;

    // 0x140c45962: xor r8, rax
    r8 = t71;

    // 0x140c4596f: xor rcx, r8
    rcx = t72;

    // 0x140c45972: mov r11, r14
    r11 = v4941;

    // 0x140c45982: add r14, r12
    r14 = t73;

    // 0x140c45985: add r14, r11
    r14 = t74;

    // 0x140c45988: imul r14, rbx
    r14 = t75;

    // 0x140c4598f: mov rsi, qword ptr [rbp - 0x18]
    rsi = v3215;

    // 0x140c45996: sub r11, r14
    r11 = t76;

    // 0x140c459a3: add r12, r11
    r12 = t77;

    // 0x140c459ad: imul r12, rdi
    r12 = v5399;

    // 0x140c459b1: or rcx, rdx
    rcx = t78;

    // 0x140c459b4: sete dl
    rdx = t79;

    // 0x140c459b7: and dl, sil
    rdx = t80;

    // 0x140c459c4: mov r9, r10
    r9 = v5161;

    // 0x140c459c7: mov rdi, r10
    rdi = v5161;

    // 0x140c459ca: xor rdi, rsi
    rdi = t81;

    // 0x140c459cd: imul rdi, rsi
    rdi = t82;

    // 0x140c459d1: mov rcx, rdi
    rcx = v5453;

    // 0x140c459d4: shr rcx, 0x3c
    rcx = t83;

    // 0x140c459d8: mov r10, rdi
    r10 = v5453;

    // 0x140c459db: shr r10, 0x20
    r10 = t84;

    // 0x140c459df: shr r10, cl
    r10 = t85;

    // 0x140c459e2: xor r10, rdi
    r10 = t86;

    // 0x140c459e5: imul r10, rsi
    r10 = t87;

    // 0x140c459e9: xor r10, rax
    r10 = t88;

    // 0x140c459fb: sete sil
    rsi = t89;

    // 0x140c459ff: mov r8, rsi
    r8 = v5517;

    // 0x140c45a0c: mov rdi, r9
    rdi = v5442;

    // 0x140c45a0f: xor rdi, rsi
    rdi = t90;

    // 0x140c45a12: imul rdi, rsi
    rdi = t91;

    // 0x140c45a16: mov rcx, rdi
    rcx = v5532;

    // 0x140c45a19: shr rcx, 0x3c
    rcx = t92;

    // 0x140c45a1d: mov r9, rdi
    r9 = v5532;

    // 0x140c45a20: shr r9, 0x20
    r9 = t93;

    // 0x140c45a24: shr r9, cl
    r9 = t94;

    // 0x140c45a27: movzx ecx, dl
    rcx = t95;

    // 0x140c45a2a: and r8d, ecx
    r8 = t96;

    // 0x140c45a31: xor r9, rdi
    r9 = t97;

    // 0x140c45a34: imul r9, rsi
    r9 = t98;

    // 0x140c45a38: xor r9, rax
    r9 = t99;

    // 0x140c45a3f: lea rax, [r11 + r9]
    rax = t100;

    // 0x140c45a43: sub rax, r12
    rax = t101;

    // 0x140c45a50: add r9, rax
    r9 = t102;

    // 0x140c45a53: imul r9, r8
    r9 = t103;

    // 0x140c45a57: lea rax, [r12 + r9]
    rax = t104;

    // 0x140c45a5f: mov rsi, r11
    rsi = v5389;

    // 0x140c45a62: sub rsi, rax
    rsi = t105;

    // 0x140c45a6f: mov rdi, qword ptr [rbp - 0x40]
    rdi = v2949;

    // 0x140c45a73: mov rax, rdi
    rax = v5662;

    // 0x140c45a76: xor rax, r10
    rax = t106;

    // 0x140c45a79: imul rax, r10
    rax = t107;

    // 0x140c45a7d: mov rcx, rax
    rcx = v5673;

    // 0x140c45a80: shr rcx, 0x3c
    rcx = t108;

    // 0x140c45a84: mov rdx, rax
    rdx = v5673;

    // 0x140c45a87: shr rdx, 0x20
    rdx = t109;

    // 0x140c45a8b: shr rdx, cl
    rdx = t110;

    // 0x140c45a98: add r8, rsi
    r8 = t111;

    // 0x140c45a9b: xor rdx, rax
    rdx = t112;

    // 0x140c45a9e: imul rdx, r10
    rdx = t113;

    // 0x140c45aac: mov r10, rdi
    r10 = v5662;

    // 0x140c45aaf: mov rbx, rdi
    rbx = v5662;

    // 0x140c45ab2: xor r10, rax
    r10 = t114;

    // 0x140c45ab5: imul r10, rax
    r10 = t115;

    // 0x140c45ab9: mov rcx, r10
    rcx = v5736;

    // 0x140c45abc: shr rcx, 0x3c
    rcx = t116;

    // 0x140c45ac0: mov rsi, r10
    rsi = v5736;

    // 0x140c45ac3: shr rsi, 0x20
    rsi = t117;

    // 0x140c45ac7: shr rsi, cl
    rsi = t118;

    // 0x140c45aca: xor rsi, r10
    rsi = t119;

    // 0x140c45acd: imul rsi, rax
    rsi = t120;

    // 0x140c45ad1: xor rdx, rsi
    rdx = t121;

    // 0x140c45ade: mov rax, rbx
    rax = v5727;

    // 0x140c45ae1: xor rax, rdi
    rax = t122;

    // 0x140c45ae4: imul rax, rdi
    rax = t123;

    // 0x140c45ae8: mov rcx, rax
    rcx = v5794;

    // 0x140c45aeb: shr rcx, 0x3c
    rcx = t124;

    // 0x140c45aef: mov r10, rax
    r10 = v5794;

    // 0x140c45af2: shr r10, 0x20
    r10 = t125;

    // 0x140c45af6: shr r10, cl
    r10 = t126;

    // 0x140c45b03: xor rcx, rdx
    rcx = t127;

    // 0x140c45b06: xor r10, rax
    r10 = t128;

    // 0x140c45b09: imul r10, rdi
    r10 = t129;

    // 0x140c45b0d: xor r10, rsi
    r10 = t130;

    // 0x140c45b1a: xor rax, r10
    rax = t131;

    // 0x140c45b1d: or rax, rcx
    rax = t132;

    // 0x140c45b2a: mov rdi, rbx
    rdi = v5727;

    // 0x140c45b2d: xor rdi, rdx
    rdi = t133;

    // 0x140c45b30: imul rdi, rdx
    rdi = t134;

    // 0x140c45b34: mov rcx, rdi
    rcx = v5877;

    // 0x140c45b37: shr rcx, 0x3c
    rcx = t135;

    // 0x140c45b3b: mov r10, rdi
    r10 = v5877;

    // 0x140c45b3e: shr r10, 0x20
    r10 = t136;

    // 0x140c45b42: shr r10, cl
    r10 = t137;

    // 0x140c45b45: xor r10, rdi
    r10 = t138;

    // 0x140c45b48: imul r10, rdx
    r10 = t139;

    // 0x140c45b4c: xor r10, rsi
    r10 = t140;

    // 0x140c45b59: xor rcx, r10
    rcx = t141;

    // 0x140c45b5c: mov rsi, r13
    rsi = v4272;

    // 0x140c45b61: mov rdi, qword ptr [rbp - 0x90]
    rdi = v2891;

    // 0x140c45b72: mov r10, rdx
    r10 = v5946;

    // 0x140c45b78: or rcx, rax
    rcx = t142;

    // 0x140c45b7b: sete r13b
    r13 = t143;

    // 0x140c45b7f: or r13d, dword ptr [rbp - 8]
    r13 = t144;

    // 0x140c45b90: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3261;

    // 0x140c45b9e: mov rcx, rdi
    rcx = v5996;

    // 0x140c45ba5: mov rdx, rdi
    rdx = v5996;

    // 0x140c45bba: add rdx, r11
    rdx = t145;

    // 0x140c45bbd: sub rdx, r12
    rdx = t146;

    // 0x140c45bc0: sub rdx, r9
    rdx = t147;

    // 0x140c45bc3: sub rdx, r8
    rdx = v6059;

    // 0x140c45bd0: add rax, rdx
    rax = t148;

    // 0x140c45bd3: mov rcx, qword ptr [rbp - 0x50]
    rcx = v2792;

    // 0x140c45bd7: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4681;

    // 0x140c45bdb: add rcx, rdx
    rcx = v6085;

    // 0x140c45be5: add r15, r14
    r15 = t149;

    // 0x140c45be8: add r15, qword ptr [rbp - 0x60]
    r15 = t150;

    // 0x140c45bec: add r15, r8
    r15 = v6124;

    // 0x140c45bf9: add rcx, r15
    rcx = t151;

    // 0x140c45c00: add rcx, rax
    rcx = v6142;

    // 0x140c45c11: mov rdx, rsi
    rdx = v5933;

    // 0x140c45c1b: mov rsi, qword ptr [rbp - 0x28]
    rsi = v2805;

    // 0x140c45c1f: sub rax, rsi
    rax = t152;

    // 0x140c45c2c: add rcx, rax
    rcx = t153;

    // 0x140c45c40: sub rax, rsi
    rax = t154;

    // 0x140c45c43: sub rax, rcx
    rax = v6228;

    // 0x140c45c50: add rdi, rax
    rdi = t155;

    // 0x140c45c53: add rcx, rsi
    rcx = v6195;

    // 0x140c45c5a: add rdi, rcx
    rdi = v6254;

    // 0x140c45c5d: mov r9, rbx
    r9 = v5727;

    // 0x140c45c60: mov rax, qword ptr [rbp - 0xf0]
    rax = v2818;

    // 0x140c45c67: sub r9, rax
    r9 = t156;

    // 0x140c45c6a: mov rbx, r13
    rbx = v5978;

    // 0x140c45c71: or rbx, r10
    rbx = v5952;

    // 0x140c45c78: add r9, rax
    r9 = v6276;

    // 0x140c45c7b: mov r11, qword ptr [rbp - 0xe8]
    r11 = v3042;

    // 0x140c45c82: mov rax, qword ptr [rbp - 0x30]
    rax = v2846;

    // 0x140c45c86: sub r11, rax
    r11 = v6318;

    // 0x140c45c8d: add r11, rax
    r11 = v6320;

    // 0x140c45cb9: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v3726;

    // 0x140c45cc7: mov r10, rax
    r10 = v6353;

    // 0x140c45ce3: mov rsi, qword ptr [rbp - 0xd8]
    rsi = v3762;

    // 0x140c45d11: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v4244;

    // 0x140c45d26: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4304;

    // 0x140c45d31: mov r12, qword ptr [rbp - 0xc8]
    r12 = v2673;

    // 0x140c45d38: mov rdx, qword ptr [rbp - 8]
    rdx = v6154;

    // 0x140c45d4d: seta dil
    rdi = t157;

    // 0x140c45d57: sete r9b
    r9 = t158;

    // 0x140c45d79: sub r8, r11
    r8 = v6566;

    // 0x140c45d83: add r8, r11
    r8 = v6334;

    // 0x140c45d8e: mov rax, qword ptr [rbp - 0x38]
    rax = v2932;

    // 0x140c45d92: sub rcx, rax
    rcx = t159;

    // 0x140c45d95: mov r11, qword ptr [rbp - 0x78]
    r11 = v5407;

    // 0x140c45d99: mov r15, qword ptr [rbp - 0x70]
    r15 = v5566;

    // 0x140c45d9d: or r11, r15
    r11 = t160;

    // 0x140c45da0: imul rcx, r11
    rcx = t161;

    // 0x140c45da4: mov rdi, qword ptr [rbp - 0x28]
    rdi = v2805;

    // 0x140c45da8: sub rdi, rax
    rdi = t162;

    // 0x140c45dab: add rax, rcx
    rax = t163;

    // 0x140c45dae: sub rdi, rcx
    rdi = t164;

    // 0x140c45db5: add rdi, rax
    rdi = v6656;

    // 0x140c45dca: mov rbx, qword ptr [rbp - 0x58]
    rbx = v5933;

    // 0x140c45dd1: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2949;

    // 0x140c45dd5: sub rax, rdx
    rax = t165;

    // 0x140c45de2: add rcx, rax
    rcx = t166;

    // 0x140c45de9: add rcx, rdx
    rcx = v6706;

    // 0x140c45e0e: mov r14, qword ptr [rbp - 0x48]
    r14 = v2833;

    // 0x140c45e12: mov rdx, r14
    rdx = v6768;

    // 0x140c45e15: sub rdx, qword ptr [rbp - 0x10]
    rdx = v6770;

    // 0x140c45e26: add rdx, qword ptr [rbp - 0x80]
    rdx = t167;

    // 0x140c45e2a: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4902;

    // 0x140c45e31: imul rax, rsi
    rax = v6782;

    // 0x140c45e35: sub rdx, rax
    rdx = t168;

    // 0x140c45e42: add rdi, rdx
    rdi = t169;

    // 0x140c45e45: mov rdx, qword ptr [rbp - 0x88]
    rdx = v5108;

    // 0x140c45e4c: imul rdi, rdx
    rdi = t170;

    // 0x140c45e50: or rdx, rsi
    rdx = t171;

    // 0x140c45e53: imul rcx, rdx
    rcx = t172;

    // 0x140c45e57: sub r10, rcx
    r10 = t173;

    // 0x140c45e64: add r8, r10
    r8 = t174;

    // 0x140c45e71: add r9, rcx
    r9 = t175;

    // 0x140c45e74: imul r8, r11
    r8 = t176;

    // 0x140c45e78: add r9, r8
    r9 = t177;

    // 0x140c45e90: mov rsi, qword ptr [rbp - 0x98]
    rsi = v4933;

    // 0x140c45e9d: mov r9, qword ptr [rbp - 0x50]
    r9 = v2792;

    // 0x140c45ea1: sub rsi, rdi
    rsi = t178;

    // 0x140c45ea4: sub rsi, r9
    rsi = t179;

    // 0x140c45eb1: add rcx, rsi
    rcx = t180;

    // 0x140c45eb8: add rax, rdi
    rax = t181;

    // 0x140c45ec5: add rdi, rax
    rdi = t182;

    // 0x140c45ec8: imul rcx, r11
    rcx = t183;

    // 0x140c45ecc: add rdi, rcx
    rdi = t184;

    // 0x140c45ee1: add rax, qword ptr [rbp - 0x18]
    rax = t185;

    // 0x140c45ee5: imul rax, r15
    rax = t186;

    // 0x140c45ee9: mov rdi, r9
    rdi = v6917;

    // 0x140c45efc: add rcx, rax
    rcx = t187;

    // 0x140c45f11: imul rax, rdx
    rax = t188;

    // 0x140c45f26: imul rsi, rdx
    rsi = t189;

    // 0x140c45f34: add rcx, rsi
    rcx = t190;

    // 0x140c45f37: imul rcx, r11
    rcx = t191;

    // 0x140c45f3b: sub rsi, rcx
    rsi = t192;

    // 0x140c45f48: add rdx, rsi
    rdx = t193;

    // 0x140c45f50: sub rsi, rdx
    rsi = v7081;

    // 0x140c45f5d: add rdi, rsi
    rdi = t194;

    // 0x140c45f64: add rax, r14
    rax = t195;

    // 0x140c45f67: add rax, rcx
    rax = t196;

    // 0x140c45f6a: add rax, rdx
    rax = v7133;

    // 0x140c45f6d: add rax, rdi
    rax = v7141;

    // 0x140c45f7a: add rcx, rax
    rcx = t197;

    // 0x140c45f7d: add rcx, qword ptr [rbp - 8]
    rcx = t198;

    // 0x140c45f88: pop rbp
    rbp = v2057;

    // 0x14038d643: mov rax, qword ptr [r12 + 0x1a0]
    rax = v6975;

    // 0x14038d64b: mov rbx, qword ptr [r12 + 0x1a8]
    rbx = v7028;

    // 0x14038d65a: mov rsp, r12
    rsp = v6494;

    // 0x14038d65d: lea rdx, [r12 + rax]
    rdx = t199;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t200;
    zmm0 = t201;
    zmm0 = t202;
    zmm0 = t203;
    zmm0 = t204;
    zmm0 = t205;
    zmm0 = t206;
    zmm0 = t207;
    zmm0 = t208;
    zmm0 = t209;
    zmm0 = t210;

    // 0x14038d675: add rsp, rax
    rsp = t211;

    // 0x14038d691: mov r12, rsp
    r12 = v7996;

    // 0x14038d694: and rsp, 0xfffffffffffffff0
    rsp = t212;

    // 0x14038d698: sub rsp, 8
    rsp = t213;

    // 0x1426f807f: mov rax, qword ptr [r12]
    rax = v6496;

    // 0x1426f808d: add rcx, rax
    rcx = t214;

    // 0x1426f809e: add rdx, rax
    rdx = t215;

    // 0x1426f80a9: add rcx, qword ptr [r12 + 0xc0]
    rcx = t216;

    // 0x1426f80bb: add rax, rcx
    rax = t217;

    // 0x1421500e0: push rbp
    rsp = t218;

    // 0x1421500e1: mov rbp, rsp
    rbp = v8088;

    // 0x1421500e4: sub rsp, 0x80
    rsp = t219;

    // 0x1421500eb: mov rax, qword ptr [r12]
    rax = v8028;

    // 0x1421500f3: mov rax, qword ptr [r12 + 8]
    rax = v6266;

    // 0x1421500fc: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x142150105: mov rax, qword ptr [r12 + 0x88]
    rax = v6310;

    // 0x142150121: mov rdi, qword ptr [r12 + 0x1a0]
    rdi = v8049;

    // 0x142150138: seta dl
    rdx = t220;

    // 0x14215013b: mov r9, rdx
    r9 = v8185;

    // 0x14215013e: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x142150154: xor rax, rdi
    rax = t221;

    // 0x142150157: lea r8, [rbp - 0x80]
    r8 = t222;

    // 0x14215015b: mov rdx, rsi
    rdx = v8164;

    // 0x14215015e: mov r11, rsi
    r11 = v8164;

    // 0x142150165: sub rdx, r8
    rdx = t223;

    // 0x142150168: add rdx, rax
    rdx = t224;

    // 0x142150175: add rax, rdx
    rax = t225;

    // 0x142150184: imul rax, r9
    rax = t226;

    // 0x14215018c: mov rbx, qword ptr [r12 + 0x158]
    rbx = v6676;

    // 0x142150194: mov rdx, qword ptr [r12 + 0x170]
    rdx = v6730;

    // 0x1421501a0: mov rdx, qword ptr [r12 + 0x198]
    rdx = v6871;

    // 0x1421501ba: xor rax, rdi
    rax = t227;

    // 0x1421501bd: sub rcx, r8
    rcx = t228;

    // 0x1421501c0: add rax, rcx
    rax = t229;

    // 0x1421501cd: add rdx, rax
    rdx = t230;

    // 0x1421501da: xor rax, rdi
    rax = t231;

    // 0x1421501e7: add rsi, rax
    rsi = t232;

    // 0x1421501ea: imul rdx, r9
    rdx = t233;

    // 0x1421501fc: mov r8, rdi
    r8 = v8166;

    // 0x1421501ff: xor rdx, rdi
    rdx = t234;

    // 0x142150202: add rdx, rcx
    rdx = t235;

    // 0x14215020f: add r9, rdx
    r9 = t236;

    // 0x14215021c: xor rdx, rdi
    rdx = t237;

    // 0x142150229: add rax, rdx
    rax = t238;

    // 0x14215023a: xor rdx, rdi
    rdx = t239;

    // 0x14215023d: add rdx, rcx
    rdx = t240;

    // 0x14215024a: add r15, rdx
    r15 = t241;

    // 0x142150257: xor rdx, rdi
    rdx = t242;

    // 0x14215025a: add rdx, rcx
    rdx = t243;

    // 0x142150267: add r10, rdx
    r10 = t244;

    // 0x142150274: xor rsi, rdi
    rsi = t245;

    // 0x142150277: add rsi, rcx
    rsi = t246;

    // 0x142150284: add rax, rsi
    rax = t247;

    // 0x142150287: mov rsi, rax
    rsi = v8515;

    // 0x142150294: xor rcx, rdi
    rcx = t248;

    // 0x1421502a8: add rax, rcx
    rax = t249;

    // 0x1421502b9: mov rdx, rbx
    rdx = v8282;

    // 0x1421502bc: xor rbx, r11
    rbx = t250;

    // 0x1421502bf: imul rbx, r11
    rbx = t251;

    // 0x1421502c3: mov rcx, rbx
    rcx = v8585;

    // 0x1421502c6: shr rcx, 0x3c
    rcx = t252;

    // 0x1421502ca: mov rdi, rbx
    rdi = v8585;

    // 0x1421502cd: shr rdi, 0x20
    rdi = t253;

    // 0x1421502d1: shr rdi, cl
    rdi = t254;

    // 0x1421502de: mov rax, rdx
    rax = v8576;

    // 0x1421502e1: xor rax, r14
    rax = t255;

    // 0x1421502e4: imul rax, r14
    rax = t256;

    // 0x1421502e8: mov rcx, rax
    rcx = v8625;

    // 0x1421502eb: shr rcx, 0x3c
    rcx = t257;

    // 0x1421502ef: mov r13, rax
    r13 = v8625;

    // 0x1421502f2: shr r13, 0x20
    r13 = t258;

    // 0x1421502f6: shr r13, cl
    r13 = t259;

    // 0x1421502f9: xor rdi, rbx
    rdi = t260;

    // 0x1421502fc: imul rdi, r11
    rdi = t261;

    // 0x142150300: xor r13, rax
    r13 = t262;

    // 0x142150303: imul r13, r14
    r13 = t263;

    // 0x142150307: xor r13, rdi
    r13 = t264;

    // 0x142150314: add r14, r13
    r14 = t265;

    // 0x142150321: mov r11, rdx
    r11 = v8576;

    // 0x142150324: xor r11, rax
    r11 = t266;

    // 0x142150327: imul r11, rax
    r11 = t267;

    // 0x14215032b: mov rcx, r11
    rcx = v8704;

    // 0x14215032e: shr rcx, 0x3c
    rcx = t268;

    // 0x142150332: mov rbx, r11
    rbx = v8704;

    // 0x142150335: shr rbx, 0x20
    rbx = t269;

    // 0x142150339: shr rbx, cl
    rbx = t270;

    // 0x14215033c: xor rbx, r11
    rbx = t271;

    // 0x14215033f: imul rbx, rax
    rbx = t272;

    // 0x142150343: xor rbx, rdi
    rbx = t273;

    // 0x142150350: xor r11, rbx
    r11 = t274;

    // 0x14215035d: mov rbx, rdx
    rbx = v8576;

    // 0x142150364: xor rbx, rax
    rbx = t275;

    // 0x142150367: imul rbx, rax
    rbx = t276;

    // 0x14215036b: mov rcx, rbx
    rcx = v8782;

    // 0x14215036e: shr rcx, 0x3c
    rcx = t277;

    // 0x142150372: mov r13, rbx
    r13 = v8782;

    // 0x142150375: shr r13, 0x20
    r13 = t278;

    // 0x142150379: shr r13, cl
    r13 = t279;

    // 0x14215037c: xor r13, rbx
    r13 = t280;

    // 0x14215037f: imul r13, rax
    r13 = t281;

    // 0x142150383: xor r13, rdi
    r13 = t282;

    // 0x142150390: xor rax, r13
    rax = t283;

    // 0x142150393: mov rcx, qword ptr [rbp - 0x28]
    rcx = v8187;

    // 0x142150397: imul r9, rcx
    r9 = t284;

    // 0x14215039b: imul r15, rcx
    r15 = t285;

    // 0x14215039f: imul r10, rcx
    r10 = t286;

    // 0x1421503a3: mov r13d, r8d
    r13 = t287;

    // 0x1421503a6: xor r13d, 0x57638e48
    r13 = t288;

    // 0x1421503ad: add r13d, 0x35a5f4b7
    r13 = t289;

    // 0x1421503b4: imul rsi, rcx
    rsi = t290;

    // 0x1421503be: or rax, r11
    rax = t291;

    // 0x1421503c1: mov rax, qword ptr [rbp - 0x30]
    rax = v8423;

    // 0x1421503c5: lea r8, [rbp - 0x80]
    r8 = t222;

    // 0x1421503cd: sete bl
    rbx = t292;

    // 0x1421503da: mov r9, rdx
    r9 = v8576;

    // 0x1421503dd: xor r9, rsi
    r9 = t293;

    // 0x1421503e0: imul r9, rsi
    r9 = t294;

    // 0x1421503e4: mov rcx, r9
    rcx = v8929;

    // 0x1421503e7: shr rcx, 0x3c
    rcx = t295;

    // 0x1421503eb: mov r11, r9
    r11 = v8929;

    // 0x1421503ee: shr r11, 0x20
    r11 = t296;

    // 0x1421503f2: shr r11, cl
    r11 = t297;

    // 0x1421503fd: mov rdx, r8
    rdx = v8903;

    // 0x142150400: xor r11, r9
    r11 = t298;

    // 0x142150403: imul r11, rsi
    r11 = t299;

    // 0x142150407: xor r11, rdi
    r11 = t300;

    // 0x142150419: sete al
    rax = t301;

    // 0x14215041c: and eax, ebx
    rax = t302;

    // 0x14215041e: imul rax, r14
    rax = t303;

    // 0x14215042f: mov rbx, qword ptr [rbp - 0x18]
    rbx = v8166;

    // 0x142150436: seta r10b
    r10 = t304;

    // 0x142150444: mov r11, qword ptr [rbp - 0x20]
    r11 = v8149;

    // 0x142150448: mov r9, r11
    r9 = v9050;

    // 0x14215044b: xor r9, r8
    r9 = t305;

    // 0x14215044e: imul r9, r8
    r9 = t306;

    // 0x142150452: mov rcx, r9
    rcx = v9061;

    // 0x142150455: shr rcx, 0x3c
    rcx = t307;

    // 0x142150459: mov rdi, r9
    rdi = v9061;

    // 0x14215045c: shr rdi, 0x20
    rdi = t308;

    // 0x142150460: shr rdi, cl
    rdi = t309;

    // 0x142150463: mov rcx, qword ptr [rbp - 0x10]
    rcx = v8555;

    // 0x142150467: mov rsi, qword ptr [rbp - 8]
    rsi = v8872;

    // 0x14215046f: xor rdi, r9
    rdi = t310;

    // 0x142150472: imul rdi, r8
    rdi = t311;

    // 0x142150480: mov rsi, r11
    rsi = v9050;

    // 0x142150483: mov r15, r11
    r15 = v9050;

    // 0x142150486: xor rsi, rdx
    rsi = t312;

    // 0x142150489: imul rsi, rdx
    rsi = t313;

    // 0x14215048d: mov rcx, rsi
    rcx = v9129;

    // 0x142150490: shr rcx, 0x3c
    rcx = t314;

    // 0x142150494: mov r8, rsi
    r8 = v9129;

    // 0x142150497: shr r8, 0x20
    r8 = t315;

    // 0x14215049b: shr r8, cl
    r8 = t316;

    // 0x14215049e: xor r8, rsi
    r8 = t317;

    // 0x1421504a1: imul r8, rdx
    r8 = t318;

    // 0x1421504a5: xor r8, rdi
    r8 = t319;

    // 0x1421504b2: xor rdx, r8
    rdx = t320;

    // 0x1421504bf: mov r9, r11
    r9 = v9050;

    // 0x1421504c2: xor r9, r8
    r9 = t321;

    // 0x1421504c5: imul r9, r8
    r9 = t322;

    // 0x1421504c9: mov rcx, r9
    rcx = v9196;

    // 0x1421504cc: shr rcx, 0x3c
    rcx = t323;

    // 0x1421504d0: mov rsi, r9
    rsi = v9196;

    // 0x1421504d3: shr rsi, 0x20
    rsi = t324;

    // 0x1421504d7: shr rsi, cl
    rsi = t325;

    // 0x1421504da: xor rsi, r9
    rsi = t326;

    // 0x1421504dd: imul rsi, r8
    rsi = t327;

    // 0x1421504e1: xor rsi, rdi
    rsi = t328;

    // 0x1421504ee: mov r9, r11
    r9 = v9050;

    // 0x1421504f1: xor r9, r8
    r9 = t329;

    // 0x1421504f4: imul r9, r8
    r9 = t330;

    // 0x1421504f8: mov rcx, r9
    rcx = v9254;

    // 0x1421504fb: shr rcx, 0x3c
    rcx = t331;

    // 0x1421504ff: mov r11, r9
    r11 = v9254;

    // 0x142150502: shr r11, 0x20
    r11 = t332;

    // 0x142150506: shr r11, cl
    r11 = t333;

    // 0x142150513: xor rcx, rsi
    rcx = t334;

    // 0x142150516: or rcx, rdx
    rcx = t335;

    // 0x142150519: xor r11, r9
    r11 = t336;

    // 0x14215051c: imul r11, r8
    r11 = t337;

    // 0x142150520: xor r11, rdi
    r11 = t338;

    // 0x14215052d: xor rdx, r11
    rdx = t339;

    // 0x142150530: mov r13d, ebx
    r13 = t340;

    // 0x142150533: mov r11, rbx
    r11 = v9036;

    // 0x142150536: and r13d, r10d
    r13 = t341;

    // 0x142150543: sub r8, rax
    r8 = t342;

    // 0x14215054b: add r8, rsi
    r8 = t343;

    // 0x14215054e: imul r8, r13
    r8 = t344;

    // 0x142150552: or rdx, rcx
    rdx = t345;

    // 0x14215055a: sete cl
    rcx = t346;

    // 0x14215055d: and ecx, r10d
    rcx = t347;

    // 0x142150560: mov r10, rcx
    r10 = v9375;

    // 0x142150571: mov rsi, r15
    rsi = v9120;

    // 0x142150574: xor rsi, rdx
    rsi = t348;

    // 0x142150577: imul rsi, rdx
    rsi = t349;

    // 0x14215057b: mov rcx, rsi
    rcx = v9406;

    // 0x14215057e: shr rcx, 0x3c
    rcx = t350;

    // 0x142150586: mov r12, rsi
    r12 = v9406;

    // 0x142150589: shr r12, 0x20
    r12 = t351;

    // 0x14215058d: shr r12, cl
    r12 = t352;

    // 0x142150590: xor r12, rsi
    r12 = t353;

    // 0x142150593: imul r12, rdx
    r12 = t354;

    // 0x142150597: xor r12, rdi
    r12 = t355;

    // 0x14215059a: add r8, rax
    r8 = t356;

    // 0x14215059d: mov rax, r12
    rax = v9457;

    // 0x1421505a0: sub rax, r8
    rax = t357;

    // 0x1421505ad: add r14, rax
    r14 = t358;

    // 0x1421505ba: mov rax, r15
    rax = v9120;

    // 0x1421505bd: xor rax, rbx
    rax = t359;

    // 0x1421505c0: imul rax, rbx
    rax = t360;

    // 0x1421505c4: mov rcx, rax
    rcx = v9503;

    // 0x1421505c7: shr rcx, 0x3c
    rcx = t361;

    // 0x1421505cb: mov rdx, rax
    rdx = v9503;

    // 0x1421505ce: shr rdx, 0x20
    rdx = t362;

    // 0x1421505d2: shr rdx, cl
    rdx = t363;

    // 0x1421505d5: xor rdx, rax
    rdx = t364;

    // 0x1421505e2: mov r9, r15
    r9 = v9120;

    // 0x1421505e5: xor r9, rdi
    r9 = t365;

    // 0x1421505e8: imul r9, rdi
    r9 = t366;

    // 0x1421505ec: mov rcx, r9
    rcx = v9550;

    // 0x1421505ef: shr rcx, 0x3c
    rcx = t367;

    // 0x1421505f3: mov rsi, r9
    rsi = v9550;

    // 0x1421505f6: shr rsi, 0x20
    rsi = t368;

    // 0x1421505fa: shr rsi, cl
    rsi = t369;

    // 0x1421505fd: imul rdx, rbx
    rdx = t370;

    // 0x142150601: xor rsi, r9
    rsi = t371;

    // 0x142150604: imul rsi, rdi
    rsi = t372;

    // 0x142150608: xor rdx, rsi
    rdx = t373;

    // 0x142150615: mov rdi, r15
    rdi = v9120;

    // 0x142150618: xor rdi, rax
    rdi = t374;

    // 0x14215061b: imul rdi, rax
    rdi = t375;

    // 0x14215061f: mov rcx, rdi
    rcx = v9612;

    // 0x142150622: shr rcx, 0x3c
    rcx = t376;

    // 0x142150626: mov r9, rdi
    r9 = v9612;

    // 0x142150629: shr r9, 0x20
    r9 = t377;

    // 0x14215062d: shr r9, cl
    r9 = t378;

    // 0x14215063a: xor rcx, rdx
    rcx = t379;

    // 0x14215063d: xor r9, rdi
    r9 = t380;

    // 0x142150640: imul r9, rax
    r9 = t381;

    // 0x142150644: xor r9, rsi
    r9 = t382;

    // 0x142150651: xor rax, r9
    rax = t383;

    // 0x142150654: or rax, rcx
    rax = t384;

    // 0x142150661: mov rdi, r15
    rdi = v9120;

    // 0x142150664: xor rdi, rdx
    rdi = t385;

    // 0x142150667: imul rdi, rdx
    rdi = t386;

    // 0x14215066b: mov rcx, rdi
    rcx = v9695;

    // 0x14215066e: shr rcx, 0x3c
    rcx = t387;

    // 0x142150672: mov r9, rdi
    r9 = v9695;

    // 0x142150675: shr r9, 0x20
    r9 = t388;

    // 0x142150679: shr r9, cl
    r9 = t389;

    // 0x14215067c: xor r9, rdi
    r9 = t390;

    // 0x14215067f: imul r9, rdx
    r9 = t391;

    // 0x142150683: xor r9, rsi
    r9 = t392;

    // 0x142150690: xor rcx, r9
    rcx = t393;

    // 0x142150693: imul r14, r10
    r14 = t394;

    // 0x142150697: mov r9, qword ptr [rbp - 0x28]
    r9 = v8187;

    // 0x14215069b: mov ebx, r9d
    rbx = t395;

    // 0x14215069e: and bl, r11b
    rbx = t396;

    // 0x1421506a1: lea r11, [r8 + r14]
    r11 = t397;

    // 0x1421506af: sub rdx, r11
    rdx = t398;

    // 0x1421506b2: movzx ebx, bl
    rbx = t399;

    // 0x1421506b5: imul rdx, rbx
    rdx = t400;

    // 0x1421506bb: or rcx, rax
    rcx = t401;

    // 0x1421506be: sete dil
    rdi = t402;

    // 0x1421506cc: mov rax, r15
    rax = v9120;

    // 0x1421506cf: xor rax, r10
    rax = t403;

    // 0x1421506d2: imul rax, r10
    rax = t404;

    // 0x1421506d6: mov rcx, rax
    rcx = v9814;

    // 0x1421506d9: shr rcx, 0x3c
    rcx = t405;

    // 0x1421506dd: mov r15, rax
    r15 = v9814;

    // 0x1421506e0: shr r15, 0x20
    r15 = t406;

    // 0x1421506e4: shr r15, cl
    r15 = t407;

    // 0x1421506e7: and edi, r9d
    rdi = t408;

    // 0x1421506ea: xor r15, rax
    r15 = t409;

    // 0x1421506ed: imul r15, r10
    r15 = t410;

    // 0x1421506f1: xor r15, rsi
    r15 = t411;

    // 0x1421506f4: sub r15, r8
    r15 = t412;

    // 0x1421506f7: sub r15, r14
    r15 = t413;

    // 0x1421506fa: sub r15, rdx
    r15 = t414;

    // 0x142150707: add rax, r15
    rax = t415;

    // 0x14215070a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8110;

    // 0x14215070e: add r11, rsi
    r11 = t416;

    // 0x142150711: add r11, rdx
    r11 = t417;

    // 0x142150714: imul rax, rdi
    rax = t418;

    // 0x142150722: add r11, rcx
    r11 = t419;

    // 0x142150725: add r11, rax
    r11 = t420;

    // 0x142150728: or rdi, rbx
    rdi = t421;

    // 0x14215072b: mov rax, qword ptr [rbp - 0x50]
    rax = v8123;

    // 0x14215072f: mov rdx, qword ptr [rbp - 0x38]
    rdx = v8576;

    // 0x142150733: sub rdx, rax
    rdx = t422;

    // 0x142150736: imul rdx, rdi
    rdx = t423;

    // 0x14215073a: add rdx, rax
    rdx = t424;

    // 0x14215073d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v8005;

    // 0x14215075a: mov r10, qword ptr [rbp - 0x18]
    r10 = v8166;

    // 0x14215075e: xor rax, r10
    rax = t425;

    // 0x142150761: mov r9, qword ptr [rbp - 8]
    r9 = v9375;

    // 0x142150765: or r13, r9
    r13 = t426;

    // 0x142150768: imul rcx, r13
    rcx = t427;

    // 0x14215076c: mov rdx, qword ptr [rbp - 0x40]
    rdx = v8164;

    // 0x142150770: add rcx, rdx
    rcx = t428;

    // 0x142150773: mov r8, qword ptr [rbp - 0x68]
    r8 = v8136;

    // 0x142150777: sub rdx, r8
    rdx = t429;

    // 0x14215077a: add rdx, rax
    rdx = t430;

    // 0x142150787: add rax, rdx
    rax = t431;

    // 0x14215078a: imul rax, rdi
    rax = t432;

    // 0x14215078e: add rax, r8
    rax = t433;

    // 0x142150795: mov r14, qword ptr [rbp - 0x20]
    r14 = v8149;

    // 0x142150799: mov rax, r14
    rax = v10093;

    // 0x14215079c: mov r8, qword ptr [rbp - 0x58]
    r8 = v8297;

    // 0x1421507a0: sub rax, r8
    rax = t434;

    // 0x1421507a3: mov rdx, rdi
    rdx = v9943;

    // 0x1421507a6: or rdx, r13
    rdx = t435;

    // 0x1421507a9: imul rdx, rax
    rdx = t436;

    // 0x1421507ad: add rdx, r8
    rdx = t437;

    // 0x1421507c1: xor rax, r10
    rax = t438;

    // 0x1421507c4: mov r8, qword ptr [rbp - 0x78]
    r8 = v8189;

    // 0x1421507c8: sub rax, r8
    rax = t439;

    // 0x1421507d5: add rdx, rax
    rdx = t440;

    // 0x1421507d8: imul rdx, rdi
    rdx = t441;

    // 0x1421507dc: add rdx, r8
    rdx = t442;

    // 0x1421507f0: xor rax, r10
    rax = t443;

    // 0x1421507f3: mov r8, qword ptr [rbp - 0x60]
    r8 = v8254;

    // 0x1421507f7: sub rax, r8
    rax = v10193;

    // 0x142150804: add rdx, rax
    rdx = t444;

    // 0x142150807: imul rdx, r13
    rdx = t445;

    // 0x14215080b: mov r10, qword ptr [rbp - 0x30]
    r10 = v8423;

    // 0x14215080f: sub r10, r8
    r10 = v10224;

    // 0x142150812: sub r10, rdx
    r10 = t446;

    // 0x142150815: imul r10, rdi
    r10 = t447;

    // 0x142150819: add r10, rdx
    r10 = t448;

    // 0x14215081c: add r10, r8
    r10 = v10246;

    // 0x142150826: mov rax, r14
    rax = v10093;

    // 0x142150829: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8284;

    // 0x14215082d: sub rax, rdx
    rax = t449;

    // 0x142150830: imul rax, rdi
    rax = t450;

    // 0x142150834: add rax, rdx
    rax = t451;

    // 0x142150859: add rax, r12
    rax = t452;

    // 0x14215085c: imul rax, r9
    rax = t453;

    // 0x14215086a: add rdx, rsi
    rdx = t454;

    // 0x14215086d: add rdx, rax
    rdx = t455;

    // 0x142150877: mov r12, rbx
    r12 = v9974;

    // 0x142150884: imul r13, rax
    r13 = t456;

    // 0x142150892: add rax, r13
    rax = t457;

    // 0x142150895: imul rax, rdi
    rax = t458;

    // 0x142150899: add rcx, rax
    rcx = t459;

    // 0x1421508a6: add rax, rcx
    rax = t460;

    // 0x1421508a9: add rax, r11
    rax = t461;

    // 0x1421508ac: add rsp, 0x80
    rsp = t462;

    // 0x1421508b3: pop rbp
    rbp = v7183;
    rsp = t463;

    // 0x140411c0d: mov rsp, r12
    rsp = v10364;

    // 0x140411c10: call 0x14038d18e
    rsp = t464;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9966;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10074;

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
    rsi = v10120;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v10172;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10254;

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
    rdi = v6676;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10289;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t465;

    // 0x140411c15: lea rsp, [rsp + 0x1c0]
    rsp = t466;

    // 0x140411c1d: ret
    rsp = t467;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t468;
    *(uint8_t*)0x7fff001fee4e = t469;
    *(uint8_t*)0x7fff001fee4d = t470;
    *(uint8_t*)0x7fff001fee4c = t471;
    *(uint8_t*)0x7fff001fee4b = t472;
    *(uint8_t*)0x7fff001fee4a = t473;
    *(uint8_t*)0x7fff001fee49 = t474;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t475;
    *(uint8_t*)0x7fff001fee76 = t476;
    *(uint8_t*)0x7fff001fee75 = t477;
    *(uint8_t*)0x7fff001fee74 = t478;
    *(uint8_t*)0x7fff001fee73 = t479;
    *(uint8_t*)0x7fff001fee72 = t480;
    *(uint8_t*)0x7fff001fee71 = t481;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t482;
    *(uint8_t*)0x7fff001fee96 = t483;
    *(uint8_t*)0x7fff001fee95 = t484;
    *(uint8_t*)0x7fff001fee94 = t485;
    *(uint8_t*)0x7fff001fee93 = t486;
    *(uint8_t*)0x7fff001fee92 = t487;
    *(uint8_t*)0x7fff001fee91 = t488;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t489;
    *(uint8_t*)0x7fff001feece = t490;
    *(uint8_t*)0x7fff001feecd = t491;
    *(uint8_t*)0x7fff001feecc = t492;
    *(uint8_t*)0x7fff001feecb = t493;
    *(uint8_t*)0x7fff001feeca = t494;
    *(uint8_t*)0x7fff001feec9 = t495;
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
    *(uint8_t*)0x7fff001fee27 = t496;
    *(uint8_t*)0x7fff001fee26 = t497;
    *(uint8_t*)0x7fff001fee25 = t498;
    *(uint8_t*)0x7fff001fee24 = t499;
    *(uint8_t*)0x7fff001fee23 = t500;
    *(uint8_t*)0x7fff001fee22 = t501;
    *(uint8_t*)0x7fff001fee21 = t502;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t503;
    *(uint8_t*)0x7fff001fef2e = t504;
    *(uint8_t*)0x7fff001fef2d = t505;
    *(uint8_t*)0x7fff001fef2c = t506;
    *(uint8_t*)0x7fff001fef2b = t507;
    *(uint8_t*)0x7fff001fef2a = t508;
    *(uint8_t*)0x7fff001fef29 = t509;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t510;
    *(uint8_t*)0x7fff001fef3e = t511;
    *(uint8_t*)0x7fff001fef3d = t512;
    *(uint8_t*)0x7fff001fef3c = t513;
    *(uint8_t*)0x7fff001fef3b = t514;
    *(uint8_t*)0x7fff001fef3a = t515;
    *(uint8_t*)0x7fff001fef39 = t516;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t517;
    *(uint8_t*)0x7fff001fef46 = t518;
    *(uint8_t*)0x7fff001fef45 = t519;
    *(uint8_t*)0x7fff001fef44 = t520;
    *(uint8_t*)0x7fff001fef43 = t521;
    *(uint8_t*)0x7fff001fef42 = t522;
    *(uint8_t*)0x7fff001fef41 = t523;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t524;
    *(uint8_t*)0x7fff001fef66 = t525;
    *(uint8_t*)0x7fff001fef65 = t526;
    *(uint8_t*)0x7fff001fef64 = t527;
    *(uint8_t*)0x7fff001fef63 = t528;
    *(uint8_t*)0x7fff001fef62 = t529;
    *(uint8_t*)0x7fff001fef61 = t530;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t531;
    *(uint8_t*)0x7fff001fef96 = t532;
    *(uint8_t*)0x7fff001fef95 = t533;
    *(uint8_t*)0x7fff001fef94 = t534;
    *(uint8_t*)0x7fff001fef93 = t535;
    *(uint8_t*)0x7fff001fef92 = t536;
    *(uint8_t*)0x7fff001fef91 = t537;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t538;
    *(uint8_t*)0x7fff001fef9e = t539;
    *(uint8_t*)0x7fff001fef9d = t540;
    *(uint8_t*)0x7fff001fef9c = t541;
    *(uint8_t*)0x7fff001fef9b = t542;
    *(uint8_t*)0x7fff001fef9a = t543;
    *(uint8_t*)0x7fff001fef99 = t544;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t545;
    *(uint8_t*)0x7fff001fefb6 = t546;
    *(uint8_t*)0x7fff001fefb5 = t547;
    *(uint8_t*)0x7fff001fefb4 = t548;
    *(uint8_t*)0x7fff001fefb3 = t549;
    *(uint8_t*)0x7fff001fefb2 = t550;
    *(uint8_t*)0x7fff001fefb1 = t551;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x1403de4e6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140078345: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140078356: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x140c450f7: push rbp
    *(uint8_t*)0x7fff001fee37 = t524;
    *(uint8_t*)0x7fff001fee36 = t525;
    *(uint8_t*)0x7fff001fee35 = t526;
    *(uint8_t*)0x7fff001fee34 = t527;
    *(uint8_t*)0x7fff001fee33 = t528;
    *(uint8_t*)0x7fff001fee32 = t529;
    *(uint8_t*)0x7fff001fee31 = t530;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x140c45106: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x65;
    *(uint8_t*)0x7fff001fede6 = 0xc3;
    *(uint8_t*)0x7fff001fede5 = 0x55;
    *(uint8_t*)0x7fff001fede4 = 0xf0;
    *(uint8_t*)0x7fff001fede3 = 0x1e;
    *(uint8_t*)0x7fff001fede2 = 0x59;
    *(uint8_t*)0x7fff001fede1 = 0x1e;
    *(uint64_t*)0x7fff001fede0 = v2792;

    // 0x140c4510f: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t552;
    *(uint8_t*)0x7fff001fee0e = t553;
    *(uint8_t*)0x7fff001fee0d = t554;
    *(uint8_t*)0x7fff001fee0c = t555;
    *(uint8_t*)0x7fff001fee0b = t556;
    *(uint8_t*)0x7fff001fee0a = t557;
    *(uint8_t*)0x7fff001fee09 = t558;
    *(uint64_t*)0x7fff001fee08 = v2805;

    // 0x140c4511b: mov qword ptr [rbp - 0xf0], r9
    *(uint8_t*)0x7fff001fed47 = t559;
    *(uint8_t*)0x7fff001fed46 = t560;
    *(uint8_t*)0x7fff001fed45 = t561;
    *(uint8_t*)0x7fff001fed44 = t562;
    *(uint8_t*)0x7fff001fed43 = t563;
    *(uint8_t*)0x7fff001fed42 = t564;
    *(uint8_t*)0x7fff001fed41 = t565;
    *(uint64_t*)0x7fff001fed40 = v2818;

    // 0x140c45132: mov qword ptr [rbp - 0x48], rdi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x1;
    *(uint8_t*)0x7fff001fedeb = 0x40;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x3d;
    *(uint64_t*)0x7fff001fede8 = v2833;

    // 0x140c4513e: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v2846;

    // 0x140c4514d: mov qword ptr [rbp - 0xc8], r12
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xee;
    *(uint64_t*)0x7fff001fed68 = v2673;

    // 0x140c45161: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xf8c31e100c1f4636;

    // 0x140c45199: mov qword ptr [rbp - 0x38], r11
    *(uint8_t*)0x7fff001fedff = t566;
    *(uint8_t*)0x7fff001fedfe = t567;
    *(uint8_t*)0x7fff001fedfd = t568;
    *(uint8_t*)0x7fff001fedfc = t569;
    *(uint8_t*)0x7fff001fedfb = t570;
    *(uint8_t*)0x7fff001fedfa = t571;
    *(uint8_t*)0x7fff001fedf9 = t572;
    *(uint64_t*)0x7fff001fedf8 = v2932;

    // 0x140c451a8: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t573;
    *(uint8_t*)0x7fff001fedf6 = t574;
    *(uint8_t*)0x7fff001fedf5 = t575;
    *(uint8_t*)0x7fff001fedf4 = t576;
    *(uint8_t*)0x7fff001fedf3 = t577;
    *(uint8_t*)0x7fff001fedf2 = t578;
    *(uint8_t*)0x7fff001fedf1 = t579;
    *(uint64_t*)0x7fff001fedf0 = v2949;

    // 0x140c451ac: mov qword ptr [rsi + rax], r9
    *(uint8_t*)0x7fff001fed3f = t559;
    *(uint8_t*)0x7fff001fed3e = t560;
    *(uint8_t*)0x7fff001fed3d = t561;
    *(uint8_t*)0x7fff001fed3c = t562;
    *(uint8_t*)0x7fff001fed3b = t563;
    *(uint8_t*)0x7fff001fed3a = t564;
    *(uint8_t*)0x7fff001fed39 = t565;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x140c451d1: mov qword ptr [rsi + rax], r11
    *(uint8_t*)0x7fff001fed3f = t566;
    *(uint8_t*)0x7fff001fed3e = t567;
    *(uint8_t*)0x7fff001fed3d = t568;
    *(uint8_t*)0x7fff001fed3c = t569;
    *(uint8_t*)0x7fff001fed3b = t570;
    *(uint8_t*)0x7fff001fed3a = t571;
    *(uint8_t*)0x7fff001fed39 = t572;
    *(uint64_t*)0x7fff001fed38 = v2932;

    // 0x140c45212: mov qword ptr [rbp - 0xe8], r9
    *(uint8_t*)0x7fff001fed4f = 0xb;
    *(uint8_t*)0x7fff001fed4e = 0xcf;
    *(uint8_t*)0x7fff001fed4d = 0x3b;
    *(uint8_t*)0x7fff001fed4c = 0x72;
    *(uint8_t*)0x7fff001fed4b = 0xfc;
    *(uint8_t*)0x7fff001fed4a = 0xbe;
    *(uint8_t*)0x7fff001fed49 = 0x73;
    *(uint64_t*)0x7fff001fed48 = v3042;

    // 0x140c45220: mov qword ptr [rcx + rax], rsi
    *(uint64_t*)0x7fff001fed38 = v3055;

    // 0x140c4524b: mov qword ptr [rdi + rax], r9
    *(uint8_t*)0x7fff001fed3f = 0xb;
    *(uint8_t*)0x7fff001fed3e = 0xcf;
    *(uint8_t*)0x7fff001fed3d = 0x3b;
    *(uint8_t*)0x7fff001fed3c = 0x72;
    *(uint8_t*)0x7fff001fed3b = 0xfc;
    *(uint8_t*)0x7fff001fed3a = 0xbe;
    *(uint8_t*)0x7fff001fed39 = 0x73;
    *(uint64_t*)0x7fff001fed38 = v3042;

    // 0x140c4527d: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x330b583a12687c9b;

    // 0x140c45290: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x330b583a12687c9c;

    // 0x140c45297: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3215;

    // 0x140c45354: mov qword ptr [rbp - 0x20], r15
    *(uint64_t*)0x7fff001fee10 = v3346;

    // 0x140c453ae: cmp r11, rcx
    *(bytes<0>*)<sym> = 0xc516fad134d3a7d6;

    // 0x140c453bb: mov qword ptr [rbp - 8], rcx
    *(uint64_t*)0x7fff001fee28 = v3547;

    // 0x140c453cc: mov qword ptr [rbp - 0xc0], r13
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3261;

    // 0x140c45421: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed57 = 0xaf;
    *(uint8_t*)0x7fff001fed56 = 0x5e;
    *(uint8_t*)0x7fff001fed55 = 0x16;
    *(uint8_t*)0x7fff001fed54 = 0x61;
    *(uint8_t*)0x7fff001fed53 = 0xfb;
    *(uint8_t*)0x7fff001fed52 = 0x3e;
    *(uint8_t*)0x7fff001fed51 = 0x54;
    *(uint64_t*)0x7fff001fed50 = v3678;

    // 0x140c45469: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v3762;

    // 0x140c45480: cmp ebx, r14d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x140c45496: cmp edi, 8
    *(bytes<0>*)<sym> = 0x3018ec9e;

    // 0x140c454b0: mov qword ptr [rbp - 0xd0], r13
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v3879;

    // 0x140c454be: cmp r11d, r15d
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140c454c5: test r14d, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140c454d6: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = 0x19478af7;

    // 0x140c455b9: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v2891;

    // 0x140c455ca: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xf0;
    *(uint64_t*)0x7fff001fed88 = v3726;

    // 0x140c455d4: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0xc7;
    *(uint8_t*)0x7fff001fed7e = 0x8e;
    *(uint8_t*)0x7fff001fed7d = 0x1c;
    *(uint8_t*)0x7fff001fed7c = 0x74;
    *(uint8_t*)0x7fff001fed7b = 0x94;
    *(uint8_t*)0x7fff001fed7a = 0xa9;
    *(uint8_t*)0x7fff001fed79 = 0x80;
    *(uint64_t*)0x7fff001fed78 = v4244;

    // 0x140c45605: mov qword ptr [rbp - 0xb0], rdx
    *(uint8_t*)0x7fff001fed87 = 0xb5;
    *(uint8_t*)0x7fff001fed86 = 0x6a;
    *(uint8_t*)0x7fff001fed85 = 0x61;
    *(uint8_t*)0x7fff001fed84 = 0x73;
    *(uint8_t*)0x7fff001fed83 = 0x2a;
    *(uint8_t*)0x7fff001fed82 = 0x48;
    *(uint8_t*)0x7fff001fed81 = 0x48;
    *(uint64_t*)0x7fff001fed80 = v4304;

    // 0x140c45735: cmp r11, rax
    *(bytes<0>*)<sym> = 0xa0fa81069b1b6cdd;

    // 0x140c45755: cmp r13, rax
    *(bytes<0>*)<sym> = 0xb7340215a010e9d2;

    // 0x140c45784: mov qword ptr [r14 + r15], rdi
    *(uint8_t*)0x7fff001ff067 = 0x0;
    *(uint8_t*)0x7fff001ff066 = 0x0;
    *(uint8_t*)0x7fff001ff065 = 0x0;
    *(uint8_t*)0x7fff001ff064 = 0x0;
    *(uint8_t*)0x7fff001ff063 = 0x0;
    *(uint8_t*)0x7fff001ff062 = 0x0;
    *(uint8_t*)0x7fff001ff061 = 0x0;
    *(uint64_t*)0x7fff001ff060 = v4144;

    // 0x140c4580c: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4902;

    // 0x140c45813: mov qword ptr [rbp - 0x10], r11
    *(uint64_t*)0x7fff001fee20 = v4681;

    // 0x140c45820: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v4933;

    // 0x140c4587b: cmp r8, rcx
    *(bytes<0>*)<sym> = t580;

    // 0x140c45884: movzx edx, bl
    *(bytes<0>*)<sym> = t581;
    *(bytes<0>*)<sym> = t582;

    // 0x140c458ac: and r8d, edx
    *(bytes<0>*)<sym> = t583;

    // 0x140c458b2: mov qword ptr [rbp - 0x88], r8
    *(uint8_t*)0x7fff001fedaf = t584;
    *(uint8_t*)0x7fff001fedae = t585;
    *(uint8_t*)0x7fff001fedad = t586;
    *(uint8_t*)0x7fff001fedac = t587;
    *(uint8_t*)0x7fff001fedab = t588;
    *(uint8_t*)0x7fff001fedaa = t589;
    *(uint8_t*)0x7fff001feda9 = t590;
    *(uint64_t*)0x7fff001feda8 = v5108;

    // 0x140c458c6: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t591;
    *(uint8_t*)0x7fff001fedb6 = t592;
    *(uint8_t*)0x7fff001fedb5 = t593;
    *(uint8_t*)0x7fff001fedb4 = t594;
    *(uint8_t*)0x7fff001fedb3 = t595;
    *(uint8_t*)0x7fff001fedb2 = t596;
    *(uint8_t*)0x7fff001fedb1 = t597;
    *(uint64_t*)0x7fff001fedb0 = v5139;

    // 0x140c459a9: mov qword ptr [rbp - 0x78], rdi
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5407;

    // 0x140c459f8: cmp r10, rcx
    *(bytes<0>*)<sym> = t598;

    // 0x140c45a27: movzx ecx, dl
    *(bytes<0>*)<sym> = t599;
    *(bytes<0>*)<sym> = t600;

    // 0x140c45a2a: and r8d, ecx
    *(bytes<0>*)<sym> = t601;

    // 0x140c45a2d: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t602;
    *(uint8_t*)0x7fff001fedc6 = t603;
    *(uint8_t*)0x7fff001fedc5 = t604;
    *(uint8_t*)0x7fff001fedc4 = t605;
    *(uint8_t*)0x7fff001fedc3 = t606;
    *(uint8_t*)0x7fff001fedc2 = t607;
    *(uint8_t*)0x7fff001fedc1 = t608;
    *(uint64_t*)0x7fff001fedc0 = v5566;

    // 0x140c45a3b: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t609;
    *(uint8_t*)0x7fff001fee1e = t610;
    *(uint8_t*)0x7fff001fee1d = t611;
    *(uint8_t*)0x7fff001fee1c = t612;
    *(uint8_t*)0x7fff001fee1b = t613;
    *(uint8_t*)0x7fff001fee1a = t614;
    *(uint8_t*)0x7fff001fee19 = t615;
    *(uint64_t*)0x7fff001fee18 = v5595;

    // 0x140c45a5b: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t616;
    *(uint8_t*)0x7fff001fedd6 = t617;
    *(uint8_t*)0x7fff001fedd5 = t618;
    *(uint8_t*)0x7fff001fedd4 = t619;
    *(uint8_t*)0x7fff001fedd3 = t620;
    *(uint8_t*)0x7fff001fedd2 = t621;
    *(uint8_t*)0x7fff001fedd1 = t622;
    *(uint64_t*)0x7fff001fedd0 = v5637;

    // 0x140c45b7f: or r13d, dword ptr [rbp - 8]
    *(bytes<0>*)<sym> = t623;

    // 0x140c45bde: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x65;
    *(uint8_t*)0x7fff001fee16 = 0xc3;
    *(uint8_t*)0x7fff001fee15 = 0x55;
    *(uint8_t*)0x7fff001fee14 = 0xf0;
    *(uint8_t*)0x7fff001fee13 = 0x1e;
    *(uint8_t*)0x7fff001fee12 = 0x59;
    *(uint8_t*)0x7fff001fee11 = 0x1e;
    *(uint64_t*)0x7fff001fee10 = v6089;

    // 0x140c45c03: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t624;
    *(uint8_t*)0x7fff001fee2e = t625;
    *(uint8_t*)0x7fff001fee2d = t626;
    *(uint8_t*)0x7fff001fee2c = t627;
    *(uint8_t*)0x7fff001fee2b = t628;
    *(uint8_t*)0x7fff001fee2a = t629;
    *(uint8_t*)0x7fff001fee29 = t630;
    *(uint64_t*)0x7fff001fee28 = v6154;

    // 0x140c45c14: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = 0xd0;
    *(uint8_t*)0x7fff001fedde = 0x69;
    *(uint8_t*)0x7fff001feddd = 0x85;
    *(uint8_t*)0x7fff001feddc = 0xd1;
    *(uint8_t*)0x7fff001feddb = 0x29;
    *(uint8_t*)0x7fff001fedda = 0x94;
    *(uint8_t*)0x7fff001fedd9 = 0xfd;
    *(uint64_t*)0x7fff001fedd8 = v5933;

    // 0x140c45c6d: mov qword ptr [rbp - 0x68], r10
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v5952;

    // 0x140c45cdc: cmp ecx, r8d
    *(bytes<0>*)<sym> = 0xffe01000;

    // 0x140c45d04: cmp r14d, edx
    *(bytes<0>*)<sym> = 0xffff0002;

    // 0x140c45d3c: mov qword ptr [r12], rdx
    *(uint8_t*)0x7fff001fee47 = t631;
    *(uint8_t*)0x7fff001fee46 = t632;
    *(uint8_t*)0x7fff001fee45 = t633;
    *(uint8_t*)0x7fff001fee44 = t634;
    *(uint8_t*)0x7fff001fee43 = t635;
    *(uint8_t*)0x7fff001fee42 = t636;
    *(uint8_t*)0x7fff001fee41 = t637;
    *(uint64_t*)0x7fff001fee40 = v6496;

    // 0x140c45d40: mov qword ptr [r12 + 8], rdi
    *(uint8_t*)0x7fff001fee4f = t638;
    *(uint8_t*)0x7fff001fee4e = t639;
    *(uint8_t*)0x7fff001fee4d = t640;
    *(uint8_t*)0x7fff001fee4c = t641;
    *(uint8_t*)0x7fff001fee4b = t642;
    *(uint8_t*)0x7fff001fee4a = t643;
    *(uint8_t*)0x7fff001fee49 = t644;
    *(uint64_t*)0x7fff001fee48 = v6266;

    // 0x140c45d45: mov qword ptr [r12 + 0x88], r9
    *(uint8_t*)0x7fff001feecf = t645;
    *(uint8_t*)0x7fff001feece = t646;
    *(uint8_t*)0x7fff001feecd = t647;
    *(uint8_t*)0x7fff001feecc = t648;
    *(uint8_t*)0x7fff001feecb = t649;
    *(uint8_t*)0x7fff001feeca = t650;
    *(uint8_t*)0x7fff001feec9 = t651;
    *(uint64_t*)0x7fff001feec8 = v6310;

    // 0x140c45d51: test esi, 0x7fffffff
    *(bytes<0>*)<sym> = 0xfffe;

    // 0x140c45d86: mov qword ptr [r12 + 0xf0], r8
    *(uint64_t*)0x7fff001fef30 = v6602;

    // 0x140c45db8: mov qword ptr [r12 + 0x158], rdi
    *(uint8_t*)0x7fff001fef9f = t652;
    *(uint8_t*)0x7fff001fef9e = t653;
    *(uint8_t*)0x7fff001fef9d = t654;
    *(uint8_t*)0x7fff001fef9c = t655;
    *(uint8_t*)0x7fff001fef9b = t656;
    *(uint8_t*)0x7fff001fef9a = t657;
    *(uint8_t*)0x7fff001fef99 = t658;
    *(uint64_t*)0x7fff001fef98 = v6676;

    // 0x140c45dec: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t659;
    *(uint8_t*)0x7fff001fefb6 = t660;
    *(uint8_t*)0x7fff001fefb5 = t661;
    *(uint8_t*)0x7fff001fefb4 = t662;
    *(uint8_t*)0x7fff001fefb3 = t663;
    *(uint8_t*)0x7fff001fefb2 = t664;
    *(uint8_t*)0x7fff001fefb1 = t665;
    *(uint64_t*)0x7fff001fefb0 = v6730;

    // 0x140c45e7b: mov qword ptr [r12 + 0x198], r9
    *(uint8_t*)0x7fff001fefdf = t666;
    *(uint8_t*)0x7fff001fefde = t667;
    *(uint8_t*)0x7fff001fefdd = t668;
    *(uint8_t*)0x7fff001fefdc = t669;
    *(uint8_t*)0x7fff001fefdb = t670;
    *(uint8_t*)0x7fff001fefda = t671;
    *(uint8_t*)0x7fff001fefd9 = t672;
    *(uint64_t*)0x7fff001fefd8 = v6871;

    // 0x140c45ecf: mov qword ptr [r12 + 0x1a0], rdi
    *(uint8_t*)0x7fff001fefe7 = t673;
    *(uint8_t*)0x7fff001fefe6 = t674;
    *(uint8_t*)0x7fff001fefe5 = t675;
    *(uint8_t*)0x7fff001fefe4 = t676;
    *(uint8_t*)0x7fff001fefe3 = t677;
    *(uint8_t*)0x7fff001fefe2 = t678;
    *(uint8_t*)0x7fff001fefe1 = t679;
    *(uint64_t*)0x7fff001fefe0 = v6975;

    // 0x140c45eff: mov qword ptr [r12 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t680;
    *(uint8_t*)0x7fff001fefee = t681;
    *(uint8_t*)0x7fff001fefed = t682;
    *(uint8_t*)0x7fff001fefec = t683;
    *(uint8_t*)0x7fff001fefeb = t684;
    *(uint8_t*)0x7fff001fefea = t685;
    *(uint8_t*)0x7fff001fefe9 = t686;
    *(uint64_t*)0x7fff001fefe8 = v7028;

    // 0x14038d661: test rax, rax
    *(bytes<0>*)<sym> = v7187;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t687;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff057 = v6880;
    *(uint8_t*)0x7fff001ff056 = v6881;
    *(uint8_t*)0x7fff001ff055 = v6882;
    *(uint8_t*)0x7fff001ff054 = v6883;
    *(uint8_t*)0x7fff001ff053 = v6884;
    *(uint8_t*)0x7fff001ff052 = v6885;
    *(uint8_t*)0x7fff001ff051 = v6886;
    *(uint8_t*)0x7fff001ff04f = v2655;
    *(uint8_t*)0x7fff001ff04e = v2656;
    *(uint8_t*)0x7fff001ff04d = v2657;
    *(uint8_t*)0x7fff001ff04c = v2658;
    *(uint8_t*)0x7fff001ff04b = v2659;
    *(uint8_t*)0x7fff001ff04a = v2660;
    *(uint8_t*)0x7fff001ff049 = v2661;
    *(uint128_t*)0x7fff001ff048 = v7213;
    *(uint8_t*)0x7fff001ff047 = 0x0;
    *(uint8_t*)0x7fff001ff046 = 0x0;
    *(uint8_t*)0x7fff001ff045 = 0x0;
    *(uint8_t*)0x7fff001ff044 = 0x0;
    *(uint8_t*)0x7fff001ff043 = 0x0;
    *(uint8_t*)0x7fff001ff042 = 0x0;
    *(uint8_t*)0x7fff001ff041 = 0x0;
    *(uint8_t*)0x7fff001ff040 = 0x0;
    *(uint8_t*)0x7fff001ff03f = 0x0;
    *(uint8_t*)0x7fff001ff03e = 0x0;
    *(uint8_t*)0x7fff001ff03d = 0x0;
    *(uint8_t*)0x7fff001ff03c = 0x0;
    *(uint8_t*)0x7fff001ff03b = 0x0;
    *(uint8_t*)0x7fff001ff03a = 0x0;
    *(uint8_t*)0x7fff001ff039 = 0x0;
    *(uint128_t*)0x7fff001ff038 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t688;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff037 = v2644;
    *(uint8_t*)0x7fff001ff036 = v2645;
    *(uint8_t*)0x7fff001ff035 = v2646;
    *(uint8_t*)0x7fff001ff034 = v2647;
    *(uint8_t*)0x7fff001ff033 = v2648;
    *(uint8_t*)0x7fff001ff032 = v2649;
    *(uint8_t*)0x7fff001ff031 = v2650;
    *(uint8_t*)0x7fff001ff030 = v2651;
    *(uint8_t*)0x7fff001ff02f = v6739;
    *(uint8_t*)0x7fff001ff02e = v6740;
    *(uint8_t*)0x7fff001ff02d = v6741;
    *(uint8_t*)0x7fff001ff02c = v6742;
    *(uint8_t*)0x7fff001ff02b = v6743;
    *(uint8_t*)0x7fff001ff02a = v6744;
    *(uint8_t*)0x7fff001ff029 = v6745;
    *(uint128_t*)0x7fff001ff028 = v7274;
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint8_t*)0x7fff001ff020 = 0x0;
    *(uint8_t*)0x7fff001ff01f = 0x0;
    *(uint8_t*)0x7fff001ff01e = 0x0;
    *(uint8_t*)0x7fff001ff01d = 0x0;
    *(uint8_t*)0x7fff001ff01c = 0x0;
    *(uint8_t*)0x7fff001ff01b = 0x0;
    *(uint8_t*)0x7fff001ff01a = 0x0;
    *(uint8_t*)0x7fff001ff019 = 0x0;
    *(uint128_t*)0x7fff001ff018 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t689;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff017 = v6685;
    *(uint8_t*)0x7fff001ff016 = v6686;
    *(uint8_t*)0x7fff001ff015 = v6687;
    *(uint8_t*)0x7fff001ff014 = v6688;
    *(uint8_t*)0x7fff001ff013 = v6689;
    *(uint8_t*)0x7fff001ff012 = v6690;
    *(uint8_t*)0x7fff001ff011 = v6691;
    *(uint8_t*)0x7fff001ff010 = v6692;
    *(uint8_t*)0x7fff001ff00f = v2584;
    *(uint8_t*)0x7fff001ff00e = v2585;
    *(uint8_t*)0x7fff001ff00d = v2586;
    *(uint8_t*)0x7fff001ff00c = v2587;
    *(uint8_t*)0x7fff001ff00b = v2588;
    *(uint8_t*)0x7fff001ff00a = v2589;
    *(uint8_t*)0x7fff001ff009 = v2590;
    *(uint128_t*)0x7fff001ff008 = v7335;
    *(uint8_t*)0x7fff001ff007 = 0x0;
    *(uint8_t*)0x7fff001ff006 = 0x0;
    *(uint8_t*)0x7fff001ff005 = 0x0;
    *(uint8_t*)0x7fff001ff004 = 0x0;
    *(uint8_t*)0x7fff001ff003 = 0x0;
    *(uint8_t*)0x7fff001ff002 = 0x0;
    *(uint8_t*)0x7fff001ff001 = 0x0;
    *(uint8_t*)0x7fff001ff000 = 0x0;
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x0;
    *(uint8_t*)0x7fff001feffb = 0x0;
    *(uint8_t*)0x7fff001feffa = 0x0;
    *(uint8_t*)0x7fff001feff9 = 0x0;
    *(uint128_t*)0x7fff001feff8 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t690;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefe7 = v2535;
    *(uint8_t*)0x7fff001fefe6 = v2536;
    *(uint8_t*)0x7fff001fefe5 = v2537;
    *(uint8_t*)0x7fff001fefe4 = v2538;
    *(uint8_t*)0x7fff001fefe3 = v2539;
    *(uint8_t*)0x7fff001fefe2 = v2540;
    *(uint8_t*)0x7fff001fefe1 = v2541;
    *(uint8_t*)0x7fff001fefdf = v2524;
    *(uint8_t*)0x7fff001fefde = v2525;
    *(uint8_t*)0x7fff001fefdd = v2526;
    *(uint8_t*)0x7fff001fefdc = v2527;
    *(uint8_t*)0x7fff001fefdb = v2528;
    *(uint8_t*)0x7fff001fefda = v2529;
    *(uint8_t*)0x7fff001fefd9 = v2530;
    *(uint128_t*)0x7fff001fefd8 = v7426;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t691;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefc7 = v2494;
    *(uint8_t*)0x7fff001fefc6 = v2495;
    *(uint8_t*)0x7fff001fefc5 = v2496;
    *(uint8_t*)0x7fff001fefc4 = v2497;
    *(uint8_t*)0x7fff001fefc3 = v2498;
    *(uint8_t*)0x7fff001fefc2 = v2499;
    *(uint8_t*)0x7fff001fefc1 = v2500;
    *(uint8_t*)0x7fff001fefc0 = v2501;
    *(uint8_t*)0x7fff001fefbf = v2483;
    *(uint8_t*)0x7fff001fefbe = v2484;
    *(uint8_t*)0x7fff001fefbd = v2485;
    *(uint8_t*)0x7fff001fefbc = v2486;
    *(uint8_t*)0x7fff001fefbb = v2487;
    *(uint8_t*)0x7fff001fefba = v2488;
    *(uint8_t*)0x7fff001fefb9 = v2489;
    *(uint128_t*)0x7fff001fefb8 = v7487;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t692;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2472;
    *(uint8_t*)0x7fff001fefb6 = v2473;
    *(uint8_t*)0x7fff001fefb5 = v2474;
    *(uint8_t*)0x7fff001fefb4 = v2475;
    *(uint8_t*)0x7fff001fefb3 = v2476;
    *(uint8_t*)0x7fff001fefb2 = v2477;
    *(uint8_t*)0x7fff001fefb1 = v2478;
    *(uint8_t*)0x7fff001fefaf = v6611;
    *(uint8_t*)0x7fff001fefae = v6612;
    *(uint8_t*)0x7fff001fefad = v6613;
    *(uint8_t*)0x7fff001fefac = v6614;
    *(uint8_t*)0x7fff001fefab = v6615;
    *(uint8_t*)0x7fff001fefaa = v6616;
    *(uint8_t*)0x7fff001fefa9 = v6617;
    *(uint128_t*)0x7fff001fefa8 = v7518;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t693;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2450;
    *(uint8_t*)0x7fff001fefa6 = v2451;
    *(uint8_t*)0x7fff001fefa5 = v2452;
    *(uint8_t*)0x7fff001fefa4 = v2453;
    *(uint8_t*)0x7fff001fefa3 = v2454;
    *(uint8_t*)0x7fff001fefa2 = v2455;
    *(uint8_t*)0x7fff001fefa1 = v2456;
    *(uint8_t*)0x7fff001fef9f = v2431;
    *(uint8_t*)0x7fff001fef9e = v2432;
    *(uint8_t*)0x7fff001fef9d = v2433;
    *(uint8_t*)0x7fff001fef9c = v2434;
    *(uint8_t*)0x7fff001fef9b = v2435;
    *(uint8_t*)0x7fff001fef9a = v2436;
    *(uint8_t*)0x7fff001fef99 = v2437;
    *(uint128_t*)0x7fff001fef98 = v7549;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint128_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x1;
    *(uint8_t*)0x7fff001fef7b = 0x40;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x3d;
    *(uint128_t*)0x7fff001fef78 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x7f;
    *(uint8_t*)0x7fff001fef64 = 0xff;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x1f;
    *(uint8_t*)0x7fff001fef61 = 0xf0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x7fff001ff0000000000000000000;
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
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint128_t*)0x7fff001fef48 = 0x2;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t694;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef47 = v6521;
    *(uint8_t*)0x7fff001fef46 = v6522;
    *(uint8_t*)0x7fff001fef45 = v6523;
    *(uint8_t*)0x7fff001fef44 = v6524;
    *(uint8_t*)0x7fff001fef43 = v6525;
    *(uint8_t*)0x7fff001fef42 = v6526;
    *(uint8_t*)0x7fff001fef41 = v6527;
    *(uint8_t*)0x7fff001fef3f = v2214;
    *(uint8_t*)0x7fff001fef3e = v2215;
    *(uint8_t*)0x7fff001fef3d = v2216;
    *(uint8_t*)0x7fff001fef3c = v2217;
    *(uint8_t*)0x7fff001fef3b = v2218;
    *(uint8_t*)0x7fff001fef3a = v2219;
    *(uint8_t*)0x7fff001fef39 = v2220;
    *(uint128_t*)0x7fff001fef38 = v7730;
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint128_t*)0x7fff001fef28 = 0x0;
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

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t695;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef17 = v2184;
    *(uint8_t*)0x7fff001fef16 = v2185;
    *(uint8_t*)0x7fff001fef15 = v2186;
    *(uint8_t*)0x7fff001fef14 = v2187;
    *(uint8_t*)0x7fff001fef13 = v2188;
    *(uint8_t*)0x7fff001fef12 = v2189;
    *(uint8_t*)0x7fff001fef11 = v2190;
    *(uint8_t*)0x7fff001fef10 = v2191;
    *(uint8_t*)0x7fff001fef0f = v2165;
    *(uint8_t*)0x7fff001fef0e = v2166;
    *(uint8_t*)0x7fff001fef0d = v2167;
    *(uint8_t*)0x7fff001fef0c = v2168;
    *(uint8_t*)0x7fff001fef0b = v2169;
    *(uint8_t*)0x7fff001fef0a = v2170;
    *(uint8_t*)0x7fff001fef09 = v2171;
    *(uint128_t*)0x7fff001fef08 = v7821;
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x60;
    *(uint8_t*)0x7fff001fef04 = 0x0;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x4;
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint128_t*)0x7fff001feef8 = 0x6000000004000000000000000000;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t696;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feef7 = v2143;
    *(uint8_t*)0x7fff001feef6 = v2144;
    *(uint8_t*)0x7fff001feef5 = v2145;
    *(uint8_t*)0x7fff001feef4 = v2146;
    *(uint8_t*)0x7fff001feef3 = v2147;
    *(uint8_t*)0x7fff001feef2 = v2148;
    *(uint8_t*)0x7fff001feef1 = v2149;
    *(uint8_t*)0x7fff001feeef = v2124;
    *(uint8_t*)0x7fff001feeee = v2125;
    *(uint8_t*)0x7fff001feeed = v2126;
    *(uint8_t*)0x7fff001feeec = v2127;
    *(uint8_t*)0x7fff001feeeb = v2128;
    *(uint8_t*)0x7fff001feeea = v2129;
    *(uint8_t*)0x7fff001feee9 = v2130;
    *(uint128_t*)0x7fff001feee8 = v7882;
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
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;

    // 0x14038d66a: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t697;

    // 0x14038d66f: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feec7 = v6510;
    *(uint8_t*)0x7fff001feec6 = v6511;
    *(uint8_t*)0x7fff001feec5 = v6512;
    *(uint8_t*)0x7fff001feec4 = v6513;
    *(uint8_t*)0x7fff001feec3 = v6514;
    *(uint8_t*)0x7fff001feec2 = v6515;
    *(uint8_t*)0x7fff001feec1 = v6516;
    *(uint8_t*)0x7fff001feebf = v6499;
    *(uint8_t*)0x7fff001feebe = v6500;
    *(uint8_t*)0x7fff001feebd = v6501;
    *(uint8_t*)0x7fff001feebc = v6502;
    *(uint8_t*)0x7fff001feebb = v6503;
    *(uint8_t*)0x7fff001feeba = v6504;
    *(uint8_t*)0x7fff001feeb9 = v6505;
    *(uint128_t*)0x7fff001feeb8 = v7973;

    // 0x1426f8090: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feebf = t698;
    *(uint8_t*)0x7fff001feebe = t699;
    *(uint8_t*)0x7fff001feebd = t700;
    *(uint8_t*)0x7fff001feebc = t701;
    *(uint8_t*)0x7fff001feebb = t702;
    *(uint8_t*)0x7fff001feeba = t703;
    *(uint8_t*)0x7fff001feeb9 = t704;
    *(uint64_t*)0x7fff001feeb8 = v8028;

    // 0x1426f80a1: mov qword ptr [r12 + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t705;
    *(uint8_t*)0x7fff001ff05e = t706;
    *(uint8_t*)0x7fff001ff05d = t707;
    *(uint8_t*)0x7fff001ff05c = t708;
    *(uint8_t*)0x7fff001ff05b = t709;
    *(uint8_t*)0x7fff001ff05a = t710;
    *(uint8_t*)0x7fff001ff059 = t711;
    *(uint64_t*)0x7fff001ff058 = v8049;

    // 0x1421500e0: push rbp
    *(uint8_t*)0x7fff001feea7 = t712;
    *(uint8_t*)0x7fff001feea6 = t713;
    *(uint8_t*)0x7fff001feea5 = t714;
    *(uint8_t*)0x7fff001feea4 = t715;
    *(uint8_t*)0x7fff001feea3 = t716;
    *(uint8_t*)0x7fff001feea2 = t717;
    *(uint8_t*)0x7fff001feea1 = t718;
    *(uint64_t*)0x7fff001feea0 = v7183;

    // 0x1421500ef: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fee5f = t719;
    *(uint8_t*)0x7fff001fee5e = t720;
    *(uint8_t*)0x7fff001fee5d = t721;
    *(uint8_t*)0x7fff001fee5c = t722;
    *(uint8_t*)0x7fff001fee5b = t723;
    *(uint8_t*)0x7fff001fee5a = t724;
    *(uint8_t*)0x7fff001fee59 = t725;
    *(uint64_t*)0x7fff001fee58 = v8110;

    // 0x1421500f8: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee57 = t726;
    *(uint8_t*)0x7fff001fee56 = t727;
    *(uint8_t*)0x7fff001fee55 = t728;
    *(uint8_t*)0x7fff001fee54 = t729;
    *(uint8_t*)0x7fff001fee53 = t730;
    *(uint8_t*)0x7fff001fee52 = t731;
    *(uint8_t*)0x7fff001fee51 = t732;
    *(uint64_t*)0x7fff001fee50 = v8123;

    // 0x142150101: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fee3f = t733;
    *(uint8_t*)0x7fff001fee3e = t734;
    *(uint8_t*)0x7fff001fee3d = t735;
    *(uint8_t*)0x7fff001fee3c = t736;
    *(uint8_t*)0x7fff001fee3b = t737;
    *(uint8_t*)0x7fff001fee3a = t738;
    *(uint8_t*)0x7fff001fee39 = t739;
    *(uint64_t*)0x7fff001fee38 = v8136;

    // 0x14215010d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee87 = t740;
    *(uint8_t*)0x7fff001fee86 = t741;
    *(uint8_t*)0x7fff001fee85 = t742;
    *(uint8_t*)0x7fff001fee84 = t743;
    *(uint8_t*)0x7fff001fee83 = t744;
    *(uint8_t*)0x7fff001fee82 = t745;
    *(uint8_t*)0x7fff001fee81 = t746;
    *(uint64_t*)0x7fff001fee80 = v8149;

    // 0x142150135: cmp rdi, rax
    *(bytes<0>*)<sym> = t747;

    // 0x142150146: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fee2f = t748;
    *(uint8_t*)0x7fff001fee2e = t749;
    *(uint8_t*)0x7fff001fee2d = t750;
    *(uint8_t*)0x7fff001fee2c = t751;
    *(uint8_t*)0x7fff001fee2b = t752;
    *(uint8_t*)0x7fff001fee2a = t753;
    *(uint8_t*)0x7fff001fee29 = t754;
    *(uint64_t*)0x7fff001fee28 = v8189;

    // 0x142150161: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x1;
    *(uint8_t*)0x7fff001fee63 = 0x40;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x3d;
    *(uint64_t*)0x7fff001fee60 = v8164;

    // 0x142150180: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fee47 = 0x0;
    *(uint8_t*)0x7fff001fee46 = 0x0;
    *(uint8_t*)0x7fff001fee45 = 0x0;
    *(uint8_t*)0x7fff001fee44 = 0x0;
    *(uint8_t*)0x7fff001fee43 = 0x0;
    *(uint8_t*)0x7fff001fee42 = 0x0;
    *(uint8_t*)0x7fff001fee41 = 0x0;
    *(uint64_t*)0x7fff001fee40 = v8254;

    // 0x142150188: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint64_t*)0x7fff001fee78 = v8187;

    // 0x14215019c: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fee37 = t755;
    *(uint8_t*)0x7fff001fee36 = t756;
    *(uint8_t*)0x7fff001fee35 = t757;
    *(uint8_t*)0x7fff001fee34 = t758;
    *(uint8_t*)0x7fff001fee33 = t759;
    *(uint8_t*)0x7fff001fee32 = t760;
    *(uint8_t*)0x7fff001fee31 = t761;
    *(uint64_t*)0x7fff001fee30 = v8284;

    // 0x1421501a8: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fee4f = t762;
    *(uint8_t*)0x7fff001fee4e = t763;
    *(uint8_t*)0x7fff001fee4d = t764;
    *(uint8_t*)0x7fff001fee4c = t765;
    *(uint8_t*)0x7fff001fee4b = t766;
    *(uint8_t*)0x7fff001fee4a = t767;
    *(uint8_t*)0x7fff001fee49 = t768;
    *(uint64_t*)0x7fff001fee48 = v8297;

    // 0x1421501ee: mov qword ptr [rdx + r8], rsi
    *(uint8_t*)0x7fff001fee27 = t769;
    *(uint8_t*)0x7fff001fee26 = t770;
    *(uint8_t*)0x7fff001fee25 = t771;
    *(uint8_t*)0x7fff001fee24 = t772;
    *(uint8_t*)0x7fff001fee23 = t773;
    *(uint8_t*)0x7fff001fee22 = t774;
    *(uint8_t*)0x7fff001fee21 = t775;
    *(uint64_t*)0x7fff001fee20 = v8360;

    // 0x14215022c: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t776;
    *(uint8_t*)0x7fff001fee76 = t777;
    *(uint8_t*)0x7fff001fee75 = t778;
    *(uint8_t*)0x7fff001fee74 = t779;
    *(uint8_t*)0x7fff001fee73 = t780;
    *(uint8_t*)0x7fff001fee72 = t781;
    *(uint8_t*)0x7fff001fee71 = t782;
    *(uint64_t*)0x7fff001fee70 = v8423;

    // 0x142150297: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee8f = t783;
    *(uint8_t*)0x7fff001fee8e = t784;
    *(uint8_t*)0x7fff001fee8d = t785;
    *(uint8_t*)0x7fff001fee8c = t786;
    *(uint8_t*)0x7fff001fee8b = t787;
    *(uint8_t*)0x7fff001fee8a = t788;
    *(uint8_t*)0x7fff001fee89 = t789;
    *(uint64_t*)0x7fff001fee88 = v8166;

    // 0x1421502ab: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee97 = t790;
    *(uint8_t*)0x7fff001fee96 = t791;
    *(uint8_t*)0x7fff001fee95 = t792;
    *(uint8_t*)0x7fff001fee94 = t793;
    *(uint8_t*)0x7fff001fee93 = t794;
    *(uint8_t*)0x7fff001fee92 = t795;
    *(uint8_t*)0x7fff001fee91 = t796;
    *(uint64_t*)0x7fff001fee90 = v8555;

    // 0x142150360: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fee6f = t797;
    *(uint8_t*)0x7fff001fee6e = t798;
    *(uint8_t*)0x7fff001fee6d = t799;
    *(uint8_t*)0x7fff001fee6c = t800;
    *(uint8_t*)0x7fff001fee6b = t801;
    *(uint8_t*)0x7fff001fee6a = t802;
    *(uint8_t*)0x7fff001fee69 = t803;
    *(uint64_t*)0x7fff001fee68 = v8576;

    // 0x1421503a3: mov r13d, r8d
    *(bytes<0>*)<sym> = t804;

    // 0x1421503a6: xor r13d, 0x57638e48
    *(bytes<0>*)<sym> = t805;

    // 0x1421503ad: add r13d, 0x35a5f4b7
    *(bytes<0>*)<sym> = t806;

    // 0x1421503b8: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee9f = t807;
    *(uint8_t*)0x7fff001fee9e = t808;
    *(uint8_t*)0x7fff001fee9d = t809;
    *(uint8_t*)0x7fff001fee9c = t810;
    *(uint8_t*)0x7fff001fee9b = t811;
    *(uint8_t*)0x7fff001fee9a = t812;
    *(uint8_t*)0x7fff001fee99 = t813;
    *(uint64_t*)0x7fff001fee98 = v8872;

    // 0x1421503c9: mov qword ptr [r9 + r8], rax
    *(uint8_t*)0x7fff001fee27 = t814;
    *(uint8_t*)0x7fff001fee26 = t815;
    *(uint8_t*)0x7fff001fee25 = t816;
    *(uint8_t*)0x7fff001fee24 = t817;
    *(uint8_t*)0x7fff001fee23 = t818;
    *(uint8_t*)0x7fff001fee22 = t819;
    *(uint8_t*)0x7fff001fee21 = t820;
    *(uint64_t*)0x7fff001fee20 = v8901;

    // 0x1421503f5: mov qword ptr [r15 + r8], rax
    *(uint8_t*)0x7fff001fee27 = t814;
    *(uint8_t*)0x7fff001fee26 = t815;
    *(uint8_t*)0x7fff001fee25 = t816;
    *(uint8_t*)0x7fff001fee24 = t817;
    *(uint8_t*)0x7fff001fee23 = t818;
    *(uint8_t*)0x7fff001fee22 = t819;
    *(uint8_t*)0x7fff001fee21 = t820;
    *(uint64_t*)0x7fff001fee20 = v8901;

    // 0x1421503f9: mov dword ptr [r10 + r8], r13d
    *(uint8_t*)0x7fff001fee23 = t821;
    *(uint8_t*)0x7fff001fee22 = t822;
    *(uint8_t*)0x7fff001fee21 = t823;
    *(uint32_t*)0x7fff001fee20 = v8863;

    // 0x142150416: cmp r11, rcx
    *(bytes<0>*)<sym> = t824;

    // 0x14215041c: and eax, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x142150433: cmp rbx, rcx
    *(bytes<0>*)<sym> = t826;

    // 0x14215046b: mov qword ptr [rsi + rdx], rcx
    *(uint8_t*)0x7fff001fee27 = t827;
    *(uint8_t*)0x7fff001fee26 = t828;
    *(uint8_t*)0x7fff001fee25 = t829;
    *(uint8_t*)0x7fff001fee24 = t830;
    *(uint8_t*)0x7fff001fee23 = t831;
    *(uint8_t*)0x7fff001fee22 = t832;
    *(uint8_t*)0x7fff001fee21 = t833;
    *(uint64_t*)0x7fff001fee20 = v9090;

    // 0x142150530: mov r13d, ebx
    *(bytes<0>*)<sym> = t834;

    // 0x142150536: and r13d, r10d
    *(bytes<0>*)<sym> = t835;

    // 0x14215055d: and ecx, r10d
    *(bytes<0>*)<sym> = t836;

    // 0x142150563: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee9f = t837;
    *(uint8_t*)0x7fff001fee9e = t838;
    *(uint8_t*)0x7fff001fee9d = t839;
    *(uint8_t*)0x7fff001fee9c = t840;
    *(uint8_t*)0x7fff001fee9b = t841;
    *(uint8_t*)0x7fff001fee9a = t842;
    *(uint8_t*)0x7fff001fee99 = t843;
    *(uint64_t*)0x7fff001fee98 = v9375;

    // 0x142150582: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee97 = t844;
    *(uint8_t*)0x7fff001fee96 = t845;
    *(uint8_t*)0x7fff001fee95 = t846;
    *(uint8_t*)0x7fff001fee94 = t847;
    *(uint8_t*)0x7fff001fee93 = t848;
    *(uint8_t*)0x7fff001fee92 = t849;
    *(uint8_t*)0x7fff001fee91 = t850;
    *(uint64_t*)0x7fff001fee90 = v8005;

    // 0x14215069b: mov ebx, r9d
    *(bytes<0>*)<sym> = t851;

    // 0x1421506b2: movzx ebx, bl
    *(bytes<0>*)<sym> = t852;
    *(bytes<0>*)<sym> = t853;

    // 0x1421506e7: and edi, r9d
    *(bytes<0>*)<sym> = t854;

    // 0x142150741: mov qword ptr [rbx], r11
    *(uint8_t*)0x7fff001feebf = t855;
    *(uint8_t*)0x7fff001feebe = t856;
    *(uint8_t*)0x7fff001feebd = t857;
    *(uint8_t*)0x7fff001feebc = t858;
    *(uint8_t*)0x7fff001feebb = t859;
    *(uint8_t*)0x7fff001feeba = t860;
    *(uint8_t*)0x7fff001feeb9 = t861;
    *(uint64_t*)0x7fff001feeb8 = v9935;

    // 0x142150744: mov qword ptr [rbx + 8], rdx
    *(uint8_t*)0x7fff001feec7 = t862;
    *(uint8_t*)0x7fff001feec6 = t863;
    *(uint8_t*)0x7fff001feec5 = t864;
    *(uint8_t*)0x7fff001feec4 = t865;
    *(uint8_t*)0x7fff001feec3 = t866;
    *(uint8_t*)0x7fff001feec2 = t867;
    *(uint8_t*)0x7fff001feec1 = t868;
    *(uint64_t*)0x7fff001feec0 = v9966;

    // 0x142150791: mov qword ptr [rbx + 0x30], rax
    *(uint8_t*)0x7fff001feeef = t869;
    *(uint8_t*)0x7fff001feeee = t870;
    *(uint8_t*)0x7fff001feeed = t871;
    *(uint8_t*)0x7fff001feeec = t872;
    *(uint8_t*)0x7fff001feeeb = t873;
    *(uint8_t*)0x7fff001feeea = t874;
    *(uint8_t*)0x7fff001feee9 = t875;
    *(uint64_t*)0x7fff001feee8 = v10074;

    // 0x1421507b0: mov qword ptr [rbx + 0x88], rdx
    *(uint8_t*)0x7fff001fef47 = t876;
    *(uint8_t*)0x7fff001fef46 = t877;
    *(uint8_t*)0x7fff001fef45 = t878;
    *(uint8_t*)0x7fff001fef44 = t879;
    *(uint8_t*)0x7fff001fef43 = t880;
    *(uint8_t*)0x7fff001fef42 = t881;
    *(uint8_t*)0x7fff001fef41 = t882;
    *(uint64_t*)0x7fff001fef40 = v10120;

    // 0x1421507df: mov qword ptr [rbx + 0xe8], rdx
    *(uint8_t*)0x7fff001fefa7 = t883;
    *(uint8_t*)0x7fff001fefa6 = t884;
    *(uint8_t*)0x7fff001fefa5 = t885;
    *(uint8_t*)0x7fff001fefa4 = t886;
    *(uint8_t*)0x7fff001fefa3 = t887;
    *(uint8_t*)0x7fff001fefa2 = t888;
    *(uint8_t*)0x7fff001fefa1 = t889;
    *(uint64_t*)0x7fff001fefa0 = v10172;

    // 0x14215081f: mov qword ptr [rbx + 0xf0], r10
    *(uint8_t*)0x7fff001fefaf = t890;
    *(uint8_t*)0x7fff001fefae = t891;
    *(uint8_t*)0x7fff001fefad = t892;
    *(uint8_t*)0x7fff001fefac = t893;
    *(uint8_t*)0x7fff001fefab = t894;
    *(uint8_t*)0x7fff001fefaa = t895;
    *(uint8_t*)0x7fff001fefa9 = t896;
    *(uint64_t*)0x7fff001fefa8 = v10254;

    // 0x142150837: mov qword ptr [rbx + 0x170], rax
    *(uint8_t*)0x7fff001ff02f = t897;
    *(uint8_t*)0x7fff001ff02e = t898;
    *(uint8_t*)0x7fff001ff02d = t899;
    *(uint8_t*)0x7fff001ff02c = t900;
    *(uint8_t*)0x7fff001ff02b = t901;
    *(uint8_t*)0x7fff001ff02a = t902;
    *(uint8_t*)0x7fff001ff029 = t903;
    *(uint64_t*)0x7fff001ff028 = v10289;

    // 0x142150848: mov qword ptr [rbx + 0x198], rax
    *(uint8_t*)0x7fff001ff057 = 0xde;
    *(uint8_t*)0x7fff001ff056 = 0xb8;
    *(uint8_t*)0x7fff001ff055 = 0xce;
    *(uint8_t*)0x7fff001ff054 = 0xf;
    *(uint8_t*)0x7fff001ff053 = 0xfe;
    *(uint8_t*)0x7fff001ff052 = 0x54;
    *(uint8_t*)0x7fff001ff051 = 0xe4;
    *(uint64_t*)0x7fff001ff050 = v10308;

    // 0x142150870: mov qword ptr [rbx + 0x1a0], rdx
    *(uint8_t*)0x7fff001ff05f = t904;
    *(uint8_t*)0x7fff001ff05e = t905;
    *(uint8_t*)0x7fff001ff05d = t906;
    *(uint8_t*)0x7fff001ff05c = t907;
    *(uint8_t*)0x7fff001ff05b = t908;
    *(uint8_t*)0x7fff001ff05a = t909;
    *(uint8_t*)0x7fff001ff059 = t910;
    *(uint64_t*)0x7fff001ff058 = v10345;

    // 0x140411c10: call 0x14038d18e
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x1;
    *(uint8_t*)0x7fff001feeb3 = 0x40;
    *(uint8_t*)0x7fff001feeb2 = 0x41;
    *(uint8_t*)0x7fff001feeb1 = 0x1c;
    *(uint64_t*)0x7fff001feeb0 = 0x140411c15;
```
