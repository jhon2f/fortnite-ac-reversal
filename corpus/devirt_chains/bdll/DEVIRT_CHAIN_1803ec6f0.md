# Devirtualized pseudocode — chain bdll_1803ec6f0

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803ec6f0` |
| seed | `0x52c0d95abaed180` |
| insns_emulated | `4000` |
| expected_insns | `743` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x7f102f0e84711a1c` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1552 |
| raw mem_writes | 6481 |
| stmts after lifting | 3575 |
| constant-only writes before fold | 1808 |
| constant-only writes after fold  | 1808 |
| byte-stores coalesced | 180 |
| stmts killed by DCE | 1354 |
| CSE duplicate RHS avoided | 121 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.01 |

## Final register state (meta.final_regs)

```
   rax = 0x7f102f0e84710862
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x7f102f0e84711a1e
```

## CSE common sub-expressions

```
    t1 = (v3219 + v3211)
    t2 = (v3211 + v2059)
    t3 = zext<?>(v4223)
    t4 = (v5043 - v5039)
    t5 = (v5039 + v3191)
    t6 = (v5061 + v5053)
    t7 = -(v5092)
    t8 = (v5092 - v5114)
    t9 = -(v5114)
   t10 = (v5114 + v5124)
   t11 = (v5130 - v5124)
   t12 = (v5168 - v5170)
   t13 = -(v5170)
   t14 = (v5170 + v5180)
   t15 = (v5184 - v5180)
   t16 = -(v5946)
   t17 = (v5962 - v5958)
   t18 = (v5946 + v5984)
   t19 = -(v5984)
   t20 = (v6086 + v6070)
   t21 = (v6577 * v6575)
   t22 = (v6583 >> 0x20)
   t23 = (v6592 >> 0x3c)
   t24 = (v6585 >> (zext<64>(extract<7:0>(v6594)) & 0x3f))
   t25 = (v6601 ^ v6579)
   t26 = (v6608 * v6575)
   t27 = (v6615 ^ v6475)
   t28 = (v6626 * v6619)
   t29 = (v6632 ^ v6628)
   t30 = (v6641 * v6619)
   t31 = (v6647 ^ v6643)
   t32 = (v6656 * v6619)
   t33 = (v6662 ^ v6658)
   t34 = (v6671 * v6619)
   t35 = (v6677 ^ v6673)
   t36 = (v6696 * v6573)
   t37 = extract<127:64>((zext<?>(v6696) * zext<?>(v6573)))
   t38 = extract<63:0>(bvudiv(concat(v6699, v6698), zext<?>(v6664)))
   t39 = extract<63:0>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
   t40 = (v6716 * v6573)
   t41 = extract<127:64>((zext<?>(v6716) * zext<?>(v6573)))
   t42 = (v6735 >> (zext<64>(extract<7:0>(v6634)) & 0x3f))
   t43 = extract<63:0>(bvudiv(concat(v6744, v6718), zext<?>(v6664)))
   t44 = extract<63:0>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
   t45 = zext<?>(v6819)
   t46 = (v7531 + v7514)
   t47 = (v7546 - v7538)
   t48 = (v7556 + v7548)
   t49 = (v7638 + v7538)
   t50 = (v7674 ^ v7672)
   t51 = (v7676 * v7672)
   t52 = (v7687 >> 0x3c)
   t53 = (v7696 >> 0x20)
   t54 = (v7698 >> (zext<64>(extract<7:0>(v7689)) & 0x3f))
   t55 = (v7705 ^ v7683)
   t56 = (v7731 * v7672)
   t57 = (v7744 ^ v7742)
   t58 = (v7746 * v7742)
   t59 = (v7757 >> 0x3c)
   t60 = (v7766 >> 0x20)
   t61 = (v7768 >> (zext<64>(extract<7:0>(v7759)) & 0x3f))
   t62 = (v7775 ^ v7753)
   t63 = (v7782 * v7742)
   t64 = (v7789 ^ v7738)
   t65 = (v7800 ^ v7793)
   t66 = (v7811 ^ v7809)
   t67 = (v7813 * v7809)
   t68 = (v7824 >> 0x3c)
   t69 = (v7833 >> 0x20)
   t70 = (v7835 >> (zext<64>(extract<7:0>(v7826)) & 0x3f))
   t71 = (v7842 ^ v7820)
   t72 = (v7849 * v7809)
   t73 = (v7856 ^ v7738)
   t74 = (v7867 ^ v7860)
   t75 = (v7869 | v7802)
   t76 = concat(0x0, ((v7888 == 1) ? 0x1 : 0x0))
   t77 = (v7894 ^ v7892)
   t78 = (v7896 * v7892)
   t79 = (v7907 >> 0x3c)
   t80 = (v7916 >> 0x20)
   t81 = (v7918 >> (zext<64>(extract<7:0>(v7909)) & 0x3f))
   t82 = (v7925 ^ v7903)
   t83 = (v7932 * v7892)
   t84 = (v7939 ^ v7738)
   t85 = concat(0x0, ((v7965 == 1) ? 0x1 : 0x0))
   t86 = (v7971 ^ v7969)
   t87 = (v7973 * v7969)
   t88 = (v7984 >> 0x3c)
   t89 = (v7993 >> 0x20)
   t90 = (v7995 >> (zext<64>(extract<7:0>(v7986)) & 0x3f))
   t91 = zext<?>(v8009)
   t92 = (v8002 ^ v7980)
   t93 = (v8017 * v7969)
   t94 = (v8024 ^ v7738)
   t95 = (v8035 + v8028)
   t96 = (v8047 ^ v8045)
   t97 = (v8049 * v8045)
   t98 = (v8060 >> 0x3c)
   t99 = (v8069 >> 0x20)
  t100 = (v8071 >> (zext<64>(extract<7:0>(v8062)) & 0x3f))
  t101 = (v8078 ^ v8056)
  t102 = (v8094 ^ v8092)
  t103 = (v8096 * v8092)
  t104 = (v8107 >> 0x3c)
  t105 = (v8116 >> 0x20)
  t106 = (v8118 >> (zext<64>(extract<7:0>(v8109)) & 0x3f))
  t107 = (v8085 * v8045)
  t108 = (v8125 ^ v8103)
  t109 = (v8136 * v8092)
  t110 = (v8132 ^ v8143)
  t111 = (v8156 ^ v8154)
  t112 = (v8158 * v8154)
  t113 = (v8169 >> 0x3c)
  t114 = (v8178 >> 0x20)
  t115 = (v8180 >> (zext<64>(extract<7:0>(v8171)) & 0x3f))
  t116 = (v8194 ^ v8147)
  t117 = (v8187 ^ v8165)
  t118 = (v8203 * v8154)
  t119 = (v8210 ^ v8143)
  t120 = (v8221 ^ v8214)
  t121 = zext<?>(v8264)
  t122 = (v8280 * v8010)
  t123 = (v8293 + v6956)
  t124 = (v8037 * v8010)
  t125 = (v8340 - v8316)
  t126 = (v8223 | v8196)
  t127 = concat(extract<63:8>(v8354), ((v8359 == 1) ? 0x1 : 0x0))
  t128 = (v8376 ^ v8363)
  t129 = (v8378 * v8363)
  t130 = (v8389 >> 0x3c)
  t131 = (v8398 >> 0x20)
  t132 = (v8400 >> (zext<64>(extract<7:0>(v8391)) & 0x3f))
  t133 = (v8407 ^ v8385)
  t134 = (v8414 * v8363)
  t135 = concat(0x0, (0x1 & ((v8359 == 1) ? 0x1 : 0x0)))
  t136 = (v8421 ^ v8143)
  t137 = concat(0x0, ((v8454 == 1) ? 0x1 : 0x0))
  t138 = (v8460 ^ v8458)
  t139 = (v8462 * v8458)
  t140 = (v8473 >> 0x3c)
  t141 = (v8482 >> 0x20)
  t142 = (v8484 >> (zext<64>(extract<7:0>(v8475)) & 0x3f))
  t143 = zext<?>(v8499)
  t144 = zext<?>(v8502)
  t145 = (v8491 ^ v8469)
  t146 = (v8521 * v8458)
  t147 = (v8528 ^ v8143)
  t148 = (v8350 + v8316)
  t149 = (v8558 - v8550)
  t150 = (v8568 + v8560)
  t151 = (v8570 * v8503)
  t152 = (v8578 + v8550)
  t153 = (v8592 ^ v8590)
  t154 = (v8594 * v8590)
  t155 = (v8605 >> 0x3c)
  t156 = (v8614 >> 0x20)
  t157 = (v8616 >> (zext<64>(extract<7:0>(v8607)) & 0x3f))
  t158 = (v8632 ^ v8630)
  t159 = (v8634 * v8630)
  t160 = (v8645 >> 0x3c)
  t161 = (v8654 >> 0x20)
  t162 = (v8656 >> (zext<64>(extract<7:0>(v8647)) & 0x3f))
  t163 = (v8623 ^ v8601)
  t164 = (v8670 * v8590)
  t165 = (v8663 ^ v8641)
  t166 = (v8681 * v8630)
  t167 = (v8688 ^ v8677)
  t168 = (v8699 ^ v8692)
  t169 = (v8710 ^ v8708)
  t170 = (v8712 * v8708)
  t171 = (v8723 >> 0x3c)
  t172 = (v8732 >> 0x20)
  t173 = (v8734 >> (zext<64>(extract<7:0>(v8725)) & 0x3f))
  t174 = (v8741 ^ v8719)
  t175 = (v8748 * v8708)
  t176 = (v8755 ^ v8677)
  t177 = (v8766 ^ v8759)
  t178 = (v8788 - v8582)
  t179 = (v8768 | v8701)
  t180 = concat(extract<63:8>(v8701), ((v8820 == 1) ? 0x1 : 0x0))
  t181 = (v8826 ^ v8824)
  t182 = (v8828 * v8824)
  t183 = (v8839 >> 0x3c)
  t184 = (v8848 >> 0x20)
  t185 = (v8850 >> (zext<64>(extract<7:0>(v8841)) & 0x3f))
  t186 = (v8857 ^ v8835)
  t187 = (v8864 * v8824)
  t188 = concat(extract<63:8>(v8701), (((v8820 == 1) ? 0x1 : 0x0) & 0x1))
  t189 = (v8871 ^ v8677)
  t190 = concat(0x0, ((v8897 == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v8904)
  t192 = zext<?>(v8907)
  t193 = (v8928 ^ v8926)
  t194 = (v8930 * v8926)
  t195 = (v8941 >> 0x3c)
  t196 = (v8950 >> 0x20)
  t197 = (v8952 >> (zext<64>(extract<7:0>(v8943)) & 0x3f))
  t198 = (v8959 ^ v8937)
  t199 = (v8966 * v8926)
  t200 = (v8973 ^ v8677)
  t201 = (v8977 - v8582)
  t202 = (v8984 - v8811)
  t203 = (v9000 + v8992)
  t204 = (v9002 * v8908)
  t205 = concat(extract<63:8>(v8937), 0x1)
  t206 = (v9039 ^ v9037)
  t207 = (v9041 * v9037)
  t208 = (v9052 >> 0x3c)
  t209 = (v9061 >> 0x20)
  t210 = (v9063 >> (zext<64>(extract<7:0>(v9054)) & 0x3f))
  t211 = (v9070 ^ v9048)
  t212 = (v9077 * v9037)
  t213 = (v9090 ^ v9088)
  t214 = (v9092 * v9088)
  t215 = (v9103 >> 0x3c)
  t216 = (v9112 >> 0x20)
  t217 = (v9114 >> (zext<64>(extract<7:0>(v9105)) & 0x3f))
  t218 = (v9121 ^ v9099)
  t219 = (v9128 * v9088)
  t220 = (v9084 ^ v9135)
  t221 = (v9148 ^ v9146)
  t222 = (v9150 * v9146)
  t223 = (v9161 >> 0x3c)
  t224 = (v9170 >> 0x20)
  t225 = (v9172 >> (zext<64>(extract<7:0>(v9163)) & 0x3f))
  t226 = (v9186 ^ v9139)
  t227 = (v9179 ^ v9157)
  t228 = (v9195 * v9146)
  t229 = (v9202 ^ v9135)
  t230 = (v9213 ^ v9206)
  t231 = (v8811 + v9010)
  t232 = (v9231 + v8582)
  t233 = (v9241 - v9233)
  t234 = (v9215 | v9188)
  t235 = concat(extract<63:8>(v9268), ((v9273 == 1) ? 0x1 : 0x0))
  t236 = (v9279 ^ v9277)
  t237 = (v9292 * v9277)
  t238 = (v9303 >> 0x3c)
  t239 = (v9312 >> 0x20)
  t240 = (v9314 >> (zext<64>(extract<7:0>(v9305)) & 0x3f))
  t241 = (v9321 ^ v9299)
  t242 = (v9328 * v9277)
  t243 = concat(extract<63:8>(v9268), (((v9273 == 1) ? 0x1 : 0x0) & 0x1))
  t244 = (v9335 ^ v9135)
  t245 = concat(0x0, ((v9368 == 1) ? 0x1 : 0x0))
  t246 = zext<?>(v9373)
  t247 = zext<?>(v9376)
  t248 = (v7596 ^ v9386)
  t249 = (v9388 * v9386)
  t250 = (v9399 >> 0x3c)
  t251 = (v9408 >> 0x20)
  t252 = (v9410 >> (zext<64>(extract<7:0>(v9401)) & 0x3f))
  t253 = (v9417 ^ v9395)
  t254 = (v9424 * v9386)
  t255 = (v9431 ^ v9135)
  t256 = (v9435 - v8582)
  t257 = (v9442 - v8811)
  t258 = (v9450 - v9010)
  t259 = (v9458 - v9264)
  t260 = (v9474 + v9466)
  t261 = (v9233 + v9486)
  t262 = (v9499 + v9264)
  t263 = (v9515 + v9507)
  t264 = (v9476 * v9377)
  t265 = (v9517 + v9525)
  t266 = (v9548 - v8239)
  t267 = (v9558 + v9550)
  t268 = (v9592 * v9560)
  t269 = (v9625 - v9610)
  t270 = (v9641 + v9633)
  t271 = (v9560 - v9610)
  t272 = (v9610 + v8239)
  t273 = (v9651 - v9669)
  t274 = (v9659 + v9669)
  t275 = (v9689 + v9681)
  t276 = (v9673 * v9384)
  t277 = (v9691 + v9699)
  t278 = (v9722 - v9724)
  t279 = (v9736 * v9726)
  t280 = (v9738 + v9724)
  t281 = (v9744 - v9751)
  t282 = (v9761 + v9753)
  t283 = (v9771 | v8322)
  t284 = (v9763 * v9773)
  t285 = (v9738 + v9780)
  t286 = (v9726 - v9784)
  t287 = (v9800 - v9751)
  t288 = (v9751 + v9780)
  t289 = (v9802 - v9780)
  t290 = (v9826 | v9828)
  t291 = (v9837 * v9830)
  t292 = (v9810 + v9839)
  t293 = (v9818 - v9839)
  t294 = (v9792 - v9839)
  t295 = (v9843 + v9867)
  t296 = (v9859 - v9867)
  t297 = (v9879 * v9384)
  t298 = (v9887 + v9871)
  t299 = (v9912 ^ v9724)
  t300 = (v9927 - v9929)
  t301 = (v9939 * v9931)
  t302 = (v9929 + v9941)
  t303 = (v9920 - v9945)
  t304 = (v9953 * v9773)
  t305 = (v9967 - v9945)
  t306 = (v9974 - v9961)
  t307 = (v9990 + v9982)
  t308 = (v9941 + v9961)
  t309 = (v9931 - v10000)
  t310 = zext<?>(v10016)
  t311 = (v10017 - v9945)
  t312 = (v9945 + v9961)
  t313 = (v10019 - v9961)
  t314 = (v10027 + v10037)
  t315 = (v10008 - v10037)
  t316 = (v10029 - v10037)
  t317 = (v10065 * v9590)
  t318 = (v10041 + v10067)
  t319 = (v10057 - v10067)
  t320 = (v10049 - v10067)
  t321 = (v10071 + v10097)
  t322 = (v10087 - v10097)
  t323 = (v10109 * v9384)
  t324 = (v10117 + v10101)
  t325 = (v10138 - v10131)
  t326 = (v10148 + v10140)
  t327 = (v10168 | v9384)
  t328 = (v10170 | v10188)
  t329 = (v10150 * v10190)
  t330 = (v10160 + v10208)
  t331 = (v10231 | v9734)
  t332 = (v10238 | v8503)
  t333 = (v10245 | v9830)
  t334 = zext<?>(v10263)
  t335 = -(v10264)
  t336 = (v10252 | v9384)
  t337 = (v10276 * v10268)
  t338 = (v10283 + v10264)
  t339 = (v10314 ^ v10306)
  t340 = (v10323 >> 0x1c)
  t341 = zext<?>(v10332)
  t342 = zext<?>(v10342)
  t343 = zext<?>(v10345)
  t344 = zext<?>(v10348)
  t345 = zext<?>(v10356)
  t346 = zext<?>(v10364)
  t347 = (v10340 - v10316)
  t348 = (v10382 * v10374)
  t349 = (v10372 + v10384)
  t350 = zext<?>(v10418)
  t351 = zext<?>(v10426)
  t352 = zext<?>(v10434)
  t353 = zext<?>(v10442)
  t354 = zext<?>(v10450)
  t355 = zext<?>(v10469)
  t356 = zext<?>(v10485)
  t357 = zext<?>(v10496)
  t358 = zext<?>(v10504)
  t359 = (v10525 << 0x1d)
  t360 = zext<?>(v10558)
  t361 = zext<?>(v10568)
  t362 = zext<?>(v10576)
  t363 = zext<?>(v10593)
  t364 = concat(extract<63:8>(v10601), 0x0)
  t365 = concat(extract<63:8>(v10594), (extract<7:0>(v10593) + zext<?>(v10612)))
  t366 = zext<?>(v10643)
  t367 = (v10644 << 0x3a)
  t368 = (v10551 & v10653)
  t369 = (v10655 | v10646)
  t370 = (v10669 & v10662)
  t371 = (v10662 >> 0x23)
  t372 = (v10687 * v10685)
  t373 = extract<127:64>((zext<?>(v10687) * 0xe69d200800000000))
  t374 = (v10696 + v10678)
  t375 = (v10698 + v10678)
  t376 = (v10678 + (v10678 * 0x8))
  t377 = (v10714 + (v10714 * 0x2))
  t378 = (v10720 * v10718)
  t379 = extract<127:64>((zext<?>(v10720) * 0x77dbb75bbcd3a401))
  t380 = (v10706 + v10716)
  t381 = (v10727 + v10694)
  t382 = ((v10729 + v10731) + zext<?>(v10741))
  t383 = zext<?>(v10787)
  t384 = zext<?>(v10792)
  t385 = zext<?>(v10802)
  t386 = zext<?>(v10805)
  t387 = zext<?>(v10813)
  t388 = zext<?>(v10822)
  t389 = zext<?>(v10831)
  t390 = zext<?>(v10839)
  t391 = zext<?>(v10848)
  t392 = zext<?>(v10851)
  t393 = zext<?>(v10860)
  t394 = (v10868 >> 0x1d)
  t395 = zext<?>(v10877)
  t396 = zext<?>(v10880)
  t397 = (v10888 >> 0x1c)
  t398 = zext<?>(v10897)
  t399 = concat(0x0, (((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0))
  t400 = zext<?>(v10930)
  t401 = zext<?>(v10941)
  t402 = zext<?>(v10950)
  t403 = (v10951 << 0x1d)
  t404 = (v10861 | v10961)
  t405 = zext<?>(v10975)
  t406 = zext<?>(v10978)
  t407 = (v10986 >> 0x3a)
  t408 = zext<?>(v10995)
  t409 = zext<?>(v11003)
  t410 = (v10739 >> 0x39)
  t411 = zext<?>(v11018)
  t412 = zext<?>(v11028)
  t413 = zext<?>(v11036)
  t414 = zext<?>(v11044)
  t415 = zext<?>(v11052)
  t416 = concat(extract<63:8>(v11053), ((v11066 == 1) ? 0x1 : 0x0))
  t417 = concat(0x0, ((((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0) & ((v11066 == 1) ? 0x1 : 0x0)))
  t418 = concat(extract<63:8>(v11053), (((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0))
  t419 = concat(extract<63:8>(v11053), ((((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0) | ((((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0) & ((v11066 == 1) ? 0x1 : 0x0))))
  t420 = concat(extract<63:8>(v11053), (((((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0) | ((((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0) & ((v11066 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11018)))
  t421 = concat(extract<63:8>(v10996), (extract<7:0>(v10995) + zext<?>(v11104)))
  t422 = (v10968 & v11192)
  t423 = concat(extract<63:8>(v10996), ((extract<7:0>(v10995) + zext<?>(v11104)) - (((((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0) | ((((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0) & ((v11066 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11018))))
  t424 = concat(extract<63:8>(v10996), (((extract<7:0>(v10995) + zext<?>(v11104)) - (((((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0) | ((((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0) & ((v11066 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11018))) + 0x1f))
  t425 = zext<?>(v11218)
  t426 = (v11219 << 0x3a)
  t427 = (v11194 - v11228)
  t428 = (v11230 + v11221)
  t429 = (v10374 - v10384)
  t430 = (v11228 + v11256)
  t431 = (v11246 - v11256)
  t432 = (v11268 * v11276)
  t433 = (v11278 + v11260)
  t434 = (v11310 - v11303)
  t435 = (v11320 + v11312)
  t436 = (v11322 * v10190)
  t437 = (v11336 + v11330)
  t438 = (v11365 + v8532)
  t439 = (v11392 * v8010)
  t440 = (v11398 + v11394)
  t441 = (v11394 - v11408)
  t442 = (v11420 + v11412)
  t443 = (v11422 * v8503)
  t444 = (v11412 - v11430)
  t445 = (v11442 + v11434)
  t446 = (v11434 - v11452)
  t447 = (v11464 + v11456)
  t448 = (v11466 * v8908)
  t449 = (v11456 - v11474)
  t450 = (v11486 + v11478)
  t451 = (v11478 - v11496)
  t452 = (v11508 + v11500)
  t453 = (v11510 * v11276)
  t454 = (v11408 + v8297)
  t455 = (v11522 + v11430)
  t456 = (v11530 + v11452)
  t457 = (v11538 + v11474)
  t458 = (v11546 + v11496)
  t459 = (v11554 + v11518)
  t460 = (v11570 + v11562)
  t461 = (v11572 + v11112)
  t462 = extract<63:56>(v2059)
  t463 = extract<55:48>(v2059)
  t464 = extract<47:40>(v2059)
  t465 = extract<39:32>(v2059)
  t466 = extract<31:24>(v2059)
  t467 = extract<23:16>(v2059)
  t468 = extract<15:8>(v2059)
  t469 = extract<63:56>(v2050)
  t470 = extract<55:48>(v2050)
  t471 = extract<47:40>(v2050)
  t472 = extract<39:32>(v2050)
  t473 = extract<31:24>(v2050)
  t474 = extract<23:16>(v2050)
  t475 = extract<15:8>(v2050)
  t476 = extract<63:56>(v2056)
  t477 = extract<55:48>(v2056)
  t478 = extract<47:40>(v2056)
  t479 = extract<39:32>(v2056)
  t480 = extract<31:24>(v2056)
  t481 = extract<23:16>(v2056)
  t482 = extract<15:8>(v2056)
  t483 = extract<63:56>(v2048)
  t484 = extract<55:48>(v2048)
  t485 = extract<47:40>(v2048)
  t486 = extract<39:32>(v2048)
  t487 = extract<31:24>(v2048)
  t488 = extract<23:16>(v2048)
  t489 = extract<15:8>(v2048)
  t490 = extract<63:56>(v2049)
  t491 = extract<55:48>(v2049)
  t492 = extract<47:40>(v2049)
  t493 = extract<39:32>(v2049)
  t494 = extract<31:24>(v2049)
  t495 = extract<23:16>(v2049)
  t496 = extract<15:8>(v2049)
  t497 = extract<63:56>(v2055)
  t498 = extract<55:48>(v2055)
  t499 = extract<47:40>(v2055)
  t500 = extract<39:32>(v2055)
  t501 = extract<31:24>(v2055)
  t502 = extract<23:16>(v2055)
  t503 = extract<15:8>(v2055)
  t504 = extract<63:56>(v2054)
  t505 = extract<55:48>(v2054)
  t506 = extract<47:40>(v2054)
  t507 = extract<39:32>(v2054)
  t508 = extract<31:24>(v2054)
  t509 = extract<23:16>(v2054)
  t510 = extract<15:8>(v2054)
  t511 = extract<63:56>(v2051)
  t512 = extract<55:48>(v2051)
  t513 = extract<47:40>(v2051)
  t514 = extract<39:32>(v2051)
  t515 = extract<31:24>(v2051)
  t516 = extract<23:16>(v2051)
  t517 = extract<15:8>(v2051)
  t518 = extract<63:56>(v2247)
  t519 = extract<55:48>(v2247)
  t520 = extract<47:40>(v2247)
  t521 = extract<39:32>(v2247)
  t522 = extract<31:24>(v2247)
  t523 = extract<23:16>(v2247)
  t524 = extract<15:8>(v2247)
  t525 = extract<63:56>(v2058)
  t526 = extract<55:48>(v2058)
  t527 = extract<47:40>(v2058)
  t528 = extract<39:32>(v2058)
  t529 = extract<31:24>(v2058)
  t530 = extract<23:16>(v2058)
  t531 = extract<15:8>(v2058)
  t532 = extract<63:56>(v2053)
  t533 = extract<55:48>(v2053)
  t534 = extract<47:40>(v2053)
  t535 = extract<39:32>(v2053)
  t536 = extract<31:24>(v2053)
  t537 = extract<23:16>(v2053)
  t538 = extract<15:8>(v2053)
  t539 = extract<63:56>(v2057)
  t540 = extract<55:48>(v2057)
  t541 = extract<47:40>(v2057)
  t542 = extract<39:32>(v2057)
  t543 = extract<31:24>(v2057)
  t544 = extract<23:16>(v2057)
  t545 = extract<15:8>(v2057)
  t546 = extract<63:56>(v3221)
  t547 = extract<55:48>(v3221)
  t548 = extract<47:40>(v3221)
  t549 = extract<39:32>(v3221)
  t550 = extract<31:24>(v3221)
  t551 = extract<23:16>(v3221)
  t552 = extract<15:8>(v3221)
  t553 = extract<63:56>(v3240)
  t554 = extract<55:48>(v3240)
  t555 = extract<47:40>(v3240)
  t556 = extract<39:32>(v3240)
  t557 = extract<31:24>(v3240)
  t558 = extract<23:16>(v3240)
  t559 = extract<15:8>(v3240)
  t560 = extract<63:56>(v4171)
  t561 = extract<55:48>(v4171)
  t562 = extract<47:40>(v4171)
  t563 = extract<39:32>(v4171)
  t564 = extract<31:24>(v4171)
  t565 = extract<23:16>(v4171)
  t566 = extract<15:8>(v4171)
  t567 = extract<63:56>(v4184)
  t568 = extract<55:48>(v4184)
  t569 = extract<47:40>(v4184)
  t570 = extract<39:32>(v4184)
  t571 = extract<31:24>(v4184)
  t572 = extract<23:16>(v4184)
  t573 = extract<15:8>(v4184)
  t574 = extract<63:56>(v4197)
  t575 = extract<55:48>(v4197)
  t576 = extract<47:40>(v4197)
  t577 = extract<39:32>(v4197)
  t578 = extract<31:24>(v4197)
  t579 = extract<23:16>(v4197)
  t580 = extract<15:8>(v4197)
  t581 = extract<31:0>(v2058)
  t582 = extract<63:56>(v4224)
  t583 = extract<55:48>(v4224)
  t584 = extract<47:40>(v4224)
  t585 = extract<39:32>(v4224)
  t586 = extract<63:56>(v4237)
  t587 = extract<55:48>(v4237)
  t588 = extract<47:40>(v4237)
  t589 = extract<39:32>(v4237)
  t590 = extract<31:24>(v4237)
  t591 = extract<23:16>(v4237)
  t592 = extract<15:8>(v4237)
  t593 = extract<63:56>(v5082)
  t594 = extract<55:48>(v5082)
  t595 = extract<47:40>(v5082)
  t596 = extract<39:32>(v5082)
  t597 = extract<31:24>(v5082)
  t598 = extract<23:16>(v5082)
  t599 = extract<15:8>(v5082)
  t600 = extract<63:56>(v5166)
  t601 = extract<55:48>(v5166)
  t602 = extract<47:40>(v5166)
  t603 = extract<39:32>(v5166)
  t604 = extract<31:24>(v5166)
  t605 = extract<23:16>(v5166)
  t606 = extract<15:8>(v5166)
  t607 = extract<63:56>(v5225)
  t608 = extract<55:48>(v5225)
  t609 = extract<47:40>(v5225)
  t610 = extract<39:32>(v5225)
  t611 = extract<31:24>(v5225)
  t612 = extract<23:16>(v5225)
  t613 = extract<15:8>(v5225)
  t614 = extract<63:56>(v5106)
  t615 = extract<55:48>(v5106)
  t616 = extract<47:40>(v5106)
  t617 = extract<39:32>(v5106)
  t618 = extract<31:24>(v5106)
  t619 = extract<23:16>(v5106)
  t620 = extract<15:8>(v5106)
  t621 = extract<63:56>(v6090)
  t622 = extract<55:48>(v6090)
  t623 = extract<47:40>(v6090)
  t624 = extract<39:32>(v6090)
  t625 = extract<31:24>(v6090)
  t626 = extract<23:16>(v6090)
  t627 = extract<15:8>(v6090)
  t628 = extract<63:56>(v6501)
  t629 = extract<55:48>(v6501)
  t630 = extract<47:40>(v6501)
  t631 = extract<39:32>(v6501)
  t632 = extract<31:24>(v6501)
  t633 = extract<23:16>(v6501)
  t634 = extract<15:8>(v6501)
  t635 = extract<63:56>(v6459)
  t636 = extract<55:48>(v6459)
  t637 = extract<47:40>(v6459)
  t638 = extract<39:32>(v6459)
  t639 = extract<31:24>(v6459)
  t640 = extract<23:16>(v6459)
  t641 = extract<15:8>(v6459)
  t642 = extract<63:56>(v6493)
  t643 = extract<55:48>(v6493)
  t644 = extract<47:40>(v6493)
  t645 = extract<39:32>(v6493)
  t646 = extract<31:24>(v6493)
  t647 = extract<23:16>(v6493)
  t648 = extract<15:8>(v6493)
  t649 = (v6649 & v6634)
  t650 = (v6649 - v6679)
  t651 = extract<63:56>(v6773)
  t652 = extract<55:48>(v6773)
  t653 = extract<47:40>(v6773)
  t654 = extract<39:32>(v6773)
  t655 = extract<31:24>(v6773)
  t656 = extract<23:16>(v6773)
  t657 = extract<15:8>(v6773)
  t658 = extract<63:56>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t659 = extract<55:48>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t660 = extract<47:40>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t661 = extract<39:32>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t662 = extract<31:24>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t663 = extract<23:16>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t664 = extract<15:8>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t665 = extract<63:56>(zext<?>(v6819))
  t666 = extract<55:48>(zext<?>(v6819))
  t667 = extract<47:40>(zext<?>(v6819))
  t668 = extract<39:32>(zext<?>(v6819))
  t669 = extract<31:24>(zext<?>(v6819))
  t670 = extract<23:16>(zext<?>(v6819))
  t671 = extract<15:8>(v6819)
  t672 = extract<63:56>(v6831)
  t673 = extract<55:48>(v6831)
  t674 = extract<47:40>(v6831)
  t675 = extract<39:32>(v6831)
  t676 = extract<31:24>(v6831)
  t677 = extract<23:16>(v6831)
  t678 = extract<63:56>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t679 = extract<55:48>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t680 = extract<47:40>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t681 = extract<39:32>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t682 = extract<31:24>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t683 = extract<23:16>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t684 = extract<15:8>(bvurem(concat(v6744, v6718), zext<?>(v6664)))
  t685 = extract<63:56>(v6770)
  t686 = extract<55:48>(v6770)
  t687 = extract<47:40>(v6770)
  t688 = extract<39:32>(v6770)
  t689 = extract<31:24>(v6770)
  t690 = extract<23:16>(v6770)
  t691 = extract<15:8>(v6770)
  t692 = extract<63:56>(v6634)
  t693 = extract<55:48>(v6634)
  t694 = extract<47:40>(v6634)
  t695 = extract<39:32>(v6634)
  t696 = extract<31:24>(v6634)
  t697 = extract<23:16>(v6634)
  t698 = extract<15:8>(v6634)
  t699 = extract<63:56>(v6664)
  t700 = extract<55:48>(v6664)
  t701 = extract<47:40>(v6664)
  t702 = extract<39:32>(v6664)
  t703 = extract<31:24>(v6664)
  t704 = extract<23:16>(v6664)
  t705 = extract<15:8>(v6664)
  t706 = extract<63:56>(v6481)
  t707 = extract<55:48>(v6481)
  t708 = extract<47:40>(v6481)
  t709 = extract<39:32>(v6481)
  t710 = extract<31:24>(v6481)
  t711 = extract<23:16>(v6481)
  t712 = extract<15:8>(v6481)
  t713 = extract<63:56>(v6485)
  t714 = extract<55:48>(v6485)
  t715 = extract<47:40>(v6485)
  t716 = extract<39:32>(v6485)
  t717 = extract<31:24>(v6485)
  t718 = extract<23:16>(v6485)
  t719 = extract<15:8>(v6485)
  t720 = extract<63:56>(v6969)
  t721 = extract<55:48>(v6969)
  t722 = extract<47:40>(v6969)
  t723 = extract<39:32>(v6969)
  t724 = extract<31:24>(v6969)
  t725 = extract<23:16>(v6969)
  t726 = extract<15:8>(v6969)
  t727 = extract<63:56>(v6776)
  t728 = extract<55:48>(v6776)
  t729 = extract<47:40>(v6776)
  t730 = extract<39:32>(v6776)
  t731 = extract<31:24>(v6776)
  t732 = extract<23:16>(v6776)
  t733 = extract<15:8>(v6776)
  t734 = extract<63:56>(v6505)
  t735 = extract<55:48>(v6505)
  t736 = extract<47:40>(v6505)
  t737 = extract<39:32>(v6505)
  t738 = extract<31:24>(v6505)
  t739 = extract<23:16>(v6505)
  t740 = extract<15:8>(v6505)
  t741 = extract<63:56>(v6515)
  t742 = extract<55:48>(v6515)
  t743 = extract<47:40>(v6515)
  t744 = extract<39:32>(v6515)
  t745 = extract<31:24>(v6515)
  t746 = extract<23:16>(v6515)
  t747 = extract<15:8>(v6515)
  t748 = extract<63:56>(v6765)
  t749 = extract<55:48>(v6765)
  t750 = extract<47:40>(v6765)
  t751 = extract<39:32>(v6765)
  t752 = extract<31:24>(v6765)
  t753 = extract<23:16>(v6765)
  t754 = extract<15:8>(v6765)
  t755 = extract<63:56>(v7514)
  t756 = extract<55:48>(v7514)
  t757 = extract<47:40>(v7514)
  t758 = extract<39:32>(v7514)
  t759 = extract<31:24>(v7514)
  t760 = extract<23:16>(v7514)
  t761 = extract<15:8>(v7514)
  t762 = extract<63:56>(v7642)
  t763 = extract<55:48>(v7642)
  t764 = extract<47:40>(v7642)
  t765 = extract<39:32>(v7642)
  t766 = extract<31:24>(v7642)
  t767 = extract<23:16>(v7642)
  t768 = extract<15:8>(v7642)
  t769 = (v7943 - v7950)
  t770 = (extract<31:0>(v7967) & extract<31:0>(v7890))
  t771 = (0xec6c7843 * extract<31:0>(v6515))
  t772 = extract<63:56>(v8265)
  t773 = extract<55:48>(v8265)
  t774 = extract<47:40>(v8265)
  t775 = extract<39:32>(v8265)
  t776 = extract<31:24>(v8264)
  t777 = extract<23:16>(v8264)
  t778 = extract<15:8>(v8264)
  t779 = extract<63:56>(v8010)
  t780 = extract<55:48>(v8010)
  t781 = extract<47:40>(v8010)
  t782 = extract<39:32>(v8010)
  t783 = extract<31:24>(v8009)
  t784 = extract<23:16>(v8009)
  t785 = extract<15:8>(v8009)
  t786 = extract<63:56>(v8297)
  t787 = extract<55:48>(v8297)
  t788 = extract<47:40>(v8297)
  t789 = extract<39:32>(v8297)
  t790 = extract<31:24>(v8297)
  t791 = extract<23:16>(v8297)
  t792 = extract<15:8>(v8297)
  t793 = (v8432 - v8439)
  t794 = (0x1 & ((v8359 == 1) ? 0x1 : 0x0))
  t795 = zext<?>(v8498)
  t796 = (extract<31:0>(v8456) & v8499)
  t797 = extract<63:56>(v8503)
  t798 = extract<55:48>(v8503)
  t799 = extract<47:40>(v8503)
  t800 = extract<39:32>(v8503)
  t801 = extract<31:24>(v8502)
  t802 = extract<23:16>(v8502)
  t803 = extract<15:8>(v8502)
  t804 = extract<63:56>(v8532)
  t805 = extract<55:48>(v8532)
  t806 = extract<47:40>(v8532)
  t807 = extract<39:32>(v8532)
  t808 = extract<31:24>(v8532)
  t809 = extract<23:16>(v8532)
  t810 = extract<15:8>(v8532)
  t811 = (v8882 - v8889)
  t812 = (((v8820 == 1) ? 0x1 : 0x0) & 0x1)
  t813 = zext<?>(v8903)
  t814 = (extract<31:0>(v8901) & v8904)
  t815 = extract<63:56>(v8908)
  t816 = extract<55:48>(v8908)
  t817 = extract<47:40>(v8908)
  t818 = extract<39:32>(v8908)
  t819 = extract<31:24>(v8907)
  t820 = extract<23:16>(v8907)
  t821 = extract<15:8>(v8907)
  t822 = (v9346 - v9353)
  t823 = (((v9273 == 1) ? 0x1 : 0x0) & 0x1)
  t824 = zext<?>(v9372)
  t825 = (extract<31:0>(v9370) & v9373)
  t826 = extract<63:56>(v9529)
  t827 = extract<55:48>(v9529)
  t828 = extract<47:40>(v9529)
  t829 = extract<39:32>(v9529)
  t830 = extract<31:24>(v9529)
  t831 = extract<23:16>(v9529)
  t832 = extract<15:8>(v9529)
  t833 = extract<63:56>(v9592)
  t834 = extract<55:48>(v9592)
  t835 = extract<47:40>(v9592)
  t836 = extract<39:32>(v9592)
  t837 = extract<63:56>(v9703)
  t838 = extract<55:48>(v9703)
  t839 = extract<47:40>(v9703)
  t840 = extract<39:32>(v9703)
  t841 = extract<31:24>(v9703)
  t842 = extract<23:16>(v9703)
  t843 = extract<15:8>(v9703)
  t844 = extract<31:0>(v7514)
  t845 = extract<63:56>(v9384)
  t846 = extract<55:48>(v9384)
  t847 = extract<47:40>(v9384)
  t848 = extract<39:32>(v9384)
  t849 = extract<31:24>(v9376)
  t850 = extract<23:16>(v9376)
  t851 = extract<15:8>(v9376)
  t852 = extract<63:56>(v10190)
  t853 = extract<55:48>(v10190)
  t854 = extract<47:40>(v10190)
  t855 = extract<39:32>(v10190)
  t856 = extract<31:24>(v10190)
  t857 = extract<23:16>(v10190)
  t858 = extract<15:8>(v10190)
  t859 = extract<63:56>(v10212)
  t860 = extract<55:48>(v10212)
  t861 = extract<47:40>(v10212)
  t862 = extract<39:32>(v10212)
  t863 = extract<31:24>(v10212)
  t864 = extract<23:16>(v10212)
  t865 = extract<15:8>(v10212)
  t866 = extract<31:0>(bvurem(concat(v6699, v6698), zext<?>(v6664)))
  t867 = (extract<31:0>(v10325) << 0x4)
  t868 = (extract<31:0>(bvurem(concat(v6699, v6698), zext<?>(v6664))) >> 0x18)
  t869 = (v10348 & 0xf)
  t870 = (v10356 | v10332)
  t871 = extract<63:56>(v10384)
  t872 = extract<55:48>(v10384)
  t873 = extract<47:40>(v10384)
  t874 = extract<39:32>(v10384)
  t875 = extract<31:24>(v10384)
  t876 = extract<23:16>(v10384)
  t877 = extract<15:8>(v10384)
  t878 = extract<63:56>(v10399)
  t879 = extract<55:48>(v10399)
  t880 = extract<47:40>(v10399)
  t881 = extract<39:32>(v10399)
  t882 = extract<31:24>(v10399)
  t883 = extract<23:16>(v10399)
  t884 = extract<15:8>(v10399)
  t885 = (v10342 & 0x3fff)
  t886 = (v10418 << 0x4)
  t887 = (v10345 << 0x4)
  t888 = (v10434 & 0xffc0000)
  t889 = (v10442 | v10426)
  t890 = (v10450 >> 0x1)
  t891 = (v10450 - v10426)
  t892 = (v10364 + zext<?>(v10479))
  t893 = (v10485 << 0x1b)
  t894 = (v10496 | v10469)
  t895 = (v10504 & 0x1ffffff8)
  t896 = (v10504 & 0x1fffffff)
  t897 = (v10485 >> 0x2)
  t898 = (v10568 - v10558)
  t899 = (extract<7:0>(v10593) + zext<?>(v10612))
  t900 = zext<?>(v10642)
  t901 = extract<63:56>(v10757)
  t902 = extract<55:48>(v10757)
  t903 = extract<47:40>(v10757)
  t904 = extract<39:32>(v10757)
  t905 = extract<31:24>(v10757)
  t906 = extract<23:16>(v10757)
  t907 = extract<15:8>(v10757)
  t908 = extract<31:0>(v10739)
  t909 = (v10787 & 0x1fffffff)
  t910 = (v10802 & 0x4710862)
  t911 = (v10805 + v10805)
  t912 = (0x4710862 + extract<31:0>(v10739))
  t913 = (v10822 & 0x1fffffff)
  t914 = -(v10813)
  t915 = extract<31:0>((v10840 + v10739))
  t916 = (v10848 + 0x4710862)
  t917 = (v10851 & 0x1fffffff)
  t918 = extract<31:0>(v10870)
  t919 = (v10877 & 0x1fffffff)
  t920 = (extract<31:0>(v10890) & 0x1102f0e8)
  t921 = (v10860 - v10831)
  t922 = (v10831 - v10792)
  t923 = ((extract<31:0>(v10870) + 0x18817874) + zext<?>(v10924))
  t924 = (v10930 - v10897)
  t925 = (v10941 - extract<31:0>(v10920))
  t926 = extract<31:0>(v10747)
  t927 = (v10975 << 0x6)
  t928 = (extract<31:0>(v10988) | v10978)
  t929 = (extract<31:0>(v10747) << 0x7)
  t930 = (extract<31:0>(v11011) | v11003)
  t931 = (v10950 & 0x1fffffff)
  t932 = (v10930 & 0x1fffffff)
  t933 = (v10897 | extract<31:0>(v10920))
  t934 = -(v11044)
  t935 = (v11052 & 0x1fffffff)
  t936 = (v11028 - v11036)
  t937 = (v11036 - v10880)
  t938 = extract<63:56>(v11112)
  t939 = extract<55:48>(v11112)
  t940 = extract<47:40>(v11112)
  t941 = extract<39:32>(v11112)
  t942 = extract<31:24>(v11112)
  t943 = extract<23:16>(v11112)
  t944 = extract<15:8>(v11112)
  t945 = extract<63:56>(v11125)
  t946 = extract<55:48>(v11125)
  t947 = extract<47:40>(v11125)
  t948 = extract<39:32>(v11125)
  t949 = extract<31:24>(v11125)
  t950 = extract<23:16>(v11125)
  t951 = extract<15:8>(v11125)
  t952 = extract<63:56>(v9891)
  t953 = extract<55:48>(v9891)
  t954 = extract<47:40>(v9891)
  t955 = extract<39:32>(v9891)
  t956 = extract<31:24>(v9891)
  t957 = extract<23:16>(v9891)
  t958 = extract<15:8>(v9891)
  t959 = extract<63:56>(v10121)
  t960 = extract<55:48>(v10121)
  t961 = extract<47:40>(v10121)
  t962 = extract<39:32>(v10121)
  t963 = extract<31:24>(v10121)
  t964 = extract<23:16>(v10121)
  t965 = extract<15:8>(v10121)
  t966 = extract<63:56>(v11160)
  t967 = extract<55:48>(v11160)
  t968 = extract<47:40>(v11160)
  t969 = extract<39:32>(v11160)
  t970 = extract<31:24>(v11160)
  t971 = extract<23:16>(v11160)
  t972 = extract<15:8>(v11160)
  t973 = extract<63:56>(v10287)
  t974 = extract<55:48>(v10287)
  t975 = extract<47:40>(v10287)
  t976 = extract<39:32>(v10287)
  t977 = extract<31:24>(v10287)
  t978 = extract<23:16>(v10287)
  t979 = extract<15:8>(v10287)
  t980 = (((extract<7:0>(v10995) + zext<?>(v11104)) - (((((~(v11079) & ~(v11083)) == 1) ? 0x1 : 0x0) | ((((~(v10914) & ~(v10918)) == 1) ? 0x1 : 0x0) & ((v11066 == 1) ? 0x1 : 0x0))) + extract<7:0>(v11018))) + 0x1f)
  t981 = zext<?>(v11217)
  t982 = extract<63:56>(v11282)
  t983 = extract<55:48>(v11282)
  t984 = extract<47:40>(v11282)
  t985 = extract<39:32>(v11282)
  t986 = extract<31:24>(v11282)
  t987 = extract<23:16>(v11282)
  t988 = extract<15:8>(v11282)
  t989 = extract<63:56>(v11344)
  t990 = extract<55:48>(v11344)
  t991 = extract<47:40>(v11344)
  t992 = extract<39:32>(v11344)
  t993 = extract<31:24>(v11344)
  t994 = extract<23:16>(v11344)
  t995 = extract<15:8>(v11344)
  t996 = extract<63:56>(v11373)
  t997 = extract<55:48>(v11373)
  t998 = extract<47:40>(v11373)
  t999 = extract<39:32>(v11373)
  t1000 = extract<31:24>(v11373)
  t1001 = extract<23:16>(v11373)
  t1002 = extract<15:8>(v11373)
  t1003 = extract<7:0>(v11668)
  t1004 = (0x2 * extract<7:0>(v11668))
  t1005 = (0x3 * extract<7:0>(v11668))
  t1006 = (0x4 * extract<7:0>(v11668))
  t1007 = (0x5 * extract<7:0>(v11668))
  t1008 = (0x6 * extract<7:0>(v11668))
  t1009 = (0x7 * extract<7:0>(v11668))
  t1010 = (0x8 * extract<7:0>(v11668))
  t1011 = (0x9 * extract<7:0>(v11668))
  t1012 = (0xa * extract<7:0>(v11668))
  t1013 = (0xb * extract<7:0>(v11668))
  t1014 = (0xc * extract<7:0>(v11668))
  t1015 = (0xd * extract<7:0>(v11668))
  t1016 = (0xe * extract<7:0>(v11668))
  t1017 = (0xf * extract<7:0>(v11668))
  t1018 = (0x10 * extract<7:0>(v11668))
  t1019 = (0x11 * extract<7:0>(v11668))
  t1020 = (0x12 * extract<7:0>(v11668))
  t1021 = (0x13 * extract<7:0>(v11668))
  t1022 = (0x14 * extract<7:0>(v11668))
  t1023 = (0x15 * extract<7:0>(v11668))
  t1024 = (0x16 * extract<7:0>(v11668))
  t1025 = (0x17 * extract<7:0>(v11668))
  t1026 = (0x18 * extract<7:0>(v11668))
  t1027 = (0x19 * extract<7:0>(v11668))
  t1028 = (0x1a * extract<7:0>(v11668))
  t1029 = (0x1b * extract<7:0>(v11668))
  t1030 = (0x1c * extract<7:0>(v11668))
  t1031 = (0x1d * extract<7:0>(v11668))
  t1032 = (0x1e * extract<7:0>(v11668))
  t1033 = (0x1f * extract<7:0>(v11668))
  t1034 = (0x20 * extract<7:0>(v11668))
  t1035 = (0x21 * extract<7:0>(v11668))
  t1036 = (0x22 * extract<7:0>(v11668))
  t1037 = (0x23 * extract<7:0>(v11668))
  t1038 = (0x24 * extract<7:0>(v11668))
  t1039 = (0x25 * extract<7:0>(v11668))
  t1040 = (0x26 * extract<7:0>(v11668))
  t1041 = (0x27 * extract<7:0>(v11668))
  t1042 = (0x28 * extract<7:0>(v11668))
  t1043 = (0x29 * extract<7:0>(v11668))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1810f1777: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1807bbcfd: mov rbp, rsp
    rbp = v2770;

    // 0x1807bbd07: mov rdx, qword ptr [r12 + 0x50]
    rdx = v2234;

    // 0x1807bbd13: mov r9, qword ptr [r12 + 0x170]
    r9 = v2411;

    // 0x1807bbd1b: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1807bbd49: mov rax, rdx
    rax = v2792;

    // 0x1807bbd5f: mov r15, rdx
    r15 = v2859;

    // 0x1807bbd99: mov rdi, r9
    rdi = v2805;

    // 0x1807bbd9c: xor rdi, rsi
    rdi = v2913;

    // 0x1807bbda3: mov rcx, rdi
    rcx = v2924;

    // 0x1807bbdaa: mov r8, rdi
    r8 = v2924;

    // 0x1807bbdc1: mov r13, rax
    r13 = v2955;

    // 0x1807bbdcb: mov r10, r8
    r10 = v2972;

    // 0x1807bbdd8: mov rdi, r9
    rdi = v2805;

    // 0x1807bbddb: mov rax, r9
    rax = v2805;

    // 0x1807bbdde: xor rdi, rdx
    rdi = v2978;

    // 0x1807bbde5: mov rcx, rdi
    rcx = v2991;

    // 0x1807bbdec: mov rsi, rdi
    rsi = v2991;

    // 0x1807bbe03: xor r9, r8
    r9 = v3027;

    // 0x1807bbe0a: mov rcx, r9
    rcx = v3036;

    // 0x1807bbe11: mov rdi, r9
    rdi = v3036;

    // 0x1807bbe33: mov r8, rax
    r8 = v2982;

    // 0x1807bbe36: xor r8, rdx
    r8 = v3087;

    // 0x1807bbe3d: mov rcx, r8
    rcx = v3098;

    // 0x1807bbe44: mov r9, r8
    r9 = v3098;

    // 0x1807bbe4b: shr r9, cl
    r9 = v3113;

    // 0x1807bbe9c: mov rdi, qword ptr [r12 + 0x38]
    rdi = v2050;

    // 0x1807bbea1: add rdi, rdx
    rdi = t1;

    // 0x1807bbeab: add rdx, qword ptr [r12 + 8]
    rdx = t2;

    // 0x1807bbeea: mov r9, rax
    r9 = v2982;

    // 0x1807bbeed: xor r9, r8
    r9 = v3322;

    // 0x1807bbef4: mov rcx, r9
    rcx = v3333;

    // 0x1807bbefb: mov rbx, r9
    rbx = v3333;

    // 0x1807bbf4e: mov r9, rax
    r9 = v2982;

    // 0x1807bbf51: xor r9, rsi
    r9 = v3435;

    // 0x1807bbf58: mov rcx, r9
    rcx = v3446;

    // 0x1807bbf5f: mov r8, r9
    r8 = v3446;

    // 0x1807bbf7a: mov rbx, rax
    rbx = v2982;

    // 0x1807bbf7d: xor rbx, r9
    rbx = v3486;

    // 0x1807bbf84: mov rcx, rbx
    rcx = v3497;

    // 0x1807bbf8b: mov rsi, rbx
    rsi = v3497;

    // 0x1807bbfb6: mov rbx, rax
    rbx = v2982;

    // 0x1807bbfb9: xor rbx, r8
    rbx = v3553;

    // 0x1807bbfc0: mov rcx, rbx
    rcx = v3564;

    // 0x1807bbfc7: mov r15, rbx
    r15 = v3564;

    // 0x1807bbffc: sub rbx, rdx
    rbx = v3640;

    // 0x1807bbfff: imul rbx, r8
    rbx = v3642;

    // 0x1807bc014: mov r15, rax
    r15 = v2982;

    // 0x1807bc017: xor r15, r9
    r15 = v3663;

    // 0x1807bc01e: mov rcx, r15
    rcx = v3674;

    // 0x1807bc025: mov r13, r15
    r13 = v3674;

    // 0x1807bc050: mov r15, r8
    r15 = v3745;

    // 0x1807bc05d: mov r9, rax
    r9 = v2982;

    // 0x1807bc060: xor r9, r8
    r9 = v3749;

    // 0x1807bc067: mov rcx, r9
    rcx = v3760;

    // 0x1807bc06e: mov r10, r9
    r10 = v3760;

    // 0x1807bc094: add rbx, rdx
    rbx = v3650;

    // 0x1807bc097: mov rcx, r10
    rcx = v3820;

    // 0x1807bc0d0: add r10, rbx
    r10 = v3838;

    // 0x1807bc0dd: mov rsi, rax
    rsi = v2982;

    // 0x1807bc0e0: xor rsi, rdx
    rsi = v3904;

    // 0x1807bc0e7: mov rcx, rsi
    rcx = v3915;

    // 0x1807bc0ee: mov rbx, rsi
    rbx = v3915;

    // 0x1807bc105: mov r9, rax
    r9 = v2982;

    // 0x1807bc108: xor r9, rdi
    r9 = v3951;

    // 0x1807bc10f: mov rcx, r9
    rcx = v3962;

    // 0x1807bc116: mov rsi, r9
    rsi = v3962;

    // 0x1807bc138: mov rdi, rax
    rdi = v2982;

    // 0x1807bc13b: mov r8, rax
    r8 = v2982;

    // 0x1807bc13e: xor rdi, rdx
    rdi = v4013;

    // 0x1807bc145: mov rcx, rdi
    rcx = v4026;

    // 0x1807bc14c: mov r9, rdi
    r9 = v4026;

    // 0x1807bc180: mov rsi, r12
    rsi = v2673;

    // 0x1807bc197: imul r12, rax
    r12 = v4104;

    // 0x1807bc1ac: mov rax, qword ptr [rsi]
    rax = v2710;

    // 0x1807bc1b3: mov rax, qword ptr [rsi + 0xa0]
    rax = v2055;

    // 0x1807bc1be: mov rax, qword ptr [rsi + 0xb8]
    rax = v2054;

    // 0x1807bc1cc: mov rax, qword ptr [rsi + 0xf0]
    rax = v2247;

    // 0x1807bc1e8: mov eax, dword ptr [rsi + 0x120]
    rax = t3;

    // 0x1807bc1f5: mov rax, qword ptr [rsi + 0x178]
    rax = v2057;

    // 0x1807bc20a: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3174;

    // 0x1807bc22f: mov r14, r8
    r14 = v4017;

    // 0x1807bc232: xor r14, rsi
    r14 = v4282;

    // 0x1807bc239: mov rcx, r14
    rcx = v4304;

    // 0x1807bc240: mov r15, r14
    r15 = v4304;

    // 0x1807bc247: shr r15, cl
    r15 = v4319;

    // 0x1807bc24a: mov rcx, qword ptr [rbp - 0x20]
    rcx = v3263;

    // 0x1807bc27d: mov rdi, rcx
    rdi = v4388;

    // 0x1807bc28e: mov rdx, r8
    rdx = v4017;

    // 0x1807bc291: xor rdx, rax
    rdx = v4408;

    // 0x1807bc298: mov rcx, rdx
    rcx = v4419;

    // 0x1807bc29f: mov rsi, rdx
    rsi = v4419;

    // 0x1807bc2ba: mov rax, rsi
    rax = v4459;

    // 0x1807bc2da: mov rsi, r9
    rsi = v4335;

    // 0x1807bc2dd: xor rsi, rdx
    rsi = v4505;

    // 0x1807bc2e4: mov rcx, rsi
    rcx = v4516;

    // 0x1807bc2eb: mov rax, rsi
    rax = v4516;

    // 0x1807bc302: mov r14, r9
    r14 = v4335;

    // 0x1807bc305: xor r14, rbx
    r14 = v4552;

    // 0x1807bc30c: mov rcx, r14
    rcx = v4563;

    // 0x1807bc313: mov rsi, r14
    rsi = v4563;

    // 0x1807bc335: mov rbx, r9
    rbx = v4335;

    // 0x1807bc338: xor rbx, rdx
    rbx = v4614;

    // 0x1807bc33f: mov rcx, rbx
    rcx = v4625;

    // 0x1807bc346: mov r14, rbx
    r14 = v4625;

    // 0x1807bc37b: mov r8, qword ptr [rbp - 0x10]
    r8 = v2826;

    // 0x1807bc38a: lea rdx, [r12 + r13]
    rdx = v4125;

    // 0x1807bc3b6: mov r8, r9
    r8 = v4335;

    // 0x1807bc3b9: xor r8, r14
    r8 = v4758;

    // 0x1807bc3c0: mov rcx, r8
    rcx = v4769;

    // 0x1807bc3c7: mov rdi, r8
    rdi = v4769;

    // 0x1807bc3f7: mov r8, rdi
    r8 = v4832;

    // 0x1807bc404: mov rdi, r9
    rdi = v4335;

    // 0x1807bc407: xor rdi, rsi
    rdi = v4841;

    // 0x1807bc40e: mov rcx, rdi
    rcx = v4852;

    // 0x1807bc415: mov r14, rdi
    r14 = v4852;

    // 0x1807bc42d: mov rax, r14
    rax = v4892;

    // 0x1807bc436: sub rax, r13
    rax = v4920;

    // 0x1807bc439: sub rax, r11
    rax = v4928;

    // 0x1807bc44d: add rdx, r11
    rdx = v4954;

    // 0x1807bc468: add rax, rcx
    rax = v4972;

    // 0x1807bc46f: mov r13, qword ptr [rbp - 0x40]
    r13 = v4112;

    // 0x1807bc477: or r13, qword ptr [rbp - 0x48]
    r13 = v5016;

    // 0x1807bc47b: or r13, qword ptr [rbp - 0x18]
    r13 = v5023;

    // 0x1807bc47f: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v3221;

    // 0x1807bc486: imul rcx, r13
    rcx = v5037;

    // 0x1807bc48a: mov rax, qword ptr [rbp - 0x28]
    rax = v3240;

    // 0x1807bc48e: sub rax, rcx
    rax = t4;

    // 0x1807bc491: add rcx, qword ptr [rbp - 0x30]
    rcx = t5;

    // 0x1807bc49f: add rdx, rcx
    rdx = t6;

    // 0x1807bc4a2: or r8, qword ptr [rbp - 0x20]
    r8 = v4705;

    // 0x1807bc4aa: add rdx, rax
    rdx = v5063;

    // 0x1807bc4ad: mov r14, qword ptr [rbp - 0x68]
    r14 = v4267;

    // 0x1807bc4b1: mov rax, qword ptr [rbp - 0x78]
    rax = v4171;

    // 0x1807bc4b5: sub r14, rax
    r14 = t7;

    // 0x1807bc4bc: add r14, rax
    r14 = v5092;

    // 0x1807bc4bf: mov rcx, qword ptr [rbp - 0x88]
    rcx = v4184;

    // 0x1807bc4c6: sub rax, rcx
    rax = t8;

    // 0x1807bc4c9: imul rax, r13
    rax = v5116;

    // 0x1807bc4cd: mov rdi, qword ptr [rbp - 0x80]
    rdi = v4254;

    // 0x1807bc4d1: sub rdi, rcx
    rdi = t9;

    // 0x1807bc4d4: add rcx, rax
    rcx = t10;

    // 0x1807bc4d7: sub rdi, rax
    rdi = t11;

    // 0x1807bc4de: add rdi, rcx
    rdi = v5138;

    // 0x1807bc4e1: mov r12, rdi
    r12 = v5158;

    // 0x1807bc4e4: mov rcx, qword ptr [rbp - 0x98]
    rcx = v4197;

    // 0x1807bc4eb: mov rax, qword ptr [rbp - 0x90]
    rax = v4224;

    // 0x1807bc4f2: sub rcx, rax
    rcx = t12;

    // 0x1807bc4f5: imul rcx, r13
    rcx = v5172;

    // 0x1807bc4f9: sub r9, rax
    r9 = t13;

    // 0x1807bc4fc: add rax, rcx
    rax = t14;

    // 0x1807bc4ff: sub r9, rcx
    r9 = t15;

    // 0x1807bc506: mov r15, r8
    r15 = v5071;

    // 0x1807bc50d: add r9, rax
    r9 = v5192;

    // 0x1807bc515: mov rdi, qword ptr [rbp - 0x38]
    rdi = v4017;

    // 0x1807bc51c: mov r10, qword ptr [rbp - 0xa8]
    r10 = v4210;

    // 0x1807bc523: mov rcx, r10
    rcx = v5241;

    // 0x1807bc526: sub rcx, r11
    rcx = v5243;

    // 0x1807bc534: mov rax, qword ptr [rbp - 0x70]
    rax = v4364;

    // 0x1807bc53f: mov rax, qword ptr [rbp - 0xb0]
    rax = v4100;

    // 0x1807bc546: mov rbx, qword ptr [rbp - 0x10]
    rbx = v4995;

    // 0x1807bc563: mov r9, rax
    r9 = v5282;

    // 0x1807bc572: or rax, r15
    rax = v5212;

    // 0x1807bc579: mov rsi, rdi
    rsi = v5237;

    // 0x1807bc580: mov r8, r10
    r8 = v5241;

    // 0x1807bc583: lea rcx, [rsi + r10]
    rcx = v5241;

    // 0x1807bc58a: mov rdx, rcx
    rdx = v5383;

    // 0x1807bc58d: sub rcx, rsi
    rcx = v5383;

    // 0x1807bc590: mov rsi, rdi
    rsi = v5237;

    // 0x1807bc5aa: add rax, r11
    rax = v5239;

    // 0x1807bc5b7: mov rsi, r10
    rsi = v5241;

    // 0x1807bc5de: mov r15, r9
    r15 = v5341;

    // 0x1807bc5ef: mov rcx, rbx
    rcx = v5544;

    // 0x1807bc603: mov rsi, rdi
    rsi = v5576;

    // 0x1807bc611: mov r8, rax
    r8 = v5589;

    // 0x1807bc622: mov r9, r8
    r9 = v5606;

    // 0x1807bc655: mov r10, r8
    r10 = v5659;

    // 0x1807bc686: mov rax, rsi
    rax = v5633;

    // 0x1807bc6d1: mov r10, qword ptr [rbp - 0x28]
    r10 = v5071;

    // 0x1807bc6d5: or r13, r10
    r13 = v5030;

    // 0x1807bc6d8: mov rcx, qword ptr [rbp - 0x38]
    rcx = v4017;

    // 0x1807bc6df: imul rcx, r13
    rcx = v5907;

    // 0x1807bc6f7: mov rax, qword ptr [rbp - 0x30]
    rax = v5239;

    // 0x1807bc6ff: mov r12, qword ptr [rbp - 0xc8]
    r12 = v4237;

    // 0x1807bc706: sub rax, r12
    rax = t16;

    // 0x1807bc709: mov rcx, qword ptr [rbp - 0x58]
    rcx = v3622;

    // 0x1807bc70d: imul rax, rcx
    rax = v5948;

    // 0x1807bc711: sub rdx, r12
    rdx = t16;

    // 0x1807bc714: sub rdx, rax
    rdx = t17;

    // 0x1807bc717: mov rbx, qword ptr [rbp - 0x48]
    rbx = v3791;

    // 0x1807bc71f: add rdx, rax
    rdx = v5958;

    // 0x1807bc72c: mov r11, qword ptr [rbp - 0xe0]
    r11 = v3394;

    // 0x1807bc741: add rdi, rsi
    rdi = v6000;

    // 0x1807bc744: imul rdi, rcx
    rdi = v6002;

    // 0x1807bc75d: sub rsi, r8
    rsi = v6014;

    // 0x1807bc76d: mov rax, qword ptr [rbp - 0x40]
    rax = v4112;

    // 0x1807bc771: imul r9, rax
    r9 = v6040;

    // 0x1807bc775: mov r13, qword ptr [rbp - 0x18]
    r13 = v4388;

    // 0x1807bc779: or rax, r13
    rax = v6048;

    // 0x1807bc77c: or rax, r10
    rax = v6056;

    // 0x1807bc77f: add r12, rdx
    r12 = t18;

    // 0x1807bc782: neg rdx
    rdx = t19;

    // 0x1807bc785: imul rdx, rax
    rdx = v6078;

    // 0x1807bc789: add rdx, r12
    rdx = t20;

    // 0x1807bc793: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3278;

    // 0x1807bc79a: mov r12, qword ptr [rbp - 0x50]
    r12 = v4158;

    // 0x1807bc7b3: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v4459;

    // 0x1807bc7bd: sub rbx, rcx
    rbx = v6131;

    // 0x1807bc7cd: add rcx, rax
    rcx = v6113;

    // 0x1807bc7d4: add rcx, rdx
    rcx = v6157;

    // 0x1807bc7f1: mov rbx, qword ptr [rbp - 0xc0]
    rbx = v4839;

    // 0x1807bc7fc: add rdx, rax
    rdx = v6189;

    // 0x1807bc806: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v3820;

    // 0x1807bc80d: mov rdx, qword ptr [rbp - 0x60]
    rdx = v4892;

    // 0x1807bc824: mov rdx, rcx
    rdx = v6244;

    // 0x1807bc838: add rcx, rax
    rcx = v6256;

    // 0x1807bc84c: mov rax, r11
    rax = v5994;

    // 0x1807bc85d: sub rsi, rcx
    rsi = v6295;

    // 0x1807bc872: sub rsi, rdx
    rsi = v6315;

    // 0x1807bc87c: add rax, qword ptr [rbp - 0xf0]
    rax = v2792;

    // 0x1807bc886: add rax, r8
    rax = v6365;

    // 0x1807bc88c: add rax, rcx
    rax = v6381;

    // 0x1807bc88f: add rax, rdx
    rax = v6389;

    // 0x1807bc892: add rax, rsi
    rax = v6397;

    // 0x1807bc8a6: mov r12, r15
    r12 = v5533;

    // 0x1807bc8b0: pop rbp
    rbp = v2057;

    // 0x1803d2f1e: mov rsp, r12
    rsp = v6431;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v2059;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v5082;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v5166;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v5225;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v5106;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v2054;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v2247;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v5441;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v2058;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v2053;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v5919;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6090;

    // 0x18000fc45: mov r8, rcx
    r8 = v6473;

    // 0x18000fc52: mov r10, rdx
    r10 = v6475;

    // 0x18000fc55: imul r10, r9
    r10 = t21;

    // 0x18000fc59: mov rax, r10
    rax = v6579;

    // 0x18000fc5c: shr rax, 0x20
    rax = t22;

    // 0x18000fc60: mov rcx, r10
    rcx = v6579;

    // 0x18000fc63: shr rcx, 0x3c
    rcx = t23;

    // 0x18000fc67: shr rax, cl
    rax = t24;

    // 0x18000fc6a: xor rax, r10
    rax = t25;

    // 0x18000fc6d: imul rax, r9
    rax = t26;

    // 0x18000fc71: xor rax, rdx
    rax = t27;

    // 0x18000fc7e: imul rdx, rax
    rdx = t28;

    // 0x18000fc8c: xor rcx, rdx
    rcx = t29;

    // 0x18000fc99: imul rdx, rax
    rdx = t30;

    // 0x18000fca7: xor r10, rdx
    r10 = t31;

    // 0x18000fcb4: imul rdx, rax
    rdx = t32;

    // 0x18000fcc2: xor r11, rdx
    r11 = t33;

    // 0x18000fccf: imul rdx, rax
    rdx = t34;

    // 0x18000fcdd: xor rsi, rdx
    rsi = t35;

    // 0x18000fce0: mov r9, rcx
    r9 = v6634;

    // 0x18000fce8: mov rax, r9
    rax = v6686;

    // 0x18000fceb: mul r8
    rax = t36;
    rdx = t37;

    // 0x18000fcee: div r11
    rax = t38;
    rdx = t39;

    // 0x18000fcf3: mov r9, rdx
    r9 = v6704;

    // 0x18000fcfa: mov rax, r8
    rax = v6573;

    // 0x18000fcfd: mul r8
    rax = t40;
    rdx = t41;

    // 0x18000fd04: add rdx, rdi
    rdx = v6719;

    // 0x18000fd07: mov rbx, r10
    rbx = v6649;

    // 0x18000fd0a: shr rbx, cl
    rbx = t42;

    // 0x18000fd0d: add rdx, rdi
    rdx = v6727;

    // 0x18000fd10: div r11
    rax = t43;
    rdx = t44;

    // 0x18000fd13: mov r8, rdx
    r8 = v6753;

    // 0x18000fd19: mov r10, rbx
    r10 = v6737;

    // 0x18000fd1e: mov rax, r9
    rax = v6713;

    // 0x18000fd21: pop rbx
    rbx = v6493;

    // 0x18000fd22: pop rdi
    rdi = v6459;

    // 0x18000fd23: pop rsi
    rsi = v6501;

    // 0x18039013d: pop rax
    rax = t45;

    // 0x180390143: pop rax
    rax = v6768;

    // 0x18039025e: pop rbx
    rbx = v6770;

    // 0x18039025f: pop rax
    rax = v6845;

    // 0x1803901b4: pop rax
    rax = v6972;

    // 0x180e73836: mov rax, qword ptr [r12]
    rax = v7399;

    // 0x18070e9a1: mov rbp, rsp
    rbp = v7492;

    // 0x18070e9ab: mov rax, qword ptr [r12 + 0x120]
    rax = v6776;

    // 0x18070e9b7: mov r8, qword ptr [r12 + 0x198]
    r8 = v7453;

    // 0x18070e9cc: add rcx, rax
    rcx = t46;

    // 0x18070e9d6: sub rax, rcx
    rax = t47;

    // 0x18070e9e3: add rdi, rax
    rdi = t48;

    // 0x18070ea0a: mov rsi, qword ptr [r12 + 0x170]
    rsi = v7133;

    // 0x18070ea3c: imul rax, rdi
    rax = v7558;

    // 0x18070ea40: add rax, rcx
    rax = t49;

    // 0x18070ea6b: mov r11, rsi
    r11 = v7596;

    // 0x18070ea6e: xor r11, r10
    r11 = t50;

    // 0x18070ea71: imul r11, r10
    r11 = t51;

    // 0x18070ea75: mov rcx, r11
    rcx = v7683;

    // 0x18070ea78: shr rcx, 0x3c
    rcx = t52;

    // 0x18070ea7c: mov rdi, r11
    rdi = v7683;

    // 0x18070ea7f: shr rdi, 0x20
    rdi = t53;

    // 0x18070ea83: shr rdi, cl
    rdi = t54;

    // 0x18070ea90: xor rdi, r11
    rdi = t55;

    // 0x18070ea93: imul rdi, r10
    rdi = t56;

    // 0x18070eaa1: mov r10, rsi
    r10 = v7596;

    // 0x18070eaa4: xor r10, r9
    r10 = t57;

    // 0x18070eaa7: imul r10, r9
    r10 = t58;

    // 0x18070eaab: mov rcx, r10
    rcx = v7753;

    // 0x18070eaae: shr rcx, 0x3c
    rcx = t59;

    // 0x18070eab2: mov r11, r10
    r11 = v7753;

    // 0x18070eab5: shr r11, 0x20
    r11 = t60;

    // 0x18070eab9: shr r11, cl
    r11 = t61;

    // 0x18070eabc: xor r11, r10
    r11 = t62;

    // 0x18070eabf: imul r11, r9
    r11 = t63;

    // 0x18070eac3: xor r11, rdi
    r11 = t64;

    // 0x18070ead0: xor r10, r11
    r10 = t65;

    // 0x18070eadd: mov r11, rsi
    r11 = v7596;

    // 0x18070eae0: xor r11, r9
    r11 = t66;

    // 0x18070eae3: imul r11, r9
    r11 = t67;

    // 0x18070eae7: mov rcx, r11
    rcx = v7820;

    // 0x18070eaea: shr rcx, 0x3c
    rcx = t68;

    // 0x18070eaee: mov r14, r11
    r14 = v7820;

    // 0x18070eaf1: shr r14, 0x20
    r14 = t69;

    // 0x18070eaf5: shr r14, cl
    r14 = t70;

    // 0x18070eaf8: xor r14, r11
    r14 = t71;

    // 0x18070eafb: imul r14, r9
    r14 = t72;

    // 0x18070eaff: xor r14, rdi
    r14 = t73;

    // 0x18070eb0c: xor rcx, r14
    rcx = t74;

    // 0x18070eb12: or rcx, r10
    rcx = t75;

    // 0x18070eb15: sete r9b
    r9 = t76;

    // 0x18070eb23: mov r11, rsi
    r11 = v7596;

    // 0x18070eb26: xor r11, r10
    r11 = t77;

    // 0x18070eb29: imul r11, r10
    r11 = t78;

    // 0x18070eb2d: mov rcx, r11
    rcx = v7903;

    // 0x18070eb30: shr rcx, 0x3c
    rcx = t79;

    // 0x18070eb34: mov r14, r11
    r14 = v7903;

    // 0x18070eb37: shr r14, 0x20
    r14 = t80;

    // 0x18070eb3b: shr r14, cl
    r14 = t81;

    // 0x18070eb3e: xor r14, r11
    r14 = t82;

    // 0x18070eb41: imul r14, r10
    r14 = t83;

    // 0x18070eb45: xor r14, rdi
    r14 = t84;

    // 0x18070eb57: sete al
    rax = t85;

    // 0x18070eb64: mov r11, rsi
    r11 = v7596;

    // 0x18070eb67: xor r11, r10
    r11 = t86;

    // 0x18070eb6a: imul r11, r10
    r11 = t87;

    // 0x18070eb6e: mov rcx, r11
    rcx = v7980;

    // 0x18070eb71: shr rcx, 0x3c
    rcx = t88;

    // 0x18070eb75: mov r14, r11
    r14 = v7980;

    // 0x18070eb78: shr r14, 0x20
    r14 = t89;

    // 0x18070eb7c: shr r14, cl
    r14 = t90;

    // 0x18070eb7f: and eax, r9d
    rax = t91;

    // 0x18070eb82: xor r14, r11
    r14 = t92;

    // 0x18070eb85: imul r14, r10
    r14 = t93;

    // 0x18070eb89: xor r14, rdi
    r14 = t94;

    // 0x18070eb96: add r9, r14
    r9 = t95;

    // 0x18070eba3: mov r10, rsi
    r10 = v7596;

    // 0x18070eba6: xor r10, r11
    r10 = t96;

    // 0x18070eba9: imul r10, r11
    r10 = t97;

    // 0x18070ebad: mov rcx, r10
    rcx = v8056;

    // 0x18070ebb0: shr rcx, 0x3c
    rcx = t98;

    // 0x18070ebb4: mov rdi, r10
    rdi = v8056;

    // 0x18070ebb7: shr rdi, 0x20
    rdi = t99;

    // 0x18070ebbb: shr rdi, cl
    rdi = t100;

    // 0x18070ebbe: xor rdi, r10
    rdi = t101;

    // 0x18070ebcb: mov r15, rsi
    r15 = v7596;

    // 0x18070ebce: xor r15, r14
    r15 = t102;

    // 0x18070ebd1: imul r15, r14
    r15 = t103;

    // 0x18070ebd5: mov rcx, r15
    rcx = v8103;

    // 0x18070ebd8: shr rcx, 0x3c
    rcx = t104;

    // 0x18070ebdc: mov r10, r15
    r10 = v8103;

    // 0x18070ebdf: shr r10, 0x20
    r10 = t105;

    // 0x18070ebe3: shr r10, cl
    r10 = t106;

    // 0x18070ebe6: imul rdi, r11
    rdi = t107;

    // 0x18070ebea: xor r10, r15
    r10 = t108;

    // 0x18070ebed: imul r10, r14
    r10 = t109;

    // 0x18070ebf1: xor rdi, r10
    rdi = t110;

    // 0x18070ebfe: mov r14, rsi
    r14 = v7596;

    // 0x18070ec01: xor r14, r11
    r14 = t111;

    // 0x18070ec04: imul r14, r11
    r14 = t112;

    // 0x18070ec08: mov rcx, r14
    rcx = v8165;

    // 0x18070ec0b: shr rcx, 0x3c
    rcx = t113;

    // 0x18070ec0f: mov r15, r14
    r15 = v8165;

    // 0x18070ec12: shr r15, 0x20
    r15 = t114;

    // 0x18070ec16: shr r15, cl
    r15 = t115;

    // 0x18070ec23: xor rcx, rdi
    rcx = t116;

    // 0x18070ec26: xor r15, r14
    r15 = t117;

    // 0x18070ec29: imul r15, r11
    r15 = t118;

    // 0x18070ec2d: xor r15, r10
    r15 = t119;

    // 0x18070ec3a: xor r14, r15
    r14 = t120;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    r11 = t121;

    // 0x18070ec7e: imul rdx, rax
    rdx = t122;

    // 0x18070ec82: add rdx, qword ptr [r12 + 0x50]
    rdx = t123;

    // 0x18070ec8e: imul r9, rax
    r9 = t124;

    // 0x18070eca5: sub r11, r9
    r11 = t125;

    // 0x18070eca8: imul r11, rax
    r11 = v8342;

    // 0x18070ecac: or r14, rcx
    r14 = t126;

    // 0x18070ecaf: sete r14b
    r14 = t127;

    // 0x18070ecc1: mov r12, rsi
    r12 = v7596;

    // 0x18070ecc4: xor r12, r15
    r12 = t128;

    // 0x18070ecc7: imul r12, r15
    r12 = t129;

    // 0x18070eccb: mov rcx, r12
    rcx = v8385;

    // 0x18070ecce: shr rcx, 0x3c
    rcx = t130;

    // 0x18070ecd2: mov r13, r12
    r13 = v8385;

    // 0x18070ecd5: shr r13, 0x20
    r13 = t131;

    // 0x18070ecd9: shr r13, cl
    r13 = t132;

    // 0x18070ecdc: xor r13, r12
    r13 = t133;

    // 0x18070ecdf: imul r13, r15
    r13 = t134;

    // 0x18070ece3: and bl, r14b
    rbx = t135;

    // 0x18070ece6: xor r13, r10
    r13 = t136;

    // 0x18070ecf8: sete al
    rax = t137;

    // 0x18070ed05: mov r15, rsi
    r15 = v7596;

    // 0x18070ed08: xor r15, r14
    r15 = t138;

    // 0x18070ed0b: imul r15, r14
    r15 = t139;

    // 0x18070ed0f: mov rcx, r15
    rcx = v8469;

    // 0x18070ed12: shr rcx, 0x3c
    rcx = t140;

    // 0x18070ed16: mov rdx, r15
    rdx = v8469;

    // 0x18070ed19: shr rdx, 0x20
    rdx = t141;

    // 0x18070ed1d: shr rdx, cl
    rdx = t142;

    // 0x18070ed20: movzx ecx, bl
    rcx = t143;

    // 0x18070ed23: and eax, ecx
    rax = t144;

    // 0x18070ed29: xor rdx, r15
    rdx = t145;

    // 0x18070ed2c: imul rdx, r14
    rdx = t146;

    // 0x18070ed30: xor rdx, r10
    rdx = t147;

    // 0x18070ed3a: add r11, r9
    r11 = t148;

    // 0x18070ed3d: mov rcx, rdx
    rcx = v8532;

    // 0x18070ed40: sub rcx, r11
    rcx = t149;

    // 0x18070ed4d: add r9, rcx
    r9 = t150;

    // 0x18070ed50: imul r9, rax
    r9 = t151;

    // 0x18070ed54: add r9, r11
    r9 = t152;

    // 0x18070ed61: mov rbx, rsi
    rbx = v7596;

    // 0x18070ed64: xor rbx, r10
    rbx = t153;

    // 0x18070ed67: imul rbx, r10
    rbx = t154;

    // 0x18070ed6b: mov rcx, rbx
    rcx = v8601;

    // 0x18070ed6e: shr rcx, 0x3c
    rcx = t155;

    // 0x18070ed72: mov r11, rbx
    r11 = v8601;

    // 0x18070ed75: shr r11, 0x20
    r11 = t156;

    // 0x18070ed79: shr r11, cl
    r11 = t157;

    // 0x18070ed86: mov r15, rsi
    r15 = v7596;

    // 0x18070ed89: xor r15, r14
    r15 = t158;

    // 0x18070ed8c: imul r15, r14
    r15 = t159;

    // 0x18070ed90: mov rcx, r15
    rcx = v8641;

    // 0x18070ed93: shr rcx, 0x3c
    rcx = t160;

    // 0x18070ed97: mov r12, r15
    r12 = v8641;

    // 0x18070ed9a: shr r12, 0x20
    r12 = t161;

    // 0x18070ed9e: shr r12, cl
    r12 = t162;

    // 0x18070eda1: xor r11, rbx
    r11 = t163;

    // 0x18070eda4: imul r11, r10
    r11 = t164;

    // 0x18070eda8: xor r12, r15
    r12 = t165;

    // 0x18070edab: imul r12, r14
    r12 = t166;

    // 0x18070edaf: xor r12, r11
    r12 = t167;

    // 0x18070edbc: xor rbx, r12
    rbx = t168;

    // 0x18070edc9: mov r14, rsi
    r14 = v7596;

    // 0x18070edcc: xor r14, r10
    r14 = t169;

    // 0x18070edcf: imul r14, r10
    r14 = t170;

    // 0x18070edd3: mov rcx, r14
    rcx = v8719;

    // 0x18070edd6: shr rcx, 0x3c
    rcx = t171;

    // 0x18070edda: mov r15, r14
    r15 = v8719;

    // 0x18070eddd: shr r15, 0x20
    r15 = t172;

    // 0x18070ede1: shr r15, cl
    r15 = t173;

    // 0x18070ede4: xor r15, r14
    r15 = t174;

    // 0x18070ede7: imul r15, r10
    r15 = t175;

    // 0x18070edeb: xor r15, r11
    r15 = t176;

    // 0x18070edf8: xor rcx, r15
    rcx = t177;

    // 0x18070edfb: mov rdx, r8
    rdx = v7527;

    // 0x18070ee12: sub r10, r9
    r10 = t178;

    // 0x18070ee1d: imul r10, rax
    r10 = v8790;

    // 0x18070ee21: or rcx, rbx
    rcx = t179;

    // 0x18070ee24: sete bl
    rbx = t180;

    // 0x18070ee31: mov r15, rsi
    r15 = v7596;

    // 0x18070ee34: xor r15, r14
    r15 = t181;

    // 0x18070ee37: imul r15, r14
    r15 = t182;

    // 0x18070ee3b: mov rcx, r15
    rcx = v8835;

    // 0x18070ee3e: shr rcx, 0x3c
    rcx = t183;

    // 0x18070ee42: mov r12, r15
    r12 = v8835;

    // 0x18070ee45: shr r12, 0x20
    r12 = t184;

    // 0x18070ee49: shr r12, cl
    r12 = t185;

    // 0x18070ee4c: xor r12, r15
    r12 = t186;

    // 0x18070ee4f: imul r12, r14
    r12 = t187;

    // 0x18070ee53: and bl, r8b
    rbx = t188;

    // 0x18070ee56: xor r12, r11
    r12 = t189;

    // 0x18070ee6b: sete al
    rax = t190;

    // 0x18070ee6e: movzx ecx, bl
    rcx = t191;

    // 0x18070ee71: and eax, ecx
    rax = t192;

    // 0x18070ee81: mov rbx, rsi
    rbx = v7596;

    // 0x18070ee84: xor rbx, r8
    rbx = t193;

    // 0x18070ee87: imul rbx, r8
    rbx = t194;

    // 0x18070ee8b: mov rcx, rbx
    rcx = v8937;

    // 0x18070ee8e: shr rcx, 0x3c
    rcx = t195;

    // 0x18070ee92: mov r14, rbx
    r14 = v8937;

    // 0x18070ee95: shr r14, 0x20
    r14 = t196;

    // 0x18070ee99: shr r14, cl
    r14 = t197;

    // 0x18070ee9c: xor r14, rbx
    r14 = t198;

    // 0x18070ee9f: imul r14, r8
    r14 = t199;

    // 0x18070eea3: xor r14, r11
    r14 = t200;

    // 0x18070eea6: sub r14, r9
    r14 = t201;

    // 0x18070eea9: sub r14, r10
    r14 = t202;

    // 0x18070eeb6: add r8, r14
    r8 = t203;

    // 0x18070eeb9: imul r8, rax
    r8 = t204;

    // 0x18070eece: seta bl
    rbx = t205;

    // 0x18070eedb: mov r15, rsi
    r15 = v7596;

    // 0x18070eede: xor r15, r11
    r15 = t206;

    // 0x18070eee1: imul r15, r11
    r15 = t207;

    // 0x18070eee5: mov rcx, r15
    rcx = v9048;

    // 0x18070eee8: shr rcx, 0x3c
    rcx = t208;

    // 0x18070eeec: mov r14, r15
    r14 = v9048;

    // 0x18070eeef: shr r14, 0x20
    r14 = t209;

    // 0x18070eef3: shr r14, cl
    r14 = t210;

    // 0x18070eef6: xor r14, r15
    r14 = t211;

    // 0x18070eef9: imul r14, r11
    r14 = t212;

    // 0x18070ef07: mov r12, rsi
    r12 = v7596;

    // 0x18070ef0a: xor r12, r15
    r12 = t213;

    // 0x18070ef0d: imul r12, r15
    r12 = t214;

    // 0x18070ef11: mov rcx, r12
    rcx = v9099;

    // 0x18070ef14: shr rcx, 0x3c
    rcx = t215;

    // 0x18070ef18: mov r11, r12
    r11 = v9099;

    // 0x18070ef1b: shr r11, 0x20
    r11 = t216;

    // 0x18070ef1f: shr r11, cl
    r11 = t217;

    // 0x18070ef22: xor r11, r12
    r11 = t218;

    // 0x18070ef25: imul r11, r15
    r11 = t219;

    // 0x18070ef29: xor r14, r11
    r14 = t220;

    // 0x18070ef36: mov r12, rsi
    r12 = v7596;

    // 0x18070ef39: xor r12, r15
    r12 = t221;

    // 0x18070ef3c: imul r12, r15
    r12 = t222;

    // 0x18070ef40: mov rcx, r12
    rcx = v9157;

    // 0x18070ef43: shr rcx, 0x3c
    rcx = t223;

    // 0x18070ef47: mov r13, r12
    r13 = v9157;

    // 0x18070ef4a: shr r13, 0x20
    r13 = t224;

    // 0x18070ef4e: shr r13, cl
    r13 = t225;

    // 0x18070ef5b: xor rcx, r14
    rcx = t226;

    // 0x18070ef5e: xor r13, r12
    r13 = t227;

    // 0x18070ef61: imul r13, r15
    r13 = t228;

    // 0x18070ef65: xor r13, r11
    r13 = t229;

    // 0x18070ef72: xor r12, r13
    r12 = t230;

    // 0x18070ef7b: lea r14, [r10 + r8]
    r14 = t231;

    // 0x18070ef7f: add r14, r9
    r14 = t232;

    // 0x18070ef8c: sub r15, r14
    r15 = t233;

    // 0x18070ef97: imul r15, rax
    r15 = v9243;

    // 0x18070ef9b: or r12, rcx
    r12 = t234;

    // 0x18070ef9e: sete r12b
    r12 = t235;

    // 0x18070efac: mov rdx, rsi
    rdx = v7596;

    // 0x18070efb3: xor rdx, r13
    rdx = t236;

    // 0x18070efb6: imul rdx, r13
    rdx = t237;

    // 0x18070efba: mov rcx, rdx
    rcx = v9299;

    // 0x18070efbd: shr rcx, 0x3c
    rcx = t238;

    // 0x18070efc1: mov rax, rdx
    rax = v9299;

    // 0x18070efc4: shr rax, 0x20
    rax = t239;

    // 0x18070efc8: shr rax, cl
    rax = t240;

    // 0x18070efcb: xor rax, rdx
    rax = t241;

    // 0x18070efce: imul rax, r13
    rax = t242;

    // 0x18070efd2: and r12b, bl
    r12 = t243;

    // 0x18070efd5: xor rax, r11
    rax = t244;

    // 0x18070efe7: sete dl
    rdx = t245;

    // 0x18070efea: movzx eax, r12b
    rax = t246;

    // 0x18070efee: and edx, eax
    rdx = t247;

    // 0x18070eff0: mov r12, rdx
    r12 = v9377;

    // 0x18070effd: xor rsi, rax
    rsi = t248;

    // 0x18070f000: imul rsi, rax
    rsi = t249;

    // 0x18070f004: mov rcx, rsi
    rcx = v9395;

    // 0x18070f007: shr rcx, 0x3c
    rcx = t250;

    // 0x18070f00b: mov rbx, rsi
    rbx = v9395;

    // 0x18070f00e: shr rbx, 0x20
    rbx = t251;

    // 0x18070f012: shr rbx, cl
    rbx = t252;

    // 0x18070f015: xor rbx, rsi
    rbx = t253;

    // 0x18070f018: imul rbx, rax
    rbx = t254;

    // 0x18070f01c: xor rbx, r11
    rbx = t255;

    // 0x18070f01f: sub rbx, r9
    rbx = t256;

    // 0x18070f022: sub rbx, r10
    rbx = t257;

    // 0x18070f025: sub rbx, r8
    rbx = t258;

    // 0x18070f028: sub rbx, r15
    rbx = t259;

    // 0x18070f035: add rax, rbx
    rax = t260;

    // 0x18070f038: mov r11, qword ptr [rbp - 0x28]
    r11 = v7395;

    // 0x18070f03c: mov rcx, qword ptr [r11]
    rcx = v7432;

    // 0x18070f046: add r14, rcx
    r14 = t261;

    // 0x18070f049: add r14, r15
    r14 = t262;

    // 0x18070f056: add rcx, r14
    rcx = t263;

    // 0x18070f059: imul rax, rdx
    rax = t264;

    // 0x18070f05d: add rcx, rax
    rcx = t265;

    // 0x18070f064: mov rax, qword ptr [r11 + 0x38]
    rax = v6755;

    // 0x18070f068: sub rax, rdi
    rax = t266;

    // 0x18070f075: add rcx, rax
    rcx = t267;

    // 0x18070f078: mov rsi, qword ptr [rbp - 0x48]
    rsi = v8775;

    // 0x18070f089: mov rbx, qword ptr [rbp - 0x58]
    rbx = v8908;

    // 0x18070f08d: or rax, rbx
    rax = v9590;

    // 0x18070f094: imul rax, rcx
    rax = t268;

    // 0x18070f0a5: mov r14, rsi
    r14 = v9568;

    // 0x18070f0ab: sub rdx, rax
    rdx = t269;

    // 0x18070f0b8: add rsi, rdx
    rsi = t270;

    // 0x18070f0bb: sub rcx, rax
    rcx = t271;

    // 0x18070f0be: add rax, rdi
    rax = t272;

    // 0x18070f0c1: mov r13, qword ptr [rbp - 0x10]
    r13 = v9251;

    // 0x18070f0c5: imul rsi, r13
    rsi = v9643;

    // 0x18070f0c9: sub rcx, rsi
    rcx = t273;

    // 0x18070f0cc: add rax, rsi
    rax = t274;

    // 0x18070f0d9: add rdx, rax
    rdx = t275;

    // 0x18070f0dc: imul rcx, r12
    rcx = t276;

    // 0x18070f0e0: add rdx, rcx
    rdx = t277;

    // 0x18070f0e7: mov r15, qword ptr [r11 + 0x78]
    r15 = v6634;

    // 0x18070f0eb: mov rsi, qword ptr [r11 + 0xa0]
    rsi = v6481;

    // 0x18070f0f2: sub r15, rsi
    r15 = t278;

    // 0x18070f0f5: mov r9, qword ptr [rbp - 0x60]
    r9 = v8010;

    // 0x18070f0f9: mov rax, r9
    rax = v9734;

    // 0x18070f0fc: imul rax, r15
    rax = t279;

    // 0x18070f10d: lea rdx, [rax + rsi]
    rdx = t280;

    // 0x18070f111: sub rcx, rdx
    rcx = t281;

    // 0x18070f11e: add r8, rcx
    r8 = t282;

    // 0x18070f121: mov rdi, qword ptr [rbp - 0x30]
    rdi = v8503;

    // 0x18070f125: or rdi, qword ptr [rbp - 0x38]
    rdi = t283;

    // 0x18070f129: imul r8, rdi
    r8 = t284;

    // 0x18070f12d: add rax, r8
    rax = t285;

    // 0x18070f130: sub r15, rax
    r15 = t286;

    // 0x18070f133: mov rax, qword ptr [r11 + 0xb8]
    rax = v6485;

    // 0x18070f13a: sub rax, rdx
    rax = t287;

    // 0x18070f13d: add rdx, r8
    rdx = t288;

    // 0x18070f140: sub rax, r8
    rax = t289;

    // 0x18070f143: mov rcx, rbx
    rcx = v9590;

    // 0x18070f146: mov r10, qword ptr [rbp - 0x50]
    r10 = v8798;

    // 0x18070f14a: or rcx, r10
    rcx = t290;

    // 0x18070f14d: mov r8, r15
    r8 = v9792;

    // 0x18070f150: imul r8, rcx
    r8 = t291;

    // 0x18070f154: add rdx, r8
    rdx = t292;

    // 0x18070f157: sub rax, r8
    rax = t293;

    // 0x18070f15a: sub r15, r8
    r15 = t294;

    // 0x18070f15d: imul rax, r13
    rax = v9851;

    // 0x18070f161: add rdx, rax
    rdx = t295;

    // 0x18070f164: sub r15, rax
    r15 = t296;

    // 0x18070f167: imul r15, r12
    r15 = t297;

    // 0x18070f16b: add r15, rdx
    r15 = t298;

    // 0x18070f178: mov r13, r14
    r13 = v9623;

    // 0x18070f18b: xor r8, rsi
    r8 = t299;

    // 0x18070f18e: mov r14, qword ptr [r11 + 0x80]
    r14 = v6753;

    // 0x18070f195: mov rsi, qword ptr [r11 + 0xf0]
    rsi = v6969;

    // 0x18070f19c: sub r14, rsi
    r14 = t300;

    // 0x18070f19f: mov rax, r9
    rax = v9734;

    // 0x18070f1a2: imul rax, r14
    rax = t301;

    // 0x18070f1a6: add rsi, rax
    rsi = t302;

    // 0x18070f1a9: sub r8, rsi
    r8 = t303;

    // 0x18070f1ac: imul r8, rdi
    r8 = t304;

    // 0x18070f1bd: sub rdx, rsi
    rdx = t305;

    // 0x18070f1c0: sub rdx, r8
    rdx = t306;

    // 0x18070f1cd: add rdi, rdx
    rdi = t307;

    // 0x18070f1d0: add rax, r8
    rax = t308;

    // 0x18070f1d3: sub r14, rax
    r14 = t309;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    rax = t310;

    // 0x18070f1d9: sub rax, rsi
    rax = t311;

    // 0x18070f1dc: lea rdx, [rsi + r8]
    rdx = t312;

    // 0x18070f1e0: sub rax, r8
    rax = t313;

    // 0x18070f1e3: imul rdi, r10
    rdi = v9992;

    // 0x18070f1e7: add rdx, rdi
    rdx = t314;

    // 0x18070f1ea: sub r14, rdi
    r14 = t315;

    // 0x18070f1ed: sub rax, rdi
    rax = t316;

    // 0x18070f1f0: mov rsi, r14
    rsi = v10049;

    // 0x18070f1f3: imul rsi, rbx
    rsi = t317;

    // 0x18070f1f7: add rdx, rsi
    rdx = t318;

    // 0x18070f1fa: sub rax, rsi
    rax = t319;

    // 0x18070f1fd: sub r14, rsi
    r14 = t320;

    // 0x18070f200: mov r10, qword ptr [rbp - 0x10]
    r10 = v9251;

    // 0x18070f204: imul rax, r10
    rax = v10079;

    // 0x18070f208: add rdx, rax
    rdx = t321;

    // 0x18070f20b: sub r14, rax
    r14 = t322;

    // 0x18070f20e: imul r14, r12
    r14 = t323;

    // 0x18070f212: add r14, rdx
    r14 = t324;

    // 0x18070f222: mov rdx, qword ptr [r11 + 0xc8]
    rdx = v6713;

    // 0x18070f229: sub rdx, rax
    rdx = t325;

    // 0x18070f236: add rsi, rdx
    rsi = t326;

    // 0x18070f246: mov rdx, r10
    rdx = v10095;

    // 0x18070f249: or rdx, r12
    rdx = t327;

    // 0x18070f250: mov rbx, qword ptr [rbp - 8]
    rbx = v9592;

    // 0x18070f254: or rdx, rbx
    rdx = t328;

    // 0x18070f25b: imul rsi, rdx
    rsi = t329;

    // 0x18070f25f: add r8, rsi
    r8 = t330;

    // 0x18070f26a: or r10, r9
    r10 = t331;

    // 0x18070f26d: or r10, qword ptr [rbp - 0x30]
    r10 = t332;

    // 0x18070f271: or r10, rcx
    r10 = t333;

    // 0x18070f274: mov rdx, qword ptr [r11 + 0xf8]
    rdx = v6495;

    // 0x18070f27b: mov r9, qword ptr [rbp - 0x18]
    r9 = v7596;

    // 0x18070f27f: mov eax, r9d
    rax = t334;

    // 0x18070f282: mov rcx, rdx
    rcx = v10259;

    // 0x18070f285: sub rcx, rax
    rcx = t335;

    // 0x18070f288: or r10, r12
    r10 = t336;

    // 0x18070f28b: imul r10, rcx
    r10 = t337;

    // 0x18070f28f: add r10, rax
    r10 = t338;

    // 0x18070f2ac: mov rdi, qword ptr [rbp - 0x40]
    rdi = v8265;

    // 0x18070f2b0: xor rdi, rcx
    rdi = t339;

    // 0x18070f2b3: mov rax, r9
    rax = v10261;

    // 0x18070f2b6: shr rax, 0x1c
    rax = t340;

    // 0x18070f2ba: shl eax, 4
    rax = t341;

    // 0x18070f2bd: mov r11, r9
    r11 = v10261;

    // 0x18070f2c0: mov ecx, r9d
    rcx = t342;

    // 0x18070f2c3: mov esi, r9d
    rsi = t343;

    // 0x18070f2c6: shr r9d, 0x18
    r9 = t344;

    // 0x18070f2ca: and r9d, 0xf
    r9 = t345;

    // 0x18070f2ce: or r9d, eax
    r9 = t346;

    // 0x18070f2d1: mov rax, rdi
    rax = v10316;

    // 0x18070f2d4: sub r11, rdi
    r11 = t347;

    // 0x18070f2d7: mov rdi, rbx
    rdi = v10188;

    // 0x18070f2da: imul rdi, r11
    rdi = t348;

    // 0x18070f2e2: add rax, rdi
    rax = t349;

    // 0x18070f2e9: and ecx, 0x3fff
    rcx = t350;

    // 0x18070f2ef: shl ecx, 4
    rcx = t351;

    // 0x18070f2f2: shl esi, 4
    rsi = t352;

    // 0x18070f2f5: and esi, 0xffc0000
    rsi = t353;

    // 0x18070f2fb: or esi, ecx
    rsi = t354;

    // 0x18070f2fd: mov rax, rdx
    rax = v10259;

    // 0x18070f304: mov edi, esi
    rdi = t354;

    // 0x18070f306: shr edi, 1
    rdi = t355;

    // 0x18070f30a: adc r9d, 0
    r9 = t356;

    // 0x18070f30e: mov ecx, r9d
    rcx = t356;

    // 0x18070f311: shl ecx, 0x1b
    rcx = t357;

    // 0x18070f314: or ecx, edi
    rcx = t358;

    // 0x18070f316: mov esi, ecx
    rsi = t358;

    // 0x18070f318: lea r8d, [rcx + rax]
    r8 = t358;

    // 0x18070f31e: mov edi, r8d
    rdi = t358;

    // 0x18070f321: sub r8d, ecx
    r8 = t358;

    // 0x18070f324: mov eax, r8d
    rax = t358;

    // 0x18070f327: shl r8, 0x1d
    r8 = t359;

    // 0x18070f333: or rcx, r8
    rcx = v10535;

    // 0x18070f336: and esi, 0x1ffffff8
    rsi = t360;

    // 0x18070f341: and edi, ebx
    rdi = t361;

    // 0x18070f343: and eax, ebx
    rax = t362;

    // 0x18070f349: mov r8, r9
    r8 = v10486;

    // 0x18070f34c: shr r8d, 2
    r8 = t363;

    // 0x18070f350: mov ebx, r8d
    rbx = t363;

    // 0x18070f353: and bl, dl
    rbx = t364;

    // 0x18070f357: adc r8b, dl
    r8 = t365;

    // 0x18070f35c: sbb r8b, bl
    r8 = t365;

    // 0x18070f35f: movzx eax, r8b
    rax = t366;

    // 0x18070f363: shl rax, 0x3a
    rax = t367;

    // 0x18070f371: and rcx, rdx
    rcx = t368;

    // 0x18070f374: or rcx, rax
    rcx = t369;

    // 0x18070f381: and rsi, rcx
    rsi = t370;

    // 0x18070f384: shr rcx, 0x23
    rcx = t371;

    // 0x18070f392: mov rax, rcx
    rax = v10678;

    // 0x18070f395: mul rdx
    rax = t372;
    rdx = t373;

    // 0x18070f398: mov rdi, rax
    rdi = v10689;

    // 0x18070f39b: mov r8, rdx
    r8 = v10690;

    // 0x18070f39e: add r8, rcx
    r8 = t374;

    // 0x18070f3a1: add r8, rcx
    r8 = t375;

    // 0x18070f3a4: lea rax, [rcx + rcx*8]
    rax = t376;

    // 0x18070f3a8: lea rcx, [rax + rax*2]
    rcx = t377;

    // 0x18070f3b6: mov rax, rsi
    rax = v10671;

    // 0x18070f3b9: mul rdx
    rax = t378;
    rdx = t379;

    // 0x18070f3bc: mov r13, rax
    r13 = v10722;

    // 0x18070f3bf: mov r9, rdx
    r9 = v10723;

    // 0x18070f3c2: add r8, rcx
    r8 = t380;

    // 0x18070f3c5: add r13, rdi
    r13 = t381;

    // 0x18070f3c8: adc r9, r8
    r9 = t382;

    // 0x18070f3cb: mov rax, qword ptr [rbp - 0x28]
    rax = v7395;

    // 0x18070f3cf: mov rax, qword ptr [rax + 0x190]
    rax = v6765;

    // 0x18070f3e4: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v7642;

    // 0x18070f3eb: mov rdx, qword ptr [rbp - 0xa0]
    rdx = v7712;

    // 0x18070f3f6: mov eax, r13d
    rax = t383;

    // 0x18070f3fe: and eax, edx
    rax = t384;

    // 0x18070f405: mov ecx, r13d
    rcx = t385;

    // 0x18070f408: and ecx, edi
    rcx = t386;

    // 0x18070f40a: add ecx, ecx
    rcx = t387;

    // 0x18070f40c: add edi, r13d
    rdi = t388;

    // 0x18070f40f: and edi, edx
    rdi = t389;

    // 0x18070f411: neg ecx
    rcx = t390;

    // 0x18070f413: lea esi, [rcx + r13]
    rsi = t391;

    // 0x18070f417: add esi, 0x4710862
    rsi = t392;

    // 0x18070f41d: and esi, edx
    rsi = t393;

    // 0x18070f41f: mov r8, r13
    r8 = v10739;

    // 0x18070f422: shr r8, 0x1d
    r8 = t394;

    // 0x18070f426: mov ebx, r8d
    rbx = t395;

    // 0x18070f429: and ebx, edx
    rbx = t396;

    // 0x18070f42b: mov rcx, r13
    rcx = v10739;

    // 0x18070f42e: shr rcx, 0x1c
    rcx = t397;

    // 0x18070f432: and ecx, 0x1102f0e8
    rcx = t398;

    // 0x18070f43d: seta r12b
    r12 = t399;

    // 0x18070f443: adc r8d, 0x18817874
    r8 = t400;

    // 0x18070f44a: mov eax, r8d
    rax = t400;

    // 0x18070f44d: sub eax, ecx
    rax = t401;

    // 0x18070f44f: sub eax, r12d
    rax = t402;

    // 0x18070f452: mov edi, eax
    rdi = t402;

    // 0x18070f454: shl rax, 0x1d
    rax = t403;

    // 0x18070f458: or rsi, rax
    rsi = t404;

    // 0x18070f45b: mov edx, r9d
    rdx = t405;

    // 0x18070f45e: shl edx, 6
    rdx = t406;

    // 0x18070f461: mov rax, r13
    rax = v10739;

    // 0x18070f464: shr rax, 0x3a
    rax = t407;

    // 0x18070f468: or eax, edx
    rax = t408;

    // 0x18070f46a: shl r9d, 7
    r9 = t409;

    // 0x18070f46e: shr r13, 0x39
    r13 = t410;

    // 0x18070f472: or r13d, r9d
    r13 = t411;

    // 0x18070f47a: and edi, edx
    rdi = t412;

    // 0x18070f47c: and r8d, edx
    r8 = t413;

    // 0x18070f47f: or ecx, r12d
    rcx = t414;

    // 0x18070f482: neg ecx
    rcx = t415;

    // 0x18070f48a: sete cl
    rcx = t416;

    // 0x18070f48d: and r12b, cl
    r12 = t417;

    // 0x18070f493: seta cl
    rcx = t418;

    // 0x18070f496: or cl, r12b
    rcx = t419;

    // 0x18070f499: add cl, r13b
    rcx = t420;

    // 0x18070f49f: mov r12, qword ptr [rbp - 0x28]
    r12 = v7395;

    // 0x18070f4a3: mov rbx, qword ptr [rbp - 0x80]
    rbx = v9529;

    // 0x18070f4ab: mov rdx, qword ptr [rbp - 0x78]
    rdx = v9703;

    // 0x18070f4c1: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10212;

    // 0x18070f4cd: adc al, 0
    rax = t421;

    // 0x18070f4e1: and rsi, rdx
    rsi = t422;

    // 0x18070f4e4: sub al, cl
    rax = t423;

    // 0x18070f4e6: add al, 0x1f
    rax = t424;

    // 0x18070f4e8: movzx eax, al
    rax = t425;

    // 0x18070f4eb: shl rax, 0x3a
    rax = t426;

    // 0x18070f4ef: mov rcx, qword ptr [rbp - 0x40]
    rcx = v10399;

    // 0x18070f4f3: sub rsi, rcx
    rsi = t427;

    // 0x18070f4f6: add rsi, rax
    rsi = t428;

    // 0x18070f4f9: sub r11, qword ptr [rbp - 8]
    r11 = t429;

    // 0x18070f4fd: mov r9, qword ptr [rbp - 0x10]
    r9 = v9251;

    // 0x18070f501: imul rsi, r9
    rsi = v11238;

    // 0x18070f505: add rcx, rsi
    rcx = t430;

    // 0x18070f508: sub r11, rsi
    r11 = t431;

    // 0x18070f50b: mov r10, qword ptr [rbp - 0x70]
    r10 = v9384;

    // 0x18070f50f: imul r11, r10
    r11 = t432;

    // 0x18070f513: add r11, rcx
    r11 = t433;

    // 0x18070f52c: mov rdx, qword ptr [rbp - 0x18]
    rdx = v10757;

    // 0x18070f530: sub rdx, rax
    rdx = t434;

    // 0x18070f53d: add rcx, rdx
    rcx = t435;

    // 0x18070f540: imul rcx, qword ptr [rbp - 0x20]
    rcx = t436;

    // 0x18070f552: add rdx, rcx
    rdx = t437;

    // 0x18070f56e: add rax, qword ptr [rbp - 0x90]
    rax = t438;

    // 0x18070f587: imul rcx, qword ptr [rbp - 0x60]
    rcx = t439;

    // 0x18070f596: add rax, rcx
    rax = t440;

    // 0x18070f599: imul rax, qword ptr [rbp - 0x38]
    rax = v11400;

    // 0x18070f59e: sub rcx, rax
    rcx = t441;

    // 0x18070f5ab: add rdx, rcx
    rdx = t442;

    // 0x18070f5ae: imul rdx, qword ptr [rbp - 0x30]
    rdx = t443;

    // 0x18070f5b3: sub rcx, rdx
    rcx = t444;

    // 0x18070f5c0: add rsi, rcx
    rsi = t445;

    // 0x18070f5c3: imul rsi, qword ptr [rbp - 0x50]
    rsi = v11444;

    // 0x18070f5c8: sub rcx, rsi
    rcx = t446;

    // 0x18070f5d5: add rdi, rcx
    rdi = t447;

    // 0x18070f5d8: imul rdi, qword ptr [rbp - 0x58]
    rdi = t448;

    // 0x18070f5dd: sub rcx, rdi
    rcx = t449;

    // 0x18070f5ea: add r8, rcx
    r8 = t450;

    // 0x18070f5ed: imul r8, r9
    r8 = v11488;

    // 0x18070f5f1: sub rcx, r8
    rcx = t451;

    // 0x18070f5fe: add r9, rcx
    r9 = t452;

    // 0x18070f601: imul r9, r10
    r9 = t453;

    // 0x18070f605: add rax, qword ptr [rbp - 0x98]
    rax = t454;

    // 0x18070f60c: add rax, rdx
    rax = t455;

    // 0x18070f60f: add rax, rsi
    rax = t456;

    // 0x18070f612: add rax, rdi
    rax = t457;

    // 0x18070f615: add rax, r8
    rax = t458;

    // 0x18070f618: add rax, r9
    rax = t459;

    // 0x18070f625: add rcx, rax
    rcx = t460;

    // 0x18070f628: add rcx, rbx
    rcx = t461;

    // 0x18070f632: pop rbp
    rbp = v6515;

    // 0x1803d5e6c: mov rsp, r12
    rsp = v11110;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v6773;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v11125;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v9891;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v10121;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = v6664;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v6481;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v6485;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v11160;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v6969;

    // 0x1803900b9: mov r12, qword ptr [rsp + 0x100]
    r12 = v10287;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v6776;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v6505;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v11282;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v6515;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x18039011c: mov r10, qword ptr [rsp + 0x198]
    r10 = v11344;

    // 0x1803d5e7c: call rax
    rsp = 0x7fff001feff8;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t462;
    *(uint8_t*)0x7fff001fee4e = t463;
    *(uint8_t*)0x7fff001fee4d = t464;
    *(uint8_t*)0x7fff001fee4c = t465;
    *(uint8_t*)0x7fff001fee4b = t466;
    *(uint8_t*)0x7fff001fee4a = t467;
    *(uint8_t*)0x7fff001fee49 = t468;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t469;
    *(uint8_t*)0x7fff001fee7e = t470;
    *(uint8_t*)0x7fff001fee7d = t471;
    *(uint8_t*)0x7fff001fee7c = t472;
    *(uint8_t*)0x7fff001fee7b = t473;
    *(uint8_t*)0x7fff001fee7a = t474;
    *(uint8_t*)0x7fff001fee79 = t475;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390247: push rax
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t476;
    *(uint8_t*)0x7fff001fee26 = t477;
    *(uint8_t*)0x7fff001fee25 = t478;
    *(uint8_t*)0x7fff001fee24 = t479;
    *(uint8_t*)0x7fff001fee23 = t480;
    *(uint8_t*)0x7fff001fee22 = t481;
    *(uint8_t*)0x7fff001fee21 = t482;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t483;
    *(uint8_t*)0x7fff001feebe = t484;
    *(uint8_t*)0x7fff001feebd = t485;
    *(uint8_t*)0x7fff001feebc = t486;
    *(uint8_t*)0x7fff001feebb = t487;
    *(uint8_t*)0x7fff001feeba = t488;
    *(uint8_t*)0x7fff001feeb9 = t489;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t490;
    *(uint8_t*)0x7fff001feec6 = t491;
    *(uint8_t*)0x7fff001feec5 = t492;
    *(uint8_t*)0x7fff001feec4 = t493;
    *(uint8_t*)0x7fff001feec3 = t494;
    *(uint8_t*)0x7fff001feec2 = t495;
    *(uint8_t*)0x7fff001feec1 = t496;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t497;
    *(uint8_t*)0x7fff001feee6 = t498;
    *(uint8_t*)0x7fff001feee5 = t499;
    *(uint8_t*)0x7fff001feee4 = t500;
    *(uint8_t*)0x7fff001feee3 = t501;
    *(uint8_t*)0x7fff001feee2 = t502;
    *(uint8_t*)0x7fff001feee1 = t503;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t504;
    *(uint8_t*)0x7fff001feefe = t505;
    *(uint8_t*)0x7fff001feefd = t506;
    *(uint8_t*)0x7fff001feefc = t507;
    *(uint8_t*)0x7fff001feefb = t508;
    *(uint8_t*)0x7fff001feefa = t509;
    *(uint8_t*)0x7fff001feef9 = t510;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t511;
    *(uint8_t*)0x7fff001fef0e = t512;
    *(uint8_t*)0x7fff001fef0d = t513;
    *(uint8_t*)0x7fff001fef0c = t514;
    *(uint8_t*)0x7fff001fef0b = t515;
    *(uint8_t*)0x7fff001fef0a = t516;
    *(uint8_t*)0x7fff001fef09 = t517;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t518;
    *(uint8_t*)0x7fff001fef36 = t519;
    *(uint8_t*)0x7fff001fef35 = t520;
    *(uint8_t*)0x7fff001fef34 = t521;
    *(uint8_t*)0x7fff001fef33 = t522;
    *(uint8_t*)0x7fff001fef32 = t523;
    *(uint8_t*)0x7fff001fef31 = t524;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t525;
    *(uint8_t*)0x7fff001fef66 = t526;
    *(uint8_t*)0x7fff001fef65 = t527;
    *(uint8_t*)0x7fff001fef64 = t528;
    *(uint8_t*)0x7fff001fef63 = t529;
    *(uint8_t*)0x7fff001fef62 = t530;
    *(uint8_t*)0x7fff001fef61 = t531;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t532;
    *(uint8_t*)0x7fff001fef7e = t533;
    *(uint8_t*)0x7fff001fef7d = t534;
    *(uint8_t*)0x7fff001fef7c = t535;
    *(uint8_t*)0x7fff001fef7b = t536;
    *(uint8_t*)0x7fff001fef7a = t537;
    *(uint8_t*)0x7fff001fef79 = t538;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t539;
    *(uint8_t*)0x7fff001fefbe = t540;
    *(uint8_t*)0x7fff001fefbd = t541;
    *(uint8_t*)0x7fff001fefbc = t542;
    *(uint8_t*)0x7fff001fefbb = t543;
    *(uint8_t*)0x7fff001fefba = t544;
    *(uint8_t*)0x7fff001fefb9 = t545;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x1803ec707: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1810f1788: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1810f1799: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1807bbcfc: push rbp
    *(uint8_t*)0x7fff001fee37 = t539;
    *(uint8_t*)0x7fff001fee36 = t540;
    *(uint8_t*)0x7fff001fee35 = t541;
    *(uint8_t*)0x7fff001fee34 = t542;
    *(uint8_t*)0x7fff001fee33 = t543;
    *(uint8_t*)0x7fff001fee32 = t544;
    *(uint8_t*)0x7fff001fee31 = t545;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1807bbd0c: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x1;
    *(uint8_t*)0x7fff001fed43 = 0x7f;
    *(uint8_t*)0x7fff001fed42 = 0xff;
    *(uint8_t*)0x7fff001fed41 = 0xb6;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1807bbd2f: cmp r11, rax
    *(bytes<0>*)<sym> = 0xea3e789f52fad862;

    // 0x1807bbe72: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2826;

    // 0x1807bbe7a: mov qword ptr [rbp - 0x18], r15
    *(uint64_t*)0x7fff001fee18 = v3174;

    // 0x1807bbe8b: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v3191;

    // 0x1807bbea4: mov qword ptr [rbp - 0xd0], rdi
    *(uint8_t*)0x7fff001fed67 = t546;
    *(uint8_t*)0x7fff001fed66 = t547;
    *(uint8_t*)0x7fff001fed65 = t548;
    *(uint8_t*)0x7fff001fed64 = t549;
    *(uint8_t*)0x7fff001fed63 = t550;
    *(uint8_t*)0x7fff001fed62 = t551;
    *(uint8_t*)0x7fff001fed61 = t552;
    *(uint64_t*)0x7fff001fed60 = v3221;

    // 0x1807bbeb0: mov qword ptr [rbp - 0x28], rdx
    *(uint8_t*)0x7fff001fee0f = t553;
    *(uint8_t*)0x7fff001fee0e = t554;
    *(uint8_t*)0x7fff001fee0d = t555;
    *(uint8_t*)0x7fff001fee0c = t556;
    *(uint8_t*)0x7fff001fee0b = t557;
    *(uint8_t*)0x7fff001fee0a = t558;
    *(uint8_t*)0x7fff001fee09 = t559;
    *(uint64_t*)0x7fff001fee08 = v3240;

    // 0x1807bbebc: mov qword ptr [rbp - 0x20], r13
    *(uint64_t*)0x7fff001fee10 = v3263;

    // 0x1807bbec3: mov qword ptr [rbp - 0xe8], r10
    *(uint8_t*)0x7fff001fed4f = 0x3d;
    *(uint8_t*)0x7fff001fed4e = 0x13;
    *(uint8_t*)0x7fff001fed4d = 0xc0;
    *(uint8_t*)0x7fff001fed4c = 0x23;
    *(uint8_t*)0x7fff001fed4b = 0x79;
    *(uint8_t*)0x7fff001fed4a = 0xe7;
    *(uint8_t*)0x7fff001fed49 = 0xc6;
    *(uint64_t*)0x7fff001fed48 = v3278;

    // 0x1807bbf19: cmp rbx, rcx
    *(bytes<0>*)<sym> = 0x178f28392bc6b802;

    // 0x1807bbf26: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v3394;

    // 0x1807bbf3d: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x832bd4d26cfa887c;

    // 0x1807bbfee: mov qword ptr [rbp - 0x58], r8
    *(uint64_t*)0x7fff001fedd8 = v3622;

    // 0x1807bc049: cmp r13, rcx
    *(bytes<0>*)<sym> = 0xd54dc1d611b704b8;

    // 0x1807bc07f: mov qword ptr [rbp - 0x48], r15
    *(uint64_t*)0x7fff001fede8 = v3791;

    // 0x1807bc08d: mov qword ptr [rbp - 0xd8], r10
    *(uint8_t*)0x7fff001fed5f = 0x1c;
    *(uint8_t*)0x7fff001fed5e = 0x63;
    *(uint8_t*)0x7fff001fed5d = 0xd7;
    *(uint8_t*)0x7fff001fed5c = 0x2e;
    *(uint8_t*)0x7fff001fed5b = 0xc0;
    *(uint8_t*)0x7fff001fed5a = 0xbf;
    *(uint8_t*)0x7fff001fed59 = 0x3b;
    *(uint64_t*)0x7fff001fed58 = v3820;

    // 0x1807bc0b8: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d2cd5f3aabba1f1;

    // 0x1807bc0c9: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x2d2cd5f3aabba1f2;

    // 0x1807bc193: mov qword ptr [rbp - 0x40], rax
    *(uint64_t*)0x7fff001fedf0 = v4112;

    // 0x1807bc19e: mov qword ptr [rbp - 0xb8], rdi
    *(uint8_t*)0x7fff001fed7f = 0x3b;
    *(uint8_t*)0x7fff001fed7e = 0xff;
    *(uint8_t*)0x7fff001fed7d = 0x34;
    *(uint8_t*)0x7fff001fed7c = 0xfd;
    *(uint8_t*)0x7fff001fed7b = 0xf6;
    *(uint8_t*)0x7fff001fed7a = 0xde;
    *(uint8_t*)0x7fff001fed79 = 0xf7;
    *(uint64_t*)0x7fff001fed78 = v4129;

    // 0x1807bc1a5: mov qword ptr [rbp - 0xb0], rsi
    *(uint64_t*)0x7fff001fed80 = v4100;

    // 0x1807bc1af: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v4158;

    // 0x1807bc1ba: mov qword ptr [rbp - 0x78], rax
    *(uint8_t*)0x7fff001fedbf = t560;
    *(uint8_t*)0x7fff001fedbe = t561;
    *(uint8_t*)0x7fff001fedbd = t562;
    *(uint8_t*)0x7fff001fedbc = t563;
    *(uint8_t*)0x7fff001fedbb = t564;
    *(uint8_t*)0x7fff001fedba = t565;
    *(uint8_t*)0x7fff001fedb9 = t566;
    *(uint64_t*)0x7fff001fedb8 = v4171;

    // 0x1807bc1c5: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t567;
    *(uint8_t*)0x7fff001fedae = t568;
    *(uint8_t*)0x7fff001fedad = t569;
    *(uint8_t*)0x7fff001fedac = t570;
    *(uint8_t*)0x7fff001fedab = t571;
    *(uint8_t*)0x7fff001fedaa = t572;
    *(uint8_t*)0x7fff001feda9 = t573;
    *(uint64_t*)0x7fff001feda8 = v4184;

    // 0x1807bc1d3: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t574;
    *(uint8_t*)0x7fff001fed9e = t575;
    *(uint8_t*)0x7fff001fed9d = t576;
    *(uint8_t*)0x7fff001fed9c = t577;
    *(uint8_t*)0x7fff001fed9b = t578;
    *(uint8_t*)0x7fff001fed9a = t579;
    *(uint8_t*)0x7fff001fed99 = t580;
    *(uint64_t*)0x7fff001fed98 = v4197;

    // 0x1807bc1e1: mov qword ptr [rbp - 0xa8], rax
    *(uint64_t*)0x7fff001fed88 = v4210;

    // 0x1807bc1e8: mov eax, dword ptr [rsi + 0x120]
    *(bytes<0>*)<sym> = t581;

    // 0x1807bc1ee: mov qword ptr [rbp - 0x90], rax
    *(uint8_t*)0x7fff001feda7 = t582;
    *(uint8_t*)0x7fff001feda6 = t583;
    *(uint8_t*)0x7fff001feda5 = t584;
    *(uint8_t*)0x7fff001feda4 = t585;
    *(uint8_t*)0x7fff001feda3 = t529;
    *(uint8_t*)0x7fff001feda2 = t530;
    *(uint8_t*)0x7fff001feda1 = t531;
    *(uint64_t*)0x7fff001feda0 = v4224;

    // 0x1807bc1fc: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t586;
    *(uint8_t*)0x7fff001fed6e = t587;
    *(uint8_t*)0x7fff001fed6d = t588;
    *(uint8_t*)0x7fff001fed6c = t589;
    *(uint8_t*)0x7fff001fed6b = t590;
    *(uint8_t*)0x7fff001fed6a = t591;
    *(uint8_t*)0x7fff001fed69 = t592;
    *(uint64_t*)0x7fff001fed68 = v4237;

    // 0x1807bc212: mov qword ptr [rbp - 0x80], rcx
    *(uint64_t*)0x7fff001fedb0 = v4254;

    // 0x1807bc21a: mov qword ptr [rbp - 0x68], rcx
    *(uint64_t*)0x7fff001fedc8 = v4267;

    // 0x1807bc22b: mov qword ptr [rbp - 0x38], r8
    *(uint64_t*)0x7fff001fedf8 = v4017;

    // 0x1807bc26c: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v4364;

    // 0x1807bc280: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v4388;

    // 0x1807bc2b3: mov qword ptr [rbp - 0xa0], rsi
    *(uint64_t*)0x7fff001fed90 = v4459;

    // 0x1807bc386: mov qword ptr [rbp - 0x20], rdi
    *(uint64_t*)0x7fff001fee10 = v4705;

    // 0x1807bc3e5: cmp rdi, rcx
    *(bytes<0>*)<sym> = 0x47e569fe8b0951f6;

    // 0x1807bc429: mov qword ptr [rbp - 0x60], r14
    *(uint64_t*)0x7fff001fedd0 = v4892;

    // 0x1807bc45d: mov qword ptr [rbp - 0xc0], r8
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v4839;

    // 0x1807bc46b: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v4995;

    // 0x1807bc509: mov qword ptr [rbp - 0x28], r8
    *(uint64_t*)0x7fff001fee08 = v5071;

    // 0x1807bc529: mov qword ptr [rbp - 0x30], r11
    *(uint64_t*)0x7fff001fee00 = v5239;

    // 0x1807bc54a: mov qword ptr [rax], rbx
    *(uint64_t*)0x7fff001fee40 = v5284;

    // 0x1807bc54d: mov qword ptr [rax + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t593;
    *(uint8_t*)0x7fff001fee7e = t594;
    *(uint8_t*)0x7fff001fee7d = t595;
    *(uint8_t*)0x7fff001fee7c = t596;
    *(uint8_t*)0x7fff001fee7b = t597;
    *(uint8_t*)0x7fff001fee7a = t598;
    *(uint8_t*)0x7fff001fee79 = t599;
    *(uint64_t*)0x7fff001fee78 = v5082;

    // 0x1807bc551: mov qword ptr [rax + 0x78], r12
    *(uint8_t*)0x7fff001feebf = t600;
    *(uint8_t*)0x7fff001feebe = t601;
    *(uint8_t*)0x7fff001feebd = t602;
    *(uint8_t*)0x7fff001feebc = t603;
    *(uint8_t*)0x7fff001feebb = t604;
    *(uint8_t*)0x7fff001feeba = t605;
    *(uint8_t*)0x7fff001feeb9 = t606;
    *(uint64_t*)0x7fff001feeb8 = v5166;

    // 0x1807bc555: mov qword ptr [rax + 0x80], r9
    *(uint8_t*)0x7fff001feec7 = t607;
    *(uint8_t*)0x7fff001feec6 = t608;
    *(uint8_t*)0x7fff001feec5 = t609;
    *(uint8_t*)0x7fff001feec4 = t610;
    *(uint8_t*)0x7fff001feec3 = t611;
    *(uint8_t*)0x7fff001feec2 = t612;
    *(uint8_t*)0x7fff001feec1 = t613;
    *(uint64_t*)0x7fff001feec0 = v5225;

    // 0x1807bc55c: mov qword ptr [rax + 0xa0], r14
    *(uint8_t*)0x7fff001feee7 = t614;
    *(uint8_t*)0x7fff001feee6 = t615;
    *(uint8_t*)0x7fff001feee5 = t616;
    *(uint8_t*)0x7fff001feee4 = t617;
    *(uint8_t*)0x7fff001feee3 = t618;
    *(uint8_t*)0x7fff001feee2 = t619;
    *(uint8_t*)0x7fff001feee1 = t620;
    *(uint64_t*)0x7fff001feee0 = v5106;

    // 0x1807bc5c9: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bc5d2: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1807bc5d7: mov qword ptr [r9 + 0xf8], rax
    *(uint64_t*)0x7fff001fef38 = v5441;

    // 0x1807bc68f: cmp r11, r9
    *(bytes<0>*)<sym> = 0xff72600000000000;

    // 0x1807bc695: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x6ece0000000000;

    // 0x1807bc6b8: cmp r10, rcx
    *(bytes<0>*)<sym> = 0xfffffe19ec5b3c00;

    // 0x1807bc6c0: cmp r10, r8
    *(bytes<0>*)<sym> = 0x1110124800;

    // 0x1807bc6e6: mov qword ptr [r15 + 0x170], rcx
    *(uint64_t*)0x7fff001fefb0 = v5919;

    // 0x1807bc78c: mov qword ptr [r15 + 0x178], rdx
    *(uint8_t*)0x7fff001fefbf = t621;
    *(uint8_t*)0x7fff001fefbe = t622;
    *(uint8_t*)0x7fff001fefbd = t623;
    *(uint8_t*)0x7fff001fefbc = t624;
    *(uint8_t*)0x7fff001fefbb = t625;
    *(uint8_t*)0x7fff001fefba = t626;
    *(uint8_t*)0x7fff001fefb9 = t627;
    *(uint64_t*)0x7fff001fefb8 = v6090;

    // 0x1807bc7ff: mov qword ptr [r15 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v6203;

    // 0x1807bc83b: mov qword ptr [r15 + 0x1a0], rcx
    *(uint64_t*)0x7fff001fefe0 = v6268;

    // 0x18000fc42: push rsi
    *(uint8_t*)0x7fff001feff7 = t628;
    *(uint8_t*)0x7fff001feff6 = t629;
    *(uint8_t*)0x7fff001feff5 = t630;
    *(uint8_t*)0x7fff001feff4 = t631;
    *(uint8_t*)0x7fff001feff3 = t632;
    *(uint8_t*)0x7fff001feff2 = t633;
    *(uint8_t*)0x7fff001feff1 = t634;
    *(uint64_t*)0x7fff001feff0 = v6501;

    // 0x18000fc43: push rdi
    *(uint8_t*)0x7fff001fefef = t635;
    *(uint8_t*)0x7fff001fefee = t636;
    *(uint8_t*)0x7fff001fefed = t637;
    *(uint8_t*)0x7fff001fefec = t638;
    *(uint8_t*)0x7fff001fefeb = t639;
    *(uint8_t*)0x7fff001fefea = t640;
    *(uint8_t*)0x7fff001fefe9 = t641;
    *(uint64_t*)0x7fff001fefe8 = v6459;

    // 0x18000fc44: push rbx
    *(uint8_t*)0x7fff001fefe7 = t642;
    *(uint8_t*)0x7fff001fefe6 = t643;
    *(uint8_t*)0x7fff001fefe5 = t644;
    *(uint8_t*)0x7fff001fefe4 = t645;
    *(uint8_t*)0x7fff001fefe3 = t646;
    *(uint8_t*)0x7fff001fefe2 = t647;
    *(uint8_t*)0x7fff001fefe1 = t648;
    *(uint64_t*)0x7fff001fefe0 = v6493;

    // 0x18000fce3: test r10, rcx
    *(bytes<0>*)<sym> = t649;

    // 0x18000fd16: cmp r10, rsi
    *(bytes<0>*)<sym> = t650;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t651;
    *(uint8_t*)0x7fff001fee4e = t652;
    *(uint8_t*)0x7fff001fee4d = t653;
    *(uint8_t*)0x7fff001fee4c = t654;
    *(uint8_t*)0x7fff001fee4b = t655;
    *(uint8_t*)0x7fff001fee4a = t656;
    *(uint8_t*)0x7fff001fee49 = t657;
    *(uint64_t*)0x7fff001fee48 = v6773;

    // 0x18039013b: push rax
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v6768;

    // 0x18039013c: pushfq
    *(uint8_t*)0x7fff001fee2f = t665;
    *(uint8_t*)0x7fff001fee2e = t666;
    *(uint8_t*)0x7fff001fee2d = t667;
    *(uint8_t*)0x7fff001fee2c = t668;
    *(uint8_t*)0x7fff001fee2b = t669;
    *(uint8_t*)0x7fff001fee2a = t670;
    *(uint8_t*)0x7fff001fee29 = t671;
    *(uint64_t*)0x7fff001fee28 = t45;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = t672;
    *(uint8_t*)0x7fff001fee56 = t673;
    *(uint8_t*)0x7fff001fee55 = t674;
    *(uint8_t*)0x7fff001fee54 = t675;
    *(uint8_t*)0x7fff001fee53 = t676;
    *(uint8_t*)0x7fff001fee52 = t677;
    *(uint8_t*)0x7fff001fee51 = t671;
    *(uint64_t*)0x7fff001fee50 = v6831;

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
    *(uint8_t*)0x7fff001fee7f = t678;
    *(uint8_t*)0x7fff001fee7e = t679;
    *(uint8_t*)0x7fff001fee7d = t680;
    *(uint8_t*)0x7fff001fee7c = t681;
    *(uint8_t*)0x7fff001fee7b = t682;
    *(uint8_t*)0x7fff001fee7a = t683;
    *(uint8_t*)0x7fff001fee79 = t684;
    *(uint64_t*)0x7fff001fee78 = v6755;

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
    *(uint8_t*)0x7fff001fee2f = t658;
    *(uint8_t*)0x7fff001fee2e = t659;
    *(uint8_t*)0x7fff001fee2d = t660;
    *(uint8_t*)0x7fff001fee2c = t661;
    *(uint8_t*)0x7fff001fee2b = t662;
    *(uint8_t*)0x7fff001fee2a = t663;
    *(uint8_t*)0x7fff001fee29 = t664;
    *(uint64_t*)0x7fff001fee28 = v6845;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t685;
    *(uint8_t*)0x7fff001fee26 = t686;
    *(uint8_t*)0x7fff001fee25 = t687;
    *(uint8_t*)0x7fff001fee24 = t688;
    *(uint8_t*)0x7fff001fee23 = t689;
    *(uint8_t*)0x7fff001fee22 = t690;
    *(uint8_t*)0x7fff001fee21 = t691;
    *(uint64_t*)0x7fff001fee20 = v6770;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v6956;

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
    *(uint8_t*)0x7fff001feebf = t692;
    *(uint8_t*)0x7fff001feebe = t693;
    *(uint8_t*)0x7fff001feebd = t694;
    *(uint8_t*)0x7fff001feebc = t695;
    *(uint8_t*)0x7fff001feebb = t696;
    *(uint8_t*)0x7fff001feeba = t697;
    *(uint8_t*)0x7fff001feeb9 = t698;
    *(uint64_t*)0x7fff001feeb8 = v6634;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t678;
    *(uint8_t*)0x7fff001feec6 = t679;
    *(uint8_t*)0x7fff001feec5 = t680;
    *(uint8_t*)0x7fff001feec4 = t681;
    *(uint8_t*)0x7fff001feec3 = t682;
    *(uint8_t*)0x7fff001feec2 = t683;
    *(uint8_t*)0x7fff001feec1 = t684;
    *(uint64_t*)0x7fff001feec0 = v6753;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = t699;
    *(uint8_t*)0x7fff001feece = t700;
    *(uint8_t*)0x7fff001feecd = t701;
    *(uint8_t*)0x7fff001feecc = t702;
    *(uint8_t*)0x7fff001feecb = t703;
    *(uint8_t*)0x7fff001feeca = t704;
    *(uint8_t*)0x7fff001feec9 = t705;
    *(uint64_t*)0x7fff001feec8 = v6664;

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
    *(uint8_t*)0x7fff001feee7 = t706;
    *(uint8_t*)0x7fff001feee6 = t707;
    *(uint8_t*)0x7fff001feee5 = t708;
    *(uint8_t*)0x7fff001feee4 = t709;
    *(uint8_t*)0x7fff001feee3 = t710;
    *(uint8_t*)0x7fff001feee2 = t711;
    *(uint8_t*)0x7fff001feee1 = t712;
    *(uint64_t*)0x7fff001feee0 = v6481;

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
    *(uint8_t*)0x7fff001feeff = t713;
    *(uint8_t*)0x7fff001feefe = t714;
    *(uint8_t*)0x7fff001feefd = t715;
    *(uint8_t*)0x7fff001feefc = t716;
    *(uint8_t*)0x7fff001feefb = t717;
    *(uint8_t*)0x7fff001feefa = t718;
    *(uint8_t*)0x7fff001feef9 = t719;
    *(uint64_t*)0x7fff001feef8 = v6485;

    // 0x1803901a3: push rax
    *(uint8_t*)0x7fff001fee37 = t658;
    *(uint8_t*)0x7fff001fee36 = t659;
    *(uint8_t*)0x7fff001fee35 = t660;
    *(uint8_t*)0x7fff001fee34 = t661;
    *(uint8_t*)0x7fff001fee33 = t662;
    *(uint8_t*)0x7fff001fee32 = t663;
    *(uint8_t*)0x7fff001fee31 = t664;
    *(uint64_t*)0x7fff001fee30 = v6972;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v7120;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t658;
    *(uint8_t*)0x7fff001fef0e = t659;
    *(uint8_t*)0x7fff001fef0d = t660;
    *(uint8_t*)0x7fff001fef0c = t661;
    *(uint8_t*)0x7fff001fef0b = t662;
    *(uint8_t*)0x7fff001fef0a = t663;
    *(uint8_t*)0x7fff001fef09 = t664;
    *(uint64_t*)0x7fff001fef08 = v6713;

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
    *(uint8_t*)0x7fff001fef37 = t720;
    *(uint8_t*)0x7fff001fef36 = t721;
    *(uint8_t*)0x7fff001fef35 = t722;
    *(uint8_t*)0x7fff001fef34 = t723;
    *(uint8_t*)0x7fff001fef33 = t724;
    *(uint8_t*)0x7fff001fef32 = t725;
    *(uint8_t*)0x7fff001fef31 = t726;
    *(uint64_t*)0x7fff001fef30 = v6969;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint64_t*)0x7fff001fef38 = v6495;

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
    *(uint8_t*)0x7fff001fef67 = t727;
    *(uint8_t*)0x7fff001fef66 = t728;
    *(uint8_t*)0x7fff001fef65 = t729;
    *(uint8_t*)0x7fff001fef64 = t730;
    *(uint8_t*)0x7fff001fef63 = t731;
    *(uint8_t*)0x7fff001fef62 = t732;
    *(uint8_t*)0x7fff001fef61 = t733;
    *(uint64_t*)0x7fff001fef60 = v6776;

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
    *(uint8_t*)0x7fff001fef7f = t734;
    *(uint8_t*)0x7fff001fef7e = t735;
    *(uint8_t*)0x7fff001fef7d = t736;
    *(uint8_t*)0x7fff001fef7c = t737;
    *(uint8_t*)0x7fff001fef7b = t738;
    *(uint8_t*)0x7fff001fef7a = t739;
    *(uint8_t*)0x7fff001fef79 = t740;
    *(uint64_t*)0x7fff001fef78 = v6505;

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
    *(uint8_t*)0x7fff001fefb7 = t658;
    *(uint8_t*)0x7fff001fefb6 = t659;
    *(uint8_t*)0x7fff001fefb5 = t660;
    *(uint8_t*)0x7fff001fefb4 = t661;
    *(uint8_t*)0x7fff001fefb3 = t662;
    *(uint8_t*)0x7fff001fefb2 = t663;
    *(uint8_t*)0x7fff001fefb1 = t664;
    *(uint64_t*)0x7fff001fefb0 = v7133;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t741;
    *(uint8_t*)0x7fff001fefbe = t742;
    *(uint8_t*)0x7fff001fefbd = t743;
    *(uint8_t*)0x7fff001fefbc = t744;
    *(uint8_t*)0x7fff001fefbb = t745;
    *(uint8_t*)0x7fff001fefba = t746;
    *(uint8_t*)0x7fff001fefb9 = t747;
    *(uint64_t*)0x7fff001fefb8 = v6515;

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

    // 0x180390239: mov qword ptr [rsp + 0x198], r10
    *(uint8_t*)0x7fff001fefd7 = t748;
    *(uint8_t*)0x7fff001fefd6 = t749;
    *(uint8_t*)0x7fff001fefd5 = t750;
    *(uint8_t*)0x7fff001fefd4 = t751;
    *(uint8_t*)0x7fff001fefd3 = t752;
    *(uint8_t*)0x7fff001fefd2 = t753;
    *(uint8_t*)0x7fff001fefd1 = t754;
    *(uint64_t*)0x7fff001fefd0 = v6765;

    // 0x1803d2f4a: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v7399;

    // 0x180e73847: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v7432;

    // 0x180e73858: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v7453;

    // 0x18070e9a0: push rbp
    *(uint8_t*)0x7fff001fee37 = t741;
    *(uint8_t*)0x7fff001fee36 = t742;
    *(uint8_t*)0x7fff001fee35 = t743;
    *(uint8_t*)0x7fff001fee34 = t744;
    *(uint8_t*)0x7fff001fee33 = t745;
    *(uint8_t*)0x7fff001fee32 = t746;
    *(uint8_t*)0x7fff001fee31 = t747;
    *(uint64_t*)0x7fff001fee30 = v6515;

    // 0x18070e9b3: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t755;
    *(uint8_t*)0x7fff001fee16 = t756;
    *(uint8_t*)0x7fff001fee15 = t757;
    *(uint8_t*)0x7fff001fee14 = t758;
    *(uint8_t*)0x7fff001fee13 = t759;
    *(uint8_t*)0x7fff001fee12 = t760;
    *(uint8_t*)0x7fff001fee11 = t761;
    *(uint64_t*)0x7fff001fee10 = v7514;

    // 0x18070e9f0: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8b3ae09fa9383e1d;

    // 0x18070ea01: cmp r8, rax
    *(bytes<0>*)<sym> = 0x8b3ae09fa9383e1e;

    // 0x18070ea1e: cmp r8, r9
    *(bytes<0>*)<sym> = 0xbef9b40ab6234d02;

    // 0x18070ea2e: cmp r8, r9
    *(bytes<0>*)<sym> = 0xbef9b40ab6234d01;

    // 0x18070ea43: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = t762;
    *(uint8_t*)0x7fff001fed8e = t763;
    *(uint8_t*)0x7fff001fed8d = t764;
    *(uint8_t*)0x7fff001fed8c = t765;
    *(uint8_t*)0x7fff001fed8b = t766;
    *(uint8_t*)0x7fff001fed8a = t767;
    *(uint8_t*)0x7fff001fed89 = t768;
    *(uint64_t*)0x7fff001fed88 = v7642;

    // 0x18070ea89: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0xba;
    *(uint8_t*)0x7fff001fed96 = 0x87;
    *(uint8_t*)0x7fff001fed95 = 0xd4;
    *(uint8_t*)0x7fff001fed94 = 0xe6;
    *(uint8_t*)0x7fff001fed93 = 0x2f;
    *(uint8_t*)0x7fff001fed92 = 0x58;
    *(uint8_t*)0x7fff001fed91 = 0x91;
    *(uint64_t*)0x7fff001fed90 = v7712;

    // 0x18070eb54: cmp r14, rcx
    *(bytes<0>*)<sym> = t769;

    // 0x18070eb7f: and eax, r9d
    *(bytes<0>*)<sym> = t770;

    // 0x18070ec63: imul r11d, dword ptr [r12 + 0x178]
    *(bytes<0>*)<sym> = t771;

    // 0x18070ec6c: mov qword ptr [rbp - 0x40], r11
    *(uint8_t*)0x7fff001fedf7 = t772;
    *(uint8_t*)0x7fff001fedf6 = t773;
    *(uint8_t*)0x7fff001fedf5 = t774;
    *(uint8_t*)0x7fff001fedf4 = t775;
    *(uint8_t*)0x7fff001fedf3 = t776;
    *(uint8_t*)0x7fff001fedf2 = t777;
    *(uint8_t*)0x7fff001fedf1 = t778;
    *(uint64_t*)0x7fff001fedf0 = v8265;

    // 0x18070ec7a: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t779;
    *(uint8_t*)0x7fff001fedd6 = t780;
    *(uint8_t*)0x7fff001fedd5 = t781;
    *(uint8_t*)0x7fff001fedd4 = t782;
    *(uint8_t*)0x7fff001fedd3 = t783;
    *(uint8_t*)0x7fff001fedd2 = t784;
    *(uint8_t*)0x7fff001fedd1 = t785;
    *(uint64_t*)0x7fff001fedd0 = v8010;

    // 0x18070ec87: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = t786;
    *(uint8_t*)0x7fff001fed9e = t787;
    *(uint8_t*)0x7fff001fed9d = t788;
    *(uint8_t*)0x7fff001fed9c = t789;
    *(uint8_t*)0x7fff001fed9b = t790;
    *(uint8_t*)0x7fff001fed9a = t791;
    *(uint8_t*)0x7fff001fed99 = t792;
    *(uint64_t*)0x7fff001fed98 = v8297;

    // 0x18070ec97: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x0;
    *(uint8_t*)0x7fff001fedfe = 0x0;
    *(uint8_t*)0x7fff001fedfd = 0x0;
    *(uint8_t*)0x7fff001fedfc = 0x0;
    *(uint8_t*)0x7fff001fedfb = 0x0;
    *(uint8_t*)0x7fff001fedfa = 0x0;
    *(uint8_t*)0x7fff001fedf9 = 0x0;
    *(uint64_t*)0x7fff001fedf8 = v8322;

    // 0x18070ecbd: mov qword ptr [rbp - 0x28], r12
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x7f;
    *(uint8_t*)0x7fff001fee0c = 0xff;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x1f;
    *(uint8_t*)0x7fff001fee09 = 0xee;
    *(uint64_t*)0x7fff001fee08 = v7395;

    // 0x18070ecf5: cmp r13, rcx
    *(bytes<0>*)<sym> = t793;

    // 0x18070ed20: movzx ecx, bl
    *(bytes<0>*)<sym> = t794;
    *(bytes<0>*)<sym> = t795;

    // 0x18070ed23: and eax, ecx
    *(bytes<0>*)<sym> = t796;

    // 0x18070ed25: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = t797;
    *(uint8_t*)0x7fff001fee06 = t798;
    *(uint8_t*)0x7fff001fee05 = t799;
    *(uint8_t*)0x7fff001fee04 = t800;
    *(uint8_t*)0x7fff001fee03 = t801;
    *(uint8_t*)0x7fff001fee02 = t802;
    *(uint8_t*)0x7fff001fee01 = t803;
    *(uint64_t*)0x7fff001fee00 = v8503;

    // 0x18070ed33: mov qword ptr [rbp - 0x90], rdx
    *(uint8_t*)0x7fff001feda7 = t804;
    *(uint8_t*)0x7fff001feda6 = t805;
    *(uint8_t*)0x7fff001feda5 = t806;
    *(uint8_t*)0x7fff001feda4 = t807;
    *(uint8_t*)0x7fff001feda3 = t808;
    *(uint8_t*)0x7fff001feda2 = t809;
    *(uint8_t*)0x7fff001feda1 = t810;
    *(uint64_t*)0x7fff001feda0 = v8532;

    // 0x18070ee19: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v8798;

    // 0x18070ee63: cmp r12, rcx
    *(bytes<0>*)<sym> = t811;

    // 0x18070ee6e: movzx ecx, bl
    *(bytes<0>*)<sym> = t812;
    *(bytes<0>*)<sym> = t813;

    // 0x18070ee71: and eax, ecx
    *(bytes<0>*)<sym> = t814;

    // 0x18070ee73: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t815;
    *(uint8_t*)0x7fff001fedde = t816;
    *(uint8_t*)0x7fff001feddd = t817;
    *(uint8_t*)0x7fff001feddc = t818;
    *(uint8_t*)0x7fff001feddb = t819;
    *(uint8_t*)0x7fff001fedda = t820;
    *(uint8_t*)0x7fff001fedd9 = t821;
    *(uint64_t*)0x7fff001fedd8 = v8908;

    // 0x18070eec7: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0x22ff72263a79fe06;

    // 0x18070eeca: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xf7;
    *(uint8_t*)0x7fff001fedee = 0xc6;
    *(uint8_t*)0x7fff001feded = 0xc4;
    *(uint8_t*)0x7fff001fedec = 0xce;
    *(uint8_t*)0x7fff001fedeb = 0x15;
    *(uint8_t*)0x7fff001fedea = 0xcf;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v8775;

    // 0x18070ef93: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v9251;

    // 0x18070efaf: mov qword ptr [rbp - 0x18], rsi
    *(uint8_t*)0x7fff001fee1f = t658;
    *(uint8_t*)0x7fff001fee1e = t659;
    *(uint8_t*)0x7fff001fee1d = t660;
    *(uint8_t*)0x7fff001fee1c = t661;
    *(uint8_t*)0x7fff001fee1b = t662;
    *(uint8_t*)0x7fff001fee1a = t663;
    *(uint8_t*)0x7fff001fee19 = t664;
    *(uint64_t*)0x7fff001fee18 = v7596;

    // 0x18070efe4: cmp rax, rcx
    *(bytes<0>*)<sym> = t822;

    // 0x18070efea: movzx eax, r12b
    *(bytes<0>*)<sym> = t823;
    *(bytes<0>*)<sym> = t824;

    // 0x18070efee: and edx, eax
    *(bytes<0>*)<sym> = t825;

    // 0x18070f03f: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x99;
    *(uint8_t*)0x7fff001fedae = 0xe1;
    *(uint8_t*)0x7fff001fedad = 0x21;
    *(uint8_t*)0x7fff001fedac = 0xd1;
    *(uint8_t*)0x7fff001fedab = 0x8f;
    *(uint8_t*)0x7fff001fedaa = 0xb2;
    *(uint8_t*)0x7fff001feda9 = 0xbc;
    *(uint64_t*)0x7fff001feda8 = v9486;

    // 0x18070f060: mov qword ptr [rbp - 0x80], rcx
    *(uint8_t*)0x7fff001fedb7 = t826;
    *(uint8_t*)0x7fff001fedb6 = t827;
    *(uint8_t*)0x7fff001fedb5 = t828;
    *(uint8_t*)0x7fff001fedb4 = t829;
    *(uint8_t*)0x7fff001fedb3 = t830;
    *(uint8_t*)0x7fff001fedb2 = t831;
    *(uint8_t*)0x7fff001fedb1 = t832;
    *(uint64_t*)0x7fff001fedb0 = v9529;

    // 0x18070f090: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t833;
    *(uint8_t*)0x7fff001fee2e = t834;
    *(uint8_t*)0x7fff001fee2d = t835;
    *(uint8_t*)0x7fff001fee2c = t836;
    *(uint8_t*)0x7fff001fee2b = t819;
    *(uint8_t*)0x7fff001fee2a = t820;
    *(uint8_t*)0x7fff001fee29 = t821;
    *(uint64_t*)0x7fff001fee28 = v9592;

    // 0x18070f0e3: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = t837;
    *(uint8_t*)0x7fff001fedbe = t838;
    *(uint8_t*)0x7fff001fedbd = t839;
    *(uint8_t*)0x7fff001fedbc = t840;
    *(uint8_t*)0x7fff001fedbb = t841;
    *(uint8_t*)0x7fff001fedba = t842;
    *(uint8_t*)0x7fff001fedb9 = t843;
    *(uint64_t*)0x7fff001fedb8 = v9703;

    // 0x18070f1d6: mov eax, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t844;

    // 0x18070f24c: mov qword ptr [rbp - 0x70], r12
    *(uint8_t*)0x7fff001fedc7 = t845;
    *(uint8_t*)0x7fff001fedc6 = t846;
    *(uint8_t*)0x7fff001fedc5 = t847;
    *(uint8_t*)0x7fff001fedc4 = t848;
    *(uint8_t*)0x7fff001fedc3 = t849;
    *(uint8_t*)0x7fff001fedc2 = t850;
    *(uint8_t*)0x7fff001fedc1 = t851;
    *(uint64_t*)0x7fff001fedc0 = v9384;

    // 0x18070f257: mov qword ptr [rbp - 0x20], rdx
    *(uint8_t*)0x7fff001fee17 = t852;
    *(uint8_t*)0x7fff001fee16 = t853;
    *(uint8_t*)0x7fff001fee15 = t854;
    *(uint8_t*)0x7fff001fee14 = t855;
    *(uint8_t*)0x7fff001fee13 = t856;
    *(uint8_t*)0x7fff001fee12 = t857;
    *(uint8_t*)0x7fff001fee11 = t858;
    *(uint64_t*)0x7fff001fee10 = v10190;

    // 0x18070f262: mov qword ptr [rbp - 0x68], r8
    *(uint8_t*)0x7fff001fedcf = t859;
    *(uint8_t*)0x7fff001fedce = t860;
    *(uint8_t*)0x7fff001fedcd = t861;
    *(uint8_t*)0x7fff001fedcc = t862;
    *(uint8_t*)0x7fff001fedcb = t863;
    *(uint8_t*)0x7fff001fedca = t864;
    *(uint8_t*)0x7fff001fedc9 = t865;
    *(uint64_t*)0x7fff001fedc8 = v10212;

    // 0x18070f27f: mov eax, r9d
    *(bytes<0>*)<sym> = t866;

    // 0x18070f2ba: shl eax, 4
    *(bytes<0>*)<sym> = t867;

    // 0x18070f2c0: mov ecx, r9d
    *(bytes<0>*)<sym> = t866;

    // 0x18070f2c3: mov esi, r9d
    *(bytes<0>*)<sym> = t866;

    // 0x18070f2c6: shr r9d, 0x18
    *(bytes<0>*)<sym> = t868;

    // 0x18070f2ca: and r9d, 0xf
    *(bytes<0>*)<sym> = t869;

    // 0x18070f2ce: or r9d, eax
    *(bytes<0>*)<sym> = t870;

    // 0x18070f2de: mov qword ptr [rbp - 8], rdi
    *(uint8_t*)0x7fff001fee2f = t871;
    *(uint8_t*)0x7fff001fee2e = t872;
    *(uint8_t*)0x7fff001fee2d = t873;
    *(uint8_t*)0x7fff001fee2c = t874;
    *(uint8_t*)0x7fff001fee2b = t875;
    *(uint8_t*)0x7fff001fee2a = t876;
    *(uint8_t*)0x7fff001fee29 = t877;
    *(uint64_t*)0x7fff001fee28 = v10384;

    // 0x18070f2e5: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t878;
    *(uint8_t*)0x7fff001fedf6 = t879;
    *(uint8_t*)0x7fff001fedf5 = t880;
    *(uint8_t*)0x7fff001fedf4 = t881;
    *(uint8_t*)0x7fff001fedf3 = t882;
    *(uint8_t*)0x7fff001fedf2 = t883;
    *(uint8_t*)0x7fff001fedf1 = t884;
    *(uint64_t*)0x7fff001fedf0 = v10399;

    // 0x18070f2e9: and ecx, 0x3fff
    *(bytes<0>*)<sym> = t885;

    // 0x18070f2ef: shl ecx, 4
    *(bytes<0>*)<sym> = t886;

    // 0x18070f2f2: shl esi, 4
    *(bytes<0>*)<sym> = t887;

    // 0x18070f2f5: and esi, 0xffc0000
    *(bytes<0>*)<sym> = t888;

    // 0x18070f2fb: or esi, ecx
    *(bytes<0>*)<sym> = t889;

    // 0x18070f306: shr edi, 1
    *(bytes<0>*)<sym> = t890;

    // 0x18070f308: cmp esi, ecx
    *(bytes<0>*)<sym> = t891;

    // 0x18070f30a: adc r9d, 0
    *(bytes<0>*)<sym> = t892;

    // 0x18070f311: shl ecx, 0x1b
    *(bytes<0>*)<sym> = t893;

    // 0x18070f314: or ecx, edi
    *(bytes<0>*)<sym> = t894;

    // 0x18070f336: and esi, 0x1ffffff8
    *(bytes<0>*)<sym> = t895;

    // 0x18070f341: and edi, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x18070f343: and eax, ebx
    *(bytes<0>*)<sym> = t896;

    // 0x18070f34c: shr r8d, 2
    *(bytes<0>*)<sym> = t897;

    // 0x18070f355: cmp edi, esi
    *(bytes<0>*)<sym> = t898;

    // 0x18070f35a: cmp edi, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x18070f35f: movzx eax, r8b
    *(bytes<0>*)<sym> = t899;
    *(bytes<0>*)<sym> = t900;

    // 0x18070f3d6: mov qword ptr [rbp - 0x18], rax
    *(uint8_t*)0x7fff001fee1f = t901;
    *(uint8_t*)0x7fff001fee1e = t902;
    *(uint8_t*)0x7fff001fee1d = t903;
    *(uint8_t*)0x7fff001fee1c = t904;
    *(uint8_t*)0x7fff001fee1b = t905;
    *(uint8_t*)0x7fff001fee1a = t906;
    *(uint8_t*)0x7fff001fee19 = t907;
    *(uint64_t*)0x7fff001fee18 = v10757;

    // 0x18070f3f2: mov qword ptr [rax + rcx], rdx
    *(uint8_t*)0x7fff001fed87 = 0xba;
    *(uint8_t*)0x7fff001fed86 = 0x87;
    *(uint8_t*)0x7fff001fed85 = 0xd4;
    *(uint8_t*)0x7fff001fed84 = 0xe6;
    *(uint8_t*)0x7fff001fed83 = 0x2f;
    *(uint8_t*)0x7fff001fed82 = 0x58;
    *(uint8_t*)0x7fff001fed81 = 0x91;
    *(uint64_t*)0x7fff001fed80 = v10774;

    // 0x18070f3f6: mov eax, r13d
    *(bytes<0>*)<sym> = t908;

    // 0x18070f3fe: and eax, edx
    *(bytes<0>*)<sym> = t909;

    // 0x18070f405: mov ecx, r13d
    *(bytes<0>*)<sym> = t908;

    // 0x18070f408: and ecx, edi
    *(bytes<0>*)<sym> = t910;

    // 0x18070f40a: add ecx, ecx
    *(bytes<0>*)<sym> = t911;

    // 0x18070f40c: add edi, r13d
    *(bytes<0>*)<sym> = t912;

    // 0x18070f40f: and edi, edx
    *(bytes<0>*)<sym> = t913;

    // 0x18070f411: neg ecx
    *(bytes<0>*)<sym> = t914;

    // 0x18070f413: lea esi, [rcx + r13]
    *(bytes<0>*)<sym> = t915;

    // 0x18070f417: add esi, 0x4710862
    *(bytes<0>*)<sym> = t916;

    // 0x18070f41d: and esi, edx
    *(bytes<0>*)<sym> = t917;

    // 0x18070f426: mov ebx, r8d
    *(bytes<0>*)<sym> = t918;

    // 0x18070f429: and ebx, edx
    *(bytes<0>*)<sym> = t919;

    // 0x18070f432: and ecx, 0x1102f0e8
    *(bytes<0>*)<sym> = t920;

    // 0x18070f43b: cmp esi, edi
    *(bytes<0>*)<sym> = t921;

    // 0x18070f441: cmp edi, eax
    *(bytes<0>*)<sym> = t922;

    // 0x18070f443: adc r8d, 0x18817874
    *(bytes<0>*)<sym> = t923;

    // 0x18070f44d: sub eax, ecx
    *(bytes<0>*)<sym> = t924;

    // 0x18070f44f: sub eax, r12d
    *(bytes<0>*)<sym> = t925;

    // 0x18070f45b: mov edx, r9d
    *(bytes<0>*)<sym> = t926;

    // 0x18070f45e: shl edx, 6
    *(bytes<0>*)<sym> = t927;

    // 0x18070f468: or eax, edx
    *(bytes<0>*)<sym> = t928;

    // 0x18070f46a: shl r9d, 7
    *(bytes<0>*)<sym> = t929;

    // 0x18070f472: or r13d, r9d
    *(bytes<0>*)<sym> = t930;

    // 0x18070f47a: and edi, edx
    *(bytes<0>*)<sym> = t931;

    // 0x18070f47c: and r8d, edx
    *(bytes<0>*)<sym> = t932;

    // 0x18070f47f: or ecx, r12d
    *(bytes<0>*)<sym> = t933;

    // 0x18070f482: neg ecx
    *(bytes<0>*)<sym> = t934;

    // 0x18070f484: test ecx, 0x1fffffff
    *(bytes<0>*)<sym> = t935;

    // 0x18070f490: cmp edi, r8d
    *(bytes<0>*)<sym> = t936;

    // 0x18070f49c: cmp r8d, ebx
    *(bytes<0>*)<sym> = t937;

    // 0x18070f4a7: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t938;
    *(uint8_t*)0x7fff001fee46 = t939;
    *(uint8_t*)0x7fff001fee45 = t940;
    *(uint8_t*)0x7fff001fee44 = t941;
    *(uint8_t*)0x7fff001fee43 = t942;
    *(uint8_t*)0x7fff001fee42 = t943;
    *(uint8_t*)0x7fff001fee41 = t944;
    *(uint64_t*)0x7fff001fee40 = v11112;

    // 0x18070f4af: mov qword ptr [r12 + 0x38], rdx
    *(uint8_t*)0x7fff001fee7f = t945;
    *(uint8_t*)0x7fff001fee7e = t946;
    *(uint8_t*)0x7fff001fee7d = t947;
    *(uint8_t*)0x7fff001fee7c = t948;
    *(uint8_t*)0x7fff001fee7b = t949;
    *(uint8_t*)0x7fff001fee7a = t950;
    *(uint8_t*)0x7fff001fee79 = t951;
    *(uint64_t*)0x7fff001fee78 = v11125;

    // 0x18070f4b4: mov qword ptr [r12 + 0x78], r15
    *(uint8_t*)0x7fff001feebf = t952;
    *(uint8_t*)0x7fff001feebe = t953;
    *(uint8_t*)0x7fff001feebd = t954;
    *(uint8_t*)0x7fff001feebc = t955;
    *(uint8_t*)0x7fff001feebb = t956;
    *(uint8_t*)0x7fff001feeba = t957;
    *(uint8_t*)0x7fff001feeb9 = t958;
    *(uint64_t*)0x7fff001feeb8 = v9891;

    // 0x18070f4b9: mov qword ptr [r12 + 0x80], r14
    *(uint8_t*)0x7fff001feec7 = t959;
    *(uint8_t*)0x7fff001feec6 = t960;
    *(uint8_t*)0x7fff001feec5 = t961;
    *(uint8_t*)0x7fff001feec4 = t962;
    *(uint8_t*)0x7fff001feec3 = t963;
    *(uint8_t*)0x7fff001feec2 = t964;
    *(uint8_t*)0x7fff001feec1 = t965;
    *(uint64_t*)0x7fff001feec0 = v10121;

    // 0x18070f4c5: mov qword ptr [r12 + 0xc8], rdx
    *(uint8_t*)0x7fff001fef0f = t966;
    *(uint8_t*)0x7fff001fef0e = t967;
    *(uint8_t*)0x7fff001fef0d = t968;
    *(uint8_t*)0x7fff001fef0c = t969;
    *(uint8_t*)0x7fff001fef0b = t970;
    *(uint8_t*)0x7fff001fef0a = t971;
    *(uint8_t*)0x7fff001fef09 = t972;
    *(uint64_t*)0x7fff001fef08 = v11160;

    // 0x18070f4cf: mov qword ptr [r12 + 0xf8], r10
    *(uint8_t*)0x7fff001fef3f = t973;
    *(uint8_t*)0x7fff001fef3e = t974;
    *(uint8_t*)0x7fff001fef3d = t975;
    *(uint8_t*)0x7fff001fef3c = t976;
    *(uint8_t*)0x7fff001fef3b = t977;
    *(uint8_t*)0x7fff001fef3a = t978;
    *(uint8_t*)0x7fff001fef39 = t979;
    *(uint64_t*)0x7fff001fef38 = v10287;

    // 0x18070f4e8: movzx eax, al
    *(bytes<0>*)<sym> = t980;
    *(bytes<0>*)<sym> = t981;

    // 0x18070f516: mov qword ptr [r12 + 0x170], r11
    *(uint8_t*)0x7fff001fefb7 = t982;
    *(uint8_t*)0x7fff001fefb6 = t983;
    *(uint8_t*)0x7fff001fefb5 = t984;
    *(uint8_t*)0x7fff001fefb4 = t985;
    *(uint8_t*)0x7fff001fefb3 = t986;
    *(uint8_t*)0x7fff001fefb2 = t987;
    *(uint8_t*)0x7fff001fefb1 = t988;
    *(uint64_t*)0x7fff001fefb0 = v11282;

    // 0x18070f555: mov qword ptr [r12 + 0x190], rdx
    *(uint8_t*)0x7fff001fefd7 = t989;
    *(uint8_t*)0x7fff001fefd6 = t990;
    *(uint8_t*)0x7fff001fefd5 = t991;
    *(uint8_t*)0x7fff001fefd4 = t992;
    *(uint8_t*)0x7fff001fefd3 = t993;
    *(uint8_t*)0x7fff001fefd2 = t994;
    *(uint8_t*)0x7fff001fefd1 = t995;
    *(uint64_t*)0x7fff001fefd0 = v11344;

    // 0x18070f575: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t996;
    *(uint8_t*)0x7fff001fefde = t997;
    *(uint8_t*)0x7fff001fefdd = t998;
    *(uint8_t*)0x7fff001fefdc = t999;
    *(uint8_t*)0x7fff001fefdb = t1000;
    *(uint8_t*)0x7fff001fefda = t1001;
    *(uint8_t*)0x7fff001fefd9 = t1002;
    *(uint64_t*)0x7fff001fefd8 = v11373;

    // 0x1803d5e6f: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0x5e;
    *(uint64_t*)0x7fff001fee38 = 0x1803d5e74;

    // 0x1803d5e7c: call rax
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0x5e;
    *(uint64_t*)0x7fff001feff8 = 0x1803d5e7e;

    // 0x7f102f0e84710862: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1003;
    *(uint8_t*)0x7f102f0e84710862 = t1003;

    // 0x7f102f0e84710864: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1004;
    *(uint8_t*)0x7f102f0e84710862 = t1004;

    // 0x7f102f0e84710866: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1005;
    *(uint8_t*)0x7f102f0e84710862 = t1005;

    // 0x7f102f0e84710868: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1006;
    *(uint8_t*)0x7f102f0e84710862 = t1006;

    // 0x7f102f0e8471086a: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1007;
    *(uint8_t*)0x7f102f0e84710862 = t1007;

    // 0x7f102f0e8471086c: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1008;
    *(uint8_t*)0x7f102f0e84710862 = t1008;

    // 0x7f102f0e8471086e: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1009;
    *(uint8_t*)0x7f102f0e84710862 = t1009;

    // 0x7f102f0e84710870: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1010;
    *(uint8_t*)0x7f102f0e84710862 = t1010;

    // 0x7f102f0e84710872: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1011;
    *(uint8_t*)0x7f102f0e84710862 = t1011;

    // 0x7f102f0e84710874: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1012;
    *(uint8_t*)0x7f102f0e84710862 = t1012;

    // 0x7f102f0e84710876: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1013;
    *(uint8_t*)0x7f102f0e84710862 = t1013;

    // 0x7f102f0e84710878: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1014;
    *(uint8_t*)0x7f102f0e84710862 = t1014;

    // 0x7f102f0e8471087a: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1015;
    *(uint8_t*)0x7f102f0e84710862 = t1015;

    // 0x7f102f0e8471087c: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1016;
    *(uint8_t*)0x7f102f0e84710862 = t1016;

    // 0x7f102f0e8471087e: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1017;
    *(uint8_t*)0x7f102f0e84710862 = t1017;

    // 0x7f102f0e84710880: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1018;
    *(uint8_t*)0x7f102f0e84710862 = t1018;

    // 0x7f102f0e84710882: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1019;
    *(uint8_t*)0x7f102f0e84710862 = t1019;

    // 0x7f102f0e84710884: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1020;
    *(uint8_t*)0x7f102f0e84710862 = t1020;

    // 0x7f102f0e84710886: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1021;
    *(uint8_t*)0x7f102f0e84710862 = t1021;

    // 0x7f102f0e84710888: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1022;
    *(uint8_t*)0x7f102f0e84710862 = t1022;

    // 0x7f102f0e8471088a: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1023;
    *(uint8_t*)0x7f102f0e84710862 = t1023;

    // 0x7f102f0e8471088c: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1024;
    *(uint8_t*)0x7f102f0e84710862 = t1024;

    // 0x7f102f0e8471088e: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1025;
    *(uint8_t*)0x7f102f0e84710862 = t1025;

    // 0x7f102f0e84710890: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1026;
    *(uint8_t*)0x7f102f0e84710862 = t1026;

    // 0x7f102f0e84710892: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1027;
    *(uint8_t*)0x7f102f0e84710862 = t1027;

    // 0x7f102f0e84710894: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1028;
    *(uint8_t*)0x7f102f0e84710862 = t1028;

    // 0x7f102f0e84710896: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1029;
    *(uint8_t*)0x7f102f0e84710862 = t1029;

    // 0x7f102f0e84710898: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1030;
    *(uint8_t*)0x7f102f0e84710862 = t1030;

    // 0x7f102f0e8471089a: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1031;
    *(uint8_t*)0x7f102f0e84710862 = t1031;

    // 0x7f102f0e8471089c: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1032;
    *(uint8_t*)0x7f102f0e84710862 = t1032;

    // 0x7f102f0e8471089e: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1033;
    *(uint8_t*)0x7f102f0e84710862 = t1033;

    // 0x7f102f0e847108a0: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1034;
    *(uint8_t*)0x7f102f0e84710862 = t1034;

    // 0x7f102f0e847108a2: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1035;
    *(uint8_t*)0x7f102f0e84710862 = t1035;

    // 0x7f102f0e847108a4: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1036;
    *(uint8_t*)0x7f102f0e84710862 = t1036;

    // 0x7f102f0e847108a6: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1037;
    *(uint8_t*)0x7f102f0e84710862 = t1037;

    // 0x7f102f0e847108a8: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1038;
    *(uint8_t*)0x7f102f0e84710862 = t1038;

    // 0x7f102f0e847108aa: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1039;
    *(uint8_t*)0x7f102f0e84710862 = t1039;

    // 0x7f102f0e847108ac: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1040;
    *(uint8_t*)0x7f102f0e84710862 = t1040;

    // 0x7f102f0e847108ae: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1041;
    *(uint8_t*)0x7f102f0e84710862 = t1041;

    // 0x7f102f0e847108b0: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1042;
    *(uint8_t*)0x7f102f0e84710862 = t1042;

    // 0x7f102f0e847108b2: add byte ptr [rax], al
    *(uint8_t*)0x7f102f0e84710862 = t1043;
    *(uint8_t*)0x7f102f0e84710862 = t1043;
```
