# Devirtualized pseudocode — chain driver_14045a7bb

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14045a7bb` |
| seed | `0xe1b0532fb6c4162a` |
| insns_emulated | `1894` |
| expected_insns | `1763` |
| halt_reason | `cpu_fault=1 (disasm='div r8' va=0x140097e22)` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x140097e22` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1721 |
| raw mem_writes | 1710 |
| stmts after lifting | 3431 |
| constant-only writes before fold | 1665 |
| constant-only writes after fold  | 1665 |
| byte-stores coalesced | 171 |
| stmts killed by DCE | 1127 |
| CSE duplicate RHS avoided | 10 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.09 |

## Final register state (meta.final_regs)

```
   rax = 0xffffffffffffffff
   rcx = 0x1
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef90
   rip = 0x140097e22
```

## CSE common sub-expressions

```
    t1 = (v3784 ^ v3782)
    t2 = (v3786 * v3782)
    t3 = (v3797 >> 0x3c)
    t4 = (v3823 >> 0x20)
    t5 = zext<?>(v3834)
    t6 = (v3827 >> (zext<64>(extract<7:0>(v3799)) & 0x3f))
    t7 = (v3837 ^ v3793)
    t8 = (v3852 * v3782)
    t9 = (v3865 ^ v3863)
   t10 = (v3867 * v3863)
   t11 = (v3878 >> 0x3c)
   t12 = (v3887 >> 0x20)
   t13 = zext<?>(v3898)
   t14 = (v3891 >> (zext<64>(extract<7:0>(v3880)) & 0x3f))
   t15 = (v3901 ^ v3874)
   t16 = (v3908 * v3863)
   t17 = (v3915 ^ v3859)
   t18 = (v3926 ^ v3919)
   t19 = (v3950 ^ v3948)
   t20 = (v3952 * v3948)
   t21 = (v3963 >> 0x3c)
   t22 = (v3972 >> 0x20)
   t23 = zext<?>(v3983)
   t24 = (v3976 >> (zext<64>(extract<7:0>(v3965)) & 0x3f))
   t25 = (v3986 ^ v3959)
   t26 = (v3993 * v3948)
   t27 = (v4000 ^ v3859)
   t28 = (v4011 ^ v4004)
   t29 = (v4065 | v4013)
   t30 = concat(0xe8c688ceba225a, ((v4072 == 1) ? 0x1 : 0x0))
   t31 = (v4078 ^ v4076)
   t32 = (v4080 * v4076)
   t33 = (v4091 >> 0x3c)
   t34 = (v4100 >> 0x20)
   t35 = zext<?>(v4111)
   t36 = (v4104 >> (zext<64>(extract<7:0>(v4093)) & 0x3f))
   t37 = (v4114 ^ v4087)
   t38 = (v4121 * v4076)
   t39 = concat(0x0, (0x1 & ((v4072 == 1) ? 0x1 : 0x0)))
   t40 = (v4128 ^ v3859)
   t41 = (v4146 ^ v4139)
   t42 = concat(0x0, ((v4153 == 1) ? 0x1 : 0x0))
   t43 = zext<?>(v4171)
   t44 = zext<?>(v4174)
   t45 = (v3780 ^ v4195)
   t46 = (v4197 * v4195)
   t47 = (v4208 >> 0x3c)
   t48 = (v4217 >> 0x20)
   t49 = zext<?>(v4228)
   t50 = (v4221 >> (zext<64>(extract<7:0>(v4210)) & 0x3f))
   t51 = (v4231 ^ v4204)
   t52 = (v4238 * v4195)
   t53 = (v4245 ^ v3859)
   t54 = (v4269 - v4061)
   t55 = (v4285 + v4277)
   t56 = (v4287 * v4182)
   t57 = (v4061 + v4295)
   t58 = (v4375 - v4367)
   t59 = (v4878 - v4295)
   t60 = (v4902 + v4894)
   t61 = (v5306 - v4295)
   t62 = (v5338 + v5330)
   t63 = (v5363 + v4343)
   t64 = (v5395 + v5387)
   t65 = (v5443 - v4385)
   t66 = (v5485 | v5492)
   t67 = (v5494 * v5445)
   t68 = (v5501 + v4385)
   t69 = (v5626 * v5619)
   t70 = (v5632 + v5628)
   t71 = (v5634 * v2315)
   t72 = (v5723 | v4013)
   t73 = (v5725 | v3928)
   t74 = concat(extract<63:8>(v5739), ((v5744 == 0) ? 0x1 : 0x0))
   t75 = zext<?>(v5804)
   t76 = (v5846 * v5619)
   t77 = (v5852 + v5848)
   t78 = (v5854 * v2057)
   t79 = (v5884 - v4385)
   t80 = (v5894 + v4385)
   t81 = (v6033 * v6041)
   t82 = (v6047 - v6043)
   t83 = (v6055 + 0x6b885)
   t84 = (v6075 - v6043)
   t85 = (v6023 - v6099)
   t86 = (v6121 + v6129)
   t87 = (v6147 + v6099)
   t88 = (v6171 + v6163)
   t89 = (v6260 * v6041)
   t90 = (v6250 - v6268)
   t91 = (v6268 + v6242)
   t92 = (v6300 + v6292)
   t93 = -(v6292)
   t94 = (v6425 - v6395)
   t95 = (v6427 - v6421)
   t96 = (v6445 + v6443)
   t97 = (v6447 * v6479)
   t98 = (v6485 - v6481)
   t99 = (v6471 - v6481)
  t100 = (v6523 + v6515)
  t101 = (v6533 + v6481)
  t102 = (v6557 + v6549)
  t103 = (v6717 * v6479)
  t104 = (v6707 - v6725)
  t105 = (v6737 + v6729)
  t106 = (v6759 + v6751)
  t107 = (v6781 + v6773)
  t108 = (v6817 + v6725)
  t109 = (v6857 + v6849)
  t110 = (v6859 + v5422)
  t111 = (v6931 & v6929)
  t112 = (0x30 + v6912)
  t113 = (v6940 & v6929)
  t114 = (v6949 >> 0x25)
  t115 = zext<?>(v6966)
  t116 = zext<?>(v6969)
  t117 = (v6970 << 0x25)
  t118 = (v6978 | v6942)
  t119 = concat(extract<63:8>(v6942), 0x0)
  t120 = (v7049 - v6985)
  t121 = (v7091 * v6914)
  t122 = (v7108 >> 0x25)
  t123 = (v7093 + 0x14)
  t124 = (v7117 & v6929)
  t125 = zext<?>(v7140)
  t126 = (v7141 << 0x25)
  t127 = (v7149 | v7125)
  t128 = (v7163 - v7156)
  t129 = (v6912 + 0x38)
  t130 = (v7188 & v6929)
  t131 = zext<?>(v7211)
  t132 = (v7212 << 0x25)
  t133 = (v7220 | v7196)
  t134 = (v7375 - v7227)
  t135 = (v7413 * v7400)
  t136 = (v7430 >> 0x25)
  t137 = (0x8 + v7415)
  t138 = (v7439 & v6929)
  t139 = zext<?>(v7456)
  t140 = (v7457 << 0x25)
  t141 = (v7465 | v7441)
  t142 = (v7047 - v7472)
  t143 = (v7560 ^ v7547)
  t144 = (v7562 * v7547)
  t145 = (v7573 >> 0x3c)
  t146 = (v7599 >> 0x6)
  t147 = zext<?>(v7610)
  t148 = (v7603 >> (zext<64>(extract<7:0>(v7575)) & 0x3f))
  t149 = (v7641 ^ v7639)
  t150 = (v7643 * v7639)
  t151 = (v7654 >> 0x3c)
  t152 = (v7663 >> 0x6)
  t153 = zext<?>(v7674)
  t154 = (v7667 >> (zext<64>(extract<7:0>(v7656)) & 0x3f))
  t155 = (v7613 ^ v7569)
  t156 = (v7684 * v7547)
  t157 = (v7677 ^ v7650)
  t158 = (v7695 * v7639)
  t159 = (v7708 ^ v7706)
  t160 = (v7710 * v7706)
  t161 = (v7721 >> 0x3c)
  t162 = (v7730 >> 0x6)
  t163 = zext<?>(v7741)
  t164 = (v7734 >> (zext<64>(extract<7:0>(v7723)) & 0x3f))
  t165 = (v7744 ^ v7717)
  t166 = (v7751 * v7706)
  t167 = (v7702 ^ v7691)
  t168 = (v7780 + v7762)
  t169 = (v7758 ^ v7691)
  t170 = (v7808 ^ v7801)
  t171 = concat(0x0, ((v7822 == 0) ? 0x1 : 0x0))
  t172 = (v7839 ^ v7837)
  t173 = (v7841 * v7837)
  t174 = (v7852 >> 0x3c)
  t175 = (v7861 >> 0x6)
  t176 = zext<?>(v7872)
  t177 = (v7865 >> (zext<64>(extract<7:0>(v7854)) & 0x3f))
  t178 = (v7875 ^ v7848)
  t179 = (v7986 * v7837)
  t180 = (v7993 ^ v7691)
  t181 = (v8004 ^ v7997)
  t182 = concat(0x0, ((v8018 == 0) ? 0x1 : 0x0))
  t183 = (v8013 | v7817)
  t184 = (v7545 ^ v8040)
  t185 = (v8042 * v8040)
  t186 = (v8053 >> 0x3c)
  t187 = (v8062 >> 0x6)
  t188 = zext<?>(v8073)
  t189 = (v8066 >> (zext<64>(extract<7:0>(v8055)) & 0x3f))
  t190 = (v8076 ^ v8049)
  t191 = (v8083 * v8040)
  t192 = (v8090 ^ v7691)
  t193 = (v8101 ^ v8094)
  t194 = concat(0x0, ((v8115 == 0) ? 0x1 : 0x0))
  t195 = (v8110 | v8033)
  t196 = concat(0x0, ((v8142 == 1) ? 0x1 : 0x0))
  t197 = (v8150 ^ v8146)
  t198 = (v8152 * v8146)
  t199 = (v8163 >> 0x3c)
  t200 = (v8172 >> 0x6)
  t201 = zext<?>(v8183)
  t202 = (v8176 >> (zext<64>(extract<7:0>(v8165)) & 0x3f))
  t203 = (v8210 ^ v8208)
  t204 = (v8214 * v8208)
  t205 = (v8225 >> 0x3c)
  t206 = (v8234 >> 0x6)
  t207 = zext<?>(v8245)
  t208 = (v8238 >> (zext<64>(extract<7:0>(v8227)) & 0x3f))
  t209 = (v8186 ^ v8159)
  t210 = (v8255 * v8146)
  t211 = (v8248 ^ v8221)
  t212 = (v8266 * v8208)
  t213 = (v8262 ^ v8273)
  t214 = (v8286 ^ v8284)
  t215 = (v8288 * v8284)
  t216 = (v8299 >> 0x3c)
  t217 = (v8308 >> 0x6)
  t218 = zext<?>(v8319)
  t219 = (v8312 >> (zext<64>(extract<7:0>(v8301)) & 0x3f))
  t220 = (v8329 ^ v8277)
  t221 = (v8322 ^ v8295)
  t222 = (v8351 * v8284)
  t223 = (v8358 ^ v8273)
  t224 = (v8369 ^ v8362)
  t225 = concat(0x0, ((v8383 == 1) ? 0x1 : 0x0))
  t226 = (v8400 ^ v8398)
  t227 = (v8402 * v8398)
  t228 = (v8413 >> 0x3c)
  t229 = (v8422 >> 0x6)
  t230 = zext<?>(v8433)
  t231 = (v8426 >> (zext<64>(extract<7:0>(v8415)) & 0x3f))
  t232 = (v8436 ^ v8409)
  t233 = (v8443 * v8398)
  t234 = (v8450 ^ v8273)
  t235 = (v8461 ^ v8454)
  t236 = (v8378 | v8338)
  t237 = (v8481 | v8463)
  t238 = concat(0x0, ((v8500 == 0) ? 0x1 : 0x0))
  t239 = zext<?>(v8504)
  t240 = (v8523 * v8505)
  t241 = (v8803 - v8525)
  t242 = (v8815 + v8805)
  t243 = (v9021 - v9013)
  t244 = (v9031 + v9023)
  t245 = (v9051 ^ v9047)
  t246 = (v9053 * v9047)
  t247 = (v9064 >> 0x3c)
  t248 = (v9090 >> 0x20)
  t249 = zext<?>(v9101)
  t250 = (v9094 >> (zext<64>(extract<7:0>(v9066)) & 0x3f))
  t251 = (v9123 ^ v9121)
  t252 = (v9125 * v9121)
  t253 = (v9136 >> 0x3c)
  t254 = (v9145 >> 0x20)
  t255 = zext<?>(v9156)
  t256 = (v9149 >> (zext<64>(extract<7:0>(v9138)) & 0x3f))
  t257 = (v9104 ^ v9060)
  t258 = (v9166 * v9047)
  t259 = (v9159 ^ v9132)
  t260 = (v9177 * v9121)
  t261 = (v9173 ^ v9184)
  t262 = (v9197 ^ v9195)
  t263 = (v9199 * v9195)
  t264 = (v9210 >> 0x3c)
  t265 = (v9219 >> 0x20)
  t266 = zext<?>(v9230)
  t267 = (v9223 >> (zext<64>(extract<7:0>(v9212)) & 0x3f))
  t268 = (v9240 ^ v9188)
  t269 = (v9233 ^ v9206)
  t270 = (v9249 * v9195)
  t271 = (v9256 ^ v9184)
  t272 = (v9267 ^ v9260)
  t273 = concat(extract<63:8>(v9260), 0x1)
  t274 = (v9304 - v9119)
  t275 = (v9276 | v9242)
  t276 = concat(extract<63:8>(v9132), ((v9351 == 1) ? 0x1 : 0x0))
  t277 = (v9368 ^ v9366)
  t278 = (v9370 * v9366)
  t279 = (v9381 >> 0x3c)
  t280 = (v9390 >> 0x20)
  t281 = zext<?>(v9401)
  t282 = (v9394 >> (zext<64>(extract<7:0>(v9383)) & 0x3f))
  t283 = (v9404 ^ v9377)
  t284 = (v9411 * v9366)
  t285 = concat(extract<63:8>(v9132), (((v9351 == 1) ? 0x1 : 0x0) & 0x1))
  t286 = (v9418 ^ v9184)
  t287 = (v9436 ^ v9429)
  t288 = concat(0x0, ((v9450 == 1) ? 0x1 : 0x0))
  t289 = (v9469 ^ v9467)
  t290 = (v9471 * v9467)
  t291 = (v9482 >> 0x3c)
  t292 = (v9491 >> 0x20)
  t293 = zext<?>(v9502)
  t294 = (v9495 >> (zext<64>(extract<7:0>(v9484)) & 0x3f))
  t295 = zext<?>(v9513)
  t296 = zext<?>(v9516)
  t297 = (v9505 ^ v9478)
  t298 = (v9537 * v9467)
  t299 = (v9544 ^ v9184)
  t300 = (v9566 - v9314)
  t301 = (v9568 - v9333)
  t302 = (v9597 + v9589)
  t303 = (v9611 ^ v9607)
  t304 = (v9613 * v9607)
  t305 = (v9624 >> 0x3c)
  t306 = (v9652 >> 0x6)
  t307 = zext<?>(v9663)
  t308 = (v9656 >> (zext<64>(extract<7:0>(v9626)) & 0x3f))
  t309 = (v9666 ^ v9620)
  t310 = (v9673 * v9607)
  t311 = (v9686 ^ v9684)
  t312 = (v9688 * v9684)
  t313 = (v9699 >> 0x3c)
  t314 = (v9708 >> 0x6)
  t315 = zext<?>(v9719)
  t316 = (v9712 >> (zext<64>(extract<7:0>(v9701)) & 0x3f))
  t317 = (v9722 ^ v9695)
  t318 = (v9729 * v9684)
  t319 = (v9680 ^ v9736)
  t320 = (v9747 ^ v9740)
  t321 = (v9758 ^ v9756)
  t322 = (v9760 * v9756)
  t323 = (v9771 >> 0x3c)
  t324 = (v9780 >> 0x6)
  t325 = zext<?>(v9791)
  t326 = (v9784 >> (zext<64>(extract<7:0>(v9773)) & 0x3f))
  t327 = (v9794 ^ v9767)
  t328 = (v9801 * v9756)
  t329 = (v9808 ^ v9736)
  t330 = (v9819 ^ v9812)
  t331 = (v9599 * v9524)
  t332 = concat(extract<63:8>(v9524), 0x0)
  t333 = zext<?>(v9834)
  t334 = concat(extract<63:8>(v9835), 0x0)
  t335 = (v9844 + v9828)
  t336 = (v9846 + v9576)
  t337 = (v9862 - v9854)
  t338 = (v9821 | v9749)
  t339 = concat(extract<63:8>(v9812), ((v9894 == 1) ? 0x1 : 0x0))
  t340 = (v8212 ^ v9898)
  t341 = (v9911 * v9898)
  t342 = (v9922 >> 0x3c)
  t343 = (v9931 >> 0x6)
  t344 = zext<?>(v9942)
  t345 = (v9935 >> (zext<64>(extract<7:0>(v9924)) & 0x3f))
  t346 = (v9945 ^ v9918)
  t347 = (v9952 * v9898)
  t348 = concat(extract<63:8>(v9812), 0x0)
  t349 = (v9959 ^ v9736)
  t350 = concat(0x0, ((v9992 == 1) ? 0x1 : 0x0))
  t351 = (v9609 ^ v10002)
  t352 = (v10004 * v10002)
  t353 = (v10015 >> 0x3c)
  t354 = (v10024 >> 0x6)
  t355 = zext<?>(v10035)
  t356 = (v10028 >> (zext<64>(extract<7:0>(v10017)) & 0x3f))
  t357 = (v10038 ^ v10011)
  t358 = (v10054 * v10002)
  t359 = (v10061 ^ v9736)
  t360 = (v10072 - v9314)
  t361 = (v10074 - v9329)
  t362 = (v10082 - v9828)
  t363 = (v10106 + v10098)
  t364 = (v9854 + v7884)
  t365 = (v10132 + v10124)
  t366 = concat(extract<63:8>(v9812), 0x5a)
  t367 = zext<?>(v10234)
  t368 = (v10204 * v10264)
  t369 = (v10294 - v10169)
  t370 = (v10304 + v10296)
  t371 = (v10306 * v10264)
  t372 = (v10316 + v10324)
  t373 = (v10343 | v9346)
  t374 = concat(extract<63:8>(v9812), ((v10350 == 0) ? 0x1 : 0x0))
  t375 = concat(extract<63:8>(v9812), (((v10350 == 0) ? 0x1 : 0x0) & 0x5a))
  t376 = zext<?>(v10369)
  t377 = (v10379 * v7400)
  t378 = (v10381 * v10372)
  t379 = (v10385 + v7415)
  t380 = (v10458 * v10264)
  t381 = (v10489 * v10491)
  t382 = (v10491 * v10497)
  t383 = (v10520 | v8331)
  t384 = concat(0x0, ((v10527 == 1) ? 0x1 : 0x0))
  t385 = zext<?>(v10539)
  t386 = (v10547 | v8117)
  t387 = (v10549 | v7824)
  t388 = (v10556 | v10540)
  t389 = (v10563 | v10572)
  t390 = (v10590 * v10505)
  t391 = (v10493 - v10599)
  t392 = (v10597 - v10599)
  t393 = (v10625 - v10621)
  t394 = (v10633 * v10643)
  t395 = (v10497 * v10654)
  t396 = (v10656 + v10603)
  t397 = (v10599 + v10499)
  t398 = (v10660 - v10621)
  t399 = (v10668 + v10621)
  t400 = (v10676 - v10650)
  t401 = (v10684 + v10650)
  t402 = (v10720 * v6914)
  t403 = (v10722 * v10372)
  t404 = (v10726 + v7093)
  t405 = (v10740 * v10264)
  t406 = zext<?>(v10762)
  t407 = zext<?>(v10765)
  t408 = zext<?>(v10773)
  t409 = zext<?>(v10776)
  t410 = (v10784 >> 0x1a)
  t411 = zext<?>(v10795)
  t412 = zext<?>(v10798)
  t413 = zext<?>(v10814)
  t414 = zext<?>(v10840)
  t415 = (v10815 << 0x1a)
  t416 = (v10777 | v10848)
  t417 = (v10786 >> 0x34)
  t418 = concat(extract<63:16>(v10862), (extract<15:0>(v10862) + zext<?>(v10871)))
  t419 = (v10981 & v10855)
  t420 = zext<?>(v10991)
  t421 = (v10992 << 0x34)
  t422 = (v10983 | v10994)
  t423 = (v11010 - v11001)
  t424 = (v11012 * v11020)
  t425 = (v11022 + v11001)
  t426 = (v11036 - v11026)
  t427 = (v11038 + v9548)
  t428 = (v11054 - v11026)
  t429 = (v11026 + v11066)
  t430 = (v11046 - v11066)
  t431 = (v11086 + v11078)
  t432 = (v11088 * v11096)
  t433 = (v11098 + v11070)
  t434 = (v11008 - v11102)
  t435 = (v11034 + v11143)
  t436 = (v11151 - v11145)
  t437 = (v11153 * v11020)
  t438 = (v11161 + v11145)
  t439 = (v11173 - v11165)
  t440 = (v11183 + v11165)
  t441 = (v11149 - v11187)
  t442 = (v11203 + v11187)
  t443 = (v11236 + v11147)
  t444 = (v11147 + v11246)
  t445 = (v10065 - v11246)
  t446 = (v11258 - v11248)
  t447 = (v11250 - v11268)
  t448 = (v11280 + v11272)
  t449 = (v11268 + v11248)
  t450 = (v11298 + v11290)
  t451 = (v11364 * v11020)
  t452 = (v11370 + v11366)
  t453 = (v11366 - v11380)
  t454 = (v11392 + v11384)
  t455 = (v11384 - v11402)
  t456 = (v11414 + v11406)
  t457 = (v11416 * v11096)
  t458 = (v11406 - v11424)
  t459 = (v11436 + v11428)
  t460 = (v11020 * v11450)
  t461 = (v11456 + v11450)
  t462 = (v11452 + v11143)
  t463 = (v11476 + v11380)
  t464 = (v11484 + v11402)
  t465 = (v11492 + v11424)
  t466 = (v11524 + v11516)
  t467 = (v11526 + v10879)
  t468 = (v11710 * v11708)
  t469 = (v11716 >> 0x20)
  t470 = (v11725 >> 0x3c)
  t471 = (v11718 >> (zext<64>(extract<7:0>(v11727)) & 0x3f))
  t472 = (v11734 ^ v11712)
  t473 = (v11743 * v11708)
  t474 = (v11750 ^ v11704)
  t475 = (v11706 << 0x30)
  t476 = (v11761 | v11600)
  t477 = (v11775 * v11754)
  t478 = -(v11777)
  t479 = (v11793 * v11754)
  t480 = (v11799 ^ v11704)
  t481 = (v11801 ^ v11795)
  t482 = (v11815 * v11754)
  t483 = (v11821 - v11817)
  t484 = (v11887 * v11885)
  t485 = (v11893 >> 0x20)
  t486 = (v11902 >> 0x3c)
  t487 = (v11895 >> (zext<64>(extract<7:0>(v11904)) & 0x3f))
  t488 = (v11911 ^ v11889)
  t489 = (v11918 * v11885)
  t490 = (v11925 ^ v11883)
  t491 = (v11936 * v11929)
  t492 = (v11942 ^ v11938)
  t493 = (v11951 * v11929)
  t494 = (v11957 ^ v11953)
  t495 = (v11966 * v11929)
  t496 = (v11972 ^ v11968)
  t497 = (v11991 * v11881)
  t498 = extract<127:64>((zext<?>(v11991) * zext<?>(v11881)))
  t499 = extract<63:0>(bvudiv(concat(v11994, v11993), 0x0))
  t500 = extract<63:0>(bvurem(concat(v11994, v11993), 0x0))
  t501 = extract<63:56>(v2048)
  t502 = extract<55:48>(v2048)
  t503 = extract<47:40>(v2048)
  t504 = extract<39:32>(v2048)
  t505 = extract<31:24>(v2048)
  t506 = extract<23:16>(v2048)
  t507 = extract<15:8>(v2048)
  t508 = extract<63:56>(v2050)
  t509 = extract<55:48>(v2050)
  t510 = extract<47:40>(v2050)
  t511 = extract<39:32>(v2050)
  t512 = extract<31:24>(v2050)
  t513 = extract<23:16>(v2050)
  t514 = extract<15:8>(v2050)
  t515 = extract<63:56>(v2054)
  t516 = extract<55:48>(v2054)
  t517 = extract<47:40>(v2054)
  t518 = extract<39:32>(v2054)
  t519 = extract<31:24>(v2054)
  t520 = extract<23:16>(v2054)
  t521 = extract<15:8>(v2054)
  t522 = extract<63:56>(v2058)
  t523 = extract<55:48>(v2058)
  t524 = extract<47:40>(v2058)
  t525 = extract<39:32>(v2058)
  t526 = extract<31:24>(v2058)
  t527 = extract<23:16>(v2058)
  t528 = extract<15:8>(v2058)
  t529 = extract<63:56>(v2056)
  t530 = extract<55:48>(v2056)
  t531 = extract<47:40>(v2056)
  t532 = extract<39:32>(v2056)
  t533 = extract<31:24>(v2056)
  t534 = extract<23:16>(v2056)
  t535 = extract<15:8>(v2056)
  t536 = extract<63:56>(v2051)
  t537 = extract<55:48>(v2051)
  t538 = extract<47:40>(v2051)
  t539 = extract<39:32>(v2051)
  t540 = extract<31:24>(v2051)
  t541 = extract<23:16>(v2051)
  t542 = extract<15:8>(v2051)
  t543 = extract<63:56>(v2053)
  t544 = extract<55:48>(v2053)
  t545 = extract<47:40>(v2053)
  t546 = extract<39:32>(v2053)
  t547 = extract<31:24>(v2053)
  t548 = extract<23:16>(v2053)
  t549 = extract<15:8>(v2053)
  t550 = extract<63:56>(v2055)
  t551 = extract<55:48>(v2055)
  t552 = extract<47:40>(v2055)
  t553 = extract<39:32>(v2055)
  t554 = extract<31:24>(v2055)
  t555 = extract<23:16>(v2055)
  t556 = extract<15:8>(v2055)
  t557 = extract<63:56>(v2057)
  t558 = extract<55:48>(v2057)
  t559 = extract<47:40>(v2057)
  t560 = extract<39:32>(v2057)
  t561 = extract<31:24>(v2057)
  t562 = extract<23:16>(v2057)
  t563 = extract<15:8>(v2057)
  t564 = extract<63:56>(v2403)
  t565 = extract<55:48>(v2403)
  t566 = extract<47:40>(v2403)
  t567 = extract<39:32>(v2403)
  t568 = extract<31:24>(v2403)
  t569 = extract<23:16>(v2403)
  t570 = extract<15:8>(v2403)
  t571 = extract<63:56>(v2059)
  t572 = extract<55:48>(v2059)
  t573 = extract<47:40>(v2059)
  t574 = extract<39:32>(v2059)
  t575 = extract<31:24>(v2059)
  t576 = extract<23:16>(v2059)
  t577 = extract<15:8>(v2059)
  t578 = extract<63:56>(v2049)
  t579 = extract<55:48>(v2049)
  t580 = extract<47:40>(v2049)
  t581 = extract<39:32>(v2049)
  t582 = extract<31:24>(v2049)
  t583 = extract<23:16>(v2049)
  t584 = extract<15:8>(v2049)
  t585 = extract<31:0>(v3799)
  t586 = extract<31:0>(v3880)
  t587 = extract<63:56>(v3928)
  t588 = extract<55:48>(v3928)
  t589 = extract<47:40>(v3928)
  t590 = extract<39:32>(v3928)
  t591 = extract<31:24>(v3928)
  t592 = extract<23:16>(v3928)
  t593 = extract<15:8>(v3928)
  t594 = extract<31:0>(v3965)
  t595 = extract<63:56>(v4013)
  t596 = extract<55:48>(v4013)
  t597 = extract<47:40>(v4013)
  t598 = extract<39:32>(v4013)
  t599 = extract<31:24>(v4013)
  t600 = extract<23:16>(v4013)
  t601 = extract<15:8>(v4013)
  t602 = extract<31:0>(v4093)
  t603 = extract<63:56>(v4148)
  t604 = extract<55:48>(v4148)
  t605 = extract<47:40>(v4148)
  t606 = extract<39:32>(v4148)
  t607 = extract<31:24>(v4148)
  t608 = extract<23:16>(v4148)
  t609 = extract<15:8>(v4148)
  t610 = (0x1 & ((v4072 == 1) ? 0x1 : 0x0))
  t611 = zext<?>(v4170)
  t612 = (extract<31:0>(v4168) & v4171)
  t613 = extract<63:56>(v4175)
  t614 = extract<55:48>(v4175)
  t615 = extract<47:40>(v4175)
  t616 = extract<39:32>(v4175)
  t617 = extract<31:24>(v4174)
  t618 = extract<23:16>(v4174)
  t619 = extract<15:8>(v4174)
  t620 = extract<31:0>(v4210)
  t621 = extract<63:56>(v4249)
  t622 = extract<55:48>(v4249)
  t623 = extract<47:40>(v4249)
  t624 = extract<39:32>(v4249)
  t625 = extract<31:24>(v4249)
  t626 = extract<23:16>(v4249)
  t627 = extract<15:8>(v4249)
  t628 = extract<63:56>(v4295)
  t629 = extract<55:48>(v4295)
  t630 = extract<47:40>(v4295)
  t631 = extract<39:32>(v4295)
  t632 = extract<31:24>(v4295)
  t633 = extract<23:16>(v4295)
  t634 = extract<15:8>(v4295)
  t635 = extract<63:56>(v4343)
  t636 = extract<55:48>(v4343)
  t637 = extract<47:40>(v4343)
  t638 = extract<39:32>(v4343)
  t639 = extract<31:24>(v4343)
  t640 = extract<23:16>(v4343)
  t641 = extract<15:8>(v4343)
  t642 = extract<63:56>(v5422)
  t643 = extract<55:48>(v5422)
  t644 = extract<47:40>(v5422)
  t645 = extract<39:32>(v5422)
  t646 = extract<31:24>(v5422)
  t647 = extract<23:16>(v5422)
  t648 = extract<15:8>(v5422)
  t649 = extract<63:56>(v5531)
  t650 = extract<55:48>(v5531)
  t651 = extract<47:40>(v5531)
  t652 = extract<39:32>(v5531)
  t653 = extract<31:24>(v5531)
  t654 = extract<23:16>(v5531)
  t655 = extract<15:8>(v5531)
  t656 = extract<63:56>(v5430)
  t657 = extract<55:48>(v5430)
  t658 = extract<47:40>(v5430)
  t659 = extract<39:32>(v5430)
  t660 = extract<31:24>(v5430)
  t661 = extract<23:16>(v5430)
  t662 = extract<15:8>(v5430)
  t663 = extract<63:56>(v5555)
  t664 = extract<55:48>(v5555)
  t665 = extract<47:40>(v5555)
  t666 = extract<39:32>(v5555)
  t667 = extract<31:24>(v5555)
  t668 = extract<23:16>(v5555)
  t669 = extract<15:8>(v5555)
  t670 = extract<63:56>(v5651)
  t671 = extract<55:48>(v5651)
  t672 = extract<47:40>(v5651)
  t673 = extract<39:32>(v5651)
  t674 = extract<31:24>(v5651)
  t675 = extract<23:16>(v5651)
  t676 = extract<15:8>(v5651)
  t677 = ((v5744 == 0) ? 0x1 : 0x0)
  t678 = zext<?>(v5803)
  t679 = extract<63:56>(v5862)
  t680 = extract<55:48>(v5862)
  t681 = extract<47:40>(v5862)
  t682 = extract<39:32>(v5862)
  t683 = extract<31:24>(v5862)
  t684 = extract<23:16>(v5862)
  t685 = extract<15:8>(v5862)
  t686 = extract<63:56>(v5898)
  t687 = extract<55:48>(v5898)
  t688 = extract<47:40>(v5898)
  t689 = extract<39:32>(v5898)
  t690 = extract<31:24>(v5898)
  t691 = extract<23:16>(v5898)
  t692 = extract<15:8>(v5898)
  t693 = extract<63:56>(v6185)
  t694 = extract<55:48>(v6185)
  t695 = extract<47:40>(v6185)
  t696 = extract<39:32>(v6185)
  t697 = extract<31:24>(v6185)
  t698 = extract<23:16>(v6185)
  t699 = extract<15:8>(v6185)
  t700 = extract<63:56>(v6322)
  t701 = extract<55:48>(v6322)
  t702 = extract<47:40>(v6322)
  t703 = extract<39:32>(v6322)
  t704 = extract<31:24>(v6322)
  t705 = extract<23:16>(v6322)
  t706 = extract<15:8>(v6322)
  t707 = extract<63:56>(v6571)
  t708 = extract<55:48>(v6571)
  t709 = extract<47:40>(v6571)
  t710 = extract<39:32>(v6571)
  t711 = extract<31:24>(v6571)
  t712 = extract<23:16>(v6571)
  t713 = extract<15:8>(v6571)
  t714 = extract<63:56>(v6885)
  t715 = extract<55:48>(v6885)
  t716 = extract<47:40>(v6885)
  t717 = extract<39:32>(v6885)
  t718 = extract<31:24>(v6885)
  t719 = extract<23:16>(v6885)
  t720 = extract<15:8>(v6885)
  t721 = extract<63:56>(v6914)
  t722 = extract<55:48>(v6914)
  t723 = extract<47:40>(v6914)
  t724 = extract<39:32>(v6914)
  t725 = extract<31:24>(v6914)
  t726 = extract<23:16>(v6914)
  t727 = extract<15:8>(v6914)
  t728 = (v6942 - v6933)
  t729 = extract<31:0>(v6951)
  t730 = (v6966 + zext<?>(v6960))
  t731 = extract<63:56>(v7093)
  t732 = extract<55:48>(v7093)
  t733 = extract<47:40>(v7093)
  t734 = extract<39:32>(v7093)
  t735 = extract<31:24>(v7093)
  t736 = extract<23:16>(v7093)
  t737 = extract<15:8>(v7093)
  t738 = (v7125 - 0x14)
  t739 = (extract<31:0>(v7110) + zext<?>(v7134))
  t740 = (v7196 - 0x38)
  t741 = (extract<31:0>(v6951) + zext<?>(v7205))
  t742 = extract<63:56>(v7400)
  t743 = extract<55:48>(v7400)
  t744 = extract<47:40>(v7400)
  t745 = extract<39:32>(v7400)
  t746 = extract<31:24>(v7400)
  t747 = extract<23:16>(v7400)
  t748 = extract<15:8>(v7400)
  t749 = extract<63:56>(v7415)
  t750 = extract<55:48>(v7415)
  t751 = extract<47:40>(v7415)
  t752 = extract<39:32>(v7415)
  t753 = extract<31:24>(v7415)
  t754 = extract<23:16>(v7415)
  t755 = extract<15:8>(v7415)
  t756 = (v7441 - 0x8)
  t757 = (extract<31:0>(v7432) + zext<?>(v7450))
  t758 = extract<63:56>(v7472)
  t759 = extract<55:48>(v7472)
  t760 = extract<47:40>(v7472)
  t761 = extract<39:32>(v7472)
  t762 = extract<31:24>(v7472)
  t763 = extract<23:16>(v7472)
  t764 = extract<15:8>(v7472)
  t765 = extract<31:0>(v7575)
  t766 = extract<31:0>(v7656)
  t767 = extract<31:0>(v7723)
  t768 = extract<63:56>(v7762)
  t769 = extract<55:48>(v7762)
  t770 = extract<47:40>(v7762)
  t771 = extract<39:32>(v7762)
  t772 = extract<31:24>(v7762)
  t773 = extract<23:16>(v7762)
  t774 = extract<15:8>(v7762)
  t775 = extract<63:56>(v7782)
  t776 = extract<55:48>(v7782)
  t777 = extract<47:40>(v7782)
  t778 = extract<39:32>(v7782)
  t779 = extract<31:24>(v7782)
  t780 = extract<23:16>(v7782)
  t781 = extract<15:8>(v7782)
  t782 = extract<31:0>(v7854)
  t783 = extract<63:56>(v7884)
  t784 = extract<55:48>(v7884)
  t785 = extract<47:40>(v7884)
  t786 = extract<39:32>(v7884)
  t787 = extract<31:24>(v7884)
  t788 = extract<23:16>(v7884)
  t789 = extract<15:8>(v7884)
  t790 = extract<63:56>(v7897)
  t791 = extract<55:48>(v7897)
  t792 = extract<47:40>(v7897)
  t793 = extract<39:32>(v7897)
  t794 = extract<31:24>(v7897)
  t795 = extract<23:16>(v7897)
  t796 = extract<15:8>(v7897)
  t797 = extract<63:56>(v7910)
  t798 = extract<55:48>(v7910)
  t799 = extract<47:40>(v7910)
  t800 = extract<39:32>(v7910)
  t801 = extract<31:24>(v7910)
  t802 = extract<23:16>(v7910)
  t803 = extract<15:8>(v7910)
  t804 = extract<63:56>(v7923)
  t805 = extract<55:48>(v7923)
  t806 = extract<47:40>(v7923)
  t807 = extract<39:32>(v7923)
  t808 = extract<31:24>(v7923)
  t809 = extract<23:16>(v7923)
  t810 = extract<15:8>(v7923)
  t811 = extract<63:56>(v7949)
  t812 = extract<55:48>(v7949)
  t813 = extract<47:40>(v7949)
  t814 = extract<39:32>(v7949)
  t815 = extract<31:24>(v7949)
  t816 = extract<23:16>(v7949)
  t817 = extract<15:8>(v7949)
  t818 = extract<63:56>(v7962)
  t819 = extract<55:48>(v7962)
  t820 = extract<47:40>(v7962)
  t821 = extract<39:32>(v7962)
  t822 = extract<31:24>(v7962)
  t823 = extract<23:16>(v7962)
  t824 = extract<15:8>(v7962)
  t825 = extract<31:0>(v8055)
  t826 = extract<31:0>(v8165)
  t827 = extract<31:0>(v8227)
  t828 = extract<31:0>(v8301)
  t829 = extract<63:56>(v8331)
  t830 = extract<55:48>(v8331)
  t831 = extract<47:40>(v8331)
  t832 = extract<39:32>(v8331)
  t833 = extract<31:24>(v8331)
  t834 = extract<23:16>(v8331)
  t835 = extract<15:8>(v8331)
  t836 = extract<31:0>(v8415)
  t837 = extract<63:56>(v8463)
  t838 = extract<55:48>(v8463)
  t839 = extract<47:40>(v8463)
  t840 = extract<39:32>(v8463)
  t841 = extract<31:24>(v8463)
  t842 = extract<23:16>(v8463)
  t843 = extract<15:8>(v8463)
  t844 = (extract<31:0>(v8144) & extract<31:0>(v8502))
  t845 = extract<63:56>(v8505)
  t846 = extract<55:48>(v8505)
  t847 = extract<47:40>(v8505)
  t848 = extract<39:32>(v8505)
  t849 = extract<31:24>(v8504)
  t850 = extract<23:16>(v8504)
  t851 = extract<15:8>(v8504)
  t852 = extract<31:0>(v9066)
  t853 = extract<31:0>(v9138)
  t854 = extract<31:0>(v9212)
  t855 = extract<63:56>(v9329)
  t856 = extract<55:48>(v9329)
  t857 = extract<47:40>(v9329)
  t858 = extract<39:32>(v9329)
  t859 = extract<31:24>(v9329)
  t860 = extract<23:16>(v9329)
  t861 = extract<15:8>(v9329)
  t862 = extract<63:56>(v9346)
  t863 = extract<55:48>(v9346)
  t864 = extract<47:40>(v9346)
  t865 = extract<39:32>(v9346)
  t866 = extract<31:24>(v9346)
  t867 = extract<23:16>(v9346)
  t868 = extract<15:8>(v9346)
  t869 = extract<31:0>(v9383)
  t870 = extract<63:56>(v9445)
  t871 = extract<55:48>(v9445)
  t872 = extract<47:40>(v9445)
  t873 = extract<39:32>(v9445)
  t874 = extract<31:24>(v9445)
  t875 = extract<23:16>(v9445)
  t876 = extract<15:8>(v9445)
  t877 = extract<31:0>(v9484)
  t878 = (((v9351 == 1) ? 0x1 : 0x0) & 0x1)
  t879 = zext<?>(v9512)
  t880 = (extract<31:0>(v9465) & v9513)
  t881 = extract<63:56>(v9517)
  t882 = extract<55:48>(v9517)
  t883 = extract<47:40>(v9517)
  t884 = extract<39:32>(v9517)
  t885 = extract<31:24>(v9516)
  t886 = extract<23:16>(v9516)
  t887 = extract<15:8>(v9516)
  t888 = extract<63:56>(v9548)
  t889 = extract<55:48>(v9548)
  t890 = extract<47:40>(v9548)
  t891 = extract<39:32>(v9548)
  t892 = extract<31:24>(v9548)
  t893 = extract<23:16>(v9548)
  t894 = extract<15:8>(v9548)
  t895 = extract<63:56>(v9314)
  t896 = extract<55:48>(v9314)
  t897 = extract<47:40>(v9314)
  t898 = extract<39:32>(v9314)
  t899 = extract<31:24>(v9314)
  t900 = extract<23:16>(v9314)
  t901 = extract<15:8>(v9314)
  t902 = extract<31:0>(v9626)
  t903 = extract<31:0>(v9701)
  t904 = extract<31:0>(v9773)
  t905 = extract<31:0>(v9832)
  t906 = extract<63:56>(v8212)
  t907 = extract<55:48>(v8212)
  t908 = extract<47:40>(v8212)
  t909 = extract<39:32>(v8212)
  t910 = extract<31:24>(v8212)
  t911 = extract<23:16>(v8212)
  t912 = extract<15:8>(v8212)
  t913 = extract<31:0>(v9924)
  t914 = (v9970 - v9977)
  t915 = extract<31:0>(v10017)
  t916 = extract<63:56>(v10146)
  t917 = extract<55:48>(v10146)
  t918 = extract<47:40>(v10146)
  t919 = extract<39:32>(v10146)
  t920 = extract<31:24>(v10146)
  t921 = extract<23:16>(v10146)
  t922 = extract<15:8>(v10146)
  t923 = extract<31:0>(v10216)
  t924 = extract<63:56>(v10275)
  t925 = extract<55:48>(v10275)
  t926 = extract<47:40>(v10275)
  t927 = extract<39:32>(v10275)
  t928 = extract<31:24>(v10275)
  t929 = extract<23:16>(v10275)
  t930 = extract<15:8>(v10275)
  t931 = (((v10350 == 0) ? 0x1 : 0x0) & 0x5a)
  t932 = zext<?>(v10368)
  t933 = extract<63:56>(v10470)
  t934 = extract<55:48>(v10470)
  t935 = extract<47:40>(v10470)
  t936 = extract<39:32>(v10470)
  t937 = extract<31:24>(v10470)
  t938 = extract<23:16>(v10470)
  t939 = extract<15:8>(v10470)
  t940 = (extract<31:0>(v10537) & extract<31:0>(v10535))
  t941 = extract<31:0>(v10654)
  t942 = (v10762 & 0x3ffffff)
  t943 = extract<31:0>((0x10 + v10654))
  t944 = (v10773 & 0x3ffffff)
  t945 = extract<31:0>(v10788)
  t946 = (v10795 & 0x3ffffff)
  t947 = (v10776 - v10765)
  t948 = (extract<31:0>(v10788) + zext<?>(v10808))
  t949 = (0x3ffffff & v10814)
  t950 = (v10840 - v10798)
  t951 = extract<63:56>(v10879)
  t952 = extract<55:48>(v10879)
  t953 = extract<47:40>(v10879)
  t954 = extract<39:32>(v10879)
  t955 = extract<31:24>(v10879)
  t956 = extract<23:16>(v10879)
  t957 = extract<15:8>(v10879)
  t958 = extract<63:56>(v10892)
  t959 = extract<55:48>(v10892)
  t960 = extract<47:40>(v10892)
  t961 = extract<39:32>(v10892)
  t962 = extract<31:24>(v10892)
  t963 = extract<23:16>(v10892)
  t964 = extract<15:8>(v10892)
  t965 = extract<63:56>(v10328)
  t966 = extract<55:48>(v10328)
  t967 = extract<47:40>(v10328)
  t968 = extract<39:32>(v10328)
  t969 = extract<31:24>(v10328)
  t970 = extract<23:16>(v10328)
  t971 = extract<15:8>(v10328)
  t972 = extract<63:56>(v10389)
  t973 = extract<55:48>(v10389)
  t974 = extract<47:40>(v10389)
  t975 = extract<39:32>(v10389)
  t976 = extract<31:24>(v10389)
  t977 = extract<23:16>(v10389)
  t978 = extract<15:8>(v10389)
  t979 = extract<63:56>(v10927)
  t980 = extract<55:48>(v10927)
  t981 = extract<47:40>(v10927)
  t982 = extract<39:32>(v10927)
  t983 = extract<31:24>(v10927)
  t984 = extract<23:16>(v10927)
  t985 = extract<15:8>(v10927)
  t986 = extract<63:56>(v10712)
  t987 = extract<55:48>(v10712)
  t988 = extract<47:40>(v10712)
  t989 = extract<39:32>(v10712)
  t990 = extract<31:24>(v10712)
  t991 = extract<23:16>(v10712)
  t992 = extract<15:8>(v10712)
  t993 = extract<63:56>(v10730)
  t994 = extract<55:48>(v10730)
  t995 = extract<47:40>(v10730)
  t996 = extract<39:32>(v10730)
  t997 = extract<31:24>(v10730)
  t998 = extract<23:16>(v10730)
  t999 = extract<15:8>(v10730)
  t1000 = extract<63:56>(v10752)
  t1001 = extract<55:48>(v10752)
  t1002 = extract<47:40>(v10752)
  t1003 = extract<39:32>(v10752)
  t1004 = extract<31:24>(v10752)
  t1005 = extract<23:16>(v10752)
  t1006 = extract<15:8>(v10752)
  t1007 = (extract<15:0>(v10862) + zext<?>(v10871))
  t1008 = zext<?>(v10990)
  t1009 = extract<63:56>(v11124)
  t1010 = extract<55:48>(v11124)
  t1011 = extract<47:40>(v11124)
  t1012 = extract<39:32>(v11124)
  t1013 = extract<31:24>(v11124)
  t1014 = extract<23:16>(v11124)
  t1015 = extract<15:8>(v11124)
  t1016 = extract<63:56>(v11217)
  t1017 = extract<55:48>(v11217)
  t1018 = extract<47:40>(v11217)
  t1019 = extract<39:32>(v11217)
  t1020 = extract<31:24>(v11217)
  t1021 = extract<23:16>(v11217)
  t1022 = extract<15:8>(v11217)
  t1023 = extract<63:56>(v11312)
  t1024 = extract<55:48>(v11312)
  t1025 = extract<47:40>(v11312)
  t1026 = extract<39:32>(v11312)
  t1027 = extract<31:24>(v11312)
  t1028 = extract<23:16>(v11312)
  t1029 = extract<15:8>(v11312)
  t1030 = extract<63:56>(v11345)
  t1031 = extract<55:48>(v11345)
  t1032 = extract<47:40>(v11345)
  t1033 = extract<39:32>(v11345)
  t1034 = extract<31:24>(v11345)
  t1035 = extract<23:16>(v11345)
  t1036 = extract<15:8>(v11345)
  t1037 = extract<63:56>(v11582)
  t1038 = extract<55:48>(v11582)
  t1039 = extract<47:40>(v11582)
  t1040 = extract<39:32>(v11582)
  t1041 = extract<31:24>(v11582)
  t1042 = extract<23:16>(v11582)
  t1043 = extract<15:8>(v11582)
  t1044 = extract<63:56>(v11590)
  t1045 = extract<55:48>(v11590)
  t1046 = extract<47:40>(v11590)
  t1047 = extract<39:32>(v11590)
  t1048 = extract<31:24>(v11590)
  t1049 = extract<23:16>(v11590)
  t1050 = extract<15:8>(v11590)
  t1051 = extract<63:56>(v11622)
  t1052 = extract<55:48>(v11622)
  t1053 = extract<47:40>(v11622)
  t1054 = extract<39:32>(v11622)
  t1055 = extract<31:24>(v11622)
  t1056 = extract<23:16>(v11622)
  t1057 = extract<15:8>(v11622)
  t1058 = extract<63:56>(v11620)
  t1059 = extract<55:48>(v11620)
  t1060 = extract<47:40>(v11620)
  t1061 = extract<39:32>(v11620)
  t1062 = extract<31:24>(v11620)
  t1063 = extract<23:16>(v11620)
  t1064 = extract<15:8>(v11620)
  t1065 = extract<63:56>(v11704)
  t1066 = extract<55:48>(v11704)
  t1067 = extract<47:40>(v11704)
  t1068 = extract<39:32>(v11704)
  t1069 = extract<31:24>(v11704)
  t1070 = extract<23:16>(v11704)
  t1071 = extract<15:8>(v11704)
  t1072 = extract<63:56>(v11741)
  t1073 = extract<55:48>(v11741)
  t1074 = extract<47:40>(v11741)
  t1075 = extract<39:32>(v11741)
  t1076 = extract<31:24>(v11741)
  t1077 = extract<23:16>(v11741)
  t1078 = extract<15:8>(v11741)
  t1079 = extract<63:56>(v11754)
  t1080 = extract<55:48>(v11754)
  t1081 = extract<47:40>(v11754)
  t1082 = extract<39:32>(v11754)
  t1083 = extract<31:24>(v11754)
  t1084 = extract<23:16>(v11754)
  t1085 = extract<15:8>(v11754)
  t1086 = (v11959 & v11944)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x141eafec4: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141cdda23: mov rax, qword ptr [r12 + 0x1a8]
    rax = v2755;

    // 0x141cdda2b: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v2770;

    // 0x141cdda3d: mov r8, rax
    r8 = v2829;

    // 0x141cdda40: mov r11, rax
    r11 = v2829;

    // 0x141cdda4a: mov rdx, r8
    rdx = v2846;

    // 0x141cdda58: mov rdi, r8
    rdi = v2846;

    // 0x141cdda6f: mov r10, r11
    r10 = v2837;

    // 0x141cdda72: mov rbx, r11
    rbx = v2837;

    // 0x141cdda7c: mov rdx, r10
    rdx = v2909;

    // 0x141cdda83: mov r11, r10
    r11 = v2909;

    // 0x141cddab3: mov r9, rbx
    r9 = v2900;

    // 0x141cddab6: mov r14, rbx
    r14 = v2900;

    // 0x141cddac0: mov rdx, r9
    rdx = v2995;

    // 0x141cddac7: mov r10, r9
    r10 = v2995;

    // 0x141cddb07: mov r9, r14
    r9 = v2986;

    // 0x141cddb16: mov rdx, r9
    rdx = v3097;

    // 0x141cddb1d: mov r10, r9
    r10 = v3097;

    // 0x141cddb53: mov r9, r14
    r9 = v2986;

    // 0x141cddb5d: mov rdx, r9
    rdx = v3180;

    // 0x141cddb64: mov r10, r9
    r10 = v3180;

    // 0x141cddb71: mov rdx, qword ptr [r12 + 0x1a0]
    rdx = v2742;

    // 0x141cddbbd: mov r9, rdx
    r9 = v3213;

    // 0x141cddbc0: mov r11, rdx
    r11 = v3213;

    // 0x141cddbca: mov rdx, r9
    rdx = v3305;

    // 0x141cddbd1: mov r8, r9
    r8 = v3305;

    // 0x141cddbef: mov r10, r11
    r10 = v3296;

    // 0x141cddbf9: mov rdx, r10
    rdx = v3360;

    // 0x141cddc00: mov rdi, r10
    rdi = v3360;

    // 0x141cddc24: mov r14, rcx
    r14 = v3413;

    // 0x141cddc39: mov r9, r11
    r9 = v3296;

    // 0x141cddc43: mov rdx, r9
    rdx = v3444;

    // 0x141cddc4a: mov r10, r9
    r10 = v3444;

    // 0x141cddc88: mov r9, r11
    r9 = v3296;

    // 0x141cddc8b: mov r14, r11
    r14 = v3296;

    // 0x141cddc9a: mov rdx, r9
    rdx = v3555;

    // 0x141cddca1: mov r10, r9
    r10 = v3555;

    // 0x141cddcd7: mov r11, rcx
    r11 = v3630;

    // 0x141cddce9: mov r9, r14
    r9 = v3535;

    // 0x141cddcf3: mov rdx, r9
    rdx = v3661;

    // 0x141cddcfa: mov r10, r9
    r10 = v3661;

    // 0x141cddd19: mov rax, r10
    rax = v3705;

    // 0x141cddd1c: sub rax, rsi
    rax = v3723;

    // 0x141cddd54: mov rdi, qword ptr [r12 + 0x158]
    rdi = v2059;

    // 0x141cddd66: mov r10, rdi
    r10 = v3780;

    // 0x141cddd69: xor r10, r9
    r10 = t1;

    // 0x141cddd6c: imul r10, r9
    r10 = t2;

    // 0x141cddd70: mov rdx, r10
    rdx = v3793;

    // 0x141cddd73: shr rdx, 0x3c
    rdx = t3;

    // 0x141cddd7e: mov r8, r10
    r8 = v3793;

    // 0x141cddd83: shr r8, cl
    r8 = t4;

    // 0x141cddd86: mov ecx, edx
    rcx = t5;

    // 0x141cddd88: shr r8, cl
    r8 = t6;

    // 0x141cddd8b: add r14, rsi
    r14 = v3288;

    // 0x141cddd8e: xor r8, r10
    r8 = t7;

    // 0x141cddd91: imul r8, r9
    r8 = t8;

    // 0x141cddd9f: mov r9, rdi
    r9 = v3780;

    // 0x141cddda2: xor r9, rsi
    r9 = t9;

    // 0x141cddda5: imul r9, rsi
    r9 = t10;

    // 0x141cddda9: mov rdx, r9
    rdx = v3874;

    // 0x141cdddac: shr rdx, 0x3c
    rdx = t11;

    // 0x141cdddb0: mov r10, r9
    r10 = v3874;

    // 0x141cdddb5: shr r10, cl
    r10 = t12;

    // 0x141cdddb8: mov ecx, edx
    rcx = t13;

    // 0x141cdddba: shr r10, cl
    r10 = t14;

    // 0x141cdddbd: xor r10, r9
    r10 = t15;

    // 0x141cdddc0: imul r10, rsi
    r10 = t16;

    // 0x141cdddc4: xor r10, r8
    r10 = t17;

    // 0x141cdddd1: xor rcx, r10
    rcx = t18;

    // 0x141cdddd4: mov r11, rcx
    r11 = v3928;

    // 0x141cddde9: mov r9, rdi
    r9 = v3780;

    // 0x141cdddec: xor r9, rsi
    r9 = t19;

    // 0x141cdddef: imul r9, rsi
    r9 = t20;

    // 0x141cdddf3: mov rdx, r9
    rdx = v3959;

    // 0x141cdddf6: shr rdx, 0x3c
    rdx = t21;

    // 0x141cdddfa: mov r10, r9
    r10 = v3959;

    // 0x141cdddff: shr r10, cl
    r10 = t22;

    // 0x141cdde02: mov ecx, edx
    rcx = t23;

    // 0x141cdde04: shr r10, cl
    r10 = t24;

    // 0x141cdde07: xor r10, r9
    r10 = t25;

    // 0x141cdde0a: imul r10, rsi
    r10 = t26;

    // 0x141cdde0e: xor r10, r8
    r10 = t27;

    // 0x141cdde1b: xor rdx, r10
    rdx = t28;

    // 0x141cdde3a: sub r13, r14
    r13 = v4051;

    // 0x141cdde3d: imul r13, rcx
    r13 = v4053;

    // 0x141cdde41: mov rcx, r11
    rcx = v3935;

    // 0x141cdde44: or rcx, rdx
    rcx = t29;

    // 0x141cdde47: sete sil
    rsi = t30;

    // 0x141cdde55: mov r10, rdi
    r10 = v3780;

    // 0x141cdde58: xor r10, r9
    r10 = t31;

    // 0x141cdde5b: imul r10, r9
    r10 = t32;

    // 0x141cdde5f: mov rdx, r10
    rdx = v4087;

    // 0x141cdde62: shr rdx, 0x3c
    rdx = t33;

    // 0x141cdde66: mov r11, r10
    r11 = v4087;

    // 0x141cdde6b: shr r11, cl
    r11 = t34;

    // 0x141cdde6e: mov ecx, edx
    rcx = t35;

    // 0x141cdde70: shr r11, cl
    r11 = t36;

    // 0x141cdde73: xor r11, r10
    r11 = t37;

    // 0x141cdde76: imul r11, r9
    r11 = t38;

    // 0x141cdde7a: and bl, sil
    rbx = t39;

    // 0x141cdde7d: xor r11, r8
    r11 = t40;

    // 0x141cdde8a: xor rcx, r11
    rcx = t41;

    // 0x141cdde9a: sete dl
    rdx = t42;

    // 0x141cdde9d: movzx ecx, bl
    rcx = t43;

    // 0x141cddea0: and edx, ecx
    rdx = t44;

    // 0x141cddea2: mov r10, rdx
    r10 = v4175;

    // 0x141cddeb4: xor rdi, rsi
    rdi = t45;

    // 0x141cddeb7: imul rdi, rsi
    rdi = t46;

    // 0x141cddebb: mov rdx, rdi
    rdx = v4204;

    // 0x141cddebe: shr rdx, 0x3c
    rdx = t47;

    // 0x141cddec2: mov r9, rdi
    r9 = v4204;

    // 0x141cddec7: shr r9, cl
    r9 = t48;

    // 0x141cddeca: mov ecx, edx
    rcx = t49;

    // 0x141cddecc: shr r9, cl
    r9 = t50;

    // 0x141cddecf: xor r9, rdi
    r9 = t51;

    // 0x141cdded2: imul r9, rsi
    r9 = t52;

    // 0x141cdded6: xor r9, r8
    r9 = t53;

    // 0x141cddee1: mov rax, r9
    rax = v4249;

    // 0x141cddee4: sub rax, r14
    rax = v4267;

    // 0x141cddee7: sub rax, r13
    rax = t54;

    // 0x141cddef4: add rcx, rax
    rcx = t55;

    // 0x141cddef7: imul rcx, r10
    rcx = t56;

    // 0x141cddf26: lea rax, [r13 + rcx]
    rax = t57;

    // 0x141cddf35: add rax, r14
    rax = v4343;

    // 0x141cddf42: sub rbp, rax
    rbp = t58;

    // 0x141cddf45: mov r10, qword ptr [r12 + 0x198]
    r10 = v2729;

    // 0x141cddf57: mov rbx, r10
    rbx = v4385;

    // 0x141cddf61: mov rdx, rbx
    rdx = v4398;

    // 0x141cddf6b: mov rsi, r15
    rsi = v2831;

    // 0x141cddf7a: mov r9, rbx
    r9 = v4398;

    // 0x141cddf87: xor r9, rbx
    r9 = v4398;

    // 0x141cddf9c: mov r12, r10
    r12 = v4385;

    // 0x141cddfa6: mov rdx, r12
    rdx = v4490;

    // 0x141cddfad: mov rbx, r12
    rbx = v4490;

    // 0x141cddfbe: xor rbx, r12
    rbx = v4490;

    // 0x141cddfd2: mov r15, r10
    r15 = v4385;

    // 0x141cddfdc: mov rdx, r15
    rdx = v4556;

    // 0x141cddfe3: mov r12, r15
    r12 = v4556;

    // 0x141cddffd: mov rdx, rcx
    rdx = v4591;

    // 0x141cde008: xor r12, r15
    r12 = v4556;

    // 0x141cde03d: mov rcx, rdx
    rcx = v4598;

    // 0x141cde051: mov r15, r10
    r15 = v4385;

    // 0x141cde05b: mov rdx, r15
    rdx = v4704;

    // 0x141cde062: mov r12, r15
    r12 = v4704;

    // 0x141cde06f: xor r12, r15
    r12 = v4704;

    // 0x141cde0ac: mov r12, r10
    r12 = v4385;

    // 0x141cde0b6: mov rdx, r12
    rdx = v4806;

    // 0x141cde0bd: mov rsi, r12
    rsi = v4806;

    // 0x141cde0ca: xor rsi, r12
    rsi = v4806;

    // 0x141cde0dc: mov rcx, rsi
    rcx = v4850;

    // 0x141cde0df: sub rcx, r14
    rcx = v4868;

    // 0x141cde0e5: sub rcx, qword ptr [rsp + 8]
    rcx = t59;

    // 0x141cde0ea: sub rcx, rbp
    rcx = v4886;

    // 0x141cde0f7: add rbx, rcx
    rbx = t60;

    // 0x141cde104: mov r12, qword ptr [rsp + 0x50]
    r12 = v2986;

    // 0x141cde109: mov r15, r12
    r15 = v4914;

    // 0x141cde113: mov rdx, r15
    rdx = v4925;

    // 0x141cde11a: mov r13, r15
    r13 = v4925;

    // 0x141cde127: xor r13, r15
    r13 = v4925;

    // 0x141cde134: mov rdx, r12
    rdx = v4914;

    // 0x141cde137: mov r11, r12
    r11 = v4914;

    // 0x141cde141: mov r12, rdx
    r12 = v4978;

    // 0x141cde148: mov r15, rdx
    r15 = v4978;

    // 0x141cde15a: xor r15, rdx
    r15 = v4978;

    // 0x141cde16e: mov rdi, r11
    rdi = v4969;

    // 0x141cde178: mov rdx, rdi
    rdx = v5044;

    // 0x141cde17f: mov r12, rdi
    r12 = v5044;

    // 0x141cde199: xor r12, rdi
    r12 = v5044;

    // 0x141cde1ca: mov r13, r11
    r13 = v4969;

    // 0x141cde1cd: mov rsi, r11
    rsi = v4969;

    // 0x141cde1d7: mov rdx, r13
    rdx = v5150;

    // 0x141cde1de: mov rdi, r13
    rdi = v5150;

    // 0x141cde1f0: xor rdi, r13
    rdi = v5150;

    // 0x141cde21f: mov rdx, rsi
    rdx = v5236;

    // 0x141cde226: mov r8, rsi
    r8 = v5236;

    // 0x141cde23a: xor r8, rsi
    r8 = v5236;

    // 0x141cde244: mov rax, r8
    rax = v5289;

    // 0x141cde247: sub rax, r14
    rax = v5296;

    // 0x141cde24f: sub rax, qword ptr [rsp + 8]
    rax = t61;

    // 0x141cde254: sub rax, rbp
    rax = v5314;

    // 0x141cde257: sub rax, rbx
    rax = v5322;

    // 0x141cde264: add rcx, rax
    rcx = t62;

    // 0x141cde267: mov r13, qword ptr [rsp + 0x88]
    r13 = v2673;

    // 0x141cde26f: mov rax, qword ptr [r13]
    rax = v2710;

    // 0x141cde278: add r14, rax
    r14 = v5350;

    // 0x141cde27b: add r14, qword ptr [rsp + 0x20]
    r14 = t63;

    // 0x141cde280: add r14, rbp
    r14 = v5371;

    // 0x141cde283: add r14, rbx
    r14 = v5379;

    // 0x141cde290: add rax, r14
    rax = t64;

    // 0x141cde293: mov rdi, r11
    rdi = v5271;

    // 0x141cde29f: add rax, rcx
    rax = v5397;

    // 0x141cde2a2: mov rsi, rax
    rsi = v5422;

    // 0x141cde2aa: mov rax, qword ptr [r13 + 8]
    rax = v2048;

    // 0x141cde2ae: sub rax, r10
    rax = t65;

    // 0x141cde2b1: or rdi, r9
    rdi = v4788;

    // 0x141cde2b4: mov rcx, qword ptr [rsp + 0x58]
    rcx = v4033;

    // 0x141cde2b9: mov r9, qword ptr [rsp + 0x30]
    r9 = v4665;

    // 0x141cde2be: or rcx, r9
    rcx = v5460;

    // 0x141cde2c1: or rcx, qword ptr [rsp + 0x60]
    rcx = v5464;

    // 0x141cde2c6: or rcx, qword ptr [rsp + 0x38]
    rcx = v5471;

    // 0x141cde2cb: or rcx, rdi
    rcx = v5478;

    // 0x141cde2ce: mov rdx, qword ptr [rsp + 0x28]
    rdx = v4175;

    // 0x141cde2d3: or rcx, rdx
    rcx = t66;

    // 0x141cde2d6: imul rcx, rax
    rcx = t67;

    // 0x141cde2da: mov rax, qword ptr [r13 + 0xc0]
    rax = v2390;

    // 0x141cde2e6: mov rbx, qword ptr [r13 + 0xf0]
    rbx = v2406;

    // 0x141cde2f2: mov rax, qword ptr [r13 + 0x170]
    rax = v2049;

    // 0x141cde302: add rcx, r10
    rcx = t68;

    // 0x141cde309: mov r12, qword ptr [rsp + 0x80]
    r12 = v2831;

    // 0x141cde32b: or r14, r9
    r14 = v5462;

    // 0x141cde32e: or r14, rdx
    r14 = v5492;

    // 0x141cde331: or r14, rdi
    r14 = v5612;

    // 0x141cde33e: imul rax, r14
    rax = t69;

    // 0x141cde34c: add rdx, rax
    rdx = t70;

    // 0x141cde34f: mov rax, qword ptr [rsp + 0xc8]
    rax = v3608;

    // 0x141cde35f: imul rdx, qword ptr [r13 + 0xa8]
    rdx = t71;

    // 0x141cde377: sub rsi, rbx
    rsi = v5657;

    // 0x141cde399: mov rax, qword ptr [rsp + 0x90]
    rax = v4764;

    // 0x141cde3b5: mov rax, qword ptr [rsp + 0xa8]
    rax = v4148;

    // 0x141cde3bd: or rax, qword ptr [rsp + 0xb0]
    rax = t72;

    // 0x141cde3c8: or rax, qword ptr [rsp + 0xb8]
    rax = t73;

    // 0x141cde3d7: setne al
    rax = t74;

    // 0x141cde3f1: or al, r11b
    rax = t74;

    // 0x141cde3f4: movzx eax, al
    rax = t75;

    // 0x141cde3fa: mov rbp, qword ptr [rsp + 0x78]
    rbp = v5271;

    // 0x141cde405: add rax, qword ptr [rsp + 0x70]
    rax = v5518;

    // 0x141cde41b: imul rax, r14
    rax = t76;

    // 0x141cde429: add rcx, rax
    rcx = t77;

    // 0x141cde42c: imul rcx, qword ptr [r13 + 0x120]
    rcx = t78;

    // 0x141cde43b: or r12, rdi
    r12 = v5682;

    // 0x141cde43e: mov rax, qword ptr [rsp + 0x10]
    rax = v5531;

    // 0x141cde443: sub rax, r10
    rax = t79;

    // 0x141cde446: imul r12, rax
    r12 = v5886;

    // 0x141cde44a: add r12, r10
    r12 = t80;

    // 0x141cde454: mov rax, qword ptr [rsp + 8]
    rax = v5505;

    // 0x141cde459: mov r14, qword ptr [rsp + 0x18]
    r14 = v5350;

    // 0x141cde478: sub r10, rsi
    r10 = v5937;

    // 0x141cde488: mov rax, r9
    rax = v5955;

    // 0x141cde48b: mov r15, qword ptr [rsp + 0x60]
    r15 = v3630;

    // 0x141cde494: add rsi, rax
    rsi = v5967;

    // 0x141cde497: sub r9, rax
    r9 = v5955;

    // 0x141cde49a: mov rcx, rsi
    rcx = v5971;

    // 0x141cde4a0: mov rax, rcx
    rax = v5989;

    // 0x141cde4b3: mov r12, qword ptr [rsp + 0x58]
    r12 = v4033;

    // 0x141cde4b8: imul r10, r12
    r10 = v6009;

    // 0x141cde4cc: mov rbx, qword ptr [rsp + 0x28]
    rbx = v4175;

    // 0x141cde4d1: imul rdx, rbx
    rdx = t81;

    // 0x141cde4d8: sub rcx, rdx
    rcx = t82;

    // 0x141cde4db: add rcx, 0x6b885
    rcx = t83;

    // 0x141cde4eb: sub r9, rdx
    r9 = t84;

    // 0x141cde4ee: sub r9, rcx
    r9 = v6083;

    // 0x141cde4f1: add rcx, rdx
    rcx = v6043;

    // 0x141cde4f4: mov r11, qword ptr [rsp + 0x48]
    r11 = v4788;

    // 0x141cde4fd: sub rax, rcx
    rax = t85;

    // 0x141cde500: sub rax, r9
    rax = v6113;

    // 0x141cde50d: add rax, rdx
    rax = t86;

    // 0x141cde510: add rsi, rdi
    rsi = v5921;

    // 0x141cde516: add rsi, rcx
    rsi = t87;

    // 0x141cde519: add rsi, r9
    rsi = v6155;

    // 0x141cde526: add rcx, rsi
    rcx = t88;

    // 0x141cde52d: add rcx, rax
    rcx = v6173;

    // 0x141cde546: mov rcx, r15
    rcx = v5965;

    // 0x141cde557: sub rdx, rcx
    rdx = v6220;

    // 0x141cde55a: imul rdx, r12
    rdx = v6222;

    // 0x141cde55e: sub rax, rcx
    rax = v6206;

    // 0x141cde561: add rcx, rdx
    rcx = v6230;

    // 0x141cde574: imul rdx, rbx
    rdx = t89;

    // 0x141cde578: sub rax, rdx
    rax = t90;

    // 0x141cde57b: add rdx, rcx
    rdx = t91;

    // 0x141cde582: add rdx, rax
    rdx = v6280;

    // 0x141cde58f: add rax, rdx
    rax = t92;

    // 0x141cde592: neg rdx
    rdx = t93;

    // 0x141cde599: add rax, rdx
    rax = v6302;

    // 0x141cde5a3: mov rbx, qword ptr [rsp + 0xf0]
    rbx = v2964;

    // 0x141cde5ab: mov r11, r14
    r11 = v5919;

    // 0x141cde5b2: mov rax, qword ptr [rsp + 0x50]
    rax = v2986;

    // 0x141cde5d1: mov r14, qword ptr [rsp + 0x38]
    r14 = v3270;

    // 0x141cde5e4: add r10, r9
    r10 = v6375;

    // 0x141cde5e7: mov rax, r15
    rax = v5965;

    // 0x141cde5f2: add rbx, rax
    rbx = v6341;

    // 0x141cde605: imul rdx, r12
    rdx = v6413;

    // 0x141cde609: mov rcx, qword ptr [rsp + 0xe0]
    rcx = v4249;

    // 0x141cde611: sub rcx, rbx
    rcx = t94;

    // 0x141cde614: sub rcx, rdx
    rcx = t95;

    // 0x141cde617: mov r15, rcx
    r15 = v6435;

    // 0x141cde624: add rcx, r15
    rcx = t96;

    // 0x141cde62a: add rax, rdx
    rax = v6421;

    // 0x141cde630: mov r15, qword ptr [rsp + 0x28]
    r15 = v4175;

    // 0x141cde635: imul rcx, r15
    rcx = t97;

    // 0x141cde63c: sub rdi, rcx
    rdi = t98;

    // 0x141cde63f: mov rbx, qword ptr [rsp + 0x48]
    rbx = v4788;

    // 0x141cde648: sub r8, rcx
    r8 = t99;

    // 0x141cde64b: sub r8, rdi
    r8 = v6507;

    // 0x141cde658: add rdx, r8
    rdx = t100;

    // 0x141cde65e: add rax, rcx
    rax = t101;

    // 0x141cde661: add rax, rdi
    rax = v6541;

    // 0x141cde66e: add rcx, rax
    rcx = t102;

    // 0x141cde675: add rcx, rdx
    rcx = v6559;

    // 0x141cde689: mov rdx, qword ptr [rsp + 0xe8]
    rdx = v3705;

    // 0x141cde694: imul rax, r12
    rax = v6594;

    // 0x141cde698: mov rcx, qword ptr [rsp + 0xc0]
    rcx = v4850;

    // 0x141cde6a6: mov rdi, rcx
    rdi = v6616;

    // 0x141cde6cd: add rax, rcx
    rax = v6654;

    // 0x141cde6d7: sub r9, r10
    r9 = v6371;

    // 0x141cde6e4: add rax, r9
    rax = v6693;

    // 0x141cde6e7: imul rax, r12
    rax = v6695;

    // 0x141cde6fb: imul rcx, r15
    rcx = t103;

    // 0x141cde6ff: sub r9, rcx
    r9 = t104;

    // 0x141cde70c: add rdx, r9
    rdx = t105;

    // 0x141cde715: sub r9, rdx
    r9 = v6729;

    // 0x141cde722: add rsi, r9
    rsi = t106;

    // 0x141cde733: mov r8, r14
    r8 = v6369;

    // 0x141cde73a: sub r9, rsi
    r9 = v6751;

    // 0x141cde73d: add r9, rdi
    r9 = t107;

    // 0x141cde744: add r8, qword ptr [rsp + 8]
    r8 = v5505;

    // 0x141cde749: add r8, r10
    r8 = v6801;

    // 0x141cde74f: add r8, rcx
    r8 = t108;

    // 0x141cde752: add r8, rdx
    r8 = v6825;

    // 0x141cde755: add r8, rsi
    r8 = v6833;

    // 0x141cde758: add r8, r9
    r8 = v6841;

    // 0x141cde765: add rax, r8
    rax = t109;

    // 0x141cde768: add rax, qword ptr [rsp + 0x20]
    rax = t110;

    // 0x141cde76d: mov r12, r13
    r12 = v5348;

    // 0x141cde777: pop rbp
    rbp = v2057;

    // 0x1418a2372: mov rbp, rsp
    rbp = v6890;

    // 0x1418a237c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1418a2384: mov rdi, qword ptr [r12 + 0x120]
    rdi = v5862;

    // 0x1418a2393: mov r15, qword ptr [r12 + 0x1b0]
    r15 = v6666;

    // 0x1418a23a5: mov rax, rcx
    rax = v6912;

    // 0x1418a23a8: and rax, r10
    rax = t111;

    // 0x1418a23ab: lea rdx, [rcx + 0x30]
    rdx = t112;

    // 0x1418a23af: and rdx, r10
    rdx = t113;

    // 0x1418a23b2: mov r13, rcx
    r13 = v6912;

    // 0x1418a23b5: shr r13, 0x25
    r13 = t114;

    // 0x1418a23bc: mov esi, r13d
    rsi = t115;

    // 0x1418a23bf: adc esi, 0
    rsi = t116;

    // 0x1418a23c2: shl rsi, 0x25
    rsi = t117;

    // 0x1418a23c6: or rsi, rdx
    rsi = t118;

    // 0x1418a23d6: seta dl
    rdx = t119;

    // 0x1418a240c: mov rdx, r9
    rdx = v7047;

    // 0x1418a240f: sub rdx, rsi
    rdx = t120;

    // 0x1418a2433: imul rdx, rdi
    rdx = t121;

    // 0x1418a243e: mov r11, rdx
    r11 = v7093;

    // 0x1418a2441: shr r11, 0x25
    r11 = t122;

    // 0x1418a2445: add rdx, 0x14
    rdx = t123;

    // 0x1418a2449: and rdx, r10
    rdx = t124;

    // 0x1418a2450: adc r11d, 0
    r11 = t125;

    // 0x1418a2454: shl r11, 0x25
    r11 = t126;

    // 0x1418a2458: or r11, rdx
    r11 = t127;

    // 0x1418a245b: mov rdx, r9
    rdx = v7047;

    // 0x1418a245e: sub rdx, r11
    rdx = t128;

    // 0x1418a2469: add rcx, 0x38
    rcx = t129;

    // 0x1418a246d: and rcx, r10
    rcx = t130;

    // 0x1418a2474: adc r13d, 0
    r13 = t131;

    // 0x1418a2478: shl r13, 0x25
    r13 = t132;

    // 0x1418a247c: or r13, rcx
    r13 = t133;

    // 0x1418a248c: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1418a2494: mov rcx, r9
    rcx = v7047;

    // 0x1418a249a: mov rdx, rcx
    rdx = v7247;

    // 0x1418a24b4: add r14, r8
    r14 = v7279;

    // 0x1418a24e9: add r8, rdx
    r8 = v7337;

    // 0x1418a24f3: mov rcx, r9
    rcx = v7047;

    // 0x1418a24f6: sub rcx, r13
    rcx = t134;

    // 0x1418a2501: mov rcx, qword ptr [r12 + 0xa8]
    rcx = v5651;

    // 0x1418a251a: imul r8, rcx
    r8 = t135;

    // 0x1418a2525: mov rdx, r8
    rdx = v7415;

    // 0x1418a2528: shr rdx, 0x25
    rdx = t136;

    // 0x1418a252c: lea rcx, [r8 + 8]
    rcx = t137;

    // 0x1418a2530: and rcx, r10
    rcx = t138;

    // 0x1418a2537: adc edx, 0
    rdx = t139;

    // 0x1418a253a: shl rdx, 0x25
    rdx = t140;

    // 0x1418a253e: or rdx, rcx
    rdx = t141;

    // 0x1418a2548: sub r9, rdx
    r9 = t142;

    // 0x1418a2574: mov rdi, rax
    rdi = v7535;

    // 0x1418a2577: mov r14, qword ptr [r12 + 0x1a8]
    r14 = v6571;

    // 0x1418a258d: mov r12, r14
    r12 = v7545;

    // 0x1418a2590: xor r12, r10
    r12 = t143;

    // 0x1418a2593: imul r12, r10
    r12 = t144;

    // 0x1418a2597: mov rdx, r12
    rdx = v7569;

    // 0x1418a259a: shr rdx, 0x3c
    rdx = t145;

    // 0x1418a25a5: mov r15, r12
    r15 = v7569;

    // 0x1418a25aa: shr r15, cl
    r15 = t146;

    // 0x1418a25ad: mov ecx, edx
    rcx = t147;

    // 0x1418a25af: shr r15, cl
    r15 = t148;

    // 0x1418a25c6: mov rdx, r14
    rdx = v7545;

    // 0x1418a25c9: xor rdx, r9
    rdx = t149;

    // 0x1418a25cc: imul rdx, r9
    rdx = t150;

    // 0x1418a25d0: mov r8, rdx
    r8 = v7650;

    // 0x1418a25d3: shr r8, 0x3c
    r8 = t151;

    // 0x1418a25d7: mov rdi, rdx
    rdi = v7650;

    // 0x1418a25dc: shr rdi, cl
    rdi = t152;

    // 0x1418a25df: mov ecx, r8d
    rcx = t153;

    // 0x1418a25e2: shr rdi, cl
    rdi = t154;

    // 0x1418a25e5: xor r15, r12
    r15 = t155;

    // 0x1418a25e8: imul r15, r10
    r15 = t156;

    // 0x1418a25ec: xor rdi, rdx
    rdi = t157;

    // 0x1418a25ef: imul rdi, r9
    rdi = t158;

    // 0x1418a25fd: mov r8, r14
    r8 = v7545;

    // 0x1418a2600: xor r8, r10
    r8 = t159;

    // 0x1418a2603: imul r8, r10
    r8 = t160;

    // 0x1418a2607: mov rdx, r8
    rdx = v7717;

    // 0x1418a260a: shr rdx, 0x3c
    rdx = t161;

    // 0x1418a260e: mov r9, r8
    r9 = v7717;

    // 0x1418a2613: shr r9, cl
    r9 = t162;

    // 0x1418a2616: mov ecx, edx
    rcx = t163;

    // 0x1418a2618: shr r9, cl
    r9 = t164;

    // 0x1418a261b: xor r9, r8
    r9 = t165;

    // 0x1418a261e: imul r9, r10
    r9 = t166;

    // 0x1418a2622: xor rdi, r15
    rdi = t167;

    // 0x1418a2636: add rcx, rdi
    rcx = t168;

    // 0x1418a263d: xor r9, r15
    r9 = t169;

    // 0x1418a264c: xor r12, r9
    r12 = t170;

    // 0x1418a264f: setne cl
    rcx = t171;

    // 0x1418a2663: mov rdx, r14
    rdx = v7545;

    // 0x1418a2666: xor rdx, rdi
    rdx = t172;

    // 0x1418a2669: imul rdx, rdi
    rdx = t173;

    // 0x1418a266d: mov r8, rdx
    r8 = v7848;

    // 0x1418a2670: shr r8, 0x3c
    r8 = t174;

    // 0x1418a2674: mov r9, rdx
    r9 = v7848;

    // 0x1418a2679: shr r9, cl
    r9 = t175;

    // 0x1418a267c: mov ecx, r8d
    rcx = t176;

    // 0x1418a267f: shr r9, cl
    r9 = t177;

    // 0x1418a2682: mov rcx, qword ptr [rbp - 0x70]
    rcx = v6875;

    // 0x1418a2686: mov r8, qword ptr [rcx]
    r8 = v5430;

    // 0x1418a268d: mov r8, qword ptr [rcx + 8]
    r8 = v5555;

    // 0x1418a2695: mov r8, qword ptr [rcx + 0x30]
    r8 = v2050;

    // 0x1418a269d: mov r8, qword ptr [rcx + 0xe8]
    r8 = v2051;

    // 0x1418a26a8: mov r8, qword ptr [rcx + 0xf0]
    r8 = v5827;

    // 0x1418a26b3: mov r8, qword ptr [rcx + 0x170]
    r8 = v5898;

    // 0x1418a26c1: mov r8, qword ptr [rcx + 0x198]
    r8 = v6185;

    // 0x1418a26cf: mov r10, qword ptr [rcx + 0x1a0]
    r10 = v6322;

    // 0x1418a26d6: mov rcx, qword ptr [rbp - 0x40]
    rcx = v7059;

    // 0x1418a26dd: xor r9, rdx
    r9 = t178;

    // 0x1418a26e0: imul r9, rdi
    r9 = t179;

    // 0x1418a26e4: xor r9, r15
    r9 = t180;

    // 0x1418a26f3: xor rsi, r9
    rsi = t181;

    // 0x1418a26f6: setne cl
    rcx = t182;

    // 0x1418a2700: or rsi, r12
    rsi = t183;

    // 0x1418a270d: xor r14, rdi
    r14 = t184;

    // 0x1418a2710: imul r14, rdi
    r14 = t185;

    // 0x1418a2714: mov rdx, r14
    rdx = v8049;

    // 0x1418a2717: shr rdx, 0x3c
    rdx = t186;

    // 0x1418a271b: mov r8, r14
    r8 = v8049;

    // 0x1418a2720: shr r8, cl
    r8 = t187;

    // 0x1418a2723: mov ecx, edx
    rcx = t188;

    // 0x1418a2725: shr r8, cl
    r8 = t189;

    // 0x1418a2728: xor r8, r14
    r8 = t190;

    // 0x1418a272b: imul r8, rdi
    r8 = t191;

    // 0x1418a272f: xor r8, r15
    r8 = t192;

    // 0x1418a273e: xor rcx, r8
    rcx = t193;

    // 0x1418a2741: setne dl
    rdx = t194;

    // 0x1418a274d: or rcx, rsi
    rcx = t195;

    // 0x1418a2750: sete bl
    rbx = t196;

    // 0x1418a275d: mov rsi, r10
    rsi = v7975;

    // 0x1418a2760: mov r15, r10
    r15 = v7975;

    // 0x1418a2763: xor r15, r14
    r15 = t197;

    // 0x1418a2766: imul r15, r14
    r15 = t198;

    // 0x1418a276a: mov rdx, r15
    rdx = v8159;

    // 0x1418a276d: shr rdx, 0x3c
    rdx = t199;

    // 0x1418a2771: mov r10, r15
    r10 = v8159;

    // 0x1418a2776: shr r10, cl
    r10 = t200;

    // 0x1418a2779: mov ecx, edx
    rcx = t201;

    // 0x1418a277b: shr r10, cl
    r10 = t202;

    // 0x1418a277e: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7173;

    // 0x1418a2797: mov r8, rsi
    r8 = v8148;

    // 0x1418a279a: mov r12, rsi
    r12 = v8148;

    // 0x1418a279d: xor r8, rdi
    r8 = t203;

    // 0x1418a27a0: imul r8, rdi
    r8 = t204;

    // 0x1418a27a4: mov rdx, r8
    rdx = v8221;

    // 0x1418a27a7: shr rdx, 0x3c
    rdx = t205;

    // 0x1418a27ab: mov rsi, r8
    rsi = v8221;

    // 0x1418a27b0: shr rsi, cl
    rsi = t206;

    // 0x1418a27b3: mov ecx, edx
    rcx = t207;

    // 0x1418a27b5: shr rsi, cl
    rsi = t208;

    // 0x1418a27b8: xor r10, r15
    r10 = t209;

    // 0x1418a27bb: imul r10, r14
    r10 = t210;

    // 0x1418a27bf: xor rsi, r8
    rsi = t211;

    // 0x1418a27c2: imul rsi, rdi
    rsi = t212;

    // 0x1418a27c6: xor r10, rsi
    r10 = t213;

    // 0x1418a27d3: mov r8, r12
    r8 = v8212;

    // 0x1418a27d6: xor r8, rdi
    r8 = t214;

    // 0x1418a27d9: imul r8, rdi
    r8 = t215;

    // 0x1418a27dd: mov rdx, r8
    rdx = v8295;

    // 0x1418a27e0: shr rdx, 0x3c
    rdx = t216;

    // 0x1418a27e4: mov r9, r8
    r9 = v8295;

    // 0x1418a27e9: shr r9, cl
    r9 = t217;

    // 0x1418a27ec: mov ecx, edx
    rcx = t218;

    // 0x1418a27ee: shr r9, cl
    r9 = t219;

    // 0x1418a27fb: xor rcx, r10
    rcx = t220;

    // 0x1418a27fe: mov r14, rcx
    r14 = v8331;

    // 0x1418a2808: xor r9, r8
    r9 = t221;

    // 0x1418a280b: imul r9, rdi
    r9 = t222;

    // 0x1418a280f: xor r9, rsi
    r9 = t223;

    // 0x1418a281e: xor r10, r9
    r10 = t224;

    // 0x1418a2821: sete cl
    rcx = t225;

    // 0x1418a2835: mov r8, r12
    r8 = v8212;

    // 0x1418a2838: xor r8, rdi
    r8 = t226;

    // 0x1418a283b: imul r8, rdi
    r8 = t227;

    // 0x1418a283f: mov rdx, r8
    rdx = v8409;

    // 0x1418a2842: shr rdx, 0x3c
    rdx = t228;

    // 0x1418a2846: mov r9, r8
    r9 = v8409;

    // 0x1418a284b: shr r9, cl
    r9 = t229;

    // 0x1418a284e: mov ecx, edx
    rcx = t230;

    // 0x1418a2850: shr r9, cl
    r9 = t231;

    // 0x1418a2853: xor r9, r8
    r9 = t232;

    // 0x1418a2856: imul r9, rdi
    r9 = t233;

    // 0x1418a285a: xor r9, rsi
    r9 = t234;

    // 0x1418a2867: xor rcx, r9
    rcx = t235;

    // 0x1418a2871: or r10, r14
    r10 = t236;

    // 0x1418a2876: or r10, rcx
    r10 = t237;

    // 0x1418a2879: setne al
    rax = t238;

    // 0x1418a287c: and ebx, eax
    rbx = t239;

    // 0x1418a2885: mov r14, qword ptr [rbp - 0x38]
    r14 = v7782;

    // 0x1418a2889: imul r14, rbx
    r14 = t240;

    // 0x1418a2899: mov r15, qword ptr [rbp - 0x48]
    r15 = v6927;

    // 0x1418a28a3: mov rax, qword ptr [rbp - 0x20]
    rax = v7385;

    // 0x1418a28b5: mov r10, qword ptr [rbp - 0x68]
    r10 = v7936;

    // 0x1418a28b9: mov r8, r10
    r8 = v8565;

    // 0x1418a28bc: xor r8, rsi
    r8 = v8563;

    // 0x1418a28c3: mov rdx, r8
    rdx = v8576;

    // 0x1418a28d1: mov rdi, r8
    rdi = v8576;

    // 0x1418a28ef: mov r9, r10
    r9 = v8565;

    // 0x1418a28f2: xor r9, r8
    r9 = v8637;

    // 0x1418a28f9: mov rdx, r9
    rdx = v8648;

    // 0x1418a2900: mov rsi, r9
    rsi = v8648;

    // 0x1418a292e: mov r8, r10
    r8 = v8565;

    // 0x1418a2931: mov r11, r10
    r11 = v8565;

    // 0x1418a2934: xor r8, rdi
    r8 = v8708;

    // 0x1418a293b: mov rdx, r8
    rdx = v8721;

    // 0x1418a2942: mov r10, r8
    r10 = v8721;

    // 0x1418a297c: mov r13, r14
    r13 = v8525;

    // 0x1418a297f: sub rdi, r14
    rdi = t241;

    // 0x1418a2982: imul rdi, rdx
    rdi = v8807;

    // 0x1418a2997: mov r10, r11
    r10 = v8712;

    // 0x1418a299a: mov r14, r11
    r14 = v8712;

    // 0x1418a299d: xor r10, r9
    r10 = v8828;

    // 0x1418a29a4: mov rdx, r10
    rdx = v8841;

    // 0x1418a29ab: mov r11, r10
    r11 = v8841;

    // 0x1418a29d7: mov r10, rdx
    r10 = v8916;

    // 0x1418a29e7: mov r9, r14
    r9 = v8832;

    // 0x1418a29ea: xor r9, r8
    r9 = v8922;

    // 0x1418a29f1: mov rdx, r9
    rdx = v8933;

    // 0x1418a29f8: mov r11, r9
    r11 = v8933;

    // 0x1418a2a1d: add rdi, r13
    rdi = t242;

    // 0x1418a2a20: mov rax, r11
    rax = v8995;

    // 0x1418a2a23: sub rax, rdi
    rax = t243;

    // 0x1418a2a30: add rcx, rax
    rcx = t244;

    // 0x1418a2a37: mov r10, rcx
    r10 = v9041;

    // 0x1418a2a44: mov r14, qword ptr [rbp - 0x60]
    r14 = v7910;

    // 0x1418a2a48: mov r9, r14
    r9 = v9049;

    // 0x1418a2a4b: xor r9, r8
    r9 = t245;

    // 0x1418a2a4e: imul r9, r8
    r9 = t246;

    // 0x1418a2a52: mov rdx, r9
    rdx = v9060;

    // 0x1418a2a55: shr rdx, 0x3c
    rdx = t247;

    // 0x1418a2a60: mov rsi, r9
    rsi = v9060;

    // 0x1418a2a65: shr rsi, cl
    rsi = t248;

    // 0x1418a2a68: mov ecx, edx
    rcx = t249;

    // 0x1418a2a6a: shr rsi, cl
    rsi = t250;

    // 0x1418a2a6d: add r10, rdi
    r10 = v9013;

    // 0x1418a2a70: mov r11, r10
    r11 = v9111;

    // 0x1418a2a7d: mov rbx, r14
    rbx = v9049;

    // 0x1418a2a80: xor rbx, r10
    rbx = t251;

    // 0x1418a2a83: imul rbx, r10
    rbx = t252;

    // 0x1418a2a87: mov rdx, rbx
    rdx = v9132;

    // 0x1418a2a8a: shr rdx, 0x3c
    rdx = t253;

    // 0x1418a2a8e: mov rdi, rbx
    rdi = v9132;

    // 0x1418a2a93: shr rdi, cl
    rdi = t254;

    // 0x1418a2a96: mov ecx, edx
    rcx = t255;

    // 0x1418a2a98: shr rdi, cl
    rdi = t256;

    // 0x1418a2a9b: xor rsi, r9
    rsi = t257;

    // 0x1418a2a9e: imul rsi, r8
    rsi = t258;

    // 0x1418a2aa2: xor rdi, rbx
    rdi = t259;

    // 0x1418a2aa5: imul rdi, r10
    rdi = t260;

    // 0x1418a2aa9: xor rsi, rdi
    rsi = t261;

    // 0x1418a2ab6: mov r9, r14
    r9 = v9049;

    // 0x1418a2ab9: xor r9, r8
    r9 = t262;

    // 0x1418a2abc: imul r9, r8
    r9 = t263;

    // 0x1418a2ac0: mov rdx, r9
    rdx = v9206;

    // 0x1418a2ac3: shr rdx, 0x3c
    rdx = t264;

    // 0x1418a2ac7: mov r10, r9
    r10 = v9206;

    // 0x1418a2acc: shr r10, cl
    r10 = t265;

    // 0x1418a2acf: mov ecx, edx
    rcx = t266;

    // 0x1418a2ad1: shr r10, cl
    r10 = t267;

    // 0x1418a2ade: xor rcx, rsi
    rcx = t268;

    // 0x1418a2ae1: xor r10, r9
    r10 = t269;

    // 0x1418a2ae4: imul r10, r8
    r10 = t270;

    // 0x1418a2ae8: xor r10, rdi
    r10 = t271;

    // 0x1418a2af5: xor rdx, r10
    rdx = t272;

    // 0x1418a2af8: mov r8, rdx
    r8 = v9269;

    // 0x1418a2afb: mov rsi, r15
    rsi = v8538;

    // 0x1418a2b08: mov r10b, byte ptr [rbp - 0x18]
    r10 = t273;

    // 0x1418a2b19: sub rsi, r11
    rsi = t274;

    // 0x1418a2b1c: mov r15, r11
    r15 = v9119;

    // 0x1418a2b26: imul rsi, rdx
    rsi = v9306;

    // 0x1418a2b2a: mov r13, rsi
    r13 = v9329;

    // 0x1418a2b31: or r8, rcx
    r8 = t275;

    // 0x1418a2b3b: sete bl
    rbx = t276;

    // 0x1418a2b48: mov r8, r14
    r8 = v9049;

    // 0x1418a2b4b: xor r8, rsi
    r8 = t277;

    // 0x1418a2b4e: imul r8, rsi
    r8 = t278;

    // 0x1418a2b52: mov rdx, r8
    rdx = v9377;

    // 0x1418a2b55: shr rdx, 0x3c
    rdx = t279;

    // 0x1418a2b59: mov r9, r8
    r9 = v9377;

    // 0x1418a2b5e: shr r9, cl
    r9 = t280;

    // 0x1418a2b61: mov ecx, edx
    rcx = t281;

    // 0x1418a2b63: shr r9, cl
    r9 = t282;

    // 0x1418a2b66: xor r9, r8
    r9 = t283;

    // 0x1418a2b69: imul r9, rsi
    r9 = t284;

    // 0x1418a2b6d: and bl, r10b
    rbx = t285;

    // 0x1418a2b70: xor r9, rdi
    r9 = t286;

    // 0x1418a2b7f: xor rdx, r9
    rdx = t287;

    // 0x1418a2b89: sete cl
    rcx = t288;

    // 0x1418a2b8c: mov r9, rcx
    r9 = v9463;

    // 0x1418a2b99: mov r8, r14
    r8 = v9049;

    // 0x1418a2b9c: xor r8, rsi
    r8 = t289;

    // 0x1418a2b9f: imul r8, rsi
    r8 = t290;

    // 0x1418a2ba3: mov rdx, r8
    rdx = v9478;

    // 0x1418a2ba6: shr rdx, 0x3c
    rdx = t291;

    // 0x1418a2baa: mov r11, r8
    r11 = v9478;

    // 0x1418a2baf: shr r11, cl
    r11 = t292;

    // 0x1418a2bb2: mov ecx, edx
    rcx = t293;

    // 0x1418a2bb4: shr r11, cl
    r11 = t294;

    // 0x1418a2bb7: movzx eax, bl
    rax = t295;

    // 0x1418a2bba: and r9d, eax
    r9 = t296;

    // 0x1418a2bbd: mov r10, r9
    r10 = v9517;

    // 0x1418a2bc4: xor r11, r8
    r11 = t297;

    // 0x1418a2bc7: imul r11, rsi
    r11 = t298;

    // 0x1418a2bcb: xor r11, rdi
    r11 = t299;

    // 0x1418a2bd5: mov rax, r11
    rax = v9548;

    // 0x1418a2bd8: sub rax, r15
    rax = t300;

    // 0x1418a2bdb: mov r14, r15
    r14 = v9314;

    // 0x1418a2be2: sub rax, r13
    rax = t301;

    // 0x1418a2bef: add r13, rax
    r13 = t302;

    // 0x1418a2bfc: mov r11, r12
    r11 = v8212;

    // 0x1418a2bff: mov r8, r12
    r8 = v8212;

    // 0x1418a2c02: xor r8, rdi
    r8 = t303;

    // 0x1418a2c05: imul r8, rdi
    r8 = t304;

    // 0x1418a2c09: mov rdx, r8
    rdx = v9620;

    // 0x1418a2c0c: shr rdx, 0x3c
    rdx = t305;

    // 0x1418a2c10: mov r15, qword ptr [rbp - 0x48]
    r15 = v6927;

    // 0x1418a2c1b: mov rsi, r8
    rsi = v9620;

    // 0x1418a2c20: shr rsi, cl
    rsi = t306;

    // 0x1418a2c23: mov ecx, edx
    rcx = t307;

    // 0x1418a2c25: shr rsi, cl
    rsi = t308;

    // 0x1418a2c28: xor rsi, r8
    rsi = t309;

    // 0x1418a2c2b: imul rsi, rdi
    rsi = t310;

    // 0x1418a2c39: mov r8, r12
    r8 = v8212;

    // 0x1418a2c3c: xor r8, rdi
    r8 = t311;

    // 0x1418a2c3f: imul r8, rdi
    r8 = t312;

    // 0x1418a2c43: mov rdx, r8
    rdx = v9695;

    // 0x1418a2c46: shr rdx, 0x3c
    rdx = t313;

    // 0x1418a2c4a: mov r9, r8
    r9 = v9695;

    // 0x1418a2c4f: shr r9, cl
    r9 = t314;

    // 0x1418a2c52: mov ecx, edx
    rcx = t315;

    // 0x1418a2c54: shr r9, cl
    r9 = t316;

    // 0x1418a2c57: xor r9, r8
    r9 = t317;

    // 0x1418a2c5a: imul r9, rdi
    r9 = t318;

    // 0x1418a2c5e: xor rsi, r9
    rsi = t319;

    // 0x1418a2c6b: xor r8, rsi
    r8 = t320;

    // 0x1418a2c78: mov rdi, r12
    rdi = v8212;

    // 0x1418a2c7b: xor rdi, rsi
    rdi = t321;

    // 0x1418a2c7e: imul rdi, rsi
    rdi = t322;

    // 0x1418a2c82: mov rdx, rdi
    rdx = v9767;

    // 0x1418a2c85: shr rdx, 0x3c
    rdx = t323;

    // 0x1418a2c89: mov rbx, rdi
    rbx = v9767;

    // 0x1418a2c8e: shr rbx, cl
    rbx = t324;

    // 0x1418a2c91: mov ecx, edx
    rcx = t325;

    // 0x1418a2c93: shr rbx, cl
    rbx = t326;

    // 0x1418a2c96: xor rbx, rdi
    rbx = t327;

    // 0x1418a2c99: imul rbx, rsi
    rbx = t328;

    // 0x1418a2c9d: xor rbx, r9
    rbx = t329;

    // 0x1418a2caa: xor rcx, rbx
    rcx = t330;

    // 0x1418a2cad: imul r13, r10
    r13 = t331;

    // 0x1418a2cb1: mov r10b, byte ptr [rbp - 0x30]
    r10 = t332;

    // 0x1418a2cb5: mov edx, r10d
    rdx = t333;

    // 0x1418a2cb8: and dl, r15b
    rdx = t334;

    // 0x1418a2cbb: mov rsi, qword ptr [rbp - 0x28]
    rsi = v9329;

    // 0x1418a2cbf: add rsi, r13
    rsi = t335;

    // 0x1418a2cc2: add rsi, r14
    rsi = t336;

    // 0x1418a2ccf: sub rdi, rsi
    rdi = t337;

    // 0x1418a2cdd: or rcx, r8
    rcx = t338;

    // 0x1418a2ce0: sete bl
    rbx = t339;

    // 0x1418a2cf4: xor r12, r8
    r12 = t340;

    // 0x1418a2cf7: imul r12, r8
    r12 = t341;

    // 0x1418a2cfb: mov rdx, r12
    rdx = v9918;

    // 0x1418a2cfe: shr rdx, 0x3c
    rdx = t342;

    // 0x1418a2d02: mov r15, r12
    r15 = v9918;

    // 0x1418a2d07: shr r15, cl
    r15 = t343;

    // 0x1418a2d0a: mov ecx, edx
    rcx = t344;

    // 0x1418a2d0c: shr r15, cl
    r15 = t345;

    // 0x1418a2d0f: xor r15, r12
    r15 = t346;

    // 0x1418a2d12: imul r15, r8
    r15 = t347;

    // 0x1418a2d16: and bl, r10b
    rbx = t348;

    // 0x1418a2d19: xor r15, r9
    r15 = t349;

    // 0x1418a2d36: mov rdx, qword ptr [rbp - 0xd8]
    rdx = v7287;

    // 0x1418a2d41: sete r14b
    r14 = t350;

    // 0x1418a2d4f: xor r11, r10
    r11 = t351;

    // 0x1418a2d52: imul r11, r10
    r11 = t352;

    // 0x1418a2d56: mov r8, r11
    r8 = v10011;

    // 0x1418a2d59: shr r8, 0x3c
    r8 = t353;

    // 0x1418a2d5d: mov r12, r11
    r12 = v10011;

    // 0x1418a2d62: shr r12, cl
    r12 = t354;

    // 0x1418a2d65: mov ecx, r8d
    rcx = t355;

    // 0x1418a2d68: shr r12, cl
    r12 = t356;

    // 0x1418a2d71: xor r12, r11
    r12 = t357;

    // 0x1418a2d74: imul r12, r10
    r12 = t358;

    // 0x1418a2d78: xor r12, r9
    r12 = t359;

    // 0x1418a2d7b: mov rax, r12
    rax = v10065;

    // 0x1418a2d7e: sub rax, qword ptr [rbp - 0x80]
    rax = t360;

    // 0x1418a2d82: sub rax, qword ptr [rbp - 0x28]
    rax = t361;

    // 0x1418a2d86: sub rax, r13
    rax = t362;

    // 0x1418a2d89: sub rax, rdi
    rax = v10090;

    // 0x1418a2d96: add rcx, rax
    rcx = t363;

    // 0x1418a2d99: add rsi, qword ptr [rbp - 0x78]
    rsi = t364;

    // 0x1418a2d9d: add rsi, rdi
    rsi = v10116;

    // 0x1418a2daa: add rax, rsi
    rax = t365;

    // 0x1418a2db1: add rax, rcx
    rax = v10134;

    // 0x1418a2dc2: mov rax, qword ptr [rbp - 0x48]
    rax = v6927;

    // 0x1418a2dd1: mov rsi, r15
    rsi = v9998;

    // 0x1418a2dd7: mov rax, qword ptr [rbp - 0x50]
    rax = v7897;

    // 0x1418a2ddb: sub rax, rsi
    rax = v10202;

    // 0x1418a2de2: mov bl, byte ptr [rbp - 1]
    rbx = t366;

    // 0x1418a2de5: or bl, dil
    rbx = t366;

    // 0x1418a2de8: mov r8, qword ptr [rbp - 0x10]
    r8 = v9872;

    // 0x1418a2df1: mov r10d, ebx
    r10 = t367;

    // 0x1418a2e00: or r9, r14
    r9 = v10047;

    // 0x1418a2e03: or r9, qword ptr [rbp - 0x18]
    r9 = v9517;

    // 0x1418a2e07: imul rax, r9
    rax = t368;

    // 0x1418a2e0b: add rax, rsi
    rax = v10271;

    // 0x1418a2e12: mov rax, qword ptr [rbp - 0x60]
    rax = v7910;

    // 0x1418a2e16: sub rax, rdx
    rax = t369;

    // 0x1418a2e23: add rsi, rax
    rsi = t370;

    // 0x1418a2e33: imul rsi, r9
    rsi = t371;

    // 0x1418a2e37: add r13, rsi
    r13 = t372;

    // 0x1418a2e3a: or r14, r8
    r14 = v10223;

    // 0x1418a2e3d: mov rax, qword ptr [rbp - 0x90]
    rax = v9445;

    // 0x1418a2e44: or rax, qword ptr [rbp - 0x98]
    rax = t373;

    // 0x1418a2e4b: setne bl
    rbx = t374;

    // 0x1418a2e4e: or bl, dil
    rbx = t374;

    // 0x1418a2e51: and bl, r10b
    rbx = t375;

    // 0x1418a2e54: movzx r8d, bl
    r8 = t376;

    // 0x1418a2e58: or r8, r14
    r8 = v10370;

    // 0x1418a2e65: imul rdx, qword ptr [rbp - 0x108]
    rdx = t377;

    // 0x1418a2e6d: imul rdx, r8
    rdx = t378;

    // 0x1418a2e71: add rdx, qword ptr [rbp - 0x110]
    rdx = t379;

    // 0x1418a2e78: mov rsi, r15
    rsi = v9998;

    // 0x1418a2e9d: or r15, rsi
    r15 = v10442;

    // 0x1418a2ea0: mov rax, qword ptr [rbp - 0x58]
    rax = v7923;

    // 0x1418a2ea4: sub rax, r15
    rax = v10456;

    // 0x1418a2ea7: imul rax, r9
    rax = t380;

    // 0x1418a2eab: add rax, r15
    rax = v10466;

    // 0x1418a2ebc: mov r11, qword ptr [rbp - 0x88]
    r11 = v8212;

    // 0x1418a2ec3: imul r14, r11
    r14 = t381;

    // 0x1418a2ed1: imul r11, rsi
    r11 = t382;

    // 0x1418a2ed5: mov r15, qword ptr [rbp - 0x68]
    r15 = v7936;

    // 0x1418a2ed9: add r15, r14
    r15 = v10493;

    // 0x1418a2ede: mov rax, qword ptr [rbp - 0xa8]
    rax = v8463;

    // 0x1418a2ee5: or rax, qword ptr [rbp - 0xb0]
    rax = t383;

    // 0x1418a2ef6: mov r10, qword ptr [rbp - 0x118]
    r10 = v7356;

    // 0x1418a2f01: sete bl
    rbx = t384;

    // 0x1418a2f04: mov rax, qword ptr [rbp - 0xc0]
    rax = v8385;

    // 0x1418a2f0b: and eax, ebx
    rax = t385;

    // 0x1418a2f0d: mov rcx, qword ptr [rbp - 0xe8]
    rcx = v8020;

    // 0x1418a2f14: or rcx, qword ptr [rbp - 0xe0]
    rcx = t386;

    // 0x1418a2f1b: or rcx, qword ptr [rbp - 0xf0]
    rcx = t387;

    // 0x1418a2f22: or rcx, rax
    rcx = t388;

    // 0x1418a2f25: mov rax, qword ptr [rbp - 0x20]
    rax = v8790;

    // 0x1418a2f29: or rax, qword ptr [rbp - 0x40]
    rax = v10570;

    // 0x1418a2f31: or rcx, rax
    rcx = t389;

    // 0x1418a2f34: mov rax, r15
    rax = v10505;

    // 0x1418a2f37: imul rcx, r15
    rcx = t390;

    // 0x1418a2f3b: sub r14, rcx
    r14 = t391;

    // 0x1418a2f3e: mov rbx, qword ptr [rbp - 0xb8]
    rbx = v8195;

    // 0x1418a2f45: add rbx, r14
    rbx = v10603;

    // 0x1418a2f48: imul rbx, qword ptr [rbp - 0x38]
    rbx = v10613;

    // 0x1418a2f4d: sub rax, rcx
    rax = t392;

    // 0x1418a2f50: sub rax, rbx
    rax = t393;

    // 0x1418a2f53: mov r10, qword ptr [rbp - 0x18]
    r10 = v9517;

    // 0x1418a2f57: or r10, qword ptr [rbp - 0x10]
    r10 = v10641;

    // 0x1418a2f5b: imul rax, r10
    rax = t394;

    // 0x1418a2f5f: mov r10, qword ptr [rbp - 0xf8]
    r10 = v7962;

    // 0x1418a2f66: imul rsi, r10
    rsi = t395;

    // 0x1418a2f6a: add rsi, r14
    rsi = t396;

    // 0x1418a2f6d: add rcx, r11
    rcx = t397;

    // 0x1418a2f70: sub rsi, rbx
    rsi = t398;

    // 0x1418a2f73: add rcx, rbx
    rcx = t399;

    // 0x1418a2f76: sub rsi, rax
    rsi = t400;

    // 0x1418a2f79: add rcx, rax
    rcx = t401;

    // 0x1418a2f81: add rcx, rsi
    rcx = v10700;

    // 0x1418a2f8e: imul rsi, qword ptr [rbp - 0x150]
    rsi = t402;

    // 0x1418a2f96: imul rsi, r8
    rsi = t403;

    // 0x1418a2f9a: add rsi, qword ptr [rbp - 0x148]
    rsi = t404;

    // 0x1418a2fa1: mov rax, qword ptr [rbp - 0x100]
    rax = v7949;

    // 0x1418a2fa8: sub rax, rdi
    rax = v10738;

    // 0x1418a2fab: imul rax, r9
    rax = t405;

    // 0x1418a2faf: add rax, rdi
    rax = v10748;

    // 0x1418a2fb7: mov r8d, r10d
    r8 = t406;

    // 0x1418a2fba: and r8d, ebx
    r8 = t407;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    rdi = t408;

    // 0x1418a2fc1: and edi, ebx
    rdi = t409;

    // 0x1418a2fc3: mov r9, r10
    r9 = v10654;

    // 0x1418a2fc6: mov r15, r10
    r15 = v10654;

    // 0x1418a2fc9: shr r9, 0x1a
    r9 = t410;

    // 0x1418a2fcd: mov r10d, r9d
    r10 = t411;

    // 0x1418a2fd0: and r10d, ebx
    r10 = t412;

    // 0x1418a2fd6: adc r9d, 0
    r9 = t413;

    // 0x1418a2fda: mov r8, qword ptr [rbp - 0x130]
    r8 = v7472;

    // 0x1418a2fe1: mov r11, qword ptr [rbp - 0x128]
    r11 = v7498;

    // 0x1418a2fe8: mov r14, qword ptr [rbp - 0x120]
    r14 = v7620;

    // 0x1418a2ff3: and ebx, r9d
    rbx = t414;

    // 0x1418a2ff6: shl r9, 0x1a
    r9 = t415;

    // 0x1418a2ffa: or rdi, r9
    rdi = t416;

    // 0x1418a2ffd: shr r15, 0x34
    r15 = t417;

    // 0x1418a3004: mov r11, qword ptr [rbp - 0x70]
    r11 = v6875;

    // 0x1418a3008: mov r14, qword ptr [rbp - 0x28]
    r14 = v10146;

    // 0x1418a300f: mov r8, qword ptr [rbp - 0x50]
    r8 = v10275;

    // 0x1418a3022: mov rdx, qword ptr [rbp - 0x58]
    rdx = v10470;

    // 0x1418a3042: adc r15w, 0
    r15 = t418;

    // 0x1418a3051: and rsi, rdi
    rsi = t419;

    // 0x1418a3054: movzx ecx, r15w
    rcx = t420;

    // 0x1418a3058: shl rcx, 0x34
    rcx = t421;

    // 0x1418a305c: or rsi, rcx
    rsi = t422;

    // 0x1418a3069: mov rdx, rcx
    rdx = v11008;

    // 0x1418a306c: sub rdx, rsi
    rdx = t423;

    // 0x1418a306f: mov r10, qword ptr [rbp - 0xd0]
    r10 = v8505;

    // 0x1418a3076: imul rdx, r10
    rdx = t424;

    // 0x1418a307a: add rdx, rsi
    rdx = t425;

    // 0x1418a307d: mov r8, qword ptr [rbp - 0x78]
    r8 = v7884;

    // 0x1418a3081: mov rsi, r8
    rsi = v11034;

    // 0x1418a3084: sub rsi, rdx
    rsi = t426;

    // 0x1418a3087: add rsi, qword ptr [rbp - 0xa0]
    rsi = t427;

    // 0x1418a3098: sub rdi, rdx
    rdi = t428;

    // 0x1418a309b: mov r9, qword ptr [rbp - 0x20]
    r9 = v10572;

    // 0x1418a309f: imul rdi, r9
    rdi = v11056;

    // 0x1418a30a3: add rdx, rdi
    rdx = t429;

    // 0x1418a30a6: sub rsi, rdi
    rsi = t430;

    // 0x1418a30b3: add rdi, rsi
    rdi = t431;

    // 0x1418a30b6: mov rax, qword ptr [rbp - 0x18]
    rax = v9517;

    // 0x1418a30ba: imul rdi, rax
    rdi = t432;

    // 0x1418a30be: add rdi, rdx
    rdi = t433;

    // 0x1418a30c1: sub rcx, rdi
    rcx = t434;

    // 0x1418a30c4: mov r15, qword ptr [rbp - 0x30]
    r15 = v10047;

    // 0x1418a30cc: add rcx, rdi
    rcx = v11102;

    // 0x1418a30d6: mov rbx, qword ptr [rbp - 0x140]
    rbx = v7243;

    // 0x1418a30dd: lea rcx, [r8 + rbx]
    rcx = t435;

    // 0x1418a30e1: mov rdi, r8
    rdi = v11034;

    // 0x1418a30ee: mov rsi, rdx
    rsi = v11149;

    // 0x1418a30f1: sub rsi, rcx
    rsi = t436;

    // 0x1418a30f4: imul rsi, r10
    rsi = t437;

    // 0x1418a30f8: add rsi, rcx
    rsi = t438;

    // 0x1418a3105: sub rcx, rsi
    rcx = t439;

    // 0x1418a3108: imul rcx, r9
    rcx = v11175;

    // 0x1418a310c: add rcx, rsi
    rcx = t440;

    // 0x1418a310f: sub rdx, rcx
    rdx = t441;

    // 0x1418a311c: add rsi, rcx
    rsi = t442;

    // 0x1418a3123: add rsi, rdx
    rsi = v11205;

    // 0x1418a3137: add rcx, rdi
    rcx = t443;

    // 0x1418a313a: mov rsi, qword ptr [rbp - 0x138]
    rsi = v7762;

    // 0x1418a3141: lea rdx, [rdi + rsi]
    rdx = t444;

    // 0x1418a3145: sub r12, rsi
    r12 = t445;

    // 0x1418a3152: sub rsi, rdx
    rsi = t446;

    // 0x1418a3155: imul rsi, r9
    rsi = v11260;

    // 0x1418a3159: sub r12, rsi
    r12 = t447;

    // 0x1418a3166: add rdi, r12
    rdi = t448;

    // 0x1418a3169: add rsi, rdx
    rsi = t449;

    // 0x1418a3176: add rdx, rsi
    rdx = t450;

    // 0x1418a317d: add rdx, rdi
    rdx = v11300;

    // 0x1418a319d: add rcx, rdx
    rcx = v11238;

    // 0x1418a31b1: imul rcx, r10
    rcx = t451;

    // 0x1418a31bf: add rdx, rcx
    rdx = t452;

    // 0x1418a31c2: imul rdx, r9
    rdx = v11372;

    // 0x1418a31c6: sub rcx, rdx
    rcx = t453;

    // 0x1418a31d3: add rsi, rcx
    rsi = t454;

    // 0x1418a31d6: imul rsi, qword ptr [rbp - 0x38]
    rsi = v11394;

    // 0x1418a31db: sub rcx, rsi
    rcx = t455;

    // 0x1418a31e8: add rdi, rcx
    rdi = t456;

    // 0x1418a31eb: imul rdi, rax
    rdi = t457;

    // 0x1418a31ef: sub rcx, rdi
    rcx = t458;

    // 0x1418a31fc: add r8, rcx
    r8 = t459;

    // 0x1418a320e: imul r10, r9
    r10 = t460;

    // 0x1418a3212: sub rcx, r8
    rcx = v11428;

    // 0x1418a3215: add rcx, r9
    rcx = t461;

    // 0x1418a321c: add r10, rbx
    r10 = t462;

    // 0x1418a321f: add r10, rdx
    r10 = t463;

    // 0x1418a3222: add r10, rsi
    r10 = t464;

    // 0x1418a3225: add r10, rdi
    r10 = t465;

    // 0x1418a3228: add r10, r8
    r10 = v11500;

    // 0x1418a322b: add r10, rcx
    r10 = v11508;

    // 0x1418a3238: add rcx, r10
    rcx = t466;

    // 0x1418a323b: add rcx, r14
    rcx = t467;

    // 0x1418a323e: mov r12, r11
    r12 = v10877;

    // 0x1418a3248: pop rbp
    rbp = v6885;

    // 0x1403a06c4: mov rsp, r12
    rsp = v11542;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v10892;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v10328;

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
    r9 = v10927;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v10712;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10730;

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
    rdx = v10752;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v11576;

    // 0x14014ff7b: mov rax, rcx
    rax = v11570;

    // 0x14014ff88: mov r10, rsi
    r10 = v11704;

    // 0x14014ff8b: imul r10, r8
    r10 = t468;

    // 0x14014ff8f: mov rbx, r10
    rbx = v11712;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t469;

    // 0x14014ff96: mov rcx, r10
    rcx = v11712;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t470;

    // 0x14014ff9d: shr rbx, cl
    rbx = t471;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v11626;

    // 0x14014ffa3: xor rbx, r10
    rbx = t472;

    // 0x14014ffa6: imul rbx, r8
    rbx = t473;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t474;

    // 0x14014ffad: shl rax, 0x30
    rax = t475;

    // 0x14014ffb1: or rax, r9
    rax = t476;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t477;

    // 0x14014ffc9: neg rcx
    rcx = t478;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t479;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t480;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t481;

    // 0x14014fff8: imul rdx, rbx
    rdx = t482;

    // 0x140150003: sub r9, rdx
    r9 = t483;

    // 0x140150006: mov rdx, rax
    rdx = v11768;

    // 0x140097d90: push rbx
    rsp = 0x7fff001fef90;

    // 0x140097d91: mov r9, rdx
    r9 = v11831;

    // 0x140097d94: mov rax, rcx
    rax = v11808;

    // 0x140097da1: mov r10, rcx
    r10 = v11808;

    // 0x140097da4: imul r10, rdx
    r10 = t484;

    // 0x140097da8: mov rsi, r10
    rsi = v11889;

    // 0x140097dab: shr rsi, 0x20
    rsi = t485;

    // 0x140097daf: mov rcx, r10
    rcx = v11889;

    // 0x140097db2: shr rcx, 0x3c
    rcx = t486;

    // 0x140097db6: shr rsi, cl
    rsi = t487;

    // 0x140097db9: xor rsi, r10
    rsi = t488;

    // 0x140097dbc: imul rsi, rdx
    rsi = t489;

    // 0x140097dc0: xor rsi, rax
    rsi = t490;

    // 0x140097dcd: imul rax, rsi
    rax = t491;

    // 0x140097ddb: xor rcx, rax
    rcx = t492;

    // 0x140097de8: imul rax, rsi
    rax = t493;

    // 0x140097df6: xor r11, rax
    r11 = t494;

    // 0x140097e03: imul rax, rsi
    rax = t495;

    // 0x140097e11: xor rsi, rax
    rsi = t496;

    // 0x140097e14: mov r10, rcx
    r10 = v11944;

    // 0x140097e1c: mov rax, r10
    rax = v11981;

    // 0x140097e1f: mul r9
    rax = t497;
    rdx = t498;

    // 0x140097e22: div r8
    rax = t499;
    rdx = t500;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t501;
    *(uint8_t*)0x7fff001fee4e = t502;
    *(uint8_t*)0x7fff001fee4d = t503;
    *(uint8_t*)0x7fff001fee4c = t504;
    *(uint8_t*)0x7fff001fee4b = t505;
    *(uint8_t*)0x7fff001fee4a = t506;
    *(uint8_t*)0x7fff001fee49 = t507;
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
    *(uint8_t*)0x7fff001fee77 = t508;
    *(uint8_t*)0x7fff001fee76 = t509;
    *(uint8_t*)0x7fff001fee75 = t510;
    *(uint8_t*)0x7fff001fee74 = t511;
    *(uint8_t*)0x7fff001fee73 = t512;
    *(uint8_t*)0x7fff001fee72 = t513;
    *(uint8_t*)0x7fff001fee71 = t514;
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
    *(uint8_t*)0x7fff001fee97 = t515;
    *(uint8_t*)0x7fff001fee96 = t516;
    *(uint8_t*)0x7fff001fee95 = t517;
    *(uint8_t*)0x7fff001fee94 = t518;
    *(uint8_t*)0x7fff001fee93 = t519;
    *(uint8_t*)0x7fff001fee92 = t520;
    *(uint8_t*)0x7fff001fee91 = t521;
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
    *(uint8_t*)0x7fff001feecf = t522;
    *(uint8_t*)0x7fff001feece = t523;
    *(uint8_t*)0x7fff001feecd = t524;
    *(uint8_t*)0x7fff001feecc = t525;
    *(uint8_t*)0x7fff001feecb = t526;
    *(uint8_t*)0x7fff001feeca = t527;
    *(uint8_t*)0x7fff001feec9 = t528;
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
    *(uint8_t*)0x7fff001fee27 = t529;
    *(uint8_t*)0x7fff001fee26 = t530;
    *(uint8_t*)0x7fff001fee25 = t531;
    *(uint8_t*)0x7fff001fee24 = t532;
    *(uint8_t*)0x7fff001fee23 = t533;
    *(uint8_t*)0x7fff001fee22 = t534;
    *(uint8_t*)0x7fff001fee21 = t535;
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
    *(uint8_t*)0x7fff001fef2f = t536;
    *(uint8_t*)0x7fff001fef2e = t537;
    *(uint8_t*)0x7fff001fef2d = t538;
    *(uint8_t*)0x7fff001fef2c = t539;
    *(uint8_t*)0x7fff001fef2b = t540;
    *(uint8_t*)0x7fff001fef2a = t541;
    *(uint8_t*)0x7fff001fef29 = t542;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t543;
    *(uint8_t*)0x7fff001fef3e = t544;
    *(uint8_t*)0x7fff001fef3d = t545;
    *(uint8_t*)0x7fff001fef3c = t546;
    *(uint8_t*)0x7fff001fef3b = t547;
    *(uint8_t*)0x7fff001fef3a = t548;
    *(uint8_t*)0x7fff001fef39 = t549;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t550;
    *(uint8_t*)0x7fff001fef46 = t551;
    *(uint8_t*)0x7fff001fef45 = t552;
    *(uint8_t*)0x7fff001fef44 = t553;
    *(uint8_t*)0x7fff001fef43 = t554;
    *(uint8_t*)0x7fff001fef42 = t555;
    *(uint8_t*)0x7fff001fef41 = t556;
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
    *(uint8_t*)0x7fff001fef67 = t557;
    *(uint8_t*)0x7fff001fef66 = t558;
    *(uint8_t*)0x7fff001fef65 = t559;
    *(uint8_t*)0x7fff001fef64 = t560;
    *(uint8_t*)0x7fff001fef63 = t561;
    *(uint8_t*)0x7fff001fef62 = t562;
    *(uint8_t*)0x7fff001fef61 = t563;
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
    *(uint8_t*)0x7fff001fef97 = t564;
    *(uint8_t*)0x7fff001fef96 = t565;
    *(uint8_t*)0x7fff001fef95 = t566;
    *(uint8_t*)0x7fff001fef94 = t567;
    *(uint8_t*)0x7fff001fef93 = t568;
    *(uint8_t*)0x7fff001fef92 = t569;
    *(uint8_t*)0x7fff001fef91 = t570;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t571;
    *(uint8_t*)0x7fff001fef9e = t572;
    *(uint8_t*)0x7fff001fef9d = t573;
    *(uint8_t*)0x7fff001fef9c = t574;
    *(uint8_t*)0x7fff001fef9b = t575;
    *(uint8_t*)0x7fff001fef9a = t576;
    *(uint8_t*)0x7fff001fef99 = t577;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t578;
    *(uint8_t*)0x7fff001fefb6 = t579;
    *(uint8_t*)0x7fff001fefb5 = t580;
    *(uint8_t*)0x7fff001fefb4 = t581;
    *(uint8_t*)0x7fff001fefb3 = t582;
    *(uint8_t*)0x7fff001fefb2 = t583;
    *(uint8_t*)0x7fff001fefb1 = t584;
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

    // 0x14045a7d2: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x141eafed5: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x141eafee3: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x141eafef5: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2742;

    // 0x141eaff07: mov qword ptr [r12 + 0x1a8], rdx
    *(uint64_t*)0x7fff001fefe8 = v2755;

    // 0x141eaff1c: mov qword ptr [r12 + 0x1b0], rdx
    *(uint64_t*)0x7fff001feff0 = v2770;

    // 0x141cdda1b: push rbp
    *(uint8_t*)0x7fff001fee37 = t557;
    *(uint8_t*)0x7fff001fee36 = t558;
    *(uint8_t*)0x7fff001fee35 = t559;
    *(uint8_t*)0x7fff001fee34 = t560;
    *(uint8_t*)0x7fff001fee33 = t561;
    *(uint8_t*)0x7fff001fee32 = t562;
    *(uint8_t*)0x7fff001fee31 = t563;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141cddaa1: mov qword ptr [rsp + 0xf0], r11
    *(uint8_t*)0x7fff001fee2d = 0xd4;
    *(uint8_t*)0x7fff001fee2c = 0x40;
    *(uint8_t*)0x7fff001fee2b = 0xea;
    *(uint8_t*)0x7fff001fee2a = 0x42;
    *(uint8_t*)0x7fff001fee29 = 0x41;
    *(uint64_t*)0x7fff001fee28 = v2964;

    // 0x141cddaf7: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x3a8388aed28c6bbe;

    // 0x141cddb0a: mov qword ptr [rsp + 0x50], r14
    *(uint64_t*)0x7fff001fed88 = v2986;

    // 0x141cddb40: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x2b66c327ac3fbe69;

    // 0x141cddb7c: mov dword ptr [rsp + 0x44], r11d
    *(uint32_t*)0x7fff001fed7c = 0x0;

    // 0x141cddb95: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x5e97d1fc759fc5a9;

    // 0x141cddba1: mov dword ptr [rsp + 0x40], edi
    *(uint32_t*)0x7fff001fed78 = 0x0;

    // 0x141cddbaa: mov qword ptr [rsp + 0x38], rcx
    *(uint64_t*)0x7fff001fed70 = v3270;

    // 0x141cddc27: mov qword ptr [rsp + 0xd0], rcx
    *(uint64_t*)0x7fff001fee08 = v3413;

    // 0x141cddc6e: mov qword ptr [rsp + 0xd8], rcx
    *(uint64_t*)0x7fff001fee10 = v3497;

    // 0x141cddc8e: mov qword ptr [rsp + 0x68], r11
    *(uint64_t*)0x7fff001feda0 = v3296;

    // 0x141cddcc5: mov qword ptr [rsp + 0xc8], rcx
    *(uint64_t*)0x7fff001fee00 = v3608;

    // 0x141cddcda: mov qword ptr [rsp + 0x60], rcx
    *(uint64_t*)0x7fff001fed98 = v3630;

    // 0x141cddd11: mov qword ptr [rsp + 0xe8], r10
    *(uint64_t*)0x7fff001fee20 = v3705;

    // 0x141cddd3a: cmp r15, rax
    *(bytes<0>*)<sym> = 0x39106f806b605829;

    // 0x141cddd4e: cmp r15, rax
    *(bytes<0>*)<sym> = 0x39106f806b60582a;

    // 0x141cddd86: mov ecx, edx
    *(bytes<0>*)<sym> = t585;

    // 0x141cdddb8: mov ecx, edx
    *(bytes<0>*)<sym> = t586;

    // 0x141cdddd7: mov qword ptr [rsp + 0xb8], rcx
    *(uint8_t*)0x7fff001fedf7 = t587;
    *(uint8_t*)0x7fff001fedf6 = t588;
    *(uint8_t*)0x7fff001fedf5 = t589;
    *(uint8_t*)0x7fff001fedf4 = t590;
    *(uint8_t*)0x7fff001fedf3 = t591;
    *(uint8_t*)0x7fff001fedf2 = t592;
    *(uint8_t*)0x7fff001fedf1 = t593;
    *(uint64_t*)0x7fff001fedf0 = v3928;

    // 0x141cdde02: mov ecx, edx
    *(bytes<0>*)<sym> = t594;

    // 0x141cdde1e: mov qword ptr [rsp + 0xb0], rdx
    *(uint8_t*)0x7fff001fedef = t595;
    *(uint8_t*)0x7fff001fedee = t596;
    *(uint8_t*)0x7fff001feded = t597;
    *(uint8_t*)0x7fff001fedec = t598;
    *(uint8_t*)0x7fff001fedeb = t599;
    *(uint8_t*)0x7fff001fedea = t600;
    *(uint8_t*)0x7fff001fede9 = t601;
    *(uint64_t*)0x7fff001fede8 = v4013;

    // 0x141cdde2b: mov qword ptr [rsp + 0x58], rcx
    *(uint64_t*)0x7fff001fed90 = v4033;

    // 0x141cdde6e: mov ecx, edx
    *(bytes<0>*)<sym> = t602;

    // 0x141cdde8d: mov qword ptr [rsp + 0xa8], rcx
    *(uint8_t*)0x7fff001fede7 = t603;
    *(uint8_t*)0x7fff001fede6 = t604;
    *(uint8_t*)0x7fff001fede5 = t605;
    *(uint8_t*)0x7fff001fede4 = t606;
    *(uint8_t*)0x7fff001fede3 = t607;
    *(uint8_t*)0x7fff001fede2 = t608;
    *(uint8_t*)0x7fff001fede1 = t609;
    *(uint64_t*)0x7fff001fede0 = v4148;

    // 0x141cdde9d: movzx ecx, bl
    *(bytes<0>*)<sym> = t610;
    *(bytes<0>*)<sym> = t611;

    // 0x141cddea0: and edx, ecx
    *(bytes<0>*)<sym> = t612;

    // 0x141cddea5: mov qword ptr [rsp + 0x28], rdx
    *(uint8_t*)0x7fff001fed67 = t613;
    *(uint8_t*)0x7fff001fed66 = t614;
    *(uint8_t*)0x7fff001fed65 = t615;
    *(uint8_t*)0x7fff001fed64 = t616;
    *(uint8_t*)0x7fff001fed63 = t617;
    *(uint8_t*)0x7fff001fed62 = t618;
    *(uint8_t*)0x7fff001fed61 = t619;
    *(uint64_t*)0x7fff001fed60 = v4175;

    // 0x141cddeca: mov ecx, edx
    *(bytes<0>*)<sym> = t620;

    // 0x141cdded9: mov qword ptr [rsp + 0xe0], r9
    *(uint8_t*)0x7fff001fee1f = t621;
    *(uint8_t*)0x7fff001fee1e = t622;
    *(uint8_t*)0x7fff001fee1d = t623;
    *(uint8_t*)0x7fff001fee1c = t624;
    *(uint8_t*)0x7fff001fee1b = t625;
    *(uint8_t*)0x7fff001fee1a = t626;
    *(uint8_t*)0x7fff001fee19 = t627;
    *(uint64_t*)0x7fff001fee18 = v4249;

    // 0x141cddefb: mov qword ptr [rsp + 8], rcx
    *(uint8_t*)0x7fff001fed47 = t628;
    *(uint8_t*)0x7fff001fed46 = t629;
    *(uint8_t*)0x7fff001fed45 = t630;
    *(uint8_t*)0x7fff001fed44 = t631;
    *(uint8_t*)0x7fff001fed43 = t632;
    *(uint8_t*)0x7fff001fed42 = t633;
    *(uint8_t*)0x7fff001fed41 = t634;
    *(uint64_t*)0x7fff001fed40 = v4295;

    // 0x141cddf0a: cmp r15, rax
    *(bytes<0>*)<sym> = 0xff593ae4f80e023d;

    // 0x141cddf1f: cmp r15, rax
    *(bytes<0>*)<sym> = 0xff593ae4f80e023e;

    // 0x141cddf2b: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed5f = t635;
    *(uint8_t*)0x7fff001fed5e = t636;
    *(uint8_t*)0x7fff001fed5d = t637;
    *(uint8_t*)0x7fff001fed5c = t638;
    *(uint8_t*)0x7fff001fed5b = t639;
    *(uint8_t*)0x7fff001fed5a = t640;
    *(uint8_t*)0x7fff001fed59 = t641;
    *(uint64_t*)0x7fff001fed58 = v4343;

    // 0x141cddf30: mov qword ptr [rsp + 0x18], r13
    *(uint64_t*)0x7fff001fed50 = v4061;

    // 0x141cddf6e: mov qword ptr [rsp + 0x80], r15
    *(uint64_t*)0x7fff001fedb8 = v2831;

    // 0x141cddf94: mov qword ptr [rsp + 0x88], r12
    *(uint64_t*)0x7fff001fedc0 = v2673;

    // 0x141cde000: mov qword ptr [rsp + 0xa0], rcx
    *(uint64_t*)0x7fff001fedd8 = v4591;

    // 0x141cde01f: mov qword ptr [rsp + 0x98], rdi
    *(uint64_t*)0x7fff001fedd0 = v4631;

    // 0x141cde029: mov dword ptr [rsp + 0x10], r8d
    *(uint32_t*)0x7fff001fed48 = 0x0;

    // 0x141cde034: mov qword ptr [rsp + 0x30], rcx
    *(uint64_t*)0x7fff001fed68 = v4665;

    // 0x141cde089: mov qword ptr [rsp + 0x90], rcx
    *(uint64_t*)0x7fff001fedc8 = v4764;

    // 0x141cde0d4: mov qword ptr [rsp + 0xc0], rsi
    *(uint64_t*)0x7fff001fedf8 = v4850;

    // 0x141cde1b0: mov qword ptr [rsp + 0x48], r9
    *(uint64_t*)0x7fff001fed80 = v4788;

    // 0x141cde207: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x505a8b53622cc796;

    // 0x141cde273: mov qword ptr [rsp + 0x18], rax
    *(uint64_t*)0x7fff001fed50 = v5350;

    // 0x141cde296: mov qword ptr [rsp + 0x78], r11
    *(uint64_t*)0x7fff001fedb0 = v5271;

    // 0x141cde2a5: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fed5f = t642;
    *(uint8_t*)0x7fff001fed5e = t643;
    *(uint8_t*)0x7fff001fed5d = t644;
    *(uint8_t*)0x7fff001fed5c = t645;
    *(uint8_t*)0x7fff001fed5b = t646;
    *(uint8_t*)0x7fff001fed5a = t647;
    *(uint8_t*)0x7fff001fed59 = t648;
    *(uint64_t*)0x7fff001fed58 = v5422;

    // 0x141cde2e1: mov qword ptr [rsp + 8], rax
    *(uint64_t*)0x7fff001fed40 = v5505;

    // 0x141cde2ed: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001feda8 = v5518;

    // 0x141cde2f9: mov qword ptr [rsp + 0x10], rax
    *(uint8_t*)0x7fff001fed4f = t649;
    *(uint8_t*)0x7fff001fed4e = t650;
    *(uint8_t*)0x7fff001fed4d = t651;
    *(uint8_t*)0x7fff001fed4c = t652;
    *(uint8_t*)0x7fff001fed4b = t653;
    *(uint8_t*)0x7fff001fed4a = t654;
    *(uint8_t*)0x7fff001fed49 = t655;
    *(uint64_t*)0x7fff001fed48 = v5531;

    // 0x141cde2fe: mov qword ptr [r13], rsi
    *(uint8_t*)0x7fff001fee47 = t656;
    *(uint8_t*)0x7fff001fee46 = t657;
    *(uint8_t*)0x7fff001fee45 = t658;
    *(uint8_t*)0x7fff001fee44 = t659;
    *(uint8_t*)0x7fff001fee43 = t660;
    *(uint8_t*)0x7fff001fee42 = t661;
    *(uint8_t*)0x7fff001fee41 = t662;
    *(uint64_t*)0x7fff001fee40 = v5430;

    // 0x141cde305: mov qword ptr [r13 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t663;
    *(uint8_t*)0x7fff001fee4e = t664;
    *(uint8_t*)0x7fff001fee4d = t665;
    *(uint8_t*)0x7fff001fee4c = t666;
    *(uint8_t*)0x7fff001fee4b = t667;
    *(uint8_t*)0x7fff001fee4a = t668;
    *(uint8_t*)0x7fff001fee49 = t669;
    *(uint64_t*)0x7fff001fee48 = v5555;

    // 0x141cde3d0: mov qword ptr [r13 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t670;
    *(uint8_t*)0x7fff001feeee = t671;
    *(uint8_t*)0x7fff001feeed = t672;
    *(uint8_t*)0x7fff001feeec = t673;
    *(uint8_t*)0x7fff001feeeb = t674;
    *(uint8_t*)0x7fff001feeea = t675;
    *(uint8_t*)0x7fff001feee9 = t676;
    *(uint64_t*)0x7fff001feee8 = v5651;

    // 0x141cde3f4: movzx eax, al
    *(bytes<0>*)<sym> = t677;
    *(bytes<0>*)<sym> = t678;

    // 0x141cde40a: mov qword ptr [r13 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v5827;

    // 0x141cde434: mov qword ptr [r13 + 0x120], rcx
    *(uint8_t*)0x7fff001fef67 = t679;
    *(uint8_t*)0x7fff001fef66 = t680;
    *(uint8_t*)0x7fff001fef65 = t681;
    *(uint8_t*)0x7fff001fef64 = t682;
    *(uint8_t*)0x7fff001fef63 = t683;
    *(uint8_t*)0x7fff001fef62 = t684;
    *(uint8_t*)0x7fff001fef61 = t685;
    *(uint64_t*)0x7fff001fef60 = v5862;

    // 0x141cde44d: mov qword ptr [r13 + 0x170], r12
    *(uint8_t*)0x7fff001fefb7 = t686;
    *(uint8_t*)0x7fff001fefb6 = t687;
    *(uint8_t*)0x7fff001fefb5 = t688;
    *(uint8_t*)0x7fff001fefb4 = t689;
    *(uint8_t*)0x7fff001fefb3 = t690;
    *(uint8_t*)0x7fff001fefb2 = t691;
    *(uint8_t*)0x7fff001fefb1 = t692;
    *(uint64_t*)0x7fff001fefb0 = v5898;

    // 0x141cde530: mov qword ptr [r13 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t693;
    *(uint8_t*)0x7fff001fefde = t694;
    *(uint8_t*)0x7fff001fefdd = t695;
    *(uint8_t*)0x7fff001fefdc = t696;
    *(uint8_t*)0x7fff001fefdb = t697;
    *(uint8_t*)0x7fff001fefda = t698;
    *(uint8_t*)0x7fff001fefd9 = t699;
    *(uint64_t*)0x7fff001fefd8 = v6185;

    // 0x141cde59c: mov qword ptr [r13 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t700;
    *(uint8_t*)0x7fff001fefe6 = t701;
    *(uint8_t*)0x7fff001fefe5 = t702;
    *(uint8_t*)0x7fff001fefe4 = t703;
    *(uint8_t*)0x7fff001fefe3 = t704;
    *(uint8_t*)0x7fff001fefe2 = t705;
    *(uint8_t*)0x7fff001fefe1 = t706;
    *(uint64_t*)0x7fff001fefe0 = v6322;

    // 0x141cde678: mov qword ptr [r13 + 0x1a8], rcx
    *(uint8_t*)0x7fff001fefef = t707;
    *(uint8_t*)0x7fff001fefee = t708;
    *(uint8_t*)0x7fff001fefed = t709;
    *(uint8_t*)0x7fff001fefec = t710;
    *(uint8_t*)0x7fff001fefeb = t711;
    *(uint8_t*)0x7fff001fefea = t712;
    *(uint8_t*)0x7fff001fefe9 = t713;
    *(uint64_t*)0x7fff001fefe8 = v6571;

    // 0x141cde6d0: mov qword ptr [r13 + 0x1b0], rax
    *(uint64_t*)0x7fff001feff0 = v6666;

    // 0x1418a2371: push rbp
    *(uint8_t*)0x7fff001fee37 = t714;
    *(uint8_t*)0x7fff001fee36 = t715;
    *(uint8_t*)0x7fff001fee35 = t716;
    *(uint8_t*)0x7fff001fee34 = t717;
    *(uint8_t*)0x7fff001fee33 = t718;
    *(uint8_t*)0x7fff001fee32 = t719;
    *(uint8_t*)0x7fff001fee31 = t720;
    *(uint64_t*)0x7fff001fee30 = v6885;

    // 0x1418a238c: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = t721;
    *(uint8_t*)0x7fff001fece6 = t722;
    *(uint8_t*)0x7fff001fece5 = t723;
    *(uint8_t*)0x7fff001fece4 = t724;
    *(uint8_t*)0x7fff001fece3 = t725;
    *(uint8_t*)0x7fff001fece2 = t726;
    *(uint8_t*)0x7fff001fece1 = t727;
    *(uint64_t*)0x7fff001fece0 = v6914;

    // 0x1418a23b9: cmp rdx, rax
    *(bytes<0>*)<sym> = t728;

    // 0x1418a23bc: mov esi, r13d
    *(bytes<0>*)<sym> = t729;

    // 0x1418a23bf: adc esi, 0
    *(bytes<0>*)<sym> = t730;

    // 0x1418a23d3: cmp r15, rax
    *(bytes<0>*)<sym> = 0xf07bb25aa6405742;

    // 0x1418a23e6: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce10;

    // 0x1418a23f7: cmp r15, rax
    *(bytes<0>*)<sym> = 0x477e0d280cffce0f;

    // 0x1418a23fd: mov byte ptr [rbp - 2], al
    *(uint8_t*)0x7fff001fee2e = 0x0;

    // 0x1418a2416: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v7059;

    // 0x1418a2437: mov qword ptr [rbp - 0x148], rdx
    *(uint8_t*)0x7fff001fecef = t731;
    *(uint8_t*)0x7fff001fecee = t732;
    *(uint8_t*)0x7fff001feced = t733;
    *(uint8_t*)0x7fff001fecec = t734;
    *(uint8_t*)0x7fff001feceb = t735;
    *(uint8_t*)0x7fff001fecea = t736;
    *(uint8_t*)0x7fff001fece9 = t737;
    *(uint64_t*)0x7fff001fece8 = v7093;

    // 0x1418a244c: cmp rdx, 0x14
    *(bytes<0>*)<sym> = t738;

    // 0x1418a2450: adc r11d, 0
    *(bytes<0>*)<sym> = t739;

    // 0x1418a2465: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7173;

    // 0x1418a2470: cmp rcx, 0x38
    *(bytes<0>*)<sym> = t740;

    // 0x1418a2474: adc r13d, 0
    *(bytes<0>*)<sym> = t741;

    // 0x1418a24b7: mov qword ptr [rbp - 0xd8], r14
    *(uint8_t*)0x7fff001fed5f = 0x64;
    *(uint8_t*)0x7fff001fed5e = 0x17;
    *(uint8_t*)0x7fff001fed5d = 0xe4;
    *(uint8_t*)0x7fff001fed5c = 0xc;
    *(uint8_t*)0x7fff001fed5b = 0xd1;
    *(uint8_t*)0x7fff001fed5a = 0x90;
    *(uint8_t*)0x7fff001fed59 = 0xf5;
    *(uint64_t*)0x7fff001fed58 = v7287;

    // 0x1418a24e2: mov qword ptr [rbp - 0x140], rdi
    *(uint8_t*)0x7fff001fecf7 = 0x0;
    *(uint8_t*)0x7fff001fecf6 = 0x0;
    *(uint8_t*)0x7fff001fecf5 = 0x0;
    *(uint8_t*)0x7fff001fecf4 = 0x1;
    *(uint8_t*)0x7fff001fecf3 = 0x40;
    *(uint8_t*)0x7fff001fecf2 = 0x0;
    *(uint8_t*)0x7fff001fecf1 = 0x3d;
    *(uint64_t*)0x7fff001fecf0 = v7243;

    // 0x1418a24ec: mov qword ptr [rbp - 0x118], r8
    *(uint8_t*)0x7fff001fed1f = 0x7a;
    *(uint8_t*)0x7fff001fed1e = 0xac;
    *(uint8_t*)0x7fff001fed1d = 0x86;
    *(uint8_t*)0x7fff001fed1c = 0x22;
    *(uint8_t*)0x7fff001fed1b = 0x18;
    *(uint8_t*)0x7fff001fed1a = 0xe;
    *(uint8_t*)0x7fff001fed19 = 0xdd;
    *(uint64_t*)0x7fff001fed18 = v7356;

    // 0x1418a24fd: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7385;

    // 0x1418a2509: mov qword ptr [rbp - 0x108], rcx
    *(uint8_t*)0x7fff001fed2f = t742;
    *(uint8_t*)0x7fff001fed2e = t743;
    *(uint8_t*)0x7fff001fed2d = t744;
    *(uint8_t*)0x7fff001fed2c = t745;
    *(uint8_t*)0x7fff001fed2b = t746;
    *(uint8_t*)0x7fff001fed2a = t747;
    *(uint8_t*)0x7fff001fed29 = t748;
    *(uint64_t*)0x7fff001fed28 = v7400;

    // 0x1418a251e: mov qword ptr [rbp - 0x110], r8
    *(uint8_t*)0x7fff001fed27 = t749;
    *(uint8_t*)0x7fff001fed26 = t750;
    *(uint8_t*)0x7fff001fed25 = t751;
    *(uint8_t*)0x7fff001fed24 = t752;
    *(uint8_t*)0x7fff001fed23 = t753;
    *(uint8_t*)0x7fff001fed22 = t754;
    *(uint8_t*)0x7fff001fed21 = t755;
    *(uint64_t*)0x7fff001fed20 = v7415;

    // 0x1418a2533: cmp rcx, 8
    *(bytes<0>*)<sym> = t756;

    // 0x1418a2537: adc edx, 0
    *(bytes<0>*)<sym> = t757;

    // 0x1418a2541: mov qword ptr [rbp - 0x130], rdx
    *(uint8_t*)0x7fff001fed07 = t758;
    *(uint8_t*)0x7fff001fed06 = t759;
    *(uint8_t*)0x7fff001fed05 = t760;
    *(uint8_t*)0x7fff001fed04 = t761;
    *(uint8_t*)0x7fff001fed03 = t762;
    *(uint8_t*)0x7fff001fed02 = t763;
    *(uint8_t*)0x7fff001fed01 = t764;
    *(uint64_t*)0x7fff001fed00 = v7472;

    // 0x1418a254f: mov qword ptr [rbp - 0x128], r9
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v7498;

    // 0x1418a2560: mov qword ptr [rbp - 0x48], r15
    *(uint8_t*)0x7fff001fedef = 0xd1;
    *(uint8_t*)0x7fff001fedee = 0xa9;
    *(uint8_t*)0x7fff001feded = 0x2c;
    *(uint8_t*)0x7fff001fedec = 0xcd;
    *(uint8_t*)0x7fff001fedeb = 0x52;
    *(uint8_t*)0x7fff001fedea = 0x12;
    *(uint8_t*)0x7fff001fede9 = 0x4;
    *(uint64_t*)0x7fff001fede8 = v6927;

    // 0x1418a2589: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x7f;
    *(uint8_t*)0x7fff001fedc4 = 0xff;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x1f;
    *(uint8_t*)0x7fff001fedc1 = 0xee;
    *(uint64_t*)0x7fff001fedc0 = v6875;

    // 0x1418a25ad: mov ecx, edx
    *(bytes<0>*)<sym> = t765;

    // 0x1418a25b5: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = 0x0;
    *(uint8_t*)0x7fff001fed16 = 0x0;
    *(uint8_t*)0x7fff001fed15 = 0x0;
    *(uint8_t*)0x7fff001fed14 = 0x1;
    *(uint8_t*)0x7fff001fed13 = 0x40;
    *(uint8_t*)0x7fff001fed12 = 0x14;
    *(uint8_t*)0x7fff001fed11 = 0xff;
    *(uint64_t*)0x7fff001fed10 = v7620;

    // 0x1418a25df: mov ecx, r8d
    *(bytes<0>*)<sym> = t766;

    // 0x1418a2616: mov ecx, edx
    *(bytes<0>*)<sym> = t767;

    // 0x1418a2625: mov qword ptr [rbp - 0x138], rdi
    *(uint8_t*)0x7fff001fecff = t768;
    *(uint8_t*)0x7fff001fecfe = t769;
    *(uint8_t*)0x7fff001fecfd = t770;
    *(uint8_t*)0x7fff001fecfc = t771;
    *(uint8_t*)0x7fff001fecfb = t772;
    *(uint8_t*)0x7fff001fecfa = t773;
    *(uint8_t*)0x7fff001fecf9 = t774;
    *(uint64_t*)0x7fff001fecf8 = v7762;

    // 0x1418a2639: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t775;
    *(uint8_t*)0x7fff001fedfe = t776;
    *(uint8_t*)0x7fff001fedfd = t777;
    *(uint8_t*)0x7fff001fedfc = t778;
    *(uint8_t*)0x7fff001fedfb = t779;
    *(uint8_t*)0x7fff001fedfa = t780;
    *(uint8_t*)0x7fff001fedf9 = t781;
    *(uint64_t*)0x7fff001fedf8 = v7782;

    // 0x1418a2652: mov qword ptr [rbp - 0xf0], rcx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v7824;

    // 0x1418a267c: mov ecx, r8d
    *(bytes<0>*)<sym> = t782;

    // 0x1418a2689: mov qword ptr [rbp - 0x78], r8
    *(uint8_t*)0x7fff001fedbf = t783;
    *(uint8_t*)0x7fff001fedbe = t784;
    *(uint8_t*)0x7fff001fedbd = t785;
    *(uint8_t*)0x7fff001fedbc = t786;
    *(uint8_t*)0x7fff001fedbb = t787;
    *(uint8_t*)0x7fff001fedba = t788;
    *(uint8_t*)0x7fff001fedb9 = t789;
    *(uint64_t*)0x7fff001fedb8 = v7884;

    // 0x1418a2691: mov qword ptr [rbp - 0x50], r8
    *(uint8_t*)0x7fff001fede7 = t790;
    *(uint8_t*)0x7fff001fede6 = t791;
    *(uint8_t*)0x7fff001fede5 = t792;
    *(uint8_t*)0x7fff001fede4 = t793;
    *(uint8_t*)0x7fff001fede3 = t794;
    *(uint8_t*)0x7fff001fede2 = t795;
    *(uint8_t*)0x7fff001fede1 = t796;
    *(uint64_t*)0x7fff001fede0 = v7897;

    // 0x1418a2699: mov qword ptr [rbp - 0x60], r8
    *(uint8_t*)0x7fff001fedd7 = t797;
    *(uint8_t*)0x7fff001fedd6 = t798;
    *(uint8_t*)0x7fff001fedd5 = t799;
    *(uint8_t*)0x7fff001fedd4 = t800;
    *(uint8_t*)0x7fff001fedd3 = t801;
    *(uint8_t*)0x7fff001fedd2 = t802;
    *(uint8_t*)0x7fff001fedd1 = t803;
    *(uint64_t*)0x7fff001fedd0 = v7910;

    // 0x1418a26a4: mov qword ptr [rbp - 0x58], r8
    *(uint8_t*)0x7fff001feddf = t804;
    *(uint8_t*)0x7fff001fedde = t805;
    *(uint8_t*)0x7fff001feddd = t806;
    *(uint8_t*)0x7fff001feddc = t807;
    *(uint8_t*)0x7fff001feddb = t808;
    *(uint8_t*)0x7fff001fedda = t809;
    *(uint8_t*)0x7fff001fedd9 = t810;
    *(uint64_t*)0x7fff001fedd8 = v7923;

    // 0x1418a26af: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v7936;

    // 0x1418a26ba: mov qword ptr [rbp - 0x100], r8
    *(uint8_t*)0x7fff001fed37 = t811;
    *(uint8_t*)0x7fff001fed36 = t812;
    *(uint8_t*)0x7fff001fed35 = t813;
    *(uint8_t*)0x7fff001fed34 = t814;
    *(uint8_t*)0x7fff001fed33 = t815;
    *(uint8_t*)0x7fff001fed32 = t816;
    *(uint8_t*)0x7fff001fed31 = t817;
    *(uint64_t*)0x7fff001fed30 = v7949;

    // 0x1418a26c8: mov qword ptr [rbp - 0xf8], r8
    *(uint8_t*)0x7fff001fed3f = t818;
    *(uint8_t*)0x7fff001fed3e = t819;
    *(uint8_t*)0x7fff001fed3d = t820;
    *(uint8_t*)0x7fff001fed3c = t821;
    *(uint8_t*)0x7fff001fed3b = t822;
    *(uint8_t*)0x7fff001fed3a = t823;
    *(uint8_t*)0x7fff001fed39 = t824;
    *(uint64_t*)0x7fff001fed38 = v7962;

    // 0x1418a26da: mov dword ptr [rcx + rsi], ebx
    *(uint8_t*)0x33 = 0x0;
    *(uint8_t*)0x32 = 0x0;
    *(uint8_t*)0x31 = 0x0;
    *(uint8_t*)0x30 = 0x0;
    *(uint32_t*)0x30 = 0x0;

    // 0x1418a26f9: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v8020;

    // 0x1418a2723: mov ecx, edx
    *(bytes<0>*)<sym> = t825;

    // 0x1418a2744: mov qword ptr [rbp - 0xe0], rdx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v8117;

    // 0x1418a2779: mov ecx, edx
    *(bytes<0>*)<sym> = t826;

    // 0x1418a2786: mov qword ptr [rbp - 0xb8], r11
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v8195;

    // 0x1418a27b3: mov ecx, edx
    *(bytes<0>*)<sym> = t827;

    // 0x1418a27ec: mov ecx, edx
    *(bytes<0>*)<sym> = t828;

    // 0x1418a2801: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t829;
    *(uint8_t*)0x7fff001fed86 = t830;
    *(uint8_t*)0x7fff001fed85 = t831;
    *(uint8_t*)0x7fff001fed84 = t832;
    *(uint8_t*)0x7fff001fed83 = t833;
    *(uint8_t*)0x7fff001fed82 = t834;
    *(uint8_t*)0x7fff001fed81 = t835;
    *(uint64_t*)0x7fff001fed80 = v8331;

    // 0x1418a2824: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v8385;

    // 0x1418a284e: mov ecx, edx
    *(bytes<0>*)<sym> = t836;

    // 0x1418a286a: mov qword ptr [rbp - 0xa8], rcx
    *(uint8_t*)0x7fff001fed8f = t837;
    *(uint8_t*)0x7fff001fed8e = t838;
    *(uint8_t*)0x7fff001fed8d = t839;
    *(uint8_t*)0x7fff001fed8c = t840;
    *(uint8_t*)0x7fff001fed8b = t841;
    *(uint8_t*)0x7fff001fed8a = t842;
    *(uint8_t*)0x7fff001fed89 = t843;
    *(uint64_t*)0x7fff001fed88 = v8463;

    // 0x1418a287c: and ebx, eax
    *(bytes<0>*)<sym> = t844;

    // 0x1418a287e: mov qword ptr [rbp - 0xd0], rbx
    *(uint8_t*)0x7fff001fed67 = t845;
    *(uint8_t*)0x7fff001fed66 = t846;
    *(uint8_t*)0x7fff001fed65 = t847;
    *(uint8_t*)0x7fff001fed64 = t848;
    *(uint8_t*)0x7fff001fed63 = t849;
    *(uint8_t*)0x7fff001fed62 = t850;
    *(uint8_t*)0x7fff001fed61 = t851;
    *(uint64_t*)0x7fff001fed60 = v8505;

    // 0x1418a289d: cmp r15, rax
    *(bytes<0>*)<sym> = 0xba761b35a5ed2802;

    // 0x1418a28a7: mov qword ptr [rax + r13], r11
    *(uint8_t*)0x3f = 0x0;
    *(uint8_t*)0x3e = 0x0;
    *(uint8_t*)0x3d = 0x0;
    *(uint8_t*)0x3c = 0x0;
    *(uint8_t*)0x3b = 0x0;
    *(uint8_t*)0x3a = 0x0;
    *(uint8_t*)0x39 = 0x0;
    *(uint64_t*)0x38 = v8195;

    // 0x1418a296e: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v8790;

    // 0x1418a29d1: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7d921ff4393b5616;

    // 0x1418a2a08: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v8966;

    // 0x1418a2a16: mov qword ptr [rbp - 0xc8], r11
    *(uint8_t*)0x7fff001fed6f = 0x17;
    *(uint8_t*)0x7fff001fed6e = 0x78;
    *(uint8_t*)0x7fff001fed6d = 0x95;
    *(uint8_t*)0x7fff001fed6c = 0x7e;
    *(uint8_t*)0x7fff001fed6b = 0xd;
    *(uint8_t*)0x7fff001fed6a = 0x9b;
    *(uint8_t*)0x7fff001fed69 = 0x31;
    *(uint64_t*)0x7fff001fed68 = v8995;

    // 0x1418a2a68: mov ecx, edx
    *(bytes<0>*)<sym> = t852;

    // 0x1418a2a96: mov ecx, edx
    *(bytes<0>*)<sym> = t853;

    // 0x1418a2acf: mov ecx, edx
    *(bytes<0>*)<sym> = t854;

    // 0x1418a2b03: mov byte ptr [rbp - 1], dl
    *(uint8_t*)0x7fff001fee2f = 0x5a;

    // 0x1418a2b22: mov qword ptr [rbp - 0x38], rdx
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v9316;

    // 0x1418a2b2d: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t855;
    *(uint8_t*)0x7fff001fee0e = t856;
    *(uint8_t*)0x7fff001fee0d = t857;
    *(uint8_t*)0x7fff001fee0c = t858;
    *(uint8_t*)0x7fff001fee0b = t859;
    *(uint8_t*)0x7fff001fee0a = t860;
    *(uint8_t*)0x7fff001fee09 = t861;
    *(uint64_t*)0x7fff001fee08 = v9329;

    // 0x1418a2b34: mov qword ptr [rbp - 0x98], r8
    *(uint8_t*)0x7fff001fed9f = t862;
    *(uint8_t*)0x7fff001fed9e = t863;
    *(uint8_t*)0x7fff001fed9d = t864;
    *(uint8_t*)0x7fff001fed9c = t865;
    *(uint8_t*)0x7fff001fed9b = t866;
    *(uint8_t*)0x7fff001fed9a = t867;
    *(uint8_t*)0x7fff001fed99 = t868;
    *(uint64_t*)0x7fff001fed98 = v9346;

    // 0x1418a2b61: mov ecx, edx
    *(bytes<0>*)<sym> = t869;

    // 0x1418a2b82: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t870;
    *(uint8_t*)0x7fff001feda6 = t871;
    *(uint8_t*)0x7fff001feda5 = t872;
    *(uint8_t*)0x7fff001feda4 = t873;
    *(uint8_t*)0x7fff001feda3 = t874;
    *(uint8_t*)0x7fff001feda2 = t875;
    *(uint8_t*)0x7fff001feda1 = t876;
    *(uint64_t*)0x7fff001feda0 = v9445;

    // 0x1418a2bb2: mov ecx, edx
    *(bytes<0>*)<sym> = t877;

    // 0x1418a2bb7: movzx eax, bl
    *(bytes<0>*)<sym> = t878;
    *(bytes<0>*)<sym> = t879;

    // 0x1418a2bba: and r9d, eax
    *(bytes<0>*)<sym> = t880;

    // 0x1418a2bc0: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t881;
    *(uint8_t*)0x7fff001fee1e = t882;
    *(uint8_t*)0x7fff001fee1d = t883;
    *(uint8_t*)0x7fff001fee1c = t884;
    *(uint8_t*)0x7fff001fee1b = t885;
    *(uint8_t*)0x7fff001fee1a = t886;
    *(uint8_t*)0x7fff001fee19 = t887;
    *(uint64_t*)0x7fff001fee18 = v9517;

    // 0x1418a2bce: mov qword ptr [rbp - 0xa0], r11
    *(uint8_t*)0x7fff001fed97 = t888;
    *(uint8_t*)0x7fff001fed96 = t889;
    *(uint8_t*)0x7fff001fed95 = t890;
    *(uint8_t*)0x7fff001fed94 = t891;
    *(uint8_t*)0x7fff001fed93 = t892;
    *(uint8_t*)0x7fff001fed92 = t893;
    *(uint8_t*)0x7fff001fed91 = t894;
    *(uint64_t*)0x7fff001fed90 = v9548;

    // 0x1418a2bde: mov qword ptr [rbp - 0x80], r15
    *(uint8_t*)0x7fff001fedb7 = t895;
    *(uint8_t*)0x7fff001fedb6 = t896;
    *(uint8_t*)0x7fff001fedb5 = t897;
    *(uint8_t*)0x7fff001fedb4 = t898;
    *(uint8_t*)0x7fff001fedb3 = t899;
    *(uint8_t*)0x7fff001fedb2 = t900;
    *(uint8_t*)0x7fff001fedb1 = t901;
    *(uint64_t*)0x7fff001fedb0 = v9314;

    // 0x1418a2c23: mov ecx, edx
    *(bytes<0>*)<sym> = t902;

    // 0x1418a2c52: mov ecx, edx
    *(bytes<0>*)<sym> = t903;

    // 0x1418a2c91: mov ecx, edx
    *(bytes<0>*)<sym> = t904;

    // 0x1418a2cb5: mov edx, r10d
    *(bytes<0>*)<sym> = t905;

    // 0x1418a2cd5: mov qword ptr [rbp - 0x10], rdx
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9872;

    // 0x1418a2ced: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = t906;
    *(uint8_t*)0x7fff001fedae = t907;
    *(uint8_t*)0x7fff001fedad = t908;
    *(uint8_t*)0x7fff001fedac = t909;
    *(uint8_t*)0x7fff001fedab = t910;
    *(uint8_t*)0x7fff001fedaa = t911;
    *(uint8_t*)0x7fff001feda9 = t912;
    *(uint64_t*)0x7fff001feda8 = v8212;

    // 0x1418a2d0a: mov ecx, edx
    *(bytes<0>*)<sym> = t913;

    // 0x1418a2d29: cmp r15, rcx
    *(bytes<0>*)<sym> = t914;

    // 0x1418a2d65: mov ecx, r8d
    *(bytes<0>*)<sym> = t915;

    // 0x1418a2db4: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t916;
    *(uint8_t*)0x7fff001fee0e = t917;
    *(uint8_t*)0x7fff001fee0d = t918;
    *(uint8_t*)0x7fff001fee0c = t919;
    *(uint8_t*)0x7fff001fee0b = t920;
    *(uint8_t*)0x7fff001fee0a = t921;
    *(uint8_t*)0x7fff001fee09 = t922;
    *(uint64_t*)0x7fff001fee08 = v10146;

    // 0x1418a2df1: mov r10d, ebx
    *(bytes<0>*)<sym> = t923;

    // 0x1418a2dfc: mov qword ptr [rbp - 0x30], r14
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v10047;

    // 0x1418a2e0e: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t924;
    *(uint8_t*)0x7fff001fede6 = t925;
    *(uint8_t*)0x7fff001fede5 = t926;
    *(uint8_t*)0x7fff001fede4 = t927;
    *(uint8_t*)0x7fff001fede3 = t928;
    *(uint8_t*)0x7fff001fede2 = t929;
    *(uint8_t*)0x7fff001fede1 = t930;
    *(uint64_t*)0x7fff001fede0 = v10275;

    // 0x1418a2e54: movzx r8d, bl
    *(bytes<0>*)<sym> = t931;
    *(bytes<0>*)<sym> = t932;

    // 0x1418a2eae: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t933;
    *(uint8_t*)0x7fff001fedde = t934;
    *(uint8_t*)0x7fff001feddd = t935;
    *(uint8_t*)0x7fff001feddc = t936;
    *(uint8_t*)0x7fff001feddb = t937;
    *(uint8_t*)0x7fff001fedda = t938;
    *(uint8_t*)0x7fff001fedd9 = t939;
    *(uint64_t*)0x7fff001fedd8 = v10470;

    // 0x1418a2f0b: and eax, ebx
    *(bytes<0>*)<sym> = t940;

    // 0x1418a2f2d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v10572;

    // 0x1418a2fb7: mov r8d, r10d
    *(bytes<0>*)<sym> = t941;

    // 0x1418a2fba: and r8d, ebx
    *(bytes<0>*)<sym> = t942;

    // 0x1418a2fbd: lea edi, [r10 + 0x10]
    *(bytes<0>*)<sym> = t943;

    // 0x1418a2fc1: and edi, ebx
    *(bytes<0>*)<sym> = t944;

    // 0x1418a2fcd: mov r10d, r9d
    *(bytes<0>*)<sym> = t945;

    // 0x1418a2fd0: and r10d, ebx
    *(bytes<0>*)<sym> = t946;

    // 0x1418a2fd3: cmp edi, r8d
    *(bytes<0>*)<sym> = t947;

    // 0x1418a2fd6: adc r9d, 0
    *(bytes<0>*)<sym> = t948;

    // 0x1418a2fef: mov qword ptr [r11 + r8], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v10827;

    // 0x1418a2ff3: and ebx, r9d
    *(bytes<0>*)<sym> = t949;

    // 0x1418a3001: cmp ebx, r10d
    *(bytes<0>*)<sym> = t950;

    // 0x1418a300c: mov qword ptr [r11], r14
    *(uint8_t*)0x7fff001fee47 = t951;
    *(uint8_t*)0x7fff001fee46 = t952;
    *(uint8_t*)0x7fff001fee45 = t953;
    *(uint8_t*)0x7fff001fee44 = t954;
    *(uint8_t*)0x7fff001fee43 = t955;
    *(uint8_t*)0x7fff001fee42 = t956;
    *(uint8_t*)0x7fff001fee41 = t957;
    *(uint64_t*)0x7fff001fee40 = v10879;

    // 0x1418a3013: mov qword ptr [r11 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t958;
    *(uint8_t*)0x7fff001fee4e = t959;
    *(uint8_t*)0x7fff001fee4d = t960;
    *(uint8_t*)0x7fff001fee4c = t961;
    *(uint8_t*)0x7fff001fee4b = t962;
    *(uint8_t*)0x7fff001fee4a = t963;
    *(uint8_t*)0x7fff001fee49 = t964;
    *(uint64_t*)0x7fff001fee48 = v10892;

    // 0x1418a3017: mov qword ptr [r11 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t965;
    *(uint8_t*)0x7fff001fee76 = t966;
    *(uint8_t*)0x7fff001fee75 = t967;
    *(uint8_t*)0x7fff001fee74 = t968;
    *(uint8_t*)0x7fff001fee73 = t969;
    *(uint8_t*)0x7fff001fee72 = t970;
    *(uint8_t*)0x7fff001fee71 = t971;
    *(uint64_t*)0x7fff001fee70 = v10328;

    // 0x1418a301b: mov qword ptr [r11 + 0xa8], rdx
    *(uint8_t*)0x7fff001feeef = t972;
    *(uint8_t*)0x7fff001feeee = t973;
    *(uint8_t*)0x7fff001feeed = t974;
    *(uint8_t*)0x7fff001feeec = t975;
    *(uint8_t*)0x7fff001feeeb = t976;
    *(uint8_t*)0x7fff001feeea = t977;
    *(uint8_t*)0x7fff001feee9 = t978;
    *(uint64_t*)0x7fff001feee8 = v10389;

    // 0x1418a3026: mov qword ptr [r11 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t979;
    *(uint8_t*)0x7fff001fef2e = t980;
    *(uint8_t*)0x7fff001fef2d = t981;
    *(uint8_t*)0x7fff001fef2c = t982;
    *(uint8_t*)0x7fff001fef2b = t983;
    *(uint8_t*)0x7fff001fef2a = t984;
    *(uint8_t*)0x7fff001fef29 = t985;
    *(uint64_t*)0x7fff001fef28 = v10927;

    // 0x1418a302d: mov qword ptr [r11 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = t986;
    *(uint8_t*)0x7fff001fef36 = t987;
    *(uint8_t*)0x7fff001fef35 = t988;
    *(uint8_t*)0x7fff001fef34 = t989;
    *(uint8_t*)0x7fff001fef33 = t990;
    *(uint8_t*)0x7fff001fef32 = t991;
    *(uint8_t*)0x7fff001fef31 = t992;
    *(uint64_t*)0x7fff001fef30 = v10712;

    // 0x1418a3034: mov qword ptr [r11 + 0x120], rsi
    *(uint8_t*)0x7fff001fef67 = t993;
    *(uint8_t*)0x7fff001fef66 = t994;
    *(uint8_t*)0x7fff001fef65 = t995;
    *(uint8_t*)0x7fff001fef64 = t996;
    *(uint8_t*)0x7fff001fef63 = t997;
    *(uint8_t*)0x7fff001fef62 = t998;
    *(uint8_t*)0x7fff001fef61 = t999;
    *(uint64_t*)0x7fff001fef60 = v10730;

    // 0x1418a303b: mov qword ptr [r11 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t1000;
    *(uint8_t*)0x7fff001fefb6 = t1001;
    *(uint8_t*)0x7fff001fefb5 = t1002;
    *(uint8_t*)0x7fff001fefb4 = t1003;
    *(uint8_t*)0x7fff001fefb3 = t1004;
    *(uint8_t*)0x7fff001fefb2 = t1005;
    *(uint8_t*)0x7fff001fefb1 = t1006;
    *(uint64_t*)0x7fff001fefb0 = v10752;

    // 0x1418a3054: movzx ecx, r15w
    *(bytes<0>*)<sym> = t1007;
    *(bytes<0>*)<sym> = t1008;

    // 0x1418a30cf: mov qword ptr [r11 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t1009;
    *(uint8_t*)0x7fff001fefde = t1010;
    *(uint8_t*)0x7fff001fefdd = t1011;
    *(uint8_t*)0x7fff001fefdc = t1012;
    *(uint8_t*)0x7fff001fefdb = t1013;
    *(uint8_t*)0x7fff001fefda = t1014;
    *(uint8_t*)0x7fff001fefd9 = t1015;
    *(uint64_t*)0x7fff001fefd8 = v11124;

    // 0x1418a3126: mov qword ptr [r11 + 0x1a0], rsi
    *(uint8_t*)0x7fff001fefe7 = t1016;
    *(uint8_t*)0x7fff001fefe6 = t1017;
    *(uint8_t*)0x7fff001fefe5 = t1018;
    *(uint8_t*)0x7fff001fefe4 = t1019;
    *(uint8_t*)0x7fff001fefe3 = t1020;
    *(uint8_t*)0x7fff001fefe2 = t1021;
    *(uint8_t*)0x7fff001fefe1 = t1022;
    *(uint64_t*)0x7fff001fefe0 = v11217;

    // 0x1418a3180: mov qword ptr [r11 + 0x1a8], rdx
    *(uint8_t*)0x7fff001fefef = t1023;
    *(uint8_t*)0x7fff001fefee = t1024;
    *(uint8_t*)0x7fff001fefed = t1025;
    *(uint8_t*)0x7fff001fefec = t1026;
    *(uint8_t*)0x7fff001fefeb = t1027;
    *(uint8_t*)0x7fff001fefea = t1028;
    *(uint8_t*)0x7fff001fefe9 = t1029;
    *(uint64_t*)0x7fff001fefe8 = v11312;

    // 0x1418a31a0: mov qword ptr [r11 + 0x1b0], rcx
    *(uint8_t*)0x7fff001feff7 = t1030;
    *(uint8_t*)0x7fff001feff6 = t1031;
    *(uint8_t*)0x7fff001feff5 = t1032;
    *(uint8_t*)0x7fff001feff4 = t1033;
    *(uint8_t*)0x7fff001feff3 = t1034;
    *(uint8_t*)0x7fff001feff2 = t1035;
    *(uint8_t*)0x7fff001feff1 = t1036;
    *(uint64_t*)0x7fff001feff0 = v11345;

    // 0x1403a06c7: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3a;
    *(uint8_t*)0x7fff001fee39 = 0x6;
    *(uint64_t*)0x7fff001fee38 = 0x1403a06cc;

    // 0x1403a06d4: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3a;
    *(uint8_t*)0x7fff001feff9 = 0x6;
    *(uint64_t*)0x7fff001feff8 = 0x1403a06d8;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t1037;
    *(uint8_t*)0x7fff001feff6 = t1038;
    *(uint8_t*)0x7fff001feff5 = t1039;
    *(uint8_t*)0x7fff001feff4 = t1040;
    *(uint8_t*)0x7fff001feff3 = t1041;
    *(uint8_t*)0x7fff001feff2 = t1042;
    *(uint8_t*)0x7fff001feff1 = t1043;
    *(uint64_t*)0x7fff001feff0 = v11582;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t1044;
    *(uint8_t*)0x7fff001fefee = t1045;
    *(uint8_t*)0x7fff001fefed = t1046;
    *(uint8_t*)0x7fff001fefec = t1047;
    *(uint8_t*)0x7fff001fefeb = t1048;
    *(uint8_t*)0x7fff001fefea = t1049;
    *(uint8_t*)0x7fff001fefe9 = t1050;
    *(uint64_t*)0x7fff001fefe8 = v11590;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t1051;
    *(uint8_t*)0x7fff001fefe6 = t1052;
    *(uint8_t*)0x7fff001fefe5 = t1053;
    *(uint8_t*)0x7fff001fefe4 = t1054;
    *(uint8_t*)0x7fff001fefe3 = t1055;
    *(uint8_t*)0x7fff001fefe2 = t1056;
    *(uint8_t*)0x7fff001fefe1 = t1057;
    *(uint64_t*)0x7fff001fefe0 = v11622;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t1058;
    *(uint8_t*)0x7fff001fefde = t1059;
    *(uint8_t*)0x7fff001fefdd = t1060;
    *(uint8_t*)0x7fff001fefdc = t1061;
    *(uint8_t*)0x7fff001fefdb = t1062;
    *(uint8_t*)0x7fff001fefda = t1063;
    *(uint8_t*)0x7fff001fefd9 = t1064;
    *(uint64_t*)0x7fff001fefd8 = v11620;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x140097d8e: push rsi
    *(uint8_t*)0x7fff001fefa7 = t1065;
    *(uint8_t*)0x7fff001fefa6 = t1066;
    *(uint8_t*)0x7fff001fefa5 = t1067;
    *(uint8_t*)0x7fff001fefa4 = t1068;
    *(uint8_t*)0x7fff001fefa3 = t1069;
    *(uint8_t*)0x7fff001fefa2 = t1070;
    *(uint8_t*)0x7fff001fefa1 = t1071;
    *(uint64_t*)0x7fff001fefa0 = v11704;

    // 0x140097d8f: push rdi
    *(uint8_t*)0x7fff001fef9f = t1072;
    *(uint8_t*)0x7fff001fef9e = t1073;
    *(uint8_t*)0x7fff001fef9d = t1074;
    *(uint8_t*)0x7fff001fef9c = t1075;
    *(uint8_t*)0x7fff001fef9b = t1076;
    *(uint8_t*)0x7fff001fef9a = t1077;
    *(uint8_t*)0x7fff001fef99 = t1078;
    *(uint64_t*)0x7fff001fef98 = v11741;

    // 0x140097d90: push rbx
    *(uint8_t*)0x7fff001fef97 = t1079;
    *(uint8_t*)0x7fff001fef96 = t1080;
    *(uint8_t*)0x7fff001fef95 = t1081;
    *(uint8_t*)0x7fff001fef94 = t1082;
    *(uint8_t*)0x7fff001fef93 = t1083;
    *(uint8_t*)0x7fff001fef92 = t1084;
    *(uint8_t*)0x7fff001fef91 = t1085;
    *(uint64_t*)0x7fff001fef90 = v11754;

    // 0x140097e17: test r11, rcx
    *(bytes<0>*)<sym> = t1086;
```
