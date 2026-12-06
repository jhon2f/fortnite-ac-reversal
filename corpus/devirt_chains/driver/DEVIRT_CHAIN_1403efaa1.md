# Devirtualized pseudocode — chain driver_1403efaa1

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403efaa1` |
| seed | `0xf69851df23340f86` |
| insns_emulated | `4000` |
| expected_insns | `2630` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xeb396bd7031bf55b` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1516 |
| raw mem_writes | 6140 |
| stmts after lifting | 3080 |
| constant-only writes before fold | 1418 |
| constant-only writes after fold  | 1418 |
| byte-stores coalesced | 144 |
| stmts killed by DCE | 936 |
| CSE duplicate RHS avoided | 51 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.45 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fef98
   rip = 0xeb396bd7031bf55d
```

## CSE common sub-expressions

```
    t1 = zext<?>(v2809)
    t2 = zext<?>(v2812)
    t3 = zext<?>(v2820)
    t4 = zext<?>(v2823)
    t5 = (v2831 >> 0x18)
    t6 = zext<?>(v2840)
    t7 = zext<?>(v2845)
    t8 = concat(0x0, ((v2871 == 1) ? 0x1 : 0x0))
    t9 = zext<?>(v2879)
   t10 = (v2890 << 0x18)
   t11 = (v2824 | v2892)
   t12 = (v2906 >> 0x30)
   t13 = concat(0x0, ((v2929 == 1) ? 0x1 : 0x0))
   t14 = zext<?>(v2933)
   t15 = zext<?>(v2941)
   t16 = (v2942 << 0x30)
   t17 = (v2899 & v2959)
   t18 = (v2961 | v2952)
   t19 = (v3005 - v2968)
   t20 = zext<?>(v3138)
   t21 = zext<?>(v3152)
   t22 = concat(0x0, ((v3169 == 1) ? 0x1 : 0x0))
   t23 = zext<?>(v3177)
   t24 = (v3193 << 0x18)
   t25 = (v3153 | v3195)
   t26 = concat(0x0, ((v3221 == 1) ? 0x1 : 0x0))
   t27 = zext<?>(v3225)
   t28 = zext<?>(v3233)
   t29 = (v3234 << 0x30)
   t30 = (v3202 & v2959)
   t31 = (v3262 | v3255)
   t32 = (v3593 - v3311)
   t33 = (v3618 - v3311)
   t34 = (v3620 - v3614)
   t35 = (v3614 + v3311)
   t36 = zext<?>(v3650)
   t37 = zext<?>(v3655)
   t38 = zext<?>(v3671)
   t39 = zext<?>(v3674)
   t40 = (v3675 << 0x18)
   t41 = (v3656 | v3685)
   t42 = zext<?>(v3699)
   t43 = zext<?>(v3715)
   t44 = concat(extract<63:16>(v3716), (extract<15:0>(v3242) + zext<?>(v3709)))
   t45 = zext<?>(v3729)
   t46 = (v3730 << 0x30)
   t47 = (v3692 & v3269)
   t48 = (v3739 | v3732)
   t49 = (v3973 - v3786)
   t50 = (v4121 - v3786)
   t51 = (v3786 + v4117)
   t52 = (v4123 - v4117)
   t53 = (v4648 ^ v4644)
   t54 = (v4650 * v4644)
   t55 = (v4661 >> 0x3c)
   t56 = (v4670 >> 0x20)
   t57 = (v4672 >> (zext<64>(extract<7:0>(v4663)) & 0x3f))
   t58 = (v4688 ^ v4686)
   t59 = (v4690 * v4686)
   t60 = (v4701 >> 0x3c)
   t61 = (v4710 >> 0x20)
   t62 = (v4712 >> (zext<64>(extract<7:0>(v4703)) & 0x3f))
   t63 = (v4679 ^ v4657)
   t64 = (v4726 * v4644)
   t65 = (v4719 ^ v4697)
   t66 = (v4737 * v4686)
   t67 = (v4750 ^ v4748)
   t68 = (v4752 * v4748)
   t69 = (v4763 >> 0x3c)
   t70 = (v4772 >> 0x20)
   t71 = (v4774 >> (zext<64>(extract<7:0>(v4765)) & 0x3f))
   t72 = (v4781 ^ v4759)
   t73 = (v4788 * v4748)
   t74 = (v4795 ^ v4744)
   t75 = (v4808 ^ v4806)
   t76 = (v4810 * v4806)
   t77 = (v4821 >> 0x3c)
   t78 = (v4830 >> 0x20)
   t79 = (v4832 >> (zext<64>(extract<7:0>(v4823)) & 0x3f))
   t80 = (v4846 ^ v4799)
   t81 = (v4839 ^ v4817)
   t82 = (v4855 * v4806)
   t83 = (v4862 ^ v4744)
   t84 = (v4873 ^ v4866)
   t85 = (v4733 ^ v4744)
   t86 = (v4889 + v4882)
   t87 = (v4875 | v4848)
   t88 = concat(0x0, ((v4911 == 1) ? 0x1 : 0x0))
   t89 = (v4917 ^ v4915)
   t90 = (v4919 * v4915)
   t91 = (v4930 >> 0x3c)
   t92 = (v4939 >> 0x20)
   t93 = (v4941 >> (zext<64>(extract<7:0>(v4932)) & 0x3f))
   t94 = (v4948 ^ v4926)
   t95 = (v4955 * v4915)
   t96 = (v4962 ^ v4744)
   t97 = concat(0x0, ((v4981 == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v4987)
   t99 = (v4891 * v4995)
  t100 = (v5079 - v5075)
  t101 = (v5089 + v5081)
  t102 = (v5168 + v5075)
  t103 = (v5191 - v5183)
  t104 = (v5201 + v5193)
  t105 = (v5183 + v5278)
  t106 = (v5301 - v5293)
  t107 = (v5322 + v5303)
  t108 = (v5336 - v5293)
  t109 = (v5338 - v5332)
  t110 = (v5750 - v5293)
  t111 = (v5752 - v5332)
  t112 = (v5760 - v5563)
  t113 = (v5818 + v5768)
  t114 = (v6122 - v5293)
  t115 = (v6129 - v5332)
  t116 = (v6137 - v5563)
  t117 = (v6145 - v6049)
  t118 = (v6161 + v6153)
  t119 = (v5075 + v3019)
  t120 = (v6171 + v5168)
  t121 = (v6179 + v5278)
  t122 = (v6187 + v5332)
  t123 = (v6195 + v5563)
  t124 = (v6203 + v6049)
  t125 = (v6219 + v6211)
  t126 = (v6263 - v6265)
  t127 = (v6311 | v6313)
  t128 = (v6315 | v4081)
  t129 = (v6322 | v6329)
  t130 = (v6331 * v6267)
  t131 = (v6338 + v6265)
  t132 = (v6350 * v3110)
  t133 = (v6352 - v6356)
  t134 = (v6358 * v6313)
  t135 = (v6366 + v6356)
  t136 = (v6356 * v6372)
  t137 = (v6374 - v6366)
  t138 = (v6386 + v6370)
  t139 = zext<?>(v6539)
  t140 = zext<?>(v6548)
  t141 = concat(0x0, (((~(v6583) & ~(v6587)) == 1) ? 0x1 : 0x0))
  t142 = zext<?>(v6593)
  t143 = zext<?>(v6610)
  t144 = (v6602 << 0x18)
  t145 = (v6549 | v6618)
  t146 = zext<?>(v6639)
  t147 = concat(0x0, (((~(v6657) & ~(v6661)) == 1) ? 0x1 : 0x0))
  t148 = concat(0x0, ((v6677 == 1) ? 0x1 : 0x0))
  t149 = zext<?>(v6681)
  t150 = zext<?>(v6689)
  t151 = zext<?>(v6697)
  t152 = (v6625 & v6706)
  t153 = (v6698 << 0x30)
  t154 = (v6708 | v6715)
  t155 = (v6729 * v6722)
  t156 = (v6736 - v6390)
  t157 = (v6754 * v6756)
  t158 = (v6758 - v6390)
  t159 = (v6756 - v6390)
  t160 = (v6390 + v6750)
  t161 = (v6762 - v6750)
  t162 = (v6770 - v6750)
  t163 = (v6778 + v6798)
  t164 = (v6788 - v6798)
  t165 = (v6827 + v6802)
  t166 = (v6986 - v4882)
  t167 = (v6996 + v6988)
  t168 = (v7006 + v4882)
  t169 = (v7012 - v7010)
  t170 = (v7022 + v7014)
  t171 = (v7010 + v7032)
  t172 = (v7044 - v7036)
  t173 = (v7054 + v7046)
  t174 = (v7068 - v7036)
  t175 = (v7070 - v7064)
  t176 = (v5743 - v7036)
  t177 = (v7086 - v7064)
  t178 = (v7098 - v7094)
  t179 = (v7114 + v7106)
  t180 = (v4882 + v3019)
  t181 = (v7124 + v7006)
  t182 = (v7132 + v7032)
  t183 = (v7140 + v7064)
  t184 = (v7148 + v7094)
  t185 = (v7164 + v7156)
  t186 = (v7166 + v7176)
  t187 = (v7199 * v6940)
  t188 = (v7205 * v6940)
  t189 = (v7211 + v7207)
  t190 = (v7207 - v7221)
  t191 = (v7233 + v7225)
  t192 = (v7225 - v7243)
  t193 = (v7255 + v7247)
  t194 = (v7247 - v7265)
  t195 = (v7277 + v7269)
  t196 = (v7201 + v3071)
  t197 = (v7291 + v7221)
  t198 = (v7299 + v7243)
  t199 = (v7307 + v7265)
  t200 = (v7331 + v7323)
  t201 = (v7333 + v6903)
  t202 = (v7414 ^ v7412)
  t203 = concat(0x0, (((~(v7434) & ~(v7438)) == 1) ? 0x1 : 0x0))
  t204 = (v7446 - v7416)
  t205 = (v7464 + v7456)
  t206 = (v7466 * v7440)
  t207 = concat(0x0, (((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0))
  t208 = (v7513 ^ v7412)
  t209 = (v7515 - v7416)
  t210 = (v7522 - v7474)
  t211 = (v7538 + v7530)
  t212 = (v7540 * v7511)
  t213 = (v7416 + v7454)
  t214 = (v7565 + v7474)
  t215 = (v7586 + v7561)
  t216 = (v7602 ^ v7412)
  t217 = (v7611 + v7604)
  t218 = (v7613 * v2058)
  t219 = (v7770 ^ v7412)
  t220 = (v7774 + v7783)
  t221 = (v7799 + v7791)
  t222 = (v7809 ^ v7772)
  t223 = (v7811 + v7783)
  t224 = (v7801 * v7440)
  t225 = (v7442 + v7826)
  t226 = (v7818 - v7826)
  t227 = (v7846 + v7838)
  t228 = (v7856 ^ v7772)
  t229 = (v7865 ^ v7772)
  t230 = (v7867 - v7858)
  t231 = (v7895 + v7887)
  t232 = (v7858 + v7662)
  t233 = (v7913 + v7905)
  t234 = (v7897 * v7511)
  t235 = (v7915 + v7934)
  t236 = (v7948 & v7946)
  t237 = (v7968 & v7946)
  t238 = (v7848 * v7511)
  t239 = (v7634 >> 0x21)
  t240 = zext<?>(v8005)
  t241 = (v8006 << 0x21)
  t242 = (v8014 | v7970)
  t243 = (v8030 ^ v8028)
  t244 = (v8032 * v8028)
  t245 = (v8043 >> 0x3c)
  t246 = (v8052 >> 0x20)
  t247 = (v8054 >> (zext<64>(extract<7:0>(v8045)) & 0x3f))
  t248 = (v8061 ^ v8039)
  t249 = (v8068 * v8028)
  t250 = (v8081 ^ v8079)
  t251 = (v8083 * v8079)
  t252 = (v8094 >> 0x3c)
  t253 = (v8103 >> 0x20)
  t254 = (v8105 >> (zext<64>(extract<7:0>(v8096)) & 0x3f))
  t255 = (v8112 ^ v8090)
  t256 = (v8128 ^ v8126)
  t257 = (v8130 * v8126)
  t258 = (v8141 >> 0x3c)
  t259 = (v8150 >> 0x20)
  t260 = (v8152 >> (zext<64>(extract<7:0>(v8143)) & 0x3f))
  t261 = (v8119 * v8079)
  t262 = (v8159 ^ v8137)
  t263 = (v8170 * v8126)
  t264 = (v8075 ^ v8166)
  t265 = (v8199 + v8181)
  t266 = (v8177 ^ v8166)
  t267 = (v8216 ^ v8209)
  t268 = concat(0x0, ((v8230 == 0) ? 0x1 : 0x0))
  t269 = (v8247 ^ v8245)
  t270 = (v8249 * v8245)
  t271 = (v8260 >> 0x3c)
  t272 = (v8269 >> 0x20)
  t273 = (v8271 >> (zext<64>(extract<7:0>(v8262)) & 0x3f))
  t274 = (v8278 ^ v8256)
  t275 = (v8285 * v8245)
  t276 = (v8292 ^ v8166)
  t277 = (v8303 ^ v8296)
  t278 = concat(0x0, ((v8317 == 0) ? 0x1 : 0x0))
  t279 = (v8312 | v8225)
  t280 = concat(0x0, ((v8344 == 1) ? 0x1 : 0x0))
  t281 = (v8021 ^ v8348)
  t282 = (v8350 * v8348)
  t283 = (v8361 >> 0x3c)
  t284 = (v8370 >> 0x20)
  t285 = (v8372 >> (zext<64>(extract<7:0>(v8363)) & 0x3f))
  t286 = (v8379 ^ v8357)
  t287 = (v8397 * v8348)
  t288 = (v8404 ^ v8166)
  t289 = concat(0x0, ((v8430 == 0) ? 0x1 : 0x0))
  t290 = concat(0x0, ((v8430 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v8449)
  t292 = (v8474 ^ v8470)
  t293 = (v8476 * v8470)
  t294 = (v8487 >> 0x3c)
  t295 = (v8496 >> 0x20)
  t296 = (v8498 >> (zext<64>(extract<7:0>(v8489)) & 0x3f))
  t297 = (v8514 ^ v8512)
  t298 = (v8516 * v8512)
  t299 = (v8527 >> 0x3c)
  t300 = (v8536 >> 0x20)
  t301 = (v8538 >> (zext<64>(extract<7:0>(v8529)) & 0x3f))
  t302 = (v8505 ^ v8483)
  t303 = (v8552 * v8470)
  t304 = (v8545 ^ v8523)
  t305 = (v8563 * v8512)
  t306 = (v8570 ^ v8559)
  t307 = (v8581 ^ v8574)
  t308 = (v8592 ^ v8590)
  t309 = (v8594 * v8590)
  t310 = (v8605 >> 0x3c)
  t311 = (v8614 >> 0x20)
  t312 = (v8616 >> (zext<64>(extract<7:0>(v8607)) & 0x3f))
  t313 = (v8623 ^ v8601)
  t314 = (v8630 * v8590)
  t315 = (v8637 ^ v8559)
  t316 = (v8648 ^ v8641)
  t317 = (v8201 * v8457)
  t318 = (v8650 | v8583)
  t319 = concat(0x0, ((v8673 == 1) ? 0x1 : 0x0))
  t320 = (v8679 ^ v8677)
  t321 = (v8683 * v8677)
  t322 = (v8694 >> 0x3c)
  t323 = (v8703 >> 0x20)
  t324 = (v8705 >> (zext<64>(extract<7:0>(v8696)) & 0x3f))
  t325 = (v8712 ^ v8690)
  t326 = (v8719 * v8677)
  t327 = (v8726 ^ v8559)
  t328 = concat(0x0, ((v8745 == 1) ? 0x1 : 0x0))
  t329 = zext<?>(v8751)
  t330 = (v8774 ^ v8772)
  t331 = (v8776 * v8772)
  t332 = (v8787 >> 0x3c)
  t333 = (v8796 >> 0x20)
  t334 = (v8798 >> (zext<64>(extract<7:0>(v8789)) & 0x3f))
  t335 = (v8805 ^ v8783)
  t336 = (v8812 * v8772)
  t337 = (v8819 ^ v8559)
  t338 = (v8830 - v8657)
  t339 = (v8840 + v8832)
  t340 = (v8842 * v8759)
  t341 = (v8850 + v8657)
  t342 = zext<?>(v9049)
  t343 = zext<?>(v9052)
  t344 = (v9071 - v8896)
  t345 = (v9073 * v9053)
  t346 = (v9262 - v8896)
  t347 = (v9264 - v9081)
  t348 = (v9322 + v9272)
  t349 = (v9336 + v8896)
  t350 = (v9357 - v9349)
  t351 = zext<?>(v9588)
  t352 = concat(extract<63:8>(v9589), ((((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0) & v7884))
  t353 = zext<?>(v9599)
  t354 = (v9359 * v9600)
  t355 = (v9698 - v8896)
  t356 = (v9700 - v9081)
  t357 = (v9716 - v9613)
  t358 = (v9732 + v9724)
  t359 = (v8896 + v7384)
  t360 = (v9742 + v9336)
  t361 = (v9750 + v9613)
  t362 = (v9766 + v9758)
  t363 = (v9282 - v9788)
  t364 = (v9790 * v9800)
  t365 = -(v9788)
  t366 = (v9813 - v9807)
  t367 = (v9821 * v9829)
  t368 = (v9831 + v9807)
  t369 = (v9788 + v9835)
  t370 = -(v9835)
  t371 = (v9895 ^ v9897)
  t372 = (v9906 - v9899)
  t373 = (v9916 + v9908)
  t374 = (v9926 + v9899)
  t375 = (v9936 ^ v9897)
  t376 = zext<?>(v9947)
  t377 = concat(extract<63:8>(v9948), ~(extract<7:0>(v9938)))
  t378 = concat(extract<63:8>(v9948), (~(extract<7:0>(v9938)) | ((v7482 == 1) ? 0x1 : 0x0)))
  t379 = zext<?>(v9960)
  t380 = zext<?>(v9963)
  t381 = (v9918 * v9971)
  t382 = (v9928 + v9978)
  t383 = (v10003 - v10001)
  t384 = (v10005 - v9940)
  t385 = (v10023 + v10021)
  t386 = (v9940 + v10001)
  t387 = (v10041 + v10033)
  t388 = (v10025 * v9971)
  t389 = (v10043 + v10051)
  t390 = (v10074 | v8232)
  t391 = (v10085 | v9800)
  t392 = (v10092 | v10099)
  t393 = (v10108 | v10101)
  t394 = (v10076 | v10110)
  t395 = (v10126 * v10124)
  t396 = (v10132 + v10128)
  t397 = (v10134 * v7701)
  t398 = (0x30 + v10157)
  t399 = (v10161 & v10159)
  t400 = (v10157 >> 0x2a)
  t401 = zext<?>(v10185)
  t402 = (v10186 << 0x2a)
  t403 = (v10194 | v10163)
  t404 = (v10208 - v10201)
  t405 = (v10210 * v9971)
  t406 = (v10218 + v10201)
  t407 = (v10245 * v10101)
  t408 = (v10278 - v10276)
  t409 = (v10280 * v9800)
  t410 = (v10292 - v10276)
  t411 = (v10294 - v10288)
  t412 = (v10302 * v9829)
  t413 = (v10310 + v10288)
  t414 = (v10276 + v10314)
  t415 = -(v10314)
  t416 = (v10361 + v8181)
  t417 = (v10363 * v10371)
  t418 = (v8823 - v10373)
  t419 = (v10385 + v10377)
  t420 = (v10387 * v10099)
  t421 = (v10395 + v10373)
  t422 = (v9255 - v10399)
  t423 = (v10415 + v10407)
  t424 = (v9691 - v10399)
  t425 = (v10447 + v10439)
  t426 = (v10399 + v7384)
  t427 = (v10473 + v10465)
  t428 = (v10506 * v10371)
  t429 = (v10514 + v10510)
  t430 = (v10516 * v10099)
  t431 = (v10510 - v10524)
  t432 = (v10536 + v10528)
  t433 = (v10538 * v9053)
  t434 = (v10508 * v10550)
  t435 = (v10528 - v10546)
  t436 = (v10550 + v10556)
  t437 = (v10584 + v10576)
  t438 = (v10586 * v9829)
  t439 = (v10576 - v10594)
  t440 = (v10606 + v10598)
  t441 = (v10552 + v7662)
  t442 = (v10620 + v10524)
  t443 = (v10628 + v10546)
  t444 = (v10644 + v10594)
  t445 = (v10668 + v10660)
  t446 = (v10670 + v9780)
  t447 = zext<?>(v10846)
  t448 = (v10855 * v10853)
  t449 = (v10861 >> 0x20)
  t450 = (v10870 >> 0x3c)
  t451 = (v10863 >> (zext<64>(extract<7:0>(v10872)) & 0x3f))
  t452 = (v10879 ^ v10857)
  t453 = (v10886 * v10853)
  t454 = (v10893 ^ v10851)
  t455 = (0xfffffffffffffffe + v10742)
  t456 = (0x2 + v10912)
  t457 = (v10922 - v10742)
  t458 = (v10933 * v10897)
  t459 = (v10939 ^ v10935)
  t460 = ((v10950 == 1) ? v10925 : v10941)
  t461 = zext<?>(v10958)
  t462 = zext<?>(v10963)
  t463 = zext<?>(v10971)
  t464 = (v11004 * v10897)
  t465 = -(v11006)
  t466 = (v11022 * v10897)
  t467 = -(v11024)
  t468 = (v11040 * v10897)
  t469 = (v10851 ^ v11046)
  t470 = (v11048 ^ v11042)
  t471 = (v11078 * v10897)
  t472 = (v11084 - v11080)
  t473 = extract<63:56>(v2048)
  t474 = extract<55:48>(v2048)
  t475 = extract<47:40>(v2048)
  t476 = extract<39:32>(v2048)
  t477 = extract<31:24>(v2048)
  t478 = extract<23:16>(v2048)
  t479 = extract<15:8>(v2048)
  t480 = extract<63:56>(v2050)
  t481 = extract<55:48>(v2050)
  t482 = extract<47:40>(v2050)
  t483 = extract<39:32>(v2050)
  t484 = extract<31:24>(v2050)
  t485 = extract<23:16>(v2050)
  t486 = extract<15:8>(v2050)
  t487 = extract<63:56>(v2054)
  t488 = extract<55:48>(v2054)
  t489 = extract<47:40>(v2054)
  t490 = extract<39:32>(v2054)
  t491 = extract<31:24>(v2054)
  t492 = extract<23:16>(v2054)
  t493 = extract<15:8>(v2054)
  t494 = extract<63:56>(v2058)
  t495 = extract<55:48>(v2058)
  t496 = extract<47:40>(v2058)
  t497 = extract<39:32>(v2058)
  t498 = extract<31:24>(v2058)
  t499 = extract<23:16>(v2058)
  t500 = extract<15:8>(v2058)
  t501 = extract<63:56>(v2056)
  t502 = extract<55:48>(v2056)
  t503 = extract<47:40>(v2056)
  t504 = extract<39:32>(v2056)
  t505 = extract<31:24>(v2056)
  t506 = extract<23:16>(v2056)
  t507 = extract<15:8>(v2056)
  t508 = extract<63:56>(v2051)
  t509 = extract<55:48>(v2051)
  t510 = extract<47:40>(v2051)
  t511 = extract<39:32>(v2051)
  t512 = extract<31:24>(v2051)
  t513 = extract<23:16>(v2051)
  t514 = extract<15:8>(v2051)
  t515 = extract<63:56>(v2053)
  t516 = extract<55:48>(v2053)
  t517 = extract<47:40>(v2053)
  t518 = extract<39:32>(v2053)
  t519 = extract<31:24>(v2053)
  t520 = extract<23:16>(v2053)
  t521 = extract<15:8>(v2053)
  t522 = extract<63:56>(v2055)
  t523 = extract<55:48>(v2055)
  t524 = extract<47:40>(v2055)
  t525 = extract<39:32>(v2055)
  t526 = extract<31:24>(v2055)
  t527 = extract<23:16>(v2055)
  t528 = extract<15:8>(v2055)
  t529 = extract<63:56>(v2057)
  t530 = extract<55:48>(v2057)
  t531 = extract<47:40>(v2057)
  t532 = extract<39:32>(v2057)
  t533 = extract<31:24>(v2057)
  t534 = extract<23:16>(v2057)
  t535 = extract<15:8>(v2057)
  t536 = extract<63:56>(v2403)
  t537 = extract<55:48>(v2403)
  t538 = extract<47:40>(v2403)
  t539 = extract<39:32>(v2403)
  t540 = extract<31:24>(v2403)
  t541 = extract<23:16>(v2403)
  t542 = extract<15:8>(v2403)
  t543 = extract<63:56>(v2059)
  t544 = extract<55:48>(v2059)
  t545 = extract<47:40>(v2059)
  t546 = extract<39:32>(v2059)
  t547 = extract<31:24>(v2059)
  t548 = extract<23:16>(v2059)
  t549 = extract<15:8>(v2059)
  t550 = extract<63:56>(v2049)
  t551 = extract<55:48>(v2049)
  t552 = extract<47:40>(v2049)
  t553 = extract<39:32>(v2049)
  t554 = extract<31:24>(v2049)
  t555 = extract<23:16>(v2049)
  t556 = extract<15:8>(v2049)
  t557 = extract<31:0>(v2792)
  t558 = (v2809 & 0xffffff)
  t559 = extract<31:0>((0x28 + v2792))
  t560 = (v2820 & 0xffffff)
  t561 = extract<31:0>(v2833)
  t562 = (v2840 & 0xffffff)
  t563 = extract<31:24>(v2845)
  t564 = extract<23:16>(v2845)
  t565 = extract<15:8>(v2845)
  t566 = (v2823 - 0x28)
  t567 = (extract<31:0>(v2833) + extract<31:0>(v2877))
  t568 = (v2879 & 0xffffff)
  t569 = (extract<31:0>(v2931) & extract<31:0>(v2877))
  t570 = (v2933 + extract<31:0>(v2915))
  t571 = extract<63:56>(v3032)
  t572 = extract<55:48>(v3032)
  t573 = extract<47:40>(v3032)
  t574 = extract<39:32>(v3032)
  t575 = extract<31:24>(v3032)
  t576 = extract<23:16>(v3032)
  t577 = extract<15:8>(v3032)
  t578 = extract<63:56>(v3097)
  t579 = extract<55:48>(v3097)
  t580 = extract<47:40>(v3097)
  t581 = extract<39:32>(v3097)
  t582 = extract<31:24>(v3097)
  t583 = extract<23:16>(v3097)
  t584 = extract<15:8>(v3097)
  t585 = extract<63:56>(v3110)
  t586 = extract<55:48>(v3110)
  t587 = extract<47:40>(v3110)
  t588 = extract<39:32>(v3110)
  t589 = extract<31:24>(v3110)
  t590 = extract<23:16>(v3110)
  t591 = extract<15:8>(v3110)
  t592 = extract<63:56>(v3123)
  t593 = extract<55:48>(v3123)
  t594 = extract<47:40>(v3123)
  t595 = extract<39:32>(v3123)
  t596 = extract<31:24>(v3123)
  t597 = extract<23:16>(v3123)
  t598 = extract<15:8>(v3123)
  t599 = extract<31:0>((0x20 + v2792))
  t600 = extract<63:56>(v2792)
  t601 = extract<55:48>(v2792)
  t602 = extract<47:40>(v2792)
  t603 = extract<39:32>(v2792)
  t604 = extract<31:24>(v2792)
  t605 = extract<23:16>(v2792)
  t606 = extract<15:8>(v2792)
  t607 = (v3138 & 0xffffff)
  t608 = (v3152 - 0x20)
  t609 = extract<31:0>((v3175 + v2888))
  t610 = extract<63:56>(v2888)
  t611 = extract<55:48>(v2888)
  t612 = extract<47:40>(v2888)
  t613 = extract<39:32>(v2888)
  t614 = extract<31:24>(v2888)
  t615 = extract<23:16>(v2888)
  t616 = extract<15:8>(v2888)
  t617 = (v3177 & 0xffffff)
  t618 = (extract<31:0>(v3223) & extract<31:0>(v3175))
  t619 = (v3225 + extract<31:0>(v2950))
  t620 = extract<63:56>(v2950)
  t621 = extract<55:48>(v2950)
  t622 = extract<47:40>(v2950)
  t623 = extract<39:32>(v2950)
  t624 = extract<31:24>(v2950)
  t625 = extract<23:16>(v2950)
  t626 = extract<15:8>(v2950)
  t627 = extract<63:56>(v3311)
  t628 = extract<55:48>(v3311)
  t629 = extract<47:40>(v3311)
  t630 = extract<39:32>(v3311)
  t631 = extract<31:24>(v3311)
  t632 = extract<23:16>(v3311)
  t633 = extract<15:8>(v3311)
  t634 = extract<31:0>((0x22 + v2792))
  t635 = (v3650 & 0xffffff)
  t636 = (v3655 - v2812)
  t637 = extract<31:0>(v3180)
  t638 = (v3671 + zext<?>(v3665))
  t639 = (v3674 & 0xffffff)
  t640 = (v3699 - v2845)
  t641 = extract<31:0>(v3242)
  t642 = (extract<15:0>(v3242) + zext<?>(v3709))
  t643 = zext<?>(v3728)
  t644 = (v4966 - v4973)
  t645 = (extract<31:0>(v4985) & extract<31:0>(v4913))
  t646 = extract<63:56>(v4988)
  t647 = extract<55:48>(v4988)
  t648 = extract<47:40>(v4988)
  t649 = extract<39:32>(v4988)
  t650 = extract<31:24>(v4987)
  t651 = extract<23:16>(v4987)
  t652 = extract<15:8>(v4987)
  t653 = extract<63:56>(v5168)
  t654 = extract<55:48>(v5168)
  t655 = extract<47:40>(v5168)
  t656 = extract<39:32>(v5168)
  t657 = extract<31:24>(v5168)
  t658 = extract<23:16>(v5168)
  t659 = extract<15:8>(v5168)
  t660 = extract<63:56>(v5278)
  t661 = extract<55:48>(v5278)
  t662 = extract<47:40>(v5278)
  t663 = extract<39:32>(v5278)
  t664 = extract<31:24>(v5278)
  t665 = extract<23:16>(v5278)
  t666 = extract<15:8>(v5278)
  t667 = extract<63:56>(v5293)
  t668 = extract<55:48>(v5293)
  t669 = extract<47:40>(v5293)
  t670 = extract<39:32>(v5293)
  t671 = extract<31:24>(v5293)
  t672 = extract<23:16>(v5293)
  t673 = extract<15:8>(v5293)
  t674 = extract<63:56>(v6244)
  t675 = extract<55:48>(v6244)
  t676 = extract<47:40>(v6244)
  t677 = extract<39:32>(v6244)
  t678 = extract<31:24>(v6244)
  t679 = extract<23:16>(v6244)
  t680 = extract<15:8>(v6244)
  t681 = (extract<31:0>(v6537) + 0x20)
  t682 = (v6539 & 0xffffff)
  t683 = (0x20 - v6548)
  t684 = (extract<31:0>(v6591) + extract<31:0>(v6589))
  t685 = (0xffffff & v6593)
  t686 = extract<31:0>(v2950)
  t687 = -(v6610)
  t688 = (v6593 & 0xffffff)
  t689 = (extract<31:0>(v6679) & extract<31:0>(v6589))
  t690 = (v6681 | extract<31:0>(v6663))
  t691 = (v6689 + v6639)
  t692 = extract<63:56>(v6903)
  t693 = extract<55:48>(v6903)
  t694 = extract<47:40>(v6903)
  t695 = extract<39:32>(v6903)
  t696 = extract<31:24>(v6903)
  t697 = extract<23:16>(v6903)
  t698 = extract<15:8>(v6903)
  t699 = extract<63:56>(v6342)
  t700 = extract<55:48>(v6342)
  t701 = extract<47:40>(v6342)
  t702 = extract<39:32>(v6342)
  t703 = extract<31:24>(v6342)
  t704 = extract<23:16>(v6342)
  t705 = extract<15:8>(v6342)
  t706 = extract<63:56>(v6839)
  t707 = extract<55:48>(v6839)
  t708 = extract<47:40>(v6839)
  t709 = extract<39:32>(v6839)
  t710 = extract<31:24>(v6839)
  t711 = extract<23:16>(v6839)
  t712 = extract<15:8>(v6839)
  t713 = extract<63:56>(v6967)
  t714 = extract<55:48>(v6967)
  t715 = extract<47:40>(v6967)
  t716 = extract<39:32>(v6967)
  t717 = extract<31:24>(v6967)
  t718 = extract<23:16>(v6967)
  t719 = extract<15:8>(v6967)
  t720 = extract<63:56>(v7180)
  t721 = extract<55:48>(v7180)
  t722 = extract<47:40>(v7180)
  t723 = extract<39:32>(v7180)
  t724 = extract<31:24>(v7180)
  t725 = extract<23:16>(v7180)
  t726 = extract<15:8>(v7180)
  t727 = extract<63:56>(v7357)
  t728 = extract<55:48>(v7357)
  t729 = extract<47:40>(v7357)
  t730 = extract<39:32>(v7357)
  t731 = extract<31:24>(v7357)
  t732 = extract<23:16>(v7357)
  t733 = extract<15:8>(v7357)
  t734 = extract<63:56>(v7384)
  t735 = extract<55:48>(v7384)
  t736 = extract<47:40>(v7384)
  t737 = extract<39:32>(v7384)
  t738 = extract<31:24>(v7384)
  t739 = extract<23:16>(v7384)
  t740 = extract<15:8>(v7384)
  t741 = extract<63:56>(v7397)
  t742 = extract<55:48>(v7397)
  t743 = extract<47:40>(v7397)
  t744 = extract<39:32>(v7397)
  t745 = extract<31:24>(v7397)
  t746 = extract<23:16>(v7397)
  t747 = extract<15:8>(v7397)
  t748 = (v7412 - v7423)
  t749 = (v7412 - v7478)
  t750 = ((v7482 == 1) ? 0x1 : 0x0)
  t751 = (v7412 - v7492)
  t752 = extract<63:56>(v7548)
  t753 = extract<55:48>(v7548)
  t754 = extract<47:40>(v7548)
  t755 = extract<39:32>(v7548)
  t756 = extract<31:24>(v7548)
  t757 = extract<23:16>(v7548)
  t758 = extract<15:8>(v7548)
  t759 = extract<63:56>(v7649)
  t760 = extract<55:48>(v7649)
  t761 = extract<47:40>(v7649)
  t762 = extract<39:32>(v7649)
  t763 = extract<31:24>(v7649)
  t764 = extract<23:16>(v7649)
  t765 = extract<15:8>(v7649)
  t766 = extract<63:56>(v7675)
  t767 = extract<55:48>(v7675)
  t768 = extract<47:40>(v7675)
  t769 = extract<39:32>(v7675)
  t770 = extract<31:24>(v7675)
  t771 = extract<23:16>(v7675)
  t772 = extract<15:8>(v7675)
  t773 = extract<63:56>(v7701)
  t774 = extract<55:48>(v7701)
  t775 = extract<47:40>(v7701)
  t776 = extract<39:32>(v7701)
  t777 = extract<31:24>(v7701)
  t778 = extract<23:16>(v7701)
  t779 = extract<15:8>(v7701)
  t780 = extract<63:56>(v7714)
  t781 = extract<55:48>(v7714)
  t782 = extract<47:40>(v7714)
  t783 = extract<39:32>(v7714)
  t784 = extract<31:24>(v7714)
  t785 = extract<23:16>(v7714)
  t786 = extract<15:8>(v7714)
  t787 = extract<63:56>(v7727)
  t788 = extract<55:48>(v7727)
  t789 = extract<47:40>(v7727)
  t790 = extract<39:32>(v7727)
  t791 = extract<31:24>(v7727)
  t792 = extract<23:16>(v7727)
  t793 = extract<15:8>(v7727)
  t794 = extract<63:56>(v7740)
  t795 = extract<55:48>(v7740)
  t796 = extract<47:40>(v7740)
  t797 = extract<39:32>(v7740)
  t798 = extract<31:24>(v7740)
  t799 = extract<23:16>(v7740)
  t800 = extract<15:8>(v7740)
  t801 = extract<63:56>(v7753)
  t802 = extract<55:48>(v7753)
  t803 = extract<47:40>(v7753)
  t804 = extract<39:32>(v7753)
  t805 = extract<31:24>(v7753)
  t806 = extract<23:16>(v7753)
  t807 = extract<15:8>(v7753)
  t808 = extract<63:56>(v7772)
  t809 = extract<55:48>(v7772)
  t810 = extract<47:40>(v7772)
  t811 = extract<39:32>(v7772)
  t812 = extract<31:24>(v7772)
  t813 = extract<23:16>(v7772)
  t814 = extract<15:8>(v7772)
  t815 = extract<31:0>(v7990)
  t816 = extract<63:56>(v8181)
  t817 = extract<55:48>(v8181)
  t818 = extract<47:40>(v8181)
  t819 = extract<39:32>(v8181)
  t820 = extract<31:24>(v8181)
  t821 = extract<23:16>(v8181)
  t822 = extract<15:8>(v8181)
  t823 = extract<63:56>(v7938)
  t824 = extract<55:48>(v7938)
  t825 = extract<47:40>(v7938)
  t826 = extract<39:32>(v7938)
  t827 = extract<31:24>(v7938)
  t828 = extract<23:16>(v7938)
  t829 = extract<15:8>(v7938)
  t830 = (v8408 - v8415)
  t831 = (extract<31:0>(v8447) & extract<31:0>(v8346))
  t832 = extract<63:56>(v8450)
  t833 = extract<55:48>(v8450)
  t834 = extract<47:40>(v8450)
  t835 = extract<39:32>(v8450)
  t836 = extract<31:24>(v8449)
  t837 = extract<23:16>(v8449)
  t838 = extract<15:8>(v8449)
  t839 = (v8730 - v8737)
  t840 = (extract<31:0>(v8749) & extract<31:0>(v8675))
  t841 = extract<63:56>(v8752)
  t842 = extract<55:48>(v8752)
  t843 = extract<47:40>(v8752)
  t844 = extract<39:32>(v8752)
  t845 = extract<31:24>(v8751)
  t846 = extract<23:16>(v8751)
  t847 = extract<15:8>(v8751)
  t848 = extract<31:0>(v7874)
  t849 = (v9049 & extract<31:0>(v7440))
  t850 = extract<63:56>(v9053)
  t851 = extract<55:48>(v9053)
  t852 = extract<47:40>(v9053)
  t853 = extract<39:32>(v9053)
  t854 = extract<31:24>(v9052)
  t855 = extract<23:16>(v9052)
  t856 = extract<15:8>(v9052)
  t857 = extract<63:56>(v9336)
  t858 = extract<55:48>(v9336)
  t859 = extract<47:40>(v9336)
  t860 = extract<39:32>(v9336)
  t861 = extract<31:24>(v9336)
  t862 = extract<23:16>(v9336)
  t863 = extract<15:8>(v9336)
  t864 = extract<31:0>(v9586)
  t865 = ((((~(v7503) & ~(v7507)) == 1) ? 0x1 : 0x0) & v7884)
  t866 = zext<?>(v9598)
  t867 = extract<63:56>(v9600)
  t868 = extract<55:48>(v9600)
  t869 = extract<47:40>(v9600)
  t870 = extract<39:32>(v9600)
  t871 = extract<31:24>(v9599)
  t872 = extract<23:16>(v9599)
  t873 = extract<15:8>(v9599)
  t874 = extract<63:56>(v9780)
  t875 = extract<55:48>(v9780)
  t876 = extract<47:40>(v9780)
  t877 = extract<39:32>(v9780)
  t878 = extract<31:24>(v9780)
  t879 = extract<23:16>(v9780)
  t880 = extract<15:8>(v9780)
  t881 = extract<63:56>(v9863)
  t882 = extract<55:48>(v9863)
  t883 = extract<47:40>(v9863)
  t884 = extract<39:32>(v9863)
  t885 = extract<31:24>(v9863)
  t886 = extract<23:16>(v9863)
  t887 = extract<15:8>(v9863)
  t888 = extract<31:0>(v9938)
  t889 = (~(extract<7:0>(v9938)) | ((v7482 == 1) ? 0x1 : 0x0))
  t890 = zext<?>(v9959)
  t891 = (v9960 & 0x1)
  t892 = extract<63:56>(v9982)
  t893 = extract<55:48>(v9982)
  t894 = extract<47:40>(v9982)
  t895 = extract<39:32>(v9982)
  t896 = extract<31:24>(v9982)
  t897 = extract<23:16>(v9982)
  t898 = extract<15:8>(v9982)
  t899 = extract<63:56>(v10055)
  t900 = extract<55:48>(v10055)
  t901 = extract<47:40>(v10055)
  t902 = extract<39:32>(v10055)
  t903 = extract<31:24>(v10055)
  t904 = extract<23:16>(v10055)
  t905 = extract<15:8>(v10055)
  t906 = extract<63:56>(v10142)
  t907 = extract<55:48>(v10142)
  t908 = extract<47:40>(v10142)
  t909 = extract<39:32>(v10142)
  t910 = extract<31:24>(v10142)
  t911 = extract<23:16>(v10142)
  t912 = extract<15:8>(v10142)
  t913 = (v10163 - 0x30)
  t914 = (extract<31:0>(v10170) + zext<?>(v10179))
  t915 = extract<63:56>(v10222)
  t916 = extract<55:48>(v10222)
  t917 = extract<47:40>(v10222)
  t918 = extract<39:32>(v10222)
  t919 = extract<31:24>(v10222)
  t920 = extract<23:16>(v10222)
  t921 = extract<15:8>(v10222)
  t922 = extract<63:56>(v10257)
  t923 = extract<55:48>(v10257)
  t924 = extract<47:40>(v10257)
  t925 = extract<39:32>(v10257)
  t926 = extract<31:24>(v10257)
  t927 = extract<23:16>(v10257)
  t928 = extract<15:8>(v10257)
  t929 = extract<63:56>(v10342)
  t930 = extract<55:48>(v10342)
  t931 = extract<47:40>(v10342)
  t932 = extract<39:32>(v10342)
  t933 = extract<31:24>(v10342)
  t934 = extract<23:16>(v10342)
  t935 = extract<15:8>(v10342)
  t936 = extract<63:56>(v10487)
  t937 = extract<55:48>(v10487)
  t938 = extract<47:40>(v10487)
  t939 = extract<39:32>(v10487)
  t940 = extract<31:24>(v10487)
  t941 = extract<23:16>(v10487)
  t942 = extract<15:8>(v10487)
  t943 = extract<63:56>(v10724)
  t944 = extract<55:48>(v10724)
  t945 = extract<47:40>(v10724)
  t946 = extract<39:32>(v10724)
  t947 = extract<31:24>(v10724)
  t948 = extract<23:16>(v10724)
  t949 = extract<15:8>(v10724)
  t950 = extract<63:56>(v10732)
  t951 = extract<55:48>(v10732)
  t952 = extract<47:40>(v10732)
  t953 = extract<39:32>(v10732)
  t954 = extract<31:24>(v10732)
  t955 = extract<23:16>(v10732)
  t956 = extract<15:8>(v10732)
  t957 = extract<63:56>(v10764)
  t958 = extract<55:48>(v10764)
  t959 = extract<47:40>(v10764)
  t960 = extract<39:32>(v10764)
  t961 = extract<31:24>(v10764)
  t962 = extract<23:16>(v10764)
  t963 = extract<15:8>(v10764)
  t964 = extract<63:56>(v10762)
  t965 = extract<55:48>(v10762)
  t966 = extract<47:40>(v10762)
  t967 = extract<39:32>(v10762)
  t968 = extract<31:24>(v10762)
  t969 = extract<23:16>(v10762)
  t970 = extract<15:8>(v10762)
  t971 = extract<31:0>(v10718)
  t972 = (v10925 - v10941)
  t973 = (extract<31:0>(v10897) * 0x7d14)
  t974 = (v10958 ^ 0x11aa)
  t975 = (v10963 + extract<31:0>(v10956))
  t976 = extract<15:8>(v10956)
  t977 = extract<15:0>(v10956)
  t978 = extract<15:8>(v10971)
  t979 = extract<7:0>(v10971)
  t980 = extract<15:0>(v10971)
  t981 = extract<63:56>(v10742)
  t982 = extract<55:48>(v10742)
  t983 = extract<47:40>(v10742)
  t984 = extract<39:32>(v10742)
  t985 = extract<31:24>(v10742)
  t986 = extract<23:16>(v10742)
  t987 = extract<15:8>(v10742)
  t988 = extract<7:0>(v11080)
  t989 = (0x2 * extract<7:0>(v11080))
  t990 = (0x3 * extract<7:0>(v11080))
  t991 = (0x4 * extract<7:0>(v11080))
  t992 = (0x5 * extract<7:0>(v11080))
  t993 = (0x6 * extract<7:0>(v11080))
  t994 = (0x7 * extract<7:0>(v11080))
  t995 = (0x8 * extract<7:0>(v11080))
  t996 = (0x9 * extract<7:0>(v11080))
  t997 = (0xa * extract<7:0>(v11080))
  t998 = (0xb * extract<7:0>(v11080))
  t999 = (0xc * extract<7:0>(v11080))
  t1000 = (0xd * extract<7:0>(v11080))
  t1001 = (0xe * extract<7:0>(v11080))
  t1002 = (0xf * extract<7:0>(v11080))
  t1003 = (0x10 * extract<7:0>(v11080))
  t1004 = (0x11 * extract<7:0>(v11080))
  t1005 = (0x12 * extract<7:0>(v11080))
  t1006 = (0x13 * extract<7:0>(v11080))
  t1007 = (0x14 * extract<7:0>(v11080))
  t1008 = (0x15 * extract<7:0>(v11080))
  t1009 = (0x16 * extract<7:0>(v11080))
  t1010 = (0x17 * extract<7:0>(v11080))
  t1011 = (0x18 * extract<7:0>(v11080))
  t1012 = (0x19 * extract<7:0>(v11080))
  t1013 = (0x1a * extract<7:0>(v11080))
  t1014 = (0x1b * extract<7:0>(v11080))
  t1015 = (0x1c * extract<7:0>(v11080))
  t1016 = (0x1d * extract<7:0>(v11080))
  t1017 = (0x1e * extract<7:0>(v11080))
  t1018 = (0x1f * extract<7:0>(v11080))
  t1019 = (0x20 * extract<7:0>(v11080))
  t1020 = (0x21 * extract<7:0>(v11080))
  t1021 = (0x22 * extract<7:0>(v11080))
  t1022 = (0x23 * extract<7:0>(v11080))
  t1023 = (0x24 * extract<7:0>(v11080))
  t1024 = (0x25 * extract<7:0>(v11080))
  t1025 = (0x26 * extract<7:0>(v11080))
  t1026 = (0x27 * extract<7:0>(v11080))
  t1027 = (0x28 * extract<7:0>(v11080))
  t1028 = (0x29 * extract<7:0>(v11080))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14020bf5d: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1419af0bf: mov rbp, rsp
    rbp = v2770;

    // 0x1419af0c9: mov rbx, qword ptr [r12 + 0x158]
    rbx = v2059;

    // 0x1419af0d1: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1419af0e2: mov r14d, ebx
    r14 = t1;

    // 0x1419af0e5: and r14d, eax
    r14 = t2;

    // 0x1419af0e8: lea ecx, [rbx + 0x28]
    rcx = t3;

    // 0x1419af0eb: and ecx, eax
    rcx = t4;

    // 0x1419af0ed: mov rdx, rbx
    rdx = v2792;

    // 0x1419af0f0: shr rdx, 0x18
    rdx = t5;

    // 0x1419af0f4: mov esi, edx
    rsi = t6;

    // 0x1419af0f6: mov rdi, rdx
    rdi = v2833;

    // 0x1419af0f9: and esi, eax
    rsi = t7;

    // 0x1419af108: setb al
    rax = t8;

    // 0x1419af10b: add edx, eax
    rdx = t9;

    // 0x1419af10d: mov r10, rdi
    r10 = v2843;

    // 0x1419af110: mov rdi, rdx
    rdi = v2880;

    // 0x1419af113: shl rdi, 0x18
    rdi = t10;

    // 0x1419af117: or rcx, rdi
    rcx = t11;

    // 0x1419af11a: mov rdi, rbx
    rdi = v2792;

    // 0x1419af11d: shr rdi, 0x30
    rdi = t12;

    // 0x1419af121: mov r8, rdi
    r8 = v2908;

    // 0x1419af12c: sete dil
    rdi = t13;

    // 0x1419af130: and edi, eax
    rdi = t14;

    // 0x1419af132: add edi, r8d
    rdi = t15;

    // 0x1419af135: mov r15, r8
    r15 = v2915;

    // 0x1419af138: shl rdi, 0x30
    rdi = t16;

    // 0x1419af146: and rcx, r9
    rcx = t17;

    // 0x1419af149: or rcx, rdi
    rcx = t18;

    // 0x1419af166: sub rdi, rcx
    rdi = t19;

    // 0x1419af169: imul rdi, rdx
    rdi = v3007;

    // 0x1419af16d: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1419af178: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1419af18d: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1419af199: mov rax, qword ptr [r12 + 0xc0]
    rax = v2390;

    // 0x1419af1a5: mov rax, qword ptr [r12 + 0xf0]
    rax = v2406;

    // 0x1419af1b4: mov rax, qword ptr [r12 + 0x100]
    rax = v2055;

    // 0x1419af1c0: mov r8, qword ptr [r12 + 0x150]
    r8 = v2403;

    // 0x1419af1cc: mov r8, qword ptr [r12 + 0x170]
    r8 = v2049;

    // 0x1419af1df: lea eax, [rbx + 0x20]
    rax = t20;

    // 0x1419af1e9: and eax, esi
    rax = t21;

    // 0x1419af1f0: setb cl
    rcx = t22;

    // 0x1419af1f3: lea edi, [rcx + r10]
    rdi = t23;

    // 0x1419af1f7: mov rsi, r10
    rsi = v2888;

    // 0x1419af201: mov r8, rdi
    r8 = v3178;

    // 0x1419af204: shl r8, 0x18
    r8 = t24;

    // 0x1419af208: or rax, r8
    rax = t25;

    // 0x1419af214: sete r8b
    r8 = t26;

    // 0x1419af218: and r8d, ecx
    r8 = t27;

    // 0x1419af21b: add r8d, r15d
    r8 = t28;

    // 0x1419af21e: mov r13, r15
    r13 = v2950;

    // 0x1419af228: shl r8, 0x30
    r8 = t29;

    // 0x1419af22c: and rax, r9
    rax = t30;

    // 0x1419af22f: mov r15, r9
    r15 = v2959;

    // 0x1419af23c: mov r10, r11
    r10 = v3136;

    // 0x1419af23f: xor r10, r9
    r10 = v3271;

    // 0x1419af246: mov rcx, r10
    rcx = v3282;

    // 0x1419af24d: mov rdi, r10
    rdi = v3282;

    // 0x1419af257: or rax, r8
    rax = t31;

    // 0x1419af26b: mov r9, r11
    r9 = v3136;

    // 0x1419af26e: xor r9, r8
    r9 = v3329;

    // 0x1419af275: mov rcx, r9
    rcx = v3340;

    // 0x1419af27c: mov rdx, r9
    rdx = v3340;

    // 0x1419af2a7: mov r9, r11
    r9 = v3136;

    // 0x1419af2ae: xor r9, rdi
    r9 = v3396;

    // 0x1419af2b5: mov rcx, r9
    rcx = v3418;

    // 0x1419af2bc: mov r10, r9
    r10 = v3418;

    // 0x1419af2e3: or rcx, r8
    rcx = v3389;

    // 0x1419af2f4: mov r9, r11
    r9 = v3136;

    // 0x1419af2f7: xor r9, r8
    r9 = v3501;

    // 0x1419af2fe: mov rcx, r9
    rcx = v3512;

    // 0x1419af305: mov r10, r9
    r10 = v3512;

    // 0x1419af33b: mov rcx, rdi
    rcx = v3591;

    // 0x1419af345: sub rcx, rax
    rcx = t32;

    // 0x1419af348: imul rcx, rdx
    rcx = v3606;

    // 0x1419af350: sub r9, rax
    r9 = t33;

    // 0x1419af353: sub r9, rcx
    r9 = t34;

    // 0x1419af356: add rcx, rax
    rcx = t35;

    // 0x1419af359: mov r11, qword ptr [rbp - 8]
    r11 = v2992;

    // 0x1419af35d: imul r9, r11
    r9 = v3628;

    // 0x1419af361: lea r8d, [rbx + 0x22]
    r8 = t36;

    // 0x1419af36a: and r8d, eax
    r8 = t37;

    // 0x1419af370: mov r10d, esi
    r10 = t38;

    // 0x1419af373: adc r10d, 0
    r10 = t39;

    // 0x1419af377: mov ebx, r10d
    rbx = t39;

    // 0x1419af37a: shl r10, 0x18
    r10 = t40;

    // 0x1419af37e: or r8, r10
    r8 = t41;

    // 0x1419af381: and ebx, eax
    rbx = t42;

    // 0x1419af386: mov esi, r13d
    rsi = t43;

    // 0x1419af389: adc si, 0
    rsi = t44;

    // 0x1419af392: movzx r9d, si
    r9 = t45;

    // 0x1419af396: shl r9, 0x30
    r9 = t46;

    // 0x1419af39a: and r8, r15
    r8 = t47;

    // 0x1419af3a7: mov rbx, rax
    rbx = v3726;

    // 0x1419af3aa: xor rbx, r10
    rbx = v3746;

    // 0x1419af3b1: mov rcx, rbx
    rcx = v3757;

    // 0x1419af3b8: mov rsi, rbx
    rsi = v3757;

    // 0x1419af3c2: or r8, r9
    r8 = t48;

    // 0x1419af3d6: mov rdx, rax
    rdx = v3726;

    // 0x1419af3d9: mov r10, rax
    r10 = v3726;

    // 0x1419af3dc: xor r10, r9
    r10 = v3804;

    // 0x1419af3e3: mov rcx, r10
    rcx = v3817;

    // 0x1419af3ea: mov r14, r10
    r14 = v3817;

    // 0x1419af41c: mov r9, rdx
    r9 = v3806;

    // 0x1419af423: xor r9, rsi
    r9 = v3884;

    // 0x1419af42a: mov rcx, r9
    rcx = v3906;

    // 0x1419af431: mov r10, r9
    r10 = v3906;

    // 0x1419af459: mov rsi, rdi
    rsi = v3591;

    // 0x1419af45c: sub rsi, r8
    rsi = t49;

    // 0x1419af461: or rcx, rax
    rcx = v3866;

    // 0x1419af471: mov r10, rdx
    r10 = v3806;

    // 0x1419af474: xor r10, r9
    r10 = v3999;

    // 0x1419af47b: mov rcx, r10
    rcx = v4010;

    // 0x1419af482: mov r15, r10
    r15 = v4010;

    // 0x1419af4b8: or rax, qword ptr [rbp - 0x38]
    rax = v4081;

    // 0x1419af4c0: imul rsi, rax
    rsi = v3975;

    // 0x1419af4c8: sub rcx, r8
    rcx = t50;

    // 0x1419af4cb: add r8, rsi
    r8 = t51;

    // 0x1419af4ce: sub rcx, rsi
    rcx = t52;

    // 0x1419af4d1: imul rcx, r11
    rcx = v4139;

    // 0x1419af4e4: mov r9, r11
    r9 = v4151;

    // 0x1419af4e7: xor r9, r8
    r9 = v4153;

    // 0x1419af4ee: mov rcx, r9
    rcx = v4164;

    // 0x1419af4f5: mov rsi, r9
    rsi = v4164;

    // 0x1419af4fc: shr rsi, cl
    rsi = v4179;

    // 0x1419af510: mov rbx, r11
    rbx = v4151;

    // 0x1419af513: xor rbx, r9
    rbx = v4204;

    // 0x1419af51a: mov rcx, rbx
    rcx = v4215;

    // 0x1419af521: mov r8, rbx
    r8 = v4215;

    // 0x1419af53f: mov rbx, r11
    rbx = v4151;

    // 0x1419af542: xor rbx, r9
    rbx = v4262;

    // 0x1419af549: mov rcx, rbx
    rcx = v4273;

    // 0x1419af550: mov r15, rbx
    r15 = v4273;

    // 0x1419af567: mov r10, rcx
    r10 = v4304;

    // 0x1419af599: mov rdx, qword ptr [rbp - 0x18]
    rdx = v2794;

    // 0x1419af5aa: mov rax, qword ptr [rbp - 0x30]
    rax = v3058;

    // 0x1419af5b9: or rcx, r10
    rcx = v4311;

    // 0x1419af5d0: mov r12, r11
    r12 = v4151;

    // 0x1419af5d3: xor r12, r15
    r12 = v4417;

    // 0x1419af5da: mov rcx, r12
    rcx = v4439;

    // 0x1419af5e1: mov r13, r12
    r13 = v4439;

    // 0x1419af624: mov rax, qword ptr [rbp - 0x50]
    rax = v4099;

    // 0x1419af62f: imul rdi, rax
    rdi = v4393;

    // 0x1419af639: imul rsi, qword ptr [rbp - 8]
    rsi = v4578;

    // 0x1419af670: mov r15, qword ptr [rbp - 0x60]
    r15 = v3097;

    // 0x1419af674: mov rsi, r15
    rsi = v4646;

    // 0x1419af677: xor rsi, rax
    rsi = t53;

    // 0x1419af67a: imul rsi, rax
    rsi = t54;

    // 0x1419af67e: mov rcx, rsi
    rcx = v4657;

    // 0x1419af681: shr rcx, 0x3c
    rcx = t55;

    // 0x1419af685: mov r13, rsi
    r13 = v4657;

    // 0x1419af688: shr r13, 0x20
    r13 = t56;

    // 0x1419af68c: shr r13, cl
    r13 = t57;

    // 0x1419af699: mov rbx, r15
    rbx = v4646;

    // 0x1419af69c: xor rbx, rdi
    rbx = t58;

    // 0x1419af69f: imul rbx, rdi
    rbx = t59;

    // 0x1419af6a3: mov rcx, rbx
    rcx = v4697;

    // 0x1419af6a6: shr rcx, 0x3c
    rcx = t60;

    // 0x1419af6aa: mov rdx, rbx
    rdx = v4697;

    // 0x1419af6ad: shr rdx, 0x20
    rdx = t61;

    // 0x1419af6b1: shr rdx, cl
    rdx = t62;

    // 0x1419af6b4: xor r13, rsi
    r13 = t63;

    // 0x1419af6b7: imul r13, rax
    r13 = t64;

    // 0x1419af6bb: xor rdx, rbx
    rdx = t65;

    // 0x1419af6be: imul rdx, rdi
    rdx = t66;

    // 0x1419af6cc: mov rdi, r15
    rdi = v4646;

    // 0x1419af6cf: xor rdi, rsi
    rdi = t67;

    // 0x1419af6d2: imul rdi, rsi
    rdi = t68;

    // 0x1419af6d6: mov rcx, rdi
    rcx = v4759;

    // 0x1419af6d9: shr rcx, 0x3c
    rcx = t69;

    // 0x1419af6dd: mov rax, rdi
    rax = v4759;

    // 0x1419af6e0: shr rax, 0x20
    rax = t70;

    // 0x1419af6e4: shr rax, cl
    rax = t71;

    // 0x1419af6e7: xor rax, rdi
    rax = t72;

    // 0x1419af6ea: imul rax, rsi
    rax = t73;

    // 0x1419af6ee: xor rax, rdx
    rax = t74;

    // 0x1419af6fb: mov rdi, r15
    rdi = v4646;

    // 0x1419af6fe: xor rdi, rsi
    rdi = t75;

    // 0x1419af701: imul rdi, rsi
    rdi = t76;

    // 0x1419af705: mov rcx, rdi
    rcx = v4817;

    // 0x1419af708: shr rcx, 0x3c
    rcx = t77;

    // 0x1419af70c: mov rbx, rdi
    rbx = v4817;

    // 0x1419af70f: shr rbx, 0x20
    rbx = t78;

    // 0x1419af713: shr rbx, cl
    rbx = t79;

    // 0x1419af720: xor rcx, rax
    rcx = t80;

    // 0x1419af723: xor rbx, rdi
    rbx = t81;

    // 0x1419af726: imul rbx, rsi
    rbx = t82;

    // 0x1419af72a: xor rbx, rdx
    rbx = t83;

    // 0x1419af737: xor rax, rbx
    rax = t84;

    // 0x1419af73a: xor r13, rdx
    r13 = t85;

    // 0x1419af747: add r10, r13
    r10 = t86;

    // 0x1419af74c: or rax, rcx
    rax = t87;

    // 0x1419af74f: sete bl
    rbx = t88;

    // 0x1419af75c: mov rdi, r15
    rdi = v4646;

    // 0x1419af75f: xor rdi, rax
    rdi = t89;

    // 0x1419af762: imul rdi, rax
    rdi = t90;

    // 0x1419af766: mov rcx, rdi
    rcx = v4926;

    // 0x1419af769: shr rcx, 0x3c
    rcx = t91;

    // 0x1419af76d: mov r12, rdi
    r12 = v4926;

    // 0x1419af770: shr r12, 0x20
    r12 = t92;

    // 0x1419af774: shr r12, cl
    r12 = t93;

    // 0x1419af777: xor r12, rdi
    r12 = t94;

    // 0x1419af77a: imul r12, rax
    r12 = t95;

    // 0x1419af77e: xor r12, rdx
    r12 = t96;

    // 0x1419af793: sete cl
    rcx = t97;

    // 0x1419af796: and ecx, ebx
    rcx = t98;

    // 0x1419af798: mov rdi, rcx
    rdi = v4988;

    // 0x1419af7a9: xor r11, rdx
    r11 = v5008;

    // 0x1419af7b0: mov rcx, r11
    rcx = v5017;

    // 0x1419af7b7: mov rsi, r11
    rsi = v5017;

    // 0x1419af7d2: imul r10, rdi
    r10 = t99;

    // 0x1419af7d6: mov rcx, rsi
    rcx = v5057;

    // 0x1419af7d9: sub rcx, r10
    rcx = t100;

    // 0x1419af7e6: add r8, rcx
    r8 = t101;

    // 0x1419af7f3: mov rdi, qword ptr [rbp - 0x68]
    rdi = v3806;

    // 0x1419af7f7: xor rdi, rdx
    rdi = v5099;

    // 0x1419af7fe: mov rcx, rdi
    rcx = v5110;

    // 0x1419af805: mov rsi, rdi
    rsi = v5110;

    // 0x1419af820: imul r8, qword ptr [rbp - 0x48]
    r8 = v5091;

    // 0x1419af82c: add r8, r10
    r8 = t102;

    // 0x1419af82f: mov rcx, rsi
    rcx = v5150;

    // 0x1419af832: sub rcx, r8
    rcx = t103;

    // 0x1419af83f: add rdi, rcx
    rdi = t104;

    // 0x1419af842: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3136;

    // 0x1419af846: xor rdx, rax
    rdx = v4915;

    // 0x1419af84d: mov rcx, rdx
    rcx = v5220;

    // 0x1419af854: mov rsi, rdx
    rsi = v5220;

    // 0x1419af870: imul rdi, qword ptr [rbp - 0x10]
    rdi = v5203;

    // 0x1419af87c: add r8, rdi
    r8 = t105;

    // 0x1419af87f: mov rax, rsi
    rax = v5260;

    // 0x1419af882: sub rax, r8
    rax = t106;

    // 0x1419af893: add r15, rax
    r15 = t107;

    // 0x1419af896: imul r15, qword ptr [rbp - 0x38]
    r15 = v5324;

    // 0x1419af8a5: sub r12, r8
    r12 = t108;

    // 0x1419af8a8: sub r12, r15
    r12 = t109;

    // 0x1419af8b5: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v3084;

    // 0x1419af8bc: mov rdi, rbx
    rdi = v5356;

    // 0x1419af8bf: xor rdi, r8
    rdi = v5354;

    // 0x1419af8c6: mov rcx, rdi
    rcx = v5367;

    // 0x1419af8cd: mov rsi, rdi
    rsi = v5367;

    // 0x1419af8e1: mov rdx, rbx
    rdx = v5356;

    // 0x1419af8e4: xor rdx, r11
    rdx = v5396;

    // 0x1419af8eb: mov rcx, rdx
    rcx = v5407;

    // 0x1419af8f2: mov rax, rdx
    rax = v5407;

    // 0x1419af924: mov rdi, rbx
    rdi = v5356;

    // 0x1419af927: xor rdi, rax
    rdi = v5474;

    // 0x1419af92e: mov rcx, rdi
    rcx = v5485;

    // 0x1419af935: mov r8, rdi
    r8 = v5485;

    // 0x1419af956: mov rcx, qword ptr [rbp - 0x18]
    rcx = v2794;

    // 0x1419af95a: mov r11, qword ptr [rbp - 8]
    r11 = v2992;

    // 0x1419af965: imul r12, rcx
    r12 = v5346;

    // 0x1419af969: or rax, rdx
    rax = v5467;

    // 0x1419af979: mov rdi, rbx
    rdi = v5356;

    // 0x1419af97c: xor rdi, rdx
    rdi = v5576;

    // 0x1419af983: mov rcx, rdi
    rcx = v5587;

    // 0x1419af98a: mov r8, rdi
    r8 = v5587;

    // 0x1419af99e: mov r14, qword ptr [rbp - 0x98]
    r14 = v4625;

    // 0x1419af9e0: mov rdx, rbx
    rdx = v5356;

    // 0x1419af9e3: xor rdx, rax
    rdx = v5692;

    // 0x1419af9ea: mov rcx, rdx
    rcx = v5703;

    // 0x1419af9f1: mov r14, rdx
    r14 = v5703;

    // 0x1419afa05: mov rax, r14
    rax = v5743;

    // 0x1419afa08: sub rax, qword ptr [rbp - 0x20]
    rax = t110;

    // 0x1419afa0c: sub rax, r15
    rax = t111;

    // 0x1419afa0f: sub rax, r12
    rax = t112;

    // 0x1419afa1c: mov rbx, qword ptr [rbp - 0x40]
    rbx = v3045;

    // 0x1419afa20: mov r8, rbx
    r8 = v5778;

    // 0x1419afa2a: mov rcx, r8
    rcx = v5789;

    // 0x1419afa31: mov rdi, r8
    rdi = v5789;

    // 0x1419afa45: add r11, rax
    r11 = t113;

    // 0x1419afa59: mov rsi, rbx
    rsi = v5778;

    // 0x1419afa63: mov rcx, rsi
    rcx = v5850;

    // 0x1419afa6a: mov r8, rsi
    r8 = v5850;

    // 0x1419afa95: mov r8, rbx
    r8 = v5778;

    // 0x1419afa9f: mov rcx, r8
    rcx = v5917;

    // 0x1419afaa6: mov rax, r8
    rax = v5917;

    // 0x1419afac4: mov rdx, rbx
    rdx = v5778;

    // 0x1419aface: mov rcx, rdx
    rcx = v5975;

    // 0x1419afad5: mov r8, rdx
    r8 = v5975;

    // 0x1419afb06: mov r8, qword ptr [rbp - 0x28]
    r8 = v5674;

    // 0x1419afb0a: imul r11, r8
    r11 = v5820;

    // 0x1419afb1c: mov r9, rax
    r9 = v6064;

    // 0x1419afb30: mov rcx, rbx
    rcx = v6082;

    // 0x1419afb37: mov rdx, rbx
    rdx = v6082;

    // 0x1419afb4b: sub rdx, qword ptr [rbp - 0x20]
    rdx = t114;

    // 0x1419afb4f: sub rdx, r15
    rdx = t115;

    // 0x1419afb52: sub rdx, r12
    rdx = t116;

    // 0x1419afb55: sub rdx, r11
    rdx = t117;

    // 0x1419afb62: add rax, rdx
    rax = t118;

    // 0x1419afb65: add r10, qword ptr [rbp - 0x88]
    r10 = t119;

    // 0x1419afb6c: add r10, qword ptr [rbp - 0xa0]
    r10 = t120;

    // 0x1419afb73: add r10, qword ptr [rbp - 0x90]
    r10 = t121;

    // 0x1419afb7a: add r10, r15
    r10 = t122;

    // 0x1419afb7d: add r10, r12
    r10 = t123;

    // 0x1419afb80: add r10, r11
    r10 = t124;

    // 0x1419afb8d: add rcx, r10
    rcx = t125;

    // 0x1419afb98: add rcx, rax
    rcx = v6221;

    // 0x1419afb9f: mov rax, qword ptr [rbp - 0x120]
    rax = v3032;

    // 0x1419afba6: mov rcx, qword ptr [rbp - 0x60]
    rcx = v3097;

    // 0x1419afbaa: sub rax, rcx
    rax = t126;

    // 0x1419afbad: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3573;

    // 0x1419afbb5: mov r10, r8
    r10 = v6047;

    // 0x1419afbb8: or r10, r9
    r10 = v6284;

    // 0x1419afbc2: mov r8, rdx
    r8 = v6293;

    // 0x1419afbc5: mov rsi, qword ptr [rbp - 0x30]
    rsi = v4988;

    // 0x1419afbc9: or r8, rsi
    r8 = t127;

    // 0x1419afbcc: or r8, qword ptr [rbp - 0x10]
    r8 = t128;

    // 0x1419afbd0: mov rdx, qword ptr [rbp - 0x48]
    rdx = v4510;

    // 0x1419afbd4: or r8, rdx
    r8 = t129;

    // 0x1419afbd7: imul r8, rax
    r8 = t130;

    // 0x1419afbdb: add r8, rcx
    r8 = t131;

    // 0x1419afbe8: imul rcx, qword ptr [rbp - 0x80]
    rcx = t132;

    // 0x1419afbed: mov r15, qword ptr [rbp - 0xe8]
    r15 = v3311;

    // 0x1419afbf4: sub rcx, r15
    rcx = t133;

    // 0x1419afbf7: imul rcx, rsi
    rcx = t134;

    // 0x1419afbfb: lea rsi, [rcx + r15]
    rsi = t135;

    // 0x1419afc09: imul r15, r12
    r15 = t136;

    // 0x1419afc0d: sub r15, rcx
    r15 = t137;

    // 0x1419afc10: imul r15, rdx
    r15 = v6378;

    // 0x1419afc14: add r15, rsi
    r15 = t138;

    // 0x1419afc21: mov rax, qword ptr [rbp - 0x68]
    rax = v3806;

    // 0x1419afc25: mov r11, rax
    r11 = v6400;

    // 0x1419afc28: xor r11, rsi
    r11 = v6398;

    // 0x1419afc2f: mov rcx, r11
    rcx = v6411;

    // 0x1419afc36: mov rdi, r11
    rdi = v6411;

    // 0x1419afc4d: xor rax, r11
    rax = v6447;

    // 0x1419afc54: mov rcx, rax
    rcx = v6456;

    // 0x1419afc5b: mov rbx, rax
    rbx = v6456;

    // 0x1419afc96: mov rcx, qword ptr [rbp - 0xf8]
    rcx = v2792;

    // 0x1419afc9d: add ecx, esi
    rcx = t139;

    // 0x1419afc9f: and ecx, eax
    rcx = t140;

    // 0x1419afca1: mov r11, rsi
    r11 = v6518;

    // 0x1419afcb1: seta bl
    rbx = t141;

    // 0x1419afcb4: mov r9, qword ptr [rbp - 0x108]
    r9 = v2888;

    // 0x1419afcbb: add r9d, ebx
    r9 = t142;

    // 0x1419afcbe: add r11d, r9d
    r11 = t142;

    // 0x1419afcc1: and eax, r11d
    rax = t143;

    // 0x1419afcc4: shl r11, 0x18
    r11 = t144;

    // 0x1419afcc8: or rcx, r11
    rcx = t145;

    // 0x1419afccf: add esi, dword ptr [rbp - 0x118]
    rsi = t146;

    // 0x1419afcd9: seta dil
    rdi = t147;

    // 0x1419afce6: sete al
    rax = t148;

    // 0x1419afce9: and eax, ebx
    rax = t149;

    // 0x1419afceb: or eax, edi
    rax = t150;

    // 0x1419afced: add eax, esi
    rax = t151;

    // 0x1419afcf9: and rcx, rdx
    rcx = t152;

    // 0x1419afcfc: shl rax, 0x30
    rax = t153;

    // 0x1419afd00: or rcx, rax
    rcx = t154;

    // 0x1419afd06: imul r12, rcx
    r12 = t155;

    // 0x1419afd0a: sub r12, r15
    r12 = t156;

    // 0x1419afd0d: mov r11, qword ptr [rbp - 0x10]
    r11 = v4081;

    // 0x1419afd11: imul r12, r11
    r12 = v6740;

    // 0x1419afd1f: mov rsi, qword ptr [rbp - 0x80]
    rsi = v3110;

    // 0x1419afd23: imul rax, rsi
    rax = t157;

    // 0x1419afd27: sub rax, r15
    rax = t158;

    // 0x1419afd2a: sub rsi, r15
    rsi = t159;

    // 0x1419afd2d: lea rcx, [r15 + r12]
    rcx = t160;

    // 0x1419afd31: sub rax, r12
    rax = t161;

    // 0x1419afd34: sub rsi, r12
    rsi = t162;

    // 0x1419afd37: mov r9, qword ptr [rbp - 0x38]
    r9 = v3573;

    // 0x1419afd3b: imul rax, r9
    rax = v6780;

    // 0x1419afd3f: add rcx, rax
    rcx = t163;

    // 0x1419afd42: sub rsi, rax
    rsi = t164;

    // 0x1419afd45: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5545;

    // 0x1419afd4c: imul rsi, r10
    rsi = v6810;

    // 0x1419afd50: add rsi, rcx
    rsi = t165;

    // 0x1419afd53: mov rdi, rsi
    rdi = v6831;

    // 0x1419afd56: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v4488;

    // 0x1419afd5d: or rcx, qword ptr [rbp - 0xd0]
    rcx = v4304;

    // 0x1419afd64: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3123;

    // 0x1419afd6b: mov rdx, qword ptr [rbp - 0x70]
    rdx = v3136;

    // 0x1419afd6f: sub rsi, rdx
    rsi = v6850;

    // 0x1419afd74: or rcx, qword ptr [rbp - 0xd8]
    rcx = v4344;

    // 0x1419afd7e: mov r10, qword ptr [rbp - 0xf0]
    r10 = v4059;

    // 0x1419afd85: or r10, qword ptr [rbp - 0x100]
    r10 = v3866;

    // 0x1419afd8e: or r10, qword ptr [rbp - 0x110]
    r10 = v3955;

    // 0x1419afd95: mov r12, qword ptr [rbp - 0xe0]
    r12 = v2673;

    // 0x1419afd9c: mov r10, qword ptr [rbp - 0x40]
    r10 = v6244;

    // 0x1419afdb4: mov r15, qword ptr [rbp - 0x30]
    r15 = v4988;

    // 0x1419afdbd: or rax, qword ptr [rbp - 0x20]
    rax = v6293;

    // 0x1419afdc1: imul rax, rsi
    rax = v6854;

    // 0x1419afdc5: add rax, rdx
    rax = v6963;

    // 0x1419afdd0: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v5057;

    // 0x1419afdd7: sub rcx, r13
    rcx = t166;

    // 0x1419afde4: add rax, rcx
    rax = t167;

    // 0x1419afde7: imul rax, qword ptr [rbp - 0x48]
    rax = v6998;

    // 0x1419afdec: lea rdx, [rax + r13]
    rdx = t168;

    // 0x1419afdf0: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v5150;

    // 0x1419afdf7: sub rsi, rdx
    rsi = t169;

    // 0x1419afe04: add rcx, rsi
    rcx = t170;

    // 0x1419afe07: imul rcx, r11
    rcx = v7024;

    // 0x1419afe0b: add rdx, rcx
    rdx = t171;

    // 0x1419afe0e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v5260;

    // 0x1419afe15: sub rdi, rdx
    rdi = t172;

    // 0x1419afe22: add rsi, rdi
    rsi = t173;

    // 0x1419afe25: imul rsi, r9
    rsi = v7056;

    // 0x1419afe33: sub r8, rdx
    r8 = t174;

    // 0x1419afe36: sub r8, rsi
    r8 = t175;

    // 0x1419afe39: sub r14, rdx
    r14 = t176;

    // 0x1419afe3c: imul r8, rbx
    r8 = v7078;

    // 0x1419afe40: sub r14, rsi
    r14 = t177;

    // 0x1419afe43: sub r14, r8
    r14 = t178;

    // 0x1419afe50: add rdx, r14
    rdx = t179;

    // 0x1419afe53: add r13, qword ptr [rbp - 0x88]
    r13 = t180;

    // 0x1419afe5a: add r13, rax
    r13 = t181;

    // 0x1419afe5d: add r13, rcx
    r13 = t182;

    // 0x1419afe60: add r13, rsi
    r13 = t183;

    // 0x1419afe63: add r13, r8
    r13 = t184;

    // 0x1419afe70: add rax, r13
    rax = t185;

    // 0x1419afe73: mov r8, qword ptr [rbp - 0x28]
    r8 = v5674;

    // 0x1419afe77: imul rdx, r8
    rdx = v7116;

    // 0x1419afe7b: add rax, rdx
    rax = t186;

    // 0x1419afe90: imul rax, r15
    rax = t187;

    // 0x1419afe9e: imul rdx, r15
    rdx = t188;

    // 0x1419afeac: add rcx, rdx
    rcx = t189;

    // 0x1419afeaf: imul rcx, qword ptr [rbp - 0x50]
    rcx = v7213;

    // 0x1419afeb4: sub rdx, rcx
    rdx = t190;

    // 0x1419afec1: add rsi, rdx
    rsi = t191;

    // 0x1419afec4: imul rsi, rbx
    rsi = v7235;

    // 0x1419afec8: sub rdx, rsi
    rdx = t192;

    // 0x1419afed5: add rdi, rdx
    rdi = t193;

    // 0x1419afed8: imul rdi, r8
    rdi = v7257;

    // 0x1419afedc: sub rdx, rdi
    rdx = t194;

    // 0x1419afee9: add r8, rdx
    r8 = t195;

    // 0x1419afef1: add rax, qword ptr [rbp - 0x78]
    rax = t196;

    // 0x1419afef5: add rax, rcx
    rax = t197;

    // 0x1419afef8: add rax, rsi
    rax = t198;

    // 0x1419afefb: add rax, rdi
    rax = t199;

    // 0x1419afefe: add rax, r8
    rax = v7315;

    // 0x1419aff0b: add rcx, rax
    rcx = t200;

    // 0x1419aff0e: add rcx, r10
    rcx = t201;

    // 0x1419aff18: pop rbp
    rbp = v2057;

    // 0x141932d5c: mov rbp, rsp
    rbp = v7362;

    // 0x141932d66: mov rax, qword ptr [r12]
    rax = v6903;

    // 0x141932d6e: mov rax, qword ptr [r12 + 8]
    rax = v6342;

    // 0x141932d7a: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x141932d82: mov r8, qword ptr [r12 + 0x198]
    r8 = v7180;

    // 0x141932d94: xor rcx, r8
    rcx = t202;

    // 0x141932da6: seta bl
    rbx = t203;

    // 0x141932db0: mov rsi, r10
    rsi = v7442;

    // 0x141932db6: mov rax, rdx
    rax = v7410;

    // 0x141932db9: sub rsi, rcx
    rsi = t204;

    // 0x141932dc6: add rdx, rsi
    rdx = t205;

    // 0x141932dc9: imul rdx, rbx
    rdx = t206;

    // 0x141932ded: seta dil
    rdi = t207;

    // 0x141932df1: mov r14, rdi
    r14 = v7509;

    // 0x141932dfe: xor rsi, r8
    rsi = t208;

    // 0x141932e01: sub rsi, rcx
    rsi = t209;

    // 0x141932e04: sub rsi, rdx
    rsi = t210;

    // 0x141932e11: add rdi, rsi
    rdi = t211;

    // 0x141932e14: mov rsi, qword ptr [r12 + 0x30]
    rsi = v2050;

    // 0x141932e20: imul rdi, r14
    rdi = t212;

    // 0x141932e24: add rcx, rax
    rcx = t213;

    // 0x141932e27: mov r11, rax
    r11 = v7454;

    // 0x141932e31: add rcx, rdx
    rcx = t214;

    // 0x141932e34: add rcx, rdi
    rcx = t215;

    // 0x141932e41: xor rsi, r8
    rsi = t216;

    // 0x141932e4e: add rax, rsi
    rax = t217;

    // 0x141932e5a: imul rax, qword ptr [r12 + 0x88]
    rax = t218;

    // 0x141932e6a: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2054;

    // 0x141932e76: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x141932e85: mov rsi, qword ptr [r12 + 0xe8]
    rsi = v2051;

    // 0x141932e94: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v2406;

    // 0x141932ea0: mov rsi, qword ptr [r12 + 0x100]
    rsi = v2055;

    // 0x141932eaf: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2057;

    // 0x141932ebe: mov rsi, qword ptr [r12 + 0x150]
    rsi = v6839;

    // 0x141932ecd: mov rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x141932ed9: mov rsi, qword ptr [r12 + 0x170]
    rsi = v6967;

    // 0x141932f00: mov r9, r8
    r9 = v7412;

    // 0x141932f03: xor rcx, r8
    rcx = t219;

    // 0x141932f06: mov rsi, r11
    rsi = v7573;

    // 0x141932f0c: add rcx, rsi
    rcx = t220;

    // 0x141932f19: add r8, rcx
    r8 = t221;

    // 0x141932f26: xor rcx, r9
    rcx = t222;

    // 0x141932f29: add rcx, rsi
    rcx = t223;

    // 0x141932f2c: imul r8, rbx
    r8 = t224;

    // 0x141932f30: add r10, r8
    r10 = t225;

    // 0x141932f33: sub rcx, r8
    rcx = t226;

    // 0x141932f40: add r8, rcx
    r8 = t227;

    // 0x141932f4d: xor rcx, r9
    rcx = t228;

    // 0x141932f5a: xor rsi, r9
    rsi = t229;

    // 0x141932f5d: mov r12, r9
    r12 = v7772;

    // 0x141932f64: sub rsi, rcx
    rsi = t230;

    // 0x141932f71: add r9, rsi
    r9 = t231;

    // 0x141932f74: add rcx, rdi
    rcx = t232;

    // 0x141932f81: add r11, rcx
    r11 = t233;

    // 0x141932f88: imul r9, r14
    r9 = t234;

    // 0x141932f8c: add r11, r9
    r11 = t235;

    // 0x141932f99: mov rsi, rax
    rsi = v7634;

    // 0x141932f9c: and rsi, rcx
    rsi = t236;

    // 0x141932fa3: lea r9, [rax + rdx]
    r9 = v7634;

    // 0x141932fa7: and r9, rcx
    r9 = t237;

    // 0x141932faa: imul r8, r14
    r8 = t238;

    // 0x141932fae: mov rcx, rdx
    rcx = v7768;

    // 0x141932fb5: shr rax, 0x21
    rax = t239;

    // 0x141932fbc: adc eax, ecx
    rax = t240;

    // 0x141932fbe: shl rax, 0x21
    rax = t241;

    // 0x141932fc2: or rax, r9
    rax = t242;

    // 0x141932fcf: mov r9, rax
    r9 = v8021;

    // 0x141932fd2: xor r9, rsi
    r9 = t243;

    // 0x141932fd5: imul r9, rsi
    r9 = t244;

    // 0x141932fd9: mov rcx, r9
    rcx = v8039;

    // 0x141932fdc: shr rcx, 0x3c
    rcx = t245;

    // 0x141932fe0: mov rdx, r9
    rdx = v8039;

    // 0x141932fe3: shr rdx, 0x20
    rdx = t246;

    // 0x141932fe7: shr rdx, cl
    rdx = t247;

    // 0x141932fea: xor rdx, r9
    rdx = t248;

    // 0x141932fed: imul rdx, rsi
    rdx = t249;

    // 0x141932ffb: mov r14, rax
    r14 = v8021;

    // 0x141932ffe: xor r14, r9
    r14 = t250;

    // 0x141933001: imul r14, r9
    r14 = t251;

    // 0x141933005: mov rcx, r14
    rcx = v8090;

    // 0x141933008: shr rcx, 0x3c
    rcx = t252;

    // 0x14193300c: mov rsi, r14
    rsi = v8090;

    // 0x14193300f: shr rsi, 0x20
    rsi = t253;

    // 0x141933013: shr rsi, cl
    rsi = t254;

    // 0x141933016: xor rsi, r14
    rsi = t255;

    // 0x141933023: mov r13, rax
    r13 = v8021;

    // 0x141933026: xor r13, r14
    r13 = t256;

    // 0x141933029: imul r13, r14
    r13 = t257;

    // 0x14193302d: mov rcx, r13
    rcx = v8137;

    // 0x141933030: shr rcx, 0x3c
    rcx = t258;

    // 0x141933034: mov r15, r13
    r15 = v8137;

    // 0x141933037: shr r15, 0x20
    r15 = t259;

    // 0x14193303b: shr r15, cl
    r15 = t260;

    // 0x14193303e: imul rsi, r9
    rsi = t261;

    // 0x141933042: xor r15, r13
    r15 = t262;

    // 0x141933045: imul r15, r14
    r15 = t263;

    // 0x141933049: xor rdx, rsi
    rdx = t264;

    // 0x14193305d: add r9, rdx
    r9 = t265;

    // 0x141933060: xor r15, rsi
    r15 = t266;

    // 0x14193306f: xor r13, r15
    r13 = t267;

    // 0x141933072: setne cl
    rcx = t268;

    // 0x141933083: mov rdx, rax
    rdx = v8021;

    // 0x141933086: xor rdx, r14
    rdx = t269;

    // 0x141933089: imul rdx, r14
    rdx = t270;

    // 0x14193308d: mov rcx, rdx
    rcx = v8256;

    // 0x141933090: shr rcx, 0x3c
    rcx = t271;

    // 0x141933094: mov r15, rdx
    r15 = v8256;

    // 0x141933097: shr r15, 0x20
    r15 = t272;

    // 0x14193309b: shr r15, cl
    r15 = t273;

    // 0x14193309e: xor r15, rdx
    r15 = t274;

    // 0x1419330a1: imul r15, r14
    r15 = t275;

    // 0x1419330a5: xor r15, rsi
    r15 = t276;

    // 0x1419330b4: xor rcx, r15
    rcx = t277;

    // 0x1419330b7: setne dl
    rdx = t278;

    // 0x1419330c1: or rcx, r13
    rcx = t279;

    // 0x1419330c4: sete r14b
    r14 = t280;

    // 0x1419330d2: xor rax, rdx
    rax = t281;

    // 0x1419330d5: imul rax, rdx
    rax = t282;

    // 0x1419330d9: mov rcx, rax
    rcx = v8357;

    // 0x1419330dc: shr rcx, 0x3c
    rcx = t283;

    // 0x1419330e0: mov r15, rax
    r15 = v8357;

    // 0x1419330e3: shr r15, 0x20
    r15 = t284;

    // 0x1419330e7: shr r15, cl
    r15 = t285;

    // 0x1419330ee: xor r15, rax
    r15 = t286;

    // 0x1419330f1: imul r15, rdx
    r15 = t287;

    // 0x1419330f5: xor r15, rsi
    r15 = t288;

    // 0x141933107: setne cl
    rcx = t289;

    // 0x141933113: sete al
    rax = t290;

    // 0x141933116: and eax, r14d
    rax = t291;

    // 0x141933119: mov r14, rax
    r14 = v8450;

    // 0x14193312a: mov rdi, qword ptr [rbp - 0x28]
    rdi = v7740;

    // 0x14193312e: mov rsi, rdi
    rsi = v8472;

    // 0x141933131: xor rsi, rdx
    rsi = t292;

    // 0x141933134: imul rsi, rdx
    rsi = t293;

    // 0x141933138: mov rcx, rsi
    rcx = v8483;

    // 0x14193313b: shr rcx, 0x3c
    rcx = t294;

    // 0x14193313f: mov rax, rsi
    rax = v8483;

    // 0x141933142: shr rax, 0x20
    rax = t295;

    // 0x141933146: shr rax, cl
    rax = t296;

    // 0x141933153: mov r10, rdi
    r10 = v8472;

    // 0x141933156: xor r10, r8
    r10 = t297;

    // 0x141933159: imul r10, r8
    r10 = t298;

    // 0x14193315d: mov rcx, r10
    rcx = v8523;

    // 0x141933160: shr rcx, 0x3c
    rcx = t299;

    // 0x141933164: mov r11, r10
    r11 = v8523;

    // 0x141933167: shr r11, 0x20
    r11 = t300;

    // 0x14193316b: shr r11, cl
    r11 = t301;

    // 0x14193316e: xor rax, rsi
    rax = t302;

    // 0x141933171: imul rax, rdx
    rax = t303;

    // 0x141933175: xor r11, r10
    r11 = t304;

    // 0x141933178: imul r11, r8
    r11 = t305;

    // 0x14193317c: xor r11, rax
    r11 = t306;

    // 0x141933189: xor rsi, r11
    rsi = t307;

    // 0x141933196: mov r8, rdi
    r8 = v8472;

    // 0x141933199: xor r8, rdx
    r8 = t308;

    // 0x14193319c: imul r8, rdx
    r8 = t309;

    // 0x1419331a0: mov rcx, r8
    rcx = v8601;

    // 0x1419331a3: shr rcx, 0x3c
    rcx = t310;

    // 0x1419331a7: mov r10, r8
    r10 = v8601;

    // 0x1419331aa: shr r10, 0x20
    r10 = t311;

    // 0x1419331ae: shr r10, cl
    r10 = t312;

    // 0x1419331b1: xor r10, r8
    r10 = t313;

    // 0x1419331b4: imul r10, rdx
    r10 = t314;

    // 0x1419331b8: xor r10, rax
    r10 = t315;

    // 0x1419331c5: xor rcx, r10
    rcx = t316;

    // 0x1419331c8: imul r9, r14
    r9 = t317;

    // 0x1419331ce: or rcx, rsi
    rcx = t318;

    // 0x1419331d1: sete dl
    rdx = t319;

    // 0x1419331de: mov r8, rdi
    r8 = v8472;

    // 0x1419331e1: mov r11, rdi
    r11 = v8472;

    // 0x1419331e4: xor r8, rsi
    r8 = t320;

    // 0x1419331e7: imul r8, rsi
    r8 = t321;

    // 0x1419331eb: mov rcx, r8
    rcx = v8690;

    // 0x1419331ee: shr rcx, 0x3c
    rcx = t322;

    // 0x1419331f2: mov r10, r8
    r10 = v8690;

    // 0x1419331f5: shr r10, 0x20
    r10 = t323;

    // 0x1419331f9: shr r10, cl
    r10 = t324;

    // 0x1419331fc: xor r10, r8
    r10 = t325;

    // 0x1419331ff: imul r10, rsi
    r10 = t326;

    // 0x141933203: xor r10, rax
    r10 = t327;

    // 0x141933218: sete cl
    rcx = t328;

    // 0x14193321b: and ecx, edx
    rcx = t329;

    // 0x14193321d: mov rdi, rcx
    rdi = v8752;

    // 0x14193322e: mov rsi, r11
    rsi = v8681;

    // 0x141933231: xor rsi, rdx
    rsi = t330;

    // 0x141933234: imul rsi, rdx
    rsi = t331;

    // 0x141933238: mov rcx, rsi
    rcx = v8783;

    // 0x14193323b: shr rcx, 0x3c
    rcx = t332;

    // 0x14193323f: mov r13, rsi
    r13 = v8783;

    // 0x141933242: shr r13, 0x20
    r13 = t333;

    // 0x141933246: shr r13, cl
    r13 = t334;

    // 0x141933249: xor r13, rsi
    r13 = t335;

    // 0x14193324c: imul r13, rdx
    r13 = t336;

    // 0x141933250: xor r13, rax
    r13 = t337;

    // 0x141933253: mov rax, r13
    rax = v8823;

    // 0x141933256: sub rax, r9
    rax = t338;

    // 0x141933263: add r11, rax
    r11 = t339;

    // 0x141933266: imul r11, rdi
    r11 = t340;

    // 0x141933274: mov rdi, qword ptr [rbp - 0x10]
    rdi = v7688;

    // 0x141933278: mov r8, rdi
    r8 = v8856;

    // 0x14193327b: xor r8, rdx
    r8 = v8854;

    // 0x141933282: mov rcx, r8
    rcx = v8867;

    // 0x141933289: mov rax, r8
    rax = v8867;

    // 0x141933293: add r11, r9
    r11 = t341;

    // 0x1419332a7: mov r8, rdi
    r8 = v8856;

    // 0x1419332aa: xor r8, rdx
    r8 = v8915;

    // 0x1419332b1: mov rcx, r8
    rcx = v8926;

    // 0x1419332b8: mov r9, r8
    r9 = v8926;

    // 0x1419332e3: mov r9, rdi
    r9 = v8856;

    // 0x1419332e6: xor r9, r8
    r9 = v8982;

    // 0x1419332ed: mov rcx, r9
    rcx = v8993;

    // 0x1419332f4: mov r10, r9
    r10 = v8993;

    // 0x141933315: mov esi, r12d
    rsi = t342;

    // 0x141933318: and esi, ebx
    rsi = t343;

    // 0x141933328: sub r15, r11
    r15 = t344;

    // 0x14193332b: imul r15, rsi
    r15 = t345;

    // 0x14193333f: mov r9, rdi
    r9 = v8856;

    // 0x141933342: xor r9, r8
    r9 = v9094;

    // 0x141933349: mov rcx, r9
    rcx = v9105;

    // 0x141933350: mov r10, r9
    r10 = v9105;

    // 0x141933378: mov r8, rdx
    r8 = v9176;

    // 0x141933388: mov rsi, rdi
    rsi = v8856;

    // 0x14193338b: xor rsi, rcx
    rsi = v9182;

    // 0x141933392: mov rdi, rcx
    rdi = v9182;

    // 0x141933395: mov rcx, rsi
    rcx = v9193;

    // 0x14193339c: mov r14, rsi
    r14 = v9193;

    // 0x1419333a9: mov rdx, r8
    rdx = v9224;

    // 0x1419333ba: mov r8, r14
    r8 = v9255;

    // 0x1419333bd: sub r8, r11
    r8 = t346;

    // 0x1419333c0: sub r8, r15
    r8 = t347;

    // 0x1419333cd: mov r12, qword ptr [rbp - 0x58]
    r12 = v7621;

    // 0x1419333d1: mov r9, r12
    r9 = v9282;

    // 0x1419333db: mov rcx, r9
    rcx = v9293;

    // 0x1419333e2: mov rsi, r9
    rsi = v9293;

    // 0x1419333f6: add r10, r8
    r10 = t348;

    // 0x1419333fd: lea rcx, [r15 + r10]
    rcx = v9081;

    // 0x141933405: add rcx, r11
    rcx = t349;

    // 0x141933412: sub rbx, rcx
    rbx = t350;

    // 0x141933426: mov rdx, r12
    rdx = v9282;

    // 0x141933430: mov rcx, rdx
    rcx = v9389;

    // 0x141933437: mov rax, rdx
    rax = v9389;

    // 0x141933455: mov rdx, r12
    rdx = v9282;

    // 0x14193345f: mov rcx, rdx
    rcx = v9447;

    // 0x141933466: mov r9, rdx
    r9 = v9447;

    // 0x141933487: mov rax, r12
    rax = v9282;

    // 0x14193349b: mov rcx, rax
    rcx = v9514;

    // 0x1419334a2: mov rdx, rax
    rdx = v9514;

    // 0x1419334a9: shr rdx, cl
    rdx = v9529;

    // 0x1419334d3: mov rdi, qword ptr [rbp - 0x60]
    rdi = v7511;

    // 0x1419334d7: mov edx, edi
    rdx = t351;

    // 0x1419334d9: and dl, byte ptr [rbp - 0x18]
    rdx = t352;

    // 0x1419334dc: movzx edx, dl
    rdx = t353;

    // 0x1419334e3: imul rbx, rdx
    rbx = t354;

    // 0x1419334fe: mov rdi, r12
    rdi = v9282;

    // 0x141933508: mov rcx, rdi
    rcx = v9651;

    // 0x14193350f: mov rax, rdi
    rax = v9651;

    // 0x141933523: mov rcx, rax
    rcx = v9691;

    // 0x141933526: sub rcx, r11
    rcx = t355;

    // 0x141933529: sub rcx, r15
    rcx = t356;

    // 0x14193352c: sub rcx, r10
    rcx = v9708;

    // 0x14193352f: sub rcx, rbx
    rcx = t357;

    // 0x14193353c: add rdx, rcx
    rdx = t358;

    // 0x14193353f: add r11, qword ptr [rbp - 0x38]
    r11 = t359;

    // 0x141933543: add r11, qword ptr [rbp - 0x48]
    r11 = t360;

    // 0x141933547: add r11, rbx
    r11 = t361;

    // 0x141933554: add r15, r11
    r15 = t362;

    // 0x14193355b: add r15, rdx
    r15 = v9768;

    // 0x14193355e: mov rdi, qword ptr [rbp - 0xb0]
    rdi = v7397;

    // 0x141933565: sub r12, rdi
    r12 = t363;

    // 0x141933568: mov rdx, qword ptr [rbp - 0x10]
    rdx = v9224;

    // 0x14193356c: or rdx, qword ptr [rbp - 0x20]
    rdx = v9053;

    // 0x141933570: imul r12, rdx
    r12 = t364;

    // 0x141933574: mov rsi, qword ptr [rbp - 0x30]
    rsi = v7768;

    // 0x141933578: sub rsi, rdi
    rsi = t365;

    // 0x14193357b: sub rsi, r12
    rsi = t366;

    // 0x14193357e: mov rcx, qword ptr [rbp - 0x40]
    rcx = v9600;

    // 0x141933582: imul rsi, rcx
    rsi = t367;

    // 0x141933586: add rsi, r12
    rsi = t368;

    // 0x141933589: add rdi, rsi
    rdi = t369;

    // 0x14193358c: neg rsi
    rsi = t370;

    // 0x141933593: add rsi, rdi
    rsi = v9843;

    // 0x141933596: mov r12, qword ptr [rbp - 0x88]
    r12 = v6901;

    // 0x1419335b0: mov r11, qword ptr [rbp - 0x18]
    r11 = v7772;

    // 0x1419335b4: xor rsi, r11
    rsi = t371;

    // 0x1419335b7: mov r8, qword ptr [rbp - 0x98]
    r8 = v7548;

    // 0x1419335be: sub r8, rsi
    r8 = t372;

    // 0x1419335cb: add rdi, r8
    rdi = t373;

    // 0x1419335d8: add r8, rsi
    r8 = t374;

    // 0x1419335e5: mov rsi, r11
    rsi = v9897;

    // 0x1419335e8: xor r10, r11
    r10 = t375;

    // 0x1419335eb: mov ebx, esi
    rbx = t376;

    // 0x1419335ed: not bl
    rbx = t377;

    // 0x1419335ef: or bl, byte ptr [rbp - 1]
    rbx = t378;

    // 0x1419335f2: movzx esi, bl
    rsi = t379;

    // 0x1419335f5: and esi, 1
    rsi = t380;

    // 0x1419335f8: or rsi, r9
    rsi = v9964;

    // 0x1419335fb: imul rdi, rsi
    rdi = t381;

    // 0x1419335ff: add r8, rdi
    r8 = t382;

    // 0x141933607: mov r8, qword ptr [rbp - 0xa0]
    r8 = v7454;

    // 0x14193360e: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v7675;

    // 0x141933615: sub rdi, r8
    rdi = t383;

    // 0x141933618: sub rdi, r10
    rdi = t384;

    // 0x14193361b: mov r11, rdi
    r11 = v10013;

    // 0x141933628: add rdi, r11
    rdi = t385;

    // 0x14193362b: add r10, r8
    r10 = t386;

    // 0x141933638: add r8, r10
    r8 = t387;

    // 0x14193363b: imul rdi, rsi
    rdi = t388;

    // 0x14193363f: add r8, rdi
    r8 = t389;

    // 0x14193364a: mov r8, qword ptr [rbp - 0x78]
    r8 = v8319;

    // 0x14193364e: or r8, qword ptr [rbp - 0x80]
    r8 = t390;

    // 0x141933652: mov rdi, rcx
    rdi = v9829;

    // 0x141933655: or rdi, r9
    rdi = v10083;

    // 0x141933658: or rdi, rdx
    rdi = t391;

    // 0x14193365b: mov rbx, qword ptr [rbp - 0x50]
    rbx = v8752;

    // 0x14193365f: or rdi, rbx
    rdi = t392;

    // 0x141933662: mov r10, qword ptr [rbp - 0x70]
    r10 = v8432;

    // 0x141933666: or r10, rdi
    r10 = t393;

    // 0x141933669: or r8, r10
    r8 = t394;

    // 0x14193366c: mov r10, r8
    r10 = v10117;

    // 0x141933679: imul r8, r10
    r8 = t395;

    // 0x141933687: add r10, r8
    r10 = t396;

    // 0x14193368a: imul r10, qword ptr [rbp - 0xb8]
    r10 = t397;

    // 0x14193369a: mov r11, qword ptr [rbp - 0xc0]
    r11 = v7649;

    // 0x1419336a1: lea r8, [r11 + 0x30]
    r8 = t398;

    // 0x1419336af: and r10, r8
    r10 = t399;

    // 0x1419336b2: shr r11, 0x2a
    r11 = t400;

    // 0x1419336ba: adc r11d, 0
    r11 = t401;

    // 0x1419336be: shl r11, 0x2a
    r11 = t402;

    // 0x1419336c2: or r11, r10
    r11 = t403;

    // 0x1419336c5: mov r10, qword ptr [rbp - 0xc8]
    r10 = v7714;

    // 0x1419336cc: sub r10, r11
    r10 = t404;

    // 0x1419336cf: imul r10, rsi
    r10 = t405;

    // 0x1419336d3: add r10, r11
    r10 = t406;

    // 0x1419336de: mov rsi, qword ptr [rbp - 0x28]
    rsi = v7740;

    // 0x1419336e2: mov r10, qword ptr [rbp - 0x30]
    r10 = v7768;

    // 0x1419336e6: sub rsi, r10
    rsi = v10241;

    // 0x1419336e9: imul rsi, rdi
    rsi = t407;

    // 0x1419336ed: add rsi, r10
    rsi = v10253;

    // 0x1419336f8: mov rsi, qword ptr [rbp - 0xd0]
    rsi = v7753;

    // 0x1419336ff: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v7727;

    // 0x141933706: sub rdi, rsi
    rdi = t408;

    // 0x141933709: imul rdi, rdx
    rdi = t409;

    // 0x14193370d: mov rdx, r11
    rdx = v10201;

    // 0x141933710: sub rdx, rsi
    rdx = t410;

    // 0x141933713: sub rdx, rdi
    rdx = t411;

    // 0x141933716: imul rdx, rcx
    rdx = t412;

    // 0x14193371a: add rdx, rdi
    rdx = t413;

    // 0x14193371d: add rsi, rdx
    rsi = t414;

    // 0x141933720: neg rdx
    rdx = t415;

    // 0x141933727: add rdx, rsi
    rdx = v10322;

    // 0x14193373c: add rsi, qword ptr [rbp - 0x90]
    rsi = t416;

    // 0x141933743: mov r8, qword ptr [rbp - 0x68]
    r8 = v8450;

    // 0x141933747: imul rsi, r8
    rsi = t417;

    // 0x14193374b: sub r13, rsi
    r13 = t418;

    // 0x141933758: add rdx, r13
    rdx = t419;

    // 0x14193375b: imul rdx, rbx
    rdx = t420;

    // 0x14193375f: add rdx, rsi
    rdx = t421;

    // 0x141933762: sub r14, rdx
    r14 = t422;

    // 0x14193376f: add rsi, r14
    rsi = t423;

    // 0x141933772: mov r11, qword ptr [rbp - 0x10]
    r11 = v9224;

    // 0x14193377a: sub rax, rdx
    rax = t424;

    // 0x14193377d: sub rax, rsi
    rax = v10431;

    // 0x14193378a: add rdi, rax
    rdi = t425;

    // 0x14193378d: add rdx, qword ptr [rbp - 0x38]
    rdx = t426;

    // 0x141933791: add rdx, rsi
    rdx = v10457;

    // 0x14193379e: add rax, rdx
    rax = t427;

    // 0x1419337a5: add rax, rdi
    rax = v10475;

    // 0x1419337ba: mov rdx, r8
    rdx = v10371;

    // 0x1419337bd: imul rsi, r8
    rsi = t428;

    // 0x1419337cb: add rax, rsi
    rax = t429;

    // 0x1419337ce: imul rax, rbx
    rax = t430;

    // 0x1419337d2: sub rsi, rax
    rsi = t431;

    // 0x1419337df: add rdi, rsi
    rdi = t432;

    // 0x1419337e2: imul rdi, qword ptr [rbp - 0x20]
    rdi = t433;

    // 0x1419337f1: imul rdx, r8
    rdx = t434;

    // 0x1419337f5: sub rsi, rdi
    rsi = t435;

    // 0x1419337f8: add r8, rsi
    r8 = t436;

    // 0x1419337ff: sub rsi, r8
    rsi = v10556;

    // 0x14193380c: add r10, rsi
    r10 = t437;

    // 0x14193380f: imul r10, rcx
    r10 = t438;

    // 0x141933813: sub rsi, r10
    rsi = t439;

    // 0x141933820: add r11, rsi
    r11 = t440;

    // 0x141933827: add rdx, qword ptr [rbp - 0xe0]
    rdx = t441;

    // 0x14193382e: add rdx, rax
    rdx = t442;

    // 0x141933831: add rdx, rdi
    rdx = t443;

    // 0x141933834: add rdx, r8
    rdx = v10636;

    // 0x141933837: add rdx, r10
    rdx = t444;

    // 0x14193383a: add rdx, r11
    rdx = v10652;

    // 0x141933847: add rax, rdx
    rax = t445;

    // 0x14193384a: add rax, r15
    rax = t446;

    // 0x141933854: pop rbp
    rbp = v7357;

    // 0x140425a69: mov rsp, r12
    rsp = v9871;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v9863;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v9982;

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
    r9 = v10055;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v2406;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v10142;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v10222;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v6839;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v10257;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v10342;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x140066f95: mov ebx, r8d
    rbx = t447;

    // 0x140066f98: mov rsi, rdx
    rsi = v10768;

    // 0x140066f9b: mov r8, rcx
    r8 = v10712;

    // 0x140066fa8: mov rdx, rcx
    rdx = v10712;

    // 0x140066fab: imul rdx, rax
    rdx = t448;

    // 0x140066faf: mov r14, rdx
    r14 = v10857;

    // 0x140066fb2: shr r14, 0x20
    r14 = t449;

    // 0x140066fb6: mov rcx, rdx
    rcx = v10857;

    // 0x140066fb9: shr rcx, 0x3c
    rcx = t450;

    // 0x140066fbd: shr r14, cl
    r14 = t451;

    // 0x140066fc0: xor r14, rdx
    r14 = t452;

    // 0x140066fc3: imul r14, rax
    r14 = t453;

    // 0x140066fc7: xor r14, r8
    r14 = t454;

    // 0x140066fcf: lea rcx, [r9 - 2]
    rcx = t455;

    // 0x140066fd8: lea rcx, [rcx + 2]
    rcx = t456;

    // 0x140066fde: sub rcx, r9
    rcx = t457;

    // 0x140066feb: imul rdx, r14
    rdx = t458;

    // 0x140066ff9: xor rax, rdx
    rax = t459;

    // 0x140066fff: cmovb rax, rcx
    rax = t460;

    // 0x140067003: imul ecx, r14d, 0x7d14
    rcx = t461;

    // 0x14006700a: xor ecx, 0x11aa
    rcx = t462;

    // 0x140067010: add ecx, eax
    rcx = t463;

    // 0x140067018: lea rdi, [rsp + 0x28]
    rdi = 0x7fff001fefc8;

    // 0x140067032: imul rax, r14
    rax = t464;

    // 0x14006703d: neg rax
    rax = t465;

    // 0x14006704e: imul rax, r14
    rax = t466;

    // 0x140067059: neg rax
    rax = t467;

    // 0x14006705c: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x14006706a: imul rax, r14
    rax = t468;

    // 0x140067078: xor r8, r9
    r8 = t469;

    // 0x14006707b: xor r8, rax
    r8 = t470;

    // 0x140067088: and r9, rcx
    r9 = 0x0;

    // 0x14006708b: shr rcx, 0x30
    rcx = 0x0;

    // 0x140067099: imul rax, r14
    rax = t471;

    // 0x1400670a4: sub r10, rax
    r10 = t472;

    // 0x1400670a7: call r10
    rsp = 0x7fff001fef98;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t473;
    *(uint8_t*)0x7fff001fee4e = t474;
    *(uint8_t*)0x7fff001fee4d = t475;
    *(uint8_t*)0x7fff001fee4c = t476;
    *(uint8_t*)0x7fff001fee4b = t477;
    *(uint8_t*)0x7fff001fee4a = t478;
    *(uint8_t*)0x7fff001fee49 = t479;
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
    *(uint8_t*)0x7fff001fee77 = t480;
    *(uint8_t*)0x7fff001fee76 = t481;
    *(uint8_t*)0x7fff001fee75 = t482;
    *(uint8_t*)0x7fff001fee74 = t483;
    *(uint8_t*)0x7fff001fee73 = t484;
    *(uint8_t*)0x7fff001fee72 = t485;
    *(uint8_t*)0x7fff001fee71 = t486;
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
    *(uint8_t*)0x7fff001fee97 = t487;
    *(uint8_t*)0x7fff001fee96 = t488;
    *(uint8_t*)0x7fff001fee95 = t489;
    *(uint8_t*)0x7fff001fee94 = t490;
    *(uint8_t*)0x7fff001fee93 = t491;
    *(uint8_t*)0x7fff001fee92 = t492;
    *(uint8_t*)0x7fff001fee91 = t493;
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
    *(uint8_t*)0x7fff001feecf = t494;
    *(uint8_t*)0x7fff001feece = t495;
    *(uint8_t*)0x7fff001feecd = t496;
    *(uint8_t*)0x7fff001feecc = t497;
    *(uint8_t*)0x7fff001feecb = t498;
    *(uint8_t*)0x7fff001feeca = t499;
    *(uint8_t*)0x7fff001feec9 = t500;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t501;
    *(uint8_t*)0x7fff001fee26 = t502;
    *(uint8_t*)0x7fff001fee25 = t503;
    *(uint8_t*)0x7fff001fee24 = t504;
    *(uint8_t*)0x7fff001fee23 = t505;
    *(uint8_t*)0x7fff001fee22 = t506;
    *(uint8_t*)0x7fff001fee21 = t507;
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
    *(uint8_t*)0x7fff001fef2f = t508;
    *(uint8_t*)0x7fff001fef2e = t509;
    *(uint8_t*)0x7fff001fef2d = t510;
    *(uint8_t*)0x7fff001fef2c = t511;
    *(uint8_t*)0x7fff001fef2b = t512;
    *(uint8_t*)0x7fff001fef2a = t513;
    *(uint8_t*)0x7fff001fef29 = t514;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t515;
    *(uint8_t*)0x7fff001fef3e = t516;
    *(uint8_t*)0x7fff001fef3d = t517;
    *(uint8_t*)0x7fff001fef3c = t518;
    *(uint8_t*)0x7fff001fef3b = t519;
    *(uint8_t*)0x7fff001fef3a = t520;
    *(uint8_t*)0x7fff001fef39 = t521;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t522;
    *(uint8_t*)0x7fff001fef46 = t523;
    *(uint8_t*)0x7fff001fef45 = t524;
    *(uint8_t*)0x7fff001fef44 = t525;
    *(uint8_t*)0x7fff001fef43 = t526;
    *(uint8_t*)0x7fff001fef42 = t527;
    *(uint8_t*)0x7fff001fef41 = t528;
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
    *(uint8_t*)0x7fff001fef67 = t529;
    *(uint8_t*)0x7fff001fef66 = t530;
    *(uint8_t*)0x7fff001fef65 = t531;
    *(uint8_t*)0x7fff001fef64 = t532;
    *(uint8_t*)0x7fff001fef63 = t533;
    *(uint8_t*)0x7fff001fef62 = t534;
    *(uint8_t*)0x7fff001fef61 = t535;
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
    *(uint8_t*)0x7fff001fef97 = t536;
    *(uint8_t*)0x7fff001fef96 = t537;
    *(uint8_t*)0x7fff001fef95 = t538;
    *(uint8_t*)0x7fff001fef94 = t539;
    *(uint8_t*)0x7fff001fef93 = t540;
    *(uint8_t*)0x7fff001fef92 = t541;
    *(uint8_t*)0x7fff001fef91 = t542;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t543;
    *(uint8_t*)0x7fff001fef9e = t544;
    *(uint8_t*)0x7fff001fef9d = t545;
    *(uint8_t*)0x7fff001fef9c = t546;
    *(uint8_t*)0x7fff001fef9b = t547;
    *(uint8_t*)0x7fff001fef9a = t548;
    *(uint8_t*)0x7fff001fef99 = t549;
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
    *(uint8_t*)0x7fff001fefb7 = t550;
    *(uint8_t*)0x7fff001fefb6 = t551;
    *(uint8_t*)0x7fff001fefb5 = t552;
    *(uint8_t*)0x7fff001fefb4 = t553;
    *(uint8_t*)0x7fff001fefb3 = t554;
    *(uint8_t*)0x7fff001fefb2 = t555;
    *(uint8_t*)0x7fff001fefb1 = t556;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403efab8: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14020bf6e: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14020bf7f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1419af0be: push rbp
    *(uint8_t*)0x7fff001fee37 = t529;
    *(uint8_t*)0x7fff001fee36 = t530;
    *(uint8_t*)0x7fff001fee35 = t531;
    *(uint8_t*)0x7fff001fee34 = t532;
    *(uint8_t*)0x7fff001fee33 = t533;
    *(uint8_t*)0x7fff001fee32 = t534;
    *(uint8_t*)0x7fff001fee31 = t535;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1419af0d9: mov qword ptr [rbp - 0x18], r11
    *(uint64_t*)0x7fff001fee18 = v2794;

    // 0x1419af0e2: mov r14d, ebx
    *(bytes<0>*)<sym> = t557;

    // 0x1419af0e5: and r14d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x1419af0e8: lea ecx, [rbx + 0x28]
    *(bytes<0>*)<sym> = t559;

    // 0x1419af0eb: and ecx, eax
    *(bytes<0>*)<sym> = t560;

    // 0x1419af0f4: mov esi, edx
    *(bytes<0>*)<sym> = t561;

    // 0x1419af0f9: and esi, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1419af0fb: mov dword ptr [rbp - 0x10], esi
    *(uint8_t*)0x7fff001fee23 = t563;
    *(uint8_t*)0x7fff001fee22 = t564;
    *(uint8_t*)0x7fff001fee21 = t565;
    *(uint32_t*)0x7fff001fee20 = v2845;

    // 0x1419af105: cmp ecx, 0x28
    *(bytes<0>*)<sym> = t566;

    // 0x1419af10b: add edx, eax
    *(bytes<0>*)<sym> = t567;

    // 0x1419af126: test edx, 0xffffff
    *(bytes<0>*)<sym> = t568;

    // 0x1419af130: and edi, eax
    *(bytes<0>*)<sym> = t569;

    // 0x1419af132: add edi, r8d
    *(bytes<0>*)<sym> = t570;

    // 0x1419af158: cmp r11, rax
    *(bytes<0>*)<sym> = 0x11175b5d624d41f0;

    // 0x1419af15e: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v2992;

    // 0x1419af171: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3019;

    // 0x1419af17d: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t571;
    *(uint8_t*)0x7fff001fed16 = t572;
    *(uint8_t*)0x7fff001fed15 = t573;
    *(uint8_t*)0x7fff001fed14 = t574;
    *(uint8_t*)0x7fff001fed13 = t575;
    *(uint8_t*)0x7fff001fed12 = t576;
    *(uint8_t*)0x7fff001fed11 = t577;
    *(uint64_t*)0x7fff001fed10 = v3032;

    // 0x1419af189: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v3045;

    // 0x1419af195: mov qword ptr [rbp - 0x30], rax
    *(uint64_t*)0x7fff001fee00 = v3058;

    // 0x1419af1a1: mov qword ptr [rbp - 0x78], rax
    *(uint64_t*)0x7fff001fedb8 = v3071;

    // 0x1419af1ad: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v3084;

    // 0x1419af1bc: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t578;
    *(uint8_t*)0x7fff001fedd6 = t579;
    *(uint8_t*)0x7fff001fedd5 = t580;
    *(uint8_t*)0x7fff001fedd4 = t581;
    *(uint8_t*)0x7fff001fedd3 = t582;
    *(uint8_t*)0x7fff001fedd2 = t583;
    *(uint8_t*)0x7fff001fedd1 = t584;
    *(uint64_t*)0x7fff001fedd0 = v3097;

    // 0x1419af1c8: mov qword ptr [rbp - 0x80], r8
    *(uint8_t*)0x7fff001fedb7 = t585;
    *(uint8_t*)0x7fff001fedb6 = t586;
    *(uint8_t*)0x7fff001fedb5 = t587;
    *(uint8_t*)0x7fff001fedb4 = t588;
    *(uint8_t*)0x7fff001fedb3 = t589;
    *(uint8_t*)0x7fff001fedb2 = t590;
    *(uint8_t*)0x7fff001fedb1 = t591;
    *(uint64_t*)0x7fff001fedb0 = v3110;

    // 0x1419af1d4: mov qword ptr [rbp - 0x128], r8
    *(uint8_t*)0x7fff001fed0f = t592;
    *(uint8_t*)0x7fff001fed0e = t593;
    *(uint8_t*)0x7fff001fed0d = t594;
    *(uint8_t*)0x7fff001fed0c = t595;
    *(uint8_t*)0x7fff001fed0b = t596;
    *(uint8_t*)0x7fff001fed0a = t597;
    *(uint8_t*)0x7fff001fed09 = t598;
    *(uint64_t*)0x7fff001fed08 = v3123;

    // 0x1419af1df: lea eax, [rbx + 0x20]
    *(bytes<0>*)<sym> = t599;

    // 0x1419af1e2: mov qword ptr [rbp - 0xf8], rbx
    *(uint8_t*)0x7fff001fed3f = t600;
    *(uint8_t*)0x7fff001fed3e = t601;
    *(uint8_t*)0x7fff001fed3d = t602;
    *(uint8_t*)0x7fff001fed3c = t603;
    *(uint8_t*)0x7fff001fed3b = t604;
    *(uint8_t*)0x7fff001fed3a = t605;
    *(uint8_t*)0x7fff001fed39 = t606;
    *(uint64_t*)0x7fff001fed38 = v2792;

    // 0x1419af1e9: and eax, esi
    *(bytes<0>*)<sym> = t607;

    // 0x1419af1ed: cmp eax, 0x20
    *(bytes<0>*)<sym> = t608;

    // 0x1419af1f3: lea edi, [rcx + r10]
    *(bytes<0>*)<sym> = t609;

    // 0x1419af1fa: mov qword ptr [rbp - 0x108], r10
    *(uint8_t*)0x7fff001fed2f = t610;
    *(uint8_t*)0x7fff001fed2e = t611;
    *(uint8_t*)0x7fff001fed2d = t612;
    *(uint8_t*)0x7fff001fed2c = t613;
    *(uint8_t*)0x7fff001fed2b = t614;
    *(uint8_t*)0x7fff001fed2a = t615;
    *(uint8_t*)0x7fff001fed29 = t616;
    *(uint64_t*)0x7fff001fed28 = v2888;

    // 0x1419af20e: test edi, 0xffffff
    *(bytes<0>*)<sym> = t617;

    // 0x1419af218: and r8d, ecx
    *(bytes<0>*)<sym> = t618;

    // 0x1419af21b: add r8d, r15d
    *(bytes<0>*)<sym> = t619;

    // 0x1419af221: mov qword ptr [rbp - 0x118], r15
    *(uint8_t*)0x7fff001fed1f = t620;
    *(uint8_t*)0x7fff001fed1e = t621;
    *(uint8_t*)0x7fff001fed1d = t622;
    *(uint8_t*)0x7fff001fed1c = t623;
    *(uint8_t*)0x7fff001fed1b = t624;
    *(uint8_t*)0x7fff001fed1a = t625;
    *(uint8_t*)0x7fff001fed19 = t626;
    *(uint64_t*)0x7fff001fed18 = v2950;

    // 0x1419af2aa: mov qword ptr [rbp - 0x70], r11
    *(uint64_t*)0x7fff001fedc0 = v3136;

    // 0x1419af2d0: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v3376;

    // 0x1419af323: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419af330: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v3573;

    // 0x1419af33e: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t627;
    *(uint8_t*)0x7fff001fed4e = t628;
    *(uint8_t*)0x7fff001fed4d = t629;
    *(uint8_t*)0x7fff001fed4c = t630;
    *(uint8_t*)0x7fff001fed4b = t631;
    *(uint8_t*)0x7fff001fed4a = t632;
    *(uint8_t*)0x7fff001fed49 = t633;
    *(uint64_t*)0x7fff001fed48 = v3311;

    // 0x1419af361: lea r8d, [rbx + 0x22]
    *(bytes<0>*)<sym> = t634;

    // 0x1419af36a: and r8d, eax
    *(bytes<0>*)<sym> = t635;

    // 0x1419af36d: cmp r8d, r14d
    *(bytes<0>*)<sym> = t636;

    // 0x1419af370: mov r10d, esi
    *(bytes<0>*)<sym> = t637;

    // 0x1419af373: adc r10d, 0
    *(bytes<0>*)<sym> = t638;

    // 0x1419af381: and ebx, eax
    *(bytes<0>*)<sym> = t639;

    // 0x1419af383: cmp ebx, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t640;

    // 0x1419af386: mov esi, r13d
    *(bytes<0>*)<sym> = t641;

    // 0x1419af392: movzx r9d, si
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x1419af40b: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v3866;

    // 0x1419af41f: mov qword ptr [rbp - 0x68], rdx
    *(uint64_t*)0x7fff001fedc8 = v3806;

    // 0x1419af452: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x0;
    *(uint8_t*)0x7fff001fed24 = 0x0;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x0;
    *(uint8_t*)0x7fff001fed21 = 0x0;
    *(uint64_t*)0x7fff001fed20 = v3955;

    // 0x1419af4a3: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v4059;

    // 0x1419af4b4: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4081;

    // 0x1419af4bc: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4099;

    // 0x1419af56a: mov qword ptr [rbp - 0xd0], rcx
    *(uint64_t*)0x7fff001fed60 = v4304;

    // 0x1419af588: mov qword ptr [rbp - 0xd8], rcx
    *(uint64_t*)0x7fff001fed58 = v4344;

    // 0x1419af5c9: mov qword ptr [rbp - 0xe0], r12
    *(uint64_t*)0x7fff001fed50 = v2673;

    // 0x1419af602: mov qword ptr [rbp - 0xc8], rcx
    *(uint64_t*)0x7fff001fed68 = v4488;

    // 0x1419af613: mov qword ptr [rbp - 0x48], rcx
    *(uint64_t*)0x7fff001fede8 = v4510;

    // 0x1419af62b: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4556;

    // 0x1419af65f: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v4625;

    // 0x1419af78b: cmp r12, rcx
    *(bytes<0>*)<sym> = t644;

    // 0x1419af796: and ecx, ebx
    *(bytes<0>*)<sym> = t645;

    // 0x1419af79b: mov qword ptr [rbp - 0x30], rcx
    *(uint8_t*)0x7fff001fee07 = t646;
    *(uint8_t*)0x7fff001fee06 = t647;
    *(uint8_t*)0x7fff001fee05 = t648;
    *(uint8_t*)0x7fff001fee04 = t649;
    *(uint8_t*)0x7fff001fee03 = t650;
    *(uint8_t*)0x7fff001fee02 = t651;
    *(uint8_t*)0x7fff001fee01 = t652;
    *(uint64_t*)0x7fff001fee00 = v4988;

    // 0x1419af7cb: mov qword ptr [rbp - 0xb8], rsi
    *(uint64_t*)0x7fff001fed78 = v5057;

    // 0x1419af819: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v5150;

    // 0x1419af825: mov qword ptr [rbp - 0xa0], r8
    *(uint8_t*)0x7fff001fed97 = t653;
    *(uint8_t*)0x7fff001fed96 = t654;
    *(uint8_t*)0x7fff001fed95 = t655;
    *(uint8_t*)0x7fff001fed94 = t656;
    *(uint8_t*)0x7fff001fed93 = t657;
    *(uint8_t*)0x7fff001fed92 = t658;
    *(uint8_t*)0x7fff001fed91 = t659;
    *(uint64_t*)0x7fff001fed90 = v5168;

    // 0x1419af869: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5260;

    // 0x1419af875: mov qword ptr [rbp - 0x90], rdi
    *(uint8_t*)0x7fff001feda7 = t660;
    *(uint8_t*)0x7fff001feda6 = t661;
    *(uint8_t*)0x7fff001feda5 = t662;
    *(uint8_t*)0x7fff001feda4 = t663;
    *(uint8_t*)0x7fff001feda3 = t664;
    *(uint8_t*)0x7fff001feda2 = t665;
    *(uint8_t*)0x7fff001feda1 = t666;
    *(uint64_t*)0x7fff001feda0 = v5278;

    // 0x1419af885: mov qword ptr [rbp - 0x20], r8
    *(uint8_t*)0x7fff001fee17 = t667;
    *(uint8_t*)0x7fff001fee16 = t668;
    *(uint8_t*)0x7fff001fee15 = t669;
    *(uint8_t*)0x7fff001fee14 = t670;
    *(uint8_t*)0x7fff001fee13 = t671;
    *(uint8_t*)0x7fff001fee12 = t672;
    *(uint8_t*)0x7fff001fee11 = t673;
    *(uint64_t*)0x7fff001fee10 = v5293;

    // 0x1419af961: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v5545;

    // 0x1419af9a5: mov qword ptr [rcx + r9], r14
    *(uint64_t*)0x7fff001fedd8 = v5618;

    // 0x1419af9c2: cmp r8, rax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1419af9d2: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v5674;

    // 0x1419afb90: mov qword ptr [rbp - 8], r9
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v6071;

    // 0x1419afb9b: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = t674;
    *(uint8_t*)0x7fff001fedf6 = t675;
    *(uint8_t*)0x7fff001fedf5 = t676;
    *(uint8_t*)0x7fff001fedf4 = t677;
    *(uint8_t*)0x7fff001fedf3 = t678;
    *(uint8_t*)0x7fff001fedf2 = t679;
    *(uint8_t*)0x7fff001fedf1 = t680;
    *(uint64_t*)0x7fff001fedf0 = v6244;

    // 0x1419afbbe: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v6293;

    // 0x1419afc9d: add ecx, esi
    *(bytes<0>*)<sym> = t681;

    // 0x1419afc9f: and ecx, eax
    *(bytes<0>*)<sym> = t682;

    // 0x1419afcaf: cmp edi, ecx
    *(bytes<0>*)<sym> = t683;

    // 0x1419afcbb: add r9d, ebx
    *(bytes<0>*)<sym> = t684;

    // 0x1419afcc1: and eax, r11d
    *(bytes<0>*)<sym> = t685;

    // 0x1419afccf: add esi, dword ptr [rbp - 0x118]
    *(bytes<0>*)<sym> = t686;

    // 0x1419afcd7: cmp edx, eax
    *(bytes<0>*)<sym> = t687;

    // 0x1419afcdf: test r9d, 0xffffff
    *(bytes<0>*)<sym> = t688;

    // 0x1419afce9: and eax, ebx
    *(bytes<0>*)<sym> = t689;

    // 0x1419afceb: or eax, edi
    *(bytes<0>*)<sym> = t690;

    // 0x1419afced: add eax, esi
    *(bytes<0>*)<sym> = t691;

    // 0x1419afda0: mov qword ptr [r12], r10
    *(uint8_t*)0x7fff001fee47 = t692;
    *(uint8_t*)0x7fff001fee46 = t693;
    *(uint8_t*)0x7fff001fee45 = t694;
    *(uint8_t*)0x7fff001fee44 = t695;
    *(uint8_t*)0x7fff001fee43 = t696;
    *(uint8_t*)0x7fff001fee42 = t697;
    *(uint8_t*)0x7fff001fee41 = t698;
    *(uint64_t*)0x7fff001fee40 = v6903;

    // 0x1419afda4: mov qword ptr [r12 + 8], r8
    *(uint8_t*)0x7fff001fee4f = t699;
    *(uint8_t*)0x7fff001fee4e = t700;
    *(uint8_t*)0x7fff001fee4d = t701;
    *(uint8_t*)0x7fff001fee4c = t702;
    *(uint8_t*)0x7fff001fee4b = t703;
    *(uint8_t*)0x7fff001fee4a = t704;
    *(uint8_t*)0x7fff001fee49 = t705;
    *(uint64_t*)0x7fff001fee48 = v6342;

    // 0x1419afda9: mov qword ptr [r12 + 0x150], rdi
    *(uint8_t*)0x7fff001fef97 = t706;
    *(uint8_t*)0x7fff001fef96 = t707;
    *(uint8_t*)0x7fff001fef95 = t708;
    *(uint8_t*)0x7fff001fef94 = t709;
    *(uint8_t*)0x7fff001fef93 = t710;
    *(uint8_t*)0x7fff001fef92 = t711;
    *(uint8_t*)0x7fff001fef91 = t712;
    *(uint64_t*)0x7fff001fef90 = v6839;

    // 0x1419afdc8: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t713;
    *(uint8_t*)0x7fff001fefb6 = t714;
    *(uint8_t*)0x7fff001fefb5 = t715;
    *(uint8_t*)0x7fff001fefb4 = t716;
    *(uint8_t*)0x7fff001fefb3 = t717;
    *(uint8_t*)0x7fff001fefb2 = t718;
    *(uint8_t*)0x7fff001fefb1 = t719;
    *(uint64_t*)0x7fff001fefb0 = v6967;

    // 0x1419afe7e: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t720;
    *(uint8_t*)0x7fff001fefde = t721;
    *(uint8_t*)0x7fff001fefdd = t722;
    *(uint8_t*)0x7fff001fefdc = t723;
    *(uint8_t*)0x7fff001fefdb = t724;
    *(uint8_t*)0x7fff001fefda = t725;
    *(uint8_t*)0x7fff001fefd9 = t726;
    *(uint64_t*)0x7fff001fefd8 = v7180;

    // 0x141932d5b: push rbp
    *(uint8_t*)0x7fff001fee37 = t727;
    *(uint8_t*)0x7fff001fee36 = t728;
    *(uint8_t*)0x7fff001fee35 = t729;
    *(uint8_t*)0x7fff001fee34 = t730;
    *(uint8_t*)0x7fff001fee33 = t731;
    *(uint8_t*)0x7fff001fee32 = t732;
    *(uint8_t*)0x7fff001fee31 = t733;
    *(uint64_t*)0x7fff001fee30 = v7357;

    // 0x141932d6a: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t734;
    *(uint8_t*)0x7fff001fedfe = t735;
    *(uint8_t*)0x7fff001fedfd = t736;
    *(uint8_t*)0x7fff001fedfc = t737;
    *(uint8_t*)0x7fff001fedfb = t738;
    *(uint8_t*)0x7fff001fedfa = t739;
    *(uint8_t*)0x7fff001fedf9 = t740;
    *(uint64_t*)0x7fff001fedf8 = v7384;

    // 0x141932d73: mov qword ptr [rbp - 0xb0], rax
    *(uint8_t*)0x7fff001fed87 = t741;
    *(uint8_t*)0x7fff001fed86 = t742;
    *(uint8_t*)0x7fff001fed85 = t743;
    *(uint8_t*)0x7fff001fed84 = t744;
    *(uint8_t*)0x7fff001fed83 = t745;
    *(uint8_t*)0x7fff001fed82 = t746;
    *(uint8_t*)0x7fff001fed81 = t747;
    *(uint64_t*)0x7fff001fed80 = v7397;

    // 0x141932da3: cmp r8, rax
    *(bytes<0>*)<sym> = t748;

    // 0x141932dd7: cmp r8, rsi
    *(bytes<0>*)<sym> = t749;

    // 0x141932dda: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = t750;
    *(uint8_t*)0x7fff001fee2f = t750;

    // 0x141932dea: cmp r8, rsi
    *(bytes<0>*)<sym> = t751;

    // 0x141932e19: mov qword ptr [rbp - 0x98], rsi
    *(uint8_t*)0x7fff001fed9f = t752;
    *(uint8_t*)0x7fff001fed9e = t753;
    *(uint8_t*)0x7fff001fed9d = t754;
    *(uint8_t*)0x7fff001fed9c = t755;
    *(uint8_t*)0x7fff001fed9b = t756;
    *(uint8_t*)0x7fff001fed9a = t757;
    *(uint8_t*)0x7fff001fed99 = t758;
    *(uint64_t*)0x7fff001fed98 = v7548;

    // 0x141932e2a: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v7454;

    // 0x141932e56: mov qword ptr [rbp - 0x58], rdx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x60;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x4;
    *(uint64_t*)0x7fff001fedd8 = v7621;

    // 0x141932e63: mov qword ptr [rbp - 0x88], r12
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x7f;
    *(uint8_t*)0x7fff001fedac = 0xff;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x1f;
    *(uint8_t*)0x7fff001feda9 = 0xee;
    *(uint64_t*)0x7fff001feda8 = v6901;

    // 0x141932e6f: mov qword ptr [rbp - 0xc0], rsi
    *(uint8_t*)0x7fff001fed77 = t759;
    *(uint8_t*)0x7fff001fed76 = t760;
    *(uint8_t*)0x7fff001fed75 = t761;
    *(uint8_t*)0x7fff001fed74 = t762;
    *(uint8_t*)0x7fff001fed73 = t763;
    *(uint8_t*)0x7fff001fed72 = t764;
    *(uint8_t*)0x7fff001fed71 = t765;
    *(uint64_t*)0x7fff001fed70 = v7649;

    // 0x141932e7e: mov qword ptr [rbp - 0xe0], rdi
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x1;
    *(uint8_t*)0x7fff001fed53 = 0x40;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x3d;
    *(uint64_t*)0x7fff001fed50 = v7662;

    // 0x141932e8d: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t766;
    *(uint8_t*)0x7fff001fed8e = t767;
    *(uint8_t*)0x7fff001fed8d = t768;
    *(uint8_t*)0x7fff001fed8c = t769;
    *(uint8_t*)0x7fff001fed8b = t770;
    *(uint8_t*)0x7fff001fed8a = t771;
    *(uint8_t*)0x7fff001fed89 = t772;
    *(uint64_t*)0x7fff001fed88 = v7675;

    // 0x141932e9c: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v7688;

    // 0x141932ea8: mov qword ptr [rbp - 0xb8], rsi
    *(uint8_t*)0x7fff001fed7f = t773;
    *(uint8_t*)0x7fff001fed7e = t774;
    *(uint8_t*)0x7fff001fed7d = t775;
    *(uint8_t*)0x7fff001fed7c = t776;
    *(uint8_t*)0x7fff001fed7b = t777;
    *(uint8_t*)0x7fff001fed7a = t778;
    *(uint8_t*)0x7fff001fed79 = t779;
    *(uint64_t*)0x7fff001fed78 = v7701;

    // 0x141932eb7: mov qword ptr [rbp - 0xc8], rsi
    *(uint8_t*)0x7fff001fed6f = t780;
    *(uint8_t*)0x7fff001fed6e = t781;
    *(uint8_t*)0x7fff001fed6d = t782;
    *(uint8_t*)0x7fff001fed6c = t783;
    *(uint8_t*)0x7fff001fed6b = t784;
    *(uint8_t*)0x7fff001fed6a = t785;
    *(uint8_t*)0x7fff001fed69 = t786;
    *(uint64_t*)0x7fff001fed68 = v7714;

    // 0x141932ec6: mov qword ptr [rbp - 0xd8], rsi
    *(uint8_t*)0x7fff001fed5f = t787;
    *(uint8_t*)0x7fff001fed5e = t788;
    *(uint8_t*)0x7fff001fed5d = t789;
    *(uint8_t*)0x7fff001fed5c = t790;
    *(uint8_t*)0x7fff001fed5b = t791;
    *(uint8_t*)0x7fff001fed5a = t792;
    *(uint8_t*)0x7fff001fed59 = t793;
    *(uint64_t*)0x7fff001fed58 = v7727;

    // 0x141932ed5: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t794;
    *(uint8_t*)0x7fff001fee0e = t795;
    *(uint8_t*)0x7fff001fee0d = t796;
    *(uint8_t*)0x7fff001fee0c = t797;
    *(uint8_t*)0x7fff001fee0b = t798;
    *(uint8_t*)0x7fff001fee0a = t799;
    *(uint8_t*)0x7fff001fee09 = t800;
    *(uint64_t*)0x7fff001fee08 = v7740;

    // 0x141932ee1: mov qword ptr [rbp - 0xd0], rsi
    *(uint8_t*)0x7fff001fed67 = t801;
    *(uint8_t*)0x7fff001fed66 = t802;
    *(uint8_t*)0x7fff001fed65 = t803;
    *(uint8_t*)0x7fff001fed64 = t804;
    *(uint8_t*)0x7fff001fed63 = t805;
    *(uint8_t*)0x7fff001fed62 = t806;
    *(uint8_t*)0x7fff001fed61 = t807;
    *(uint64_t*)0x7fff001fed60 = v7753;

    // 0x141932f60: mov qword ptr [rbp - 0x18], r9
    *(uint8_t*)0x7fff001fee1f = t808;
    *(uint8_t*)0x7fff001fee1e = t809;
    *(uint8_t*)0x7fff001fee1d = t810;
    *(uint8_t*)0x7fff001fee1c = t811;
    *(uint8_t*)0x7fff001fee1b = t812;
    *(uint8_t*)0x7fff001fee1a = t813;
    *(uint8_t*)0x7fff001fee19 = t814;
    *(uint64_t*)0x7fff001fee18 = v7772;

    // 0x141932f84: mov qword ptr [rbp - 0x60], r14
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v7511;

    // 0x141932f9f: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7768;

    // 0x141932fb9: cmp r9, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x141932fbc: adc eax, ecx
    *(bytes<0>*)<sym> = t815;

    // 0x14193304c: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t816;
    *(uint8_t*)0x7fff001feda6 = t817;
    *(uint8_t*)0x7fff001feda5 = t818;
    *(uint8_t*)0x7fff001feda4 = t819;
    *(uint8_t*)0x7fff001feda3 = t820;
    *(uint8_t*)0x7fff001feda2 = t821;
    *(uint8_t*)0x7fff001feda1 = t822;
    *(uint64_t*)0x7fff001feda0 = v8181;

    // 0x141933075: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x0;
    *(uint8_t*)0x7fff001fedb3 = 0x0;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x0;
    *(uint64_t*)0x7fff001fedb0 = v8232;

    // 0x1419330ba: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v8319;

    // 0x1419330ea: mov qword ptr [r8 + r10], r11
    *(uint8_t*)0x7fff001ff00f = t823;
    *(uint8_t*)0x7fff001ff00e = t824;
    *(uint8_t*)0x7fff001ff00d = t825;
    *(uint8_t*)0x7fff001ff00c = t826;
    *(uint8_t*)0x7fff001ff00b = t827;
    *(uint8_t*)0x7fff001ff00a = t828;
    *(uint8_t*)0x7fff001ff009 = t829;
    *(uint64_t*)0x7fff001ff008 = v7938;

    // 0x141933104: cmp r15, rax
    *(bytes<0>*)<sym> = t830;

    // 0x14193310a: mov qword ptr [rbp - 0x70], rcx
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v8432;

    // 0x141933116: and eax, r14d
    *(bytes<0>*)<sym> = t831;

    // 0x14193311c: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t832;
    *(uint8_t*)0x7fff001fedce = t833;
    *(uint8_t*)0x7fff001fedcd = t834;
    *(uint8_t*)0x7fff001fedcc = t835;
    *(uint8_t*)0x7fff001fedcb = t836;
    *(uint8_t*)0x7fff001fedca = t837;
    *(uint8_t*)0x7fff001fedc9 = t838;
    *(uint64_t*)0x7fff001fedc8 = v8450;

    // 0x141933210: cmp r10, rcx
    *(bytes<0>*)<sym> = t839;

    // 0x14193321b: and ecx, edx
    *(bytes<0>*)<sym> = t840;

    // 0x141933220: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = t841;
    *(uint8_t*)0x7fff001fede6 = t842;
    *(uint8_t*)0x7fff001fede5 = t843;
    *(uint8_t*)0x7fff001fede4 = t844;
    *(uint8_t*)0x7fff001fede3 = t845;
    *(uint8_t*)0x7fff001fede2 = t846;
    *(uint8_t*)0x7fff001fede1 = t847;
    *(uint64_t*)0x7fff001fede0 = v8752;

    // 0x141933315: mov esi, r12d
    *(bytes<0>*)<sym> = t848;

    // 0x141933318: and esi, ebx
    *(bytes<0>*)<sym> = t849;

    // 0x14193331a: mov qword ptr [rbp - 0x20], rsi
    *(uint8_t*)0x7fff001fee17 = t850;
    *(uint8_t*)0x7fff001fee16 = t851;
    *(uint8_t*)0x7fff001fee15 = t852;
    *(uint8_t*)0x7fff001fee14 = t853;
    *(uint8_t*)0x7fff001fee13 = t854;
    *(uint8_t*)0x7fff001fee12 = t855;
    *(uint8_t*)0x7fff001fee11 = t856;
    *(uint64_t*)0x7fff001fee10 = v9053;

    // 0x141933372: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x9444e91df60240b5;

    // 0x1419333ac: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9224;

    // 0x141933401: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t857;
    *(uint8_t*)0x7fff001fedee = t858;
    *(uint8_t*)0x7fff001feded = t859;
    *(uint8_t*)0x7fff001fedec = t860;
    *(uint8_t*)0x7fff001fedeb = t861;
    *(uint8_t*)0x7fff001fedea = t862;
    *(uint8_t*)0x7fff001fede9 = t863;
    *(uint64_t*)0x7fff001fede8 = v9336;

    // 0x1419334d7: mov edx, edi
    *(bytes<0>*)<sym> = t864;

    // 0x1419334dc: movzx edx, dl
    *(bytes<0>*)<sym> = t865;
    *(bytes<0>*)<sym> = t866;

    // 0x1419334df: mov qword ptr [rbp - 0x40], rdx
    *(uint8_t*)0x7fff001fedf7 = t867;
    *(uint8_t*)0x7fff001fedf6 = t868;
    *(uint8_t*)0x7fff001fedf5 = t869;
    *(uint8_t*)0x7fff001fedf4 = t870;
    *(uint8_t*)0x7fff001fedf3 = t871;
    *(uint8_t*)0x7fff001fedf2 = t872;
    *(uint8_t*)0x7fff001fedf1 = t873;
    *(uint64_t*)0x7fff001fedf0 = v9600;

    // 0x14193359d: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = t874;
    *(uint8_t*)0x7fff001fee46 = t875;
    *(uint8_t*)0x7fff001fee45 = t876;
    *(uint8_t*)0x7fff001fee44 = t877;
    *(uint8_t*)0x7fff001fee43 = t878;
    *(uint8_t*)0x7fff001fee42 = t879;
    *(uint8_t*)0x7fff001fee41 = t880;
    *(uint64_t*)0x7fff001fee40 = v9780;

    // 0x1419335a1: mov qword ptr [r12 + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t881;
    *(uint8_t*)0x7fff001fee4e = t882;
    *(uint8_t*)0x7fff001fee4d = t883;
    *(uint8_t*)0x7fff001fee4c = t884;
    *(uint8_t*)0x7fff001fee4b = t885;
    *(uint8_t*)0x7fff001fee4a = t886;
    *(uint8_t*)0x7fff001fee49 = t887;
    *(uint64_t*)0x7fff001fee48 = v9863;

    // 0x1419335eb: mov ebx, esi
    *(bytes<0>*)<sym> = t888;

    // 0x1419335f2: movzx esi, bl
    *(bytes<0>*)<sym> = t889;
    *(bytes<0>*)<sym> = t890;

    // 0x1419335f5: and esi, 1
    *(bytes<0>*)<sym> = t891;

    // 0x141933602: mov qword ptr [r12 + 0x30], r8
    *(uint8_t*)0x7fff001fee77 = t892;
    *(uint8_t*)0x7fff001fee76 = t893;
    *(uint8_t*)0x7fff001fee75 = t894;
    *(uint8_t*)0x7fff001fee74 = t895;
    *(uint8_t*)0x7fff001fee73 = t896;
    *(uint8_t*)0x7fff001fee72 = t897;
    *(uint8_t*)0x7fff001fee71 = t898;
    *(uint64_t*)0x7fff001fee70 = v9982;

    // 0x141933642: mov qword ptr [r12 + 0xe8], r8
    *(uint8_t*)0x7fff001fef2f = t899;
    *(uint8_t*)0x7fff001fef2e = t900;
    *(uint8_t*)0x7fff001fef2d = t901;
    *(uint8_t*)0x7fff001fef2c = t902;
    *(uint8_t*)0x7fff001fef2b = t903;
    *(uint8_t*)0x7fff001fef2a = t904;
    *(uint8_t*)0x7fff001fef29 = t905;
    *(uint64_t*)0x7fff001fef28 = v10055;

    // 0x141933692: mov qword ptr [r12 + 0x100], r10
    *(uint8_t*)0x7fff001fef47 = t906;
    *(uint8_t*)0x7fff001fef46 = t907;
    *(uint8_t*)0x7fff001fef45 = t908;
    *(uint8_t*)0x7fff001fef44 = t909;
    *(uint8_t*)0x7fff001fef43 = t910;
    *(uint8_t*)0x7fff001fef42 = t911;
    *(uint8_t*)0x7fff001fef41 = t912;
    *(uint64_t*)0x7fff001fef40 = v10142;

    // 0x1419336b6: cmp r10, 0x30
    *(bytes<0>*)<sym> = t913;

    // 0x1419336ba: adc r11d, 0
    *(bytes<0>*)<sym> = t914;

    // 0x1419336d6: mov qword ptr [r12 + 0x120], r10
    *(uint8_t*)0x7fff001fef67 = t915;
    *(uint8_t*)0x7fff001fef66 = t916;
    *(uint8_t*)0x7fff001fef65 = t917;
    *(uint8_t*)0x7fff001fef64 = t918;
    *(uint8_t*)0x7fff001fef63 = t919;
    *(uint8_t*)0x7fff001fef62 = t920;
    *(uint8_t*)0x7fff001fef61 = t921;
    *(uint64_t*)0x7fff001fef60 = v10222;

    // 0x1419336f0: mov qword ptr [r12 + 0x158], rsi
    *(uint8_t*)0x7fff001fef9f = t922;
    *(uint8_t*)0x7fff001fef9e = t923;
    *(uint8_t*)0x7fff001fef9d = t924;
    *(uint8_t*)0x7fff001fef9c = t925;
    *(uint8_t*)0x7fff001fef9b = t926;
    *(uint8_t*)0x7fff001fef9a = t927;
    *(uint8_t*)0x7fff001fef99 = t928;
    *(uint64_t*)0x7fff001fef98 = v10257;

    // 0x14193372a: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t929;
    *(uint8_t*)0x7fff001fefb6 = t930;
    *(uint8_t*)0x7fff001fefb5 = t931;
    *(uint8_t*)0x7fff001fefb4 = t932;
    *(uint8_t*)0x7fff001fefb3 = t933;
    *(uint8_t*)0x7fff001fefb2 = t934;
    *(uint8_t*)0x7fff001fefb1 = t935;
    *(uint64_t*)0x7fff001fefb0 = v10342;

    // 0x1419337a8: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t936;
    *(uint8_t*)0x7fff001fefde = t937;
    *(uint8_t*)0x7fff001fefdd = t938;
    *(uint8_t*)0x7fff001fefdc = t939;
    *(uint8_t*)0x7fff001fefdb = t940;
    *(uint8_t*)0x7fff001fefda = t941;
    *(uint8_t*)0x7fff001fefd9 = t942;
    *(uint64_t*)0x7fff001fefd8 = v10487;

    // 0x140425a6c: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x42;
    *(uint8_t*)0x7fff001fee39 = 0x5a;
    *(uint64_t*)0x7fff001fee38 = 0x140425a71;

    // 0x140425a79: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x42;
    *(uint8_t*)0x7fff001feff9 = 0x5a;
    *(uint64_t*)0x7fff001feff8 = 0x140425a7d;

    // 0x140066f8c: push r14
    *(uint8_t*)0x7fff001feff7 = t943;
    *(uint8_t*)0x7fff001feff6 = t944;
    *(uint8_t*)0x7fff001feff5 = t945;
    *(uint8_t*)0x7fff001feff4 = t946;
    *(uint8_t*)0x7fff001feff3 = t947;
    *(uint8_t*)0x7fff001feff2 = t948;
    *(uint8_t*)0x7fff001feff1 = t949;
    *(uint64_t*)0x7fff001feff0 = v10724;

    // 0x140066f8e: push rsi
    *(uint8_t*)0x7fff001fefef = t950;
    *(uint8_t*)0x7fff001fefee = t951;
    *(uint8_t*)0x7fff001fefed = t952;
    *(uint8_t*)0x7fff001fefec = t953;
    *(uint8_t*)0x7fff001fefeb = t954;
    *(uint8_t*)0x7fff001fefea = t955;
    *(uint8_t*)0x7fff001fefe9 = t956;
    *(uint64_t*)0x7fff001fefe8 = v10732;

    // 0x140066f8f: push rdi
    *(uint8_t*)0x7fff001fefe7 = t957;
    *(uint8_t*)0x7fff001fefe6 = t958;
    *(uint8_t*)0x7fff001fefe5 = t959;
    *(uint8_t*)0x7fff001fefe4 = t960;
    *(uint8_t*)0x7fff001fefe3 = t961;
    *(uint8_t*)0x7fff001fefe2 = t962;
    *(uint8_t*)0x7fff001fefe1 = t963;
    *(uint64_t*)0x7fff001fefe0 = v10764;

    // 0x140066f90: push rbx
    *(uint8_t*)0x7fff001fefdf = t964;
    *(uint8_t*)0x7fff001fefde = t965;
    *(uint8_t*)0x7fff001fefdd = t966;
    *(uint8_t*)0x7fff001fefdc = t967;
    *(uint8_t*)0x7fff001fefdb = t968;
    *(uint8_t*)0x7fff001fefda = t969;
    *(uint8_t*)0x7fff001fefd9 = t970;
    *(uint64_t*)0x7fff001fefd8 = v10762;

    // 0x140066f95: mov ebx, r8d
    *(bytes<0>*)<sym> = t971;

    // 0x140066fca: test r9, r9
    *(bytes<0>*)<sym> = v10742;

    // 0x140066fd3: cmp word ptr [rcx + 2], 0
    *(bytes<0>*)<sym> = 0x0;

    // 0x140066ffc: cmp rcx, rax
    *(bytes<0>*)<sym> = t972;

    // 0x140067003: imul ecx, r14d, 0x7d14
    *(bytes<0>*)<sym> = t973;

    // 0x14006700a: xor ecx, 0x11aa
    *(bytes<0>*)<sym> = t974;

    // 0x140067010: add ecx, eax
    *(bytes<0>*)<sym> = t975;

    // 0x14006701d: mov word ptr [rdi], ax
    *(uint8_t*)0x7fff001fefc9 = t976;
    *(uint16_t*)0x7fff001fefc8 = t977;

    // 0x140067020: mov word ptr [rdi + 2], cx
    *(uint8_t*)0x7fff001fefcb = t978;
    *(uint8_t*)0x7fff001fefca = t979;
    *(uint16_t*)0x7fff001fefca = t980;

    // 0x140067024: mov qword ptr [rdi + 8], r9
    *(uint8_t*)0x7fff001fefd7 = t981;
    *(uint8_t*)0x7fff001fefd6 = t982;
    *(uint8_t*)0x7fff001fefd5 = t983;
    *(uint8_t*)0x7fff001fefd4 = t984;
    *(uint8_t*)0x7fff001fefd3 = t985;
    *(uint8_t*)0x7fff001fefd2 = t986;
    *(uint8_t*)0x7fff001fefd1 = t987;
    *(uint64_t*)0x7fff001fefd0 = v10742;

    // 0x1400670a7: call r10
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x1;
    *(uint8_t*)0x7fff001fef9b = 0x40;
    *(uint8_t*)0x7fff001fef9a = 0x6;
    *(uint8_t*)0x7fff001fef99 = 0x70;
    *(uint64_t*)0x7fff001fef98 = 0x1400670aa;

    // 0xeb396bd7031be32b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t988;
    *(uint8_t*)0x0 = t988;

    // 0xeb396bd7031be32d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t989;
    *(uint8_t*)0x0 = t989;

    // 0xeb396bd7031be32f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t990;
    *(uint8_t*)0x0 = t990;

    // 0xeb396bd7031be331: add byte ptr [rax], al
    *(uint8_t*)0x0 = t991;
    *(uint8_t*)0x0 = t991;

    // 0xeb396bd7031be333: add byte ptr [rax], al
    *(uint8_t*)0x0 = t992;
    *(uint8_t*)0x0 = t992;

    // 0xeb396bd7031be335: add byte ptr [rax], al
    *(uint8_t*)0x0 = t993;
    *(uint8_t*)0x0 = t993;

    // 0xeb396bd7031be337: add byte ptr [rax], al
    *(uint8_t*)0x0 = t994;
    *(uint8_t*)0x0 = t994;

    // 0xeb396bd7031be339: add byte ptr [rax], al
    *(uint8_t*)0x0 = t995;
    *(uint8_t*)0x0 = t995;

    // 0xeb396bd7031be33b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t996;
    *(uint8_t*)0x0 = t996;

    // 0xeb396bd7031be33d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t997;
    *(uint8_t*)0x0 = t997;

    // 0xeb396bd7031be33f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t998;
    *(uint8_t*)0x0 = t998;

    // 0xeb396bd7031be341: add byte ptr [rax], al
    *(uint8_t*)0x0 = t999;
    *(uint8_t*)0x0 = t999;

    // 0xeb396bd7031be343: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1000;
    *(uint8_t*)0x0 = t1000;

    // 0xeb396bd7031be345: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1001;
    *(uint8_t*)0x0 = t1001;

    // 0xeb396bd7031be347: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1002;
    *(uint8_t*)0x0 = t1002;

    // 0xeb396bd7031be349: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1003;
    *(uint8_t*)0x0 = t1003;

    // 0xeb396bd7031be34b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1004;
    *(uint8_t*)0x0 = t1004;

    // 0xeb396bd7031be34d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1005;
    *(uint8_t*)0x0 = t1005;

    // 0xeb396bd7031be34f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1006;
    *(uint8_t*)0x0 = t1006;

    // 0xeb396bd7031be351: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1007;
    *(uint8_t*)0x0 = t1007;

    // 0xeb396bd7031be353: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1008;
    *(uint8_t*)0x0 = t1008;

    // 0xeb396bd7031be355: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1009;
    *(uint8_t*)0x0 = t1009;

    // 0xeb396bd7031be357: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1010;
    *(uint8_t*)0x0 = t1010;

    // 0xeb396bd7031be359: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1011;
    *(uint8_t*)0x0 = t1011;

    // 0xeb396bd7031be35b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1012;
    *(uint8_t*)0x0 = t1012;

    // 0xeb396bd7031be35d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1013;
    *(uint8_t*)0x0 = t1013;

    // 0xeb396bd7031be35f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1014;
    *(uint8_t*)0x0 = t1014;

    // 0xeb396bd7031be361: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1015;
    *(uint8_t*)0x0 = t1015;

    // 0xeb396bd7031be363: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1016;
    *(uint8_t*)0x0 = t1016;

    // 0xeb396bd7031be365: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1017;
    *(uint8_t*)0x0 = t1017;

    // 0xeb396bd7031be367: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1018;
    *(uint8_t*)0x0 = t1018;

    // 0xeb396bd7031be369: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1019;
    *(uint8_t*)0x0 = t1019;

    // 0xeb396bd7031be36b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1020;
    *(uint8_t*)0x0 = t1020;

    // 0xeb396bd7031be36d: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1021;
    *(uint8_t*)0x0 = t1021;

    // 0xeb396bd7031be36f: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1022;
    *(uint8_t*)0x0 = t1022;

    // 0xeb396bd7031be371: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1023;
    *(uint8_t*)0x0 = t1023;

    // 0xeb396bd7031be373: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1024;
    *(uint8_t*)0x0 = t1024;

    // 0xeb396bd7031be375: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1025;
    *(uint8_t*)0x0 = t1025;

    // 0xeb396bd7031be377: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1026;
    *(uint8_t*)0x0 = t1026;

    // 0xeb396bd7031be379: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1027;
    *(uint8_t*)0x0 = t1027;

    // 0xeb396bd7031be37b: add byte ptr [rax], al
    *(uint8_t*)0x0 = t1028;
    *(uint8_t*)0x0 = t1028;
```
