# Devirtualized pseudocode — chain driver_14045c582

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045c582` |
| seed | `0xa1baafff95e1669` |
| insns_emulated | `4000` |
| expected_insns | `1847` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x1410a74e5` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 3488 |
| raw mem_writes | 3916 |
| stmts after lifting | 7404 |
| constant-only writes before fold | 4898 |
| constant-only writes after fold  | 4898 |
| byte-stores coalesced | 432 |
| stmts killed by DCE | 3874 |
| CSE duplicate RHS avoided | 34 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.16 |

## Final register state (meta.final_regs)

```
   rax = 0x124942
   rcx = 0x124942
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001febd0
   rip = 0x1410a74e7
```

## CSE common sub-expressions

```
    t1 = (v5332 ^ v5330)
    t2 = (v5334 * v5330)
    t3 = (v5345 >> 0x3c)
    t4 = (v5354 >> 0x20)
    t5 = (v5356 >> (zext<64>(extract<7:0>(v5347)) & 0x3f))
    t6 = (v5363 ^ v5341)
    t7 = (v5380 * v5330)
    t8 = (v5393 ^ v5391)
    t9 = (v5395 * v5391)
   t10 = (v5406 >> 0x3c)
   t11 = (v5415 >> 0x20)
   t12 = (v5417 >> (zext<64>(extract<7:0>(v5408)) & 0x3f))
   t13 = (v5424 ^ v5402)
   t14 = (v5431 * v5391)
   t15 = (v5387 ^ v5438)
   t16 = (v5451 ^ v5449)
   t17 = (v5453 * v5449)
   t18 = (v5464 >> 0x3c)
   t19 = (v5473 >> 0x20)
   t20 = (v5475 >> (zext<64>(extract<7:0>(v5466)) & 0x3f))
   t21 = (v5489 ^ v5442)
   t22 = (v5482 ^ v5460)
   t23 = (v5498 * v5449)
   t24 = (v5505 ^ v5438)
   t25 = (v5328 ^ v5516)
   t26 = (v5518 * v5516)
   t27 = (v5529 >> 0x3c)
   t28 = (v5538 >> 0x20)
   t29 = (v5540 >> (zext<64>(extract<7:0>(v5531)) & 0x3f))
   t30 = (v5554 ^ v5509)
   t31 = (v5556 | v5491)
   t32 = (v5547 ^ v5525)
   t33 = (v5570 * v5516)
   t34 = (v5577 ^ v5438)
   t35 = (v5588 ^ v5581)
   t36 = (v5590 | v5563)
   t37 = concat(0x0, ((v5626 == 0) ? 0x1 : 0x0))
   t38 = zext<?>(v5676)
   t39 = (v6330 ^ v6317)
   t40 = (v6354 - v6350)
   t41 = (v6309 ^ v6317)
   t42 = (v6370 - v6350)
   t43 = (v6377 - v6366)
   t44 = (v6350 + v6399)
   t45 = -(v6399)
   t46 = (v6476 + v6407)
   t47 = (v6582 * v6578)
   t48 = (v6584 + v6576)
   t49 = (v6596 - v6576)
   t50 = (v6606 * v6578)
   t51 = (v6608 + v6598)
   t52 = (v7275 - v7018)
   t53 = (v7290 + v7282)
   t54 = (v7620 - v7304)
   t55 = (v7635 + v7627)
   t56 = (v7709 - v7711)
   t57 = (v7728 + v7711)
   t58 = (v7762 - v7755)
   t59 = (v7772 + v7764)
   t60 = (v7788 + v7782)
   t61 = (v8918 ^ v8916)
   t62 = (v8920 * v8916)
   t63 = (v8931 >> 0x3c)
   t64 = (v8940 >> 0x20)
   t65 = (v8942 >> (zext<64>(extract<7:0>(v8933)) & 0x3f))
   t66 = (v8949 ^ v8927)
   t67 = (v8956 * v8916)
   t68 = (v8969 ^ v8967)
   t69 = (v8971 * v8967)
   t70 = (v8982 >> 0x3c)
   t71 = (v8991 >> 0x20)
   t72 = (v8993 >> (zext<64>(extract<7:0>(v8984)) & 0x3f))
   t73 = (v9000 ^ v8978)
   t74 = (v9007 * v8967)
   t75 = (v8963 ^ v9014)
   t76 = (v9056 ^ v9049)
   t77 = concat(0x0, ((v9070 == 1) ? 0x1 : 0x0))
   t78 = (v9087 ^ v9085)
   t79 = (v9089 * v9085)
   t80 = (v9100 >> 0x3c)
   t81 = (v9109 >> 0x20)
   t82 = (v9111 >> (zext<64>(extract<7:0>(v9102)) & 0x3f))
   t83 = (v9118 ^ v9096)
   t84 = (v9125 * v9085)
   t85 = (v9132 ^ v9014)
   t86 = (v9150 ^ v9143)
   t87 = concat(0x0, ((v9164 == 1) ? 0x1 : 0x0))
   t88 = (v9181 ^ v9179)
   t89 = (v9183 * v9179)
   t90 = (v9194 >> 0x3c)
   t91 = (v9203 >> 0x20)
   t92 = (v9205 >> (zext<64>(extract<7:0>(v9196)) & 0x3f))
   t93 = (v9212 ^ v9190)
   t94 = (v9219 * v9179)
   t95 = (v9226 ^ v9014)
   t96 = (v9237 ^ v9230)
   t97 = concat(0x0, ((v9244 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v9250)
   t99 = (v9312 ^ v9310)
  t100 = (v9316 * v9310)
  t101 = (v9327 >> 0x3c)
  t102 = (v9336 >> 0x20)
  t103 = (v9338 >> (zext<64>(extract<7:0>(v9329)) & 0x3f))
  t104 = (v9345 ^ v9323)
  t105 = (v9363 ^ v9361)
  t106 = (v9365 * v9361)
  t107 = (v9376 >> 0x3c)
  t108 = (v9385 >> 0x20)
  t109 = (v9387 >> (zext<64>(extract<7:0>(v9378)) & 0x3f))
  t110 = (v9359 * v9310)
  t111 = (v9394 ^ v9372)
  t112 = (v9405 * v9361)
  t113 = (v9412 ^ v9401)
  t114 = concat(0x0, ((v9481 == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v9485)
  t116 = (v9508 ^ v9495)
  t117 = (v9510 * v9495)
  t118 = (v9521 >> 0x3c)
  t119 = (v9530 >> 0x20)
  t120 = (v9532 >> (zext<64>(extract<7:0>(v9523)) & 0x3f))
  t121 = (v9539 ^ v9517)
  t122 = (v9546 * v9495)
  t123 = (v9553 ^ v9401)
  t124 = concat(0x0, ((v9599 == 1) ? 0x1 : 0x0))
  t125 = zext<?>(v9603)
  t126 = (v9615 ^ v9613)
  t127 = (v9617 * v9613)
  t128 = (v9628 >> 0x3c)
  t129 = (v9637 >> 0x20)
  t130 = (v9639 >> (zext<64>(extract<7:0>(v9630)) & 0x3f))
  t131 = (v9646 ^ v9624)
  t132 = (v9653 * v9613)
  t133 = (v9660 ^ v9401)
  t134 = concat(0x0, ((v9679 == 1) ? 0x1 : 0x0))
  t135 = zext<?>(v9694)
  t136 = (v9745 ^ v9743)
  t137 = (v9749 * v9743)
  t138 = (v9760 >> 0x3c)
  t139 = (v9769 >> 0x20)
  t140 = (v9771 >> (zext<64>(extract<7:0>(v9762)) & 0x3f))
  t141 = (v9778 ^ v9756)
  t142 = (v9794 ^ v9792)
  t143 = (v9796 * v9792)
  t144 = (v9807 >> 0x3c)
  t145 = (v9816 >> 0x20)
  t146 = (v9818 >> (zext<64>(extract<7:0>(v9809)) & 0x3f))
  t147 = (v9785 * v9743)
  t148 = (v9825 ^ v9803)
  t149 = (v9836 * v9792)
  t150 = (v9843 ^ v9832)
  t151 = (v9856 ^ v9854)
  t152 = (v9869 * v9854)
  t153 = (v9880 >> 0x3c)
  t154 = (v9889 >> 0x20)
  t155 = (v9891 >> (zext<64>(extract<7:0>(v9882)) & 0x3f))
  t156 = (v9905 ^ v9847)
  t157 = (v9898 ^ v9876)
  t158 = (v9914 * v9854)
  t159 = (v9921 ^ v9832)
  t160 = (v9932 ^ v9925)
  t161 = (v9934 | v9907)
  t162 = (v9950 ^ v9948)
  t163 = (v9952 * v9948)
  t164 = (v9963 >> 0x3c)
  t165 = (v9972 >> 0x20)
  t166 = (v9974 >> (zext<64>(extract<7:0>(v9965)) & 0x3f))
  t167 = (v9981 ^ v9959)
  t168 = (v9988 * v9948)
  t169 = (v9995 ^ v9832)
  t170 = (v10006 ^ v9999)
  t171 = (v10008 | v9941)
  t172 = concat(0x0, ((v10038 == 1) ? 0x1 : 0x0))
  t173 = (v9239 | v9065)
  t174 = (v10078 | v9159)
  t175 = concat(0x0, ((v10241 == 0) ? 0x1 : 0x0))
  t176 = concat(0x0, (((v10241 == 0) ? 0x1 : 0x0) | 0x1))
  t177 = concat(0x0, ((((v10241 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9))
  t178 = zext<?>(v10260)
  t179 = (v10270 * v10263)
  t180 = (v10276 + v10272)
  t181 = (v10286 * v2051)
  t182 = (v8914 ^ v10579)
  t183 = (v10581 * v10579)
  t184 = (v10592 >> 0x3c)
  t185 = (v10601 >> 0x20)
  t186 = (v10603 >> (zext<64>(extract<7:0>(v10594)) & 0x3f))
  t187 = (v10610 ^ v10588)
  t188 = (v10637 * v10579)
  t189 = (v10644 ^ v9014)
  t190 = (v10691 + v10683)
  t191 = (v10713 ^ v10734)
  t192 = (v10736 * v10734)
  t193 = (v10747 >> 0x3c)
  t194 = (v10756 >> 0x20)
  t195 = (v10758 >> (zext<64>(extract<7:0>(v10749)) & 0x3f))
  t196 = (v10765 ^ v10743)
  t197 = (v10772 * v10734)
  t198 = (v10779 ^ v9401)
  t199 = (v10824 ^ v10822)
  t200 = (v10826 * v10822)
  t201 = (v10837 >> 0x3c)
  t202 = (v10846 >> 0x20)
  t203 = (v10848 >> (zext<64>(extract<7:0>(v10839)) & 0x3f))
  t204 = (v10862 + v10814)
  t205 = (v10855 ^ v10833)
  t206 = (v10872 * v10822)
  t207 = (v10879 ^ v9832)
  t208 = (v10952 + v10944)
  t209 = (v11140 * v11142)
  t210 = (v11144 - v11148)
  t211 = (v11142 - v11148)
  t212 = (v11260 * v11262)
  t213 = (v11292 * v11262)
  t214 = (v11262 * v11272)
  t215 = zext<?>(v11695)
  t216 = zext<?>(v11705)
  t217 = zext<?>(v11708)
  t218 = (v11743 + v10783)
  t219 = zext<?>(v11816)
  t220 = (v11751 >> 0x20)
  t221 = zext<?>(v11863)
  t222 = (v13442 ^ v13438)
  t223 = (v13444 * v13438)
  t224 = (v13455 >> 0x3c)
  t225 = (v13464 >> 0x20)
  t226 = (v13466 >> (zext<64>(extract<7:0>(v13457)) & 0x3f))
  t227 = (v13482 ^ v13480)
  t228 = (v13484 * v13480)
  t229 = (v13495 >> 0x3c)
  t230 = (v13504 >> 0x20)
  t231 = (v13506 >> (zext<64>(extract<7:0>(v13497)) & 0x3f))
  t232 = (v13473 ^ v13451)
  t233 = (v13520 * v13438)
  t234 = (v13513 ^ v13491)
  t235 = (v13531 * v13480)
  t236 = (v13527 ^ v13538)
  t237 = concat(0x268c4dd91c992e, ((v13557 == 1) ? 0x1 : 0x0))
  t238 = (v13578 ^ v13565)
  t239 = (v13580 * v13565)
  t240 = (v13591 >> 0x3c)
  t241 = (v13600 >> 0x20)
  t242 = (v13602 >> (zext<64>(extract<7:0>(v13593)) & 0x3f))
  t243 = (v13609 ^ v13587)
  t244 = (v13616 * v13565)
  t245 = (v13623 ^ v13538)
  t246 = concat(0x0, ((v13660 == 1) ? 0x1 : 0x0))
  t247 = (v13679 ^ v13677)
  t248 = (v13681 * v13677)
  t249 = (v13692 >> 0x3c)
  t250 = (v13701 >> 0x20)
  t251 = (v13703 >> (zext<64>(extract<7:0>(v13694)) & 0x3f))
  t252 = (v13710 ^ v13688)
  t253 = (v13717 * v13677)
  t254 = zext<?>(v13728)
  t255 = concat(extract<63:8>(v13729), (((v13557 == 1) ? 0x1 : 0x0) & ((v13660 == 1) ? 0x1 : 0x0)))
  t256 = concat(extract<63:8>(v13729), 0x0)
  t257 = (v13724 ^ v13538)
  t258 = concat(0x0, ((v13764 == 1) ? 0x1 : 0x0))
  t259 = (v14263 ^ v14261)
  t260 = (v14265 * v14261)
  t261 = (v14276 >> 0x3c)
  t262 = (v14285 >> 0x20)
  t263 = (v14287 >> (zext<64>(extract<7:0>(v14278)) & 0x3f))
  t264 = (v14294 ^ v14272)
  t265 = (v14314 * v14261)
  t266 = (v14327 ^ v14325)
  t267 = (v14329 * v14325)
  t268 = (v14340 >> 0x3c)
  t269 = (v14349 >> 0x20)
  t270 = (v14351 >> (zext<64>(extract<7:0>(v14342)) & 0x3f))
  t271 = (v14358 ^ v14336)
  t272 = (v14365 * v14325)
  t273 = (v14372 ^ v14321)
  t274 = concat(extract<63:8>(v14001), ((v14443 == 1) ? 0x1 : 0x0))
  t275 = (v14453 ^ v14451)
  t276 = (v14455 * v14451)
  t277 = (v14466 >> 0x3c)
  t278 = (v14475 >> 0x20)
  t279 = (v14477 >> (zext<64>(extract<7:0>(v14468)) & 0x3f))
  t280 = (v14484 ^ v14462)
  t281 = (v14491 * v14451)
  t282 = (v14498 ^ v14321)
  t283 = concat(0x7fff001fee, ((v14517 == 1) ? 0x1 : 0x0))
  t284 = (v14527 ^ v14525)
  t285 = (v14529 * v14525)
  t286 = (v14540 >> 0x3c)
  t287 = (v14549 >> 0x20)
  t288 = (v14551 >> (zext<64>(extract<7:0>(v14542)) & 0x3f))
  t289 = (v14558 ^ v14536)
  t290 = (v14565 * v14525)
  t291 = (v14572 ^ v14321)
  t292 = concat(extract<63:8>(v14536), ((v14591 == 1) ? 0x1 : 0x0))
  t293 = (v14259 ^ v14599)
  t294 = (v14601 * v14599)
  t295 = (v14612 >> 0x3c)
  t296 = (v14621 >> 0x20)
  t297 = (v14623 >> (zext<64>(extract<7:0>(v14614)) & 0x3f))
  t298 = (v14630 ^ v14608)
  t299 = (v14637 * v14599)
  t300 = (v14644 ^ v14321)
  t301 = (v14684 + v14676)
  t302 = concat(0x7fff001fee, (((v14517 == 1) ? 0x1 : 0x0) & ((v14443 == 1) ? 0x1 : 0x0)))
  t303 = concat(0x7fff001fee, ((((v14517 == 1) ? 0x1 : 0x0) & ((v14443 == 1) ? 0x1 : 0x0)) & ((v14591 == 1) ? 0x1 : 0x0)))
  t304 = zext<?>(v14709)
  t305 = (v15259 ^ v15257)
  t306 = (v15261 * v15257)
  t307 = (v15272 >> 0x3c)
  t308 = (v15281 >> 0x20)
  t309 = (v15285 >> (zext<64>(extract<7:0>(v15274)) & 0x3f))
  t310 = (v15292 ^ v15283)
  t311 = (v15309 * v15257)
  t312 = (v15316 ^ v13538)
  t313 = (v15363 + v15320)
  t314 = (v15464 + v15456)
  t315 = concat(0x541859fe05c590, ((v14443 == 1) ? 0x1 : 0x0))
  t316 = concat(0x0, ((v14591 == 1) ? 0x1 : 0x0))
  t317 = concat(0x0, (((v14591 == 1) ? 0x1 : 0x0) & ((v14517 == 1) ? 0x1 : 0x0)))
  t318 = zext<?>(v15864)
  t319 = concat(extract<63:8>(v15865), 0x0)
  t320 = concat(0xab68c941b71dd5, (((v13557 == 1) ? 0x1 : 0x0) & ((v13660 == 1) ? 0x1 : 0x0)))
  t321 = (v15976 + v14648)
  t322 = (v15984 >> 0x8)
  t323 = (v16100 - v16041)
  t324 = zext<?>(v16971)
  t325 = concat(extract<63:8>(v16972), 0x0)
  t326 = (v16994 - v16947)
  t327 = concat(0x0, extract<7:0>(v15984))
  t328 = concat(0x0, (extract<7:0>(v15984) - 0x36))
  t329 = (v17236 >> 0x38)
  t330 = concat(extract<63:8>(v17238), (extract<7:0>(v17238) - 0x36))
  t331 = concat(extract<63:16>(v17238), 0x0)
  t332 = zext<?>(v17512)
  t333 = zext<?>(v17627)
  t334 = zext<?>(v17704)
  t335 = zext<?>(v17819)
  t336 = zext<?>(v18048)
  t337 = zext<?>(v18087)
  t338 = zext<?>(v18202)
  t339 = zext<?>(v18317)
  t340 = (v20527 ^ v20523)
  t341 = (v20529 * v20523)
  t342 = (v20540 >> 0x3c)
  t343 = (v20549 >> 0x20)
  t344 = (v20551 >> (zext<64>(extract<7:0>(v20542)) & 0x3f))
  t345 = (v20558 ^ v20536)
  t346 = (v20585 * v20523)
  t347 = (v20598 ^ v20596)
  t348 = (v20600 * v20596)
  t349 = (v20611 >> 0x3c)
  t350 = (v20620 >> 0x20)
  t351 = (v20622 >> (zext<64>(extract<7:0>(v20613)) & 0x3f))
  t352 = (v20629 ^ v20607)
  t353 = (v20636 * v20596)
  t354 = (v20643 ^ v20592)
  t355 = (v20668 ^ v20661)
  t356 = concat(0xa9255e3e034eca, ((v20675 == 1) ? 0x1 : 0x0))
  t357 = (v20696 ^ v20694)
  t358 = (v20700 * v20694)
  t359 = (v20711 >> 0x3c)
  t360 = (v20720 >> 0x20)
  t361 = (v20722 >> (zext<64>(extract<7:0>(v20713)) & 0x3f))
  t362 = (v20729 ^ v20707)
  t363 = (v20736 * v20694)
  t364 = (v20743 ^ v20592)
  t365 = (v20754 ^ v20747)
  t366 = concat(0x0, ((v20768 == 1) ? 0x1 : 0x0))
  t367 = zext<?>(v20783)
  t368 = (v20795 ^ v20793)
  t369 = (v20797 * v20793)
  t370 = (v20808 >> 0x3c)
  t371 = (v20817 >> 0x20)
  t372 = (v20819 >> (zext<64>(extract<7:0>(v20810)) & 0x3f))
  t373 = (v20826 ^ v20804)
  t374 = (v20833 * v20793)
  t375 = (v20840 ^ v20592)
  t376 = concat(extract<63:8>(v20851), (((v20768 == 1) ? 0x1 : 0x0) & ((v20675 == 1) ? 0x1 : 0x0)))
  t377 = (v20860 ^ v20844)
  t378 = concat(0x0, ((v20867 == 1) ? 0x1 : 0x0))
  t379 = zext<?>(v20892)
  t380 = zext<?>(v20902)
  t381 = zext<?>(v20910)
  t382 = (v21012 * v20918)
  t383 = (v21149 - v21066)
  t384 = (v21506 - v21066)
  t385 = (v21524 + v21516)
  t386 = (v21634 - v21066)
  t387 = (v21660 + v21652)
  t388 = (v21704 - v21696)
  t389 = (v21718 ^ v21714)
  t390 = (v21720 * v21714)
  t391 = (v21731 >> 0x3c)
  t392 = (v21740 >> 0x20)
  t393 = (v21742 >> (zext<64>(extract<7:0>(v21733)) & 0x3f))
  t394 = (v21758 ^ v21756)
  t395 = (v21760 * v21756)
  t396 = (v21771 >> 0x3c)
  t397 = (v21780 >> 0x20)
  t398 = (v21782 >> (zext<64>(extract<7:0>(v21773)) & 0x3f))
  t399 = (v21749 ^ v21727)
  t400 = (v21796 * v21714)
  t401 = (v21789 ^ v21767)
  t402 = (v21807 * v21756)
  t403 = (v21803 ^ v21814)
  t404 = (v21825 ^ v21818)
  t405 = (v21836 ^ v21834)
  t406 = (v21838 * v21834)
  t407 = (v21849 >> 0x3c)
  t408 = (v21858 >> 0x20)
  t409 = (v21860 >> (zext<64>(extract<7:0>(v21851)) & 0x3f))
  t410 = (v21867 ^ v21845)
  t411 = (v21874 * v21834)
  t412 = (v21881 ^ v21814)
  t413 = (v21892 ^ v21885)
  t414 = (v21894 | v21827)
  t415 = concat(0x1b563b, ((v21936 == 1) ? 0x1 : 0x0))
  t416 = (v21949 ^ v21947)
  t417 = (v21951 * v21947)
  t418 = (v21962 >> 0x3c)
  t419 = (v21971 >> 0x20)
  t420 = (v21973 >> (zext<64>(extract<7:0>(v21964)) & 0x3f))
  t421 = (v21980 ^ v21958)
  t422 = (v21987 * v21947)
  t423 = (v21994 ^ v21814)
  t424 = concat(0x0, ((v22013 == 1) ? 0x1 : 0x0))
  t425 = (v21716 ^ v22030)
  t426 = (v22032 * v22030)
  t427 = (v22043 >> 0x3c)
  t428 = (v22052 >> 0x20)
  t429 = (v22054 >> (zext<64>(extract<7:0>(v22045)) & 0x3f))
  t430 = (v22061 ^ v22039)
  t431 = (v22068 * v22030)
  t432 = (v22075 ^ v21814)
  t433 = (v22079 - v21066)
  t434 = (v22126 + v22118)
  t435 = (v21066 + v18613)
  t436 = (v22160 + v22227)
  t437 = (v22392 * v22394)
  t438 = (v22394 - v22384)
  t439 = (v22411 + v22419)
  t440 = (v22431 * v22421)
  t441 = (v22396 - v22384)
  t442 = (v22437 - v22433)
  t443 = (v22445 + v22419)
  t444 = (v22421 - v22433)
  t445 = (v22433 + v22384)
  t446 = (v22530 + v22522)
  t447 = (v22653 * v22643)
  t448 = -(v22660)
  t449 = (v22930 - v22922)
  t450 = -(v22922)
  t451 = (v23588 * v20911)
  t452 = (v23570 - v23596)
  t453 = (v23608 + v23596)
  t454 = (v23626 + v23600)
  t455 = (v23660 + v23642)
  t456 = (v23692 + v23684)
  t457 = extract<63:56>(v2048)
  t458 = extract<55:48>(v2048)
  t459 = extract<47:40>(v2048)
  t460 = extract<39:32>(v2048)
  t461 = extract<31:24>(v2048)
  t462 = extract<23:16>(v2048)
  t463 = extract<15:8>(v2048)
  t464 = extract<63:56>(v2050)
  t465 = extract<55:48>(v2050)
  t466 = extract<47:40>(v2050)
  t467 = extract<39:32>(v2050)
  t468 = extract<31:24>(v2050)
  t469 = extract<23:16>(v2050)
  t470 = extract<15:8>(v2050)
  t471 = extract<63:56>(v2054)
  t472 = extract<55:48>(v2054)
  t473 = extract<47:40>(v2054)
  t474 = extract<39:32>(v2054)
  t475 = extract<31:24>(v2054)
  t476 = extract<23:16>(v2054)
  t477 = extract<15:8>(v2054)
  t478 = extract<63:56>(v2058)
  t479 = extract<55:48>(v2058)
  t480 = extract<47:40>(v2058)
  t481 = extract<39:32>(v2058)
  t482 = extract<31:24>(v2058)
  t483 = extract<23:16>(v2058)
  t484 = extract<15:8>(v2058)
  t485 = extract<63:56>(v2056)
  t486 = extract<55:48>(v2056)
  t487 = extract<47:40>(v2056)
  t488 = extract<39:32>(v2056)
  t489 = extract<31:24>(v2056)
  t490 = extract<23:16>(v2056)
  t491 = extract<15:8>(v2056)
  t492 = extract<63:56>(v2051)
  t493 = extract<55:48>(v2051)
  t494 = extract<47:40>(v2051)
  t495 = extract<39:32>(v2051)
  t496 = extract<31:24>(v2051)
  t497 = extract<23:16>(v2051)
  t498 = extract<15:8>(v2051)
  t499 = extract<63:56>(v2053)
  t500 = extract<55:48>(v2053)
  t501 = extract<47:40>(v2053)
  t502 = extract<39:32>(v2053)
  t503 = extract<31:24>(v2053)
  t504 = extract<23:16>(v2053)
  t505 = extract<15:8>(v2053)
  t506 = extract<63:56>(v2055)
  t507 = extract<55:48>(v2055)
  t508 = extract<47:40>(v2055)
  t509 = extract<39:32>(v2055)
  t510 = extract<31:24>(v2055)
  t511 = extract<23:16>(v2055)
  t512 = extract<15:8>(v2055)
  t513 = extract<63:56>(v2057)
  t514 = extract<55:48>(v2057)
  t515 = extract<47:40>(v2057)
  t516 = extract<39:32>(v2057)
  t517 = extract<31:24>(v2057)
  t518 = extract<23:16>(v2057)
  t519 = extract<15:8>(v2057)
  t520 = extract<63:56>(v2403)
  t521 = extract<55:48>(v2403)
  t522 = extract<47:40>(v2403)
  t523 = extract<39:32>(v2403)
  t524 = extract<31:24>(v2403)
  t525 = extract<23:16>(v2403)
  t526 = extract<15:8>(v2403)
  t527 = extract<63:56>(v2059)
  t528 = extract<55:48>(v2059)
  t529 = extract<47:40>(v2059)
  t530 = extract<39:32>(v2059)
  t531 = extract<31:24>(v2059)
  t532 = extract<23:16>(v2059)
  t533 = extract<15:8>(v2059)
  t534 = extract<63:56>(v2049)
  t535 = extract<55:48>(v2049)
  t536 = extract<47:40>(v2049)
  t537 = extract<39:32>(v2049)
  t538 = extract<31:24>(v2049)
  t539 = extract<23:16>(v2049)
  t540 = extract<15:8>(v2049)
  t541 = (extract<31:0>(v5628) & 0x1)
  t542 = extract<63:56>(v6317)
  t543 = extract<55:48>(v6317)
  t544 = extract<47:40>(v6317)
  t545 = extract<39:32>(v6317)
  t546 = extract<31:24>(v6317)
  t547 = extract<23:16>(v6317)
  t548 = extract<15:8>(v6317)
  t549 = extract<63:56>(v6332)
  t550 = extract<55:48>(v6332)
  t551 = extract<47:40>(v6332)
  t552 = extract<39:32>(v6332)
  t553 = extract<31:24>(v6332)
  t554 = extract<23:16>(v6332)
  t555 = extract<15:8>(v6332)
  t556 = extract<63:56>(v6480)
  t557 = extract<55:48>(v6480)
  t558 = extract<47:40>(v6480)
  t559 = extract<39:32>(v6480)
  t560 = extract<31:24>(v6480)
  t561 = extract<23:16>(v6480)
  t562 = extract<15:8>(v6480)
  t563 = extract<63:56>(v7020)
  t564 = extract<55:48>(v7020)
  t565 = extract<47:40>(v7020)
  t566 = extract<39:32>(v7020)
  t567 = extract<31:24>(v7020)
  t568 = extract<23:16>(v7020)
  t569 = extract<15:8>(v7020)
  t570 = extract<63:56>(v7441)
  t571 = extract<55:48>(v7441)
  t572 = extract<47:40>(v7441)
  t573 = extract<39:32>(v7441)
  t574 = extract<31:24>(v7441)
  t575 = extract<23:16>(v7441)
  t576 = extract<15:8>(v7441)
  t577 = extract<63:56>(v6624)
  t578 = extract<55:48>(v6624)
  t579 = extract<47:40>(v6624)
  t580 = extract<39:32>(v6624)
  t581 = extract<31:24>(v6624)
  t582 = extract<23:16>(v6624)
  t583 = extract<15:8>(v6624)
  t584 = extract<63:56>(v7651)
  t585 = extract<55:48>(v7651)
  t586 = extract<47:40>(v7651)
  t587 = extract<39:32>(v7651)
  t588 = extract<31:24>(v7651)
  t589 = extract<23:16>(v7651)
  t590 = extract<15:8>(v7651)
  t591 = extract<63:56>(v7734)
  t592 = extract<55:48>(v7734)
  t593 = extract<47:40>(v7734)
  t594 = extract<39:32>(v7734)
  t595 = extract<31:24>(v7734)
  t596 = extract<23:16>(v7734)
  t597 = extract<15:8>(v7734)
  t598 = extract<63:56>(v7796)
  t599 = extract<55:48>(v7796)
  t600 = extract<47:40>(v7796)
  t601 = extract<39:32>(v7796)
  t602 = extract<31:24>(v7796)
  t603 = extract<23:16>(v7796)
  t604 = extract<15:8>(v7796)
  t605 = extract<63:56>(v8354)
  t606 = extract<55:48>(v8354)
  t607 = extract<47:40>(v8354)
  t608 = extract<39:32>(v8354)
  t609 = extract<31:24>(v8354)
  t610 = extract<23:16>(v8354)
  t611 = extract<15:8>(v8354)
  t612 = extract<63:56>(v9065)
  t613 = extract<55:48>(v9065)
  t614 = extract<47:40>(v9065)
  t615 = extract<39:32>(v9065)
  t616 = extract<31:24>(v9065)
  t617 = extract<23:16>(v9065)
  t618 = extract<15:8>(v9065)
  t619 = extract<63:56>(v9159)
  t620 = extract<55:48>(v9159)
  t621 = extract<47:40>(v9159)
  t622 = extract<39:32>(v9159)
  t623 = extract<31:24>(v9159)
  t624 = extract<23:16>(v9159)
  t625 = extract<15:8>(v9159)
  t626 = (extract<31:0>(v9248) & extract<31:0>(v9177))
  t627 = (v9459 - v9466)
  t628 = extract<31:0>(v9483)
  t629 = extract<63:56>(v9314)
  t630 = extract<55:48>(v9314)
  t631 = extract<47:40>(v9314)
  t632 = extract<39:32>(v9314)
  t633 = extract<31:24>(v9314)
  t634 = extract<23:16>(v9314)
  t635 = extract<15:8>(v9314)
  t636 = extract<63:56>(v9401)
  t637 = extract<55:48>(v9401)
  t638 = extract<47:40>(v9401)
  t639 = extract<39:32>(v9401)
  t640 = extract<31:24>(v9401)
  t641 = extract<23:16>(v9401)
  t642 = extract<15:8>(v9401)
  t643 = (v9566 - v9584)
  t644 = extract<31:0>(v9601)
  t645 = (v9664 - v9671)
  t646 = ((v9679 == 1) ? 0x1 : 0x0)
  t647 = extract<31:0>(v9683)
  t648 = (v9603 & extract<31:0>(v9683))
  t649 = extract<63:56>(v9747)
  t650 = extract<55:48>(v9747)
  t651 = extract<47:40>(v9747)
  t652 = extract<39:32>(v9747)
  t653 = extract<31:24>(v9747)
  t654 = extract<23:16>(v9747)
  t655 = extract<15:8>(v9747)
  t656 = ((((v10241 == 0) ? 0x1 : 0x0) | 0x1) & 0xe9)
  t657 = zext<?>(v10259)
  t658 = extract<63:56>(v10306)
  t659 = extract<55:48>(v10306)
  t660 = extract<47:40>(v10306)
  t661 = extract<39:32>(v10306)
  t662 = extract<31:24>(v10306)
  t663 = extract<23:16>(v10306)
  t664 = extract<15:8>(v10306)
  t665 = extract<63:56>(v10321)
  t666 = extract<55:48>(v10321)
  t667 = extract<47:40>(v10321)
  t668 = extract<39:32>(v10321)
  t669 = extract<31:24>(v10321)
  t670 = extract<23:16>(v10321)
  t671 = extract<15:8>(v10321)
  t672 = extract<63:56>(v10349)
  t673 = extract<55:48>(v10349)
  t674 = extract<47:40>(v10349)
  t675 = extract<39:32>(v10349)
  t676 = extract<31:24>(v10349)
  t677 = extract<23:16>(v10349)
  t678 = extract<15:8>(v10349)
  t679 = extract<63:56>(v10362)
  t680 = extract<55:48>(v10362)
  t681 = extract<47:40>(v10362)
  t682 = extract<39:32>(v10362)
  t683 = extract<31:24>(v10362)
  t684 = extract<23:16>(v10362)
  t685 = extract<15:8>(v10362)
  t686 = extract<63:56>(v10375)
  t687 = extract<55:48>(v10375)
  t688 = extract<47:40>(v10375)
  t689 = extract<39:32>(v10375)
  t690 = extract<31:24>(v10375)
  t691 = extract<23:16>(v10375)
  t692 = extract<15:8>(v10375)
  t693 = extract<63:56>(v10530)
  t694 = extract<55:48>(v10530)
  t695 = extract<47:40>(v10530)
  t696 = extract<39:32>(v10530)
  t697 = extract<31:24>(v10530)
  t698 = extract<23:16>(v10530)
  t699 = extract<15:8>(v10530)
  t700 = extract<63:56>(v10715)
  t701 = extract<55:48>(v10715)
  t702 = extract<47:40>(v10715)
  t703 = extract<39:32>(v10715)
  t704 = extract<31:24>(v10715)
  t705 = extract<23:16>(v10715)
  t706 = extract<15:8>(v10715)
  t707 = extract<63:56>(v11190)
  t708 = extract<55:48>(v11190)
  t709 = extract<47:40>(v11190)
  t710 = extract<39:32>(v11190)
  t711 = extract<31:24>(v11190)
  t712 = extract<23:16>(v11190)
  t713 = extract<15:8>(v11190)
  t714 = extract<63:56>(v11346)
  t715 = extract<55:48>(v11346)
  t716 = extract<47:40>(v11346)
  t717 = extract<39:32>(v11346)
  t718 = extract<31:24>(v11346)
  t719 = extract<23:16>(v11346)
  t720 = extract<15:8>(v11346)
  t721 = extract<63:56>(v11396)
  t722 = extract<55:48>(v11396)
  t723 = extract<47:40>(v11396)
  t724 = extract<39:32>(v11396)
  t725 = extract<31:24>(v11396)
  t726 = extract<23:16>(v11396)
  t727 = extract<15:8>(v11396)
  t728 = extract<63:56>(v11621)
  t729 = extract<55:48>(v11621)
  t730 = extract<47:40>(v11621)
  t731 = extract<39:32>(v11621)
  t732 = extract<31:24>(v11621)
  t733 = extract<23:16>(v11621)
  t734 = extract<15:8>(v11621)
  t735 = (v11705 & extract<31:0>(v9483))
  t736 = (0xeaba4312 + extract<31:0>(v11751))
  t737 = (extract<31:0>(v11856) - 0x403b8838)
  t738 = extract<63:56>(v12290)
  t739 = extract<55:48>(v12290)
  t740 = extract<47:40>(v12290)
  t741 = extract<39:32>(v12290)
  t742 = extract<31:24>(v12290)
  t743 = extract<23:16>(v12290)
  t744 = extract<15:8>(v12290)
  t745 = extract<63:56>(v12296)
  t746 = extract<55:48>(v12296)
  t747 = extract<47:40>(v12296)
  t748 = extract<39:32>(v12296)
  t749 = extract<31:24>(v12296)
  t750 = extract<23:16>(v12296)
  t751 = extract<15:8>(v12296)
  t752 = extract<63:56>(v12302)
  t753 = extract<55:48>(v12302)
  t754 = extract<47:40>(v12302)
  t755 = extract<39:32>(v12302)
  t756 = extract<31:24>(v12302)
  t757 = extract<23:16>(v12302)
  t758 = extract<15:8>(v12302)
  t759 = extract<63:56>(v12310)
  t760 = extract<55:48>(v12310)
  t761 = extract<47:40>(v12310)
  t762 = extract<39:32>(v12310)
  t763 = extract<31:24>(v12310)
  t764 = extract<23:16>(v12310)
  t765 = extract<15:8>(v12310)
  t766 = extract<63:56>(v12340)
  t767 = extract<55:48>(v12340)
  t768 = extract<47:40>(v12340)
  t769 = extract<39:32>(v12340)
  t770 = extract<31:24>(v12340)
  t771 = extract<23:16>(v12340)
  t772 = extract<15:8>(v12340)
  t773 = extract<63:56>(v12320)
  t774 = extract<55:48>(v12320)
  t775 = extract<47:40>(v12320)
  t776 = extract<39:32>(v12320)
  t777 = extract<31:24>(v12320)
  t778 = extract<23:16>(v12320)
  t779 = extract<15:8>(v12320)
  t780 = extract<63:56>(v12324)
  t781 = extract<55:48>(v12324)
  t782 = extract<47:40>(v12324)
  t783 = extract<39:32>(v12324)
  t784 = extract<31:24>(v12324)
  t785 = extract<23:16>(v12324)
  t786 = extract<15:8>(v12324)
  t787 = extract<63:56>(v12332)
  t788 = extract<55:48>(v12332)
  t789 = extract<47:40>(v12332)
  t790 = extract<39:32>(v12332)
  t791 = extract<31:24>(v12332)
  t792 = extract<23:16>(v12332)
  t793 = extract<15:8>(v12332)
  t794 = extract<63:56>(v12712)
  t795 = extract<55:48>(v12712)
  t796 = extract<47:40>(v12712)
  t797 = extract<39:32>(v12712)
  t798 = extract<31:24>(v12712)
  t799 = extract<23:16>(v12712)
  t800 = extract<15:8>(v12712)
  t801 = extract<63:56>(v12342)
  t802 = extract<55:48>(v12342)
  t803 = extract<47:40>(v12342)
  t804 = extract<39:32>(v12342)
  t805 = extract<31:24>(v12342)
  t806 = extract<23:16>(v12342)
  t807 = extract<15:8>(v12342)
  t808 = (v13542 - v13549)
  t809 = ((v13557 == 1) ? 0x1 : 0x0)
  t810 = extract<63:56>(v13440)
  t811 = extract<55:48>(v13440)
  t812 = extract<47:40>(v13440)
  t813 = extract<39:32>(v13440)
  t814 = extract<31:24>(v13440)
  t815 = extract<23:16>(v13440)
  t816 = extract<15:8>(v13440)
  t817 = extract<63:56>(v13538)
  t818 = extract<55:48>(v13538)
  t819 = extract<47:40>(v13538)
  t820 = extract<39:32>(v13538)
  t821 = extract<31:24>(v13538)
  t822 = extract<23:16>(v13538)
  t823 = extract<15:8>(v13538)
  t824 = (v13627 - v13645)
  t825 = extract<31:0>(v13559)
  t826 = (((v13557 == 1) ? 0x1 : 0x0) & ((v13660 == 1) ? 0x1 : 0x0))
  t827 = (v13749 - v13756)
  t828 = extract<31:0>(v13774)
  t829 = extract<63:56>(v14001)
  t830 = extract<55:48>(v14001)
  t831 = extract<47:40>(v14001)
  t832 = extract<39:32>(v14001)
  t833 = extract<31:24>(v14001)
  t834 = extract<23:16>(v14001)
  t835 = extract<15:8>(v14001)
  t836 = (v14428 - v14435)
  t837 = ((v14443 == 1) ? 0x1 : 0x0)
  t838 = (v14502 - v14509)
  t839 = ((v14517 == 1) ? 0x1 : 0x0)
  t840 = (v14576 - v14583)
  t841 = ((v14591 == 1) ? 0x1 : 0x0)
  t842 = extract<63:56>(v14648)
  t843 = extract<55:48>(v14648)
  t844 = extract<47:40>(v14648)
  t845 = extract<39:32>(v14648)
  t846 = extract<31:24>(v14648)
  t847 = extract<23:16>(v14648)
  t848 = extract<15:8>(v14648)
  t849 = ((((v14517 == 1) ? 0x1 : 0x0) & ((v14443 == 1) ? 0x1 : 0x0)) & ((v14591 == 1) ? 0x1 : 0x0))
  t850 = zext<?>(v14708)
  t851 = extract<63:56>(v15371)
  t852 = extract<55:48>(v15371)
  t853 = extract<47:40>(v15371)
  t854 = extract<39:32>(v15371)
  t855 = extract<31:24>(v15371)
  t856 = extract<23:16>(v15371)
  t857 = extract<15:8>(v15371)
  t858 = extract<63:56>(v15546)
  t859 = extract<55:48>(v15546)
  t860 = extract<47:40>(v15546)
  t861 = extract<39:32>(v15546)
  t862 = extract<31:24>(v15546)
  t863 = extract<23:16>(v15546)
  t864 = extract<15:8>(v15546)
  t865 = extract<31:0>(v15867)
  t866 = extract<7:0>(v15984)
  t867 = concat(v15549, v15550, v15551, v15552, v15553, v15554, v15555, v15556, v15536, v15537, v15538, v15539, v15540, v15541, v15542, v15543)
  t868 = concat(v12452, v12453, v12454, v12455, v12456, v12457, v12458, v12459, v12433, v12434, v12435, v12436, v12437, v12438, v12439, v12440)
  t869 = concat(v12493, v12494, v12495, v12496, v12497, v12498, v12499, v12500, v12474, v12475, v12476, v12477, v12478, v12479, v12480, v12481)
  t870 = concat(v12542, v12543, v12544, v12545, v12546, v12547, v12548, v12549, v12523, v12524, v12525, v12526, v12527, v12528, v12529, v12530)
  t871 = concat(v12759, v12760, v12761, v12762, v12763, v12764, v12765, v12766, v12740, v12741, v12742, v12743, v12744, v12745, v12746, v12747)
  t872 = concat(v12781, v12782, v12783, v12784, v12785, v12786, v12787, v12788, v16645, v16646, v16647, v16648, v16649, v16650, v16651, v16652)
  t873 = concat(v16757, v16758, v16759, v16760, v16761, v16762, v16763, v16764, v12833, v12834, v12835, v12836, v12837, v12838, v12839, v12840)
  t874 = concat(v12904, v12905, v12906, v12907, v12908, v12909, v12910, v12911, v12893, v12894, v12895, v12896, v12897, v12898, v12899, v12900)
  t875 = extract<63:56>(v17475)
  t876 = extract<55:48>(v17475)
  t877 = extract<47:40>(v17475)
  t878 = extract<39:32>(v17475)
  t879 = extract<31:24>(v17475)
  t880 = extract<23:16>(v17475)
  t881 = extract<15:8>(v17475)
  t882 = extract<63:56>(v18626)
  t883 = extract<55:48>(v18626)
  t884 = extract<47:40>(v18626)
  t885 = extract<39:32>(v18626)
  t886 = extract<31:24>(v18626)
  t887 = extract<23:16>(v18626)
  t888 = extract<15:8>(v18626)
  t889 = extract<63:56>(v18639)
  t890 = extract<55:48>(v18639)
  t891 = extract<47:40>(v18639)
  t892 = extract<39:32>(v18639)
  t893 = extract<31:24>(v18639)
  t894 = extract<23:16>(v18639)
  t895 = extract<15:8>(v18639)
  t896 = extract<63:56>(v18795)
  t897 = extract<55:48>(v18795)
  t898 = extract<47:40>(v18795)
  t899 = extract<39:32>(v18795)
  t900 = extract<31:24>(v18795)
  t901 = extract<23:16>(v18795)
  t902 = extract<15:8>(v18795)
  t903 = extract<63:56>(v20670)
  t904 = extract<55:48>(v20670)
  t905 = extract<47:40>(v20670)
  t906 = extract<39:32>(v20670)
  t907 = extract<31:24>(v20670)
  t908 = extract<23:16>(v20670)
  t909 = extract<15:8>(v20670)
  t910 = ((v20675 == 1) ? 0x1 : 0x0)
  t911 = extract<63:56>(v20763)
  t912 = extract<55:48>(v20763)
  t913 = extract<47:40>(v20763)
  t914 = extract<39:32>(v20763)
  t915 = extract<31:24>(v20763)
  t916 = extract<23:16>(v20763)
  t917 = extract<15:8>(v20763)
  t918 = extract<31:0>(v20781)
  t919 = ((v20768 == 1) ? 0x1 : 0x0)
  t920 = extract<63:56>(v20862)
  t921 = extract<55:48>(v20862)
  t922 = extract<47:40>(v20862)
  t923 = extract<39:32>(v20862)
  t924 = extract<31:24>(v20862)
  t925 = extract<23:16>(v20862)
  t926 = extract<15:8>(v20862)
  t927 = extract<31:0>(v20882)
  t928 = (((v20768 == 1) ? 0x1 : 0x0) & ((v20675 == 1) ? 0x1 : 0x0))
  t929 = zext<?>(v20891)
  t930 = extract<31:24>(v20892)
  t931 = extract<23:16>(v20892)
  t932 = extract<15:8>(v20892)
  t933 = (v20892 & extract<31:0>(v20882))
  t934 = (v20902 | 0x1)
  t935 = extract<63:56>(v20911)
  t936 = extract<55:48>(v20911)
  t937 = extract<47:40>(v20911)
  t938 = extract<39:32>(v20911)
  t939 = extract<31:24>(v20910)
  t940 = extract<23:16>(v20910)
  t941 = extract<15:8>(v20910)
  t942 = (v21998 - v22005)
  t943 = extract<63:56>(v22237)
  t944 = extract<55:48>(v22237)
  t945 = extract<47:40>(v22237)
  t946 = extract<39:32>(v22237)
  t947 = extract<31:24>(v22237)
  t948 = extract<23:16>(v22237)
  t949 = extract<15:8>(v22237)
  t950 = extract<63:56>(v22396)
  t951 = extract<55:48>(v22396)
  t952 = extract<47:40>(v22396)
  t953 = extract<39:32>(v22396)
  t954 = extract<31:24>(v22396)
  t955 = extract<23:16>(v22396)
  t956 = extract<15:8>(v22396)
  t957 = extract<63:56>(v22566)
  t958 = extract<55:48>(v22566)
  t959 = extract<47:40>(v22566)
  t960 = extract<39:32>(v22566)
  t961 = extract<31:24>(v22566)
  t962 = extract<23:16>(v22566)
  t963 = extract<15:8>(v22566)
  t964 = extract<63:56>(v22974)
  t965 = extract<55:48>(v22974)
  t966 = extract<47:40>(v22974)
  t967 = extract<39:32>(v22974)
  t968 = extract<31:24>(v22974)
  t969 = extract<23:16>(v22974)
  t970 = extract<15:8>(v22974)
  t971 = extract<63:56>(v23706)
  t972 = extract<55:48>(v23706)
  t973 = extract<47:40>(v23706)
  t974 = extract<39:32>(v23706)
  t975 = extract<31:24>(v23706)
  t976 = extract<23:16>(v23706)
  t977 = extract<15:8>(v23706)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14168b352: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e8824a: mov rbp, rsp
    rbp = v2770;

    // 0x141e88254: mov rcx, r12
    rcx = v2673;

    // 0x141e8825b: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x141e88263: mov r12, qword ptr [r12 + 0xf0]
    r12 = v2406;

    // 0x141e8826b: mov r14, qword ptr [rcx + 0x198]
    r14 = v2731;

    // 0x141e882a6: mov rdx, rax
    rdx = v2848;

    // 0x141e882a9: xor rdx, r8
    rdx = v2850;

    // 0x141e882b0: mov rcx, rdx
    rcx = v2861;

    // 0x141e882b7: mov rsi, rdx
    rsi = v2861;

    // 0x141e882ce: mov r10, rax
    r10 = v2848;

    // 0x141e882d1: xor r10, r9
    r10 = v2897;

    // 0x141e882d8: mov rcx, r10
    rcx = v2908;

    // 0x141e882df: mov rdx, r10
    rdx = v2908;

    // 0x141e8831a: mov r9, rax
    r9 = v2848;

    // 0x141e8831d: xor r9, rsi
    r9 = v2988;

    // 0x141e88324: mov rcx, r9
    rcx = v2999;

    // 0x141e8832b: mov r10, r9
    r10 = v2999;

    // 0x141e8835b: or rcx, r8
    rcx = v2968;

    // 0x141e8836b: mov r8, rax
    r8 = v2848;

    // 0x141e8836e: xor r8, rsi
    r8 = v3091;

    // 0x141e88375: mov rcx, r8
    rcx = v3102;

    // 0x141e8837c: mov r9, r8
    r9 = v3102;

    // 0x141e883b1: mov r10, rsi
    r10 = v3186;

    // 0x141e883be: mov r9, rax
    r9 = v2848;

    // 0x141e883c1: xor r9, r8
    r9 = v3190;

    // 0x141e883c8: mov rcx, r9
    rcx = v3201;

    // 0x141e883cf: mov rsi, r9
    rsi = v3201;

    // 0x141e883dc: mov r15, r10
    r15 = v3230;

    // 0x141e883f4: mov r9, rax
    r9 = v2848;

    // 0x141e883f7: xor r9, r8
    r9 = v3261;

    // 0x141e883fe: mov rcx, r9
    rcx = v3272;

    // 0x141e88405: mov r10, r9
    r10 = v3272;

    // 0x141e88430: mov r10, rax
    r10 = v2848;

    // 0x141e88433: xor r10, r9
    r10 = v3328;

    // 0x141e8843a: mov rcx, r10
    rcx = v3339;

    // 0x141e88441: mov r11, r10
    r11 = v3339;

    // 0x141e88478: mov r9, rax
    r9 = v2848;

    // 0x141e8847b: xor r9, r8
    r9 = v3422;

    // 0x141e88482: mov rcx, r9
    rcx = v3433;

    // 0x141e88489: mov r10, r9
    r10 = v3433;

    // 0x141e884bb: mov r8, rcx
    r8 = v3504;

    // 0x141e884be: mov r9, rcx
    r9 = v3504;

    // 0x141e884c5: or r8, r15
    r8 = v3237;

    // 0x141e884c8: imul r8, rdi
    r8 = v2840;

    // 0x141e884cc: mov r15, r8
    r15 = v3533;

    // 0x141e884ed: mov r13, rdi
    r13 = v3578;

    // 0x141e8851a: mov rdi, qword ptr [rbp - 0x18]
    rdi = v2673;

    // 0x141e8851e: mov rdi, qword ptr [rdi + 0xc0]
    rdi = v2390;

    // 0x141e88540: add rdi, r8
    rdi = v3643;

    // 0x141e88554: mov r9, r12
    r9 = v2807;

    // 0x141e88557: xor r9, rdi
    r9 = v3674;

    // 0x141e8855e: mov rcx, r9
    rcx = v3685;

    // 0x141e88565: mov r8, r9
    r8 = v3685;

    // 0x141e8856c: shr r8, cl
    r8 = v3700;

    // 0x141e8857c: mov r11, r12
    r11 = v2807;

    // 0x141e8857f: xor r11, r10
    r11 = v3721;

    // 0x141e88586: mov rcx, r11
    rcx = v3732;

    // 0x141e8858d: mov r9, r11
    r9 = v3732;

    // 0x141e885af: mov r11, r12
    r11 = v2807;

    // 0x141e885b2: xor r11, r10
    r11 = v3783;

    // 0x141e885b9: mov rcx, r11
    rcx = v3794;

    // 0x141e885c0: mov rbx, r11
    rbx = v3794;

    // 0x141e885ee: mov r14, rcx
    r14 = v3853;

    // 0x141e88602: mov r10, r12
    r10 = v2807;

    // 0x141e88605: xor r10, r9
    r10 = v3873;

    // 0x141e8860c: mov rcx, r10
    rcx = v3884;

    // 0x141e88613: mov r11, r10
    r11 = v3884;

    // 0x141e8864f: imul rcx, r13
    rcx = v3963;

    // 0x141e88653: mov r15, r13
    r15 = v3580;

    // 0x141e8865f: mov rcx, r10
    rcx = v3933;

    // 0x141e88672: mov r10, r12
    r10 = v2807;

    // 0x141e88679: xor r10, r9
    r10 = v4006;

    // 0x141e88680: mov rcx, r10
    rcx = v4028;

    // 0x141e88687: mov r11, r10
    r11 = v4028;

    // 0x141e886c0: mov r9, rax
    r9 = v2848;

    // 0x141e886c3: xor r9, r8
    r9 = v4104;

    // 0x141e886ca: mov rcx, r9
    rcx = v4115;

    // 0x141e886d1: mov r10, r9
    r10 = v4115;

    // 0x141e886f3: sub r10, rdi
    r10 = v4173;

    // 0x141e8870d: xor rax, r8
    rax = v4202;

    // 0x141e88714: mov rcx, rax
    rcx = v4211;

    // 0x141e8871b: mov rdx, rax
    rdx = v4211;

    // 0x141e8872f: imul r13, qword ptr [rbp - 0x40]
    r13 = v4194;

    // 0x141e88734: add r13, rdi
    r13 = v4258;

    // 0x141e8874f: mov rdi, r9
    rdi = v4287;

    // 0x141e88752: xor rdi, rsi
    rdi = v4294;

    // 0x141e88759: mov rcx, rdi
    rcx = v4305;

    // 0x141e88760: mov r10, rdi
    r10 = v4305;

    // 0x141e88788: mov rsi, r9
    rsi = v4287;

    // 0x141e8878b: xor rsi, rdx
    rsi = v4355;

    // 0x141e88792: mov rcx, rsi
    rcx = v4366;

    // 0x141e88799: mov r8, rsi
    r8 = v4366;

    // 0x141e887af: mov rax, qword ptr [rbp - 0x48]
    rax = v2809;

    // 0x141e887b3: mov rdx, r15
    rdx = v3975;

    // 0x141e887c0: lea rdi, [r12 + r13]
    rdi = v4262;

    // 0x141e887cf: mov rsi, rdi
    rsi = v4467;

    // 0x141e887d2: imul rsi, rax
    rsi = v4475;

    // 0x141e887fa: mov r11, r9
    r11 = v4287;

    // 0x141e887fd: xor r11, r10
    r11 = v4516;

    // 0x141e88804: mov rcx, r11
    rcx = v4527;

    // 0x141e8880b: mov r14, r11
    r14 = v4527;

    // 0x141e88844: mov r11, r9
    r11 = v4287;

    // 0x141e88847: xor r11, r10
    r11 = v4607;

    // 0x141e8884e: mov rcx, r11
    rcx = v4629;

    // 0x141e88855: mov r14, r11
    r14 = v4629;

    // 0x141e88885: mov rdx, rax
    rdx = v4704;

    // 0x141e88899: xor r9, r10
    r9 = v4724;

    // 0x141e888a0: mov rcx, r9
    rcx = v4733;

    // 0x141e888a7: mov rax, r9
    rax = v4733;

    // 0x141e888c2: mov r10, rax
    r10 = v4773;

    // 0x141e888c8: sub r10, r12
    r10 = v4793;

    // 0x141e888ce: mov r9, rsi
    r9 = v4477;

    // 0x141e888d5: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x141e888d9: mov rcx, rax
    rcx = v4830;

    // 0x141e88906: mov rsi, qword ptr [rbp - 0x18]
    rsi = v2673;

    // 0x141e8890a: mov r12, rax
    r12 = v4881;

    // 0x141e8890d: xor r12, r15
    r12 = v4888;

    // 0x141e88914: mov rcx, r12
    rcx = v4901;

    // 0x141e8891b: mov r14, r12
    r14 = v4901;

    // 0x141e88943: mov r15, rax
    r15 = v4881;

    // 0x141e88946: xor r15, r10
    r15 = v4951;

    // 0x141e8894d: mov rcx, r15
    rcx = v4962;

    // 0x141e88954: mov r12, r15
    r12 = v4962;

    // 0x141e8898b: mov r15, rax
    r15 = v4881;

    // 0x141e8898e: xor r15, r10
    r15 = v5039;

    // 0x141e88995: mov rcx, r15
    rcx = v5050;

    // 0x141e8899c: mov r12, r15
    r12 = v5050;

    // 0x141e889b0: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3975;

    // 0x141e889d9: mov r11, rax
    r11 = v4881;

    // 0x141e889dc: xor r11, r15
    r11 = v5134;

    // 0x141e889e3: mov rcx, r11
    rcx = v5145;

    // 0x141e889ea: mov r12, r11
    r12 = v5145;

    // 0x141e88a25: xor rax, r10
    rax = v5227;

    // 0x141e88a2c: mov rcx, rax
    rcx = v5236;

    // 0x141e88a33: mov r11, rax
    r11 = v5236;

    // 0x141e88a4e: mov rax, r11
    rax = v5276;

    // 0x141e88a54: sub rax, qword ptr [rbp - 0x20]
    rax = v5296;

    // 0x141e88a5b: sub rax, r8
    rax = v5312;

    // 0x141e88a5e: mov r9, qword ptr [rsi + 0x88]
    r9 = v2058;

    // 0x141e88a6f: mov r11, r9
    r11 = v5328;

    // 0x141e88a72: xor r11, r10
    r11 = t1;

    // 0x141e88a75: imul r11, r10
    r11 = t2;

    // 0x141e88a79: mov rcx, r11
    rcx = v5341;

    // 0x141e88a7c: shr rcx, 0x3c
    rcx = t3;

    // 0x141e88a80: mov r14, r11
    r14 = v5341;

    // 0x141e88a83: shr r14, 0x20
    r14 = t4;

    // 0x141e88a87: shr r14, cl
    r14 = t5;

    // 0x141e88a97: xor r14, r11
    r14 = t6;

    // 0x141e88a9a: imul r14, r10
    r14 = t7;

    // 0x141e88aa8: mov r10, r9
    r10 = v5328;

    // 0x141e88aab: xor r10, rax
    r10 = t8;

    // 0x141e88aae: imul r10, rax
    r10 = t9;

    // 0x141e88ab2: mov rcx, r10
    rcx = v5402;

    // 0x141e88ab5: shr rcx, 0x3c
    rcx = t10;

    // 0x141e88ab9: mov r11, r10
    r11 = v5402;

    // 0x141e88abc: shr r11, 0x20
    r11 = t11;

    // 0x141e88ac0: shr r11, cl
    r11 = t12;

    // 0x141e88ac3: xor r11, r10
    r11 = t13;

    // 0x141e88ac6: imul r11, rax
    r11 = t14;

    // 0x141e88aca: xor r14, r11
    r14 = t15;

    // 0x141e88ad7: mov r15, r9
    r15 = v5328;

    // 0x141e88ada: xor r15, rax
    r15 = t16;

    // 0x141e88add: imul r15, rax
    r15 = t17;

    // 0x141e88ae1: mov rcx, r15
    rcx = v5460;

    // 0x141e88ae4: shr rcx, 0x3c
    rcx = t18;

    // 0x141e88ae8: mov r10, r15
    r10 = v5460;

    // 0x141e88aeb: shr r10, 0x20
    r10 = t19;

    // 0x141e88aef: shr r10, cl
    r10 = t20;

    // 0x141e88afc: xor r12, r14
    r12 = t21;

    // 0x141e88aff: xor r10, r15
    r10 = t22;

    // 0x141e88b02: imul r10, rax
    r10 = t23;

    // 0x141e88b06: xor r10, r11
    r10 = t24;

    // 0x141e88b13: xor r9, rax
    r9 = t25;

    // 0x141e88b16: imul r9, rax
    r9 = t26;

    // 0x141e88b1a: mov rcx, r9
    rcx = v5525;

    // 0x141e88b1d: shr rcx, 0x3c
    rcx = t27;

    // 0x141e88b21: mov r14, r9
    r14 = v5525;

    // 0x141e88b24: shr r14, 0x20
    r14 = t28;

    // 0x141e88b28: shr r14, cl
    r14 = t29;

    // 0x141e88b35: xor rcx, r10
    rcx = t30;

    // 0x141e88b38: or rcx, r12
    rcx = t31;

    // 0x141e88b3b: xor r14, r9
    r14 = t32;

    // 0x141e88b3e: imul r14, rax
    r14 = t33;

    // 0x141e88b42: xor r14, r11
    r14 = t34;

    // 0x141e88b4f: xor rax, r14
    rax = t35;

    // 0x141e88b56: mov r12, rdx
    r12 = v5220;

    // 0x141e88b63: or rax, rcx
    rax = t36;

    // 0x141e88b66: setne r11b
    r11 = t37;

    // 0x141e88b6a: mov rcx, qword ptr [rbp - 0x70]
    rcx = v4834;

    // 0x141e88b86: and r11d, ebx
    r11 = t38;

    // 0x141e88b90: mov rax, qword ptr [rbp - 8]
    rax = v2807;

    // 0x141e88bc4: mov rax, r9
    rax = v5764;

    // 0x141e88bce: mov rcx, rax
    rcx = v5782;

    // 0x141e88bd5: mov r10, rax
    r10 = v5782;

    // 0x141e88bec: mov r15, r9
    r15 = v5764;

    // 0x141e88bf6: mov rcx, r15
    rcx = v5829;

    // 0x141e88bfd: mov rax, r15
    rax = v5829;

    // 0x141e88c04: shr rax, cl
    rax = v5844;

    // 0x141e88c31: mov r14, r9
    r14 = v5764;

    // 0x141e88c3b: mov rcx, r14
    rcx = v5910;

    // 0x141e88c42: mov r15, r14
    r15 = v5910;

    // 0x141e88c77: mov r14, r9
    r14 = v5764;

    // 0x141e88c81: mov rcx, r14
    rcx = v5994;

    // 0x141e88c88: mov r15, r14
    r15 = v5994;

    // 0x141e88cb6: mov r11, rcx
    r11 = v6062;

    // 0x141e88cca: mov rcx, r9
    rcx = v6080;

    // 0x141e88cd1: mov rdx, r9
    rdx = v6080;

    // 0x141e88ce9: mov r9, qword ptr [rbp - 0x28]
    r9 = v4477;

    // 0x141e88cf0: add rdi, rdx
    rdi = v6120;

    // 0x141e88cf3: sub rdi, r8
    rdi = v6148;

    // 0x141e88cf6: sub rdi, r13
    rdi = v6156;

    // 0x141e88d06: mov r10, rsi
    r10 = v4890;

    // 0x141e88d09: mov rcx, qword ptr [rsi]
    rcx = v2710;

    // 0x141e88d10: mov rdx, qword ptr [rbp - 0x10]
    rdx = v4443;

    // 0x141e88d1a: add rdx, r8
    rdx = v6207;

    // 0x141e88d1d: add rdx, r13
    rdx = v6215;

    // 0x141e88d2d: mov rdi, r11
    rdi = v6069;

    // 0x141e88d3b: add rcx, rax
    rcx = v6233;

    // 0x141e88d4c: mov rdx, qword ptr [rbp - 0x48]
    rdx = v2809;

    // 0x141e88d7a: mov r9, qword ptr [r10 + 0x158]
    r9 = v2059;

    // 0x141e88d88: mov r8, rsi
    r8 = v6290;

    // 0x141e88d8b: xor r8, r9
    r8 = t39;

    // 0x141e88d95: mov rcx, qword ptr [r10 + 8]
    rcx = v2048;

    // 0x141e88d99: mov rbx, r10
    rbx = v6182;

    // 0x141e88d9c: mov rdx, r8
    rdx = v6332;

    // 0x141e88d9f: sub rdx, rcx
    rdx = t40;

    // 0x141e88da2: mov r10, qword ptr [rbp - 0x40]
    r10 = v3230;

    // 0x141e88da6: imul rdx, r10
    rdx = v6356;

    // 0x141e88daa: xor rax, r9
    rax = t41;

    // 0x141e88dad: sub rax, rcx
    rax = t42;

    // 0x141e88db0: sub rax, rdx
    rax = t43;

    // 0x141e88db3: mov r11, qword ptr [rbp - 0x50]
    r11 = v3504;

    // 0x141e88dbb: add rax, rdx
    rax = v6366;

    // 0x141e88dbe: add rcx, rax
    rcx = t44;

    // 0x141e88dc1: neg rax
    rax = t45;

    // 0x141e88dc4: mov r9, qword ptr [rbp - 0x88]
    r9 = v4704;

    // 0x141e88dcb: mov r13, qword ptr [rbp - 0x78]
    r13 = v4425;

    // 0x141e88dcf: or r9, r13
    r9 = v6425;

    // 0x141e88dd2: mov rdx, rdi
    rdx = v6241;

    // 0x141e88dd5: or rdx, r12
    rdx = v5601;

    // 0x141e88dd8: mov rdi, rdx
    rdi = v6436;

    // 0x141e88ddb: mov r8, rdx
    r8 = v6436;

    // 0x141e88de5: or rdi, r9
    rdi = v6427;

    // 0x141e88dec: imul rdi, rax
    rdi = v6415;

    // 0x141e88df0: add rdi, rcx
    rdi = t46;

    // 0x141e88dfa: mov rax, qword ptr [rbp - 0xe8]
    rax = v4084;

    // 0x141e88e12: mov rcx, qword ptr [rbp - 0x98]
    rcx = v3173;

    // 0x141e88e1f: mov rdx, qword ptr [rbp - 0xa8]
    rdx = v2975;

    // 0x141e88e2c: mov rcx, qword ptr [rbp - 0x110]
    rcx = v3482;

    // 0x141e88e3f: or rax, r9
    rax = v6427;

    // 0x141e88e42: mov rcx, qword ptr [rbx + 0x30]
    rcx = v2050;

    // 0x141e88e46: imul rax, rcx
    rax = v6576;

    // 0x141e88e54: imul rdx, rax
    rdx = t47;

    // 0x141e88e58: add rdx, rcx
    rdx = t48;

    // 0x141e88e5b: mov rdi, qword ptr [rbx + 0x150]
    rdi = v2403;

    // 0x141e88e62: sub rdi, rcx
    rdi = t49;

    // 0x141e88e6f: imul r12, rax
    r12 = t50;

    // 0x141e88e73: add r12, rdi
    r12 = t51;

    // 0x141e88e7a: add r12, rdx
    r12 = v6588;

    // 0x141e88e87: mov rbx, qword ptr [rbp - 8]
    rbx = v2807;

    // 0x141e88e8b: mov rax, rbx
    rax = v6634;

    // 0x141e88e92: mov r8, qword ptr [rbp - 0x90]
    r8 = v4144;

    // 0x141e88eb3: add r8, rax
    r8 = v6638;

    // 0x141e88ec2: add rsi, rax
    rsi = v6290;

    // 0x141e88ec5: add rsi, r14
    rsi = v6685;

    // 0x141e88ec8: imul rsi, r10
    rsi = v6693;

    // 0x141e88ecc: add r8, rsi
    r8 = v6701;

    // 0x141e88ed6: add r9, r14
    r9 = v6713;

    // 0x141e88ed9: mov r10, r9
    r10 = v6725;

    // 0x141e88ee0: sub r14, r10
    r14 = v6713;

    // 0x141e88ee3: mov r15, r14
    r15 = v6739;

    // 0x141e88ee6: imul r15, r13
    r15 = v6747;

    // 0x141e88eea: add r10, r15
    r10 = v6749;

    // 0x141e88f3a: mov rdx, rsi
    rdx = v6891;

    // 0x141e88f41: or rax, rdx
    rax = v6901;

    // 0x141e88f6f: mov r11, qword ptr [rbp - 0x120]
    r11 = v3533;

    // 0x141e88f7e: mov rbx, qword ptr [rbp - 0x18]
    rbx = v2673;

    // 0x141e88f82: mov r11, qword ptr [rbx + 0x100]
    r11 = v2055;

    // 0x141e88f89: mov r13, qword ptr [rbx + 0x170]
    r13 = v2049;

    // 0x141e88f94: mov rbx, qword ptr [rbp - 0x130]
    rbx = v3655;

    // 0x141e88f9b: mov r13, qword ptr [rbp - 0x128]
    r13 = v3971;

    // 0x141e88fbc: or rax, rcx
    rax = v7063;

    // 0x141e88fcd: add rax, qword ptr [rbp - 0x38]
    rax = v6670;

    // 0x141e88fd1: add rax, r14
    rax = v6739;

    // 0x141e88fda: mov rbx, qword ptr [rbp - 0x88]
    rbx = v4704;

    // 0x141e88fe5: add r8, rax
    r8 = v7126;

    // 0x141e88fe8: sub r9, rax
    r9 = v7116;

    // 0x141e88feb: mov r10, qword ptr [rbp - 0x70]
    r10 = v4834;

    // 0x141e88ffd: mov rdi, rax
    rdi = v7148;

    // 0x141e89000: xor rdi, rdx
    rdi = v7150;

    // 0x141e89007: mov rcx, rdi
    rcx = v7161;

    // 0x141e8900e: mov rsi, rdi
    rsi = v7161;

    // 0x141e89018: mov r13, qword ptr [rbp - 0xb8]
    r13 = v6436;

    // 0x141e89023: add r9, r8
    r9 = v7130;

    // 0x141e89037: xor rax, rdx
    rax = v7215;

    // 0x141e8903e: mov rcx, rax
    rcx = v7224;

    // 0x141e89045: mov r14, rax
    r14 = v7224;

    // 0x141e89056: mov rax, rsi
    rax = v7211;

    // 0x141e89069: sub rcx, r11
    rcx = t52;

    // 0x141e89076: add r8, rcx
    r8 = t53;

    // 0x141e89081: add r8, r11
    r8 = v7018;

    // 0x141e89084: mov rax, r10
    rax = v7146;

    // 0x141e8908c: mov rcx, qword ptr [rbp - 0x100]
    rcx = v4859;

    // 0x141e890b4: mov rdi, rax
    rdi = v7378;

    // 0x141e890bb: or rdx, rdi
    rdx = v7388;

    // 0x141e890c2: mov rax, qword ptr [rbp - 0x18]
    rax = v2673;

    // 0x141e890c6: mov rcx, qword ptr [rbp - 0x10]
    rcx = v6258;

    // 0x141e890cd: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v6480;

    // 0x141e890d8: sbb rdi, rdi
    rdi = v7411;

    // 0x141e890df: mov r12, rax
    r12 = v7426;

    // 0x141e890f3: or rdx, rdi
    rdx = v7477;

    // 0x141e89100: mov r11, rdx
    r11 = v7491;

    // 0x141e8910a: mov rcx, r11
    rcx = v7509;

    // 0x141e89111: mov rdi, r11
    rdi = v7509;

    // 0x141e89134: mov rcx, rdx
    rcx = v7558;

    // 0x141e8913b: mov rax, rdx
    rax = v7558;

    // 0x141e89153: mov rcx, rdi
    rcx = v7594;

    // 0x141e89166: sub rdx, r8
    rdx = t54;

    // 0x141e89173: add rcx, rdx
    rcx = t55;

    // 0x141e89176: mov r11, qword ptr [rbp - 0xd0]
    r11 = v6069;

    // 0x141e89181: add rcx, r8
    rcx = v7304;

    // 0x141e8918c: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v3062;

    // 0x141e89193: or rcx, qword ptr [rbp - 0x78]
    rcx = v4425;

    // 0x141e89197: or rcx, qword ptr [rbp - 0x98]
    rcx = v7672;

    // 0x141e8919e: or rcx, qword ptr [rbp - 0xa8]
    rcx = v7679;

    // 0x141e891a5: mov r15, qword ptr [rbp - 0x50]
    r15 = v3504;

    // 0x141e891a9: or rcx, r15
    rcx = v7686;

    // 0x141e891ac: or rcx, rbx
    rcx = v7695;

    // 0x141e891af: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v6317;

    // 0x141e891b6: mov r9, qword ptr [rbp - 0xe0]
    r9 = v6332;

    // 0x141e891bd: sub rdx, r9
    rdx = t56;

    // 0x141e891c0: or rcx, r13
    rcx = v7702;

    // 0x141e891c3: imul rdx, rcx
    rdx = v7713;

    // 0x141e891c7: mov r8, rcx
    r8 = v7721;

    // 0x141e891ca: add rdx, r9
    rdx = t57;

    // 0x141e891e3: mov r9, qword ptr [rbp - 8]
    r9 = v7020;

    // 0x141e891e7: sub r9, rcx
    r9 = t58;

    // 0x141e891f4: add rdx, r9
    rdx = t59;

    // 0x141e891f7: imul rdx, r8
    rdx = v7774;

    // 0x141e89208: add r8, rdx
    r8 = t60;

    // 0x141e8921d: mov r10, qword ptr [rbp - 0x20]
    r10 = v6184;

    // 0x141e89233: mov rdx, qword ptr [rbp - 0x80]
    rdx = v3975;

    // 0x141e892e4: mov rcx, qword ptr [rbp - 0x108]
    rcx = v5276;

    // 0x141e892eb: mov rsi, qword ptr [rbp - 0x30]
    rsi = v6120;

    // 0x141e89303: mov r8, qword ptr [rbp - 0x138]
    r8 = v3620;

    // 0x141e8930a: mov rdx, r10
    rdx = v7817;

    // 0x141e89320: add rcx, rax
    rcx = v8173;

    // 0x141e89335: mov rdx, qword ptr [rbp - 0x90]
    rdx = v4144;

    // 0x141e89358: add rdx, rcx
    rdx = v8214;

    // 0x141e8935b: imul rdx, qword ptr [rbp - 0x40]
    rdx = v8216;

    // 0x141e89374: sub rcx, rsi
    rcx = v8228;

    // 0x141e89377: mov rdi, qword ptr [rbp - 0x28]
    rdi = v6427;

    // 0x141e8937b: imul rdi, rcx
    rdi = v8250;

    // 0x141e89382: mov r9, rdi
    r9 = v8260;

    // 0x141e8938f: add rdi, rcx
    rdi = v8274;

    // 0x141e89396: add rax, r8
    rax = v8151;

    // 0x141e8939c: add rax, rsi
    rax = v8296;

    // 0x141e893a2: add rax, rdi
    rax = v8312;

    // 0x141e893bd: pop rbp
    rbp = v2057;

    // 0x1407b7d3a: mov rbp, rsp
    rbp = v8359;

    // 0x1407b7d49: mov r8, qword ptr [r12 + 0xa8]
    r8 = v2315;

    // 0x1407b7d58: mov rdx, qword ptr [r12 + 0xc0]
    rdx = v2390;

    // 0x1407b7dbe: mov r10, rdi
    r10 = v8451;

    // 0x1407b7dc1: add r8, rax
    r8 = v8453;

    // 0x1407b7df3: mov rdi, r9
    rdi = v8381;

    // 0x1407b7df6: mov rdx, r9
    rdx = v8381;

    // 0x1407b7e00: mov rcx, rdx
    rcx = v8557;

    // 0x1407b7e07: mov r9, rdx
    r9 = v8557;

    // 0x1407b7e1e: mov rsi, rdi
    rsi = v8546;

    // 0x1407b7e28: mov rcx, rsi
    rcx = v8604;

    // 0x1407b7e2f: mov r8, rsi
    r8 = v8604;

    // 0x1407b7e6f: mov rdx, rdi
    rdx = v8546;

    // 0x1407b7e79: mov rcx, rdx
    rcx = v8717;

    // 0x1407b7e80: mov rsi, rdx
    rsi = v8717;

    // 0x1407b7ebb: mov rdx, rdi
    rdx = v8546;

    // 0x1407b7ec5: mov rcx, rdx
    rcx = v8815;

    // 0x1407b7ecc: mov rsi, rdx
    rsi = v8815;

    // 0x1407b7eff: mov rdi, r12
    rdi = v7473;

    // 0x1407b7f02: mov r13, qword ptr [r12 + 0x158]
    r13 = v7734;

    // 0x1407b7f14: mov rsi, r13
    rsi = v8914;

    // 0x1407b7f17: xor rsi, rax
    rsi = t61;

    // 0x1407b7f1a: imul rsi, rax
    rsi = t62;

    // 0x1407b7f1e: mov rcx, rsi
    rcx = v8927;

    // 0x1407b7f21: shr rcx, 0x3c
    rcx = t63;

    // 0x1407b7f25: mov rdx, rsi
    rdx = v8927;

    // 0x1407b7f28: shr rdx, 0x20
    rdx = t64;

    // 0x1407b7f2c: shr rdx, cl
    rdx = t65;

    // 0x1407b7f2f: xor rdx, rsi
    rdx = t66;

    // 0x1407b7f32: imul rdx, rax
    rdx = t67;

    // 0x1407b7f40: mov rsi, r13
    rsi = v8914;

    // 0x1407b7f43: xor rsi, rax
    rsi = t68;

    // 0x1407b7f46: imul rsi, rax
    rsi = t69;

    // 0x1407b7f4a: mov rcx, rsi
    rcx = v8978;

    // 0x1407b7f4d: shr rcx, 0x3c
    rcx = t70;

    // 0x1407b7f51: mov r8, rsi
    r8 = v8978;

    // 0x1407b7f54: shr r8, 0x20
    r8 = t71;

    // 0x1407b7f58: shr r8, cl
    r8 = t72;

    // 0x1407b7f5b: xor r8, rsi
    r8 = t73;

    // 0x1407b7f5e: imul r8, rax
    r8 = t74;

    // 0x1407b7f75: xor rdx, r8
    rdx = t75;

    // 0x1407b7f84: xor rax, rdx
    rax = t76;

    // 0x1407b7f8b: sete sil
    rsi = t77;

    // 0x1407b7f99: mov rdx, r13
    rdx = v8914;

    // 0x1407b7f9c: xor rdx, rax
    rdx = t78;

    // 0x1407b7f9f: imul rdx, rax
    rdx = t79;

    // 0x1407b7fa3: mov rcx, rdx
    rcx = v9096;

    // 0x1407b7fa6: shr rcx, 0x3c
    rcx = t80;

    // 0x1407b7faa: mov r14, rdx
    r14 = v9096;

    // 0x1407b7fad: shr r14, 0x20
    r14 = t81;

    // 0x1407b7fb1: shr r14, cl
    r14 = t82;

    // 0x1407b7fb4: xor r14, rdx
    r14 = t83;

    // 0x1407b7fb7: imul r14, rax
    r14 = t84;

    // 0x1407b7fbe: xor r14, r8
    r14 = t85;

    // 0x1407b7fce: xor rax, r14
    rax = t86;

    // 0x1407b7fd5: sete r10b
    r10 = t87;

    // 0x1407b7fe3: mov rdx, r13
    rdx = v8914;

    // 0x1407b7fe6: xor rdx, rax
    rdx = t88;

    // 0x1407b7fe9: imul rdx, rax
    rdx = t89;

    // 0x1407b7fed: mov rcx, rdx
    rcx = v9190;

    // 0x1407b7ff0: shr rcx, 0x3c
    rcx = t90;

    // 0x1407b7ff4: mov r14, rdx
    r14 = v9190;

    // 0x1407b7ff7: shr r14, 0x20
    r14 = t91;

    // 0x1407b7ffb: shr r14, cl
    r14 = t92;

    // 0x1407b7ffe: xor r14, rdx
    r14 = t93;

    // 0x1407b8001: imul r14, rax
    r14 = t94;

    // 0x1407b8005: xor r14, r8
    r14 = t95;

    // 0x1407b8012: xor r12, r14
    r12 = t96;

    // 0x1407b801a: sete al
    rax = t97;

    // 0x1407b801d: and eax, r10d
    rax = t98;

    // 0x1407b803d: mov rcx, qword ptr [rdi + 0x170]
    rcx = v7796;

    // 0x1407b8055: mov rax, rcx
    rax = v9297;

    // 0x1407b8058: mov r15, rcx
    r15 = v9297;

    // 0x1407b805b: xor rax, rsi
    rax = t99;

    // 0x1407b805e: imul rax, rsi
    rax = t100;

    // 0x1407b8062: mov rcx, rax
    rcx = v9323;

    // 0x1407b8065: shr rcx, 0x3c
    rcx = t101;

    // 0x1407b8069: mov r10, rax
    r10 = v9323;

    // 0x1407b806c: shr r10, 0x20
    r10 = t102;

    // 0x1407b8070: shr r10, cl
    r10 = t103;

    // 0x1407b8073: xor r10, rax
    r10 = t104;

    // 0x1407b8076: mov r11, r10
    r11 = v9352;

    // 0x1407b8083: mov r10, r15
    r10 = v9314;

    // 0x1407b8086: xor r10, rax
    r10 = t105;

    // 0x1407b8089: imul r10, rax
    r10 = t106;

    // 0x1407b808d: mov rcx, r10
    rcx = v9372;

    // 0x1407b8090: shr rcx, 0x3c
    rcx = t107;

    // 0x1407b8094: mov r14, r10
    r14 = v9372;

    // 0x1407b8097: shr r14, 0x20
    r14 = t108;

    // 0x1407b809b: shr r14, cl
    r14 = t109;

    // 0x1407b809e: imul r11, rsi
    r11 = t110;

    // 0x1407b80a2: xor r14, r10
    r14 = t111;

    // 0x1407b80a5: imul r14, rax
    r14 = t112;

    // 0x1407b80bf: xor r14, r11
    r14 = t113;

    // 0x1407b80d1: sete cl
    rcx = t114;

    // 0x1407b80d4: mov r14d, ecx
    r14 = t115;

    // 0x1407b80eb: mov rsi, r15
    rsi = v9314;

    // 0x1407b80ee: xor rsi, rax
    rsi = t116;

    // 0x1407b80f1: imul rsi, rax
    rsi = t117;

    // 0x1407b80f5: mov rcx, rsi
    rcx = v9517;

    // 0x1407b80f8: shr rcx, 0x3c
    rcx = t118;

    // 0x1407b80fc: mov r10, rsi
    r10 = v9517;

    // 0x1407b80ff: shr r10, 0x20
    r10 = t119;

    // 0x1407b8103: shr r10, cl
    r10 = t120;

    // 0x1407b8106: xor r10, rsi
    r10 = t121;

    // 0x1407b8109: imul r10, rax
    r10 = t122;

    // 0x1407b810d: mov esi, r14d
    rsi = t115;

    // 0x1407b8112: xor r10, r11
    r10 = t123;

    // 0x1407b8128: sete cl
    rcx = t124;

    // 0x1407b812b: mov edx, ecx
    rdx = t125;

    // 0x1407b813d: mov r10, r15
    r10 = v9314;

    // 0x1407b8140: xor r10, rax
    r10 = t126;

    // 0x1407b8143: imul r10, rax
    r10 = t127;

    // 0x1407b8147: mov rcx, r10
    rcx = v9624;

    // 0x1407b814a: shr rcx, 0x3c
    rcx = t128;

    // 0x1407b814e: mov r14, r10
    r14 = v9624;

    // 0x1407b8151: shr r14, 0x20
    r14 = t129;

    // 0x1407b8155: shr r14, cl
    r14 = t130;

    // 0x1407b8158: xor r14, r10
    r14 = t131;

    // 0x1407b815b: imul r14, rax
    r14 = t132;

    // 0x1407b815f: xor r14, r11
    r14 = t133;

    // 0x1407b8174: sete al
    rax = t134;

    // 0x1407b817d: mov r11d, edx
    r11 = t125;

    // 0x1407b8180: and r11d, eax
    r11 = t135;

    // 0x1407b819f: mov rsi, rcx
    rsi = v9737;

    // 0x1407b81a2: mov rcx, qword ptr [rdi + 0x50]
    rcx = v2054;

    // 0x1407b81b0: mov rax, rcx
    rax = v9741;

    // 0x1407b81b3: mov rdi, rcx
    rdi = v9741;

    // 0x1407b81b6: xor rax, r14
    rax = t136;

    // 0x1407b81b9: imul rax, r14
    rax = t137;

    // 0x1407b81bd: mov rcx, rax
    rcx = v9756;

    // 0x1407b81c0: shr rcx, 0x3c
    rcx = t138;

    // 0x1407b81c4: mov r15, rax
    r15 = v9756;

    // 0x1407b81c7: shr r15, 0x20
    r15 = t139;

    // 0x1407b81cb: shr r15, cl
    r15 = t140;

    // 0x1407b81ce: xor r15, rax
    r15 = t141;

    // 0x1407b81db: mov r10, rdi
    r10 = v9747;

    // 0x1407b81de: xor r10, rdx
    r10 = t142;

    // 0x1407b81e1: imul r10, rdx
    r10 = t143;

    // 0x1407b81e5: mov rcx, r10
    rcx = v9803;

    // 0x1407b81e8: shr rcx, 0x3c
    rcx = t144;

    // 0x1407b81ec: mov rax, r10
    rax = v9803;

    // 0x1407b81ef: shr rax, 0x20
    rax = t145;

    // 0x1407b81f3: shr rax, cl
    rax = t146;

    // 0x1407b81f6: imul r15, r14
    r15 = t147;

    // 0x1407b81fa: xor rax, r10
    rax = t148;

    // 0x1407b81fd: imul rax, rdx
    rax = t149;

    // 0x1407b8201: xor rax, r15
    rax = t150;

    // 0x1407b820e: mov r14, rdi
    r14 = v9747;

    // 0x1407b8218: xor r14, rdx
    r14 = t151;

    // 0x1407b821b: imul r14, rdx
    r14 = t152;

    // 0x1407b821f: mov rcx, r14
    rcx = v9876;

    // 0x1407b8222: shr rcx, 0x3c
    rcx = t153;

    // 0x1407b8226: mov r10, r14
    r10 = v9876;

    // 0x1407b8229: shr r10, 0x20
    r10 = t154;

    // 0x1407b822d: shr r10, cl
    r10 = t155;

    // 0x1407b823a: xor rcx, rax
    rcx = t156;

    // 0x1407b823d: xor r10, r14
    r10 = t157;

    // 0x1407b8240: imul r10, rdx
    r10 = t158;

    // 0x1407b8244: xor r10, r15
    r10 = t159;

    // 0x1407b8251: xor r14, r10
    r14 = t160;

    // 0x1407b8254: or r14, rcx
    r14 = t161;

    // 0x1407b8261: mov rdx, rdi
    rdx = v9747;

    // 0x1407b8264: xor rdx, rax
    rdx = t162;

    // 0x1407b8267: imul rdx, rax
    rdx = t163;

    // 0x1407b826b: mov rcx, rdx
    rcx = v9959;

    // 0x1407b826e: shr rcx, 0x3c
    rcx = t164;

    // 0x1407b8272: mov r10, rdx
    r10 = v9959;

    // 0x1407b8275: shr r10, 0x20
    r10 = t165;

    // 0x1407b8279: shr r10, cl
    r10 = t166;

    // 0x1407b827c: xor r10, rdx
    r10 = t167;

    // 0x1407b827f: imul r10, rax
    r10 = t168;

    // 0x1407b8283: xor r10, r15
    r10 = t169;

    // 0x1407b8290: xor rax, r10
    rax = t170;

    // 0x1407b8295: mov r10, rsi
    r10 = v9739;

    // 0x1407b829d: or rax, r14
    rax = t171;

    // 0x1407b82a0: sete dl
    rdx = t172;

    // 0x1407b82ad: mov rax, qword ptr [rbp - 0x18]
    rax = v8682;

    // 0x1407b82b5: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8899;

    // 0x1407b82bc: or r12, qword ptr [rbp - 0x78]
    r12 = t173;

    // 0x1407b82c2: mov r14, rbx
    r14 = v8409;

    // 0x1407b82c7: or r11, r10
    r11 = v10042;

    // 0x1407b82d1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9441;

    // 0x1407b82d5: mov rdi, rcx
    rdi = v10111;

    // 0x1407b82d8: or rdi, rsi
    rdi = v10098;

    // 0x1407b82db: or rdi, r11
    rdi = v10091;

    // 0x1407b82e6: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v9031;

    // 0x1407b82ed: mov r10, rbx
    r10 = v10151;

    // 0x1407b82f0: or r10, rcx
    r10 = v10111;

    // 0x1407b82fa: mov rcx, r10
    rcx = v10155;

    // 0x1407b82fd: or rcx, rsi
    rcx = v10098;

    // 0x1407b8307: or rdx, rcx
    rdx = v10071;

    // 0x1407b830a: mov rsi, qword ptr [rbp - 0xc8]
    rsi = v9258;

    // 0x1407b8311: or rdx, rsi
    rdx = v10193;

    // 0x1407b8314: or rdx, r11
    rdx = v10202;

    // 0x1407b8322: or r12, qword ptr [rbp - 0x68]
    r12 = t174;

    // 0x1407b8326: setne cl
    rcx = t175;

    // 0x1407b8329: or cl, r10b
    rcx = t176;

    // 0x1407b832c: and cl, al
    rcx = t177;

    // 0x1407b832e: movzx eax, cl
    rax = t178;

    // 0x1407b8331: or rax, rdi
    rax = v10261;

    // 0x1407b833e: imul rcx, rax
    rcx = t179;

    // 0x1407b834c: add rax, rcx
    rax = t180;

    // 0x1407b834f: mov rdi, rax
    rdi = v10278;

    // 0x1407b835c: imul rax, rdx
    rax = v10288;

    // 0x1407b836d: mov rdx, qword ptr [rbp - 0x88]
    rdx = v8912;

    // 0x1407b8374: imul rdi, qword ptr [rdx + 0xe8]
    rdi = t181;

    // 0x1407b8380: imul rcx, qword ptr [rdx + 0x120]
    rcx = v2057;

    // 0x1407b838c: mov r11, qword ptr [rdx]
    r11 = v7428;

    // 0x1407b8396: mov rax, qword ptr [rdx + 8]
    rax = v7441;

    // 0x1407b83a1: mov rax, qword ptr [rdx + 0x30]
    rax = v6624;

    // 0x1407b83ac: mov rax, qword ptr [rdx + 0x88]
    rax = v2058;

    // 0x1407b83ba: mov rax, qword ptr [rdx + 0xf0]
    rax = v7196;

    // 0x1407b83c5: mov rdx, qword ptr [rdx + 0x100]
    rdx = v7651;

    // 0x1407b83d6: mov rcx, qword ptr [rbp - 0x70]
    rcx = v8487;

    // 0x1407b83da: mov rdi, qword ptr [rbp - 0x60]
    rdi = v8525;

    // 0x1407b83ec: mov rdi, qword ptr [rbp - 0x58]
    rdi = v8546;

    // 0x1407b83f7: mov rcx, rdi
    rcx = v10431;

    // 0x1407b83fe: mov r10, rdi
    r10 = v10431;

    // 0x1407b843b: add rdx, rax
    rdx = v10401;

    // 0x1407b8442: mov r9, rax
    r9 = v10522;

    // 0x1407b8454: mov rax, qword ptr [rbp - 0xe8]
    rax = v8773;

    // 0x1407b846d: xor r13, rax
    r13 = t182;

    // 0x1407b8470: imul r13, rax
    r13 = t183;

    // 0x1407b8474: mov rcx, r13
    rcx = v10588;

    // 0x1407b8477: shr rcx, 0x3c
    rcx = t184;

    // 0x1407b847b: mov r10, r13
    r10 = v10588;

    // 0x1407b847e: shr r10, 0x20
    r10 = t185;

    // 0x1407b8482: shr r10, cl
    r10 = t186;

    // 0x1407b8485: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8886;

    // 0x1407b848f: xor r10, r13
    r10 = t187;

    // 0x1407b8492: imul r10, rax
    r10 = t188;

    // 0x1407b8496: xor r10, r8
    r10 = t189;

    // 0x1407b84a7: sub rax, rdx
    rax = v10659;

    // 0x1407b84ae: mov r13, rbx
    r13 = v10151;

    // 0x1407b84b1: add rax, rdx
    rax = v10655;

    // 0x1407b84b4: sub r10, rax
    r10 = v10648;

    // 0x1407b84c1: add r8, r10
    r8 = t190;

    // 0x1407b84c8: add r8, rax
    r8 = v10675;

    // 0x1407b84cb: mov rax, qword ptr [rbp - 0x48]
    rax = v9314;

    // 0x1407b84cf: add r9, rax
    r9 = v10713;

    // 0x1407b84e0: xor rax, rdi
    rax = t191;

    // 0x1407b84e3: imul rax, rdi
    rax = t192;

    // 0x1407b84e7: mov rcx, rax
    rcx = v10743;

    // 0x1407b84ea: shr rcx, 0x3c
    rcx = t193;

    // 0x1407b84ee: mov rbx, rax
    rbx = v10743;

    // 0x1407b84f1: shr rbx, 0x20
    rbx = t194;

    // 0x1407b84f5: shr rbx, cl
    rbx = t195;

    // 0x1407b84f8: xor rbx, rax
    rbx = t196;

    // 0x1407b84fb: imul rbx, rdi
    rbx = t197;

    // 0x1407b84ff: xor rbx, qword ptr [rbp - 0x40]
    rbx = t198;

    // 0x1407b850d: sub rax, r8
    rax = v10790;

    // 0x1407b8515: mov rdi, rbx
    rdi = v10783;

    // 0x1407b8518: sub rdi, r8
    rdi = v10804;

    // 0x1407b851b: sub rdi, rax
    rdi = v10806;

    // 0x1407b8528: mov rdx, qword ptr [rbp - 0xe0]
    rdx = v9747;

    // 0x1407b852f: xor rdx, r9
    rdx = t199;

    // 0x1407b8532: imul rdx, r9
    rdx = t200;

    // 0x1407b8536: mov rcx, rdx
    rcx = v10833;

    // 0x1407b8539: shr rcx, 0x3c
    rcx = t201;

    // 0x1407b853d: mov r10, rdx
    r10 = v10833;

    // 0x1407b8540: shr r10, 0x20
    r10 = t202;

    // 0x1407b8544: shr r10, cl
    r10 = t203;

    // 0x1407b8551: add rcx, rdi
    rcx = t204;

    // 0x1407b8554: xor r10, rdx
    r10 = t205;

    // 0x1407b8557: imul r10, r9
    r10 = t206;

    // 0x1407b855b: xor r10, r15
    r10 = t207;

    // 0x1407b855e: mov rdx, qword ptr [rbp - 0xb0]
    rdx = v9702;

    // 0x1407b856d: add r9, r8
    r9 = v10705;

    // 0x1407b8570: sub r10, r8
    r10 = v10883;

    // 0x1407b8573: sub r10, rax
    r10 = v10906;

    // 0x1407b8576: sub r10, rcx
    r10 = v10914;

    // 0x1407b8583: sub rax, r9
    rax = v10930;

    // 0x1407b858b: sub r10, rax
    r10 = v10922;

    // 0x1407b8598: add rcx, r10
    rcx = t208;

    // 0x1407b859b: add r9, r11
    r9 = v10336;

    // 0x1407b859e: add r9, rax
    r9 = v10962;

    // 0x1407b85a9: add r9, rcx
    r9 = v10970;

    // 0x1407b85d0: mov rdi, qword ptr [rbp - 0x20]
    rdi = v10388;

    // 0x1407b85d4: mov rax, rdi
    rax = v11011;

    // 0x1407b85db: add r12, rax
    r12 = v11001;

    // 0x1407b85de: mov rax, rsi
    rax = v10200;

    // 0x1407b85e1: or rdx, rsi
    rdx = v10200;

    // 0x1407b85e4: mov rsi, r13
    rsi = v10673;

    // 0x1407b85f9: sub r8, r12
    r8 = v11044;

    // 0x1407b8600: mov r13, qword ptr [rbp - 0xd8]
    r13 = v10175;

    // 0x1407b8607: or r13, rax
    r13 = v11027;

    // 0x1407b8623: add rdi, r15
    rdi = v11075;

    // 0x1407b862e: sub r15, rdi
    r15 = v11071;

    // 0x1407b863b: add r14, r15
    r14 = v11108;

    // 0x1407b8646: or rax, rsi
    rax = v11036;

    // 0x1407b8653: mov rsi, qword ptr [rbp - 0xf8]
    rsi = v10349;

    // 0x1407b865a: imul rdi, rsi
    rdi = t209;

    // 0x1407b865e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v10375;

    // 0x1407b8665: sub rdi, r10
    rdi = t210;

    // 0x1407b866c: sub rsi, r10
    rsi = t211;

    // 0x1407b866f: sub rsi, rax
    rsi = v11162;

    // 0x1407b8677: add rsi, rax
    rsi = v11158;

    // 0x1407b867a: add rsi, r10
    rsi = v11148;

    // 0x1407b8694: mov r11, qword ptr [rbp - 0x88]
    r11 = v8912;

    // 0x1407b86a2: or rdx, qword ptr [rbp - 0x108]
    rdx = v10155;

    // 0x1407b86b7: mov rax, qword ptr [rbp - 0x100]
    rax = v10362;

    // 0x1407b86be: imul rdi, rax
    rdi = t212;

    // 0x1407b86d0: mov r10, rdx
    r10 = v11268;

    // 0x1407b86d7: add r10, rdi
    r10 = v11264;

    // 0x1407b86e8: imul rsi, rax
    rsi = t213;

    // 0x1407b86ec: imul rax, r9
    rax = t214;

    // 0x1407b86f0: add rsi, rdx
    rsi = v11294;

    // 0x1407b86f3: add rax, rdx
    rax = v11298;

    // 0x1407b86f6: mov r9, qword ptr [rbp - 0x18]
    r9 = v10098;

    // 0x1407b86fe: add r10, rsi
    r10 = v11280;

    // 0x1407b8701: sub rax, rsi
    rax = v11310;

    // 0x1407b8704: mov rdi, qword ptr [rbp - 0x90]
    rdi = v10042;

    // 0x1407b870f: add rax, r10
    rax = v11324;

    // 0x1407b8720: imul rax, qword ptr [rbp - 0x10]
    rax = v11365;

    // 0x1407b8732: imul rdx, qword ptr [rbp - 0x118]
    rdx = v8383;

    // 0x1407b8741: mov rax, qword ptr [rbp - 0x68]
    rax = v10306;

    // 0x1407b874c: add r8, r12
    r8 = v11038;

    // 0x1407b8759: mov rsi, qword ptr [rbp - 0x20]
    rsi = v10388;

    // 0x1407b8776: add rax, r8
    rax = v11409;

    // 0x1407b8779: sub rcx, r8
    rcx = v11432;

    // 0x1407b877c: sub rdx, r8
    rdx = v11438;

    // 0x1407b877f: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v9702;

    // 0x1407b8786: or rsi, qword ptr [rbp - 0x28]
    rsi = v9441;

    // 0x1407b878a: sub r15, r14
    r15 = v11100;

    // 0x1407b8797: add r8, r15
    r8 = v11483;

    // 0x1407b87a6: add rax, rsi
    rax = v11508;

    // 0x1407b87a9: sub rdx, rsi
    rdx = v11458;

    // 0x1407b87ac: sub rcx, rsi
    rcx = v11450;

    // 0x1407b87b3: add rax, rdx
    rax = v11536;

    // 0x1407b87b6: sub rcx, rdx
    rcx = v11528;

    // 0x1407b87bd: add rcx, rax
    rcx = v11540;

    // 0x1407b87c7: or r13, qword ptr [rbp - 0x80]
    r13 = v10091;

    // 0x1407b87d9: mov rsi, qword ptr [rbp - 0x58]
    rsi = v10530;

    // 0x1407b87e1: add rsi, rax
    rsi = v11588;

    // 0x1407b87eb: mov rsi, qword ptr [rbp - 0x78]
    rsi = v10321;

    // 0x1407b87f6: mov rsi, qword ptr [rbp - 0x38]
    rsi = v10715;

    // 0x1407b87fe: add rsi, rax
    rsi = v11588;

    // 0x1407b8812: mov r12, qword ptr [rbp - 0xc0]
    r12 = v10336;

    // 0x1407b882c: mov eax, dword ptr [rbp - 0x94]
    rax = t215;

    // 0x1407b8838: mov r14d, dword ptr [rbp - 0x98]
    r14 = t216;

    // 0x1407b883f: and r14d, dword ptr [rbp - 0xa0]
    r14 = t217;

    // 0x1407b886a: add rsi, rbx
    rsi = t218;

    // 0x1407b8885: mov rax, qword ptr [rbp - 0xa8]
    rax = v10087;

    // 0x1407b88a1: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9441;

    // 0x1407b88ac: add r10d, esi
    r10 = t219;

    // 0x1407b88c1: shr rsi, 0x20
    rsi = t220;

    // 0x1407b88c5: sub esi, r9d
    rsi = t221;

    // 0x1407b8909: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10098;

    // 0x1407b8912: mov rdi, qword ptr [rbp - 0x88]
    rdi = v8912;

    // 0x1407b8923: mov rax, qword ptr [rbp - 0xa8]
    rax = v10087;

    // 0x1407b8988: mov r12, rdi
    r12 = v11978;

    // 0x1407b899a: mov rsi, qword ptr [rbp - 0x10]
    rsi = v11493;

    // 0x1407b899e: sub r15, rsi
    r15 = v11475;

    // 0x1407b89ab: add rcx, r15
    rcx = v12172;

    // 0x1407b89b2: sub r15, rcx
    r15 = v12164;

    // 0x1407b89bd: add rax, qword ptr [rbp - 0xb8]
    rax = v8396;

    // 0x1407b89c4: add rax, qword ptr [rbp - 0x48]
    rax = v12198;

    // 0x1407b89c8: add rax, qword ptr [rbp - 0x40]
    rax = v12206;

    // 0x1407b89cc: add rax, rsi
    rax = v12214;

    // 0x1407b89cf: add rax, rcx
    rax = v12222;

    // 0x1407b89d2: add rax, r15
    rax = v12230;

    // 0x1407b89ed: pop rbp
    rbp = v8354;

    // 0x1403d40d2: mov rsp, r12
    rsp = v12154;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v11190;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v11346;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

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
    r9 = v11396;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11560;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v11602;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v11621;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v7734;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v11640;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d0ae: pop rax
    rax = v12322;

    // 0x14038d0c9: pop rax
    rax = v12590;

    // 0x14038d18b: pop rbx
    rbx = v12340;

    // 0x14038d18c: pop rax
    rax = v12637;

    // 0x1401b7eb4: mov rax, qword ptr [r12]
    rax = v12986;

    // 0x142296360: mov rbp, rsp
    rbp = v13083;

    // 0x14229636a: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v12624;

    // 0x142296395: mov rdi, rax
    rdi = v13127;

    // 0x1422963a5: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v12320;

    // 0x1422963c0: mov rdx, qword ptr [r12 + 0x199]
    rdx = v13044;

    // 0x14229642f: imul rcx, rax
    rcx = v13341;

    // 0x142296462: mov rax, rdx
    rax = v13231;

    // 0x14229648d: mov rdx, rsi
    rdx = v13185;

    // 0x142296490: mov r11, rsi
    r11 = v13185;

    // 0x142296493: xor r11, r9
    r11 = t222;

    // 0x142296496: imul r11, r9
    r11 = t223;

    // 0x14229649a: mov rcx, r11
    rcx = v13451;

    // 0x14229649d: shr rcx, 0x3c
    rcx = t224;

    // 0x1422964a1: mov r8, r11
    r8 = v13451;

    // 0x1422964a4: shr r8, 0x20
    r8 = t225;

    // 0x1422964a8: shr r8, cl
    r8 = t226;

    // 0x1422964b5: mov r14, rsi
    r14 = v13185;

    // 0x1422964b8: xor r14, rbx
    r14 = t227;

    // 0x1422964bb: imul r14, rbx
    r14 = t228;

    // 0x1422964bf: mov rcx, r14
    rcx = v13491;

    // 0x1422964c2: shr rcx, 0x3c
    rcx = t229;

    // 0x1422964c6: mov rsi, r14
    rsi = v13491;

    // 0x1422964c9: shr rsi, 0x20
    rsi = t230;

    // 0x1422964cd: shr rsi, cl
    rsi = t231;

    // 0x1422964d0: xor r8, r11
    r8 = t232;

    // 0x1422964d3: imul r8, r9
    r8 = t233;

    // 0x1422964d7: xor rsi, r14
    rsi = t234;

    // 0x1422964da: imul rsi, rbx
    rsi = t235;

    // 0x1422964de: xor r8, rsi
    r8 = t236;

    // 0x1422964ee: sete bl
    rbx = t237;

    // 0x142296502: mov r9, rdx
    r9 = v13440;

    // 0x142296505: xor r9, r8
    r9 = t238;

    // 0x142296508: imul r9, r8
    r9 = t239;

    // 0x14229650c: mov rcx, r9
    rcx = v13587;

    // 0x14229650f: shr rcx, 0x3c
    rcx = t240;

    // 0x142296513: mov r11, r9
    r11 = v13587;

    // 0x142296516: shr r11, 0x20
    r11 = t241;

    // 0x14229651a: shr r11, cl
    r11 = t242;

    // 0x14229651d: xor r11, r9
    r11 = t243;

    // 0x142296520: imul r11, r8
    r11 = t244;

    // 0x142296524: xor r11, rsi
    r11 = t245;

    // 0x14229653b: sete r8b
    r8 = t246;

    // 0x14229653f: mov r15, r8
    r15 = v13662;

    // 0x142296553: mov r9, rdx
    r9 = v13440;

    // 0x142296556: xor r9, r8
    r9 = t247;

    // 0x142296559: imul r9, r8
    r9 = t248;

    // 0x14229655d: mov rcx, r9
    rcx = v13688;

    // 0x142296560: shr rcx, 0x3c
    rcx = t249;

    // 0x142296564: mov r11, r9
    r11 = v13688;

    // 0x142296567: shr r11, 0x20
    r11 = t250;

    // 0x14229656b: shr r11, cl
    r11 = t251;

    // 0x14229656e: xor r11, r9
    r11 = t252;

    // 0x142296571: imul r11, r8
    r11 = t253;

    // 0x142296575: mov ecx, ebx
    rcx = t254;

    // 0x142296577: and cl, r15b
    rcx = t255;

    // 0x14229657d: and cl, dil
    rcx = t256;

    // 0x142296580: xor r11, rsi
    r11 = t257;

    // 0x142296592: mov rdi, rax
    rdi = v13404;

    // 0x14229659c: sete al
    rax = t258;

    // 0x1422965b7: or rax, rcx
    rax = v13812;

    // 0x1422965c4: imul rcx, rax
    rcx = v13826;

    // 0x1422965d5: mov r10, rax
    r10 = v13834;

    // 0x1422965d8: mov rdx, r12
    rdx = v12982;

    // 0x1422965db: mov r12, qword ptr [r12 + 0x170]
    r12 = v12346;

    // 0x1422965ed: mov r9, r12
    r9 = v13846;

    // 0x1422965f0: xor r9, r8
    r9 = v13848;

    // 0x1422965f7: mov rcx, r9
    rcx = v13859;

    // 0x1422965fe: mov rsi, r9
    rsi = v13859;

    // 0x142296612: mov rbx, r12
    rbx = v13846;

    // 0x142296615: xor rbx, r11
    rbx = v13888;

    // 0x14229661c: mov rcx, rbx
    rcx = v13899;

    // 0x142296623: mov rax, rbx
    rax = v13899;

    // 0x142296645: mov r9, r12
    r9 = v13846;

    // 0x142296648: xor r9, r8
    r9 = v13950;

    // 0x14229664f: mov rcx, r9
    rcx = v13961;

    // 0x142296656: mov r11, r9
    r11 = v13961;

    // 0x142296667: imul r10, qword ptr [rdx + 8]
    r10 = v12290;

    // 0x1422966b2: mov r11, r12
    r11 = v13846;

    // 0x1422966b5: xor r11, r9
    r11 = v14092;

    // 0x1422966bc: mov rcx, r11
    rcx = v14103;

    // 0x1422966c3: mov rbx, r11
    rbx = v14103;

    // 0x1422966f4: mov r11, r12
    r11 = v13846;

    // 0x1422966f7: xor r11, r9
    r11 = v14166;

    // 0x1422966fe: mov rcx, r11
    rcx = v14177;

    // 0x142296705: mov r14, r11
    r14 = v14177;

    // 0x142296733: mov rax, qword ptr [rdx + 0x30]
    rax = v12296;

    // 0x142296741: mov r14, rax
    r14 = v14259;

    // 0x142296744: xor r14, r11
    r14 = t259;

    // 0x142296747: imul r14, r11
    r14 = t260;

    // 0x14229674b: mov rcx, r14
    rcx = v14272;

    // 0x14229674e: shr rcx, 0x3c
    rcx = t261;

    // 0x142296752: mov r9, r14
    r9 = v14272;

    // 0x142296755: shr r9, 0x20
    r9 = t262;

    // 0x142296759: shr r9, cl
    r9 = t263;

    // 0x142296765: xor r9, r14
    r9 = t264;

    // 0x142296768: imul r9, r11
    r9 = t265;

    // 0x142296776: mov r11, rax
    r11 = v14259;

    // 0x142296779: xor r11, r8
    r11 = t266;

    // 0x14229677c: imul r11, r8
    r11 = t267;

    // 0x142296780: mov rcx, r11
    rcx = v14336;

    // 0x142296783: shr rcx, 0x3c
    rcx = t268;

    // 0x142296787: mov r14, r11
    r14 = v14336;

    // 0x14229678a: shr r14, 0x20
    r14 = t269;

    // 0x14229678e: shr r14, cl
    r14 = t270;

    // 0x142296791: xor r14, r11
    r14 = t271;

    // 0x142296794: imul r14, r8
    r14 = t272;

    // 0x1422967a2: sub r8, rbx
    r8 = v14376;

    // 0x1422967bd: xor r14, r9
    r14 = t273;

    // 0x1422967cd: sete r10b
    r10 = t274;

    // 0x1422967df: mov r14, rax
    r14 = v14259;

    // 0x1422967e2: xor r14, r11
    r14 = t275;

    // 0x1422967e5: imul r14, r11
    r14 = t276;

    // 0x1422967e9: mov rcx, r14
    rcx = v14462;

    // 0x1422967ec: shr rcx, 0x3c
    rcx = t277;

    // 0x1422967f0: mov r15, r14
    r15 = v14462;

    // 0x1422967f3: shr r15, 0x20
    r15 = t278;

    // 0x1422967f7: shr r15, cl
    r15 = t279;

    // 0x1422967fa: xor r15, r14
    r15 = t280;

    // 0x1422967fd: imul r15, r11
    r15 = t281;

    // 0x142296801: xor r15, r9
    r15 = t282;

    // 0x142296811: sete dl
    rdx = t283;

    // 0x142296821: mov r14, rax
    r14 = v14259;

    // 0x142296824: xor r14, r11
    r14 = t284;

    // 0x142296827: imul r14, r11
    r14 = t285;

    // 0x14229682b: mov rcx, r14
    rcx = v14536;

    // 0x14229682e: shr rcx, 0x3c
    rcx = t286;

    // 0x142296832: mov r15, r14
    r15 = v14536;

    // 0x142296835: shr r15, 0x20
    r15 = t287;

    // 0x142296839: shr r15, cl
    r15 = t288;

    // 0x14229683c: xor r15, r14
    r15 = t289;

    // 0x14229683f: imul r15, r11
    r15 = t290;

    // 0x142296843: xor r15, r9
    r15 = t291;

    // 0x142296853: sete r14b
    r14 = t292;

    // 0x142296865: xor rax, r11
    rax = t293;

    // 0x142296868: imul rax, r11
    rax = t294;

    // 0x14229686c: mov rcx, rax
    rcx = v14608;

    // 0x14229686f: shr rcx, 0x3c
    rcx = t295;

    // 0x142296873: mov rsi, rax
    rsi = v14608;

    // 0x142296876: shr rsi, 0x20
    rsi = t296;

    // 0x14229687a: shr rsi, cl
    rsi = t297;

    // 0x14229687d: xor rsi, rax
    rsi = t298;

    // 0x142296880: imul rsi, r11
    rsi = t299;

    // 0x142296884: xor rsi, r9
    rsi = t300;

    // 0x14229688b: add r8, rbx
    r8 = v14310;

    // 0x14229688e: mov rax, rsi
    rax = v14648;

    // 0x142296891: sub rax, r8
    rax = v14674;

    // 0x14229689e: add rsi, rax
    rsi = t301;

    // 0x1422968a1: and dl, r10b
    rdx = t302;

    // 0x1422968a4: and dl, r14b
    rdx = t303;

    // 0x1422968a7: movzx eax, dl
    rax = t304;

    // 0x1422968ad: mov r10, rax
    r10 = v14712;

    // 0x1422968be: mov r9, r12
    r9 = v13846;

    // 0x1422968c1: xor r9, rax
    r9 = v14732;

    // 0x1422968c8: mov rcx, r9
    rcx = v14743;

    // 0x1422968cf: mov rbx, r9
    rbx = v14743;

    // 0x1422968dd: add rsi, r8
    rsi = v14666;

    // 0x1422968f1: mov r8, r12
    r8 = v13846;

    // 0x1422968f4: xor r8, rax
    r8 = v14795;

    // 0x1422968fb: mov rcx, r8
    rcx = v14806;

    // 0x142296902: mov r9, r8
    r9 = v14806;

    // 0x142296915: mov rdx, qword ptr [rbp - 0x90]
    rdx = v13286;

    // 0x142296928: sub rdi, rsi
    rdi = v14857;

    // 0x142296957: mov r11, r12
    r11 = v13846;

    // 0x14229695a: mov rax, r12
    rax = v13846;

    // 0x14229695d: xor r11, r9
    r11 = v14903;

    // 0x142296964: mov rcx, r11
    rcx = v14916;

    // 0x14229696b: mov r14, r11
    r14 = v14916;

    // 0x14229699a: mov r11, r12
    r11 = v13846;

    // 0x1422969a4: xor r11, r9
    r11 = v14975;

    // 0x1422969ab: mov rcx, r11
    rcx = v14997;

    // 0x1422969b2: mov r15, r11
    r15 = v14997;

    // 0x1422969bc: mov r10, qword ptr [rbp - 0x88]
    r10 = v13844;

    // 0x1422969c3: mov r14, qword ptr [r10]
    r14 = v13019;

    // 0x1422969c6: mov rcx, qword ptr [r10 + 0xc0]
    rcx = v12699;

    // 0x1422969d4: mov rcx, qword ptr [r10 + 0xf0]
    rcx = v12715;

    // 0x1422969e2: mov rcx, qword ptr [r10 + 0x128]
    rcx = v12334;

    // 0x1422969ff: mov rcx, qword ptr [rbp - 0x38]
    rcx = v13251;

    // 0x142296a03: mov r10, qword ptr [rbp - 0x30]
    r10 = v13349;

    // 0x142296a07: mov r12, qword ptr [rbp - 0x28]
    r12 = v13375;

    // 0x142296a46: xor rax, rdx
    rax = v15156;

    // 0x142296a4d: mov rcx, rax
    rcx = v15165;

    // 0x142296a54: mov r15, rax
    r15 = v15165;

    // 0x142296a7c: sub r15, rsi
    r15 = v15205;

    // 0x142296a7f: sub r15, rdi
    r15 = v15241;

    // 0x142296a8c: mov r8, qword ptr [rbp - 0x18]
    r8 = v13440;

    // 0x142296a90: xor r8, r9
    r8 = t305;

    // 0x142296a93: imul r8, r9
    r8 = t306;

    // 0x142296a97: mov rcx, r8
    rcx = v15268;

    // 0x142296a9a: shr rcx, 0x3c
    rcx = t307;

    // 0x142296a9e: mov rdx, r8
    rdx = v15268;

    // 0x142296aa1: mov r10, r8
    r10 = v15268;

    // 0x142296aa4: shr rdx, 0x20
    rdx = t308;

    // 0x142296aa8: shr rdx, cl
    rdx = t309;

    // 0x142296ab8: xor rdx, r10
    rdx = t310;

    // 0x142296abb: imul rdx, r9
    rdx = t311;

    // 0x142296abf: xor rdx, qword ptr [rbp - 0x20]
    rdx = t312;

    // 0x142296ad6: add rcx, rsi
    rcx = v14776;

    // 0x142296ae6: add rax, rdx
    rax = t313;

    // 0x142296aed: sub rdx, rsi
    rdx = v15320;

    // 0x142296af0: sub rdx, rdi
    rdx = v15390;

    // 0x142296af3: sub rdx, r8
    rdx = v15398;

    // 0x142296af6: mov r10, qword ptr [rbp - 0xb0]
    r10 = v13768;

    // 0x142296b00: mov rdi, qword ptr [rbp - 0xc0]
    rdi = v13425;

    // 0x142296b14: sub rsi, rcx
    rsi = v15427;

    // 0x142296b1e: mov r13, rax
    r13 = v15437;

    // 0x142296b28: sub rdx, rsi
    rdx = v15406;

    // 0x142296b35: add rax, rdx
    rax = t314;

    // 0x142296b38: add rcx, r14
    rcx = v15028;

    // 0x142296b3b: add rcx, rsi
    rcx = v15474;

    // 0x142296b3e: mov r9, qword ptr [rbp - 0xf0]
    r9 = v13792;

    // 0x142296b49: add rcx, rax
    rcx = v15482;

    // 0x142296b63: mov r8, qword ptr [rbp - 0x88]
    r8 = v13844;

    // 0x142296b6d: mov rax, qword ptr [rbp - 0x60]
    rax = v14001;

    // 0x142296b7f: mov rcx, r10
    rcx = v15414;

    // 0x142296bc0: mov bl, byte ptr [rbp - 3]
    rbx = t315;

    // 0x142296bc5: mov al, byte ptr [rbp - 1]
    rax = t316;

    // 0x142296bc8: and al, byte ptr [rbp - 2]
    rax = t317;

    // 0x142296bdf: mov rax, qword ptr [rbp - 0x90]
    rax = v13286;

    // 0x142296c0e: mov rdx, rdi
    rdx = v15418;

    // 0x142296c5e: mov esi, dword ptr [rbp - 0x10]
    rsi = t318;

    // 0x142296c61: and sil, dl
    rsi = t319;

    // 0x142296c67: mov cl, byte ptr [rbp - 4]
    rcx = t320;

    // 0x142296c99: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v14079;

    // 0x142296cbc: add r10, qword ptr [rbp - 0x48]
    r10 = t321;

    // 0x142296cc3: mov rdx, rdi
    rdx = v15945;

    // 0x142296cdc: add rdx, rcx
    rdx = v16015;

    // 0x142296cf1: mov rax, qword ptr [rbp - 0x78]
    rax = v14406;

    // 0x142296d01: shr r10, 8
    r10 = t322;

    // 0x142296d05: sub r10, rdx
    r10 = t323;

    // 0x142296d08: sub r10, rsi
    r10 = v16107;

    // 0x142296d0b: mov r14, qword ptr [rbp - 0x50]
    r14 = v14712;

    // 0x142296d17: or r14, rax
    r14 = v16079;

    // 0x142296d1a: mov rax, r14
    rax = v16140;

    // 0x142296d1d: mov rdi, qword ptr [rbp - 0x80]
    rdi = v13105;

    // 0x142296d41: add rsi, rdi
    rsi = v16149;

    // 0x142296d60: add rax, rcx
    rax = v16177;

    // 0x142296d63: add rdx, rcx
    rdx = v16183;

    // 0x142296d66: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v14867;

    // 0x142296d6d: or rdi, qword ptr [rbp - 0x20]
    rdi = v15329;

    // 0x142296d71: mov rcx, rdi
    rcx = v16205;

    // 0x142296d74: mov r12, rdi
    r12 = v16205;

    // 0x142296d7b: add rsi, rcx
    rsi = v16167;

    // 0x142296d7e: sub rdx, rcx
    rdx = v16195;

    // 0x142296d81: sub rax, rcx
    rax = v16187;

    // 0x142296d88: add rsi, rdx
    rsi = v16220;

    // 0x142296d8b: sub rax, rdx
    rax = v16236;

    // 0x142296d92: mov r13, r9
    r13 = v15490;

    // 0x142296d95: add rax, rsi
    rax = v16248;

    // 0x142296d9f: mov rax, r14
    rax = v16140;

    // 0x142296da2: mov rcx, qword ptr [rbp - 0xe0]
    rcx = v15043;

    // 0x142296dc9: add r10, rcx
    r10 = v16291;

    // 0x142296de8: add rdx, rsi
    rdx = v16305;

    // 0x142296deb: add rdi, rsi
    rdi = v16305;

    // 0x142296dee: mov rax, r14
    rax = v16140;

    // 0x142296df1: mov r8, qword ptr [rbp - 0x98]
    r8 = v15056;

    // 0x142296e18: add r11, r8
    r11 = v16347;

    // 0x142296e25: mov r9, r8
    r9 = v16347;

    // 0x142296e2c: add r9, rbx
    r9 = v16361;

    // 0x142296e2f: sub rbx, r8
    rbx = v16361;

    // 0x142296e4a: add rsi, qword ptr [rbp - 0xb8]
    rsi = v15069;

    // 0x142296e6b: mov rsi, qword ptr [rbp - 0x18]
    rsi = v15591;

    // 0x142296e90: mov r15, r14
    r15 = v16140;

    // 0x142296ea5: mov rax, qword ptr [rbp - 0xa0]
    rax = v13846;

    // 0x142296eb0: sub r8, rax
    r8 = v16436;

    // 0x142296ec1: add r8, rsi
    r8 = v16535;

    // 0x142296ed2: add rax, r14
    rax = v16551;

    // 0x142296edd: mov rax, r12
    rax = v16214;

    // 0x142296ee4: add r10, rax
    r10 = v16578;

    // 0x142296ee7: sub rdi, rax
    rdi = v16337;

    // 0x142296eea: sub rdx, rax
    rdx = v16329;

    // 0x142296eed: mov r12, qword ptr [rbp - 0xd0]
    r12 = v15437;

    // 0x142296ef8: add r10, rdi
    r10 = v16608;

    // 0x142296efb: sub rdx, rdi
    rdx = v16598;

    // 0x142296efe: mov rdi, r13
    rdi = v16268;

    // 0x142296f05: add rdx, r10
    rdx = v16612;

    // 0x142296f08: mov r13, qword ptr [rbp - 0x88]
    r13 = v13844;

    // 0x142296f16: mov rdx, qword ptr [rbp - 0x98]
    rdx = v16399;

    // 0x142296f1d: add rdx, qword ptr [rbp - 0xb8]
    rdx = v15069;

    // 0x142296f39: add rax, rbx
    rax = v16389;

    // 0x142296f3c: add rcx, rbx
    rcx = v16389;

    // 0x142296f3f: add r11, r9
    r11 = v16515;

    // 0x142296f42: sub rax, r9
    rax = v16682;

    // 0x142296f45: sub rcx, r9
    rcx = v16690;

    // 0x142296f4c: add r11, rax
    r11 = v16722;

    // 0x142296f4f: sub rcx, rax
    rcx = v16714;

    // 0x142296f52: mov rdx, rdi
    rdx = v16628;

    // 0x142296f59: add rcx, r11
    rcx = v16726;

    // 0x142296f71: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v13846;

    // 0x142296f78: add rax, rcx
    rax = v16773;

    // 0x142296f7b: add rax, r8
    rax = v16547;

    // 0x142296f7e: sub rsi, r8
    rsi = v16535;

    // 0x142296f8f: add rcx, rsi
    rcx = v16791;

    // 0x142296f96: mov r10, r12
    r10 = v16606;

    // 0x142296f99: add rax, rsi
    rax = v16813;

    // 0x142296f9c: sub rcx, rsi
    rcx = v16805;

    // 0x142296fa3: mov r8, rdx
    r8 = v16742;

    // 0x142296fa6: add rcx, rax
    rcx = v16819;

    // 0x142296fb0: mov rdi, qword ptr [rbp - 0x18]
    rdi = v16475;

    // 0x142296fb4: add rdi, qword ptr [rbp - 0x50]
    rdi = v16440;

    // 0x142296fb8: mov rdx, qword ptr [rbp - 0xc0]
    rdx = v13425;

    // 0x142296fbf: mov rax, qword ptr [rbp - 0xb0]
    rax = v13768;

    // 0x142296fc8: mov rcx, qword ptr [rbp - 0x90]
    rcx = v13286;

    // 0x142296fd1: mov r15, qword ptr [rbp - 0xd8]
    r15 = v15819;

    // 0x142296fd8: mov rax, r15
    rax = v16890;

    // 0x142296fe2: mov r9, qword ptr [rbp - 0x30]
    r9 = v15222;

    // 0x142296fe6: mov rcx, r9
    rcx = v16906;

    // 0x142296fec: sub rcx, rax
    rcx = v16910;

    // 0x142296ff4: mov rsi, qword ptr [rbp - 0x40]
    rsi = v15770;

    // 0x142296fff: mov r12, rdi
    r12 = v16862;

    // 0x142297002: sub rsi, rax
    rsi = v16939;

    // 0x142297005: sub rsi, rcx
    rsi = v16949;

    // 0x14229700c: mov rbx, rsi
    rbx = v16965;

    // 0x14229700f: mov edx, dword ptr [rbp - 0x10]
    rdx = t324;

    // 0x142297012: and dl, byte ptr [rbp - 0xa]
    rdx = t325;

    // 0x142297018: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v13662;

    // 0x142297021: mov r11, qword ptr [rbp - 0x28]
    r11 = v15371;

    // 0x142297025: mov rdx, r11
    rdx = v16992;

    // 0x142297028: sub rdx, r12
    rdx = t326;

    // 0x14229702b: lea rsi, [r12 + rax]
    rsi = v16947;

    // 0x14229702f: sub rdx, rax
    rdx = v16996;

    // 0x142297032: add rsi, rcx
    rsi = v17004;

    // 0x142297035: sub rdx, rcx
    rdx = v17006;

    // 0x142297038: add rsi, rbx
    rsi = v17014;

    // 0x14229703b: sub rdx, rbx
    rdx = v17022;

    // 0x142297042: add rdx, rsi
    rdx = v17030;

    // 0x14229705a: mov rax, rdx
    rax = v17050;

    // 0x14229708c: mov al, byte ptr [rbp - 5]
    rax = t327;

    // 0x14229708f: sub al, bl
    rax = t328;

    // 0x142297096: mov rax, r15
    rax = v16890;

    // 0x1422970a7: mov rax, r9
    rax = v16906;

    // 0x1422970bb: mov rax, r11
    rax = v16992;

    // 0x1422970be: shr rax, 0x38
    rax = t329;

    // 0x1422970c2: sub al, bl
    rax = t330;

    // 0x1422970c4: sub al, sil
    rax = t330;

    // 0x1422970c7: sub al, dil
    rax = t330;

    // 0x1422970ca: sub al, dl
    rax = t330;

    // 0x1422970cc: mul byte ptr [rbp - 4]
    rax = t331;

    // 0x1422970cf: mov rcx, qword ptr [rbp - 0x58]
    rcx = v16081;

    // 0x1422970d3: add rcx, qword ptr [rbp - 0xa8]
    rcx = v16041;

    // 0x1422970eb: add rcx, qword ptr [rbp - 0x68]
    rcx = v17283;

    // 0x1422970ef: mov rax, rcx
    rax = v17327;

    // 0x142297110: mov rdx, qword ptr [rbp - 0x78]
    rdx = v16561;

    // 0x142297114: sub r14, rdx
    r14 = v16511;

    // 0x142297121: add rax, r14
    rax = v17377;

    // 0x142297128: sub r14, rax
    r14 = v17369;

    // 0x142297135: add r14, rcx
    r14 = v17399;

    // 0x14229713c: mov rcx, qword ptr [rbp - 0x80]
    rcx = v16492;

    // 0x142297140: add rcx, qword ptr [rbp - 0xc8]
    rcx = v15030;

    // 0x142297147: add rcx, rdx
    rcx = v17415;

    // 0x14229714a: add rcx, rax
    rcx = v17423;

    // 0x14229714d: add rcx, r14
    rcx = v17431;

    // 0x142297161: mov r12, r13
    r12 = v16642;

    // 0x14229716b: pop rbp
    rbp = v12332;

    // 0x14038d534: mov rsp, r12
    rsp = v17465;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    zmm0 = t332;
    zmm0 = t333;
    zmm0 = t334;
    zmm0 = t335;
    zmm0 = t336;
    zmm0 = t337;
    zmm0 = t338;
    zmm0 = t339;
    zmm0 = 0xffffffffffffffd80000000000000000;

    // 0x14038d56b: mov r12, rsp
    r12 = v17497;

    // 0x1410a6415: mov rbp, rsp
    rbp = v18591;

    // 0x1410a6418: sub rsp, 0x230
    rsp = 0x7fff001febd0;

    // 0x1410a641f: mov rax, qword ptr [r12]
    rax = v18531;

    // 0x1410a642a: mov rax, qword ptr [r12 + 8]
    rax = v15546;

    // 0x1410a6433: mov rax, qword ptr [r12 + 0x30]
    rax = v12296;

    // 0x1410a643f: mov r14, qword ptr [r12 + 0x198]
    r14 = v18552;

    // 0x1410a6477: mov r8, rdx
    r8 = v18694;

    // 0x1410a6494: mov rax, r9
    rax = v18722;

    // 0x1410a64e0: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v12320;

    // 0x1410a6530: mov rdx, r9
    rdx = v18867;

    // 0x1410a654e: add rcx, rsi
    rcx = v18910;

    // 0x1410a656c: mov rcx, r9
    rcx = v18867;

    // 0x1410a6586: add rax, rdx
    rax = v18972;

    // 0x1410a65a1: mov rsi, rcx
    rsi = v18990;

    // 0x1410a65a4: mov rdx, rcx
    rdx = v18990;

    // 0x1410a65a7: xor rsi, rax
    rsi = v18992;

    // 0x1410a65ae: mov rcx, rsi
    rcx = v19005;

    // 0x1410a65b5: mov r8, rsi
    r8 = v19005;

    // 0x1410a65c6: mov r9, r8
    r9 = v19041;

    // 0x1410a65d3: mov rsi, rdx
    rsi = v18996;

    // 0x1410a65d6: mov rbx, rdx
    rbx = v18996;

    // 0x1410a65d9: xor rsi, rax
    rsi = v19047;

    // 0x1410a65e0: mov rcx, rsi
    rcx = v19060;

    // 0x1410a65e7: mov r8, rsi
    r8 = v19060;

    // 0x1410a6626: mov rdx, r9
    rdx = v19045;

    // 0x1410a664f: mov r11, rbx
    r11 = v19051;

    // 0x1410a6652: mov r9, rbx
    r9 = v19051;

    // 0x1410a6659: xor r11, r8
    r11 = v19175;

    // 0x1410a6660: mov rcx, r11
    rcx = v19199;

    // 0x1410a6667: mov rbx, r11
    rbx = v19199;

    // 0x1410a6698: mov r15, rcx
    r15 = v19284;

    // 0x1410a66ac: mov r11, r9
    r11 = v19179;

    // 0x1410a66af: xor r11, r8
    r11 = v19299;

    // 0x1410a66b6: mov rcx, r11
    rcx = v19310;

    // 0x1410a66bd: mov rbx, r11
    rbx = v19310;

    // 0x1410a66c4: shr rbx, cl
    rbx = v19325;

    // 0x1410a6704: imul rcx, rdi
    rcx = v19420;

    // 0x1410a6708: mov r9, rdi
    r9 = v19413;

    // 0x1410a6719: mov rdx, r14
    rdx = v18652;

    // 0x1410a6753: sub rsi, r11
    rsi = v19510;

    // 0x1410a675f: add rax, r11
    rax = v19542;

    // 0x1410a6766: add rax, rsi
    rax = v19550;

    // 0x1410a6781: mov r14, r11
    r14 = v19572;

    // 0x1410a6784: xor r14, rsi
    r14 = v19574;

    // 0x1410a678b: mov rcx, r14
    rcx = v19585;

    // 0x1410a6792: mov rax, r14
    rax = v19585;

    // 0x1410a67ad: mov r12, r11
    r12 = v19572;

    // 0x1410a67b0: xor r12, r15
    r12 = v19614;

    // 0x1410a67b7: mov rcx, r12
    rcx = v19636;

    // 0x1410a67be: mov r8, r12
    r8 = v19636;

    // 0x1410a6816: mov r15, r11
    r15 = v19572;

    // 0x1410a6819: xor r15, rax
    r15 = v19740;

    // 0x1410a6820: mov rcx, r15
    rcx = v19751;

    // 0x1410a6827: mov r12, r15
    r12 = v19751;

    // 0x1410a684d: mov rdi, rcx
    rdi = v19815;

    // 0x1410a6861: mov r15, r11
    r15 = v19572;

    // 0x1410a6864: xor r15, rax
    r15 = v19830;

    // 0x1410a686b: mov rcx, r15
    rcx = v19841;

    // 0x1410a6872: mov r12, r15
    r12 = v19841;

    // 0x1410a68b2: mov r12, r9
    r12 = v19426;

    // 0x1410a68b5: or r12, rax
    r12 = v19945;

    // 0x1410a68bc: imul r12, rax
    r12 = v19954;

    // 0x1410a68e7: mov rdi, r11
    rdi = v19572;

    // 0x1410a68ea: mov r10, r11
    r10 = v19572;

    // 0x1410a68ed: xor r10, r15
    r10 = v19987;

    // 0x1410a68f4: mov rcx, r10
    rcx = v20000;

    // 0x1410a68fb: mov r11, r10
    r11 = v20000;

    // 0x1410a6912: mov rdx, rdi
    rdx = v19989;

    // 0x1410a6915: xor rdx, r10
    rdx = v20036;

    // 0x1410a691c: mov rcx, rdx
    rcx = v20047;

    // 0x1410a6923: mov rax, rdx
    rax = v20047;

    // 0x1410a6967: mov rdx, rdi
    rdx = v19989;

    // 0x1410a696a: xor rdx, rax
    rdx = v20136;

    // 0x1410a6971: mov rcx, rdx
    rcx = v20147;

    // 0x1410a6978: mov r10, rdx
    r10 = v20147;

    // 0x1410a69b7: mov rdx, rdi
    rdx = v19989;

    // 0x1410a69ba: xor rdx, rax
    rdx = v20234;

    // 0x1410a69c1: mov rcx, rdx
    rcx = v20245;

    // 0x1410a69c8: mov r10, rdx
    r10 = v20245;

    // 0x1410a6a1d: add rax, r9
    rax = v20354;

    // 0x1410a6a26: mov r9, rbx
    r9 = v20364;

    // 0x1410a6a33: mov rbx, qword ptr [rbp - 0x80]
    rbx = v18694;

    // 0x1410a6a3b: sub r14, rax
    r14 = v20398;

    // 0x1410a6a45: add r9, rax
    r9 = v20420;

    // 0x1410a6a52: mov rdx, rdi
    rdx = v19989;

    // 0x1410a6a55: mov r12, rdi
    r12 = v19989;

    // 0x1410a6a5c: xor rdx, rax
    rdx = v20436;

    // 0x1410a6a63: mov rcx, rdx
    rcx = v20460;

    // 0x1410a6a6a: mov rsi, rdx
    rsi = v20460;

    // 0x1410a6a79: add r9, r14
    r9 = v20428;

    // 0x1410a6a91: mov r10, qword ptr [rbp - 0xc8]
    r10 = v18795;

    // 0x1410a6a98: mov rdi, r10
    rdi = v20525;

    // 0x1410a6a9b: xor rdi, rdx
    rdi = t340;

    // 0x1410a6a9e: imul rdi, rdx
    rdi = t341;

    // 0x1410a6aa2: mov rcx, rdi
    rcx = v20536;

    // 0x1410a6aa5: shr rcx, 0x3c
    rcx = t342;

    // 0x1410a6aa9: mov rax, rdi
    rax = v20536;

    // 0x1410a6aac: shr rax, 0x20
    rax = t343;

    // 0x1410a6ab0: shr rax, cl
    rax = t344;

    // 0x1410a6ab6: mov r8, rsi
    r8 = v20565;

    // 0x1410a6ac0: xor rax, rdi
    rax = t345;

    // 0x1410a6ac3: imul rax, rdx
    rax = t346;

    // 0x1410a6ad1: mov rsi, r10
    rsi = v20525;

    // 0x1410a6ad4: xor rsi, rdx
    rsi = t347;

    // 0x1410a6ad7: imul rsi, rdx
    rsi = t348;

    // 0x1410a6adb: mov rcx, rsi
    rcx = v20607;

    // 0x1410a6ade: shr rcx, 0x3c
    rcx = t349;

    // 0x1410a6ae2: mov rdi, rsi
    rdi = v20607;

    // 0x1410a6ae5: shr rdi, 0x20
    rdi = t350;

    // 0x1410a6ae9: shr rdi, cl
    rdi = t351;

    // 0x1410a6aec: xor rdi, rsi
    rdi = t352;

    // 0x1410a6aef: imul rdi, rdx
    rdi = t353;

    // 0x1410a6b05: xor rdi, rax
    rdi = t354;

    // 0x1410a6b12: xor rcx, rdi
    rcx = t355;

    // 0x1410a6b1c: sete r8b
    r8 = t356;

    // 0x1410a6b2e: mov rdi, r10
    rdi = v20525;

    // 0x1410a6b31: mov r9, r10
    r9 = v20525;

    // 0x1410a6b34: xor rdi, rdx
    rdi = t357;

    // 0x1410a6b37: imul rdi, rdx
    rdi = t358;

    // 0x1410a6b3b: mov rcx, rdi
    rcx = v20707;

    // 0x1410a6b3e: shr rcx, 0x3c
    rcx = t359;

    // 0x1410a6b42: mov r10, rdi
    r10 = v20707;

    // 0x1410a6b45: shr r10, 0x20
    r10 = t360;

    // 0x1410a6b49: shr r10, cl
    r10 = t361;

    // 0x1410a6b4c: xor r10, rdi
    r10 = t362;

    // 0x1410a6b4f: imul r10, rdx
    r10 = t363;

    // 0x1410a6b53: xor r10, rax
    r10 = t364;

    // 0x1410a6b62: xor rdx, r10
    rdx = t365;

    // 0x1410a6b6c: sete cl
    rcx = t366;

    // 0x1410a6b6f: mov r14d, ecx
    r14 = t367;

    // 0x1410a6b82: mov rdi, r9
    rdi = v20698;

    // 0x1410a6b85: xor rdi, rdx
    rdi = t368;

    // 0x1410a6b88: imul rdi, rdx
    rdi = t369;

    // 0x1410a6b8c: mov rcx, rdi
    rcx = v20804;

    // 0x1410a6b8f: shr rcx, 0x3c
    rcx = t370;

    // 0x1410a6b93: mov r10, rdi
    r10 = v20804;

    // 0x1410a6b96: shr r10, 0x20
    r10 = t371;

    // 0x1410a6b9a: shr r10, cl
    r10 = t372;

    // 0x1410a6b9d: xor r10, rdi
    r10 = t373;

    // 0x1410a6ba0: imul r10, rdx
    r10 = t374;

    // 0x1410a6ba4: xor r10, rax
    r10 = t375;

    // 0x1410a6ba7: mov eax, r14d
    rax = t367;

    // 0x1410a6baa: and al, r8b
    rax = t376;

    // 0x1410a6bb7: xor rcx, r10
    rcx = t377;

    // 0x1410a6bc6: sete cl
    rcx = t378;

    // 0x1410a6bcf: movzx eax, al
    rax = t379;

    // 0x1410a6bd8: and eax, ecx
    rax = t380;

    // 0x1410a6bda: or eax, dword ptr [rbp - 0x60]
    rax = t381;

    // 0x1410a6bdd: mov rdi, rax
    rdi = v20911;

    // 0x1410a6bee: mov rdx, qword ptr [rbp - 0x10]
    rdx = v19051;

    // 0x1410a6bf2: xor rdx, rax
    rdx = v20931;

    // 0x1410a6bf9: mov rcx, rdx
    rcx = v20942;

    // 0x1410a6c00: mov r8, rdx
    r8 = v20942;

    // 0x1410a6c1c: mov rax, r8
    rax = v20982;

    // 0x1410a6c1f: sub rax, rsi
    rax = v21000;

    // 0x1410a6c2f: imul r13, rdi
    r13 = t382;

    // 0x1410a6c3d: mov r8, qword ptr [rbp - 0xb0]
    r8 = v18834;

    // 0x1410a6c44: mov rdi, r8
    rdi = v21026;

    // 0x1410a6c47: xor rdi, rdx
    rdi = v21024;

    // 0x1410a6c4e: mov rcx, rdi
    rcx = v21037;

    // 0x1410a6c55: mov rax, rdi
    rax = v21037;

    // 0x1410a6c5f: add r13, rsi
    r13 = v21020;

    // 0x1410a6c73: mov rsi, r8
    rsi = v21026;

    // 0x1410a6c76: mov r9, r8
    r9 = v21026;

    // 0x1410a6c79: xor rsi, rdx
    rsi = v21085;

    // 0x1410a6c80: mov rcx, rsi
    rcx = v21098;

    // 0x1410a6c87: mov rdi, rsi
    rdi = v21098;

    // 0x1410a6c98: mov r10, rbx
    r10 = v20406;

    // 0x1410a6cab: sub rsi, r13
    rsi = t383;

    // 0x1410a6cd5: mov r8, rcx
    r8 = v21210;

    // 0x1410a6ce9: mov rdi, r9
    rdi = v21089;

    // 0x1410a6cec: mov r14, r9
    r14 = v21089;

    // 0x1410a6cef: xor rdi, rdx
    rdi = v21225;

    // 0x1410a6cf6: mov rcx, rdi
    rcx = v21238;

    // 0x1410a6cfd: mov r9, rdi
    r9 = v21238;

    // 0x1410a6d3c: mov rdi, r14
    rdi = v21229;

    // 0x1410a6d3f: xor rdi, rdx
    rdi = v21323;

    // 0x1410a6d46: mov rcx, rdi
    rcx = v21334;

    // 0x1410a6d4d: mov r9, rdi
    r9 = v21334;

    // 0x1410a6d66: mov r8, r10
    r8 = v21138;

    // 0x1410a6d97: mov r9, r14
    r9 = v21229;

    // 0x1410a6d9a: xor r9, rdi
    r9 = v21437;

    // 0x1410a6da1: mov rcx, r9
    rcx = v21448;

    // 0x1410a6da8: mov r10, r9
    r10 = v21448;

    // 0x1410a6dc3: mov rax, r10
    rax = v21488;

    // 0x1410a6dc6: sub rax, r13
    rax = t384;

    // 0x1410a6dc9: sub rax, rsi
    rax = v21508;

    // 0x1410a6dd6: add rdi, rax
    rdi = t385;

    // 0x1410a6de3: mov r9, r12
    r9 = v20440;

    // 0x1410a6de6: xor r9, rax
    r9 = v21534;

    // 0x1410a6ded: mov rcx, r9
    rcx = v21545;

    // 0x1410a6df4: mov r10, r9
    r10 = v21545;

    // 0x1410a6e25: mov rax, r10
    rax = v21585;

    // 0x1410a6e28: sub rax, r13
    rax = t386;

    // 0x1410a6e2b: sub rax, rsi
    rax = v21636;

    // 0x1410a6e2e: sub rax, rdi
    rax = v21644;

    // 0x1410a6e3b: add r10, rax
    r10 = t387;

    // 0x1410a6e4d: lea rax, [rdx + r13]
    rax = v21066;

    // 0x1410a6e51: add rax, r10
    rax = v21694;

    // 0x1410a6e5e: sub r14, rax
    r14 = t388;

    // 0x1410a6e6b: mov r11, qword ptr [rbp - 0xd0]
    r11 = v18639;

    // 0x1410a6e72: mov r12, r11
    r12 = v21716;

    // 0x1410a6e75: xor r12, r15
    r12 = t389;

    // 0x1410a6e78: imul r12, r15
    r12 = t390;

    // 0x1410a6e7c: mov rcx, r12
    rcx = v21727;

    // 0x1410a6e7f: shr rcx, 0x3c
    rcx = t391;

    // 0x1410a6e83: mov rbx, r12
    rbx = v21727;

    // 0x1410a6e86: shr rbx, 0x20
    rbx = t392;

    // 0x1410a6e8a: shr rbx, cl
    rbx = t393;

    // 0x1410a6e97: mov r9, r11
    r9 = v21716;

    // 0x1410a6e9a: xor r9, r8
    r9 = t394;

    // 0x1410a6e9d: imul r9, r8
    r9 = t395;

    // 0x1410a6ea1: mov rcx, r9
    rcx = v21767;

    // 0x1410a6ea4: shr rcx, 0x3c
    rcx = t396;

    // 0x1410a6ea8: mov rax, r9
    rax = v21767;

    // 0x1410a6eab: shr rax, 0x20
    rax = t397;

    // 0x1410a6eaf: shr rax, cl
    rax = t398;

    // 0x1410a6eb2: xor rbx, r12
    rbx = t399;

    // 0x1410a6eb5: imul rbx, r15
    rbx = t400;

    // 0x1410a6eb9: xor rax, r9
    rax = t401;

    // 0x1410a6ebc: imul rax, r8
    rax = t402;

    // 0x1410a6ec0: xor rbx, rax
    rbx = t403;

    // 0x1410a6ecd: xor r15, rbx
    r15 = t404;

    // 0x1410a6eda: mov r9, r11
    r9 = v21716;

    // 0x1410a6edd: xor r9, r8
    r9 = t405;

    // 0x1410a6ee0: imul r9, r8
    r9 = t406;

    // 0x1410a6ee4: mov rcx, r9
    rcx = v21845;

    // 0x1410a6ee7: shr rcx, 0x3c
    rcx = t407;

    // 0x1410a6eeb: mov rbx, r9
    rbx = v21845;

    // 0x1410a6eee: shr rbx, 0x20
    rbx = t408;

    // 0x1410a6ef2: shr rbx, cl
    rbx = t409;

    // 0x1410a6ef5: xor rbx, r9
    rbx = t410;

    // 0x1410a6ef8: imul rbx, r8
    rbx = t411;

    // 0x1410a6efc: xor rbx, rax
    rbx = t412;

    // 0x1410a6f09: xor rcx, rbx
    rcx = t413;

    // 0x1410a6f0c: mov r12, qword ptr [rbp - 0x58]
    r12 = v19441;

    // 0x1410a6f13: mov r9, qword ptr [rbp - 0x20]
    r9 = v19497;

    // 0x1410a6f26: or rcx, r15
    rcx = t414;

    // 0x1410a6f29: sete bl
    rbx = t415;

    // 0x1410a6f39: mov r9, r11
    r9 = v21716;

    // 0x1410a6f3c: xor r9, r8
    r9 = t416;

    // 0x1410a6f3f: imul r9, r8
    r9 = t417;

    // 0x1410a6f43: mov rcx, r9
    rcx = v21958;

    // 0x1410a6f46: shr rcx, 0x3c
    rcx = t418;

    // 0x1410a6f4a: mov r15, r9
    r15 = v21958;

    // 0x1410a6f4d: shr r15, 0x20
    r15 = t419;

    // 0x1410a6f51: shr r15, cl
    r15 = t420;

    // 0x1410a6f54: xor r15, r9
    r15 = t421;

    // 0x1410a6f57: imul r15, r8
    r15 = t422;

    // 0x1410a6f5b: xor r15, rax
    r15 = t423;

    // 0x1410a6f71: sete r8b
    r8 = t424;

    // 0x1410a6f7b: mov r15, r8
    r15 = v22021;

    // 0x1410a6f88: xor r11, r8
    r11 = t425;

    // 0x1410a6f8b: imul r11, r8
    r11 = t426;

    // 0x1410a6f8f: mov rcx, r11
    rcx = v22039;

    // 0x1410a6f92: shr rcx, 0x3c
    rcx = t427;

    // 0x1410a6f96: mov rbx, r11
    rbx = v22039;

    // 0x1410a6f99: shr rbx, 0x20
    rbx = t428;

    // 0x1410a6f9d: shr rbx, cl
    rbx = t429;

    // 0x1410a6fa0: xor rbx, r11
    rbx = t430;

    // 0x1410a6fa3: imul rbx, r8
    rbx = t431;

    // 0x1410a6fa7: xor rbx, rax
    rbx = t432;

    // 0x1410a6faa: sub rbx, r13
    rbx = t433;

    // 0x1410a6fad: sub rbx, rsi
    rbx = v22086;

    // 0x1410a6fb0: sub rbx, rdi
    rbx = v22094;

    // 0x1410a6fb3: sub rbx, r10
    rbx = v22102;

    // 0x1410a6fb6: sub rbx, r14
    rbx = v22110;

    // 0x1410a6fc3: add rax, rbx
    rax = t434;

    // 0x1410a6fc6: add r13, qword ptr [rbp - 0x88]
    r13 = t435;

    // 0x1410a6fcd: add r13, rdx
    r13 = v22136;

    // 0x1410a6fd0: add r13, r10
    r13 = v22144;

    // 0x1410a6fd3: add r13, r14
    r13 = v22152;

    // 0x1410a6fda: mov r14, r15
    r14 = v22028;

    // 0x1410a6fee: mov rbx, qword ptr [rbp - 0x70]
    rbx = v19989;

    // 0x1410a6ff2: mov rdi, rbx
    rdi = v22187;

    // 0x1410a6ff5: xor rdi, rsi
    rdi = v22185;

    // 0x1410a6ffc: mov rcx, rdi
    rcx = v22198;

    // 0x1410a7003: mov rdx, rdi
    rdx = v22198;

    // 0x1410a7017: add r13, rcx
    r13 = t436;

    // 0x1410a701a: add r13, rax
    r13 = v22229;

    // 0x1410a7035: mov rsi, rbx
    rsi = v22187;

    // 0x1410a7038: xor rsi, rax
    rsi = v22267;

    // 0x1410a703f: mov rcx, rsi
    rcx = v22278;

    // 0x1410a7046: mov rdi, rsi
    rdi = v22278;

    // 0x1410a7099: mov r12, qword ptr [rbp - 0x78]
    r12 = v19927;

    // 0x1410a70a1: add rax, rdx
    rax = v22353;

    // 0x1410a70ae: mov rcx, qword ptr [rbp - 0x68]
    rcx = v18626;

    // 0x1410a70b2: imul rdi, rcx
    rdi = t437;

    // 0x1410a70ba: sub rcx, rax
    rcx = t438;

    // 0x1410a70c7: add rcx, rsi
    rcx = t439;

    // 0x1410a70ca: mov r8, qword ptr [rbp - 0x18]
    r8 = v20911;

    // 0x1410a70ce: mov rdx, r8
    rdx = v22429;

    // 0x1410a70d1: imul rdx, rcx
    rdx = t440;

    // 0x1410a70d5: sub rdi, rax
    rdi = t441;

    // 0x1410a70d8: sub rdi, rdx
    rdi = t442;

    // 0x1410a70db: add rdi, rsi
    rdi = t443;

    // 0x1410a70de: mov r9, qword ptr [rbp - 0x50]
    r9 = v21670;

    // 0x1410a70e2: or r9, qword ptr [rbp - 0xa0]
    r9 = v21612;

    // 0x1410a70e9: mov rsi, r9
    rsi = v22463;

    // 0x1410a70ec: mov r15, r9
    r15 = v22463;

    // 0x1410a70f3: mov r10, qword ptr [rbp - 0x28]
    r10 = v21159;

    // 0x1410a70f7: or rsi, r10
    rsi = v22485;

    // 0x1410a70fe: sub rcx, rdx
    rcx = t444;

    // 0x1410a7101: add rdx, rax
    rdx = t445;

    // 0x1410a7104: sub rcx, rdi
    rcx = v22498;

    // 0x1410a7107: add rdx, rdi
    rdx = v22506;

    // 0x1410a7114: add rsi, rdx
    rsi = t446;

    // 0x1410a7117: mov rax, r14
    rax = v22172;

    // 0x1410a711a: or rax, qword ptr [rbp - 0x48]
    rax = v21914;

    // 0x1410a7122: mov r13, rax
    r13 = v22542;

    // 0x1410a7129: add rsi, rcx
    rsi = v22532;

    // 0x1410a7133: mov rdx, rbx
    rdx = v22187;

    // 0x1410a7148: mov r9, rcx
    r9 = v22605;

    // 0x1410a714b: mov rcx, rbx
    rcx = v22187;

    // 0x1410a714e: mov r14, rbx
    r14 = v22187;

    // 0x1410a715c: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v18639;

    // 0x1410a7163: sub rsi, rbx
    rsi = v22641;

    // 0x1410a7166: mov rax, r8
    rax = v22429;

    // 0x1410a7169: or rax, r12
    rax = v22651;

    // 0x1410a716c: imul rax, rsi
    rax = t447;

    // 0x1410a7170: mov r11, rsi
    r11 = v22643;

    // 0x1410a71ad: mov rdi, rbx
    rdi = v22187;

    // 0x1410a71ce: mov rdi, r8
    rdi = v22754;

    // 0x1410a71fc: mov rcx, rsi
    rcx = v22855;

    // 0x1410a7203: sub rdx, r14
    rdx = v22878;

    // 0x1410a7206: add rdx, rcx
    rdx = v22887;

    // 0x1410a7209: sub rdx, rax
    rdx = t448;

    // 0x1410a7210: add rdx, rax
    rdx = v22660;

    // 0x1410a7213: mov rcx, r11
    rcx = v22664;

    // 0x1410a7216: sub rcx, rdx
    rcx = t449;

    // 0x1410a7219: lea rax, [rdx + r14]
    rax = v22922;

    // 0x1410a721d: neg rdx
    rdx = t450;

    // 0x1410a7224: add rax, rdx
    rax = v22940;

    // 0x1410a7227: sub rcx, rdx
    rcx = v22932;

    // 0x1410a722e: add rcx, rax
    rcx = v22954;

    // 0x1410a7242: xor r15, qword ptr [rbp - 0x58]
    r15 = 0xed4f2f6755cc92b2;

    // 0x1410a7250: mov r14, qword ptr [rbp - 0xa8]
    r14 = v18709;

    // 0x1410a7268: mov r9, qword ptr [rbp - 0x10]
    r9 = v19051;

    // 0x1410a726c: mov rdi, r9
    rdi = v23020;

    // 0x1410a726f: xor rdi, rsi
    rdi = v23018;

    // 0x1410a7276: mov rcx, rdi
    rcx = v23031;

    // 0x1410a727d: mov rax, rdi
    rax = v23031;

    // 0x1410a72a5: mov rsi, r9
    rsi = v23020;

    // 0x1410a72a8: xor rsi, rdx
    rsi = v23081;

    // 0x1410a72af: mov rcx, rsi
    rcx = v23092;

    // 0x1410a72b6: mov rdi, rsi
    rdi = v23092;

    // 0x1410a7304: mov rsi, r14
    rsi = v23004;

    // 0x1410a731f: mov rdi, r13
    rdi = v23161;

    // 0x1410a732b: seta r11b
    r11 = 0x1;

    // 0x1410a7345: mov rcx, r14
    rcx = v23004;

    // 0x1410a7360: mov r9, r13
    r9 = v23161;

    // 0x1410a73a7: mov rcx, r14
    rcx = v23004;

    // 0x1410a73cc: mov r8, qword ptr [rbp - 0x40]
    r8 = v20493;

    // 0x1410a73d0: mov r12, qword ptr [r9 + r8]
    r12 = 0x0;

    // 0x1410a73f1: btr rax, 0x3f
    rax = v23425;

    // 0x1410a73f6: or rax, rcx
    rax = v23545;

    // 0x1410a7407: add r10, r15
    r10 = v22995;

    // 0x1410a7417: mov rcx, rax
    rcx = v23570;

    // 0x1410a7420: imul rcx, qword ptr [rbp - 0x18]
    rcx = t451;

    // 0x1410a7425: sub rax, rcx
    rax = t452;

    // 0x1410a742b: add r10, rcx
    r10 = t453;

    // 0x1410a743c: add rcx, rax
    rcx = t454;

    // 0x1410a7444: sub rax, rcx
    rax = v23600;

    // 0x1410a7447: add r10, rcx
    r10 = v23616;

    // 0x1410a7458: add rcx, rax
    rcx = t455;

    // 0x1410a7460: sub rax, rcx
    rax = v23642;

    // 0x1410a7463: add r10, rcx
    r10 = v23650;

    // 0x1410a7470: add rcx, r10
    rcx = t456;

    // 0x1410a7478: add rcx, rax
    rcx = v23694;

    // 0x1410a7491: mov rdi, rcx
    rdi = v23744;

    // 0x1410a74a8: mov ebx, 0x1fffff
    rbx = 0x1fffff;

    // 0x1410a74ad: and r10d, ebx
    r10 = 0x18d524;

    // 0x1410a74b0: mov r9, r12
    r9 = v23489;

    // 0x1410a74b7: mov rdx, r12
    rdx = v23489;

    // 0x1410a74be: and edx, 0x381cf
    rdx = 0x0;

    // 0x1410a74cd: and eax, ebx
    rax = 0x124942;

    // 0x1410a74d9: setb r13b
    r13 = 0x0;

    // 0x1410a74dd: add r9d, r13d
    r9 = 0x0;

    // 0x1410a74e3: sub esi, edx
    rsi = 0x0;

    // 0x1410a74e5: add ecx, edi
    rcx = 0x124942;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t457;
    *(uint8_t*)0x7fff001fee4e = t458;
    *(uint8_t*)0x7fff001fee4d = t459;
    *(uint8_t*)0x7fff001fee4c = t460;
    *(uint8_t*)0x7fff001fee4b = t461;
    *(uint8_t*)0x7fff001fee4a = t462;
    *(uint8_t*)0x7fff001fee49 = t463;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t464;
    *(uint8_t*)0x7fff001fee76 = t465;
    *(uint8_t*)0x7fff001fee75 = t466;
    *(uint8_t*)0x7fff001fee74 = t467;
    *(uint8_t*)0x7fff001fee73 = t468;
    *(uint8_t*)0x7fff001fee72 = t469;
    *(uint8_t*)0x7fff001fee71 = t470;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t471;
    *(uint8_t*)0x7fff001fee96 = t472;
    *(uint8_t*)0x7fff001fee95 = t473;
    *(uint8_t*)0x7fff001fee94 = t474;
    *(uint8_t*)0x7fff001fee93 = t475;
    *(uint8_t*)0x7fff001fee92 = t476;
    *(uint8_t*)0x7fff001fee91 = t477;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t478;
    *(uint8_t*)0x7fff001feece = t479;
    *(uint8_t*)0x7fff001feecd = t480;
    *(uint8_t*)0x7fff001feecc = t481;
    *(uint8_t*)0x7fff001feecb = t482;
    *(uint8_t*)0x7fff001feeca = t483;
    *(uint8_t*)0x7fff001feec9 = t484;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t485;
    *(uint8_t*)0x7fff001fee26 = t486;
    *(uint8_t*)0x7fff001fee25 = t487;
    *(uint8_t*)0x7fff001fee24 = t488;
    *(uint8_t*)0x7fff001fee23 = t489;
    *(uint8_t*)0x7fff001fee22 = t490;
    *(uint8_t*)0x7fff001fee21 = t491;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t492;
    *(uint8_t*)0x7fff001fef2e = t493;
    *(uint8_t*)0x7fff001fef2d = t494;
    *(uint8_t*)0x7fff001fef2c = t495;
    *(uint8_t*)0x7fff001fef2b = t496;
    *(uint8_t*)0x7fff001fef2a = t497;
    *(uint8_t*)0x7fff001fef29 = t498;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t499;
    *(uint8_t*)0x7fff001fef3e = t500;
    *(uint8_t*)0x7fff001fef3d = t501;
    *(uint8_t*)0x7fff001fef3c = t502;
    *(uint8_t*)0x7fff001fef3b = t503;
    *(uint8_t*)0x7fff001fef3a = t504;
    *(uint8_t*)0x7fff001fef39 = t505;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t506;
    *(uint8_t*)0x7fff001fef46 = t507;
    *(uint8_t*)0x7fff001fef45 = t508;
    *(uint8_t*)0x7fff001fef44 = t509;
    *(uint8_t*)0x7fff001fef43 = t510;
    *(uint8_t*)0x7fff001fef42 = t511;
    *(uint8_t*)0x7fff001fef41 = t512;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t513;
    *(uint8_t*)0x7fff001fef66 = t514;
    *(uint8_t*)0x7fff001fef65 = t515;
    *(uint8_t*)0x7fff001fef64 = t516;
    *(uint8_t*)0x7fff001fef63 = t517;
    *(uint8_t*)0x7fff001fef62 = t518;
    *(uint8_t*)0x7fff001fef61 = t519;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t520;
    *(uint8_t*)0x7fff001fef96 = t521;
    *(uint8_t*)0x7fff001fef95 = t522;
    *(uint8_t*)0x7fff001fef94 = t523;
    *(uint8_t*)0x7fff001fef93 = t524;
    *(uint8_t*)0x7fff001fef92 = t525;
    *(uint8_t*)0x7fff001fef91 = t526;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t527;
    *(uint8_t*)0x7fff001fef9e = t528;
    *(uint8_t*)0x7fff001fef9d = t529;
    *(uint8_t*)0x7fff001fef9c = t530;
    *(uint8_t*)0x7fff001fef9b = t531;
    *(uint8_t*)0x7fff001fef9a = t532;
    *(uint8_t*)0x7fff001fef99 = t533;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t534;
    *(uint8_t*)0x7fff001fefb6 = t535;
    *(uint8_t*)0x7fff001fefb5 = t536;
    *(uint8_t*)0x7fff001fefb4 = t537;
    *(uint8_t*)0x7fff001fefb3 = t538;
    *(uint8_t*)0x7fff001fefb2 = t539;
    *(uint8_t*)0x7fff001fefb1 = t540;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14045c599: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14168b363: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14168b374: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x141e88249: push rbp
    *(uint8_t*)0x7fff001fee37 = t513;
    *(uint8_t*)0x7fff001fee36 = t514;
    *(uint8_t*)0x7fff001fee35 = t515;
    *(uint8_t*)0x7fff001fee34 = t516;
    *(uint8_t*)0x7fff001fee33 = t517;
    *(uint8_t*)0x7fff001fee32 = t518;
    *(uint8_t*)0x7fff001fee31 = t519;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e88257: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x141e88309: mov qword ptr [rbp - 0xa8], rcx
    *(uint64_t*)0x7fff001fed88 = v2975;

    // 0x141e88352: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v3062;

    // 0x141e8839f: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e883a6: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed98 = v3173;

    // 0x141e883df: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v3230;

    // 0x141e88467: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v3402;

    // 0x141e884aa: mov qword ptr [rbp - 0x110], rcx
    *(uint64_t*)0x7fff001fed20 = v3482;

    // 0x141e884c1: mov qword ptr [rbp - 0x50], rcx
    *(uint64_t*)0x7fff001fede0 = v3504;

    // 0x141e884cf: mov qword ptr [rbp - 0x120], r8
    *(uint64_t*)0x7fff001fed10 = v3533;

    // 0x141e884e2: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v2809;

    // 0x141e884e6: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x1ccb94d79ab24cfa;

    // 0x141e88525: mov qword ptr [rbp - 0x138], rdi
    *(uint64_t*)0x7fff001fecf8 = v3620;

    // 0x141e88543: mov qword ptr [rbp - 0x130], rdi
    *(uint64_t*)0x7fff001fed00 = v3655;

    // 0x141e885f1: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed40 = v3853;

    // 0x141e88634: mov qword ptr [rbp - 0xf8], r10
    *(uint64_t*)0x7fff001fed38 = v3933;

    // 0x141e88656: mov qword ptr [rbp - 0x128], rcx
    *(uint64_t*)0x7fff001fed08 = v3971;

    // 0x141e88675: mov qword ptr [rbp - 8], r12
    *(uint64_t*)0x7fff001fee28 = v2807;

    // 0x141e886ab: mov qword ptr [rbp - 0xe8], rcx
    *(uint64_t*)0x7fff001fed48 = v4084;

    // 0x141e886de: mov qword ptr [rbp - 0x90], r14
    *(uint64_t*)0x7fff001feda0 = v4144;

    // 0x141e887b6: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3975;

    // 0x141e887bc: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v4425;

    // 0x141e887c4: mov qword ptr [rbp - 0x20], r12
    *(uint64_t*)0x7fff001fee10 = v4406;

    // 0x141e887c8: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v4443;

    // 0x141e887e5: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x881ece36d22943a4;

    // 0x141e8882d: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc9a03ca0fcaf84a;

    // 0x141e88833: mov dword ptr [rbp - 0x60], eax
    *(uint32_t*)0x7fff001fedd0 = 0x0;

    // 0x141e88840: mov qword ptr [rbp - 0x30], r9
    *(uint64_t*)0x7fff001fee00 = v4287;

    // 0x141e88873: cmp r14, rcx
    *(bytes<0>*)<sym> = 0xc44a0cb5f6bbd9be;

    // 0x141e88888: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v4704;

    // 0x141e888bb: mov qword ptr [rbp - 0x118], rax
    *(uint64_t*)0x7fff001fed18 = v4773;

    // 0x141e888d1: mov qword ptr [rbp - 0x28], rsi
    *(uint64_t*)0x7fff001fee08 = v4477;

    // 0x141e888e0: mov qword ptr [rbp - 0x70], rcx
    *(uint64_t*)0x7fff001fedc0 = v4834;

    // 0x141e888ec: mov qword ptr [rbp - 0x100], rcx
    *(uint64_t*)0x7fff001fed30 = v4859;

    // 0x141e88978: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x1906643cf2afb507;

    // 0x141e889c6: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x134bf5a0d5310924;

    // 0x141e889cc: mov dword ptr [rbp - 0x58], edx
    *(uint32_t*)0x7fff001fedd8 = 0x0;

    // 0x141e88a08: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xaa55892696a372d;

    // 0x141e88a13: mov dword ptr [rbp - 0x54], ecx
    *(uint32_t*)0x7fff001feddc = 0x0;

    // 0x141e88a47: mov qword ptr [rbp - 0x108], r11
    *(uint64_t*)0x7fff001fed28 = v5276;

    // 0x141e88b59: mov qword ptr [rbp - 0xc0], rdx
    *(uint64_t*)0x7fff001fed70 = v5220;

    // 0x141e88b86: and r11d, ebx
    *(bytes<0>*)<sym> = t541;

    // 0x141e88b97: cmp r10b, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88b9d: cmp r10b, cl
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88c21: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x474f4aeee8e6519e;

    // 0x141e88c63: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x66b47a527ae3329e;

    // 0x141e88ca6: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x6f9c2983e5ab56df;

    // 0x141e88ce5: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v6120;

    // 0x141e88d0c: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6184;

    // 0x141e88d30: mov qword ptr [rbp - 0xd0], r11
    *(uint64_t*)0x7fff001fed60 = v6069;

    // 0x141e88d3e: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6258;

    // 0x141e88d81: mov qword ptr [rbp - 0xd8], r9
    *(uint8_t*)0x7fff001fed5f = t542;
    *(uint8_t*)0x7fff001fed5e = t543;
    *(uint8_t*)0x7fff001fed5d = t544;
    *(uint8_t*)0x7fff001fed5c = t545;
    *(uint8_t*)0x7fff001fed5b = t546;
    *(uint8_t*)0x7fff001fed5a = t547;
    *(uint8_t*)0x7fff001fed59 = t548;
    *(uint64_t*)0x7fff001fed58 = v6317;

    // 0x141e88d8e: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = t549;
    *(uint8_t*)0x7fff001fed56 = t550;
    *(uint8_t*)0x7fff001fed55 = t551;
    *(uint8_t*)0x7fff001fed54 = t552;
    *(uint8_t*)0x7fff001fed53 = t553;
    *(uint8_t*)0x7fff001fed52 = t554;
    *(uint8_t*)0x7fff001fed51 = t555;
    *(uint64_t*)0x7fff001fed50 = v6332;

    // 0x141e88dde: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v6436;

    // 0x141e88de8: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v6427;

    // 0x141e88df3: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = t556;
    *(uint8_t*)0x7fff001fed6e = t557;
    *(uint8_t*)0x7fff001fed6d = t558;
    *(uint8_t*)0x7fff001fed6c = t559;
    *(uint8_t*)0x7fff001fed6b = t560;
    *(uint8_t*)0x7fff001fed6a = t561;
    *(uint8_t*)0x7fff001fed69 = t562;
    *(uint64_t*)0x7fff001fed68 = v6480;

    // 0x141e88ebe: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v6670;

    // 0x141e88f1c: cmp r11d, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88f24: cmp eax, r11d
    *(bytes<0>*)<sym> = 0xf8100000;

    // 0x141e88f48: test ebx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e88f51: test r11d, r11d
    *(bytes<0>*)<sym> = 0x1;

    // 0x141e88f65: cmp esi, r11d
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x141e88f90: mov qword ptr [rbp - 8], r13
    *(uint8_t*)0x7fff001fee2f = t563;
    *(uint8_t*)0x7fff001fee2e = t564;
    *(uint8_t*)0x7fff001fee2d = t565;
    *(uint8_t*)0x7fff001fee2c = t566;
    *(uint8_t*)0x7fff001fee2b = t567;
    *(uint8_t*)0x7fff001fee2a = t568;
    *(uint8_t*)0x7fff001fee29 = t569;
    *(uint64_t*)0x7fff001fee28 = v7020;

    // 0x141e88fa2: mov qword ptr [r13 + rsi], rbx
    *(uint64_t*)0x7fff001fecf0 = v7033;

    // 0x141e890a0: cmp eax, 2
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e890a6: cmp eax, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e890c0: cmp ecx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e890ca: mov qword ptr [rax], rcx
    *(uint64_t*)0x7fff001fee40 = v7428;

    // 0x141e890d4: mov qword ptr [rax + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t570;
    *(uint8_t*)0x7fff001fee4e = t571;
    *(uint8_t*)0x7fff001fee4d = t572;
    *(uint8_t*)0x7fff001fee4c = t573;
    *(uint8_t*)0x7fff001fee4b = t574;
    *(uint8_t*)0x7fff001fee4a = t575;
    *(uint8_t*)0x7fff001fee49 = t576;
    *(uint64_t*)0x7fff001fee48 = v7441;

    // 0x141e890db: mov qword ptr [rax + 0x30], r12
    *(uint8_t*)0x7fff001fee77 = t577;
    *(uint8_t*)0x7fff001fee76 = t578;
    *(uint8_t*)0x7fff001fee75 = t579;
    *(uint8_t*)0x7fff001fee74 = t580;
    *(uint8_t*)0x7fff001fee73 = t581;
    *(uint8_t*)0x7fff001fee72 = t582;
    *(uint8_t*)0x7fff001fee71 = t583;
    *(uint64_t*)0x7fff001fee70 = v6624;

    // 0x141e8911b: mov qword ptr [r12 + 0xf0], r9
    *(uint64_t*)0x7fff001fef30 = v7196;

    // 0x141e89184: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t584;
    *(uint8_t*)0x7fff001fef46 = t585;
    *(uint8_t*)0x7fff001fef45 = t586;
    *(uint8_t*)0x7fff001fef44 = t587;
    *(uint8_t*)0x7fff001fef43 = t588;
    *(uint8_t*)0x7fff001fef42 = t589;
    *(uint8_t*)0x7fff001fef41 = t590;
    *(uint64_t*)0x7fff001fef40 = v7651;

    // 0x141e891cd: mov qword ptr [r12 + 0x158], rdx
    *(uint8_t*)0x7fff001fef9f = t591;
    *(uint8_t*)0x7fff001fef9e = t592;
    *(uint8_t*)0x7fff001fef9d = t593;
    *(uint8_t*)0x7fff001fef9c = t594;
    *(uint8_t*)0x7fff001fef9b = t595;
    *(uint8_t*)0x7fff001fef9a = t596;
    *(uint8_t*)0x7fff001fef99 = t597;
    *(uint64_t*)0x7fff001fef98 = v7734;

    // 0x141e8920b: mov qword ptr [r12 + 0x170], r8
    *(uint8_t*)0x7fff001fefb7 = t598;
    *(uint8_t*)0x7fff001fefb6 = t599;
    *(uint8_t*)0x7fff001fefb5 = t600;
    *(uint8_t*)0x7fff001fefb4 = t601;
    *(uint8_t*)0x7fff001fefb3 = t602;
    *(uint8_t*)0x7fff001fefb2 = t603;
    *(uint8_t*)0x7fff001fefb1 = t604;
    *(uint64_t*)0x7fff001fefb0 = v7796;

    // 0x141e89323: mov qword ptr [r12 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v8181;

    // 0x1407b7d39: push rbp
    *(uint8_t*)0x7fff001fee37 = t605;
    *(uint8_t*)0x7fff001fee36 = t606;
    *(uint8_t*)0x7fff001fee35 = t607;
    *(uint8_t*)0x7fff001fee34 = t608;
    *(uint8_t*)0x7fff001fee33 = t609;
    *(uint8_t*)0x7fff001fee32 = t610;
    *(uint8_t*)0x7fff001fee31 = t611;
    *(uint64_t*)0x7fff001fee30 = v8354;

    // 0x1407b7d51: mov qword ptr [rbp - 0x118], r8
    *(uint64_t*)0x7fff001fed18 = v8383;

    // 0x1407b7d60: mov qword ptr [rbp - 0xb8], rdx
    *(uint64_t*)0x7fff001fed78 = v8396;

    // 0x1407b7d86: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdcb92829fdf549fb;

    // 0x1407b7d99: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xdcb92829fdf549fc;

    // 0x1407b7dc4: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v8487;

    // 0x1407b7de5: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v8525;

    // 0x1407b7e56: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fedf8 = v8664;

    // 0x1407b7e5d: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v8682;

    // 0x1407b7e6b: mov qword ptr [rbp - 0x58], rdi
    *(uint64_t*)0x7fff001fedd8 = v8546;

    // 0x1407b7ea3: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed48 = v8773;

    // 0x1407b7ead: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v8791;

    // 0x1407b7eee: cmp rsi, rax
    *(bytes<0>*)<sym> = 0x5b260a09c7a2a059;

    // 0x1407b7ef4: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8886;

    // 0x1407b7efb: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8899;

    // 0x1407b7f64: mov qword ptr [rbp - 0x110], r10
    *(uint64_t*)0x7fff001fed20 = v8485;

    // 0x1407b7f6e: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed60 = v9031;

    // 0x1407b7f87: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t612;
    *(uint8_t*)0x7fff001fedbe = t613;
    *(uint8_t*)0x7fff001fedbd = t614;
    *(uint8_t*)0x7fff001fedbc = t615;
    *(uint8_t*)0x7fff001fedbb = t616;
    *(uint8_t*)0x7fff001fedba = t617;
    *(uint8_t*)0x7fff001fedb9 = t618;
    *(uint64_t*)0x7fff001fedb8 = v9065;

    // 0x1407b7fd1: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t619;
    *(uint8_t*)0x7fff001fedce = t620;
    *(uint8_t*)0x7fff001fedcd = t621;
    *(uint8_t*)0x7fff001fedcc = t622;
    *(uint8_t*)0x7fff001fedcb = t623;
    *(uint8_t*)0x7fff001fedca = t624;
    *(uint8_t*)0x7fff001fedc9 = t625;
    *(uint64_t*)0x7fff001fedc8 = v9159;

    // 0x1407b801d: and eax, r10d
    *(bytes<0>*)<sym> = t626;

    // 0x1407b8022: mov qword ptr [rbp - 0xc8], rax
    *(uint64_t*)0x7fff001fed68 = v9258;

    // 0x1407b8035: cmp rbx, rax
    *(bytes<0>*)<sym> = 0xbcade6892bf01fb8;

    // 0x1407b8044: mov qword ptr [rbp - 0x88], rdi
    *(uint64_t*)0x7fff001feda8 = v8912;

    // 0x1407b80b3: mov dword ptr [rbp - 0x9c], edx
    *(uint32_t*)0x7fff001fed94 = 0x0;

    // 0x1407b80bb: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v9441;

    // 0x1407b80ce: cmp r14, rax
    *(bytes<0>*)<sym> = t627;

    // 0x1407b80d4: mov r14d, ecx
    *(bytes<0>*)<sym> = t628;

    // 0x1407b80d7: mov dword ptr [rbp - 0xa0], ecx
    *(uint32_t*)0x7fff001fed90 = t628;

    // 0x1407b80e7: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = t629;
    *(uint8_t*)0x7fff001fedee = t630;
    *(uint8_t*)0x7fff001feded = t631;
    *(uint8_t*)0x7fff001fedec = t632;
    *(uint8_t*)0x7fff001fedeb = t633;
    *(uint8_t*)0x7fff001fedea = t634;
    *(uint8_t*)0x7fff001fede9 = t635;
    *(uint64_t*)0x7fff001fede8 = v9314;

    // 0x1407b8115: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t636;
    *(uint8_t*)0x7fff001fedf6 = t637;
    *(uint8_t*)0x7fff001fedf5 = t638;
    *(uint8_t*)0x7fff001fedf4 = t639;
    *(uint8_t*)0x7fff001fedf3 = t640;
    *(uint8_t*)0x7fff001fedf2 = t641;
    *(uint8_t*)0x7fff001fedf1 = t642;
    *(uint64_t*)0x7fff001fedf0 = v9401;

    // 0x1407b8125: cmp r10, rax
    *(bytes<0>*)<sym> = t643;

    // 0x1407b812b: mov edx, ecx
    *(bytes<0>*)<sym> = t644;

    // 0x1407b812d: mov dword ptr [rbp - 0x98], ecx
    *(uint32_t*)0x7fff001fed98 = t644;

    // 0x1407b816c: cmp r14, rax
    *(bytes<0>*)<sym> = t645;

    // 0x1407b8177: mov dword ptr [rbp - 0x94], eax
    *(uint8_t*)0x7fff001fed9c = t646;
    *(uint32_t*)0x7fff001fed9c = t647;

    // 0x1407b8180: and r11d, eax
    *(bytes<0>*)<sym> = t648;

    // 0x1407b8186: mov qword ptr [rbp - 0xb0], r11
    *(uint64_t*)0x7fff001fed80 = v9702;

    // 0x1407b8199: cmp rbx, rax
    *(bytes<0>*)<sym> = 0x881d663d38b9eac0;

    // 0x1407b8211: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = t649;
    *(uint8_t*)0x7fff001fed56 = t650;
    *(uint8_t*)0x7fff001fed55 = t651;
    *(uint8_t*)0x7fff001fed54 = t652;
    *(uint8_t*)0x7fff001fed53 = t653;
    *(uint8_t*)0x7fff001fed52 = t654;
    *(uint8_t*)0x7fff001fed51 = t655;
    *(uint64_t*)0x7fff001fed50 = v9747;

    // 0x1407b82a6: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v10042;

    // 0x1407b82cd: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v10098;

    // 0x1407b82de: mov qword ptr [rbp - 0x50], rdi
    *(uint64_t*)0x7fff001fede0 = v10122;

    // 0x1407b82e2: mov qword ptr [rbp - 0x80], r11
    *(uint64_t*)0x7fff001fedb0 = v10091;

    // 0x1407b82f3: mov qword ptr [rbp - 0x108], r10
    *(uint64_t*)0x7fff001fed28 = v10155;

    // 0x1407b8300: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v10175;

    // 0x1407b8317: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v10209;

    // 0x1407b832e: movzx eax, cl
    *(bytes<0>*)<sym> = t656;
    *(bytes<0>*)<sym> = t657;

    // 0x1407b837c: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t658;
    *(uint8_t*)0x7fff001fedce = t659;
    *(uint8_t*)0x7fff001fedcd = t660;
    *(uint8_t*)0x7fff001fedcc = t661;
    *(uint8_t*)0x7fff001fedcb = t662;
    *(uint8_t*)0x7fff001fedca = t663;
    *(uint8_t*)0x7fff001fedc9 = t664;
    *(uint64_t*)0x7fff001fedc8 = v10306;

    // 0x1407b8388: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = t665;
    *(uint8_t*)0x7fff001fedbe = t666;
    *(uint8_t*)0x7fff001fedbd = t667;
    *(uint8_t*)0x7fff001fedbc = t668;
    *(uint8_t*)0x7fff001fedbb = t669;
    *(uint8_t*)0x7fff001fedba = t670;
    *(uint8_t*)0x7fff001fedb9 = t671;
    *(uint64_t*)0x7fff001fedb8 = v10321;

    // 0x1407b838f: mov qword ptr [rbp - 0xc0], r11
    *(uint64_t*)0x7fff001fed70 = v10336;

    // 0x1407b839a: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t672;
    *(uint8_t*)0x7fff001fed3e = t673;
    *(uint8_t*)0x7fff001fed3d = t674;
    *(uint8_t*)0x7fff001fed3c = t675;
    *(uint8_t*)0x7fff001fed3b = t676;
    *(uint8_t*)0x7fff001fed3a = t677;
    *(uint8_t*)0x7fff001fed39 = t678;
    *(uint64_t*)0x7fff001fed38 = v10349;

    // 0x1407b83a5: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t679;
    *(uint8_t*)0x7fff001fed36 = t680;
    *(uint8_t*)0x7fff001fed35 = t681;
    *(uint8_t*)0x7fff001fed34 = t682;
    *(uint8_t*)0x7fff001fed33 = t683;
    *(uint8_t*)0x7fff001fed32 = t684;
    *(uint8_t*)0x7fff001fed31 = t685;
    *(uint64_t*)0x7fff001fed30 = v10362;

    // 0x1407b83b3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = t686;
    *(uint8_t*)0x7fff001fed46 = t687;
    *(uint8_t*)0x7fff001fed45 = t688;
    *(uint8_t*)0x7fff001fed44 = t689;
    *(uint8_t*)0x7fff001fed43 = t690;
    *(uint8_t*)0x7fff001fed42 = t691;
    *(uint8_t*)0x7fff001fed41 = t692;
    *(uint64_t*)0x7fff001fed40 = v10375;

    // 0x1407b83c1: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee10 = v10388;

    // 0x1407b83de: mov qword ptr [rax + rcx], rdi
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x21;
    *(uint8_t*)0x7fff001ff009 = 0x6c;
    *(uint64_t*)0x7fff001ff008 = v10407;

    // 0x1407b8412: mov qword ptr [rbp - 0x70], r10
    *(uint64_t*)0x7fff001fedc0 = v10471;

    // 0x1407b8423: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v10491;

    // 0x1407b8427: mov qword ptr [rbp - 0xa8], r14
    *(uint64_t*)0x7fff001fed88 = v10087;

    // 0x1407b843e: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = t693;
    *(uint8_t*)0x7fff001fedde = t694;
    *(uint8_t*)0x7fff001feddd = t695;
    *(uint8_t*)0x7fff001feddc = t696;
    *(uint8_t*)0x7fff001feddb = t697;
    *(uint8_t*)0x7fff001fedda = t698;
    *(uint8_t*)0x7fff001fedd9 = t699;
    *(uint64_t*)0x7fff001fedd8 = v10530;

    // 0x1407b848b: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10619;

    // 0x1407b84d2: mov qword ptr [rbp - 0x38], r9
    *(uint8_t*)0x7fff001fedff = t700;
    *(uint8_t*)0x7fff001fedfe = t701;
    *(uint8_t*)0x7fff001fedfd = t702;
    *(uint8_t*)0x7fff001fedfc = t703;
    *(uint8_t*)0x7fff001fedfb = t704;
    *(uint8_t*)0x7fff001fedfa = t705;
    *(uint8_t*)0x7fff001fedf9 = t706;
    *(uint64_t*)0x7fff001fedf8 = v10715;

    // 0x1407b862a: mov qword ptr [rbp - 0x48], rdi
    *(uint64_t*)0x7fff001fede8 = v11085;

    // 0x1407b8642: mov qword ptr [rbp - 0x40], r14
    *(uint64_t*)0x7fff001fedf0 = v11118;

    // 0x1407b8690: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v11208;

    // 0x1407b869b: mov qword ptr [r11], rax
    *(uint64_t*)0x7fff001fee40 = v11208;

    // 0x1407b869e: mov qword ptr [r11 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t707;
    *(uint8_t*)0x7fff001fee4e = t708;
    *(uint8_t*)0x7fff001fee4d = t709;
    *(uint8_t*)0x7fff001fee4c = t710;
    *(uint8_t*)0x7fff001fee4b = t711;
    *(uint8_t*)0x7fff001fee4a = t712;
    *(uint8_t*)0x7fff001fee49 = t713;
    *(uint64_t*)0x7fff001fee48 = v11190;

    // 0x1407b8712: mov qword ptr [r11 + 0x30], rax
    *(uint8_t*)0x7fff001fee77 = t714;
    *(uint8_t*)0x7fff001fee76 = t715;
    *(uint8_t*)0x7fff001fee75 = t716;
    *(uint8_t*)0x7fff001fee74 = t717;
    *(uint8_t*)0x7fff001fee73 = t718;
    *(uint8_t*)0x7fff001fee72 = t719;
    *(uint8_t*)0x7fff001fee71 = t720;
    *(uint64_t*)0x7fff001fee70 = v11346;

    // 0x1407b873a: mov qword ptr [r11 + 0xa8], rdx
    *(uint64_t*)0x7fff001feee8 = v11381;

    // 0x1407b8745: mov qword ptr [r11 + 0xe8], rax
    *(uint8_t*)0x7fff001fef2f = t721;
    *(uint8_t*)0x7fff001fef2e = t722;
    *(uint8_t*)0x7fff001fef2d = t723;
    *(uint8_t*)0x7fff001fef2c = t724;
    *(uint8_t*)0x7fff001fef2b = t725;
    *(uint8_t*)0x7fff001fef2a = t726;
    *(uint8_t*)0x7fff001fef29 = t727;
    *(uint64_t*)0x7fff001fef28 = v11396;

    // 0x1407b879e: mov qword ptr [rbp - 0x10], r8
    *(uint64_t*)0x7fff001fee20 = v11493;

    // 0x1407b87c0: mov qword ptr [r11 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v11560;

    // 0x1407b87e4: mov qword ptr [r11 + 0x100], rsi
    *(uint64_t*)0x7fff001fef40 = v11602;

    // 0x1407b87ef: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t728;
    *(uint8_t*)0x7fff001fef66 = t729;
    *(uint8_t*)0x7fff001fef65 = t730;
    *(uint8_t*)0x7fff001fef64 = t731;
    *(uint8_t*)0x7fff001fef63 = t732;
    *(uint8_t*)0x7fff001fef62 = t733;
    *(uint8_t*)0x7fff001fef61 = t734;
    *(uint64_t*)0x7fff001fef60 = v11621;

    // 0x1407b8801: mov qword ptr [r11 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v11640;

    // 0x1407b8829: mov dword ptr [rbp - 4], edx
    *(uint32_t*)0x7fff001fee2c = 0x0;

    // 0x1407b882c: mov eax, dword ptr [rbp - 0x94]
    *(bytes<0>*)<sym> = t647;

    // 0x1407b8838: mov r14d, dword ptr [rbp - 0x98]
    *(bytes<0>*)<sym> = t644;

    // 0x1407b883f: and r14d, dword ptr [rbp - 0xa0]
    *(bytes<0>*)<sym> = t735;

    // 0x1407b88ac: add r10d, esi
    *(bytes<0>*)<sym> = t736;

    // 0x1407b88c5: sub esi, r9d
    *(bytes<0>*)<sym> = t737;

    // 0x1407b8919: mov dword ptr [rdi + 0x198], eax
    *(uint32_t*)0x7fff001fefd8 = 0x4a42a8f3;

    // 0x1407b895b: mov dword ptr [rdi + 0x19c], r8d
    *(uint32_t*)0x7fff001fefdc = 0x9e107a14;

    // 0x1407b896e: mov dword ptr [rdi + 0x1a0], eax
    *(uint8_t*)0x7fff001fefe3 = 0x15;
    *(uint8_t*)0x7fff001fefe2 = 0x45;
    *(uint8_t*)0x7fff001fefe1 = 0xbc;
    *(uint32_t*)0x7fff001fefe0 = 0x1545bcee;

    // 0x1407b8977: mov dword ptr [rdi + 0x1a4], esi
    *(uint8_t*)0x7fff001fefe7 = 0x40;
    *(uint8_t*)0x7fff001fefe6 = 0x3b;
    *(uint8_t*)0x7fff001fefe5 = 0x88;
    *(uint8_t*)0x7fff001fefe4 = 0x38;
    *(uint32_t*)0x7fff001fefe4 = 0x403b8838;

    // 0x1407b8981: mov dword ptr [rdi + 0x1a8], r12d
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint8_t*)0x7fff001fefe8 = 0x1;
    *(uint32_t*)0x7fff001fefe8 = 0x1;

    // 0x1403d40e2: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x40;
    *(uint64_t*)0x7fff001feff8 = 0x1403d40e6;

    // 0x1403c73e0: call 0x14038d063
    *(uint64_t*)0x7fff001fee30 = 0x1403c73e5;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee47 = t738;
    *(uint8_t*)0x7fff001fee46 = t739;
    *(uint8_t*)0x7fff001fee45 = t740;
    *(uint8_t*)0x7fff001fee44 = t741;
    *(uint8_t*)0x7fff001fee43 = t742;
    *(uint8_t*)0x7fff001fee42 = t743;
    *(uint8_t*)0x7fff001fee41 = t744;
    *(uint64_t*)0x7fff001fee40 = v12290;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee48 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee6f = t745;
    *(uint8_t*)0x7fff001fee6e = t746;
    *(uint8_t*)0x7fff001fee6d = t747;
    *(uint8_t*)0x7fff001fee6c = t748;
    *(uint8_t*)0x7fff001fee6b = t749;
    *(uint8_t*)0x7fff001fee6a = t750;
    *(uint8_t*)0x7fff001fee69 = t751;
    *(uint64_t*)0x7fff001fee68 = v12296;

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint64_t*)0x7fff001fee80 = v12300;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee8f = t752;
    *(uint8_t*)0x7fff001fee8e = t753;
    *(uint8_t*)0x7fff001fee8d = t754;
    *(uint8_t*)0x7fff001fee8c = t755;
    *(uint8_t*)0x7fff001fee8b = t756;
    *(uint8_t*)0x7fff001fee8a = t757;
    *(uint8_t*)0x7fff001fee89 = t758;
    *(uint64_t*)0x7fff001fee88 = v12302;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feec7 = t759;
    *(uint8_t*)0x7fff001feec6 = t760;
    *(uint8_t*)0x7fff001feec5 = t761;
    *(uint8_t*)0x7fff001feec4 = t762;
    *(uint8_t*)0x7fff001feec3 = t763;
    *(uint8_t*)0x7fff001feec2 = t764;
    *(uint8_t*)0x7fff001feec1 = t765;
    *(uint64_t*)0x7fff001feec0 = v12310;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee28 = v12322;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feec8 = v12576;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee28 = v12590;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee0 = v12624;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x14038d0d2: call 0x14038d171
    *(uint64_t*)0x7fff001fee28 = 0x14038d0d7;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee20 = v12637;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee1f = t766;
    *(uint8_t*)0x7fff001fee1e = t767;
    *(uint8_t*)0x7fff001fee1d = t768;
    *(uint8_t*)0x7fff001fee1c = t769;
    *(uint8_t*)0x7fff001fee1b = t770;
    *(uint8_t*)0x7fff001fee1a = t771;
    *(uint8_t*)0x7fff001fee19 = t772;
    *(uint64_t*)0x7fff001fee18 = v12340;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001feef8 = v12699;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef27 = t773;
    *(uint8_t*)0x7fff001fef26 = t774;
    *(uint8_t*)0x7fff001fef25 = t775;
    *(uint8_t*)0x7fff001fef24 = t776;
    *(uint8_t*)0x7fff001fef23 = t777;
    *(uint8_t*)0x7fff001fef22 = t778;
    *(uint8_t*)0x7fff001fef21 = t779;
    *(uint64_t*)0x7fff001fef20 = v12320;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef28 = v12715;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef37 = t780;
    *(uint8_t*)0x7fff001fef36 = t781;
    *(uint8_t*)0x7fff001fef35 = t782;
    *(uint8_t*)0x7fff001fef34 = t783;
    *(uint8_t*)0x7fff001fef33 = t784;
    *(uint8_t*)0x7fff001fef32 = t785;
    *(uint8_t*)0x7fff001fef31 = t786;
    *(uint64_t*)0x7fff001fef30 = v12324;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint64_t*)0x7fff001fef38 = v12326;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef40 = v12328;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef48 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef5f = t787;
    *(uint8_t*)0x7fff001fef5e = t788;
    *(uint8_t*)0x7fff001fef5d = t789;
    *(uint8_t*)0x7fff001fef5c = t790;
    *(uint8_t*)0x7fff001fef5b = t791;
    *(uint8_t*)0x7fff001fef5a = t792;
    *(uint8_t*)0x7fff001fef59 = t793;
    *(uint64_t*)0x7fff001fef58 = v12332;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef60 = v12334;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef78 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef8f = t794;
    *(uint8_t*)0x7fff001fef8e = t795;
    *(uint8_t*)0x7fff001fef8d = t796;
    *(uint8_t*)0x7fff001fef8c = t797;
    *(uint8_t*)0x7fff001fef8b = t798;
    *(uint8_t*)0x7fff001fef8a = t799;
    *(uint8_t*)0x7fff001fef89 = t800;
    *(uint64_t*)0x7fff001fef88 = v12712;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef97 = t801;
    *(uint8_t*)0x7fff001fef96 = t802;
    *(uint8_t*)0x7fff001fef95 = t803;
    *(uint8_t*)0x7fff001fef94 = t804;
    *(uint8_t*)0x7fff001fef93 = t805;
    *(uint8_t*)0x7fff001fef92 = t806;
    *(uint8_t*)0x7fff001fef91 = t807;
    *(uint64_t*)0x7fff001fef90 = v12342;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fef98 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint64_t*)0x7fff001fefa8 = v12346;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint128_t*)0x7fff001fefb0 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1403c73ef: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee38 = v12986;

    // 0x1401b7ec5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee38 = v13019;

    // 0x1401b7edf: mov qword ptr [r12 + 0x199], rdx
    *(uint64_t*)0x7fff001fefd1 = v13044;

    // 0x14229635f: push rbp
    *(uint8_t*)0x7fff001fee27 = t787;
    *(uint8_t*)0x7fff001fee26 = t788;
    *(uint8_t*)0x7fff001fee25 = t789;
    *(uint8_t*)0x7fff001fee24 = t790;
    *(uint8_t*)0x7fff001fee23 = t791;
    *(uint8_t*)0x7fff001fee22 = t792;
    *(uint8_t*)0x7fff001fee21 = t793;
    *(uint64_t*)0x7fff001fee20 = v12332;

    // 0x142296372: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001feda0 = v13105;

    // 0x1422963a0: cmp ecx, esi
    *(bytes<0>*)<sym> = 0x20;

    // 0x1422963ba: cmp edx, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1422963df: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fede8 = v13251;

    // 0x1422963ef: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xd7c12d621c960eb2;

    // 0x1422963f5: mov qword ptr [rbp - 0x90], rcx
    *(uint64_t*)0x7fff001fed90 = v13286;

    // 0x142296409: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdcf4a636b3b7894c;

    // 0x14229641a: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdcf4a636b3b7894b;

    // 0x142296433: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fedf0 = v13349;

    // 0x142296451: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fedf8 = v13375;

    // 0x14229645f: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xa4838c1e2111cf53;

    // 0x142296475: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xa4838c1e2111cf54;

    // 0x14229647c: mov qword ptr [rbp - 0xc0], rdi
    *(uint64_t*)0x7fff001fed60 = v13425;

    // 0x1422964eb: cmp r8, rcx
    *(bytes<0>*)<sym> = t808;

    // 0x1422964f1: mov byte ptr [rbp - 0xa], bl
    *(uint8_t*)0x7fff001fee16 = t809;
    *(uint8_t*)0x7fff001fee16 = t809;

    // 0x1422964fe: mov qword ptr [rbp - 0x18], rdx
    *(uint8_t*)0x7fff001fee0f = t810;
    *(uint8_t*)0x7fff001fee0e = t811;
    *(uint8_t*)0x7fff001fee0d = t812;
    *(uint8_t*)0x7fff001fee0c = t813;
    *(uint8_t*)0x7fff001fee0b = t814;
    *(uint8_t*)0x7fff001fee0a = t815;
    *(uint8_t*)0x7fff001fee09 = t816;
    *(uint64_t*)0x7fff001fee08 = v13440;

    // 0x142296527: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee07 = t817;
    *(uint8_t*)0x7fff001fee06 = t818;
    *(uint8_t*)0x7fff001fee05 = t819;
    *(uint8_t*)0x7fff001fee04 = t820;
    *(uint8_t*)0x7fff001fee03 = t821;
    *(uint8_t*)0x7fff001fee02 = t822;
    *(uint8_t*)0x7fff001fee01 = t823;
    *(uint64_t*)0x7fff001fee00 = v13538;

    // 0x142296538: cmp r11, rcx
    *(bytes<0>*)<sym> = t824;

    // 0x142296542: mov qword ptr [rbp - 0xf8], r8
    *(uint64_t*)0x7fff001fed28 = v13662;

    // 0x142296575: mov ecx, ebx
    *(bytes<0>*)<sym> = t825;

    // 0x14229657a: mov byte ptr [rbp - 4], cl
    *(uint8_t*)0x7fff001fee1c = t826;
    *(uint8_t*)0x7fff001fee1c = t826;

    // 0x14229658d: cmp r11, r8
    *(bytes<0>*)<sym> = t827;

    // 0x14229659f: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee10 = t828;

    // 0x1422965aa: mov qword ptr [rbp - 0xf0], rcx
    *(uint64_t*)0x7fff001fed30 = v13792;

    // 0x14229666c: mov qword ptr [rbp - 0x88], rdx
    *(uint64_t*)0x7fff001fed98 = v13844;

    // 0x142296673: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedc7 = t829;
    *(uint8_t*)0x7fff001fedc6 = t830;
    *(uint8_t*)0x7fff001fedc5 = t831;
    *(uint8_t*)0x7fff001fedc4 = t832;
    *(uint8_t*)0x7fff001fedc3 = t833;
    *(uint8_t*)0x7fff001fedc2 = t834;
    *(uint8_t*)0x7fff001fedc1 = t835;
    *(uint64_t*)0x7fff001fedc0 = v14001;

    // 0x14229667a: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedb0 = v14027;

    // 0x14229669a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8fd480f7cc8728dc;

    // 0x1422966a1: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed78 = v14079;

    // 0x1422966e1: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0xfb1e868e12085064;

    // 0x142296728: cmp r14, rax
    *(bytes<0>*)<sym> = 0xde86a605918826e;

    // 0x1422967a5: mov qword ptr [rbp - 0xb0], rdi
    *(uint64_t*)0x7fff001fed70 = v13768;

    // 0x1422967ae: mov dword ptr [rbp - 0x40], r13d
    *(uint32_t*)0x7fff001fede0 = 0x0;

    // 0x1422967b5: mov qword ptr [rbp - 0x78], rcx
    *(uint64_t*)0x7fff001feda8 = v14406;

    // 0x1422967ca: cmp r14, rcx
    *(bytes<0>*)<sym> = t836;

    // 0x1422967d1: mov byte ptr [rbp - 3], r10b
    *(uint8_t*)0x7fff001fee1d = t837;
    *(uint8_t*)0x7fff001fee1d = t837;

    // 0x14229680e: cmp r15, rcx
    *(bytes<0>*)<sym> = t838;

    // 0x142296814: mov byte ptr [rbp - 2], dl
    *(uint8_t*)0x7fff001fee1e = t839;
    *(uint8_t*)0x7fff001fee1e = t839;

    // 0x142296850: cmp r15, rcx
    *(bytes<0>*)<sym> = t840;

    // 0x142296857: mov byte ptr [rbp - 1], r14b
    *(uint8_t*)0x7fff001fee1f = t841;
    *(uint8_t*)0x7fff001fee1f = t841;

    // 0x142296887: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001feddf = t842;
    *(uint8_t*)0x7fff001fedde = t843;
    *(uint8_t*)0x7fff001feddd = t844;
    *(uint8_t*)0x7fff001feddc = t845;
    *(uint8_t*)0x7fff001feddb = t846;
    *(uint8_t*)0x7fff001fedda = t847;
    *(uint8_t*)0x7fff001fedd9 = t848;
    *(uint64_t*)0x7fff001fedd8 = v14648;

    // 0x1422968a7: movzx eax, dl
    *(bytes<0>*)<sym> = t849;
    *(bytes<0>*)<sym> = t850;

    // 0x1422968b0: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fedd0 = v14712;

    // 0x14229692e: mov qword ptr [rbp - 0xe8], rax
    *(uint64_t*)0x7fff001fed38 = v14867;

    // 0x142296946: cmp r9, rcx
    *(bytes<0>*)<sym> = 0xa8010934a36739d;

    // 0x142296989: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x6588fe2a4725e528;

    // 0x14229699d: mov qword ptr [rbp - 0xa0], r12
    *(uint64_t*)0x7fff001fed80 = v13846;

    // 0x1422969cd: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed58 = v15030;

    // 0x1422969db: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v15043;

    // 0x1422969e9: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed88 = v15056;

    // 0x1422969f8: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v15069;

    // 0x142296a0b: mov qword ptr [r10 + rcx], r12
    *(uint64_t*)0x7fff001fed20 = v15086;

    // 0x142296a35: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x7d6b3f18bbdb65ed;

    // 0x142296a78: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fedf0 = v15222;

    // 0x142296aca: mov qword ptr [rbp - 0x20], rax
    *(uint64_t*)0x7fff001fee00 = v15329;

    // 0x142296ae9: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fedff = t851;
    *(uint8_t*)0x7fff001fedfe = t852;
    *(uint8_t*)0x7fff001fedfd = t853;
    *(uint8_t*)0x7fff001fedfc = t854;
    *(uint8_t*)0x7fff001fedfb = t855;
    *(uint8_t*)0x7fff001fedfa = t856;
    *(uint8_t*)0x7fff001fedf9 = t857;
    *(uint64_t*)0x7fff001fedf8 = v15371;

    // 0x142296b21: mov qword ptr [rbp - 0xd0], rax
    *(uint64_t*)0x7fff001fed50 = v15437;

    // 0x142296b5f: mov qword ptr [rbp - 0x38], rax
    *(uint64_t*)0x7fff001fede8 = v15514;

    // 0x142296b6a: mov qword ptr [r8], rax
    *(uint64_t*)0x7fff001fee38 = v15514;

    // 0x142296b71: mov qword ptr [r8 + 8], rax
    *(uint8_t*)0x7fff001fee47 = t858;
    *(uint8_t*)0x7fff001fee46 = t859;
    *(uint8_t*)0x7fff001fee45 = t860;
    *(uint8_t*)0x7fff001fee44 = t861;
    *(uint8_t*)0x7fff001fee43 = t862;
    *(uint8_t*)0x7fff001fee42 = t863;
    *(uint8_t*)0x7fff001fee41 = t864;
    *(uint64_t*)0x7fff001fee40 = v15546;

    // 0x142296bac: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee08 = v15591;

    // 0x142296bec: mov dword ptr [rbp - 0x60], r11d
    *(uint32_t*)0x7fff001fedc0 = 0x0;

    // 0x142296c20: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fede0 = v15770;

    // 0x142296c3f: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed48 = v15819;

    // 0x142296c5e: mov esi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t828;

    // 0x142296c64: mov dword ptr [rbp - 0x10], esi
    *(uint32_t*)0x7fff001fee10 = t865;

    // 0x142296cdf: mov qword ptr [rbp - 0xa8], rdx
    *(uint64_t*)0x7fff001fed78 = v16041;

    // 0x142296cf9: mov qword ptr [rbp - 0x58], rsi
    *(uint64_t*)0x7fff001fedc8 = v16081;

    // 0x142296cfd: mov byte ptr [rbp - 5], r10b
    *(uint8_t*)0x7fff001fee1b = t866;
    *(uint8_t*)0x7fff001fee1b = t866;

    // 0x142296d13: mov qword ptr [rbp - 0x68], r10
    *(uint64_t*)0x7fff001fedb8 = v16125;

    // 0x142296d98: mov qword ptr [r8 + 0xa8], rax
    *(uint64_t*)0x7fff001feee0 = v16270;

    // 0x142296e3c: mov qword ptr [rbp - 0x98], r8
    *(uint64_t*)0x7fff001fed88 = v16399;

    // 0x142296e67: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fedd3 = 0xff;
    *(uint8_t*)0x7fff001fedd2 = 0xff;
    *(uint8_t*)0x7fff001fedd1 = 0xff;
    *(uint64_t*)0x7fff001fedd0 = v16440;

    // 0x142296e7a: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v16475;

    // 0x142296e8c: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001feda0 = v16492;

    // 0x142296ed9: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001feda8 = v16561;

    // 0x142296f0f: mov qword ptr [r13 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef28 = v16634;

    // 0x142296f5c: mov qword ptr [r13 + 0x128], rcx
    *(uint64_t*)0x7fff001fef60 = v16748;

    // 0x142296fa9: mov qword ptr [r13 + 0x170], rcx
    *(uint64_t*)0x7fff001fefa8 = v16841;

    // 0x14229700f: mov edx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t865;

    // 0x142297053: mov byte ptr [r13 + 0x198], cl
    *(uint8_t*)0x7fff001fefd0 = 0xd8;

    // 0x142297061: mov byte ptr [r13 + 0x19f], al
    *(uint8_t*)0x7fff001fefd7 = 0xff;

    // 0x142297068: mov dword ptr [r13 + 0x199], edx
    *(uint8_t*)0x7fff001fefd4 = 0xff;
    *(uint8_t*)0x7fff001fefd3 = 0xff;
    *(uint8_t*)0x7fff001fefd2 = 0xff;
    *(uint32_t*)0x7fff001fefd1 = 0xffffffff;

    // 0x142297073: mov word ptr [r13 + 0x19d], dx
    *(uint8_t*)0x7fff001fefd6 = 0xff;
    *(uint8_t*)0x7fff001fefd5 = 0xff;
    *(uint16_t*)0x7fff001fefd5 = 0xffff;

    // 0x1422970f6: mov byte ptr [r13 + 0x1a7], al
    *(uint8_t*)0x7fff001fefdf = 0x0;

    // 0x1422970fd: mov dword ptr [r13 + 0x1a1], ecx
    *(uint8_t*)0x7fff001fefdc = 0x1;
    *(uint8_t*)0x7fff001fefdb = 0x40;
    *(uint8_t*)0x7fff001fefda = 0x3d;
    *(uint8_t*)0x7fff001fefd9 = 0xdd;
    *(uint32_t*)0x7fff001fefd9 = 0x1403ddd;

    // 0x142297108: mov word ptr [r13 + 0x1a5], cx
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint16_t*)0x7fff001fefdd = 0x0;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v17479;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t867;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee1f = v15549;
    *(uint8_t*)0x7fff001fee1e = v15550;
    *(uint8_t*)0x7fff001fee1d = v15551;
    *(uint8_t*)0x7fff001fee1c = v15552;
    *(uint8_t*)0x7fff001fee1b = v15553;
    *(uint8_t*)0x7fff001fee1a = v15554;
    *(uint8_t*)0x7fff001fee19 = v15555;
    *(uint8_t*)0x7fff001fee17 = v15536;
    *(uint8_t*)0x7fff001fee16 = v15537;
    *(uint8_t*)0x7fff001fee15 = v15538;
    *(uint8_t*)0x7fff001fee14 = v15539;
    *(uint8_t*)0x7fff001fee13 = v15540;
    *(uint8_t*)0x7fff001fee12 = v15541;
    *(uint8_t*)0x7fff001fee11 = v15542;
    *(uint128_t*)0x7fff001fee10 = v17512;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint128_t*)0x7fff001fee20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe80;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x0;
    *(uint8_t*)0x7fff001fee3b = 0x0;
    *(uint8_t*)0x7fff001fee3a = 0x0;
    *(uint8_t*)0x7fff001fee39 = 0x0;
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint128_t*)0x7fff001fee30 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffe90;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t868;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee4f = v12452;
    *(uint8_t*)0x7fff001fee4e = v12453;
    *(uint8_t*)0x7fff001fee4d = v12454;
    *(uint8_t*)0x7fff001fee4c = v12455;
    *(uint8_t*)0x7fff001fee4b = v12456;
    *(uint8_t*)0x7fff001fee4a = v12457;
    *(uint8_t*)0x7fff001fee49 = v12458;
    *(uint8_t*)0x7fff001fee47 = v12433;
    *(uint8_t*)0x7fff001fee46 = v12434;
    *(uint8_t*)0x7fff001fee45 = v12435;
    *(uint8_t*)0x7fff001fee44 = v12436;
    *(uint8_t*)0x7fff001fee43 = v12437;
    *(uint8_t*)0x7fff001fee42 = v12438;
    *(uint8_t*)0x7fff001fee41 = v12439;
    *(uint128_t*)0x7fff001fee40 = v17627;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffea0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x60;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x4;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x6000000004000000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffeb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t869;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee6f = v12493;
    *(uint8_t*)0x7fff001fee6e = v12494;
    *(uint8_t*)0x7fff001fee6d = v12495;
    *(uint8_t*)0x7fff001fee6c = v12496;
    *(uint8_t*)0x7fff001fee6b = v12497;
    *(uint8_t*)0x7fff001fee6a = v12498;
    *(uint8_t*)0x7fff001fee69 = v12499;
    *(uint8_t*)0x7fff001fee67 = v12474;
    *(uint8_t*)0x7fff001fee66 = v12475;
    *(uint8_t*)0x7fff001fee65 = v12476;
    *(uint8_t*)0x7fff001fee64 = v12477;
    *(uint8_t*)0x7fff001fee63 = v12478;
    *(uint8_t*)0x7fff001fee62 = v12479;
    *(uint8_t*)0x7fff001fee61 = v12480;
    *(uint128_t*)0x7fff001fee60 = v17704;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffec0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint128_t*)0x7fff001fee70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffed0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffee0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t870;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fee9f = v12542;
    *(uint8_t*)0x7fff001fee9e = v12543;
    *(uint8_t*)0x7fff001fee9d = v12544;
    *(uint8_t*)0x7fff001fee9c = v12545;
    *(uint8_t*)0x7fff001fee9b = v12546;
    *(uint8_t*)0x7fff001fee9a = v12547;
    *(uint8_t*)0x7fff001fee99 = v12548;
    *(uint8_t*)0x7fff001fee97 = v12523;
    *(uint8_t*)0x7fff001fee96 = v12524;
    *(uint8_t*)0x7fff001fee95 = v12525;
    *(uint8_t*)0x7fff001fee94 = v12526;
    *(uint8_t*)0x7fff001fee93 = v12527;
    *(uint8_t*)0x7fff001fee92 = v12528;
    *(uint8_t*)0x7fff001fee91 = v12529;
    *(uint128_t*)0x7fff001fee90 = v17819;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffef0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint128_t*)0x7fff001feea0 = 0x6;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff00;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x7f;
    *(uint8_t*)0x7fff001feebc = 0xff;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x1f;
    *(uint8_t*)0x7fff001feeb9 = 0xef;
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint128_t*)0x7fff001feeb0 = 0x7fff001feff80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff10;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint128_t*)0x7fff001feec0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff20;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x1;
    *(uint8_t*)0x7fff001feed3 = 0x40;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x3d;
    *(uint128_t*)0x7fff001feed0 = 0x140003dc3;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff30;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint128_t*)0x7fff001feee0 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff40;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t871;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001feeff = v12759;
    *(uint8_t*)0x7fff001feefe = v12760;
    *(uint8_t*)0x7fff001feefd = v12761;
    *(uint8_t*)0x7fff001feefc = v12762;
    *(uint8_t*)0x7fff001feefb = v12763;
    *(uint8_t*)0x7fff001feefa = v12764;
    *(uint8_t*)0x7fff001feef9 = v12765;
    *(uint8_t*)0x7fff001feef7 = v12740;
    *(uint8_t*)0x7fff001feef6 = v12741;
    *(uint8_t*)0x7fff001feef5 = v12742;
    *(uint8_t*)0x7fff001feef4 = v12743;
    *(uint8_t*)0x7fff001feef3 = v12744;
    *(uint8_t*)0x7fff001feef2 = v12745;
    *(uint8_t*)0x7fff001feef1 = v12746;
    *(uint128_t*)0x7fff001feef0 = v18048;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff50;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t872;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef0f = v12781;
    *(uint8_t*)0x7fff001fef0e = v12782;
    *(uint8_t*)0x7fff001fef0d = v12783;
    *(uint8_t*)0x7fff001fef0c = v12784;
    *(uint8_t*)0x7fff001fef0b = v12785;
    *(uint8_t*)0x7fff001fef0a = v12786;
    *(uint8_t*)0x7fff001fef09 = v12787;
    *(uint8_t*)0x7fff001fef07 = v16645;
    *(uint8_t*)0x7fff001fef06 = v16646;
    *(uint8_t*)0x7fff001fef05 = v16647;
    *(uint8_t*)0x7fff001fef04 = v16648;
    *(uint8_t*)0x7fff001fef03 = v16649;
    *(uint8_t*)0x7fff001fef02 = v16650;
    *(uint8_t*)0x7fff001fef01 = v16651;
    *(uint128_t*)0x7fff001fef00 = v18087;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff60;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff70;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff80;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t873;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef3f = v16757;
    *(uint8_t*)0x7fff001fef3e = v16758;
    *(uint8_t*)0x7fff001fef3d = v16759;
    *(uint8_t*)0x7fff001fef3c = v16760;
    *(uint8_t*)0x7fff001fef3b = v16761;
    *(uint8_t*)0x7fff001fef3a = v16762;
    *(uint8_t*)0x7fff001fef39 = v16763;
    *(uint8_t*)0x7fff001fef37 = v12833;
    *(uint8_t*)0x7fff001fef36 = v12834;
    *(uint8_t*)0x7fff001fef35 = v12835;
    *(uint8_t*)0x7fff001fef34 = v12836;
    *(uint8_t*)0x7fff001fef33 = v12837;
    *(uint8_t*)0x7fff001fef32 = v12838;
    *(uint8_t*)0x7fff001fef31 = v12839;
    *(uint128_t*)0x7fff001fef30 = v18202;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffff90;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffa0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffb0;

    // 0x14038d559: movups xmm0, xmmword ptr [r12 + rdi]
    *(bytes<0>*)<sym> = t874;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef6f = v12904;
    *(uint8_t*)0x7fff001fef6e = v12905;
    *(uint8_t*)0x7fff001fef6d = v12906;
    *(uint8_t*)0x7fff001fef6c = v12907;
    *(uint8_t*)0x7fff001fef6b = v12908;
    *(uint8_t*)0x7fff001fef6a = v12909;
    *(uint8_t*)0x7fff001fef69 = v12910;
    *(uint8_t*)0x7fff001fef67 = v12893;
    *(uint8_t*)0x7fff001fef66 = v12894;
    *(uint8_t*)0x7fff001fef65 = v12895;
    *(uint8_t*)0x7fff001fef64 = v12896;
    *(uint8_t*)0x7fff001fef63 = v12897;
    *(uint8_t*)0x7fff001fef62 = v12898;
    *(uint8_t*)0x7fff001fef61 = v12899;
    *(uint128_t*)0x7fff001fef60 = v18317;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffc0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffd0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xffffffffffffffe0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0xfffffffffffffff0;

    // 0x14038d55e: movups xmmword ptr [rdx + rdi], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0xffffffffffffffd80000000000000000;

    // 0x14038d566: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x140f48d3d: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001fee17 = 0xbf;
    *(uint8_t*)0x7fff001fee16 = 0xa0;
    *(uint8_t*)0x7fff001fee15 = 0xdc;
    *(uint8_t*)0x7fff001fee14 = 0x80;
    *(uint8_t*)0x7fff001fee13 = 0xa;
    *(uint8_t*)0x7fff001fee12 = 0xf3;
    *(uint8_t*)0x7fff001fee11 = 0xe6;
    *(uint64_t*)0x7fff001fee10 = v18531;

    // 0x140f48d4e: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001fefaf = 0x19;
    *(uint8_t*)0x7fff001fefae = 0x6c;
    *(uint8_t*)0x7fff001fefad = 0xeb;
    *(uint8_t*)0x7fff001fefac = 0x57;
    *(uint8_t*)0x7fff001fefab = 0x1b;
    *(uint8_t*)0x7fff001fefaa = 0x56;
    *(uint8_t*)0x7fff001fefa9 = 0x3b;
    *(uint64_t*)0x7fff001fefa8 = v18552;

    // 0x1410a6414: push rbp
    *(uint8_t*)0x7fff001fee07 = t875;
    *(uint8_t*)0x7fff001fee06 = t876;
    *(uint8_t*)0x7fff001fee05 = t877;
    *(uint8_t*)0x7fff001fee04 = t878;
    *(uint8_t*)0x7fff001fee03 = t879;
    *(uint8_t*)0x7fff001fee02 = t880;
    *(uint8_t*)0x7fff001fee01 = t881;
    *(uint64_t*)0x7fff001fee00 = v17475;

    // 0x1410a6423: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fed7f = 0xbf;
    *(uint8_t*)0x7fff001fed7e = 0xa0;
    *(uint8_t*)0x7fff001fed7d = 0xdc;
    *(uint8_t*)0x7fff001fed7c = 0x80;
    *(uint8_t*)0x7fff001fed7b = 0xa;
    *(uint8_t*)0x7fff001fed7a = 0xf3;
    *(uint8_t*)0x7fff001fed79 = 0xe6;
    *(uint64_t*)0x7fff001fed78 = v18613;

    // 0x1410a642f: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fed9f = t882;
    *(uint8_t*)0x7fff001fed9e = t883;
    *(uint8_t*)0x7fff001fed9d = t884;
    *(uint8_t*)0x7fff001fed9c = t885;
    *(uint8_t*)0x7fff001fed9b = t886;
    *(uint8_t*)0x7fff001fed9a = t887;
    *(uint8_t*)0x7fff001fed99 = t888;
    *(uint64_t*)0x7fff001fed98 = v18626;

    // 0x1410a6438: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed37 = t889;
    *(uint8_t*)0x7fff001fed36 = t890;
    *(uint8_t*)0x7fff001fed35 = t891;
    *(uint8_t*)0x7fff001fed34 = t892;
    *(uint8_t*)0x7fff001fed33 = t893;
    *(uint8_t*)0x7fff001fed32 = t894;
    *(uint8_t*)0x7fff001fed31 = t895;
    *(uint64_t*)0x7fff001fed30 = v18639;

    // 0x1410a645e: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeca984eaab808c39;

    // 0x1410a6471: cmp r14, rax
    *(bytes<0>*)<sym> = 0xeca984eaab808c3a;

    // 0x1410a647a: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v18694;

    // 0x1410a6486: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x7f;
    *(uint8_t*)0x7fff001fed5c = 0xff;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x1f;
    *(uint8_t*)0x7fff001fed59 = 0xef;
    *(uint64_t*)0x7fff001fed58 = v18709;

    // 0x1410a64e8: mov qword ptr [rbp - 0xc8], rcx
    *(uint8_t*)0x7fff001fed3f = t896;
    *(uint8_t*)0x7fff001fed3e = t897;
    *(uint8_t*)0x7fff001fed3d = t898;
    *(uint8_t*)0x7fff001fed3c = t899;
    *(uint8_t*)0x7fff001fed3b = t900;
    *(uint8_t*)0x7fff001fed3a = t901;
    *(uint8_t*)0x7fff001fed39 = t902;
    *(uint64_t*)0x7fff001fed38 = v18795;

    // 0x1410a64f7: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v18808;

    // 0x1410a6506: mov qword ptr [rbp - 0x100], rcx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v18821;

    // 0x1410a6515: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v18834;

    // 0x1410a651c: mov qword ptr [rdx + rax], rsi
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0xe;
    *(uint8_t*)0x7fff001feff2 = 0xac;
    *(uint8_t*)0x7fff001feff1 = 0x4a;
    *(uint64_t*)0x7fff001feff0 = v18781;

    // 0x1410a6533: mov qword ptr [rbp - 0x18], r9
    *(uint64_t*)0x7fff001fede8 = v18867;

    // 0x1410a655b: mov qword ptr [rdx + rcx], rax
    *(uint8_t*)0x140377d1f = 0x0;
    *(uint8_t*)0x140377d1e = 0x0;
    *(uint8_t*)0x140377d1d = 0x7f;
    *(uint8_t*)0x140377d1c = 0xff;
    *(uint8_t*)0x140377d1b = 0x0;
    *(uint8_t*)0x140377d1a = 0x1f;
    *(uint8_t*)0x140377d19 = 0xef;
    *(uint64_t*)0x140377d18 = v18762;

    // 0x1410a660f: mov qword ptr [rbp - 0x138], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x1;
    *(uint8_t*)0x7fff001feccb = 0x40;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x3d;
    *(uint64_t*)0x7fff001fecc8 = v18789;

    // 0x1410a6636: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v19151;

    // 0x1410a6641: mov byte ptr [rbp - 4], dil
    *(uint8_t*)0x7fff001fedfc = 0x1;

    // 0x1410a6655: mov qword ptr [rbp - 0x10], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v19051;

    // 0x1410a667b: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fedd8 = v19147;

    // 0x1410a668e: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x0;
    *(uint8_t*)0x7fff001fed13 = 0x0;
    *(uint8_t*)0x7fff001fed12 = 0x0;
    *(uint8_t*)0x7fff001fed11 = 0x0;
    *(uint64_t*)0x7fff001fed10 = v19266;

    // 0x1410a669b: mov qword ptr [rbp - 0x218], rcx
    *(uint8_t*)0x7fff001febef = 0x0;
    *(uint8_t*)0x7fff001febee = 0x0;
    *(uint8_t*)0x7fff001febed = 0x0;
    *(uint8_t*)0x7fff001febec = 0x0;
    *(uint8_t*)0x7fff001febeb = 0x0;
    *(uint8_t*)0x7fff001febea = 0x0;
    *(uint8_t*)0x7fff001febe9 = 0x0;
    *(uint64_t*)0x7fff001febe8 = v19284;

    // 0x1410a66e6: mov qword ptr [rbp - 0x200], r8
    *(uint8_t*)0x7fff001fec07 = 0x0;
    *(uint8_t*)0x7fff001fec06 = 0x0;
    *(uint8_t*)0x7fff001fec05 = 0x0;
    *(uint8_t*)0x7fff001fec04 = 0x0;
    *(uint8_t*)0x7fff001fec03 = 0x0;
    *(uint8_t*)0x7fff001fec02 = 0x0;
    *(uint8_t*)0x7fff001fec01 = 0x0;
    *(uint64_t*)0x7fff001fec00 = v19375;

    // 0x1410a66f0: mov dword ptr [rbp - 0xc0], edx
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint32_t*)0x7fff001fed40 = 0x1;

    // 0x1410a66f9: mov dword ptr [rbp - 0x38], ecx
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint32_t*)0x7fff001fedc8 = 0x1;

    // 0x1410a670b: mov qword ptr [rbp - 0x60], rdi
    *(uint64_t*)0x7fff001feda0 = v19413;

    // 0x1410a6744: cmp rdx, r14
    *(bytes<0>*)<sym> = 0xbc54db94a9a9dd08;

    // 0x1410a674b: mov qword ptr [rbp - 0x20], r8
    *(uint64_t*)0x7fff001fede0 = v19497;

    // 0x1410a67a6: mov qword ptr [rbp - 0x220], r12
    *(uint8_t*)0x7fff001febe7 = 0x0;
    *(uint8_t*)0x7fff001febe6 = 0x0;
    *(uint8_t*)0x7fff001febe5 = 0x7f;
    *(uint8_t*)0x7fff001febe4 = 0xff;
    *(uint8_t*)0x7fff001febe3 = 0x0;
    *(uint8_t*)0x7fff001febe2 = 0x1f;
    *(uint8_t*)0x7fff001febe1 = 0xee;
    *(uint64_t*)0x7fff001febe0 = v18508;

    // 0x1410a67e0: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001fedaf = 0x19;
    *(uint8_t*)0x7fff001fedae = 0x6c;
    *(uint8_t*)0x7fff001fedad = 0xeb;
    *(uint8_t*)0x7fff001fedac = 0x57;
    *(uint8_t*)0x7fff001fedab = 0x1b;
    *(uint8_t*)0x7fff001fedaa = 0x56;
    *(uint8_t*)0x7fff001feda9 = 0x3b;
    *(uint64_t*)0x7fff001feda8 = v19441;

    // 0x1410a6801: cmp rax, rcx
    *(bytes<0>*)<sym> = 0x956ea8b439a5a8d1;

    // 0x1410a6808: mov byte ptr [rbp - 3], sil
    *(uint8_t*)0x7fff001fedfd = 0x0;

    // 0x1410a6847: cmp r12, rax
    *(bytes<0>*)<sym> = 0x75a04ac4fd9680e1;

    // 0x1410a6850: mov qword ptr [rbp - 0x208], rcx
    *(uint8_t*)0x7fff001febff = 0x0;
    *(uint8_t*)0x7fff001febfe = 0x0;
    *(uint8_t*)0x7fff001febfd = 0x0;
    *(uint8_t*)0x7fff001febfc = 0x0;
    *(uint8_t*)0x7fff001febfb = 0x0;
    *(uint8_t*)0x7fff001febfa = 0x0;
    *(uint8_t*)0x7fff001febf9 = 0x0;
    *(uint64_t*)0x7fff001febf8 = v19815;

    // 0x1410a6895: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xeef77b7c189c39d8;

    // 0x1410a68a0: mov dword ptr [rbp - 8], ecx
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint32_t*)0x7fff001fedf8 = 0x0;

    // 0x1410a68a6: mov dword ptr [rbp - 0x11c], eax
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint32_t*)0x7fff001fece4 = 0x0;

    // 0x1410a68ae: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v19927;

    // 0x1410a694a: mov qword ptr [rbp - 0x1d8], rdx
    *(uint8_t*)0x7fff001fec2f = 0x50;
    *(uint8_t*)0x7fff001fec2e = 0x78;
    *(uint8_t*)0x7fff001fec2d = 0x1c;
    *(uint8_t*)0x7fff001fec2c = 0x95;
    *(uint8_t*)0x7fff001fec2b = 0xdd;
    *(uint8_t*)0x7fff001fec2a = 0x4e;
    *(uint8_t*)0x7fff001fec29 = 0xe5;
    *(uint64_t*)0x7fff001fec28 = v20107;

    // 0x1410a6957: mov dword ptr [rbp - 0x128], ecx
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint8_t*)0x7fff001fecd8 = 0x0;
    *(uint32_t*)0x7fff001fecd8 = 0x0;

    // 0x1410a699b: mov qword ptr [rbp - 0x1d0], rcx
    *(uint8_t*)0x7fff001fec37 = 0xfb;
    *(uint8_t*)0x7fff001fec36 = 0xe6;
    *(uint8_t*)0x7fff001fec35 = 0xc5;
    *(uint8_t*)0x7fff001fec34 = 0x2e;
    *(uint8_t*)0x7fff001fec33 = 0xa4;
    *(uint8_t*)0x7fff001fec32 = 0xc;
    *(uint8_t*)0x7fff001fec31 = 0xa6;
    *(uint64_t*)0x7fff001fec30 = v20203;

    // 0x1410a69a6: mov qword ptr [rbp - 0x210], rsi
    *(uint8_t*)0x7fff001febf7 = 0x0;
    *(uint8_t*)0x7fff001febf6 = 0x0;
    *(uint8_t*)0x7fff001febf5 = 0x0;
    *(uint8_t*)0x7fff001febf4 = 0x0;
    *(uint8_t*)0x7fff001febf3 = 0x0;
    *(uint8_t*)0x7fff001febf2 = 0x0;
    *(uint8_t*)0x7fff001febf1 = 0x0;
    *(uint64_t*)0x7fff001febf0 = v20221;

    // 0x1410a69ee: mov qword ptr [rbp - 0x1c8], rcx
    *(uint8_t*)0x7fff001fec3f = 0xb2;
    *(uint8_t*)0x7fff001fec3e = 0x4f;
    *(uint8_t*)0x7fff001fec3d = 0x6e;
    *(uint8_t*)0x7fff001fec3c = 0xf8;
    *(uint8_t*)0x7fff001fec3b = 0x92;
    *(uint8_t*)0x7fff001fec3a = 0x6a;
    *(uint8_t*)0x7fff001fec39 = 0x2b;
    *(uint64_t*)0x7fff001fec38 = v20303;

    // 0x1410a69fd: mov dword ptr [rbp - 0x94], ecx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint32_t*)0x7fff001fed6c = 0x0;

    // 0x1410a6a06: mov dword ptr [rbp - 0x34], eax
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint32_t*)0x7fff001fedcc = 0x0;

    // 0x1410a6a58: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v19989;

    // 0x1410a6a7c: mov qword ptr [rbp - 0x40], r9
    *(uint8_t*)0x7fff001fedc7 = 0x79;
    *(uint8_t*)0x7fff001fedc6 = 0xcd;
    *(uint8_t*)0x7fff001fedc5 = 0x41;
    *(uint8_t*)0x7fff001fedc4 = 0xc0;
    *(uint8_t*)0x7fff001fedc3 = 0x60;
    *(uint8_t*)0x7fff001fedc2 = 0x25;
    *(uint8_t*)0x7fff001fedc1 = 0x98;
    *(uint64_t*)0x7fff001fedc0 = v20493;

    // 0x1410a6ab9: mov qword ptr [rbp - 0x1c0], rsi
    *(uint8_t*)0x7fff001fec47 = 0xa9;
    *(uint8_t*)0x7fff001fec46 = 0x25;
    *(uint8_t*)0x7fff001fec45 = 0x5e;
    *(uint8_t*)0x7fff001fec44 = 0x3e;
    *(uint8_t*)0x7fff001fec43 = 0x3;
    *(uint8_t*)0x7fff001fec42 = 0x4e;
    *(uint8_t*)0x7fff001fec41 = 0xca;
    *(uint64_t*)0x7fff001fec40 = v20565;

    // 0x1410a6b15: mov qword ptr [rbp - 0x1b8], rcx
    *(uint8_t*)0x7fff001fec4f = t903;
    *(uint8_t*)0x7fff001fec4e = t904;
    *(uint8_t*)0x7fff001fec4d = t905;
    *(uint8_t*)0x7fff001fec4c = t906;
    *(uint8_t*)0x7fff001fec4b = t907;
    *(uint8_t*)0x7fff001fec4a = t908;
    *(uint8_t*)0x7fff001fec49 = t909;
    *(uint64_t*)0x7fff001fec48 = v20670;

    // 0x1410a6b20: mov byte ptr [rbp - 2], r8b
    *(uint8_t*)0x7fff001fedfe = t910;
    *(uint8_t*)0x7fff001fedfe = t910;

    // 0x1410a6b65: mov qword ptr [rbp - 0x1b0], rdx
    *(uint8_t*)0x7fff001fec57 = t911;
    *(uint8_t*)0x7fff001fec56 = t912;
    *(uint8_t*)0x7fff001fec55 = t913;
    *(uint8_t*)0x7fff001fec54 = t914;
    *(uint8_t*)0x7fff001fec53 = t915;
    *(uint8_t*)0x7fff001fec52 = t916;
    *(uint8_t*)0x7fff001fec51 = t917;
    *(uint64_t*)0x7fff001fec50 = v20763;

    // 0x1410a6b6f: mov r14d, ecx
    *(bytes<0>*)<sym> = t918;

    // 0x1410a6b72: mov dword ptr [rbp - 0x124], ecx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = t919;
    *(uint32_t*)0x7fff001fecdc = t918;

    // 0x1410a6bba: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec5f = t920;
    *(uint8_t*)0x7fff001fec5e = t921;
    *(uint8_t*)0x7fff001fec5d = t922;
    *(uint8_t*)0x7fff001fec5c = t923;
    *(uint8_t*)0x7fff001fec5b = t924;
    *(uint8_t*)0x7fff001fec5a = t925;
    *(uint8_t*)0x7fff001fec59 = t926;
    *(uint64_t*)0x7fff001fec58 = v20862;

    // 0x1410a6bc9: mov dword ptr [rbp - 0x90], ecx
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint32_t*)0x7fff001fed70 = t927;

    // 0x1410a6bcf: movzx eax, al
    *(bytes<0>*)<sym> = t928;
    *(bytes<0>*)<sym> = t929;

    // 0x1410a6bd2: mov dword ptr [rbp - 0x118], eax
    *(uint8_t*)0x7fff001feceb = t930;
    *(uint8_t*)0x7fff001fecea = t931;
    *(uint8_t*)0x7fff001fece9 = t932;
    *(uint8_t*)0x7fff001fece8 = v20891;
    *(uint32_t*)0x7fff001fece8 = v20892;

    // 0x1410a6bd8: and eax, ecx
    *(bytes<0>*)<sym> = t933;

    // 0x1410a6bda: or eax, dword ptr [rbp - 0x60]
    *(bytes<0>*)<sym> = t934;

    // 0x1410a6be0: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fedef = t935;
    *(uint8_t*)0x7fff001fedee = t936;
    *(uint8_t*)0x7fff001feded = t937;
    *(uint8_t*)0x7fff001fedec = t938;
    *(uint8_t*)0x7fff001fedeb = t939;
    *(uint8_t*)0x7fff001fedea = t940;
    *(uint8_t*)0x7fff001fede9 = t941;
    *(uint64_t*)0x7fff001fede8 = v20911;

    // 0x1410a6c15: mov qword ptr [rbp - 0x1f0], r8
    *(uint8_t*)0x7fff001fec17 = 0x1a;
    *(uint8_t*)0x7fff001fec16 = 0x13;
    *(uint8_t*)0x7fff001fec15 = 0xaf;
    *(uint8_t*)0x7fff001fec14 = 0x1a;
    *(uint8_t*)0x7fff001fec13 = 0xaf;
    *(uint8_t*)0x7fff001fec12 = 0x74;
    *(uint8_t*)0x7fff001fec11 = 0xe0;
    *(uint64_t*)0x7fff001fec10 = v20982;

    // 0x1410a6cb1: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v21159;

    // 0x1410a6ccb: mov qword ptr [rbp - 0x198], rdx
    *(uint8_t*)0x7fff001fec6f = 0x27;
    *(uint8_t*)0x7fff001fec6e = 0x89;
    *(uint8_t*)0x7fff001fec6d = 0xd3;
    *(uint8_t*)0x7fff001fec6c = 0x1f;
    *(uint8_t*)0x7fff001fec6b = 0x37;
    *(uint8_t*)0x7fff001fec6a = 0x4e;
    *(uint8_t*)0x7fff001fec69 = 0xc2;
    *(uint64_t*)0x7fff001fec68 = v21192;

    // 0x1410a6cd8: mov qword ptr [rbp - 0x1f8], rcx
    *(uint8_t*)0x7fff001fec0f = 0x0;
    *(uint8_t*)0x7fff001fec0e = 0x0;
    *(uint8_t*)0x7fff001fec0d = 0x0;
    *(uint8_t*)0x7fff001fec0c = 0x0;
    *(uint8_t*)0x7fff001fec0b = 0x0;
    *(uint8_t*)0x7fff001fec0a = 0x0;
    *(uint8_t*)0x7fff001fec09 = 0x0;
    *(uint64_t*)0x7fff001fec08 = v21210;

    // 0x1410a6d20: mov qword ptr [rbp - 0x190], rdx
    *(uint8_t*)0x7fff001fec77 = 0x28;
    *(uint8_t*)0x7fff001fec76 = 0x9d;
    *(uint8_t*)0x7fff001fec75 = 0x2b;
    *(uint8_t*)0x7fff001fec74 = 0x20;
    *(uint8_t*)0x7fff001fec73 = 0x7;
    *(uint8_t*)0x7fff001fec72 = 0xbd;
    *(uint8_t*)0x7fff001fec71 = 0x2e;
    *(uint64_t*)0x7fff001fec70 = v21294;

    // 0x1410a6d2c: mov dword ptr [rbp - 0x120], ecx
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint8_t*)0x7fff001fece0 = 0x0;
    *(uint32_t*)0x7fff001fece0 = 0x0;

    // 0x1410a6d7b: mov qword ptr [rbp - 0x188], rdi
    *(uint8_t*)0x7fff001fec7f = 0x47;
    *(uint8_t*)0x7fff001fec7e = 0xba;
    *(uint8_t*)0x7fff001fec7d = 0xdd;
    *(uint8_t*)0x7fff001fec7c = 0x71;
    *(uint8_t*)0x7fff001fec7b = 0xbf;
    *(uint8_t*)0x7fff001fec7a = 0x24;
    *(uint8_t*)0x7fff001fec79 = 0xe6;
    *(uint64_t*)0x7fff001fec78 = v21408;

    // 0x1410a6d87: mov dword ptr [rbp - 0x8c], ecx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1410a6dbc: mov qword ptr [rbp - 0x1e8], r10
    *(uint8_t*)0x7fff001fec1f = 0x29;
    *(uint8_t*)0x7fff001fec1e = 0x36;
    *(uint8_t*)0x7fff001fec1d = 0xca;
    *(uint8_t*)0x7fff001fec1c = 0xe0;
    *(uint8_t*)0x7fff001fec1b = 0x73;
    *(uint8_t*)0x7fff001fec1a = 0xc6;
    *(uint8_t*)0x7fff001fec19 = 0xe8;
    *(uint64_t*)0x7fff001fec18 = v21488;

    // 0x1410a6e08: mov qword ptr [rbp - 0x1e0], r10
    *(uint8_t*)0x7fff001fec27 = 0xe6;
    *(uint8_t*)0x7fff001fec26 = 0x1c;
    *(uint8_t*)0x7fff001fec25 = 0xbe;
    *(uint8_t*)0x7fff001fec24 = 0x26;
    *(uint8_t*)0x7fff001fec23 = 0xf1;
    *(uint8_t*)0x7fff001fec22 = 0x4;
    *(uint8_t*)0x7fff001fec21 = 0xf2;
    *(uint64_t*)0x7fff001fec20 = v21585;

    // 0x1410a6e12: mov dword ptr [rbp - 0x114], eax
    *(uint8_t*)0x7fff001fecef = 0x0;
    *(uint8_t*)0x7fff001fecee = 0x0;
    *(uint8_t*)0x7fff001feced = 0x0;
    *(uint8_t*)0x7fff001fecec = 0x0;
    *(uint32_t*)0x7fff001fecec = 0x0;

    // 0x1410a6e1a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v21612;

    // 0x1410a6e41: mov qword ptr [rbp - 0x50], r15
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v21670;

    // 0x1410a6f1e: mov qword ptr [rbp - 0x48], r8
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v21914;

    // 0x1410a6f68: cmp r15, rcx
    *(bytes<0>*)<sym> = t942;

    // 0x1410a6fdd: mov qword ptr [rbp - 0xe0], r15
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v22028;

    // 0x1410a701d: mov qword ptr [rbp - 0x130], r13
    *(uint8_t*)0x7fff001fecd7 = t943;
    *(uint8_t*)0x7fff001fecd6 = t944;
    *(uint8_t*)0x7fff001fecd5 = t945;
    *(uint8_t*)0x7fff001fecd4 = t946;
    *(uint8_t*)0x7fff001fecd3 = t947;
    *(uint8_t*)0x7fff001fecd2 = t948;
    *(uint8_t*)0x7fff001fecd1 = t949;
    *(uint64_t*)0x7fff001fecd0 = v22237;

    // 0x1410a705a: mov qword ptr [rbp - 0xe8], rdi
    *(uint8_t*)0x7fff001fed1f = 0x56;
    *(uint8_t*)0x7fff001fed1e = 0xc1;
    *(uint8_t*)0x7fff001fed1d = 0xc9;
    *(uint8_t*)0x7fff001fed1c = 0xa3;
    *(uint8_t*)0x7fff001fed1b = 0x6b;
    *(uint8_t*)0x7fff001fed1a = 0x56;
    *(uint8_t*)0x7fff001fed19 = 0x93;
    *(uint64_t*)0x7fff001fed18 = v22318;

    // 0x1410a70b6: mov qword ptr [rbp - 0x20], rdi
    *(uint8_t*)0x7fff001fede7 = t950;
    *(uint8_t*)0x7fff001fede6 = t951;
    *(uint8_t*)0x7fff001fede5 = t952;
    *(uint8_t*)0x7fff001fede4 = t953;
    *(uint8_t*)0x7fff001fede3 = t954;
    *(uint8_t*)0x7fff001fede2 = t955;
    *(uint8_t*)0x7fff001fede1 = t956;
    *(uint64_t*)0x7fff001fede0 = v22396;

    // 0x1410a70ef: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v22463;

    // 0x1410a7125: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v22542;

    // 0x1410a712c: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec67 = t957;
    *(uint8_t*)0x7fff001fec66 = t958;
    *(uint8_t*)0x7fff001fec65 = t959;
    *(uint8_t*)0x7fff001fec64 = t960;
    *(uint8_t*)0x7fff001fec63 = t961;
    *(uint8_t*)0x7fff001fec62 = t962;
    *(uint8_t*)0x7fff001fec61 = t963;
    *(uint64_t*)0x7fff001fec60 = v22566;

    // 0x1410a713b: mov dword ptr [rbp - 0x10c], ecx
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x0;
    *(uint32_t*)0x7fff001fecf4 = 0x0;

    // 0x1410a7198: cmp r9d, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a719b: mov qword ptr [rbp - 0x170], r9
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v22684;

    // 0x1410a71a6: mov qword ptr [rbp - 0x178], r8
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v22754;

    // 0x1410a71c8: mov dword ptr [rbp - 0x110], ebx
    *(uint8_t*)0x7fff001fecf3 = 0x0;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x0;
    *(uint32_t*)0x7fff001fecf0 = 0x0;

    // 0x1410a71d5: cmp esi, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a71e0: cmp ebx, edx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a71e4: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v22855;

    // 0x1410a7231: mov qword ptr [rbp - 0xd0], rcx
    *(uint8_t*)0x7fff001fed37 = t964;
    *(uint8_t*)0x7fff001fed36 = t965;
    *(uint8_t*)0x7fff001fed35 = t966;
    *(uint8_t*)0x7fff001fed34 = t967;
    *(uint8_t*)0x7fff001fed33 = t968;
    *(uint8_t*)0x7fff001fed32 = t969;
    *(uint8_t*)0x7fff001fed31 = t970;
    *(uint64_t*)0x7fff001fed30 = v22974;

    // 0x1410a72ca: mov qword ptr [rbp - 0xd8], rdi
    *(uint8_t*)0x7fff001fed2f = 0x6d;
    *(uint8_t*)0x7fff001fed2e = 0xe;
    *(uint8_t*)0x7fff001fed2d = 0x89;
    *(uint8_t*)0x7fff001fed2c = 0xaa;
    *(uint8_t*)0x7fff001fed2b = 0x79;
    *(uint8_t*)0x7fff001fed2a = 0x14;
    *(uint8_t*)0x7fff001fed29 = 0x59;
    *(uint64_t*)0x7fff001fed28 = v23132;

    // 0x1410a72fb: mov dword ptr [rbp - 0x2c], eax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x1f;
    *(uint8_t*)0x7fff001fedd5 = 0xef;
    *(uint8_t*)0x7fff001fedd4 = 0xf8;
    *(uint32_t*)0x7fff001fedd4 = 0x1feff8;

    // 0x1410a730d: mov qword ptr [rbp - 0x150], rsi
    *(uint8_t*)0x7fff001fecb7 = 0x0;
    *(uint8_t*)0x7fff001fecb6 = 0x0;
    *(uint8_t*)0x7fff001fecb5 = 0x0;
    *(uint8_t*)0x7fff001fecb4 = 0x0;
    *(uint8_t*)0x7fff001fecb3 = 0x3;
    *(uint8_t*)0x7fff001fecb2 = 0xff;
    *(uint8_t*)0x7fff001fecb1 = 0xf8;
    *(uint64_t*)0x7fff001fecb0 = v23204;

    // 0x1410a7319: mov dword ptr [rbp - 0x108], ecx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x1f;
    *(uint8_t*)0x7fff001fecf9 = 0xf8;
    *(uint32_t*)0x7fff001fecf8 = 0x1ff800;

    // 0x1410a7329: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x28;

    // 0x1410a734e: mov qword ptr [rbp - 0x148], rcx
    *(uint8_t*)0x7fff001fecbf = 0x0;
    *(uint8_t*)0x7fff001fecbe = 0x0;
    *(uint8_t*)0x7fff001fecbd = 0x0;
    *(uint8_t*)0x7fff001fecbc = 0x0;
    *(uint8_t*)0x7fff001fecbb = 0x0;
    *(uint8_t*)0x7fff001fecba = 0x0;
    *(uint8_t*)0x7fff001fecb9 = 0x0;
    *(uint64_t*)0x7fff001fecb8 = v23303;

    // 0x1410a735a: mov dword ptr [rbp - 0x104], ebx
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x1f;
    *(uint32_t*)0x7fff001fecfc = 0x1f;

    // 0x1410a7369: cmp r8d, esi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a7371: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a73ae: mov qword ptr [rbp - 0x140], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v23443;

    // 0x1410a73bc: cmp r12d, ebx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a73da: test edi, 0x1fffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410a747b: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001fec9f = t971;
    *(uint8_t*)0x7fff001fec9e = t972;
    *(uint8_t*)0x7fff001fec9d = t973;
    *(uint8_t*)0x7fff001fec9c = t974;
    *(uint8_t*)0x7fff001fec9b = t975;
    *(uint8_t*)0x7fff001fec9a = t976;
    *(uint8_t*)0x7fff001fec99 = t977;
    *(uint64_t*)0x7fff001fec98 = v23706;

    // 0x1410a7494: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v23744;

    // 0x1410a74d2: cmp eax, ecx
    *(bytes<0>*)<sym> = 0x0;
```
