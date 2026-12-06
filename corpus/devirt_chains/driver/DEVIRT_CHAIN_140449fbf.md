# Devirtualized pseudocode — chain driver_140449fbf

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140449fbf` |
| seed | `0x345e3555ddbeaebc` |
| insns_emulated | `4000` |
| expected_insns | `1492` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xb9146189b3631f03` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1394 |
| raw mem_writes | 6279 |
| stmts after lifting | 2861 |
| constant-only writes before fold | 1331 |
| constant-only writes after fold  | 1331 |
| byte-stores coalesced | 129 |
| stmts killed by DCE | 737 |
| CSE duplicate RHS avoided | 67 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.32 |

## Final register state (meta.final_regs)

```
   rax = 0xb9146189b3630be7
   rcx = 0x14032d534
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xb9146189b3631f05
```

## CSE common sub-expressions

```
    t1 = zext<?>(v4766)
    t2 = zext<?>(v4774)
    t3 = zext<?>(v4779)
    t4 = zext<?>(v4788)
    t5 = zext<?>(v4791)
    t6 = zext<?>(v4803)
    t7 = zext<?>(v4813)
    t8 = zext<?>(v4823)
    t9 = zext<?>(v4831)
   t10 = zext<?>(v4839)
   t11 = zext<?>(v4855)
   t12 = zext<?>(v4863)
   t13 = zext<?>(v4872)
   t14 = zext<?>(v4883)
   t15 = zext<?>(v4907)
   t16 = zext<?>(v4916)
   t17 = zext<?>(v4925)
   t18 = zext<?>(v4947)
   t19 = zext<?>(v4955)
   t20 = zext<?>(v4963)
   t21 = zext<?>(v4980)
   t22 = (v5030 >> 0x1a)
   t23 = zext<?>(v5050)
   t24 = zext<?>(v5053)
   t25 = concat(0x0, (((~(v5070) & ~(v5074)) == 1) ? 0x1 : 0x0))
   t26 = zext<?>(v5078)
   t27 = zext<?>(v5089)
   t28 = zext<?>(v5097)
   t29 = concat(0x0, (((~(v5115) & ~(v5119)) == 1) ? 0x1 : 0x0))
   t30 = (v4497 >> 0x34)
   t31 = zext<?>(v5139)
   t32 = zext<?>(v5142)
   t33 = zext<?>(v5150)
   t34 = zext<?>(v5159)
   t35 = zext<?>(v5172)
   t36 = (v5187 << 0x1a)
   t37 = concat(0x0, (((~(v5205) & ~(v5209)) == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v5213)
   t39 = concat(0x0, ((v5234 == 1) ? 0x1 : 0x0))
   t40 = zext<?>(v5238)
   t41 = zext<?>(v5246)
   t42 = zext<?>(v5254)
   t43 = concat(0x0, (((~(v5272) & ~(v5276)) == 1) ? 0x1 : 0x0))
   t44 = zext<?>(v5280)
   t45 = zext<?>(v5289)
   t46 = concat(0x0, ((v5310 == 1) ? 0x1 : 0x0))
   t47 = zext<?>(v5314)
   t48 = zext<?>(v5322)
   t49 = zext<?>(v5332)
   t50 = (v4956 + v5189)
   t51 = (v5333 << 0x34)
   t52 = (v5352 & v5361)
   t53 = (v5363 | v5354)
   t54 = (v5379 ^ v5377)
   t55 = (v5383 * v5377)
   t56 = (v5394 >> 0x3c)
   t57 = (v5403 >> 0x20)
   t58 = (v5405 >> (zext<64>(extract<7:0>(v5396)) & 0x3f))
   t59 = (v5421 ^ v5419)
   t60 = (v5423 * v5419)
   t61 = (v5434 >> 0x3c)
   t62 = (v5443 >> 0x20)
   t63 = (v5445 >> (zext<64>(extract<7:0>(v5436)) & 0x3f))
   t64 = (v5412 ^ v5390)
   t65 = (v5459 * v5377)
   t66 = (v5452 ^ v5430)
   t67 = (v5470 * v5419)
   t68 = (v5466 ^ v5477)
   t69 = concat(extract<63:8>(v5390), ((v5496 == 1) ? 0x1 : 0x0))
   t70 = (v5517 ^ v5504)
   t71 = (v5519 * v5504)
   t72 = (v5530 >> 0x3c)
   t73 = (v5539 >> 0x20)
   t74 = (v5541 >> (zext<64>(extract<7:0>(v5532)) & 0x3f))
   t75 = (v5548 ^ v5526)
   t76 = (v5555 * v5504)
   t77 = (v5562 ^ v5477)
   t78 = concat(0x0, ((v5588 == 1) ? 0x1 : 0x0))
   t79 = (v5594 ^ v5592)
   t80 = (v5596 * v5592)
   t81 = (v5607 >> 0x3c)
   t82 = (v5616 >> 0x20)
   t83 = (v5618 >> (zext<64>(extract<7:0>(v5609)) & 0x3f))
   t84 = (v5625 ^ v5603)
   t85 = (v5632 * v5592)
   t86 = (v5639 ^ v5477)
   t87 = concat(0x0, ((v5658 == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v5671)
   t89 = concat(extract<63:8>(v5672), (((v5496 == 1) ? 0x1 : 0x0) & ((v5588 == 1) ? 0x1 : 0x0)))
   t90 = zext<?>(v5682)
   t91 = zext<?>(v5685)
   t92 = zext<?>(v5704)
   t93 = zext<?>(v5711)
   t94 = zext<?>(v5714)
   t95 = (v5723 >> 0x1a)
   t96 = zext<?>(v5741)
   t97 = zext<?>(v5751)
   t98 = zext<?>(v5770)
   t99 = concat(0x0, (((~(v5789) & ~(v5793)) == 1) ? 0x1 : 0x0))
  t100 = zext<?>(v5799)
  t101 = concat(0x0, (((~(v5818) & ~(v5822)) == 1) ? 0x1 : 0x0))
  t102 = zext<?>(v5828)
  t103 = zext<?>(v5838)
  t104 = zext<?>(v5846)
  t105 = zext<?>(v5856)
  t106 = zext<?>(v5859)
  t107 = zext<?>(v5868)
  t108 = zext<?>(v5877)
  t109 = zext<?>(v5891)
  t110 = zext<?>(v5904)
  t111 = concat(0x0, (((~(v5921) & ~(v5925)) == 1) ? 0x1 : 0x0))
  t112 = zext<?>(v5929)
  t113 = zext<?>(v5932)
  t114 = zext<?>(v5941)
  t115 = zext<?>(v5950)
  t116 = zext<?>(v5972)
  t117 = zext<?>(v5980)
  t118 = zext<?>(v5989)
  t119 = zext<?>(v5998)
  t120 = zext<?>(v6007)
  t121 = zext<?>(v6016)
  t122 = zext<?>(v6025)
  t123 = zext<?>(v6038)
  t124 = zext<?>(v6046)
  t125 = zext<?>(v6068)
  t126 = zext<?>(v6076)
  t127 = zext<?>(v6081)
  t128 = concat(0x0, ((v6101 == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6109)
  t130 = (v6118 << 0x1a)
  t131 = (v6097 | v6120)
  t132 = (v6145 >> 0x34)
  t133 = zext<?>(v6163)
  t134 = concat(0x0, ((v6183 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v6187)
  t136 = concat(0x0, (((~(v6204) & ~(v6208)) == 1) ? 0x1 : 0x0))
  t137 = zext<?>(v6212)
  t138 = concat(0x0, (((~(v6229) & ~(v6233)) == 1) ? 0x1 : 0x0))
  t139 = concat(0x0, ((v6249 == 1) ? 0x1 : 0x0))
  t140 = zext<?>(v6253)
  t141 = zext<?>(v6261)
  t142 = zext<?>(v6271)
  t143 = concat(0x0, (((~(v6288) & ~(v6292)) == 1) ? 0x1 : 0x0))
  t144 = zext<?>(v6304)
  t145 = zext<?>(v6317)
  t146 = zext<?>(v6325)
  t147 = zext<?>(v6333)
  t148 = zext<?>(v6357)
  t149 = zext<?>(v6365)
  t150 = zext<?>(v6374)
  t151 = zext<?>(v6383)
  t152 = zext<?>(v6386)
  t153 = zext<?>(v6395)
  t154 = zext<?>(v6404)
  t155 = zext<?>(v6413)
  t156 = zext<?>(v6433)
  t157 = concat(extract<63:8>(v6434), (((v5658 == 1) ? 0x1 : 0x0) & ((v5496 == 1) ? 0x1 : 0x0)))
  t158 = zext<?>(v6444)
  t159 = zext<?>(v6447)
  t160 = zext<?>(v6455)
  t161 = zext<?>(v6460)
  t162 = concat(0x0, ((v6481 == 1) ? 0x1 : 0x0))
  t163 = zext<?>(v6485)
  t164 = zext<?>(v6493)
  t165 = (v6494 << 0x34)
  t166 = (v6511 & v6509)
  t167 = (v6513 - v6520)
  t168 = (v6522 + v6502)
  t169 = (v6542 ^ v6538)
  t170 = (v6544 * v6538)
  t171 = (v6555 >> 0x3c)
  t172 = (v6564 >> 0x20)
  t173 = (v6566 >> (zext<64>(extract<7:0>(v6557)) & 0x3f))
  t174 = (v6573 ^ v6551)
  t175 = (v6591 ^ v6589)
  t176 = (v6593 * v6589)
  t177 = (v6604 >> 0x3c)
  t178 = (v6613 >> 0x20)
  t179 = (v6615 >> (zext<64>(extract<7:0>(v6606)) & 0x3f))
  t180 = (v6587 * v6538)
  t181 = (v6622 ^ v6600)
  t182 = (v6633 * v6589)
  t183 = (v6646 ^ v6644)
  t184 = (v6650 * v6644)
  t185 = (v6661 >> 0x3c)
  t186 = (v6670 >> 0x20)
  t187 = (v6672 >> (zext<64>(extract<7:0>(v6663)) & 0x3f))
  t188 = (v6679 ^ v6657)
  t189 = (v6686 * v6644)
  t190 = (v6693 ^ v6640)
  t191 = (v6704 ^ v6697)
  t192 = (v6715 ^ v6713)
  t193 = (v6717 * v6713)
  t194 = (v6728 >> 0x3c)
  t195 = (v6737 >> 0x20)
  t196 = (v6739 >> (zext<64>(extract<7:0>(v6730)) & 0x3f))
  t197 = (v6746 ^ v6724)
  t198 = (v6753 * v6713)
  t199 = (v6760 ^ v6640)
  t200 = (v6771 ^ v6764)
  t201 = (v6629 ^ v6640)
  t202 = (v6802 + v6784)
  t203 = (v6773 | v6706)
  t204 = concat(0x0, ((v6824 == 1) ? 0x1 : 0x0))
  t205 = (v6830 ^ v6828)
  t206 = (v6832 * v6828)
  t207 = (v6843 >> 0x3c)
  t208 = (v6852 >> 0x20)
  t209 = (v6854 >> (zext<64>(extract<7:0>(v6845)) & 0x3f))
  t210 = (v6861 ^ v6839)
  t211 = (v6868 * v6828)
  t212 = (v6875 ^ v6640)
  t213 = concat(0x0, ((v6901 == 1) ? 0x1 : 0x0))
  t214 = (v6911 ^ v6907)
  t215 = (v6913 * v6907)
  t216 = (v6924 >> 0x3c)
  t217 = (v6933 >> 0x20)
  t218 = (v6935 >> (zext<64>(extract<7:0>(v6926)) & 0x3f))
  t219 = zext<?>(v6949)
  t220 = (v6942 ^ v6920)
  t221 = (v6968 * v6907)
  t222 = (v6981 ^ v6979)
  t223 = (v6983 * v6979)
  t224 = (v6994 >> 0x3c)
  t225 = (v7003 >> 0x20)
  t226 = (v7005 >> (zext<64>(extract<7:0>(v6996)) & 0x3f))
  t227 = (v7012 ^ v6990)
  t228 = (v7019 * v6979)
  t229 = (v6804 * v6950)
  t230 = (v7058 - v7030)
  t231 = (v6975 ^ v7026)
  t232 = (v7079 ^ v7072)
  t233 = concat(0x0, ((v7093 == 0) ? 0x1 : 0x0))
  t234 = (v7110 ^ v7108)
  t235 = (v7112 * v7108)
  t236 = (v7123 >> 0x3c)
  t237 = (v7132 >> 0x20)
  t238 = (v7134 >> (zext<64>(extract<7:0>(v7125)) & 0x3f))
  t239 = (v7141 ^ v7119)
  t240 = (v7148 * v7108)
  t241 = (v7155 ^ v7026)
  t242 = (v7166 ^ v7159)
  t243 = concat(0x0, ((v7180 == 0) ? 0x1 : 0x0))
  t244 = (v7197 ^ v7195)
  t245 = (v7199 * v7195)
  t246 = (v7210 >> 0x3c)
  t247 = (v7219 >> 0x20)
  t248 = (v7221 >> (zext<64>(extract<7:0>(v7212)) & 0x3f))
  t249 = (v7228 ^ v7206)
  t250 = (v7235 * v7195)
  t251 = (v7242 ^ v7026)
  t252 = (v7253 ^ v7246)
  t253 = concat(0x0, ((v7267 == 0) ? 0x1 : 0x0))
  t254 = (v7175 | v7088)
  t255 = (v7282 | v7262)
  t256 = concat(0x0, ((v7294 == 1) ? 0x1 : 0x0))
  t257 = (v7322 ^ v7320)
  t258 = (v7324 * v7320)
  t259 = (v7335 >> 0x3c)
  t260 = (v7344 >> 0x20)
  t261 = (v7346 >> (zext<64>(extract<7:0>(v7337)) & 0x3f))
  t262 = (v7353 ^ v7331)
  t263 = (v7360 * v7320)
  t264 = (v7367 ^ v7026)
  t265 = (v7397 - v7389)
  t266 = (v7407 + v7399)
  t267 = (v7419 ^ v7417)
  t268 = (v7421 * v7417)
  t269 = (v7432 >> 0x3c)
  t270 = (v7441 >> 0x20)
  t271 = (v7443 >> (zext<64>(extract<7:0>(v7434)) & 0x3f))
  t272 = (v7450 ^ v7428)
  t273 = (v7469 * v7417)
  t274 = (v7482 ^ v7480)
  t275 = (v7484 * v7480)
  t276 = (v7495 >> 0x3c)
  t277 = (v7504 >> 0x20)
  t278 = (v7506 >> (zext<64>(extract<7:0>(v7497)) & 0x3f))
  t279 = (v7513 ^ v7491)
  t280 = (v7520 * v7480)
  t281 = (v7527 ^ v7476)
  t282 = (v7540 ^ v7538)
  t283 = (v7542 * v7538)
  t284 = (v7553 >> 0x3c)
  t285 = (v7562 >> 0x20)
  t286 = (v7564 >> (zext<64>(extract<7:0>(v7555)) & 0x3f))
  t287 = (v7578 ^ v7531)
  t288 = (v7571 ^ v7549)
  t289 = (v7587 * v7538)
  t290 = (v7594 ^ v7476)
  t291 = (v7605 ^ v7598)
  t292 = (v7607 | v7580)
  t293 = (v7623 ^ v7621)
  t294 = (v7625 * v7621)
  t295 = (v7636 >> 0x3c)
  t296 = (v7645 >> 0x20)
  t297 = (v7647 >> (zext<64>(extract<7:0>(v7638)) & 0x3f))
  t298 = (v7654 ^ v7632)
  t299 = (v7661 * v7621)
  t300 = (v7668 ^ v7476)
  t301 = (v7679 ^ v7672)
  t302 = (v7699 - v7461)
  t303 = (v7681 | v7614)
  t304 = concat(0x0, ((v7731 == 1) ? 0x1 : 0x0))
  t305 = (v7761 ^ v7759)
  t306 = (v7763 * v7759)
  t307 = (v7774 >> 0x3c)
  t308 = (v7783 >> 0x20)
  t309 = (v7785 >> (zext<64>(extract<7:0>(v7776)) & 0x3f))
  t310 = (v7792 ^ v7770)
  t311 = (v7799 * v7759)
  t312 = (v7806 ^ v7476)
  t313 = (v7828 - v7461)
  t314 = (v7846 + v7838)
  t315 = (v8156 - v8154)
  t316 = (v8229 ^ v8225)
  t317 = (v8231 * v8225)
  t318 = (v8242 >> 0x3c)
  t319 = (v8251 >> 0x20)
  t320 = (v8253 >> (zext<64>(extract<7:0>(v8244)) & 0x3f))
  t321 = (v8267 - v8217)
  t322 = (v8260 ^ v8238)
  t323 = (v8277 * v8225)
  t324 = (v8290 ^ v8288)
  t325 = (v8292 * v8288)
  t326 = (v8303 >> 0x3c)
  t327 = (v8312 >> 0x20)
  t328 = (v8314 >> (zext<64>(extract<7:0>(v8305)) & 0x3f))
  t329 = (v8321 ^ v8299)
  t330 = (v8328 * v8288)
  t331 = (v8335 ^ v8284)
  t332 = (v8348 ^ v8346)
  t333 = (v8350 * v8346)
  t334 = (v8361 >> 0x3c)
  t335 = (v8370 >> 0x20)
  t336 = (v8372 >> (zext<64>(extract<7:0>(v8363)) & 0x3f))
  t337 = (v8386 ^ v8339)
  t338 = (v8379 ^ v8357)
  t339 = (v8395 * v8346)
  t340 = (v8402 ^ v8284)
  t341 = (v8413 ^ v8406)
  t342 = (v8415 | v8388)
  t343 = (v8431 ^ v8429)
  t344 = (v8433 * v8429)
  t345 = (v8444 >> 0x3c)
  t346 = (v8453 >> 0x20)
  t347 = (v8455 >> (zext<64>(extract<7:0>(v8446)) & 0x3f))
  t348 = (v8462 ^ v8440)
  t349 = (v8469 * v8429)
  t350 = (v8476 ^ v8284)
  t351 = (v8487 ^ v8480)
  t352 = (v8489 | v8422)
  t353 = concat(0x0, ((v8532 == 1) ? 0x1 : 0x0))
  t354 = (v8227 ^ v8558)
  t355 = (v8560 * v8558)
  t356 = (v8571 >> 0x3c)
  t357 = (v8580 >> 0x20)
  t358 = (v8582 >> (zext<64>(extract<7:0>(v8573)) & 0x3f))
  t359 = (v8589 ^ v8567)
  t360 = (v8596 * v8558)
  t361 = (v8603 ^ v8284)
  t362 = (v8614 - v7461)
  t363 = (v8656 + v8648)
  t364 = (v7461 + v4406)
  t365 = (v8698 + v8690)
  t366 = (v8777 * v8779)
  t367 = (v8779 - v8742)
  t368 = (v8785 + v8793)
  t369 = (v8795 * v6950)
  t370 = (v8769 - v8797)
  t371 = (v8809 + v8801)
  t372 = (v8781 + v8825)
  t373 = (v8833 - v8797)
  t374 = (v8785 - v8857)
  t375 = (v8877 + v8793)
  t376 = (v8825 - v8857)
  t377 = (v8992 + v9002)
  t378 = (v8998 + v9002)
  t379 = (v8857 + v8742)
  t380 = (v9142 + v9134)
  t381 = (v9293 - v9303)
  t382 = (v9299 - v9303)
  t383 = (v9388 | v7269)
  t384 = (v9397 | v9390)
  t385 = (v9399 | v2991)
  t386 = (v9441 * v9434)
  t387 = (v9447 + v9443)
  t388 = (v9449 * v2792)
  t389 = (v9490 * v6950)
  t390 = (v9480 + v9492)
  t391 = (v9504 - v9496)
  t392 = (v9482 - v9526)
  t393 = (v9542 << 0x1a)
  t394 = (v9551 | v9544)
  t395 = (v9560 & v9553)
  t396 = (v9569 << 0x34)
  t397 = (v9562 | v9571)
  t398 = (v9585 * v9578)
  t399 = -(v9518)
  t400 = (v9607 - v9518)
  t401 = (v9617 - v9591)
  t402 = (v9587 - v9591)
  t403 = (v9816 << 0x1a)
  t404 = (v9825 | v9818)
  t405 = (v9827 & v9834)
  t406 = (v9843 << 0x34)
  t407 = (v9836 | v9845)
  t408 = (v9859 - v9852)
  t409 = (v9861 * v5686)
  t410 = (v9869 + v9852)
  t411 = (v9881 * v9873)
  t412 = (v9883 - v9889)
  t413 = (v9911 * v9887)
  t414 = (v9917 * v9887)
  t415 = (v9913 - v9903)
  t416 = (v9919 - v9903)
  t417 = (v9984 * v9852)
  t418 = (v9986 - v9990)
  t419 = (v10012 * v9852)
  t420 = (v10018 * v9852)
  t421 = (v10014 - v10004)
  t422 = (v10020 - v10004)
  t423 = (v10207 - v10205)
  t424 = (v10217 + v10209)
  t425 = (v10239 - v10231)
  t426 = (v10253 - v10231)
  t427 = (v10271 + v10263)
  t428 = (v10289 - v10287)
  t429 = (v10311 - v10303)
  t430 = (v8607 - v10231)
  t431 = (v10365 + v10357)
  t432 = (v10231 + v4406)
  t433 = (v10407 + v10399)
  t434 = (v10442 * v10450)
  t435 = (v10456 + v10452)
  t436 = (v10470 + v10478)
  t437 = (v10450 * v10486)
  t438 = (v10486 + v10492)
  t439 = (v10478 + v10512)
  t440 = (v10532 + v10540)
  t441 = (v10556 + v10548)
  t442 = (v10570 + v10540)
  t443 = (v10488 + v4458)
  t444 = (v10646 + v8712)
  t445 = (v10662 + v10654)
  t446 = extract<63:56>(v2048)
  t447 = extract<55:48>(v2048)
  t448 = extract<47:40>(v2048)
  t449 = extract<39:32>(v2048)
  t450 = extract<31:24>(v2048)
  t451 = extract<23:16>(v2048)
  t452 = extract<15:8>(v2048)
  t453 = extract<63:56>(v2050)
  t454 = extract<55:48>(v2050)
  t455 = extract<47:40>(v2050)
  t456 = extract<39:32>(v2050)
  t457 = extract<31:24>(v2050)
  t458 = extract<23:16>(v2050)
  t459 = extract<15:8>(v2050)
  t460 = extract<63:56>(v2054)
  t461 = extract<55:48>(v2054)
  t462 = extract<47:40>(v2054)
  t463 = extract<39:32>(v2054)
  t464 = extract<31:24>(v2054)
  t465 = extract<23:16>(v2054)
  t466 = extract<15:8>(v2054)
  t467 = extract<63:56>(v2058)
  t468 = extract<55:48>(v2058)
  t469 = extract<47:40>(v2058)
  t470 = extract<39:32>(v2058)
  t471 = extract<31:24>(v2058)
  t472 = extract<23:16>(v2058)
  t473 = extract<15:8>(v2058)
  t474 = extract<63:56>(v2056)
  t475 = extract<55:48>(v2056)
  t476 = extract<47:40>(v2056)
  t477 = extract<39:32>(v2056)
  t478 = extract<31:24>(v2056)
  t479 = extract<23:16>(v2056)
  t480 = extract<15:8>(v2056)
  t481 = extract<63:56>(v2051)
  t482 = extract<55:48>(v2051)
  t483 = extract<47:40>(v2051)
  t484 = extract<39:32>(v2051)
  t485 = extract<31:24>(v2051)
  t486 = extract<23:16>(v2051)
  t487 = extract<15:8>(v2051)
  t488 = extract<63:56>(v2053)
  t489 = extract<55:48>(v2053)
  t490 = extract<47:40>(v2053)
  t491 = extract<39:32>(v2053)
  t492 = extract<31:24>(v2053)
  t493 = extract<23:16>(v2053)
  t494 = extract<15:8>(v2053)
  t495 = extract<63:56>(v2055)
  t496 = extract<55:48>(v2055)
  t497 = extract<47:40>(v2055)
  t498 = extract<39:32>(v2055)
  t499 = extract<31:24>(v2055)
  t500 = extract<23:16>(v2055)
  t501 = extract<15:8>(v2055)
  t502 = extract<63:56>(v2057)
  t503 = extract<55:48>(v2057)
  t504 = extract<47:40>(v2057)
  t505 = extract<39:32>(v2057)
  t506 = extract<31:24>(v2057)
  t507 = extract<23:16>(v2057)
  t508 = extract<15:8>(v2057)
  t509 = extract<63:56>(v2403)
  t510 = extract<55:48>(v2403)
  t511 = extract<47:40>(v2403)
  t512 = extract<39:32>(v2403)
  t513 = extract<31:24>(v2403)
  t514 = extract<23:16>(v2403)
  t515 = extract<15:8>(v2403)
  t516 = extract<63:56>(v2059)
  t517 = extract<55:48>(v2059)
  t518 = extract<47:40>(v2059)
  t519 = extract<39:32>(v2059)
  t520 = extract<31:24>(v2059)
  t521 = extract<23:16>(v2059)
  t522 = extract<15:8>(v2059)
  t523 = extract<63:56>(v2049)
  t524 = extract<55:48>(v2049)
  t525 = extract<47:40>(v2049)
  t526 = extract<39:32>(v2049)
  t527 = extract<31:24>(v2049)
  t528 = extract<23:16>(v2049)
  t529 = extract<15:8>(v2049)
  t530 = extract<63:56>(v4419)
  t531 = extract<55:48>(v4419)
  t532 = extract<47:40>(v4419)
  t533 = extract<39:32>(v4419)
  t534 = extract<31:24>(v4419)
  t535 = extract<23:16>(v4419)
  t536 = extract<15:8>(v4419)
  t537 = extract<63:56>(v4432)
  t538 = extract<55:48>(v4432)
  t539 = extract<47:40>(v4432)
  t540 = extract<39:32>(v4432)
  t541 = extract<31:24>(v4432)
  t542 = extract<23:16>(v4432)
  t543 = extract<15:8>(v4432)
  t544 = extract<63:56>(v4445)
  t545 = extract<55:48>(v4445)
  t546 = extract<47:40>(v4445)
  t547 = extract<39:32>(v4445)
  t548 = extract<31:24>(v4445)
  t549 = extract<23:16>(v4445)
  t550 = extract<15:8>(v4445)
  t551 = extract<63:56>(v4471)
  t552 = extract<55:48>(v4471)
  t553 = extract<47:40>(v4471)
  t554 = extract<39:32>(v4471)
  t555 = extract<31:24>(v4471)
  t556 = extract<23:16>(v4471)
  t557 = extract<15:8>(v4471)
  t558 = extract<63:56>(v4484)
  t559 = extract<55:48>(v4484)
  t560 = extract<47:40>(v4484)
  t561 = extract<39:32>(v4484)
  t562 = extract<31:24>(v4484)
  t563 = extract<23:16>(v4484)
  t564 = extract<15:8>(v4484)
  t565 = extract<63:56>(v4499)
  t566 = extract<55:48>(v4499)
  t567 = extract<47:40>(v4499)
  t568 = extract<39:32>(v4499)
  t569 = extract<31:24>(v4499)
  t570 = extract<23:16>(v4499)
  t571 = extract<15:8>(v4499)
  t572 = (0x31b2ccce | extract<31:0>(v4497))
  t573 = extract<31:0>((v4762 + v4497))
  t574 = (v4774 - v4766)
  t575 = extract<31:0>(v4499)
  t576 = (v4788 & 0x6d6191c2)
  t577 = (v4779 & 0x1fff)
  t578 = (v4779 << 0xc)
  t579 = (v4813 & 0x2000000)
  t580 = (v4803 << 0xc)
  t581 = extract<31:0>((v4824 + v4832))
  t582 = extract<63:56>(v4840)
  t583 = extract<55:48>(v4840)
  t584 = extract<47:40>(v4840)
  t585 = extract<39:32>(v4840)
  t586 = extract<31:24>((v4824 + v4832))
  t587 = extract<23:16>((v4824 + v4832))
  t588 = extract<15:8>((v4824 + v4832))
  t589 = (v4839 & v4791)
  t590 = (v4823 + v4791)
  t591 = (v4791 + v4839)
  t592 = (v4872 - v4855)
  t593 = extract<63:56>(v4884)
  t594 = extract<55:48>(v4884)
  t595 = extract<47:40>(v4884)
  t596 = extract<39:32>(v4884)
  t597 = extract<31:24>(v4883)
  t598 = extract<23:16>(v4883)
  t599 = extract<15:8>(v4883)
  t600 = (v4779 - v4831)
  t601 = (v4907 + v4855)
  t602 = (v4916 - v4863)
  t603 = (v4774 & 0x3ffffff)
  t604 = (v4779 & 0x3ffffff)
  t605 = (v4872 & 0x3ffffff)
  t606 = extract<31:24>(v4963)
  t607 = extract<23:16>(v4963)
  t608 = extract<15:8>(v4963)
  t609 = (v4883 & 0x3ffffff)
  t610 = extract<63:56>(v4981)
  t611 = extract<55:48>(v4981)
  t612 = extract<47:40>(v4981)
  t613 = extract<39:32>(v4981)
  t614 = extract<31:24>(v4980)
  t615 = extract<23:16>(v4980)
  t616 = extract<15:8>(v4980)
  t617 = extract<63:56>(v4497)
  t618 = extract<55:48>(v4497)
  t619 = extract<47:40>(v4497)
  t620 = extract<39:32>(v4497)
  t621 = extract<31:24>(v4497)
  t622 = extract<23:16>(v4497)
  t623 = extract<15:8>(v4497)
  t624 = extract<31:0>((v5012 + v5043))
  t625 = (0xc5dc3d8c | extract<31:0>(v5043))
  t626 = (0x1b2ccce - v4947)
  t627 = (v5050 + extract<31:0>(v5076))
  t628 = (v5078 & 0x3ffffff)
  t629 = (v5078 - v5053)
  t630 = (v4955 - v4947)
  t631 = extract<31:0>((v5125 + v5132))
  t632 = (0x9b1 | extract<31:0>(v5132))
  t633 = (v5139 - v5142)
  t634 = (v5097 - extract<31:0>(v5121))
  t635 = (v5159 & 0x3ffffff)
  t636 = extract<31:24>(v5172)
  t637 = extract<23:16>(v5172)
  t638 = extract<15:8>(v5172)
  t639 = (0x1dc3d8c - v5089)
  t640 = (extract<31:0>(v5043) + extract<31:0>(v5076))
  t641 = (v5213 & 0x3ffffff)
  t642 = (extract<31:0>(v5236) & extract<31:0>(v5076))
  t643 = (v5238 | extract<31:0>(v5211))
  t644 = (v5246 + v5150)
  t645 = (v5172 - v5089)
  t646 = (v5053 + extract<31:0>(v5121))
  t647 = -(v5280)
  t648 = (v5289 & 0x3ffffff)
  t649 = (extract<31:0>(v5312) & extract<31:0>(v5121))
  t650 = (v5314 | extract<31:0>(v5278))
  t651 = (v5254 - v5322)
  t652 = extract<63:56>(v5333)
  t653 = extract<55:48>(v5333)
  t654 = extract<47:40>(v5333)
  t655 = extract<39:32>(v5333)
  t656 = extract<31:24>(v5332)
  t657 = extract<23:16>(v5332)
  t658 = extract<15:8>(v5332)
  t659 = (v5481 - v5488)
  t660 = extract<63:56>(v5381)
  t661 = extract<55:48>(v5381)
  t662 = extract<47:40>(v5381)
  t663 = extract<39:32>(v5381)
  t664 = extract<31:24>(v5381)
  t665 = extract<23:16>(v5381)
  t666 = extract<15:8>(v5381)
  t667 = (v5566 - v5573)
  t668 = (v5643 - v5650)
  t669 = extract<31:0>(v5662)
  t670 = extract<31:0>(v5498)
  t671 = (((v5496 == 1) ? 0x1 : 0x0) & ((v5588 == 1) ? 0x1 : 0x0))
  t672 = zext<?>(v5681)
  t673 = (v5682 & extract<31:0>(v5662))
  t674 = extract<63:56>(v5686)
  t675 = extract<55:48>(v5686)
  t676 = extract<47:40>(v5686)
  t677 = extract<39:32>(v5686)
  t678 = extract<31:24>(v5685)
  t679 = extract<23:16>(v5685)
  t680 = extract<15:8>(v5685)
  t681 = (v4925 * v5685)
  t682 = extract<31:0>((v5709 + v5705))
  t683 = (v5711 + 0x4)
  t684 = (extract<31:0>(v5725) & 0x36642ddb)
  t685 = (v5714 & 0x3ffffff)
  t686 = extract<63:56>(v5752)
  t687 = extract<55:48>(v5752)
  t688 = extract<47:40>(v5752)
  t689 = extract<39:32>(v5752)
  t690 = extract<31:24>(v5751)
  t691 = extract<23:16>(v5751)
  t692 = extract<15:8>(v5751)
  t693 = (v4955 >> 0xe)
  t694 = (v4831 - v4839)
  t695 = (0x1fff & v5159)
  t696 = (v4839 - v4963)
  t697 = (v5159 << 0xc)
  t698 = (v5828 & 0x2000000)
  t699 = (v5799 << 0xc)
  t700 = extract<31:0>((v5742 + v5771))
  t701 = (v5856 + extract<31:0>(v5795))
  t702 = (v5859 + extract<31:0>(v5824))
  t703 = extract<31:0>((v5839 + v5854))
  t704 = extract<63:56>(v5854)
  t705 = extract<55:48>(v5854)
  t706 = extract<47:40>(v5854)
  t707 = extract<39:32>(v5854)
  t708 = extract<31:24>(v5846)
  t709 = extract<23:16>(v5846)
  t710 = extract<15:8>(v5846)
  t711 = (v5868 + v5877)
  t712 = (v5891 & 0x3ffffff)
  t713 = (v4980 - v4963)
  t714 = extract<31:0>((v5878 + v5771))
  t715 = (v5929 + extract<31:0>(v5795))
  t716 = (v5770 + extract<31:0>(v5795))
  t717 = (v5941 + v5838)
  t718 = extract<63:56>(v5933)
  t719 = extract<55:48>(v5933)
  t720 = extract<47:40>(v5933)
  t721 = extract<39:32>(v5933)
  t722 = extract<31:24>(v5932)
  t723 = extract<23:16>(v5932)
  t724 = extract<15:8>(v5932)
  t725 = (v5932 & v5741)
  t726 = (v5972 + extract<31:0>(v5927))
  t727 = (v5741 + extract<31:0>(v5824))
  t728 = (v5950 + v5989)
  t729 = (v5159 - v5846)
  t730 = (v6007 + v5980)
  t731 = (v6016 - v5998)
  t732 = (v5932 & 0x3ffffff)
  t733 = (v5891 - v5980)
  t734 = extract<63:56>(v6047)
  t735 = extract<55:48>(v6047)
  t736 = extract<47:40>(v6047)
  t737 = extract<39:32>(v6047)
  t738 = extract<31:24>(v6046)
  t739 = extract<23:16>(v6046)
  t740 = extract<15:8>(v6046)
  t741 = (v6046 & 0x3ffffff)
  t742 = (v6025 * v5685)
  t743 = (v6076 + v6046)
  t744 = (v5751 - 0x4)
  t745 = (v6081 + extract<31:0>(v6107))
  t746 = extract<63:56>(v6127)
  t747 = extract<55:48>(v6127)
  t748 = extract<47:40>(v6127)
  t749 = extract<39:32>(v6127)
  t750 = extract<31:24>(v6127)
  t751 = extract<23:16>(v6127)
  t752 = extract<15:8>(v6127)
  t753 = (extract<31:0>(v6147) & 0xa4d)
  t754 = (v5989 & 0x3ffffff)
  t755 = (extract<31:0>(v6185) & extract<31:0>(v5824))
  t756 = (v6038 - v5904)
  t757 = (extract<31:0>(v6210) | v6187)
  t758 = (v6068 - v5904)
  t759 = (v5980 & 0x3ffffff)
  t760 = (extract<31:0>(v6251) & extract<31:0>(v5927))
  t761 = (v6253 | extract<31:0>(v6235))
  t762 = (v5172 >> 0xe)
  t763 = (v5846 - v5877)
  t764 = (v6038 - v5877)
  t765 = ((extract<31:0>(v6294) + v6271) + zext<?>(v6298))
  t766 = (v5332 & 0xfff)
  t767 = (v6317 << 0xc)
  t768 = (v6325 + v6304)
  t769 = extract<63:56>(v6334)
  t770 = extract<55:48>(v6334)
  t771 = extract<47:40>(v6334)
  t772 = extract<39:32>(v6334)
  t773 = extract<31:24>(v6333)
  t774 = extract<23:16>(v6333)
  t775 = extract<15:8>(v6333)
  t776 = (v6333 & v6163)
  t777 = (v6163 + v6333)
  t778 = (v6365 + v6212)
  t779 = extract<31:0>((v6262 + v6358))
  t780 = (v6357 + v5332)
  t781 = (v6386 + v6261)
  t782 = (v6395 - v6374)
  t783 = (v6374 - v6383)
  t784 = extract<63:56>(v6414)
  t785 = extract<55:48>(v6414)
  t786 = extract<47:40>(v6414)
  t787 = extract<39:32>(v6414)
  t788 = extract<31:24>(v6413)
  t789 = extract<23:16>(v6413)
  t790 = extract<15:8>(v6413)
  t791 = (((v5658 == 1) ? 0x1 : 0x0) & ((v5496 == 1) ? 0x1 : 0x0))
  t792 = zext<?>(v6443)
  t793 = (extract<31:0>(v5590) & v6444)
  t794 = (v6447 * v6404)
  t795 = (v6455 + v6413)
  t796 = (v6109 & 0x3ffffff)
  t797 = (extract<31:0>(v6483) & extract<31:0>(v6107))
  t798 = (v6485 + v6460)
  t799 = extract<63:56>(v6784)
  t800 = extract<55:48>(v6784)
  t801 = extract<47:40>(v6784)
  t802 = extract<39:32>(v6784)
  t803 = extract<31:24>(v6784)
  t804 = extract<23:16>(v6784)
  t805 = extract<15:8>(v6784)
  t806 = (v6879 - v6886)
  t807 = (extract<31:0>(v6905) & extract<31:0>(v6826))
  t808 = extract<63:56>(v6950)
  t809 = extract<55:48>(v6950)
  t810 = extract<47:40>(v6950)
  t811 = extract<39:32>(v6950)
  t812 = extract<31:24>(v6949)
  t813 = extract<23:16>(v6949)
  t814 = extract<15:8>(v6949)
  t815 = extract<63:56>(v7371)
  t816 = extract<55:48>(v7371)
  t817 = extract<47:40>(v7371)
  t818 = extract<39:32>(v7371)
  t819 = extract<31:24>(v7371)
  t820 = extract<23:16>(v7371)
  t821 = extract<15:8>(v7371)
  t822 = extract<63:56>(v7810)
  t823 = extract<55:48>(v7810)
  t824 = extract<47:40>(v7810)
  t825 = extract<39:32>(v7810)
  t826 = extract<31:24>(v7810)
  t827 = extract<23:16>(v7810)
  t828 = extract<15:8>(v7810)
  t829 = extract<63:56>(v8712)
  t830 = extract<55:48>(v8712)
  t831 = extract<47:40>(v8712)
  t832 = extract<39:32>(v8712)
  t833 = extract<31:24>(v8712)
  t834 = extract<23:16>(v8712)
  t835 = extract<15:8>(v8712)
  t836 = extract<63:56>(v9168)
  t837 = extract<55:48>(v9168)
  t838 = extract<47:40>(v9168)
  t839 = extract<39:32>(v9168)
  t840 = extract<31:24>(v9168)
  t841 = extract<23:16>(v9168)
  t842 = extract<15:8>(v9168)
  t843 = extract<63:56>(v9158)
  t844 = extract<55:48>(v9158)
  t845 = extract<47:40>(v9158)
  t846 = extract<39:32>(v9158)
  t847 = extract<31:24>(v9158)
  t848 = extract<23:16>(v9158)
  t849 = extract<15:8>(v9158)
  t850 = extract<63:56>(v9369)
  t851 = extract<55:48>(v9369)
  t852 = extract<47:40>(v9369)
  t853 = extract<39:32>(v9369)
  t854 = extract<31:24>(v9369)
  t855 = extract<23:16>(v9369)
  t856 = extract<15:8>(v9369)
  t857 = extract<63:56>(v9457)
  t858 = extract<55:48>(v9457)
  t859 = extract<47:40>(v9457)
  t860 = extract<39:32>(v9457)
  t861 = extract<31:24>(v9457)
  t862 = extract<23:16>(v9457)
  t863 = extract<15:8>(v9457)
  t864 = extract<63:56>(v9797)
  t865 = extract<55:48>(v9797)
  t866 = extract<47:40>(v9797)
  t867 = extract<39:32>(v9797)
  t868 = extract<31:24>(v9797)
  t869 = extract<23:16>(v9797)
  t870 = extract<15:8>(v9797)
  t871 = extract<63:56>(v9965)
  t872 = extract<55:48>(v9965)
  t873 = extract<47:40>(v9965)
  t874 = extract<39:32>(v9965)
  t875 = extract<31:24>(v9965)
  t876 = extract<23:16>(v9965)
  t877 = extract<15:8>(v9965)
  t878 = extract<63:56>(v10068)
  t879 = extract<55:48>(v10068)
  t880 = extract<47:40>(v10068)
  t881 = extract<39:32>(v10068)
  t882 = extract<31:24>(v10068)
  t883 = extract<23:16>(v10068)
  t884 = extract<15:8>(v10068)
  t885 = extract<63:56>(v10159)
  t886 = extract<55:48>(v10159)
  t887 = extract<47:40>(v10159)
  t888 = extract<39:32>(v10159)
  t889 = extract<31:24>(v10159)
  t890 = extract<23:16>(v10159)
  t891 = extract<15:8>(v10159)
  t892 = extract<63:56>(v10190)
  t893 = extract<55:48>(v10190)
  t894 = extract<47:40>(v10190)
  t895 = extract<39:32>(v10190)
  t896 = extract<31:24>(v10190)
  t897 = extract<23:16>(v10190)
  t898 = extract<15:8>(v10190)
  t899 = extract<63:56>(v10421)
  t900 = extract<55:48>(v10421)
  t901 = extract<47:40>(v10421)
  t902 = extract<39:32>(v10421)
  t903 = extract<31:24>(v10421)
  t904 = extract<23:16>(v10421)
  t905 = extract<15:8>(v10421)
  t906 = extract<7:0>(v10730)
  t907 = (0x2 * extract<7:0>(v10730))
  t908 = (0x3 * extract<7:0>(v10730))
  t909 = (0x4 * extract<7:0>(v10730))
  t910 = (0x5 * extract<7:0>(v10730))
  t911 = (0x6 * extract<7:0>(v10730))
  t912 = (0x7 * extract<7:0>(v10730))
  t913 = (0x8 * extract<7:0>(v10730))
  t914 = (0x9 * extract<7:0>(v10730))
  t915 = (0xa * extract<7:0>(v10730))
  t916 = (0xb * extract<7:0>(v10730))
  t917 = (0xc * extract<7:0>(v10730))
  t918 = (0xd * extract<7:0>(v10730))
  t919 = (0xe * extract<7:0>(v10730))
  t920 = (0xf * extract<7:0>(v10730))
  t921 = (0x10 * extract<7:0>(v10730))
  t922 = (0x11 * extract<7:0>(v10730))
  t923 = (0x12 * extract<7:0>(v10730))
  t924 = (0x13 * extract<7:0>(v10730))
  t925 = (0x14 * extract<7:0>(v10730))
  t926 = (0x15 * extract<7:0>(v10730))
  t927 = (0x16 * extract<7:0>(v10730))
  t928 = (0x17 * extract<7:0>(v10730))
  t929 = (0x18 * extract<7:0>(v10730))
  t930 = (0x19 * extract<7:0>(v10730))
  t931 = (0x1a * extract<7:0>(v10730))
  t932 = (0x1b * extract<7:0>(v10730))
  t933 = (0x1c * extract<7:0>(v10730))
  t934 = (0x1d * extract<7:0>(v10730))
  t935 = (0x1e * extract<7:0>(v10730))
  t936 = (0x1f * extract<7:0>(v10730))
  t937 = (0x20 * extract<7:0>(v10730))
  t938 = (0x21 * extract<7:0>(v10730))
  t939 = (0x22 * extract<7:0>(v10730))
  t940 = (0x23 * extract<7:0>(v10730))
  t941 = (0x24 * extract<7:0>(v10730))
  t942 = (0x25 * extract<7:0>(v10730))
  t943 = (0x26 * extract<7:0>(v10730))
  t944 = (0x27 * extract<7:0>(v10730))
  t945 = (0x28 * extract<7:0>(v10730))
  t946 = (0x29 * extract<7:0>(v10730))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14153df1d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141d9447c: mov rbp, rsp
    rbp = v2770;

    // 0x141d94486: mov rdi, qword ptr [r12 + 0xa8]
    rdi = v2315;

    // 0x141d9448e: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x141d944af: mov rsi, rdi
    rsi = v2792;

    // 0x141d94503: mov r8, rcx
    r8 = v2813;

    // 0x141d945bf: add r10, rax
    r10 = v2967;

    // 0x141d945c2: mov rax, r9
    rax = v2815;

    // 0x141d945f3: sub rax, rcx
    rax = v3196;

    // 0x141d94606: add r10, rcx
    r10 = v3222;

    // 0x141d9460d: add r10, rdx
    r10 = v3230;

    // 0x141d94614: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x141d94621: mov r9, rcx
    r9 = v3261;

    // 0x141d94627: mov r10, rcx
    r10 = v3261;

    // 0x141d9462a: mov r13, rcx
    r13 = v3261;

    // 0x141d9463b: mov r14, rsi
    r14 = v3292;

    // 0x141d94649: add r14, rdx
    r14 = v3305;

    // 0x141d94653: mov rax, r8
    rax = v3317;

    // 0x141d9465a: add rax, r14
    rax = v3309;

    // 0x141d94667: mov r11, rax
    r11 = v3330;

    // 0x141d9466d: add r11, r11
    r11 = v3342;

    // 0x141d94670: add rcx, rax
    rcx = v3338;

    // 0x141d94673: mov rdi, rcx
    rdi = v3357;

    // 0x141d94676: sub rcx, r11
    rcx = v3357;

    // 0x141d94693: mov r11, rax
    r11 = v3330;

    // 0x141d946cd: mov r9, r13
    r9 = v3276;

    // 0x141d946e1: mov r8, r15
    r8 = v3384;

    // 0x141d94728: mov rax, r13
    rax = v3276;

    // 0x141d94732: mov rdx, r13
    rdx = v3276;

    // 0x141d94746: mov rsi, r14
    rsi = v3689;

    // 0x141d94754: mov r11, rcx
    r11 = v3702;

    // 0x141d94766: add r11, rdi
    r11 = v3715;

    // 0x141d94769: mov rdi, r11
    rdi = v3730;

    // 0x141d9476c: add r11, rsi
    r11 = v3695;

    // 0x141d947b0: mov r15, r8
    r15 = v3768;

    // 0x141d9482a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v3276;

    // 0x141d94859: mov rcx, r8
    rcx = v3768;

    // 0x141d94862: mov rdx, qword ptr [rbp - 0x60]
    rdx = v3750;

    // 0x141d94916: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v2673;

    // 0x141d9491d: mov rdi, qword ptr [rsi]
    rdi = v2710;

    // 0x141d94924: mov rdi, qword ptr [rsi + 8]
    rdi = v2048;

    // 0x141d9492f: mov rdi, qword ptr [rsi + 0x50]
    rdi = v2054;

    // 0x141d9493a: mov rdi, qword ptr [rsi + 0x88]
    rdi = v2058;

    // 0x141d94945: mov rdi, qword ptr [rsi + 0xc0]
    rdi = v2390;

    // 0x141d94950: mov r8, qword ptr [rsi + 0xf8]
    r8 = v2053;

    // 0x141d9495e: mov r8, qword ptr [rsi + 0x100]
    r8 = v2055;

    // 0x141d9496c: mov r12, qword ptr [rsi + 0x120]
    r12 = v2057;

    // 0x141d94973: mov r11, qword ptr [rsi + 0x158]
    r11 = v2059;

    // 0x141d9497e: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v3276;

    // 0x141d9498c: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2865;

    // 0x141d949a4: btr r10, 0x3f
    r10 = v4304;

    // 0x141d949a9: or r10, rax
    r10 = v4555;

    // 0x141d949b3: mov rax, qword ptr [rbp - 0xd0]
    rax = v2946;

    // 0x141d949ba: mov rsi, qword ptr [rbp - 0x10]
    rsi = v2907;

    // 0x141d949c2: mov rax, qword ptr [rsi + r9]
    rax = v4575;

    // 0x141d949c6: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v3633;

    // 0x141d949d8: sub rax, r10
    rax = v4606;

    // 0x141d949db: add r10, rdx
    r10 = v4592;

    // 0x141d949de: mov rsi, qword ptr [rbp - 0x20]
    rsi = v2813;

    // 0x141d949e6: add rax, r10
    rax = v4622;

    // 0x141d949f3: mov rdx, qword ptr [rbp - 0x58]
    rdx = v3242;

    // 0x141d94a05: mov rdx, qword ptr [rbp - 0x40]
    rdx = v2794;

    // 0x141d94a3f: mov rax, rdx
    rax = v4707;

    // 0x141d94a42: mov r10, rdx
    r10 = v4707;

    // 0x141d94a4c: sub rax, rcx
    rax = v4734;

    // 0x141d94a4f: add rcx, r9
    rcx = v4514;

    // 0x141d94a56: mov r9, qword ptr [rax + rcx]
    r9 = v4575;

    // 0x141d94a5d: or eax, r12d
    rax = t1;

    // 0x141d94a60: lea r15d, [r9 + r12]
    r15 = t2;

    // 0x141d94a64: mov ecx, r15d
    rcx = t2;

    // 0x141d94a67: sub r15d, eax
    r15 = t3;

    // 0x141d94a6a: mov edx, r11d
    rdx = t4;

    // 0x141d94a6d: and edx, r10d
    rdx = t5;

    // 0x141d94a75: mov r13d, r15d
    r13 = t3;

    // 0x141d94a78: and r13d, eax
    r13 = t6;

    // 0x141d94a7b: mov eax, r15d
    rax = t3;

    // 0x141d94a7e: shl eax, 0xc
    rax = t7;

    // 0x141d94a86: and eax, esi
    rax = t8;

    // 0x141d94a88: shl r13d, 0xc
    r13 = t9;

    // 0x141d94a8c: lea r8d, [rax + r13]
    r8 = t10;

    // 0x141d94a97: mov esi, r8d
    rsi = t10;

    // 0x141d94a9a: and esi, edx
    rsi = t11;

    // 0x141d94a9c: add eax, edx
    rax = t12;

    // 0x141d94a9e: add edx, r8d
    rdx = t13;

    // 0x141d94aa1: mov ebx, edx
    rbx = t13;

    // 0x141d94aa3: sub edx, esi
    rdx = t14;

    // 0x141d94aa5: mov r8, rdx
    r8 = v4884;

    // 0x141d94aac: mov r10d, r15d
    r10 = t3;

    // 0x141d94aaf: sub r15d, r13d
    r15 = t15;

    // 0x141d94ab2: add r15d, esi
    r15 = t16;

    // 0x141d94ab5: sub r15d, eax
    r15 = t17;

    // 0x141d94abe: mov rsi, r9
    rsi = v4762;

    // 0x141d94ac6: and ecx, r11d
    rcx = t18;

    // 0x141d94ac9: and r10d, r11d
    r10 = t19;

    // 0x141d94acc: and ebx, r11d
    rbx = t20;

    // 0x141d94ad5: mov eax, r8d
    rax = t14;

    // 0x141d94ad8: and eax, r11d
    rax = t21;

    // 0x141d94adf: mov rax, r9
    rax = v4762;

    // 0x141d94af8: mov r11, r12
    r11 = v4497;

    // 0x141d94b02: shr r11, 0x1a
    r11 = t22;

    // 0x141d94b06: lea edi, [rax + r11]
    rdi = t23;

    // 0x141d94b0a: or eax, r11d
    rax = t24;

    // 0x141d94b11: seta bl
    rbx = t25;

    // 0x141d94b14: add edi, ebx
    rdi = t26;

    // 0x141d94b16: mov r14d, edi
    r14 = t26;

    // 0x141d94b19: and r14d, esi
    r14 = t27;

    // 0x141d94b1c: sub edi, eax
    rdi = t28;

    // 0x141d94b23: seta sil
    rsi = t29;

    // 0x141d94b27: mov rcx, r9
    rcx = v4762;

    // 0x141d94b2e: shr r12, 0x34
    r12 = t30;

    // 0x141d94b32: lea edx, [rcx + r12]
    rdx = t31;

    // 0x141d94b36: or ecx, r12d
    rcx = t32;

    // 0x141d94b39: sub edx, ecx
    rdx = t33;

    // 0x141d94b3b: sub edi, esi
    rdi = t34;

    // 0x141d94b3d: mov ecx, edi
    rcx = t34;

    // 0x141d94b45: and ecx, r9d
    rcx = t35;

    // 0x141d94b4b: mov r9, rdi
    r9 = v5160;

    // 0x141d94b4e: shl r9, 0x1a
    r9 = t36;

    // 0x141d94b58: seta r12b
    r12 = t37;

    // 0x141d94b5c: add r11d, ebx
    r11 = t38;

    // 0x141d94b69: sete r8b
    r8 = t39;

    // 0x141d94b6d: and r8d, ebx
    r8 = t40;

    // 0x141d94b70: or r8d, r12d
    r8 = t41;

    // 0x141d94b73: add r8d, edx
    r8 = t42;

    // 0x141d94b7b: seta dl
    rdx = t43;

    // 0x141d94b7e: add eax, esi
    rax = t44;

    // 0x141d94b80: neg eax
    rax = t45;

    // 0x141d94b89: sete bl
    rbx = t46;

    // 0x141d94b8c: and ebx, esi
    rbx = t47;

    // 0x141d94b8e: or ebx, edx
    rbx = t48;

    // 0x141d94b90: mov rax, r8
    rax = v5255;

    // 0x141d94b93: sub eax, ebx
    rax = t49;

    // 0x141d94b99: lea rcx, [r10 + r9]
    rcx = t50;

    // 0x141d94b9d: shl rax, 0x34
    rax = t51;

    // 0x141d94bab: and rcx, rdx
    rcx = t52;

    // 0x141d94bae: or rcx, rax
    rcx = t53;

    // 0x141d94bbb: mov rbx, rcx
    rbx = v5370;

    // 0x141d94bbe: mov r8, rcx
    r8 = v5370;

    // 0x141d94bc1: xor rbx, r11
    rbx = t54;

    // 0x141d94bc4: imul rbx, r11
    rbx = t55;

    // 0x141d94bc8: mov rcx, rbx
    rcx = v5390;

    // 0x141d94bcb: shr rcx, 0x3c
    rcx = t56;

    // 0x141d94bcf: mov rdx, rbx
    rdx = v5390;

    // 0x141d94bd2: shr rdx, 0x20
    rdx = t57;

    // 0x141d94bd6: shr rdx, cl
    rdx = t58;

    // 0x141d94be3: mov r14, r8
    r14 = v5381;

    // 0x141d94be6: xor r14, rsi
    r14 = t59;

    // 0x141d94be9: imul r14, rsi
    r14 = t60;

    // 0x141d94bed: mov rcx, r14
    rcx = v5430;

    // 0x141d94bf0: shr rcx, 0x3c
    rcx = t61;

    // 0x141d94bf4: mov rax, r14
    rax = v5430;

    // 0x141d94bf7: shr rax, 0x20
    rax = t62;

    // 0x141d94bfb: shr rax, cl
    rax = t63;

    // 0x141d94bfe: xor rdx, rbx
    rdx = t64;

    // 0x141d94c01: imul rdx, r11
    rdx = t65;

    // 0x141d94c05: xor rax, r14
    rax = t66;

    // 0x141d94c08: imul rax, rsi
    rax = t67;

    // 0x141d94c0c: xor rdx, rax
    rdx = t68;

    // 0x141d94c1c: sete bl
    rbx = t69;

    // 0x141d94c36: mov rsi, r8
    rsi = v5381;

    // 0x141d94c39: xor rsi, rdx
    rsi = t70;

    // 0x141d94c3c: imul rsi, rdx
    rsi = t71;

    // 0x141d94c40: mov rcx, rsi
    rcx = v5526;

    // 0x141d94c43: shr rcx, 0x3c
    rcx = t72;

    // 0x141d94c47: mov r11, rsi
    r11 = v5526;

    // 0x141d94c4a: shr r11, 0x20
    r11 = t73;

    // 0x141d94c4e: shr r11, cl
    r11 = t74;

    // 0x141d94c51: xor r11, rsi
    r11 = t75;

    // 0x141d94c54: imul r11, rdx
    r11 = t76;

    // 0x141d94c58: xor r11, rax
    r11 = t77;

    // 0x141d94c6b: sete r14b
    r14 = t78;

    // 0x141d94c79: mov rsi, r8
    rsi = v5381;

    // 0x141d94c7c: xor rsi, rdx
    rsi = t79;

    // 0x141d94c7f: imul rsi, rdx
    rsi = t80;

    // 0x141d94c83: mov rcx, rsi
    rcx = v5603;

    // 0x141d94c86: shr rcx, 0x3c
    rcx = t81;

    // 0x141d94c8a: mov r11, rsi
    r11 = v5603;

    // 0x141d94c8d: shr r11, 0x20
    r11 = t82;

    // 0x141d94c91: shr r11, cl
    r11 = t83;

    // 0x141d94c94: xor r11, rsi
    r11 = t84;

    // 0x141d94c97: imul r11, rdx
    r11 = t85;

    // 0x141d94c9b: xor r11, rax
    r11 = t86;

    // 0x141d94cb0: sete cl
    rcx = t87;

    // 0x141d94cb6: mov eax, ebx
    rax = t88;

    // 0x141d94cb8: and al, r14b
    rax = t89;

    // 0x141d94cbb: movzx eax, al
    rax = t90;

    // 0x141d94cbe: and eax, ecx
    rax = t91;

    // 0x141d94cc4: imul r15d, eax
    r15 = t92;

    // 0x141d94cc8: mov rax, qword ptr [rbp - 8]
    rax = v4884;

    // 0x141d94ccc: lea ecx, [rax + r15]
    rcx = t93;

    // 0x141d94cd0: add ecx, 4
    rcx = t94;

    // 0x141d94cd3: mov r8, qword ptr [rbp - 0x30]
    r8 = v4499;

    // 0x141d94cd7: shr r8, 0x1a
    r8 = t95;

    // 0x141d94cdb: mov rax, qword ptr [rbp - 0x10]
    rax = v4707;

    // 0x141d94ce3: and r8d, eax
    r8 = t96;

    // 0x141d94cec: and ecx, r11d
    rcx = t97;

    // 0x141d94cf3: shr r10d, 0xe
    r10 = t98;

    // 0x141d94cf9: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v4840;

    // 0x141d94d03: seta al
    rax = t99;

    // 0x141d94d0b: and edx, edi
    rdx = t100;

    // 0x141d94d10: mov ebx, dword ptr [rbp - 0x90]
    rbx = t20;

    // 0x141d94d18: seta r15b
    r15 = t101;

    // 0x141d94d1c: mov ecx, edi
    rcx = t34;

    // 0x141d94d1e: shl ecx, 0xc
    rcx = t102;

    // 0x141d94d26: and ecx, esi
    rcx = t103;

    // 0x141d94d28: shl edx, 0xc
    rdx = t104;

    // 0x141d94d2b: mov rsi, rdx
    rsi = v5847;

    // 0x141d94d2e: lea edx, [r8 + r10]
    rdx = t105;

    // 0x141d94d32: add edx, eax
    rdx = t106;

    // 0x141d94d34: add edx, r15d
    rdx = t107;

    // 0x141d94d37: lea r12d, [rcx + rsi]
    r12 = t108;

    // 0x141d94d3f: add edx, r12d
    rdx = t109;

    // 0x141d94d42: mov r9d, edx
    r9 = t109;

    // 0x141d94d45: mov r13, rdx
    r13 = v5892;

    // 0x141d94d48: and r9d, r11d
    r9 = t110;

    // 0x141d94d51: seta r11b
    r11 = t111;

    // 0x141d94d55: lea edx, [r12 + r10]
    rdx = t112;

    // 0x141d94d59: add edx, eax
    rdx = t113;

    // 0x141d94d5b: add r10d, eax
    r10 = t114;

    // 0x141d94d5e: add r10d, ecx
    r10 = t115;

    // 0x141d94d68: mov eax, edx
    rax = t113;

    // 0x141d94d6a: and eax, r8d
    rax = t116;

    // 0x141d94d6d: add eax, r11d
    rax = t117;

    // 0x141d94d70: add r8d, r15d
    r8 = t118;

    // 0x141d94d73: add r10d, r8d
    r10 = t119;

    // 0x141d94d76: sub edi, esi
    rdi = t120;

    // 0x141d94d78: add edi, eax
    rdi = t121;

    // 0x141d94d7a: sub edi, r10d
    rdi = t122;

    // 0x141d94d7d: mov esi, edx
    rsi = t113;

    // 0x141d94d84: and esi, edx
    rsi = t123;

    // 0x141d94d86: sub r13d, eax
    r13 = t124;

    // 0x141d94d90: mov ecx, r13d
    rcx = t124;

    // 0x141d94d93: and ecx, edx
    rcx = t125;

    // 0x141d94d95: imul edi, dword ptr [rbp - 0x50]
    rdi = t126;

    // 0x141d94d99: add edi, r13d
    rdi = t127;

    // 0x141d94d9f: mov rdx, qword ptr [rbp - 8]
    rdx = v5752;

    // 0x141d94da6: setb r10b
    r10 = t128;

    // 0x141d94daa: add edi, r10d
    rdi = t129;

    // 0x141d94dad: mov r13, rdi
    r13 = v6110;

    // 0x141d94db0: shl r13, 0x1a
    r13 = t130;

    // 0x141d94db4: or rdx, r13
    rdx = t131;

    // 0x141d94dbb: mov rdx, qword ptr [rbp - 0x30]
    rdx = v4499;

    // 0x141d94dbf: shr rdx, 0x34
    rdx = t132;

    // 0x141d94dc3: mov r13, qword ptr [rbp - 0x10]
    r13 = v4707;

    // 0x141d94dcb: and edx, r13d
    rdx = t133;

    // 0x141d94dd8: sete r13b
    r13 = t134;

    // 0x141d94ddc: and r13d, r15d
    r13 = t135;

    // 0x141d94de5: seta r8b
    r8 = t136;

    // 0x141d94de9: or r8d, r13d
    r8 = t137;

    // 0x141d94df2: seta r15b
    r15 = t138;

    // 0x141d94dfd: sete cl
    rcx = t139;

    // 0x141d94e00: and ecx, r11d
    rcx = t140;

    // 0x141d94e03: or ecx, r15d
    rcx = t141;

    // 0x141d94e06: mov ebx, dword ptr [rbp - 0x18]
    rbx = t35;

    // 0x141d94e09: shr ebx, 0xe
    rbx = t142;

    // 0x141d94e12: seta al
    rax = t143;

    // 0x141d94e18: adc eax, ebx
    rax = t144;

    // 0x141d94e1a: mov rbx, qword ptr [rbp - 0x48]
    rbx = v5333;

    // 0x141d94e1e: mov r11d, ebx
    r11 = t49;

    // 0x141d94e21: and r11d, 0xfff
    r11 = t145;

    // 0x141d94e28: shl r11d, 0xc
    r11 = t146;

    // 0x141d94e2c: add r11d, eax
    r11 = t147;

    // 0x141d94e36: mov eax, r11d
    rax = t147;

    // 0x141d94e39: mov rsi, rdx
    rsi = v6164;

    // 0x141d94e3c: and eax, esi
    rax = t148;

    // 0x141d94e3e: add esi, r11d
    rsi = t149;

    // 0x141d94e41: add esi, r8d
    rsi = t150;

    // 0x141d94e44: lea edx, [rcx + rax]
    rdx = t151;

    // 0x141d94e47: add eax, ebx
    rax = t152;

    // 0x141d94e49: add eax, ecx
    rax = t153;

    // 0x141d94e4b: sub eax, esi
    rax = t154;

    // 0x141d94e4d: sub esi, edx
    rsi = t155;

    // 0x141d94e53: mov ecx, dword ptr [rbp - 0x78]
    rcx = t156;

    // 0x141d94e56: and cl, byte ptr [rbp - 0x88]
    rcx = t157;

    // 0x141d94e5c: movzx ecx, cl
    rcx = t158;

    // 0x141d94e5f: and r14d, ecx
    r14 = t159;

    // 0x141d94e62: imul r14d, eax
    r14 = t160;

    // 0x141d94e66: add r14d, esi
    r14 = t161;

    // 0x141d94e71: sete al
    rax = t162;

    // 0x141d94e74: and eax, r10d
    rax = t163;

    // 0x141d94e77: add eax, r14d
    rax = t164;

    // 0x141d94e7a: shl rax, 0x34
    rax = t165;

    // 0x141d94e88: mov r12, qword ptr [rbp - 8]
    r12 = v6127;

    // 0x141d94e8c: and r12, rcx
    r12 = t166;

    // 0x141d94e96: sub r12, r13
    r12 = t167;

    // 0x141d94e99: add r12, rax
    r12 = t168;

    // 0x141d94ea6: mov r8, qword ptr [rbp - 0x30]
    r8 = v4499;

    // 0x141d94eaa: mov rdx, r8
    rdx = v6540;

    // 0x141d94ead: xor rdx, rax
    rdx = t169;

    // 0x141d94eb0: imul rdx, rax
    rdx = t170;

    // 0x141d94eb4: mov rcx, rdx
    rcx = v6551;

    // 0x141d94eb7: shr rcx, 0x3c
    rcx = t171;

    // 0x141d94ebb: mov rsi, rdx
    rsi = v6551;

    // 0x141d94ebe: shr rsi, 0x20
    rsi = t172;

    // 0x141d94ec2: shr rsi, cl
    rsi = t173;

    // 0x141d94ec5: xor rsi, rdx
    rsi = t174;

    // 0x141d94ec8: mov r9, rsi
    r9 = v6580;

    // 0x141d94ed5: mov rdi, r8
    rdi = v6540;

    // 0x141d94ed8: xor rdi, rsi
    rdi = t175;

    // 0x141d94edb: imul rdi, rsi
    rdi = t176;

    // 0x141d94edf: mov rcx, rdi
    rcx = v6600;

    // 0x141d94ee2: shr rcx, 0x3c
    rcx = t177;

    // 0x141d94ee6: mov rdx, rdi
    rdx = v6600;

    // 0x141d94ee9: shr rdx, 0x20
    rdx = t178;

    // 0x141d94eed: shr rdx, cl
    rdx = t179;

    // 0x141d94ef0: imul r9, rax
    r9 = t180;

    // 0x141d94ef4: xor rdx, rdi
    rdx = t181;

    // 0x141d94ef7: imul rdx, rsi
    rdx = t182;

    // 0x141d94f05: mov rsi, r8
    rsi = v6540;

    // 0x141d94f08: mov r10, r8
    r10 = v6540;

    // 0x141d94f0b: xor rsi, rax
    rsi = t183;

    // 0x141d94f0e: imul rsi, rax
    rsi = t184;

    // 0x141d94f12: mov rcx, rsi
    rcx = v6657;

    // 0x141d94f15: shr rcx, 0x3c
    rcx = t185;

    // 0x141d94f19: mov r8, rsi
    r8 = v6657;

    // 0x141d94f1c: shr r8, 0x20
    r8 = t186;

    // 0x141d94f20: shr r8, cl
    r8 = t187;

    // 0x141d94f23: xor r8, rsi
    r8 = t188;

    // 0x141d94f26: imul r8, rax
    r8 = t189;

    // 0x141d94f2a: xor r8, rdx
    r8 = t190;

    // 0x141d94f37: xor rdi, r8
    rdi = t191;

    // 0x141d94f44: mov rsi, r10
    rsi = v6648;

    // 0x141d94f47: xor rsi, rax
    rsi = t192;

    // 0x141d94f4a: imul rsi, rax
    rsi = t193;

    // 0x141d94f4e: mov rcx, rsi
    rcx = v6724;

    // 0x141d94f51: shr rcx, 0x3c
    rcx = t194;

    // 0x141d94f55: mov r8, rsi
    r8 = v6724;

    // 0x141d94f58: shr r8, 0x20
    r8 = t195;

    // 0x141d94f5c: shr r8, cl
    r8 = t196;

    // 0x141d94f5f: xor r8, rsi
    r8 = t197;

    // 0x141d94f62: imul r8, rax
    r8 = t198;

    // 0x141d94f66: xor r8, rdx
    r8 = t199;

    // 0x141d94f73: xor rcx, r8
    rcx = t200;

    // 0x141d94f7b: xor r9, rdx
    r9 = t201;

    // 0x141d94f8f: add rax, r9
    rax = t202;

    // 0x141d94f94: or rcx, rdi
    rcx = t203;

    // 0x141d94f97: sete sil
    rsi = t204;

    // 0x141d94fa5: mov r8, r10
    r8 = v6648;

    // 0x141d94fa8: xor r8, rdi
    r8 = t205;

    // 0x141d94fab: imul r8, rdi
    r8 = t206;

    // 0x141d94faf: mov rcx, r8
    rcx = v6839;

    // 0x141d94fb2: shr rcx, 0x3c
    rcx = t207;

    // 0x141d94fb6: mov r9, r8
    r9 = v6839;

    // 0x141d94fb9: shr r9, 0x20
    r9 = t208;

    // 0x141d94fbd: shr r9, cl
    r9 = t209;

    // 0x141d94fc0: xor r9, r8
    r9 = t210;

    // 0x141d94fc3: imul r9, rdi
    r9 = t211;

    // 0x141d94fc7: xor r9, rdx
    r9 = t212;

    // 0x141d94fd9: sete dl
    rdx = t213;

    // 0x141d94fdc: mov r9, rdx
    r9 = v6903;

    // 0x141d94fe9: mov r14, qword ptr [rbp - 0x70]
    r14 = v4445;

    // 0x141d94fed: mov rdi, r14
    rdi = v6909;

    // 0x141d94ff0: xor rdi, rdx
    rdi = t214;

    // 0x141d94ff3: imul rdi, rdx
    rdi = t215;

    // 0x141d94ff7: mov rcx, rdi
    rcx = v6920;

    // 0x141d94ffa: shr rcx, 0x3c
    rcx = t216;

    // 0x141d94ffe: mov r8, rdi
    r8 = v6920;

    // 0x141d95001: shr r8, 0x20
    r8 = t217;

    // 0x141d95005: shr r8, cl
    r8 = t218;

    // 0x141d95008: and r9d, esi
    r9 = t219;

    // 0x141d9500f: xor r8, rdi
    r8 = t220;

    // 0x141d95012: imul r8, rdx
    r8 = t221;

    // 0x141d95020: mov rdi, r14
    rdi = v6909;

    // 0x141d95023: xor rdi, rsi
    rdi = t222;

    // 0x141d95026: imul rdi, rsi
    rdi = t223;

    // 0x141d9502a: mov rcx, rdi
    rcx = v6990;

    // 0x141d9502d: shr rcx, 0x3c
    rcx = t224;

    // 0x141d95031: mov rdx, rdi
    rdx = v6990;

    // 0x141d95034: shr rdx, 0x20
    rdx = t225;

    // 0x141d95038: shr rdx, cl
    rdx = t226;

    // 0x141d9503b: xor rdx, rdi
    rdx = t227;

    // 0x141d9503e: imul rdx, rsi
    rdx = t228;

    // 0x141d95042: imul rax, r9
    rax = t229;

    // 0x141d95046: mov r15, qword ptr [rbp - 0x40]
    r15 = v2794;

    // 0x141d9504d: mov rbx, qword ptr [rbp - 0x28]
    rbx = v3021;

    // 0x141d95061: sub rsi, rax
    rsi = t230;

    // 0x141d95068: xor r8, rdx
    r8 = t231;

    // 0x141d95077: xor rdi, r8
    rdi = t232;

    // 0x141d9507a: setne cl
    rcx = t233;

    // 0x141d9508e: mov r9, r14
    r9 = v6909;

    // 0x141d95091: xor r9, r8
    r9 = t234;

    // 0x141d95094: imul r9, r8
    r9 = t235;

    // 0x141d95098: mov rcx, r9
    rcx = v7119;

    // 0x141d9509b: shr rcx, 0x3c
    rcx = t236;

    // 0x141d9509f: mov r10, r9
    r10 = v7119;

    // 0x141d950a2: shr r10, 0x20
    r10 = t237;

    // 0x141d950a6: shr r10, cl
    r10 = t238;

    // 0x141d950a9: xor r10, r9
    r10 = t239;

    // 0x141d950ac: imul r10, r8
    r10 = t240;

    // 0x141d950b0: xor r10, rdx
    r10 = t241;

    // 0x141d950bf: xor r8, r10
    r8 = t242;

    // 0x141d950c2: setne cl
    rcx = t243;

    // 0x141d950d6: mov r10, r14
    r10 = v6909;

    // 0x141d950d9: xor r10, r9
    r10 = t244;

    // 0x141d950dc: imul r10, r9
    r10 = t245;

    // 0x141d950e0: mov rcx, r10
    rcx = v7206;

    // 0x141d950e3: shr rcx, 0x3c
    rcx = t246;

    // 0x141d950e7: mov r11, r10
    r11 = v7206;

    // 0x141d950ea: shr r11, 0x20
    r11 = t247;

    // 0x141d950ee: shr r11, cl
    r11 = t248;

    // 0x141d950f1: xor r11, r10
    r11 = t249;

    // 0x141d950f4: imul r11, r9
    r11 = t250;

    // 0x141d950f8: xor r11, rdx
    r11 = t251;

    // 0x141d95108: xor rcx, r11
    rcx = t252;

    // 0x141d9510b: setne r9b
    r9 = t253;

    // 0x141d95116: or r8, rdi
    r8 = t254;

    // 0x141d95119: or r8, rcx
    r8 = t255;

    // 0x141d95121: sete cl
    rcx = t256;

    // 0x141d95126: mov r9, rcx
    r9 = v7300;

    // 0x141d95137: mov r8, r14
    r8 = v6909;

    // 0x141d9513a: xor r8, rdi
    r8 = t257;

    // 0x141d9513d: imul r8, rdi
    r8 = t258;

    // 0x141d95141: mov rcx, r8
    rcx = v7331;

    // 0x141d95144: shr rcx, 0x3c
    rcx = t259;

    // 0x141d95148: mov r10, r8
    r10 = v7331;

    // 0x141d9514b: shr r10, 0x20
    r10 = t260;

    // 0x141d9514f: shr r10, cl
    r10 = t261;

    // 0x141d95152: xor r10, r8
    r10 = t262;

    // 0x141d95155: imul r10, rdi
    r10 = t263;

    // 0x141d95159: xor r10, rdx
    r10 = t264;

    // 0x141d95160: add rsi, rax
    rsi = v7030;

    // 0x141d95163: mov rax, r10
    rax = v7371;

    // 0x141d95166: sub rax, rsi
    rax = t265;

    // 0x141d95173: add rdi, rax
    rdi = t266;

    // 0x141d95180: mov r8, r14
    r8 = v6909;

    // 0x141d95183: xor r8, rdx
    r8 = t267;

    // 0x141d95186: imul r8, rdx
    r8 = t268;

    // 0x141d9518a: mov rcx, r8
    rcx = v7428;

    // 0x141d9518d: shr rcx, 0x3c
    rcx = t269;

    // 0x141d95191: mov rax, r8
    rax = v7428;

    // 0x141d95194: shr rax, 0x20
    rax = t270;

    // 0x141d95198: shr rax, cl
    rax = t271;

    // 0x141d9519f: add rdi, rsi
    rdi = v7389;

    // 0x141d951a2: xor rax, r8
    rax = t272;

    // 0x141d951a5: imul rax, rdx
    rax = t273;

    // 0x141d951b3: mov r8, r14
    r8 = v6909;

    // 0x141d951b6: xor r8, rsi
    r8 = t274;

    // 0x141d951b9: imul r8, rsi
    r8 = t275;

    // 0x141d951bd: mov rcx, r8
    rcx = v7491;

    // 0x141d951c0: shr rcx, 0x3c
    rcx = t276;

    // 0x141d951c4: mov rdx, r8
    rdx = v7491;

    // 0x141d951c7: shr rdx, 0x20
    rdx = t277;

    // 0x141d951cb: shr rdx, cl
    rdx = t278;

    // 0x141d951ce: xor rdx, r8
    rdx = t279;

    // 0x141d951d1: imul rdx, rsi
    rdx = t280;

    // 0x141d951d5: xor rdx, rax
    rdx = t281;

    // 0x141d951e2: mov r8, r14
    r8 = v6909;

    // 0x141d951e5: xor r8, rsi
    r8 = t282;

    // 0x141d951e8: imul r8, rsi
    r8 = t283;

    // 0x141d951ec: mov rcx, r8
    rcx = v7549;

    // 0x141d951ef: shr rcx, 0x3c
    rcx = t284;

    // 0x141d951f3: mov r9, r8
    r9 = v7549;

    // 0x141d951f6: shr r9, 0x20
    r9 = t285;

    // 0x141d951fa: shr r9, cl
    r9 = t286;

    // 0x141d95207: xor rcx, rdx
    rcx = t287;

    // 0x141d9520a: xor r9, r8
    r9 = t288;

    // 0x141d9520d: imul r9, rsi
    r9 = t289;

    // 0x141d95211: xor r9, rax
    r9 = t290;

    // 0x141d9521e: xor rdx, r9
    rdx = t291;

    // 0x141d95221: or rdx, rcx
    rdx = t292;

    // 0x141d9522e: mov r8, r14
    r8 = v6909;

    // 0x141d95231: xor r8, rsi
    r8 = t293;

    // 0x141d95234: imul r8, rsi
    r8 = t294;

    // 0x141d95238: mov rcx, r8
    rcx = v7632;

    // 0x141d9523b: shr rcx, 0x3c
    rcx = t295;

    // 0x141d9523f: mov r9, r8
    r9 = v7632;

    // 0x141d95242: shr r9, 0x20
    r9 = t296;

    // 0x141d95246: shr r9, cl
    r9 = t297;

    // 0x141d95249: xor r9, r8
    r9 = t298;

    // 0x141d9524c: imul r9, rsi
    r9 = t299;

    // 0x141d95250: xor r9, rax
    r9 = t300;

    // 0x141d9525d: xor rcx, r9
    rcx = t301;

    // 0x141d95260: mov r8, qword ptr [rbp - 0x38]
    r8 = v3123;

    // 0x141d95274: sub rbx, rdi
    rbx = t302;

    // 0x141d95283: or rcx, rdx
    rcx = t303;

    // 0x141d9528f: sete cl
    rcx = t304;

    // 0x141d95295: mov r11, rcx
    r11 = v7739;

    // 0x141d952a6: mov rsi, r14
    rsi = v6909;

    // 0x141d952a9: xor rsi, rdx
    rsi = t305;

    // 0x141d952ac: imul rsi, rdx
    rsi = t306;

    // 0x141d952b0: mov rcx, rsi
    rcx = v7770;

    // 0x141d952b3: shr rcx, 0x3c
    rcx = t307;

    // 0x141d952b7: mov r8, rsi
    r8 = v7770;

    // 0x141d952ba: shr r8, 0x20
    r8 = t308;

    // 0x141d952be: shr r8, cl
    r8 = t309;

    // 0x141d952c1: xor r8, rsi
    r8 = t310;

    // 0x141d952c4: imul r8, rdx
    r8 = t311;

    // 0x141d952c8: xor r8, rax
    r8 = t312;

    // 0x141d952cf: mov rax, r8
    rax = v7810;

    // 0x141d952d2: sub rax, rdi
    rax = t313;

    // 0x141d952d5: sub rax, rbx
    rax = v7830;

    // 0x141d952e2: add r15, rax
    r15 = t314;

    // 0x141d952e8: mov r12, r9
    r12 = v7733;

    // 0x141d952f9: mov r9, rax
    r9 = v7856;

    // 0x141d95303: mov rcx, r9
    rcx = v7882;

    // 0x141d9530a: mov rsi, r9
    rsi = v7882;

    // 0x141d95311: shr rsi, cl
    rsi = v7897;

    // 0x141d9531e: mov r14, rax
    r14 = v7856;

    // 0x141d95328: mov rcx, r14
    rcx = v7922;

    // 0x141d9532f: mov rdx, r14
    rdx = v7922;

    // 0x141d95361: mov r8, rax
    r8 = v7856;

    // 0x141d9536b: mov rcx, r8
    rcx = v8000;

    // 0x141d95372: mov r10, r8
    r10 = v8000;

    // 0x141d953a7: mov rcx, rax
    rcx = v8072;

    // 0x141d953ae: mov r9, rax
    r9 = v8072;

    // 0x141d953d3: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2813;

    // 0x141d953e5: lea r9, [rdi + rdx]
    r9 = v7461;

    // 0x141d953f3: sub r11, r9
    r11 = t315;

    // 0x141d95419: add r9, r11
    r9 = v8154;

    // 0x141d95426: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4432;

    // 0x141d9542d: mov r10, rdx
    r10 = v8227;

    // 0x141d95430: xor r10, r8
    r10 = t316;

    // 0x141d95433: imul r10, r8
    r10 = t317;

    // 0x141d95437: mov rcx, r10
    rcx = v8238;

    // 0x141d9543a: shr rcx, 0x3c
    rcx = t318;

    // 0x141d9543e: mov rax, r10
    rax = v8238;

    // 0x141d95441: shr rax, 0x20
    rax = t319;

    // 0x141d95445: shr rax, cl
    rax = t320;

    // 0x141d95452: sub rsi, r9
    rsi = t321;

    // 0x141d95455: xor rax, r10
    rax = t322;

    // 0x141d95458: imul rax, r8
    rax = t323;

    // 0x141d95466: mov r10, rdx
    r10 = v8227;

    // 0x141d95469: xor r10, r9
    r10 = t324;

    // 0x141d9546c: imul r10, r9
    r10 = t325;

    // 0x141d95470: mov rcx, r10
    rcx = v8299;

    // 0x141d95473: shr rcx, 0x3c
    rcx = t326;

    // 0x141d95477: mov r8, r10
    r8 = v8299;

    // 0x141d9547a: shr r8, 0x20
    r8 = t327;

    // 0x141d9547e: shr r8, cl
    r8 = t328;

    // 0x141d95481: xor r8, r10
    r8 = t329;

    // 0x141d95484: imul r8, r9
    r8 = t330;

    // 0x141d95488: xor r8, rax
    r8 = t331;

    // 0x141d95495: mov r10, rdx
    r10 = v8227;

    // 0x141d95498: xor r10, r9
    r10 = t332;

    // 0x141d9549b: imul r10, r9
    r10 = t333;

    // 0x141d9549f: mov rcx, r10
    rcx = v8357;

    // 0x141d954a2: shr rcx, 0x3c
    rcx = t334;

    // 0x141d954a6: mov r14, r10
    r14 = v8357;

    // 0x141d954a9: shr r14, 0x20
    r14 = t335;

    // 0x141d954ad: shr r14, cl
    r14 = t336;

    // 0x141d954ba: xor rcx, r8
    rcx = t337;

    // 0x141d954bd: xor r14, r10
    r14 = t338;

    // 0x141d954c0: imul r14, r9
    r14 = t339;

    // 0x141d954c4: xor r14, rax
    r14 = t340;

    // 0x141d954d1: xor r8, r14
    r8 = t341;

    // 0x141d954d4: or r8, rcx
    r8 = t342;

    // 0x141d954e1: mov r10, rdx
    r10 = v8227;

    // 0x141d954e4: xor r10, r9
    r10 = t343;

    // 0x141d954e7: imul r10, r9
    r10 = t344;

    // 0x141d954eb: mov rcx, r10
    rcx = v8440;

    // 0x141d954ee: shr rcx, 0x3c
    rcx = t345;

    // 0x141d954f2: mov r14, r10
    r14 = v8440;

    // 0x141d954f5: shr r14, 0x20
    r14 = t346;

    // 0x141d954f9: shr r14, cl
    r14 = t347;

    // 0x141d954fc: xor r14, r10
    r14 = t348;

    // 0x141d954ff: imul r14, r9
    r14 = t349;

    // 0x141d95503: xor r14, rax
    r14 = t350;

    // 0x141d95510: xor rcx, r14
    rcx = t351;

    // 0x141d95516: mov r9, qword ptr [rbp - 0x20]
    r9 = v2813;

    // 0x141d95528: or rcx, r8
    rcx = t352;

    // 0x141d95530: sete cl
    rcx = t353;

    // 0x141d95536: mov r10, rcx
    r10 = v8538;

    // 0x141d9554a: xor rdx, r8
    rdx = t354;

    // 0x141d9554d: imul rdx, r8
    rdx = t355;

    // 0x141d95551: mov rcx, rdx
    rcx = v8567;

    // 0x141d95554: shr rcx, 0x3c
    rcx = t356;

    // 0x141d95558: mov r13, rdx
    r13 = v8567;

    // 0x141d9555b: shr r13, 0x20
    r13 = t357;

    // 0x141d9555f: shr r13, cl
    r13 = t358;

    // 0x141d95562: xor r13, rdx
    r13 = t359;

    // 0x141d95565: imul r13, r8
    r13 = t360;

    // 0x141d95569: xor r13, rax
    r13 = t361;

    // 0x141d9556c: mov rax, r13
    rax = v8607;

    // 0x141d9556f: sub rax, rdi
    rax = t362;

    // 0x141d95572: sub rax, rbx
    rax = v8616;

    // 0x141d95575: sub rax, r15
    rax = v8624;

    // 0x141d95578: sub rax, r11
    rax = v8632;

    // 0x141d9557b: sub rax, rsi
    rax = v8640;

    // 0x141d95588: add rcx, rax
    rcx = t363;

    // 0x141d9558b: add rdi, qword ptr [rbp - 0x60]
    rdi = t364;

    // 0x141d9558f: add rdi, qword ptr [rbp - 0xe8]
    rdi = v8666;

    // 0x141d95596: add rdi, r11
    rdi = v8674;

    // 0x141d95599: add rdi, rsi
    rdi = v8682;

    // 0x141d955a6: add rax, rdi
    rax = t365;

    // 0x141d955ad: add rax, rcx
    rax = v8700;

    // 0x141d955be: mov rcx, qword ptr [rbp - 0x40]
    rcx = v2794;

    // 0x141d955d6: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v2792;

    // 0x141d955ed: mov rdi, qword ptr [rbp - 0x98]
    rdi = v4419;

    // 0x141d955f4: imul rbx, rdi
    rbx = t366;

    // 0x141d955f8: sub rdi, r10
    rdi = t367;

    // 0x141d95605: lea rsi, [rdi + rax]
    rsi = t368;

    // 0x141d95609: imul rsi, qword ptr [rbp - 8]
    rsi = t369;

    // 0x141d9560e: sub rcx, rsi
    rcx = t370;

    // 0x141d9561b: add r11, rcx
    r11 = t371;

    // 0x141d95623: mov r8, rax
    r8 = v8793;

    // 0x141d95629: add rbx, r8
    rbx = t372;

    // 0x141d9562c: sub rbx, rsi
    rbx = t373;

    // 0x141d9562f: sub rbx, r11
    rbx = v8841;

    // 0x141d95632: add r11, rsi
    r11 = v8797;

    // 0x141d9563a: sub rdi, r11
    rdi = t374;

    // 0x141d9563d: sub rdi, rbx
    rdi = v8869;

    // 0x141d95640: add rdi, rax
    rdi = t375;

    // 0x141d95643: mov rax, qword ptr [rbp - 0x38]
    rax = v7739;

    // 0x141d95647: or rax, qword ptr [rbp - 0x18]
    rax = v7709;

    // 0x141d95652: mov r9, rdi
    r9 = v8885;

    // 0x141d95659: mov rax, qword ptr [rbp - 0x48]
    rax = v7733;

    // 0x141d956a4: sub r8, r11
    r8 = t376;

    // 0x141d956a7: add rcx, r8
    rcx = t377;

    // 0x141d956aa: add rax, r8
    rax = t378;

    // 0x141d956ad: add r11, r10
    r11 = t379;

    // 0x141d956b0: sub rcx, rbx
    rcx = v9010;

    // 0x141d956b3: sub rax, rbx
    rax = v9018;

    // 0x141d956b6: add r11, rbx
    r11 = v9026;

    // 0x141d956b9: sub rcx, r9
    rcx = v9034;

    // 0x141d956bc: sub rdi, r9
    rdi = v8885;

    // 0x141d956bf: sub rax, r9
    rax = v9042;

    // 0x141d956c2: add r11, r9
    r11 = v9050;

    // 0x141d956c5: mov rbx, qword ptr [rbp - 0x100]
    rbx = v8166;

    // 0x141d956d0: sub rdi, rcx
    rdi = v9066;

    // 0x141d956d3: sub rax, rcx
    rax = v9074;

    // 0x141d956d6: add r11, rcx
    r11 = v9082;

    // 0x141d956d9: mov r8, qword ptr [rbp - 0xf0]
    r8 = v8505;

    // 0x141d956e4: sub rax, rdi
    rax = v9104;

    // 0x141d956e7: add r11, rdi
    r11 = v9112;

    // 0x141d956f4: add rcx, r11
    rcx = t380;

    // 0x141d956f7: mov rdi, qword ptr [rbp - 0xe0]
    rdi = v8538;

    // 0x141d95702: add rcx, rax
    rcx = v9144;

    // 0x141d95705: mov r10, qword ptr [rbp - 0xb8]
    r10 = v2673;

    // 0x141d9570c: mov rax, qword ptr [rbp - 0x20]
    rax = v8712;

    // 0x141d95717: mov rax, r15
    rax = v8966;

    // 0x141d9573d: mov rax, qword ptr [rbp - 0xf8]
    rax = v8183;

    // 0x141d95759: or rsi, rax
    rsi = v9277;

    // 0x141d95779: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v4432;

    // 0x141d95780: sub rax, rdx
    rax = t381;

    // 0x141d95787: sub rcx, rdx
    rcx = t382;

    // 0x141d9578a: sub rcx, rax
    rcx = v9317;

    // 0x141d9578d: mov r11, r8
    r11 = v9120;

    // 0x141d95794: add rcx, rax
    rcx = v9313;

    // 0x141d95797: add rdx, rcx
    rdx = v9303;

    // 0x141d9579d: mov r14, rdi
    r14 = v9152;

    // 0x141d957a4: add rcx, rdx
    rcx = v9347;

    // 0x141d957ab: mov rax, qword ptr [rbp - 0x118]
    rax = v7095;

    // 0x141d957b2: or rax, qword ptr [rbp - 0x108]
    rax = t383;

    // 0x141d957b9: mov rcx, qword ptr [rbp - 0x110]
    rcx = v7182;

    // 0x141d957c0: or rcx, rax
    rcx = t384;

    // 0x141d957c3: or rcx, qword ptr [rbp - 0x160]
    rcx = t385;

    // 0x141d957ca: or rcx, rbx
    rcx = v9406;

    // 0x141d957cd: or rcx, qword ptr [rbp - 0x98]
    rcx = v9413;

    // 0x141d957d4: or rcx, rdi
    rcx = v9420;

    // 0x141d957d7: or rcx, r8
    rcx = v9427;

    // 0x141d957e4: imul rax, rcx
    rax = t386;

    // 0x141d957f2: add rcx, rax
    rcx = t387;

    // 0x141d957f5: imul rcx, qword ptr [rbp - 0xc8]
    rcx = t388;

    // 0x141d9580e: mov rax, qword ptr [rbp - 0xa0]
    rax = v3276;

    // 0x141d95819: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v3633;

    // 0x141d95823: mov rdx, rax
    rdx = v9482;

    // 0x141d95826: imul rdx, qword ptr [rbp - 8]
    rdx = t389;

    // 0x141d9582b: add rdi, rdx
    rdi = t390;

    // 0x141d9582e: mov rsi, qword ptr [rbp - 0x140]
    rsi = v4557;

    // 0x141d95835: sub rsi, rdi
    rsi = t391;

    // 0x141d9583d: add rdi, rsi
    rdi = v9496;

    // 0x141d95840: add rsi, rdx
    rsi = v9492;

    // 0x141d95843: sub rax, rsi
    rax = t392;

    // 0x141d95846: mov rsi, qword ptr [rbp - 0x128]
    rsi = v5933;

    // 0x141d9584d: shl rsi, 0x1a
    rsi = t393;

    // 0x141d95851: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v4840;

    // 0x141d95858: or rdx, rsi
    rdx = t394;

    // 0x141d95865: and rsi, rdx
    rsi = t395;

    // 0x141d95868: mov rdx, qword ptr [rbp - 0x120]
    rdx = v6334;

    // 0x141d9586f: shl rdx, 0x34
    rdx = t396;

    // 0x141d95873: or rsi, rdx
    rsi = t397;

    // 0x141d95880: imul rdx, rsi
    rdx = t398;

    // 0x141d95884: mov rsi, rdi
    rsi = v9518;

    // 0x141d95887: sub rcx, rdi
    rcx = t399;

    // 0x141d9588a: mov r9, qword ptr [rbp - 0x28]
    r9 = v7300;

    // 0x141d95892: mov r8, qword ptr [rbp - 0x138]
    r8 = v4762;

    // 0x141d95899: sub r8, rdi
    r8 = t400;

    // 0x141d9589c: mov rdi, qword ptr [rbp - 0xd0]
    rdi = v2946;

    // 0x141d958a3: sub rdi, rsi
    rdi = t401;

    // 0x141d958a6: sub rdx, rsi
    rdx = t402;

    // 0x141d958a9: add rsi, rcx
    rsi = v9591;

    // 0x141d958ac: sub r8, rcx
    r8 = v9609;

    // 0x141d958af: sub rax, rcx
    rax = v9534;

    // 0x141d958b2: sub rdi, rcx
    rdi = v9619;

    // 0x141d958b5: sub rdx, rcx
    rdx = v9627;

    // 0x141d958b8: mov r15, qword ptr [rbp - 0x18]
    r15 = v7709;

    // 0x141d958c0: add rsi, r8
    rsi = v9635;

    // 0x141d958c3: sub rax, r8
    rax = v9651;

    // 0x141d958c6: sub rdi, r8
    rdi = v9659;

    // 0x141d958c9: sub rdx, r8
    rdx = v9667;

    // 0x141d958cc: mov rcx, rax
    rcx = v9689;

    // 0x141d958cf: mov r8, qword ptr [rbp - 0x38]
    r8 = v7739;

    // 0x141d958d7: sub rdi, rcx
    rdi = v9697;

    // 0x141d958de: sub rdx, rcx
    rdx = v9705;

    // 0x141d958e1: add rcx, rdi
    rcx = v9729;

    // 0x141d958e4: sub rdx, rdi
    rdx = v9733;

    // 0x141d958e7: add rsi, rcx
    rsi = v9681;

    // 0x141d958ea: sub rax, rcx
    rax = v9689;

    // 0x141d958f1: add rsi, rdx
    rsi = v9757;

    // 0x141d958f4: sub rax, rdx
    rax = v9765;

    // 0x141d958fb: add rax, rsi
    rax = v9777;

    // 0x141d95905: mov rax, qword ptr [rbp - 0x90]
    rax = v6047;

    // 0x141d9590c: shl rax, 0x1a
    rax = t403;

    // 0x141d95910: mov rsi, qword ptr [rbp - 0x58]
    rsi = v4981;

    // 0x141d95914: or rsi, rax
    rsi = t404;

    // 0x141d95921: and rsi, rax
    rsi = t405;

    // 0x141d95924: mov rax, qword ptr [rbp - 0x80]
    rax = v6414;

    // 0x141d95928: shl rax, 0x34
    rax = t406;

    // 0x141d9592c: or rsi, rax
    rsi = t407;

    // 0x141d9592f: mov rcx, qword ptr [rbp - 0x130]
    rcx = v5381;

    // 0x141d95936: sub rcx, rsi
    rcx = t408;

    // 0x141d95939: imul rcx, qword ptr [rbp - 0x50]
    rcx = t409;

    // 0x141d9593e: add rcx, rsi
    rcx = t410;

    // 0x141d9594b: imul rax, rcx
    rax = t411;

    // 0x141d9594f: mov rdi, rcx
    rdi = v9873;

    // 0x141d95952: mov rcx, qword ptr [rbp - 0x150]
    rcx = v4471;

    // 0x141d95959: sub rax, rcx
    rax = t412;

    // 0x141d95960: add rax, rcx
    rax = v9889;

    // 0x141d9596d: imul rcx, rdi
    rcx = t413;

    // 0x141d9597b: imul rdx, rdi
    rdx = t414;

    // 0x141d9597f: sub rcx, rax
    rcx = t415;

    // 0x141d95986: sub rdx, rax
    rdx = t416;

    // 0x141d95989: add rax, rcx
    rax = v9903;

    // 0x141d9598c: sub rdx, rcx
    rdx = v9935;

    // 0x141d9598f: mov rdi, r14
    rdi = v9363;

    // 0x141d95996: add rdx, rax
    rdx = v9943;

    // 0x141d959aa: imul rax, rsi
    rax = t417;

    // 0x141d959ae: mov rcx, qword ptr [rbp - 0x158]
    rcx = v4484;

    // 0x141d959b5: sub rax, rcx
    rax = t418;

    // 0x141d959bc: add rax, rcx
    rax = v9990;

    // 0x141d959c9: imul rcx, rsi
    rcx = t419;

    // 0x141d959d7: imul rdx, rsi
    rdx = t420;

    // 0x141d959db: sub rcx, rax
    rcx = t421;

    // 0x141d959e2: mov r14, r11
    r14 = v9333;

    // 0x141d959e5: sub rdx, rax
    rdx = t422;

    // 0x141d959e8: add rax, rcx
    rax = v10004;

    // 0x141d959eb: sub rdx, rcx
    rdx = v10038;

    // 0x141d959f2: mov r11, rdi
    r11 = v9959;

    // 0x141d959f5: add rdx, rax
    rdx = v10046;

    // 0x141d959ff: mov r12, r10
    r12 = v9166;

    // 0x141d95a02: mov rax, qword ptr [rbp - 0x40]
    rax = v2794;

    // 0x141d95a0e: mov rcx, qword ptr [rbp - 0x168]
    rcx = v3082;

    // 0x141d95a15: or rcx, rbx
    rcx = v10102;

    // 0x141d95a18: or rcx, rax
    rcx = v10104;

    // 0x141d95a1b: or rcx, rdi
    rcx = v10111;

    // 0x141d95a1e: or rcx, r8
    rcx = v10118;

    // 0x141d95a21: mov r10, r8
    r10 = v9715;

    // 0x141d95a24: or rcx, r14
    rcx = v10125;

    // 0x141d95a31: imul rax, rcx
    rax = v10141;

    // 0x141d95a35: mov rdx, rcx
    rdx = v10134;

    // 0x141d95a45: imul rcx, qword ptr [rbp - 0x148]
    rcx = v4497;

    // 0x141d95a5f: imul rax, rdx
    rax = v10174;

    // 0x141d95a70: imul rcx, qword ptr [rbp - 0x30]
    rcx = v4499;

    // 0x141d95a7d: mov rcx, qword ptr [rbp - 0x88]
    rcx = v6784;

    // 0x141d95a84: mov rdx, qword ptr [rbp - 0x78]
    rdx = v7371;

    // 0x141d95a88: sub rdx, rcx
    rdx = t423;

    // 0x141d95a95: add rax, rdx
    rax = t424;

    // 0x141d95a9c: add rax, rcx
    rax = v10205;

    // 0x141d95aa9: sub rsi, rax
    rsi = t425;

    // 0x141d95ab0: mov rcx, qword ptr [rbp - 0x70]
    rcx = v7810;

    // 0x141d95ab4: sub rcx, rax
    rcx = t426;

    // 0x141d95ab7: sub rcx, rsi
    rcx = v10255;

    // 0x141d95ac4: add rdi, rcx
    rdi = t427;

    // 0x141d95acf: lea r8, [rcx + rax]
    r8 = v10231;

    // 0x141d95add: sub rdx, r8
    rdx = t428;

    // 0x141d95ae4: add r8, rdx
    r8 = v10287;

    // 0x141d95af1: sub r9, r8
    r9 = t429;

    // 0x141d95af4: sub r13, rax
    r13 = t430;

    // 0x141d95af7: sub r13, rsi
    r13 = v10321;

    // 0x141d95afa: sub r13, rdi
    r13 = v10329;

    // 0x141d95b01: sub r13, rdx
    r13 = v10337;

    // 0x141d95b04: sub r13, r9
    r13 = v10349;

    // 0x141d95b11: add rsi, r13
    rsi = t431;

    // 0x141d95b14: add rax, qword ptr [rbp - 0x60]
    rax = t432;

    // 0x141d95b18: add rax, rcx
    rax = v10375;

    // 0x141d95b1b: add rax, rdx
    rax = v10383;

    // 0x141d95b1e: add rax, r9
    rax = v10391;

    // 0x141d95b2b: add rcx, rax
    rcx = t433;

    // 0x141d95b32: add rcx, rsi
    rcx = v10409;

    // 0x141d95b4e: mov rax, qword ptr [rbp - 8]
    rax = v6950;

    // 0x141d95b52: imul r15, rax
    r15 = t434;

    // 0x141d95b60: add rcx, r15
    rcx = t435;

    // 0x141d95b68: sub r15, rcx
    r15 = v10452;

    // 0x141d95b75: lea rsi, [r15 + rdx]
    rsi = t436;

    // 0x141d95b88: imul rax, rdi
    rax = t437;

    // 0x141d95b8c: sub r15, rsi
    r15 = v10470;

    // 0x141d95b8f: add rdi, r15
    rdi = t438;

    // 0x141d95b97: sub r15, rdi
    r15 = v10492;

    // 0x141d95b9a: add rdx, r15
    rdx = t439;

    // 0x141d95ba1: sub r15, rdx
    r15 = v10512;

    // 0x141d95bae: lea r9, [r15 + r8]
    r9 = t440;

    // 0x141d95bb6: sub r15, r9
    r15 = v10532;

    // 0x141d95bc3: add r10, r15
    r10 = t441;

    // 0x141d95bca: sub r15, r10
    r15 = v10548;

    // 0x141d95bcd: add r15, r8
    r15 = t442;

    // 0x141d95bd4: add rax, qword ptr [rbp - 0x68]
    rax = t443;

    // 0x141d95bd8: add rax, rcx
    rax = v10590;

    // 0x141d95bdb: add rax, rsi
    rax = v10598;

    // 0x141d95bde: add rax, rdi
    rax = v10606;

    // 0x141d95be1: add rax, rdx
    rax = v10614;

    // 0x141d95be4: add rax, r9
    rax = v10622;

    // 0x141d95be7: add rax, r10
    rax = v10630;

    // 0x141d95bea: add rax, r15
    rax = v10638;

    // 0x141d95bed: add rax, qword ptr [rbp - 0x20]
    rax = t444;

    // 0x141d95bfb: add rcx, rax
    rcx = t445;

    // 0x141d95c05: pop rbp
    rbp = v2057;

    // 0x140485e22: mov rsp, r12
    rsp = v10087;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9158;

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
    r14 = v9369;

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
    rax = v9797;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v9965;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10068;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10159;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10190;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140485e32: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t446;
    *(uint8_t*)0x7fff001fee4e = t447;
    *(uint8_t*)0x7fff001fee4d = t448;
    *(uint8_t*)0x7fff001fee4c = t449;
    *(uint8_t*)0x7fff001fee4b = t450;
    *(uint8_t*)0x7fff001fee4a = t451;
    *(uint8_t*)0x7fff001fee49 = t452;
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
    *(uint8_t*)0x7fff001fee77 = t453;
    *(uint8_t*)0x7fff001fee76 = t454;
    *(uint8_t*)0x7fff001fee75 = t455;
    *(uint8_t*)0x7fff001fee74 = t456;
    *(uint8_t*)0x7fff001fee73 = t457;
    *(uint8_t*)0x7fff001fee72 = t458;
    *(uint8_t*)0x7fff001fee71 = t459;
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
    *(uint8_t*)0x7fff001fee97 = t460;
    *(uint8_t*)0x7fff001fee96 = t461;
    *(uint8_t*)0x7fff001fee95 = t462;
    *(uint8_t*)0x7fff001fee94 = t463;
    *(uint8_t*)0x7fff001fee93 = t464;
    *(uint8_t*)0x7fff001fee92 = t465;
    *(uint8_t*)0x7fff001fee91 = t466;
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
    *(uint8_t*)0x7fff001feecf = t467;
    *(uint8_t*)0x7fff001feece = t468;
    *(uint8_t*)0x7fff001feecd = t469;
    *(uint8_t*)0x7fff001feecc = t470;
    *(uint8_t*)0x7fff001feecb = t471;
    *(uint8_t*)0x7fff001feeca = t472;
    *(uint8_t*)0x7fff001feec9 = t473;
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
    *(uint8_t*)0x7fff001fee27 = t474;
    *(uint8_t*)0x7fff001fee26 = t475;
    *(uint8_t*)0x7fff001fee25 = t476;
    *(uint8_t*)0x7fff001fee24 = t477;
    *(uint8_t*)0x7fff001fee23 = t478;
    *(uint8_t*)0x7fff001fee22 = t479;
    *(uint8_t*)0x7fff001fee21 = t480;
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
    *(uint8_t*)0x7fff001fef2f = t481;
    *(uint8_t*)0x7fff001fef2e = t482;
    *(uint8_t*)0x7fff001fef2d = t483;
    *(uint8_t*)0x7fff001fef2c = t484;
    *(uint8_t*)0x7fff001fef2b = t485;
    *(uint8_t*)0x7fff001fef2a = t486;
    *(uint8_t*)0x7fff001fef29 = t487;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t488;
    *(uint8_t*)0x7fff001fef3e = t489;
    *(uint8_t*)0x7fff001fef3d = t490;
    *(uint8_t*)0x7fff001fef3c = t491;
    *(uint8_t*)0x7fff001fef3b = t492;
    *(uint8_t*)0x7fff001fef3a = t493;
    *(uint8_t*)0x7fff001fef39 = t494;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t495;
    *(uint8_t*)0x7fff001fef46 = t496;
    *(uint8_t*)0x7fff001fef45 = t497;
    *(uint8_t*)0x7fff001fef44 = t498;
    *(uint8_t*)0x7fff001fef43 = t499;
    *(uint8_t*)0x7fff001fef42 = t500;
    *(uint8_t*)0x7fff001fef41 = t501;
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
    *(uint8_t*)0x7fff001fef67 = t502;
    *(uint8_t*)0x7fff001fef66 = t503;
    *(uint8_t*)0x7fff001fef65 = t504;
    *(uint8_t*)0x7fff001fef64 = t505;
    *(uint8_t*)0x7fff001fef63 = t506;
    *(uint8_t*)0x7fff001fef62 = t507;
    *(uint8_t*)0x7fff001fef61 = t508;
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
    *(uint8_t*)0x7fff001fef97 = t509;
    *(uint8_t*)0x7fff001fef96 = t510;
    *(uint8_t*)0x7fff001fef95 = t511;
    *(uint8_t*)0x7fff001fef94 = t512;
    *(uint8_t*)0x7fff001fef93 = t513;
    *(uint8_t*)0x7fff001fef92 = t514;
    *(uint8_t*)0x7fff001fef91 = t515;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t516;
    *(uint8_t*)0x7fff001fef9e = t517;
    *(uint8_t*)0x7fff001fef9d = t518;
    *(uint8_t*)0x7fff001fef9c = t519;
    *(uint8_t*)0x7fff001fef9b = t520;
    *(uint8_t*)0x7fff001fef9a = t521;
    *(uint8_t*)0x7fff001fef99 = t522;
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
    *(uint8_t*)0x7fff001fefb7 = t523;
    *(uint8_t*)0x7fff001fefb6 = t524;
    *(uint8_t*)0x7fff001fefb5 = t525;
    *(uint8_t*)0x7fff001fefb4 = t526;
    *(uint8_t*)0x7fff001fefb3 = t527;
    *(uint8_t*)0x7fff001fefb2 = t528;
    *(uint8_t*)0x7fff001fefb1 = t529;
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

    // 0x140449fd6: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14153df2e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14153df3f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141d9447b: push rbp
    *(uint8_t*)0x7fff001fee37 = t502;
    *(uint8_t*)0x7fff001fee36 = t503;
    *(uint8_t*)0x7fff001fee35 = t504;
    *(uint8_t*)0x7fff001fee34 = t505;
    *(uint8_t*)0x7fff001fee33 = t506;
    *(uint8_t*)0x7fff001fee32 = t507;
    *(uint8_t*)0x7fff001fee31 = t508;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141d944a2: cmp rdx, rax
    *(bytes<0>*)<sym> = 0x5606aa778140cb86;

    // 0x141d944c5: mov qword ptr [rbp - 8], rsi
    *(uint64_t*)0x7fff001fee28 = v2819;

    // 0x141d944da: mov qword ptr [rbp - 0x18], r8
    *(uint64_t*)0x7fff001fee18 = v2865;

    // 0x141d944ff: mov qword ptr [rbp - 0x10], rsi
    *(uint64_t*)0x7fff001fee20 = v2907;

    // 0x141d94506: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v2813;

    // 0x141d94524: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed67 = 0x9b;
    *(uint8_t*)0x7fff001fed66 = 0x17;
    *(uint8_t*)0x7fff001fed65 = 0x70;
    *(uint8_t*)0x7fff001fed64 = 0xf6;
    *(uint8_t*)0x7fff001fed63 = 0x31;
    *(uint8_t*)0x7fff001fed62 = 0xb2;
    *(uint8_t*)0x7fff001fed61 = 0xcc;
    *(uint64_t*)0x7fff001fed60 = v2946;

    // 0x141d94544: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfef4defe3cd9669b;

    // 0x141d9454b: mov qword ptr [rbp - 0x160], rsi
    *(uint8_t*)0x7fff001fecd7 = 0x0;
    *(uint8_t*)0x7fff001fecd6 = 0x0;
    *(uint8_t*)0x7fff001fecd5 = 0x0;
    *(uint8_t*)0x7fff001fecd4 = 0x0;
    *(uint8_t*)0x7fff001fecd3 = 0x0;
    *(uint8_t*)0x7fff001fecd2 = 0x0;
    *(uint8_t*)0x7fff001fecd1 = 0x0;
    *(uint64_t*)0x7fff001fecd0 = v2991;

    // 0x141d9455e: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xfef4defe3cd9669c;

    // 0x141d94565: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v3021;

    // 0x141d94596: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa4ee0c173c781ad5;

    // 0x141d9459d: mov qword ptr [rbp - 0x168], rsi
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v3082;

    // 0x141d945b0: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa4ee0c173c781ad6;

    // 0x141d945b3: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = 0x14;
    *(uint8_t*)0x7fff001fedf6 = 0xd8;
    *(uint8_t*)0x7fff001fedf5 = 0x6a;
    *(uint8_t*)0x7fff001fedf4 = 0xb5;
    *(uint8_t*)0x7fff001fedf3 = 0xfc;
    *(uint8_t*)0x7fff001fedf2 = 0x9;
    *(uint8_t*)0x7fff001fedf1 = 0xdc;
    *(uint64_t*)0x7fff001fedf0 = v2794;

    // 0x141d945bb: mov qword ptr [rbp - 0x38], rsi
    *(uint64_t*)0x7fff001fedf8 = v3123;

    // 0x141d945c8: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x7f;
    *(uint8_t*)0x7fff001fed6c = 0xff;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x1f;
    *(uint8_t*)0x7fff001fed69 = 0xf0;
    *(uint64_t*)0x7fff001fed68 = v2792;

    // 0x141d94610: mov qword ptr [rbp - 0x58], r10
    *(uint64_t*)0x7fff001fedd8 = v3242;

    // 0x141d946a1: cmp rcx, rdi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d946a7: mov qword ptr [rbp - 0xb8], r12
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x7f;
    *(uint8_t*)0x7fff001fed7c = 0xff;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x1f;
    *(uint8_t*)0x7fff001fed79 = 0xee;
    *(uint64_t*)0x7fff001fed78 = v2673;

    // 0x141d946ea: cmp rdx, r14
    *(bytes<0>*)<sym> = v3305;

    // 0x141d946f1: cmp r15, r14
    *(bytes<0>*)<sym> = v3384;

    // 0x141d94705: cmp rdi, r11
    *(bytes<0>*)<sym> = v3402;

    // 0x141d9471c: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0xb9;
    *(uint8_t*)0x7fff001fed76 = 0x14;
    *(uint8_t*)0x7fff001fed75 = 0x61;
    *(uint8_t*)0x7fff001fed74 = 0x89;
    *(uint8_t*)0x7fff001fed73 = 0xb3;
    *(uint8_t*)0x7fff001fed72 = 0x63;
    *(uint8_t*)0x7fff001fed71 = 0xb;
    *(uint64_t*)0x7fff001fed70 = v3633;

    // 0x141d9472b: mov qword ptr [rbp - 0xa0], r13
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v3276;

    // 0x141d94762: mov qword ptr [rbp - 0x68], rdi
    *(uint64_t*)0x7fff001fedc8 = v3715;

    // 0x141d9477c: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001fedd0 = v3750;

    // 0x141d947c4: cmp r12d, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d947cd: cmp r10d, r12d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d947da: mov dword ptr [rbp - 0x30], esi
    *(uint32_t*)0x7fff001fee00 = 0x0;

    // 0x141d947fd: mov dword ptr [rbp - 0x50], r13d
    *(uint32_t*)0x7fff001fede0 = 0x1b9e24;

    // 0x141d94803: test r15d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d9481d: cmp r9d, r13d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d94866: cmp qword ptr [rbp - 0x68], rdx
    *(bytes<0>*)<sym> = v3715;

    // 0x141d9486d: cmp r8, rdx
    *(bytes<0>*)<sym> = v3768;

    // 0x141d9489b: test r11d, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d948ae: cmp dword ptr [rbp - 0x50], r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d948ef: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d948fc: cmp r9d, r14d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d94907: cmp ebx, r9d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141d94920: mov qword ptr [rbp - 0x60], rdi
    *(uint8_t*)0x7fff001fedd7 = 0x33;
    *(uint8_t*)0x7fff001fedd6 = 0x6e;
    *(uint8_t*)0x7fff001fedd5 = 0xc9;
    *(uint8_t*)0x7fff001fedd4 = 0x4e;
    *(uint8_t*)0x7fff001fedd3 = 0x35;
    *(uint8_t*)0x7fff001fedd2 = 0x62;
    *(uint8_t*)0x7fff001fedd1 = 0x88;
    *(uint64_t*)0x7fff001fedd0 = v4406;

    // 0x141d94928: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = t530;
    *(uint8_t*)0x7fff001fed9e = t531;
    *(uint8_t*)0x7fff001fed9d = t532;
    *(uint8_t*)0x7fff001fed9c = t533;
    *(uint8_t*)0x7fff001fed9b = t534;
    *(uint8_t*)0x7fff001fed9a = t535;
    *(uint8_t*)0x7fff001fed99 = t536;
    *(uint64_t*)0x7fff001fed98 = v4419;

    // 0x141d94933: mov qword ptr [rbp - 0xa8], rdi
    *(uint8_t*)0x7fff001fed8f = t537;
    *(uint8_t*)0x7fff001fed8e = t538;
    *(uint8_t*)0x7fff001fed8d = t539;
    *(uint8_t*)0x7fff001fed8c = t540;
    *(uint8_t*)0x7fff001fed8b = t541;
    *(uint8_t*)0x7fff001fed8a = t542;
    *(uint8_t*)0x7fff001fed89 = t543;
    *(uint64_t*)0x7fff001fed88 = v4432;

    // 0x141d94941: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = t544;
    *(uint8_t*)0x7fff001fedc6 = t545;
    *(uint8_t*)0x7fff001fedc5 = t546;
    *(uint8_t*)0x7fff001fedc4 = t547;
    *(uint8_t*)0x7fff001fedc3 = t548;
    *(uint8_t*)0x7fff001fedc2 = t549;
    *(uint8_t*)0x7fff001fedc1 = t550;
    *(uint64_t*)0x7fff001fedc0 = v4445;

    // 0x141d9494c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x1;
    *(uint8_t*)0x7fff001fedcb = 0x40;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x3d;
    *(uint64_t*)0x7fff001fedc8 = v4458;

    // 0x141d94957: mov qword ptr [rbp - 0x150], r8
    *(uint8_t*)0x7fff001fece7 = t551;
    *(uint8_t*)0x7fff001fece6 = t552;
    *(uint8_t*)0x7fff001fece5 = t553;
    *(uint8_t*)0x7fff001fece4 = t554;
    *(uint8_t*)0x7fff001fece3 = t555;
    *(uint8_t*)0x7fff001fece2 = t556;
    *(uint8_t*)0x7fff001fece1 = t557;
    *(uint64_t*)0x7fff001fece0 = v4471;

    // 0x141d94965: mov qword ptr [rbp - 0x158], r8
    *(uint8_t*)0x7fff001fecdf = t558;
    *(uint8_t*)0x7fff001fecde = t559;
    *(uint8_t*)0x7fff001fecdd = t560;
    *(uint8_t*)0x7fff001fecdc = t561;
    *(uint8_t*)0x7fff001fecdb = t562;
    *(uint8_t*)0x7fff001fecda = t563;
    *(uint8_t*)0x7fff001fecd9 = t564;
    *(uint64_t*)0x7fff001fecd8 = v4484;

    // 0x141d9497a: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = t565;
    *(uint8_t*)0x7fff001fee06 = t566;
    *(uint8_t*)0x7fff001fee05 = t567;
    *(uint8_t*)0x7fff001fee04 = t568;
    *(uint8_t*)0x7fff001fee03 = t569;
    *(uint8_t*)0x7fff001fee02 = t570;
    *(uint8_t*)0x7fff001fee01 = t571;
    *(uint64_t*)0x7fff001fee00 = v4499;

    // 0x141d949ac: mov qword ptr [rbp - 0x140], r10
    *(uint8_t*)0x7fff001fecf7 = 0x2;
    *(uint8_t*)0x7fff001fecf6 = 0x10;
    *(uint8_t*)0x7fff001fecf5 = 0x1b;
    *(uint8_t*)0x7fff001fecf4 = 0x73;
    *(uint8_t*)0x7fff001fecf3 = 0xc4;
    *(uint8_t*)0x7fff001fecf2 = 0x9d;
    *(uint8_t*)0x7fff001fecf1 = 0x53;
    *(uint64_t*)0x7fff001fecf0 = v4557;

    // 0x141d949be: mov qword ptr [rsi + r9], rax
    *(uint8_t*)0x7fff001fed5f = 0x9b;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0x70;
    *(uint8_t*)0x7fff001fed5c = 0xf6;
    *(uint8_t*)0x7fff001fed5b = 0x31;
    *(uint8_t*)0x7fff001fed5a = 0xb2;
    *(uint8_t*)0x7fff001fed59 = 0xcc;
    *(uint64_t*)0x7fff001fed58 = v4575;

    // 0x141d949f7: mov qword ptr [rcx + rdx], rax
    *(uint8_t*)0x7fff001ff00f = 0xb9;
    *(uint8_t*)0x7fff001ff00e = 0x14;
    *(uint8_t*)0x7fff001ff00d = 0x61;
    *(uint8_t*)0x7fff001ff00c = 0x89;
    *(uint8_t*)0x7fff001ff00b = 0xb3;
    *(uint8_t*)0x7fff001ff00a = 0x63;
    *(uint8_t*)0x7fff001ff009 = 0xb;
    *(uint64_t*)0x7fff001ff008 = v4636;

    // 0x141d94a45: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v4707;

    // 0x141d94a5d: or eax, r12d
    *(bytes<0>*)<sym> = t572;

    // 0x141d94a60: lea r15d, [r9 + r12]
    *(bytes<0>*)<sym> = t573;

    // 0x141d94a67: sub r15d, eax
    *(bytes<0>*)<sym> = t574;

    // 0x141d94a6a: mov edx, r11d
    *(bytes<0>*)<sym> = t575;

    // 0x141d94a6d: and edx, r10d
    *(bytes<0>*)<sym> = t576;

    // 0x141d94a78: and r13d, eax
    *(bytes<0>*)<sym> = t577;

    // 0x141d94a7e: shl eax, 0xc
    *(bytes<0>*)<sym> = t578;

    // 0x141d94a86: and eax, esi
    *(bytes<0>*)<sym> = t579;

    // 0x141d94a88: shl r13d, 0xc
    *(bytes<0>*)<sym> = t580;

    // 0x141d94a8c: lea r8d, [rax + r13]
    *(bytes<0>*)<sym> = t581;

    // 0x141d94a90: mov qword ptr [rbp - 0xb0], r8
    *(uint8_t*)0x7fff001fed87 = t582;
    *(uint8_t*)0x7fff001fed86 = t583;
    *(uint8_t*)0x7fff001fed85 = t584;
    *(uint8_t*)0x7fff001fed84 = t585;
    *(uint8_t*)0x7fff001fed83 = t586;
    *(uint8_t*)0x7fff001fed82 = t587;
    *(uint8_t*)0x7fff001fed81 = t588;
    *(uint64_t*)0x7fff001fed80 = v4840;

    // 0x141d94a9a: and esi, edx
    *(bytes<0>*)<sym> = t589;

    // 0x141d94a9c: add eax, edx
    *(bytes<0>*)<sym> = t590;

    // 0x141d94a9e: add edx, r8d
    *(bytes<0>*)<sym> = t591;

    // 0x141d94aa3: sub edx, esi
    *(bytes<0>*)<sym> = t592;

    // 0x141d94aa8: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t593;
    *(uint8_t*)0x7fff001fee2e = t594;
    *(uint8_t*)0x7fff001fee2d = t595;
    *(uint8_t*)0x7fff001fee2c = t596;
    *(uint8_t*)0x7fff001fee2b = t597;
    *(uint8_t*)0x7fff001fee2a = t598;
    *(uint8_t*)0x7fff001fee29 = t599;
    *(uint64_t*)0x7fff001fee28 = v4884;

    // 0x141d94aaf: sub r15d, r13d
    *(bytes<0>*)<sym> = t600;

    // 0x141d94ab2: add r15d, esi
    *(bytes<0>*)<sym> = t601;

    // 0x141d94ab5: sub r15d, eax
    *(bytes<0>*)<sym> = t602;

    // 0x141d94ac6: and ecx, r11d
    *(bytes<0>*)<sym> = t603;

    // 0x141d94ac9: and r10d, r11d
    *(bytes<0>*)<sym> = t604;

    // 0x141d94acc: and ebx, r11d
    *(bytes<0>*)<sym> = t605;

    // 0x141d94acf: mov dword ptr [rbp - 0x90], ebx
    *(uint8_t*)0x7fff001feda3 = t606;
    *(uint8_t*)0x7fff001feda2 = t607;
    *(uint8_t*)0x7fff001feda1 = t608;
    *(uint32_t*)0x7fff001feda0 = v4963;

    // 0x141d94ad8: and eax, r11d
    *(bytes<0>*)<sym> = t609;

    // 0x141d94adb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t610;
    *(uint8_t*)0x7fff001fedde = t611;
    *(uint8_t*)0x7fff001feddd = t612;
    *(uint8_t*)0x7fff001feddc = t613;
    *(uint8_t*)0x7fff001feddb = t614;
    *(uint8_t*)0x7fff001fedda = t615;
    *(uint8_t*)0x7fff001fedd9 = t616;
    *(uint64_t*)0x7fff001fedd8 = v4981;

    // 0x141d94ae2: mov qword ptr [rbp - 0x138], r9
    *(uint8_t*)0x7fff001fecff = 0x9b;
    *(uint8_t*)0x7fff001fecfe = 0x17;
    *(uint8_t*)0x7fff001fecfd = 0x70;
    *(uint8_t*)0x7fff001fecfc = 0xf6;
    *(uint8_t*)0x7fff001fecfb = 0x31;
    *(uint8_t*)0x7fff001fecfa = 0xb2;
    *(uint8_t*)0x7fff001fecf9 = 0xcc;
    *(uint64_t*)0x7fff001fecf8 = v4762;

    // 0x141d94afb: mov qword ptr [rbp - 0x148], r12
    *(uint8_t*)0x7fff001fecef = t617;
    *(uint8_t*)0x7fff001fecee = t618;
    *(uint8_t*)0x7fff001feced = t619;
    *(uint8_t*)0x7fff001fecec = t620;
    *(uint8_t*)0x7fff001feceb = t621;
    *(uint8_t*)0x7fff001fecea = t622;
    *(uint8_t*)0x7fff001fece9 = t623;
    *(uint64_t*)0x7fff001fece8 = v4497;

    // 0x141d94b06: lea edi, [rax + r11]
    *(bytes<0>*)<sym> = t624;

    // 0x141d94b0a: or eax, r11d
    *(bytes<0>*)<sym> = t625;

    // 0x141d94b0f: cmp edx, ecx
    *(bytes<0>*)<sym> = t626;

    // 0x141d94b14: add edi, ebx
    *(bytes<0>*)<sym> = t627;

    // 0x141d94b19: and r14d, esi
    *(bytes<0>*)<sym> = t628;

    // 0x141d94b1c: sub edi, eax
    *(bytes<0>*)<sym> = t629;

    // 0x141d94b20: cmp r10d, ecx
    *(bytes<0>*)<sym> = t630;

    // 0x141d94b32: lea edx, [rcx + r12]
    *(bytes<0>*)<sym> = t631;

    // 0x141d94b36: or ecx, r12d
    *(bytes<0>*)<sym> = t632;

    // 0x141d94b39: sub edx, ecx
    *(bytes<0>*)<sym> = t633;

    // 0x141d94b3b: sub edi, esi
    *(bytes<0>*)<sym> = t634;

    // 0x141d94b45: and ecx, r9d
    *(bytes<0>*)<sym> = t635;

    // 0x141d94b48: mov dword ptr [rbp - 0x18], ecx
    *(uint8_t*)0x7fff001fee1b = t636;
    *(uint8_t*)0x7fff001fee1a = t637;
    *(uint8_t*)0x7fff001fee19 = t638;
    *(uint32_t*)0x7fff001fee18 = v5172;

    // 0x141d94b55: cmp r8d, r14d
    *(bytes<0>*)<sym> = t639;

    // 0x141d94b5c: add r11d, ebx
    *(bytes<0>*)<sym> = t640;

    // 0x141d94b62: test r11d, 0x3ffffff
    *(bytes<0>*)<sym> = t641;

    // 0x141d94b6d: and r8d, ebx
    *(bytes<0>*)<sym> = t642;

    // 0x141d94b70: or r8d, r12d
    *(bytes<0>*)<sym> = t643;

    // 0x141d94b73: add r8d, edx
    *(bytes<0>*)<sym> = t644;

    // 0x141d94b78: cmp ecx, r14d
    *(bytes<0>*)<sym> = t645;

    // 0x141d94b7e: add eax, esi
    *(bytes<0>*)<sym> = t646;

    // 0x141d94b80: neg eax
    *(bytes<0>*)<sym> = t647;

    // 0x141d94b84: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t648;

    // 0x141d94b8c: and ebx, esi
    *(bytes<0>*)<sym> = t649;

    // 0x141d94b8e: or ebx, edx
    *(bytes<0>*)<sym> = t650;

    // 0x141d94b93: sub eax, ebx
    *(bytes<0>*)<sym> = t651;

    // 0x141d94b95: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t652;
    *(uint8_t*)0x7fff001fedee = t653;
    *(uint8_t*)0x7fff001feded = t654;
    *(uint8_t*)0x7fff001fedec = t655;
    *(uint8_t*)0x7fff001fedeb = t656;
    *(uint8_t*)0x7fff001fedea = t657;
    *(uint8_t*)0x7fff001fede9 = t658;
    *(uint64_t*)0x7fff001fede8 = v5333;

    // 0x141d94c19: cmp rdx, rcx
    *(bytes<0>*)<sym> = t659;

    // 0x141d94c2f: mov qword ptr [rbp - 0x130], r8
    *(uint8_t*)0x7fff001fed07 = t660;
    *(uint8_t*)0x7fff001fed06 = t661;
    *(uint8_t*)0x7fff001fed05 = t662;
    *(uint8_t*)0x7fff001fed04 = t663;
    *(uint8_t*)0x7fff001fed03 = t664;
    *(uint8_t*)0x7fff001fed02 = t665;
    *(uint8_t*)0x7fff001fed01 = t666;
    *(uint64_t*)0x7fff001fed00 = v5381;

    // 0x141d94c68: cmp r11, rcx
    *(bytes<0>*)<sym> = t667;

    // 0x141d94ca8: cmp r11, rax
    *(bytes<0>*)<sym> = t668;

    // 0x141d94cb3: mov dword ptr [rbp - 0x78], ecx
    *(uint32_t*)0x7fff001fedb8 = t669;

    // 0x141d94cb6: mov eax, ebx
    *(bytes<0>*)<sym> = t670;

    // 0x141d94cbb: movzx eax, al
    *(bytes<0>*)<sym> = t671;
    *(bytes<0>*)<sym> = t672;

    // 0x141d94cbe: and eax, ecx
    *(bytes<0>*)<sym> = t673;

    // 0x141d94cc0: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t674;
    *(uint8_t*)0x7fff001fede6 = t675;
    *(uint8_t*)0x7fff001fede5 = t676;
    *(uint8_t*)0x7fff001fede4 = t677;
    *(uint8_t*)0x7fff001fede3 = t678;
    *(uint8_t*)0x7fff001fede2 = t679;
    *(uint8_t*)0x7fff001fede1 = t680;
    *(uint64_t*)0x7fff001fede0 = v5686;

    // 0x141d94cc4: imul r15d, eax
    *(bytes<0>*)<sym> = t681;

    // 0x141d94ccc: lea ecx, [rax + r15]
    *(bytes<0>*)<sym> = t682;

    // 0x141d94cd0: add ecx, 4
    *(bytes<0>*)<sym> = t683;

    // 0x141d94ce3: and r8d, eax
    *(bytes<0>*)<sym> = t684;

    // 0x141d94cec: and ecx, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x141d94cef: mov qword ptr [rbp - 8], rcx
    *(uint8_t*)0x7fff001fee2f = t686;
    *(uint8_t*)0x7fff001fee2e = t687;
    *(uint8_t*)0x7fff001fee2d = t688;
    *(uint8_t*)0x7fff001fee2c = t689;
    *(uint8_t*)0x7fff001fee2b = t690;
    *(uint8_t*)0x7fff001fee2a = t691;
    *(uint8_t*)0x7fff001fee29 = t692;
    *(uint64_t*)0x7fff001fee28 = v5752;

    // 0x141d94cf3: shr r10d, 0xe
    *(bytes<0>*)<sym> = t693;

    // 0x141d94d00: cmp r13d, ecx
    *(bytes<0>*)<sym> = t694;

    // 0x141d94d0b: and edx, edi
    *(bytes<0>*)<sym> = t695;

    // 0x141d94d16: cmp ecx, ebx
    *(bytes<0>*)<sym> = t696;

    // 0x141d94d1e: shl ecx, 0xc
    *(bytes<0>*)<sym> = t697;

    // 0x141d94d26: and ecx, esi
    *(bytes<0>*)<sym> = t698;

    // 0x141d94d28: shl edx, 0xc
    *(bytes<0>*)<sym> = t699;

    // 0x141d94d2e: lea edx, [r8 + r10]
    *(bytes<0>*)<sym> = t700;

    // 0x141d94d32: add edx, eax
    *(bytes<0>*)<sym> = t701;

    // 0x141d94d34: add edx, r15d
    *(bytes<0>*)<sym> = t702;

    // 0x141d94d37: lea r12d, [rcx + rsi]
    *(bytes<0>*)<sym> = t703;

    // 0x141d94d3b: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t704;
    *(uint8_t*)0x7fff001fedb6 = t705;
    *(uint8_t*)0x7fff001fedb5 = t706;
    *(uint8_t*)0x7fff001fedb4 = t707;
    *(uint8_t*)0x7fff001fedb3 = t708;
    *(uint8_t*)0x7fff001fedb2 = t709;
    *(uint8_t*)0x7fff001fedb1 = t710;
    *(uint64_t*)0x7fff001fedb0 = v5854;

    // 0x141d94d3f: add edx, r12d
    *(bytes<0>*)<sym> = t711;

    // 0x141d94d48: and r9d, r11d
    *(bytes<0>*)<sym> = t712;

    // 0x141d94d4e: cmp dword ptr [rbp - 0x58], ebx
    *(bytes<0>*)<sym> = t713;

    // 0x141d94d55: lea edx, [r12 + r10]
    *(bytes<0>*)<sym> = t714;

    // 0x141d94d59: add edx, eax
    *(bytes<0>*)<sym> = t715;

    // 0x141d94d5b: add r10d, eax
    *(bytes<0>*)<sym> = t716;

    // 0x141d94d5e: add r10d, ecx
    *(bytes<0>*)<sym> = t717;

    // 0x141d94d61: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t718;
    *(uint8_t*)0x7fff001fed0e = t719;
    *(uint8_t*)0x7fff001fed0d = t720;
    *(uint8_t*)0x7fff001fed0c = t721;
    *(uint8_t*)0x7fff001fed0b = t722;
    *(uint8_t*)0x7fff001fed0a = t723;
    *(uint8_t*)0x7fff001fed09 = t724;
    *(uint64_t*)0x7fff001fed08 = v5933;

    // 0x141d94d6a: and eax, r8d
    *(bytes<0>*)<sym> = t725;

    // 0x141d94d6d: add eax, r11d
    *(bytes<0>*)<sym> = t726;

    // 0x141d94d70: add r8d, r15d
    *(bytes<0>*)<sym> = t727;

    // 0x141d94d73: add r10d, r8d
    *(bytes<0>*)<sym> = t728;

    // 0x141d94d76: sub edi, esi
    *(bytes<0>*)<sym> = t729;

    // 0x141d94d78: add edi, eax
    *(bytes<0>*)<sym> = t730;

    // 0x141d94d7a: sub edi, r10d
    *(bytes<0>*)<sym> = t731;

    // 0x141d94d84: and esi, edx
    *(bytes<0>*)<sym> = t732;

    // 0x141d94d86: sub r13d, eax
    *(bytes<0>*)<sym> = t733;

    // 0x141d94d89: mov qword ptr [rbp - 0x90], r13
    *(uint8_t*)0x7fff001feda7 = t734;
    *(uint8_t*)0x7fff001feda6 = t735;
    *(uint8_t*)0x7fff001feda5 = t736;
    *(uint8_t*)0x7fff001feda4 = t737;
    *(uint8_t*)0x7fff001feda3 = t738;
    *(uint8_t*)0x7fff001feda2 = t739;
    *(uint8_t*)0x7fff001feda1 = t740;
    *(uint64_t*)0x7fff001feda0 = v6047;

    // 0x141d94d93: and ecx, edx
    *(bytes<0>*)<sym> = t741;

    // 0x141d94d95: imul edi, dword ptr [rbp - 0x50]
    *(bytes<0>*)<sym> = t742;

    // 0x141d94d99: add edi, r13d
    *(bytes<0>*)<sym> = t743;

    // 0x141d94da3: cmp edx, 4
    *(bytes<0>*)<sym> = t744;

    // 0x141d94daa: add edi, r10d
    *(bytes<0>*)<sym> = t745;

    // 0x141d94db7: mov qword ptr [rbp - 8], rdx
    *(uint8_t*)0x7fff001fee2f = t746;
    *(uint8_t*)0x7fff001fee2e = t747;
    *(uint8_t*)0x7fff001fee2d = t748;
    *(uint8_t*)0x7fff001fee2c = t749;
    *(uint8_t*)0x7fff001fee2b = t750;
    *(uint8_t*)0x7fff001fee2a = t751;
    *(uint8_t*)0x7fff001fee29 = t752;
    *(uint64_t*)0x7fff001fee28 = v6127;

    // 0x141d94dcb: and edx, r13d
    *(bytes<0>*)<sym> = t753;

    // 0x141d94dd1: test r8d, 0x3ffffff
    *(bytes<0>*)<sym> = t754;

    // 0x141d94ddc: and r13d, r15d
    *(bytes<0>*)<sym> = t755;

    // 0x141d94de2: cmp esi, r9d
    *(bytes<0>*)<sym> = t756;

    // 0x141d94de9: or r8d, r13d
    *(bytes<0>*)<sym> = t757;

    // 0x141d94def: cmp ecx, r9d
    *(bytes<0>*)<sym> = t758;

    // 0x141d94df8: test eax, 0x3ffffff
    *(bytes<0>*)<sym> = t759;

    // 0x141d94e00: and ecx, r11d
    *(bytes<0>*)<sym> = t760;

    // 0x141d94e03: or ecx, r15d
    *(bytes<0>*)<sym> = t761;

    // 0x141d94e09: shr ebx, 0xe
    *(bytes<0>*)<sym> = t762;

    // 0x141d94e0e: cmp dword ptr [rbp - 0x80], r12d
    *(bytes<0>*)<sym> = t763;

    // 0x141d94e15: cmp esi, r12d
    *(bytes<0>*)<sym> = t764;

    // 0x141d94e18: adc eax, ebx
    *(bytes<0>*)<sym> = t765;

    // 0x141d94e21: and r11d, 0xfff
    *(bytes<0>*)<sym> = t766;

    // 0x141d94e28: shl r11d, 0xc
    *(bytes<0>*)<sym> = t767;

    // 0x141d94e2c: add r11d, eax
    *(bytes<0>*)<sym> = t768;

    // 0x141d94e2f: mov qword ptr [rbp - 0x120], r11
    *(uint8_t*)0x7fff001fed17 = t769;
    *(uint8_t*)0x7fff001fed16 = t770;
    *(uint8_t*)0x7fff001fed15 = t771;
    *(uint8_t*)0x7fff001fed14 = t772;
    *(uint8_t*)0x7fff001fed13 = t773;
    *(uint8_t*)0x7fff001fed12 = t774;
    *(uint8_t*)0x7fff001fed11 = t775;
    *(uint64_t*)0x7fff001fed10 = v6334;

    // 0x141d94e3c: and eax, esi
    *(bytes<0>*)<sym> = t776;

    // 0x141d94e3e: add esi, r11d
    *(bytes<0>*)<sym> = t777;

    // 0x141d94e41: add esi, r8d
    *(bytes<0>*)<sym> = t778;

    // 0x141d94e44: lea edx, [rcx + rax]
    *(bytes<0>*)<sym> = t779;

    // 0x141d94e47: add eax, ebx
    *(bytes<0>*)<sym> = t780;

    // 0x141d94e49: add eax, ecx
    *(bytes<0>*)<sym> = t781;

    // 0x141d94e4b: sub eax, esi
    *(bytes<0>*)<sym> = t782;

    // 0x141d94e4d: sub esi, edx
    *(bytes<0>*)<sym> = t783;

    // 0x141d94e4f: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = t784;
    *(uint8_t*)0x7fff001fedb6 = t785;
    *(uint8_t*)0x7fff001fedb5 = t786;
    *(uint8_t*)0x7fff001fedb4 = t787;
    *(uint8_t*)0x7fff001fedb3 = t788;
    *(uint8_t*)0x7fff001fedb2 = t789;
    *(uint8_t*)0x7fff001fedb1 = t790;
    *(uint64_t*)0x7fff001fedb0 = v6414;

    // 0x141d94e53: mov ecx, dword ptr [rbp - 0x78]
    *(bytes<0>*)<sym> = t669;

    // 0x141d94e5c: movzx ecx, cl
    *(bytes<0>*)<sym> = t791;
    *(bytes<0>*)<sym> = t792;

    // 0x141d94e5f: and r14d, ecx
    *(bytes<0>*)<sym> = t793;

    // 0x141d94e62: imul r14d, eax
    *(bytes<0>*)<sym> = t794;

    // 0x141d94e66: add r14d, esi
    *(bytes<0>*)<sym> = t795;

    // 0x141d94e6b: test edi, 0x3ffffff
    *(bytes<0>*)<sym> = t796;

    // 0x141d94e74: and eax, r10d
    *(bytes<0>*)<sym> = t797;

    // 0x141d94e77: add eax, r14d
    *(bytes<0>*)<sym> = t798;

    // 0x141d94f7e: mov qword ptr [rbp - 0x88], r9
    *(uint8_t*)0x7fff001fedaf = t799;
    *(uint8_t*)0x7fff001fedae = t800;
    *(uint8_t*)0x7fff001fedad = t801;
    *(uint8_t*)0x7fff001fedac = t802;
    *(uint8_t*)0x7fff001fedab = t803;
    *(uint8_t*)0x7fff001fedaa = t804;
    *(uint8_t*)0x7fff001feda9 = t805;
    *(uint64_t*)0x7fff001feda8 = v6784;

    // 0x141d94fd6: cmp r9, rcx
    *(bytes<0>*)<sym> = t806;

    // 0x141d95008: and r9d, esi
    *(bytes<0>*)<sym> = t807;

    // 0x141d9500b: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2f = t808;
    *(uint8_t*)0x7fff001fee2e = t809;
    *(uint8_t*)0x7fff001fee2d = t810;
    *(uint8_t*)0x7fff001fee2c = t811;
    *(uint8_t*)0x7fff001fee2b = t812;
    *(uint8_t*)0x7fff001fee2a = t813;
    *(uint8_t*)0x7fff001fee29 = t814;
    *(uint64_t*)0x7fff001fee28 = v6950;

    // 0x141d95053: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7040;

    // 0x141d9507d: mov qword ptr [rbp - 0x118], rcx
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x0;
    *(uint8_t*)0x7fff001fed1b = 0x0;
    *(uint8_t*)0x7fff001fed1a = 0x0;
    *(uint8_t*)0x7fff001fed19 = 0x0;
    *(uint64_t*)0x7fff001fed18 = v7095;

    // 0x141d950c5: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v7182;

    // 0x141d9510f: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v7269;

    // 0x141d95129: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v7300;

    // 0x141d9515c: mov qword ptr [rbp - 0x78], r10
    *(uint8_t*)0x7fff001fedbf = t815;
    *(uint8_t*)0x7fff001fedbe = t816;
    *(uint8_t*)0x7fff001fedbd = t817;
    *(uint8_t*)0x7fff001fedbc = t818;
    *(uint8_t*)0x7fff001fedbb = t819;
    *(uint8_t*)0x7fff001fedba = t820;
    *(uint8_t*)0x7fff001fedb9 = t821;
    *(uint64_t*)0x7fff001fedb8 = v7371;

    // 0x141d9527b: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v7709;

    // 0x141d95298: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v7739;

    // 0x141d952cb: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t822;
    *(uint8_t*)0x7fff001fedc6 = t823;
    *(uint8_t*)0x7fff001fedc5 = t824;
    *(uint8_t*)0x7fff001fedc4 = t825;
    *(uint8_t*)0x7fff001fedc3 = t826;
    *(uint8_t*)0x7fff001fedc2 = t827;
    *(uint8_t*)0x7fff001fedc1 = t828;
    *(uint64_t*)0x7fff001fedc0 = v7810;

    // 0x141d952eb: mov qword ptr [rbp - 0x48], r9
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x31;
    *(uint8_t*)0x7fff001fedea = 0xb2;
    *(uint8_t*)0x7fff001fede9 = 0xcc;
    *(uint64_t*)0x7fff001fede8 = v7733;

    // 0x141d953de: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8141;

    // 0x141d953f9: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v8166;

    // 0x141d95408: mov qword ptr [rbp - 0xf8], r12
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v8183;

    // 0x141d9551d: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v8505;

    // 0x141d95539: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8538;

    // 0x141d955b0: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t829;
    *(uint8_t*)0x7fff001fee16 = t830;
    *(uint8_t*)0x7fff001fee15 = t831;
    *(uint8_t*)0x7fff001fee14 = t832;
    *(uint8_t*)0x7fff001fee13 = t833;
    *(uint8_t*)0x7fff001fee12 = t834;
    *(uint8_t*)0x7fff001fee11 = t835;
    *(uint64_t*)0x7fff001fee10 = v8712;

    // 0x141d9564b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v8895;

    // 0x141d95673: cmp esi, r15d
    *(bytes<0>*)<sym> = 0xfdb2ccce;

    // 0x141d95710: mov qword ptr [r10], rax
    *(uint8_t*)0x7fff001fee47 = t836;
    *(uint8_t*)0x7fff001fee46 = t837;
    *(uint8_t*)0x7fff001fee45 = t838;
    *(uint8_t*)0x7fff001fee44 = t839;
    *(uint8_t*)0x7fff001fee43 = t840;
    *(uint8_t*)0x7fff001fee42 = t841;
    *(uint8_t*)0x7fff001fee41 = t842;
    *(uint64_t*)0x7fff001fee40 = v9168;

    // 0x141d95713: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t843;
    *(uint8_t*)0x7fff001fee4e = t844;
    *(uint8_t*)0x7fff001fee4d = t845;
    *(uint8_t*)0x7fff001fee4c = t846;
    *(uint8_t*)0x7fff001fee4b = t847;
    *(uint8_t*)0x7fff001fee4a = t848;
    *(uint8_t*)0x7fff001fee49 = t849;
    *(uint64_t*)0x7fff001fee48 = v9158;

    // 0x141d95726: test r15d, 0x3ffffff
    *(bytes<0>*)<sym> = 0x3fffff3;

    // 0x141d95732: test r14d, r14d
    *(bytes<0>*)<sym> = 0xd;

    // 0x141d957a7: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t850;
    *(uint8_t*)0x7fff001fee96 = t851;
    *(uint8_t*)0x7fff001fee95 = t852;
    *(uint8_t*)0x7fff001fee94 = t853;
    *(uint8_t*)0x7fff001fee93 = t854;
    *(uint8_t*)0x7fff001fee92 = t855;
    *(uint8_t*)0x7fff001fee91 = t856;
    *(uint64_t*)0x7fff001fee90 = v9369;

    // 0x141d957fd: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t857;
    *(uint8_t*)0x7fff001feeee = t858;
    *(uint8_t*)0x7fff001feeed = t859;
    *(uint8_t*)0x7fff001feeec = t860;
    *(uint8_t*)0x7fff001feeeb = t861;
    *(uint8_t*)0x7fff001feeea = t862;
    *(uint8_t*)0x7fff001feee9 = t863;
    *(uint64_t*)0x7fff001feee8 = v9457;

    // 0x141d958fe: mov qword ptr [r10 + 0xf0], rax
    *(uint8_t*)0x7fff001fef37 = t864;
    *(uint8_t*)0x7fff001fef36 = t865;
    *(uint8_t*)0x7fff001fef35 = t866;
    *(uint8_t*)0x7fff001fef34 = t867;
    *(uint8_t*)0x7fff001fef33 = t868;
    *(uint8_t*)0x7fff001fef32 = t869;
    *(uint8_t*)0x7fff001fef31 = t870;
    *(uint64_t*)0x7fff001fef30 = v9797;

    // 0x141d95999: mov qword ptr [r10 + 0xf8], rdx
    *(uint8_t*)0x7fff001fef3f = t871;
    *(uint8_t*)0x7fff001fef3e = t872;
    *(uint8_t*)0x7fff001fef3d = t873;
    *(uint8_t*)0x7fff001fef3c = t874;
    *(uint8_t*)0x7fff001fef3b = t875;
    *(uint8_t*)0x7fff001fef3a = t876;
    *(uint8_t*)0x7fff001fef39 = t877;
    *(uint64_t*)0x7fff001fef38 = v9965;

    // 0x141d959f8: mov qword ptr [r10 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t878;
    *(uint8_t*)0x7fff001fef46 = t879;
    *(uint8_t*)0x7fff001fef45 = t880;
    *(uint8_t*)0x7fff001fef44 = t881;
    *(uint8_t*)0x7fff001fef43 = t882;
    *(uint8_t*)0x7fff001fef42 = t883;
    *(uint8_t*)0x7fff001fef41 = t884;
    *(uint64_t*)0x7fff001fef40 = v10068;

    // 0x141d95a4d: mov qword ptr [r12 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t885;
    *(uint8_t*)0x7fff001fef66 = t886;
    *(uint8_t*)0x7fff001fef65 = t887;
    *(uint8_t*)0x7fff001fef64 = t888;
    *(uint8_t*)0x7fff001fef63 = t889;
    *(uint8_t*)0x7fff001fef62 = t890;
    *(uint8_t*)0x7fff001fef61 = t891;
    *(uint64_t*)0x7fff001fef60 = v10159;

    // 0x141d95a75: mov qword ptr [r12 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t892;
    *(uint8_t*)0x7fff001fef9e = t893;
    *(uint8_t*)0x7fff001fef9d = t894;
    *(uint8_t*)0x7fff001fef9c = t895;
    *(uint8_t*)0x7fff001fef9b = t896;
    *(uint8_t*)0x7fff001fef9a = t897;
    *(uint8_t*)0x7fff001fef99 = t898;
    *(uint64_t*)0x7fff001fef98 = v10190;

    // 0x141d95b35: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t899;
    *(uint8_t*)0x7fff001fefde = t900;
    *(uint8_t*)0x7fff001fefdd = t901;
    *(uint8_t*)0x7fff001fefdc = t902;
    *(uint8_t*)0x7fff001fefdb = t903;
    *(uint8_t*)0x7fff001fefda = t904;
    *(uint8_t*)0x7fff001fefd9 = t905;
    *(uint64_t*)0x7fff001fefd8 = v10421;

    // 0x140485e25: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x48;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x140485e2a;

    // 0x140485e32: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x48;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x140485e36;

    // 0xb9146189b3630be7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t906;
    *(uint8_t*)0xb9146189b3630be7 = t906;

    // 0xb9146189b3630be9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t907;
    *(uint8_t*)0xb9146189b3630be7 = t907;

    // 0xb9146189b3630beb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t908;
    *(uint8_t*)0xb9146189b3630be7 = t908;

    // 0xb9146189b3630bed: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t909;
    *(uint8_t*)0xb9146189b3630be7 = t909;

    // 0xb9146189b3630bef: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t910;
    *(uint8_t*)0xb9146189b3630be7 = t910;

    // 0xb9146189b3630bf1: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t911;
    *(uint8_t*)0xb9146189b3630be7 = t911;

    // 0xb9146189b3630bf3: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t912;
    *(uint8_t*)0xb9146189b3630be7 = t912;

    // 0xb9146189b3630bf5: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t913;
    *(uint8_t*)0xb9146189b3630be7 = t913;

    // 0xb9146189b3630bf7: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t914;
    *(uint8_t*)0xb9146189b3630be7 = t914;

    // 0xb9146189b3630bf9: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t915;
    *(uint8_t*)0xb9146189b3630be7 = t915;

    // 0xb9146189b3630bfb: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t916;
    *(uint8_t*)0xb9146189b3630be7 = t916;

    // 0xb9146189b3630bfd: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t917;
    *(uint8_t*)0xb9146189b3630be7 = t917;

    // 0xb9146189b3630bff: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t918;
    *(uint8_t*)0xb9146189b3630be7 = t918;

    // 0xb9146189b3630c01: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t919;
    *(uint8_t*)0xb9146189b3630be7 = t919;

    // 0xb9146189b3630c03: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t920;
    *(uint8_t*)0xb9146189b3630be7 = t920;

    // 0xb9146189b3630c05: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t921;
    *(uint8_t*)0xb9146189b3630be7 = t921;

    // 0xb9146189b3630c07: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t922;
    *(uint8_t*)0xb9146189b3630be7 = t922;

    // 0xb9146189b3630c09: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t923;
    *(uint8_t*)0xb9146189b3630be7 = t923;

    // 0xb9146189b3630c0b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t924;
    *(uint8_t*)0xb9146189b3630be7 = t924;

    // 0xb9146189b3630c0d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t925;
    *(uint8_t*)0xb9146189b3630be7 = t925;

    // 0xb9146189b3630c0f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t926;
    *(uint8_t*)0xb9146189b3630be7 = t926;

    // 0xb9146189b3630c11: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t927;
    *(uint8_t*)0xb9146189b3630be7 = t927;

    // 0xb9146189b3630c13: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t928;
    *(uint8_t*)0xb9146189b3630be7 = t928;

    // 0xb9146189b3630c15: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t929;
    *(uint8_t*)0xb9146189b3630be7 = t929;

    // 0xb9146189b3630c17: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t930;
    *(uint8_t*)0xb9146189b3630be7 = t930;

    // 0xb9146189b3630c19: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t931;
    *(uint8_t*)0xb9146189b3630be7 = t931;

    // 0xb9146189b3630c1b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t932;
    *(uint8_t*)0xb9146189b3630be7 = t932;

    // 0xb9146189b3630c1d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t933;
    *(uint8_t*)0xb9146189b3630be7 = t933;

    // 0xb9146189b3630c1f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t934;
    *(uint8_t*)0xb9146189b3630be7 = t934;

    // 0xb9146189b3630c21: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t935;
    *(uint8_t*)0xb9146189b3630be7 = t935;

    // 0xb9146189b3630c23: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t936;
    *(uint8_t*)0xb9146189b3630be7 = t936;

    // 0xb9146189b3630c25: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t937;
    *(uint8_t*)0xb9146189b3630be7 = t937;

    // 0xb9146189b3630c27: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t938;
    *(uint8_t*)0xb9146189b3630be7 = t938;

    // 0xb9146189b3630c29: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t939;
    *(uint8_t*)0xb9146189b3630be7 = t939;

    // 0xb9146189b3630c2b: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t940;
    *(uint8_t*)0xb9146189b3630be7 = t940;

    // 0xb9146189b3630c2d: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t941;
    *(uint8_t*)0xb9146189b3630be7 = t941;

    // 0xb9146189b3630c2f: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t942;
    *(uint8_t*)0xb9146189b3630be7 = t942;

    // 0xb9146189b3630c31: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t943;
    *(uint8_t*)0xb9146189b3630be7 = t943;

    // 0xb9146189b3630c33: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t944;
    *(uint8_t*)0xb9146189b3630be7 = t944;

    // 0xb9146189b3630c35: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t945;
    *(uint8_t*)0xb9146189b3630be7 = t945;

    // 0xb9146189b3630c37: add byte ptr [rax], al
    *(uint8_t*)0xb9146189b3630be7 = t946;
    *(uint8_t*)0xb9146189b3630be7 = t946;
```
